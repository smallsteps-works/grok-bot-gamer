#!/usr/bin/env python3
"""Sharded micro-node storage and synaptic weighting for grok-bot-gamer.

ontology.json stays the top-level structural router. Granular challenge,
failure-mode and micro-insight nodes live one-per-line in
ontology/shards/D01.jsonl ... D18.jsonl, each carrying its own typed edges.

Usage:
  python3 scripts/shard_store.py validate
  python3 scripts/shard_store.py stats
  python3 scripts/shard_store.py append nodes.jsonl     # or - for stdin
  python3 scripts/shard_store.py supersede OLD_ID NEW_ID
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter
from datetime import date, datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DOMAINS = [f"D{i:02d}" for i in range(1, 19)]
SHARD_KINDS = ("challenge", "failure_mode", "micro_insight")
STATUSES = ("active", "muted", "archived")
ID_RE = re.compile(r"[a-z0-9_]{3,80}")
TAG_RE = re.compile(r"[a-z0-9_]{1,48}")
CHALLENGE_KEYS = ("symptom", "fix", "micro_insights", "tradeoff", "sources")
REQUIRED_KEYS = ("id", "kind", "domain", "name", "stage", "summary", "chapters", "edges", "synapse")
ALLOWED_KEYS = set(REQUIRED_KEYS) | {"engine", "challenge", "platforms", "genres", "tags", "intents",
                                     "superseded_by", "sources", "url", "playbooks", "empirical_benchmarks"}
SYNAPSE_KEYS = ("utility_weight", "helpful_count", "unhelpful_count", "last_validated",
                "decay_half_life_days", "status", "signal_tags")


def config_path(root: Path = REPO_ROOT) -> Path:
    return Path(root) / "scripts" / "synapse_scoring_config.json"


def load_config(root: Path = REPO_ROOT) -> dict:
    return json.loads(config_path(root).read_text(encoding="utf-8"))


def today() -> date:
    return datetime.now(timezone.utc).date()


def shard_dir(root: Path = REPO_ROOT) -> Path:
    return Path(root) / "ontology" / "shards"


def shard_paths(root: Path = REPO_ROOT) -> list[Path]:
    d = shard_dir(root)
    return sorted(d.glob("*.jsonl")) if d.is_dir() else []


def dumps_node(node: dict) -> str:
    return json.dumps(node, ensure_ascii=False, separators=(",", ":"))


def iter_shard_nodes(root: Path = REPO_ROOT):
    for path in shard_paths(root):
        with path.open(encoding="utf-8") as fh:
            for line in fh:
                if line.strip():
                    yield json.loads(line)


def load_shard_nodes(root: Path = REPO_ROOT) -> dict[str, dict]:
    return {n["id"]: n for n in iter_shard_nodes(root)}


def shard_ids(root: Path = REPO_ROOT) -> set[str]:
    return {n["id"] for n in iter_shard_nodes(root)}


def default_synapse(half_life: int = 365, validated: str | None = None) -> dict:
    return {"utility_weight": 1.0, "helpful_count": 0, "unhelpful_count": 0,
            "last_validated": validated or today().isoformat(),
            "decay_half_life_days": half_life, "status": "active", "signal_tags": []}


def decay_factor(last_validated: str, half_life_days: int, now: date | None = None, floor: float = 0.3) -> float:
    """Half-life decay toward a floor: floor + (1 - floor) * 0.5 ** (age / half_life)."""
    now = now or today()
    try:
        age = max(0, (now - date.fromisoformat(last_validated)).days)
    except (TypeError, ValueError):
        age = 0
    return floor + (1.0 - floor) * (0.5 ** (age / max(1, half_life_days)))


def effective_weight(synapse: dict, now: date | None = None, floor: float = 0.3) -> float:
    return float(synapse.get("utility_weight", 1.0)) * decay_factor(
        synapse.get("last_validated", ""), int(synapse.get("decay_half_life_days", 365)), now, floor)


def merge_graph(router: dict, shard_nodes) -> dict:
    """Return a unified view (router + shards). Never write this view back to ontology.json."""
    out = dict(router)
    nodes = list(router.get("nodes", []))
    edges = list(router.get("edges", []))
    for n in shard_nodes:
        nodes.append(n)
        edges.extend(n.get("edges") or [])
    out["nodes"], out["edges"] = nodes, edges
    return out


def _is_int(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


def _is_num(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and v == v


def validate_config(cfg: dict) -> list[str]:
    errs: list[str] = []
    p = "scripts/synapse_scoring_config.json"
    if cfg.get("schema_version") != "1.0":
        errs.append(f"{p}: schema_version must be '1.0'")
    for key in ("weight", "gating", "decay", "pruning", "signals", "meta_scoring", "facets", "preflight"):
        if not isinstance(cfg.get(key), dict):
            errs.append(f"{p}: missing object {key}")
    if errs:
        return errs
    w = cfg["weight"]
    for key in ("default", "min", "max", "gain", "max_up_shift", "max_down_shift", "minor_shift_cap", "per_author_cap"):
        if not _is_num(w.get(key)):
            errs.append(f"{p}: weight.{key} must be numeric")
    if not errs and not (0 < w["min"] <= w["default"] <= w["max"]):
        errs.append(f"{p}: weight bounds invalid")
    g = cfg["gating"]
    if not _is_int(g.get("min_authors_for_major_shift")) or g["min_authors_for_major_shift"] < 3:
        errs.append(f"{p}: gating.min_authors_for_major_shift must be >= 3")
    for key in ("vote_window_days", "max_outcomes_per_report", "max_votes_per_author_per_day", "node_burst_votes_per_day"):
        if not _is_int(g.get(key)) or g[key] < 1:
            errs.append(f"{p}: gating.{key} must be a positive int")
    d = cfg["decay"]
    if not _is_num(d.get("floor")) or not 0 <= d["floor"] < 1:
        errs.append(f"{p}: decay.floor must be in [0, 1)")
    for key in ("default_half_life_days", "min_half_life_days", "max_half_life_days"):
        if not _is_int(d.get(key)) or d[key] < 1:
            errs.append(f"{p}: decay.{key} must be a positive int")
    pr = cfg["pruning"]
    for key in ("mute_min_unhelpful_authors", "archive_min_unhelpful_authors"):
        if not _is_int(pr.get(key)) or pr[key] < 3:
            errs.append(f"{p}: pruning.{key} must be >= 3")
    for key in ("mute_unhelpful_ratio", "archive_unhelpful_ratio"):
        if not _is_num(pr.get(key)) or not 0.5 <= pr[key] <= 1:
            errs.append(f"{p}: pruning.{key} must be in [0.5, 1]")
    for key in ("mute_weight_at_or_below", "stale_mute_half_lives", "stale_archive_half_lives"):
        if not _is_num(pr.get(key)) or pr[key] <= 0:
            errs.append(f"{p}: pruning.{key} must be positive")
    sigs = cfg["signals"]
    for tag in ("prevented_bug", "faster_build", "better_feel", "passed_store_review"):
        if tag not in sigs:
            errs.append(f"{p}: signals missing {tag}")
    for tag, s in sigs.items():
        if not TAG_RE.fullmatch(tag) or not isinstance(s, dict):
            errs.append(f"{p}: invalid signal {tag}")
            continue
        if s.get("polarity") not in ("helpful", "unhelpful"):
            errs.append(f"{p}: signal {tag} polarity invalid")
        if not all(_is_num(s.get(k)) and 0 < s[k] <= 3 for k in ("base", "weight")):
            errs.append(f"{p}: signal {tag} base/weight must be in (0, 3]")
    m = cfg["meta_scoring"]
    if not _is_int(m.get("min_authors")) or m["min_authors"] < 3:
        errs.append(f"{p}: meta_scoring.min_authors must be >= 3")
    b = m.get("multiplier_bounds")
    if not (isinstance(b, list) and len(b) == 2 and all(_is_num(x) for x in b) and 0 < b[0] <= 1 <= b[1] <= 2):
        errs.append(f"{p}: meta_scoring.multiplier_bounds invalid")
    for key in ("observations", "suggestions", "history", "min_samples", "learning_rate", "min_quality_score", "high_quality_rule"):
        if key not in m:
            errs.append(f"{p}: meta_scoring missing {key}")
    for key in ("platforms", "genres"):
        v = cfg["facets"].get(key)
        if not isinstance(v, list) or not v or not all(isinstance(x, str) and TAG_RE.fullmatch(x) for x in v):
            errs.append(f"{p}: facets.{key} invalid")
    for key in ("default_budget_tokens", "min_budget_tokens", "candidate_limit", "facet_limit", "chars_per_token"):
        if not _is_int(cfg["preflight"].get(key)) or cfg["preflight"][key] < 1:
            errs.append(f"{p}: preflight.{key} must be a positive int")
    return errs


def validate_synapse(s, cfg: dict) -> list[str]:
    if not isinstance(s, dict):
        return ["synapse must be an object"]
    errs = [f"synapse.{k} missing" for k in SYNAPSE_KEYS if k not in s]
    if errs:
        return errs
    extra = set(s) - set(SYNAPSE_KEYS)
    if extra:
        errs.append(f"synapse has unknown keys {sorted(extra)}")
    w, d = cfg["weight"], cfg["decay"]
    if not _is_num(s["utility_weight"]) or not w["min"] <= s["utility_weight"] <= w["max"]:
        errs.append("synapse.utility_weight out of bounds")
    for k in ("helpful_count", "unhelpful_count"):
        if not _is_int(s[k]) or s[k] < 0:
            errs.append(f"synapse.{k} must be a non-negative int")
    lv = s["last_validated"]
    try:
        ok = isinstance(lv, str) and len(lv) == 10 and bool(date.fromisoformat(lv))
    except ValueError:
        ok = False
    if not ok:
        errs.append("synapse.last_validated must be an ISO date")
    hl = s["decay_half_life_days"]
    if not _is_int(hl) or not d["min_half_life_days"] <= hl <= d["max_half_life_days"]:
        errs.append("synapse.decay_half_life_days out of range")
    if s["status"] not in STATUSES:
        errs.append("synapse.status invalid")
    tags = s["signal_tags"]
    if not isinstance(tags, list) or any(t not in cfg["signals"] for t in tags):
        errs.append("synapse.signal_tags must be a list of known signal tags")
    return errs


def validate_node(node, domain: str, cfg: dict, stage_ids: set, rels: set, intent_ids: set | None = None,
                  root: Path | None = None, file_cache: dict | None = None) -> list[str]:
    if not isinstance(node, dict):
        return ["line is not a JSON object"]
    errs = [f"missing {k}" for k in REQUIRED_KEYS if k not in node]
    if errs:
        return errs
    extra = set(node) - ALLOWED_KEYS
    if extra:
        errs.append(f"unknown keys {sorted(extra)}")
    nid = node["id"]
    if not isinstance(nid, str) or not ID_RE.fullmatch(nid):
        errs.append("id must match [a-z0-9_]{3,80}")
    kind = node["kind"]
    if kind not in SHARD_KINDS:
        errs.append(f"kind must be one of {SHARD_KINDS}")
    if node["domain"] != domain:
        errs.append(f"domain {node['domain']!r} does not match shard {domain}")
    if node["stage"] not in stage_ids:
        errs.append(f"invalid stage {node['stage']!r}")
    for k in ("name", "summary"):
        if not isinstance(node[k], str) or not node[k].strip():
            errs.append(f"{k} must be a non-empty string")
    chapters = node["chapters"]
    if not isinstance(chapters, list) or not chapters:
        errs.append("chapters must be a non-empty list")
    elif root is not None:
        fc = file_cache if file_cache is not None else {}
        for ch in list(chapters) + list(node.get("playbooks") or []):
            if ch not in fc:
                fc[ch] = isinstance(ch, str) and not ch.startswith("/") and ".." not in ch.split("/") and (root / ch).is_file()
            if not fc[ch]:
                errs.append(f"missing chapter {ch}")
    if kind in ("challenge", "micro_insight"):
        c = node.get("challenge")
        if not isinstance(c, dict):
            errs.append("challenge record missing")
        else:
            for k in CHALLENGE_KEYS:
                v = c.get(k)
                if k in ("micro_insights", "sources"):
                    if not isinstance(v, list) or not v or not all(isinstance(x, str) and x.strip() for x in v):
                        errs.append(f"challenge.{k} must be a non-empty list of strings")
                elif not isinstance(v, str) or not v.strip():
                    errs.append(f"challenge.{k} must be a non-empty string")
    for key, facet in (("platforms", "platforms"), ("genres", "genres")):
        vals = node.get(key, [])
        if not isinstance(vals, list) or any(v not in cfg["facets"][facet] for v in vals):
            errs.append(f"{key} contains values outside facets.{facet}")
    tags = node.get("tags", [])
    if not isinstance(tags, list) or not all(isinstance(t, str) and t.strip() for t in tags):
        errs.append("tags must be a list of strings")
    intents = node.get("intents", [])
    if not isinstance(intents, list) or (intent_ids is not None and any(i not in intent_ids for i in intents)):
        errs.append("intents must list canonical intent ids")
    edges = node["edges"]
    if not isinstance(edges, list) or not edges:
        errs.append("edges must be a non-empty list")
    else:
        for e in edges:
            if not isinstance(e, dict) or not {"from", "rel", "to"} <= set(e):
                errs.append("edge needs from, rel, to")
                continue
            if e["rel"] not in rels:
                errs.append(f"invalid rel {e['rel']!r}")
            if nid not in (e["from"], e["to"]):
                errs.append("edge must touch its owning node")
            if e["from"] == e["to"]:
                errs.append("self edge")
        if kind != "failure_mode" and not any(isinstance(e, dict) and e.get("rel") != "hands_off_to" for e in edges):
            errs.append("needs at least one non-hands_off_to edge on the node itself")
    errs += validate_synapse(node["synapse"], cfg)
    return errs


def _intent_ids(root: Path) -> set[str]:
    p = Path(root) / "scripts" / "intent_taxonomy.json"
    if not p.is_file():
        return set()
    return {i["intent_id"] for i in json.loads(p.read_text(encoding="utf-8")).get("intents", [])}


def validate_shards(router: dict, cfg: dict, root: Path = REPO_ROOT) -> tuple[list[str], dict]:
    root = Path(root)
    errs: list[str] = []
    man = router.get("shard_manifest")
    router_nodes = {n["id"]: n for n in router.get("nodes", []) if n.get("id")}
    if not isinstance(man, dict):
        return ["ontology.json missing shard_manifest"], {}
    if man.get("format") != "jsonl" or man.get("dir") != "ontology/shards" or man.get("pattern") != "ontology/shards/{domain}.jsonl":
        errs.append("shard_manifest format/dir/pattern invalid")
    if sorted(man.get("kinds") or []) != sorted(SHARD_KINDS):
        errs.append("shard_manifest.kinds mismatch")
    shards = man.get("shards") or {}
    if sorted(shards) != DOMAINS:
        errs.append("shard_manifest.shards must list exactly D01..D18")
    for dom in DOMAINS:
        s = shards.get(dom) or {}
        rel = f"ontology/shards/{dom}.jsonl"
        if s.get("path") != rel or not (root / rel).is_file():
            errs.append(f"shard_manifest {dom} path missing or invalid")
        dn = router_nodes.get(s.get("domain_node"))
        if not dn or dn.get("kind") != "domain" or dn.get("domain") != dom:
            errs.append(f"shard_manifest {dom} domain_node invalid")
        if not s.get("chapter") or not (root / s["chapter"]).is_file():
            errs.append(f"shard_manifest {dom} chapter missing")
    for p in shard_paths(root):
        if p.stem not in DOMAINS:
            errs.append(f"unrouted shard file {p.name}")
    for key in ("scoring_config", "intent_taxonomy"):
        if not man.get(key) or not (root / man[key]).is_file():
            errs.append(f"shard_manifest.{key} missing")
    for nid, n in router_nodes.items():
        if n.get("kind") in ("challenge", "micro_insight"):
            errs.append(f"{nid} belongs in ontology/shards, not ontology.json")

    stage_ids = {s["id"] for s in router.get("stages", [])}
    rels = set(router.get("relation_types", {}))
    iids = _intent_ids(root)
    ids: set[str] = set()
    endpoints: list[tuple[str, str]] = []
    seen_edges = {(e["from"], e["rel"], e["to"]) for e in router.get("edges", [])}
    fcache: dict = {}
    by_dom: Counter = Counter()
    by_status: Counter = Counter()
    n_edges = 0
    for path in shard_paths(root):
        raw = path.read_text(encoding="utf-8")
        if raw and not raw.endswith("\n"):
            errs.append(f"{path.name} must end with a newline")
        for ln, line in enumerate(raw.splitlines(), 1):
            where = f"ontology/shards/{path.name}:{ln}"
            if not line.strip():
                errs.append(f"{where} blank line")
                continue
            try:
                node = json.loads(line)
            except json.JSONDecodeError as exc:
                errs.append(f"{where} invalid JSON: {exc}")
                continue
            nerrs = validate_node(node, path.stem, cfg, stage_ids, rels, iids, root, fcache)
            nid = node.get("id") if isinstance(node, dict) else None
            errs += [f"{where} {nid}: {e}" for e in nerrs]
            if not isinstance(nid, str):
                continue
            if nid in ids or nid in router_nodes:
                errs.append(f"{where} duplicate id {nid}")
            ids.add(nid)
            by_dom[path.stem] += 1
            if isinstance(node.get("synapse"), dict):
                by_status[node["synapse"].get("status")] += 1
            if node.get("superseded_by"):
                endpoints.append((nid, node["superseded_by"]))
            for e in node.get("edges") or []:
                if not isinstance(e, dict):
                    continue
                key = (e.get("from"), e.get("rel"), e.get("to"))
                if key in seen_edges:
                    errs.append(f"{where} duplicate edge {key}")
                seen_edges.add(key)
                n_edges += 1
                endpoints.append((nid, e.get("to") if e.get("from") == nid else e.get("from")))
    for owner, target in endpoints:
        if target not in ids and target not in router_nodes:
            errs.append(f"{owner} references unknown node {target}")
    for e in router.get("edges", []):
        if e.get("from") in ids or e.get("to") in ids:
            errs.append("ontology.json edge points into a shard; store it on the shard node")
    return errs, {"nodes": len(ids), "edges": n_edges, "by_domain": dict(by_dom), "by_status": dict(by_status),
                  "_endpoints": {t for _, t in endpoints}}


def replace_synapse_lines(root: Path, updates: dict[str, dict]) -> int:
    """Rewrite only shards containing updated nodes, touching only the updated lines."""
    pending = dict(updates)
    written = 0
    for path in shard_paths(root):
        if not pending:
            break
        lines = path.read_text(encoding="utf-8").splitlines()
        dirty = False
        for i, line in enumerate(lines):
            m = _ID_PREFIX.match(line)
            nid = m.group(1) if m else json.loads(line)["id"]
            if nid in pending:
                lines[i] = dumps_node(pending.pop(nid))
                dirty = True
                written += 1
        if dirty:
            tmp = path.with_suffix(".jsonl.tmp")
            tmp.write_text("\n".join(lines) + "\n", encoding="utf-8")
            os.replace(tmp, path)
    return written


_ID_PREFIX = re.compile(r'\{"id":"([^"]+)"')


def append_nodes(new_nodes: list[dict], root: Path = REPO_ROOT) -> list[str]:
    root = Path(root)
    router = json.loads((root / "ontology.json").read_text(encoding="utf-8"))
    cfg = load_config(root)
    man = router["shard_manifest"]["shards"]
    known = {n["id"] for n in router["nodes"]} | shard_ids(root)
    stage_ids = {s["id"] for s in router["stages"]}
    rels = set(router["relation_types"])
    iids = _intent_ids(root)
    batch: set[str] = set()
    errs: list[str] = []
    prepared = []
    for raw in new_nodes:
        node = dict(raw)
        dom = node.get("domain")
        if dom not in man:
            errs.append(f"{node.get('id')}: invalid domain {dom!r}")
            continue
        node.setdefault("kind", "challenge")
        node.setdefault("engine", "core")
        node.setdefault("chapters", [man[dom]["chapter"]])
        c = node.get("challenge") or {}
        if "summary" not in node and c:
            node["summary"] = f"{c.get('symptom', '')} {c.get('fix', '')}".strip()[:400]
        syn = default_synapse(cfg["decay"]["default_half_life_days"])
        if isinstance(node.get("synapse"), dict) and "decay_half_life_days" in node["synapse"]:
            syn["decay_half_life_days"] = node["synapse"]["decay_half_life_days"]
        node["synapse"] = syn  # new nodes always start at the neutral prior; weights come only from field reports
        edges = list(node.get("edges") or [])
        if not any(e.get("rel") == "hands_off_to" and e.get("to") == node.get("id") for e in edges):
            edges.insert(0, {"from": man[dom]["domain_node"], "rel": "hands_off_to", "to": node.get("id"),
                             "note": "Challenge addressed in this domain."})
        node["edges"] = edges
        if node.get("id") in known or node.get("id") in batch:
            errs.append(f"duplicate id {node.get('id')}")
        batch.add(node.get("id"))
        errs += [f"{node.get('id')}: {e}" for e in validate_node(node, dom, cfg, stage_ids, rels, iids, root)]
        ordered = {"id": node.get("id"), **node}
        prepared.append(ordered)
    for node in prepared:
        targets = [e["to"] if e.get("from") == node["id"] else e.get("from") for e in node["edges"]]
        if node.get("superseded_by"):
            targets.append(node["superseded_by"])
        errs += [f"{node['id']}: unknown target {t}" for t in targets if t not in known and t not in batch]
    if errs:
        return errs
    groups: dict[str, list[str]] = {}
    for node in prepared:
        groups.setdefault(node["domain"], []).append(dumps_node(node))
    for dom, lines in groups.items():
        with (root / man[dom]["path"]).open("a", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
    return []


def main() -> int:
    ap = argparse.ArgumentParser(description="Manage sharded micro-nodes.")
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("validate")
    sp.add_parser("stats")
    a = sp.add_parser("append", help="Validate and append new JSONL nodes to their domain shards")
    a.add_argument("file")
    s = sp.add_parser("supersede", help="Archive OLD in favour of NEW")
    s.add_argument("old")
    s.add_argument("new")
    args = ap.parse_args()
    if args.cmd == "append":
        text = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf-8")
        nodes = [json.loads(l) for l in text.splitlines() if l.strip()]
        errs = append_nodes(nodes)
        for e in errs:
            print(f"error: {e}", file=sys.stderr)
        if errs:
            return 1
        print(f"Appended {len(nodes)} shard node(s).")
        return 0
    if args.cmd == "supersede":
        nodes = load_shard_nodes()
        if args.old not in nodes or args.new not in nodes or args.old == args.new:
            print("error: both ids must be distinct shard nodes", file=sys.stderr)
            return 1
        old = nodes[args.old]
        old["superseded_by"] = args.new
        old["synapse"]["status"] = "archived"
        replace_synapse_lines(REPO_ROOT, {args.old: old})
        print(f"{args.old} archived; superseded by {args.new}.")
        return 0
    router = json.loads((REPO_ROOT / "ontology.json").read_text(encoding="utf-8"))
    cfg = load_config()
    errs = validate_config(cfg)
    stats = {}
    if not errs:
        errs, stats = validate_shards(router, cfg)
    for e in errs:
        print(f"error: {e}", file=sys.stderr)
    stats.pop("_endpoints", None)
    print(json.dumps(stats))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
