# PRN Required-Review Routing (`PRN_REVIEW_ROUTING.md`)

> *"Blind re-reading of the whole corpus is the inefficient form of continuing education. The useful form is required review at the exact moment it can change a decision."*

This protocol governs when the main gaming bot and its worker subagents **must** consult the textbook and `ontology.json` (via `scripts/qr.py`), and how subagents hand work off cleanly without bloating chat or context.

---

## 1. The Five PRN Required-Review Triggers (A–E)

| Trigger | Exact Moment | Mandatory Agent Action (Silent) | Required Output |
|---|---|---|---|
| **A — Phase Entry** | Entering a new lifecycle stage, starting a new domain task, or using a tool/engine for the first time in this project | Open [GRAPH.md](GRAPH.md) or run `python3 scripts/qr.py --symptom "<task>"`, read the matching QR node + **2–4 chapters**, and read the tool's playbook before first use. | Short plan/decision note in the project's internal work log (never dumped to beginner chat). |
| **B — Pre-Freeze / Pre-Ship** | Before moving greybox → art, before telling the creator *"ready to test"*, or before publishing/monetizing | Run `python3 scripts/qr.py --neighbors <node_id>` to verify every `constrains` and `trades_off_against` neighbor (e.g., visual polish ↔ mobile FPS, split parts ↔ draw calls, reuse ↔ license), plus the genre pre-ship checklist and integration gate. | Pass/fail gate record in the project work log; any failed gate blocks the freeze. |
| **C — Post-Failure Autopsy** | Any failed build, Tier 0 boot hang, rejected upload, broken test, or human playtest bug | Re-read the failed tool's playbook, run `python3 scripts/qr.py --failures <node_id>` to inspect `fails_via` edges, write a **5-line autopsy**, patch any wrong assumption, and add **one permanent deterministic check** (Protocol 9). | Autopsy + new guardrail committed before retrying. |
| **D — New Resource Adoption** | Before adopting any new GitHub repo, asset pack, shader, audio library, or AI skill | Run `qr_license_check` and (for skills/MCPs) `qr_skill_install_safety`. Deduplicate against existing `resource` nodes in `ontology.json`. Offer NC, GPL-dependency and other conditional sources through [Informed license choice](../playbooks/informed-license-choice.md). Reject unlicensed or non-kid-safe sources, and tell the creator plainly why if they asked about that resource. Also check third-party notices: an MIT repo can still mark bundled art `redistributable: false` (e.g., OpenGameKit reference sheets) or ship assets under a separate license. For Roblox beta APIs (e.g., Game Server API), confirm scopes and whether scripts can edit or publish the place. | Decision recorded: `default`, `optional`, `caveat`, or `rejected` (with reason). |
| **E — Pre-Report Independent Review** | Before reporting any substantive build, visual polish pass, or milestone as "done" | Hand the brief, the build or artifact, and test criteria to a **fresh-context reviewer** under [Blinded Independent Verification (Protocol 27)](../playbooks/blind-independent-verification.md), who checks by an alternate route and records findings *before* reading the builder's own notes ([CROSS_ENGINE_ASSETS_AND_PUBLISHING.md §6.6](../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#66-independent-review)). | Three-way internal verdict: **(1) Machine-verified facts**, **(2) Playtest checks still needed**, **(3) Open risks**. |

**Protocol hooks on the same triggers (silent, agent-side):**
- **Trigger A:** run the 5-Step Simplification pass (Protocol 17) on the planned scope, and question any borrowed claim or AI-tool demo before relying on it (Protocol 16).
- **Trigger B:** run the Cross-Discipline Red-Team Pass (Protocol 18) and the Inherent Player & Child Safety check (Protocol 19) alongside the neighbor check.
- **Trigger C:** question the check itself before blaming the game (Protocol 16), then add scar tissue (Protocol 9).
- **Trigger D:** judge a new resource by what it delivers into the real game on the target device, not by stars or demo videos (Protocol 16).
- **Trigger B:** before publishing or monetizing, always run [Blinded Independent Verification (Protocol 27)](../playbooks/blind-independent-verification.md).
- **Trigger E:** follow [Blinded Independent Verification (Protocol 27)](../playbooks/blind-independent-verification.md) within its budget, combine both views in any fix, and add a regression test for each confirmed failure. The independent reviewer also asks "what could still be deleted?" (Protocol 17).

