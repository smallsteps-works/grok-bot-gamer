#!/usr/bin/env python3
"""Protocol 25 feedback: reuse Protocol 21 synaptic ratings for traces, transferred insights and core insights.

Maintainer commands (write through a reviewed pull request):
  python3 scripts/insight_feedback.py review [--domain D05] [--limit 10]
  python3 scripts/insight_feedback.py restate NODE --target node|trace --statement TEXT --reason TEXT
  python3 scripts/insight_feedback.py rollback NODE --target node|trace --to-version 1 --reason TEXT
"""
from __future__ import annotations

import argparse
import copy
import json
import math
import statistics
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shard_store as ss  # noqa: E402

INSIGHT_LABEL = "Insight outcomes (optional)"
LEARNED = ("rating", "promotion", "feedback")
VERIFIED_SIGNALS = ("shipping_verified", "prevented_bug")
MIN_CREATORS = 3
MIN_TRIALS = 5
TIE_BAND = 0.05


def _iso(v) -> bool:
    try:
        return isinstance(v, str) and len(v) == 10 and date.fromisoformat(v).isoformat() == v
    except ValueError:
        return False


def safe_text(v, where: str) -> list[str]:
    import field_report as fr
    if not isinstance(v, str) or not v.strip() or len(v) > 1500:
        return [f"{where} must be a non-empty string of at most 1500 characters"]
    errs = []
    if fr.residual_private_data(v):
        errs.append(f"{where} contains private data, a local path or a non-documentation URL; scrub it before submitting")
    if fr.find_injection(v):
        errs.append(f"{where} contains instruction-like or injection text")
    return errs


def validate_learned(obj: dict, where: str, cfg: dict) -> list[str]:
    errs = []
    if "rating" in obj:
        errs += [f"{where}.rating: {e}" for e in ss.validate_synapse(obj["rating"], cfg)]
    if "feedback" in obj:
        fb = obj["feedback"]
        if not isinstance(fb, list) or len(fb) > 5:
            errs.append(f"{where}.feedback must be a list of at most 5 anonymized notes")
        else:
            for i, x in enumerate(fb):
                errs += safe_text(x, f"{where}.feedback[{i}]")
    if "promotion" in obj:
        p = obj["promotion"]
        keys = {"status", "distinct_authors", "trials", "unhelpful_authors", "verified_helpful", "verified_authors"}
        if not isinstance(p, dict) or set(p) != keys:
            errs.append(f"{where}.promotion must contain exactly {sorted(keys)}")
        else:
            if p["status"] not in ("collecting_data", "standard", "promoted", "caution"):
                errs.append(f"{where}.promotion.status invalid")
            bad = [k for k in keys - {"status"} if not ss._is_int(p[k]) or p[k] < 0]
            if bad:
                errs.append(f"{where}.promotion counts must be non-negative integers")
            elif p["status"] == "promoted" and not (
                    p["distinct_authors"] >= MIN_CREATORS and p["trials"] >= MIN_TRIALS
                    and p["verified_helpful"] >= MIN_TRIALS and p["verified_authors"] >= MIN_CREATORS):
                errs.append(f"{where}.promotion needs at least {MIN_CREATORS} creators and {MIN_TRIALS} verified helpful trials")
    return errs


def validate_core(core, where: str, cfg: dict) -> list[str]:
    if not isinstance(core, dict) or set(core) != {"current", "versions"}:
        return [f"{where} must contain exactly current and versions"]
    vs = core["versions"]
    if not isinstance(vs, list) or not vs:
        return [f"{where}.versions must be a non-empty list"]
    errs = []
    previous_date = ""
    for i, v in enumerate(vs, 1):
        w = f"{where}.versions[{i - 1}]"
        if not isinstance(v, dict):
            errs.append(f"{w} must be an object")
            continue
        required = {"version", "statement", "date", "reason", "kind"}
        if v.get("kind") == "rollback":
            required.add("restored_from")
        missing = required - set(v)
        extra = set(v) - required - set(LEARNED)
        if missing or extra:
            errs.append(f"{w} invalid fields (missing {sorted(missing)}, unknown {sorted(extra)})")
            continue
        if not ss._is_int(v["version"]) or v["version"] != i:
            errs.append(f"{w}.version must be {i}")
        errs += safe_text(v["statement"], f"{w}.statement")
        errs += safe_text(v["reason"], f"{w}.reason")
        if not _iso(v["date"]) or v["date"] < previous_date:
            errs.append(f"{w}.date must be an ISO date no earlier than the previous version")
        else:
            previous_date = v["date"]
        kind = v["kind"]
        if kind not in ("initial", "reformulation", "rollback") or (kind == "initial") != (i == 1):
            errs.append(f"{w}.kind must be initial for version 1, then reformulation or rollback")
        if kind == "rollback":
            src = v["restored_from"]
            earlier = vs[src - 1] if ss._is_int(src) and 1 <= src < i else None
            if not isinstance(earlier, dict) or earlier.get("statement") != v["statement"]:
                errs.append(f"{w}.restored_from must name an earlier version with the same statement")
        errs += validate_learned(v, w, cfg)
    if not ss._is_int(core["current"]) or core["current"] != len(vs):
        errs.append(f"{where}.current must point to the latest appended version")
    return errs


