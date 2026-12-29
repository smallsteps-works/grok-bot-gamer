#!/usr/bin/env python3
"""Zero-dependency Quick-Reference & Ontology lookup CLI for grok-bot-gamer (schema 2.1).

Examples:
  python3 scripts/qr.py --list
  python3 scripts/qr.py --id qr_performance
  python3 scripts/qr.py qr_visual_polish
  python3 scripts/qr.py --domain D08
  python3 scripts/qr.py --symptom "lag on phones"
  python3 scripts/qr.py --intent "snowy village path"
  python3 scripts/qr.py --trigger B
  python3 scripts/qr.py --failures domain_d05
  python3 scripts/qr.py --neighbors domain_d08
  python3 scripts/qr.py --check
"""

from __future__ import annotations
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from field_report import load_intent_taxonomy, classify_design_intent, search_intents

REPO_ROOT = Path(__file__).resolve().parent.parent
ONTO_PATH = REPO_ROOT / "ontology.json"
GRAPH_PATH = REPO_ROOT / "textbook" / "GRAPH.md"


def load_ontology() -> dict:
    return json.loads(ONTO_PATH.read_text(encoding="utf-8"))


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


def print_challenge(node: dict, data: dict) -> None:
    c = node.get("challenge") or {}
    print(f"[{node['id']}] {node['name']} (challenge, domain={node.get('domain', '-')})")
    print(f"  Symptom: {c.get('symptom', '')}")
    print(f"  Fix: {c.get('fix', '')}")
    for item in c.get("micro_insights", []):
        print(f"    - {item}")
    print(f"  Trade-off: {c.get('tradeoff', '')}")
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
        print(f"Error: node '{node_id}' not found in ontology.json", file=sys.stderr)
        return 1
    if node.get("kind") == "quick_reference":
        print_qr(node, nodes)
    elif node.get("kind") == "challenge":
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
                print(f"  - {n['id']}: {n['name']}{extra}")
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
        if n.get("kind") not in ("quick_reference", "failure_mode", "domain", "challenge"):
            continue
        blob = f"{n['id']} {n['name']} {n.get('summary', '')} {' '.join(n.get('chapters', []))}".lower()
        if n.get("kind") == "challenge":
            words = set(re.findall(r"[a-z0-9]+", blob))
            score = sum(1 for t in tokens if t in words)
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
        elif n.get("kind") == "challenge":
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
        for cid in item.get("challenges") or []:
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
    challenges = [n for n in data["nodes"] if n.get("kind") == "challenge"]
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
    print(f"qr.py --check PASS: {len(qrs)} quick-reference nodes and {len(challenges)} challenge nodes verified.")
    return 0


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
    args = parser.parse_args()

    data = load_ontology()
    if args.check:
        return cmd_check(data)
    if args.list:
        return cmd_list(data)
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
