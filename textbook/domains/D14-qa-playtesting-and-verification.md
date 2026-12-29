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

### Wave 3 challenge nodes (16)

Merged from the Wave 3 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Godot headless CI and agent checks pass with exit code 0 even though the project failed (`ch_godot_headless_ci_exit_zero`)
- **Symptom:** CI or an AI agent runs Godot headless, sees exit code 0, and reports success, but the scene never ran, a script failed to parse, or an add-on cannot load on an older Godot.
- **Fix:** Do not trust the exit code alone. Import the project first, scan logs for error tokens, require an expected success banner or check count, reject unknown command-line flags, and repeat the gate on the oldest Godot version the project claims to support.
- **Concrete settings & micro-insights:**
  - Measured on Godot 4.7.2 (Windows and Linux) and reproduced on 4.4.1, 4.5.2 and 4.6.3: --import on a project with a hard syntax error exits 0; on 4.5+ it prints nothing, while 4.4.1 prints SCRIPT ERROR and still exits 0.
  - A scene whose own script does not parse logs SCRIPT ERROR and then runs as a bare node, exiting 0.
  - A test harness that forgets to await a slow check prints PASS because the failing check never prints.
  - Passing --user-data-dir (Godot 4 has no such flag) gives empty output and the scene never runs; a healthy scene that prints nothing produces a byte-identical log, so 'no output' cannot be read as success.
  - Multiplayer: an RPC to a function without @rpc logs its error only in the sender's log; an RPC to a node path the receiver lacks logs only on the receiver; both processes exit 0. A client with no server gets connection_failed after about 31 s; a client whose server died hears about it after about 10 s.
  - --check-only --script fails every correct script that references an autoload, and also fails scripts using a class_name that has not been imported yet, so import once before any check.
  - godot --headless --editor --quit on a project whose add-on calls ResourceUID.uid_to_path() (static only from 4.5) exits 0 on 4.7.2 and also on 4.4.1, where every script of the add-on failed to load; only SCRIPT ERROR in the log shows it.
  - A --script tool that ignores unknown arguments turns a typo like --jso into exit 0 plus a human-readable report; read all arguments first, reject unknown ones with non-zero, and put machine-readable results on the last stdout line.
  - Fresh clone before the first import: ResourceLoader.get_resource_uid() returns empty even for scripts with a .uid file, so a reference checker reports no references for files referenced via preload("uid://...") - a wrong answer in the direction that gets files deleted. Fall back to the .uid sidecar or the uid= attribute.
  - GUT 9.7.1 does not compile on Godot 4.4-4.6; on 4.5 and 4.6 tests still run and GUT says 'All tests passed!' with exit 0 while two of its own scripts failed to load. gdUnit4 6.2.2 needs 4.5+, and on 4.4.1 both frameworks' CLIs hang until killed.
  - On 4.4.1, --debug prints GDScript warnings as ERROR: '<msg>' lines without file or line, and the missing_await warning does not fire on 4.4.1 or 4.5.2 even when enabled.
