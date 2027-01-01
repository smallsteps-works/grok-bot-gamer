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
    'playbooks/informed-license-choice.md',
    'scripts/license_release_check.py',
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
    'engines/pc/PLAYBOOK.md',
    'engines/mobile/PLAYBOOK.md',
    'engines/pygame/templates/main_pygbag.py',
    'engines/pygame/templates/test_headless_smoke.py',
    'scripts/sync_upstream.sh',
    'engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md',
    'textbook/README.md',
    'textbook/GRAPH.md',
    'textbook/DOMAIN_MAP.md',
    'textbook/QUICK_REFERENCE.md',
    'textbook/PRN_REVIEW_ROUTING.md',
    'textbook/CREATOR_FACILITATION_FRAMEWORK.md',
    'textbook/domains/D01-creator-intent-and-onboarding.md',
    'textbook/domains/D02-game-design-and-player-experience.md',
    'textbook/domains/D03-genre-design-and-smart-defaults.md',
    'textbook/domains/D04-engine-selection-and-toolchains.md',
    'textbook/domains/D05-programming-architecture-and-scripting.md',
    'textbook/domains/D06-gameplay-systems-ai-and-physics.md',
    'textbook/domains/D07-levels-worlds-and-procedural-generation.md',
    'textbook/domains/D08-art-2d-3d-materials-and-lighting.md',
    'textbook/domains/D09-characters-rigging-and-animation.md',
    'textbook/domains/D10-vfx-audio-and-game-feel.md',
    'textbook/domains/D11-ui-ux-input-and-accessibility.md',
    'textbook/domains/D12-multiplayer-netcode-and-persistence.md',
    'textbook/domains/D13-performance-and-platform-optimization.md',
    'textbook/domains/D14-qa-playtesting-and-verification.md',
    'textbook/domains/D15-safety-compliance-licensing-and-privacy.md',
    'textbook/domains/D16-publishing-marketing-monetization-and-liveops.md',
    'textbook/domains/D17-ai-agents-and-production-workflow.md',
    'engines/vr/PLAYBOOK.md',
    'engines/vr/X_COMMUNITY_INDEX_PHASE3.md',
    'textbook/domains/D18-vr-xr-and-active-play.md',
    'scripts/qr.py',
    'scripts/verify_repo.py',
    'textbook/RESOURCE_BENCHMARKS.md',
    '.github/ISSUE_TEMPLATE/resource-field-report.yml',
    'scripts/field_report.py',
    'scripts/aggregate_field_reports.py',
    'textbook/APPROACH_COMPARISON.md',
    'scripts/approach_comparison_schema.json',
    'scripts/approach_compare.py',
    'textbook/GAME_ETHOS.md',
    'textbook/OUTCOME_FEEDBACK.md',
    'scripts/genre_mood_priors.json',
    'scripts/genre_mood_priors.py',
    'textbook/DISCOVERY_SEARCH_STRATEGY.md',
    'scripts/search_strategy.json',
    'scripts/intent_taxonomy.json',
    'textbook/OPEN_SOURCE_PRODUCER_RADAR.md',
    'scripts/producer_radar.json',
    'scripts/shard_store.py',
    'scripts/insight_trace.py',
    'scripts/insight_feedback.py',
    'playbooks/nearby-solution-reasoning.md',
    'playbooks/blind-independent-verification.md',
    'playbooks/nearby-solution-examples.json',
    'scripts/failure_index.py',  # [failure-harvest]
    'scripts/shard_benchmark.py',
    'scripts/synapse_scoring_config.json',
] + [f'ontology/shards/D{i:02d}.jsonl' for i in range(1, 19)]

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

# Narrow allowlist: the public Roblox creator-docs "Workspace" section lives at
# https://create.roblox.com/docs/workspace/... which contains the local-path token the
# privacy scan looks for. Only that exact public https URL prefix is exempted; every
# other occurrence of the token (real local paths, other hosts, other schemes) is
# still flagged.
ROBLOX_DOCS_WORKSPACE_URL = re.compile(r'https://create\.roblox\.com/docs/work' + 'space/', re.I)
LOCAL_WORKSPACE_TOKEN = '/' + 'work' + 'space/'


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
        if '.git' in path.parts or '__pycache__' in path.parts or '.cache' in path.parts:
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
                scan_line = line
                if pat.pattern.lower() == LOCAL_WORKSPACE_TOKEN:
                    scan_line = ROBLOX_DOCS_WORKSPACE_URL.sub('https://create.roblox.com/docs/roblox-docs-section/', line)
                m = pat.search(scan_line)
                if m:
                    hits += 1
                    errors.append(f'Privacy/local-path hit in {rel}:{lineno}: matched {m.group(0)!r}')
    return hits, errors


SHARD_STATS: dict = {}
SHARD_IDS: set = set()


