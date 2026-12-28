#!/usr/bin/env python3
"""Zero-dependency Quick-Reference & Ontology lookup CLI for grok-bot-gamer (schema 2.1).

Examples:
  python3 scripts/qr.py --list
  python3 scripts/qr.py --id qr_performance
  python3 scripts/qr.py qr_visual_polish
  python3 scripts/qr.py --domain D08
  python3 scripts/qr.py --symptom "lag on phones"
  python3 scripts/qr.py --trigger B
  python3 scripts/qr.py --failures domain_d05
  python3 scripts/qr.py --neighbors domain_d08
  python3 scripts/qr.py --check
"""

from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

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


def cmd_id(data: dict, node_id: str) -> int:
    nodes = index_nodes(data)
    node = nodes.get(node_id)
    if not node:
        print(f"Error: node '{node_id}' not found in ontology.json", file=sys.stderr)
        return 1
    if node.get("kind") == "quick_reference":
        print_qr(node, nodes)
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
    """Surface Protocol 21 empirical_benchmarks metadata when a node has it."""
    eb = node.get("empirical_benchmarks")
    if not eb:
        return
    print(
        f"{indent}Field benchmark: tier={eb.get('preference_tier', '-')} "
        f"score={eb.get('composite_score', '-')} authors={eb.get('distinct_authors', '-')} "
        f"reports={eb.get('reports', '-')} quality={eb.get('avg_quality', '-')}"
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
        if n.get("kind") not in ("quick_reference", "failure_mode", "domain"):
            continue
        blob = f"{n['id']} {n['name']} {n.get('summary', '')} {' '.join(n.get('chapters', []))}".lower()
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
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print(f"qr.py --check PASS: {len(qrs)} quick-reference nodes verified.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Quick-Reference & Ontology lookup CLI for grok-bot-gamer.")
    parser.add_argument("positional_id", nargs="?", help="Optional node or QR id")
    parser.add_argument("--list", action="store_true", help="List all quick-reference nodes")
    parser.add_argument("--id", dest="node_id", help="Show details for a QR or ontology node id")
    parser.add_argument("--domain", help="Show subdomains, QR nodes, resources, and failure modes for D01..D17")
    parser.add_argument("--symptom", help="Search GRAPH.md and ontology by symptom/situation keywords")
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
