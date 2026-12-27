#!/usr/bin/env python3
"""Automated release-gate verification for grok-bot-gamer (v2.0: Phase 1 Roblox + Phase 2 General Gaming).

Checks:
  1. Privacy & local-path scan (0 hits across all public repo files)
  2. ontology.json schema, counts, chapter paths, and edge referential integrity
  3. 100% of internal relative Markdown links resolve to existing files
  4. Required files & templates exist, JSON/YAML/Python/Bash/Luau syntax checks pass
"""

from __future__ import annotations
import json
import py_compile
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    'README.md',
    'GAMING_BOT_OPERATING_MANUAL.md',
    'UPGRADE_PATCH_DROP_IN.md',
    'LIVE_UPSTREAM_SYNC.md',
    'X_ARTICLE.md',
    'LICENSE',
    '.gitignore',
    'ontology.json',
    'skills/gamer-getting-started/SKILL.md',
    'lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md',
    'lifecycle/GENERAL_GAMING_LIFECYCLE.md',
    'engines/ENGINE_ARBITRATION_PANEL.md',
    'engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md',
    'engines/X_COMMUNITY_INDEX_PHASE2.md',
    'engines/general-gaming-roadmap.md',
    'engines/roblox/TOOLCHAIN_AND_MCP.md',
    'engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md',
    'engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md',
    'engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md',
    'engines/roblox/GENRE_KITS_AND_CHARACTERS.md',
    'engines/roblox/GENRE_UX_CONVENTIONS.md',
    'engines/roblox/X_COMMUNITY_INDEX.md',
    'engines/roblox/templates/rokit.toml',
    'engines/roblox/templates/default.project.json',
    'engines/roblox/templates/selene.toml',
    'engines/roblox/templates/stylua.toml',
    'engines/roblox/templates/scripts/build.sh',
    'engines/roblox/templates/tests/economy_sim.luau',
    'engines/roblox/templates/tests/test_boot_integrity.luau',
    'engines/roblox/templates/tests/run.luau',
    'engines/godot/PLAYBOOK.md',
    'engines/godot/templates/project.godot',
    'engines/godot/templates/export_itch.yml',
    'engines/webgl/PLAYBOOK.md',
    'engines/webgl/templates/playwright_canvas_smoke.spec.ts',
    'engines/unity/PLAYBOOK.md',
    'engines/unreal/PLAYBOOK.md',
    'engines/pygame/PLAYBOOK.md',
    'engines/pygame/templates/main_pygbag.py',
    'engines/pygame/templates/test_headless_smoke.py',
    'scripts/sync_upstream.sh',
    'scripts/verify_repo.py',
]

# Constructed via concatenation so this script never triggers its own scan
FORBIDDEN_PATTERNS = [
    re.compile('/work' + 'space/', re.I),
    re.compile('/home/' + 'box/', re.I),
    re.compile('/cur' + 'sor/', re.I),
    re.compile('airp' + 'ort[- ]rush', re.I),
    re.compile('nehe' + 'miah', re.I),
    re.compile('mich' + 'ele', re.I),
    re.compile('kids' + 'eye(?:dr|rx)', re.I),
    re.compile('opti' + 'vate', re.I),
    re.compile('rete' + 'val', re.I),
    re.compile('triz' + 'etto', re.I),
    re.compile('syno' + 'logy', re.I),
    re.compile('mymerry' + 'doll', re.I),
    re.compile('onward' + ' and upward', re.I),
    re.compile(r'(?:ghp_|sk-|xox[baprs]-|AKIA)[A-Za-z0-9_\-]{10,}'),
]

LINK_RE = re.compile(r'\[[^\]]+\]\(([^)]+)\)')


def check_required_files() -> list[str]:
    errors = []
    for rel in REQUIRED_FILES:
        if not (REPO_ROOT / rel).is_file():
            errors.append(f'Missing required file: {rel}')
    return errors


