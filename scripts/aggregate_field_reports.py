#!/usr/bin/env python3
"""Protocol 21: weekly aggregator, conceptual design-intent classifier, and anti-gaming ranker.

Reads 'field-report' issues from smallsteps-works/grok-bot-gamer (or a local JSON
fixture via --input), classifies each report into a canonical conceptual design intent
via scripts/intent_taxonomy.json, applies Protocol 20 anti-gaming / anti-poisoning
guardrails, and distributes verified findings into:
  1. ontology.json (overall empirical_benchmarks + intent-scoped by_intent)
  2. textbook/RESOURCE_BENCHMARKS.md (overall + per-intent rankings + unmapped queue)
  3. Owning textbook/domains/D01-D18 chapters (clean managed block only when >= 3
     distinct authors verify an intent-scoped ranking)

Reports are explicitly anonymized: strictly to optimize game development.

Usage:
  python3 scripts/aggregate_field_reports.py --dry-run
  python3 scripts/aggregate_field_reports.py --input fixture.json --dry-run
  python3 scripts/aggregate_field_reports.py            # writes benchmarks, ontology & chapters
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import subprocess
import sys
from collections import defaultdict
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from field_report import (  # noqa: E402
    FIELDS, LABELS, TAXONOMY_PATH, find_injection, scrub_text, load_intent_taxonomy,
    classify_design_intent, ENGINES, MODEL_FAMILIES, OUTCOMES, EFFORT_TIERS, DOMAINS,
    GAME_TYPES, validate_node_outcomes,
)
import shard_store  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY_PATH = REPO_ROOT / "ontology.json"
BENCHMARKS_PATH = REPO_ROOT / "textbook" / "RESOURCE_BENCHMARKS.md"
DOMAINS_DIR = REPO_ROOT / "textbook" / "domains"
UPSTREAM_REPO = "smallsteps-works/grok-bot-gamer"
MIN_SAMPLES_FOR_PREFERENCE = 3
BURST_PER_AUTHOR_PER_DAY = 5
PREFERRED_MIN_SCORE = 0.70
CAUTION_MAX_SCORE = 0.45

MANAGED_START = "<!-- AUTO_EMPIRICAL_GUIDANCE:START -->"
MANAGED_END = "<!-- AUTO_EMPIRICAL_GUIDANCE:END -->"
_MANAGED_BLOCK_RE = re.compile(
    r"\n*" + re.escape(MANAGED_START) + r".*?" + re.escape(MANAGED_END) + r"\n*",
    re.S,
)

OPT_IN_WORDING = (
    "Allow me (your Game-Building Grok Bot) to compare the efficiency and quality of different "
    "resources as I create your game, and update the background resources with this anonymized "
    "information to optimize your gaming development (no personal info, game titles, or private files)."
)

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


def _tier_for(stats: dict, distinct_authors: int) -> str:
    if distinct_authors < MIN_SAMPLES_FOR_PREFERENCE:
        return "collecting_data"
    if stats["composite_score"] >= PREFERRED_MIN_SCORE and stats["success_rate"] >= 0.5:
        return "preferred"
    if stats["composite_score"] <= CAUTION_MAX_SCORE:
        return "caution"
    return "standard"


def normalize(issue: dict, nodes: dict[str, dict], taxonomy: dict) -> tuple[dict | None, str | None]:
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
    for key, limit in (("design_intent", 120), ("gotcha_note", 400), ("evaluation_feedback", 600)):
        t = raw.get(key) or ""
        inj = find_injection(t)
        if inj:
            return None, f"prompt-injection or command pattern in {key}"
        s = scrub_text(t)
        texts[key] = s["text"][:limit]
        texts[key + "_warnings"] = s["warnings"]

    outcomes: list[dict] = []
    if raw.get("node_outcomes"):
        sctx = nodes.get("__synapse__") if isinstance(nodes, dict) else None
        if not sctx:
            return None, "node_outcomes reported but no sharded nodes are available"
        outcomes, oerrs, _ = validate_node_outcomes(raw["node_outcomes"], sctx["ids"], sctx["signals"], sctx["limit"])
        if oerrs:
            return None, "invalid node_outcomes: " + oerrs[0].split("'")[0].strip()[:120]
    insight_outcomes: list[dict] = []
    if raw.get("insight_outcomes"):
        import insight_feedback
        sctx_i = nodes.get("__synapse__")
        if not sctx_i:
            return None, "insight_outcomes reported but no sharded nodes are available"
        insight_outcomes, ierrs, _ = insight_feedback.validate_outcomes(
            raw["insight_outcomes"], sctx_i["ids"], sctx_i["signals"], sctx_i["limit"])
        if ierrs:
            return None, "invalid insight_outcomes: " + ierrs[0][:160]
    classified = classify_design_intent(
        texts["design_intent"],
        domain_id=domain,
        resource_id=rid,
        taxonomy=taxonomy,
    )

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
        "canonical_intent": classified["intent_id"],
        "intent_label": classified["label"],
        "intent_domain": classified["primary_domain"] or domain,
        "intent_chapter": classified["target_chapter"],
        "intent_is_canonical": classified["is_canonical"],
        "intent_unmapped": classified["unmapped"],
        "intent_match_kind": classified["match_kind"],
        "node_outcomes": outcomes,
        "insight_outcomes": insight_outcomes,
        **texts,
    }, None


def composite(reports: list[dict]) -> dict:
    n = len(reports)
    success = sum(1.0 if r["outcome"] == "success" else 0.5 if r["outcome"] == "partial" else 0.0 for r in reports) / n
    quality = sum(r["quality_score"] for r in reports) / n
    again = sum(1 for r in reports if r["would_pick_again"] == "yes") / n
    retries = sum(r["retry_count"] for r in reports) / n
    minutes_list = [r["wall_clock_minutes"] for r in reports]
    minutes = sum(minutes_list) / n
    median_min = statistics.median(minutes_list)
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
        "median_minutes": round(float(median_min), 1),
        "avg_tokens_used": round(sum(toks) / len(toks)) if toks else None,
        "composite_score": round(score, 3),
    }


def _dim_breakdowns(reps: list[dict]) -> dict:
    out = {}
    for dim, out_key in (("engine", "by_engine"), ("model_family", "by_model_family")):
        groups: dict[str, list[dict]] = defaultdict(list)
        for r in reps:
            groups[r[dim]].append(r)
        out[out_key] = {
            k: {**composite(v), "distinct_authors": len({x["author"] for x in v})}
            for k, v in sorted(groups.items())
        }
    return out


def aggregate(issues: list[dict], ontology: dict, taxonomy: dict | None = None,
              shard_nodes: dict[str, dict] | None = None, syn_cfg: dict | None = None, now=None) -> dict:
    tax = taxonomy if taxonomy is not None else load_intent_taxonomy()
    nodes = {n["id"]: n for n in ontology.get("nodes", [])}
    if shard_nodes is None and "shard_manifest" in ontology and ontology.get("counts") is not None \
            and shard_store.config_path(REPO_ROOT).is_file():
        shard_nodes = shard_store.load_shard_nodes(REPO_ROOT)
    if shard_nodes:
        syn_cfg = syn_cfg or shard_store.load_config(REPO_ROOT)
        for nid, sn in shard_nodes.items():
            nodes.setdefault(nid, {"id": nid, "domain": sn.get("domain"), "status": "shard"})
        nodes["__synapse__"] = {"ids": shard_nodes, "signals": syn_cfg["signals"],
                                "limit": syn_cfg["gating"]["max_outcomes_per_report"], "status": "rejected"}
    rejected: list[dict] = []
    parsed: list[dict] = []
    for issue in issues:
        labels = [l.get("name") if isinstance(l, dict) else str(l) for l in issue.get("labels") or []]
        if labels and "field-report" not in labels:
            continue
        rep, reason = normalize(issue, nodes, tax)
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

    # Deduplicate: latest report per author per (resource_id, canonical_intent, engine, model_family).
    latest: dict[tuple[str, str, str, str, str], dict] = {}
    for r in sorted(kept, key=lambda x: (x["created_at"], x["number"] or 0)):
        latest[(r["author"], r["resource_id"], r["canonical_intent"], r["engine"], r["model_family"])] = r
    deduped = list(latest.values())
    duplicates_removed = len(kept) - len(deduped)

    # Group by canonical intent -> resource_id
    intent_meta: dict[str, dict] = {}
    by_intent_reps: dict[str, dict[str, list[dict]]] = defaultdict(lambda: defaultdict(list))
    by_res_reps: dict[str, list[dict]] = defaultdict(list)

    for r in deduped:
        ci = r["canonical_intent"]
        rid = r["resource_id"]
        by_res_reps[rid].append(r)
        by_intent_reps[ci][rid].append(r)
        if ci not in intent_meta:
            intent_meta[ci] = {
                "intent_id": ci,
                "label": r["intent_label"],
                "primary_domain": r["intent_domain"],
                "target_chapter": r["intent_chapter"],
                "is_canonical": r["intent_is_canonical"],
            }

    by_intent_results: dict[str, dict] = {}
    per_res_by_intent: dict[str, dict[str, dict]] = defaultdict(dict)

    for ci, res_map in sorted(by_intent_reps.items()):
        res_entries: dict[str, dict] = {}
        for rid, reps in sorted(res_map.items()):
            authors = {r["author"] for r in reps}
            st = composite(reps)
            tier = _tier_for(st, len(authors))
            bd = _dim_breakdowns(reps)
            gotchas: list[str] = []
            seen_g: set[str] = set()
            for r in reps:
                g = (r.get("gotcha_note") or "").strip()
                if g and g.lower() not in seen_g:
                    seen_g.add(g.lower())
                    gotchas.append(g)
            entry = {
                "samples": st["reports"],
                "distinct_authors": len(authors),
                "preference_tier": tier,
                "composite_score": st["composite_score"],
                "success_rate": st["success_rate"],
                "avg_quality": st["avg_quality"],
                "pick_again_rate": st["pick_again_rate"],
                "median_minutes": st["median_minutes"],
                "avg_wall_clock_minutes": st["avg_wall_clock_minutes"],
                "avg_retries": st["avg_retry_count"],
                "by_engine": {k: {"reports": v["reports"], "composite_score": v["composite_score"]} for k, v in bd["by_engine"].items()},
                "by_model": {k: {"reports": v["reports"], "composite_score": v["composite_score"]} for k, v in bd["by_model_family"].items()},
                "gotchas": gotchas[:3],
            }
            res_entries[rid] = entry
            per_res_by_intent[rid][ci] = {
                "samples": entry["samples"],
                "distinct_authors": entry["distinct_authors"],
                "preference_tier": entry["preference_tier"],
                "composite_score": entry["composite_score"],
                "success_rate": entry["success_rate"],
                "avg_quality": entry["avg_quality"],
                "median_minutes": entry["median_minutes"],
                "avg_retries": entry["avg_retries"],
                "by_engine": entry["by_engine"],
                "by_model": entry["by_model"],
            }
        by_intent_results[ci] = {
            **intent_meta[ci],
            "resources": res_entries,
        }

    # Overall per-resource results
    results = {}
    for rid, reps in sorted(by_res_reps.items()):
        authors = {r["author"] for r in reps}
        stats = composite(reps)
        stats["distinct_authors"] = len(authors)
        stats["preference_tier"] = _tier_for(stats, len(authors))
        stats.update(_dim_breakdowns(reps))
        stats["alternates_compared"] = sorted({r["alternate"] for r in reps if r["alternate"]})
        stats["by_intent"] = per_res_by_intent.get(rid, {})
        results[rid] = stats

    # Rubric suggestions
    suggestions = []
    seen = set()
    for r in deduped:
        s = (r.get("evaluation_feedback") or "").strip()
        if s and s.lower() not in seen:
            seen.add(s.lower())
            suggestions.append({
                "resource_id": r["resource_id"],
                "canonical_intent": r["canonical_intent"],
                "engine": r["engine"],
                "suggestion": s,
                "needs_review": bool(r.get("evaluation_feedback_warnings")),
            })

    # Unmapped novel intents queue
    unmapped_groups: dict[tuple[str, str], dict] = {}
    for r in deduped:
        if r.get("intent_unmapped") and r.get("design_intent"):
            key = (r["design_intent"].lower(), r["canonical_intent"])
            if key not in unmapped_groups:
                unmapped_groups[key] = {
                    "raw_intent": r["design_intent"],
                    "fallback_intent": r["canonical_intent"],
                    "domain_id": r["intent_domain"],
                    "count": 0,
                    "resources": set(),
                }
            unmapped_groups[key]["count"] += 1
            unmapped_groups[key]["resources"].add(r["resource_id"])
    unmapped_intents = [
        {
            "raw_intent": v["raw_intent"],
            "fallback_intent": v["fallback_intent"],
            "domain_id": v["domain_id"],
            "count": v["count"],
            "resources": sorted(v["resources"]),
        }
        for v in sorted(unmapped_groups.values(), key=lambda x: (-x["count"], x["raw_intent"].lower()))
    ]

    synapses = aggregate_synapses(kept, shard_nodes, syn_cfg, now) if shard_nodes else None
    insights = None
    if shard_nodes:
        import insight_feedback
        insights = insight_feedback.aggregate(kept, shard_nodes, syn_cfg, now)
        # Merge into the existing node updates without losing either set of changes.
        for nid, updated in insights["_updates"].items():
            if nid in synapses["_updates"]:
                merged = dict(updated)
                merged["synapse"] = synapses["_updates"][nid]["synapse"]
                synapses["_updates"][nid] = merged
            else:
                synapses["_updates"][nid] = updated

    return {
        "insights": {k: v for k, v in insights.items() if not k.startswith("_")} if insights else None,
        "synapses": synapses,
        "issues_seen": len(issues),
        "accepted_reports": len(deduped),
        "duplicates_removed": duplicates_removed,
        "rejected": rejected,
        "resources": results,
        "by_intent": by_intent_results,
        "unmapped_intents": unmapped_intents,
        "rubric_suggestions": suggestions,
    }


def _day(ts: str):
    try:
        return date.fromisoformat((ts or "")[:10])
    except ValueError:
        return None


def aggregate_synapses(reports: list[dict], shard_nodes: dict[str, dict], cfg: dict, now=None) -> dict:
    """Recompute synaptic state idempotently from the full set of accepted reports."""
    now = now or shard_store.today()
    g, w, pr, dc, ms = cfg["gating"], cfg["weight"], cfg["pruning"], cfg["decay"], cfg["meta_scoring"]
    min_auth = max(MIN_SAMPLES_FOR_PREFERENCE, g["min_authors_for_major_shift"])

    # Author burst on node votes
    per_author_day: dict[tuple[str, str], int] = defaultdict(int)
    for r in reports:
        per_author_day[(r["author"], r["created_at"][:10])] += len(r.get("node_outcomes") or [])
    burst = {a for (a, _), c in per_author_day.items() if c > g["max_votes_per_author_per_day"]}
    quarantined = 0
    votes: dict[tuple[str, str, int], dict] = {}
    last_vote: dict[tuple[str, str], tuple] = {}
    for r in sorted(reports, key=lambda x: (x["created_at"], x["number"] or 0)):
        d = _day(r["created_at"])
        for o in r.get("node_outcomes") or []:
            if r["author"] in burst or r["author"] in ("", "unknown") or d is None or d > now:
                quarantined += 1
                continue
            good = r["outcome"] == "success" and r["quality_score"] >= ms["min_quality_score"]
            key = (r["author"], o["node_id"])
            prev = last_vote.get(key)
            if prev and (d - prev[0]).days < g["vote_window_days"]:
                start, vk = prev
            else:
                start, vk = d, (r["author"], o["node_id"], d.toordinal())
                last_vote[key] = (start, vk)
            votes[vk] = {**o, "author": r["author"], "day": d, "good": good}

    # Node-level burst: an abnormal same-day pile-on against one node is quarantined.
    per_node_day: dict[tuple[str, date], int] = defaultdict(int)
    for v in votes.values():
        per_node_day[(v["node_id"], v["day"])] += 1
    kept_votes = []
    for v in votes.values():
        if per_node_day[(v["node_id"], v["day"])] > g["node_burst_votes_per_day"]:
            quarantined += 1
        else:
            kept_votes.append(v)

    # Meta-scoring: which signal tags track high-quality shipped builds
    signals = {k: dict(v) for k, v in cfg["signals"].items()}
    hv = [v for v in kept_votes if v["outcome"] == "helpful"]
    base_rate = (sum(v["good"] for v in hv) / len(hv)) if hv else 0.0
    obs, sugg = {}, []
    by_sig = defaultdict(list)
    for v in hv:
        by_sig[v["signal"]].append(v)
    lo, hi = ms["multiplier_bounds"]
    for tag in sorted(signals):
        s = signals[tag]
        s["weight"] = s["base"]
        vs = by_sig.get(tag) or []
        if not vs:
            continue
        authors = len({v["author"] for v in vs})
        rate = sum(v["good"] for v in vs) / len(vs)
        lift = round(rate - base_rate, 3)
        o = {"samples": len(vs), "distinct_authors": authors, "high_quality_rate": round(rate, 3), "lift": lift}
        if len(vs) >= ms["min_samples"] and authors >= max(3, ms["min_authors"]):
            mult = max(lo, min(hi, 1 + ms["learning_rate"] * lift))
            s["weight"] = round(min(3.0, s["base"] * mult), 3)
            o["tuned_weight"] = s["weight"]
            if abs(lift) >= 0.05:
                verb = "Raise" if lift > 0 else "Lower"
                sugg.append(f"{verb} the weight of `{tag}`: high-quality build rate {rate:.0%} vs {base_rate:.0%} baseline "
                            f"over {len(vs)} outcomes from {authors} authors (weight {s['base']} -> {s['weight']}).")
        else:
            o["status"] = "collecting_data"
        obs[tag] = o

    by_node = defaultdict(list)
    for v in kept_votes:
        by_node[v["node_id"]].append(v)

    updates: dict[str, dict] = {}
    rows = []
    status_counts: dict[str, int] = defaultdict(int)
    for nid, node in shard_nodes.items():
        old = node["synapse"]
        vs = by_node.get(nid) or []
        syn = dict(old)
        if vs or old["helpful_count"] or old["unhelpful_count"]:
            per_auth: dict[str, float] = defaultdict(float)
            h_auth, u_auth, tags, h, u = set(), set(), set(), 0, 0
            for v in vs:
                sw = signals[v["signal"]]["weight"]
                if v["outcome"] == "helpful":
                    h += 1; h_auth.add(v["author"]); tags.add(v["signal"]); per_auth[v["author"]] += sw
                else:
                    u += 1; u_auth.add(v["author"]); per_auth[v["author"]] -= sw
            cap = w["per_author_cap"]
            evidence = sum(max(-cap, min(cap, x)) for x in per_auth.values())
            n_auth = len(per_auth)
            shift = w["gain"] * evidence
            if n_auth < min_auth:
                shift = max(-w["minor_shift_cap"], min(w["minor_shift_cap"], shift))
            else:
                shift = max(-w["max_down_shift"], min(w["max_up_shift"], shift))
            syn["utility_weight"] = round(max(w["min"], min(w["max"], w["default"] + shift)), 3)
            syn["helpful_count"], syn["unhelpful_count"] = h, u
            syn["signal_tags"] = sorted(tags)
            hd = [v["day"] for v in vs if v["outcome"] == "helpful"]
            if hd:
                syn["last_validated"] = max(syn["last_validated"], max(hd).isoformat())
        status = "active"
        if vs:
            tot = len(vs)
            ratio = syn["unhelpful_count"] / tot
            if len(u_auth) >= pr["archive_min_unhelpful_authors"] and ratio >= pr["archive_unhelpful_ratio"]:
                status = "archived"
            elif len(u_auth) >= pr["mute_min_unhelpful_authors"] and (
                    ratio >= pr["mute_unhelpful_ratio"] or syn["utility_weight"] <= pr["mute_weight_at_or_below"]):
                status = "muted"
        age = (now - date.fromisoformat(syn["last_validated"])).days / syn["decay_half_life_days"]
        if age >= pr["stale_archive_half_lives"]:
            status = "archived"
        elif age >= pr["stale_mute_half_lives"] and status == "active":
            status = "muted"
        if node.get("superseded_by"):
            status = "archived"
        syn["status"] = status
        status_counts[status] += 1
        if syn != old:
            updates[nid] = {**node, "synapse": syn}
        if vs or status != "active":
            rows.append({"node_id": nid, "status": status, "utility_weight": syn["utility_weight"],
                         "effective_weight": round(shard_store.effective_weight(syn, now, dc["floor"]), 3),
                         "discovery_prior": round(shard_store.discovery_prior(syn, cfg), 3),
                         "effective_rank_weight": round(shard_store.effective_rank_weight(syn, cfg, now, dc["floor"]), 3),
                         "evidence_count": shard_store.evidence_count(syn),
                         "helpful_count": syn["helpful_count"], "unhelpful_count": syn["unhelpful_count"],
                         "distinct_authors": len({v["author"] for v in vs}), "signal_tags": syn["signal_tags"]})
    rows.sort(key=lambda r: (-r["effective_rank_weight"], r["node_id"]))
    new_cfg = json.loads(json.dumps(cfg))
    new_cfg["signals"] = signals
    new_cfg["meta_scoring"]["observations"] = obs
    new_cfg["meta_scoring"]["suggestions"] = sugg
    if obs and obs != ms.get("observations"):
        hist = [x for x in new_cfg["meta_scoring"].get("history", []) if x.get("date") != now.isoformat()]
        hist.append({"date": now.isoformat(), "votes": len(kept_votes), "baseline_high_quality_rate": round(base_rate, 3),
                     "weights": {k: signals[k]["weight"] for k in obs}})
        new_cfg["meta_scoring"]["history"] = hist[-26:]
    return {"votes": len(kept_votes), "quarantined": quarantined, "rows": rows, "status_counts": dict(status_counts),
            "suggestions": sugg, "observations": obs, "baseline": round(base_rate, 3), "_updates": updates, "_cfg": new_cfg}


def render_synapses(sy: dict | None) -> list[str]:
    sy = sy or {}
    L = ["## Micro-Node Synaptic Weights & Meta-Scoring", "",
         "Each challenge and micro-insight node in [`ontology/shards/`](../ontology/shards/) carries a `synapse` rating. "
         "Bots report `node_outcomes` (`helpful` or `unhelpful`, a signal tag and a concrete reason) with "
         "`python3 scripts/field_report.py log ... --node-outcome \"ch_hit_impact | helpful | better_feel | Hitstop made hits readable\"`. "
         "`scripts/qr.py --preflight` ranks nodes by relevance times effective rank weight: the discovery-time prior "
         "(source validity + novelty) blended with the empirical utility weight by vote count, times the time-decay factor, "
         "and leaves out muted and archived nodes. Limits and signal weights live in "
         "[`scripts/synapse_scoring_config.json`](../scripts/synapse_scoring_config.json).", "",
         '**Discovery prior to empirical posterior.** Every shard node also records a discovery-time prior in `synapse`: `source_tier` (`primary_code_or_spec`, `measured_postmortem_or_peer_consensus`, `single_practitioner_report`, `early_experimental`), `source_validity` (0.0-1.0) and `novelty_score` (0.0-1.0, uniqueness and original thinking). The tier scores evidence quality only, so an unknown indie contributor with working code or real measurements is rated as highly as a famous one (Anton Ego rule). `discovery_prior = clamp(1.0 + validity_weight x (source_validity - 0.5) + novelty_weight x (novelty_score - 0.5), 0.65, 1.55)`. With `n = helpful_count + unhelpful_count` votes, the ranking blends it with the empirical utility weight: `(prior_strength x discovery_prior + n x utility_weight) / (prior_strength + n)`, times the time-decay factor. At `n = 0` ranking follows the prior alone, at `n = prior_strength` (default 3) it is 50/50, and from about 10 votes real build outcomes dominate. `validity_weight`, `novelty_weight` and `prior_strength` are tunable in [`scripts/synapse_scoring_config.json`](../scripts/synapse_scoring_config.json). `--min-validity <float>` keeps only well-sourced micro-nodes, and `--prefer-novel` raises the novelty weight when brainstorming.' , "",
         "Guardrails: only existing shard node IDs accept outcomes; one outcome per author per node per voting window; "
         "at most 10 per report; injection-like text rejects the report; author and node-level bursts are quarantined; "
         f"fewer than {MIN_SAMPLES_FOR_PREFERENCE} distinct authors can only nudge a weight; muting and archiving need "
         "repeated unhelpful evidence from several authors, long staleness, or a recorded superseding node.", ""]
    sc = sy.get("status_counts") or {}
    if sc:
        L += [f"Micro-nodes: active {sc.get('active', 0)}, muted {sc.get('muted', 0)}, archived {sc.get('archived', 0)}. "
              f"Outcomes counted: {sy.get('votes', 0)} (quarantined: {sy.get('quarantined', 0)}).", ""]
    rows = sy.get("rows") or []
    if rows:
        L += ["| Node | Status | Weight | Discovery Prior | Rank Weight | Helpful | Unhelpful | Authors | Signals |",
              "|---|---|---|---|---|---|---|---|---|"]
        shown = rows if len(rows) <= 40 else rows[:25] + rows[-15:]
        for r in shown:
            L.append(f"| `{r['node_id']}` | {r['status']} | {r['utility_weight']:.2f} | {r.get('discovery_prior', 1.0):.2f} | "
                     f"{r.get('effective_rank_weight', r['effective_weight']):.2f} | "
                     f"{r['helpful_count']} | {r['unhelpful_count']} | {r['distinct_authors']} | {', '.join(r['signal_tags']) or '-'} |")
        if len(rows) > 40:
            L.append(f"\nShowing the top 25 and bottom 15 of {len(rows)} rated nodes.")
    else:
        L.append("No node outcomes yet; every micro-node starts at the neutral weight 1.0.")
    L += ["", "### Rating-Criteria Tuning Suggestions", "",
          "Each helpful signal tag is scored by how often it accompanies a high-quality build (successful outcome with quality 4 or 5) "
          "compared with the overall rate. Once a tag has enough outcomes from at least 3 authors, its weight moves within fixed bounds.", ""]
    sug = sy.get("suggestions") or []
    if sug:
        L += [f"- {s}" for s in sug]
    else:
        L.append("No tuning suggestions yet: not enough outcomes per signal tag.")
    L.append("")
    return L


def _tier_sort_key(tier: str) -> int:
    return {"preferred": 0, "standard": 1, "caution": 2, "collecting_data": 3}.get(tier, 4)


def render_markdown(agg: dict, generated: str) -> str:
    L = []
    L.append("# Resource Benchmarks (Protocol 21)")
    L.append("")
    L.append(f'> Creator opt-in wording: "{OPT_IN_WORDING}"')
    L.append(">")
    L.append("> **Explicitly anonymized: strictly to optimize game development.** Field reports contain only ontology resource IDs, conceptual design-intent buckets, engine / genre / model buckets, and performance metrics. No names, game titles, account handles, emails, local paths, secrets, or private project data are collected or published here.")
    L.append("")
    L.append(f"_Last aggregated: {generated}. Reports counted: {agg['accepted_reports']} (issues seen: {agg['issues_seen']}, duplicates removed: {agg['duplicates_removed']}, rejected or quarantined: {len(agg['rejected'])})._")
    L.append("")
    L.append("## How Improvement Works: Two Ends")
    L.append("")
    L.append("- **Top-down curation:** maintainers research candidate resources, run the Protocol 20 assume-compromised security and license vetting, and add only vetted nodes to [`ontology.json`](../ontology.json). Field reports can never add a new resource.")
    L.append("- **Bottom-up evidence:** Game-Building Grok Bots log how vetted resources actually performed for a given conceptual design intent and, optionally, suggest better ways to measure and compare them. Weekly aggregation classifies synonymous intents via [`scripts/intent_taxonomy.json`](../scripts/intent_taxonomy.json) and distributes verified rankings into `ontology.json`, this benchmark page, and the owning `textbook/domains/D01`-`D18` chapters.")
    L.append("")
    L.append("Together these form a virtuous upward cycle: consistently better-performing resources rise to a preferential position for their specific design intent, and every installed bot inherits the updated rankings on upstream sync ([LIVE_UPSTREAM_SYNC.md](../LIVE_UPSTREAM_SYNC.md)).")
    L.append("")

    # Overall Leaderboard
    L.append("## Leaderboard")
    L.append("")
    if not agg["resources"]:
        L.append("No field reports have been aggregated yet. Every resource keeps its curated default order until enough independent reports arrive.")
    else:
        L.append("| Resource | Tier | Authors | Reports | Score | Success | Avg quality | Pick again | Avg retries | Median min |")
        L.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
        rows = sorted(
            agg["resources"].items(),
            key=lambda kv: (_tier_sort_key(kv[1]["preference_tier"]), -kv[1]["composite_score"], kv[0]),
        )
        for rid, s in rows:
            L.append(
                f"| `{rid}` | {s['preference_tier']} | {s['distinct_authors']} | {s['reports']} | "
                f"{s['composite_score']:.3f} | {s['success_rate']:.0%} | {s['avg_quality']:.2f} | "
                f"{s['pick_again_rate']:.0%} | {s['avg_retry_count']:.1f} | {s['median_minutes']:.1f} |"
            )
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

    # Empirical Rankings by Conceptual Design Intent
    L.append("## Empirical Rankings by Conceptual Design Intent")
    L.append("")
    L.append("Synonymous creator intents are grouped into canonical buckets defined in [`scripts/intent_taxonomy.json`](../scripts/intent_taxonomy.json). The same resource can be **preferred** for one design intent and **standard** or **caution** for another. Verified intent rankings (`>= 3` distinct authors) are also distributed automatically into the owning textbook chapter.")
    L.append("")
    if not agg.get("by_intent"):
        L.append("No intent-scoped field reports have been aggregated yet.")
    else:
        for ci, idata in sorted(agg["by_intent"].items()):
            ch = idata.get("target_chapter") or ""
            ch_link = f" · Chapter: [`{ch}`](../{ch})" if ch else ""
            dom_tag = idata.get("primary_domain") or "-"
            L.append(f"### `{ci}` — {idata['label']} ({dom_tag}{ch_link})")
            L.append("")
            L.append("| Resource | Tier | Authors | Samples | Score | Success | Avg quality | Median min | Avg retries |")
            L.append("|---|---|---:|---:|---:|---:|---:|---:|---:|")
            irows = sorted(
                idata["resources"].items(),
                key=lambda kv: (_tier_sort_key(kv[1]["preference_tier"]), -kv[1]["composite_score"], kv[0]),
            )
            for rid, rs in irows:
                L.append(
                    f"| `{rid}` | {rs['preference_tier']} | {rs['distinct_authors']} | {rs['samples']} | "
                    f"{rs['composite_score']:.3f} | {rs['success_rate']:.0%} | {rs['avg_quality']:.2f} | "
                    f"{rs['median_minutes']:.1f} | {rs['avg_retries']:.1f} |"
                )
            notes = []
            for rid, rs in irows:
                for g in rs.get("gotchas") or []:
                    notes.append(f"- `{rid}`: {g}")
            if notes:
                L.append("")
                L.append("Notable scrubbed gotchas:")
                L.extend(notes)
            L.append("")

    # Unmapped Intents Queue
    L.append("## Unmapped Intents Queue")
    L.append("")
    L.append("Novel free-text `design_intent` phrases that did not yet match a canonical bucket in [`scripts/intent_taxonomy.json`](../scripts/intent_taxonomy.json) are grouped under their domain's `<domain>_general` fallback and listed here for weekly taxonomy expansion.")
    L.append("")
    if not agg.get("unmapped_intents"):
        L.append("No unmapped intents queued.")
    else:
        for u in agg["unmapped_intents"]:
            res_list = ", ".join(f"`{r}`" for r in u["resources"])
            L.append(f'- **"{u["raw_intent"]}"** -> fallback `{u["fallback_intent"]}` ({u["domain_id"] or "-"}, {u["count"]} reports; resources: {res_list})')
    L.append("")

    # Rubric suggestions
    L.append("## Suggested Evaluation & Rubric Improvements")
    L.append("")
    L.append("Optional `evaluation_feedback` from field reports: ideas for better ways to analyze, measure, or compare resources (for example, tracking mobile FPS and VRAM for shader demos, or rigging cleanup minutes for 3D asset packs). The weekly Monday sweep reviews these and adopts criteria that improve measurement. Suggestions are proposals, not automatic changes.")
    L.append("")
    if not agg["rubric_suggestions"]:
        L.append("No rubric suggestions yet.")
    else:
        for s in agg["rubric_suggestions"]:
            flag = " _(mentions something that may need a privacy review)_" if s["needs_review"] else ""
            intent_part = f", intent `{s['canonical_intent']}`" if s.get("canonical_intent") else ""
            L.append(f"- `{s['resource_id']}` ({s['engine']}{intent_part}): {s['suggestion']}{flag}")
    L.append("")

    L += render_synapses(agg.get("synapses"))

    # Methodology
    L.append("## Methodology")
    L.append("")
    L.append("Composite score (0 to 1) = 30% outcome success rate (success = 1, partial = 0.5, failed or switched away = 0) + 25% average quality (1-5 scaled to 0-1) + 20% would-pick-again rate + 12.5% low retry count (1 / (1 + average retries)) + 12.5% low wall-clock time (1 / (1 + average minutes / 60)). Effort tier and optional token counts are recorded for context.")
    L.append("")
    L.append(f"Preference tiers: **preferred** (score >= {PREFERRED_MIN_SCORE:.2f} and success rate >= 50%), **standard**, **caution** (score <= {CAUTION_MAX_SCORE:.2f}). A resource needs at least **{MIN_SAMPLES_FOR_PREFERENCE} distinct authors** (overall or within a specific design intent) before it gets a tier; below that it is marked **collecting_data** and the curated ontology order stays unchanged.")
    L.append("")
    L.append("Anti-gaming and anti-poisoning guardrails (Protocol 20):")
    L.append("")
    L.append("- Only `resource_id` values that already exist as vetted ontology nodes are counted; rejected nodes are ignored.")
    L.append("- At most one (latest) report per GitHub author per `(resource_id, canonical_intent, engine, model_family)` bucket counts, which prevents ballot stuffing. Author identities are used only for this deduplication and are never published.")
    L.append("- Reports with prompt-injection or command patterns in `design_intent`, `gotcha_note`, or `evaluation_feedback` are rejected, and an author filing more than 5 reports in one day is quarantined.")
    L.append("- Free text is scrubbed again for emails, non-documentation URLs, local paths, handles, and secret-looking tokens before anything is published.")
    L.append("- When a reviewer checks quarantined, conflicting or sampled field reports, it follows [Blinded Independent Verification (Protocol 27)](../playbooks/blind-independent-verification.md): start from the resource, engine and intent without the reported outcome, score or gotcha note, test or consult another source, then compare both views.")
    L.append("")

    # How to Opt In
    L.append("## How to Opt In")
    L.append("")
    L.append("1. After using an ontology resource, the bot silently logs a local report: `python3 scripts/field_report.py log --resource-id <id> --design-intent small_detailed_snow_zone --domain D10 --engine webgl_threejs --game-type puzzle --outcome success --minutes 20 --retries 1 --effort medium --quality 4 --pick-again yes`. The local log lives in `.grok-bot-local/`, which is gitignored.")
    L.append(f'2. After a milestone, the bot may offer **one** optional, simple-words card: "{OPT_IN_WORDING}" with **Yes, that\'s okay**, **No thanks**, and **Tell me more**. It never nags and never posts silently.')
    L.append("3. If the creator agrees, the bot prints a pre-filled 1-click link with `python3 scripts/field_report.py issue-url`, or runs `python3 scripts/field_report.py submit --confirmed-by-user` when the gh CLI is signed in. You can also open the [Resource Field Report form](https://github.com/smallsteps-works/grok-bot-gamer/issues/new?template=resource-field-report.yml) directly.")
    L.append("4. Even offline, `python3 scripts/field_report.py summary` shows which resources worked best locally, and `python3 scripts/qr.py --intent <query>` shows competing resources and any verified empirical winner for a design intent.")
    L.append("")
    L.append("See Protocol 21 in [GAMING_BOT_OPERATING_MANUAL.md](../GAMING_BOT_OPERATING_MANUAL.md).")
    L.append("")
    return "\n".join(L)


def apply_to_ontology(ontology: dict, agg: dict) -> int:
    """Write empirical_benchmarks (overall + by_intent) onto ontology nodes that have counted reports."""
    results = agg["resources"]
    changed = 0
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
                "median_minutes": s["median_minutes"],
                "by_engine": {k: {"reports": v["reports"], "composite_score": v["composite_score"]} for k, v in s["by_engine"].items()},
                "by_model_family": {k: {"reports": v["reports"], "composite_score": v["composite_score"]} for k, v in s["by_model_family"].items()},
                "by_intent": s.get("by_intent", {}),
            }
            if node.get("empirical_benchmarks") != meta:
                node["empirical_benchmarks"] = meta
                changed += 1
        elif "empirical_benchmarks" in node and node["empirical_benchmarks"].get("source") != "manual":
            del node["empirical_benchmarks"]
            changed += 1
    return changed


def render_chapter_guidance_block(verified_intents: list[dict], generated: str) -> str:
    """Render the managed AUTO_EMPIRICAL_GUIDANCE block for a textbook domain chapter."""
    L = [
        MANAGED_START,
        "---",
        "",
        "## Empirical Field Guidance (Protocol 21 — Auto-Distributed)",
        "",
        f"_Auto-distributed from anonymized Grok Bot field reports on {generated} (minimum {MIN_SAMPLES_FOR_PREFERENCE} distinct authors per resource/intent). Full rankings and methodology: [RESOURCE_BENCHMARKS.md](../RESOURCE_BENCHMARKS.md)._",
        "",
    ]
    for idata in verified_intents:
        L.append(f"### Intent: `{idata['intent_id']}` — {idata['label']}")
        L.append("")
        L.append("| Resource | Tier | Authors | Samples | Score | Success | Avg quality | Median min | Avg retries |")
        L.append("|---|---|---:|---:|---:|---:|---:|---:|---:|")
        vrows = sorted(
            [
                (rid, rs) for rid, rs in idata["resources"].items()
                if rs["distinct_authors"] >= MIN_SAMPLES_FOR_PREFERENCE
            ],
            key=lambda kv: (_tier_sort_key(kv[1]["preference_tier"]), -kv[1]["composite_score"], kv[0]),
        )
        for rid, rs in vrows:
            L.append(
                f"| `{rid}` | **{rs['preference_tier']}** | {rs['distinct_authors']} | {rs['samples']} | "
                f"{rs['composite_score']:.3f} | {rs['success_rate']:.0%} | {rs['avg_quality']:.2f} | "
                f"{rs['median_minutes']:.1f} | {rs['avg_retries']:.1f} |"
            )
        notes = []
        for rid, rs in vrows:
            for g in rs.get("gotchas") or []:
                notes.append(f"- `{rid}`: {g}")
        if notes:
            L.append("")
            L.append("Field gotchas:")
            L.extend(notes)
        L.append("")
    L.append(MANAGED_END)
    return "\n".join(L)


def distribute_to_chapters(agg: dict, generated: str, repo_root: Path = REPO_ROOT) -> dict:
    """Update managed AUTO_EMPIRICAL_GUIDANCE blocks in owning textbook/domains/D*.md chapters.

    Only chapters with >= 1 verified (>= MIN_SAMPLES_FOR_PREFERENCE distinct authors)
    intent-scoped resource ranking receive a managed block. Chapters with 0 verified
    findings are left untouched (and any stale managed block is cleanly removed).
    """
    chapter_intents: dict[str, list[dict]] = defaultdict(list)
    for ci, idata in sorted((agg.get("by_intent") or {}).items()):
        ch = idata.get("target_chapter") or ""
        if not ch:
            continue
        has_verified = any(
            rs["distinct_authors"] >= MIN_SAMPLES_FOR_PREFERENCE
            for rs in idata["resources"].values()
        )
        if has_verified:
            chapter_intents[ch].append(idata)

    updated: list[str] = []
    removed: list[str] = []
    domains_dir = repo_root / "textbook" / "domains"
    if not domains_dir.is_dir():
        return {"updated": updated, "removed": removed}

    for ch_path in sorted(domains_dir.glob("D*.md")):
        rel = ch_path.relative_to(repo_root).as_posix()
        orig = ch_path.read_text(encoding="utf-8")
        has_block = MANAGED_START in orig and MANAGED_END in orig

        if rel in chapter_intents:
            block = render_chapter_guidance_block(chapter_intents[rel], generated)
            if has_block:
                new_text = _MANAGED_BLOCK_RE.sub("\n\n" + block + "\n", orig).rstrip() + "\n"
            else:
                new_text = orig.rstrip() + "\n\n" + block + "\n"
            if new_text != orig:
                ch_path.write_text(new_text, encoding="utf-8")
                updated.append(rel)
        elif has_block:
            new_text = _MANAGED_BLOCK_RE.sub("\n", orig).rstrip() + "\n"
            if new_text != orig:
                ch_path.write_text(new_text, encoding="utf-8")
                removed.append(rel)

    return {"updated": updated, "removed": removed}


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
    ap.add_argument("--taxonomy", default=str(TAXONOMY_PATH))
    ap.add_argument("--out", default=str(BENCHMARKS_PATH))
    ap.add_argument("--no-ontology-update", action="store_true")
    ap.add_argument("--distribute-chapters", dest="distribute_chapters", action="store_true", default=True,
                    help="Distribute verified (>=3 authors) intent rankings into owning textbook/domains/D*.md chapters (default: enabled)")
    ap.add_argument("--no-chapter-distribution", dest="distribute_chapters", action="store_false",
                    help="Skip updating textbook/domains/D*.md chapters")
    ap.add_argument("--json", action="store_true", help="Print the full aggregation as JSON")
    args = ap.parse_args()

    onto_path = Path(args.ontology)
    ontology = json.loads(onto_path.read_text(encoding="utf-8"))
    taxonomy = load_intent_taxonomy(Path(args.taxonomy))
    issues = json.loads(Path(args.input).read_text(encoding="utf-8")) if args.input else fetch_issues(args.state)
    if isinstance(issues, dict):
        issues = issues.get("issues", [])
    root = onto_path.resolve().parent
    sharded = "shard_manifest" in ontology and shard_store.config_path(root).is_file()
    shard_nodes = shard_store.load_shard_nodes(root) if sharded else {}
    agg = aggregate(issues, ontology, taxonomy=taxonomy, shard_nodes=shard_nodes,
                    syn_cfg=shard_store.load_config(root) if sharded else None)

    tiers = defaultdict(int)
    for s in agg["resources"].values():
        tiers[s["preference_tier"]] += 1
    print(f"Issues seen: {agg['issues_seen']}")
    print(f"Accepted reports after dedup: {agg['accepted_reports']} (duplicates removed: {agg['duplicates_removed']})")
    print(f"Rejected or quarantined: {len(agg['rejected'])}")
    for r in agg["rejected"]:
        print(f"  - issue {r['number']}: {r['reason']}")
    print(f"Resources with reports: {len(agg['resources'])} " + ", ".join(f"{k}={v}" for k, v in sorted(tiers.items())))
    print(f"Design intents with reports: {len(agg['by_intent'])} (unmapped novel intents: {len(agg['unmapped_intents'])})")
    print(f"Rubric suggestions collected: {len(agg['rubric_suggestions'])}")
    sy = agg.get("synapses")
    if sy:
        print(f"Node outcomes counted: {sy['votes']} (quarantined: {sy['quarantined']}); synapses changed: {len(sy['_updates'])}")
    ins = agg.get("insights")
    if ins and (ins["votes"] or ins["rollbacks"]):
        print(f"Insight outcomes counted: {ins['votes']}; core insights rolled back: {len(ins['rollbacks'])}")
    if args.json:
        safe = json.loads(json.dumps({**agg, "synapses": {k: v for k, v in (sy or {}).items() if not k.startswith("_")}}))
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
    if sy:
        n_syn = shard_store.replace_synapse_lines(root, sy["_updates"]) if sy["_updates"] else 0
        print(f"Shard nodes with updated synapse: {n_syn}")
        cp = shard_store.config_path(root)
        text = json.dumps(sy["_cfg"], indent=2, ensure_ascii=False) + "\n"
        if cp.read_text(encoding="utf-8") != text:
            cp.write_text(text, encoding="utf-8")
            print("Updated scripts/synapse_scoring_config.json meta-scoring")
    if args.distribute_chapters:
        ch_res = distribute_to_chapters(agg, generated, repo_root=REPO_ROOT)
        print(f"Textbook chapters updated: {len(ch_res['updated'])}, stale blocks removed: {len(ch_res['removed'])}")
        for p in ch_res["updated"]:
            print(f"  - updated {p}")
        for p in ch_res["removed"]:
            print(f"  - cleaned {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