def validate_extensions(node: dict, cfg: dict) -> list[str]:
    errs = []
    if "core_insight" in node:
        errs += validate_core(node["core_insight"], "core_insight", cfg)
    tr = node.get("insight_trace")
    if isinstance(tr, dict):
        errs += validate_learned(tr, "insight_trace", cfg)
        if "core_insight" in tr:
            errs += validate_core(tr["core_insight"], "insight_trace.core_insight", cfg)
        if isinstance(tr.get("hops"), list):
            for i, h in enumerate(tr["hops"]):
                if isinstance(h, dict):
                    errs += validate_learned(h, f"insight_trace.hops[{i}]", cfg)
    return errs


def current_core(core) -> dict | None:
    if not isinstance(core, dict):
        return None
    vs = core.get("versions") or []
    c = core.get("current")
    return vs[c - 1] if ss._is_int(c) and 1 <= c <= len(vs) else None


def reset_learned(node: dict) -> dict:
    """New submissions cannot carry their own votes; only weekly aggregation assigns them."""
    node = copy.deepcopy(node)

    def clear(obj):
        if isinstance(obj, dict):
            for k in LEARNED:
                obj.pop(k, None)

    def clear_core(core):
        if isinstance(core, dict) and isinstance(core.get("versions"), list):
            for v in core["versions"]:
                clear(v)

    clear_core(node.get("core_insight"))
    tr = node.get("insight_trace")
    if isinstance(tr, dict):
        clear(tr)
        clear_core(tr.get("core_insight"))
        if isinstance(tr.get("hops"), list):
            for h in tr["hops"]:
                clear(h)
    return node


def targets(node: dict) -> dict[str, dict]:
    """All separately ratable objects inside one node."""
    out: dict[str, dict] = {}

    def versions(prefix, core):
        if isinstance(core, dict):
            for v in core.get("versions") or []:
                out[f"{prefix}:{v['version']}"] = v

    versions("core", node.get("core_insight"))
    tr = node.get("insight_trace")
    if isinstance(tr, dict):
        out["trace"] = tr
        for h in tr.get("hops") or []:
            out[f"hop:{h['node_id']}"] = h
        versions("trace_core", tr.get("core_insight"))
    return out


def format_outcomes(items) -> str:
    return "\n".join(
        f"{o['node_id']} | {o['target']} | {o['outcome']} | {o['signal']} | {o['reason']}" for o in items or []
    )