def check_shards() -> list[str]:
    sys.path.insert(0, str(REPO_ROOT / 'scripts'))
    import shard_store
    try:
        cfg = shard_store.load_config(REPO_ROOT)
    except Exception as exc:
        return [f'scripts/synapse_scoring_config.json unreadable: {exc}']
    errs = shard_store.validate_config(cfg)
    if errs:
        return errs
    router = json.loads((REPO_ROOT / 'ontology.json').read_text(encoding='utf-8'))
    errs, stats = shard_store.validate_shards(router, cfg, REPO_ROOT)
    SHARD_STATS.update(stats)
    if not errs:
        SHARD_IDS.update(shard_store.shard_ids(REPO_ROOT))
        if stats.get('nodes', 0) < 30:
            errs.append('ontology/shards holds fewer than 30 micro-nodes')
    gi = (REPO_ROOT / '.gitignore').read_text(encoding='utf-8')
    if '.cache/' not in gi.splitlines():
        errs.append('.gitignore must ignore .cache/')
    for doc in ('GAMING_BOT_OPERATING_MANUAL.md', 'UPGRADE_PATCH_DROP_IN.md', 'README.md'):
        if 'qr.py --preflight' not in (REPO_ROOT / doc).read_text(encoding='utf-8'):
            errs.append(f'{doc} missing the qr.py --preflight rule')
    gate_docs = ['GAMING_BOT_OPERATING_MANUAL.md', 'UPGRADE_PATCH_DROP_IN.md', 'lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md',
                 'lifecycle/GENERAL_GAMING_LIFECYCLE.md', 'skills/gamer-getting-started/SKILL.md',
                 'engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md', 'engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md']
    gate_docs += [str(p.relative_to(REPO_ROOT)) for p in sorted((REPO_ROOT / 'engines').glob('*/PLAYBOOK.md'))]
    for doc in gate_docs:
        if 'stability-before-polish gate' not in (REPO_ROOT / doc).read_text(encoding='utf-8').lower():
            errs.append(f'{doc} missing the Stability-Before-Polish Gate')
    return errs


def check_classification() -> tuple[list[str], dict]:
    sys.path.insert(0, str(REPO_ROOT / 'scripts'))
    try:
        import check_classification as cc
        return cc.check()
    except Exception as exc:
        return [f'classification check failed to run: {exc}'], {}


def check_preflight() -> list[str]:
    errs: list[str] = []
    qr = str(REPO_ROOT / 'scripts/qr.py')
    sections = ('Top Failure Modes & Footguns to Avoid Before Writing Line 1', 'Proven Micro-Parameters & Feel Tweaks',
                'Best-Fit Vetted Kits & Trade-Offs', 'Relevant Textbook Chapter Pointers')
    for q, extra, want in (
        ('VR hand-tracking interaction', [], 'ch_motion_jitter_filter'),
        ('iOS mobile platformer', ['--platform', 'ios', '--genre', 'platformer'], 'ch_platformer_forgiveness'),
        ('Steam Deck PC RPG', ['--platform', 'steam_deck', '--genre', 'rpg'], 'ch_steam_deck_verification'),
    ):
        res = subprocess.run([sys.executable, qr, '--preflight', q, '--budget-tokens', '1200', *extra], capture_output=True, text=True)
        if res.returncode != 0:
            errs.append(f'qr.py --preflight {q!r} failed: {res.stderr.strip()[-300:]}')
            continue
        out = res.stdout
        for s in sections:
            if s not in out:
                errs.append(f'qr.py --preflight {q!r} missing section {s}')
        if 'GATE stability before polish' not in out:
            errs.append(f'qr.py --preflight {q!r} missing the stability-before-polish gate')
        if want not in out:
            errs.append(f'qr.py --preflight {q!r} missing expected node {want}')
        if len(out) > 1200 * 4:
            errs.append(f'qr.py --preflight {q!r} exceeds its token budget')
    res = subprocess.run([sys.executable, str(REPO_ROOT / 'scripts/shard_benchmark.py'), '--nodes', '2000'], capture_output=True, text=True)
    if res.returncode != 0:
        errs.append(f'shard_benchmark.py failed: {(res.stderr or res.stdout).strip()[-500:]}')
    return errs


