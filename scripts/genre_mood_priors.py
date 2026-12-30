#!/usr/bin/env python3
"""Genre-mood ethos priors ("likelihood first, then test").

Reads scripts/genre_mood_priors.json and ranks ethos principles for a game's genre and mood.
The hard honest-engagement gate is never ranked away. Standard library only.

  python3 scripts/genre_mood_priors.py check
  python3 scripts/genre_mood_priors.py pick --genre horror --mood scary [--top 5] [--json]
  python3 scripts/genre_mood_priors.py self-test
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRIORS = ROOT / "scripts" / "genre_mood_priors.json"
VOCAB = ROOT / "scripts" / "classification_vocab.json"


def load(path: Path = PRIORS) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _blend(parts: list[tuple[float, float]]) -> float:
    num = sum(n * p for p, n in parts)
    den = sum(n for _, n in parts)
    return num / den if den else 0.0


def resolve_genre(data: dict, genre: str | None) -> str:
    g = (genre or "any").strip().lower()
    g = data.get("genre_aliases", {}).get(g, g)
    return g if g in data["genres"] else "any"


def pick(data: dict, genre: str | None, moods: list[str] | None, top: int | None = None) -> dict:
    g = resolve_genre(data, genre)
    gentry = data["genres"][g]
    moods = [m.strip().lower() for m in (moods or []) if m and m.strip()]
    moods = [m for m in moods if m in data["moods"]] or list(gentry.get("default_moods", []))
    gate = set(data["hard_gate"]["principle_ids"])
    ranked = []
    for pid, p in data["principles"].items():
        if pid in gate:
            continue
        parts = [(p["prior"], p["strength"])]
        ge = gentry.get("priors", {}).get(pid)
        if ge:
            parts.append((ge["prior"], ge["strength"]))
        for m in moods:
            me = data["moods"][m].get("priors", {}).get(pid)
            if me:
                parts.append((me["prior"], me["strength"]))
        ranked.append({"principle_id": pid, "likelihood": round(_blend(parts), 4),
                       "status": p.get("status", "default")})
    ranked.sort(key=lambda r: (-r["likelihood"], r["principle_id"]))
    n = top or data.get("default_top_n", 5)
    tactics = list(gentry.get("tactics", []))
    for m in moods:
        for t in data["moods"][m].get("tactics", []):
            if t not in tactics:
                tactics.append(t)
    return {
        "genre": g,
        "moods": moods,
        "hard_gate": sorted(gate),
        "selected": ranked[:n],
        "alternates": ranked[n:],
        "tactics": tactics,
        "next_step": "Test close alternatives with Protocol 22 when headroom allows; adjust priors with opted-in anonymous outcome feedback (textbook/OUTCOME_FEEDBACK.md).",
    }


def check() -> list[str]:
    errs: list[str] = []
    try:
        data = load()
    except Exception as exc:
        return [f"scripts/genre_mood_priors.json unreadable: {exc}"]
    vocab = set(json.loads(VOCAB.read_text(encoding="utf-8"))["game_types"])
    if data.get("schema_version") != "genre-mood-priors-1":
        errs.append("genre_mood_priors.json schema_version must be 'genre-mood-priors-1'")
    principles = data.get("principles", {})
    moods = data.get("moods", {})
    genres = data.get("genres", {})
    gate = data.get("hard_gate", {}).get("principle_ids", [])
    if "ethos_honest_engagement" not in gate:
        errs.append("hard_gate must include ethos_honest_engagement")
    for gid in gate:
        if gid not in principles:
            errs.append(f"hard_gate principle {gid} not defined")
    for pid, p in principles.items():
        for k in ("prior", "strength"):
            v = p.get(k)
            if not isinstance(v, (int, float)):
                errs.append(f"principle {pid}: {k} missing")
        if isinstance(p.get("prior"), (int, float)) and not 0 <= p["prior"] <= 1:
            errs.append(f"principle {pid}: prior out of [0,1]")
        for gt in p.get("genres", []):
            if gt not in vocab and gt != "all":
                errs.append(f"principle {pid}: genre {gt} not in classification vocab")
        for m in p.get("moods", []):
            if m not in moods and m != "all":
                errs.append(f"principle {pid}: mood {m} not defined")
        if p.get("status") not in ("default", "consider_but_test", "hard_gate"):
            errs.append(f"principle {pid}: bad status {p.get('status')!r}")
    for g, entry in genres.items():
        if g not in vocab:
            errs.append(f"genre {g} not in classification_vocab.json game_types")
        for m in entry.get("default_moods", []):
            if m not in moods:
                errs.append(f"genre {g}: default mood {m} not defined")
        for pid, e in entry.get("priors", {}).items():
            if pid not in principles:
                errs.append(f"genre {g}: unknown principle {pid}")
            elif pid in gate:
                errs.append(f"genre {g}: hard-gate principle {pid} must not be re-weighted")
            if not (0 <= e.get("prior", -1) <= 1 and e.get("strength", 0) > 0):
                errs.append(f"genre {g}: bad prior entry for {pid}")
    for m, entry in moods.items():
        for pid, e in entry.get("priors", {}).items():
            if pid not in principles:
                errs.append(f"mood {m}: unknown principle {pid}")
            elif pid in gate:
                errs.append(f"mood {m}: hard-gate principle {pid} must not be re-weighted")
            if not (0 <= e.get("prior", -1) <= 1 and e.get("strength", 0) > 0):
                errs.append(f"mood {m}: bad prior entry for {pid}")
    for a, b in data.get("genre_aliases", {}).items():
        if b not in genres:
            errs.append(f"genre alias {a} -> unknown genre {b}")
    if "any" not in genres:
        errs.append("genres must include 'any'")
    banned = [s.lower() for s in data.get("hard_gate", {}).get("banned_tactic_terms", [])]
    for scope, entries in (("genre", genres), ("mood", moods)):
        for name, entry in entries.items():
            for t in entry.get("tactics", []):
                for b in banned:
                    if b in t.lower():
                        errs.append(f"{scope} {name}: tactic mentions banned term {b!r}: {t}")
    chapter = ROOT / "textbook" / "GAME_ETHOS.md"
    if not chapter.is_file():
        errs.append("textbook/GAME_ETHOS.md missing")
    else:
        text = chapter.read_text(encoding="utf-8")
        for pid in principles:
            if pid not in text:
                errs.append(f"textbook/GAME_ETHOS.md does not mention principle {pid}")
    if not (ROOT / "textbook" / "OUTCOME_FEEDBACK.md").is_file():
        errs.append("textbook/OUTCOME_FEEDBACK.md missing")
    return errs


def self_test() -> int:
    data = load()
    fails = check()
    h = pick(data, "horror", ["scary"])
    ids = [r["principle_id"] for r in h["selected"]]
    if "ethos_emotional_contrast" not in ids:
        fails.append(f"horror/scary should surface emotional contrast, got {ids}")
    if any(r["principle_id"] == "ethos_honest_engagement" for r in h["selected"] + h["alternates"]):
        fails.append("hard gate leaked into ranking")
    u = pick(data, "not_a_genre", None)
    if u["genre"] != "any":
        fails.append("unknown genre should fall back to 'any'")
    a = pick(data, "adventure", None)
    if a["genre"] not in data["genres"]:
        fails.append("alias adventure did not resolve")
    for f in fails:
        print("FAIL", f)
    print("self-test:", "PASS" if not fails else "FAIL")
    return 1 if fails else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check")
    sub.add_parser("self-test")
    p = sub.add_parser("pick")
    p.add_argument("--genre", default="any")
    p.add_argument("--mood", action="append", default=[])
    p.add_argument("--top", type=int, default=None)
    p.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if a.cmd == "check":
        errs = check()
        for e in errs:
            print("FAIL", e)
        print("genre-mood priors check:", "PASS" if not errs else "FAIL")
        return 1 if errs else 0
    if a.cmd == "self-test":
        return self_test()
    res = pick(load(), a.genre, a.mood, a.top)
    if a.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"Genre: {res['genre']}  Moods: {', '.join(res['moods']) or '-'}")
        print("Hard gate (always applied): " + ", ".join(res["hard_gate"]))
        print("Likelihood-first picks:")
        for r in res["selected"]:
            print(f"  {r['likelihood']:.3f}  {r['principle_id']}  [{r['status']}]")
        if res["tactics"]:
            print("Tactics:")
            for t in res["tactics"]:
                print(f"  - {t}")
        print(res["next_step"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
