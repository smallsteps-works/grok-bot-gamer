#!/usr/bin/env python3
"""Game-loop completeness gate.

Reads a game's loop spec (JSON, or YAML when PyYAML is installed) and, optionally,
the generated economy config, then reports missing pieces of the nested game loop:
core loop (seconds), session loop (minutes) and meta loop (across sessions).

Run this after the game passes its glitch self-checks and before finesse or visual
polish. See playbooks/game-loop-design.md for the spec the bot fills in.

Usage:
  python3 scripts/check_game_loop.py LOOP_SPEC [ECONOMY_CONFIG] [--json] [--strict]
  python3 scripts/check_game_loop.py --self-test

Exit codes: 0 = no errors (warnings allowed unless --strict), 1 = at least one
error (or a warning with --strict), 2 = unreadable or malformed input.
Standard library only; deterministic output order.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = REPO_ROOT / "playbooks" / "game-loop-examples"

PERSISTENT_STORES = {"datastore", "profilestore", "save_file", "cloud_save", "local_storage"}
SESSION_ONLY_STORES = {"leaderstats", "memory", "none", ""}

# rule id -> (severity, short description)
RULES = {
    "GL01": ("error", "currency or resource with no sink (dead resource)"),
    "GL02": ("error", "sink that spends a currency nothing produces (sink with no faucet)"),
    "GL03": ("error", "upgrades only scale numbers; none adds a new option or verb"),
    "GL04": ("error", "no persisted meta state (meta loop cannot carry across sessions)"),
    "GL05": ("error", "no session end condition (session loop has no end)"),
    "GL06": ("error", "no meaningful choice per cycle"),
    "GL07": ("error", "core verb has no feedback events defined"),
    "GL08": ("warning", "escalation by number inflation only (no new behaviors or tradeoffs)"),
    "GL09": ("warning", "no return hook, or a loss banks nothing for next time"),
    "GL10": ("warning", "meta progress is saved but never changes future options"),
    "GL11": ("warning", "faucet with no sink that spends its currency"),
    "GL12": ("warning", "session loop has no clear start or goal"),
    "GL13": ("warning", "economy config disagrees with the loop spec"),
    "GL14": ("warning", "core verb not shown to stay fun without rewards"),
    "GL15": ("warning", "ethical engagement: streak loss takes away saved progress, or a streak is a return hook with no miss protection"),
    "GL16": ("warning", "ethical engagement: paid random reward without disclosed odds, or offered to players restricted from paid random items"),
    "GL17": ("warning", "ethical engagement: purchase offer uses a countdown or urgency pressure, or fake scarcity"),
}

# GL15-GL17: optional "engagement" block in the loop spec (see playbooks/game-loop-design.md,
# "Engagement patterns"). Absent block = nothing to check, so older specs are unaffected.
STREAK_LOSS_VALUES = {"reset", "lose_all", "lose_progress", "lose_rewards", "lose_streak_rewards", "wipe"}
STREAK_PROTECTION_VALUES = {"grace_day", "freeze", "repair", "milestone_keeps", "none_needed"}
URGENCY_PHRASES = ("last chance", "act now", "hurry", "buy before", "before it's gone", "before its gone",
                  "don't miss", "dont miss", "only today", "limited time", "ends soon", "get it now")



class InputError(Exception):
    pass


def load_doc(path: Path) -> dict:
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise InputError(f"cannot read {path.name}: {exc.strerror}") from None
    if path.suffix.lower() in (".yaml", ".yml"):
        try:
            import yaml  # type: ignore
        except ImportError:
            raise InputError(f"{path.name}: YAML needs PyYAML; save the file as JSON instead") from None
        try:
            data = yaml.safe_load(text)
        except Exception as exc:  # noqa: BLE001 - report parse errors as input errors
            raise InputError(f"{path.name}: invalid YAML: {exc}") from None
    else:
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            raise InputError(f"{path.name}: invalid JSON: {exc}") from None
    if not isinstance(data, dict):
        raise InputError(f"{path.name}: top level must be an object")
    return data


def _list(v) -> list:
    return v if isinstance(v, list) else []


def _text(v) -> str:
    return v.strip() if isinstance(v, str) else ""


def _dicts(v) -> list[dict]:
    return [x for x in _list(v) if isinstance(x, dict)]


def _ids(v) -> list[str]:
    out = []
    for x in _list(v):
        if isinstance(x, str) and x.strip():
            out.append(x.strip())
        elif isinstance(x, dict) and _text(x.get("id")):
            out.append(_text(x.get("id")))
    return out


def check(spec: dict, economy: dict | None = None) -> list[dict]:
    findings: list[dict] = []

    def add(rule: str, where: str, message: str) -> None:
        findings.append({"rule": rule, "severity": RULES[rule][0], "where": where, "message": message})

    # ---- economy: merge spec table with the generated config -----------------
    currencies: dict[str, dict] = {}

    def cur(cid: str) -> dict:
        return currencies.setdefault(cid, {"faucets": set(), "sinks": set(), "sources": set()})

    spec_econ = spec.get("economy") if isinstance(spec.get("economy"), dict) else {}
    for res in _dicts(spec_econ.get("resources")):
        rid = _text(res.get("id"))
        if not rid:
            continue
        c = cur(rid)
        c["faucets"] |= set(_ids(res.get("faucets")))
        c["sinks"] |= set(_ids(res.get("sinks")))
        c["sources"].add("spec")
    spec_faucets = _dicts(spec_econ.get("faucets"))
    spec_sinks = _dicts(spec_econ.get("sinks"))

    cfg_currencies: list[dict] = []
    cfg_faucets: list[dict] = []
    cfg_sinks: list[dict] = []
    upgrades: list[tuple[str, dict]] = [("spec", u) for u in _dicts((spec.get("progression") or {}).get("upgrades")
                                                                  if isinstance(spec.get("progression"), dict) else [])]
    if economy is not None:
        cfg_currencies = _dicts(economy.get("currencies"))
        cfg_faucets = _dicts(economy.get("faucets"))
        cfg_sinks = _dicts(economy.get("sinks"))
        for cc in cfg_currencies:
            cid = _text(cc.get("id"))
            if cid:
                cur(cid)["sources"].add("config")
        upgrades += [("config", u) for u in _dicts(economy.get("upgrades"))]

    for origin, faucets in (("spec", spec_faucets), ("config", cfg_faucets)):
        for f in faucets:
            cid = _text(f.get("currency"))
            if cid:
                c = cur(cid)
                c["faucets"].add(_text(f.get("id")) or "faucet")
                c["sources"].add(origin)
    sink_defs: list[tuple[str, dict]] = [("spec", s) for s in spec_sinks] + [("config", s) for s in cfg_sinks]
    for origin, s in sink_defs:
        cid = _text(s.get("currency"))
        if cid:
            c = cur(cid)
            c["sinks"].add(_text(s.get("id")) or "sink")
            c["sources"].add(origin)

    for cid in sorted(currencies):
        c = currencies[cid]
        if not c["sinks"]:
            add("GL01", f"currency:{cid}", f"'{cid}' has no sink; players pile it up and it stops mattering")
        elif c["faucets"]:
            pass
        if not c["faucets"]:
            add("GL02", f"currency:{cid}", f"'{cid}' is spent by {sorted(c['sinks']) or 'a sink'} but nothing produces it")
        if economy is not None and c["sources"] != {"spec", "config"}:
            missing = "config" if "config" not in c["sources"] else "spec"
            add("GL13", f"currency:{cid}", f"'{cid}' appears only in the {'loop spec' if missing == 'config' else 'economy config'}")

    # sinks that name a currency nobody declared, or a faucet id that does not exist
    declared_faucets = set()
    for c in currencies.values():
        declared_faucets |= c["faucets"]
    for origin, s in sink_defs:
        cid = _text(s.get("currency"))
        sid = _text(s.get("id")) or "sink"
        if not cid:
            add("GL02", f"sink:{sid}", f"sink '{sid}' ({origin}) names no currency")
        for fid in _ids(s.get("requires_faucets")):
            if fid not in declared_faucets:
                add("GL02", f"sink:{sid}", f"sink '{sid}' expects faucet '{fid}', which is not defined")

    # faucets that feed a currency whose sinks never spend what that faucet gives (informational)
    for origin, faucets in (("spec", spec_faucets), ("config", cfg_faucets)):
        for f in faucets:
            fid = _text(f.get("id"))
            spent_by = _ids(f.get("spent_by"))
            if fid and "spent_by" in f and not spent_by:
                add("GL11", f"faucet:{fid}", f"faucet '{fid}' ({origin}) lists no sink that spends it")

    # ---- GL03 upgrades -------------------------------------------------------
    if not upgrades:
        add("GL03", "progression.upgrades", "no upgrades or unlocks are defined")
    else:
        opens = [u for _, u in upgrades if u.get("adds_option_or_verb") is True]
        if not opens:
            names = sorted({_text(u.get("id")) or "upgrade" for _, u in upgrades})
            add("GL03", "progression.upgrades",
                f"none of {names} sets adds_option_or_verb: true; every upgrade only scales numbers")

    # ---- GL04 persisted meta -------------------------------------------------
    meta = spec.get("meta") if isinstance(spec.get("meta"), dict) else {}
    store = _text(meta.get("persistence")).lower()
    keys = _ids(meta.get("persisted_keys"))
    if meta.get("persisted") is not True:
        add("GL04", "meta.persisted", "meta.persisted is not true; progress does not carry to the next session")
    elif store in SESSION_ONLY_STORES or store not in PERSISTENT_STORES:
        add("GL04", "meta.persistence",
            f"meta persistence is '{store or 'unset'}'; leaderstats and memory reset when the player leaves, "
            "use datastore, profilestore, save_file, cloud_save or local_storage")
    elif not keys:
        add("GL04", "meta.persisted_keys", "no persisted meta keys are listed")
    if meta.get("persisted") is True and meta.get("changes_future_options") is not True:
        add("GL10", "meta.changes_future_options", "saved progress does not unlock new options, only bigger numbers")

    # ---- GL05 / GL12 session -------------------------------------------------
    session = spec.get("session") if isinstance(spec.get("session"), dict) else {}
    if not _text(session.get("end_condition")):
        add("GL05", "session.end_condition", "the session loop has no end condition (win, lose, timer or goal reached)")
    for k in ("start", "goal"):
        if not _text(session.get(k)):
            add("GL12", f"session.{k}", f"the session loop has no clear {k}")

    # ---- GL06 choices --------------------------------------------------------
    choices = _dicts(session.get("choices_per_cycle")) + _dicts(spec.get("choices_per_cycle"))
    meaningful = []
    for ch in choices:
        opts = _ids(ch.get("options"))
        if ch.get("meaningful", True) is not False and len(set(opts)) >= 2:
            meaningful.append(ch)
    if not meaningful:
        add("GL06", "session.choices_per_cycle",
            "no choice per cycle with at least two different options that changes how play goes")

    # ---- GL07 / GL14 core verb ----------------------------------------------
    core = spec.get("core_verb") if isinstance(spec.get("core_verb"), dict) else {}
    if not _ids(core.get("feedback_events")):
        add("GL07", "core_verb.feedback_events", "the core verb defines no feedback events (sound, flash, particles, shake, numbers)")
    mins = core.get("fun_without_rewards_minutes")
    if not isinstance(mins, (int, float)) or isinstance(mins, bool) or mins < 5:
        add("GL14", "core_verb.fun_without_rewards_minutes",
            "record the reward-free test: the core verb alone should stay fun for 5 minutes")

    # ---- GL08 escalation -----------------------------------------------------
    esc = spec.get("escalation") if isinstance(spec.get("escalation"), dict) else {}
    if not _ids(esc.get("new_behaviors")) and not _ids(esc.get("tradeoffs")):
        add("GL08", "escalation", "difficulty grows only through bigger numbers; add new enemy behaviors or player tradeoffs")

    # ---- GL09 return hooks ---------------------------------------------------
    if not _ids(spec.get("return_hooks")):
        add("GL09", "return_hooks", "nothing invites the player back next session")
    if not _ids(meta.get("loss_banks")):
        add("GL09", "meta.loss_banks", "a loss banks nothing, so a failed session gives no reason to return")

    check_engagement(spec, add)

    order = {r: i for i, r in enumerate(RULES)}
    findings.sort(key=lambda f: (f["severity"] != "error", order[f["rule"]], f["where"], f["message"]))
    return findings


def _flag(v) -> bool:
    return v is True


def check_engagement(spec: dict, add) -> None:
    """Ethical engagement warnings (GL15-GL17). Deterministic; only reads the optional engagement block."""
    eng = spec.get("engagement") if isinstance(spec.get("engagement"), dict) else {}

    # ---- GL15 streaks --------------------------------------------------------
    streaks = _dicts(eng.get("streaks"))
    for i, st in enumerate(streaks):
        sid = _text(st.get("id")) or f"streak{i + 1}"
        loss = _text(st.get("on_miss")).lower()
        if loss in STREAK_LOSS_VALUES or _flag(st.get("resets_saved_progress")):
            add("GL15", f"engagement.streaks:{sid}",
                f"missing a day on '{sid}' takes away saved progress or earned rewards. Honest way to build this: "
                "keep the streak and its pull, give it a grace day, freeze or repair, and never remove earned "
                "progress or rewards; only the streak counter restarts")
    hooks = [
        h.lower() for h in spec.get("return_hooks", []) if isinstance(h, str)] if isinstance(spec.get("return_hooks"), list) else []
    if any("streak" in h for h in hooks):
        protected = any(_text(st.get("miss_protection")).lower() in STREAK_PROTECTION_VALUES - {"none_needed"}
                        or _text(st.get("on_miss")).lower() in ("keep", "pause", "nothing")
                        for st in streaks)
        if not protected:
            add("GL15", "return_hooks",
                "a streak is used as a return hook without miss protection. Honest way to build this: keep the "
                "streak as a reason to come back, and add a grace day, freeze or repair so one missed day does "
                "not erase earned progress")

    # ---- GL16 paid random rewards -------------------------------------------
    for i, rw in enumerate(_dicts(eng.get("random_rewards"))):
        rid = _text(rw.get("id")) or f"random_reward{i + 1}"
        if not _flag(rw.get("paid")):
            continue
        if rw.get("odds_disclosed") is not True:
            add("GL16", f"engagement.random_rewards:{rid}",
                f"paid random reward '{rid}' does not record odds_disclosed: true. Honest way to build this: keep "
                "the surprise, show every possible outcome and its numerical odds before purchase, or sell the "
                "direct item instead")
        if rw.get("respects_policy_service") is not True:
            add("GL16", f"engagement.random_rewards:{rid}",
                f"paid random reward '{rid}' does not record respects_policy_service: true. Honest way to build "
                "this: keep the surprise for players who may buy it, check ArePaidRandomItemsRestricted and offer "
                "restricted players an allowed alternative, or sell the direct item")

    # ---- GL17 countdown-pressure purchases and fake scarcity -----------------
    for i, of in enumerate(_dicts(eng.get("purchase_offers"))):
        oid = _text(of.get("id")) or f"offer{i + 1}"
        msg = _text(of.get("message")).lower()
        hit = [p for p in URGENCY_PHRASES if p in msg]
        if _flag(of.get("countdown_pressure")) or _flag(of.get("urgency_timer")) or hit:
            why = f"urgency wording ({', '.join(hit)})" if hit else "a countdown or urgency timer"
            add("GL17", f"engagement.purchase_offers:{oid}",
                f"purchase offer '{oid}' pressures the player with {why}. Honest way to build this: remove the "
                "countdown and urgency wording from the offer and show what it contains; keep timers inside play, "
                "where they create tension, and show any real end date plainly")
        if _flag(of.get("fake_scarcity")) or (_text(of.get("stock")).lower() == "limited" and of.get("stock_is_real") is False):
            add("GL17", f"engagement.purchase_offers:{oid}",
                f"purchase offer '{oid}' claims limited stock that is not real (fake scarcity). Honest way to "
                "build this: if stock really is limited, show the true remaining amount; otherwise drop the claim "
                "and let the item itself carry the offer. Scarcity inside play, such as a rare drop, can stay")


def report(findings: list[dict], label: str, as_json: bool) -> None:
    errors = sum(1 for f in findings if f["severity"] == "error")
    warnings = len(findings) - errors
    if as_json:
        print(json.dumps({"spec": label, "errors": errors, "warnings": warnings, "findings": findings},
                         indent=2, sort_keys=True))
        return
    for f in findings:
        print(f"{f['severity'].upper()} {f['rule']} {f['where']}: {f['message']}")
    verdict = "FAIL" if errors else "PASS"
    print(f"game-loop gate {verdict}: {errors} error(s), {warnings} warning(s) [{label}]")


def run_one(spec_path: Path, econ_path: Path | None, as_json: bool, strict: bool) -> int:
    spec = load_doc(spec_path)
    econ = load_doc(econ_path) if econ_path else None
    findings = check(spec, econ)
    report(findings, spec_path.name, as_json)
    bad = any(f["severity"] == "error" or strict for f in findings)
    return 1 if bad else 0


def self_test() -> int:
    """Good example must pass clean; bad example must trip every error rule GL01-GL07."""
    good = EXAMPLES / "good-loop-spec.json"
    good_econ = EXAMPLES / "good-economy-config.json"
    bad = EXAMPLES / "bad-loop-spec.json"
    bad_econ = EXAMPLES / "bad-economy-config.json"
    problems = []
    g = check(load_doc(good), load_doc(good_econ))
    if g:
        problems.append(f"good example produced findings: {[(f['rule'], f['where']) for f in g]}")
    b = check(load_doc(bad), load_doc(bad_econ))
    hit = {f["rule"] for f in b if f["severity"] == "error"}
    missing = [r for r in ("GL01", "GL02", "GL03", "GL04", "GL05", "GL06", "GL07") if r not in hit]
    if missing:
        problems.append(f"bad example did not trip {missing}")
    # each error rule alone: start from the good spec and break one thing
    base = load_doc(good)
    base_econ = load_doc(good_econ)
    mutations = {
        "GL01": lambda s, e: e["currencies"].append({"id": "gems"}) or e["faucets"].append({"id": "gem_drop", "currency": "gems"}),
        "GL02": lambda s, e: e["sinks"].append({"id": "ticket_gate", "currency": "tickets"}),
        "GL03": lambda s, e: ([u.update({"adds_option_or_verb": False}) for u in s["progression"]["upgrades"]],
                              [u.update({"adds_option_or_verb": False}) for u in e["upgrades"]]),
        "GL04": lambda s, e: s["meta"].update({"persistence": "leaderstats"}),
        "GL05": lambda s, e: s["session"].update({"end_condition": ""}),
        "GL06": lambda s, e: s["session"].update({"choices_per_cycle": []}),
        "GL07": lambda s, e: s["core_verb"].update({"feedback_events": []}),
    }
    for rule, mutate in mutations.items():
        s = json.loads(json.dumps(base))
        e = json.loads(json.dumps(base_econ))
        mutate(s, e)
        errs = {f["rule"] for f in check(s, e) if f["severity"] == "error"}
        if errs != {rule}:
            problems.append(f"single fault {rule} produced errors {sorted(errs)}")
    # ethical engagement warnings GL15-GL17
    ethics_cases = {
        "GL15 streak reset": ("GL15", lambda s: s.update({"engagement": {"streaks": [
            {"id": "daily_login", "on_miss": "reset", "resets_saved_progress": True}]}})),
        "GL15 streak hook unprotected": ("GL15", lambda s: s.update({"return_hooks": s["return_hooks"] + ["daily login streak"]})),
        "GL16 paid random no odds": ("GL16", lambda s: s.update({"engagement": {"random_rewards": [
            {"id": "egg", "paid": True, "respects_policy_service": True}]}})),
        "GL16 paid random no policy check": ("GL16", lambda s: s.update({"engagement": {"random_rewards": [
            {"id": "egg", "paid": True, "odds_disclosed": True}]}})),
        "GL17 countdown purchase": ("GL17", lambda s: s.update({"engagement": {"purchase_offers": [
            {"id": "starter_pack", "countdown_pressure": True}]}})),
        "GL17 urgency wording": ("GL17", lambda s: s.update({"engagement": {"purchase_offers": [
            {"id": "starter_pack", "message": "Last chance, act now!"}]}})),
        "GL17 fake scarcity": ("GL17", lambda s: s.update({"engagement": {"purchase_offers": [
            {"id": "skin", "stock": "limited", "stock_is_real": False}]}})),
    }
    for label, (rule, mutate) in ethics_cases.items():
        s = json.loads(json.dumps(base))
        mutate(s)
        found = check(s, json.loads(json.dumps(base_econ)))
        got = {(f["rule"], f["severity"]) for f in found}
        if got != {(rule, "warning")}:
            problems.append(f"{label} produced {sorted(got)}, expected only a {rule} warning")
        for f in found:
            if "Honest way to build this:" not in f["message"]:
                problems.append(f"{label} warning has no honest-way suggestion: {f['message']}")
    # healthy engagement stays clean: protected streak, earned random reward, calm offer, free random reward
    s = json.loads(json.dumps(base))
    s["return_hooks"] = s["return_hooks"] + ["daily login streak with a grace day"]
    s["engagement"] = {
        "streaks": [{"id": "daily_login", "on_miss": "keep", "miss_protection": "grace_day"}],
        "random_rewards": [{"id": "chest", "paid": False},
                           {"id": "egg", "paid": True, "odds_disclosed": True, "respects_policy_service": True}],
        "purchase_offers": [{"id": "starter_pack", "message": "See what is inside"}],
    }
    got = check(s, json.loads(json.dumps(base_econ)))
    if got:
        problems.append(f"healthy engagement spec produced findings: {[(f['rule'], f['where']) for f in got]}")
    for p in problems:
        print("SELF-TEST FAIL:", p)
    if problems:
        return 1
    print("game-loop self-test PASS: good example clean, bad example trips GL01-GL07, each single fault trips only its rule, "
          "ethical engagement cases trip only GL15, GL16 or GL17 and each warning suggests an honest way to build it, "
          "healthy engagement stays clean")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Game-loop completeness gate")
    ap.add_argument("spec", nargs="?", help="loop spec (.json, .yaml)")
    ap.add_argument("economy", nargs="?", help="generated economy config (.json, .yaml)")
    ap.add_argument("--json", action="store_true", help="print findings as JSON")
    ap.add_argument("--strict", action="store_true", help="treat warnings as failures")
    ap.add_argument("--self-test", action="store_true", help="run the built-in good/bad example checks")
    ap.add_argument("--list-rules", action="store_true", help="list the rules and exit")
    a = ap.parse_args(argv)
    if a.list_rules:
        for r, (sev, desc) in RULES.items():
            print(f"{r} {sev}: {desc}")
        return 0
    try:
        if a.self_test:
            return self_test()
        if not a.spec:
            ap.print_usage(sys.stderr)
            return 2
        return run_one(Path(a.spec), Path(a.economy) if a.economy else None, a.json, a.strict)
    except InputError as exc:
        print(f"game-loop gate INPUT ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