- **Trade-off:** Log-based gates catch silent failures but need version-specific token lists and can flag third-party add-on noise; exit-code-only gates are simple but pass broken builds.
- **Sources:** [1](https://forum.godotengine.org/t/things-that-exit-0-in-godot-4-headless-even-though-they-failed-measured-reproducible/145990)
- **Linked challenges:** `verifies` `proto_07_maker_checker`: Log-based gate strengthens the deterministic Tier 0 build check.; `pairs_with` `ch_godot_headless_ci_export`: Headless export has its own silent-failure modes (D04).; `pairs_with` `ch_godot_agent_scripted_playtest`: Agent playtest plans must not trust exit codes (D17, staged in Wave 3 stream-d).
- **Evidence prior:** measured postmortem or peer consensus, validity 0.86, novelty 0.82.

### GUT or GdUnit4 command-line runs pass when no test ran, or fail when every test passed (`ch_godot_test_framework_cli_traps`)
- **Symptom:** A CI job is green although the test folder path was wrong, or red although all tests passed.
- **Fix:** Run godot --headless --path . --import before tests. For GUT use -s addons/gut/gut_cmdln.gd -gdir=... -gexit and fail if the summary shows nothing was run. For GdUnit4 add --ignoreHeadlessMode, delete reports/ before the run, and require a non-empty reports/report_1/results.xml. Treat exit 101 as a leak to fix, not a flaky failure.
- **Concrete settings & micro-insights:**
  - Tested on Linux with Godot 4.7.2, GUT 9.7.1 and GdUnit4 6.2.3, locally and in a clean ubuntu:noble container without network.
  - Fresh clone without .godot/: GUT prints 'Some GUT class_names have not been imported' and exits 0; GdUnit4 fails to parse its CLI tool ('Could not find type "GdUnitTestCIRunner"') and exits 1.
  - GUT exits 0 when -gdir points at a missing folder ('Nothing was run'), and when the JUnit output folder does not exist (error 7, no report written).
  - GdUnit4 exit codes seen: 0 all passed or no tests found; 100 at least one failure; 101 all passed but a test leaked a node ('Detected 1 possible orphan nodes'); 103 headless without --ignoreHeadlessMode.
  - GdUnit4 warns that Godot does not deliver input events in headless mode, so tests that drive UI with simulated input do not work there.
  - GdUnit4 writes reports/report_N/results.xml with N increasing each run, so a later step expecting a fixed path can read a stale report.
  - In the container Godot printed 'libfontconfig.so.1: cannot open shared object file' and still ran every test; headless runs needed no extra packages.
- **Trade-off:** Extra report assertions make CI stricter and catch empty runs; they add a small script and must track framework output changes.
- **Sources:** [1](https://www.openredsoftware.com/blog/run-godot-unit-tests-command-line/)
- **Linked challenges:** `requires` `ch_godot_headless_ci_exit_zero`: Import-first and log checks are shared prerequisites.; `pairs_with` `ch_godot_orphan_node_leak`: Orphan reports from tests point at leaked nodes.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.7.

### Unity Test Framework runs crash or fail in CI for reasons outside the test code (`ch_unity_test_framework_ci_traps`)
- **Symptom:** PlayMode tests crash with exit code 139 on a Linux CI runner although EditMode tests pass, or a test fails with an unexpected domain reload error.
- **Fix:** Check whether the crash happens before test code executes (for example in IPrebuildSetup / BuildActionTaskBase). If the runner appends -enableCodeCoverage, disable coverage for PlayMode runs. When a test creates or changes scripts, yield RecompileScripts or WaitForDomainReload, and delete temporary files in [UnityTearDown], which runs even when the test fails.
- **Concrete settings & micro-insights:**
  - game-ci/unity-test-runner issue #301: PlayMode tests on Unity 6000.3.8f1 (ubuntu-latest, runner v4) crashed with SIGSEGV, exit code 139, during the IPrebuildSetup / BuildActionTaskBase phase before any test code ran; EditMode tests on the same project passed.
  - The reporter later narrowed it to code coverage: the default Linux runner always appends -enableCodeCoverage, tracked separately as issue #302. Workaround used: run PlayMode tests locally in the editor and only EditMode tests in CI.
  - Unity Test Framework: a domain reload during a running test without yielding WaitForDomainReload or RecompileScripts fails the test with an unexpected domain reload error.
  - RecompileScripts does what WaitForDomainReload does plus AssetDatabase.Reload(); it needs Unity Test Framework 1.1.0 or later because it was internal before.
  - Cleanup belongs in TearDown or UnityTearDown so it runs even if the test fails; a leftover temporary script triggers another recompile.
- **Trade-off:** Disabling coverage or moving PlayMode tests to the editor restores signal but loses coverage data or CI automation; pinning runner versions avoids surprise flags.
- **Sources:** [1](https://www.gitmemories.com/game-ci/unity-test-runner/issues/301) [2](https://docs.unity3d.com/6000.3/Documentation/Manual/test-framework/course/domain-reload.html)
- **Linked challenges:** `pairs_with` `ch_hot_reload_state_pitfalls`: Reload-related stale state (D04).; `pairs_with` `ch_unity_mcp_domain_reload_retry`: Domain reload also drops Unity MCP calls (D17, staged).
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.66.

### Bug reports cannot be reproduced, or replay files diverge from the recorded run (`ch_deterministic_replay_bug_reports`)
- **Symptom:** A tester reports 'it crashed sometime on the third floor', nobody can reproduce it, or a replay recorded in normal play diverges when played back headless.
- **Fix:** Make the engine deterministic by construction: injected seeded RNG, no I/O, no globals, no wall clock in simulation. Quantize input into an immutable integer command before the live simulation uses it, record exactly that command once per simulation tick, and store seed, format version, simulation version and a final state hash. Re-simulate reports headless and add confirmed ones to the regression suite.
- **Concrete settings & micro-insights:**
  - A replay is the content pack, pack version, seed and an ordered list of [verb, arguments] steps; a replay that will not re-simulate should fail loudly and name the step, which usually means it came from a different build.
  - Enforce determinism with architecture tests that fail the build: engine never imports UI, never uses the random module directly, never does file I/O, never reads the clock; even the run-record builder must receive its timestamp from the app layer because one time.time() breaks byte-identical records.
  - Recording as a side effect of the session methods that make a move (a decorator) avoids a parallel logging path that can drift from gameplay.
  - Quantize once before the live simulation consumes the command. Doom's G_WriteDemoTiccmd wrote the 4-byte tic, moved the pointer back and decoded it with G_ReadDemoTiccmd so the recorder ran on the same quantized turn; without it the recorder turned by 640 units while playback turned by 512.
  - Record inside the fixed-step loop: at 144 Hz a frame runs zero or one step, at 30 Hz two, but the file gets exactly one command per tick. Clear pressed edges after each step so a press in a two-step frame belongs to the first step only.
  - Doom v1.9 demo: 13-byte header then 4 bytes per player per tic; a ten-minute single-player demo at 35 tics/s is about 84 KB. Run-length encoding: a minute of scripted play changing input every ten ticks encoded to 1,836 bytes.
  - Store the final state hash so playback proves it reproduced the game; checkpoint hashes every 60 ticks report the first second of divergence.
  - Presentation consuming the game RNG breaks replays: if hit sparks draw from world.rng only when a window exists, a replay recorded with rendering and played back headless diverges at the first spark.
  - Other divergence sources: systems reading mouse position or key state directly, a difficulty option changed mid-run that is not a command, timestamps by elapsed time instead of ticks, and off-by-one application of the command for tick n on tick n+1.
  - Validate replay files before trusting them (magic, format version, truncated body, decoded count equals header ticks); they arrive attached to bug reports.
  - Command logs are a record of what someone did, so treat them as a privacy surface before collecting them.
  - Snapshot replays for non-deterministic engines are bigger: 50 entities x 20 bytes x 20 snapshots/s is about 1.2 MB per minute before compression.
- **Trade-off:** Determinism costs architecture up front and is hard to retrofit; real-time networked or wall-clock mechanics must sit outside the deterministic boundary. In return every confirmed bug becomes a permanent regression test.
- **Sources:** [1](https://www.k5n.us/2026/09/11/deterministic-replay-bug-reports-regression-tests/) [2](https://kindatechnical.com/game-development/replay-systems-and-input-recording)
- **Linked challenges:** `requires` `ch_cross_platform_determinism`: Replay needs cross-platform determinism (D05).; `pairs_with` `ch_fixed_timestep_input`: Commands belong to fixed ticks (D05).; `verifies` `proto_09_codebase_gardening`: Each confirmed report becomes a permanent check.; `pairs_with` `fm_fixed_timestep_input_loss`: D05 fixed-step input edges must be recorded per tick.; `pairs_with` `ch_server_authoritative_validation`: UNTESTED HYPOTHESIS: a deterministic server re-simulating submitted seed+command logs could verify leaderboard runs or flag impossible outcomes; privacy of command logs must be assessed.; `pairs_with` `ch_web_agent_deterministic_replay_notes`: Agent replay of creator notes (D17, staged).
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.78.

### Old replays or demos play to the end but show a different game after a balance or rules change (`ch_replay_version_silent_divergence`)
- **Symptom:** A replay recorded before an update runs without error on the new build, but characters walk into walls or outcomes differ.
- **Fix:** Put SIM_VERSION in the replay header and refuse playback on mismatch. Bump it whenever tuning values, system order, collision code or the RNG change, and fold a hash of content/balance files into the version check. Keep old compatibility modes only if archived replays must stay playable.
- **Concrete settings & micro-insights:**
  - Example: slime speed changed from 40 to 42 px/s without a version bump; the old replay decodes and plays to the end, just as a different game.
  - Balance edits in data files change the simulation without touching code, so include a content hash in the version check.
  - Doom demos recorded with one executable version desync on another; source ports such as PrBoom+ and DSDA-Doom offer -complevel compatibility levels that emulate older executable behavior.
  - Seeking backwards in an input replay requires re-simulating from the start; viewers keep a full snapshot every few hundred ticks and simulate forward from the nearest one.
- **Trade-off:** Refusing old replays is honest and cheap; keeping compatibility levels preserves history at ongoing maintenance cost.
- **Sources:** [1](https://kindatechnical.com/game-development/replay-systems-and-input-recording)
- **Linked challenges:** `requires` `ch_deterministic_replay_bug_reports`: Versioning is part of the replay format.; `pairs_with` `ch_save_schema_versioning`: Same versioning discipline for saves (D05).
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.62.

### Deterministic lockstep or replay runs desync and the cause is thousands of ticks in the past (`ch_desync_replay_divergence_tooling`)
- **Symptom:** Two clients or two replay runs disagree long after the real cause, and debugging by watching is slow.
- **Fix:** Compute a checksum of all mutable simulation state every tick (including RNG state and tick number) and compare; keep per-subsystem hashes (physics, units, economy, pathfinding, combat, RNG); log input hashes per tick. On divergence, replay on both machines and diff one-line-per-variable dumps; investigate the first subsystem that diverged, not the most visibly broken one.
- **Concrete settings & micro-insights:**
  - A CRC32 or XOR/FNV-style hash is enough; it must cover positions, health, resources, cooldowns, RNG state and tick number.
  - If input hashes match but state hashes diverge, the bug is in the simulation; if input hashes diverge, it is delivery (dropped, reordered, wrong tick).
  - Common causes: floating-point differences (fmadd substitution under fast-math), uninitialized fields, hash map/set iteration order, pointer-based sort order, wall clock, locale-dependent strings, thread scheduling.
  - Mitigations: fixed-point math, or -fno-fast-math / /fp:strict, avoid implicit double promotion, flush denormals to zero, explicit initialization, ordered collections, sort by entity ID, single-threaded simulation.
  - A physics divergence can cascade into combat several ticks later; trace back to the first diverging subsystem.
  - Run a CI job that replays recorded sessions on multiple platforms and compares checksums every commit.
- **Trade-off:** Checksums and dump tooling cost CPU and engineering time, but without them desyncs found weeks later are far harder to isolate.
- **Sources:** [1](https://bugnet.io/blog/how-to-debug-desync-in-deterministic-lockstep-games)
- **Linked challenges:** `pairs_with` `ch_rollback_determinism`: Rollback desync causes (D12).; `pairs_with` `ch_cross_platform_determinism`: Cross-platform determinism (D05).; `pairs_with` `ch_deterministic_replay_bug_reports`: Replay infrastructure is shared.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.55.

### Random or adversarial input sequences reach states no scripted test covers (`ch_replay_input_fuzzing_invariants`)
- **Symptom:** Scripted tests pass, but unusual input sequences produce invalid state, out-of-bounds positions or crashes.
- **Fix:** Encode per-tick input compactly (for example a bitmask byte), make the step a pure function, and run property checks after every tick on random traces. Save failing traces as replay files and add them to regression once fixed.
- **Concrete settings & micro-insights:**
  - arcade (Luam, MIT): each tick maps (state, input_mask_u8) to the next state; one minute of 60 Hz play records as 3,600 bytes, and arc check fuzzes random input traces with property laws to catch NaN coordinates, out-of-bounds physics or invariant violations headlessly.
  - The same deterministic core runs on a headless surface that produces deterministic PNG/WAV snapshots, so visual output can be compared exactly.
  - Human testers explore differently from fuzzers: deterministic replay lets player-found seeds and fuzz-found seeds share one verifier.
  - EA SEED: scripted test bots must keep working throughout development before the game is stable; existing scripted automated tests needed under 100 microseconds for decision making, which bounded ML inference time, and models were limited to roughly 10^3-10^6 parameters.
  - EA SEED lesson: complement scripted automation with learned agents rather than replacing it, and branch from the most stable game version while training because production code keeps changing.
- **Trade-off:** Fuzzing finds invariant breaks cheaply but not design or feel problems; learned agents explore more but need retraining as the game changes.
- **Sources:** [1](https://bensiv.codeberg.page/arcade-23-deterministic-60hz-cassettes/) [2](https://arxiv.org/html/2307.11105v1) [3](https://www.k5n.us/2026/09/11/deterministic-replay-bug-reports-regression-tests/)
- **Linked challenges:** `requires` `ch_deterministic_replay_bug_reports`: Fuzz traces are replays.; `pairs_with` `ch_roblox_remote_nan_payload`: NaN inputs also bypass checks in networked games (D12).; `pairs_with` `ch_save_migration_fixture_testing`: UNTESTED HYPOTHESIS: fuzz random save mutations and old-fixture loads to find migration crashes automatically.
- **Evidence prior:** early experimental, validity 0.52, novelty 0.74.

### Game memory grows over long sessions or repeated scene transitions until it stutters or crashes (`ch_soak_test_memory_leaks`)
- **Symptom:** The game runs fine for 20 minutes, then slows and eventually crashes with out-of-memory after hours, or memory is higher each time the same level is reloaded.
- **Fix:** Schedule at least one 60-90 minute stability session per build with a memory overlay or OS monitor, record memory every 15 minutes with the scene name, and repeat scene transitions (load level, return to hub, reload) about five times. Linear growth means a leak; report the readings and transition sequence.
- **Concrete settings & micro-insights:**
  - Leaks of a few MB per minute are invisible in 15-30 minute sessions: 800 MB to 850 MB looks fine, but four hours can reach about 2.5 GB.
  - Scene transitions are the most common leak trigger; a tester who stays in one level never triggers textures not freed from the previous scene.
  - Common sources: unreleased textures after transitions, signal/event listeners not disconnected on destroy, audio streams still allocating after their parent is freed, and object pools that grow but never shrink.
  - Targeted checks: spawn many particles, let them finish, and confirm memory returns to baseline; loop a sound effect for five minutes and check growth.
  - Roblox server crashes chart separates out-of-memory crashes (creator-fixable) from platform crashes (engine-level); on OOM the engine captures a compact JSON DataModel snapshot, and the treemap shows which services or assets dominated. A snapshot from a server that crashed within minutes of startup suggests an acute spike during initialization; the docs' example found ParticleEmitter making up 50% of a Clouds node from assets cloned at startup and never destroyed.
- **Trade-off:** Soak sessions cost tester time and need stable measurement conditions; automated repeated-transition loops are cheaper but cover fewer paths.
- **Sources:** [1](https://bugnet.io/blog/how-to-catch-memory-leaks-during-qa-testing) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/analytics/crashes.md)
- **Linked challenges:** `pairs_with` `ch_roblox_mobile_memory_oom`: Roblox mobile OOM crashes (D13).; `pairs_with` `ch_addressables_bundle_refcount_soak`: Bundle-level retention hides leaks in Unity.; `pairs_with` `ch_godot_orphan_node_leak`: Orphan nodes are one leak source.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.55.

### Godot reports orphan (stray) nodes or leaks memory after scene changes (`ch_godot_orphan_node_leak`)
- **Symptom:** Console prints 'Stray Node' entries, sometimes with no name or path, and memory grows after changing scenes.
- **Fix:** Enable Debug > Monitors > Object > Orphan Nodes or call print_orphan_nodes(). Find nodes removed without queue_free, and check helper classes: if a utility class says extends Node but is created with .new() and never added, every instance is an orphan. Change it to extends RefCounted.
- **Concrete settings & micro-insights:**
  - Godot 4.4.1 case: a DataUtil helper left over from being an autoload still said extends Node; every DataUtil.new() created an orphan after scene changes, printed as 'Stray Node: (Type: Node)' with no name or path. Removing extends Node fixed it.
  - A class with no extends defaults to RefCounted, which is freed automatically when unused; nodes must be freed manually if not in the tree.
  - Calling print_orphan_nodes() inside a custom change-scene method catches new orphans early.
  - GdUnit4 exits 101 when tests pass but leaked nodes are detected; issue GD-890 reported orphan counts differing between GUI and CLI runs and being intermittent, and was closed as not reproducible, so re-run CLI leak checks more than once before trusting a zero.
- **Trade-off:** Switching helpers to RefCounted avoids orphans but loses Node features such as signals tied to tree lifetime unless reimplemented.
- **Sources:** [1](https://simondalvai.org/blog/godot-orphan-nodes/) [2](https://www.openredsoftware.com/blog/run-godot-unit-tests-command-line/) [3](https://www.gitmemories.com/godot-gdunit-labs/gdUnit4/issues/890)
- **Linked challenges:** `pairs_with` `ch_soak_test_memory_leaks`: Orphans show up as growth in soak tests.; `pairs_with` `ch_roblox_streamout_cleanup_leak`: Similar cleanup-lifetime leak in Roblox streaming (D13).
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.6.

### Unity Addressables memory does not drop after assets are released (`ch_addressables_bundle_refcount_soak`)
- **Symptom:** Memory keeps rising across level changes even though every loaded Addressable was released.
- **Fix:** Mirror every load with a release, then check bundle reference counts in the Addressables Event Viewer. Group assets that are used and released together into the same bundle, and avoid releasing the last asset of a shared bundle right before loading another asset from it (asset churn).
- **Concrete settings & micro-insights:**
  - When an Addressable's ref count returns to zero it is eligible to be unloaded, but its memory is not freed until the AssetBundle it belongs to is unloaded.
  - You can load part of a bundle but cannot partially unload it; Resources.UnloadUnusedAssets can unload released assets but is slow and can cause hitches, so call it only on loading screens.
  - The profiler graph reflects Addressables ref counts, not what memory actually holds.
  - Asset churn: releasing boat unloads shared texture cammo, then loading plane immediately reloads cammo.
  - Loaded bundles carry internal overhead (serialized file buffers, TypeTrees, table of contents, preload table); fewer large bundles reduce total overhead, more small bundles reduce peak memory because they unload more easily.
- **Trade-off:** Small bundles unload precisely but add per-bundle overhead and load operations; large bundles save overhead but pin memory.
- **Sources:** [1](https://docs.unity3d.com/Packages/com.unity.addressables%401.18/manual/MemoryManagement.html)
- **Linked challenges:** `pairs_with` `ch_unity_stripping_and_duplicate_assets`: Bundle dependency duplication (D04).; `pairs_with` `ch_soak_test_memory_leaks`: Soak tests reveal retained bundles.; `pairs_with` `ch_threejs_dispose_gpu_memory`: GPU resource lifetime across scenes (D05).
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.58.

### iOS game is killed at launch or while unresponsive with termination code 0x8badf00d (`ch_ios_watchdog_launch_termination`)
- **Symptom:** The game closes on launch on some devices, especially slower or cold devices, with no normal crash stack; App Review may report a crash on launch.
- **Fix:** Read Termination Reason (Namespace SPRINGBOARD, Code 0x8badf00d) and Termination Description. Move synchronous networking, large JSON/model parsing, synchronous data migration and heavy analysis off the main thread, and show the first frame before loading heavy content.
- **Concrete settings & micro-insights:**
  - Watchdog terminations use code 0x8badf00d ('ate bad food') with Exception Type EXC_CRASH (SIGKILL).
  - scene-create in the Termination Description means the app did not render its first UI frame within the allowed wall-clock time; scene-update means the main thread was too busy to update the UI. Apple's example exhausted a wall-clock allowance of 19.97 seconds.
  - Elapsed application CPU time near the high end means the app was doing heavy work across its threads; near zero means it was mostly idle waiting on system resources such as the network.
  - Common main-thread blockers: synchronous networking, processing large JSON or 3D models, synchronous lightweight migration of a large Core Data store, Vision analysis requests.
  - Main-thread backtraces can show the blocking call, for example semaphore_wait_trap under a synchronous network wait.
- **Trade-off:** Deferring loading improves launch reliability but needs loading screens and asynchronous asset pipelines.
- **Sources:** [1](https://developer.apple.com/documentation/xcode/addressing-watchdog-terminations)
- **Linked challenges:** `fails_via` `fm_mobile_review_rejection`: Launch kills surface as review crashes.; `pairs_with` `ch_mobile_asset_delivery`: Large content should load after first frame (D16).
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### Crash reports show only hexadecimal addresses, missing function names or wrong line numbers (`ch_crash_symbolication_build_uuid`)
- **Symptom:** Store or crash-service reports list addresses or module names without functions, or line numbers point at the wrong code.
- **Fix:** Keep the Xcode archive/dSYM, PDB or native symbols for every released build. Match by UUID/GUID: read the build UUID from the crash report's binary images, find the dSYM with mdfind "com_apple_xcode_dsym_uuids == <UUID>", and confirm with dwarfdump --uuid. On Android set ndk.debugSymbolLevel to SYMBOL_TABLE or FULL. In Unity IL2CPP enable file and line information for managed stack traces.
- **Concrete settings & micro-insights:**
  - Apple: a binary and its .dSYM are compatible only when their build UUIDs match; if the Xcode archive for the crashed version is gone, that version's addresses cannot be symbolicated.
  - Crash reports must have the .crash or .ips extension for Xcode to symbolicate them; rename otherwise. Missing OS framework symbols need the device symbols for that OS version.
  - The build UUID in the binary images list is lowercase without dashes; convert to uppercase 36-character form before searching.
  - Android release builds strip native symbol tables by default. AGP 4.1+: android.buildTypes.release.ndk.debugSymbolLevel = SYMBOL_TABLE gives function names, FULL adds files and line numbers; the native debug symbols file is limited to 1.6 GB, so fall back to SYMBOL_TABLE if too large. AAB embeds the symbols; APK builds need manual upload of native-debug-symbols.zip.
  - If dependencies ship pre-stripped native libraries, the build log says 'Unable to extract native debug metadata from ... because the native debug metadata has already been stripped.'
  - BugSplat matches symbols by GUID that must match exactly; symbols from a different build, or modified by code signing or anti-cheat, cannot produce names or lines, and anti-cheat executables need extra configuration.
  - Unity IL2CPP Release/Master may omit inlined managed methods; setting IL2CPP Stacktrace Information to Method Name, File Name, and Line Number includes all managed frames with C# line numbers when the managed .pdb exists, at slightly higher build time and size. Script debugging also gives lines but costs size and performance.
  - Steam Error Reporting is nearing end of life and only supports Windows 32-bit apps; it uploads minidumps after 10 similar exceptions, and build IDs above 10,000,000 make error reporting fail.
- **Trade-off:** Full symbols give line numbers but increase symbol storage; SYMBOL_TABLE is smaller but lacks files and lines.
- **Sources:** [1](https://developer.apple.com/documentation/xcode/locating-a-missing-debug-symbol-file) [2](https://developer.apple.com/documentation/xcode/adding-identifiable-symbol-names-to-a-crash-report) [3](https://developer.android.com/build/include-native-symbols) [4](https://docs.bugsplat.com/education/faq/why-are-crashes-missing-symbols-function-names-and-or-line-numbers) [5](https://docs.unity3d.com/6000.6/Documentation/Manual/il2cpp-managed-stack-traces.html) [6](https://partner.steamgames.com/documentation/error_reporting)
- **Linked challenges:** `requires` `proto_04_immutable_builds`: Versioned builds make symbol archives traceable.; `pairs_with` `ch_roblox_error_telemetry_cardinality`: Grouping crash/error telemetry (D14).; `pairs_with` `ch_deterministic_replay_bug_reports`: UNTESTED HYPOTHESIS: attach the replay seed/command log to crash reports so symbolicated crashes also carry an exact reproduction.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.64.

### Android game loses Play visibility because crash or ANR rates cross bad-behavior thresholds, often on specific devices (`ch_android_vitals_device_crash_anr`)
- **Symptom:** Store visibility drops, or a warning appears on the listing, after a release or on certain phones.
- **Fix:** Track user-perceived crash rate and user-perceived ANR rate in Android vitals overall and per device model, upload symbols so stacks are readable, and fix device-specific crashes (GPU driver, page size, memory) before they cross thresholds.
- **Concrete settings & micro-insights:**
  - User-perceived crash rate bad behavior thresholds: overall at least 1.09% of daily active users, per device model at least 8%.
  - User-perceived ANR rate thresholds: overall at least 0.47% of daily active users, per device model at least 8%. Only 'Input dispatching timed out' ANRs currently count as user-perceived.
  - Exceeding the overall threshold likely reduces discoverability on all devices; exceeding a per-device threshold likely reduces it on those devices and may show a warning on the store listing.
  - A daily active user is counted per device per day, so one user on two devices counts twice.
  - Android vitals reports native crashes; without uploaded native symbols the stacks lack class and function names.
- **Trade-off:** Per-device monitoring finds narrow failures early but needs enough users per model to be meaningful.
- **Sources:** [1](https://developer.android.com/google/play/vitals/crash) [2](https://developer.android.com/google/play/vitals/anr) [3](https://developer.android.com/build/include-native-symbols)
- **Linked challenges:** `pairs_with` `ch_crash_symbolication_build_uuid`: Readable stacks speed device-specific fixes.; `pairs_with` `ch_android_16kb_page_size`: Page-size incompatibility is a device-specific crash source.; `pairs_with` `ch_android_vulkan_fallback`: Device GPU API choice affects crashes (D13).; `pairs_with` `ch_mobile_thermal_budget`: D13 long-session degradation on mobile.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.62.

### Android game with native libraries fails to load or crashes on 16 KB page-size devices, or updates are blocked (`ch_android_16kb_page_size`)
- **Symptom:** Play Console shows a 16 KB compatibility warning, or the game crashes at startup on newer devices.
- **Fix:** Rebuild native libraries with 16 KB ELF alignment, update SDKs that ship native code, and verify with APK Analyzer, check_elf_alignment.sh, or zipalign -v -c -P 16 4. Test on a 16 KB emulator image.
- **Concrete settings & micro-insights:**
  - Requirement: all apps targeting Android 15 (API level 35) and higher must support 16 KB page sizes on 64-bit devices; starting February 1, 2027, updates that do not support 16 KB cannot be released.
  - Aligned LOAD segments show align 2**14 in readelf output.
  - check_elf_alignment.sh prints ALIGNED or UNALIGNED for arm64-v8a (and x86_64) shared libraries.
  - Google reports measured benefits on 16 KB devices: app launch under memory pressure 3.16% lower on average, launch power draw 4.56% lower.
- **Trade-off:** Rebuilding native code and updating SDKs takes effort, but non-compliant updates will be blocked.
- **Sources:** [1](https://developer.android.com/guide/practices/page-sizes)
- **Linked challenges:** `constrains` `ch_play_target_api_billing_deadlines`: Target API 36 updates also need 16 KB support.; `pairs_with` `ch_android_vitals_device_crash_anr`: Startup crashes on new devices hurt vitals.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### iPhone game crashes or lays out wrongly on iPad, Apple silicon Mac or Vision Pro during review (`ch_ios_compat_mode_review_devices`)
- **Symptom:** Review rejects the build for a crash or broken UI on a device the developer did not intend to support.
- **Fix:** Test on each device where the app can run, including iPad compatibility mode, and use TestFlight external testers with varied devices. Do not assume removing iPad as a supported destination stops iPad installs.
- **Concrete settings & micro-insights:**
  - Apps designed for iPhone can run on iPad in compatibility mode if they do not depend on iPhone-only capabilities.
  - Compatible iPhone and iPad apps can run unmodified on Apple silicon Macs and on Apple Vision Pro.
  - Adding or removing iPad as a supported destination in Xcode does not change an iPhone app's availability on iPad.
  - TestFlight allows up to 100 internal testers and up to 10,000 external testers; the first build added to an external group goes to App Review.
- **Trade-off:** Supporting compatibility modes widens reach but adds device-matrix testing.
- **Sources:** [1](https://developer.apple.com/help/app-review/before-submitting-for-review/test-compatible-devices/)
- **Linked challenges:** `fails_via` `fm_mobile_review_rejection`: Compatibility crashes become 2.1 rejections.; `pairs_with` `ch_ios_review_preflight`: iOS review preflight (D16).
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.64.

### Quest build fails functional VRCs: crash on launch, no pause on headset removal, stuck states, lost data, or failure for secondary users (`ch_quest_functional_vrc_failures`)
- **Symptom:** A Quest submission is rejected for functional VRC failures even though it runs in the editor.
- **Fix:** Test on the headset: cold launch, remove and put on the headset, open the Universal Menu, play as a second entitled user on the same device, and interrupt saves. Pause single-player apps on system pause, and verify save integrity.
- **Concrete settings & micro-insights:**
  - VRC.Quest.Functional.1 (required): app must install and run without crashes, freezes, or extended unresponsive states.
  - VRC.Quest.Functional.2 (required for VR): single player apps must pause when Horizon OS requests the app to pause.
  - VRC.Quest.Functional.3 (required): must not leave the user stuck at any point; Functional.4 (required): must not lose the user's data.
  - VRC.Quest.Functional.12 (required): apps must run correctly and with full functionality for multiple entitled users on the device.
  - VRC.Quest.Security.2 (required): request the minimum permissions and none unsupported. Security.1 entitlement check within 10 seconds of launch is marked recommended (+) on the requirements page, while the common-failures page lists it among commonly failed items.
  - Meta says performance (frame rate) and store asset VRCs are among the most commonly failed; required frame rate VRC.Quest.Performance.1 is 72 fps.
- **Trade-off:** Device-level functional testing takes headset time but catches failures the editor cannot show.
- **Sources:** [1](https://developers.meta.com/horizon/resources/publish-quest-req/) [2](https://developers.meta.com/vr/resources/publish-common-vrc-failures/)
- **Linked challenges:** `pairs_with` `ch_save_schema_versioning`: Quest save and cloud backup guidance (D05).; `pairs_with` `ch_vr_openxr_frame_loop`: D18 session lifecycle.; `pairs_with` `ch_openxr_session_stop_resume`: OpenXR pause/stop session handling (D18, staged).; `pairs_with` `ch_webxr_visibility_pause`: Headset removal pause behavior (D18, staged).
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### Wave 3 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Godot headless: exit code 0 does not prove success. Import first; fail on SCRIPT ERROR / ERROR / Parse Error in logs; require a success banner or executed-test count; reject unknown flags; run gates on the oldest supported Godot (4.4.1 differs from 4.5+).
- GUT exits 0 when not imported, when -gdir is wrong, or when the JUnit folder is missing. GdUnit4 needs --ignoreHeadlessMode (else exit 103); exit 101 means leaked nodes; exit 0 can mean no tests found, so require a non-empty results.xml.
- Unity PlayMode CI crash (exit 139) on 6000.3.8f1 was traced to the runner always appending -enableCodeCoverage. Unexpected domain reloads fail tests unless WaitForDomainReload/RecompileScripts is yielded.
- Replay = seed + one quantized command per tick + versions + hashes. Quantize before the live sim consumes input; presentation must not consume the gameplay RNG; bump SIM_VERSION (plus content hash) on any rules change.
- Desync: per-tick checksums, per-subsystem hashes, input hashes to separate delivery bugs, per-variable dump diffs.
- Soak: 60-90 minute sessions, memory every 15 minutes, repeat scene transitions ~5 times; Godot orphans from helper classes extending Node; Addressables frees memory per bundle, not per asset.
- iOS watchdog 0x8badf00d: scene-create vs scene-update; example allowance 19.97 s. Test iPad compatibility mode even if iPad is removed as a destination.
- Symbols: dSYM UUID must match; keep Xcode archives. Android ndk.debugSymbolLevel SYMBOL_TABLE/FULL, 1.6 GB limit. Unity IL2CPP line numbers via IL2CPP Stacktrace Information.
- Android vitals bad-behavior thresholds: user-perceived crash 1.09% overall / 8% per device; user-perceived ANR 0.47% overall / 8% per device.
- 16 KB page size: apps targeting API 35+ must support it; from Feb 1, 2027 non-compliant updates cannot be released.
- Quest functional VRCs: no crash/freeze, pause on system pause, never stuck, never lose data, works for multiple entitled users.

## Subdomain Synopses & Meta-Thoughts

Category-level synthesis written by the subdomain leads and domain stewards over the Wave 3 worker findings. Each synopsis explains the recurring mechanism behind a group of challenges; each meta-thought records the design principle or process lesson that follows. Hypotheses are labelled and remain untested until a playtest or field report confirms them.

### Headless runners and CI gates (Godot, Unity)

**Nodes:** `ch_godot_headless_ci_exit_zero`, `ch_godot_test_framework_cli_traps`, `ch_unity_test_framework_ci_traps`

Across Godot and Unity the recurring failure is a green result that proves nothing. Godot 4 exits 0 on syntax errors during import, unparsable scene scripts, unknown flags and broken add-ons; GUT exits 0 when its class names are not imported or the test folder is wrong; GdUnit4 exits 0 when it finds no tests. Unity's CI runner can crash natively before any test runs because of a default coverage flag. The pattern: exit codes and 'no errors printed' are weak oracles.

**Meta-thought:** Make every automated check prove that it ran: require an import step first, a success banner or executed-test count, a non-empty report, log-token scanning for SCRIPT ERROR/ERROR/Parse Error, and rejection of unknown flags. Add a version matrix that includes the oldest supported engine version, because a gate can pass on the tested version and hide total failure on another. Treat runner/engine crashes separately from test failures by checking whether any test output appeared. This matches Protocol 16 (question your own checks).

### Deterministic replay, desync diagnosis and fuzzing

**Nodes:** `ch_deterministic_replay_bug_reports`, `ch_replay_version_silent_divergence`, `ch_desync_replay_divergence_tooling`, `ch_replay_input_fuzzing_invariants`

Replay works only when the simulation is a pure function of seed plus one quantized command per tick. Divergence comes from small leaks of nondeterminism: presentation code drawing from the gameplay RNG, raw floats recorded differently from what the sim consumed, input read outside the command, wall-clock stamps, off-by-one tick application, and unbumped simulation versions after balance edits. Old replays do not fail loudly; they silently play a different game.

**Meta-thought:** Turn bug reports into regression tests by recording what the live game actually consumed, stamping format, simulation and content versions, and storing periodic state hashes so playback names the first divergent second. Enforce determinism with architecture tests that fail the build, because conventions decay. For lockstep, per-subsystem checksums plus per-variable dumps turn 'desync somewhere' into 'this field on this tick'. Compact input encodings make random-trace fuzzing cheap, and player-found and fuzz-found traces can share one verifier.

### Soak tests, leaks and resource lifetime

**Nodes:** `ch_soak_test_memory_leaks`, `ch_godot_orphan_node_leak`, `ch_addressables_bundle_refcount_soak`

Leaks hide in short sessions and show up across repeated scene transitions. Engines differ in what 'released' means: Godot nodes removed from the tree or never added stay alive as orphans (including helper classes that still extend Node), while Unity Addressables frees memory only when a whole AssetBundle reaches zero references, so releasing individual assets may not lower memory.

**Meta-thought:** Measure trends, not snapshots: record memory every 15 minutes with the scene name over 60-90 minute sessions, and repeat load-hub-reload cycles about five times. Pair memory trends with engine-specific lifetime counters (orphan count, bundle ref counts in the Event Viewer, Roblox OOM snapshot treemaps). Repeat leak checks, since at least one GdUnit4 report described intermittent orphan counts.

### Device-matrix crash traps and symbolication

**Nodes:** `ch_ios_watchdog_launch_termination`, `ch_crash_symbolication_build_uuid`, `ch_android_vitals_device_crash_anr`, `ch_android_16kb_page_size`, `ch_ios_compat_mode_review_devices`, `ch_quest_functional_vrc_failures`

Device-specific failures cluster around launch and lifecycle: iOS watchdog kills (0x8badf00d) when the first frame is late or the main thread blocks; iPhone apps running in iPad/Mac/Vision Pro compatibility modes; Android native libraries not aligned for 16 KB pages; Quest lifecycle events (system pause, headset removal, secondary entitled users). Crash evidence is only useful if symbols for that exact build were archived.

**Meta-thought:** Build a device matrix from where the app can actually run, not from intended targets, and include lifecycle events (launch, pause, resume, second user). Archive dSYMs/PDBs/native symbols per immutable build and verify UUID/GUID match. Watch per-device vitals: Android's per-device bad-behavior threshold is 8% versus 1.09% overall crash and 0.47% overall ANR, so one bad model can hurt visibility while averages look fine.

### Cross-domain links

Typed edges that connect this domain to other domains after the Wave 3 merge. Hypothesis links are untested.

- `ch_addressables_bundle_refcount_soak` (D14) **pairs_with** `ch_threejs_dispose_gpu_memory` (D05): GPU resource lifetime across scenes (D05).
- `ch_addressables_bundle_refcount_soak` (D14) **pairs_with** `ch_unity_stripping_and_duplicate_assets` (D04): Bundle dependency duplication (D04).
- `ch_android_16kb_page_size` (D14) **constrains** `ch_play_target_api_billing_deadlines` (D16): Target API 36 updates also need 16 KB support.
- `ch_android_vitals_device_crash_anr` (D14) **pairs_with** `ch_android_vulkan_fallback` (D13): Device GPU API choice affects crashes (D13).
- `ch_android_vitals_device_crash_anr` (D14) **pairs_with** `ch_mobile_thermal_budget` (D13): D13 long-session degradation on mobile.
- `ch_attack_phase_frame_data` (D06) **pairs_with** `ch_deterministic_replay_bug_reports` (D14): Hypothesis, untested: frame-counted combat should make replay bug reports reproducible if inputs are recorded per tick (D14).
- `ch_crash_symbolication_build_uuid` (D14) **requires** `proto_04_immutable_builds` (router): Versioned builds make symbol archives traceable.
- `ch_desync_replay_divergence_tooling` (D14) **pairs_with** `ch_cross_platform_determinism` (D05): Cross-platform determinism (D05).
- `ch_desync_replay_divergence_tooling` (D14) **pairs_with** `ch_rollback_determinism` (D12): Rollback desync causes (D12).
- `ch_deterministic_replay_bug_reports` (D14) **pairs_with** `ch_fixed_timestep_input` (D05): Commands belong to fixed ticks (D05).
- `ch_deterministic_replay_bug_reports` (D14) **pairs_with** `ch_server_authoritative_validation` (D15): UNTESTED HYPOTHESIS: a deterministic server re-simulating submitted seed+command logs could verify leaderboard runs or flag impossible outcomes; privacy of command logs must be assessed.
- `ch_deterministic_replay_bug_reports` (D14) **pairs_with** `ch_web_agent_deterministic_replay_notes` (D17): Agent replay of creator notes (D17, staged).
- `ch_deterministic_replay_bug_reports` (D14) **pairs_with** `fm_fixed_timestep_input_loss` (D05): D05 fixed-step input edges must be recorded per tick.
- `ch_deterministic_replay_bug_reports` (D14) **requires** `ch_cross_platform_determinism` (D05): Replay needs cross-platform determinism (D05).
- `ch_deterministic_replay_bug_reports` (D14) **verifies** `proto_09_codebase_gardening` (router): Each confirmed report becomes a permanent check.
- `ch_godot_headless_ci_exit_zero` (D14) **pairs_with** `ch_godot_agent_scripted_playtest` (D17): Agent playtest plans must not trust exit codes (D17, staged in Wave 3 stream-d).
- `ch_godot_headless_ci_exit_zero` (D14) **pairs_with** `ch_godot_headless_ci_export` (D04): Headless export has its own silent-failure modes (D04).
- `ch_godot_headless_ci_exit_zero` (D14) **verifies** `proto_07_maker_checker` (router): Log-based gate strengthens the deterministic Tier 0 build check.
- `ch_godot_orphan_node_leak` (D14) **pairs_with** `ch_roblox_streamout_cleanup_leak` (D13): Similar cleanup-lifetime leak in Roblox streaming (D13).
- `ch_ios_compat_mode_review_devices` (D14) **fails_via** `fm_mobile_review_rejection` (D16): Compatibility crashes become 2.1 rejections.
- `ch_ios_compat_mode_review_devices` (D14) **pairs_with** `ch_ios_review_preflight` (D16): iOS review preflight (D16).
- `ch_ios_watchdog_launch_termination` (D14) **fails_via** `fm_mobile_review_rejection` (D16): Launch kills surface as review crashes.
- `ch_ios_watchdog_launch_termination` (D14) **pairs_with** `ch_mobile_asset_delivery` (D16): Large content should load after first frame (D16).
- `ch_play_target_api_billing_deadlines` (D16) **requires** `ch_android_16kb_page_size` (D14): Targeting API 35+ also requires 16 KB support.
- `ch_quest_functional_vrc_failures` (D14) **pairs_with** `ch_openxr_session_stop_resume` (D18): OpenXR pause/stop session handling (D18, staged).
- `ch_quest_functional_vrc_failures` (D14) **pairs_with** `ch_save_schema_versioning` (D05): Quest save and cloud backup guidance (D05).
- `ch_quest_functional_vrc_failures` (D14) **pairs_with** `ch_vr_openxr_frame_loop` (D18): D18 session lifecycle.
- `ch_quest_functional_vrc_failures` (D14) **pairs_with** `ch_webxr_visibility_pause` (D18): Headset removal pause behavior (D18, staged).
- `ch_quest_privacy_policy_vrc` (D15) **pairs_with** `ch_quest_functional_vrc_failures` (D14): Other Quest review checks.
- `ch_quest_store_asset_vrc` (D16) **pairs_with** `ch_quest_functional_vrc_failures` (D14): Functional Quest checks (D14).
- `ch_replay_input_fuzzing_invariants` (D14) **pairs_with** `ch_roblox_remote_nan_payload` (D12): NaN inputs also bypass checks in networked games (D12).
- `ch_replay_input_fuzzing_invariants` (D14) **pairs_with** `ch_save_migration_fixture_testing` (D16): UNTESTED HYPOTHESIS: fuzz random save mutations and old-fixture loads to find migration crashes automatically.
- `ch_replay_version_silent_divergence` (D14) **pairs_with** `ch_save_schema_versioning` (D05): Same versioning discipline for saves (D05).
- `ch_roblox_headless_studio_mcp_limits` (D17) **pairs_with** `ch_roblox_headless_smoke_test` (D14): Headless Roblox testing limits.
- `ch_soak_test_memory_leaks` (D14) **pairs_with** `ch_roblox_mobile_memory_oom` (D13): Roblox mobile OOM crashes (D13).
- `ch_unity_test_framework_ci_traps` (D14) **pairs_with** `ch_hot_reload_state_pitfalls` (D04): Reload-related stale state (D04).
- `ch_unity_test_framework_ci_traps` (D14) **pairs_with** `ch_unity_mcp_domain_reload_retry` (D17): Domain reload also drops Unity MCP calls (D17, staged).

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_boot_broken`, `qr_playtest_ready`, `qr_review_independently`, `qr_after_failure` (Triggers B, C, E).
- **Detailed References:** [PRN_REVIEW_ROUTING.md](../PRN_REVIEW_ROUTING.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md) · [test_boot_integrity.luau](../../engines/roblox/templates/tests/test_boot_integrity.luau)
- **Challenge Nodes:** `ch_roblox_headless_smoke_test`, `ch_roblox_error_telemetry_cardinality`, `ch_godot_headless_ci_exit_zero`, `ch_godot_test_framework_cli_traps`, `ch_unity_test_framework_ci_traps`, `ch_deterministic_replay_bug_reports`, `ch_replay_version_silent_divergence`, `ch_desync_replay_divergence_tooling`, `ch_replay_input_fuzzing_invariants`, `ch_soak_test_memory_leaks`, `ch_godot_orphan_node_leak`, `ch_addressables_bundle_refcount_soak`, `ch_ios_watchdog_launch_termination`, `ch_crash_symbolication_build_uuid`, `ch_android_vitals_device_crash_anr`, `ch_android_16kb_page_size`, `ch_ios_compat_mode_review_devices`, `ch_quest_functional_vrc_failures` (look up with `scripts/qr.py --id` or `--neighbors`).