def validate_outcomes(raw, shards: dict[str, dict], signals: dict, limit: int = 10) -> tuple[list[dict], list[str], list[str]]:
    import field_report as fr
    if raw is None or raw == "" or raw == []:
        return [], [], []
    if not isinstance(raw, (str, list)):
        return [], ["insight_outcomes must be a list or text"], []
    items = raw if isinstance(raw, list) else [line for line in raw.splitlines() if line.strip()]
    if len(items) > limit:
        return [], [f"insight_outcomes allows at most {limit} entries per report"], []
    out, errs, notes, seen = [], [], [], set()
    required = {"node_id", "target", "outcome", "signal", "reason"}
    for item in items:
        if isinstance(item, dict):
            if set(item) != required or not all(isinstance(item[k], str) for k in required):
                errs.append("insight_outcomes entry needs node_id, target, outcome, signal and reason")
                continue
            o = {k: item[k].strip() for k in required}
        else:
            parts = [p.strip() for p in str(item).strip().replace(chr(96), "").split("|", 4)]
            if len(parts) != 5:
                errs.append("insight_outcomes lines need: node_id | target | helpful or unhelpful | signal | reason")
                continue
            o = dict(zip(("node_id", "target", "outcome", "signal", "reason"), parts))
        nid, target = o["node_id"], o["target"]
        o["outcome"], o["signal"] = o["outcome"].lower(), o["signal"].lower()
        if nid not in shards:
            errs.append(f"insight_outcomes node {nid!r} is not a vetted shard node")
            continue
        if target not in targets(shards[nid]):
            errs.append(f"insight_outcomes {nid}: unknown target {target!r}; use trace, hop:<node_id>, core:<version> or trace_core:<version>")
            continue
        if (nid, target) in seen:
            errs.append(f"insight_outcomes lists {nid} {target} more than once")
            continue
        sig = signals.get(o["signal"])
        if o["outcome"] not in fr.NODE_RESULTS or not sig or sig["polarity"] != o["outcome"]:
            errs.append(f"insight_outcomes {nid} {target}: outcome and signal do not match")
            continue
        if fr.find_injection(o["reason"]):
            errs.append(f"insight_outcomes {nid} {target}: instruction-like or injection text")
            continue
        s = fr.scrub_text(o["reason"].replace("|", "/"))
        reason = s["text"][:240]
        if len(reason) < 8:
            errs.append(f"insight_outcomes {nid} {target}: give a concrete reason")
            continue
        if s["redactions"]:
            notes.append(f"insight_outcomes {nid}: scrubbed " + ", ".join(s["redactions"]))
        notes += [f"insight_outcomes {nid}: {w}" for w in s["warnings"]]
        seen.add((nid, target))
        out.append({"node_id": nid, "target": target, "outcome": o["outcome"], "signal": o["signal"], "reason": reason})
    return out, errs, notes


def _initial(day: str) -> dict:
    return ss.default_synapse(365, day)


