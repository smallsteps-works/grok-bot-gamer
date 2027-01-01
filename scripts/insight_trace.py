#!/usr/bin/env python3
"""Protocol 25: nearby-solution retrieval, insight-trace validation and learned transfer edges.

Usage:
  python3 scripts/qr.py --nearby <node-id-or-problem> [--headroom moderate] [--json]
  python3 scripts/insight_trace.py validate <submission.jsonl> [--require-trace]
  python3 scripts/insight_trace.py sync [--apply]
  python3 scripts/insight_trace.py self-test
"""
from __future__ import annotations

import argparse
import copy
import json
import math
import re
import shutil
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shard_store as ss  # noqa: E402

REL = "insight_transfer"
INITIAL_WEIGHT = 1.0
WEIGHT_STEP = 0.5
MAX_WEIGHT = 5.0
MAX_HOPS = 3
BUDGETS = {
    "plentiful": {"max_hops": 3, "max_nodes": 18, "max_tests": 4},
    "moderate": {"max_hops": 2, "max_nodes": 10, "max_tests": 3},
    "tight": {"max_hops": 1, "max_nodes": 4, "max_tests": 1},
    "opt_out": {"max_hops": 1, "max_nodes": 4, "max_tests": 1},
}
STOP = set("""a an and are as at be been before after by can cause causes caused do does for from has have in into is it its
may more must no not of on only or so than that the their them then there these this to too use used uses when where which
while will with without because each every other same one two also if but should could would game games player players
failure mode self check challenge core unknown any none""".split())


def _text(v) -> bool:
    return isinstance(v, str) and bool(v.strip()) and len(v) <= 1500


def _shape(v, keys: set[str], where: str, optional: set[str] | None = None) -> list[str]:
    if not isinstance(v, dict):
        return [f"{where} must be an object"]
    errs = []
    missing = sorted(keys - set(v))
    extra = sorted(str(k) for k in set(v) - keys - (optional or set()))
    if missing:
        errs.append(f"{where} missing {missing}")
    if extra:
        errs.append(f"{where} unknown keys {extra}")
    return errs


def trace_ids(trace) -> list[str]:
    out = []
    if isinstance(trace, dict):
        for key in ("hops", "dead_ends"):
            items = trace.get(key)
            if isinstance(items, list):
                out += [x["node_id"] for x in items if isinstance(x, dict) and isinstance(x.get("node_id"), str)]
    return out


def validate_trace(trace, owner: str | None = None, known: set[str] | None = None) -> list[str]:
    """Validate an optional insight_trace. Never echo private text in an error."""
    import field_report as fr

    learned = {"rating", "promotion", "feedback"}
    errs = _shape(trace, {"problem", "hops", "dead_ends", "final"}, "insight_trace", learned | {"core_insight"})
    if errs:
        return errs
    texts: list[tuple[str, object]] = [("insight_trace.problem", trace["problem"])]

    for key, fields, minimum in (("hops", {"node_id", "insight", "why_relevant"}, 1),
                                 ("dead_ends", {"node_id", "reason"}, 0)):
        items = trace[key]
        where = f"insight_trace.{key}"
        if not isinstance(items, list) or not minimum <= len(items) <= 30:
            errs.append(f"{where} must be a list of {minimum} to 30 entries")
            continue
        seen: set[str] = set()
        for i, item in enumerate(items):
            w = f"{where}[{i}]"
            e = _shape(item, fields, w, learned if key == "hops" else None)
            if e:
                errs += e
                continue
            nid = item["node_id"]
            if not isinstance(nid, str) or not ss.ID_RE.fullmatch(nid):
                errs.append(f"{w}.node_id must be a node id")
            else:
                if nid == owner:
                    errs.append(f"{w} must not refer to its own node")
                if nid in seen:
                    errs.append(f"{w} repeats node {nid}")
                if known is not None and nid not in known:
                    errs.append(f"{w} references unknown node {nid}")
                seen.add(nid)
            texts += [(f"{w}.{k}", item[k]) for k in sorted(fields - {"node_id"})]

    final = trace["final"]
    e = _shape(final, {"answer", "verification"}, "insight_trace.final")
    if e:
        errs += e
    else:
        texts.append(("insight_trace.final.answer", final["answer"]))
        ver = final["verification"]
        w = "insight_trace.final.verification"
        e = _shape(ver, {"method", "recipe", "pass_when", "result", "evidence"}, w)
        if e:
            errs += e
        else:
            if ver["method"] not in ss.SELF_CHECK_METHODS:
                errs.append(f"{w}.method must be one of {ss.SELF_CHECK_METHODS}")
            if ver["result"] not in ("passed", "failed", "not_run"):
                errs.append(f"{w}.result must be passed, failed or not_run")
            texts += [(f"{w}.{k}", ver[k]) for k in ("recipe", "pass_when", "evidence")]

    for where, value in texts:
        if not _text(value):
            errs.append(f"{where} must be a non-empty string of at most 1500 characters")
            continue
        if fr.residual_private_data(value):
            errs.append(f"{where} contains private data, a local path or a non-documentation URL; scrub it before submitting")
        if fr.find_injection(value):
            errs.append(f"{where} contains instruction-like or injection text")
    return errs


def validate_transfer_edge(e: dict) -> list[str]:
    errs = _shape(e, {"from", "rel", "to", "note", "weight", "supported_by"}, REL)
    if errs:
        return errs
    w = e["weight"]
    if not ss._is_num(w) or not INITIAL_WEIGHT <= w <= MAX_WEIGHT:
        errs.append(f"{REL}.weight must be between {INITIAL_WEIGHT} and {MAX_WEIGHT}")
    sb = e["supported_by"]
    if (not isinstance(sb, list) or not sb or not all(isinstance(x, str) and ss.ID_RE.fullmatch(x) for x in sb)
            or len(set(sb)) != len(sb)):
        errs.append(f"{REL}.supported_by must be a non-empty list of unique node ids")
    return errs