def check_privacy() -> tuple[int, list[str]]:
    hits = 0
    errors = []
    for path in sorted(REPO_ROOT.rglob('*')):
        if not path.is_file():
            continue
        if '.git' in path.parts or '__pycache__' in path.parts:
            continue
        rel = path.relative_to(REPO_ROOT).as_posix()
        if rel == 'scripts/verify_repo.py':
            continue
        try:
            text = path.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            for pat in FORBIDDEN_PATTERNS:
                m = pat.search(line)
                if m:
                    hits += 1
                    errors.append(f'Privacy/local-path hit in {rel}:{lineno}: matched {m.group(0)!r}')
    return hits, errors


def check_ontology() -> tuple[int, int, list[str]]:
    errors = []
    onto_path = REPO_ROOT / 'ontology.json'
    data = json.loads(onto_path.read_text(encoding='utf-8'))
    for key in ('schema_version', 'title', 'updated', 'relation_types', 'stages', 'counts', 'nodes', 'edges'):
        if key not in data:
            errors.append(f'ontology.json missing top-level key: {key}')
    stage_ids = {s['id'] for s in data.get('stages', [])}
    valid_rels = set(data.get('relation_types', {}).keys())
    node_ids = set()
    for node in data.get('nodes', []):
        nid = node.get('id')
        if not nid:
            errors.append('ontology.json node missing id')
            continue
        if nid in node_ids:
            errors.append(f'ontology.json duplicate node id: {nid}')
        node_ids.add(nid)
        if node.get('stage') not in stage_ids:
            errors.append(f'ontology.json node {nid} has invalid stage: {node.get("stage")}')
        for ch in node.get('chapters', []):
            if not (REPO_ROOT / ch).is_file():
                errors.append(f'ontology.json node {nid} references missing chapter: {ch}')
    for idx, edge in enumerate(data.get('edges', [])):
        if edge.get('from') not in node_ids:
            errors.append(f'ontology.json edge[{idx}] unknown from: {edge.get("from")}')
        if edge.get('to') not in node_ids:
            errors.append(f'ontology.json edge[{idx}] unknown to: {edge.get("to")}')
        if edge.get('rel') not in valid_rels:
            errors.append(f'ontology.json edge[{idx}] invalid rel: {edge.get("rel")}')
    counts = data.get('counts', {})
    if counts.get('nodes') != len(data.get('nodes', [])):
        errors.append('ontology.json counts.nodes mismatch')
    if counts.get('edges') != len(data.get('edges', [])):
        errors.append('ontology.json counts.edges mismatch')
    return len(data.get('nodes', [])), len(data.get('edges', [])), errors


def check_internal_links() -> tuple[int, list[str]]:
    checked = 0
    errors = []
    for md in sorted(REPO_ROOT.rglob('*.md')):
        if '.git' in md.parts:
            continue
        text = md.read_text(encoding='utf-8')
        for m in LINK_RE.finditer(text):
            target = m.group(1).strip()
            if not target or target.startswith(('http://', 'https://', 'mailto:', '#')):
                continue
            clean = target.split('#', 1)[0].split('?', 1)[0]
            if not clean:
                continue
            checked += 1
            resolved = (md.parent / clean).resolve()
            if not resolved.exists():
                rel_md = md.relative_to(REPO_ROOT).as_posix()
                errors.append(f'Broken internal link in {rel_md}: {target}')
    return checked, errors