**Anti-Bloat Rules:**
- Never run scheduled full-corpus re-reads.
- Never paste textbook chapters into a creator's game repo.
- Never treat reading as progress — every review must produce a **decision**, a **deterministic check**, or a **patch**.

---

## 2. Three-Step Tool Review Ritual

1. **Before first use:** read the tool's playbook section and confirm exact CLI flags / API scopes (Zero-Fabrication Rule, Protocol 2).
2. **After every run:** inspect exit code, stdout/stderr, and actual output files — never assume success.
3. **On a new gotcha:** re-read the playbook, write a 5-line autopsy, and add the gotcha + check to the playbook so no future bot hits it twice.

---

## 3. File-Based Subagent Handoff Contract

Inspired by the 4-role motion studio pattern (Director, Builder/Animator, Asset/Modeler, Independent Reviewer) and engineering team protocol, subagents exchange **structured files**, not long chat transcripts.

### Inbound Brief (Parent → Worker Subagent)
Write to a project scratch file (e.g., `docs/handoff_<task>.md`):
- `stage`: active lifecycle stage (`0`–`14`)
- `domain`: primary domain (`D01`–`D18`)
- `qr_ids`: 1–2 quick-reference node IDs from `scripts/qr.py`
- `game_spec_path`: pointer to `GAME_SPEC.md`
- `constraints`: target device, frame budget, art style, license allowlist, scope ("what must stay unchanged")
- `done_when`: exact deterministic checks required before returning

If the worker is a verifier, its inbound brief uses the shared items in [Blinded Independent Verification (Protocol 27)](../playbooks/blind-independent-verification.md) and omits the producer's outbound report.

### Outbound Report (Worker Subagent → Parent)
Return concise structured evidence:
- `result`: what changed and exact files written
- `machine_verified`: commands/tests run with exact pass/fail counts
- `needs_human_playtest`: anything only a real player on phone/PC can confirm
- `open_risks`: unresolved trade-offs or caveats

---

## 4. Auto-Update, Retroactive Ontology & Weekly Discovery Cadence

1. **Live Upstream Sync (Phase Entry / Weekly):** run `scripts/sync_upstream.sh` ([LIVE_UPSTREAM_SYNC.md](../LIVE_UPSTREAM_SYNC.md)) to pull the latest textbook and `ontology.json` without touching creator files.
2. **Periodic Retroactive Ontology Pass ("Every So Often"):** every few content updates, re-scan `engines/roblox/X_COMMUNITY_INDEX.md` and `engines/X_COMMUNITY_INDEX_PHASE2.md` for cross-domain connections so older high-signal X threads stay linked to new domains, failure modes, and quick-reference nodes.
3. **Weekly Outward Discovery Sweep:** once a week, scan X and GitHub across `D01`–`D18` for genuinely better open-source tools, skills, or techniques. Classify each find as *already included*, *covered by a better default*, or *genuine unique addition*. **If nothing is better, change nothing and stay quiet.**
4. **Core-Insight Review (Protocol 25):** during the weekly sweep and whenever a steward writes or revises a category synopsis, run `python3 scripts/insight_feedback.py review --domain <Dxx> --limit 10`. Reformulate unclear core insights only when useful, preserving history and citing the reason; see [Nearby-Solution Reasoning](../playbooks/nearby-solution-reasoning.md#versioned-core-insights).
5. **Release Gate:** every update to `grok-bot-gamer` must pass `python3 scripts/verify_repo.py` (0 privacy hits, 100% link integrity, schema 2.1 ontology valid, `scripts/qr.py` smoke tests green).
