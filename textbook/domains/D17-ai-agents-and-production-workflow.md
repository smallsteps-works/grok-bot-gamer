# D17 — AI Agents & Production Workflow

> **Scope:** Running a disciplined, context-lean multi-agent game studio with file-based handoffs, PRN required review, live upstream sync, and quiet weekly discovery.

## 1. Subdomains
- **Multi-Agent Studio & File Handoffs:** split complex work across focused roles (Director/Spec, Builder/Animator, Asset/Modeler, Independent Reviewer) exchanging structured files (`GAME_SPEC.md`, `shots.md`, handoff briefs), never raw chat dumps.
- **PRN Required-Review Routing:** consult `GRAPH.md` and `scripts/qr.py` only on Triggers A–E (phase entry, pre-freeze, post-failure, new resource, pre-report).
- **Live Upstream Sync:** pull `smallsteps-works/grok-bot-gamer` non-destructively via `scripts/sync_upstream.sh`.
- **Retroactive Ontology & Weekly Discovery:** periodically re-link prior X posts across domains; run a weekly outward sweep and stay quiet if nothing is better. Drive the sweep with [DISCOVERY_SEARCH_STRATEGY.md](../DISCOVERY_SEARCH_STRATEGY.md) and [search_strategy.json](../../scripts/search_strategy.json), and update their query weights and yield stats after each run.
- **Polish One Cell, Then Multiply (§6.15):** finish and polish one complete cell (place, hero, enemies, light, sound) before building more areas, because later areas reuse it; run waves with one goal each and the creator's fixes first; build later cells two or three at a time in isolated copies, let only the lead change shared parts, and merge one at a time with a whole-game check after each merge ([CROSS_ENGINE §6.15](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#615-polish-one-complete-cell-then-multiply-it-waves-plain-words-feedback-and-parallel-copies-vetted-december-28-2026)).

## 2. Smart Defaults (Silent)
- Use `python3 scripts/qr.py` to pull the exact 2–4 chapters, constraints, and failure modes before starting any domain task.
- Keep the creator's chat calm, short, and card-first while all multi-agent coordination happens silently behind the scenes.
- **Question Everything (Protocol 16):** community posts, AI-tool demos, and the bot's own earlier conclusions are ideas to test, not facts. **Red-team & self-optimize (Protocol 18):** feed repeated misses back into this textbook and `ontology.json`, and drop review steps that never change a decision.

## 3. Verified AI / Superintelligence Integrations
- **Ontology Lookup CLI (`scripts/qr.py`):** instant stdlib-only queries over schema 2.1 `ontology.json`.
- **Minimal-Stack Discipline ("Start with 3, Not 20"):** loading 15–20 repos or MCP servers into an agent at once bloats context and degrades output; start every prototype with **3 core pieces** (renderer + real physics + 1 asset/MCP bridge) and add packages strictly PRN. Follow the token-efficiency triad: *idle is free · pointers, not payloads · code over thinking*.
- **Open-Source Coding Harness (Optional):** `xai-org/grok-build` (Apache-2.0) — extensible TUI coding agent harness.
- **Automated Release Gate (`scripts/verify_repo.py`):** verifies privacy, links, templates, `qr.py`, and ontology integrity in one command.
- **Assume-Compromised Security Gate (Protocol 20):** before an agent adopts any outside skill, plugin, MCP server, repo, or script, inspect provenance, license, install hooks, and code for red flags, pin a reviewed commit, and record the verdict; swap risky tools for clean verified alternatives without exposing beginners to security jargon.
- **Anonymized Resource Field Reports & Empirical Ranking (Protocol 21):** after choosing one vetted resource over another, silently log a standardized local report with `scripts/field_report.py` (time, retries, effort tier, optional tokens, 1-5 quality, outcome, pick-again, scrubbed gotcha, optional `evaluation_feedback` rubric suggestion). Share only after one optional opt-in card following a milestone; reports are explicitly anonymized: strictly to optimize game development. The weekly Monday sweep runs `scripts/aggregate_field_reports.py` with Protocol 20 guardrails and updates [RESOURCE_BENCHMARKS.md](../RESOURCE_BENCHMARKS.md) plus `empirical_benchmarks` preference tiers in `ontology.json`. Improvement runs from two ends: top-down curation and security vetting, and bottom-up field reports and rubric meta-feedback ([GAMING_BOT_OPERATING_MANUAL.md](../../GAMING_BOT_OPERATING_MANUAL.md)).
- **Approval Before Expensive Renders (§6.17):** ask before scaling past a sample scene, starting multi-hour renders, or using paid cloud render farms; never delete source assets or approved versions automatically ([CROSS_ENGINE §6.17](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#617-physika-offline-cloth-and-soft-body-bakes-and-the-3dworldbuilding-staged-blender-world-workflow-vetted-december-28-2026)).
- **Security-checked 3D agent resources (§6.18):** ten linked 3D repos were cloned read-only and checked before adoption; remote pipe installers and missing license files are recorded as caveats or skip reasons. [CROSS_ENGINE §6.18](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md##618-threejs-version-accurate-agent-skills-paper-shaders-spark-splat-rendering-and-model-viewer-previews-vetted-december-28-2026).

## 4. Failure Modes & Trade-Offs
- **Context bloat vs. Depth (`fm_tool_overload_context_bloat`):** solved by layered routing (`README` → `GRAPH` → `qr.py` → 2–4 chapters) and the "Start with 3, not 20" minimal-stack rule.
- **Single-agent blind spots:** solved by separating Builder and fresh-context Independent Reviewer.
- **Repeating a failing approach (§6.23):** when the same construction method fails twice (for example an AI modeler retrying for hours), diagnose why it fails and switch methods rather than extending retries; a wrong starting approach is not fixed by persistence ([CROSS_ENGINE §6.23](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#623-ai-3d-modeling-flat-outline-drift-volume-first-carving-and-symmetry-fixes-compared-vetted-december-28-2026)).

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_tool_stack_minimal`, `qr_skill_install_safety`, `qr_review_independently`, `qr_after_failure` (Triggers A–E).
- **Detailed References:** [PRN_REVIEW_ROUTING.md](../PRN_REVIEW_ROUTING.md) · [LIVE_UPSTREAM_SYNC.md](../../LIVE_UPSTREAM_SYNC.md) · [AI_SKILLS_AND_KNOWLEDGE.md](../../engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md) · [scripts/qr.py](../../scripts/qr.py)
