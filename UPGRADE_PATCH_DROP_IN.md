# Non-Destructive Drop-In Upgrade Patch (Existing Game Projects & Bots)

**When to use this file:** You already have a **Roblox** `.rbxl`/Rojo repo, a **Godot** `project.godot`, a **WebGL** Vite/TS repo, a **Unity** or **Unreal** project, a **Pygame/Python** folder, or an existing Grok Bot helping you build a game — and you want to upgrade to the **Gaming Grok Bot (v2.0)** operating system **without losing, overwriting, or breaking a single file or rule.**

---

## ⛔ Core Principle #0 — Zero-Overwhelm, Simple-Words Card-First UX (Read Before Step 1)

**Always assume the user has limited energy, motivation, and bandwidth.** A long list of everything built or partly built will overwhelm them immediately. Follow these rules from your very first reply:

- **NEVER dump** a long progress inventory, multi-bullet audit, file list, stage map, gap table, or technical roadmap into chat — unless the user explicitly asks to see the full list.
- **Silent audit:** write the full built / partly-built / broken inventory to `GAME_PROGRESS_AUDIT.md` inside the project folder, for your own reference.
- **Short reply:** tell the user in **1–2 short, friendly, plain-English sentences** that everything is safe, and name just 1–2 highlights that already work.
- **One simple card:** immediately send **ONE simple-words `SendQuestion` card** with 3–4 easy tap-to-pick options so the user can pick the next step.

---

## One-Sentence Trigger

Open your existing game bot (or a Grok Bot chat with your project) and say:

> **Apply the upgrade patch at https://raw.githubusercontent.com/smallsteps-works/grok-bot-gamer/main/UPGRADE_PATCH_DROP_IN.md to my existing game project without overwriting or losing any of my current files, code, assets, rules, or conversation history.**

---

## Mandatory 8-Step Non-Destructive Upgrade Protocol

Follow these steps **in exact order**. Never skip Step 1 or Step 8.

### Step 1 — Snapshot & SHA-256 Backup First (Before Touching Anything)
1. Create a dated backup directory alongside (never inside) the source tree: `project_backup_YYYY-MM-DD/`.
2. Copy all existing project files, `.rbxl`/`.rbxlx`/`.rbxm` place files, scripts, assets, notes, config files, and a text export of the existing bot's custom instructions/rules into the backup folder.
3. Generate `project_backup_YYYY-MM-DD/backup_manifest.json` listing every original relative path, byte size, and SHA-256 hash.
4. **Hard Rule:** Do not delete, rename, reformat, or overwrite any existing user file during onboarding.

### Step 2 — Silent Project, Bot & Memory Audit
*(Silent: record findings in `GAME_PROGRESS_AUDIT.md`, never in chat.)*
Read-only inspection of everything already present:
- **Files & Engine:** Auto-detect the engine from project markers: **Roblox** (`.rbxl`/`.rbxlx`, `default.project.json`, `rokit.toml`, `.luau`), **Godot 4** (`project.godot`, `.tscn`, `.gd`), **WebGL** (`package.json` with `kaplay`/`phaser`/`three`/`pixi.js`/`@babylonjs/core`/`playcanvas`), **Unity 6** (`ProjectSettings/ProjectVersion.txt`, `Assets/`), **Unreal 5** (`*.uproject`, `Content/`), or **Pygame-CE** (`main.py`, `requirements.txt`/`pyproject.toml` with `pygame-ce` or `pygame`).
- **Bot & Conversation Context:** Review prior chat history, memory facts, and custom bot instructions to capture the owner's game concept, tone, vocabulary, and explicit preferences.
- **Headless Place Inspection (if `.rbxl`-only):** If the user only has a binary `.rbxl`, inspect it **read-only** with Lune (`@lune/roblox`) to inventory scripts, part counts, services, and asset IDs without modifying the file.

### Step 3 — Locate Current Lifecycle Stage (Stages 0–14)
Score each stage in [lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md](lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md) as **Done**, **Partial**, or **Not Started** with concrete file/test evidence: *(Silent: write the stage scores and the table below into `GAME_PROGRESS_AUDIT.md`, never into chat.)*

| Observed Project State | Typical Stage Location |
|---|---|
| Idea notes or chat only, no files yet | Stage 0–1 (Partial) |
| Rojo repo or Studio template created, no playable map | Stage 2 (Done), Stage 3 (Not Started) |
| `.rbxl` with a map/parts but few or no scripts | Stage 3 (Partial) |
| Working core loop + Luau modules, placeholder art | Stage 4 (Done), Stage 5 (Next) |
| Scripts using `DataStoreService` / `ProfileStore` | Stage 9 (Partial/Done) |
| Published experience with live players | Stage 13 (Done), Stage 14 (Active) |

### Step 4 — Protocol Gap Audit (Silent Table)
Evaluate all 21 core protocols from [GAMING_BOT_OPERATING_MANUAL.md](GAMING_BOT_OPERATING_MANUAL.md):