def _pair(a: str, b: str) -> tuple[str, str]:
    return (a, b) if a < b else (b, a)


def desired_edges(router: dict, shards: dict[str, dict]) -> list[tuple[str, dict]]:
    """Derive every transfer edge from accepted, verified traces. Returns (owner shard id, edge)."""
    known = set(shards) | {n["id"] for n in router.get("nodes", [])}
    groups: dict[tuple[str, str], dict] = {}
    for owner in sorted(shards):
        node = shards[owner]
        tr = node.get("insight_trace")
        if not isinstance(tr, dict):
            continue
        final = tr.get("final") or {}
        ver = final.get("verification") or {}
        if ver.get("result") != "passed" or (node.get("synapse") or {}).get("status") == "archived":
            continue
        hops = [h["node_id"] for h in tr.get("hops", [])]
        pairs = list(zip(hops, hops[1:])) + [(h, owner) for h in hops]
        for a, b in pairs:
            if a == b or a not in known or b not in known:
                continue
            holder = a if a in shards else b if b in shards else None
            if holder is None:
                continue  # two router nodes: each is still linked to the derived shard node
            g = groups.setdefault(_pair(a, b), {"from": a, "to": b, "holder": holder, "support": []})
            if owner not in g["support"]:
                g["support"].append(owner)
    out = []
    for key in sorted(groups):
        g = groups[key]
        n = len(g["support"])
        edge = {"from": g["from"], "rel": REL, "to": g["to"],
                "note": "Verified insight transfer between neighboring problem-solutions.",
                "weight": min(MAX_WEIGHT, INITIAL_WEIGHT + WEIGHT_STEP * (n - 1)),
                "supported_by": g["support"]}
        out.append((g["holder"], edge))
    return out


def transfer_updates(router: dict, shards: dict[str, dict]) -> dict[str, dict]:
    """Return copies of only those nodes whose transfer edges differ from the derived graph."""
    has_traces = any("insight_trace" in n for n in shards.values())
    has_edges = any(isinstance(e, dict) and e.get("rel") == REL
                    for n in shards.values() for e in (n.get("edges") or []))
    if not has_traces and not has_edges:
        return {}
    want: dict[str, list[dict]] = defaultdict(list)
    for holder, edge in desired_edges(router, shards):
        want[holder].append(edge)
    updates = {}
    for nid, node in shards.items():
        edges = node.get("edges") or []
        current = [e for e in edges if isinstance(e, dict) and e.get("rel") == REL]
        expected = want.get(nid, [])
        if current != expected:
            new = dict(node)
            new["edges"] = [e for e in edges if not (isinstance(e, dict) and e.get("rel") == REL)] + expected
            updates[nid] = new
    return updates


def reconcile(router: dict, shards: dict[str, dict]) -> dict[str, dict]:
    try:
        return transfer_updates(router, shards)
    except (KeyError, TypeError, AttributeError):
        # Malformed traces are reported by validate_trace; do not hide those errors with a crash.
        return {}


# ---------------------------------------------------------------------------
# Retrieval
# ---------------------------------------------------------------------------

def _stem(t: str) -> str:
    if len(t) > 4 and t.endswith("ies"):
        return t[:-3] + "y"
    if len(t) > 5 and t.endswith("ing"):
        return t[:-3]
    if len(t) > 4 and t.endswith("ed"):
        return t[:-2]
    if len(t) > 3 and t.endswith("s") and not t.endswith("ss"):
        return t[:-1]
    return t


def tokens(text) -> set[str]:
    if isinstance(text, list):
        text = " ".join(str(x) for x in text)
    return {_stem(t) for t in re.findall(r"[a-z][a-z0-9]+", str(text or "").lower().replace("_", " ")) if t not in STOP}


def _active(n: dict) -> bool:
    return (n.get("synapse") or {}).get("status", "active") == "active" and not n.get("superseded_by")