def check_discovery_prior() -> list[str]:
    """Discovery-time prior (source validity + novelty) and its blend with empirical votes."""
    errs: list[str] = []
    sys.path.insert(0, str(REPO_ROOT / 'scripts'))
    import shard_store
    cfg = shard_store.load_config(REPO_ROOT)
    tiers = set(shard_store.SOURCE_TIERS)
    bands = shard_store.tier_bands(cfg)
    count = 0
    for node in shard_store.iter_shard_nodes(REPO_ROOT):
        syn = node.get('synapse') or {}
        count += 1
        if syn.get('source_tier') not in tiers:
            errs.append(f"{node['id']}: invalid or missing synapse.source_tier")
        for k in ('source_validity', 'novelty_score'):
            v = syn.get(k)
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not 0.0 <= v <= 1.0:
                errs.append(f"{node['id']}: synapse.{k} must be a number in [0.0, 1.0]")
        t, v = syn.get('source_tier'), syn.get('source_validity')
        if t in bands and isinstance(v, (int, float)) and not bands[t][0] - 1e-9 <= v <= bands[t][1] + 1e-9:
            errs.append(f"{node['id']}: source_validity {v} outside {t} band")
    if count < 30:
        errs.append('too few shard nodes checked for discovery priors')
    # Blend behaviour: n=0 -> prior; n=prior_strength -> 50/50; large n -> empirical.
    k = float(cfg['discovery_prior']['prior_strength'])
    base = {'source_validity': 0.95, 'novelty_score': 0.85, 'utility_weight': 1.0, 'helpful_count': 0, 'unhelpful_count': 0}
    prior = shard_store.discovery_prior(base, cfg)
    if abs(shard_store.blended_weight(base, cfg) - prior) > 1e-9:
        errs.append('blend at n=0 is not the discovery prior')
    half = dict(base, helpful_count=int(k)) if float(k).is_integer() else None
    if half and abs(shard_store.blended_weight(half, cfg) - (prior + 1.0) / 2) > 1e-9:
        errs.append('blend at n=prior_strength is not 50/50')
    many = dict(base, helpful_count=40, utility_weight=2.0)
    if abs(shard_store.blended_weight(many, cfg) - 2.0) > 0.1:
        errs.append('blend at large n does not approach the empirical utility weight')
    strong = shard_store.discovery_prior({'source_validity': 0.97, 'novelty_score': 0.86}, cfg)
    weak = shard_store.discovery_prior({'source_validity': 0.45, 'novelty_score': 0.30}, cfg)
    if not strong > 1.0 > weak:
        errs.append('discovery prior does not separate strong novel sources from weak generic ones')
    if shard_store.discovery_prior({'source_validity': 0.7, 'novelty_score': 0.9}, cfg, True) <= \
            shard_store.discovery_prior({'source_validity': 0.7, 'novelty_score': 0.9}, cfg):
        errs.append('prefer_novel does not raise the prior of a novel node')
    qr = str(REPO_ROOT / 'scripts/qr.py')
    q = 'game feel audio sfx variation stacking effects'
    runs = {}
    for label, extra in (('base', []), ('novel', ['--prefer-novel']), ('valid', ['--min-validity', '0.75'])):
        res = subprocess.run([sys.executable, qr, '--preflight', q, '--budget-tokens', '3000', *extra], capture_output=True, text=True)
        if res.returncode != 0:
            errs.append(f'qr.py --preflight {label} flags failed: {res.stderr.strip()[-300:]}')
        runs[label] = set(re.findall(r'\((ch_[a-z0-9_]+|fm_[a-z0-9_]+|mi_[a-z0-9_]+)\)', res.stdout))
    nodes = shard_store.load_shard_nodes(REPO_ROOT)
    low = {i for i in runs.get('valid', set()) if i in nodes and nodes[i]['synapse']['source_validity'] < 0.75}
    if low:
        errs.append(f'--min-validity 0.75 still returned low-validity nodes {sorted(low)}')
    if runs.get('base') and runs.get('base') == runs.get('valid') and any(
            nodes[i]['synapse']['source_validity'] < 0.75 for i in runs['base'] if i in nodes):
        errs.append('--min-validity did not change the result')
    bad = subprocess.run([sys.executable, qr, '--preflight', q, '--min-validity', '1.5'], capture_output=True, text=True)
    if bad.returncode == 0:
        errs.append('--min-validity 1.5 should be rejected')
    if runs.get('novel') == runs.get('base') and runs.get('base'):
        # ordering may change even when the set does not; compare ordered output instead
        a = subprocess.run([sys.executable, qr, '--preflight', q, '--budget-tokens', '3000'], capture_output=True, text=True).stdout
        b = subprocess.run([sys.executable, qr, '--preflight', q, '--budget-tokens', '3000', '--prefer-novel'], capture_output=True, text=True).stdout
        if a == b:
            errs.append('--prefer-novel did not change preflight output')
    return errs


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
    # Schema 2.1 checks: playbooks paths, quick_reference, resource, source_x, and domain chapter links
    edge_endpoints = set(SHARD_STATS.get('_endpoints', ()))
    for edge in data.get('edges', []):
        edge_endpoints.add(edge.get('from'))
        edge_endpoints.add(edge.get('to'))
    for node in data.get('nodes', []):
        nid = node.get('id', '?')
        kind = node.get('kind')
        for pb in node.get('playbooks', []):
            if not (REPO_ROOT / pb).is_file():
                errors.append(f'ontology.json node {nid} references missing playbook: {pb}')
        if kind == 'quick_reference':
            qr = node.get('qr') or {}
            q_chapters = qr.get('chapters') or node.get('chapters') or []
            if not q_chapters:
                errors.append(f'ontology.json QR node {nid} has no chapters')
            for ch in q_chapters:
                if not (REPO_ROOT / ch).is_file():
                    errors.append(f'ontology.json QR node {nid} missing chapter: {ch}')
            for rid in qr.get('resources', []):
                if rid not in node_ids:
                    errors.append(f'ontology.json QR node {nid} unknown resource: {rid}')
        elif kind == 'resource':
            if not node.get('license') or not node.get('status'):
                errors.append(f'ontology.json resource {nid} missing license or status')
            if node.get('status') == 'rejected' and 'REJECTED' not in node.get('name', '').upper():
                errors.append(f'ontology.json rejected resource {nid} should be clearly labeled')
            if 'rejected' in nid and node.get('status') == 'default':
                errors.append(f'ontology.json rejected resource {nid} cannot have status=default')
        elif kind == 'source_x':
            if nid not in edge_endpoints:
                errors.append(f'ontology.json source_x {nid} has zero edges')

    # Verify every domain chapter is linked from textbook/README.md and textbook/DOMAIN_MAP.md
    tb_readme = (REPO_ROOT / 'textbook/README.md').read_text(encoding='utf-8')
    tb_map = (REPO_ROOT / 'textbook/DOMAIN_MAP.md').read_text(encoding='utf-8')
    for dom_file in sorted((REPO_ROOT / 'textbook/domains').glob('D*.md')):
        rel_link = f'domains/{dom_file.name}'
        if rel_link not in tb_readme:
            errors.append(f'textbook/README.md missing link to {rel_link}')
        if rel_link not in tb_map:
            errors.append(f'textbook/DOMAIN_MAP.md missing link to {rel_link}')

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

    # Game-loop completeness gate: built-in good/bad example checks
    loop_check = REPO_ROOT / 'scripts/check_game_loop.py'
    if not loop_check.is_file():
        errors.append('Missing scripts/check_game_loop.py')
    else:
        proc = subprocess.run([sys.executable, str(loop_check), '--self-test'], capture_output=True, text=True)
        if proc.returncode != 0:
            errors.append(f'check_game_loop.py --self-test failed: {(proc.stdout + proc.stderr).strip()[-600:]}')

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