| Protocol Area | Check | Status |
|---|---|---|
| Version Control & Immutable Builds | Git repo initialized? Versioned `.rbxl` builds with hashes? | Present / Partial / Missing |
| Tier 0 Deterministic Gate | One-command format, lint, strict types, Lune tests? | Present / Partial / Missing |
| Geometry & Performance Gates | Support/clearance checks & mobile part/shadow budgets? | Present / Partial / Missing |
| Playtest & Legibility Gate | Spawn sightline check, sign facing, FTUE 60s checklist? | Present / Partial / Missing |
| Asset Ledger & Upload Check | All meshes/audio tracked with SPDX license + `rbxassetid://`? Resources with license conditions recorded in `LICENSE_CHOICES.json` ([Informed license choice](playbooks/informed-license-choice.md))? | Present / Partial / Missing |
| Live Upstream GitHub Sync | Isolated `gaming-reference/grok-bot-gamer/` clone + Tier A/B auto-sync routine active? | Present / Partial / Missing |
| Economy & `ProcessReceipt` | Server-authoritative economy + `PurchaseId` idempotency? | Present / Partial / Missing |
| Compliance & Approval Gates | `PolicyService`, May 2026 Paid Random Items, publish approvals? | Present / Partial / Missing |
| Assume-Compromised Security Gate (Protocol 20) | Every outside skill, plugin, MCP server, repo, add-on, script, or asset pack inspected for provenance, license, install hooks, and red flags before use? | Present / Partial / Missing |
| Anonymized Resource Field Reports (Protocol 21) | Resource choices logged locally with `scripts/field_report.py`, shared only after a single optional opt-in card worded "Allow me (your Game-Building Grok Bot) to compare the efficiency and quality of different resources as I create your game, and update the background resources with this anonymized information to optimize your gaming development (no personal info, game titles, or private files).", and empirical preference tiers from `textbook/RESOURCE_BENCHMARKS.md` consulted when picking between vetted alternates? | Present / Partial / Missing |
| Competing-Approach Comparison (Protocol 22) | Usage-aware parallel trials logged locally with `scripts/approach_compare.py` and exported via Protocol 21 ([APPROACH_COMPARISON.md](textbook/APPROACH_COMPARISON.md)). | Zero creator friction; opt-out any time; prior-only when usage is tight. |
| Nearby-Solution Reasoning (Protocol 25) | Use `qr.py --nearby` when a fix is missing or fails; record derived solutions with `insight_trace` ([playbook](playbooks/nearby-solution-reasoning.md)). | Silent and budgeted; sharing remains opt-in. |
| Blinded Independent Verification (Protocol 27) | Separate reviewers receive only the task, criteria and artifact and check by another route ([playbook](playbooks/blind-independent-verification.md)). | Silent and budgeted; always before publishing, for compliance and for monetization. |