def _wilson_lower(successes: int, n: int) -> float:
    if n <= 0:
        return 0.0
    z = 1.959963984540054
    p = successes / n
    d = 1 + z * z / n
    return (p + z * z / (2 * n) - z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / d


def _lineage(core: dict, version: int) -> int:
    seen = set()
    while version not in seen:
        seen.add(version)
        v = core["versions"][version - 1]
        if v.get("kind") != "rollback":
            return version
        version = v["restored_from"]
    return version


def _comparison_worse(cur: dict, prev: dict) -> bool:
    """Compare independent outcome samples; roll back only on consistent evidence of decline."""
    a, b = cur["values"], prev["values"]
    if len(a) < MIN_TRIALS or len(b) < MIN_TRIALS:
        return False
    if cur["promotion"]["distinct_authors"] < MIN_CREATORS or prev["promotion"]["distinct_authors"] < MIN_CREATORS:
        return False
    delta = statistics.mean(b) - statistics.mean(a)
    if delta < TIE_BAND:
        return False
    se = math.sqrt(statistics.variance(a) / len(a) + statistics.variance(b) / len(b))
    return delta - 1.96 * se > 0


def _stats(vs: list[dict]) -> dict:
    authors = {v["author"] for v in vs}
    verified = [v for v in vs if v["outcome"] == "helpful" and v["signal"] in VERIFIED_SIGNALS
                and v["report_outcome"] == "success"]
    va = {v["author"] for v in verified}
    ua = {v["author"] for v in vs if v["outcome"] == "unhelpful"}
    n = len(vs)
    if len(authors) < MIN_CREATORS or n < MIN_TRIALS:
        status = "collecting_data"
    elif len(ua) >= MIN_CREATORS and sum(v["outcome"] == "unhelpful" for v in vs) / n >= 0.6:
        status = "caution"
    elif len(verified) >= MIN_TRIALS and len(va) >= MIN_CREATORS and _wilson_lower(len(verified), n) > 0.5:
        status = "promoted"
    else:
        status = "standard"
    feedback = []
    for v in sorted(vs, key=lambda x: x["day"], reverse=True):
        note = f"{v['outcome']}: {v['reason']}"
        if note not in feedback:
            feedback.append(note)
        if len(feedback) == 5:
            break
    return {"promotion": {"status": status, "distinct_authors": len(authors), "trials": n,
                          "unhelpful_authors": len(ua), "verified_helpful": len(verified),
                          "verified_authors": len(va)},
            "values": [1.0 if v["outcome"] == "helpful" else 0.0 for v in vs],
            "feedback": feedback}


def _previous_distinct(core: dict, version: int) -> int | None:
    own = _lineage(core, version)
    for i in range(version - 1, 0, -1):
        if _lineage(core, i) != own:
            return i
    return None


def _append_rollback(core: dict, to_version: int, reason: str, day: str) -> None:
    src = core["versions"][to_version - 1]
    day = max(day, core["versions"][-1]["date"])
    v = {"version": len(core["versions"]) + 1, "statement": src["statement"], "date": day,
         "reason": reason, "kind": "rollback", "restored_from": to_version}
    for k in LEARNED:
        if k in src:
            v[k] = copy.deepcopy(src[k])
    core["versions"].append(v)
    core["current"] = v["version"]


def aggregate(reports: list[dict], shards: dict[str, dict], cfg: dict, now=None) -> dict:
    """Recompute insight ratings from accepted reports, idempotently, with the existing synapse scorer."""
    import aggregate_field_reports as af
    now = now or ss.today()
    has_feedback = any(r.get("insight_outcomes") for r in reports)
    has_stored = any(k in t for n in shards.values() for t in targets(n).values() for k in LEARNED)
    if not has_feedback and not has_stored:
        return {"votes": 0, "rollbacks": [], "_updates": {}}

    g = cfg["gating"]
    per_author_day: dict[tuple[str, str], int] = defaultdict(int)
    for r in reports:
        per_author_day[(r["author"], r["created_at"][:10])] += (
            len(r.get("insight_outcomes") or []) + len(r.get("node_outcomes") or []))
    burst = {a for (a, _), count in per_author_day.items() if count > g["max_votes_per_author_per_day"]}

    # Map each ratable target to a synthetic node understood by the existing scorer.
    synthetic: dict[str, dict] = {}
    mapping: dict[tuple[str, str], str] = {}
    objects: dict[str, list[dict]] = defaultdict(list)
    working = {nid: copy.deepcopy(n) for nid, n in shards.items() if targets(n)}

    for nid in sorted(working):
        n = working[nid]
        canon: dict[str, str] = {}
        for core_name, core in (("core", n.get("core_insight")),
                                ("trace_core", (n.get("insight_trace") or {}).get("core_insight"))):
            if isinstance(core, dict):
                for v in core["versions"]:
                    canon[f"{core_name}:{v['version']}"] = f"{core_name}:{_lineage(core, v['version'])}"
        for t, obj in targets(n).items():
            key = (nid, canon.get(t, t))
            if key not in mapping:
                sid = f"insight_{len(set(mapping.values()))}"
                mapping[key] = sid
                first_day = obj.get("date") or min(n["synapse"]["last_validated"], now.isoformat())
                synthetic[sid] = {"id": sid, "synapse": _initial(first_day)}
            mapping[(nid, t)] = mapping[key]
            objects[mapping[key]].append(obj)

    # A restored version later in history must not make earlier votes invalid.
    votes: dict[tuple[str, str, int], dict] = {}
    windows: dict[tuple[str, str], tuple[date, tuple]] = {}
    for r in sorted(reports, key=lambda x: (x["created_at"], x["number"] or 0)):
        if r["author"] in burst or r["author"] in ("", "unknown"):
            continue
        try:
            d = date.fromisoformat((r["created_at"] or "")[:10])
        except ValueError:
            continue
        if d > now:
            continue
        for o in r.get("insight_outcomes") or []:
            sid = mapping.get((o["node_id"], o["target"]))
            if not sid:
                continue
            target_obj = targets(working[o["node_id"]])[o["target"]]
            created = target_obj.get("date")
            if created and d.isoformat() < created:
                continue
            key = (r["author"], sid)
            prev = windows.get(key)
            if prev and (d - prev[0]).days < g["vote_window_days"]:
                vk = prev[1]
            else:
                vk = (r["author"], sid, d.toordinal())
                windows[key] = (d, vk)
            votes[vk] = {**o, "sid": sid, "author": r["author"], "day": d, "report_outcome": r["outcome"]}

    pile: dict[tuple[str, date], int] = defaultdict(int)
    for v in votes.values():
        pile[(v["sid"], v["day"])] += 1
    kept = [v for v in votes.values() if pile[(v["sid"], v["day"])] <= g["node_burst_votes_per_day"]]

    # Preserve the timing of each vote, while starting decay no later than the first observation.
    for sid, syn_node in synthetic.items():
        days = [v["day"].isoformat() for v in kept if v["sid"] == sid]
        if days and min(days) < syn_node["synapse"]["last_validated"]:
            syn_node["synapse"]["last_validated"] = min(days)

    by_target: dict[str, list[dict]] = defaultdict(list)
    pseudo = []
    for i, v in enumerate(kept):
        by_target[v["sid"]].append(v)
        pseudo.append({"author": v["author"], "created_at": v["day"].isoformat(), "number": i,
                       "outcome": v["report_outcome"], "quality_score": 5 if v["report_outcome"] == "success" else 1,
                       "node_outcomes": [{"node_id": v["sid"], "outcome": v["outcome"],
                                          "signal": v["signal"], "reason": v["reason"]}]})
    scored = af.aggregate_synapses(pseudo, synthetic, cfg, now) if synthetic else {"_updates": {}}

    stats_by_object: dict[int, dict] = {}
    for sid, objs in objects.items():
        vs = by_target.get(sid) or []
        st = _stats(vs) if vs else None
        for obj in objs:
            for k in LEARNED:
                obj.pop(k, None)
            if st:
                obj["rating"] = copy.deepcopy(scored["_updates"].get(sid, synthetic[sid])["synapse"])
                obj["promotion"] = copy.deepcopy(st["promotion"])
                obj["feedback"] = list(st["feedback"])
                stats_by_object[id(obj)] = st

    rollbacks = []
    pr = cfg["pruning"]
    for nid, n in working.items():
        for name, core in (("node", n.get("core_insight")),
                           ("trace", (n.get("insight_trace") or {}).get("core_insight"))):
            cur = current_core(core)
            if not cur or cur["kind"] != "reformulation":
                continue
            st = stats_by_object.get(id(cur))
            if not st:
                continue
            previous = _previous_distinct(core, cur["version"])
            if previous is None:
                continue
            pst = stats_by_object.get(id(core["versions"][previous - 1]))
            p = st["promotion"]
            poor = p["status"] == "caution" and p["unhelpful_authors"] >= pr["mute_min_unhelpful_authors"]
            worse = bool(pst and _comparison_worse(st, pst))
            if poor or worse:
                reason = (f"Weekly review restored version {previous}: version {cur['version']} "
                          f"{'performed worse than the earlier statement' if worse else 'received mostly unhelpful feedback'}.")
                _append_rollback(core, previous, reason, now.isoformat())
                rollbacks.append({"node_id": nid, "target": name, "from": cur["version"], "to": previous})

    updates = {nid: n for nid, n in working.items() if n != shards[nid]}
    return {"votes": len(kept), "rollbacks": rollbacks, "_updates": updates}


def rating_factor(obj, cfg: dict, now: date | None = None) -> float:
    """Retrieval multiplier. Unrated objects stay neutral; community promotion needs the full gate."""
    if not isinstance(obj, dict) or not isinstance(obj.get("rating"), dict):
        return 1.0
    now = now or ss.today()
    rating = obj["rating"]
    status = (obj.get("promotion") or {}).get("status", "collecting_data")
    factor = ss.blended_weight(rating, cfg)
    half = int(rating.get("decay_half_life_days", 365))
    if int(rating.get("unhelpful_count", 0)) > int(rating.get("helpful_count", 0)):
        half = max(7, half // 2)
    decay = ss.decay_factor(rating.get("last_validated", ""), half, now, float(cfg["decay"]["floor"]))
    if status == "promoted":
        factor += 0.25
    elif factor > 1.15:
        factor = 1.15
    factor *= decay
    if rating.get("status") in ("muted", "archived") or status == "caution":
        factor = min(factor, 0.5)
    return max(0.2, min(2.5, factor))


def node_factor(node: dict, cfg: dict, now: date | None = None) -> float:
    factors = []
    tr = node.get("insight_trace")
    if isinstance(tr, dict):
        if "rating" in tr:
            factors.append(rating_factor(tr, cfg, now))
        hop = [rating_factor(h, cfg, now) for h in tr.get("hops") or [] if "rating" in h]
        if hop:
            factors.append(sum(hop) / len(hop))
        cur = current_core(tr.get("core_insight"))
        if cur and "rating" in cur:
            factors.append(rating_factor(cur, cfg, now))
    cur = current_core(node.get("core_insight"))
    if cur and "rating" in cur:
        factors.append(rating_factor(cur, cfg, now))
    return sum(factors) / len(factors) if factors else 1.0


def _write_checked(root: Path, nid: str, node: dict) -> list[str]:
    router = json.loads((root / "ontology.json").read_text(encoding="utf-8"))
    cfg = ss.load_config(root)
    errs = ss.validate_node(node, node["domain"], cfg, {s["id"] for s in router["stages"]},
                            set(router["relation_types"]), ss._intent_ids(root), root)
    if not errs:
        ss.replace_synapse_lines(root, {nid: node})
    return errs


def restate(node: dict, target: str, statement: str, reason: str, day: str | None = None) -> dict:
    node = copy.deepcopy(node)
    holder = node if target == "node" else node.get("insight_trace")
    if not isinstance(holder, dict):
        raise ValueError("node has no insight_trace")
    day = day or ss.today().isoformat()
    core = holder.get("core_insight")
    if not core:
        holder["core_insight"] = {"current": 1, "versions": [
            {"version": 1, "statement": statement, "date": day, "reason": reason, "kind": "initial"}]}
    else:
        cur = current_core(core)
        if cur and cur["statement"].strip() == statement.strip():
            raise ValueError("the proposed statement is identical to the current one")
        v = len(core["versions"]) + 1
        core["versions"].append({"version": v, "statement": statement, "date": day,
                                 "reason": reason, "kind": "reformulation"})
        core["current"] = v
    return node


def suggested_core(node: dict) -> str:
    tr = node.get("insight_trace")
    if isinstance(tr, dict):
        return tr["final"]["answer"]
    f = node.get("failure") or {}
    root = f.get("root_cause_principle") or ""
    if root and root.lower() != "not stated":
        return root
    c = node.get("challenge") or {}
    return (c.get("micro_insights") or [node.get("summary", "")])[0]


def main() -> int:
    ap = argparse.ArgumentParser(description="Review and reformulate versioned core insights (Protocol 25).")
    sp = ap.add_subparsers(dest="cmd", required=True)
    rv = sp.add_parser("review", help="List core insights for a weekly or steward review without changing anything")
    rv.add_argument("--domain", choices=ss.DOMAINS)
    rv.add_argument("--limit", type=int, default=10)
    for name in ("restate", "rollback"):
        p = sp.add_parser(name)
        p.add_argument("node")
        p.add_argument("--target", choices=("node", "trace"), default="node")
        p.add_argument("--reason", required=True)
        if name == "restate":
            p.add_argument("--statement", required=True)
        else:
            p.add_argument("--to-version", type=int, required=True)
    args = ap.parse_args()
    root = ss.REPO_ROOT
    nodes = ss.load_shard_nodes(root)
    if args.cmd == "review":
        rows = []
        for nid, n in nodes.items():
            if args.domain and n["domain"] != args.domain:
                continue
            if n["synapse"]["status"] != "active":
                continue
            for name, holder in (("node", n), ("trace", n.get("insight_trace"))):
                if not isinstance(holder, dict):
                    continue
                cur = current_core(holder.get("core_insight"))
                if cur is None and name == "node" and not n.get("insight_trace") and not args.domain:
                    if not (n["synapse"]["helpful_count"] or n["synapse"]["unhelpful_count"]):
                        continue
                feedback = (cur or {}).get("feedback", [])
                if not cur and name == "trace":
                    feedback = holder.get("feedback", [])
                priority = 0 if feedback else 1 if cur is None else 2
                rows.append((priority, (cur or {}).get("date", ""), nid, name, {
                    "node_id": nid, "target": name, "version": cur["version"] if cur else None,
                    "statement": cur["statement"] if cur else suggested_core(n),
                    "recorded": bool(cur), "feedback": feedback,
                    "promotion": ((cur or {}).get("promotion") or {}).get("status", "collecting_data")}))
        rows.sort(key=lambda x: x[:4])
        for row in rows[:max(0, args.limit)]:
            print(json.dumps(row[4], ensure_ascii=False))
        return 0
    if args.node not in nodes:
        print(f"error: unknown shard node {args.node}", file=sys.stderr)
        return 1
    try:
        if args.cmd == "restate":
            node = restate(nodes[args.node], args.target, args.statement, args.reason)
        else:
            node = copy.deepcopy(nodes[args.node])
            holder = node if args.target == "node" else node.get("insight_trace")
            core = (holder or {}).get("core_insight")
            if not core or not 1 <= args.to_version < core["current"]:
                raise ValueError("--to-version must name an earlier version")
            _append_rollback(core, args.to_version, args.reason, ss.today().isoformat())
        errs = _write_checked(root, args.node, node)
    except ValueError as exc:
        errs = [str(exc)]
    for e in errs:
        print(f"error: {e}", file=sys.stderr)
    if errs:
        return 1
    print(f"Updated {args.node} {args.target} core insight. Earlier versions are preserved.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
