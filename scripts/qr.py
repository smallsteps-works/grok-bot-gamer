#!/usr/bin/env python3
"""Zero-dependency Quick-Reference & Ontology lookup CLI for grok-bot-gamer (schema 2.1).

Examples:
  python3 scripts/qr.py --list
  python3 scripts/qr.py --id qr_performance
  python3 scripts/qr.py qr_visual_polish
  python3 scripts/qr.py --domain D08
  python3 scripts/qr.py --symptom "lag on phones"
  python3 scripts/qr.py --intent "snowy village path"
  python3 scripts/qr.py --diagnose "player falls through the floor" --engine godot   # [failure-harvest]
  python3 scripts/qr.py --trigger B
  python3 scripts/qr.py --failures domain_d05
  python3 scripts/qr.py --neighbors domain_d08
  python3 scripts/qr.py --nearby ch_atomic_save_write_recovery --headroom moderate
  python3 scripts/qr.py --check
  python3 scripts/qr.py --preflight "iOS mobile platformer" --budget-tokens 1200
"""

from __future__ import annotations
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from field_report import load_intent_taxonomy, classify_design_intent, search_intents
import shard_store  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
ONTO_PATH = REPO_ROOT / "ontology.json"
GRAPH_PATH = REPO_ROOT / "textbook" / "GRAPH.md"


def load_ontology() -> dict:
    data = json.loads(ONTO_PATH.read_text(encoding="utf-8"))
    for n in data.get("nodes", []):  # some router nodes carry "label" instead of "name"
        if "name" not in n:
            n["name"] = n.get("label", n.get("id", ""))
    return data


def index_nodes(data: dict) -> dict[str, dict]:
    return {n["id"]: n for n in data.get("nodes", [])}


def print_qr(node: dict, nodes_by_id: dict[str, dict]) -> None:
    qr = node.get("qr") or {}
    print(f"[{node['id']}] {node['name']}")
    print(f"  Domain:   {node.get('domain', '-')}  |  Stage: {node.get('stage')}  |  PRN Trigger: {qr.get('trigger', '-')}")
    print(f"  Question: {qr.get('question', node.get('summary', ''))}")
    chapters = qr.get("chapters") or node.get("chapters") or []
    print("  Chapters:")
    for ch in chapters:
        print(f"    - {ch}")
    resources = qr.get("resources") or []
    if resources:
        print("  Resources:")
        for rid in resources:
            rn = nodes_by_id.get(rid)
            if rn:
                extra = f" [{rn['license']} / {rn['status']}]" if rn.get("license") else ""
                print(f"    - {rid}: {rn['name']}{extra}")
            else:
                print(f"    - {rid}")
            if rn:
                print_benchmarks(rn, indent="      ")
    if qr.get("done_when"):
        print(f"  Done when: {qr['done_when']}")


def cmd_list(data: dict) -> int:
    qrs = [n for n in data["nodes"] if n.get("kind") == "quick_reference"]
    print(f"Quick-Reference Nodes ({len(qrs)}):")
    for n in qrs:
        trig = (n.get("qr") or {}).get("trigger", "-")
        print(f"  {n['id']:26s}  [{n.get('domain', '-')} | Trigger {trig:3s}]  {n['summary']}")
    return 0


def print_synapse(node: dict) -> None:
    s = node.get("synapse")
    if s:
        print(f"  Synapse:  status={s['status']} weight={s['utility_weight']} effective={shard_store.effective_weight(s):.2f} "
              f"helpful={s['helpful_count']} unhelpful={s['unhelpful_count']} validated={s['last_validated']} "
              f"half_life={s['decay_half_life_days']}d" + (f" signals={','.join(s['signal_tags'])}" if s.get("signal_tags") else ""))


def print_challenge(node: dict, data: dict) -> None:
    c = node.get("challenge") or {}
    print(f"[{node['id']}] {node['name']} ({node.get('kind')}, domain={node.get('domain', '-')})")
    print_synapse(node)
    print(f"  Symptom: {c.get('symptom', '')}")
    print(f"  Fix: {c.get('fix', '')}")
    for item in c.get("micro_insights", []):
        print(f"    - {item}")
    print(f"  Trade-off: {c.get('tradeoff', '')}")
    f = node.get("failure") or {}
    if f:
        print(f"  Failure class: {f.get('class', '')}")
        print(f"  Root cause: {f.get('root_cause_principle', '')}")
        sc = f.get("self_check") or {}
        print(f"  Self-check: {sc.get('recipe', '')} (pass when: {sc.get('pass_when', '')})")
    import node_currency
    for line in node_currency.display_lines(node):
        print(line)
    for edge in data["edges"]:
        if edge["rel"] == "hands_off_to":
            continue
        if edge["from"] == node["id"]:
            print(f"  {edge['rel']} -> {edge['to']}: {edge.get('note', '')}")
        elif edge["to"] == node["id"]:
            print(f"  {edge['from']} {edge['rel']} this: {edge.get('note', '')}")
    for ch in node.get("chapters", []):
        print(f"  Chapter: {ch}")


def cmd_id(data: dict, node_id: str) -> int:
    nodes = index_nodes(data)
    node = nodes.get(node_id)
    if not node:
        print(f"Error: node '{node_id}' not found in ontology.json or ontology/shards", file=sys.stderr)
        return 1
    if node.get("kind") == "quick_reference":
        print_qr(node, nodes)
    elif node.get("kind") in ("challenge", "micro_insight") or node.get("failure"):
        print_challenge(node, data)
    else:
        print(f"[{node['id']}] {node['name']} ({node.get('kind')}, domain={node.get('domain', '-')}, stage={node.get('stage')})")
        print(f"  Summary: {node.get('summary', '')}")
        if node.get("license"):
            print(f"  License: {node['license']}  |  Status: {node.get('status', '-')}")
        for ch in node.get("chapters", []):
            print(f"  Chapter: {ch}")
        for pb in node.get("playbooks", []):
            print(f"  Playbook: {pb}")
        print_synapse(node)
        print_benchmarks(node)
    return 0


def print_benchmarks(node: dict, indent: str = "  ") -> None:
    """Surface Protocol 21 empirical_benchmarks metadata (overall + by_intent) when a node has it."""
    eb = node.get("empirical_benchmarks")
    if not eb:
        return
    print(
        f"{indent}Field benchmark: tier={eb.get('preference_tier', '-')} "
        f"score={eb.get('composite_score', '-')} authors={eb.get('distinct_authors', '-')} "
        f"reports={eb.get('reports', '-')} quality={eb.get('avg_quality', '-')}"
    )
    by_intent = eb.get("by_intent") or {}
    if by_intent:
        order = {"preferred": 0, "standard": 1, "caution": 2, "collecting_data": 3}
        for iid, ist in sorted(
            by_intent.items(),
            key=lambda kv: (order.get(kv[1].get("preference_tier", ""), 4), -float(kv[1].get("composite_score", 0)), kv[0]),
        ):
            print(
                f"{indent}  Intent [{iid}]: tier={ist.get('preference_tier', '-')} "
                f"score={ist.get('composite_score', '-')} authors={ist.get('distinct_authors', '-')} "
                f"samples={ist.get('samples', '-')} median_min={ist.get('median_minutes', '-')}"
            )


def cmd_domain(data: dict, code: str) -> int:
    dom_code = code.upper()
    if not dom_code.startswith("D"):
        dom_code = "D" + dom_code.zfill(2)
    nodes = [n for n in data["nodes"] if n.get("domain") == dom_code]
    if not nodes:
        print(f"Error: no nodes found for domain '{dom_code}'", file=sys.stderr)
        return 1
    dom = next((n for n in nodes if n.get("kind") == "domain"), None)
    if dom:
        print(f"=== {dom['name']} ===")
        print(f"  {dom['summary']}")
        for ch in dom.get("chapters", []):
            print(f"  Chapter:  {ch}")
        for pb in dom.get("playbooks", []):
            print(f"  Playbook: {pb}")
    for kind, label in [
        ("subdomain", "Subdomains"),
        ("quick_reference", "Quick-Reference Nodes"),
        ("challenge", "Challenge Nodes"),
        ("micro_insight", "Micro-Insight Nodes"),
        ("resource", "Resources"),
        ("failure_mode", "Failure Modes"),
    ]:
        subset = [n for n in nodes if n.get("kind") == kind]
        if subset:
            print(f"\n{label} ({len(subset)}):")
            for n in subset:
                extra = f" [{n['license']} / {n['status']}]" if n.get("license") else ""
                eb = n.get("empirical_benchmarks") or {}
                if eb:
                    extra += f" (field tier: {eb.get('preference_tier', '-')}, score: {eb.get('composite_score', '-')})"
                st = (n.get("synapse") or {}).get("status")
                if st and st != "active":
                    extra += f" ({st})"
                print(f"  - {n['id']}: {n['name']}{extra}")
            more = (data.get("_more") or {}).get(kind)
            if more:
                print(f"  ... {more} more in ontology/shards/{dom_code}.jsonl (use --preflight or --symptom)")
    sources = [n for n in nodes if n.get("kind") == "source_x"]
    print(f"\nLinked Verified X Sources: {len(sources)}")
    return 0