def check_search_strategy() -> list[str]:
    errors = []
    path = REPO_ROOT / 'scripts/search_strategy.json'
    if not path.is_file():
        return ['scripts/search_strategy.json missing']
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except Exception as exc:
        return [f'scripts/search_strategy.json does not parse as JSON: {exc}']
    if data.get('schema_version') != '1.0':
        errors.append('scripts/search_strategy.json schema_version must be "1.0"')
    clusters = data.get('clusters')
    if not isinstance(clusters, list) or not clusters:
        errors.append('scripts/search_strategy.json clusters must be a non-empty list')
        return errors
    required = ('id', 'name', 'domains', 'priority_weight', 'x_queries', 'web_queries', 'positive_signals', 'negative_filters', 'watch_items', 'yield_stats')
    stats = ('runs', 'candidates_reviewed', 'accepted_net_new', 'duplicates_or_hype', 'rejected_license_or_security', 'last_run')
    seen = set()
    for c in clusters:
        cid = c.get('id')
        if cid in seen:
            errors.append(f'scripts/search_strategy.json duplicate cluster id: {cid}')
        seen.add(cid)
        for key in required:
            if key not in c:
                errors.append(f'scripts/search_strategy.json cluster {cid} missing {key}')
        ys = c.get('yield_stats', {})
        for key in stats:
            if not isinstance(ys, dict) or key not in ys:
                errors.append(f'scripts/search_strategy.json cluster {cid} yield_stats missing {key}')
    for key in ('updated_at', 'corpus_baseline', 'global_negative_filters', 'optimization_rules'):
        if key not in data:
            errors.append(f'scripts/search_strategy.json missing {key}')
    return errors


def check_intent_taxonomy() -> list[str]:
    errors = []
    path = REPO_ROOT / 'scripts/intent_taxonomy.json'
    if not path.is_file():
        return ['scripts/intent_taxonomy.json missing']
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except Exception as exc:
        return [f'scripts/intent_taxonomy.json does not parse as JSON: {exc}']
    if data.get('schema_version') != '1.0':
        errors.append('scripts/intent_taxonomy.json schema_version must be "1.0"')
    intents = data.get('intents')
    if not isinstance(intents, list) or not intents:
        errors.append('scripts/intent_taxonomy.json intents must be a non-empty list')
        return errors
    onto = json.loads((REPO_ROOT / 'ontology.json').read_text(encoding='utf-8'))
    nodes_by_id = {n['id']: n for n in onto.get('nodes', []) if n.get('id')}
    valid_domains = {f'D{i:02d}' for i in range(1, 19)}
    required = ('intent_id', 'label', 'summary', 'primary_domain', 'target_chapter', 'competing_resources', 'aliases', 'keywords')
    seen = set()
    for item in intents:
        iid = item.get('intent_id')
        if not iid or iid in seen:
            errors.append(f'scripts/intent_taxonomy.json missing or duplicate intent_id: {iid}')
        seen.add(iid)
        for key in required:
            if key not in item:
                errors.append(f'scripts/intent_taxonomy.json intent {iid} missing {key}')
        pdom = item.get('primary_domain')
        if pdom not in valid_domains:
            errors.append(f'scripts/intent_taxonomy.json intent {iid} invalid primary_domain: {pdom}')
        for sdom in item.get('secondary_domains') or []:
            if sdom not in valid_domains:
                errors.append(f'scripts/intent_taxonomy.json intent {iid} invalid secondary_domain: {sdom}')
        ch = item.get('target_chapter') or ''
        if not (REPO_ROOT / ch).is_file():
            errors.append(f'scripts/intent_taxonomy.json intent {iid} target_chapter does not exist: {ch}')
        for cid in item.get('challenges') or []:
            if cid not in nodes_by_id and cid not in SHARD_IDS:
                errors.append(f'scripts/intent_taxonomy.json intent {iid} unknown challenge: {cid}')
        for rid in item.get('competing_resources') or []:
            node = nodes_by_id.get(rid)
            if node is None and rid in SHARD_IDS:
                continue
            if node is None:
                errors.append(f'scripts/intent_taxonomy.json intent {iid} competing_resource not in ontology.json: {rid}')
            elif node.get('status') == 'rejected':
                errors.append(f'scripts/intent_taxonomy.json intent {iid} competing_resource is rejected: {rid}')
    dom_ch = data.get('domain_chapters') or {}
    for d in sorted(valid_domains):
        ch = dom_ch.get(d)
        if not ch or not (REPO_ROOT / ch).is_file():
            errors.append(f'scripts/intent_taxonomy.json domain_chapters missing or invalid chapter for {d}: {ch}')
    return errors


