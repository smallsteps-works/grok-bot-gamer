#!/usr/bin/env python3
"""Deterministic classification check for ontology nodes (Wave 15).

Every shard node and every router node in ontology.json must carry engine, platforms, language
(code type) and game_types, with values from scripts/classification_vocab.json. Engine-specific
nodes must have non-empty platforms drawn from that engine's platform list ("unknown" is allowed
only as the single value ["unknown"]). A node with a generic engine (core, agnostic, general, web)
fails when its id or tags name exactly one specific engine. Roblox/Luau engines must include the
roblox platform, and non-Roblox engines must not be tagged roblox or luau unless the node text
itself discusses Roblox (cross-engine nodes).

Usage: python3 scripts/check_classification.py [--json]
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V = json.loads((ROOT / "scripts" / "classification_vocab.json").read_text(encoding="utf-8"))
GENERIC = set(V["generic_engines"])
PATTERNS = {
    "godot": r"\bgodot\b|\bgdscript\b", "unity": r"\bunity\b", "unreal": r"\bunreal\b",
    "roblox": r"\broblox\b|\bluau\b", "bevy": r"\bbevy\b", "babylon": r"\bbabylon",
    "phaser": r"\bphaser\b", "playcanvas": r"\bplaycanvas\b", "threejs": r"\bthree\.js\b|\bthreejs\b",
    "pixijs": r"\bpixi", "monogame": r"\bmonogame\b", "cocos": r"\bcocos\b", "armory": r"\barmory\b",
    "gdevelop": r"\bgdevelop\b", "colyseus": r"\bcolyseus\b", "libgdx": r"\blibgdx\b", "gamemaker": r"\bgamemaker\b",
}


def load_nodes():
    out = []
    for p in sorted((ROOT / "ontology" / "shards").glob("*.jsonl")):
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.strip():
                out.append(("shard", json.loads(line)))
    for n in json.loads((ROOT / "ontology.json").read_text(encoding="utf-8")).get("nodes", []):
        out.append(("router", n))
    return out


def mentions(text):
    t = text.lower()
    return {e for e, pat in PATTERNS.items() if re.search(pat, t)}


def node_text(n):
    c = n.get("challenge") or {}
    return " ".join([n.get("name", ""), n.get("summary", ""), c.get("symptom", ""), c.get("fix", ""),
                     " ".join(c.get("micro_insights") or [])]).lower()


def check():
    errors = []
    stats = {"nodes": 0, "unknown_platforms": 0, "unknown_language": 0, "unknown_game_types": 0}
    plats_ok = set(V["platforms"])
    lang_ok = set(V["languages"])
    gt_ok = set(V["game_types"])
    for where, n in load_nodes():
        stats["nodes"] += 1
        nid = n.get("id")
        eng = n.get("engine")
        if not eng:
            errors.append(f"{where} {nid}: missing engine")
            continue
        info = V["engines"].get(eng)
        if info is None:
            errors.append(f"{where} {nid}: engine {eng!r} is not in classification_vocab.json engines")
            continue
        for field, ok in (("platforms", plats_ok), ("language", lang_ok), ("game_types", gt_ok)):
            vals = n.get(field)
            if not isinstance(vals, list) or not vals:
                errors.append(f"{where} {nid}: missing or empty {field}")
                continue
            bad = [v for v in vals if v not in ok]
            if bad:
                errors.append(f"{where} {nid}: {field} values outside vocabulary: {bad}")
            if len(vals) > 1 and ({"unknown", "any", "none"} & set(vals)):
                errors.append(f"{where} {nid}: {field} mixes unknown/any/none with other values")
        plats = n.get("platforms") or []
        if "unknown" in plats:
            stats["unknown_platforms"] += 1
        if "unknown" in (n.get("language") or []):
            stats["unknown_language"] += 1
        if "unknown" in (n.get("game_types") or []):
            stats["unknown_game_types"] += 1
        if plats and plats != ["unknown"]:
            extra = set(plats) - set(info["platforms"])
            if extra:
                errors.append(f"{where} {nid}: platforms {sorted(extra)} not in the platform list of engine {eng}")
        specific = eng not in GENERIC
        if specific and eng in ("roblox", "luau") and plats != ["unknown"] and "roblox" not in plats:
            errors.append(f"{where} {nid}: Roblox/Luau node lacks the roblox platform")
        if eng == "phaser" and "web" not in plats:
            errors.append(f"{where} {nid}: Phaser node platforms must include web")
        if eng in ("core", "agnostic", "general", "web", None):
            named = mentions(nid.replace("_", " ")) | mentions(" ".join(n.get("tags") or []))
            if eng == "web":
                named -= {"babylon", "phaser", "playcanvas", "threejs", "pixijs", "colyseus"} if len(named) > 1 else set()
            if len(named) == 1:
                errors.append(f"{where} {nid}: generic engine {eng!r} but id/tags name one specific engine: {sorted(named)}")
        if eng not in ("roblox", "luau"):
            tags = {t.lower() for t in n.get("tags") or []}
            if tags & {"roblox", "luau"} and "roblox" not in node_text(n) and "luau" not in node_text(n):
                errors.append(f"{where} {nid}: non-Roblox node tagged roblox/luau without discussing Roblox")
        if eng in ("roblox", "luau"):
            tags = {t.lower() for t in n.get("tags") or []}
            others = mentions(" ".join(tags)) - {"roblox"}
            if others and not any(o in node_text(n) for o in others):
                errors.append(f"{where} {nid}: Roblox node tagged with other engines {sorted(others)}")
    return errors, stats


def main():
    errors, stats = check()
    if "--json" in sys.argv:
        print(json.dumps({"errors": errors, "stats": stats}, indent=1))
    else:
        print(f"Classification nodes checked: {stats['nodes']}; unknown platforms {stats['unknown_platforms']}, "
              f"unknown language {stats['unknown_language']}, unknown game_types {stats['unknown_game_types']}")
        for e in errors[:200]:
            print("  -", e)
        print("Classification check:", "PASS" if not errors else f"FAIL ({len(errors)})")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