def cmd_symptom(data: dict, query: str) -> int:
    tokens = [t.lower() for t in query.split() if len(t) >= 2]
    if not tokens:
        print("Error: provide a non-empty symptom query", file=sys.stderr)
        return 1
    nodes = index_nodes(data)
    hits: list[tuple[int, dict]] = []
    # Also scan GRAPH.md rows for matching QR ids
    graph_boost: dict[str, int] = {}
    if GRAPH_PATH.is_file():
        for line in GRAPH_PATH.read_text(encoding="utf-8").splitlines():
            if not line.startswith("|") or "`qr_" not in line:
                continue
            low = line.lower()
            score = sum(2 for t in tokens if t in low)
            if score > 0:
                for part in line.split("`"):
                    if part.startswith("qr_"):
                        graph_boost[part] = graph_boost.get(part, 0) + score
    for n in data["nodes"]:
        if n.get("kind") not in ("quick_reference", "failure_mode", "domain", "challenge", "micro_insight"):
            continue
        if (n.get("synapse") or {}).get("status", "active") != "active":
            continue
        blob = f"{n['id']} {n['name']} {n.get('summary', '')} {' '.join(n.get('chapters', []))}".lower()
        if n.get("kind") in ("challenge", "micro_insight") or n.get("failure"):
            c = n.get("challenge") or {}
            blob += " " + " ".join([c.get("symptom", ""), c.get("fix", ""), c.get("tradeoff", "")]
                                   + list(c.get("micro_insights") or []) + list(n.get("tags") or [])).lower()
            words = set(re.findall(r"[a-z0-9]+", blob))
            qwords = re.findall(r"[a-z0-9]+", query.lower())
            score = sum(1 for t in qwords if len(t) >= 2 and t in words)
        else:
            score = sum(1 for t in tokens if t in blob) + graph_boost.get(n["id"], 0)
        if score > 0:
            hits.append((score, n))
    hits.sort(key=lambda x: (-x[0], x[1]["kind"] != "quick_reference", x[1]["id"]))
    if not hits:
        print(f"No matches for symptom '{query}'. Try --list to view all QR nodes.")
        return 0
    print(f"Top matches for '{query}':")
    for score, n in hits[:5]:
        if n.get("kind") == "quick_reference":
            print_qr(n, nodes)
        elif n.get("kind") in ("challenge", "micro_insight") or n.get("failure"):
            print_challenge(n, data)
        else:
            print(f"[{n['id']}] ({n['kind']}) {n['name']}: {n.get('summary', '')}")
            for ch in n.get("chapters", []):
                print(f"    - {ch}")
        print()
    return 0


def cmd_trigger(data: dict, trig: str) -> int:
    t = trig.upper().strip()
    if t not in ("A", "B", "C", "D", "E"):
        print("Error: --trigger must be one of A, B, C, D, E", file=sys.stderr)
        return 1
    qrs = [
        n for n in data["nodes"]
        if n.get("kind") == "quick_reference" and t in (n.get("qr") or {}).get("trigger", "").upper()
    ]
    print(f"PRN Trigger {t} Quick-Reference Nodes ({len(qrs)}):")
    for n in qrs:
        print(f"  {n['id']:26s}  [{n.get('domain', '-')}]  {n['summary']}")
    return 0


def cmd_failures(data: dict, node_id: str) -> int:
    nodes = index_nodes(data)
    if node_id not in nodes:
        print(f"Error: node '{node_id}' not found", file=sys.stderr)
        return 1
    edges = [e for e in data["edges"] if e["rel"] == "fails_via" and (e["from"] == node_id or e["to"] == node_id)]
    # Also include domain-level failure modes if the node has a domain
    dom = nodes[node_id].get("domain")
    if dom:
        dom_id = f"domain_{dom.lower()}"
        for e in data["edges"]:
            if e["rel"] == "fails_via" and e["from"] == dom_id and e not in edges:
                edges.append(e)
    print(f"Failure modes for {node_id} ({len(edges)}):")
    for e in edges:
        target = nodes.get(e["to"], {})
        print(f"  - {e['from']} --fails_via--> {e['to']}: {target.get('summary', e.get('note', ''))}")
    return 0


def cmd_neighbors(data: dict, node_id: str) -> int:
    nodes = index_nodes(data)
    if node_id not in nodes:
        print(f"Error: node '{node_id}' not found", file=sys.stderr)
        return 1
    edges = [e for e in data["edges"] if e["from"] == node_id or e["to"] == node_id]
    print(f"Neighbors of {node_id} ({len(edges)} edges):")
    for e in edges:
        print(f"  {e['from']} --{e['rel']}--> {e['to']}  ({e.get('note', '')})")
    return 0


def cmd_intent(data: dict, query: str) -> int:
    tax = load_intent_taxonomy()
    matches = search_intents(query, taxonomy=tax)
    if not matches:
        fb = classify_design_intent(query, taxonomy=tax)
        print(f"No canonical design intent matched '{query}'. Fallback bucket: {fb['intent_id']}")
        return 1
    nodes_by_id = index_nodes(data)
    tier_rank = {"preferred": 0, "standard": 1, "caution": 2, "collecting_data": 3}
    print(f"Design-intent matches for '{query}' ({len(matches)}):")
    for item in matches[:5]:
        iid = item["intent_id"]
        sec = ", ".join(item.get("secondary_domains") or [])
        dom_str = item["primary_domain"] + (f" (also {sec})" if sec else "")
        print(f"\n[{iid}] {item['label']}")
        print(f"  Domain:  {dom_str}")
        print(f"  Chapter: {item['target_chapter']}")
        print(f"  Summary: {item['summary']}")
        cids = list(item.get("challenges") or [])
        cids += [c for c in (data.get("_intent_challenges") or {}).get(iid, []) if c not in cids]
        for cid in cids:
            cn = nodes_by_id.get(cid)
            if cn:
                print(f"  Challenge: {cid}: {cn['name']}")
        # Collect competing resources + any ontology nodes carrying by_intent stats for this intent
        rids = list(item.get("competing_resources") or [])
        for n in data.get("nodes", []):
            eb = n.get("empirical_benchmarks") or {}
            if iid in (eb.get("by_intent") or {}) and n["id"] not in rids:
                rids.append(n["id"])
        ranked = []
        for rid in rids:
            rn = nodes_by_id.get(rid)
            ist = ((rn or {}).get("empirical_benchmarks") or {}).get("by_intent", {}).get(iid)
            if ist:
                key = (tier_rank.get(ist.get("preference_tier", ""), 4), -float(ist.get("composite_score", 0)), rid)
            else:
                key = (5, 0.0, rid)
            ranked.append((key, rid, rn, ist))
        ranked.sort(key=lambda x: x[0])
        verified_winners = [
            (rid, ist) for _, rid, _, ist in ranked
            if ist and ist.get("preference_tier") == "preferred"
        ]
        if verified_winners:
            w_rid, w_ist = verified_winners[0]
            print(
                f"  Verified empirical leader: {w_rid} "
                f"(tier=preferred score={w_ist['composite_score']} authors={w_ist['distinct_authors']} "
                f"samples={w_ist['samples']} median_min={w_ist['median_minutes']})"
            )
        else:
            print("  Verified empirical leader: none yet (curated default order applies)")
        print("  Competing vetted resources:")
        for _, rid, rn, ist in ranked:
            if rn:
                extra = f" [{rn['license']} / {rn['status']}]" if rn.get("license") else ""
                line = f"    - {rid}: {rn['name']}{extra}"
            else:
                line = f"    - {rid}"
            if ist:
                line += (
                    f" -> tier={ist['preference_tier']} score={ist['composite_score']} "
                    f"authors={ist['distinct_authors']} samples={ist['samples']} "
                    f"quality={ist['avg_quality']} median_min={ist['median_minutes']}"
                )
            print(line)
    return 0


def cmd_check(data: dict) -> int:
    nodes = index_nodes(data)
    errors: list[str] = []
    qrs = [n for n in data["nodes"] if n.get("kind") == "quick_reference"]
    if len(qrs) < 20:
        errors.append(f"Expected >= 20 quick_reference nodes, found {len(qrs)}")
    for n in qrs:
        qr = n.get("qr") or {}
        chapters = qr.get("chapters") or n.get("chapters") or []
        if not chapters:
            errors.append(f"{n['id']} has no chapters")
        for ch in chapters:
            if not (REPO_ROOT / ch).is_file():
                errors.append(f"{n['id']} missing chapter {ch}")
        for rid in qr.get("resources", []):
            if rid not in nodes:
                errors.append(f"{n['id']} references unknown resource node {rid}")
    challenges = [n for n in data["nodes"] if n.get("kind") in ("challenge", "micro_insight")]
    if "shard_manifest" in data:
        cfg = shard_store.load_config(REPO_ROOT)
        cerrs = shard_store.validate_config(cfg)
        errors += cerrs
        if not cerrs:
            serrs, sstats = shard_store.validate_shards(data, cfg, REPO_ROOT)
            errors += serrs
            seen_ch = 0
            for n in shard_store.iter_shard_nodes(REPO_ROOT):
                nodes[n["id"]] = {"id": n["id"]}
                seen_ch += n.get("kind") in ("challenge", "micro_insight")
            data = {**data, "_shard_challenges": seen_ch}
    linked = {e["from"] for e in data["edges"] if e["rel"] != "hands_off_to"} | {e["to"] for e in data["edges"] if e["rel"] != "hands_off_to"}
    for n in challenges:
        c = n.get("challenge") or {}
        if not all(c.get(k) for k in ("symptom", "fix", "micro_insights", "tradeoff", "sources")):
            errors.append(f"{n['id']} has an incomplete challenge record")
        if n["id"] not in linked:
            errors.append(f"{n['id']} has no solves/pairs_with/requires/constrains/trades_off_against edge")
    for item in load_intent_taxonomy().get("intents", []):
        for cid in item.get("challenges") or []:
            if cid not in nodes:
                errors.append(f"{item.get('intent_id')} references unknown challenge {cid}")
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print(f"qr.py --check PASS: {len(qrs)} quick-reference nodes and {len(challenges) + data.get('_shard_challenges', 0)} challenge nodes verified (router + shards).")
    return 0


# ---------------------------------------------------------------------------
# Indexed pre-flight lookup: cached SQLite FTS5 + graph adjacency
# ---------------------------------------------------------------------------
import hashlib
import math
import os
import tempfile
import time

try:
    import sqlite3
except ImportError:  # pragma: no cover
    sqlite3 = None

INDEX_VERSION = "4"  # bump to force a full rebuild
INDEXED_KINDS = {"challenge", "micro_insight", "failure_mode", "resource", "engine", "platform", "framework",
                 "tool", "quick_reference", "domain", "subdomain", "architecture", "template"}
