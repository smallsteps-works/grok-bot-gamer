#!/usr/bin/env python3
"""Release-time check for the creator's informed license choices.

Usage:
  python3 scripts/license_release_check.py LICENSE_CHOICES.json --release commercial|noncommercial
  python3 scripts/license_release_check.py --self-test

Run it before every public release or update. It reads the game project's record,
prints one combined plain-words result, and sends no notifications.
Exit status: 0 = clear to ship, 1 = shipping blocked. Standard library only.
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
import tempfile
from datetime import date
from pathlib import Path

CHOICES = ("use", "free_alternative", "start_free_upgrade_later", "decide_later")
OBLIGATION_TYPES = (
    "commercial_license", "attribution", "notice", "share_alike", "copyleft",
    "revenue_cap", "territory", "redistribution", "other",
)
APPLIES = ("always", "commercial", "noncommercial")
PERMISSIONS = ("purchased", "patron", "written_permission")
NO_OBLIGATION_LICENSES = ("CC0", "CC0-1.0", "UNLICENSE", "THE UNLICENSE", "0BSD", "PUBLIC DOMAIN")


def nonempty(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def valid_date(value) -> bool:
    if not isinstance(value, str):
        return False
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def project_relative(value, base: Path):
    """Return a path inside the project, or None for an unsafe path."""
    if not nonempty(value) or "\\" in value or ":" in value or value.startswith("/"):
        return None
    parts = value.split("/")
    if any(p in ("", ".", "..") for p in parts):
        return None
    try:
        target = (base / value).resolve()
        if base in target.parents:
            return target
    except (OSError, ValueError, RuntimeError):
        pass
    return None


def preview_errors(previews, base: Path) -> list[str]:
    if not isinstance(previews, list) or not previews:
        return ["the previews shown to the creator aren't recorded."]
    errors = []
    options = set()
    for p in previews:
        if not isinstance(p, dict) or p.get("option") not in ("licensed", "free_alternative") \
                or p.get("kind") not in ("screenshot", "clip", "playable", "audio"):
            errors.append("one of the preview records is incomplete or unclear.")
            continue
        options.add(p["option"])
        status = p.get("status")
        if status == "unavailable":
            if not nonempty(p.get("reason")) or p.get("path") is not None:
                errors.append("a missing preview needs a reason and must not point to an image.")
        elif status in ("shown", "illustrative"):
            target = project_relative(p.get("path"), base)
            if target is None:
                errors.append("every preview must be a relative file path inside the game project.")
            else:
                try:
                    exists = target.is_file() and target.stat().st_size > 0
                except OSError:
                    exists = False
                if not exists:
                    errors.append("a recorded preview file is missing or empty.")
            if status == "illustrative" and (not nonempty(p.get("label")) or not nonempty(p.get("reason"))):
                errors.append("an illustrative preview needs a clear label and a reason.")
        else:
            errors.append("it isn't recorded whether a preview was shown.")
    if options != {"licensed", "free_alternative"}:
        errors.append("record a preview, or why there wasn't one, for both options.")
    return errors


def upgrade_errors(r, release: str, base: Path) -> list[str]:
    plan = r.get("upgrade_plan")
    if not isinstance(plan, dict):
        return ["the plan for switching later hasn't been written down."]
    errors = []
    start = plan.get("starting_with")
    decision = plan.get("decision")
    if start not in ("licensed_free", "free_alternative"):
        errors.append("the plan doesn't say which free path the game started with.")
    for field, label in (
        ("what_to_switch", "what to switch"),
        ("free_use_terms", "the free terms used now"),
        ("free_alternative", "the free alternative"),
        ("trial_terms", "the trial terms"),
        ("commercial_terms", "the commercial terms"),
    ):
        if not nonempty(plan.get(field)):
            errors.append(f"the switching plan is missing {label}.")
    if project_relative(plan.get("swap_point"), base) is None:
        errors.append("the switching plan needs one module or material inside the game project.")
    days = plan.get("trial_days")
    if "trial_days" not in plan or (days is not None and (not isinstance(days, int) or isinstance(days, bool) or days <= 0)):
        errors.append("the switching plan needs the trial length, or a note that there is no trial.")
    if "trial_start" not in plan:
        errors.append("the switching plan doesn't record whether the trial has started.")
    trial_start = plan.get("trial_start")

    intent = plan.get("commercial_intent")
    if "commercial_intent" in plan and intent not in ("none", "possible", "planned"):
        errors.append("the switching plan's commercial intent isn't clear.")
    allows_anticipated = plan.get("free_allows_anticipated_commercial")
    if "free_allows_anticipated_commercial" in plan and not isinstance(allows_anticipated, bool):
        errors.append("the switching plan doesn't clearly say whether free use allows anticipated commercial use.")
    lic_upper = (r.get("license") or "").strip().upper() if isinstance(r.get("license"), str) else ""
    blocks_anticipated = (allows_anticipated is False) or ("PROSPERITY" in lic_upper)

    if decision == "pending":
        if trial_start is not None or plan.get("decided_on") is not None:
            errors.append("the trial or commercial decision is recorded as started before the creator chose to go commercial.")
        if start == "licensed_free" and blocks_anticipated and intent in ("possible", "planned"):
            errors.append(
                "this license's free terms don't allow free use when commercial use is anticipated. "
                "Start with the free alternative or record a commercial trial or license."
            )
        if start == "free_alternative" and r["present_in_release"]:
            errors.append("the licensed resource is in this release, although the creator started with the free alternative.")
        if release == "commercial":
            trial = "start the trial, " if isinstance(days, int) and not isinstance(days, bool) and days > 0 else ""
            errors.append(
                "this game started with the free path, and the creator hasn't decided what to do for a commercial release. "
                f"Show fresh previews and ask whether to {trial}buy or sponsor, or stay free."
            )
    elif decision in ("start_trial", "buy_or_sponsor", "stay_free"):
        decided = plan.get("decided_on")
        chosen = r.get("chosen_on")
        if not valid_date(chosen) or not valid_date(decided) or decided < chosen:
            errors.append("the date of the creator's later decision is missing or comes before their first choice.")
        errors.extend(preview_errors(plan.get("decision_previews_shown"), base))
        if plan.get("decision_previews_made_on") != decided or not valid_date(decided):
            errors.append("the later decision needs fresh previews made for that decision.")
        if decision == "start_trial":
            if days is None or not valid_date(trial_start) or trial_start != decided:
                errors.append("the trial must start on the date the creator chose to start it.")
        elif trial_start is not None:
            if not valid_date(trial_start) or not valid_date(chosen) or not valid_date(decided) \
                    or not (chosen <= trial_start <= decided) or days is None:
                errors.append("the recorded trial start doesn't match the creator's decision.")
        if decision == "stay_free" and r["present_in_release"]:
            errors.append("it is still in this release, although the creator chose to stay free. Switch to the free alternative or record a new choice.")
    else:
        errors.append("the switching plan doesn't say whether the creator made a later decision.")

    obligations = r.get("obligations")
    if isinstance(obligations, list):
        for ob in obligations:
            if isinstance(ob, dict) and ob.get("type") == "commercial_license":
                if ob.get("trial_start") is not None or decision == "start_trial":
                    if ob.get("trial_start") != trial_start:
                        errors.append("the license conditions and the switching plan record different trial start dates.")
    if decision in ("start_trial", "buy_or_sponsor") and release == "commercial" and r["present_in_release"]:
        has_commercial = isinstance(obligations, list) and any(
            isinstance(ob, dict) and ob.get("type") == "commercial_license" and ob.get("applies_to") in ("always", "commercial")
            for ob in obligations
        )
        if not has_commercial:
            errors.append("the commercial license needed to release this game hasn't been written down.")
    return errors


def tier_warnings(data) -> list[str]:
    """Size-based license tiers give a plain heads-up and never block shipping."""
    if not isinstance(data, dict) or not isinstance(data.get("resources"), list):
        return []
    warnings = []
    size = data.get("team_size")
    org = data.get("org_type")
    size_ok = isinstance(size, int) and not isinstance(size, bool) and size >= 1
    org_ok = isinstance(org, str) and org in ("individual", "for_profit", "nonprofit")
    for i, r in enumerate(data["resources"], 1):
        if not isinstance(r, dict) or r.get("present_in_release") is not True or "size_tiers" not in r:
            continue
        name = r.get("name") if nonempty(r.get("name")) else f"License record {i}"
        tiers = r["size_tiers"]
        if not isinstance(tiers, list):
            warnings.append(f"{name}: I couldn't read its free team-size limits. Check its license.")
            continue
        obligations = r.get("obligations")
        paid = isinstance(obligations, list) and any(
            isinstance(ob, dict) and ob.get("type") == "commercial_license"
            and isinstance(ob.get("permission"), dict)
            and ob["permission"].get("type") in ("purchased", "patron", "written_permission")
            and valid_date(ob["permission"].get("date"))
            and nonempty(ob["permission"].get("evidence"))
            and ob["permission"].get("version") == r.get("version")
            for ob in obligations
        )
        if paid:
            continue
        unknown = False
        for tier in tiers:
            if not isinstance(tier, dict) or not isinstance(tier.get("org_types"), list) or not tier["org_types"] \
                    or any(o not in ("individual", "for_profit", "nonprofit") for o in tier["org_types"]) \
                    or not isinstance(tier.get("free_up_to_team_size"), int) \
                    or isinstance(tier.get("free_up_to_team_size"), bool) or tier["free_up_to_team_size"] < 0:
                warnings.append(f"{name}: I couldn't read one of its free team-size limits. Check its license.")
                continue
            if org_ok and org not in tier["org_types"]:
                continue
            if not org_ok or not size_ok:
                unknown = True
                continue
            limit = tier["free_up_to_team_size"]
            if size > limit:
                extra = f" {tier['description']}" if nonempty(tier.get("description")) else ""
                warnings.append(f"{name}: your recorded team size is {size}, which is more than the {limit} allowed by its free tier.{extra}")
        if unknown:
            warnings.append(f"{name}: its free license depends on team size or organization type, and those details aren't fully recorded.")
    return warnings


def check(data, release: str, base: Path) -> list[str]:
    if release not in ("commercial", "noncommercial"):
        return ["Choose whether this release is commercial or non-commercial."]
    if not isinstance(data, dict) or isinstance(data.get("schema_version"), bool) or data.get("schema_version") != 1 or not isinstance(data.get("resources"), list):
        return ["The license record is missing its list of resources, so the game can't be checked yet."]

    marked = data.get("marked_for_commercial_release", False)
    if not isinstance(marked, bool):
        return ["The record doesn't clearly say whether this game is meant for a commercial release."]
    if marked:
        release = "commercial"

    errors: list[str] = []
    seen: set[str] = set()
    base = base.resolve()
    for i, r in enumerate(data["resources"], 1):
        if not isinstance(r, dict):
            errors.append(f"License record {i} can't be read.")
            continue
        name = r.get("name") if nonempty(r.get("name")) else f"License record {i}"

        def fail(msg: str) -> None:
            errors.append(f"{name}: {msg}")

        rid = r.get("id")
        if not nonempty(rid) or rid in seen:
            fail("the record needs its own unique ID.")
        else:
            seen.add(rid)
        choice = r.get("choice")
        if choice not in CHOICES:
            fail("there is no recorded choice from the creator.")
            continue
        present = r.get("present_in_release")
        if not isinstance(present, bool):
            fail("it isn't recorded whether this release contains it.")
            continue
        if "previews_shown" in r:
            for err in preview_errors(r["previews_shown"], base):
                fail(err)
        elif choice == "start_free_upgrade_later":
            fail("the previews shown to the creator aren't recorded.")
        if choice == "start_free_upgrade_later":
            for err in upgrade_errors(r, release, base):
                fail(err)
        if not present:
            continue
        if choice == "decide_later":
            fail("it is in this release, but no decision has been made about using it.")
            continue
        if choice == "free_alternative":
            fail("it is still in this release, although the free alternative was chosen. Remove it or record a new choice.")
            continue

        if not nonempty(r.get("name")) or not nonempty(r.get("source_url")) or not nonempty(r.get("version")):
            fail("record its name, source and version before shipping.")
        if not valid_date(r.get("chosen_on")):
            fail("the date of the creator's choice is missing.")
        lic = r.get("license")
        if r.get("license_status") != "verified" or not nonempty(lic) or lic.strip().upper() in (
                "UNKNOWN", "NONE", "NOASSERTION", "UNSPECIFIED", "UNCLEAR"):
            fail("I couldn't confirm what permission its maker gives, so the license needs to be checked.")
        if r.get("security_status") == "failed":
            fail("it didn't pass the safety check.")
        elif r.get("security_status") not in ("clean", "caution"):
            fail("its safety check hasn't been completed.")

        obligations = r.get("obligations")
        no_ob_ok = nonempty(lic) and lic.strip().upper() in NO_OBLIGATION_LICENSES
        if not isinstance(obligations, list) or (not obligations and not no_ob_ok):
            fail("its license conditions haven't been written down.")
            continue
        for ob in obligations:
            if not isinstance(ob, dict) or ob.get("type") not in OBLIGATION_TYPES or ob.get("applies_to") not in APPLIES \
                    or not nonempty(ob.get("description")):
                fail("one of its license conditions is incomplete or unclear.")
                continue
            desc = ob["description"]
            kind = ob["type"]

            if ob["applies_to"] not in ("always", release):
                continue

            plan = r.get("upgrade_plan")
            bought_without_trial = (choice == "start_free_upgrade_later" and isinstance(plan, dict)
                                    and plan.get("decision") in ("pending", "buy_or_sponsor", "stay_free")
                                    and ob.get("trial_start") is None)
            if kind == "commercial_license" and bought_without_trial:
                days = ob.get("trial_days")
                if days is not None and (not isinstance(days, int) or isinstance(days, bool) or days <= 0):
                    fail("the trial length is missing.")
                    continue
            elif kind == "commercial_license" and (ob.get("trial_days") is not None or ob.get("trial_start") is not None):
                days = ob.get("trial_days")
                if not isinstance(days, int) or isinstance(days, bool) or days <= 0 or not valid_date(ob.get("trial_start")):
                    fail("the trial start date or length is missing.")
                    continue

            if kind == "commercial_license":
                perm = ob.get("permission")
                # A trial never replaces permission for a commercial release.
                if not isinstance(perm, dict) or perm.get("type") not in PERMISSIONS \
                        or not valid_date(perm.get("date")) or not nonempty(perm.get("evidence")):
                    fail(f"{desc} No purchase or permission is recorded yet.")
                elif perm.get("version") != r.get("version"):
                    fail(f"{desc} The recorded permission is for a different or unknown version.")
                continue

            if kind == "revenue_cap" and "limit" in ob:
                limit, current = ob.get("limit"), ob.get("current")
                numeric = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool) and v >= 0
                if not numeric(limit) or not numeric(current):
                    fail(f"{desc} The current amount hasn't been recorded.")
                    continue
                if current > limit:
                    perm = ob.get("permission")
                    if not (isinstance(perm, dict) and perm.get("type") in PERMISSIONS
                            and valid_date(perm.get("date")) and nonempty(perm.get("evidence"))
                            and perm.get("version") == r.get("version")):
                        fail(f"{desc} The recorded amount is over the license limit.")
                    continue

            if ob.get("met") is not True or not nonempty(ob.get("evidence")):
                fail(f"{desc} This hasn't been marked as done.")
                continue

            if kind == "attribution" and not nonempty(ob.get("text")):
                fail(f"{desc} The required credit text is missing.")
                continue
            if ob.get("file") is not None:
                if not nonempty(ob.get("file")) or not nonempty(ob.get("text")):
                    fail(f"{desc} The file or the text it should contain is missing.")
                    continue
                rel = Path(ob["file"])
                try:
                    target = (base / rel).resolve()
                    inside = not rel.is_absolute() and (target == base or base in target.parents)
                    content = target.read_text(encoding="utf-8") if inside else None
                except (OSError, UnicodeDecodeError, ValueError):
                    content = None
                if content is None:
                    fail(f"{desc} The release file that should contain this couldn't be read.")
                elif ob["text"] not in content:
                    fail(f"{desc} The required text is missing from the release file.")
    return errors


def self_test() -> int:
    base_record = {
        "id": "example", "name": "Example shader library", "source_url": "https://example.org/shader",
        "version": "1.0", "license": "Example trial license", "license_status": "verified",
        "security_status": "clean", "choice": "use", "chosen_on": "2027-01-01",
        "present_in_release": True,
        "obligations": [
            {"type": "commercial_license", "applies_to": "commercial",
             "description": "A commercial release needs a commercial license.",
             "trial_start": "2027-01-01", "trial_days": 30, "permission": None},
            {"type": "attribution", "applies_to": "always", "description": "Add the maker's credit.",
             "text": "Example credit", "file": "CREDITS.md", "met": True, "evidence": "Credit checked"},
        ],
    }
    permission = {"type": "purchased", "date": "2027-01-02", "version": "1.0", "evidence": "Creator confirmed purchase"}
    failures = 0
    count = 0
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "CREDITS.md").write_text("Example credit\n", encoding="utf-8")

        def run(label, change, blocked, release="commercial"):
            nonlocal failures, count
            r = copy.deepcopy(base_record)
            r["obligations"][0]["permission"] = copy.deepcopy(permission)
            change(r)
            errs = check({"schema_version": 1, "resources": [r]}, release, root)
            count += 1
            if bool(errs) != blocked:
                failures += 1
                print(f"FAIL: {label}: {errs}")

        def drop_permission(r):
            r["obligations"][0]["permission"] = None

        run("purchased commercial release", lambda r: None, False)
        run("trial without purchase, commercial", drop_permission, True)
        run("trial without purchase, noncommercial", drop_permission, False, "noncommercial")
        run("purchase for another version", lambda r: r["obligations"][0]["permission"].update(version="0.9"), True)
        run("missing trial start", lambda r: r["obligations"][0].pop("trial_start"), True)
        run("credit not done", lambda r: r["obligations"][1].update(met=False), True)
        run("credit absent from file", lambda r: r["obligations"][1].update(text="Another credit"), True)
        run("file outside project", lambda r: r["obligations"][1].update(file="../CREDITS.md"), True)
        run("unknown license", lambda r: r.update(license="UNKNOWN", license_status="unclear"), True)
        run("failed security audit", lambda r: r.update(security_status="failed"), True)
        run("security not checked", lambda r: r.update(security_status="unverified"), True)
        run("no conditions recorded", lambda r: r.update(obligations=[]), True)
        run("deferred but included", lambda r: r.update(choice="decide_later"), True)
        run("alternative chosen but included", lambda r: r.update(choice="free_alternative"), True)
        run("deferred and not included", lambda r: r.update(choice="decide_later", present_in_release=False), False)
        run("invalid choice", lambda r: r.update(choice=None), True)
        cap = {"type": "revenue_cap", "applies_to": "always", "description": "Stay within the revenue limit.",
               "limit": 100, "current": 50, "met": True, "evidence": "Creator confirmed revenue"}
        run("within revenue cap", lambda r: r["obligations"].append(dict(cap)), False)
        run("over revenue cap", lambda r: r["obligations"].append(dict(cap, current=101)), True)
        run("unknown revenue", lambda r: r["obligations"].append(dict(cap, current=None)), True)
        run("permissive CC0 with empty obligations", lambda r: r.update(license="CC0-1.0", obligations=[]), False)
        run("permissive MIT with met notice", lambda r: r.update(license="MIT", obligations=[{"type": "notice", "applies_to": "always", "description": "Keep MIT license notice.", "met": True, "evidence": "Included in THIRD_PARTY_LICENSES.md"}]), False)
        run("permissive MIT with empty obligations", lambda r: r.update(license="MIT", obligations=[]), True)
        run("noncommercial release without commercial trial start", lambda r: (r["obligations"][0].pop("trial_start"), r["obligations"][0].update(permission=None)), False, "noncommercial")
        run("commercial release with null trial_days and permission", lambda r: r["obligations"][0].update(trial_days=None, trial_start=None), False)
        run("met notice with null file", lambda r: r["obligations"][1].update(file=None), False)
        previews = [
            {"option": "licensed", "kind": "screenshot", "status": "shown", "path": "choice-previews/example/licensed.png"},
            {"option": "free_alternative", "kind": "screenshot", "status": "shown", "path": "choice-previews/example/free.png"},
            {"option": "licensed", "kind": "clip", "status": "shown", "path": "choice-previews/example/licensed.mp4"},
            {"option": "free_alternative", "kind": "playable", "status": "shown", "path": "choice-previews/example/free/index.html"},
        ]
        for rel in (
            "choice-previews/example/licensed.png",
            "choice-previews/example/free.png",
            "choice-previews/example/licensed.mp4",
            "choice-previews/example/free/index.html",
            "choice-previews/example/illustration.png",
        ):
            fp = root / rel
            fp.parent.mkdir(parents=True, exist_ok=True)
            fp.write_bytes(b"preview-data")
        empty_preview = root / "choice-previews/example/empty.png"
        empty_preview.write_bytes(b"")
        with_previews = lambda r: r.update(previews_shown=copy.deepcopy(previews))
        run("recorded preview files", with_previews, False)
        run("missing preview file on disk", lambda r: (
            with_previews(r), r["previews_shown"][0].update(path="choice-previews/example/missing.png")), True)
        run("empty preview file on disk", lambda r: (
            with_previews(r), r["previews_shown"][0].update(path="choice-previews/example/empty.png")), True)
        for bad in ("/" + "tmp/preview.png", "../preview.png", "choice-previews/../../preview.png",
                    "C:" + "\\preview.png", "https://example.org/preview.png", "", None):
            run(f"unsafe preview path {bad!r}", lambda r, bad=bad: (
                with_previews(r), r["previews_shown"][0].update(path=bad)), True)
        outside = Path(tmp) / "outside"
        outside.mkdir()
        inside = Path(tmp) / "project"
        inside.mkdir()
        try:
            (inside / "linked").symlink_to(outside, target_is_directory=True)
        except (OSError, NotImplementedError):
            pass
        else:
            escaped = copy.deepcopy(previews)
            escaped[0]["path"] = "linked/preview.png"
            count += 1
            if not preview_errors(escaped, inside.resolve()):
                failures += 1
                print("FAIL: preview symlink outside project")
        run("preview record empty", lambda r: r.update(previews_shown=[]), True)
        run("preview for only one option", lambda r: r.update(previews_shown=[copy.deepcopy(previews[0])]), True)
        unavailable = {"option": "free_alternative", "kind": "screenshot", "status": "unavailable",
                       "reason": "The editor couldn't render this scene."}
        run("preview unavailable with reason", lambda r: r.update(previews_shown=[copy.deepcopy(previews[0]), dict(unavailable)]), False)
        run("preview unavailable without reason", lambda r: r.update(previews_shown=[
            copy.deepcopy(previews[0]), {k: v for k, v in unavailable.items() if k != "reason"}]), True)
        run("unavailable preview with an image", lambda r: r.update(previews_shown=[
            copy.deepcopy(previews[0]), dict(unavailable, path="choice-previews/other.png")]), True)
        illustration = {"option": "free_alternative", "kind": "screenshot", "status": "illustrative",
                        "path": "choice-previews/example/illustration.png", "reason": "The scene couldn't be rendered.",
                        "label": "Illustration only: this is not a capture from your game."}
        run("labelled illustration", lambda r: r.update(previews_shown=[copy.deepcopy(previews[0]), dict(illustration)]), False)
        run("unlabelled illustration", lambda r: r.update(previews_shown=[
            copy.deepcopy(previews[0]), {k: v for k, v in illustration.items() if k != "label"}]), True)
        for choice in ("free_alternative", "decide_later"):
            run(f"previews recorded for {choice}", lambda r, choice=choice: (
                with_previews(r), r.update(choice=choice, present_in_release=False)), False)
            run(f"unsafe preview for {choice}", lambda r, choice=choice: (
                with_previews(r), r.update(choice=choice, present_in_release=False),
                r["previews_shown"][0].update(path="../preview.png")), True)

        def start_free(r):
            with_previews(r)
            r["choice"] = "start_free_upgrade_later"
            r["obligations"][0].update(trial_start=None, permission=None)
            r["upgrade_plan"] = {
                "starting_with": "licensed_free",
                "free_use_terms": "Free for non-commercial games.",
                "swap_point": "src/effects/water.js",
                "what_to_switch": "Switch the water effect in the water module.",
                "free_alternative": "Original water effect",
                "trial_terms": "30-day commercial trial.",
                "trial_days": 30,
                "trial_start": None,
                "commercial_terms": "Buy a commercial license or sponsor the maker.",
                "decision": "pending",
            }

        def decide(r, decision):
            start_free(r)
            r["upgrade_plan"].update(
                decision=decision, decided_on="2027-02-01",
                decision_previews_made_on="2027-02-01",
                decision_previews_shown=copy.deepcopy(previews),
            )
            if decision == "start_trial":
                r["upgrade_plan"]["trial_start"] = "2027-02-01"
                r["obligations"][0]["trial_start"] = "2027-02-01"
            elif decision == "buy_or_sponsor":
                r["obligations"][0]["permission"] = dict(permission, date="2027-02-01")
            elif decision == "stay_free":
                r["present_in_release"] = False

        def start_alternative(r):
            start_free(r)
            r["upgrade_plan"]["starting_with"] = "free_alternative"
            r["present_in_release"] = False

        run("start free, noncommercial", start_free, False, "noncommercial")
        run("start free, commercial before decision", start_free, True)
        run("start with alternative, noncommercial", start_alternative, False, "noncommercial")
        run("start with alternative, commercial before decision", start_alternative, True)
        run("start free without previews", lambda r: (start_free(r), r.pop("previews_shown")), True, "noncommercial")
        run("start free without switching plan", lambda r: (start_free(r), r.pop("upgrade_plan")), True, "noncommercial")
        run("switching plan outside project", lambda r: (start_free(r), r["upgrade_plan"].update(swap_point="../water.js")), True, "noncommercial")
        run("switching plan missing terms", lambda r: (start_free(r), r["upgrade_plan"].pop("commercial_terms")), True, "noncommercial")
        run("trial started before commercial decision", lambda r: (
            start_free(r), r["upgrade_plan"].update(trial_start="2027-01-01")), True, "noncommercial")
        run("obligation trial started before decision", lambda r: (
            start_free(r), r["obligations"][0].update(trial_start="2027-01-01")), True, "noncommercial")
        run("alternative start but licensed resource included", lambda r: (
            start_alternative(r), r.update(present_in_release=True)), True, "noncommercial")
        run("commercial after choosing to buy", lambda r: decide(r, "buy_or_sponsor"), False)
        run("commercial after choosing patron", lambda r: (
            decide(r, "buy_or_sponsor"), r["obligations"][0]["permission"].update(type="patron")), False)
        run("buy chosen but not completed", lambda r: (
            decide(r, "buy_or_sponsor"), r["obligations"][0].update(permission=None)), True)
        run("trial chosen, commercial release blocked", lambda r: decide(r, "start_trial"), True)
        run("trial chosen, development noncommercial", lambda r: decide(r, "start_trial"), False, "noncommercial")
        run("trial date differs from decision", lambda r: (
            decide(r, "start_trial"), r["upgrade_plan"].update(trial_start="2027-01-01"),
            r["obligations"][0].update(trial_start="2027-01-01")), True, "noncommercial")
        run("stay free and switched", lambda r: decide(r, "stay_free"), False)
        run("stay free but licensed resource remains", lambda r: (
            decide(r, "stay_free"), r.update(present_in_release=True)), True)
        run("later decision without fresh previews", lambda r: (
            decide(r, "buy_or_sponsor"), r["upgrade_plan"].pop("decision_previews_shown")), True)
        run("later decision with old previews", lambda r: (
            decide(r, "buy_or_sponsor"), r["upgrade_plan"].update(decision_previews_made_on="2027-01-01")), True)
        run("later decision without date", lambda r: (
            decide(r, "buy_or_sponsor"), r["upgrade_plan"].pop("decided_on")), True)
        run("buy_or_sponsor without commercial_license obligation", lambda r: (
            decide(r, "buy_or_sponsor"), r.update(obligations=[r["obligations"][1]])), True)
        run("start_trial with null obligation trial_start", lambda r: (
            decide(r, "start_trial"), r["obligations"][0].update(trial_start=None)), True, "noncommercial")
        run("anticipated commercial use blocks Prosperity licensed_free", lambda r: (
            start_free(r), r.update(license="Prosperity Public License 3.0.0"),
            r["upgrade_plan"].update(commercial_intent="planned")), True, "noncommercial")
        run("anticipated commercial use blocks explicit free_allows_anticipated_commercial false", lambda r: (
            start_free(r), r["upgrade_plan"].update(
                commercial_intent="possible", free_allows_anticipated_commercial=False)), True, "noncommercial")
        run("no anticipated commercial use allows Prosperity licensed_free", lambda r: (
            start_free(r), r.update(license="Prosperity Public License 3.0.0"),
            r["upgrade_plan"].update(commercial_intent="none")), False, "noncommercial")
        run("anticipated commercial use allows free_alternative start", lambda r: (
            start_alternative(r), r.update(license="Prosperity Public License 3.0.0"),
            r["upgrade_plan"].update(commercial_intent="planned", free_allows_anticipated_commercial=False)),
            False, "noncommercial")

        def document(change, **extra):
            r = copy.deepcopy(base_record)
            r["obligations"][0]["permission"] = copy.deepcopy(permission)
            change(r)
            return {"schema_version": 1, "resources": [r], **extra}

        def expect(label, condition):
            nonlocal failures, count
            count += 1
            if not condition:
                failures += 1
                print(f"FAIL: {label}")

        expect("marked for commercial release blocks pending choice",
               bool(check(document(start_free, marked_for_commercial_release=True), "noncommercial", root)))
        expect("marked for commercial release with invalid value",
               bool(check(document(lambda r: None, marked_for_commercial_release="yes"), "noncommercial", root)))
        expect("pending commercial message offers new choices",
               any("fresh previews" in e and "start the trial" in e and "stay free" in e
                   for e in check(document(start_free), "commercial", root)))

        def tiered(r):
            r.update(license="Example size-based license", obligations=[
                {"type": "notice", "applies_to": "always", "description": "Keep the notice.",
                 "met": True, "evidence": "Included"}],
                size_tiers=[{"org_types": ["for_profit"], "free_up_to_team_size": 3,
                             "description": "Check whether a company license is needed."}])

        for label, size, org, warned in (
            ("below tier", 2, "for_profit", 0),
            ("at tier", 3, "for_profit", 0),
            ("above tier", 4, "for_profit", 1),
            ("individual", 1, "individual", 0),
            ("nonprofit", 10, "nonprofit", 0),
            ("unknown team", None, None, 1),
            ("zero team size warns", 0, "for_profit", 1),
        ):
            doc = document(tiered, team_size=size, org_type=org)
            expect(f"size tier: {label}", len(tier_warnings(doc)) == warned and not check(doc, "commercial", root))
        doc = document(tiered, team_size=8, org_type="for_profit")
        doc["resources"][0]["present_in_release"] = False
        expect("size tier ignored when resource is absent", not tier_warnings(doc))
        doc = document(tiered, team_size=8, org_type="for_profit")
        doc["resources"][0]["size_tiers"] = "invalid"
        expect("unreadable size tier warns without blocking",
               bool(tier_warnings(doc)) and not check(doc, "commercial", root))

        count += 1
        if not check({}, "commercial", root):
            failures += 1
            print("FAIL: malformed record")
        count += 1
        if not check({"schema_version": True, "resources": []}, "commercial", root):
            failures += 1
            print("FAIL: boolean schema_version")
    if failures:
        print(f"license_release_check self-test: {failures} of {count} failed")
        return 1
    print(f"license_release_check self-test: {count} checks passed")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Check informed license choices before releasing a game.")
    ap.add_argument("record", nargs="?", help="The game project's LICENSE_CHOICES.json")
    ap.add_argument("--release", choices=("commercial", "noncommercial"))
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if not args.record or not args.release:
        ap.error("give LICENSE_CHOICES.json and --release commercial|noncommercial")
    path = Path(args.record)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        print("Shipping is on hold: the game's license record couldn't be read.")
        return 1
    errors = check(data, args.release, path.resolve().parent)
    warnings = tier_warnings(data)
    if warnings:
        print("Heads-up about team size:")
        for w in warnings:
            print(f"- {w}")
    if errors:
        print("Shipping is on hold until these license conditions are met:")
        for e in errors:
            print(f"- {e}")
        print("You can complete the missing step, switch to another resource, or leave the release for later.")
        return 1
    print("License check passed: the recorded license conditions are met for this release.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