def check_templates() -> list[str]:
    errors = []
    proj = REPO_ROOT / 'engines/roblox/templates/default.project.json'
    try:
        parsed = json.loads(proj.read_text(encoding='utf-8'))
        if 'tree' not in parsed:
            errors.append('default.project.json missing tree key')
    except Exception as exc:
        errors.append(f'default.project.json invalid JSON: {exc}')

    for rel_sh in ('engines/roblox/templates/scripts/build.sh', 'scripts/sync_upstream.sh'):
        sh_path = REPO_ROOT / rel_sh
        proc = subprocess.run(['bash', '-n', str(sh_path)], capture_output=True, text=True)
        if proc.returncode != 0:
            errors.append(f'{rel_sh} failed bash -n: {proc.stderr.strip()}')

    eco_sim = REPO_ROOT / 'engines/roblox/templates/tests/economy_sim.luau'
    eco_text = eco_sim.read_text(encoding='utf-8')
    if not eco_text.startswith('--!strict'):
        errors.append('economy_sim.luau must start with --!strict')

    # Every Luau template must be --!strict
    luau_dir = REPO_ROOT / 'engines/roblox/templates/tests'
    for luau_path in sorted(luau_dir.glob('*.luau')):
        if not luau_path.read_text(encoding='utf-8').startswith('--!strict'):
            errors.append(f'{luau_path.name} must start with --!strict')

    # Run the Lune Tier 0 gates when a lune binary is available (PATH or local tools dir)
    import shutil, os
    lune_bin = shutil.which('lune')
    if not lune_bin:
        candidate = REPO_ROOT.parent / 'tools' / 'roblox' / 'lune'
        if candidate.is_file() and os.access(candidate, os.X_OK):
            lune_bin = str(candidate)
    if lune_bin:
        for rel in ('engines/roblox/templates/tests/test_boot_integrity.luau', 'engines/roblox/templates/tests/economy_sim.luau'):
            proc = subprocess.run([lune_bin, 'run', rel], cwd=REPO_ROOT, capture_output=True, text=True)
            if proc.returncode != 0:
                errors.append(f'{rel} failed under lune: {(proc.stdout + proc.stderr).strip()[-600:]}')

    # Python template syntax check
    for py_path in sorted(REPO_ROOT.rglob('*.py')):
        if '.git' in py_path.parts or '__pycache__' in py_path.parts:
            continue
        try:
            py_compile.compile(str(py_path), doraise=True)
        except py_compile.PyCompileError as exc:
            rel_py = py_path.relative_to(REPO_ROOT).as_posix()
            errors.append(f'Python syntax error in {rel_py}: {exc}')

    # Godot project.godot & export_itch.yml sanity checks
    godot_proj = (REPO_ROOT / 'engines/godot/templates/project.godot').read_text(encoding='utf-8')
    if 'config_version=5' not in godot_proj or 'gl_compatibility' not in godot_proj:
        errors.append('engines/godot/templates/project.godot missing config_version=5 or gl_compatibility')

    yml_path = REPO_ROOT / 'engines/godot/templates/export_itch.yml'
    try:
        import yaml
        parsed_yml = yaml.safe_load(yml_path.read_text(encoding='utf-8'))
        if not isinstance(parsed_yml, dict) or 'jobs' not in parsed_yml:
            errors.append('export_itch.yml invalid YAML structure (missing jobs)')
    except ImportError:
        yml_text = yml_path.read_text(encoding='utf-8')
        if 'jobs:' not in yml_text or 'butler push' not in yml_text:
            errors.append('export_itch.yml missing jobs or butler push')
    except Exception as exc:
        errors.append(f'export_itch.yml YAML parse error: {exc}')

    return errors


def main() -> int:
    all_errors: list[str] = []
    all_errors.extend(check_required_files())
    priv_hits, priv_errs = check_privacy()
    all_errors.extend(priv_errs)
    n_nodes, n_edges, onto_errs = check_ontology()
    all_errors.extend(onto_errs)
    n_links, link_errs = check_internal_links()
    all_errors.extend(link_errs)
    tmpl_errs = check_templates()
    all_errors.extend(tmpl_errs)

    print(f'Required files checked: {len(REQUIRED_FILES)}')
    print(f'Privacy/local-path hits: {priv_hits}')
    print(f'Ontology: {n_nodes} nodes, {n_edges} edges')
    print(f'Internal relative Markdown links verified: {n_links}')
    print(f'Template JSON + YAML + Python + bash -n + Luau checks: {"PASS" if not tmpl_errs else "FAIL"}')

    if all_errors:
        print('\nFAILURES:')
        for e in all_errors:
            print(f'  - {e}')
        return 1
    print('\nALL CHECKS PASSED (100% GREEN)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
