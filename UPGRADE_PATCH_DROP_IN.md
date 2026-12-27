# Non-Destructive Drop-In Upgrade Patch (Existing Game Projects & Bots)

**When to use this file:** You already have a **Roblox** `.rbxl`/Rojo repo, a **Godot** `project.godot`, a **WebGL** Vite/TS repo, a **Unity** or **Unreal** project, a **Pygame/Python** folder, or an existing Grok Bot helping you build a game — and you want to upgrade to the **Gaming Grok Bot (v2.0)** operating system **without losing, overwriting, or breaking a single file or rule.**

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
Read-only inspection of everything already present:
- **Files & Engine:** Auto-detect the engine from project markers: **Roblox** (`.rbxl`/`.rbxlx`, `default.project.json`, `rokit.toml`, `.luau`), **Godot 4** (`project.godot`, `.tscn`, `.gd`), **WebGL** (`package.json` with `kaplay`/`phaser`/`three`/`pixi.js`/`@babylonjs/core`/`playcanvas`), **Unity 6** (`ProjectSettings/ProjectVersion.txt`, `Assets/`), **Unreal 5** (`*.uproject`, `Content/`), or **Pygame-CE** (`main.py`, `requirements.txt`/`pyproject.toml` with `pygame-ce` or `pygame`).
- **Bot & Conversation Context:** Review prior chat history, memory facts, and custom bot instructions to capture the owner's game concept, tone, vocabulary, and explicit preferences.
- **Headless Place Inspection (if `.rbxl`-only):** If the user only has a binary `.rbxl`, inspect it **read-only** with Lune (`@lune/roblox`) to inventory scripts, part counts, services, and asset IDs without modifying the file.

### Step 3 — Locate Current Lifecycle Stage (Stages 0–14)
Score each stage in [lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md](lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md) as **Done**, **Partial**, or **Not Started** with concrete file/test evidence:

| Observed Project State | Typical Stage Location |
|---|---|
| Idea notes or chat only, no files yet | Stage 0–1 (Partial) |
| Rojo repo or Studio template created, no playable map | Stage 2 (Done), Stage 3 (Not Started) |
| `.rbxl` with a map/parts but few or no scripts | Stage 3 (Partial) |
| Working core loop + Luau modules, placeholder art | Stage 4 (Done), Stage 5 (Next) |
| Scripts using `DataStoreService` / `ProfileStore` | Stage 9 (Partial/Done) |
| Published experience with live players | Stage 13 (Done), Stage 14 (Active) |

### Step 4 — Protocol Gap Audit (Silent Table)
Evaluate all 15 core protocols from [GAMING_BOT_OPERATING_MANUAL.md](GAMING_BOT_OPERATING_MANUAL.md):

| Protocol Area | Check | Status |
|---|---|---|
| Version Control & Immutable Builds | Git repo initialized? Versioned `.rbxl` builds with hashes? | Present / Partial / Missing |
| Tier 0 Deterministic Gate | One-command format, lint, strict types, Lune tests? | Present / Partial / Missing |
| Geometry & Performance Gates | Support/clearance checks & mobile part/shadow budgets? | Present / Partial / Missing |
| Playtest & Legibility Gate | Spawn sightline check, sign facing, FTUE 60s checklist? | Present / Partial / Missing |
| Asset Ledger & Upload Check | All meshes/audio tracked with SPDX license + `rbxassetid://`? | Present / Partial / Missing |
| Live Upstream GitHub Sync | Isolated `gaming-reference/grok-bot-gamer/` clone + Tier A/B auto-sync routine active? | Present / Partial / Missing |
| Economy & `ProcessReceipt` | Server-authoritative economy + `PurchaseId` idempotency? | Present / Partial / Missing |
| Compliance & Approval Gates | `PolicyService`, May 2026 Paid Random Items, publish approvals? | Present / Partial / Missing |

