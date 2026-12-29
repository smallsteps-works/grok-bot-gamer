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

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` or `failure_mode` node in `ontology/shards/`.

### Headless Roblox smoke tests that miss engine behavior or hit execution limits (`ch_roblox_headless_smoke_test`)
- **Symptom:** CI passes in Lune, but the published place fails, or an Open Cloud test times out, returns too much data, or gets HTTP 429.
- **Fix:** Keep economy and rules logic pure so Lune can test it. Use Open Cloud Luau Execution for DataModel checks, and explicitly require the modules under test because place scripts do not auto-run. Stay under the task limits and do not treat a task as a live physics simulation.
- **Concrete settings & micro-insights:**
  - Lune includes a Roblox-like scheduler and place-file APIs, and its README says running full Roblox games outside Roblox has only partial compatibility.
  - In an Open Cloud Luau Execution task, physics simulation does not run, and server and local scripts in the place do not automatically run. DataModel changes stay local to the task and are not persisted.
  - The task script may call DataStore APIs, which can touch live cloud data. Do not point smoke tests at production keys.
  - Scripts can be up to 4 MB and run for up to 5 minutes by default; a longer run terminates with an error. JSON return values must not exceed 4 MB.
  - print logs retain at most 450 KB, and older logs are discarded. Task information is retained for 24 hours.
  - At most ten incomplete tasks are allowed per place. Creating more returns HTTP 429.
  - Binary inputs are limited to 100 MiB and stay valid for 15 minutes. binaryOutputUri is valid for 15 minutes after completion.
  - A Game Server API Team Test server stays up until stopped or idle for 3 minutes, which is the better fit when several scripts must share one game state.
- **Trade-off:** Lune is fast and offline but cannot prove replication, physics, or client streaming. Open Cloud exercises the real DataModel but does not simulate physics or auto-run place scripts, and it can mutate live DataStores.
- **Sources:** [1](https://create.roblox.com/docs/cloud/reference/features/luau-execution) [2](https://github.com/lune-org/lune)

### Roblox error reports and analytics flooded by unique IDs (`ch_roblox_error_telemetry_cardinality`)
- **Symptom:** Important errors disappear from the dashboard, or analytics breakdowns collapse into Other.
- **Fix:** Log stable error text without user IDs, coordinates, or timestamps. Group related errors with anchored patterns. Use custom fields for variants instead of unique event names, and never put player names or user IDs in field values.
- **Concrete settings & micro-insights:**
  - Error Report tracks up to 500 unique errors and 500 unique warnings by count, plus the top 100 new errors per version. Counts reset every 6 hours.
  - Player 12345 failed to load and Player 67890 failed to load count as separate errors. Player failed to load consolidates them.
  - Custom grouping patterns cannot start with a wildcard such as .* or .+; they must start with a literal or anchor.
  - AnalyticsService global rate limit is 120 + 20 * CCU requests per minute. Limits reset daily.
  - Custom event names are capped at 100. Custom fields: at most 3. After 8,000 combined distinct custom-field values, extra values are grouped as Other.
  - Economy: 10 resource types. After 20 transaction types or 100 item SKUs, extras become Other. Funnels: 10 funnels, 100 steps each. Funnel progress expires after 180 days with no events.
  - Events remain visible for 90 days after the last data received.
  - Putting a player name in a custom field burns the 8,000-value cardinality quickly and is also a privacy smell.
- **Trade-off:** Stable grouped messages make dashboards usable but hide which player hit the bug unless a separate, access-controlled log keeps the identifier. More event names look specific but exhaust the 100-name cap.
- **Sources:** [1](https://create.roblox.com/docs/production/analytics/error-report) [2](https://create.roblox.com/docs/production/analytics/event-types) [3](https://create.roblox.com/docs/production/analytics/custom-events) [4](https://create.roblox.com/docs/production/analytics/funnel-events)

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_boot_broken`, `qr_playtest_ready`, `qr_review_independently`, `qr_after_failure` (Triggers B, C, E).
- **Detailed References:** [PRN_REVIEW_ROUTING.md](../PRN_REVIEW_ROUTING.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md) · [test_boot_integrity.luau](../../engines/roblox/templates/tests/test_boot_integrity.luau)
- **Challenge Nodes:** `ch_roblox_headless_smoke_test`, `ch_roblox_error_telemetry_cardinality` (look up with `scripts/qr.py --id` or `--neighbors`).