KIT_KINDS = {"resource", "framework", "tool", "template", "architecture"}
KNOW_KINDS = ("challenge", "micro_insight", "failure_mode")
STOP = {"a", "an", "and", "are", "as", "at", "be", "build", "building", "by", "create", "creating", "for", "from",
        "game", "games", "get", "in", "into", "is", "it", "make", "making", "my", "of", "on", "or", "our", "the",
        "this", "to", "use", "using", "with", "your", "i", "want", "help", "new", "some", "that", "about", "me",
        "please", "can", "you", "we", "like", "simple", "small", "need", "app"}
SYN = {
    "hitbox": "hit collision", "juice": "feel hitstop shake", "juicy": "feel hitstop", "lag": "latency stutter",
    "laggy": "latency stutter", "hand": "hands tracking grab", "hands": "hand tracking grab", "jump": "jumping coyote",
    "jumping": "jump coyote", "stutter": "hitch frame pacing", "hitch": "stutter", "sound": "audio sfx",
    "audio": "sound music", "music": "audio", "camera": "damping", "physics": "rigid collision",
    "save": "saves persistence", "combat": "battle hit", "fps": "frame performance", "performance": "fps frame",
    "touch": "mobile haptics", "controller": "gamepad input", "gamepad": "controller", "sickness": "comfort locomotion",
    "nausea": "comfort locomotion", "locomotion": "comfort", "level": "pacing", "boss": "combat pacing",
}
PLATFORM_ALIASES = {
    "vr": "vr", "xr": "vr", "webxr": "vr", "openxr": "vr", "quest": "vr", "meta": None, "headset": "vr",
    "visionos": "vr", "pcvr": "vr", "vision pro": "vr", "mixed reality": "vr", "ar": "vr",
    "ios": "ios", "iphone": "ios", "ipad": "ios", "app store": "ios", "testflight": "ios",
    "android": "android", "google play": "android", "play store": "android",
    "mobile": "mobile", "phone": "mobile", "tablet": "mobile", "phones": "mobile",
    "pc": "pc", "desktop": "pc", "windows": "pc", "macos": "pc", "linux": "pc", "itch": "pc",
    "steam": "steam", "steamworks": "steam", "steam deck": "steam_deck", "steam_deck": "steam_deck", "deck": "steam_deck",
    "web": "web", "browser": "web", "webgl": "web", "html5": "web", "roblox": "roblox", "luau": "roblox",
    "console": "console", "switch": None,
}
PLATFORM_FAMILY = {
    "ios": ("ios", "mobile"), "android": ("android", "mobile"), "mobile": ("mobile", "ios", "android"),
    "pc": ("pc", "steam", "steam_deck"), "steam": ("steam", "pc", "steam_deck"), "steam_deck": ("steam_deck", "steam", "pc"),
    "vr": ("vr",), "web": ("web",), "roblox": ("roblox",), "console": ("console", "pc"),
}
PLATFORM_CHAPTER = {"vr": "engines/vr/PLAYBOOK.md", "ios": "engines/mobile/PLAYBOOK.md", "android": "engines/mobile/PLAYBOOK.md",
                    "mobile": "engines/mobile/PLAYBOOK.md", "pc": "engines/pc/PLAYBOOK.md", "steam": "engines/pc/PLAYBOOK.md",
                    "steam_deck": "engines/pc/PLAYBOOK.md", "web": "engines/webgl/PLAYBOOK.md",
                    "roblox": "lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md"}
CH_PLAT = {v: k for k, v in PLATFORM_CHAPTER.items()}
PLATFORM_NODE = {"vr": "engine_vr_xr_pack", "ios": "playbook_mobile_ios_android", "android": "playbook_mobile_ios_android",
                 "mobile": "playbook_mobile_ios_android", "pc": "playbook_pc_gaming", "steam": "playbook_pc_gaming",
                 "steam_deck": "playbook_pc_gaming", "web": "engine_webgl_pack", "roblox": "engine_roblox_pack"}
PLATFORM_INTENT = {"ios": ["ios_app_store_mobile_game"], "android": ["android_google_play_mobile_game"],
                   "mobile": ["ios_app_store_mobile_game", "android_google_play_mobile_game", "hud_and_mobile_ui"],
                   "pc": ["pc_steam_itch_publishing"], "steam": ["pc_steam_itch_publishing"],
                   "steam_deck": ["pc_steam_itch_publishing", "controller_prompts_input"],
                   "vr": ["vr_comfort_locomotion", "vr_rendering_and_headset_free_testing"]}
GENRE_ALIASES = {
    "platformer": "platformer", "platforming": "platformer", "obby": "platformer", "metroidvania": "platformer",
    "runner": "platformer", "rpg": "rpg", "jrpg": "rpg", "mmorpg": "rpg", "adventure": "rpg", "shooter": "shooter",
    "shooting": "shooter", "puzzle": "puzzle", "match3": "match3", "match 3": "match3", "match-3": "match3",
    "racing": "racing", "racer": "racing", "kart": "racing", "driving": "racing", "sports": "sports", "sport": "sports",
    "strategy": "strategy", "tower defense": "strategy", "rts": "strategy", "horror": "horror", "survival": "survival",
    "survivors": "survivors", "bullet heaven": "survivors", "sandbox": "sandbox", "simulator": "simulation",
    "simulation": "simulation", "tycoon": "simulation", "roleplay": "social", "social": "social",
    "visual novel": "visual_novel", "action": "action", "hack and slash": "action", "fighting": "fighting",
    "brawler": "fighting", "roguelike": "roguelike", "roguelite": "roguelike", "arcade": "arcade", "rhythm": "rhythm",
    "party": "party", "multiplayer": "multiplayer", "hand tracking": "vr_interaction", "hand-tracking": "vr_interaction",
    "grab": "vr_interaction", "grabbing": "vr_interaction",
}
GENRE_DOMAIN_HINTS = {
    "platformer": ["ch_platformer_forgiveness", "ch_rigid_body_stability", "ch_fixed_timestep_input", "ch_hit_impact"],
    "rpg": ["ch_turn_based_combat", "ch_pacing_director", "ch_difficulty_assist", "ch_adaptive_music"],
    "vr_interaction": ["ch_motion_jitter_filter", "ch_vr_headless_testing", "ch_vr_composition_layers_overdraw"],
}
NUM_RE = re.compile(r"\d")


def _toks(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9]+", (text or "").lower()) if len(t) > 1 and t not in STOP]


def _stem(t: str) -> str:
    for suf in ("ing", "es", "ed", "s"):
        if len(t) > len(suf) + 3 and t.endswith(suf):
            return t[: -len(suf)]
    return t


def _facets_in(text: str, table: dict) -> list[str]:
    low = " " + re.sub(r"[^a-z0-9_]+", " ", (text or "").lower()) + " "
    out: list[str] = []
    for key in sorted(table, key=len, reverse=True):
        k = " " + re.sub(r"[^a-z0-9_]+", " ", key) + " "
        if k in low:
            v = table[key]
            if v and v not in out:
                out.append(v)
            low = low.replace(k, " ")
    return out


# ---------------------------------------------------------------------------
# Per-shard incremental indexing.
#
# source_meta records (mtime_ns, size, sha256) for every source file: the global
# inputs (ontology.json, intent taxonomy, synapse config) and each shard JSONL.
# Every nodes/edges row records the source_file that produced it. When only shard
# files changed, just those shards' rows are deleted and re-inserted inside one
# transaction. A full rebuild happens only when a global input, the index schema
# version, or the FTS5 mode changes, or when the cache is missing or unreadable.
# ---------------------------------------------------------------------------
GLOBAL_SOURCES = ("ontology.json", "scripts/intent_taxonomy.json", "scripts/synapse_scoring_config.json")
INDEX_SCHEMA = "8-currency"  # currency marks and failed-attempt notes  # adds source_tier, source_validity, novelty_score, discovery_prior


def _rel(root: Path, f: Path) -> str:
    return f.relative_to(root).as_posix()


def _sources(root: Path) -> list[Path]:
    files = [root / g for g in GLOBAL_SOURCES]
    files += shard_store.shard_paths(root)
    return [f for f in files if f.is_file()]


def _stat_sources(root: Path) -> dict[str, tuple[int, int]]:
    out = {}
    for f in _sources(root):
        st = f.stat()
        out[_rel(root, f)] = (st.st_mtime_ns, st.st_size)
    return out


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _global_sig() -> str:
    return f"{INDEX_VERSION}|{INDEX_SCHEMA}|fts={os.environ.get('QR_NO_FTS5', '')}"


def _fingerprint(root: Path) -> str:
    """Legacy whole-corpus fingerprint (kept for diagnostics)."""
    h = hashlib.sha1(_global_sig().encode())
    for rel, (m, s) in sorted(_stat_sources(root).items()):
        h.update(f"{Path(rel).name}|{m}|{s};".encode())
    return h.hexdigest()


def _cache_path(root: Path) -> Path:
    d = root / ".cache"
    try:
        d.mkdir(exist_ok=True)
        if os.access(d, os.W_OK):
            return d / "qr_index.sqlite"
    except OSError:
        pass
    tag = hashlib.sha1(str(root.resolve()).encode()).hexdigest()[:12]
    return Path(tempfile.gettempdir()) / f"gbg_qr_index_{os.getuid() if hasattr(os, 'getuid') else 0}_{tag}.sqlite"


def _infer_platforms(n: dict) -> list[str]:
    if "platforms" in n:
        stored = list(n["platforms"])
        # ["unknown"] means no platform was determined; treat it like an unlabelled node.
        return [] if stored == ["unknown"] else stored
    eng = n.get("engine") or ""
    chs = " ".join((n.get("chapters") or []) + (n.get("playbooks") or []))
    nid = n.get("id", "")
    if nid == "engine_vr_xr_pack" or eng == "vr":
        return ["vr"]
    if nid == "playbook_pc_gaming":
        return ["pc"]
    if nid == "playbook_mobile_ios_android":
        return ["mobile"]
    specific = [p for key, p in (("engines/vr/", "vr"), ("engines/pc/", "pc"), ("engines/mobile/", "mobile")) if key in chs]
    if specific:
        return specific
    if n.get("domain") == "D18" and n.get("kind") in KIT_KINDS | {"failure_mode"}:
        return ["vr"]
    if eng == "roblox":
        return ["roblox"]
    if "engines/roblox/" in chs and not eng in ("godot", "webgl", "unity", "unreal", "pygame") and "CROSS_ENGINE" not in chs \
            and not any(x in chs for x in ("engines/godot", "engines/webgl", "engines/unity")):
        return ["roblox"]
    return []


