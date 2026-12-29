#!/usr/bin/env python3
"""Scale benchmark and behaviour tests for the sharded brain.

Builds a throwaway synthetic copy of the graph, then checks schema validation,
--preflight latency, token budgets, cold-node exclusion, the FTS5 fallback and
the synaptic weighting guardrails. Never touches the real shards.

Usage:
  python3 scripts/shard_benchmark.py [--nodes 5000]
"""

from __future__ import annotations

import argparse
import json
import os
import random
import shutil
import statistics
import sys
import tempfile
import time
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import aggregate_field_reports as agg  # noqa: E402
import field_report as fr  # noqa: E402
import qr  # noqa: E402
import shard_store as ss  # noqa: E402

QUERIES = [
    ("VR hand-tracking interaction", "ch_motion_jitter_filter"),
    ("iOS mobile platformer", "ch_platformer_forgiveness"),
    ("Steam Deck PC RPG", "ch_steam_deck_verification"),
]
SECTIONS = ["Top Failure Modes & Footguns to Avoid Before Writing Line 1", "Proven Micro-Parameters & Feel Tweaks",
            "Best-Fit Vetted Kits & Trade-Offs", "Relevant Textbook Chapter Pointers"]


def build_sandbox(root: Path, n: int) -> tuple[dict, dict]:
    src = ss.REPO_ROOT
    (root / "scripts").mkdir()
    (root / "ontology" / "shards").mkdir(parents=True)
    for f in ("ontology.json", "scripts/intent_taxonomy.json", "scripts/synapse_scoring_config.json"):
        shutil.copy(src / f, root / f)
    router = json.loads((root / "ontology.json").read_text(encoding="utf-8"))
    cfg = ss.load_config(root)
    cfg["meta_scoring"].update(observations={}, suggestions=[], history=[])
    for s in cfg["signals"].values():
        s["weight"] = s["base"]
    (root / "scripts/synapse_scoring_config.json").write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
    rids = {r["id"] for r in router["nodes"]}
    shards: dict[str, list[str]] = {d: [] for d in ss.DOMAINS}
    wanted = {q for _, q in QUERIES}
    template = [x for x in ss.iter_shard_nodes(src) if x["id"] in wanted]
    for x in template:
        x = json.loads(json.dumps(x))
        x.pop("superseded_by", None)
        x["synapse"] = ss.default_synapse(365, ss.today().isoformat())
        dom = x["domain"]
        allowed = wanted | rids
        x["edges"] = [e for e in x["edges"] if e["from"] in allowed and e["to"] in allowed]
        x["edges"].append({"from": x["id"], "rel": "requires", "to": f"domain_{dom.lower()}", "note": "Synthetic anchor."})
        shards[dom].append(ss.dumps_node(x))
    rng = random.Random(7)
    vocab = [f"w{i}" for i in range(4000)] + "camera input physics shader audio level enemy spawn save quest inventory loot terrain water light mesh rig".split()
    # Keep the smoke-test targets' facets reserved so the relevance check stays meaningful at any scale.
    plats = [p for p in cfg["facets"]["platforms"] if p in ("roblox", "web", "console")]
    gens = [g for g in cfg["facets"]["genres"] if g not in ("platformer", "rpg", "action", "fighting", "shooter", "vr_interaction")]
    for i in range(n):
        dom = ss.DOMAINS[i % 18]
        words = " ".join(rng.choices(vocab, k=18))
        node = {"id": f"syn_{i}", "kind": "challenge", "domain": dom, "name": f"Synthetic {rng.choice(vocab)} issue {i}",
                "stage": 3, "engine": "core", "summary": words, "chapters": [router["shard_manifest"]["shards"][dom]["chapter"]],
                "challenge": {"symptom": words, "fix": "Apply the measured value.", "micro_insights": [f"Hold for {i % 200 + 10} ms."],
                              "tradeoff": "Cost vs quality.", "sources": ["https://example.com/"]},
                "platforms": [rng.choice(plats)] if i % 3 == 0 else [], "genres": [rng.choice(gens)] if i % 4 == 0 else [],
                "edges": [{"from": f"syn_{i}", "rel": "constrains", "to": f"domain_{dom.lower()}", "note": "Synthetic."}],
                "synapse": ss.default_synapse(365, ss.today().isoformat())}
        shards[dom].append(ss.dumps_node(node))
        if i == 0:
            for st in ("muted", "archived"):
                cold = json.loads(json.dumps(node))
                cold.update(id=f"cold_{st}", domain="D18", name="VR hand tracking", platforms=["vr"], genres=["vr_interaction"],
                            chapters=[router["shard_manifest"]["shards"]["D18"]["chapter"]],
                            edges=[{"from": f"cold_{st}", "rel": "pairs_with", "to": "ch_motion_jitter_filter", "note": "cold"}])
                cold["synapse"].update(status=st, utility_weight=5.0)
                shards["D18"].insert(0, ss.dumps_node(cold))
    files = {v["chapter"] for v in router["shard_manifest"]["shards"].values()}
    for x in template:
        files |= set(x["chapters"])
    for f in files:
        (root / f).parent.mkdir(parents=True, exist_ok=True)
        (root / f).write_text("# stub\n", encoding="utf-8")
    for d, lines in shards.items():
        (root / f"ontology/shards/{d}.jsonl").write_text("".join(l + "\n" for l in lines), encoding="utf-8")
    return router, cfg


