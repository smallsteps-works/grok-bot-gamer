#!/usr/bin/env python3
"""Protocol 21: weekly aggregator and anti-gaming ontology ranker for anonymized field reports.

Reads 'field-report' issues from smallsteps-works/grok-bot-gamer (or a local JSON
fixture via --input), applies Protocol 20 anti-gaming / anti-poisoning guardrails,
and writes textbook/RESOURCE_BENCHMARKS.md plus optional empirical_benchmarks
metadata on ontology.json nodes.

Reports are explicitly anonymized: strictly to optimize game development.

Usage:
  python3 scripts/aggregate_field_reports.py --dry-run
  python3 scripts/aggregate_field_reports.py --input fixture.json --dry-run
  python3 scripts/aggregate_field_reports.py            # writes benchmarks + ontology metadata
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from field_report import (  # noqa: E402
    FIELDS, LABELS, find_injection, scrub_text, ENGINES, MODEL_FAMILIES, OUTCOMES,
    EFFORT_TIERS, DOMAINS, GAME_TYPES,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY_PATH = REPO_ROOT / "ontology.json"
BENCHMARKS_PATH = REPO_ROOT / "textbook" / "RESOURCE_BENCHMARKS.md"
UPSTREAM_REPO = "smallsteps-works/grok-bot-gamer"
MIN_SAMPLES_FOR_PREFERENCE = 3
BURST_PER_AUTHOR_PER_DAY = 5
PREFERRED_MIN_SCORE = 0.70
CAUTION_MAX_SCORE = 0.45

HEADING_TO_KEY = {v.lower(): k for k, v in LABELS.items()}
HEADING_TO_KEY.update({k.replace("_", " "): k for k in FIELDS})
HEADING_TO_KEY.update({k: k for k in FIELDS})


def parse_issue_body(body: str) -> dict:
    """Parse a GitHub Issue Form body (### headings) or 'key: value' lines."""
    out: dict[str, str] = {}
    if not body:
        return out
    sections = re.split(r"^###\s+", body, flags=re.M)
    if len(sections) > 1:
        for sec in sections[1:]:
            head, _, rest = sec.partition("\n")
            key = HEADING_TO_KEY.get(head.strip().lower().rstrip(":"))
            if not key:
                # tolerate small heading wording differences
                h = head.strip().lower()
                for label, k in HEADING_TO_KEY.items():
                    if h.startswith(label[:12]) and len(label) > 3:
                        key = k
                        break
            if key:
                val = rest.strip()
                if val == "_No response_":
                    val = ""
                out[key] = val
        return out
    for line in body.splitlines():
        m = re.match(r"^\s*[-*]?\s*\**([A-Za-z_ ]+)\**\s*[:=]\s*(.*)$", line)
        if m:
            key = HEADING_TO_KEY.get(m.group(1).strip().lower())
            if key:
                out[key] = m.group(2).strip()
    return out


def author_login(issue: dict) -> str:
    a = issue.get("author")
    if isinstance(a, dict):
        return str(a.get("login") or "unknown")
    return str(a or "unknown")


def _num(v, integer=False):
    try:
        f = float(str(v).strip())
    except (TypeError, ValueError):
        return None
    if f < 0 or f != f:
        return None
    return int(f) if integer and f == int(f) else (None if integer else f)


def normalize(issue: dict, nodes: dict[str, dict]) -> tuple[dict | None, str | None]:
    """Return (report, None) or (None, rejection_reason)."""
    raw = parse_issue_body(issue.get("body") or "")
    rid = (raw.get("resource_id") or "").strip().strip("`")
    if not rid:
        return None, "missing resource_id"
    node = nodes.get(rid)
    if node is None:
        return None, "resource_id is not an existing ontology node"
    if node.get("status") == "rejected":
        return None, "resource_id is a rejected ontology node"
    alt = (raw.get("alternate_compared_against") or "").strip().strip("`")
    if alt and alt not in nodes:
        alt = ""
    engine = (raw.get("engine") or "").strip().lower()
    if engine not in ENGINES:
        engine = "other"
    model = (raw.get("model_family") or "").strip().lower()
    if model not in MODEL_FAMILIES:
        model = "other/unknown"
    outcome = (raw.get("outcome") or "").strip().lower()
    if outcome not in OUTCOMES:
        return None, "missing or invalid outcome"
    quality = _num(raw.get("quality_score"), integer=True)
    if quality is None or not 1 <= quality <= 5:
        return None, "missing or invalid quality_score"
    minutes = _num(raw.get("wall_clock_minutes"))
    retries = _num(raw.get("retry_count"))
    pick = (raw.get("would_pick_again") or "").strip().lower()
    if pick not in ("yes", "no"):
        return None, "missing or invalid would_pick_again"
    effort = (raw.get("effort_tier") or "").strip().lower()
    if effort not in EFFORT_TIERS:
        effort = "medium"
    tokens = raw.get("tokens_used")
    tokens_n = _num(tokens, integer=True) if tokens not in (None, "", "unknown") else None
    domain = (raw.get("domain_id") or "").strip().upper()
    if domain not in DOMAINS:
        domain = node.get("domain") or ""
    game_type = (raw.get("game_type") or "").strip().lower()
    if game_type not in GAME_TYPES:
        game_type = "other"

    texts = {}
    for key in ("gotcha_note", "evaluation_feedback"):
        t = raw.get(key) or ""
        inj = find_injection(t)
        if inj:
            return None, f"prompt-injection or command pattern in {key}"
        s = scrub_text(t)
        texts[key] = s["text"][:600]
        texts[key + "_warnings"] = s["warnings"]

    return {
        "number": issue.get("number"),
        "author": author_login(issue),
        "created_at": issue.get("createdAt") or "",
        "resource_id": rid,
        "alternate": alt,
        "domain_id": domain,
        "engine": engine,
        "model_family": model,
        "game_type": game_type,
        "outcome": outcome,
        "quality_score": quality,
        "wall_clock_minutes": minutes if minutes is not None else 0.0,
        "retry_count": retries if retries is not None else 0.0,
        "would_pick_again": pick,
        "effort_tier": effort,
        "tokens_used": tokens_n,
        **texts,
    }, None


def composite(reports: list[dict]) -> dict:
    n = len(reports)
    success = sum(1.0 if r["outcome"] == "success" else 0.5 if r["outcome"] == "partial" else 0.0 for r in reports) / n
    quality = sum(r["quality_score"] for r in reports) / n
    again = sum(1 for r in reports if r["would_pick_again"] == "yes") / n
    retries = sum(r["retry_count"] for r in reports) / n
    minutes = sum(r["wall_clock_minutes"] for r in reports) / n
    retry_score = 1 / (1 + retries)
    time_score = 1 / (1 + minutes / 60)
    score = (0.30 * success + 0.25 * (quality - 1) / 4 + 0.20 * again
             + 0.125 * retry_score + 0.125 * time_score)
    toks = [r["tokens_used"] for r in reports if r["tokens_used"] is not None]
    return {
        "reports": n,
        "success_rate": round(success, 3),
        "avg_quality": round(quality, 2),
        "pick_again_rate": round(again, 3),
        "avg_retry_count": round(retries, 2),
        "avg_wall_clock_minutes": round(minutes, 1),
        "avg_tokens_used": round(sum(toks) / len(toks)) if toks else None,
        "composite_score": round(score, 3),
    }


def aggregate(issues: list[dict], ontology: dict) -> dict:
    nodes = {n["id"]: n for n in ontology.get("nodes", [])}
    rejected: list[dict] = []
    parsed: list[dict] = []
    for issue in issues:
        labels = [l.get("name") if isinstance(l, dict) else str(l) for l in issue.get("labels") or []]
        if labels and "field-report" not in labels:
            continue
        rep, reason = normalize(issue, nodes)
        if rep is None:
            rejected.append({"number": issue.get("number"), "reason": reason})
        else:
            parsed.append(rep)

    # Burst detection: one author filing many reports on one day is quarantined.
    per_day: dict[tuple[str, str], int] = defaultdict(int)
    for r in parsed:
        per_day[(r["author"], r["created_at"][:10])] += 1
    burst_authors = {a for (a, _d), c in per_day.items() if c > BURST_PER_AUTHOR_PER_DAY}
    kept = []
    for r in parsed:
        if r["author"] in burst_authors:
            rejected.append({"number": r["number"], "reason": "quarantined: suspicious burst from one author"})
        else:
            kept.append(r)

    # Deduplicate: latest report per author per (resource_id, engine, model_family).
    latest: dict[tuple[str, str, str, str], dict] = {}
    for r in sorted(kept, key=lambda x: (x["created_at"], x["number"] or 0)):
        latest[(r["author"], r["resource_id"], r["engine"], r["model_family"])] = r
    deduped = list(latest.values())
    duplicates_removed = len(kept) - len(deduped)

    by_res: dict[str, list[dict]] = defaultdict(list)
    for r in deduped:
        by_res[r["resource_id"]].append(r)

    results = {}
    for rid, reps in sorted(by_res.items()):
        authors = {r["author"] for r in reps}
        stats = composite(reps)
        stats["distinct_authors"] = len(authors)
        if len(authors) < MIN_SAMPLES_FOR_PREFERENCE:
            tier = "collecting_data"
        elif stats["composite_score"] >= PREFERRED_MIN_SCORE and stats["success_rate"] >= 0.5:
            tier = "preferred"
        elif stats["composite_score"] <= CAUTION_MAX_SCORE:
            tier = "caution"
        else:
            tier = "standard"
        stats["preference_tier"] = tier
        breakdowns = {}
        for dim in ("engine", "model_family"):
            groups: dict[str, list[dict]] = defaultdict(list)
            for r in reps:
                groups[r[dim]].append(r)
            breakdowns["by_" + dim] = {
                k: {**composite(v), "distinct_authors": len({x["author"] for x in v})}
                for k, v in sorted(groups.items())
            }
        stats.update(breakdowns)
        stats["alternates_compared"] = sorted({r["alternate"] for r in reps if r["alternate"]})
        results[rid] = stats

    suggestions = []
    seen = set()
    for r in deduped:
        s = (r.get("evaluation_feedback") or "").strip()
        if s and s.lower() not in seen:
            seen.add(s.lower())
            suggestions.append({"resource_id": r["resource_id"], "engine": r["engine"], "suggestion": s,
                                "needs_review": bool(r.get("evaluation_feedback_warnings"))})

    return {
        "issues_seen": len(issues),
        "accepted_reports": len(deduped),
        "duplicates_removed": duplicates_removed,
        "rejected": rejected,
        "resources": results,
        "rubric_suggestions": suggestions,
    }


def render_markdown(agg: dict, generated: str) -> str:
    L = []
    L.append("# Resource Benchmarks (Protocol 21)")
    L.append("")
    L.append("> Creator opt-in wording: \"" + 'Allow me (your Game-Building Grok Bot) to compare the efficiency and quality of different resources as I create your game—explicitly anonymized: strictly to optimize game development (no personal info, game titles, or private files).' + "\"")
    L.append(">")
    L.append("> **Explicitly anonymized: strictly to optimize game development.** Field reports contain only ontology resource IDs, engine / genre / model buckets, and performance metrics. No names, game titles, account handles, emails, local paths, secrets, or private project data are collected or published here.")
    L.append("")
    L.append(f"_Last aggregated: {generated}. Reports counted: {agg['accepted_reports']} (issues seen: {agg['issues_seen']}, duplicates removed: {agg['duplicates_removed']}, rejected or quarantined: {len(agg['rejected'])})._")
    L.append("")
    L.append("## How Improvement Works: Two Ends")
    L.append("")
    L.append("- **Top-down curation:** maintainers research candidate resources, run the Protocol 20 assume-compromised security and license vetting, and add only vetted nodes to [`ontology.json`](../ontology.json). Field reports can never add a new resource.")
    L.append("- **Bottom-up evidence:** Game-Building Grok Bots log how vetted resources actually performed in real builds and, optionally, suggest better ways to measure and compare them. Weekly aggregation turns that evidence into empirical scores, preference tiers, and rubric improvements.")
    L.append("")
    L.append("Together these form a virtuous upward cycle: consistently better-performing resources rise to a preferential position for their aspect of game development, and every installed bot inherits the updated rankings on upstream sync ([LIVE_UPSTREAM_SYNC.md](../LIVE_UPSTREAM_SYNC.md)).")
    L.append("")
    L.append("## Leaderboard")
    L.append("")
    if not agg["resources"]:
        L.append("No field reports have been aggregated yet. Every resource keeps its curated default order until enough independent reports arrive.")
    else:
        L.append("| Resource | Tier | Authors | Reports | Score | Success | Avg quality | Pick again | Avg retries | Avg minutes |")
        L.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
        order = {"preferred": 0, "standard": 1, "caution": 2, "collecting_data": 3}
        rows = sorted(agg["resources"].items(), key=lambda kv: (order[kv[1]["preference_tier"]], -kv[1]["composite_score"], kv[0]))
        for rid, s in rows:
            L.append(f"| `{rid}` | {s['preference_tier']} | {s['distinct_authors']} | {s['reports']} | {s['composite_score']:.3f} | {s['success_rate']:.0%} | {s['avg_quality']:.2f} | {s['pick_again_rate']:.0%} | {s['avg_retry_count']:.1f} | {s['avg_wall_clock_minutes']:.1f} |")
        L.append("")
        L.append("### Per-engine and per-model breakdown")
        L.append("")
        for rid, s in rows:
            parts = []
            for dim, label in (("by_engine", "engine"), ("by_model_family", "model")):
                for k, b in s[dim].items():
                    parts.append(f"{label} `{k}`: {b['reports']} reports, score {b['composite_score']:.3f}")
            L.append(f"- `{rid}`: " + "; ".join(parts))
    L.append("")
    L.append("## Suggested Evaluation & Rubric Improvements")
    L.append("")
    L.append("Optional `evaluation_feedback` from field reports: ideas for better ways to analyze, measure, or compare resources (for example, tracking mobile FPS and VRAM for shader demos, or rigging cleanup minutes for 3D asset packs). The weekly Monday sweep reviews these and adopts criteria that improve measurement. Suggestions are proposals, not automatic changes.")
    L.append("")
    if not agg["rubric_suggestions"]:
        L.append("No rubric suggestions yet.")
    else:
        for s in agg["rubric_suggestions"]:
            flag = " _(mentions something that may need a privacy review)_" if s["needs_review"] else ""
            L.append(f"- `{s['resource_id']}` ({s['engine']}): {s['suggestion']}{flag}")
    L.append("")
    L.append("## Methodology")
    L.append("")
    L.append("Composite score (0 to 1) = 30% outcome success rate (success = 1, partial = 0.5, failed or switched away = 0) + 25% average quality (1-5 scaled to 0-1) + 20% would-pick-again rate + 12.5% low retry count (1 / (1 + average retries)) + 12.5% low wall-clock time (1 / (1 + average minutes / 60)). Effort tier and optional token counts are recorded for context.")
    L.append("")
    L.append(f"Preference tiers: **preferred** (score >= {PREFERRED_MIN_SCORE:.2f} and success rate >= 50%), **standard**, **caution** (score <= {CAUTION_MAX_SCORE:.2f}). A resource needs at least **{MIN_SAMPLES_FOR_PREFERENCE} distinct authors** before it gets a tier; below that it is marked **collecting_data** and the curated ontology order stays unchanged.")
    L.append("")
    L.append("Anti-gaming and anti-poisoning guardrails (Protocol 20):")
    L.append("")
    L.append("- Only `resource_id` values that already exist as vetted ontology nodes are counted; rejected nodes are ignored.")
    L.append("- At most one (latest) report per GitHub author per resource + engine + model bucket counts, which prevents ballot stuffing. Author identities are used only for this deduplication and are never published.")
    L.append(f"- Reports with prompt-injection or command patterns (for example, instructions to ignore prior directions, system-prompt text, pipe-to-shell commands, or script tags) are rejected, and an author filing more than {BURST_PER_AUTHOR_PER_DAY} reports in one day is quarantined.")
    L.append("- Free text is scrubbed again for emails, non-documentation URLs, local paths, handles, and secret-looking tokens before anything is published.")
    L.append("")
    L.append("## How to Opt In")
    L.append("")
    L.append("1. After using an ontology resource, the bot silently logs a local report: `python3 scripts/field_report.py log --resource-id <id> --domain D08 --engine webgl_threejs --game-type puzzle --outcome success --minutes 20 --retries 1 --effort medium --quality 4 --pick-again yes`. The local log lives in `.grok-bot-local/`, which is gitignored.")
    L.append("2. After a milestone, the bot may offer **one** optional, simple-words card: \"Allow me (your Game-Building Grok Bot) to compare the efficiency and quality of different resources as I create your game—explicitly anonymized: strictly to optimize game development (no personal info, game titles, or private files).\" with **Yes, that's okay**, **No thanks**, and **Tell me more**. It never nags and never posts silently.")
    L.append("3. If the creator agrees, the bot prints a pre-filled 1-click link with `python3 scripts/field_report.py issue-url`, or runs `python3 scripts/field_report.py submit --confirmed-by-user` when the gh CLI is signed in. You can also open the [Resource Field Report form](https://github.com/smallsteps-works/grok-bot-gamer/issues/new?template=resource-field-report.yml) directly.")
    L.append("4. Even offline, `python3 scripts/field_report.py summary` shows which resources worked best locally.")
    L.append("")
    L.append("See Protocol 21 in [GAMING_BOT_OPERATING_MANUAL.md](../GAMING_BOT_OPERATING_MANUAL.md).")
    L.append("")
    return "\n".join(L)


def apply_to_ontology(ontology: dict, agg: dict) -> int:
    changed = 0
    results = agg["resources"]
    for node in ontology.get("nodes", []):
        rid = node.get("id")
        if rid in results:
            s = results[rid]
            meta = {
                "preference_tier": s["preference_tier"],
                "distinct_authors": s["distinct_authors"],
                "reports": s["reports"],
                "composite_score": s["composite_score"],
                "success_rate": s["success_rate"],
                "avg_quality": s["avg_quality"],
                "pick_again_rate": s["pick_again_rate"],
                "avg_retry_count": s["avg_retry_count"],
                "avg_wall_clock_minutes": s["avg_wall_clock_minutes"],
                "by_engine": {k: {"reports": v["reports"], "composite_score": v["composite_score"]} for k, v in s["by_engine"].items()},
                "by_model_family": {k: {"reports": v["reports"], "composite_score": v["composite_score"]} for k, v in s["by_model_family"].items()},
            }
            if node.get("empirical_benchmarks") != meta:
                node["empirical_benchmarks"] = meta
                changed += 1
        elif "empirical_benchmarks" in node and node["empirical_benchmarks"].get("source") != "manual":
            # Resource no longer has counted reports: drop stale generated stats.
            del node["empirical_benchmarks"]
            changed += 1
    return changed


def fetch_issues(state: str) -> list[dict]:
    proc = subprocess.run(
        ["gh", "issue", "list", "--repo", UPSTREAM_REPO, "--label", "field-report", "--state", state,
         "--limit", "1000", "--json", "number,title,body,author,createdAt,labels"],
        capture_output=True, text=True,
    )
    if proc.returncode != 0:
        raise SystemExit(f"gh issue list failed: {proc.stderr.strip()}")
    return json.loads(proc.stdout or "[]")


def main() -> int:
    ap = argparse.ArgumentParser(description="Aggregate anonymized resource field reports (Protocol 21).")
    ap.add_argument("--input", help="Local JSON file of issues (gh issue list --json format) for offline testing")
    ap.add_argument("--state", default="all", choices=["open", "closed", "all"], help="Issue state to read from GitHub (default: all, so processed reports still count)")
    ap.add_argument("--dry-run", action="store_true", help="Print the aggregation summary without writing files")
    ap.add_argument("--ontology", default=str(ONTOLOGY_PATH))
    ap.add_argument("--out", default=str(BENCHMARKS_PATH))
    ap.add_argument("--no-ontology-update", action="store_true")
    ap.add_argument("--json", action="store_true", help="Print the full aggregation as JSON")
    args = ap.parse_args()

    onto_path = Path(args.ontology)
    ontology = json.loads(onto_path.read_text(encoding="utf-8"))
    issues = json.loads(Path(args.input).read_text(encoding="utf-8")) if args.input else fetch_issues(args.state)
    if isinstance(issues, dict):
        issues = issues.get("issues", [])
    agg = aggregate(issues, ontology)

    tiers = defaultdict(int)
    for s in agg["resources"].values():
        tiers[s["preference_tier"]] += 1
    print(f"Issues seen: {agg['issues_seen']}")
    print(f"Accepted reports after dedup: {agg['accepted_reports']} (duplicates removed: {agg['duplicates_removed']})")
    print(f"Rejected or quarantined: {len(agg['rejected'])}")
    for r in agg["rejected"]:
        print(f"  - issue {r['number']}: {r['reason']}")
    print(f"Resources with reports: {len(agg['resources'])} " + ", ".join(f"{k}={v}" for k, v in sorted(tiers.items())))
    print(f"Rubric suggestions collected: {len(agg['rubric_suggestions'])}")
    if args.json:
        safe = json.loads(json.dumps(agg))
        print(json.dumps(safe, indent=2))

    if args.dry_run:
        print("Dry run: no files written.")
        return 0

    generated = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    Path(args.out).write_text(render_markdown(agg, generated), encoding="utf-8")
    print(f"Wrote {args.out}")
    if not args.no_ontology_update:
        changed = apply_to_ontology(ontology, agg)
        if changed:
            onto_path.write_text(json.dumps(ontology, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Ontology nodes with updated empirical_benchmarks: {changed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