def check_producer_radar() -> list[str]:
    errors = []
    path = REPO_ROOT / 'scripts/producer_radar.json'
    if not path.is_file():
        return ['scripts/producer_radar.json missing']
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except Exception as exc:
        return [f'scripts/producer_radar.json does not parse as JSON: {exc}']
    if data.get('schema_version') != '1.0':
        errors.append('scripts/producer_radar.json schema_version must be "1.0"')
    for key in ('updated_at', 'producers', 'in_development_watch_queue', 'radar_rules'):
        if key not in data:
            errors.append(f'scripts/producer_radar.json missing {key}')
    onto = json.loads((REPO_ROOT / 'ontology.json').read_text(encoding='utf-8'))
    node_ids = {n['id'] for n in onto.get('nodes', []) if n.get('id')} | SHARD_IDS
    valid_domains = {f'D{i:02d}' for i in range(1, 19)}
    valid_phases = {'phase_1_roblox', 'phase_2_general', 'phase_3_vr_xr'}
    valid_tiers = {'established_org', 'verified_indie_builder', 'emerging_watch'}
    producers = data.get('producers')
    if not isinstance(producers, list) or not producers:
        errors.append('scripts/producer_radar.json producers must be a non-empty list')
        producers = []
    required = ('id', 'name', 'github_org_or_user', 'github_url', 'phases', 'domains', 'typical_licenses', 'provenance_tier', 'cadence_notes', 'notable_vetted_nodes', 'watch_for', 'yield_stats')
    stats = ('checks', 'new_releases_spotted', 'accepted_net_new', 'rejected_or_cautioned', 'last_checked')
    seen = set()
    for pr in producers:
        pid = pr.get('id')
        if not pid or pid in seen:
            errors.append(f'scripts/producer_radar.json missing or duplicate producer id: {pid}')
        seen.add(pid)
        for key in required:
            if key not in pr:
                errors.append(f'scripts/producer_radar.json producer {pid} missing {key}')
        repos = pr.get('tracked_repos') or []
        if not pr.get('github_url') and not pr.get('source_url') and not repos:
            errors.append(f'scripts/producer_radar.json producer {pid} has no github_url, source_url, or tracked_repos')
        for rp in repos:
            if not isinstance(rp, str) or '/' not in rp or rp.startswith('http'):
                errors.append(f'scripts/producer_radar.json producer {pid} tracked_repos entry must be owner/repo: {rp}')
        owner, url = pr.get('github_org_or_user'), pr.get('github_url')
        if url and owner and url.rstrip('/').lower() != f'https://github.com/{owner}'.lower():
            errors.append(f'scripts/producer_radar.json producer {pid} github_url does not match github_org_or_user')
        phases = pr.get('phases') or []
        if not phases:
            errors.append(f'scripts/producer_radar.json producer {pid} has no phases')
        for ph in phases:
            if ph not in valid_phases:
                errors.append(f'scripts/producer_radar.json producer {pid} invalid phase: {ph}')
        doms = pr.get('domains') or []
        if not doms:
            errors.append(f'scripts/producer_radar.json producer {pid} has no domains')
        for dm in doms:
            if dm not in valid_domains:
                errors.append(f'scripts/producer_radar.json producer {pid} invalid domain: {dm}')
        if pr.get('provenance_tier') not in valid_tiers:
            errors.append(f'scripts/producer_radar.json producer {pid} invalid provenance_tier: {pr.get("provenance_tier")}')
        for nid in pr.get('notable_vetted_nodes') or []:
            if nid not in node_ids:
                errors.append(f'scripts/producer_radar.json producer {pid} unknown ontology node: {nid}')
        ys = pr.get('yield_stats')
        for key in stats:
            if not isinstance(ys, dict) or key not in ys:
                errors.append(f'scripts/producer_radar.json producer {pid} yield_stats missing {key}')
    watch = data.get('in_development_watch_queue')
    if not isinstance(watch, list):
        errors.append('scripts/producer_radar.json in_development_watch_queue must be a list')
        watch = []
    wseen = set()
    for w in watch:
        wid = w.get('id')
        if not wid or wid in wseen:
            errors.append(f'scripts/producer_radar.json missing or duplicate watch id: {wid}')
        wseen.add(wid)
        for key in ('id', 'name', 'domains', 'status', 'trigger_condition', 'security_preconditions'):
            if key not in w:
                errors.append(f'scripts/producer_radar.json watch item {wid} missing {key}')
        for dm in w.get('domains') or []:
            if dm not in valid_domains:
                errors.append(f'scripts/producer_radar.json watch item {wid} invalid domain: {dm}')
        node = w.get('ontology_node')
        if node and node not in node_ids:
            errors.append(f'scripts/producer_radar.json watch item {wid} unknown ontology node: {node}')
    rules = data.get('radar_rules') or {}
    for key in ('protocol_20_hard_rule', 'unknown_contributor_principle', 'promotion', 'demotion', 'retirement'):
        if not isinstance(rules, dict) or key not in rules:
            errors.append(f'scripts/producer_radar.json radar_rules missing {key}')
    if 'ref_open_source_producer_radar' not in node_ids:
        errors.append('ontology.json missing ref_open_source_producer_radar node')
    return errors