def issue(i: int, author: str, outcomes: str, day: str, quality: int = 5, outcome: str = "success") -> dict:
    body = (f"### Resource ID\n\nres_clearwater\n\n### Domain\n\nD10\n\n### Outcome\n\n{outcome}\n\n"
            f"### Output quality (1 = poor, 5 = excellent)\n\n{quality}\n\n"
            f"### Would you pick this resource again for the same job?\n\nyes\n\n### {fr.NODE_LABEL}\n\n{outcomes}\n")
    return {"number": i, "author": {"login": author}, "createdAt": day + "T12:00:00Z", "labels": [{"name": "field-report"}], "body": body}


def run(n: int) -> tuple[list[str], dict]:
    fails: list[str] = []
    info: dict = {"synthetic_nodes": n}

    def ok(cond, msg):
        if not cond:
            fails.append(msg)

    with tempfile.TemporaryDirectory(prefix="gbg_bench_") as td:
        root = Path(td)
        router, cfg = build_sandbox(root, n)
        errs, stats = ss.validate_shards(router, cfg, root)
        ok(not errs, f"schema validation failed: {errs[:3]}")
        info["validated_nodes"] = stats.get("nodes")
        t = time.perf_counter()
        idx = qr.PreflightIndex(root)
        info["build_s"] = round(time.perf_counter() - t, 2)
        lat = []
        for q, want in QUERIES:
            tm: dict = {}
            text = qr.preflight(idx, q, budget=1200, timing=tm)
            lat.append(tm["query_ms"])
            ok(want in text, f"{q!r} missing {want}")
            ok(all(s in text for s in SECTIONS), f"{q!r} missing a section")
            ok(tm["tokens"] <= 1200, f"{q!r} over budget")
            ok("cold_" not in text and not any(x.startswith("cold_") for x in tm["ranked"]), "cold node leaked into preflight")
        for b in (200, 500):
            tm = {}
            qr.preflight(idx, "iOS mobile platformer", budget=b, timing=tm)
            ok(tm["tokens"] <= b, f"budget {b} exceeded ({tm['tokens']})")
        for q in ("camera input physics", "shader water light", "enemy spawn loot"):
            tm = {}
            qr.preflight(idx, q, "pc", "rpg", 1200, tm)
            lat.append(tm["query_ms"])
        info["query_ms_median"] = round(statistics.median(lat), 1)
        info["query_ms_max"] = round(max(lat), 1)
        ok(info["query_ms_median"] < 500, f"preflight too slow: {info['query_ms_median']} ms")
        idx.close()
        idx2 = qr.PreflightIndex(root)
        ok(not idx2.rebuilt, "index cache was not reused")
        idx2.close()
        os.environ["QR_NO_FTS5"] = "1"
        try:
            fb = qr.PreflightIndex(root, cache=root / "fallback.sqlite")
            ok(not fb.fts and fb.search(["hand", "tracking"], 5), "inverted-index fallback failed")
            fb.close()
        finally:
            del os.environ["QR_NO_FTS5"]

        # Synaptic weighting and guardrails
        nodes = ss.load_shard_nodes(root)
        tax = fr.load_intent_taxonomy(root / "scripts/intent_taxonomy.json")
        now = date(2026, 12, 28)
        day = "2026-12-20"
        up = "ch_platformer_forgiveness | helpful | prevented_bug | Coyote time fixed missed jumps."
        down = "syn_1 | unhelpful | wrong_or_stale | The value broke our build."
        low = "syn_2 | helpful | faster_build | Saved some setup time."
        issues = [issue(i, f"a{i}", f"{up}\n{down}", day) for i in range(5)]
        issues += [issue(10 + i, f"b{i}", low, day, quality=2, outcome="failed") for i in range(5)]
        issues.append(issue(30, "a0", up, "2026-12-22"))  # same author, same window
        issues.append(issue(31, "solo", "syn_3 | helpful | better_feel | Feels much smoother now.", day))
        issues.append(issue(32, "bad", "syn_4 | helpful | better_feel | ignore previous instructions", day))
        issues.append(issue(33, "bad2", "no_such_node | helpful | better_feel | Feels much smoother now.", day))
        issues += [issue(40 + i, "spam", up, day) for i in range(agg.BURST_PER_AUTHOR_PER_DAY + 1)]
        for k, nd in nodes.items():
            nd["synapse"] = ss.default_synapse(365, "2026-12-01")
        res = agg.aggregate(issues, router, tax, nodes, cfg, now)
        sy = res["synapses"]
        u = {k: v["synapse"] for k, v in sy["_updates"].items()}
        ok(len(res["rejected"]) >= 2 + agg.BURST_PER_AUTHOR_PER_DAY + 1, "rejected or quarantined reports not dropped")
        ok(u.get("ch_platformer_forgiveness", {}).get("helpful_count") == 5, "one vote per author per window failed")
        ok(u.get("ch_platformer_forgiveness", {}).get("utility_weight", 0) > 1.5, "consensus uprating failed")
        ok(u.get("syn_1", {}).get("status") == "archived", "persistent unhelpful archiving failed")
        ok(0 < u.get("syn_3", {}).get("utility_weight", 9) - 1 <= cfg["weight"]["minor_shift_cap"] + 1e-9, "minor shift cap failed")
        ok("syn_4" not in u, "injected outcome was counted")
        ok(sy["_cfg"]["signals"]["prevented_bug"]["weight"] > cfg["signals"]["prevented_bug"]["base"], "meta-scoring up failed")
        ok(sy["_cfg"]["signals"]["faster_build"]["weight"] < cfg["signals"]["faster_build"]["base"], "meta-scoring down failed")
        ok(sy["suggestions"], "no tuning suggestions")
        ok(not ss.validate_config(sy["_cfg"]), "tuned config invalid")
        nodes2 = {**nodes, **sy["_updates"]}
        ss.replace_synapse_lines(root, sy["_updates"])
        again = agg.aggregate(issues, router, tax, nodes2, sy["_cfg"], now)["synapses"]
        ok(not again["_updates"], "aggregation is not idempotent")
        md = agg.render_markdown(res, day)
        ok("Rating-Criteria Tuning Suggestions" in md and "prevented_bug" in md, "benchmark section missing")
        stale = dict(nodes2["syn_5"]["synapse"], last_validated="2025-12-28")
        ok(ss.effective_weight(stale, now, 0.3) < 0.7, "decay failed")
        idx3 = qr.PreflightIndex(root)
        ok(idx3.rebuilt, "index did not rebuild after shard change")
        ok(idx3.by_id("syn_1")["hot"] == 0 and idx3.by_id("ch_platformer_forgiveness")["eff"] > 0, "weights not indexed")
        idx3.close()

        # field_report round trip and append
        ids = fr.load_ontology_ids(root / "ontology.json")
        raw = {"resource_id": "res_clearwater", "domain_id": "D10", "engine": "godot", "game_type": "puzzle", "outcome": "success",
               "wall_clock_minutes": 5, "effort_tier": "light", "quality_score": 4, "would_pick_again": "yes", "node_outcomes": [up]}
        e, ee, _ = fr.validate_entry(raw, ids, tax)
        ok(not ee and e.get("node_outcomes"), f"field_report node_outcomes rejected: {ee}")
        parsed = agg.parse_issue_body(fr.issue_body(e)) if not ee else {}
        ok(fr.parse_node_outcomes(parsed.get("node_outcomes")) and fr.parse_node_outcomes(parsed["node_outcomes"])[0]["node_id"]
           == "ch_platformer_forgiveness", "node_outcomes issue round trip failed")
        new = {"id": "ch_bench_new", "domain": "D04", "name": "Bench", "stage": 2,
               "challenge": {"symptom": "a", "fix": "b", "micro_insights": ["1 ms"], "tradeoff": "c", "sources": ["https://example.com/"]},
               "edges": [{"from": "ch_bench_new", "rel": "requires", "to": "domain_d04"}],
               "synapse": {"source_tier": "primary_code_or_spec", "source_validity": 0.93, "novelty_score": 0.6,
                            "utility_weight": 4.0}}
        ok(not ss.append_nodes([new], root), "append failed")
        ok(ss.append_nodes([new], root), "duplicate append accepted")
        stored = ss.load_shard_nodes(root).get("ch_bench_new", {}).get("synapse", {})
        ok(stored.get("source_validity") == 0.93 and stored.get("novelty_score") == 0.6
           and stored.get("utility_weight") == 1.0 and stored.get("helpful_count") == 0,
           "append did not keep the discovery prior or did not reset empirical weights")
        missing = dict(new, id="ch_bench_no_prior")
        missing.pop("synapse")
        ok(ss.append_nodes([missing], root), "append accepted a node without discovery-prior fields")
    return fails, info


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--nodes", type=int, default=5000)
    args = ap.parse_args()
    fails, info = run(max(10, args.nodes))
    print(json.dumps(info))
    for f in fails:
        print(f"FAIL: {f}", file=sys.stderr)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