def _infer_genres(n: dict) -> list[str]:
    if "genres" in n:
        return list(n["genres"])
    if n.get("kind") in KIT_KINDS or n.get("kind") == "failure_mode":
        return _facets_in(n.get("id", "").replace("_", " ") + " " + n.get("name", ""), GENRE_ALIASES)
    return []


def _payload(n: dict) -> dict:
    keep = ("id", "name", "kind", "domain", "summary", "chapters", "playbooks", "challenge", "license", "status",
            "engine", "intents", "platforms", "genres", "tags", "synapse", "superseded_by", "stage", "failure",
            "currency", "attempt_notes")
    p = {k: n[k] for k in keep if k in n}
    eb = n.get("empirical_benchmarks")
    if eb:
        p["tier"] = eb.get("preference_tier")
        p["score"] = eb.get("composite_score")
    qr = n.get("qr") or {}
    if qr:
        p["chapters"] = qr.get("chapters") or n.get("chapters") or []
        p["resources"] = qr.get("resources") or []
    return p


def _hot(n: dict) -> bool:
    syn = n.get("synapse")
    if syn is not None and (syn.get("status") != "active" or n.get("superseded_by")):
        return False
    if n.get("status") in ("rejected", "watch"):
        return False
    return n.get("kind") in INDEXED_KINDS


def _subplatform_words(n: dict, plats: list[str]) -> list[str]:
    mention = " ".join([n.get("id", "").replace("_", " "), n.get("name", ""), n.get("summary", "") or "",
                       " ".join(n.get("tags") or [])]).lower()
    return [w for w, parent, keys in (("steam deck", "pc", ("steam deck", "steam_deck", "deck")),
                                      ("steam", "pc", ("steam",)),
                                      ("ios", "mobile", ("ios", "iphone", "ipad")),
                                      ("android", "mobile", ("android",)))
            if parent in plats and any(k in mention for k in keys)]


def _index_text(n: dict, plats: list[str], gens: list[str]) -> tuple[str, str, str]:
    c = n.get("challenge") or {}
    name = f"{n.get('name', '')} {n['id'].replace('_', ' ')}"
    # Platforms are stored in the six-value vocabulary, so keep sub-platform words searchable
    # when the node itself mentions them (Steam Deck, iOS, Android).
    _mention = " ".join([n.get("id", "").replace("_", " "), n.get("name", ""), n.get("summary", "") or "",
                         " ".join(n.get("tags") or [])]).lower()
    _sub = _subplatform_words(n, plats)
    tags = " ".join(list(n.get("tags") or []) + [p.replace("_", " ") for p in plats] + _sub + [g.replace("_", " ") for g in gens]
                    + [i.replace("_", " ") for i in n.get("intents") or []])
    if c:
        body = " ".join([c.get("symptom", ""), c.get("fix", ""), " ".join(c.get("micro_insights") or []), c.get("tradeoff", "")])
    else:
        body = n.get("summary", "") or ""
    f = n.get("failure")
    if f:
        body += " " + " ".join([f.get("symptom_plain", ""), f.get("root_cause_principle", "")] + list(f.get("symptom_signals") or []))
    return name, tags, body


class _IndexWriter:
    """Inserts node, facet, FTS and edge rows, tagging each with its source file."""

    def __init__(self, db, fts: bool, floor: float, now, start_rid: int = 1, cfg: dict | None = None):
        self.db, self.fts, self.floor, self.now, self.cfg = db, fts, floor, now, cfg
        self.next_rid = start_rid
        self.nrows, self.frows, self.trows, self.erows = [], [], [], []

    def edge(self, e: dict, source: str) -> None:
        self.erows.append((e["from"], e["rel"], e["to"], e.get("note", ""), source))

    def node(self, n: dict, sharded: bool, source: str) -> None:
        rid = self.next_rid
        self.next_rid += 1
        syn = n.get("synapse") or {}
        hot = 1 if _hot(n) else 0
        plats, gens = _infer_platforms(n), _infer_genres(n)
        w = float(syn.get("utility_weight", 1.0))
        lv = syn.get("last_validated", "")
        hl = int(syn.get("decay_half_life_days", 0) or 0)
        prio = -shard_store.effective_rank_weight(syn, self.cfg, self.now, self.floor) if syn else -1.0
        if syn and "currency" in n:
            import node_currency
            prio *= node_currency.rank_factor(n)
        if syn and "source_validity" in syn:
            tier, sv, nv = syn.get("source_tier"), float(syn["source_validity"]), float(syn["novelty_score"])
            dp = round(shard_store.discovery_prior(syn, self.cfg), 4)
        else:
            tier, sv, nv, dp = None, None, None, None
        kind, dom = n.get("kind"), n.get("domain") or ""
        data = _payload(n)
        if not sharded and n.get("qr"):
            data["qr"] = n["qr"]
        self.nrows.append((rid, n["id"], kind, dom, hot, w, lv, hl, prio, tier, sv, nv, dp, " ".join(plats), " ".join(gens),
                           json.dumps(data, ensure_ascii=False, separators=(",", ":")), source))
        if sharded:
            for e in n.get("edges") or []:
                self.edge(e, source)
        if sharded and kind in KNOW_KINDS:
            self.frows.append((f"s:{dom}:{kind}", prio, rid))
        if hot and (kind in KNOW_KINDS or kind in KIT_KINDS):
            grp = "k" if kind in KNOW_KINDS else "r"
            name, tags, body = _index_text(n, plats, gens)
            fac = " ".join([f"xq{grp}"] + [f"x{grp}p{p}" for p in plats] + [f"x{grp}g{g}" for g in gens])
            self.trows.append((rid, name, tags, body, fac) if self.fts else (rid, f"{name} {name} {tags} {tags} {body}", fac))
            for p in plats:
                self.frows.append((f"{grp}p:{p}", prio, rid))
            for w in _subplatform_words(n, plats):
                alias = {"steam deck": "steam_deck"}.get(w, w)
                if alias not in plats:
                    self.frows.append((f"{grp}p:{alias}", prio, rid))
            for g in gens:
                self.frows.append((f"{grp}g:{g}", prio, rid))
            if grp == "k" and dom:
                self.frows.append((f"kd:{dom}", prio, rid))
            for i in n.get("intents") or []:
                self.frows.append((f"{grp}i:{i}", prio, rid))
        if len(self.nrows) >= 5000:
            self.flush()

    def flush(self) -> None:
        db = self.db
        db.executemany("INSERT INTO nodes VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", self.nrows)
        db.executemany("INSERT OR IGNORE INTO facets VALUES(?,?,?)", self.frows)
        if self.fts:
            db.executemany("INSERT INTO fts(rowid,name,tags,body,fac) VALUES(?,?,?,?,?)", self.trows)
        else:
            db.executemany("INSERT INTO docs VALUES(?,?,?)", self.trows)
        db.executemany("INSERT INTO edges VALUES(?,?,?,?,?)", self.erows)
        self.nrows.clear(); self.frows.clear(); self.trows.clear(); self.erows.clear()


def _create_schema(db, want_fts: bool) -> bool:
    db.executescript("""
    CREATE TABLE meta(k TEXT PRIMARY KEY, v TEXT);
    CREATE TABLE source_meta(path TEXT PRIMARY KEY, mtime_ns INTEGER, size INTEGER, sha256 TEXT, kind TEXT);
    CREATE TABLE nodes(rid INTEGER PRIMARY KEY, id TEXT UNIQUE, kind TEXT, domain TEXT, hot INTEGER,
      w REAL, lv TEXT, hl INTEGER, prio REAL, source_tier TEXT, source_validity REAL, novelty_score REAL,
      discovery_prior REAL, plats TEXT, gens TEXT, data TEXT, source_file TEXT);
    CREATE TABLE facets(facet TEXT, prio REAL, rid INTEGER, PRIMARY KEY(facet, prio, rid)) WITHOUT ROWID;
    CREATE TABLE edges(a TEXT, rel TEXT, b TEXT, note TEXT, source_file TEXT);
    """)
    fts = want_fts
    if fts:
        try:
            db.execute("CREATE VIRTUAL TABLE fts USING fts5(name, tags, body, fac, content='', "
                       "contentless_delete=1, tokenize='porter unicode61')")
        except sqlite3.OperationalError:
            fts = False
    if not fts:
        db.execute("CREATE TABLE docs(rid INTEGER PRIMARY KEY, text TEXT, fac TEXT)")
    return fts


def _record_sources(db, root: Path, rels) -> None:
    rows = []
    for rel in rels:
        p = root / rel
        st = p.stat()
        kind = "shard" if rel.startswith("ontology/shards/") else "global"
        rows.append((rel, st.st_mtime_ns, st.st_size, _sha(p), kind))
    db.executemany("INSERT OR REPLACE INTO source_meta VALUES(?,?,?,?,?)", rows)


def _meta_rows(root: Path, router: dict, fts: bool, cfg: dict) -> dict:
    man = router.get("shard_manifest") or {}
    return {
        "fp": _fingerprint(root), "fts": "1" if fts else "0", "cfg": json.dumps(cfg),
        "schema": INDEX_SCHEMA, "global_sig": _global_sig(),
        "shards": json.dumps(man.get("shards") or {}),
        "intents": json.dumps(load_intent_taxonomy(root / "scripts" / "intent_taxonomy.json")),
        "qrs": json.dumps([n["id"] for n in router.get("nodes", []) if n.get("kind") == "quick_reference"]),
    }