def check_game_ethos() -> list[str]:
    """Protocol 24: genre-mood ethos priors, hard gate, and chapter cross-references."""
    sys.path.insert(0, str(REPO_ROOT / 'scripts'))
    try:
        import genre_mood_priors as gmp
        errs = list(gmp.check())
    except Exception as exc:
        return [f'genre-mood priors check failed to run: {exc}']
    res = subprocess.run([sys.executable, str(REPO_ROOT / 'scripts/genre_mood_priors.py'), 'self-test'], capture_output=True, text=True)
    if res.returncode != 0:
        errs.append(f'genre_mood_priors.py self-test failed: {(res.stdout or res.stderr).strip()[-300:]}')
    manual = (REPO_ROOT / 'GAMING_BOT_OPERATING_MANUAL.md').read_text(encoding='utf-8')
    for ref in ('textbook/GAME_ETHOS.md', 'textbook/OUTCOME_FEEDBACK.md'):
        if ref not in manual:
            errs.append(f'GAMING_BOT_OPERATING_MANUAL.md missing link to {ref}')
    return errs


def check_nearby_reasoning() -> list[str]:
    """Protocol 25: traces are validated with shards; also check examples, tooling and bot guidance."""
    errs: list[str] = []
    res = subprocess.run([sys.executable, str(REPO_ROOT / 'scripts/insight_trace.py'), 'self-test'],
                         capture_output=True, text=True)
    if res.returncode != 0:
        errs.append(f'insight_trace.py self-test failed: {(res.stdout + res.stderr).strip()[-1200:]}')
    docs = ['GAMING_BOT_OPERATING_MANUAL.md', 'skills/gamer-getting-started/SKILL.md',
            'engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md']
    docs += [str(p.relative_to(REPO_ROOT)) for p in sorted((REPO_ROOT / 'engines').glob('*/PLAYBOOK.md'))]
    for doc in docs:
        text = (REPO_ROOT / doc).read_text(encoding='utf-8')
        if 'nearby-solution-reasoning.md' not in text:
            errs.append(f'{doc} missing the Protocol 25 nearby-solution reasoning link')
    return errs



def check_platform_rules() -> list[str]:
    """Protocol 26: precis index format and precis-file presence (offline only; staleness is informational)."""
    errs: list[str] = []
    res = subprocess.run([sys.executable, str(REPO_ROOT / 'scripts/platform_rules_check.py'), '--self-test'],
                         capture_output=True, text=True)
    if res.returncode != 0:
        errs.append(f'platform_rules_check.py self-test failed: {(res.stdout + res.stderr).strip()[-1200:]}')
    res = subprocess.run([sys.executable, str(REPO_ROOT / 'scripts/platform_rules_check.py')],
                         capture_output=True, text=True)
    if res.returncode != 0:
        errs.append(f'platform_rules_check.py failed: {(res.stdout + res.stderr).strip()[-1200:]}')
    docs = ['GAMING_BOT_OPERATING_MANUAL.md', 'skills/gamer-getting-started/SKILL.md', 'playbooks/game-loop-design.md']
    docs += [str(p.relative_to(REPO_ROOT)) for p in sorted((REPO_ROOT / 'engines').glob('*/PLAYBOOK.md'))]
    for doc in docs:
        if 'platform-rules/README.md' not in (REPO_ROOT / doc).read_text(encoding='utf-8'):
            errs.append(f'{doc} missing the Protocol 26 platform rules precis link')
    manual = (REPO_ROOT / 'GAMING_BOT_OPERATING_MANUAL.md').read_text(encoding='utf-8')
    if '### Protocol 26 ' not in manual:
        errs.append('GAMING_BOT_OPERATING_MANUAL.md missing Protocol 26')
    return errs


def check_blind_verification() -> list[str]:
    """Protocol 27: the blinded verification playbook is linked from every verification point."""
    errs: list[str] = []
    target = (REPO_ROOT / 'playbooks/blind-independent-verification.md').resolve()
    if not target.is_file():
        return ['Missing playbooks/blind-independent-verification.md']

    def linked(doc: str, text: str) -> bool:
        for m in LINK_RE.finditer(text):
            href = m.group(1).strip().split('#', 1)[0]
            if href and '://' not in href and ((REPO_ROOT / doc).parent / href).resolve() == target:
                return True
        return False

    docs = [
        "CONTRIBUTING.md",
        "engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md",
        "engines/godot/PLAYBOOK.md",
        "engines/mobile/PLAYBOOK.md",
        "engines/pc/PLAYBOOK.md",
        "engines/pygame/PLAYBOOK.md",
        "engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md",
        "engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md",
        "engines/unity/PLAYBOOK.md",
        "engines/unreal/PLAYBOOK.md",
        "engines/vr/PLAYBOOK.md",
        "engines/webgl/PLAYBOOK.md",
        "lifecycle/GENERAL_GAMING_LIFECYCLE.md",
        "lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md",
        "playbooks/game-loop-design.md",
        "playbooks/nearby-solution-reasoning.md",
        "skills/gamer-getting-started/SKILL.md",
        "textbook/APPROACH_COMPARISON.md",
        "textbook/PRN_REVIEW_ROUTING.md",
        "textbook/RESOURCE_BENCHMARKS.md",
        "textbook/domains/D14-qa-playtesting-and-verification.md",
        "textbook/platform-rules/COMPLIANCE_REPORT_TEMPLATE.md",
        "textbook/platform-rules/README.md"
]
    docs += [p.relative_to(REPO_ROOT).as_posix() for p in sorted((REPO_ROOT / 'engines').glob('*/PLAYBOOK.md'))]
    for doc in dict.fromkeys(docs):
        path = REPO_ROOT / doc
        if not path.is_file() or not linked(doc, path.read_text(encoding='utf-8')):
            errs.append(f'{doc} missing the Protocol 27 blinded independent verification link')

    manual_name = 'GAMING_BOT_OPERATING_MANUAL.md'
    manual = (REPO_ROOT / manual_name).read_text(encoding='utf-8')
    for number in (5, 7, 21, 22, 25, 26, 27):
        pattern = rf'^### Protocol {number} [—-].*?(?=^### Protocol \d+ |^## |\Z)'
        m = re.search(pattern, manual, re.M | re.S)
        if not m or not linked(manual_name, m.group(0)):
            errs.append(f'{manual_name} Protocol {number} missing the Protocol 27 blinded independent verification link')
    return errs


