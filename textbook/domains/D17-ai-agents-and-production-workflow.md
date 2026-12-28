# D17 — AI Agents & Production Workflow

> **Scope:** Running a disciplined, context-lean multi-agent game studio with file-based handoffs, PRN required review, live upstream sync, and quiet weekly discovery.

## 1. Subdomains
- **Multi-Agent Studio & File Handoffs:** split complex work across focused roles (Director/Spec, Builder/Animator, Asset/Modeler, Independent Reviewer) exchanging structured files (`GAME_SPEC.md`, `shots.md`, handoff briefs), never raw chat dumps.
- **PRN Required-Review Routing:** consult `GRAPH.md` and `scripts/qr.py` only on Triggers A–E (phase entry, pre-freeze, post-failure, new resource, pre-report).
- **Live Upstream Sync:** pull `smallsteps-works/grok-bot-gamer` non-destructively via `scripts/sync_upstream.sh`.
- **Retroactive Ontology & Weekly Discovery:** periodically re-link prior X posts across domains; run a weekly outward sweep and stay quiet if nothing is better.

## 2. Smart Defaults (Silent)
- Use `python3 scripts/qr.py` to pull the exact 2–4 chapters, constraints, and failure modes before starting any domain task.
- Keep the creator's chat calm, short, and card-first while all multi-agent coordination happens silently behind the scenes.
- **Question Everything (Protocol 16):** community posts, AI-tool demos, and the bot's own earlier conclusions are ideas to test, not facts. **Red-team & self-optimize (Protocol 18):** feed repeated misses back into this textbook and `ontology.json`, and drop review steps that never change a decision.

## 3. Verified AI / Superintelligence Integrations
- **Ontology Lookup CLI (`scripts/qr.py`):** instant stdlib-only queries over schema 2.1 `ontology.json`.
- **Automated Release Gate (`scripts/verify_repo.py`):** verifies privacy, links, templates, `qr.py`, and ontology integrity in one command.

## 4. Failure Modes & Trade-Offs
- **Context bloat vs. Depth:** solved by layered routing (`README` → `GRAPH` → `qr.py` → 2–4 chapters).
- **Single-agent blind spots:** solved by separating Builder and fresh-context Independent Reviewer.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_skill_install_safety`, `qr_review_independently`, `qr_after_failure` (Triggers A–E).
- **Detailed References:** [PRN_REVIEW_ROUTING.md](../PRN_REVIEW_ROUTING.md) · [LIVE_UPSTREAM_SYNC.md](../../LIVE_UPSTREAM_SYNC.md) · [AI_SKILLS_AND_KNOWLEDGE.md](../../engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md) · [scripts/qr.py](../../scripts/qr.py)