def build_index(root: Path, cache: Path, fp: str | None = None) -> None:
    """Full rebuild into a temp file, then atomic replace."""
    router = json.loads((root / "ontology.json").read_text(encoding="utf-8"))
    fd, tmp = tempfile.mkstemp(prefix="qr_index_", suffix=".tmp", dir=str(cache.parent))
    os.close(fd)
    db = sqlite3.connect(tmp)
    try:
        db.executescript("PRAGMA journal_mode=OFF; PRAGMA synchronous=OFF;")
        fts = _create_schema(db, not os.environ.get("QR_NO_FTS5"))
        cfg = shard_store.load_config(root)
        wr = _IndexWriter(db, fts, cfg["decay"]["floor"], shard_store.today(), cfg=cfg)
        for e in router.get("edges", []):
            wr.edge(e, "ontology.json")
        for n in router.get("nodes", []):
            wr.node(n, False, "ontology.json")
        for path in shard_store.shard_paths(root):
            rel = _rel(root, path)
            with path.open(encoding="utf-8") as fh:
                for line in fh:
                    if line.strip():
                        wr.node(json.loads(line), True, rel)
        wr.flush()
        db.executescript("CREATE INDEX edges_a ON edges(a); CREATE INDEX edges_b ON edges(b); "
                         "CREATE INDEX nodes_src ON nodes(source_file); CREATE INDEX edges_src ON edges(source_file);")
        if fts:
            db.execute("INSERT INTO fts(fts) VALUES('optimize')")
        db.executemany("INSERT INTO meta VALUES(?,?)", _meta_rows(root, router, fts, cfg).items())
        _record_sources(db, root, _stat_sources(root))
        db.commit()
        db.close()
        os.replace(tmp, cache)
    except BaseException:
        db.close()
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def _delete_source_rows(db, rel: str, fts: bool) -> None:
    rids = [r[0] for r in db.execute("SELECT rid FROM nodes WHERE source_file=?", (rel,))]
    if rids:
        db.executemany("DELETE FROM facets WHERE rid=?", [(r,) for r in rids])
        if fts:
            db.executemany("DELETE FROM fts WHERE rowid=?", [(r,) for r in rids])
        else:
            db.executemany("DELETE FROM docs WHERE rid=?", [(r,) for r in rids])
        db.execute("DELETE FROM nodes WHERE source_file=?", (rel,))
    db.execute("DELETE FROM edges WHERE source_file=?", (rel,))


def refresh_shards(root: Path, cache: Path, changed: list[str], removed: list[str], touched_same: list[str]) -> None:
    """Delete and re-insert only the changed shard files inside one transaction."""
    db = sqlite3.connect(cache, timeout=30, isolation_level=None)
    try:
        db.execute("BEGIN IMMEDIATE")
        fts = db.execute("SELECT v FROM meta WHERE k='fts'").fetchone()[0] == "1"
        cfg = shard_store.load_config(root)
        start = (db.execute("SELECT max(rid) FROM nodes").fetchone()[0] or 0) + 1
        wr = _IndexWriter(db, fts, cfg["decay"]["floor"], shard_store.today(), start, cfg=cfg)
        for rel in removed:
            _delete_source_rows(db, rel, fts)
            db.execute("DELETE FROM source_meta WHERE path=?", (rel,))
        for rel in changed:
            _delete_source_rows(db, rel, fts)
            with (root / rel).open(encoding="utf-8") as fh:
                for line in fh:
                    if line.strip():
                        wr.node(json.loads(line), True, rel)
        wr.flush()
        _record_sources(db, root, list(changed) + list(touched_same))
        db.execute("INSERT OR REPLACE INTO meta VALUES('fp', ?)", (_fingerprint(root),))
        db.execute("COMMIT")
    except BaseException:
        try:
            db.execute("ROLLBACK")
        except sqlite3.Error:
            pass
        raise
    finally:
        db.close()


def _plan_refresh(root: Path, cache: Path) -> tuple[str, dict]:
    """Return ('reuse'|'incremental'|'full', details)."""
    if not cache.is_file():
        return "full", {}
    db = None
    try:
        db = sqlite3.connect(cache.resolve().as_uri() + "?mode=ro", uri=True)
        meta = dict(db.execute("SELECT k, v FROM meta").fetchall())
        if meta.get("schema") != INDEX_SCHEMA or meta.get("global_sig") != _global_sig():
            return "full", {}
        stored = {r[0]: (r[1], r[2], r[3], r[4]) for r in
                  db.execute("SELECT path, mtime_ns, size, sha256, kind FROM source_meta")}
    except sqlite3.DatabaseError:
        return "full", {}
    finally:
        if db is not None:
            db.close()
    current = _stat_sources(root)
    for rel in GLOBAL_SOURCES:
        old, new = stored.get(rel), current.get(rel)
        if (old is None) != (new is None):
            return "full", {}
        if old is not None and (old[0], old[1]) != new and old[2] != _sha(root / rel):
            return "full", {}
    changed, touched_same, removed = [], [], []
    for rel, st in current.items():
        if not rel.startswith("ontology/shards/"):
            if rel in stored and (stored[rel][0], stored[rel][1]) != st:
                touched_same.append(rel)  # global file re-saved with identical content
            continue
        old = stored.get(rel)
        if old is None:
            changed.append(rel)
        elif (old[0], old[1]) != st:
            (touched_same if old[2] == _sha(root / rel) else changed).append(rel)
    for rel, old in stored.items():
        if old[3] == "shard" and rel not in current:
            removed.append(rel)
    details = {"changed": sorted(changed), "removed": sorted(removed), "touched_same": sorted(touched_same)}
    if changed or removed or touched_same:
        return "incremental", details
    return "reuse", details


class PreflightIndex:
    def __init__(self, root: Path = REPO_ROOT, cache: Path | None = None):
        self.root = Path(root)
        self.cache = cache or _cache_path(self.root)
        self.rebuilt = False
        self.refresh_mode = "reuse"
        self.refreshed_sources: list[str] = []
        mode, details = _plan_refresh(self.root, self.cache)
        if mode == "incremental":
            try:
                refresh_shards(self.root, self.cache, details["changed"], details["removed"], details["touched_same"])
                self.rebuilt = True
                self.refresh_mode = "incremental"
                self.refreshed_sources = details["changed"] + details["removed"]
                mode = "reuse"
            except (sqlite3.DatabaseError, sqlite3.IntegrityError, OSError, ValueError, KeyError):
                mode = "full"  # e.g. a duplicate id across shards: let the full build surface it consistently
        if mode == "full":
            build_index(self.root, self.cache)
            self.rebuilt = True
            self.refresh_mode = "full"
        self.db = self._open()
        if self.db is None:
            build_index(self.root, self.cache)
            self.db = self._open()
            self.rebuilt = True
            self.refresh_mode = "full"
        self._load()

    def _open(self):
        if not self.cache.is_file():
            return None
        db = None
        try:
            db = sqlite3.connect(self.cache.resolve().as_uri() + "?mode=ro", uri=True)
            row = db.execute("SELECT v FROM meta WHERE k='schema'").fetchone()
            if row and row[0] == INDEX_SCHEMA:
                return db
        except sqlite3.DatabaseError:
            pass
        if db is not None:
            db.close()
        return None


    def _load(self):
        m = dict(self.db.execute("SELECT k, v FROM meta").fetchall())
        self.fts = m["fts"] == "1"
        self.cfg = json.loads(m["cfg"])
        self.shards = json.loads(m["shards"])
        self.taxonomy = json.loads(m["intents"])
        self.intents = {i["intent_id"]: i for i in self.taxonomy.get("intents", [])}
        self.qr_ids = json.loads(m["qrs"])
        self.floor = self.cfg["decay"]["floor"]
        self.now = shard_store.today()
        self._inv = None
        self._memo: dict = {}

    def close(self):
        self.db.close()

    def _row(self, r):
        rid, nid, kind, dom, hot, w, lv, hl, tier, sv, nv, dp, plats, gens, data = r
        dec = shard_store.decay_factor(lv, hl, self.now, self.floor) if hl else 1.0
        syn = None
        if sv is not None:
            d = json.loads(data)
            ds = d.get("synapse") or {}
            syn = {"utility_weight": w, "source_validity": sv, "novelty_score": nv,
                   "helpful_count": ds.get("helpful_count", 0), "unhelpful_count": ds.get("unhelpful_count", 0)}
            eff = shard_store.blended_weight(syn, self.cfg) * dec
        else:
            eff = w * dec
        cf = 1.0
        if '"currency"' in data:
            import node_currency
            cf = node_currency.rank_factor(json.loads(data))
            eff *= cf
        return {"rid": rid, "id": nid, "kind": kind, "domain": dom, "hot": hot, "eff": eff, "decay": dec,
                "tier": tier, "sv": sv, "nv": nv, "dp": dp, "_syn": syn, "cf": cf,
                "plats": plats.split(), "gens": gens.split(), "_data": data}

    _COLS = "rid,id,kind,domain,hot,w,lv,hl,source_tier,source_validity,novelty_score,discovery_prior,plats,gens,data"

    def by_rid(self, rid):
        n = self._memo.get(rid)
        if n is None:
            r = self.db.execute(f"SELECT {self._COLS} FROM nodes WHERE rid=?", (rid,)).fetchone()
            n = self._memo[rid] = self._row(r)
            self._memo[n["id"]] = n
        return n

    def by_id(self, nid):
        n = self._memo.get(nid, False)
        if n is False:
            r = self.db.execute(f"SELECT {self._COLS} FROM nodes WHERE id=?", (nid,)).fetchone()
            n = self._row(r) if r else None
            self._memo[nid] = n
            if n:
                self._memo[n["rid"]] = n
        return n

    @staticmethod
    def data(n):
        d = n.get("d")
        if d is None:
            d = n["d"] = json.loads(n["_data"])
        return d

    def facet(self, key, limit):
        return [r[0] for r in self.db.execute("SELECT rid FROM facets WHERE facet=? LIMIT ?", (key, limit))]

    def facet_count(self, key):
        return self.db.execute("SELECT count(*) FROM facets WHERE facet=?", (key,)).fetchone()[0]

    def edges(self, nid, limit=40):
        out = self.db.execute("SELECT a,rel,b,note FROM edges WHERE a=? LIMIT ?", (nid, limit)).fetchall()
        out += self.db.execute("SELECT a,rel,b,note FROM edges WHERE b=? LIMIT ?", (nid, limit)).fetchall()
        return out

    def search(self, terms: list[str], limit: int, fac: list[str] | None = None) -> list[tuple[int, float]]:
        terms = list(dict.fromkeys(t for t in terms if t.isalnum()))[:24]
        if not terms:
            return []
        if self.fts:
            q = "{name tags body} : (" + " OR ".join(f'"{t}"' for t in terms) + ")"
            if fac:
                q = f"{q} AND fac : (" + " OR ".join(f'"{f}"' for f in fac) + ")"
            rows = self.db.execute("SELECT rowid, bm25(fts, 3.0, 2.5, 1.0, 0.0) FROM fts WHERE fts MATCH ? ORDER BY 2 LIMIT ?",
                                   (q, limit)).fetchall()
            return [(r, -s) for r, s in rows]
        if self._inv is None:
            inv: dict[str, list] = {}
            lens, facs = {}, {}
            for rid, text, fc in self.db.execute("SELECT rid, text, fac FROM docs"):
                facs[rid] = set(fc.split())
                tf: dict[str, int] = {}
                toks = _toks(text)
                for t in toks:
                    s = _stem(t)
                    tf[s] = tf.get(s, 0) + 1
                lens[rid] = len(toks)
                for s, c in tf.items():
                    inv.setdefault(s, []).append((rid, c))
            self._inv = (inv, lens, sum(lens.values()) / max(1, len(lens)), facs)
        inv, lens, avg, facs = self._inv
        want = set(fac or [])
        N = len(lens)
        sc: dict[int, float] = {}
        for t in dict.fromkeys(_stem(t) for t in terms):
            post = inv.get(t)
            if not post:
                continue
            idf = math.log(1 + (N - len(post) + 0.5) / (len(post) + 0.5))
            for rid, c in post:
                if want and want.isdisjoint(facs[rid]):
                    continue
                sc[rid] = sc.get(rid, 0.0) + idf * c * 2.2 / (c + 1.2 * (0.25 + 0.75 * lens[rid] / avg))
        return sorted(sc.items(), key=lambda x: -x[1])[:limit]


