#!/usr/bin/env python3
"""Pre-staging check for research stream output before it is merged into the public repo.

Usage:
  python3 scripts/prestage_check.py STAGED.json [STAGED.json ...]
  python3 scripts/prestage_check.py --repo            # scan the committed repo text files instead
  python3 scripts/prestage_check.py --repo --privacy-only
                                                      # repo scan for local paths / private tokens only

Flags two kinds of problems:
  1. Local filesystem paths and private tokens: the same privacy patterns used by
     scripts/verify_repo.py (absolute paths under the box workspace or home, and
     personal or secret tokens). The public Roblox creator-docs
     prefix https://create.roblox.com/docs/workspace/ is the only exemption.
  2. Unverified numeric claims: a sentence that states a number (a measurement,
     threshold, percentage, duration, size or count) and also says the claim is
     unverified, snippet-only, not opened, or not confirmed. Such numbers must be
     re-read from a cached source, labelled as a lead outside the node facts, or removed
     before staging.

--privacy-only skips the unverified-numeric-claim check. It exists for the CI repo
scan: committed text legitimately contains sentences that mention unverified
numbers (for example protocol text about "unverified benchmarks", or notes that
label a figure as unverified), while staged stream files should still get the
full check.

Exit status is 1 when any problem is found, 0 otherwise. Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

# Built by concatenation so this file never matches its own scan.
LOCAL_PATTERNS = [
    re.compile('/work' + 'space/', re.I),
    re.compile('/home/' + 'box/', re.I),
    re.compile('/cur' + 'sor/', re.I),
    re.compile('nehe' + 'miah', re.I),
    re.compile('onward' + ' and upward', re.I),
    re.compile(r'(?:ghp_|sk-|xox[baprs]-|AKIA)[A-Za-z0-9_\-]{10,}'),
]
ROBLOX_DOCS_WORKSPACE_URL = re.compile(r'https://create\.roblox\.com/docs/work' + 'space/', re.I)
LOCAL_WORKSPACE_TOKEN = '/' + 'work' + 'space/'

UNVERIFIED = re.compile(
    r'unverified|not verified|could not be verified|not confirmed|unconfirmed|snippet[- ]only|'
    r'search snippets?|snippets? of|not opened|threads? not opened|not cached|only visible as',
    re.I,
)
# Numbers that look like claims: integers/decimals with optional unit, percentages, versions excluded loosely.
NUMBER = re.compile(
    r'(?<![\w./#-])\d+(?:[.,]\d+)?\s*(?:%|ms|s\b|sec|seconds?|frames?|fps|hz|px|dp|pt|mb|kb|gb|studs?|units?|m\b|cm|x\b|hours?|minutes?)?',
    re.I,
)
VERSIONISH = re.compile(r'\b(?:godot|unity|unreal|bevy|issue|pr|#)\s*#?\d', re.I)
SENTENCE_SPLIT = re.compile(r'(?<=[.!?])\s+(?=[A-Z(\["\'])')


def scan_text(text: str) -> list[str]:
    cleaned = ROBLOX_DOCS_WORKSPACE_URL.sub('https://create.roblox.com/docs/roblox-docs-section/', text)
    hits = []
    for pat in LOCAL_PATTERNS:
        target = cleaned if pat.pattern.lower() == LOCAL_WORKSPACE_TOKEN else text
        m = pat.search(target)
        if m:
            hits.append(f'local-path/private token {m.group(0)!r}')
    return hits


def numeric_claim(sentence: str) -> bool:
    if not UNVERIFIED.search(sentence):
        return False
    stripped = VERSIONISH.sub(' ', sentence)
    for m in NUMBER.finditer(stripped):
        tok = m.group(0).strip()
        if tok:
            return True
    return False


def walk(obj, path: str, out: list[tuple[str, str]]) -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            walk(v, f'{path}.{k}', out)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            walk(v, f'{path}[{i}]', out)
    elif isinstance(obj, str):
        out.append((path, obj))


def check_file(path: Path) -> list[str]:
    problems: list[str] = []
    raw = path.read_text(encoding='utf-8')
    strings: list[tuple[str, str]] = []
    if path.suffix == '.jsonl':
        for ln, line in enumerate(raw.splitlines(), 1):
            if line.strip():
                walk(json.loads(line), f'line{ln}', strings)
    elif path.suffix == '.json':
        walk(json.loads(raw), '', strings)
    else:
        strings = [(f'line{ln}', line) for ln, line in enumerate(raw.splitlines(), 1)]
    for where, text in strings:
        for hit in scan_text(text):
            problems.append(f'{path.name} {where}: {hit}: {text[:140]}')
        for sentence in ([] if PRIVACY_ONLY else SENTENCE_SPLIT.split(text)):
            if numeric_claim(sentence):
                problems.append(f'{path.name} {where}: unverified numeric claim: {sentence.strip()[:200]}')
    return problems


PRIVACY_ONLY = False


def main() -> int:
    global PRIVACY_ONLY
    ap = argparse.ArgumentParser(description='Pre-staging check for local paths and unverified numeric claims.')
    ap.add_argument('files', nargs='*')
    ap.add_argument('--repo', action='store_true', help='scan committed repo text files')
    ap.add_argument('--privacy-only', action='store_true',
                    help='only check for local paths and private tokens (skip unverified numeric claims)')
    args = ap.parse_args()
    PRIVACY_ONLY = args.privacy_only
    paths = [Path(f) for f in args.files]
    if args.repo:
        for p in sorted(REPO_ROOT.rglob('*')):
            if p.is_file() and p.suffix in ('.md', '.json', '.jsonl') and '.git' not in p.parts and '.cache' not in p.parts:
                paths.append(p)
    if not paths:
        ap.error('give staged files or --repo')
    problems: list[str] = []
    for p in paths:
        problems.extend(check_file(p))
    local = [p for p in problems if 'local-path' in p]
    numeric = [p for p in problems if 'unverified numeric' in p]
    for p in problems:
        print(p)
    print(f'prestage_check: {len(paths)} file(s), {len(local)} local-path/private hit(s), {len(numeric)} unverified numeric claim(s)')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