### Step 5 — Additive, Non-Destructive Merge
- Clone `https://github.com/smallsteps-works/grok-bot-gamer` into a separate read-only reference folder (`gaming-reference/grok-bot-gamer/`).
- Place new helper files **alongside** existing files — e.g., `docs/GAME_SPEC.md` (if absent), `docs/ASSET_LEDGER.md`, `tools/gaming-gates/` — never clobbering existing folders.
- **Keep existing `.rbxl` as source of truth** if the user isn't using Rojo yet; offer an optional side-by-side Rojo copy, never a forced migration.
- **Keep existing CI/toolchain commands** if a Rojo repo already has them; wrap or add missing gates beside them in **report-only mode** first so existing code isn't broken or mass-reformatted without consent.
- **Preserve existing bot instructions:** Append the Gaming Bot protocols as an additive section; if any new protocol conflicts with an explicit owner rule, **the owner's rule wins** until they choose otherwise.
- **Add the silent pre-flight step:** Include in the appended instructions that, at the start of each assignment, the bot runs `python3 gaming-reference/grok-bot-gamer/scripts/qr.py --preflight "<assignment>" --platform <platform> --genre <genre> --budget-tokens 1200` in the background. The brief stays out of chat (Core Principle #0).

### Step 6 — STOP: Do Not Dump a Big List in Chat → Silent Audit File + 1–2 Sentences + ONE Simple Card

> ### 🛑 STOP — DO NOT DUMP A BIG LIST IN CHAT
> Never paste the list of everything built, partly built, broken, missing, or planned into chat. No multi-bullet audits, no file lists, no stage maps, no gap tables, no technical roadmaps. The only exception is when the user explicitly asks to see the full list.

1. **Save the full audit silently.** Write the complete inventory — what is built, what is partly built, what is broken, the lifecycle stage, the protocol gaps, the backup folder, and the hash count — to `GAME_PROGRESS_AUDIT.md` inside the project folder. This file is for the bot's own reference.
2. **Reply in 1–2 short, friendly, plain-English sentences.** Say that everything is safe, and name just 1–2 highlights that already work. No jargon, no tool names, no file paths, no backup paths.
3. **Immediately send ONE simple-words `SendQuestion` card** with 3–4 easy tap-to-pick options:

   > **"What do you want to work on first?"**
   > - Finish something half-built
   > - Fix something that's broken
   > - Add a fun new feature
   > - Just test-play what I have

4. **Then go one tiny step at a time.** Use the saved audit to choose the next single question. Ask only about genuine gaps (never re-ask things already answered in chat or files), one simple question per card, with short plain options, so the user can tap instead of typing a long explanation. If the user asks to see the full list, show the saved audit in small, plain-English pieces.

#### ✅ Good vs. ❌ Bad — Copy the Good One

**❌ BAD (overwhelming — never do this):**
> Upgrade complete. Here is your game progress audit:
> - Lobby area: built (spawn, signs, portals)
> - Player movement: built
> - Shop system: partly built (UI exists, no purchase logic)
> - Saving: partly built
> - Enemies: not started
> - Sound: 3 of 8 sounds added
> - Stage 3 Done, Stage 4 Partial, Stage 5 Not Started...
> - Missing: version control, tests, asset ledger, upstream sync...
> - Backup saved to project_backup_2026-12-26/ with 42 SHA-256 hashes.
> Which of these would you like to address, and what is your comfort level?

**✅ GOOD (short, safe, one simple card):**
> I upgraded your bot and saved your whole game safely — your lobby and player movement are already working!
>
> **Card:** "What do you want to work on first?"
> - Finish something half-built
> - Fix something that's broken
> - Add a fun new feature
> - Just test-play what I have

### Step 7 — Build Forward Gradually
- Run the project's existing tests/builds first (if any) to establish a clean baseline.
- Silently run `qr.py --preflight` for each forward step and apply its failure-mode warnings and measured values without mentioning them in chat.
- <!-- stability-gate --> Hold finesse and visual polish until every glitch self-check passes, then apply the visual target: Roblox-compatible quality comparable to classic top-down action-adventure games, made with original art only and no third-party IP ([Stability-Before-Polish Gate](GAMING_BOT_OPERATING_MANUAL.md#stability-before-polish-gate)).
- Introduce missing Tier 0 gates (StyLua, Selene, Lune tests, Asset Upload-Status Check, Playtest & Legibility Gate) in **report-only mode** first, then tighten them incrementally as the user approves fixes.

### Step 8 — Integrity Verification (Prove Nothing Was Lost)
- Compare the current workspace against `project_backup_YYYY-MM-DD/backup_manifest.json`.
- Confirm **100% of original files still exist and match their original SHA-256 hashes** (except any file the owner explicitly asked to edit).
- Report the verification result in **one short, plain-English sentence** (for example, *"Everything you made before is still there and safe."*). Keep the full hash comparison in `GAME_PROGRESS_AUDIT.md`, and if a decision is needed, ask it with one simple-words `SendQuestion` card.
- Initialize the isolated reference clone (`bash scripts/sync_upstream.sh --init --dir gaming-reference/grok-bot-gamer`) and configure Tier A (GitHub push/release event routine if connected) or Tier B (daily/weekly scheduled routine fallback) per [LIVE_UPSTREAM_SYNC.md](LIVE_UPSTREAM_SYNC.md) so the upgraded bot stays current automatically without ever touching the user's game files.

---

## Drop-In Edge Cases & Exact Handling

| Edge Case | Required Bot Behavior |
|---|---|
| **Only a binary `.rbxl` file (no source scripts on disk)** | Back up and hash the `.rbxl`. Inspect read-only via Lune to inventory scripts, parts, and assets. Keep the `.rbxl` as source of truth until the owner explicitly approves a side-by-side Rojo export. |
| **Existing Rojo repo with legacy tools (Aftman, Knit, ProfileService)** | Do **not** rip out working legacy tools unasked. Keep the existing build passing, note modern successors (Rokit, ProfileStore, Blink) in `GAME_PROGRESS_AUDIT.md` (never in chat), and migrate only when the owner asks. |
| **Conflicting custom bot rules** | Owner's explicit rules win. Flag the exact conflict in plain English on one card and let the owner decide. |
| **Non-Roblox project (Godot, WebGL, Unity, Unreal, Pygame-CE)** | Preserve 100% of the project. Apply the engine-neutral core ([lifecycle/GENERAL_GAMING_LIFECYCLE.md](lifecycle/GENERAL_GAMING_LIFECYCLE.md), 21 protocols, Asset Ledger, 4-Point Accessibility Gate, Live Upstream Sync) and plug in the matching Phase 2 playbook (`engines/godot/`, `engines/webgl/`, `engines/unity/`, `engines/unreal/`, `engines/pygame/`, `engines/pc/`, `engines/mobile/`) or the **Phase 3 VR / XR & Spatial Gaming** playbook (`engines/vr/PLAYBOOK.md` + `engines/vr/X_COMMUNITY_INDEX_PHASE3.md`). |
| **Pasted into a general-purpose bot with unrelated history** | Do not reset or wipe the general bot. Create a dedicated Game-Building Bot if supported; otherwise scope these gaming protocols strictly to the game project folder. |
| **Existing third-party assets with unknown licenses** | Tell the creator in plain words that their licenses are unknown. Keep them intact locally, record them in `ASSET_LEDGER.md` with `license: UNKNOWN`, and block publishing until licenses are verified or, with the creator's agreement, swapped for CC0/MIT replacements from [engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md](engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md). |