def _plat_aff(node_p: list[str], want: list[str]) -> float:
    if not want:
        return 1.0
    if not node_p:
        return 1.0
    if any(p in node_p for p in want):
        return 2.2
    fam = {f for w in want for f in PLATFORM_FAMILY.get(w, (w,))}
    if any(p in fam for p in node_p):
        return 1.6
    return 0.12


def _gen_aff(node_g: list[str], want: list[str]) -> float:
    if not node_g:
        return 1.0
    if not want:
        return 0.75
    return 3.2 if any(g in node_g for g in want) else 0.2


_PARAM_RE = re.compile(r"\d+(?:\.\d+)?\s*(?:ms|s\b|sec|fps|hz|px|pixel|%|db|lufs|units?|m\b|cm|degrees|°|frames?|x\b|mb|kb|kbps|days?|testers|tiles?)", re.I)


def _clip(s: str, n: int) -> str:
    s = " ".join(str(s).split())
    return s if len(s) <= n else s[: n - 3].rstrip(" ,;:") + "..."


def _est_tokens(s: str, cpt: int = 4) -> int:
    return max(math.ceil(len(s) / cpt), math.ceil(len(s.split()) * 1.33))


STABILITY_GATE = ("GATE stability before polish: pass every glitch self-check (no script errors, no desync, no save loss, "
                  "input works on every target device, perf budget met) before finesse or visual polish. Then aim for "
                  "Roblox-compatible visual quality comparable to classic top-down action-adventure games, original art only.")
STABILITY_GATE_SHORT = "GATE stability before polish: pass all glitch self-checks first; then original art only."