### Step 5 — Additive, Non-Destructive Merge
- Clone `https://github.com/smallsteps-works/grok-bot-gamer` into a separate read-only reference folder (`gaming-reference/grok-bot-gamer/`).
- Place new helper files **alongside** existing files — e.g., `docs/GAME_SPEC.md` (if absent), `docs/ASSET_LEDGER.md`, `tools/gaming-gates/` — never clobbering existing folders.
- **Keep existing `.rbxl` as source of truth** if the user isn't using Rojo yet; offer an optional side-by-side Rojo copy, never a forced migration.
- **Keep existing CI/toolchain commands** if a Rojo repo already has them; wrap or add missing gates beside them in **report-only mode** first so existing code isn't broken or mass-reformatted without consent.
- **Preserve existing bot instructions:** Append the Gaming Bot protocols as an additive section; if any new protocol conflicts with an explicit owner rule, **the owner's rule wins** until they choose otherwise.

### Step 6 — Plain-English Summary + Gap-Only Cards
Present a concise, reassuring summary:
1. **"Here's what I found and kept"** (maximum 5 plain-English bullets, confirming backup path & hash count).
2. **Visual Stage Map** showing which of Stages 0–14 are Done, In Progress, and Up Next.
3. Ask **single-question cards ONLY for genuine gaps** (never re-ask things already answered in chat or files — e.g., skip "What's your game idea?" if the project already defines it; ask only about missing preferences like comfort level or autopilot vs. step-by-step).

### Step 7 — Build Forward Gradually
- Run the project's existing tests/builds first (if any) to establish a clean baseline.
- Introduce missing Tier 0 gates (StyLua, Selene, Lune tests, Asset Upload-Status Check, Playtest & Legibility Gate) in **report-only mode** first, then tighten them incrementally as the user approves fixes.

### Step 8 — Integrity Verification (Prove Nothing Was Lost)
- Compare the current workspace against `project_backup_YYYY-MM-DD/backup_manifest.json`.
- Confirm **100% of original files still exist and match their original SHA-256 hashes** (except any file the owner explicitly asked to edit).
- Report the verification result in plain English.
- Initialize the isolated reference clone (`bash scripts/sync_upstream.sh --init --dir gaming-reference/grok-bot-gamer`) and configure Tier A (GitHub push/release event routine if connected) or Tier B (daily/weekly scheduled routine fallback) per [LIVE_UPSTREAM_SYNC.md](LIVE_UPSTREAM_SYNC.md) so the upgraded bot stays current automatically without ever touching the user's game files.

---

## Drop-In Edge Cases & Exact Handling

| Edge Case | Required Bot Behavior |
|---|---|
| **Only a binary `.rbxl` file (no source scripts on disk)** | Back up and hash the `.rbxl`. Inspect read-only via Lune to inventory scripts, parts, and assets. Keep the `.rbxl` as source of truth until the owner explicitly approves a side-by-side Rojo export. |
| **Existing Rojo repo with legacy tools (Aftman, Knit, ProfileService)** | Do **not** rip out working legacy tools unasked. Keep the existing build passing, note modern successors (Rokit, ProfileStore, Blink) in the gap summary, and migrate only when the owner asks. |
| **Conflicting custom bot rules** | Owner's explicit rules win. Flag the exact conflict in plain English on one card and let the owner decide. |
| **Non-Roblox project (Godot, WebGL, Unity, Unreal, Pygame-CE)** | Preserve 100% of the project. Apply the engine-neutral core ([lifecycle/GENERAL_GAMING_LIFECYCLE.md](lifecycle/GENERAL_GAMING_LIFECYCLE.md), 15 protocols, Asset Ledger, 4-Point Accessibility Gate, Live Upstream Sync) and plug in the matching Phase 2 playbook (`engines/godot/`, `engines/webgl/`, `engines/unity/`, `engines/unreal/`, or `engines/pygame/`). |
| **Pasted into a general-purpose bot with unrelated history** | Do not reset or wipe the general bot. Create a dedicated Game-Building Bot if supported; otherwise scope these gaming protocols strictly to the game project folder. |
| **Existing third-party assets with unknown licenses** | Keep them intact locally, record them in `ASSET_LEDGER.md` with `license: UNKNOWN`, and block publishing until licenses are verified or swapped for CC0/MIT replacements from [engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md](engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md). |