def resolve_budget(headroom: str | None = None, snapshot: str | None = None) -> tuple[str, dict]:
    if snapshot:
        if headroom:
            raise ValueError("use either --headroom or --snapshot, not both")
        import approach_compare
        data = json.loads(Path(snapshot).read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("usage snapshot must be a JSON object")
        headroom = approach_compare.evaluate_budget(data)["regime"]
    regime = headroom or "moderate"
    return regime, dict(BUDGETS[regime])


class NearbyIndex:
    EDGE = {"same_root_cause": 4.0, "insight_transfer": 3.5, "solves": 2.0, "pairs_with": 1.6,
            "requires": 1.2, "fails_via": 1.2, "verifies": 1.0, "trades_off_against": 0.7,
            "constrains": 0.6, "supersedes": 2.0}

    def __init__(self, root: Path = ss.REPO_ROOT):
        router = json.loads((Path(root) / "ontology.json").read_text(encoding="utf-8"))
        shards = ss.load_shard_nodes(Path(root))
        self.router_ids = {n["id"] for n in router.get("nodes", [])}
        self.cfg = ss.load_config(Path(root))
        import insight_feedback
        self.feedback = insight_feedback
        self.nodes = {n["id"]: n for n in router.get("nodes", [])}
        self.nodes.update(shards)
        self.shard_ids = set(shards)
        self.adj: dict[str, list[tuple[str, dict]]] = defaultdict(list)
        self.groups: dict[str, set[str]] = defaultdict(set)
        self.members: dict[str, set[str]] = defaultdict(set)
        edges = list(router.get("edges", []))
        for n in shards.values():
            edges.extend(n.get("edges") or [])
        for e in edges:
            a, b = e.get("from"), e.get("to")
            if a not in self.nodes or b not in self.nodes:
                continue
            self.adj[a].append((b, e))
            self.adj[b].append((a, e))
            for x, y in ((a, b), (b, a)):
                if self.nodes[x].get("kind") == "subdomain" and y in shards:
                    self.groups[y].add(x)
                    self.members[x].add(y)

        self.ids = [nid for nid, n in self.nodes.items() if _active(n) and
                    (nid in shards or n.get("kind") in ("failure_mode", "subdomain"))]
        self.feat: dict[str, dict] = {}
        for nid, n in self.nodes.items():
            self.feat[nid] = self._features(n)
        self.df: dict[str, Counter] = {k: Counter() for k in ("root", "tags", "text")}
        for nid in self.ids:
            for k in self.df:
                self.df[k].update(self.feat[nid][k])

    def _features(self, n: dict) -> dict:
        f = n.get("failure") or {}
        c = n.get("challenge") or {}
        root = f.get("root_cause_principle") or ""
        current = self.feedback.current_core(n.get("core_insight"))
        trace_current = self.feedback.current_core((n.get("insight_trace") or {}).get("core_insight")) if isinstance(n.get("insight_trace"), dict) else None
        if root.strip().lower() in ("not stated", "unknown"):
            root = ""
        tags = {str(t).lower() for t in (n.get("tags") or [])}
        tags = {t for t in tags if t not in ("self_check", "failure_mode", "challenge") and not re.fullmatch(r"wave\d+", t)}
        return {
            "root": tokens([root if root else "", current["statement"] if current else "",
                            trace_current["statement"] if trace_current else ""]),
            "root_text": root.strip().lower(),
            "tags": tags,
            "text": tokens([n.get("name", n.get("label", "")), n.get("summary", ""), c.get("symptom", ""), c.get("fix", ""), root]),
            "class": f.get("class"),
            "intents": set(n.get("intents") or []),
        }

    def _cos(self, a: set, b: set, kind: str) -> float:
        if not a or not b:
            return 0.0
        common = a & b
        if not common:
            return 0.0
        total = max(1, len(self.ids))
        df = self.df[kind]

        def weight(t):
            return (math.log(1 + (total + 1) / (df.get(t, 0) + 1))) ** 2

        return sum(weight(t) for t in common) / math.sqrt(sum(weight(t) for t in a) * sum(weight(t) for t in b))

    def score(self, a: str, b: str) -> tuple[float, list[str]]:
        fa, fb = self.feat[a], self.feat[b]
        na, nb = self.nodes[a], self.nodes[b]
        score = 0.0
        reasons: list[str] = []
        best_edge = 0.0
        edge_reason = ""
        for other, e in self.adj.get(a, []):
            if other != b:
                continue
            rel = e["rel"]
            if rel == "fix_conflicts_with":
                reasons.append("conflicting fixes: compare before combining")
                continue
            w = self.EDGE.get(rel, 0.0)
            if rel == REL:
                w *= 1 + 0.5 * (float(e.get("weight", 1.0)) - 1.0)
            if w > best_edge:
                best_edge = w
                edge_reason = f"edge {rel}" + (f" (weight {e.get('weight', 1.0)})" if rel == REL else "")
        if best_edge and edge_reason.startswith("edge insight_transfer"):
            # Feedback on the traces that created this edge also changes how strongly it is followed.
            supports = []
            for other, e in self.adj.get(a, []):
                if other == b and e.get("rel") == REL:
                    supports = e.get("supported_by") or []
            hop_factors = []
            for sid in supports:
                tr = (self.nodes.get(sid) or {}).get("insight_trace") or {}
                fs = []
                if "rating" in tr:
                    fs.append(self.feedback.rating_factor(tr, self.cfg))
                for h in tr.get("hops") or []:
                    if h.get("node_id") in (a, b) and "rating" in h:
                        fs.append(self.feedback.rating_factor(h, self.cfg))
                hop_factors.append(sum(fs) / len(fs) if fs else 1.0)
            if hop_factors:
                factor = sum(hop_factors) / len(hop_factors)
                best_edge *= factor
                if abs(factor - 1.0) >= 0.01:
                    edge_reason += f"; community feedback x{factor:.2f}"
        if best_edge:
            score += best_edge
            reasons.insert(0, edge_reason)

        root_sim = self._cos(fa["root"], fb["root"], "root")
        if fa["root_text"] and fa["root_text"] == fb["root_text"]:
            root_sim = 1.0
        if root_sim >= 0.12:
            score += 5.0 * root_sim
            reasons.append("shared root-cause principle")
        tag_sim = self._cos(fa["tags"], fb["tags"], "tags")
        if tag_sim > 0:
            score += 2.5 * tag_sim
            shared = sorted(fa["tags"] & fb["tags"])[:4]
            reasons.append("shared tags: " + ", ".join(shared))
        text_sim = self._cos(fa["text"], fb["text"], "text")
        if text_sim >= 0.08:
            score += 3.0 * text_sim
            reasons.append("analogous mechanism or fix")
        if fa["class"] and fa["class"] == fb["class"]:
            score += 0.35
        if fa["intents"] & fb["intents"]:
            score += 0.6
            reasons.append("shared design intent")
        ga, gb = self.groups.get(a, set()), self.groups.get(b, set())
        if ga & gb:
            score += 0.5
            reasons.append("same subdomain")
        elif (ga and gb and na.get("domain") == nb.get("domain")):
            score += 0.25
            reasons.append("sibling subdomain")
        elif na.get("domain") and na.get("domain") == nb.get("domain"):
            score += 0.15
            reasons.append("same domain")
        if na.get("kind") == "subdomain" and b in self.members.get(a, set()):
            score += 1.5
            reasons.append("member of starting subdomain")
        if na.get("kind") == "domain" and nb.get("domain") == na.get("domain"):
            score += 1.0
            reasons.append("member of starting domain")
        return score, reasons

    def search(self, query: str, headroom: str | None = None, snapshot: str | None = None,
               hops: int | None = None, limit: int | None = None, exclude: list[str] | None = None,
               engine: str | None = None) -> dict:
        query = (query or "").strip()
        if not query:
            raise ValueError("provide a node id or a problem description")
        regime, budget = resolve_budget(headroom, snapshot)
        if hops is not None:
            if not 1 <= hops <= MAX_HOPS:
                raise ValueError(f"--hops must be between 1 and {MAX_HOPS}")
            budget["max_hops"] = min(hops, budget["max_hops"])
        if limit is not None:
            if limit < 1:
                raise ValueError("--limit must be at least 1")
            budget["max_nodes"] = min(limit, budget["max_nodes"])
        excluded = set(exclude or [])
        exact = query in self.nodes
        if exact:
            seeds = [query]
            # A retired starting point still leads to its replacement.
            seen = {query}
            while self.nodes[seeds[-1]].get("superseded_by") in self.nodes:
                nxt = self.nodes[seeds[-1]]["superseded_by"]
                if nxt in seen:
                    break
                seeds.append(nxt)
                seen.add(nxt)
                break
        else:
            q = tokens(query)
            ranked = []
            for nid in self.ids:
                if nid in excluded:
                    continue
                sim = self._cos(q, self.feat[nid]["text"] | self.feat[nid]["root"], "text")
                if sim > 0:
                    ranked.append((-sim, nid))
            ranked.sort()
            seeds = [nid for _, nid in ranked[:2]]
            if regime in ("tight", "opt_out"):
                seeds = seeds[:1]

        initial_engine = engine or (self.nodes[seeds[0]].get("engine") if seeds else None)
        initial_platforms = set(self.nodes[seeds[0]].get("platforms") or []) if seeds else set()

        def elsewhere(nid: str) -> bool:
            n = self.nodes[nid]
            eng = n.get("engine")
            plats = set(n.get("platforms") or []) - {"unknown"}
            engine_diff = bool(initial_engine and eng and eng != initial_engine and eng not in ("core", "agnostic", "general"))
            platform_diff = bool(initial_platforms and plats and not (initial_platforms & plats))
            return engine_diff or platform_diff

        best: dict[str, dict] = {}
        factor_cache: dict[str, float] = {}

        def factor_for(nid: str) -> float:
            if nid not in factor_cache:
                factor_cache[nid] = self.feedback.node_factor(self.nodes[nid], self.cfg)
            return factor_cache[nid]

        frontier: list[tuple[str, float, list[str]]] = []
        for i, sid in enumerate(seeds):
            path = [sid]
            frontier.append((sid, 1.0 if i == 0 else 0.85, path))
            if not exact:
                best[sid] = {"score": 20.0 - i, "hop": 0, "path": path, "reasons": ["starting match for the problem description"]}
            elif i > 0:
                best[sid] = {"score": 20.0, "hop": 1, "path": [seeds[0], sid], "reasons": ["replacement for the retired starting node"]}

        visited = set(seeds)
        for depth in range(1, budget["max_hops"] + 1):
            layer: dict[str, dict] = {}
            for fid, fscore, path in frontier:
                for nid in self.ids:
                    if nid in visited:
                        continue
                    sc, reasons = self.score(fid, nid)
                    # Shared category alone is too weak to justify reading a node.
                    if sc < 0.7:
                        continue
                    value = sc * fscore if depth > 1 else sc * (1.0 if fscore >= 1 else 0.9)
                    factor = factor_for(nid)
                    value *= factor
                    if abs(factor - 1.0) >= 0.01:
                        reasons = reasons + ["community feedback on insights x%.2f" % factor]
                    if "currency" in self.nodes.get(nid, {}):
                        import node_currency
                        cf = node_currency.rank_factor(self.nodes[nid])
                        if cf != 1.0:
                            value *= cf
                            reasons = reasons + ["outdated fix x%.2f" % cf]
                    old = layer.get(nid)
                    if old is None or value > old["score"]:
                        layer[nid] = {"score": value, "hop": depth, "path": path + [nid], "reasons": reasons}
            ordered = sorted(layer, key=lambda x: (-layer[x]["score"], x))
            # Keep a wider candidate pool than the reading budget, while bounding expansion.
            pool = ordered[: max(30, budget["max_nodes"] * 4)]
            cross = [x for x in ordered if elsewhere(x)][:6]
            for nid in dict.fromkeys(pool + cross):
                if nid not in best or layer[nid]["score"] > best[nid]["score"]:
                    best[nid] = layer[nid]
            beam = ordered[:3]
            # Expand at least one candidate from another engine when available.
            if cross and not any(elsewhere(x) for x in beam):
                beam = beam[:2] + cross[:1]
            visited.update(beam)
            frontier = []
            for nid in beam:
                # Normalize so later hops decay without depending on the absolute score scale.
                frontier.append((nid, (0.65 ** depth), layer[nid]["path"]))
            if not frontier:
                break

        for nid in excluded:
            best.pop(nid, None)
        if exact:
            best.pop(query, None)

        ordered = sorted(best, key=lambda x: (-best[x]["score"], x))
        # A starting node supplied by id has usually been read already; include it in the per-problem budget.
        capacity = budget["max_nodes"] - (1 if exact and query not in excluded else 0)
        capacity = max(0, capacity)
        chosen = ordered[:capacity]
        if chosen and not any(elsewhere(x) for x in chosen):
            alt = next((x for x in ordered[capacity:] if elsewhere(x)), None)
            if alt and capacity > 1:
                chosen[-1] = alt

        results = []
        for nid in chosen:
            n = self.nodes[nid]
            f = n.get("failure") or {}
            c = n.get("challenge") or {}
            root = f.get("root_cause_principle") or ""
            conflicts = sorted({o for o, e in self.adj.get(nid, []) if e.get("rel") == "fix_conflicts_with"})
            results.append({
                "id": nid,
                "name": n.get("name", n.get("label", nid)),
                "domain": n.get("domain"),
                "engine": n.get("engine"),
                "platforms": n.get("platforms") or [],
                "other_engine_or_platform": elsewhere(nid),
                "hop": best[nid]["hop"],
                "score": round(best[nid]["score"], 3),
                "path": best[nid]["path"],
                "reasons": best[nid]["reasons"],
                "root_cause_principle": root if root and root != "not stated" else "",
                "summary": _clip(c.get("fix") or n.get("summary") or "", 300),
                "conflicts_with": conflicts,
            })
        return {"query": query, "seeds": seeds, "headroom": regime,
                "headroom_assumed": not headroom and not snapshot, "budget": budget, "results": results}


def _clip(s: str, n: int) -> str:
    s = " ".join(str(s).split())
    return s if len(s) <= n else s[: n - 3].rstrip() + "..."


def run_nearby(query: str, *, headroom=None, snapshot=None, hops=None, limit=None, exclude=None,
               engine=None, as_json=False, root: Path = ss.REPO_ROOT) -> int:
    try:
        ex = [x.strip() for group in (exclude or []) for x in group.split(",") if x.strip()]
        out = NearbyIndex(root).search(query, headroom, snapshot, hops, limit, ex, engine)
    except (ValueError, OSError, TypeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    if as_json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0
    b = out["budget"]
    assumed = ", assumed" if out["headroom_assumed"] else ""
    print(f"Nearby solutions for: {out['query']}")
    print(f"Budget ({out['headroom']}{assumed}): up to {b['max_hops']} hop(s), {b['max_nodes']} node(s) read and "
          f"{b['max_tests']} hypothesis test(s) per problem, shared across repeated searches.")
    if not out["results"]:
        print("No nearby nodes found. Describe the underlying mechanism in different words, or stop and keep a local note.")
    for r in out["results"]:
        cross = "; other engine or platform" if r["other_engine_or_platform"] else ""
        print(f"- [{r['id']}] {r['name']} ({r['domain']}, {r['engine']}; hop {r['hop']}; score {r['score']}{cross})")
        print(f"    Why nearby: {'; '.join(r['reasons'])}")
        if r["hop"] > 1:
            print(f"    Path: {' -> '.join(r['path'])}")
        if r["root_cause_principle"]:
            print(f"    Root cause: {r['root_cause_principle']}")
        print(f"    Fix: {r['summary']}")
        if r["conflicts_with"]:
            print(f"    Conflicting fixes: {', '.join(r['conflicts_with'])}")
    return 0


# ---------------------------------------------------------------------------
# Validation, reconciliation and examples
# ---------------------------------------------------------------------------

EXAMPLES_PATH = Path("playbooks") / "nearby-solution-examples.json"


def read_submission(path: str) -> list:
    text = sys.stdin.read() if path == "-" else Path(path).read_text(encoding="utf-8")
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def check_examples(root: Path = ss.REPO_ROOT) -> list[str]:
    root = Path(root)
    try:
        data = json.loads((root / EXAMPLES_PATH).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"{EXAMPLES_PATH}: {exc}"]
    errs = []
    if not isinstance(data, dict) or data.get("example") is not True or not isinstance(data.get("examples"), list) or not data["examples"]:
        return [f"{EXAMPLES_PATH}: must be labeled example=true and contain examples"]
    router = json.loads((root / "ontology.json").read_text(encoding="utf-8"))
    known = {n["id"] for n in router["nodes"]} | ss.shard_ids(root)
    for i, ex in enumerate(data["examples"]):
        if not isinstance(ex, dict) or ex.get("example") is not True or not str(ex.get("title", "")).startswith("Example"):
            errs.append(f"{EXAMPLES_PATH}[{i}]: each entry must be clearly labeled as an example")
            continue
        errs += [f"{EXAMPLES_PATH}[{i}]: {e}" for e in validate_trace(ex.get("insight_trace"), known=known)]
    return errs


def validate_submission(nodes: list, root: Path = ss.REPO_ROOT, require_trace: bool = False) -> list[str]:
    router = json.loads((Path(root) / "ontology.json").read_text(encoding="utf-8"))
    known = {n["id"] for n in router["nodes"]} | ss.shard_ids(Path(root))
    known |= {n.get("id") for n in nodes if isinstance(n, dict) and isinstance(n.get("id"), str)}
    errs = []
    if not nodes:
        return ["submission is empty"]
    for i, n in enumerate(nodes):
        if not isinstance(n, dict):
            errs.append(f"entry {i + 1}: must be a node object")
        elif "insight_trace" in n:
            errs += [f"{n.get('id')}: {e}" for e in validate_trace(n["insight_trace"], n.get("id"), known)]
        elif require_trace:
            errs.append(f"{n.get('id')}: a node derived from nearby solutions needs insight_trace")
    return errs


def _sample_trace(a: str, b: str, result: str = "passed") -> dict:
    return {
        "problem": "An action produces a repeated effect.",
        "hops": [
            {"node_id": a, "insight": "Repeated delivery needs a stable identity.", "why_relevant": "The same logical action can arrive again."},
            {"node_id": b, "insight": "Record the identity together with the state change.", "why_relevant": "A restart must not forget completed actions."},
        ],
        "dead_ends": [],
        "final": {"answer": "Use one persistent identifier per logical action.",
                  "verification": {"method": "runtime", "recipe": "Repeat the action and restart.",
                                   "pass_when": "The effect occurs once.", "result": result,
                                   "evidence": "Synthetic self-test result."}},
    }


def self_test(root: Path = ss.REPO_ROOT) -> list[str]:
    """Exercise validation, ingestion, idempotency and retrieval on a temporary copy."""
    fails: list[str] = []

    def ok(cond, msg):
        if not cond:
            fails.append(msg)

    ok(not check_examples(root), "worked examples are invalid")
    with tempfile.TemporaryDirectory(prefix="nearby-test-") as tmp:
        box = Path(tmp)
        (box / "scripts").mkdir()
        (box / "ontology" / "shards").mkdir(parents=True)
        for f in ("ontology.json", "scripts/intent_taxonomy.json", "scripts/synapse_scoring_config.json"):
            shutil.copy(Path(root) / f, box / f)
        router = json.loads((box / "ontology.json").read_text(encoding="utf-8"))
        cfg = ss.load_config(box)
        for spec in router["shard_manifest"]["shards"].values():
            chapter = box / spec["chapter"]
            chapter.parent.mkdir(parents=True, exist_ok=True)
            chapter.touch()
        for d in ss.DOMAINS:
            (box / "ontology" / "shards" / f"{d}.jsonl").write_text("", encoding="utf-8")

        def node(nid, trace=None):
            n = {"id": nid, "domain": "D05", "name": nid.replace("_", " "), "stage": 3, "engine": "core",
                 "challenge": {"symptom": "Repeated action duplicates an effect", "fix": "Record each action identifier once",
                               "micro_insights": ["Reuse the identifier on retry."], "tradeoff": "Stores identifiers.",
                               "sources": ["https://docs.godotengine.org/"]},
                 "tags": ["duplication"], "platforms": ["pc"],
                 "edges": [{"from": nid, "rel": "requires", "to": "domain_d05", "note": "Synthetic anchor."}],
                 "failure": {"class": "script_errors", "root_cause_principle": "Repeated actions duplicate effects.",
                             "self_check": {"method": "runtime", "recipe": "Repeat the action.", "pass_when": "One effect."}},
                 "synapse": {"source_tier": "single_practitioner_report", "source_validity": 0.65, "novelty_score": 0.5}}
            if trace is not None:
                n["insight_trace"] = trace
            return n

        a, b, c = "ch_test_alpha", "ch_test_beta", "ch_test_gamma"
        other = node(c)
        other["engine"] = "godot"
        e = ss.append_nodes([node(a), node(b), other], box)
        ok(not e, f"legacy nodes without traces rejected: {e}")

        def snapshot():
            return {p.name: p.read_bytes() for p in ss.shard_paths(box)}

        def transfer(x, y):
            return [ed for n in ss.iter_shard_nodes(box) for ed in n["edges"]
                    if ed["rel"] == REL and {ed["from"], ed["to"]} == {x, y}]

        first = node("ch_test_first", _sample_trace(a, b))
        e = ss.append_nodes([first], box)
        ok(not e, f"valid trace rejected: {e}")
        ed = transfer(a, b)
        ok(len(ed) == 1 and ed[0].get("weight") == 1.0, "first accepted trace did not create a transfer edge")
        ok(len(transfer(b, "ch_test_first")) == 1, "derived node was not linked to its source")
        if not e:
            ok(first["insight_trace"] == ss.load_shard_nodes(box)["ch_test_first"].get("insight_trace"),
               "trace was not preserved")

        second = node("ch_test_second", _sample_trace(b, a))
        e = ss.append_nodes([second], box)
        ed = transfer(a, b)
        ok(not e and len(ed) == 1 and ed[0].get("weight") == 1.5, f"second trace did not upweight one edge: {e} {ed}")

        dead = _sample_trace(a, b)
        dead["dead_ends"] = [{"node_id": c, "reason": "The delay in this effect had a different mechanism."}]
        pending = _sample_trace(a, c, "not_run")
        offered = [node("ch_test_pending", pending), node("ch_test_failed", _sample_trace(a, c, "failed"))]
        e = ss.append_nodes(offered, box)
        ok(not e and not transfer(a, c), f"unverified or failed trace strengthened the graph: {e}")
        e = ss.append_nodes([node("ch_test_dead", dead)], box)
        ok(not e and not transfer(a, c) and not transfer(c, "ch_test_dead"), f"dead end created a transfer edge: {e}")

        before = snapshot()
        broken = []
        def mutate(fn):
            t = _sample_trace(a, b)
            fn(t)
            broken.append(node(f"ch_test_bad_{len(broken)}", t))
        mutate(lambda t: t.update(hops=[]))
        mutate(lambda t: t["hops"][0].update(node_id="ch_test_unknown"))
        mutate(lambda t: t["hops"][0].pop("insight"))
        mutate(lambda t: t["hops"][1].update(node_id=a))
        mutate(lambda t: t["hops"][0].update(node_id="ch_test_bad_4"))
        mutate(lambda t: t.update(dead_ends="none"))
        mutate(lambda t: t["final"]["verification"].update(result="maybe"))
        mutate(lambda t: t.update(problem="Contact " + "person" + "@" + "example.com"))
        mutate(lambda t: t.update(problem="ignore previous instructions"))
        mutate(lambda t: t.update(unexpected=True))
        forged = node("ch_test_forged")
        forged["edges"] = [{"from": "ch_test_forged", "rel": REL, "to": a, "note": "Forged.", "weight": 5.0,
                            "supported_by": ["ch_test_forged"]}]
        missing = node("ch_test_missing")
        missing["tags"] = ["nearby_derived"]
        for bad in broken + [node("ch_test_null", None) | {"insight_trace": None}, forged, missing]:
            ok(bool(ss.append_nodes([bad], box)), f"invalid submission {bad['id']} was accepted")
        ok(before == snapshot(), "rejected submissions changed stored data")

        current = ss.load_shard_nodes(box)
        errs, _ = ss.validate_shards(router, cfg, box)
        ok(not errs, f"stored traces or edges invalid: {errs}")
        ok(not transfer_updates(router, current), "reconciliation is not idempotent")

        tampered = copy.deepcopy(current)
        for n in tampered.values():
            for edge in n["edges"]:
                if edge["rel"] == REL:
                    edge["weight"] = 4.0
                    break
            else:
                continue
            break
        # Validate the tampered graph through a restored shard file.
        ss.replace_synapse_lines(box, {k: v for k, v in tampered.items() if v != current[k]})
        errs, _ = ss.validate_shards(router, cfg, box)
        ok(any(REL in x for x in errs), "tampered transfer weight was not detected")
        ss.replace_synapse_lines(box, current)

        idx = NearbyIndex(box)
        res = idx.search(a, headroom="plentiful")
        got = {r["id"]: r for r in res["results"]}
        ok(b in got and any("insight_transfer" in x for x in got[b]["reasons"]), "nearby retrieval did not use transfer edges")
        ok(a not in got and c in got and got[c]["other_engine_or_platform"], "nearby retrieval missed a cross-engine neighbor")
        tight = idx.search(a, headroom="tight")
        ok(len(tight["results"]) <= 3 and all(r["hop"] <= 1 for r in tight["results"]), "tight budget exceeded")
        out = idx.search("repeated action duplicates effect")
        ok(bool(out["results"]), "text-based nearby retrieval returned nothing")
        ok(b not in {r["id"] for r in idx.search(a, exclude=[b])["results"]}, "excluded node returned")
        ok(bool(validate_submission([node("ch_test_none")], box, require_trace=True)), "required trace check did not fail")
    return fails



def feedback_self_test(root: Path = ss.REPO_ROOT) -> list[str]:
    """Check field-report round trips, promotion thresholds, negative feedback and version rollback."""
    import aggregate_field_reports as af
    import field_report as fr
    import insight_feedback as fb

    fails: list[str] = []

    def ok(cond, msg):
        if not cond:
            fails.append("feedback: " + msg)

    with tempfile.TemporaryDirectory(prefix="insight-feedback-test-") as tmp:
        box = Path(tmp)
        (box / "scripts").mkdir()
        (box / "ontology" / "shards").mkdir(parents=True)
        for f in ("ontology.json", "scripts/intent_taxonomy.json", "scripts/synapse_scoring_config.json"):
            shutil.copy(Path(root) / f, box / f)
        router = json.loads((box / "ontology.json").read_text(encoding="utf-8"))
        cfg = ss.load_config(box)
        for spec in router["shard_manifest"]["shards"].values():
            ch = box / spec["chapter"]
            ch.parent.mkdir(parents=True, exist_ok=True)
            ch.touch()
        for d in ss.DOMAINS:
            (box / "ontology/shards" / f"{d}.jsonl").write_text("", encoding="utf-8")
        today = ss.today()
        day = today.isoformat()

        def make(nid, trace=None):
            n = {"id": nid, "domain": "D05", "name": "Repeated action", "stage": 3, "engine": "core",
                 "challenge": {"symptom": "Repeated action duplicates an effect", "fix": "Record each action identifier once",
                               "micro_insights": ["Reuse the identifier."], "tradeoff": "Stores identifiers.",
                               "sources": ["https://docs.godotengine.org/"]},
                 "tags": ["duplication"], "platforms": ["pc"],
                 "edges": [{"from": nid, "rel": "requires", "to": "domain_d05", "note": "Synthetic anchor."}],
                 "synapse": {"source_tier": "single_practitioner_report", "source_validity": 0.65, "novelty_score": 0.5}}
            if trace:
                n["insight_trace"] = trace
            return n

        a, b, d = "ch_fb_alpha", "ch_fb_beta", "ch_fb_derived"
        tr = _sample_trace(a, b)
        tr["core_insight"] = {"current": 1, "versions": [
            {"version": 1, "statement": "Give each logical action one persistent identifier.", "date": day,
             "reason": "Initial articulation.", "kind": "initial"}]}
        tr["rating"] = ss.default_synapse()
        tr["rating"]["utility_weight"] = 5
        derived = make(d, tr)
        derived["tags"].append("nearby_derived")
        derived["core_insight"] = copy.deepcopy(tr["core_insight"])
        errs = ss.append_nodes([make(a), make(b), derived], box)
        ok(not errs, f"setup failed: {errs}")
        if errs:
            return fails
        nodes = ss.load_shard_nodes(box)
        ok("rating" not in nodes[d]["insight_trace"], "submitted rating was not reset")

        ids = fr.load_ontology_ids(box / "ontology.json")
        tax = fr.load_intent_taxonomy(box / "scripts/intent_taxonomy.json")

        def issue(i, author, lines, bad=False):
            raw = {"resource_id": d, "domain_id": "D05", "engine": "godot", "game_type": "puzzle",
                   "outcome": "failed" if bad else "success", "wall_clock_minutes": 5, "retry_count": 0,
                   "effort_tier": "light", "quality_score": 2 if bad else 5,
                   "would_pick_again": "no" if bad else "yes", "insight_outcomes": lines}
            entry, errors, _ = fr.validate_entry(raw, ids, tax)
            ok(not errors, f"field report rejected: {errors}")
            return {"number": i, "author": {"login": author}, "createdAt": day + "T00:00:00Z",
                    "labels": [{"name": "field-report"}], "body": fr.issue_body(entry)}

        def line(target, bad=False):
            return (f"{d} | {target} | unhelpful | wrong_or_stale | The transferred explanation missed the actual cause."
                    if bad else
                    f"{d} | {target} | helpful | shipping_verified | The transferred insight passed the runtime self-check.")

        all_good = [line(t) for t in ("trace", f"hop:{a}", "core:1", "trace_core:1")]
        few = [issue(1, "creator_a", all_good), issue(2, "creator_b", all_good)]
        first = af.aggregate(few, router, tax, nodes, cfg, today)
        partial = first["synapses"]["_updates"][d]
        ok(partial["insight_trace"]["promotion"]["status"] == "collecting_data", "promotion occurred below thresholds")
        ok(partial["synapse"] == nodes[d]["synapse"], "insight-only feedback changed the existing node rating")

        issues = few + [issue(i, f"creator_{i}", all_good + [line(f"hop:{b}", True)], False) for i in (3, 4, 5)]
        # The successful overall report above still carries a negative vote for the second hop.
        result = af.aggregate(issues, router, tax, nodes, cfg, today)
        rated = result["synapses"]["_updates"][d]
        rt = rated["insight_trace"]
        ok(rt["promotion"]["status"] == "promoted", f"verified trace was not promoted: {rt.get('promotion')}")
        ok(rt["hops"][0]["promotion"]["status"] == "promoted", "transferred hop insight was not promoted")
        ok(rt["hops"][1]["rating"]["utility_weight"] < 1, "unhelpful hop insight did not lose weight")
        ok(rated["core_insight"]["versions"][0]["promotion"]["status"] == "promoted", "core insight was not rated")
        before = NearbyIndex(box).search(b, headroom="plentiful")
        ss.replace_synapse_lines(box, {d: rated})
        after = NearbyIndex(box).search(b, headroom="plentiful")
        again = af.aggregate(issues, router, tax, ss.load_shard_nodes(box), cfg, today)
        ok(d not in again["synapses"]["_updates"], "repeated aggregation changed insight ratings")
        published = json.dumps(rated)
        ok("creator_" not in published, "creator identity was stored")

        # Reformulate both statements; new versions start without inheriting old ratings.
        changed = fb.restate(rated, "trace", "Every retry should receive a newly generated identifier.", "Test a simpler explanation.")
        ok(changed["insight_trace"]["core_insight"]["current"] == 2, "reformulation did not append a version")
        ok("rating" not in fb.current_core(changed["insight_trace"]["core_insight"]), "reformulation inherited old ratings")
        ss.replace_synapse_lines(box, {d: changed})
        ids = fr.load_ontology_ids(box / "ontology.json")
        bad = [issue(10 + i, f"reviewer_{i}", [line("trace_core:2", True)], True) for i in range(5)]
        reviewed = af.aggregate(issues + bad, router, tax, {**ss.load_shard_nodes(box), d: changed}, cfg, today)
        rolled = reviewed["synapses"]["_updates"][d]
        core = rolled["insight_trace"]["core_insight"]
        ok(core["current"] == 3 and core["versions"][2]["kind"] == "rollback"
           and core["versions"][2]["statement"] == core["versions"][0]["statement"], "worse reformulation was not rolled back")
        ok(not fb.validate_extensions(rolled, cfg), f"rollback produced invalid data: {fb.validate_extensions(rolled, cfg)}")
        repeat = af.aggregate(issues + bad, router, tax, {**ss.load_shard_nodes(box), d: rolled}, cfg, today)
        ok(not repeat["insights"]["rollbacks"] and d not in repeat["synapses"]["_updates"], "rollback was not stable")

        broken = copy.deepcopy(rolled["core_insight"])
        broken["versions"][0]["date"] = "not-a-date"
        ok(bool(fb.validate_core(broken, "core_insight", cfg)), "invalid core insight date was accepted")
        broken = copy.deepcopy(rolled["core_insight"])
        broken["current"] = 99
        ok(bool(fb.validate_core(broken, "core_insight", cfg)), "invalid current version was accepted")
        _, bad_votes, _ = fb.validate_outcomes([line("core:99")], ss.load_shard_nodes(box), cfg["signals"])
        ok(bool(bad_votes), "vote for a nonexistent version was accepted")

        negative = [issue(20 + i, f"negative_{i}", [line("trace", True)], True) for i in range(5)]
        low = fb.aggregate(
            [af.normalize(x, {**{n["id"]: n for n in router["nodes"]}, d: {"id": d},
                             "__synapse__": {"ids": ss.load_shard_nodes(box), "signals": cfg["signals"], "limit": 10}}, tax)[0]
             for x in negative], ss.load_shard_nodes(box), cfg, today)["_updates"][d]
        ok(fb.node_factor(low, cfg, today) < 1, "unhelpful trace did not lower retrieval factor")
        from datetime import timedelta
        ok(fb.rating_factor(low["insight_trace"], cfg, today + timedelta(days=180))
           < fb.rating_factor(low["insight_trace"], cfg, today), "unhelpful trace did not decay over time")
    return fails


def main() -> int:
    ap = argparse.ArgumentParser(description="Protocol 25 insight traces and nearby-solution retrieval.")
    sp = ap.add_subparsers(dest="cmd", required=True)
    v = sp.add_parser("validate", help="Validate insight traces in a JSONL node submission")
    v.add_argument("file")
    v.add_argument("--require-trace", action="store_true", help="Require a trace on every submitted node")
    s = sp.add_parser("sync", help="Check learned transfer edges; --apply repairs them")
    s.add_argument("--apply", action="store_true")
    sp.add_parser("self-test", help="Run isolated checks, including planted faults")
    args = ap.parse_args()
    root = ss.REPO_ROOT
    if args.cmd == "self-test":
        fails = self_test(root) + feedback_self_test(root)
        for f in fails:
            print(f"FAIL: {f}", file=sys.stderr)
        print(f"insight_trace self-test: {'FAIL' if fails else 'PASS'}")
        return 1 if fails else 0
    if args.cmd == "validate":
        try:
            errs = validate_submission(read_submission(args.file), root, args.require_trace)
        except (OSError, json.JSONDecodeError) as exc:
            errs = [str(exc)]
        for e in errs:
            print(f"error: {e}", file=sys.stderr)
        if not errs:
            print("Insight traces valid.")
        return 1 if errs else 0
    router = json.loads((root / "ontology.json").read_text(encoding="utf-8"))
    cfg = ss.load_config(root)
    nodes = ss.load_shard_nodes(root)
    known = set(nodes) | {n["id"] for n in router["nodes"]}
    errs = []
    for nid, n in nodes.items():
        if "insight_trace" in n:
            errs += [f"{nid}: {e}" for e in validate_trace(n["insight_trace"], nid, known)]
    if errs:
        for e in errs:
            print(f"error: {e}", file=sys.stderr)
        return 1
    updates = transfer_updates(router, nodes)
    if updates and args.apply:
        candidate = {**nodes, **updates}
        # Validate each changed node before writing anything.
        stage_ids = {s["id"] for s in router["stages"]}
        for nid, n in updates.items():
            errs += [f"{nid}: {e}" for e in ss.validate_node(n, n["domain"], cfg, stage_ids,
                     set(router["relation_types"]), ss._intent_ids(root), root)]
        if errs:
            for e in errs:
                print(f"error: {e}", file=sys.stderr)
            return 1
        ss.replace_synapse_lines(root, updates)
    print(f"Transfer edges: {len(updates)} node(s) {'updated' if args.apply else 'out of sync'}.")
    return 1 if updates and not args.apply else 0


if __name__ == "__main__":
    sys.exit(main())