def preflight(idx: PreflightIndex, assignment: str, platform: str | None = None, genre: str | None = None,
              budget: int | None = None, timing: dict | None = None,
              min_validity: float | None = None, prefer_novel: bool = False) -> str:
    t0 = time.perf_counter()
    pf = idx.cfg["preflight"]
    budget = max(pf["min_budget_tokens"], budget or pf["default_budget_tokens"])
    cpt = pf["chars_per_token"]
    plats = _facets_in(platform, PLATFORM_ALIASES) if platform else _facets_in(assignment, PLATFORM_ALIASES)
    gens = _facets_in(genre, GENRE_ALIASES) if genre else _facets_in(assignment, GENRE_ALIASES)
    if platform and not plats and platform.lower() in idx.cfg["facets"]["platforms"]:
        plats = [platform.lower()]
    if genre and not gens and genre.lower() in idx.cfg["facets"]["genres"]:
        gens = [genre.lower()]
    # most specific platform first
    if "mobile" in plats and ("ios" in plats or "android" in plats):
        plats = [p for p in plats if p != "mobile"]
    if "steam_deck" in plats:
        plats = ["steam_deck"] + [p for p in plats if p not in ("steam_deck", "pc", "steam")]
    base_terms = _toks(f"{assignment} {platform or ''} {genre or ''}")
    terms = list(base_terms)
    for t in base_terms:
        terms += SYN.get(t, "").split()
    for p in plats:
        if p not in terms:
            terms += p.split("_")
    for g in gens:
        terms += [x for x in g.split("_") if x not in terms]

    # intents
    query = f"{assignment} {platform or ''} {genre or ''}"
    qset = set(base_terms)
    irel: dict[str, float] = {}
    primary = classify_design_intent(query, taxonomy=idx.taxonomy)
    if primary.get("is_canonical"):
        irel[primary["intent_id"]] = 1.0
    scored_i = []
    for iid, it in idx.intents.items():
        bag = set(_toks(" ".join([iid.replace("_", " "), it.get("label", "")] + list(it.get("aliases") or []) + list(it.get("keywords") or []))))
        hit = len(qset & bag)
        if hit >= 2:
            scored_i.append((hit, iid))
    for hit, iid in sorted(scored_i, reverse=True)[:3]:
        irel.setdefault(iid, min(0.8, 0.25 * hit))
    for p in plats:
        for j, iid in enumerate(PLATFORM_INTENT.get(p, [])):
            if iid in idx.intents:
                irel.setdefault(iid, 0.45 if j == 0 else 0.35)

    rel: dict[int, float] = {}

    def bump(rid, v):
        rel[rid] = rel.get(rid, 0.0) + v

    lim = pf["candidate_limit"]
    hits = dict(idx.search(terms, lim, ["xqk"]))
    hits.update(idx.search(terms, max(20, lim // 4), ["xqr"]))
    fsets = [("p", PLATFORM_FAMILY.get(p, (p,))) for p in plats] + [("g", (g,)) for g in gens]
    # Relevance-ranked candidates inside each requested facet, so big facets are not sampled by weight alone.
    for kind_f, fs in fsets:
        for grp, k in (("k", max(20, lim // 3)), ("r", 15)):
            for rid, s in idx.search(terms, k, [f"x{grp}{kind_f}{f}" for f in fs]):
                hits[rid] = max(hits.get(rid, 0.0), s)
    top = max(hits.values()) if hits else 1.0
    for rid, s in hits.items():
        bump(rid, s / (top or 1.0))
    fl = pf["facet_limit"]
    for p in plats:
        for j, f in enumerate(PLATFORM_FAMILY.get(p, (p,))):
            for grp in ("k", "r"):
                for rid in idx.facet(f"{grp}p:{f}", fl):
                    rel.setdefault(rid, 0.0)
    for g in gens:
        for grp in ("k", "r"):
            for rid in idx.facet(f"{grp}g:{g}", fl):
                rel.setdefault(rid, 0.0)
        for nid in GENRE_DOMAIN_HINTS.get(g, []):
            n = idx.by_id(nid)
            if n and n["hot"]:
                bump(n["rid"], 0.6)
    for rid in list(rel):
        n = idx.by_rid(rid)
        for p in plats:
            fam = PLATFORM_FAMILY.get(p, (p,))
            if p in n["plats"]:
                bump(rid, 0.45)
            elif any(f in n["plats"] for f in fam):
                bump(rid, 0.25)
        if gens and any(g in n["gens"] for g in gens):
            bump(rid, 0.7)
    for iid, w in irel.items():
        it = idx.intents[iid]
        for grp in ("k", "r"):
            for rid in idx.facet(f"{grp}i:{iid}", fl):
                bump(rid, 0.6 * w)
        for nid in it.get("challenges") or []:
            n = idx.by_id(nid)
            if n and n["hot"]:
                bump(n["rid"], 0.5 * w)
        for j, nid in enumerate(it.get("competing_resources") or []):
            n = idx.by_id(nid)
            if n and n["hot"] and n["kind"] in KIT_KINDS:
                bump(n["rid"], (0.9 - 0.05 * j) * w)
        for rid in idx.facet(f"kd:{it.get('primary_domain')}", fl // 3 or 1):
            bump(rid, 0.15 * w)

    # always-relevant craft defaults when the query is thin
    if len(rel) < 8:
        for dom in ("D02", "D05", "D10", "D13"):
            for rid in idx.facet(f"kd:{dom}", 4):
                bump(rid, 0.1)

    facet_words = {x for p in plats for x in p.split("_")} | {x for g in gens for x in g.split("_")}
    stems = {_stem(t) for t in base_terms if t not in facet_words and t not in PLATFORM_ALIASES}

    def score(rid):
        n = idx.by_rid(rid)
        r = rel[rid]
        aff = _plat_aff(n["plats"], plats) * _gen_aff(n["gens"], gens)
        return r * aff, n

    def cover(n):
        d = idx.data(n)
        if not stems:
            return 0.0
        txt = " ".join([d.get("name", ""), " ".join(d.get("tags") or []), n["id"].replace("_", " ")])
        have = {_stem(t) for t in _toks(txt)}
        return len(stems & have) / len(stems)

    pre_sorted = sorted((score(rid) for rid in rel), key=lambda x: -x[0])
    pool = pre_sorted[:80]
    final: dict[int, float] = {}
    for r, n in pool:
        final[n["rid"]] = r * (1 + cover(n))

    # one-hop graph expansion from the strongest candidates
    seeds = sorted(final, key=lambda k: -final[k])[:12]
    seed_edges = {}
    for k in seeds:
        n = idx.by_rid(k)
        es = seed_edges[n["id"]] = idx.edges(n["id"])
        for a, rl, b, _ in es:
            if rl in ("fix_conflicts_with", "supersedes"):
                continue
            o = idx.by_id(b if a == n["id"] else a)
            if not o or not o["hot"] or o["kind"] not in KNOW_KINDS and o["kind"] not in KIT_KINDS:
                continue
            aff = _plat_aff(o["plats"], plats) * _gen_aff(o["gens"], gens)
            share = 0.35 if rl in ("solves", "pairs_with", "requires", "fails_via", "trades_off_against") else 0.1
            if rl in ("constrains",):
                share = 0.2
            final[o["rid"]] = final.get(o["rid"], 0.0) + share * final[k] * min(aff, 1.3) * (0.5 if aff < 1 else 1) \
                + (0 if o["rid"] in final else 0.05 * aff)
    for p in plats[:1]:
        pn = PLATFORM_NODE.get(p)
        for a, rl, b, _ in idx.edges(pn, 80) if pn else []:
            o = idx.by_id(b if a == pn else a)
            if o and o["hot"] and (o["kind"] in KIT_KINDS or o["kind"] in KNOW_KINDS):
                aff = _plat_aff(o["plats"], plats) * _gen_aff(o["gens"], gens)
                final[o["rid"]] = final.get(o["rid"], 0.0) + 0.3 * min(aff, 1.5)

    ranked = []
    for rid, r in final.items():
        n = idx.by_rid(rid)
        if not n["hot"]:
            continue
        if min_validity is not None and n["sv"] is not None and n["sv"] < min_validity:
            continue
        ew = n["eff"]
        if prefer_novel and n["_syn"] is not None:
            ew = shard_store.blended_weight(n["_syn"], idx.cfg, prefer_novel=True) * n["decay"] * n.get("cf", 1.0)
        n["rank_w"] = ew
        s = r * ew
        if n["kind"] in KIT_KINDS:
            d = idx.data(n)
            s *= {"default": 1.25, "recommended": 1.25, "vetted": 1.1, "caveated": 0.8, "caveat": 0.8}.get(d.get("status"), 1.0)
            s *= {"preferred": 1.5, "caution": 0.5}.get(d.get("tier"), 1.0)
        ranked.append((s, r, n))
    ranked.sort(key=lambda x: (-x[0], x[2]["id"]))
    know = [x for x in ranked if x[2]["kind"] in KNOW_KINDS]
    # When a platform and a genre are both requested, genre-tagged nodes can fill every
    # early slot. Mix in up to two entries written only for the requested platform family.
    if plats and gens and plats[0] not in ("pc", "roblox"):
        p0 = plats[0]
        fam = set(PLATFORM_FAMILY.get(p0, (p0,)))
        if fam & {"ios", "android", "mobile"}:
            fam |= {"ios", "android", "mobile"}
        spec = [x for x in know if x[2]["plats"] and set(x[2]["plats"]) <= fam]
        def _specific(x):
            if p0 in x[2]["plats"] or p0 in ("mobile",):
                return False
            words = {"steam deck": "steam_deck"}
            aliases = {words.get(w, w) for w in _subplatform_words(idx.data(x[2]), x[2]["plats"])}
            return p0 not in aliases
        spec = sorted(spec, key=_specific)[:2]
        for slot, x in zip((1, 3), spec):
            i = next(j for j, y in enumerate(know) if y is x)
            if i > slot:
                know.insert(slot, know.pop(i))
    kits = [x for x in ranked if x[2]["kind"] in KIT_KINDS]

    def edges_of(n):
        if n["id"] not in seed_edges:
            seed_edges[n["id"]] = idx.edges(n["id"])
        return seed_edges[n["id"]]

    sections: list[tuple[str, list[str], float]] = []
    # 1 footguns
    foot, used = [], set()
    for s, r, n in know:
        if len(foot) >= 8:
            break
        d = idx.data(n)
        c = d.get("challenge")
        linked = {(b if a == n["id"] else a) for a, rl, b, _ in edges_of(n) if rl in ("fails_via", "solves")}
        if not c and linked & used:
            continue
        used.add(n["id"])
        rw = n.get("rank_w", n["eff"])
        wtag = f" [{rw:.2f}]" if abs(rw - 1) > 0.005 else ""
        if c:
            foot.append(f"- ({n['id']}){wtag} {c['symptom'].rstrip('.')}. Do: {_clip(c['fix'], 230)}")
        else:
            note = next((nt for a, rl, b, nt in edges_of(n) if rl == "solves" and nt), "")
            foot.append(f"- {d['name']} ({n['id']}){wtag}: {_clip(d.get('summary', ''), 200)}" + (f" Do: {_clip(note, 120)}" if note else ""))
    sections.append(("Top Failure Modes & Footguns to Avoid Before Writing Line 1", foot, 0.34))

    # 2 parameters
    params = []
    chs = [x for x in know if idx.data(x[2]).get("challenge")][:8]
    queues, extra = [], []
    allch = [x for x in know if idx.data(x[2]).get("challenge")][:14]
    for s, r, n in allch:
        mi = idx.data(n)["challenge"]["micro_insights"]
        nums = [m for m in mi if _PARAM_RE.search(m)] or [m for m in mi if NUM_RE.search(m)]
        if nums:
            queues.append((n["id"], nums[:3]))
        extra += [f"- ({n['id']}) {_clip(m, 240)}" for m in mi if m not in nums][:1]
    for depth in range(3):
        for nid, mi in queues:
            if depth < len(mi):
                params.append(f"- ({nid}) {_clip(mi[depth], 240)}")
    params.sort(key=lambda l: not _PARAM_RE.search(l))
    params += extra
    sections.append(("Proven Micro-Parameters & Feel Tweaks", params[:12], 0.30))

    # 3 kits
    kl = []
    for s, r, n in kits[:6]:
        d = idx.data(n)
        lic = f" [{d['license']}/{d.get('status', '')}]" if d.get("license") else ""
        tight = budget < 900
        line = f"- {_clip(d['name'], 70)} ({n['id']}){lic}: {_clip(re.split(r' Audited at| audited ', d.get('summary', ''))[0], 80 if tight else 130)}"
        rels = []
        why = ""
        for a, rl, b, nt in edges_of(n):
            oid = b if a == n["id"] else a
            o = idx.by_id(oid)
            if not o or (not o["hot"] and o["kind"] != "subdomain" and o["kind"] != "domain"):
                continue
            if rl == "solves" and a == n["id"] and not why:
                why = _clip(nt, 90)
            if rl in ("trades_off_against", "pairs_with") and len(rels) < 2:
                rels.append(f"{rl} {oid}" + (f" ({_clip(nt, 80)})" if nt else ""))
        if why and not tight:
            line += f" Solves: {why}"
        if rels:
            line += " | " + "; ".join(rels)
        kl.append(line)
    trade = []
    for s, r, n in chs[:4]:
        c = idx.data(n)["challenge"]
        trel = [f"{rl} {b if a == n['id'] else a}" for a, rl, b, _ in edges_of(n)
                if rl in ("trades_off_against", "pairs_with") and (idx.by_id(b if a == n["id"] else a) or {}).get("hot")]
        trade.append(f"- Trade-off {n['id']}: {_clip(c['tradeoff'], 150)}" + (f" | {'; '.join(trel[:2])}" if trel else ""))
    kit_lines = []
    for i in range(max(len(kl), len(trade))):
        if i < len(kl):
            kit_lines.append(kl[i])
        if i < len(trade) and i < 3:
            kit_lines.append(trade[i])
    sections.append(("Best-Fit Vetted Kits & Trade-Offs", kit_lines, 0.24))

    # 4 chapters
    chap: dict[str, float] = {}
    for p in plats:
        if p in PLATFORM_CHAPTER:
            chap[PLATFORM_CHAPTER[p]] = chap.get(PLATFORM_CHAPTER[p], 0) + 3 * (ranked[0][0] if ranked else 1)
    for s, r, n in (know[:8] + kits[:3]):
        for ch in idx.data(n).get("chapters") or []:
            if not plats or "roblox" in plats or not ch.startswith("engines/roblox/"):
                owner = CH_PLAT.get(ch)
                if owner and plats and not any(owner in PLATFORM_FAMILY.get(p, ()) for p in plats):
                    continue
                chap[ch] = chap.get(ch, 0) + s
    for iid, w in irel.items():
        ch = idx.intents[iid].get("target_chapter")
        if ch:
            chap[ch] = chap.get(ch, 0) + w * (ranked[0][0] if ranked else 1) * 0.5
    cl = [f"- {ch}" for ch, _ in sorted(chap.items(), key=lambda x: -x[1])[:6]]
    sections.append(("Relevant Textbook Chapter Pointers", cl, 0.12))

    header = f"PRE-FLIGHT AWARENESS BRIEF: {_clip(assignment, 100)}"
    meta = []
    if plats:
        meta.append("platform=" + ",".join(plats))
    if gens:
        meta.append("genre=" + ",".join(gens))
    if irel:
        meta.append("intents=" + ",".join(sorted(irel, key=lambda k: -irel[k])[:3]))
    out_head = header + ("\n" + " | ".join(meta) if meta else "") + "\n"
    out_head += (STABILITY_GATE if budget >= 600 else STABILITY_GATE_SHORT) + "\n"
    titles = [f"\n{i}. {t}\n" for i, (t, _, _) in enumerate(sections, 1)]
    avail = max(0, budget - _est_tokens(out_head + "".join(titles), cpt) - 8)
    scale = min(1.0, budget / 1200)
    chosen: list[list[str]] = [[] for _ in sections]
    rest: list[list[str]] = []
    spent = 0
    for i, (_, lines, share) in enumerate(sections):
        cap = avail * share
        cur = 0
        left = []
        # scale line length for small budgets
        adj = [_clip(l, max(110, int(420 * scale))) if scale < 1 else l for l in lines]
        for l in adj:
            c = _est_tokens(l + "\n", cpt)
            if cur + c <= cap or (not chosen[i] and spent + c <= avail and c <= cap * 1.6):
                chosen[i].append(l); cur += c; spent += c
            else:
                left.append(l)
        rest.append(left)
    progressed = True
    while progressed and spent < avail:
        progressed = False
        for i in range(len(sections)):
            while rest[i]:
                l = rest[i].pop(0)
                c = _est_tokens(l + "\n", cpt)
                if spent + c <= avail:
                    chosen[i].append(l); spent += c; progressed = True
                    break
    parts = [out_head]
    for i, t in enumerate(titles):
        body = chosen[i] or ["- (no matching entry in budget)"]
        parts.append(t + "\n".join(body) + "\n")
    text = "".join(parts)
    while _est_tokens(text, cpt) > budget and "\n" in text:
        text = text.rsplit("\n", 2)[0] + "\n"
        if not text.strip():
            break
    if timing is not None:
        timing["query_ms"] = (time.perf_counter() - t0) * 1000
        timing["tokens"] = _est_tokens(text, cpt)
        timing["ranked"] = [x[2]["id"] for x in ranked[:40]]
    return text


def open_index(root: Path = REPO_ROOT) -> PreflightIndex:
    if sqlite3 is None:  # pragma: no cover
        raise SystemExit("sqlite3 is unavailable in this Python build")
    return PreflightIndex(root)


def cmd_preflight(args) -> int:
    t0 = time.perf_counter()
    idx = open_index()
    timing: dict = {}
    text = preflight(idx, args.preflight, args.platform, args.genre, args.budget_tokens, timing,
                     getattr(args, "min_validity", None), getattr(args, "prefer_novel", False))
    sys.stdout.write(text)
    if os.environ.get("QR_TIMING"):
        print(f"query_ms={timing['query_ms']:.1f} total_ms={(time.perf_counter() - t0) * 1000:.1f} "
              f"tokens={timing['tokens']} fts5={idx.fts} rebuilt={idx.rebuilt}", file=sys.stderr)
    idx.close()
    return 0


def shard_view(router: dict, args) -> dict:
    """Attach only the shard nodes and edges a lookup needs, via the cached index."""
    if "shard_manifest" not in router or not shard_store.shard_paths(REPO_ROOT):
        return router
    idx = open_index()
    view = dict(router)
    nodes = list(router["nodes"])
    edges = list(router["edges"])
    have = {n["id"] for n in nodes}
    edge_keys = set()
    more: dict[str, int] = {}
    ich: dict[str, list[str]] = {}

    def add(n):
        if not n or n["id"] in have:
            return
        have.add(n["id"])
        nodes.append(dict(idx.data(n)))

    def add_edges(nid, limit=5000):
        for a, rl, b, nt in idx.edges(nid, limit):
            k = (a, rl, b)
            if k in edge_keys or (a in router_ids and b in router_ids):
                continue
            edge_keys.add(k)
            edges.append({"from": a, "rel": rl, "to": b, "note": nt})
            add(idx.by_id(b if a == nid else a))

    router_ids = set(have)
    target = args.node_id or args.positional_id or args.failures or args.neighbors
    if target:
        n = idx.by_id(target)
        if n:
            add(n)
            add_edges(target)
            if args.failures and n["domain"]:
                add_edges(f"domain_{n['domain'].lower()}")
    elif args.domain:
        code = args.domain.upper()
        if not code.startswith("D"):
            code = "D" + code.zfill(2)
        for kind in KNOW_KINDS:
            key = f"s:{code}:{kind}"
            rids = idx.facet(key, 100)
            total = idx.facet_count(key)
            if total > len(rids):
                more[kind] = total - len(rids)
            for rid in rids:
                add(idx.by_rid(rid))
    elif args.symptom:
        cand = [rid for rid, _ in idx.search(_toks(args.symptom) or re.findall(r"[a-z0-9]+", args.symptom.lower()), 300)]
        for rid in cand:
            n = idx.by_rid(rid)
            if n["id"] not in router_ids:
                add(n)
                add_edges(n["id"])
    elif args.intent:
        for item in search_intents(args.intent, taxonomy=idx.taxonomy)[:5]:
            iid = item["intent_id"]
            for cid in item.get("challenges") or []:
                add(idx.by_id(cid))
            ich[iid] = []
            for rid in idx.facet(f"ki:{iid}", 20):
                n = idx.by_rid(rid)
                ich[iid].append(n["id"])
                add(n)
    idx.close()
    view.update(nodes=nodes, edges=edges, _more=more, _intent_challenges=ich)
    return view


def main() -> int:
    parser = argparse.ArgumentParser(description="Quick-Reference & Ontology lookup CLI for grok-bot-gamer.")
    parser.add_argument("positional_id", nargs="?", help="Optional node or QR id")
    parser.add_argument("--list", action="store_true", help="List all quick-reference nodes")
    parser.add_argument("--id", dest="node_id", help="Show details for a QR or ontology node id")
    parser.add_argument("--domain", help="Show subdomains, QR nodes, resources, and failure modes for D01..D18")
    parser.add_argument("--symptom", help="Search GRAPH.md and ontology by symptom/situation keywords")
    parser.add_argument("--intent", help="Match a conceptual design intent (ID, alias, or keywords) and show competing resources + empirical winner")
    parser.add_argument("--trigger", help="List QR nodes for PRN trigger A, B, C, D, or E")
    parser.add_argument("--failures", help="Show fails_via failure modes for a node id")
    parser.add_argument("--neighbors", help="Show all incoming/outgoing typed edges for a node id")
    parser.add_argument("--check", action="store_true", help="Validate all quick-reference node references")
    parser.add_argument("--diagnose", help="Rank fixes and self-checks for a log line, error or plain-language glitch")
    parser.add_argument("--engine", help="Engine hint for --diagnose (e.g. roblox, godot, unity, unreal)")
    parser.add_argument("--failure-class", help="Restrict --diagnose to one failure class")
    parser.add_argument("--json", action="store_true", help="Emit --diagnose results as JSON")
    parser.add_argument("--preflight", help="Compact, token-budgeted Pre-Flight Awareness Brief for an assignment")
    parser.add_argument("--platform", help="Platform hint for --preflight (e.g. vr, ios, android, pc, steam_deck, web, roblox)")
    parser.add_argument("--genre", help="Genre hint for --preflight (e.g. platformer, rpg, shooter)")
    parser.add_argument("--nearby", help="Protocol 25: rank nearby problem-solutions for a node id or problem description")
    parser.add_argument("--headroom", choices=["plentiful", "moderate", "tight", "opt_out"], help="Usage headroom for --nearby")
    parser.add_argument("--snapshot", help="Protocol 22 usage snapshot JSON for --nearby")
    parser.add_argument("--hops", type=int, default=None, help="With --nearby: lower the maximum number of hops")
    parser.add_argument("--limit", type=int, default=None, help="With --nearby: lower the per-problem node budget")
    parser.add_argument("--exclude", action="append", default=[], help="With --nearby: already-read node ids, comma-separated or repeated")
    parser.add_argument("--budget-tokens", type=int, default=None, help="Token budget for --preflight (default 1200)")
    parser.add_argument("--min-validity", type=float, default=None,
                        help="With --preflight: drop micro-nodes whose discovery source_validity is below this (0.0-1.0)")
    parser.add_argument("--prefer-novel", action="store_true",
                        help="With --preflight: raise the novelty_score weight in the discovery prior (creative brainstorming)")
    args = parser.parse_args()

    if args.nearby is not None:
        import insight_trace
        return insight_trace.run_nearby(args.nearby, headroom=args.headroom, snapshot=args.snapshot,
                                        hops=args.hops, limit=args.limit, exclude=args.exclude,
                                        engine=args.engine, as_json=args.json, root=REPO_ROOT)

    if args.diagnose is not None:
        import failure_index
        return failure_index.run(args.diagnose, args.engine, args.platform, args.failure_class, args.json, REPO_ROOT)

    if args.preflight is not None:
        if args.min_validity is not None and not 0.0 <= args.min_validity <= 1.0:
            print("Error: --min-validity must be between 0.0 and 1.0", file=sys.stderr)
            return 1
        if not args.preflight.strip():
            print("Error: provide a non-empty --preflight assignment", file=sys.stderr)
            return 1
        if args.budget_tokens is not None and args.budget_tokens < 200:
            print("Error: --budget-tokens must be at least 200", file=sys.stderr)
            return 1
        return cmd_preflight(args)
    data = load_ontology()
    if args.check:
        return cmd_check(data)
    if args.list:
        return cmd_list(data)
    if args.node_id or args.positional_id or args.domain or args.symptom or args.intent or args.failures or args.neighbors:
        data = shard_view(data, args)
    if args.node_id or args.positional_id:
        return cmd_id(data, args.node_id or args.positional_id)
    if args.domain:
        return cmd_domain(data, args.domain)
    if args.symptom:
        return cmd_symptom(data, args.symptom)
    if args.intent:
        return cmd_intent(data, args.intent)
    if args.trigger:
        return cmd_trigger(data, args.trigger)
    if args.failures:
        return cmd_failures(data, args.failures)
    if args.neighbors:
        return cmd_neighbors(data, args.neighbors)
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