def check_node_currency() -> list[str]:
    """Protocol 28: outdated-node marks and failed-attempt notes are valid; playbook linked."""
    errs: list[str] = []
    for args in (['--self-test'], ['check'], ['migrate']):
        res = subprocess.run([sys.executable, str(REPO_ROOT / 'scripts/node_currency.py'), *args],
                             capture_output=True, text=True)
        if res.returncode != 0:
            errs.append(f"node_currency.py {' '.join(args)} failed: {(res.stdout + res.stderr).strip()[-1200:]}")
    pb = REPO_ROOT / 'playbooks/outdated-node-sweep.md'
    if not pb.is_file():
        errs.append('Missing playbooks/outdated-node-sweep.md')
    manual = (REPO_ROOT / 'GAMING_BOT_OPERATING_MANUAL.md').read_text(encoding='utf-8')
    if '### Protocol 28 ' not in manual or 'playbooks/outdated-node-sweep.md' not in manual:
        errs.append('GAMING_BOT_OPERATING_MANUAL.md missing Protocol 28 or its playbook link')
    try:
        sys.path.insert(0, str(REPO_ROOT / 'scripts'))
        import node_currency
        import shard_store
        nodes = shard_store.load_shard_nodes(REPO_ROOT)
        for nid, n in nodes.items():
            cur = n.get('currency')
            if isinstance(cur, dict) and cur.get('status') == 'outdated':
                if node_currency.rank_factor(n) >= 1.0:
                    errs.append(f'{nid}: outdated node is not ranked lower')
                if (n.get('synapse') or {}).get('status') == 'archived' and not n.get('superseded_by'):
                    errs.append(f'{nid}: outdated node was archived; outdated nodes stay available for legacy projects')
    except Exception as exc:  # pragma: no cover
        errs.append(f'node currency ranking check failed: {exc}')
    return errs


def check_informed_license_choice() -> list[str]:
    """Protocol 29: creators get an informed choice for resources with license conditions."""
    errs: list[str] = []
    script = REPO_ROOT / 'scripts/license_release_check.py'
    if not script.is_file():
        return ['Missing scripts/license_release_check.py']
    res = subprocess.run([sys.executable, str(script), '--self-test'], capture_output=True, text=True)
    if res.returncode != 0:
        errs.append(f'license_release_check.py --self-test failed: {(res.stdout + res.stderr).strip()[-1200:]}')
    docs = ['GAMING_BOT_OPERATING_MANUAL.md', 'README.md', 'UPGRADE_PATCH_DROP_IN.md',
            'skills/gamer-getting-started/SKILL.md', 'engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md',
            'engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md', '.github/pull_request_template.md']
    for doc in docs:
        if 'playbooks/informed-license-choice.md' not in (REPO_ROOT / doc).read_text(encoding='utf-8'):
            errs.append(f'{doc} missing the Informed license choice link')
    manual = (REPO_ROOT / 'GAMING_BOT_OPERATING_MANUAL.md').read_text(encoding='utf-8')
    if '### Protocol 29 — Informed license choice' not in manual:
        errs.append('GAMING_BOT_OPERATING_MANUAL.md missing Protocol 29')
    if '### No blind decisions' not in manual:
        errs.append('GAMING_BOT_OPERATING_MANUAL.md missing the No blind decisions rule')
    skill = (REPO_ROOT / 'skills/gamer-getting-started/SKILL.md').read_text(encoding='utf-8')
    if '**No blind decisions.**' not in skill:
        errs.append('skills/gamer-getting-started/SKILL.md missing the No blind decisions rule')
    return errs


