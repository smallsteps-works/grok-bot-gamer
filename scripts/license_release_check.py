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

CHOICES = ("use", "free_alternative", "decide_later")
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


def check(data, release: str, base: Path) -> list[str]:
    if release not in ("commercial", "noncommercial"):
        return ["Choose whether this release is commercial or non-commercial."]
    if not isinstance(data, dict) or isinstance(data.get("schema_version"), bool) or data.get("schema_version") != 1 or not isinstance(data.get("resources"), list):
        return ["The license record is missing its list of resources, so the game can't be checked yet."]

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

            if kind == "commercial_license" and (ob.get("trial_days") is not None or ob.get("trial_start") is not None):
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
