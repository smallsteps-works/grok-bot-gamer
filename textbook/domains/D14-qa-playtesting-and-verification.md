# D14 — QA, Playtesting & Verification

> **Scope:** Proving a build actually works with deterministic checks, edge-case playtest routes, and an independent fresh-context reviewer — never LLM self-grading.

## 1. Subdomains
- **Tier 0 Boot-Integrity Gate:** zero circular `require` loops, 100% waited-on remotes exist, `SpawnLocation`s only in lobby, entry scripts enabled, isolated `pcall` startup with HUD first.
- **Automated Engine Testing Split:**
  - **Roblox:** Open Cloud **Luau Execution** runs headless server tests directly from the Linux bot; **Roblox Studio MCP** runs locally on Mac/PC for live visual screenshots.
  - **Godot / WebGL / Pygame:** `GUT` / `GdUnit4`, Playwright canvas smoke, headless `pytest`.
- **Edge-Case Playtest Routes:** diagonal wall-walks, locked-goal retries, mid-carry restarts, rapid button mashing, reconnects.
- **Independent Veracity Review (Trigger E):** a fresh-context reviewer inspects the build/screenshots *before* reading builder notes, calibrated against known defects, and records a **three-way split** (machine-verified / needs human playtest / open risks).

## 2. Smart Defaults (Silent)
- The **tester** is the MVP of any studio stack — wire automated tests from Stage 2/3, never as an afterthought.
- Every bug found in human playtesting becomes one permanent deterministic check (Protocol 9).
- **Question Your Own Checks (Protocol 16):** when a test fails loudly or passes too easily, inspect the test setup first — the bug may be in the check.
- **Milestone Red-Team Pass (Protocol 18):** before greybox→art, before 'ready to test', and before publishing, a fresh-context reviewer checks fun, mobile UX, FPS, netcode/saves, player safety, and scope, returning each issue with its cheapest confirming check.
- **Plain-Words Playtest Notes (§6.15):** invite creator notes as *where* + *what I saw* + *what I wanted*, plus *what I liked, so nobody changes it*. Treat feelings like "it feels soft" as real tasks and translate them into concrete changes; do not trust agent self-checks over the creator's eyes ([CROSS_ENGINE §6.15](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#615-polish-one-complete-cell-then-multiply-it-waves-plain-words-feedback-and-parallel-copies-vetted-december-28-2026)).

## 3. Verified AI / Superintelligence Integrations
- **Visual Critic Loop:** `achimala/dream-loop` (MIT) pattern — target image → build → separate vision critic compares screenshot to target → iterate.
- **Headless Runners:** `bitwes/Gut` (MIT), Lune `test_boot_integrity.luau`, Open Cloud `luau-execution-sessions`, Playwright.
- **Roblox Multi-Step Server Checks (Beta):** the Open Cloud Game Server API keeps a Team Test server alive (until stopped or idle 3 minutes) so an agent can run several scripts against the same game state; same `luau-execution-sessions` scopes; prefer `TEAM_TEST` over `TEAM_CREATE` ([TOOLCHAIN §2.4.1](../../engines/roblox/TOOLCHAIN_AND_MCP.md)).
- **Audio QA in Roblox Studio:** use the Audio Activity Monitor and Audio Viewport Visualizations to catch clipping, stuck loops, and misplaced 3D sounds ([ASSETS §4.3](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md)).
- **Real-Time AI Playtesting Agent (Optional):** `ramenvr/autopilot` (Apache-2.0) — continual-learning playtesting agent with MCP support for Unreal Engine 5, Unity 6, Godot 4, and Roblox Studio to explore levels and surface stuck states/bugs across runs.
- **Push / Kill / Leave-Alone Notes (§6.16):** sort creator review notes into Push (make stronger), Kill (remove), and Leave alone (do not touch); change only Push and Kill items, then compare old and new side by side and restore any part where the old version wins ([CROSS_ENGINE §6.16](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#616-godot-road-generator-protonscatter-gdevelop-a-frame-and-renpy-plus-webcam-steering-and-push--kill--leave-alone-notes-vetted-december-28-2026)).
- **Gate Each Render Tier (§6.17):** do not move from Workbench layout to EEVEE look, or from EEVEE to Cycles finals, until the earlier frame is checked; verify every visual fix with an actual render ([CROSS_ENGINE §6.17](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#617-physika-offline-cloth-and-soft-body-bakes-and-the-3dworldbuilding-staged-blender-world-workflow-vetted-december-28-2026)).

## 4. Failure Modes & Trade-Offs
- **LLM self-grading bias:** cured by fresh-context independent review + frozen deterministic checks.
- **Dummy-renderer CI blind spot:** always verify real rendered screenshots before telling a creator "ready to test."

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_boot_broken`, `qr_playtest_ready`, `qr_review_independently`, `qr_after_failure` (Triggers B, C, E).
- **Detailed References:** [PRN_REVIEW_ROUTING.md](../PRN_REVIEW_ROUTING.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md) · [test_boot_integrity.luau](../../engines/roblox/templates/tests/test_boot_integrity.luau)