def main() -> int:
    all_errors: list[str] = []
    all_errors.extend(check_required_files())
    priv_hits, priv_errs = check_privacy()
    all_errors.extend(priv_errs)
    shard_errs = check_shards()
    all_errors.extend(shard_errs)
    cls_errs, cls_stats = check_classification()
    all_errors.extend(cls_errs)
    n_nodes, n_edges, onto_errs = check_ontology()
    all_errors.extend(onto_errs)
    pf_errs = check_preflight() if not shard_errs else ['preflight skipped because shard checks failed']
    all_errors.extend(pf_errs)
    dp_errs = check_discovery_prior() if not shard_errs else ['discovery prior checks skipped because shard checks failed']
    all_errors.extend(dp_errs)
    n_links, link_errs = check_internal_links()
    all_errors.extend(link_errs)
    tmpl_errs = check_templates()
    all_errors.extend(tmpl_errs)
    strat_errs = check_search_strategy()
    all_errors.extend(strat_errs)
    intent_errs = check_intent_taxonomy()
    all_errors.extend(intent_errs)
    radar_errs = check_producer_radar()
    nearby_errs = check_nearby_reasoning()
    all_errors.extend(nearby_errs)
    ethos_errs = check_game_ethos()
    rules_errs = check_platform_rules()
    blind_errs = check_blind_verification()
    all_errors.extend(blind_errs)
    all_errors.extend(rules_errs)
    all_errors.extend(ethos_errs)
    all_errors.extend(radar_errs)
    license_errs = check_informed_license_choice()
    all_errors.extend(license_errs)
    currency_errs = check_node_currency()
    all_errors.extend(currency_errs)
    qr_errs: list[str] = []
    try:
        py_compile.compile(str(REPO_ROOT / 'scripts/qr.py'), doraise=True)
    except Exception as exc:
        qr_errs.append(f'scripts/qr.py py_compile failed: {exc}')
    for qr_args in (
        ['--check'],
        ['--diagnose', 'my save data is gone', '--engine', 'godot'],
        ['--list'],
        ['--id', 'qr_performance'],
        ['--domain', 'D08'],
        ['--domain', 'D18'],
        ['--symptom', 'lag'],
        ['--id', 'ch_hit_impact'],
        ['--failures', 'ch_hit_impact'],
        ['--neighbors', 'ch_platformer_forgiveness'],
        ['--symptom', 'foveated rendering'],
        ['--trigger', 'B'],
        ['--failures', 'domain_d05'],
        ['--id', 'qr_facilitation_inference'],
        ['--id', 'qr_progressive_disclosure'],
        ['--id', 'proto_21_anonymized_field_reports'],
        ['--id', 'res_clearwater'],
        ['--intent', 'small_detailed_snow_zone'],
        ['--intent', 'snowy village path'],
        ['--intent', 'pc_steam_itch_publishing'],
        ['--intent', 'ios_app_store_mobile_game'],
        ['--intent', 'android_google_play_mobile_game'],
    ):
        res = subprocess.run([sys.executable, str(REPO_ROOT / 'scripts/qr.py'), *qr_args], capture_output=True, text=True)
        if res.returncode != 0:
            qr_errs.append(f'scripts/qr.py {" ".join(qr_args)} failed ({res.returncode}): {res.stderr.strip()}')
    all_errors.extend(qr_errs)

    print(f'Required files checked: {len(REQUIRED_FILES)}')
    print(f'Privacy/local-path hits: {priv_hits}')
    sn, se = SHARD_STATS.get('nodes', 0), SHARD_STATS.get('edges', 0)
    print(f'Ontology: {n_nodes + sn} nodes, {n_edges + se} edges (router {n_nodes}/{n_edges} + shards {sn}/{se})')
    print(f'Shard JSONL + synapse config checks: {"PASS" if not shard_errs else "FAIL"}')
    print(f'Classification (engine, platforms, language, game_types vs scripts/classification_vocab.json): {"PASS" if not cls_errs else "FAIL"} '
          f'({cls_stats.get("nodes", 0)} nodes; unknown platforms {cls_stats.get("unknown_platforms", 0)}, '
          f'language {cls_stats.get("unknown_language", 0)}, game_types {cls_stats.get("unknown_game_types", 0)})')
    print(f'qr.py --preflight smoke + scale benchmark: {"PASS" if not pf_errs else "FAIL"}')
    print(f'Discovery prior (source validity + novelty) + --min-validity/--prefer-novel: {"PASS" if not dp_errs else "FAIL"}')
    print(f'Internal relative Markdown links verified: {n_links}')
    print(f'Template JSON + YAML + Python + bash -n + Luau checks: {"PASS" if not tmpl_errs else "FAIL"}')
    print(f'Discovery search strategy JSON (scripts/search_strategy.json): {"PASS" if not strat_errs else "FAIL"}')
    print(f'Design-intent taxonomy JSON (scripts/intent_taxonomy.json): {"PASS" if not intent_errs else "FAIL"}')
    print(f'Open-source producer radar JSON (scripts/producer_radar.json): {"PASS" if not radar_errs else "FAIL"}')
    print(f'Quick-Reference CLI (scripts/qr.py) syntax & smoke tests: {"PASS" if not qr_errs else "FAIL"}')
    print(f'Game ethos genre-mood priors + outcome feedback (Protocol 24): {"PASS" if not ethos_errs else "FAIL"}')
    print(f'Nearby-solution reasoning and insight traces (Protocol 25): {"PASS" if not nearby_errs else "FAIL"}')
    print(f'Platform rules precis and compliance protocol (Protocol 26): {"PASS" if not rules_errs else "FAIL"}')
    print(f'Outdated-node sweep and failed-attempt notes (Protocol 28): {"PASS" if not currency_errs else "FAIL"}')
    print(f'Informed license choice and release check (Protocol 29): {"PASS" if not license_errs else "FAIL"}')
    print(f'Blinded independent verification links (Protocol 27): {"PASS" if not blind_errs else "FAIL"}')

    if all_errors:
        print('\nFAILURES:')
        for e in all_errors:
            print(f'  - {e}')
        return 1
    print('\nALL CHECKS PASSED (100% GREEN)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
