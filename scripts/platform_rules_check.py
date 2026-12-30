#!/usr/bin/env python3
"""Protocol 26: platform rules precis index checks.

Offline (default, used by CI): validate scripts/platform_rules_index.json, confirm every
precis file exists, and report precis that are stale (more than stale_after_days past
last_verified). No network access.

Optional network: --fetch re-reads each source politely and compares its fingerprint
with the stored one, reporting changed, unchanged, new_fingerprint_available or
unreachable. It never edits the index unless --write-observed <file> is given, which
writes observations to a separate file for a maintainer to review.

Usage:
  python3 scripts/platform_rules_check.py [--today YYYY-MM-DD] [--fail-on-stale] [--json]
  python3 scripts/platform_rules_check.py --fetch [--platform roblox] [--delay 4]
  python3 scripts/platform_rules_check.py --self-test
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
INDEX = REPO_ROOT / 'scripts' / 'platform_rules_index.json'
PRECIS_DIR = 'textbook/platform-rules/'
REQUIRED_PLATFORMS = {'roblox', 'steam', 'google_play', 'apple_app_store', 'meta_quest', 'itch_io', 'web_hosting'}
CONFIDENCE = {'high', 'medium', 'low'}
DATE_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
SHA_RE = re.compile(r'^[0-9a-f]{64}$')
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'


class _TextExtractor(HTMLParser):
    SKIP = {'script', 'style', 'noscript', 'svg', 'template', 'nav', 'header', 'footer'}
    BLOCK = {'p', 'div', 'li', 'br', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'tr', 'td', 'th',
             'section', 'article', 'ul', 'ol', 'table', 'pre', 'blockquote', 'dt', 'dd'}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []
        self.skip = 0
        self.main_depth = 0
        self.mains: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        if tag in self.BLOCK:
            self.out.append('\n')
        if tag == 'main':
            self.main_depth += 1

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip:
            self.skip -= 1
        if tag in self.BLOCK:
            self.out.append('\n')
        if tag == 'main' and self.main_depth:
            self.main_depth -= 1
            if not self.main_depth:
                self.mains.append(''.join(self.out))
                self.out = []

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def normalize_html(html: str) -> str:
    p = _TextExtractor()
    p.feed(html)
    text = '\n'.join(p.mains) if p.mains else ''.join(p.out)
    lines = [re.sub(r'\s+', ' ', line).strip() for line in text.split('\n')]
    return '\n'.join(line for line in lines if line)


def fingerprint(html: str) -> str:
    return hashlib.sha256(normalize_html(html).encode('utf-8')).hexdigest()


def parse_date(value) -> dt.date | None:
    if not isinstance(value, str) or not DATE_RE.match(value):
        return None
    try:
        return dt.date.fromisoformat(value)
    except ValueError:
        return None


def validate_index(data, root: Path = REPO_ROOT) -> list[str]:
    errs: list[str] = []
    if not isinstance(data, dict):
        return ['index must be a JSON object']
    if data.get('schema_version') != '1.0':
        errs.append("schema_version must be '1.0'")
    stale_days = data.get('stale_after_days')
    if not isinstance(stale_days, int) or stale_days <= 0:
        errs.append('stale_after_days must be a positive integer')
    platforms = data.get('platforms')
    if not isinstance(platforms, list) or not platforms:
        return errs + ['platforms must be a non-empty list']
    seen_p: set[str] = set()
    seen_s: set[str] = set()
    for p in platforms:
        pid = p.get('id') if isinstance(p, dict) else None
        where = f'platform {pid!r}'
        if not isinstance(pid, str) or not pid:
            errs.append('platform missing id')
            continue
        if pid in seen_p:
            errs.append(f'{where}: duplicate id')
        seen_p.add(pid)
        precis = p.get('precis')
        if not isinstance(precis, str) or not precis.startswith(PRECIS_DIR):
            errs.append(f'{where}: precis must be a path under {PRECIS_DIR}')
        elif not (root / precis).is_file():
            errs.append(f'{where}: precis file missing: {precis}')
        else:
            text = (root / precis).read_text(encoding='utf-8')
            if 'Not authoritative' not in text and 'never authoritative' not in text:
                errs.append(f'{where}: precis must state that it is not authoritative')
        if parse_date(p.get('last_verified')) is None:
            errs.append(f'{where}: last_verified must be YYYY-MM-DD')
        if p.get('confidence') not in CONFIDENCE:
            errs.append(f'{where}: confidence must be one of {sorted(CONFIDENCE)}')
        if not isinstance(p.get('open_questions'), list):
            errs.append(f'{where}: open_questions must be a list')
        sources = p.get('sources')
        if not isinstance(sources, list) or not sources:
            errs.append(f'{where}: sources must be a non-empty list')
            continue
        for s in sources:
            sid = s.get('id') if isinstance(s, dict) else None
            sw = f'{where} source {sid!r}'
            if not isinstance(sid, str) or not sid:
                errs.append(f'{where}: source missing id')
                continue
            if sid in seen_s:
                errs.append(f'{sw}: duplicate source id')
            seen_s.add(sid)
            url = s.get('url')
            if not isinstance(url, str) or not url.startswith('https://'):
                errs.append(f'{sw}: url must start with https://')
            fp = s.get('fingerprint')
            if fp is not None and not (isinstance(fp, str) and SHA_RE.match(fp)):
                errs.append(f'{sw}: fingerprint must be a 64-char lowercase hex SHA-256 or null')
            if fp is None and not s.get('fetch_status'):
                errs.append(f'{sw}: a null fingerprint needs a fetch_status explaining why')
            if parse_date(s.get('last_verified')) is None:
                errs.append(f'{sw}: last_verified must be YYYY-MM-DD')
    missing = REQUIRED_PLATFORMS - seen_p
    if missing:
        errs.append(f'missing platforms: {sorted(missing)}')
    for extra in ('README.md', 'COMPLIANCE_REPORT_TEMPLATE.md'):
        if not (root / PRECIS_DIR / extra).is_file():
            errs.append(f'missing {PRECIS_DIR}{extra}')
    return errs


def staleness(data, today: dt.date) -> list[dict]:
    limit = data.get('stale_after_days', 30)
    rows = []
    for p in data.get('platforms', []):
        lv = parse_date(p.get('last_verified'))
        age = (today - lv).days if lv else None
        rows.append({'platform': p.get('id'), 'last_verified': p.get('last_verified'),
                     'age_days': age, 'stale': age is None or age > limit})
    return rows


def fetch(url: str, timeout: int = 40) -> tuple[int, str]:
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'en-US,en;q=0.9'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.read().decode('utf-8', 'ignore')
    except urllib.error.HTTPError as exc:
        return exc.code, ''
    except Exception:
        return 0, ''


def refetch(data, platform: str | None, delay: float) -> list[dict]:
    results = []
    backoff_hosts: set[str] = set()
    for p in data.get('platforms', []):
        if platform and p.get('id') != platform:
            continue
        for s in p.get('sources', []):
            url = s['url']
            host = re.sub(r'^https://([^/]+).*$', r'\1', url)
            if host in backoff_hosts:
                results.append({'platform': p['id'], 'source': s['id'], 'result': 'skipped_after_block'})
                continue
            status, body = fetch(url)
            time.sleep(delay)
            row = {'platform': p['id'], 'source': s['id'], 'http_status': status}
            if status in (403, 429) or status == 0:
                # Back off: do not retry this host again in this run.
                backoff_hosts.add(host)
                row['result'] = 'unreachable'
            elif status != 200:
                row['result'] = 'unreachable'
            else:
                fp = fingerprint(body)
                row['observed_fingerprint'] = fp
                if s.get('fingerprint') is None:
                    row['result'] = 'new_fingerprint_available'
                elif fp == s['fingerprint']:
                    row['result'] = 'unchanged'
                else:
                    row['result'] = 'changed_reread_live_page'
            results.append(row)
    return results


def self_test() -> int:
    import copy
    import tempfile
    failures = []
    data = json.loads(INDEX.read_text(encoding='utf-8'))
    if validate_index(data):
        failures.append('baseline index should validate: ' + '; '.join(validate_index(data)))
    bad = copy.deepcopy(data)
    bad['platforms'][0]['precis'] = PRECIS_DIR + 'does-not-exist.md'
    if not any('missing' in e for e in validate_index(bad)):
        failures.append('missing precis file not detected')
    bad = copy.deepcopy(data)
    bad['platforms'][1]['sources'][0]['fingerprint'] = 'xyz'
    if not any('fingerprint' in e for e in validate_index(bad)):
        failures.append('bad fingerprint not detected')
    bad = copy.deepcopy(data)
    bad['platforms'][0]['last_verified'] = '30 Dec 2026'
    if not any('last_verified' in e for e in validate_index(bad)):
        failures.append('bad date not detected')
    bad = copy.deepcopy(data)
    bad['platforms'] = [p for p in bad['platforms'] if p['id'] != 'roblox']
    if not any('missing platforms' in e for e in validate_index(bad)):
        failures.append('missing platform not detected')
    rows = staleness(data, dt.date(2026, 12, 30))
    if any(r['stale'] for r in rows):
        failures.append('precis unexpectedly stale on 2026-12-30')
    rows = staleness(data, dt.date(2027, 1, 29))
    if any(r['stale'] for r in rows):
        failures.append('30 days after last_verified should not be stale')
    rows = staleness(data, dt.date(2027, 1, 30))
    if not all(r['stale'] for r in rows):
        failures.append('31 days after last_verified should be stale')
    a = fingerprint('<html><body><nav>menu</nav><main><p>Rule  A</p><script>x=1</script></main></body></html>')
    b = fingerprint('<html><body><nav>other menu</nav><main><p>Rule A</p></main></body></html>')
    c = fingerprint('<html><body><main><p>Rule B</p></main></body></html>')
    if a != b or a == c:
        failures.append('fingerprint normalization failed')
    for f in failures:
        print('SELF-TEST FAIL:', f)
    print('platform_rules_check self-test:', 'PASS' if not failures else 'FAIL')
    return 1 if failures else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--today', help='override today (YYYY-MM-DD) for staleness')
    ap.add_argument('--fail-on-stale', action='store_true')
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--fetch', action='store_true', help='optional network re-hash; never used by CI')
    ap.add_argument('--platform')
    ap.add_argument('--delay', type=float, default=4.0)
    ap.add_argument('--write-observed', help='write fetch observations to this file (not the index)')
    ap.add_argument('--self-test', action='store_true')
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    try:
        data = json.loads(INDEX.read_text(encoding='utf-8'))
    except Exception as exc:
        print(f'Platform rules index unreadable: {exc}')
        return 1
    errs = validate_index(data)
    today = parse_date(args.today) if args.today else dt.date.today()
    if today is None:
        print('--today must be YYYY-MM-DD')
        return 1
    rows = staleness(data, today) if not errs else []
    stale = [r for r in rows if r['stale']]
    fetched = refetch(data, args.platform, args.delay) if args.fetch and not errs else []
    if args.write_observed and fetched:
        Path(args.write_observed).write_text(json.dumps(fetched, indent=2), encoding='utf-8')
    if args.json:
        print(json.dumps({'errors': errs, 'staleness': rows, 'fetch': fetched}, indent=2))
    else:
        print(f'Platform rules index format: {"PASS" if not errs else "FAIL"}')
        for e in errs:
            print('  -', e)
        for r in rows:
            print(f"  {r['platform']}: last_verified {r['last_verified']} ({r['age_days']} days) {'STALE' if r['stale'] else 'fresh'}")
        if stale:
            print(f'Stale precis: {len(stale)} (refresh from the live rules; live rules win)')
        for r in fetched:
            print('  fetch', r)
    if errs:
        return 1
    if stale and args.fail_on_stale:
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
