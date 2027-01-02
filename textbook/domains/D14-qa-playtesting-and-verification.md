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

- **Independent verification:** whenever a separate agent rechecks another agent's work, follow [Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md).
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

### Wave 5 challenge nodes (35)

Merged from the Wave 5 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Luau circular require stops the server boot script and every later system silently waits (`ch_luau_circular_require_boot_failure`)
- **Symptom:** Two ModuleScripts require each other. Roblox raises 'Requested module was required recursively', and if that happens inside the server Main script, later setup such as creating remotes never runs, so client scripts wait forever.
- **Fix:** Keep the require graph acyclic in published Roblox games: move shared code into a third module, or pass the dependency in at startup. Detect cycles before play with a static require-graph check that prints the loop.
- **Concrete settings & micro-insights:**
  - Roblox creator-docs module guide: circular requires between module scripts result in a 'Requested module was required recursively' error.
  - The repo's own boot-integrity gate records a live bug where a circular require between RoundService and VictoryFinaleService killed the server Main script before remotes were created; lint and type checks did not catch it, so the gate runs first as Tier 0.
  - That gate builds the require graph from Rojo-style script.Parent paths and relative string requires, then reports each cycle as a path such as A -> B -> A. Dynamic or service-rooted requires are not resolved statically, so a cycle hidden behind a computed require can slip through.
  - require caches the returned object: later requires of the same ModuleScript on the same side of the client-server boundary return the same object, and client and server keep separate copies, so a cycle can reproduce on one side only.
- **Trade-off:** A static graph check is cheap and runs headless, but it cannot see requires built at runtime; a runtime smoke test still has to boot the place.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/module.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/globals/LuaGlobals.yaml)
- **Linked challenges:** `pairs_with` `res_test_boot_integrity`: The Tier 0 gate already checks circular requires.; `pairs_with` `ch_roblox_headless_smoke_test`: A boot smoke test catches cycles the static check cannot resolve.; `verifies` `ch_luau_cyclic_export_beta_limits`: Cycle rules change only if export-based cyclic requires ship.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.45.

### Export-based cyclic requires in Luau are limited to export modules and were still a Studio beta (`ch_luau_cyclic_export_beta_limits`)
- **Symptom:** A developer reads that Luau now supports cyclic requires and ships code that depends on it, but published Roblox games still error, or a cycle loads with missing fields.
- **Fix:** Treat cyclic requires as unsupported in published Roblox games until the feature is confirmed released there. If cycles are used in a standalone Luau runtime, make every module in the cycle use export and only touch the other module inside functions that run after loading.
- **Concrete settings & micro-insights:**
  - Luau recap of 2026-12-18: previously two modules that required each other produced an error; now, as long as every module in the cycle uses export, they can reference each other, provided cross-module accesses happen inside functions that run after loading rather than at the top level. It still recommends avoiding cycles.
  - The cyclic-require RFC describes the mechanism: on a cycle, require returns a placeholder table that is later populated, and a CyclicDependencyError metatable blocks reads and writes of an incomplete export with a clear message.
  - RFC edge case: if a module in the cycle returns a different value instead of its export table, the speculative placeholder is marked unusable (CyclicDependencyError metatable) and frozen.
  - A third-party Luau reference checked on 2026-12-06 listed Luau Modularity (export values and cyclic requires, DevForum topic 4988432) as an opt-in Studio beta with RolloutPercent 0, and said it must not be relied on in published games. That status can change; re-check before relying on it.
  - The same reference notes Luau 0.736 improved cyclic-require errors and let modules without a return join cyclic groups, and 0.737 removed the require-cycle length limit.
- **Trade-off:** Allowing cycles removes lazy-require workarounds, but a cycle still cannot be read at top level, and beta status means published games cannot depend on it.
- **Sources:** [1](https://luau.org/news/2026-12-18-luau-recap-language-2026/) [2](https://raw.githubusercontent.com/luau-lang/rfcs/master/docs/support-for-cyclic-requires.md) [3](https://raw.githubusercontent.com/MSayib/roblox-dev-skill/master/references/luau-fundamentals.md)
- **Linked challenges:** `constrains` `ch_luau_circular_require_boot_failure`: Until release, cycles still fail at boot.; `pairs_with` `ch_luau_cyclic_toplevel_access`: Top-level access is the remaining restriction.; `pairs_with` `ch_luau_embedder_cycle_placeholder`: Embedders must implement the placeholder handshake.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.72.

### Cyclic Luau modules fail when one reads the other at the top level while loading (`ch_luau_cyclic_toplevel_access`)
- **Symptom:** Two modules that require each other load, but one errors during startup because it reads a field of the other module while its own top-level code runs.
- **Fix:** Move cross-module reads in a cycle into functions that run after all modules finish loading, or break the cycle with a shared third module. Add a boot test that requires each module first, in different orders.
- **Concrete settings & micro-insights:**
  - Cyclic-require RFC: a module in a cycle can freely access imported symbols within function bodies, but not at the top level, because those symbols cannot be guaranteed to have been evaluated yet.
  - RFC: if two mutually recursive modules need access to one another at the top level, the code will fail to load.
  - RFC: classes are always defined at the top level and must be entirely defined within a single module, which makes cycles harder when classes are involved.
  - Because the placeholder is filled only after the other module finishes, which module loads first changes whether a top-level read sees a value; test both entry orders.
- **Trade-off:** Deferring reads into functions keeps the cycle working but hides initialization-order bugs until that function is first called.
- **Sources:** [1](https://raw.githubusercontent.com/luau-lang/rfcs/master/docs/support-for-cyclic-requires.md) [2](https://luau.org/news/2026-12-18-luau-recap-language-2026/)
- **Linked challenges:** `requires` `ch_luau_cyclic_export_beta_limits`: Only applies where cyclic requires are enabled.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.66.

### A Luau host that skips the placeholder handshake breaks cyclic requires even when the language supports them (`ch_luau_embedder_cycle_placeholder`)
- **Symptom:** Cyclic modules work in one Luau runtime but fail in another with 'attempt to index nil', because the host never created the placeholder export table.
- **Fix:** When running headless Luau tests outside Roblox, check the runtime version and whether its module loader implements the cyclic-require handshake. Keep cycles out of test code that must run on several runtimes.
- **Concrete settings & micro-insights:**
  - Lute issue 1274: Lute's file loader resumed each module with zero arguments, so the placeholder received through 'local Module = ...' was nil and the cycle failed with "B.luau:3: attempt to index nil with 'Value'". Tested on Lute v1.0.1-nightly.20260729 embedding Luau 0.731.
  - The same issue notes the protocol changed between versions: Luau 0.731 passed the require table as the first vararg, while Luau 0.732 has the host call luarequire_createplaceholder after loading a closure that uses exports, then resume with zero arguments. The two protocols must not be combined.
  - Luau's own CLI loader (ReplRequirer.cpp) creates the placeholder only when LuauCyclicRequireShortCircuit is on and the loaded chunk uses export.
  - The issue was still open in the mirror, and a maintainer said the design was changed so cycles are supported only with export syntax.
- **Trade-off:** Headless runtimes make fast CI possible, but loader differences mean a passing test in one runtime does not prove the same modules load in Roblox.
- **Sources:** [1](https://www.gitmemories.com/luau-lang/lute/issues/1274) [2](https://raw.githubusercontent.com/luau-lang/luau/master/CLI/src/ReplRequirer.cpp)
- **Linked challenges:** `pairs_with` `ch_roblox_headless_smoke_test`: Headless Luau runners differ from Roblox loading.; `requires` `ch_luau_cyclic_export_beta_limits`: Placeholder creation depends on export usage.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.78.

### Browser canvas screenshots differ across OS, hardware, power source and headless mode (`ch_playwright_screenshot_environment_drift`)
- **Symptom:** A visual smoke test of a browser game passes locally and fails in CI, or fails at random, because the rendered pixels differ from the baseline even though the game did not change.
- **Fix:** Generate baselines in the same environment that runs the tests, keep a separate baseline per browser and platform, and let the comparison wait until the frame is stable.
- **Concrete settings & micro-insights:**
  - Playwright docs warn that browser rendering can vary with host OS, version, settings, hardware, power source (battery vs power adapter), headless mode and other factors, and recommend running tests in the same environment where baselines were generated.
  - toHaveScreenshot takes screenshots until two consecutive screenshots match, then compares; this absorbs short animations but not a canvas that never settles, such as a running particle effect.
  - Snapshot names include the browser and platform, for example chromium-darwin, because screenshots differ between browsers and platforms due to rendering and fonts.
  - Hover effects can change a frame: the docs move the mouse to (-1, -1) before taking the screenshot.
- **Trade-off:** Pinning the environment (for example one container image) makes baselines stable but can hide rendering differences players see on other platforms.
- **Sources:** [1](https://playwright.dev/docs/test-snapshots)
- **Linked challenges:** `pairs_with` `tool_playwright_pygame_headless_qa`: Existing headless visual QA resource.; `pairs_with` `ch_playwright_screenshot_diff_tolerance`: Tolerance settings decide which pixel differences fail.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.55.

### Screenshot comparisons are too strict or too loose for animated game canvases (`ch_playwright_screenshot_diff_tolerance`)
- **Symptom:** Small anti-aliasing or timing differences fail a canvas screenshot test, or a loose tolerance lets a real visual bug through.
- **Fix:** Set the per-pixel color threshold and the allowed number of differing pixels deliberately, hide volatile overlays with a stylesheet, and keep tolerances tight enough to catch missing sprites.
- **Concrete settings & micro-insights:**
  - Playwright uses pixelmatch. threshold is the acceptable perceived color difference between the same pixel in two images, from 0 (strict) to 1 (lax), and defaults to 0.2.
  - maxDiffPixels is the acceptable number of differing pixels and is unset by default; the docs show examples such as maxDiffPixels 100 with threshold 0.1.
  - stylePath applies a stylesheet while taking the screenshot, for example hiding iframes, to filter dynamic elements.
  - Defaults can be shared in the Playwright config under expect.toHaveScreenshot, globally or per project.
- **Trade-off:** Raising tolerance reduces flakes but also reduces the chance of catching small HUD or sprite regressions.
- **Sources:** [1](https://playwright.dev/docs/test-snapshots) [2](https://playwright.dev/docs/api/class-snapshotassertions)
- **Linked challenges:** `pairs_with` `ch_playwright_screenshot_environment_drift`: Environment drift is the main source of small diffs.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.5.

### Headless Chromium canvas smoke tests capture a blank or black WebGL canvas (`ch_headless_chromium_webgl_swiftshader_optin`)
- **Symptom:** A browser game renders in a normal browser, but the headless screenshot in CI shows a black rectangle or empty canvas, and getContext('webgl') returns null or false.
- **Fix:** Opt in to software WebGL explicitly, choose the ANGLE backend deliberately, and make the smoke test assert that a WebGL context exists and report the renderer string before comparing screenshots.
- **Concrete settings & micro-insights:**
  - Chromium docs: automatic fallback to SwiftShader-backed WebGL is deprecated, and WebGL context creation will fail instead of falling back. Opt in with --enable-unsafe-swiftshader.
  - Chromium docs list --use-gl=angle --use-angle=swiftshader to use SwiftShader as the OpenGL ES driver, and --use-gl=angle --use-angle=swiftshader-webgl --enable-unsafe-swiftshader for the unsafe WebGL fallback.
  - Chromium issue 338414704, 'chrome --headless does not initialize webgl on MacOS arm64 v13 or v14': --headless --enable-gpu --screenshot showed getContext('webgl') as false, and adding --use-angle made it true.
  - Chromium issue 430336817: chrome-headless-shell on GPU-less macOS failed to create a WebGL context even with --use-angle --enable-unsafe-swiftshader after a regression from Chromium change 6488514. The report notes macos-13 and macos-14 'large' runners have no GPU while the 'xlarge' runners do.
  - A screenshot-service blog (Oct 2026) says Docker's default shared memory of 64 MB can crash the GPU process with BUS_ADRERR on WebGL framebuffers and suggests --shm-size=2gb, and claims a Three.js scene taking about 200 ms on a GPU took 8-24 seconds through SwiftShader. These figures are that vendor's claims, not independently measured.
- **Trade-off:** Software rendering makes CI independent of GPUs but is slower and can render slightly differently from real GPUs, which affects screenshot baselines.
- **Sources:** [1](https://raw.githubusercontent.com/chromium/chromium/main/docs/gpu/swiftshader.md) [2](https://issues.chromium.org/issues/338414704) [3](https://issues.chromium.org/430336817) [4](https://screenshotrun.com/blog/docker-headless-chrome-webgl-fix)
- **Linked challenges:** `pairs_with` `ch_headless_webgl_black_screenshot_buffer`: A working context can still screenshot black.; `pairs_with` `ch_webgl_context_lost_restore`: Blank canvases also come from lost contexts.; `pairs_with` `tool_playwright_pygame_headless_qa`: Headless renderers can miss GPU-specific failures.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### WebGL renders correctly but the automated screenshot is black because the drawing buffer was cleared (`ch_headless_webgl_black_screenshot_buffer`)
- **Symptom:** The game canvas looks right on screen, yet the screenshot taken by the test tool is black.
- **Fix:** Create the WebGL context with preserveDrawingBuffer: true for screenshot tests, or capture within the same frame after rendering. If the app code cannot change, the test can wrap getContext before the page loads.
- **Concrete settings & micro-insights:**
  - A screenshot-service blog explains that WebGL clears the drawing buffer after compositing each frame, so a later screenshot can capture a wiped buffer.
  - Its fix is application-level: new THREE.WebGLRenderer({ preserveDrawingBuffer: true }).
  - For apps it does not control, it injects a wrapper around HTMLCanvasElement.prototype.getContext before navigation to add preserveDrawingBuffer: true.
  - preserveDrawingBuffer can cost performance, so keep it to test builds.
- **Trade-off:** Preserving the buffer makes screenshots reliable but adds memory and copy cost during normal play.
- **Sources:** [1](https://screenshotrun.com/blog/docker-headless-chrome-webgl-fix)
- **Linked challenges:** `pairs_with` `ch_headless_chromium_webgl_swiftshader_optin`: Separate cause of black headless canvases.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.68.

### A bot that cannot find a target does not prove the target is unreachable (`ch_bot_playtest_fail_vs_inconclusive`)
- **Symptom:** An automated playtester fails to reach an item or area, and the report calls the level broken even though the bot simply did not explore everywhere.
- **Fix:** Record navigation coverage with every bot verdict. Report 'fail' only when the reachable graph was fully explored; otherwise report 'inconclusive' and rerun with a longer budget or better navigation.
- **Concrete settings & micro-insights:**
  - iv4XR paper (arXiv 2009.07015): if the agent cannot find entity x and all vertices in the navgraph are explored, x does not exist and the verdict is fail; if not all vertices (or at least all center vertices) are explored, the verdict is inconclusive.
  - For checking all entities of a type, the paper wants full vertex coverage, otherwise the verdict stays inconclusive even if every found entity is correct.
  - For checking that walls are solid, it wants coverage over all border edges.
  - Cheat spots where a player cannot be shot are often corners; the paper identifies candidate corners as border vertices whose outgoing border edges form an angle under, for example, 150 degrees.
- **Trade-off:** Requiring full coverage makes verdicts trustworthy but costs more test time on large maps.
- **Sources:** [1](https://arxiv.org/html/2009.07015)
- **Linked challenges:** `pairs_with` `ch_bot_playtest_teleport_invalid_verdict`: Coverage must come from real navigation.; `pairs_with` `ch_replay_input_fuzzing_invariants`: Fuzzing also needs explicit invariants and coverage.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.74.

### A test bot that teleports to its target can pass a level a player cannot reach (`ch_bot_playtest_teleport_invalid_verdict`)
- **Symptom:** An automated test moves the agent straight to a lever or checkpoint and reports success, although the lever is unreachable from the player's start.
- **Fix:** Make test agents obey player movement rules: no teleporting and no seeing through walls. Reach targets by navigation from the start position.
- **Concrete settings & micro-insights:**
  - iv4XR paper: teleporting to the levers might give an incorrect verdict, for example if one lever is unreachable from the player's starting location.
  - The paper says agent control and observation should follow the same constraints as human players: the agent cannot just teleport, nor see through a solid wall.
  - It notes that if the agent cannot navigate to a lever, it cannot test it either, so navigation quality limits test coverage.
- **Trade-off:** Teleporting is faster for setup, but it skips the reachability question the test is meant to answer.
- **Sources:** [1](https://arxiv.org/html/2009.07015)
- **Linked challenges:** `constrains` `ch_bot_playtest_fail_vs_inconclusive`: Verdicts assume human-like navigation.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.7.

### Difficulty checks by bots miss levels where luck beats skill (`ch_bot_balance_random_agent_chance`)
- **Symptom:** A level passes bot playtests, but players report it depends on luck, or a harder version scores better for a weak agent.
- **Fix:** Run trained agents at more than one skill level plus a random agent. If the random agent scores as well as or better than trained agents, flag the level as chance-driven.
- **Concrete settings & micro-insights:**
  - arXiv 2304.08699 used a play session of 180 seconds, had the agent play twice, and used the median of the two runs.
  - It compared novice and professional skill levels, with agent skill set by training time (novice trained with 100K steps), plus one random agent.
  - Rule from the paper: compare the random agent with trained agents; if the random agent performs better, the game has a balance problem.
  - In the Batkill case, median scores (bats killed minus hits taken) for version 1 were 78 and 59 for professional and novice humans, and -13 for the random agent; later versions changed these sharply.
  - The authors note reward design is heuristic and costly, and agents can play unlike humans, for example jumping and attacking constantly even after a penalty was added.
- **Trade-off:** Training agents per game version costs compute and tuning, and inhuman agent behavior can distort difficulty readings.
- **Sources:** [1](https://arxiv.org/html/2304.08699v1) [2](https://arxiv.org/abs/2304.08699)
- **Linked challenges:** `pairs_with` `ch_bot_playtest_fail_vs_inconclusive`: Balance bots also need coverage and repeat runs.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.76.

### A character running along flat tiles suddenly stops at a seam between tiles (`ch_tile_seam_ghost_collision_snag`)
- **Symptom:** While moving along a flat floor made of separate tile colliders, the player catches on the boundary between two tiles as if hitting a wall.
- **Fix:** Use chain or edge shapes with ghost vertices where the engine supports them, or disable the tiny seam contact for one frame in a presolve callback. Test by running along long flat tile rows at several speeds.
- **Concrete settings & micro-insights:**
  - Box2D collision docs: a polygon sliding along chained segments can hit an internal vertex (a ghost collision); chain segments carry ghost vertices to prevent this, and chains are one-sided.
  - Brian Semrau (Goober Dash, Winterpixel) describes overlap slop making a seam contact normal point against the player's motion and block them.
  - His presolve fix disables a contact when the normal opposes the player's velocity, the contact is face-face (pointCount > 1), and the contact area is smaller than 4.0 * b2_linearSlop; the comment says the threshold needs to be at least 2.0 * b2_linearSlop, doubled for safety.
  - He notes the fix targets axis-aligned rectangles and face-face contacts; point-face contacts may still ghost. Clipped corners or capsules avoid a full stop but can cause small hops, and chain shapes are hollow and harder to use with tilemaps.
- **Trade-off:** Disabling seam contacts for one frame is invisible at small overlap but can let a body sink slightly if the threshold is too large.
- **Sources:** [1](https://github.com/erincatto/box2d/blob/main/docs/collision.md) [2](https://briansemrau.github.io/dealing-with-ghost-collisions)
- **Linked challenges:** `pairs_with` `ch_mesh_internal_edge_ghosts`: Same internal-edge problem on 3D meshes.; `pairs_with` `ch_rigid_body_stability`: Contact stability affects snagging.; `pairs_with` `ch_godot_tile_corner_snag_tuning`: Godot tile snags have their own tuning.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.62.

### Godot CharacterBody2D halts on tilemap corners while running on flat ground (`ch_godot_tile_corner_snag_tuning`)
- **Symptom:** A Godot platformer player running across a TileMap suddenly stops at a tile corner.
- **Fix:** Try a capsule collider, adjust floor snapping and safe margin, and give move_and_slide enough slide iterations; retest on flat tile rows and slope transitions.
- **Concrete settings & micro-insights:**
  - Godot CharacterBody2D defaults: max_slides 4, safe_margin 0.08, floor_snap_length 1.0, floor_max_angle 0.7853982 radians (45 degrees).
  - A Bugnet troubleshooting article recommends a capsule instead of a rectangle, floor_snap_length 4.0 for 16 px tiles, safe_margin 0.001 and max_slides 6. These are practitioner suggestions, not engine defaults.
  - The same article says that if floor_snap_length is zero or too small, the body can leave the floor for a frame on slope transitions and change slide direction, which looks like a snag.
  - It also says complex corner contacts (floor + wall + adjacent seam) can use up the default 4 slide iterations.
- **Trade-off:** A smaller safe margin and longer snap reduce snags but can change how the body behaves on slopes and moving platforms.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_characterbody2d.rst) [2](https://bugnet.io/blog/fix-godot-character-body-2d-stuck-on-tile-corners)
- **Linked challenges:** `pairs_with` `ch_tile_seam_ghost_collision_snag`: Tile seams cause similar snags in Box2D.; `trades_off_against` `ch_godot_capsule_slope_corner_stall`: Capsules help tile seams but can stall on slope corners.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.5.

### Godot 4.7 CharacterBody2D with a capsule slows or stops going up slope corners (`ch_godot_capsule_slope_corner_stall`)
- **Symptom:** A capsule-shaped CharacterBody2D moves down slopes fine but stops or slows when going up where slope corners meet.
- **Fix:** If a capsule snags on slope corners, test a rectangle collision shape, or a shape with a separation ray for small step-ups. Include both uphill and downhill runs in movement tests.
- **Concrete settings & micro-insights:**
  - Godot forum topic 143924 (Godot 4.7): the reporter used a capsule and move_and_slide, and the problem happened only when moving up slopes.
  - The reporter later wrote that changing the collision shape to a rectangle solved the problem, and that the capsule corners seemed to hit the slope corners like a wall.
  - Another reply suggested a collision shape with a separation ray for small step-up situations.
  - This is one user's result; capsule advice for flat tile seams points the other way, so test the shape against the actual level geometry.
- **Trade-off:** Rectangles slide cleanly up some slope corners but catch on flat tile seams, so the best shape depends on the level.
- **Sources:** [1](https://forum.godotengine.org/t/characterbody2d-getting-stuck-going-over-corners-on-slopes/143924.json)
- **Linked challenges:** `trades_off_against` `ch_godot_tile_corner_snag_tuning`: Capsule vs rectangle depends on geometry.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.72.

### Godot CharacterBody2D with a circle shape keeps sliding around corners after velocity is set to zero (`ch_godot_circle_corner_drift_zero_velocity`)
- **Symptom:** In Godot 4.2.2 floating motion mode, a circle-shaped CharacterBody2D hits a corner and slowly slides along it in an unpredictable direction, even though velocity is (0, 0).
- **Fix:** Only call the move function when velocity is not zero, or handle corner contacts explicitly. Test circle colliders against rectangle and capsule corners.
- **Concrete settings & micro-insights:**
  - Godot forum topic 75939: with a circle CollisionShape2D, the body slid along rectangle corners or capsule ends until it stopped at a seemingly random point.
  - The reporter saw velocity stay (0, 0) while get_real_velocity() was not zero during the slide.
  - The reporter could not reproduce it with a square or capsule CollisionShape2D.
  - The reporter's final fix was to call move_and_collide() only if the velocity is not 0.
- **Trade-off:** Skipping movement at zero velocity avoids the drift but also skips collision resolution that might push the body out of overlap.
- **Sources:** [1](https://forum.godotengine.org/t/very-weird-sliding-behavior-when-characterbody2d-hits-a-corner/75939.json)
- **Linked challenges:** `pairs_with` `ch_godot_tile_corner_snag_tuning`: Collider shape changes corner behavior.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.74.

### Godot CharacterBody3D gets wedged in a corner between collision shapes and cannot move or jump (`ch_godot_characterbody3d_corner_wedge`)
- **Symptom:** In Godot 4.4, a CharacterBody3D jumps into the corner between collision shapes and becomes unable to move or jump out; while stuck, is_on_floor() is false.
- **Fix:** Reproduce in a small corner test scene. Try raising floor_max_angle and the safe margin, and consider a smaller capsule placed lower; retest with the physics engine the game ships.
- **Concrete settings & micro-insights:**
  - Godot forum topic 106332: safe_margin 0.04 made the stuck state rarer but did not remove it; widening the gap let the character drop down.
  - Switching to Jolt did not fix it for the reporter, and lowering gravity from 9.8 to 3.8 changed nothing.
  - The reporter said setting floor max angle to 60 degrees mostly solved it in the sandbox and a real project, and the real project also needed Collision Safe Margin raised from 0.001 m to 0.04 m.
  - The reporter also recommended a smaller collision capsule placed at the bottom to pass tight spaces.
  - Single-thread practitioner result; defaults differ, so treat the values as a starting point.
- **Trade-off:** A larger floor max angle lets the body treat steeper contacts as floor, which can also let it climb surfaces meant to be walls.
- **Sources:** [1](https://forum.godotengine.org/t/godot-3d-collision-and-physics-stuck-in-a-corner-bug/106332.json)
- **Linked challenges:** `pairs_with` `ch_character_skin_and_predictive_contacts`: Contact margins affect wedging.; `pairs_with` `ch_unity_character_controller_tuning`: Similar controller tuning in Unity.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.7.

### Reading Godot slide collisions after a signal can hit an out-of-bounds error, often on diagonal corner hits (`ch_godot_slide_collision_read_after_signal`)
- **Symptom:** Godot 4.4.1 logs 'Index p_bounce = 1 is out of bounds (motion_results.size() = 0)' while looping over get_slide_collision() results, mainly when moving diagonally into tile edges or outside corners.
- **Fix:** Do not trigger movement or scene changes from inside the slide-collision loop. Use Area2D triggers for enemy contact and room transitions, and defer transitions until after movement.
- **Concrete settings & micro-insights:**
  - Godot forum topic 128315: the error came from a loop over get_slide_collision_count() that emitted signals; a null check on the collision stopped the crash but the error remained.
  - One reply asked whether anything in the loop, such as a signal handler, could call move_and_slide() again.
  - Another reply noted collision.get_position() + velocity.normalized() is unreliable on corners when moving diagonally.
  - The suggested redesign used Area2D nodes with collision layers and masks for enemy contact and transition tiles instead of inspecting slide collisions.
  - The root cause was not confirmed in the thread.
- **Trade-off:** Area triggers add nodes and layer setup but separate detection from movement.
- **Sources:** [1](https://forum.godotengine.org/t/collision-error-only-when-going-diagonal/128315.json)
- **Linked challenges:** `pairs_with` `ch_godot_tile_corner_snag_tuning`: Diagonal corner contacts are a shared test case.
- **Evidence prior:** single practitioner report, validity 0.58, novelty 0.66.

### Saving during a cutscene reloads into gameplay because the cutscene progress was not saved (`ch_save_mid_cutscene_actionlist_lost`)
- **Symptom:** A player saves mid-cutscene or mid-conversation. On load the game returns to gameplay and the cutscene does not continue.
- **Fix:** Block manual saves during scripted sequences, or autosave only at clean points such as scene starts. If mid-sequence saves are required, save the running action index and restore scene state that the sequence does not track.
- **Concrete settings & micro-insights:**
  - Adventure Creator forum topic 16349 (Oct 2025): built-in menus and actions restrict saving during cutscenes because ActionList state and progress are not included in save data; reloading a mid-ActionList save enters gameplay mode and the ActionList does not continue.
  - The suggested simple route is autosave at predetermined points, and running needed logic on load through the scene's OnLoad cutscene or event system.
  - A custom Remember script can store the currently running action index and resume from it, but the author cautioned that scene state is not always reflected by ActionList state, for example a character told to move with 'Wait until finish?' unchecked.
- **Trade-off:** Blocking saves during cutscenes is simple and safe but frustrates players who want to save anytime.
- **Sources:** [1](https://adventurecreator.org/forum/discussion/16349/cutscenes-and-saving)
- **Linked challenges:** `pairs_with` `ch_free_save_transient_state`: Same rule: save only serializable, settled state.; `pairs_with` `ch_save_schema_versioning`: Saved sequence state must be versioned.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.7.

### A custom save handler never reports completion, leaving the game stuck in cutscene state (`ch_save_completion_callback_missing`)
- **Symptom:** After saving through a custom save handler, the cursor stays hidden and gameplay is blocked because the game remains in cutscene state.
- **Fix:** Make every custom save handler signal completion, success or failure, and test saving on each target platform, including console storage.
- **Concrete settings & micro-insights:**
  - Adventure Creator forum topic 11311 (April 2021): a custom Switch save handler did not call SaveSystem.OnFinishSaveRequest, so the Save action kept waiting and the game stayed in Cutscene state after saving.
  - The support reply said the Save action waits until the save-finished event fires, and advised checking that event with a debug log.
  - The report says the PC version worked, so the bug appeared only with the platform-specific handler.
- **Trade-off:** Platform-specific save handlers are needed for console storage rules but each one must repeat the completion contract.
- **Sources:** [1](https://adventurecreator.org/forum/discussion/11311/solved-game-stays-in-cutscene-state-after-save)
- **Linked challenges:** `pairs_with` `ch_save_mid_cutscene_actionlist_lost`: Cutscene state and saving interact.; `pairs_with` `ch_atomic_save_write_recovery`: Save completion must be known before trusting a write.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.64.

### A Roblox tool equipped when the player leaves is lost because only the Backpack was saved (`ch_roblox_equipped_tool_missing_on_save`)
- **Symptom:** Inventory saves correctly unless the player leaves while holding a tool; that tool is gone on the next join.
- **Fix:** Save the owned-tool list (for example StarterGear) rather than only Backpack children, or also scan the character for an equipped Tool. Test leaving while each tool is equipped.
- **Concrete settings & micro-insights:**
  - Scripting Helpers question 98217 (2020, archived): the save loop read Backpack children, and an equipped tool is no longer in the Backpack.
  - The accepted answer suggested saving StarterGear instead, and the asker confirmed that worked.
  - The posted script also checked part.IsA without calling it and inserted the Tool instance instead of its name, so equipped-tool handling had more than one bug.
  - Historical thread; confirm current Backpack and StarterGear behavior before relying on it.
- **Trade-off:** StarterGear reflects granted tools, but tools granted by other systems may need their own saved list.
- **Sources:** [1](https://scriptinghelpers.org/questions/98217/why-doesnt-my-tool-save-if-i-equip-it-and-then-leave-the-game/)
- **Linked challenges:** `pairs_with` `ch_free_save_transient_state`: Equipped state is transient state that saves must include.
- **Evidence prior:** single practitioner report, validity 0.6, novelty 0.62.

### Saving at any moment captures half-finished transitions and breaks the loaded game (`ch_free_save_transient_state`)
- **Symptom:** A free-save system saves during a scene transition, a half-executed sequence or a pending async operation, and loading restores a broken state.
- **Fix:** Either restrict saving to clean checkpoints, or make every transient state serializable and resumable. Test saves during transitions, cutscenes, carrying, combat and pending network calls.
- **Concrete settings & micro-insights:**
  - Sinfull Studios save-system guide: a free save must be serializable from any point, with no mid-transition states, half-executed sequences or dangling async operations.
  - The same guide says checkpoints are easier because save moments are controlled and clean.
  - Mid-action cases seen elsewhere: cutscene progress not saved, and an equipped tool stored outside the saved container.
- **Trade-off:** Free saves are convenient for players but multiply the states that must be serialized and tested.
- **Sources:** [1](https://sinfullstudios.com/save-systems-game-dev-guide/)
- **Linked challenges:** `pairs_with` `ch_save_mid_cutscene_actionlist_lost`: Cutscenes are a common transient state.; `pairs_with` `ch_roblox_equipped_tool_missing_on_save`: Equipped tools are transient state.; `pairs_with` `ch_mobile_suspend_save_lifecycle`: Suspend can trigger saves mid-action.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.55.

### Repeated button presses run twice because a yielding remote handler lets the next request start (`ch_remote_handler_yield_double_submit`)
- **Symptom:** A player mashes a buy or claim button and receives the item or reward twice, even though RemoteEvents deliver in order.
- **Fix:** Treat ordered delivery as ordering of handler starts only. Guard each purchase or reward on the server with an in-progress flag or per-player lock set before any yield, and make the grant idempotent.
- **Concrete settings & micro-insights:**
  - Roblox remote docs: RemoteEvents are reliable and ordered, including across different RemoteEvent instances.
  - If a client fires faster than the throttling limit, excess events are processed later instead of dropped, and keep their order.
  - Ordering applies to when each handler starts, not when it finishes: if a handler yields, for example with task.wait() or WaitForChild(), Roblox can start handling the next message before the earlier handler resumes.
  - So a check-then-yield-then-grant handler can pass the check twice before either grant is recorded.
- **Trade-off:** Server locks prevent double grants but must be cleared on errors and disconnects or the player stays blocked.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/events/remote.md)
- **Linked challenges:** `pairs_with` `ch_idempotency_key_retry_grants`: Idempotency protects retries as well as double clicks.; `pairs_with` `ch_remote_token_bucket_rate_limit`: Rate limits slow spam but do not make handlers atomic.; `pairs_with` `ch_roblox_processreceipt_idempotency`: Purchase grants need the same idempotent record.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.72.

### Retries after a timeout grant a purchase or reward twice (`ch_idempotency_key_retry_grants`)
- **Symptom:** A purchase or reward request times out, the client retries, and the item is granted twice.
- **Fix:** Attach a unique idempotency key to each logical operation, create it before the first attempt, reuse it on retries, and reject reuse with a different body.
- **Concrete settings & micro-insights:**
  - PlayFab Economy v2 docs: an IdempotencyId is stored for 14 days; a repeat request with the same ID returns the original result without processing again.
  - Guidance: generate the ID client-side before the first attempt so all retries share it; the same ID with a different request body causes a conflict error; after 14 days the ID can be reused.
  - For server-side reward grants, the docs suggest a deterministic ID such as questId-playerId to prevent double grants.
  - Marketplace redeem APIs are described as automatically idempotent.
- **Trade-off:** Idempotency records need storage and expiry handling, and keys must be scoped so different operations never share one.
- **Sources:** [1](https://learn.microsoft.com/en-us/xbox/playfab/economy-monetization/economy-v2/tutorials/idempotent-transactions-and-retries)
- **Linked challenges:** `pairs_with` `ch_roblox_processreceipt_idempotency`: Roblox PurchaseId plays the same role.; `pairs_with` `ch_remote_handler_yield_double_submit`: Double submits are duplicate logical operations.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.55.

### Fast reconnects, teleports or trades load stale player data on a second server (`ch_reconnect_session_lock_stale_load`)
- **Symptom:** A player hops servers quickly. The new server loads old data before the old server saves, progress disappears, or items duplicate, often with no error.
- **Fix:** Session-lock each player's data, write with UpdateAsync so the lock is checked atomically, retry with backoff, and release the lock on leave and shutdown. Test rapid rejoin, teleport and disconnect during save.
- **Concrete settings & micro-insights:**
  - Roblox player-data docs: if one player's data is loaded in memory on multiple servers, one server can save out-of-date information, leading to data loss and item duplication loopholes, particularly in games with trading.
  - Session locking writes a lock into the key's metadata atomically inside the same UpdateAsync call that reads it; other servers do not proceed while a valid lock is present.
  - The lock must be released in PlayerRemoving or BindToClose, but unlock can fail if the server crashed or the unlock was skipped; locks expire so another server can take over.
  - A practitioner post (Dec 2026) describes server A mid-save while server B loads the profile, then B saves ten minutes later and A's progress is gone; it advises never using SetAsync for player data, retrying with backoff, and flushing on BindToClose. The post also promotes a paid module pack.
- **Trade-off:** Session locks prevent stale overwrites but add waiting on join and need expiry tuning for crashed servers.
- **Sources:** [1](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing) [2](https://dev.to/aguro_key/the-datastore-bug-that-only-fires-when-two-servers-save-at-once-3fn3)
- **Linked challenges:** `pairs_with` `ch_roblox_session_lock_shutdown`: Existing session-lock and shutdown node.; `pairs_with` `fm_roblox_bindtoclose_cutoff`: Shutdown flush has a time limit.; `pairs_with` `ch_trade_disconnect_partial_transaction`: Trades amplify stale-load duplication.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.4.

### Disconnecting mid-trade duplicates or loses items (`ch_trade_disconnect_partial_transaction`)
- **Symptom:** A player leaves before a trade finishes saving, or one side of the transfer fails, and items end up duplicated or lost.
- **Fix:** Treat a trade as one transaction: lock inventories during the trade, cancel and return items if a participant disconnects, record the transaction, and repair incomplete transactions on join or kick the player if repair fails.
- **Concrete settings & micro-insights:**
  - Roblox player data and purchasing docs: player data lives in server memory and is saved when needed. If a player leaves server A and joins server B before A finishes saving, for example after a failed save, throttling, a yielding PlayerRemoving handler or a slow server, server B can load out-of-date data. The docs say this is particularly impactful in games that allow players to trade and is a common source of item duplication exploits.
  - Same docs: session locking writes a lock into the key metadata in the same UpdateAsync call that first reads the key, and another server does not proceed while that lock is present, unless the lock expired.
  - Consider but test, from practitioner reports: treat the trade as one transaction, lock inventories during the trade, cancel and return items if a participant disconnects, record each transaction, and repair incomplete transactions on join or kick the player if the repair fails.
- **Trade-off:** Inventory locks and transaction logs add complexity and can trap items if a lock is never released.
- **Sources:** [1](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing)
- **Linked challenges:** `requires` `ch_reconnect_session_lock_stale_load`: Trades across servers need session locks.; `pairs_with` `ch_remote_undelivered_on_disconnect`: Disconnects drop pending messages.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.62.

### Remote messages not yet delivered are lost when a player disconnects (`ch_remote_undelivered_on_disconnect`)
- **Symptom:** A server sends a final state or reward notice just before a player leaves or the connection drops, and the client never receives it.
- **Fix:** Do not rely on a last message reaching a leaving client. Persist important results on the server and resend them on rejoin. Connect handlers before messages can arrive, or keep the unhandled queue in mind.
- **Concrete settings & micro-insights:**
  - Roblox remote docs: RemoteEvents retransmit lost messages until they arrive, as long as the recipient stays connected.
  - Messages that have not been delivered when a client leaves are lost.
  - If no handler is connected when a message arrives, Roblox queues it and delivers it in order once a handler connects; the queue is limited in count and memory, and when full further messages are discarded with a 'Remote event invocation' error in Output.
  - RemoteFunction:InvokeClient() throws an error if the client disconnects while invoked, and the server yields forever if the client never returns.
- **Trade-off:** Persisting and resending results costs storage and logic but survives disconnects.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/events/remote.md)
- **Linked challenges:** `pairs_with` `ch_trade_disconnect_partial_transaction`: Disconnect timing breaks multi-step actions.; `pairs_with` `ch_remote_handler_yield_double_submit`: Same delivery rules govern handler ordering.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.58.

### First launch of a Proton game can blank Steam Cloud saves across platforms (`ch_proton_cloud_save_blank_prefix`)
- **Symptom:** A player with Windows saves installs a Proton game on Linux or Steam Deck. The game shows only New Game, and the blank save then syncs back to Windows.
- **Fix:** Include a first-install-on-Proton case in the save test matrix: install fresh with cloud saves present, launch, and check saves on another platform afterwards. Keep backups or versioned cloud saves so a blank overwrite can be recovered.
- **Concrete settings & micro-insights:**
  - Proton issue 8768 (opened 2025): on Ubuntu and Bazzite, Proton games lost Windows cloud saves on first install, with no cloud error, and booting Windows afterwards also showed the blank save.
  - A commenter explained that Steam Cloud first creates a prefix directory containing only the save; Proton treats that prefix as corrupt because files such as tracked_files and version are missing, regenerates it without copying the saves (leaving a corrupted-pfx backup folder), and Steam Cloud then syncs the empty state.
  - One user said switching to Proton Experimental avoided it; another said switching Proton versions did not help. Treat both as unverified user reports.
  - The issue was open in the mirror; no confirmed fix was recorded.
- **Trade-off:** Cloud sync across platforms is convenient but lets one bad first launch overwrite good saves everywhere.
- **Sources:** [1](https://www.gitmemories.com/ValveSoftware/Proton/issues/8768) [2](https://partner.steamgames.com/doc/features/cloud)
- **Linked challenges:** `pairs_with` `ch_cloud_save_rollback_known_good`: Recovery needs a known-good save.; `pairs_with` `ch_steam_deck_suspend_dynamic_cloud_sync`: Deck suspend also moves cloud saves.; `pairs_with` `fm_save_path_redirected_by_cloud_sync`: Cloud sync can change which save is used.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.8.

### Suspending on Steam Deck uploads saves mid-session, and another device can change them before resume (`ch_steam_deck_suspend_dynamic_cloud_sync`)
- **Symptom:** A player suspends on Steam Deck, plays on another device, then resumes on the Deck, and the save state differs or conflicts.
- **Fix:** For games that support dynamic Cloud sync, test suspend, play elsewhere, and resume. Handle cloud changes that arrive while the game is running.
- **Concrete settings & micro-insights:**
  - Steamworks Cloud docs: dynamic Cloud sync lets changes in the Cloud be downloaded during an application session; the current example is a suspended game session on the Steam Deck.
  - For apps marked as supporting dynamic Cloud sync, Steam synchronizes files up to the Cloud at suspend time; the user may then run the game on another device, which receives the updates.
- **Trade-off:** Dynamic sync keeps devices current but adds a resume-time conflict case that normal launch-time sync does not have.
- **Sources:** [1](https://partner.steamgames.com/doc/features/cloud)
- **Linked challenges:** `pairs_with` `ch_cloud_save_conflict_resolution`: Resume can surface a cloud conflict.; `pairs_with` `ch_mobile_suspend_save_lifecycle`: Suspend timing also matters on mobile.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.66.

### Godot release exports log script errors without backtraces, and custom loggers can recurse or race (`ch_godot_logger_release_script_errors`)
- **Symptom:** Script errors reported from released Godot builds lack a call stack, or a custom Logger crashes, deadlocks or logs twice.
- **Fix:** Enable call-stack tracking for release builds when reports need backtraces, protect logger callbacks with a Mutex, and never print or push errors from inside them.
- **Concrete settings & micro-insights:**
  - Godot Logger docs: script backtraces are included in editor and debug builds by default; release builds need ProjectSettings debug/settings/gdscript/always_track_call_stacks.
  - Logger callbacks can be called from threads other than the main thread, possibly at the same time, so implementations need thread safety such as a Mutex.
  - Calling push_error, push_warning or print inside the callbacks is not supported because it can cause infinite recursion.
  - script_backtraces do not contain captured variables because of cost; use Engine.capture_script_backtraces() to get those.
  - The logging tutorial notes _log_message is not called for messages from push_error() and push_warning(), even though those print to stderr; those arrive through _log_error.
- **Trade-off:** Tracking call stacks in release builds makes reports useful but costs performance.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_logger.rst) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/scripting/logging.rst)
- **Linked challenges:** `pairs_with` `ch_godot_log_file_release_flush`: File logging decides what survives a crash.; `pairs_with` `ch_crash_symbolication_build_uuid`: Native crash reports need symbols too.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.66.

### Godot release builds delay writing print output to the log file until exit or crash (`ch_godot_log_file_release_flush`)
- **Symptom:** A log file from a running release build seems to miss recent print() lines, or buffered custom logs lose the last messages before a crash.
- **Fix:** Know which stream is flushed when. Use printerr, push_error or push_warning for messages that must be written immediately, or enable flushing stdout on print; flush custom log buffers on errors.
- **Concrete settings & micro-insights:**
  - Godot logging docs: by default desktop log files go to user://logs/godot.log, up to 5 log files are kept by default (debug/file_logging/max_log_files), and file logging can be disabled with debug/file_logging/enable_file_logging.
  - Standard output is flushed on every print in debug builds only; in release exports it is flushed only when the project exits or crashes. The standard error stream used by printerr, push_error and push_warning is always flushed on every print, even in release.
  - application/run/flush_stdout_on_print makes release builds flush stdout on every print, useful for dedicated servers.
  - A Godot forum Logger tutorial (topic 127006) buffers messages (example buffer size 10) because flushing is expensive, and notes a bigger buffer risks losing messages on a crash; it flushes on errors.
  - The same tutorial says file, line and function in _log_error refer to engine C++ source, while rationale holds the debugger message and is empty for push_error.
- **Trade-off:** Flushing every line keeps logs complete but slows logging-heavy games.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/scripting/logging.rst) [2](https://forum.godotengine.org/t/how-to-use-the-new-logger-class-in-godot-4-5/127006.json)
- **Linked challenges:** `pairs_with` `ch_godot_logger_release_script_errors`: Logger callbacks feed the file.; `pairs_with` `ch_godot_crash_backtrace_needs_symbols`: Crash logs share the log file.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.7.

### Godot crash logs from official binaries have no usable backtrace (`ch_godot_crash_backtrace_needs_symbols`)
- **Symptom:** A released Godot game crashes and writes a crash log, but the backtrace has no function names or lines.
- **Fix:** Ship custom export templates built with debugging symbols, or keep matching symbol files, for builds whose crashes must be diagnosed. Read the previous session's log on next start.
- **Concrete settings & micro-insights:**
  - Godot logging docs: when the project crashes, crash logs are written to the same file as the log file, and the crash log contains a usable backtrace only if the binary has debugging symbols or a matching symbols file can be found.
  - Official binaries do not provide debugging symbols, so this requires a custom build.
  - The docs show reading the last rotated log on the next start and searching for 'Program crashed with signal' to report the previous crash.
  - Debug > Settings > Crash Handler > Message customizes the text above the backtrace, for example to show a support URL.
- **Trade-off:** Symbol-enabled builds are larger and expose more internals, but make crash reports actionable.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/scripting/logging.rst)
- **Linked challenges:** `pairs_with` `ch_crash_symbolication_build_uuid`: Symbol files must match the build.; `pairs_with` `ch_godot_log_file_release_flush`: Crash logs are stored with normal logs.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### Roblox server out-of-memory crashes need snapshot and uptime analysis to find the leak (`ch_roblox_server_oom_snapshot_treemap`)
- **Symptom:** Roblox servers crash from running out of memory, and it is unclear whether the cause is a startup spike or a slow leak.
- **Fix:** Use the server out-of-memory snapshots: filter by place version, compare by server uptime, and open the treemap to see which services or assets dominate memory.
- **Concrete settings & micro-insights:**
  - Roblox crash analytics docs: snapshots can be examined by timestamp, place ID, place version, server version or server uptime, to find long-term leaks or line up crashes with reports.
  - A snapshot from a server that crashed within minutes of starting suggests a massive, acute memory spike during initialization.
  - The docs' example treemap shows Clouds as the largest node, with ParticleEmitter making up 50% of it, indicating heavy assets cloned at startup but not parented or destroyed.
- **Trade-off:** Snapshots show what used memory at crash time, not which script allocated it, so code inspection follows.
- **Sources:** [1](https://create.roblox.com/docs/production/analytics/crashes)
- **Linked challenges:** `pairs_with` `ch_soak_test_memory_leaks`: Soak tests reproduce slow growth before release.; `pairs_with` `ch_roblox_error_telemetry_cardinality`: Crash grouping depends on telemetry labels.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.55.

### Steam Deck and Steam Machine compatibility depends on Proton behavior and differs by device (`ch_steam_deck_proton_compat_test_matrix`)
- **Symptom:** A Windows game works on a desktop but is rated Unsupported or Playable on Steam Deck or Steam Machine because of Proton-specific bugs, unsupported middleware or input problems.
- **Fix:** Test the Windows build through Proton on Steam Deck and on SteamOS hardware, at Deck native resolutions, with controller-only navigation. Track Proton-specific blocking bugs separately per device.
- **Concrete settings & micro-insights:**
  - Steamworks compatibility docs: an Unsupported rating means the game does not function on the device due to incompatibility with Proton or specific hardware components.
  - If testing finds blocking bugs or performance problems specific to Proton, the game appears with an Unsupported badge; once resolved, Valve notifies the developer and re-tests.
  - Unsupported ratings often come from middleware Deck/Machine does not support, such as some anti-cheat providers or media codecs.
  - Deck display tests require a supported resolution; Valve recommends the Deck's native resolutions of 1280x800 (preferred) or 1280x720. Display tests are not performed for Steam Machine because resolution and text size vary with the display.
  - The review covers Steam Deck and Steam Machine, and results are published after the review process.
- **Trade-off:** Testing each SteamOS device and Proton version adds matrix size, but a pass on one device does not guarantee the others.
- **Sources:** [1](https://partner.steamgames.com/doc/steamdeck/compat)
- **Linked challenges:** `pairs_with` `ch_steam_deck_verification`: Verified criteria overlap the test matrix.; `pairs_with` `ch_proton_cloud_save_blank_prefix`: Proton first launch can affect saves.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Windows handle leaks grow over long sessions and cause failures unrelated to memory size (`ch_windows_handle_leak_soak`)
- **Symptom:** A Windows build runs for a long time and then fails to open files, create events or start threads, while memory looks normal.
- **Fix:** During soak tests, record the process handle count alongside memory. A handle count that keeps rising points to a handle leak; inspect which object types grow.
- **Concrete settings & micro-insights:**
  - Mark Russinovich, Pushing the Limits of Windows: Handles: the Executive caps a process at 16,777,216 handles, and a process with more than ten thousand handles open at any time is likely poorly designed or has a handle leak.
  - Usable handles are slightly fewer because the first entry of each handle-table page is reserved: 16,711,680 on 64-bit Windows.
  - A handle leak usually leaks the objects too; leaked event objects consume nonpaged pool as well as paged pool.
  - Process Explorer's handle view highlights new handles in green and closed ones in red; lots of green with little red suggests a leak.
- **Trade-off:** Handle tracking adds tooling to soak tests but catches leaks that memory charts miss.
- **Sources:** [1](https://learn.microsoft.com/en-us/archive/blogs/markrussinovich/pushing-the-limits-of-windows-handles)
- **Linked challenges:** `pairs_with` `ch_soak_test_memory_leaks`: Soak tests should track handles as well as memory.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.86, novelty 0.7.

### Unity TempJob allocations kept past 4 frames warn only for some collection types, and Persistent leaks are not detected by lifetime (`ch_unity_tempjob_leak_detection_gaps`)
- **Symptom:** A Unity game leaks native memory, but leak warnings are missing or misleading depending on allocator and collection type.
- **Fix:** Enable native leak detection in development builds, prefer Native collections over Unsafe ones when checking lifetimes, and use soak tests for Persistent allocations whose lifetime cannot be checked automatically.
- **Concrete settings & micro-insights:**
  - Unity Collections 6.4 allocator docs: TempJob allocations must be deallocated within 4 frames; if not, Unity writes a warning but the allocation stays valid and must still be disposed.
  - Native collection types log warnings when a TempJob allocation exceeds 4 frames; Unsafe collection types skip safety checks and log no warning.
  - If TempJob allocations still exist when the allocator is disposed, for example at exit, Unity reports them as memory leaks when native leak detection is enabled.
  - Persistent allocations can remain indefinitely, so safety checks cannot detect that one outlived its intended lifetime.
- **Trade-off:** Safety checks catch short-lived misuse but add overhead and are absent in release builds.
- **Sources:** [1](https://docs.unity3d.com/Packages/com.unity.collections@6.4/manual/allocator-overview.html)
- **Linked challenges:** `pairs_with` `ch_soak_test_memory_leaks`: Persistent leaks need trend-based soak tests.; `pairs_with` `ch_addressables_bundle_refcount_soak`: Other Unity leaks also show up in soaks.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.62.

### Wave 5 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Roblox circular requires raise 'Requested module was required recursively' and can kill the server boot script before remotes exist; check the require graph before play.
- Luau cyclic requires work only when every module in the cycle uses export and cross-module access happens inside functions after loading; as of 2026-12-06 this was still a Studio beta (RolloutPercent 0) per a third-party reference.
- Playwright screenshot threshold defaults to 0.2, maxDiffPixels is unset by default, and baselines are kept per browser and platform.
- Headless Chromium needs --enable-unsafe-swiftshader for software WebGL since automatic SwiftShader fallback was deprecated; on macOS arm64 adding --use-angle restored WebGL in one issue.
- A bot that cannot find an entity proves failure only if it explored the whole navgraph; otherwise the verdict is inconclusive. Test agents should not teleport.
- Box2D seam ghost fix: disable a face-face contact for one frame when the normal opposes velocity and contact area is below 4.0 * b2_linearSlop.
- Roblox RemoteEvent ordering applies to handler start, not finish; a yielding handler can let the next request start, so guard grants before any yield.
- PlayFab IdempotencyId is stored 14 days; reuse the same ID on retries and never change the body.
- Godot release exports omit script backtraces unless always_track_call_stacks is on, flush stdout to logs only on exit or crash, and official binaries lack debug symbols for crash backtraces.
- Windows: more than ten thousand open handles suggests poor design or a leak; the per-process cap is 16,777,216.
- Unity TempJob allocations should be disposed within 4 frames; Unsafe collections skip the warning, and Persistent leaks are not detected by lifetime.

### Wave 7 challenge nodes (1)

Merged from the Wave 7 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Roblox server boot script dies early: wrong spawn, no HUD, character seems frozen (`fm_roblox_server_boot_crash_wrong_spawn_no_hud`)
- **Symptom:** On joining, the player appears at the wrong spawn, no HUD or menus appear, and the character does not move although footsteps may play.
- **Failure class:** script_errors
- **Root cause:** An early error in the server boot script, commonly a circular module require, stops everything after it, including creating remotes, so client controllers wait forever and server-side spawn placement never happens.
- **Fix:** Break require cycles with lazy requires or a shared third module; start each service inside pcall so one failure cannot stop the rest; make only the intended default pads real SpawnLocations; have clients start the HUD first and use WaitForChild with a timeout.
- **Signals:** Requested module was required recursively
- **Self-check (runtime):** Run a static require-graph cycle check, then a boot smoke test on a real server that listens to ScriptContext.Error during startup, checks the remotes folder exists after a few seconds, and checks a fresh character is placed in the default spawn area. Pass when: No startup error fires, the remotes folder exists, and a fresh character spawns in the default spawn area.
- **Concrete settings & micro-insights:**
  - Roblox module docs: circular requires raise 'Requested module was required recursively'.
  - ScriptContext.Error reports unhandled script errors with message, stack trace and script.
  - Footsteps while stuck fit a server that never finished boot; check server boot before suspecting movement code.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/module.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ScriptContext.yaml) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/SpawnLocation.yaml)
- **Linked challenges:** `same_root_cause` `ch_luau_circular_require_boot_failure`: Same circular-require cause; this node adds the player-visible boot symptoms and a spawn fallback.; `pairs_with` `ch_roblox_waitforchild_no_timeout`: Clients hang on the missing remotes folder.; `solves` `ch_roblox_headless_smoke_test`: Headless boot smoke test.; `same_root_cause` `fm_roblox_circular_module_require`: A circular module require stops the boot sequence.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.55.

### Wave 8 challenge nodes (3)

Merged from the Wave 8 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A scene that starts at boot shows missing images because the loading scene has not finished (`fm_scene_starts_before_shared_assets_loaded`)
- **Symptom:** The game starts, but one screen shows missing or blank pictures.
- **Failure class:** script_errors
- **Root cause:** Scenes marked to start at boot run in parallel with the loading scene, so they can use assets that are not loaded yet.
- **Fix:** Do not mark a scene active if it needs assets loaded by another scene. Launch it from the loading scene after loading finishes, or from the scene that leads to it.
- **Signals:** active:true; Failed to process file; green square
- **Self-check (log):** Boot the game and scan the console for failed file loads and missing texture warnings, and check that no scene other than the loader is active before loading completes. Pass when: No missing-texture placeholder appears and no dependent scene starts before loading finishes.
- **Concrete settings & micro-insights:**
  - Phaser forum, solved: GameOver had { active:true }, so it started immediately while Preload was still loading; the scene order showed Preload loading, Game init, GameOver running.
  - Same thread: the fix used this.scene.launch('GameOver') after loading instead of active:true.
  - Phaser common errors guide: a green square with a line through it means the texture is missing; using an image loaded in create on the next line also fails because loading takes time.
- **Trade-off:** Launching later means the scene cannot show anything during loading; use a separate loading display.
- **Sources:** [1](https://phaser.discourse.group/t/my-preload-is-not-sending-assets-to-all-scenes/5187.json) [2](https://blog.petehouston.com/posts/phaser-common-errors/)
- **Linked challenges:** `same_root_cause` `fm_asset_path_case_mismatch_export_or_deploy`: Another cause of missing textures, from path case.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.55.

### A stepped playtest checks the game before it has actually advanced a frame (`fm_frame_step_tool_advances_no_game_tick`)
- **Symptom:** The automated test steps the game and checks it, but the result does not match what happens when playing.
- **Failure class:** script_errors
- **Root cause:** A harness that pauses and steps a game can count steps that the game never simulated. Checks made after such a step observe the previous state.
- **Fix:** Drive steps from a game-side tick clock that counts a tick only when a witness node ran in it, inject each tick's input before that tick outside physics, and limit physics steps per frame to one while stepping.
- **Signals:** a 1-frame step gave the scene no _physics_process call; arrived a tick late
- **Self-check (runtime):** Step one frame with a counter incremented in _physics_process and confirm the counter increases by one per step; check that an input injected for a step is seen in that step. Pass when: Each step advances exactly one physics tick and inputs land on the intended tick.
- **Concrete settings & micro-insights:**
  - Beckett Godot MCP thread, v1.17.0: time_control op=step froze the game inside the last tick it counted, so a 1-frame step gave the scene no _physics_process call, and events in inputs_per_frame arrived a tick late.
  - Same post: steps, step_until and playtest replay now share one game-side tick clock that counts a tick only when a pausable witness node ran in it; while a window is open Engine.max_physics_steps_per_frame is 1.
  - Same thread, v1.8.0: replay injects recorded input at the stamped physics frame while the game runs unpaused, so _input callbacks and polled Input reproduce the run; replay from a fresh play session.
- **Trade-off:** A witness node adds a small dependency on pause settings.
- **Sources:** [1](https://forum.godotengine.org/t/beckett-zero-sidecar-mcp-server-for-godot-4-2-the-ai-sees-and-optionally-playtests-your-game/141177.json)
- **Linked challenges:** `same_root_cause` `ch_godot_agent_scripted_playtest`: Both concern scripted Godot playtests that must advance physics frames deliberately.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.68.

### The game passes a playthrough at normal speed but breaks on slower machines (`fm_low_frame_rate_only_failures_missed_by_single_speed_run`)
- **Symptom:** The game works on my computer, but on a slower device I fall through floors or jumps change.
- **Failure class:** script_errors
- **Root cause:** Some logic depends on the size of the time step. A test at one frame rate samples only one step size and misses failures at others.
- **Fix:** Replay the same scripted inputs from an identical start at several fixed frame times, for example 144, 60, 45, 30 and 20 fps, using virtual time and a seeded random source, and compare outcomes such as deaths or position.
- **Signals:** at 30 fps or lower the player passes through the thin green bridge
- **Self-check (runtime):** Run the critical path, such as landing on thin platforms and jumping, at several fixed frame times from the same start, and compare deaths and end positions. Pass when: Outcomes match across the tested frame rates.
- **Concrete settings & micro-insights:**
  - gameprobe README (MIT): a blind agent found that at 30 fps or lower the player passed through a thin bridge; the fall per frame was larger than the overlap window. A sweep over 144, 60, 45, 30 and 20 fps landed at 45 and above and died at 30 and 20.
  - Same README: virtual time replaces requestAnimationFrame, performance.now and Date.now, and Math.random is seeded, so the same inputs give identical state.
  - Same README: hidden tabs and headless browsers can throttle or stop requestAnimationFrame, giving a black canvas.
- **Trade-off:** Sweeps multiply test time by the number of frame rates.
- **Sources:** [1](https://raw.githubusercontent.com/ahnminjae08043-glitch/gameprobe/main/README.md)
- **Linked challenges:** `same_root_cause` `fm_swept_motion_check_disabled_or_missing`: The physics cause behind low-frame-rate fall-through.; `pairs_with` `ch_ccd_thin_wall_tunneling`: Low frame rates expose collision tunneling.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.62.

### Wave 9 challenge nodes (4)

Merged from the Wave 9 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A screenshot check passes while UI or part of the world is missing, because the missing part is masked, too small for the global threshold, or the baseline was replaced by the broken image (`fm_visual_check_passes_because_region_masked_or_baseline_replaced`)
- **Symptom:** The automatic picture check said everything was fine, but an icon or part of the screen was missing.
- **Failure class:** script_errors
- **Root cause:** A screenshot comparison only checks what it compares against and where it looks; excluded regions, loose global thresholds and unreviewed baseline updates let missing content pass.
- **Fix:** Document every masked region and mask only areas outside the check's purpose. Judge important regions separately instead of relying only on a whole-image threshold. Treat a baseline as an approved expectation and never replace it automatically. Test the check itself by deliberately introducing a visible defect in a covered region and confirming it fails.
- **Signals:** screenshot comparison passed; masked region in screenshot test
- **Self-check (runtime):** List masks and thresholds for each visual check. In a copy, hide one required UI element or world object inside each checked region, rerun the check, and confirm it fails. Check that no baseline file changed during the run. Pass when: Each seeded missing element makes the visual check fail, no required region is masked, and baselines change only through an explicit approval.
- **Concrete settings & micro-insights:**
  - TestDriver guide for game studio teams: mask a region only when it falls outside the test's purpose, and document the exclusion; masking a changing health bar while claiming to test the HUD removes evidence. A small missing icon can matter more than a large change in an excluded background.
  - Same guide: a baseline is an approved expectation, not simply the most recent successful upload; neither a confirmed defect nor an invalid capture should silently produce a new baseline. Test the test: in a disposable branch introduce a visible defect such as a clipped menu label, confirm the check fails, then undo it.
  - Bugnet screenshot guide (practitioner): review the diff image to confirm a change is intentional before updating baselines, and have a reviewer verify the visual change before approving.
  - Coldwave recorded runs guide: a kept shot is compared, never replaced on its own; new pictures are kept only when asked, after looking. A machine with no graphics adapter skips shots and says so.
- **Trade-off:** Tighter region checks and manual baseline approval cost review time but prevent silent acceptance of missing content.
- **Sources:** [1](https://testdriver.ai/articles/visual-regression-testing-for-game-studio-teams-complete-guide/) [2](https://bugnet.io/blog/how-to-automate-screenshot-comparison-testing) [3](https://coldwave.sh/concepts/runs.md)
- **Linked challenges:** `pairs_with` `ch_playwright_screenshot_diff_tolerance`: Tolerance settings decide whether small missing sprites are caught.; `pairs_with` `fm_roblox_studio_mcp_play_screenshot_missing_ui`: Capture itself can leave UI out of the picture.; `pairs_with` `ch_reviewer_not_run_is_not_pass`: A skipped check is not a pass.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.66.

### A crash reporting package is installed, but no player errors arrive because the service is off by default (`fm_crash_reporting_package_installed_but_service_disabled`)
- **Symptom:** Players say the game breaks, but my error dashboard never shows anything.
- **Failure class:** build_publish_toolchain
- **Root cause:** Installing a reporting package adds code but does not switch the service on, so the build runs without sending reports and the dashboard stays empty without any error.
- **Fix:** After installing a crash or error reporting package, confirm the service itself is enabled, not just installed. Trigger a deliberate test exception in a development or test build and check that it appears on the dashboard before release.
- **Signals:** does not enable error reporting by default; not receiving any error or exception reports
  - Variant (unity): In Package Manager, click configure on the Cloud Diagnostics package and set the service toggle to enabled; verify with a test exception.
- **Self-check (runtime):** Check the reporting service's enabled setting in project or package configuration, then build, trigger a deliberate test exception, and look for it on the reporting dashboard. Pass when: The service is enabled and the deliberate test exception appears on the dashboard.
- **Concrete settings & micro-insights:**
  - Unity Support article (updated September 2025): the Cloud Diagnostics package installed via Package Manager does not enable error reporting by default.
  - Same article: the most common cause of no error or exception reports is that the service is not enabled; enable it by clicking configure on the package in Package Manager and setting the toggle to enabled.
  - Same article: once enabled, reports for both errors and exceptions should appear on the Cloud Diagnostics dashboard.
- **Trade-off:** Enabling reporting sends player error data, so pair it with the privacy and consent settings for diagnostics.
- **Sources:** [1](https://support.unity.com/hc/en-us/articles/34870918699668-I-have-installed-the-Cloud-Diagnostics-Package-but-I-am-not-receiving-any-error-or-exception-reports)
- **Linked challenges:** `pairs_with` `ch_crash_symbolication_build_uuid`: Reports that do arrive still need matching symbols to be readable.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.68.

### Errors in a deployed web build stay in the player's browser console, or arrive without function names (`fm_web_production_errors_not_captured_or_unnamed`)
- **Symptom:** My browser game broke for someone, but I got no report, or the report is just numbers.
- **Failure class:** build_publish_toolchain
- **Root cause:** A deployed browser build reports failures only to the browser console unless the host page forwards them, and release stack traces carry function names only when symbol files are generated and kept.
- **Fix:** Add window.onerror and error event listeners, or console.error hooks, to the page that hosts the game and send captured errors to a reporting service. Build with external symbols so production stack traces include function names, and keep the generated symbol files and MethodMap.tsv with the release artifacts.
- **Signals:** window.onerror; MethodMap.tsv; External
  - Variant (unity): Forward browser error events from the host page to a reporting service, enable external symbols, and keep MethodMap.tsv from the IL2CPP symbols folder with the release.
- **Self-check (build):** Inspect the hosting HTML template for an error handler that forwards window error events, check that the web build uses external symbols, and archive the symbol files and MethodMap.tsv with the release; then throw a test error in the deployed build and confirm a named report arrives. Pass when: A deliberate test error in the deployed web build reaches the reporting service with readable function names.
- **Concrete settings & micro-insights:**
  - Unity production web debugging docs (Unity 6.7): to collect error reports from a deployed web build, add JavaScript error handlers in the page that hosts the Unity content and send the results to an analytics or crash reporting service.
  - Same page: useful hooks are window.onerror, window.addEventListener('error', ...) and console.error; they can capture uncaught JavaScript exceptions, some WebAssembly runtime errors and some engine errors.
  - Same page: enabling external symbols (Publishing Settings > Debug Settings > External) includes function names; Unity generates symbol files separately from the main build output.
  - Same page: MethodMap.tsv can map IL2CPP-generated method names back to C# names, especially for overloaded methods, but Unity does not automatically copy it to the build output directory; it is under the IL2CPP symbols folder in Library/Bee/artifacts.
  - Same page: external symbols do not include exact C# source file names or line numbers.
- **Trade-off:** External symbols add separate files of roughly 1-2 MB to keep per release, but they are not part of the player's download.
- **Sources:** [1](https://docs.unity.com/en-us/engine/6000.7/manual/platform-specific/webgl/develop/debugging/web-debugging-production.md)
- **Linked challenges:** `same_root_cause` `ch_crash_symbolication_build_uuid`: Readable reports depend on keeping the matching symbol files for each release.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.7.

### A Roblox script is stopped by the execution-time watchdog, but an error reporter listening to ScriptContext.Error never hears about it (`fm_roblox_script_timeout_not_raised_by_error_event`)
- **Symptom:** Part of the game stops working for players, but no error shows up in my reports.
- **Failure class:** build_publish_toolchain
- **Root cause:** An error event that reports only unhandled script errors does not cover engine watchdog aborts, so failures stopped by the watchdog never reach a reporter hooked only to that event.
- **Fix:** Do not rely on ScriptContext.Error alone for error reporting. Also subscribe to LogService.MessageOut, or check log history, for the watchdog message 'Script timeout: exhausted allowed execution time', and report it with the script context available.
- **Signals:** Script timeout: exhausted allowed execution time; ScriptContext.Error
  - Variant (roblox): Combine ScriptContext.Error with a LogService.MessageOut listener that reports error messages containing 'Script timeout'.
- **Self-check (static):** Find the game's error reporting hooks; if they use only ScriptContext.Error, check whether a LogService.MessageOut listener or log scan also captures messages containing 'Script timeout'. Pass when: Watchdog timeout messages are captured by the reporting path, not only unhandled script errors.
- **Concrete settings & micro-insights:**
  - Roblox ScriptContext reference: ScriptContext.Error fires when an unhandled error occurs while running a script, passing the message, a formatted stack trace and the script.
  - Same reference: this event does not fire for errors raised by the watchdog when a script exceeds its execution-time limit (see ScriptContext:SetTimeout).
  - Same reference: SetTimeout sets the per-resumption execution budget; the timeout defaults to 0, which disables the watchdog, and exceeding a positive limit aborts the thread with 'Script timeout: exhausted allowed execution time'.
  - Roblox LogService reference: GetLogHistory returns recent Output messages with message type, capped at 512 entries by default.
- **Trade-off:** Watching all log output catches more, but it also picks up ordinary prints, so filter by message type and text.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ScriptContext.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/LogService.yaml)
- **Linked challenges:** `pairs_with` `ch_roblox_error_telemetry_cardinality`: Captured errors should use stable messages without player identifiers.; `pairs_with` `fm_caught_error_result_ignored`: Two ways Roblox script failures go unreported: an ignored pcall result and a watchdog timeout that never fires ScriptContext.Error.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.74.

### Wave 9 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Prove a visual check can fail by seeding a missing element; never replace baselines automatically.
- Confirm crash reporting is enabled, not just installed, with a deliberate test error.
- Forward browser errors from the host page and keep web symbol files; capture Roblox watchdog timeouts through log output.

### Wave 10 challenge nodes (4)

Merged from the Wave 10 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### An automated playthrough keeps running and passes even though the game stopped making progress (`fm_playthrough_passes_while_progress_stalled`)
- **Symptom:** The test bot played for a long time and reported no errors, but the player would have been stuck with no way to continue.
- **Failure class:** script_errors
- **Root cause:** A softlock is the absence of progress, not the presence of an error. A harness that only watches crashes, logs or repeated inputs cannot see it unless the game declares which state counts as progress and the harness measures how long that state has stayed unchanged.
- **Fix:** Declare which game state means progress, such as objective markers, quest stage, score or reachable area. During automated play, track when that state last changed and fail the run when it has not changed for a chosen time or action count, even if the world is still moving. Report a frozen world separately as a diagnostic, and treat a stall as a lead to review rather than proof the level is impossible.
- **Signals:** stalled_progress; progress_surface_empty; consecutive actions without progress
  - Variant (bevy): Pass a scenario that declares progress under liveness.progress; stalled_progress then fails the run after 8 s without change to the declared state, while a frozen world is only a diagnostic.
- **Self-check (runtime):** Declare the progress state for the game, run the automated playthrough, and record the time or action count since that state last changed. Also run a seeded case where progression is deliberately blocked, and confirm the stall is reported. Pass when: The deliberately blocked case is reported as stalled, and normal runs show progress changing within the chosen window.
- **Concrete settings & micro-insights:**
  - bevy_playtest README (MIT): the progress heartbeat fails a run as stalled_progress when the world churns without any game-verifiable state evolving for 8 s, and only when the scenario declares what progress means (markers, include_paths or require_surface under liveness.progress); an undeclared scenario stays silent.
  - Same README: a scenario that declares progress but watches an empty surface gets a warn-only progress_surface_empty note that never gates.
  - Same README: a frozen world, meaning no entity movement or visible UI change across a liveness grace window of 2 s by default, is reported as a soft-lock diagnostic and never gates.
  - Same README: the built-in battery does not fail on progress because it does not know what progress means for the game; a scenario file must name the reflected resources that hold progress.
  - TITAN automated game testing paper: reflection is triggered after a configured number of consecutive actions without measurable progress, set to 20 consecutive actions in its experiments, and this helps detect logical bugs such as unreachable states or missing triggers; if reflection keeps stalling, an oracle flags a potential stuck issue with a diagnosis report.
- **Trade-off:** Short stall windows flag slow but legitimate play such as long cutscenes or puzzles; long windows let real softlocks run longer before detection.
- **Sources:** [1](https://raw.githubusercontent.com/mcanevet/bevy_playtest/main/README.md) [2](https://arxiv.org/html/2509.22170v1)
- **Linked challenges:** `same_root_cause` `ch_softlock_detection_all_reachable_states`: Both look for states where the goal can no longer be reached; one checks play traces, the other model-checks the state graph.; `pairs_with` `ch_bot_playtest_fail_vs_inconclusive`: A stall caused by poor bot exploration should be reported as inconclusive unless coverage shows the goal is unreachable.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.68.

### A second headless Bevy test panics because each app tries to install the process-wide logger (`fm_process_global_logger_breaks_later_test_apps`)
- **Symptom:** The automated tests pass when run one at a time, but running the whole test set makes a later test crash before it checks anything.
- **Failure class:** script_errors
- **Root cause:** A logging plugin installs a process-wide subscriber. The first App in the process succeeds, and a later App in the same process panics when it tries to install the subscriber again.
- **Fix:** Treat the logger as process-wide state, not per-app state. In tests, disable LogPlugin when adding DefaultPlugins, or use MinimalPlugins and add only the plugins the test needs. If the test needs its own tracing subscriber, disable LogPlugin so the two do not both claim the global slot. Run the test binary as a whole, not only one test at a time.
- **Signals:** Could not set global default tracing subscriber. If you've already set up a tracing subscriber, please disable LogPlugin from Bevy's DefaultPlugins
- **Versions:** Reported on Bevy 0.5. Fixed upstream by a later pull request; the capture does not name the release.
  - Variant (bevy, Reported on Bevy 0.5; workaround still applies when LogPlugin is enabled in more than one App in one process.): In tests, disable LogPlugin with DefaultPlugins.build().disable::<LogPlugin>() (older Bevy: add_plugins_with and group.disable), or use MinimalPlugins plus only the plugins the test needs. Disable LogPlugin if the test installs its own tracing subscriber.
- **Self-check (runtime):** Run the whole Bevy test binary with cargo test, including every test that builds an App with DefaultPlugins. Also run two such tests in one process on purpose. Scan the output for the global tracing subscriber panic. Pass when: The full test binary finishes without 'Could not set global default tracing subscriber', and a second App built in the same process does not panic.
- **Concrete settings & micro-insights:**
  - Bevy issue on headless tests in Bevy 0.5: building an App with DefaultPlugins in more than one test panics, because each LogPlugin tries to set the global tracing subscriber.
  - The same issue records the panic text: Could not set global default tracing subscriber. If you've already set up a tracing subscriber, please disable LogPlugin from Bevy's DefaultPlugins.
  - Workaround recorded on that issue: disable LogPlugin in tests. Older Bevy used add_plugins_with(DefaultPlugins, |group| group.disable::<bevy::log::LogPlugin>()); newer Bevy uses DefaultPlugins.build().disable::<LogPlugin>(). MinimalPlugins plus only the plugins the test needs also avoids the second install.
  - The issue was fixed upstream by a later pull request. The capture does not name the Bevy release that contains the fix, so older versions still need the workaround.
  - A reply notes that LogPlugin starts a tracing collector in an opinionated way, so a test or tool that wants its own subscriber should disable LogPlugin from DefaultPlugins.
  - A separate headless playtest harness notes the same process-global slot from the other side: if DefaultPlugins' LogPlugin is added before the harness plugin, the harness cannot capture logs, and it reports that log capture is unavailable rather than pretending it listened.
- **Trade-off:** Disabling LogPlugin keeps multi-test runs alive but hides Bevy logs during the test. Keep logging in the game build, and disable it only in the test App.
- **Sources:** [1](https://github.com/bevyengine/bevy/issues/1969) [2](https://raw.githubusercontent.com/mcanevet/bevy_playtest/main/README.md)
- **Linked challenges:** `same_root_cause` `fm_bevy_states_never_run_without_states_plugin`: Both are headless Bevy App setup failures, but one is a process-wide logger installed twice and the other is a missing StatesPlugin.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.78.

### A test fails only sometimes because it expects results from nested tasks in an order the task system does not guarantee (`fm_test_asserts_unguaranteed_task_result_order`)
- **Symptom:** An automated test passes most of the time and fails now and then, even though nobody changed the code.
- **Failure class:** build_publish_toolchain
- **Root cause:** Concurrent work can record or finish nested tasks in different orders from run to run. A test that asserts one particular order fails whenever the scheduler takes the other path, even though the results are correct.
- **Fix:** Find out whether the test asserts an order that the code never promises. If tasks can finish or be recorded in different orders between runs, compare results without depending on order, for example as a set or by matching each result to its task, or assert order only where the documentation says the order is deterministic. Do not retry the test until it passes; remove the unguaranteed assumption.
- **Signals:** failed in about 1 of 20 runs; nested-task result order is nondeterministic; self.spawned.push(task)
- **Versions:** Reported in 2022 against bevy_tasks; fixed by a merged pull request. The capture does not name the release.
  - Variant (bevy): In bevy_tasks scopes, do not assume a parent task is pushed to the spawned queue before a task it spawns. Remove order assertions on nested-task results, or assert order only where the docs say results are deterministic.
- **Self-check (runtime):** Run the test suite repeatedly, for example 20 times, and list tests that both pass and fail. For each intermittent test, look for assertions on the order of results from spawned or nested tasks. Check the task API documentation for whether that order is guaranteed. Pass when: Repeated runs give the same result for every test, and no test asserts an ordering of task results that the task system does not document as deterministic.
- **Concrete settings & micro-insights:**
  - Bevy issue 6306: a doc test in bevy_tasks task_pool.rs failed in about 1 of 20 runs.
  - Same issue: the test assumed that a task which spawns another task is always pushed to the scope's spawned queue before the task it spawns.
  - Fix in the merged pull request: the nested task can be spawned between executor.spawn(f) and self.spawned.push(task), so nested-task result order is nondeterministic.
  - The fix removed the order assertion and documented when results are deterministic.
  - The capture gives no error string and does not name the Bevy release that contains the fix.
- **Trade-off:** Dropping the order assertion stops the flake but no longer checks order. If order matters to the game, document and enforce the ordering in the task system instead of asserting an order it does not promise.
- **Sources:** [1](https://github.com/bevyengine/bevy/issues/6306)
- **Linked challenges:** `same_root_cause` `fm_process_global_logger_breaks_later_test_apps`: Both make Bevy tests fail for reasons outside the code under test, but one is an unguaranteed result order and the other is process-wide logger state.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.72.

### A CI check fails on and off and blocks merges because it asks an outside website that refuses or rate-limits CI runners (`fm_ci_check_depends_on_external_site_response`)
- **Symptom:** Merging keeps getting blocked by a check that fails sometimes and passes when run again, even though the change did not touch what it checks.
- **Failure class:** build_publish_toolchain
- **Root cause:** A CI check that depends on a response from an outside website inherits that site's refusals and rate limits. When the site rejects automated CI runners, the check fails intermittently and can block merges although nothing in the project is broken.
- **Fix:** Separate checks of the project itself from checks that contact outside websites. When an outside site returns 403 or rate-limits CI runners, do not treat that response as a broken link in the project. Ignore hosts known to refuse automated requests, authenticate the checker where the site allows it, or make the outside-link check non-blocking so it reports without stopping merges. Keep blocking checks for problems inside the repository.
- **Signals:** docs.github.com links returning 403 to CI runners; check-markdown-links is painfully flaky
- **Versions:** Reported in 2022; resolved by merged pull requests that ignored the host and then removed the blocking dead-link check.
  - Variant (bevy): For the markdown link check, ignore hosts that return 403 to CI runners, use a checker token where the host allows it, or stop making the outside dead-link check block merges.
- **Self-check (log):** List CI steps that fetch outside websites, such as link checks. For recent failed runs, read the step log and record the HTTP status returned by each outside host. Rerun the failed job and compare. Flag any blocking step whose failures come from 403 or rate-limit responses by an outside host. Pass when: No blocking CI step fails because an outside website returned 403 or a rate-limit response to the runner, and outside-link failures are reported separately from project failures.
- **Concrete settings & micro-insights:**
  - Bevy issue 4575: a CI link-check step was flaky and blocked merges.
  - The failures were docs.github.com links returning 403 to CI runners, likely rate protection against Actions.
  - First docs.github.com was added to the ignore list; then the blocking dead-link check was removed.
  - A reply suggested a link-checking action with a token to avoid GitHub rate limits.
  - The capture gives no error string beyond the 403 responses and does not name a release.
- **Trade-off:** Ignoring hosts or making the check non-blocking stops false failures, but real dead links to those hosts are no longer caught by the blocking check. Review outside links on a schedule instead.
- **Sources:** [1](https://github.com/bevyengine/bevy/issues/4575)
- **Linked challenges:** `same_root_cause` `fm_ci_test_run_exit_status_not_propagated`: Both make the CI result disagree with the state of the project, but one is an outside site refusing the runner and the other is an exit status that does not match the test result.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### Wave 10 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Declare what progress means and fail automated playthroughs when it stops changing.
- Run the whole Bevy test binary. If a later test panics because the global tracing subscriber is already set, disable LogPlugin in test Apps or use MinimalPlugins.
- Rerun flaky tests many times. If a test asserts an order of task results the task system does not guarantee, compare results without relying on order.
- If a blocking CI check fails because an outside website returns 403 to the runner, ignore that host or make the outside-link check non-blocking.

### Wave 13 challenge nodes (1)

Merged from the Wave 13 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### An object disappears or is disabled and there is no built-in way to see which code destroyed or disabled it (`fm_destroyed_object_has_no_caller_trace`)
- **Symptom:** Something in my scene vanishes, and I cannot tell which script removed it.
- **Failure class:** script_errors
- **Root cause:** Destruction is a side effect with no automatic provenance. Without a choke point, the caller is unknown after the object is gone.
- **Fix:** The engine does not record which code destroyed or disabled an object. Route destroys and active-state changes through a small wrapper that checks a watch list and breaks or logs a stack trace when a watched object is destroyed or disabled.
- **Signals:** destroyed or disabled
- **Versions:** Unity.
- **Self-check (runtime):** Watch an object that disappears unexpectedly and reproduce the disappearance with the wrapper enabled. Pass when: The log or breakpoint identifies the call that destroyed or disabled the watched object.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 199389 (accepted answer): there is no native way to see which code destroyed or disabled a GameObject; wrap Destroy and SetActive and break when the target is on a watch list.
- **Trade-off:** Wrappers only catch calls that go through them.
- **Sources:** [1](https://gamedev.stackexchange.com/q/199389)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Wave 14 challenge nodes (6)

Merged from the Wave 14 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Playtest results are misleading because observers help testers or take their suggestions literally (`ch_playtest_observer_does_not_coach_and_reads_behaviour`)
- **Symptom:** Testers seem fine during sessions, but players struggle once they play alone.
- **Failure class:** script_errors
- **Root cause:** Help during a test hides the problems players meet alone, and stated suggestions describe symptoms rather than causes.
- **Fix:** Do not help testers during a session: watch where they get stuck or frustrated, because nobody will guide them when they play alone, and do not assume they are playing it wrong. After the session, do not take specific suggestions at face value; look for the underlying cause behind them. Record what players do, such as where they fail, which pickups they miss and which options they choose, and look closely where most players behave the same way. Crash dumps and an in-game bug report with a screenshot help capture failures.
- **Signals:** playtest; don't help them; feedback
- **Versions:** General practice.
- **Self-check (static):** Review playtest notes and confirm sessions were unaided and that findings are tied to observed behaviour. Pass when: Playtest findings come from unaided observation and recorded behaviour.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange accepted answer: do not help testers, because frustration is the top thing to check, and designers watching where people get stuck is very useful.
  - Same answer: specific suggestions from questionnaires are usually not wise to take at face value; find the root cause triggering the responses.
  - Same answer: track what players do, such as where they die or which pickups they miss, and investigate areas where everybody behaves alike.
- **Trade-off:** Not helping can frustrate testers, so explain beforehand that the session observes unaided play.
- **Sources:** [1](https://gamedev.stackexchange.com/q/1993)
- **Linked challenges:** `pairs_with` `ch_creator_cannot_judge_own_game_fun_objectively`: Both concern getting reliable playtest feedback.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A creator judges whether the game is fun by playing it alone, which misses problems new players meet (`ch_creator_cannot_judge_own_game_fun_objectively`)
- **Symptom:** The game feels fine to me, but new players get confused or bored.
- **Failure class:** script_errors
- **Root cause:** The creator knows the intended controls and goals, so their own play cannot reveal what a new player does not understand.
- **Fix:** Play your own game often to check that features work, but test whether it is fun and clear with people who have not played it. No special lab is needed: hand the game to someone and take notes while they play. In early stages, almost anyone who has not seen the game gives useful information.
- **Signals:** playtesting your own game; fun
- **Versions:** General practice.
- **Self-check (static):** Check that fun and clarity were tested with people who had not played the game before. Pass when: At least one playtest with new players is recorded for each major build.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange accepted answer: you cannot be objective playtesting your own game; play it to make sure features work, but recruit new people to test fun.
  - Same answer: playtesting does not need an elaborate setup; hand the device to someone and take notes while they play.
  - Same answer: in early stages, useful information comes from anyone playing the game.
- **Trade-off:** Outside testers need a build that runs without the creator's help.
- **Sources:** [1](https://gamedev.stackexchange.com/q/25540)
- **Linked challenges:** `pairs_with` `ch_playtest_observer_does_not_coach_and_reads_behaviour`: Both concern reliable playtest feedback.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A Unity test fails Assert.IsNull on a destroyed object because the assertion checks for real null, not Unity's destroyed pseudo-null (`ch_unity_isnull_assertion_fails_for_destroyed_object`)
- **Symptom:** My test says a destroyed object is not null, even though comparing it with null in game code says it is null.
- **Failure class:** script_errors
- **Root cause:** Unity keeps a destroyed object wrapper that compares equal to null only through its overloaded operator, so checks that test reference identity see a live object.
- **Fix:** A destroyed Unity object is not a real null reference; Unity overloads == so that destroyed objects compare equal to null. Assert.IsNull checks for real null, so it fails for destroyed objects. In tests, assert with the overloaded comparison, for example Assert.IsTrue(obj == null). DestroyImmediate marks the object destroyed immediately, while Destroy does so at the end of the frame.
- **Signals:** Assert.IsNull; pseudo-null; MissingReferenceException
- **Versions:** Reported on Unity.
- **Self-check (runtime):** Run tests that destroy objects and check for destroyed state. Pass when: Tests correctly detect destroyed objects.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange accepted answer: Unity has real null and pseudo-null, a destroyed object that compares equal to null through an overloaded operator.
  - Same answer: ReferenceEquals(destroyedObject, null) returns false, and accessing members gives MissingReferenceException rather than a null reference exception.
  - Same answer: Assert.IsNull likely checks for real null instead of using the overloaded operator.
- **Trade-off:** Using == null in assertions matches Unity behaviour but differs from normal C# null checks.
- **Sources:** [1](https://gamedev.stackexchange.com/q/115716)
- **Linked challenges:** `same_root_cause` `fm_destroyed_unity_object_compares_unequal_with_csharp_null`: Both come from Unity destroyed objects that are not real null.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Test and development-only assets ship in the release build because nothing marks them as development-only (`ch_development_only_assets_excluded_from_release_builds`)
- **Symptom:** Test textures or debug content appear in the released game, or bloat the download.
- **Failure class:** build_publish_toolchain
- **Root cause:** Without a marker that the build understands, test content is packaged like game content.
- **Fix:** Use a naming convention for development-only assets, such as a leading underscore on file or folder names, and make the game's file loading and directory listing skip those names outside development mode. Keep test assets in the same repository as game data so they stay versioned, while release builds leave them out.
- **Signals:** development-only; underscore prefix; test assets
- **Versions:** General practice.
- **Self-check (build):** List the files in the release package and search for development-only names. Pass when: No development-only asset is included in the release package.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange accepted answer: development-only files were prefixed with an underscore, and the convention was supported in the game's directory listing and file opening code.
  - Same answer: test and development-only assets were checked into the same repository as the real game data.
  - Same answer: the convention was easy to use with tools such as grep and simple for everyone to understand.
- **Trade-off:** A naming convention depends on everyone following it, so a build check should verify it.
- **Sources:** [1](https://gamedev.stackexchange.com/q/7234)
- **Linked challenges:** `pairs_with` `fm_cooked_build_missing_runtime_referenced_assets`: Both concern which assets end up in a build.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A multiplayer server is not tested under many simultaneous players because each test client needs a full game window (`ch_headless_clients_stress_test_multiplayer_server`)
- **Symptom:** I cannot tell whether my server holds up with many players.
- **Failure class:** performance_memory
- **Root cause:** Rendering is the expensive part of a client, so removing it lets one machine simulate many players against the server.
- **Fix:** Build a headless client: a client driven by scripted or AI input with graphics disabled, so many copies can run on one machine or on servers. Run a supervisor that starts, monitors and stops the clients, logs results and reruns clients after crashes.
- **Signals:** headless client; stress test; supervisor
- **Versions:** General practice.
- **Self-check (measure):** Run the target number of headless clients against the server and record server tick time, errors and disconnects. Pass when: The server stays within its tick budget with the target number of clients and no errors.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange accepted answer: a headless client is an AI-driven client with graphics bypassed, so many copies can run on one machine or on servers.
  - Same answer: a supervisor above the clients starts, monitors and stops them, logs, and reruns after client crashes.
- **Trade-off:** Headless clients test server load and logic but not rendering or real player behaviour.
- **Sources:** [1](https://gamedev.stackexchange.com/q/29095)
- **Linked challenges:** `pairs_with` `ch_browser_multiplayer_test_stalls_when_window_unfocused`: Both concern testing multiplayer with several clients.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Testing a browser multiplayer game with two windows fails because the unfocused window stops updating (`ch_browser_multiplayer_test_stalls_when_window_unfocused`)
- **Symptom:** When I switch to the second game window, the first one stops updating, so I cannot watch both players.
- **Failure class:** performance_memory
- **Root cause:** Engines pause their loop when unfocused to save resources, which stops one client of a local multiplayer test.
- **Fix:** requestAnimationFrame itself does not pause when a window loses focus; game engines often add that pause. Check the engine's documentation for an option that keeps the game running when unfocused, and turn it off for multiplayer testing. Two visible windows side by side also avoid the problem.
- **Signals:** loses focus; requestAnimationFrame; pauses
- **Versions:** General browser behaviour.
- **Self-check (runtime):** Open two clients, focus each in turn, and check that the other keeps updating. Pass when: Both clients keep updating regardless of focus during testing.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question: in a browser multiplayer game, a window that lost focus stopped running requestAnimationFrame calls, pausing the game.
  - Accepted answer: by default requestAnimationFrame does not pause when switching focus; the game engine probably adds this behaviour, and it can probably be turned off.
- **Trade-off:** Keeping unfocused games running uses more CPU during normal play.
- **Sources:** [1](https://gamedev.stackexchange.com/q/175501)
- **Linked challenges:** `pairs_with` `ch_headless_clients_stress_test_multiplayer_server`: Both concern testing multiplayer with several clients.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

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

### D14.1 Headless, automated and smoke testing

**Nodes:** `ch_luau_circular_require_boot_failure`, `ch_luau_cyclic_export_beta_limits`, `ch_luau_cyclic_toplevel_access`, `ch_luau_embedder_cycle_placeholder`, `ch_playwright_screenshot_environment_drift`, `ch_playwright_screenshot_diff_tolerance`, `ch_headless_chromium_webgl_swiftshader_optin`, `ch_headless_webgl_black_screenshot_buffer`

Headless checks fail in two very different ways: code that never boots, and pictures that cannot be trusted. On the boot side, Roblox raises 'Requested module was required recursively' when ModuleScripts require each other, and the repo's own boot-integrity notes record a circular require between RoundService and VictoryFinaleService that killed the server Main script before remotes were created, leaving client HUD scripts waiting forever; lint and type checks missed it, so a static require-graph check runs first as Tier 0, though dynamic requires are not resolved statically. Luau's December 2026 recap says cyclic requires now work only if every module in the cycle uses export and cross-module access happens inside functions that run after loading, and it still recommends avoiding cycles. The RFC adds a placeholder table guarded by a CyclicDependencyError metatable, and notes classes are defined at the top level, which makes cycles harder. A third-party reference checked on 2026-12-06 listed Luau Modularity (DevForum topic 4988432) as a Studio beta with RolloutPercent 0 that published games must not rely on. Lute issue 1274 shows a host can break cycles by itself: its loader resumed modules with zero arguments, the placeholder was nil, and the cycle failed with 'attempt to index nil with Value'; the handshake also changed between Luau 0.731 and 0.732. On the picture side, Playwright warns that rendering varies with OS, hardware, battery versus adapter and headless mode, takes screenshots until two consecutive frames match, and names baselines by browser and platform. pixelmatch threshold defaults to 0.2 and maxDiffPixels is unset by default; stylePath hides volatile elements and moving the mouse to (-1,-1) avoids hover states. Headless WebGL is fragile: Chromium deprecated automatic SwiftShader fallback and requires --enable-unsafe-swiftshader; on macOS arm64, --headless --enable-gpu screenshots had no WebGL until --use-angle was added; chrome-headless-shell on GPU-less macOS failed even with --use-angle --enable-unsafe-swiftshader after a regression. A vendor blog adds that a cleared drawing buffer can make a correct WebGL frame screenshot black unless preserveDrawingBuffer is true.

**Meta-thought:** A headless pass is only evidence about the runtime and renderer that produced it. For Luau, the loader contract (Roblox versus a standalone runtime, export versus return) decides whether a cycle is an error, a placeholder or a nil. For browser canvases, the GPU path, the drawing-buffer setting and the baseline environment decide whether a black or different image is a game bug or a test-rig bug. Smoke tests should assert their own preconditions, such as 'a WebGL context exists' and 'the renderer is the expected one', before judging the game.

### D14.2 Playtest routes, edge cases and interruption testing

**Nodes:** `ch_bot_playtest_fail_vs_inconclusive`, `ch_bot_playtest_teleport_invalid_verdict`, `ch_bot_balance_random_agent_chance`, `ch_tile_seam_ghost_collision_snag`, `ch_godot_tile_corner_snag_tuning`, `ch_godot_capsule_slope_corner_stall`, `ch_godot_circle_corner_drift_zero_velocity`, `ch_godot_characterbody3d_corner_wedge`, `ch_godot_slide_collision_read_after_signal`, `ch_save_mid_cutscene_actionlist_lost`, `ch_save_completion_callback_missing`, `ch_roblox_equipped_tool_missing_on_save`, `ch_free_save_transient_state`, `ch_remote_handler_yield_double_submit`, `ch_idempotency_key_retry_grants`, `ch_reconnect_session_lock_stale_load`, `ch_trade_disconnect_partial_transaction`, `ch_remote_undelivered_on_disconnect`, `ch_proton_cloud_save_blank_prefix`, `ch_steam_deck_suspend_dynamic_cloud_sync`, `ch_windows_handle_leak_soak`, `ch_unity_tempjob_leak_detection_gaps`

Playtest routes are about reaching states players actually reach, then interrupting them. Bot validation: the iv4XR paper separates fail from inconclusive by coverage, so a missing entity is a failure only if all navgraph vertices were explored, and it warns that teleporting a test agent to a target can give a wrong verdict when the target is unreachable from the start. It flags corner cheat spots as border vertices whose outgoing border edges form an angle under, for example, 150 degrees. The balance paper ran 180-second sessions twice and took the median, and treats a random agent scoring better than trained agents as a sign the game rewards chance over skill. Collision: Box2D chain ghost vertices prevent seam hits, and Brian Semrau's presolve fix disables a face-face contact for one frame when its normal opposes player velocity and its contact area is under 4.0 * b2_linearSlop. Godot CharacterBody2D defaults are max_slides 4, safe_margin 0.08, floor_snap_length 1.0 and floor_max_angle 45 degrees; practitioner advice for tile seams favors capsules, yet a Godot 4.7 report found a capsule stalling on uphill slope corners and a rectangle fixing it. A circle collider in floating mode kept sliding around corners with velocity (0, 0) until movement was skipped at zero velocity. A CharacterBody3D wedged in a corner with is_on_floor() false improved when floor max angle went to 60 degrees and safe margin from 0.001 m to 0.04 m. Saves: Adventure Creator does not save ActionList progress, so a mid-cutscene save reloads into gameplay; a custom save handler that never called OnFinishSaveRequest left the game in cutscene state. A Roblox tool equipped on leave is missing from Backpack, and StarterGear was the accepted fix. Double submits: Roblox orders RemoteEvent handlers by when they start, so a handler that yields can let the next request start before it records the grant. PlayFab keeps an IdempotencyId for 14 days and returns the original result on retry. Reconnects: session locks stop a second server loading stale data, and trade threads recommend locking inventories, cancelling on disconnect and repairing incomplete transactions on join. Messages not delivered before a client leaves are lost. Proton issue 8768 reports first launches blanking Steam Cloud saves, and Steam Deck suspend uploads cloud saves for dynamic sync.

**Meta-thought:** Most edge-case bugs here are timing bugs in disguise: a handler yields between check and grant, a save happens between two halves of a transition, a second server loads between another server's load and save, or a disconnect lands between delivery and processing. A good playtest route therefore names the moment of interruption, not just the feature: save while equipped, leave while trading, mash while the first request is still yielding, suspend while another device plays. Collision routes are the exception, where geometry and shape choice matter more than timing, and the same shape can help one case and hurt another.

### D14.4 Crash reporting, logs and device compatibility matrices

**Nodes:** `ch_godot_logger_release_script_errors`, `ch_godot_log_file_release_flush`, `ch_godot_crash_backtrace_needs_symbols`, `ch_roblox_server_oom_snapshot_treemap`, `ch_steam_deck_proton_compat_test_matrix`

Crash evidence is only as good as what the build chose to record. Godot Logger backtraces are present in editor and debug builds by default, but release builds need debug/settings/gdscript/always_track_call_stacks. Logger callbacks may run on other threads at the same time, so they need a Mutex, and printing or pushing errors inside them can recurse infinitely. _log_message is not called for push_error and push_warning, which arrive through _log_error. Desktop logs default to user://logs/godot.log with up to 5 rotated files. In release exports stdout is flushed to the log only on exit or crash, while stderr from printerr, push_error and push_warning is flushed every time; application/run/flush_stdout_on_print changes that. A forum Logger tutorial buffers writes (example size 10) and warns that bigger buffers risk losing messages on crash. Crash backtraces are usable only when the binary has debugging symbols, and official Godot binaries do not, so custom builds are needed; the previous session's log can be scanned on the next start for 'Program crashed with signal'. Roblox server out-of-memory snapshots can be filtered by place version and server uptime; a crash within minutes of startup suggests an acute initialization spike, and the docs' example treemap shows ParticleEmitter at 50% of the Clouds node. For device matrices, Steamworks marks a game Unsupported when it fails because of Proton or hardware incompatibility, tracks Proton-specific blocking bugs and re-tests after fixes, and recommends Deck native resolutions of 1280x800 (preferred) or 1280x720; display tests are skipped for Steam Machine.

**Meta-thought:** Release builds trade diagnostic detail for speed: no script backtraces, delayed stdout flush, no debug symbols. A crash-reporting plan should decide before release which of those to turn back on, and keep symbol files matched to each build. Compatibility results are per device and per compatibility layer, so a Deck result does not stand in for Steam Machine or for a different Proton version.

### Wave 10 Script errors and silent non-execution failures (script_errors)

**Nodes:** `fm_process_global_logger_breaks_later_test_apps`

Headless Bevy tests fail together when a plugin installs process-wide state. LogPlugin sets the global tracing subscriber once, so a second App built with DefaultPlugins in the same test process panics. The fix is to disable LogPlugin in tests or use MinimalPlugins plus only the plugins the test needs.

**Meta-thought:** Run the whole test binary, not one test at a time, and treat process-global setup such as the tracing subscriber as shared state between tests.

### Wave 10 Build, publish and toolchain failures (build_publish_toolchain)

**Nodes:** `fm_store_data_safety_declaration_omits_sdk_collection`, `fm_upgrade_behavior_change_survives_successful_compile`, `fm_test_asserts_unguaranteed_task_result_order`, `fm_ci_check_depends_on_external_site_response`

Store and upgrade failures this wave come from a check that looks only at the project's own files. The Data safety form must include data collected by SDKs, and an ad SDK can merge the advertising ID permission into the manifest by default, so the uploaded build can disagree with a form filled from the project manifest. Engine upgrades can also change behavior while the project still compiles: stored path formats, default settings, serialization and tuned physics or query results. Flaky CI also comes from checks that assert something the system does not promise or does not control: a Bevy doc test asserted an order of nested-task results that is nondeterministic, and a CI link check failed when an outside documentation site returned 403 to CI runners. The fixes removed the unguaranteed order assertion, and ignored the refusing host or stopped the outside-link check from blocking merges.

**Meta-thought:** Two checks catch most of these: a pre-upload comparison of the merged manifest and SDK list against the Data safety answers, and an upgrade check that reads behavior-change notes and compares reference runs instead of stopping at a clean compile. For flaky CI, rerun the suite many times, then ask whether each intermittent failure asserts an unguaranteed order or depends on an outside site's response.

### Wave 14 Performance and memory failures (performance_memory)

**Nodes:** `ch_headless_clients_stress_test_multiplayer_server`, `ch_browser_multiplayer_test_stalls_when_window_unfocused`

Multiplayer tests need headless clients, and browser clients can pause when unfocused.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 14 Script errors and silent non-execution failures (script_errors)

**Nodes:** `ch_playtest_observer_does_not_coach_and_reads_behaviour`, `ch_creator_cannot_judge_own_game_fun_objectively`, `ch_unity_isnull_assertion_fails_for_destroyed_object`, `ch_unfinished_game_stalls_without_good_enough_playable_release`, `ch_feature_creep_without_basic_design_wastes_prototypes`, `ch_prototype_tool_chosen_for_iteration_speed`

Playtests mislead when observers coach testers or creators judge fun alone, and unfinished games stall without a good-enough playable build. Prototypes lose direction without a basic design, and Unity null assertions miss destroyed objects.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 45 domain synopsis: D14

D14: Studio test modes and visual checks can run a different saved version, report ambiguous states, or include or miss UI.

**Domain meta-thought (steward-D14):** Save before Team Test, query the specific Studio state, and check screenshot and input options directly.

### Wave 45: Roblox Studio test modes and simulation state (syn_D14_2_w45)

*D14.2 Edge-Case Playtest Routes & Automated Playthroughs; synthesized for lead-D14-2 and steward-D14.*

Studio test APIs report states that are easy to misread. Team Test runs the version saved when the test started. LogService:GetLogHistoryAsync() is available only during Team Test. RunService:IsRunning() and IsEdit() are both false while paused. Stopping a simulation with RunService:Stop() keeps simulation changes. IsRunMode() is false when the simulation was started with RunService:Run().

**Setup conditions:** roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_team_test_runs_version_saved_when_started`, `ch_roblox_getloghistoryasync_only_during_team_test`, `ch_roblox_isrunning_and_isedit_both_false_while_paused`, `ch_roblox_runservice_stop_keeps_simulation_changes`, `ch_roblox_isrunmode_false_when_started_with_runservice_run`.

**Backlog assignments:** `D14.2-011`.

**Meta-thought:** Save before Team Test, and identify the Studio state with the specific method for that state rather than assuming edit and run are opposites.

**Hypotheses:** 

### Wave 45: Visual and input checks that miss GUI or layers (syn_D14_3_w45)

*D14.3 Independent Fresh-Context Review & Visual Verification; synthesized for lead-D14-3 and steward-D14.*

Visual verification can include or miss UI. Roblox screenshot HUD options hide GUI only when both hide options are set. Phaser DOM Elements are not clipped correctly when the camera size differs from the canvas. Phaser Layer.setInteractive() does nothing, so a layer is not an input target.

**Setup conditions:** phaser (4.3.0), roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_screenshothud_gui_free_flag_needs_both_hide_options`, `ch_phaser_dom_elements_not_clipped_when_camera_size_differs`, `ch_phaser_layer_setinteractive_does_nothing`.

**Backlog assignments:** `D14.3-008`.

**Meta-thought:** Check screenshot options and input targets directly instead of assuming a container or capture flag behaves like its children.

**Hypotheses:** 

### Wave 45 cross-domain links

- `ch_roblox_team_test_runs_version_saved_when_started` (D14) **pairs_with** `fm_roblox_playtest_agent_false_pass_coverage_caps` (D04): Both concern what a Roblox playtest actually runs.
- `ch_roblox_team_test_runs_version_saved_when_started` (D14) **pairs_with** `fm_roblox_studio_mcp_edit_during_playtest_and_save` (D04): Both concern edits and saved versions during Studio tests.
- `ch_roblox_runservice_stop_keeps_simulation_changes` (D14) **pairs_with** `fm_roblox_studio_mcp_edit_during_playtest_and_save` (D04): Both concern changes that persist from Studio simulation.
- `ch_roblox_isrunmode_false_when_started_with_runservice_run` (D14) **pairs_with** `ch_roblox_player_isverified_always_false_in_studio` (D16): Both concern Studio-only values that differ from expectations.
- `ch_roblox_screenshothud_gui_free_flag_needs_both_hide_options` (D14) **pairs_with** `fm_roblox_studio_mcp_play_screenshot_missing_ui` (D04): Both concern Roblox screenshots and UI visibility.
- `ch_phaser_dom_elements_not_clipped_when_camera_size_differs` (D14) **pairs_with** `fm_clipping_silently_disabled_by_rotation` (D11): Both concern clipping that does not apply as expected.
- `ch_phaser_layer_setinteractive_does_nothing` (D14) **pairs_with** `fm_ui_hit_test_gated_by_render_or_pointer_state` (D11): Both concern UI input that does not respond.
- `ch_phaser_layer_setinteractive_does_nothing` (D14) **pairs_with** `ch_phaser_invisible_camera_skips_input_tests` (D02): Both concern Phaser input checks.

### Wave 49 domain synopsis: D14

D14: Input, timing, loading and rendering checks can report wrong pointer states, run timers early or late, stall after one failure, or break on OffscreenCanvas and Studio-only test environments.

**Domain meta-thought (steward-D14):** Test failure paths, idle and cancelled input, and the environments where automated tests are enabled.

### Wave 49: Input, timing and device testing problems found in playtests (syn_D14_2_w49)

*D14.2 Edge-Case Playtest Routes & Automated Playthroughs; synthesized for lead-D14-2 and steward-D14.*

Playtests reveal input and timing bugs that depend on device state. Phaser pointer positions were wrong under CSS transforms, setPollAlways hit-tested a parked inactive touch pointer, leftButtonReleased returned true on press, a timer callback that removed an event skipped the next timer, and the FPS limiter counted a remainder twice so game time ran fast. three.js TrackballControls could pinch-zoom the wrong way and stay stuck after pointercancel. Roblox Studio's Controller Emulator lets VR head and hand poses be tested without a headset.

**Setup conditions:** phaser (Phaser 4.3.0 source 8ae5a21), roblox (creator-docs 5ed90bf), threejs (three.js source 631b2cb, after r188).

**Nodes:** `ch_phaser_pointer_position_wrong_with_css_transformed_canvas`, `ch_phaser_poll_always_phantom_pointer_events_at_world_origin`, `ch_phaser_left_button_released_true_on_press`, `ch_phaser_clock_skips_next_timer_when_callback_removes_event`, `ch_phaser_fps_limit_makes_game_time_run_fast`, `ch_threejs_trackball_pinch_wrong_direction_and_pointercancel_stuck`, `ch_roblox_controller_emulator_vr_poses_without_headset`.

**Backlog assignments:** `D14.2-012`.

**Meta-thought:** Test input with transformed canvases, idle pointers, cancelled pointers and timer callbacks that remove events, and compare game time with real time.

**Hypotheses:** 

### Wave 49: Automated tests and loading or rendering failures at startup (syn_D14_1_w49)

*D14.1 Tier 0 Boot Integrity & Headless Test Runners; synthesized for lead-D14-1 and steward-D14.*

Automated checks and startup paths fail when an error leaves state stuck or an environment differs from the usual one. Roblox TestService runs only in Studio playtests and Team Test, with a default 30-second timeout and one run at a time. PixiJS background loading stalled forever after one failed asset, a rejected render target bind made a later stencil mask crash, and OffscreenCanvas renderers broke DOMContainer and text measurement on some hosts.

**Setup conditions:** pixijs (PixiJS 8.24.0 source faa85b9), roblox (creator-docs 5ed90bf).

**Nodes:** `ch_roblox_testservice_automated_luau_tests_in_studio`, `ch_pixijs_background_loader_stalls_after_failed_asset`, `ch_pixijs_stencil_mask_crash_after_rejected_render_target_bind`, `ch_pixijs_domcontainer_throws_on_offscreencanvas`, `ch_pixijs_text_measurement_fails_when_offscreencanvas_cannot_measure`.

**Backlog assignments:** `D14.1-008`.

**Meta-thought:** Test failure paths, not only success paths, and run automated tests in the environment where they are enabled.

**Hypotheses:** 

### Wave 49: Event dispatch and layout refresh regressions (syn_D14_5_w49)

*D14.5 Playtesting Practice, Performance & Compatibility Regression; synthesized for lead-D14-5 and steward-D14.*

Some regressions repeat work or events. A PixiJS parent's on-property handler ran twice for one child event, once while capturing and once while bubbling. Phaser ScaleManager compared page coordinates with viewport coordinates, so after scrolling it refreshed bounds on every interval.

**Setup conditions:** phaser (Phaser 4.3.0 source 8ae5a21), pixijs (PixiJS 8.24.0 source faa85b9).

**Nodes:** `ch_pixijs_parent_on_handler_runs_twice_per_child_event`, `ch_phaser_scale_manager_refreshes_bounds_every_interval_after_scroll`.

**Backlog assignments:** `D14.5-010`.

**Meta-thought:** Count handler calls and refreshes in regression tests, and compare coordinate systems before comparing positions.

**Hypotheses:** 

### Wave 49 cross-domain links

- `ch_roblox_controller_emulator_vr_poses_without_headset` (D14) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_pixijs_background_loader_stalls_after_failed_asset` (D14) **pairs_with** `ch_phaser_loader_gives_up_too_quickly_on_flaky_network` (D16): Both are web asset loading failures after a failed request.

### Wave 53 domain synopsis: D14

**OpenXR state must be read from the runtime, not assumed (syn_D14_agnostic_w53):** Conformance automation, user presence, visibility masks and eye gaze can be delayed, unavailable or inactive. Check the reported state and handle the missing case.

**Nodes:** `ch_openxr53_conformance_automation_state_change_not_guaranteed`

**Cocos Creator fixes may be on the v3.8.9 branch but not in 3.8.8 (syn_D14_cocos_w53):** Layout, sliders, tilemaps, particles, meshes and native iOS builds fail in specific cases. Check whether the installed version contains the fix, and treat unmerged workarounds as consider-but-test.

**Nodes:** `ch_cocos53_vec3_equals_differs_from_vec2_and_vec4`, `ch_cocos53_texture_image_dependency_refs_not_balanced`, `ch_cocos53_skinned_mesh_batch_renderer_accessor_recursion`

**PixiJS and @pixi/sound fixes depend on the installed release (syn_D14_pixijs_w53):** Audio state, filters, textures, hit tests and WebGPU paths fail in specific cases. Update to a build that contains the fix, and keep a regression check for the reported case.

**Nodes:** `ch_pixijs53_empty_polygon_bounds_not_finite`, `ch_pixijs53_graphics_destroy_leaks_or_double_destroys_context`, `ch_pixijs53_shared_webgpu_buffer_update_missed_by_second_renderer`, `ch_pixijs53_safari_27_webgpu_transient_msaa_device_lost`, `ch_pixijs53_accessible_text_ignored_for_buttons_and_recycled_elements`, `ch_pixijs53_tab_cannot_activate_accessibility_on_fresh_page`

**Roblox Studio simulation and sound settings can mislead tests or players (syn_D14_roblox_w53):** Network Simulator presets apply only after Apply, and sound roll-off and volume settings can sound abrupt or overwhelming. Check the setting before trusting the result.

**Nodes:** `ch_roblox53_network_simulator_preset_not_applied_until_apply`, `ch_roblox53_ideal_fiber_preset_adds_latency`, `ch_roblox53_temporary_text_limit_from_non_chat_surfaces`

**Unreal tests and audio depend on setup, plugins and collision (syn_D14_unreal_w53):** Automation tests need independent setup, and occlusion, volumes and ambient loops depend on settings. Check the documented requirement before changing the scene.

**Nodes:** `ch_unreal53_automation_test_assumes_previous_state`, `ch_unreal53_functional_test_starts_before_setup_finishes`, `ch_unreal53_screenshot_test_first_run_needs_ground_truth`

**WebGL context settings and restore timing are not always what the game requested (syn_D14_webgl_w53):** WebGL 1 may ignore depth, stencil and antialias requests, and restoreContext is not immediate. Read the actual attributes and wait for the restored event.

**Nodes:** `ch_webgl53_webgl1_depth_stencil_antialias_attributes_may_be_ignored`, `ch_webgl53_restore_context_not_immediate`

**Wave 53 cross-domain links:**

- `ch_pixijs53_graphics_destroy_leaks_or_double_destroys_context` (D14) **pairs_with** `ch_pixijs53_blurfilter_destroy_leaves_blur_passes` (D10): Both are PixiJS destroy paths that leak or double-free GPU resources.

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
- `ch_agent_team_director_gates_fact_checker` (D17) **pairs_with** `ch_godot_headless_ci_exit_zero` (D14): Passing results that did not run checks.
- `ch_double_login_and_server_transfer_rollback_dupe` (D06) **pairs_with** `ch_reconnect_session_lock_stale_load` (D14): Session locking and stale loads on fast reconnects or server transfers (D14).
- `ch_free_save_transient_state` (D14) **pairs_with** `ch_mobile_suspend_save_lifecycle` (D05): Suspend can trigger saves mid-action.
- `ch_godot_agent_parse_check_runtime_legacy` (D17) **pairs_with** `ch_godot_headless_ci_exit_zero` (D14): Headless Godot failures that exit 0.
- `ch_godot_characterbody3d_corner_wedge` (D14) **pairs_with** `ch_character_skin_and_predictive_contacts` (D06): Contact margins affect wedging.
- `ch_godot_characterbody3d_corner_wedge` (D14) **pairs_with** `ch_unity_character_controller_tuning` (D06): Similar controller tuning in Unity.
- `ch_headless_chromium_webgl_swiftshader_optin` (D14) **pairs_with** `ch_webgl_context_lost_restore` (D05): Blank canvases also come from lost contexts.
- `ch_headless_chromium_webgl_swiftshader_optin` (D14) **pairs_with** `tool_playwright_pygame_headless_qa` (router): Headless renderers can miss GPU-specific failures.
- `ch_idempotency_key_retry_grants` (D14) **pairs_with** `ch_roblox_processreceipt_idempotency` (D16): Roblox PurchaseId plays the same role.
- `ch_playwright_screenshot_environment_drift` (D14) **pairs_with** `tool_playwright_pygame_headless_qa` (router): Existing headless visual QA resource.
- `ch_proton_cloud_save_blank_prefix` (D14) **pairs_with** `ch_cloud_save_rollback_known_good` (D16): Recovery needs a known-good save.
- `ch_proton_cloud_save_blank_prefix` (D14) **pairs_with** `fm_save_path_redirected_by_cloud_sync` (D05): Cloud sync can change which save is used.
- `ch_quest_frame_budget_stale_frames` (D18) **pairs_with** `ch_quest_functional_vrc_failures` (D14): Store review checks.
- `ch_reconnect_session_lock_stale_load` (D14) **pairs_with** `ch_roblox_session_lock_shutdown` (D12): Existing session-lock and shutdown node.
- `ch_reconnect_session_lock_stale_load` (D14) **pairs_with** `fm_roblox_bindtoclose_cutoff` (D12): Shutdown flush has a time limit.
- `ch_remote_handler_yield_double_submit` (D14) **pairs_with** `ch_remote_token_bucket_rate_limit` (D12): Rate limits slow spam but do not make handlers atomic.
- `ch_remote_handler_yield_double_submit` (D14) **pairs_with** `ch_roblox_processreceipt_idempotency` (D16): Purchase grants need the same idempotent record.
- `ch_reviewer_not_run_is_not_pass` (D17) **pairs_with** `ch_godot_headless_ci_exit_zero` (D14): A check that did not run can look like success.
- `ch_save_completion_callback_missing` (D14) **pairs_with** `ch_atomic_save_write_recovery` (D05): Save completion must be known before trusting a write.
- `ch_save_mid_cutscene_actionlist_lost` (D14) **pairs_with** `ch_save_schema_versioning` (D05): Saved sequence state must be versioned.
- `ch_steam_deck_proton_compat_test_matrix` (D14) **pairs_with** `ch_steam_deck_verification` (D16): Verified criteria overlap the test matrix.
- `ch_steam_deck_suspend_dynamic_cloud_sync` (D14) **pairs_with** `ch_cloud_save_conflict_resolution` (D16): Resume can surface a cloud conflict.
- `ch_steam_deck_suspend_dynamic_cloud_sync` (D14) **pairs_with** `ch_mobile_suspend_save_lifecycle` (D05): Suspend timing also matters on mobile.
- `ch_tile_seam_ghost_collision_snag` (D14) **pairs_with** `ch_mesh_internal_edge_ghosts` (D06): Same internal-edge problem on 3D meshes.
- `ch_tile_seam_ghost_collision_snag` (D14) **pairs_with** `ch_rigid_body_stability` (D06): Contact stability affects snagging.
- `ch_trade_leave_before_save_duplication` (D06) **pairs_with** `ch_trade_disconnect_partial_transaction` (D14): Same mid-trade disconnect duplication, written from the QA test-route side (D14).
- `ch_visionos_frame_rate_budget` (D18) **pairs_with** `ch_ios_compat_mode_review_devices` (D14): Vision Pro review devices.
- `fm_addressables_bundle_metadata_many_small_bundles` (D13) **trades_off_against** `ch_addressables_bundle_refcount_soak` (D14): Pack Separately lets released assets unload, but multiplies per-bundle metadata.
- `fm_client_script_error_leaves_default_gui` (D11) **same_root_cause** `fm_roblox_server_boot_crash_wrong_spawn_no_hud` (D14): A startup error silently stops later setup.
- `fm_concurrent_item_actions_not_atomic` (D06) **same_root_cause** `ch_idempotency_key_retry_grants` (D14): Idempotency keys for retries.
- `fm_concurrent_item_actions_not_atomic` (D06) **same_root_cause** `ch_remote_handler_yield_double_submit` (D14): Yielding handler lets the next request start.
- `fm_cross_platform_replay_hash_mismatch` (D12) **pairs_with** `ch_desync_replay_divergence_tooling` (D14): Replay divergence tooling.
- `fm_godot_web_instance_uniforms_shaders_stop` (D08) **pairs_with** `ch_godot_orphan_node_leak` (D14): The same thread first found an orphan leak that was not the shader cause.
- `fm_queue_lane_gaps_and_snag_corners` (D07) **pairs_with** `ch_tile_seam_ghost_collision_snag` (D14): Snagging on seams.
- `fm_roblox_player_connections_survive_leave` (D13) **pairs_with** `ch_soak_test_memory_leaks` (D14): Soak testing reveals growth over long sessions.
- `fm_roblox_server_boot_crash_wrong_spawn_no_hud` (D14) **pairs_with** `ch_roblox_waitforchild_no_timeout` (D05): Clients hang on the missing remotes folder.
- `fm_roblox_server_boot_crash_wrong_spawn_no_hud` (D14) **same_root_cause** `fm_roblox_circular_module_require` (D05): A circular module require stops the boot sequence.
- `fm_save_timing_gap_duplicates_moved_items` (D06) **same_root_cause** `ch_trade_disconnect_partial_transaction` (D14): Disconnect mid-transfer duplicates or loses items.
- `fm_store_purchase_granted_before_finalized_or_reversed` (D16) **same_root_cause** `ch_idempotency_key_retry_grants` (D14): Order ID acts as the idempotency key.
- `fm_unity_batchmode_hides_logs_and_failed_build_exit` (D17) **same_root_cause** `ch_godot_headless_ci_exit_zero` (D14): Same principle: exit code 0 does not prove the headless run succeeded.
- `fm_unity_batchmode_hides_logs_and_failed_build_exit` (D17) **same_root_cause** `ch_godot_test_framework_cli_traps` (D14): A test runner can exit 0 when no test ran.
- `fm_unreliable_message_dropped_without_handler_or_oversize` (D12) **pairs_with** `ch_remote_undelivered_on_disconnect` (D14): Reliable Roblox remotes queue until a handler connects; unreliable ones do not.
- `fm_wasm_fragmentation_oom_scene_transition` (D13) **pairs_with** `ch_soak_test_memory_leaks` (D14): Transition loops reveal growth and fragmentation.
- `ch_soak_test_memory_leaks` (D14) **same_root_cause** `fm_threejs_shadow_internal_depth_material_not_disposed` (D13): Repeated load and dispose loops are the shared detection method for these growth failures.
- `fm_babylon_instantiate_models_duplicates_skeletons_leak` (D13) **pairs_with** `ch_soak_test_memory_leaks` (D14): Soak loops reveal growth.
- `fm_bevy_asset_unloaded_when_last_handle_dropped` (D13) **pairs_with** `ch_addressables_bundle_refcount_soak` (D14): Reference-counted asset lifetimes in Unity Addressables.
- `fm_ci_test_run_exit_status_not_propagated` (D04) **same_root_cause** `ch_godot_headless_ci_exit_zero` (D14): Godot headless runs likewise exit 0 on failure.
- `fm_ci_test_run_exit_status_not_propagated` (D04) **same_root_cause** `ch_godot_test_framework_cli_traps` (D14): Godot test frameworks likewise exit 0 when no tests ran; Unreal adds exit codes that differ by platform.
- `fm_cross_channel_state_and_event_order_not_guaranteed` (D12) **pairs_with** `ch_remote_handler_yield_double_submit` (D14): Ordering within RemoteEvents applies to handler start only.
- `fm_frame_step_tool_advances_no_game_tick` (D14) **same_root_cause** `ch_godot_agent_scripted_playtest` (D17): Both concern scripted Godot playtests that must advance physics frames deliberately.
- `fm_godot_web_sample_playback_memory_leak` (D10) **pairs_with** `ch_soak_test_memory_leaks` (D14): Soak tests catch audio playback memory growth.
- `fm_low_frame_rate_only_failures_missed_by_single_speed_run` (D14) **pairs_with** `ch_ccd_thin_wall_tunneling` (D06): Low frame rates expose collision tunneling.
- `fm_low_frame_rate_only_failures_missed_by_single_speed_run` (D14) **same_root_cause** `fm_swept_motion_check_disabled_or_missing` (D06): The physics cause behind low-frame-rate fall-through.
- `fm_offline_progress_timestamp_not_persisted_on_claim` (D02) **same_root_cause** `ch_idempotency_key_retry_grants` (D14): A reward that can be granted again because its claimed state was not stored.
- `fm_progress_counter_delta_reapplied_on_retry` (D02) **pairs_with** `ch_idempotency_key_retry_grants` (D14): Retries need either idempotent writes or an idempotency key.
- `fm_reliable_message_lost_when_sender_disconnects_peer` (D12) **same_root_cause** `ch_remote_undelivered_on_disconnect` (D14): Undelivered messages are lost when a connection ends; here the sender ends it.
- `fm_scene_starts_before_shared_assets_loaded` (D14) **same_root_cause** `fm_asset_path_case_mismatch_export_or_deploy` (D04): Another cause of missing textures, from path case.
- `fm_store_pending_purchase_redelivered_grants_twice` (D16) **same_root_cause** `ch_idempotency_key_retry_grants` (D14): Key each grant by a stable id so redelivery cannot grant twice.
- `fm_test_passes_while_runtime_errors_logged` (D17) **same_root_cause** `ch_godot_headless_ci_exit_zero` (D14): Both trust a coarse pass signal while the log holds the failure.
- `fm_analytics_collects_nothing_until_consent_started` (D15) **same_root_cause** `fm_crash_reporting_package_installed_but_service_disabled` (D14): Both are reporting services that are present but inactive until explicitly enabled.
- `fm_caught_error_result_ignored` (D05) **pairs_with** `fm_roblox_server_boot_crash_wrong_spawn_no_hud` (D14): Starting each service in pcall isolates boot failures only if each failure is reported.
- `fm_fire_and_forget_async_exception_unobserved` (D05) **pairs_with** `fm_web_production_errors_not_captured_or_unnamed` (D14): Unobserved task failures never reach a production error reporter.
- `fm_quest_build_missing_focus_aware_manifest_entry` (D18) **pairs_with** `ch_quest_functional_vrc_failures` (D14): Focus handling also has runtime requirements when system UI overlays the app.
- `fm_roblox_script_timeout_not_raised_by_error_event` (D14) **pairs_with** `fm_caught_error_result_ignored` (D05): Two ways Roblox script failures go unreported: an ignored pcall result and a watchdog timeout that never fires ScriptContext.Error.
- `fm_scene_activation_held_stalls_loading_and_queue` (D02) **same_root_cause** `fm_scene_starts_before_shared_assets_loaded` (D14): Both are loading-lifecycle ordering faults; this one is a held activation, the other is a scene starting too early.
- `fm_visual_check_passes_because_region_masked_or_baseline_replaced` (D14) **pairs_with** `ch_reviewer_not_run_is_not_pass` (D17): A skipped check is not a pass.
- `fm_visual_check_passes_because_region_masked_or_baseline_replaced` (D14) **pairs_with** `fm_roblox_studio_mcp_play_screenshot_missing_ui` (D04): Capture itself can leave UI out of the picture.
- `fm_ci_check_depends_on_external_site_response` (D14) **same_root_cause** `fm_ci_test_run_exit_status_not_propagated` (D04): Both make the CI result disagree with the state of the project, but one is an outside site refusing the runner and the other is an exit status that does not match the test result.
- `fm_playthrough_passes_while_progress_stalled` (D14) **same_root_cause** `ch_softlock_detection_all_reachable_states` (D07): Both look for states where the goal can no longer be reached; one checks play traces, the other model-checks the state graph.
- `fm_process_global_logger_breaks_later_test_apps` (D14) **same_root_cause** `fm_bevy_states_never_run_without_states_plugin` (D05): Both are headless Bevy App setup failures, but one is a process-wide logger installed twice and the other is a missing StatesPlugin.
- `fm_replication_disabled_before_pending_updates_sent` (D12) **same_root_cause** `ch_remote_undelivered_on_disconnect` (D14): Both lose messages that were queued but not yet delivered when the channel closes.
- `fm_godot_floor_state_read_before_move_and_slide` (D06) **pairs_with** `ch_godot_characterbody3d_corner_wedge` (D14): Other CharacterBody3D collision-state problems.
- `ch_development_only_assets_excluded_from_release_builds` (D14) **pairs_with** `fm_cooked_build_missing_runtime_referenced_assets` (D04): Both concern which assets end up in a build.
- `ch_unfinished_game_stalls_without_good_enough_playable_release` (D01) **pairs_with** `ch_creator_cannot_judge_own_game_fun_objectively` (D14): Both rely on having other people play the game.
- `ch_unity_isnull_assertion_fails_for_destroyed_object` (D14) **same_root_cause** `fm_destroyed_unity_object_compares_unequal_with_csharp_null` (D05): Both come from Unity destroyed objects that are not real null.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_boot_broken`, `qr_playtest_ready`, `qr_review_independently`, `qr_after_failure` (Triggers B, C, E).
- **Detailed References:** [PRN_REVIEW_ROUTING.md](../PRN_REVIEW_ROUTING.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md) · [test_boot_integrity.luau](../../engines/roblox/templates/tests/test_boot_integrity.luau)
- **Challenge Nodes:** `ch_roblox_headless_smoke_test`, `ch_roblox_error_telemetry_cardinality`, `ch_godot_headless_ci_exit_zero`, `ch_godot_test_framework_cli_traps`, `ch_unity_test_framework_ci_traps`, `ch_deterministic_replay_bug_reports`, `ch_replay_version_silent_divergence`, `ch_desync_replay_divergence_tooling`, `ch_replay_input_fuzzing_invariants`, `ch_soak_test_memory_leaks`, `ch_godot_orphan_node_leak`, `ch_addressables_bundle_refcount_soak`, `ch_ios_watchdog_launch_termination`, `ch_crash_symbolication_build_uuid`, `ch_android_vitals_device_crash_anr`, `ch_android_16kb_page_size`, `ch_ios_compat_mode_review_devices`, `ch_quest_functional_vrc_failures` (look up with `scripts/qr.py --id` or `--neighbors`).

### Wave 16 challenge nodes (2)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Unity WebGL page memory grows on every reload while browser developer tools are open** (`fm_unity_webgl_memory_growth_from_open_devtools`; engine unity; platforms web; code type none; game types any)
  - Symptom: Reloading a Unity WebGL page keeps increasing memory until the tab runs out of memory.
  - Fix: Close the browser developer tools before measuring reload memory in Chrome.
  - Root cause: Open developer tools can retain page memory across reloads, which looks like a leak in the game.
  - Self-check (measure): Reload the page several times with developer tools closed and record tab memory. Pass when: Memory stays flat across reloads.
  - Sources: https://gamedev.stackexchange.com/q/169073
- **The first OpenGL draw call after a buffer swap looks unusually slow** (`fm_opengl_draw_call_cpu_timing_includes_queued_gpu_work`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: CPU profiling shows the first glDrawElements after swapping buffers taking much longer than others.
  - Fix: Add glFinish after the buffer swap while measuring, so queued GPU work does not inflate the next draw call's timing.
  - Root cause: Drivers defer state changes and GPU work, so CPU time on a draw call can include waiting for earlier work.
  - Self-check (measure): Profile the draw call with and without glFinish after the swap. Pass when: The timing no longer spikes on the first draw call.
  - Sources: https://gamedev.stackexchange.com/q/51329

### Wave 20 challenge nodes (23)

Added by Wave 20 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **PixiJS text stays invisible after the WebGL context is lost and restored** (`ch_pixijs_text_invisible_after_webgl_context_restore`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: After the WebGL context is lost and restored (for example by opening chrome://gpucrash), the scene comes back but every Text object stays invisible. PixiJS 8.13.2.
  - Fix: Upgrade to a PixiJS release that includes the fix that regenerates Text and HTMLText textures after WebGL context loss (pull request 12170, merged 2026-09-07). Earlier community attempts at the same fix were not merged.
  - Root cause: Text is drawn from a generated texture; after a context restore that texture was not regenerated, so the rest of the scene recovered while text did not.
  - Self-check (runtime): Force a context loss and restore in Chrome with chrome://gpucrash, then look at every Text and HTMLText object. Pass when: All text is visible again after the context is restored.
  - Sources: https://github.com/pixijs/pixijs/issues/11685, https://github.com/pixijs/pixijs/pull/12170
- **Turning on default mipmap generation makes PixiJS filters sample corrupt data** (`ch_pixijs_auto_mipmaps_break_filter_sampling`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: Setting TextureSource.defaultOptions.autoGenerateMipmaps to true makes a filtered sprite fade away or look corrupted when a filter does scaled UV sampling. PixiJS 8.14.0.
  - Fix: Upgrade to a release with the TexturePool mipmap separation (pull request 11865, merged 2026-03-05). On 8.14, turning off TexturePool.textureOptions.autoGenerateMipmaps fixes filters but also disables mipmaps for Text, because text rendering uses the same pool.
  - Root cause: The default mipmap option made TexturePool create filter render textures with mipmap levels that were never filled, and filters that sample scaled UVs read that empty data.
  - Self-check (runtime): Render a filtered sprite with autoGenerateMipmaps on and off and compare the output. Pass when: The filtered sprite looks the same with the option on and off, and text mipmaps still work.
  - Sources: https://github.com/pixijs/pixijs/issues/11717, https://github.com/pixijs/pixijs/pull/11865
- **PixiJS elements flicker briefly after the application is destroyed and recreated** (`ch_pixijs_flicker_after_app_recreation_batches_pooled_twice`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: After minutes of use, destroying and recreating the application makes newly rendered elements flicker for a short while before returning to normal. PixiJS 8.13.0 to 8.14.3; traced to commit 6aeb34a7d.
  - Fix: Upgrade to a release that includes the fix preventing batches from being returned to the pool twice (pull request 11780, merged 2025-12-08). Reporters confirmed the pull request build fixed their apps.
  - Root cause: Batches were returned to the pool twice on destroy, so a later application instance could reuse a batch that was still in use.
  - Self-check (runtime): Repeatedly destroy and recreate the application over several minutes and watch for flicker. Pass when: No flicker appears after recreation.
  - Sources: https://github.com/pixijs/pixijs/issues/11765, https://github.com/pixijs/pixijs/pull/11780
- **Pausing a Roblox Studio playtest does not pause scripts** (`ch_roblox_studio_pause_does_not_stop_scripts`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A tester pauses a solo playtest to inspect a short-lived moment, but script-driven behaviour keeps changing.
  - Fix: Use Pause/Resume to freeze physics and animations, and Step Forward to advance 1/60th of a second (60 Hz). Remember that pausing has no effect on running scripts, and only the RunService callbacks PreAnimation, PreSimulation, PostSimulation and Stepped pause; PreRender, Heartbeat and RenderStepped do not. By default pause acts on both client and server; the arrow on the button can pause only the client or only the server.
  - Root cause: The pause controls stop physics, animations and selected RunService callbacks, but scripts and other callbacks keep running.
  - Self-check (runtime): Pause the playtest and watch a value that a script updates every frame. Pass when: The tester knows which systems stop and which keep running, and inspects accordingly.
  - Sources: https://create.roblox.com/docs/studio/testing-modes
- **Network problems in a Roblox game only show up for players on slow connections** (`ch_roblox_network_simulator_repeatable_bad_connection_tests`; engine roblox; platforms roblox; code type luau; game types multiplayer)
  - Symptom: A game feels responsive on the developer's fast connection, but some players see delayed, confusing or unreliable server-confirmed actions.
  - Fix: Enable the beta Network Simulator and apply a preset, listed as latency / jitter / packet loss: Home Wi-Fi 30 ms / 12 ms / 0.20% inbound and 30 ms / 15 ms / 0.30% outbound; Standard Mobile (4G/LTE) 45 / 20 / 0.40% and 55 / 30 / 0.50%; Bad Connection (3G) 150 / 70 / 0.50% and 180 / 90 / 0.50%. Run the same client-server journey under Ideal Fiber as a baseline, then under the impaired presets, and repeat after a fix.
  - Root cause: A fast development connection hides latency, jitter and packet loss that real players have.
  - Self-check (runtime): Run the same journey under the baseline and impaired presets and compare response time, duplicate requests, corrections and recovery. Pass when: The journey stays understandable under the impaired presets.
  - Sources: https://create.roblox.com/docs/studio/network-simulator
- **Roblox UI looks fine in Studio but is too small on a real phone** (`ch_roblox_device_simulator_physical_size_for_tap_targets`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A layout looks readable on the developer's monitor, but text and tap targets are too small when played on a phone.
  - Fix: Use Device Simulator (beta) to simulate phone, tablet, console or headset devices, and switch Display scaling to Physical size so on-screen elements are as large as they would be in a player's hand. Actual resolution maps one simulated pixel to one monitor pixel, and Fit to window scales to the viewport. Simulate an Entry level phone rather than a Flagship to check the low end.
  - Root cause: A simulated phone screen and a monitor can have the same pixel count but very different physical sizes.
  - Self-check (runtime): Calibrate physical scaling, then compare phone and tablet in Physical size mode. Pass when: Tap targets and text are large enough on the smaller simulated screen.
  - Sources: https://create.roblox.com/docs/studio/device-simulator
- **GameMaker debug runs on the GX.games target show only a black screen** (`ch_gamemaker_gx_debug_run_black_screen`; engine gamemaker; platforms web, pc; code type none; game types any)
  - Symptom: Debug runs targeting GX.games show only a black screen and the IDE eventually reports an error connecting; normal runs and debugging on other platforms work, and changing debugger or game port preferences does not help.
  - Fix: Update to a runtime that contains the debugger connection fix. The cause found was that the IDE's listening WebSocket for debug runs could not handle multiple inbound connections, so extra browser connections could break the debugger handshake; the fix adds an intermediate proxy that both the game and the IDE connect to and waits for a handshake from both sides.
  - Root cause: The debug connection could be disrupted by extra inbound WebSocket connections before the real handshake completed.
  - Self-check (runtime): Start a GX.games debug run and check that the game renders and the debugger connects. Pass when: The debug run shows the game and the debugger connects.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/13842
- **The desktop WebXR emulator cannot enter a session with newer Three.js releases** (`ch_threejs_webxr_emulator_cannot_enter_session`; engine threejs; platforms web, vr; code type js_ts; game types vr_interaction)
  - Symptom: With the Meta Immersive Web Emulator extension in desktop Chrome, a Three.js WebXR example cannot enter XR from r173 onward, failing with TypeError: Failed to construct 'XRWebGLBinding': parameter 1 is not of type 'XRSession'.
  - Fix: Update to a Three.js release that includes the WebXRManager fixes: setting glBinding separately from layer creation (pull request 31443) and lazily initialising XRWebGLBinding (pull request 31648, merged 2025-08-15). A later report of the same error was closed without a confirmed new fix, so retest on the target release.
  - Root cause: The emulator's session object did not pass the binding construction that newer releases performed eagerly.
  - Self-check (runtime): Open a WebXR example in desktop Chrome with the emulator enabled and enter XR. Pass when: The emulated session starts without the XRWebGLBinding error.
  - Sources: https://github.com/mrdoob/three.js/issues/31432, https://github.com/mrdoob/three.js/pull/31648
- **PlayCanvas WebXR UI disappears too early on a real headset but not in the simulator** (`ch_playcanvas_webxr_ui_culled_early_only_on_headset`; engine playcanvas; platforms web, mobile; code type js_ts; game types vr_interaction)
  - Symptom: UI elements are culled incorrectly in each eye on a Quest 3, both over Quest Link and in the Quest Browser, while the simulator culls correctly.
  - Fix: Update to an engine release that includes the XR over-culling fix for the combined frustum and per-eye visibility (pull request 8889, merged 2026-06-12).
  - Root cause: The combined XR frustum used for culling did not match the real per-eye views on hardware.
  - Self-check (runtime): Look toward the edges of the view on a real headset and watch UI elements near the edges. Pass when: UI elements stay visible until they leave the eye's view.
  - Sources: https://github.com/playcanvas/engine/issues/8449, https://github.com/playcanvas/engine/pull/8889
- **Bevy Replicon client diagnostics panic after a reconnect** (`ch_bevy_replicon_diagnostics_overflow_on_reconnect`; engine bevy_replicon; platforms pc; code type rust; game types multiplayer)
  - Symptom: With the client_diagnostics feature on, reconnecting a client panics with attempt to subtract with overflow in a debug build; in release it silently reports a delta near u32::MAX. bevy_replicon 0.37.2, Bevy 0.17.3.
  - Fix: Update to a release that contains the earlier fix (pull request 645). The reported options were to move the cached totals into a resource that reset clears, or to compute deltas with saturating_sub.
  - Root cause: On disconnect, reset zeroes ClientReplicationStats, but the diagnostics system's Local cache keeps the pre-disconnect totals, and the first measurement after reconnect subtracts the old total from zero.
  - Self-check (runtime): In a debug build, connect a client, exchange updates, disconnect and reconnect. Pass when: No overflow panic occurs and diagnostics deltas stay sensible after reconnect.
  - Sources: https://github.com/simgine/bevy_replicon/issues/753
- **A Three.js WebXR haptics example crashes when VR is entered from the browser's own button** (`ch_threejs_webxr_haptics_crash_when_entering_from_browser_button`; engine threejs; platforms web, vr; code type js_ts; game types vr_interaction)
  - Symptom: Entering VR with the native Enter VR button in the headset browser skips the page's start path, so audio is never initialized and the haptics example crashes with Cannot read properties of undefined (reading 'frequency').
  - Fix: Initialize audio when the XR session starts, for example on the sessionstart event, instead of only from the page's own button. The example was fixed this way in pull request 30859 (merged 2025-04-07).
  - Root cause: Audio setup was tied to the in-page button, but the session can also start from the browser UI.
  - Self-check (runtime): Enter VR from the browser's native button and trigger the haptics. Pass when: No error occurs and haptics run.
  - Sources: https://github.com/mrdoob/three.js/issues/30857, https://github.com/mrdoob/three.js/pull/30859
- **Three.js r179 WebXR depth sensing renders nothing on Quest 3** (`ch_threejs_r179_webxr_depth_sensing_renders_nothing`; engine threejs; platforms web, vr; code type js_ts; game types vr_interaction)
  - Symptom: With depth sensing enabled, a WebXR scene on Meta Quest 3 renders nothing in Three.js v0.179.0, with no errors; v0.178.0 worked.
  - Fix: Update to r181 or later, which includes the fix (pull request 31831). If depth sensing makes pre-baked shadow planes flicker from z-fighting with the coarse depth buffer, that is a separate content issue.
  - Root cause: A change to reversed depth buffer support broke depth sensing in WebXR.
  - Self-check (runtime): Enter a WebXR session with depth sensing enabled on the headset. Pass when: The scene renders with depth sensing on.
  - Sources: https://github.com/mrdoob/three.js/issues/32155
- **Babylon.js GPU particles appear only in the left eye in WebXR** (`ch_babylon_webxr_gpu_particles_only_left_eye`; engine babylon; platforms web, vr; code type js_ts; game types vr_interaction)
  - Symptom: In a WebXR session, a GPU particle system is visible only in the left eye.
  - Fix: Update to a Babylon.js version that includes the fix to render GPU particle systems in both eyes (pull request 10037, merged 2021-03-10).
  - Root cause: The GPU particle rendering did not run for the second eye view.
  - Self-check (runtime): Enter WebXR and look at GPU particles in both eyes. Pass when: Particles appear in both eyes.
  - Sources: https://github.com/BabylonJS/Babylon.js/issues/10035, https://github.com/BabylonJS/Babylon.js/pull/10037
- **PlayCanvas WebXR VR renders badly on Apple Vision Pro unless anti-aliasing is disabled** (`ch_playcanvas_vision_pro_webxr_requires_antialiasing_off`; engine playcanvas; platforms web, mobile; code type js_ts; game types vr_interaction)
  - Symptom: WebXR VR on Apple Vision Pro does not render well, and the only way to run a VR session there was to disable anti-aliasing.
  - Fix: Update to an engine release with the visionOS MSAA resolve into the XR framebuffer (pull request 8730, merged 2026-05-15). On older versions, disable anti-aliasing for Vision Pro VR sessions.
  - Root cause: The multisample resolve into the XR framebuffer did not work with the Vision Pro WebXR implementation.
  - Self-check (runtime): Start a VR session on Vision Pro with anti-aliasing enabled. Pass when: The VR view renders correctly.
  - Sources: https://github.com/playcanvas/engine/issues/7410, https://github.com/playcanvas/engine/pull/8730
- **Netcode for GameObjects throws when no PlayerPrefab is assigned** (`ch_unity_ngo_missing_player_prefab_null_reference`; engine unity_ngo; platforms pc, mobile; code type csharp; game types multiplayer)
  - Symptom: In NGO 2.11.1, StartHost throws NullReferenceException in NetworkConnectionManager when PlayerPrefab is not assigned, seen with SinglePlayerTransport.
  - Fix: Update to NGO 2.11.2, which patched the regression (pull request 3965). The fix checks that PlayerPrefab exists before reading its NetworkObject.
  - Root cause: A null-conditional chain still evaluated a member access on a missing PlayerPrefab.
  - Self-check (runtime): Start a host in a project without a PlayerPrefab. Pass when: The host starts without the exception.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3964
- **A Netcode for GameObjects RPC sometimes never runs and logs nothing** (`ch_unity_ngo_rpc_deserialize_failures_are_silent`; engine unity_ngo; platforms pc, mobile; code type csharp; game types multiplayer)
  - Symptom: A ServerRpc invoked on a client occasionally never runs on the server, and no error is logged. Through NGO 2.11.2, RPC deserialization returned false silently when the NetworkBehaviour or RPC method could not be found.
  - Fix: Update to a release with more detailed RPC logging (pull request 3994, merged 2026-05-29) and enable detailed logs. If NetworkBehaviour components are added or removed at runtime, the behaviour order index can be invalid when the RPC is processed, which a maintainer described as an order-of-operations issue.
  - Root cause: Deserialize failures returned early without logging, hiding the cause.
  - Self-check (log): Reproduce the missing RPC with detailed logging enabled. Pass when: Failed RPC deliveries produce a log message explaining why.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3989, https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/pull/3994
- **NetworkRigidbody2D throws on spawn when Rigidbody2D interpolation is Extrapolate** (`ch_unity_ngo_networkrigidbody2d_extrapolate_null_reference`; engine unity_ngo; platforms pc, mobile; code type csharp; game types multiplayer)
  - Symptom: Spawning a networked prefab with NetworkRigidbody2D throws NullReferenceException on the non-owner side when the Rigidbody2D interpolation mode is Extrapolate. NGO 2.11.0.
  - Fix: Set Rigidbody2D interpolation to Interpolate as a workaround, or update to NGO 2.13.0, which includes the NetworkRigidbodyBase 2D fix (pull request 4012, merged 2026-06-21).
  - Root cause: The ownership initialization path did not handle Extrapolate interpolation.
  - Self-check (runtime): Spawn the prefab with Extrapolate set and watch the client console. Pass when: The object spawns without the exception.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3924
- **Despawning a replicated resource on a Bevy Replicon client logs an error** (`ch_bevy_replicon_resource_entity_despawn_logs_error`; engine bevy_replicon; platforms pc; code type rust; game types multiplayer)
  - Symptom: When the server despawns an entity registered with replicate_resource, the client logs a warning that resource entities are not supposed to be despawned and an Entity despawned error from a failed remove_by_id command. Nothing breaks, but error reporting picks it up. bevy_replicon 0.45.8, Bevy 0.20.1.
  - Fix: Update to a release with the fix that unregisters resource entities before despawning them (pull request 802, merged 2026-12-01). The earlier workaround overrode the client despawn function to remove IsResource and flush before despawning.
  - Root cause: The default despawn called plain despawn, and the resource component's discard hook queued a removal that ran after the entity was gone.
  - Self-check (log): Despawn a replicated resource on the server and check client logs. Pass when: No resource despawn warning or error is logged on the client.
  - Sources: https://github.com/simgine/bevy_replicon/issues/801, https://github.com/simgine/bevy_replicon/pull/802
- **PixiJS container width changes depending on an earlier getLocalBounds call** (`ch_pixijs_mask_bounds_depend_on_extra_bounds_call`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: container.width reads 288 when an extra background.getLocalBounds() call is present and 0 when it is removed. Started in 8.13.0.
  - Fix: Update to a release with the fix that recalculates GraphicsContext boundaries regardless of rendering dirty state (pull request 11671, merged 2025-09-10).
  - Root cause: Bounds were not marked dirty when a mask was updated, so cached bounds depended on whether something else recalculated them.
  - Self-check (runtime): Read container.width with and without the extra getLocalBounds call. Pass when: Both reads return the same width.
  - Sources: https://github.com/pixijs/pixijs/issues/11668, https://github.com/pixijs/pixijs/pull/11671
- **Large texture atlases render glitched on mobile browsers but fine on desktop** (`ch_webgl_mobile_texture_larger_than_max_texture_size`; engine webgl2; platforms web, mobile; code type js_ts; game types any)
  - Symptom: An atlas looks correct on desktop, but on a mobile browser only the 4096 atlas resolution text is visible and larger atlases glitch.
  - Fix: Query gl.getParameter(gl.MAX_TEXTURE_SIZE) on the device and choose texture sizes within it. A Khronos member noted mobile GPUs commonly report MAX_TEXTURE_SIZE of 4096, and that code must check the limit and decide based on it.
  - Root cause: Texture size limits are GPU-specific, and mobile GPUs often allow smaller maximum textures than desktop GPUs.
  - Self-check (runtime): Run the game on target mobile browsers and log MAX_TEXTURE_SIZE. Pass when: No texture or atlas exceeds the device's MAX_TEXTURE_SIZE.
  - Sources: https://github.com/KhronosGroup/WebGL/issues/3700
- **PlayCanvas placeholder textures cause extra shader compiles during loading, worst on iOS Safari** (`ch_playcanvas_placeholder_textures_force_shader_recompiles`; engine playcanvas; platforms web, mobile; code type js_ts, glsl_hlsl_wgsl; game types any)
  - Symptom: Materials compile interim shader variants while textures load, adding several seconds of startup on iOS. Engine 2.22.2 and 2.22.3 with WebGL2.
  - Fix: Update to an engine release that stops placeholder textures from forcing shader recompiles (pull request 9592, merged 2026-09-29). The report's workaround used one placeholder per texture slot, matched to the slot's color space, which reduced one material from 2 or 3 compiled programs to 1.
  - Root cause: Placeholders were shared across slots and always RGBA8, while real color maps were sRGB, so the shader key changed when the real texture arrived.
  - Self-check (measure): Count compiled shader programs by the first playable frame and after all textures load. Pass when: No interim shader variants remain after loading.
  - Sources: https://github.com/playcanvas/engine/issues/9578, https://github.com/playcanvas/engine/pull/9592
- **PixiJS filters freeze on iOS 18.0 and 18.1** (`ch_pixijs_filters_freeze_on_ios_18_0_to_18_1`; engine pixijs; platforms web, mobile; code type js_ts; game types any)
  - Symptom: On iOS 18.0.x or 18.1.x in Safari or WKWebView, the PixiJS filters example is completely frozen and does not animate. PixiJS 8.16.0 to 8.17.1.
  - Fix: Update to a PixiJS release that skips applying the mip range for single-mip textures (pull request 11985, merged 2026-03-31).
  - Root cause: Setting TEXTURE_MAX_LEVEL to 0 for single-mip textures triggered a graphics backend bug on those iOS versions; it reproduced on simulator and real hardware.
  - Self-check (runtime): Open a filtered scene on iOS 18.0 or 18.1 and check that it animates. Pass when: Filters render and animate.
  - Sources: https://github.com/pixijs/pixijs/issues/11984, https://github.com/pixijs/pixijs/pull/11985
- **iOS 17.0 Safari repeatedly loses the WebGL context and renders nothing** (`ch_ios_safari_17_repeated_webgl_context_lost`; engine webgl2; platforms web, mobile; code type js_ts; game types any)
  - Symptom: On iOS 17.0 Safari, WebGL games sometimes show endless WebGL: context lost messages and render nothing, and the browser must be restarted before a context can be created again. Seen across several engines.
  - Fix: This was a browser bug fixed in iOS 17.1. Ask affected testers to update iOS, and include the OS version in bug reports. There was no engine-side fix.
  - Root cause: A WebKit bug in iOS 17.0 caused repeated context loss.
  - Self-check (runtime): Run the game on iOS 17.0 and 17.1 Safari and watch the console. Pass when: No repeated context loss occurs.
  - Sources: https://github.com/playcanvas/engine/issues/5742, https://github.com/mrdoob/three.js/issues/26829

### Wave 24 challenge nodes (12)

Added by Wave 24 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **PixiJS CanvasObserver leaves a ticker listener behind after destroy** (`fm_pixijs_canvas_observer_ticker_listener_survives_destroy`; engine pixijs; platforms web, mobile; code type js_ts; game types any)
  - Symptom: When ResizeObserver is unavailable and PixiJS falls back to CanvasObserver, destroying the renderer leaves a listener on Ticker.shared, so destroyed renderers keep running update code.
  - Fix: Remove the ticker listener with the same context it was added with, or update to a version that fixes CanvasObserver.destroy.
  - Root cause: The listener is added with context this but removed without a context, and TickerListener.match compares both the function and the context, which defaults to null, so the removal never matches. A second cause in the same destroy also remains.
  - Self-check (runtime): Delete ResizeObserver, create and destroy a WebGLRenderer, and count listeners on Ticker.shared. Pass when: The listener count returns to its value before the renderer was created.
  - Sources: https://github.com/pixijs/pixijs/issues/12239

- **PixiJS garbage collection never deletes textures from the GPU** (`fm_pixijs_gc_nulls_hash_before_unload_textures_stay_on_gpu`; engine pixijs; platforms web, mobile; code type js_ts; game types any)
  - Symptom: From PixiJS 8.15.0, textures collected by the GCSystem stay in GPU memory, so GPU memory grows over a session.
  - Fix: Update to a version that fixes GCSystem.runOnHash, or call the texture's unload path directly when releasing large textures.
  - Root cause: GCSystem.runOnHash nulls the hash entry before calling resource.unload(), so the unload cannot find the resource and gl.deleteTexture never runs.
  - Self-check (measure): Load many textures, let them go unused past the GC time, run the GC, and read GPU memory or texture counts. Pass when: GPU texture memory falls after collection.
  - Sources: https://github.com/pixijs/pixijs/issues/12022

- **Loading KTX2 textures leaks transcoder memory in PixiJS** (`fm_pixijs_ktx2_transcoder_memory_leak`; engine pixijs; platforms web, mobile; code type js_ts; game types any)
  - Symptom: Repeatedly loading KTX2 textures in PixiJS 8.18.1 makes memory grow, because the transcoder object is not released.
  - Fix: Update to a version with the fix, or apply a patch that deletes the ktxTexture in a finally block after transcoding.
  - Root cause: The KTX2 transcoder instance was not freed after the texture was created.
  - Self-check (measure): Load and release a KTX2 texture many times and record memory. Pass when: Memory returns to a stable level.
  - Sources: https://github.com/pixijs/pixijs/issues/12073

- **PixiJS Graphics objects stay registered with their GraphicsContext** (`fm_pixijs_graphics_never_unregisters_from_graphics_context`; engine pixijs; platforms web, mobile; code type js_ts; game types any)
  - Symptom: In PixiJS 8.19.0, Graphics objects that share a GraphicsContext are never unregistered, so destroyed Graphics stay alive and memory grows.
  - Fix: Update to a version that unregisters Graphics on destroy, and avoid keeping a shared GraphicsContext alive longer than needed.
  - Root cause: Graphics registers itself with its GraphicsContext but has no matching unregister when destroyed.
  - Self-check (measure): Create and destroy many Graphics that share one context and count the context's registered graphics. Pass when: The count returns to zero.
  - Sources: https://github.com/pixijs/pixijs/issues/12125

- **PixiJS WebGPU bind group cache grows by one entry per filter** (`fm_pixijs_webgpu_bindgroup_hash_never_evicted`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: On the PixiJS WebGPU renderer (8.20.1), BindGroupSystem._hash gains one entry for every filter created and never shrinks; an explicit renderer.gc.run() reclaims none of it.
  - Fix: Update to PixiJS 8.21.0 or later, where unused entries are reclaimed, and reuse filters instead of creating new ones.
  - Root cause: The cache is written and read but has no removal path; it is only nulled when the renderer is destroyed, and filter keys do not recur.
  - Self-check (measure): On WebGPU, create and destroy filters repeatedly and count entries in the bind group cache. Pass when: The entry count returns to the number of bind groups still in use.
  - Sources: https://github.com/pixijs/pixijs/issues/12214

- **WebGPU canvas goes black after GC unloads a uniform buffer still used by cached bind groups** (`fm_pixijs_webgpu_gc_unloads_uniform_buffer_black_screen`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: On PixiJS 8.19.0 WebGPU, the canvas turns black and "used in submit while destroyed" is logged every frame. With default GC settings this appears about a minute into a session. It happens when a mesh or filter with a custom uniform group is hidden for gcMaxUnusedTime and shown again, or while a mesh with a static UniformGroup is drawn every frame.
  - Fix: Update to a version that invalidates cached bind groups when buffers unload. Until then, avoid isStatic uniform groups that can be collected, or keep affected objects rendered.
  - Root cause: Bind group cache keys use each resource's _resourceId, which never changes for a UniformGroup. Buffer.unload() destroys the GPUBuffer without bumping the id, and removes the buffer's update listeners, so the buffer is never recreated. Static groups skip the per-draw sync, so their last-used time never refreshes.
  - Self-check (runtime): Hide a mesh with a custom uniform group longer than gcMaxUnusedTime, show it again, and watch for validation errors. Pass when: The mesh renders and no destroyed-buffer errors are logged.
  - Sources: https://github.com/pixijs/pixijs/issues/12080

- **ByteNet errors when firing an event from PlayerAdded** (`fm_bytenet_fire_on_playeradded_nil_player_buffer`; engine luau; platforms roblox; code type luau; game types multiplayer)
  - Symptom: Firing a ByteNet event inside PlayerAdded often errors because the per-player reliable or unreliable buffer for that player is nil. A user reported it still happens in 0.4.2.
  - Fix: Create the player's buffers lazily before sending, or seed them for players already present, and defer the first send until the player's buffers exist.
  - Root cause: The per-player buffers were created by a separate path that had not run yet when PlayerAdded handlers fired.
  - Self-check (runtime): Join a server and fire an event to the joining player from PlayerAdded, repeatedly. Pass when: No nil buffer error occurs and the player receives the event.
  - Sources: https://github.com/ffrostfall/ByteNet/issues/6

- **Blink drops messages received before on() and the queue grows forever** (`fm_blink_messages_before_listener_dropped_queue_grows`; engine luau; platforms roblox; code type luau; game types multiplayer)
  - Symptom: In Blink pre.7, messages that arrive before on() is connected are silently dropped for events that are not Polling, and the internal queue for that event keeps growing.
  - Fix: Connect listeners before replication starts, or use Polling events and read queued messages explicitly.
  - Root cause: Non-Polling events queued incoming rows without a listener and never drained or cleared them.
  - Self-check (measure): Fire an event before connecting on(), connect it, fire again, and measure the queue size over time. Pass when: The earlier message is delivered or explicitly discarded, and the queue does not grow without bound.
  - Sources: https://github.com/1Axen/blink/issues/93

- **Knit Component breaks when instances stream in and out** (`fm_knit_component_unstable_with_streaming_enabled`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: With StreamingEnabled, Knit Component objects become unstable because tagged instances can stream out and back in, so components are lost or reference missing instances.
  - Fix: Use Streamable (or the rewritten Component) so component setup waits for the instance and cleans up when it streams out.
  - Root cause: Component assumed tagged instances stay in the DataModel, which streaming violates.
  - Self-check (runtime): Move the player away from and back to a tagged instance with streaming on and check the component lifecycle. Pass when: The component is removed on stream-out and set up again on stream-in without errors.
  - Sources: https://github.com/Sleitnick/Knit/issues/56

- **Children added to an atomic model after it streamed in arrive separately** (`ch_roblox_atomic_model_children_added_later_not_atomic`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A client script that relies on an atomic model always having all of its descendants fails when new instances are added under that model after it has streamed in.
  - Fix: Treat instances added later like normal streamed content: wait for them or nil-check them, and add children on the server before the model first replicates when possible.
  - Root cause: Atomic guarantees apply only during initial replication; later additions stream according to normal streaming behavior.
  - Self-check (runtime): On the server, add a child to an atomic model that a client already has, and have the client index it immediately. Pass when: The client handles the child not being present yet without errors.
  - Sources: https://create.roblox.com/docs/workspace/streaming/techniques

- **A persistent model nested inside an atomic model keeps the whole model loaded** (`ch_roblox_nested_persistent_model_forces_atomic_persistent`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Client memory stays high even though few models are marked persistent, because persistent models are nested inside atomic models.
  - Fix: Flatten model hierarchies and keep persistent models out of atomic models; mark a model persistent only if scripts must always be able to reach it.
  - Root cause: Nesting a persistent model inside an atomic model forces the atomic model to behave as persistent, so it never streams out.
  - Self-check (measure): List persistent models and check their ancestors for atomic models, then compare client memory before and after flattening. Pass when: No persistent model is nested inside an atomic model.
  - Sources: https://create.roblox.com/docs/workspace/streaming/techniques

- **Code that expects an event handler to run immediately breaks with deferred events** (`ch_roblox_deferred_events_change_handler_order`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: With deferred signal behavior, a flag set inside an event handler is still false right after the event is triggered, a first-occurrence listener can be queued more than once, and Destroying handlers run after the instance is already destroyed.
  - Fix: Yield until the handler has run, use Once() for first-occurrence listeners, and read needed data before destroying. Set SignalBehavior explicitly instead of relying on Default.
  - Root cause: Deferred handlers are queued and resumed at the next resumption point, so ordering differs even though total time does not. Default currently means Immediate but will switch to Deferred.
  - Self-check (runtime): Run the game with SignalBehavior set to Deferred and exercise event-driven logic, including destroy handlers. Pass when: Results match the intended behavior under Deferred.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/events/deferred.md

### Wave 26 challenge nodes (14)

Added by Wave 26 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Godot VR renders the same image to both eyes when screen-space reflections are enabled** (`fm_godot_xr_ssr_same_image_both_eyes`; engine godot; platforms vr; code type gdscript; game types any)
  - Symptom: A simple scene inheriting SceneBase showed the same image in both eyes of a Quest 2, causing dizziness, while the Godot XR Tools demo rendered correctly.
  - Fix: Disable screen-space reflections (ssr_enabled) in the WorldEnvironment used by the VR scene.
  - Root cause: Not fully explained in the source; the reporter isolated the failure to enabling SSR in the environment.
  - Self-check (runtime): Render the scene in stereo and compare the left and right eye images for horizontal disparity on nearby objects. Pass when: The two eye images differ by the expected stereo offset.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/610

- **Roblox teleport tests in Studio behave differently from live servers** (`fm_roblox_studio_teleport_tests_differ_from_production`; engine roblox; platforms roblox; code type luau; game types multiplayer)
  - Symptom: A Roblox teleport test passes in Studio Test mode but fails in Team Test, or private-server logic behaves differently after publishing.
  - Fix: Use TeleportAsync() for testable teleports, reuse the original ReservedServerId to send more players to a reserved server, and verify private-server and VIP behavior on a separate published test game.
  - Root cause: Studio test modes fill server identifiers differently from production and do not support every teleport method.
  - Self-check (runtime): Run teleport checks in Test mode and Team Test mode, logging PrivateServerId and JobId, and scan scripts for deprecated teleport methods. Pass when: Only TeleportAsync() is used, and logic that depends on server identifiers is covered by a published test run.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/teleport.md

- **Automated Roblox multiplayer tests hang or never start** (`fm_roblox_studio_multiplayer_test_limits`; engine roblox; platforms roblox; code type luau; game types multiplayer)
  - Symptom: An automated Roblox multiplayer test does not start, freezes the plugin that launched it, or leaves a client without the test arguments.
  - Fix: Call ExecuteMultiplayerTestAsync only from a plugin script, wrap it in a coroutine if the plugin must stay responsive, and run one test at a time with no more than 8 simulated clients. Read test arguments on the server and forward needed values to clients.
  - Root cause: StudioTestService restricts which script context can call each method, and the launching call yields until the test ends.
  - Self-check (runtime): Run the automated lobby test with 1 client and with 8 clients, and apply a timeout to the whole run. Pass when: The test server ends every run with EndTest, and each client receives the expected test data before the timeout.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/StudioTestService.yaml

- **PlayCanvas animations fail only in minified production builds** (`fm_playcanvas_minified_build_constructor_name_animation`; engine playcanvas; platforms web; code type js_ts; game types any)
  - Symptom: PlayCanvas AnimComponent animations worked in development builds but not in minified builds.
  - Fix: Update to a PlayCanvas version containing the fix from PR #2154, and avoid identifying value types by constructor.name in code that will be minified.
  - Root cause: AnimComponentBinder used constructor.name to decide how to animate a property, and minification changed those constructor names.
  - Self-check (build): Build the game in minified production mode, run a scene with Vector and other animated properties, and sample the animated values. Pass when: Animated values in the minified build match the unminified build.
  - Sources: https://github.com/playcanvas/engine/issues/2153

- **Babylon.js WebGPU effect reports ready even though its WGSL failed to compile** (`fm_babylon_webgpu_wgsl_error_reports_ready`; engine babylon; platforms web; code type js_ts, glsl_hlsl_wgsl; game types any)
  - Symptom: In Babylon.js 9.37.2 and 9.38.0 on WebGPU, a render effect with an invalid WGSL shader reported isReady() true, never called onError, and failed every draw.
  - Fix: After executeWhenCompiled, read the vertex and fragment shader modules from effect.getPipelineContext().stages and await getCompilationInfo() on each. Treat the effect as failed if any message has type error.
  - Root cause: Only compute effects read WebGPU compilation diagnostics; render effects did not wait for them. GLSL errors on WebGL2 already reached Effect.onError.
  - Self-check (runtime): Load one valid effect and one deliberately invalid WGSL effect in an automated WebGPU test, and record readiness, error callbacks and uncaptured GPU errors. Pass when: The valid effect draws, and the invalid effect is never marked ready and submits no draws.
  - Sources: https://github.com/BabylonJS/Babylon.js/issues/19224

- **PixiJS resize destroys pooled filter textures that are still bound** (`fm_pixi_fractional_resolution_filter_resize_warnings`; engine pixijs; platforms web, mobile; code type js_ts; game types any)
  - Symptom: PixiJS 8.21.0 logged warnings on every resize that pooled texture sources and samplers were destroyed while still bound to a shader.
  - Fix: Update to a version containing PR #12259, which the reporting team backported to remove the warnings. A temporary workaround is to set filter.resolution to 1.
  - Root cause: With a fractional filter resolution, the texture pool capped a dimension to the screen size instead of a power of two, so the pooled bucket was discarded on the next resize.
  - Self-check (runtime): Render a filtered scene at renderer resolution 1.25, repeatedly change both width and height, then destroy the scene and clear the texture pool. Pass when: No BindGroup warnings appear during resizing or scene cleanup.
  - Sources: https://github.com/pixijs/pixijs/issues/12247

- **PixiJS crashes when destroying a child of an already destroyed render group** (`fm_pixi_layout_destroyed_render_group_child_crash`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: In a PixiJS 8.15 or 8.16 project using pixi-layout, generating a texture from a container and then destroying the container and its children could crash.
  - Fix: Upgrade pixi-layout from 3.2.0 to 3.2.1.
  - Root cause: A PixiJS maintainer attributed the bug to the pixi-layout library; the link to the destroyed render group remained active.
  - Self-check (runtime): Create a container with layout children, generate a texture from it, destroy the container and each child, and render another frame. Pass when: Destruction and the following frame complete without errors.
  - Sources: https://github.com/pixijs/pixijs/issues/11944

- **Destroying one PixiJS WebGPU application breaks other applications on the page** (`fm_pixi_webgpu_shared_program_destroyed_with_one_app`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: With PixiJS 8.20.1 on WebGPU, destroying one Application caused another Application on the same page to throw and stop rendering.
  - Fix: Use a PixiJS version or patch in which destroying an application does not destroy shared cached shader programs. The reporter's working patch changed shader.destroy(true) to shader.destroy(false) in the WebGPU graphics and mesh adaptors.
  - Root cause: All WebGPU renderers on a page shared cached GpuProgram instances for the built-in graphics and mesh shaders, and destroying one renderer destroyed those shared programs.
  - Self-check (runtime): Create two WebGPU applications, destroy the first, then add a non-batchable Graphics object or Mesh to the second and render it. Pass when: The remaining application continues to render without errors.
  - Sources: https://github.com/pixijs/pixijs/issues/12201

- **libGDX HTML build cannot serialize shared classes that work on desktop** (`fm_libgdx_html_shared_classes_missing_reflection`; engine libgdx; platforms web; code type java_kotlin; game types any)
  - Symptom: A libGDX shared module serialized to JSON on the server, desktop and Android, but the HTML build did not recognize the shared classes.
  - Fix: Register the shared classes for reflection in the HTML module's .gwt.xml file, or give the shared module its own .gwt.xml file.
  - Root cause: The HTML/GWT backend only supports reflection for classes included in its reflection configuration, so shared classes need explicit registration.
  - Self-check (build): Run a JSON serialize and deserialize round trip for every saved shared class inside the HTML build. Pass when: Every class round-trips with the same data as on desktop.
  - Sources: https://github.com/libgdx/libgdx/issues/6478

- **Luau strict type checking misses missing fields in dictionary initializers** (`fm_luau_dictionary_construction_missing_fields`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A strict-mode Luau script constructed a dictionary of typed records, and one record omitted a required field without any type error.
  - Fix: Update Luau to a version containing the fix, which Roblox enabled in production, and run the analyzer against a sample containing a deliberately incomplete record.
  - Root cause: The type checker did not report missing fields for nested tables written during construction of a dictionary typed as { [string]: SomeTableType }.
  - Self-check (static): Run the type checker on a fixture dictionary with one complete record and one record missing a required field. Pass when: The incomplete record produces a type error and the complete record does not.
  - Sources: https://github.com/luau-lang/luau/issues/894

- **Armory HTML5 builds return null for scene objects during initialization** (`fm_armory_html5_objects_missing_during_init`; engine armory; platforms web; code type haxe; game types any)
  - Symptom: In older Armory HTML5 builds, looking up empty objects during trait notifyOnInit() sometimes returned null, while meshes were found and desktop playback worked.
  - Fix: Use iron.Scene.active.notifyOnInit() on affected versions, or update to an Armory version that calls trait initialization after all objects are available.
  - Root cause: In HTML5 builds other objects were still loading when the trait's initialization callback ran.
  - Self-check (runtime): Run the HTML5 build under throttled loading and record every object lookup made during initialization. Pass when: Every required scene object is found on every run.
  - Sources: https://github.com/armory3d/armory_legacy/issues/246

- **Colyseus players who disconnect during asynchronous joining remain as ghost players** (`fm_colyseus_disconnect_during_async_join_ghost_players`; engine colyseus; platforms web; code type js_ts; game types multiplayer)
  - Symptom: In Colyseus 0.15, a client that disconnected while onAuth or onJoin was awaiting work could leave player records behind and make concurrent-player counts negative.
  - Fix: Record disconnections in per-client state, check that state after every await in connection handlers, and immediately undo database and room changes if the client has already left.
  - Root cause: Asynchronous connection handlers could continue after onLeave had run, and onLeave was not called again afterward.
  - Self-check (runtime): Disconnect test clients separately during asynchronous onAuth and during asynchronous onJoin, then inspect room state, stored login state and player counts. Pass when: No disconnected client remains in the room or database, and player counts return to zero.
  - Sources: https://github.com/colyseus/colyseus/issues/633

- **Fusion 0.2 Computed stops updating when its value is created inside the callback** (`fm_fusion_computed_misses_dependency_created_inside_callback`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: In Fusion 0.2, if a Computed callback was the first place to create a lazily stored Value, later changes to that Value did not recompute the result.
  - Fix: Upgrade to Fusion 0.3, or create these Value objects before the Computed callback reads them.
  - Root cause: Fusion 0.2's automatic dependency manager intentionally ignored dependencies created inside the Computed itself to avoid cycles. Fusion 0.3 removed that automatic dependency manager.
  - Self-check (runtime): Create a Computed that first accesses a lazily created Value, then change the Value and read the Computed again. Pass when: The Computed returns the updated value.
  - Sources: https://github.com/elttob/Fusion/issues/287

- **GameMaker HTML5 builds fail without a useful compiler message when global scripts or Game End events exist** (`fm_gamemaker_html5_global_scripts_game_end_build_failure`; engine gamemaker; platforms web; code type unknown; game types any)
  - Symptom: GameMaker could not produce HTML5 builds for projects containing global scripts or Game End events on 2024.13.0 runtimes, and reinstalling did not help.
  - Fix: Switch to a fixed version: the fix was verified in IDE v2024.13.1.193 with runtime v2024.13.1.242, and was also included in 2024.14.
  - Root cause: The HTML5 asset compiler contained a regression; the source does not describe the underlying code defect.
  - Self-check (build): Export a small HTML5 project that contains a global script and a Game End event whenever the GameMaker runtime changes. Pass when: The export completes and produces a runnable HTML5 build.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/10258

### Wave 31 challenge nodes (19)

Added by Wave 31 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **PixiJS starts a new batch for every sprite when only one texture can be batched** (`fm_pixijs_batcher_rebinds_texture_opening_new_batch`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: Five sprites share one texture, but a blend-mode change after the first sprite starts a new batch, and on a device where maxBatchableTextures is 1 each following sprite becomes its own draw call.
  - Fix: Update to a PixiJS version that includes the batcher fix. The fix sets the texture source batch tick after the flush, not before it.
  - Root cause: In Batcher.break, a source not yet in the batch was marked with the current batch tick before the check that may flush the batch. The flush increments the tick, so the source that opens the new batch kept the old tick, and the next element with the same source failed the tick check and broke the batch again.
  - Self-check (runtime): Draw five sprites with the same texture and blend modes normal, add, add, add, add, then count batch texture slots and draw calls for one frame. Pass when: Sprites after the blend-mode change share one batch when they use the same texture.
  - Sources: https://github.com/pixijs/pixijs/issues/12378

- **PixiJS compressed ASTC textures turn into black rectangles after a WebGL context loss** (`fm_pixijs_astc_textures_black_after_webgl_context_restore`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: After the WebGL context is lost and restored, sprites that use ASTC 4x4 textures in a KTX container become black, and the console shows INVALID_ENUM for compressedTexImage2D.
  - Fix: Update to PixiJS 8.9.0 or later, which fixed restoration of compressed textures. Also re-render any RenderTexture content after a context restore.
  - Root cause: On context restoration the compressed texture was uploaded again with a format the restored context rejected, so the texture was replaced by black.
  - Self-check (runtime): Show a sprite with an ASTC texture, force context loss with renderer.context.forceContextLoss(), and wait for restoration. Pass when: The compressed sprite looks the same as before the context loss, with no INVALID_ENUM warning.
  - Sources: https://github.com/pixijs/pixijs/issues/11247

- **A bevy_replicon client acknowledges a mutation before applying it, and a later message can omit that diff** (`fm_bevy_replicon_acked_buffered_diffs_dropped_before_apply`; engine bevy_replicon; platforms pc; code type rust; game types any)
  - Symptom: A mutation arrives before the update that inserts its entity. The client buffers it and acknowledges it while it waits. After the server sees the acknowledgement it advances the client diff cursor and leaves those diffs out of later messages.
  - Fix: Update to a bevy_replicon version that includes the intermediate diff buffering fix. The client then keeps older diffs, tagged with the tick of the message they arrived in, and applies them in order once the state they depend on arrives.
  - Root cause: Acknowledgement meant the mutation was received, not applied. Dropping acknowledged data was safe only if the client kept it until it was applied, which it did not.
  - Self-check (runtime): Deliver a mutation before the update that creates its entity, let the client acknowledge it, and check that the mutation is applied after the entity exists. Pass when: Buffered mutations are applied in order and are not lost after acknowledgement.
  - Sources: https://github.com/simgine/bevy_replicon/pull/771

- **bevy_replicon visibility goes stale for disabled entities and disabled clients** (`fm_bevy_replicon_visibility_stale_for_disabled_entities_and_clients`; engine bevy_replicon; platforms pc; code type rust; game types any)
  - Symptom: After an entity or client is disabled, visibility filters stop updating, so a client can keep seeing an entity it should no longer see, or miss one it should see.
  - Fix: Update to a bevy_replicon version that evaluates visibility filters for disabled entities and clients. The fix uses AllowDisabling so observer queries include components in DefaultQueryFilters.
  - Root cause: Only the insert observer allowed Disabled, and only for entities. Other observers skipped disabled entities, and all of them skipped disabled clients, so visibility was not recomputed.
  - Self-check (runtime): Disable an entity and a client, change a visibility filter, and compare what the client receives with the filter result. Pass when: Visibility matches the filters for disabled entities and disabled clients.
  - Sources: https://github.com/simgine/bevy_replicon/pull/787

- **bevy_replicon panics while receiving when an observer despawns another unmatched entity that has a Signature** (`fm_bevy_replicon_signature_cleanup_panics_when_observer_despawns_during_mapping`; engine bevy_replicon; platforms pc; code type rust; game types any)
  - Symptom: On the client, two unmatched entities carry signatures. An observer on adding Remote despawns the other one. When the server sends both entities in one tick, receiving panics.
  - Fix: Update to a bevy_replicon version that skips a mapped client entity when it no longer has Signature, and removes its signature map entry.
  - Root cause: SignatureMap is removed from the world while replication is received, so the Signature removal hook cannot clear the hash. Cleanup ran before a mappings array but not between mappings in it, so a later mapping could point at an entity that an observer had already despawned.
  - Self-check (runtime): On the client, create two unmatched entities with different signatures and an observer on Remote that despawns the other entity. Spawn both on the server in one tick and receive. Pass when: Receiving completes without a panic, and signature hashes of despawned unmatched entities are removed.
  - Sources: https://github.com/simgine/bevy_replicon/issues/804

- **bevy_replicon applies a server mutation to an entity the client already despawned** (`fm_bevy_replicon_mutation_after_client_predicted_despawn`; engine bevy_replicon; platforms pc; code type rust; game types any)
  - Symptom: A client predicts a despawn. A mutation from the server for that entity can still arrive and be applied to an entity that no longer exists.
  - Fix: Update to a bevy_replicon version that ignores mutations for entities the client has despawned. Entries are removed when the server later sends the despawn.
  - Root cause: The client can despawn an entity before the server despawn arrives, so a mutation already in flight refers to an entity that is gone.
  - Self-check (runtime): Have the client despawn a replicated entity, then deliver a server mutation for it before the server despawn. Pass when: The late mutation is ignored and the client does not error.
  - Sources: https://github.com/simgine/bevy_replicon/pull/623

- **PlayCanvas camera FOV does not match the FOV used to render in XR, so worldToScreen is wrong** (`fm_webxr_camera_fov_not_updated_during_xr_session`; engine agnostic; platforms vr; code type none; game types vr_interaction)
  - Symptom: During an XR session, CameraComponent.fov stays at the non-XR value, and worldToScreen returns incorrect screen positions.
  - Fix: Update to a PlayCanvas version that includes the XR FOV fix. Do not use the camera FOV property for XR projection math; the XR system controls the rendered FOV.
  - Root cause: The XR system uses its own projection for rendering and does not write that FOV back to the camera, so code that reads the camera FOV uses the wrong value.
  - Self-check (runtime): Enter XR, log CameraComponent.fov and the FOV extracted from the XR projection matrix, and compare worldToScreen with a known point. Pass when: Screen positions computed during XR match the rendered view.
  - Sources: https://github.com/playcanvas/engine/issues/3635

- **A WebXR frame can have no viewer pose when tracking is not ready** (`fm_webxr_getpose_can_be_null_before_tracking_starts`; engine agnostic; platforms vr; code type none; game types vr_interaction)
  - Symptom: Early in a session, especially phone AR, getViewerPose or getPose can return null for several seconds until tracking starts. Using the pose without checking throws or places content wrongly.
  - Fix: Treat a null pose as a normal state: skip drawing or updating from that pose until a pose is returned. Do not assume requestReferenceSpace means tracking has started.
  - Root cause: A reference space can exist before the device has a tracked pose, and a pose can also become null later, for example when tracking is lost or the document is hidden.
  - Self-check (runtime): Start a phone AR session and log the viewer pose on each XR frame from the first frame. Pass when: The app keeps running while the pose is null and starts using the pose only after it is returned.
  - Sources: https://github.com/immersive-web/webxr/issues/674

- **An estimated floor height does not mark WebXR poses as emulatedPosition** (`fm_webxr_emulated_floor_does_not_set_emulated_position`; engine agnostic; platforms vr; code type none; game types vr_interaction)
  - Symptom: A local-floor or bounded-floor space can use a guessed floor height, but emulatedPosition stays false, so code that treats that flag as floor confidence misses the guess.
  - Fix: Do not use emulatedPosition to decide whether the floor height is real. If floor height matters, confirm it with a hit test or another floor check.
  - Root cause: emulatedPosition reports emulated positional tracking. Estimating only the floor height was clarified as not setting that flag, because the flag is also used to recover from tracking loss.
  - Self-check (runtime): Start a floor reference space on a device that estimates floor height, and read emulatedPosition. Pass when: Floor placement is checked separately from emulatedPosition.
  - Sources: https://github.com/immersive-web/webxr/issues/844

- **A-Frame laser-controls keeps showing controller models while the player uses hand tracking** (`fm_aframe_laser_controls_shows_controllers_during_hand_tracking`; engine agnostic; platforms vr; code type none; game types vr_interaction)
  - Symptom: On Quest, laser-controls shows controller models, or white spheres on Quest 3, even when the player is using hand tracking.
  - Fix: Add both laser-controls and hand-tracking-controls to the entity so it switches to whichever input is available. Quest 3 controller models need a newer A-Frame build.
  - Root cause: laser-controls only displays controllers. Hand models come from hand-tracking-controls.
  - Self-check (runtime): Enter VR on a Quest with hand tracking, then pick up the controllers, and watch which model is shown. Pass when: The visible model matches the active input.
  - Sources: https://github.com/aframevr/aframe/issues/5373

- **A-Frame scenes on Quest show stale frames and uneven frame rate in the headset browser** (`fm_aframe_quest_browser_stale_frames_from_os_change`; engine agnostic; platforms vr; code type none; game types vr_interaction)
  - Symptom: In immersive mode on Quest 2 or Quest 3, the scene stutters, especially when turning the head, while the same scene was smooth on A-Frame 1.4.2. Playing audio worked around it.
  - Fix: Update the Meta Quest Browser to version 36.0 or later. The headset browser team identified an OS change and fixed it there; no A-Frame change was required.
  - Root cause: The stutter came from the Quest browser and OS, not from A-Frame. It also reproduced outside A-Frame.
  - Self-check (runtime): Run a simple scene in the Quest browser, turn the head sideways, and note the browser version. Pass when: Head motion stays smooth on Quest Browser 36.0 or later.
  - Sources: https://github.com/aframevr/aframe/issues/5598

- **WebGL context restoration does not reliably bring a lost context back** (`fm_webgl_context_restored_unreliable_prefer_new_context`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: After a context loss, webglcontextrestored may not restore a usable context, especially when the browser has hit a context limit. Chrome limits contexts per domain; Firefox and Safari limit them per page.
  - Fix: On context loss, ask the player to reload, or create a new context instead of depending on webglcontextrestored. Call preventDefault on the context lost event only if you handle restoration, and avoid a loop of repeated losses.
  - Root cause: Restoration depends on browser behavior and on context limits, and those limits differ by browser, so a restored event is not a reliable recovery path.
  - Self-check (runtime): Lose the context, including after creating several contexts, and check whether the scene recovers from webglcontextrestored. Pass when: The game either restores rendering or offers a reload, and does not stay on a blank canvas.
  - Sources: https://github.com/KhronosGroup/WebGL/issues/3057

- **WebGL disables extensions on context loss, and the app must enable them again after restore** (`fm_webgl_extensions_must_be_enabled_again_after_context_restore`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: After a context restore, calls that depend on an extension fail because the extension is no longer enabled.
  - Fix: On webglcontextrestored, call getExtension again for every extension the game uses, then recreate buffers, textures and programs.
  - Root cause: On context loss the browser disables all extensions except WEBGL_lose_context. The restored context does not turn them back on by itself.
  - Self-check (runtime): Enable an extension, lose and restore the context, and use the extension before and after enabling it again. Pass when: Extension calls succeed after the extension is enabled again.
  - Sources: https://github.com/KhronosGroup/WebGL/issues/570

- **WebGL 2 has no buffer mapping, so uniform buffer updates go through a typed array and bufferSubData** (`fm_webgl2_uniform_buffer_update_uses_typed_array_and_buffersubdata`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: Code ported from OpenGL ES 3 looks for mapBufferRange to update a uniform buffer, and WebGL 2 does not provide it.
  - Fix: Keep a typed array beside the buffer, write the new values into the typed array, upload it with bufferSubData, and bind the range with bindBufferRange.
  - Root cause: WebGL 2 cannot map buffers. Updates are copies from a JavaScript typed array.
  - Self-check (runtime): Update several fields of a uniform block through the typed array and one bufferSubData call, then draw. Pass when: The shader reads the updated uniform block values.
  - Sources: https://stackoverflow.com/questions/38841124, https://stackoverflow.com/a/38841252, Attribution: Stack Overflow question 38841124 by 2701808; answer 38841252 by user128511; licensed CC BY-SA 3.0; content paraphrased

- **A large uniform array in WebGL is limited by the vertex or fragment uniform vector count** (`fm_webgl_uniform_array_limited_by_uniform_vector_counts`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: Uploading a large array with uniform1fv fails or is truncated because the shader stage has a uniform limit.
  - Fix: Query MAX_VERTEX_UNIFORM_VECTORS or MAX_FRAGMENT_UNIFORM_VECTORS. The guaranteed minimums are 128 and 16 in WebGL 1, and 256 and 224 in WebGL 2. Count other uniforms too: a mat4 uses 4 vectors. Use a texture or buffer for larger data.
  - Root cause: Uniform storage is a fixed number of vectors per stage, shared by all uniforms in that stage.
  - Self-check (runtime): Query the uniform vector limits, upload an array near the limit, and draw. Pass when: The upload stays within the queried limit, including other uniforms.
  - Sources: https://stackoverflow.com/questions/51624865, https://stackoverflow.com/a/51628844, Attribution: Stack Overflow question 51624865 by 5669031; answer 51628844 by 2639576; licensed CC BY-SA 4.0; content paraphrased

- **Knit client GetService can hang when the requested service does not exist** (`fm_knit_getservice_yields_when_service_name_does_not_exist`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A client calls GetService with a name that does not exist, for example after a service was renamed, and KnitStart appears not to run. There may be no clear error.
  - Fix: Check that the service name matches a service the server exposes. Waiting for the Services folder uses WaitForChild without a timeout. The later wait for the service folder has a 60 second timeout and then errors if the folder is missing.
  - Root cause: The client waits for the Services folder, then waits for the named service. A missing name leaves the client waiting instead of failing immediately.
  - Self-check (runtime): From a client controller, call GetService with a name that no server service uses, and watch whether startup continues. Pass when: A missing service is noticed, and startup does not hang without an explanation.
  - Sources: https://github.com/Sleitnick/Knit/issues/202

- **ReplicaService client setters fail unless they run inside a write function** (`fm_replicaservice_client_setters_only_inside_write_functions`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A client calls a replica setter and gets an error saying replica setters can only be called inside write functions.
  - Fix: Change replica data on the server. On the client, call setters only from write functions, and those write functions are invoked by the server.
  - Root cause: ReplicaService keeps replica state under server control. Client setters are allowed only inside server-invoked write functions.
  - Self-check (runtime): Call a replica setter on the client outside a write function, then apply the same change through a server-invoked write function. Pass when: The client change outside a write function is rejected, and the server-driven write updates the replica.
  - Sources: https://github.com/MadStudioRoblox/ReplicaService/issues/7

- **Rust web-sys get_extension returns an object that must be cast before instanced drawing** (`fm_webgl_angle_instanced_arrays_needs_cast_in_web_sys`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: Calling ANGLE_instanced_arrays from web-sys fails because get_extension returns a JsObject, and there is no constructor for AngleInstancedArrays.
  - Fix: Cast the returned object with dyn_into to web_sys::AngleInstancedArrays, then call draw_arrays_instanced_angle. On WebGL 2, use WebGL2RenderingContext.draw_arrays_instanced instead.
  - Root cause: The extension object is returned as a generic JavaScript object. The instanced draw method is on the typed extension.
  - Self-check (runtime): Request ANGLE_instanced_arrays through web-sys, cast the result, and draw instanced geometry. Pass when: The instanced draw runs without a type error.
  - Sources: https://stackoverflow.com/questions/72834638, https://stackoverflow.com/a/72844643, Attribution: Stack Overflow question 72834638 by 12347963; answer 72844643 by 5396835; licensed CC BY-SA 4.0; content paraphrased

- **A WebGL 2 occlusion query is a poor tool for culling a large scene** (`fm_webgl2_occlusion_query_is_not_general_occlusion_culling`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: A city scene uses ANY_SAMPLES_PASSED queries for occlusion culling, and the query result stays 1 or arrives too late to cull within the frame.
  - Fix: Cull on the CPU with frustum checks, portals or octrees. On the GPU, draw opaque objects front to back and let the depth test reject hidden fragments. Keep occlusion queries for a few effects such as lens flare.
  - Root cause: An occlusion query reports whether samples passed, and the result is not ready immediately. It does not replace scene-level visibility tests.
  - Self-check (runtime): Compare CPU frustum culling plus front-to-back depth testing with per-object occlusion queries on a large scene. Pass when: Hidden objects are skipped without waiting on query results each frame.
  - Sources: https://stackoverflow.com/questions/40082085, https://stackoverflow.com/a/40089746, Attribution: Stack Overflow question 40082085 by 6703381; answer 40089746 by 533037; licensed CC BY-SA 3.0; content paraphrased

## Wave 37: Challenge Playbook & Micro-Insights

### Roblox features gated by device trust are always unavailable during Studio playtests (`ch_roblox_device_trust_pending_blocks_studio_tests`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A trading or other feature protected by device trust never becomes available in a Studio playtest.
- **Root cause:** Roblox does not check devices in Studio, so the trust level stays Pending and EvaluatePlayerDeviceTrust does not run.
- **Fix:** Put the trust policy in a function that takes a trust level as input. In Studio, when RunService:IsStudio() is true, call that policy with each trust level to test it; keep the real server-side trust check outside Studio.
- **Self-check (runtime):** Run a unit test that calls the policy function with every trust level and compares each result with the intended allow list; also assert that the Studio-only bypass is not reachable in a published server. Pass when: Every trust level produces the intended decision, and the published server still uses the real trust level.
- **Micro-insights:** Scripts that treat Pending as untrusted will also disable gated features in Studio.
- **Playbooks:** [roblox/TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md#wave-37-troubleshooting)
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/device-trust.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox automated tests do nothing when a Studio-only testing service runs in a published game (`ch_roblox_scripted_studio_tests_noop_in_published_game`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A scripted multi-client or input test appears to finish without creating clients or sending input when run outside Studio.
- **Root cause:** StudioDeviceSimulatorService, StudioTestService, and VirtualInput (a Not Creatable class obtained via UserInputService:CreateVirtualInput(), not game:GetService) work only in Studio and do not run automated tests in a published experience.
- **Fix:** Run automated tests that use StudioDeviceSimulatorService, StudioTestService, or VirtualInput (obtained via UserInputService:CreateVirtualInput()) from a Studio plugin or Studio build pipeline, and fail the test run if it is not executing in Studio.
- **Self-check (runtime):** Start the automated test in Studio and in a published test session, and assert that the published run reports an explicit failure while the Studio run creates the requested clients. Pass when: Tests cannot report success unless the Studio test services actually ran.
- **Micro-insights:** StudioTestService can start a server with up to 8 simulated clients, add players mid-session and trigger client disconnects.
- **Playbooks:** [roblox/TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md#wave-37-troubleshooting)
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/studio/testing-modes.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox Studio VR test cannot be restarted after the headset disconnects (`ch_roblox_vr_headset_disconnect_requires_studio_restart`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** During a Studio VR playtest the headset cable disconnects, and starting VR testing again does not work.
- **Root cause:** A Studio VR testing session does not recover after the headset cable disconnects or the Roblox Studio Beta app on the headset closes.
- **Fix:** Restart Studio, reconnect and configure the headset's OpenXR runtime before launching Studio, and make sure Enable VR Mode is on in Studio Settings under Rendering.
- **Self-check (log):** At the start of a VR test checklist, record whether Studio was launched after the OpenXR runtime was configured and whether VRService reports the headset active; if a disconnect occurs, require a Studio restart before continuing. Pass when: The VR playtest starts with the headset active after the restart.
- **Micro-insights:** Studio VR headset testing is documented as supported only on Windows. VR emulation through Device Simulator can test headset and controller input without a physical headset.
- **Playbooks:** [roblox/TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md#wave-37-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/studio/testing-modes.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Unreal command-line automation tests hang or do not exit in a CI job (`ch_unreal_headless_automation_tests_do_not_exit`)
- **Platforms / Engine / Language:** unknown | `unreal` | cpp
- **Symptom:** Running Unreal automation tests from the command line does not produce a finished, logged test run that a CI job can collect.
- **Root cause:** Starting the tests alone does not tell the unattended process how to handle prompts and when the test queue has finished.
- **Fix:** Launch the Unreal editor with the project and -ExecCmds="Automation RunTests <test filter>", plus -unattended -nopause -testexit="Automation Test Queue Empty" and -log=<file>.
- **Self-check (runtime):** Run a CI smoke job with one known passing and one intentionally failing test, enforce a timeout, and parse the resulting log. Pass when: The process exits on its own, and the log records both test results.
- **Micro-insights:** Automation List lists available tests, and automation commands can be chained with commas. The cited answer describes Unreal Engine 4.10; on macOS the log was stored under the user's Library/Logs folder.
- **Playbooks:** [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://stackoverflow.com/q/29135227), [2](https://stackoverflow.com/a/35339200)
- **Attribution:** Stack Overflow question 29135227 by 353820; answer 35339200 by 353820; licensed CC BY-SA 3.0; https://stackoverflow.com/q/29135227; content paraphrased

## Wave 40: Challenge Playbook & Micro-Insights

### A Roblox smoke test needs to run a Luau script in Studio from the command line and capture its output (`ch_roblox_studio_cli_runscript_smoke_test`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Automated checks need to open a place in Studio, run a test script and collect output without manual clicking.
- **Root cause:** A command-line task can run test code inside the real Studio environment and write results to a file, which lets a build step check the place without a person.
- **Fix:** Roblox Studio command-line options include --task RunScript, which executes a Luau script after a place finishes loading, at the same permission level as the Studio command bar. --runScriptFile is required and takes an absolute path to a .lua or .luau file. Optional --outputFile writes script output to a file, and --quitAfterExecution closes Studio after the script finishes. Combine with --placeId and --universeId for a published place, or --localPlaceFile for a local place; if those are omitted, Studio opens the default empty baseplate and runs the script there. Because the script has command-bar permissions, keep test scripts in version control and review them.
- **Self-check (runtime):** Run Studio with --task RunScript, --localPlaceFile, --runScriptFile, --outputFile and --quitAfterExecution on a test place. Assert Studio exits and the output file contains the expected pass lines. Pass when: The command finishes, Studio closes, and the output file shows the smoke test result.
- **Micro-insights:** Studio CLI documentation: --task RunScript executes a Luau script after a place finishes loading; scripts run at the same permission level as the Studio command bar. Same page: --runScriptFile is required and is an absolute path; --outputFile is optional; --quitAfterExecution closes Studio after execution; without place arguments the default empty baseplate is used. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/studio/cli), [2](https://github.com/Roblox/creator-docs/blob/main/content/en-us/studio/cli.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox contact check using BindToCollisionSummaries reports no contacts in cases where parts touch (`ch_roblox_collision_summaries_missing_on_server_or_for_noncolliding_parts`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A test or gameplay script subscribes with BasePart:BindToCollisionSummaries to check contacts, but some contacts never appear, or appear only on one machine.
- **Root cause:** Contact reports are generated by the machine that simulates the contact and only for colliding, awake contacts. A missing report does not always mean no contact.
- **Fix:** The BindToCollisionSummaries reference lists reporting limits: contacts between multiple sleeping parts do not produce summaries; contacts from parts with CanCollide false do not produce summaries; nothing is replicated, and each client generates summaries for the collisions it owns, so a server script does not see contacts owned by a client. Non-convex geometry can produce several summaries for the same pair in one substep, and physics substeps can deliver several summaries per frame in one callback, with a Time field you can use to order them. Use this API where those limits fit, and use other checks such as spatial queries when contacts with non-colliding parts or server-side views of client-owned contacts are needed.
- **Self-check (runtime):** Subscribe on the server and on the owning client for the same parts, including a CanCollide false part and sleeping parts. Compare summaries with a spatial query of overlapping parts. Pass when: The contact check reports the contacts the design cares about, or the test documents which contacts this API cannot report.
- **Micro-insights:** BasePart:BindToCollisionSummaries reference: contacts between multiple sleeping parts do not produce summaries; contacts from parts with CanCollide false do not produce summaries; nothing is replicated, each client generates summaries for the collisions it owns. Same reference: non-convex collision geometry produces one summary per pair of touching convex hulls; several substeps can deliver several summaries in one callback; use Time to order them. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/BasePart#BindToCollisionSummaries)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### three.js renderer.info shows fewer draw calls or triangles than the frame really uses when post-processing renders several passes (`ch_threejs_renderer_info_counts_only_last_pass_with_postprocessing`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** A performance check reads renderer.info.render.calls or triangles after rendering through EffectComposer or another multi-pass setup, and the numbers look lower than expected.
- **Root cause:** Per-render counters reset at each render call. A frame made of several render calls shows only the last call unless the reset is controlled.
- **Fix:** The WebGLRenderer.info documentation says these data are reset at each render call by default, and that with multiple render passes per frame, such as post-processing, it can be better to reset with a custom pattern: set renderer.info.autoReset = false and call renderer.info.reset() when a single frame is finished. Read the totals after the whole frame. In three.js 0.188.0 the automatic reset happens before the shadow map pass, so shadow rendering is included in the default counts; a 2026 forum report described an earlier order that dropped shadow counts, fixed from r185.
- **Self-check (runtime):** Render a scene directly and through a composer with autoReset true, then with autoReset false and reset once per frame. Compare calls and triangles. Pass when: The reported counts include every pass of the frame when multi-pass rendering is used.
- **Micro-insights:** three.js WebGLRenderer.info documentation: reset at each render call by default; for multiple render passes per frame set autoReset to false and call reset() after the frame. three.js 0.188.0 source: if info.autoReset is true, info.reset() runs before shadowMap.render. three.js forum, 'WebGLRenderer.info and autoReset' (May 2026): with shadows, manual reset timing changed counts in r184; reply says fixed starting from r185.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-40-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-40-troubleshooting)
- **Sources:** [1](https://threejs.org/docs/#api/en/renderers/WebGLRenderer.info), [2](https://discourse.threejs.org/t/webglrenderer-info-and-autoreset/91823), [3](https://github.com/mrdoob/three.js/blob/dev/src/renderers/WebGLRenderer.js)

### Repeated retries slowly add objects, listeners or timers that a single retry does not reveal (`ch_retry_loop_soak_counts_leftover_objects`)
- **Platforms / Engine / Language:** web, roblox, vr | `core` | none
- **Symptom:** One retry looks fine, but after many deaths and retries the game gets slower, actions happen more than once, or old objects remain.
- **Root cause:** Leaks and duplicate handlers often add a small constant per retry. A single retry can look correct while repeated retries accumulate.
- **Fix:** Consider but test: add an automated loop that dies or retries many times, for example 50 retries, and records counts that should return to a baseline after each retry, such as scene children, active tweens or timers, event listeners on long-lived emitters, and renderer memory counts. Fail if any count grows steadily. This complements existing restart-leak nodes by making the check a repeated loop rather than a single restart.
- **Self-check (runtime):** Run the retry loop and plot each counter per retry. Compare the slope with zero. Pass when: All tracked counts return to the baseline after every retry, within a small tolerance for caches that are expected to grow once.
- **Micro-insights:** Hypothesis from the backlog item on restart and retry leaks: repeated retries reveal accumulation that one retry hides. Fair test: 50 automated retries with per-retry counts; a steady upward slope refutes the claim that retries are clean.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-40-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-40-troubleshooting)
- **Sources:** [1](https://phaser.discourse.group/t/safely-restarting-a-scene/11557)
- **Attribution:** Phaser forum post, licensed CC BY-SA; content paraphrased

## Wave 45: Challenge Playbook & Micro-Insights

### A Roblox Team Test runs the place version saved when the session started (`ch_roblox_team_test_runs_version_saved_when_started`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Collaborators join a Team Test and do not see edits made after the session began.
- **Root cause:** Studio testing modes documentation says a Team Test runs the version of the place saved when it started. While in a Team Test, the testing modes dropdown is disabled until the tester stops.
- **Fix:** Save the place before starting a Team Test, and restart the session after saving new changes that testers need to see.
- **Self-check (runtime):** Start a Team Test, save a visible change to the place, and check whether the running session shows it; then end and restart the Team Test. Pass when: The running session shows the version saved at start, and the restarted session shows the newly saved change.
- **Micro-insights:** Synopsis: Roblox Studio test modes and simulation state (syn_D14_2_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_playtest_agent_false_pass_coverage_caps`: Both concern what a Roblox playtest actually runs.; `pairs_with` `fm_roblox_studio_mcp_edit_during_playtest_and_save`: Both concern edits and saved versions during Studio tests.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/studio/testing-modes)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox LogService:GetLogHistoryAsync() works only during a Team Test (`ch_roblox_getloghistoryasync_only_during_team_test`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A test helper tries to read another participant's logs in a solo playtest or live game and fails or gets nothing.
- **Root cause:** LogService:GetLogHistoryAsync() returns up to the 512 most recent log entries of a Team Test participant's client, or of the Team Test server when passed User.fromId(0). It only works during a Team Test and is disabled in solo playtesting and live games. It fetches logs over the network and can error, so calls should be wrapped in pcall. The API reference says it is only available from a participant's client during a Team Test.
- **Fix:** Call GetLogHistoryAsync() only from a Team Test client, wrap it in pcall, and use LogService:GetLogHistory() for the local log history elsewhere.
- **Self-check (runtime):** Call GetLogHistoryAsync() in a solo Studio playtest and in a Team Test, with pcall, and record the results. Pass when: The call succeeds only in the Team Test, and failures elsewhere are caught and reported instead of stopping the test.
- **Micro-insights:** Synopsis: Roblox Studio test modes and simulation state (syn_D14_2_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_team_test_runs_version_saved_when_started`: Both are specific to Roblox Team Test.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/LogService), [2](https://create.roblox.com/docs/studio/testing-modes)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox RunService:IsRunning() and IsEdit() both return false while a Studio simulation is paused (`ch_roblox_isrunning_and_isedit_both_false_while_paused`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A test script decides it is in edit mode or not running because it checks only one of IsRunning() or IsEdit() while the playtest is paused.
- **Root cause:** RunService:IsRunning() returns the inverse of RunService:IsEdit(), except when the simulation has been paused, in which case both methods return false.
- **Fix:** Do not treat IsEdit() true as the only alternative to IsRunning(). When paused state matters, check both, and treat both false as paused.
- **Self-check (runtime):** In a Studio playtest, log IsRunning() and IsEdit() while running, while paused, and after stopping. Pass when: While paused both return false, and the test logic does not misclassify the paused state.
- **Micro-insights:** Synopsis: Roblox Studio test modes and simulation state (syn_D14_2_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_isrunmode_false_when_started_with_runservice_run`: Both concern RunService state queries in Studio.; `pairs_with` `ch_roblox_studio_cli_runscript_smoke_test`: Both concern detecting Studio run state in automated tests.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/RunService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox RunService:Stop() does not restore the place to its state before the simulation (`ch_roblox_runservice_stop_keeps_simulation_changes`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An automated Studio test stops the simulation with RunService:Stop(), and changes made by physics and scripts remain in the place.
- **Root cause:** RunService:Stop() (PluginSecurity — Studio plugins and Command Bar only) stops the simulation, but unlike the Stop button in Studio it does not restore the experience to the state it was in before the simulation ran. Changes made by physics and scripts persist.
- **Fix:** Use the Studio Stop button when the place must return to its pre-simulation state, or restore changed objects explicitly after RunService:Stop().
- **Self-check (runtime):** Record a part's position, run the simulation with RunService:Run(), move the part, call RunService:Stop(), and compare the position with the recorded one. Pass when: After a scripted stop, the test either restores the recorded state or reports that changes persisted.
- **Micro-insights:** Synopsis: Roblox Studio test modes and simulation state (syn_D14_2_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_studio_mcp_edit_during_playtest_and_save`: Both concern changes that persist from Studio simulation.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/RunService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox RunService:IsRunMode() is false when the simulation was started with RunService:Run() (`ch_roblox_isrunmode_false_when_started_with_runservice_run`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A plugin starts a simulation with RunService:Run() and checks IsRunMode() to detect a Run playtest, but it returns false.
- **Root cause:** RunService:IsRunMode() returns true only if the simulation was started using the Run button in Studio, which runs without the user's player character. It returns false if the simulation was started using RunService:Run() (which requires PluginSecurity). It stays true while paused and returns false after Stop.
- **Fix:** Do not use IsRunMode() to detect simulations started by RunService:Run(). Track how the simulation was started, or use IsRunning() together with the paused-state check.
- **Self-check (runtime):** Start a simulation with the Studio Run button and check IsRunMode(); stop, start one with RunService:Run(), and check again. Pass when: IsRunMode() is true only for the Run button session, and the test detects script-started simulations by its own record.
- **Micro-insights:** Synopsis: Roblox Studio test modes and simulation state (syn_D14_2_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_player_isverified_always_false_in_studio`: Both concern Studio-only values that differ from expectations.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/RunService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox ScreenshotHud capture is flagged GUI-free only when both hide options are enabled (`ch_roblox_screenshothud_gui_free_flag_needs_both_hide_options`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A screenshot check expects captures to be marked GUI-free, but captures keep the GUI flag when only one hide option is on.
- **Root cause:** A saved capture is only flagged as GUI-free when both ScreenshotHud.HideCoreGuiForCaptures and ScreenshotHud.HidePlayerGuiForCaptures are enabled. Both default to true.
- **Fix:** Keep both hide options enabled when captures must be flagged GUI-free, and check both properties in screenshot verification.
- **Self-check (runtime):** Capture with both options true, then with each one false, and compare the GUI-free flag on the saved captures. Pass when: The capture is flagged GUI-free only when both options are true.
- **Micro-insights:** Synopsis: Visual and input checks that miss GUI or layers (syn_D14_3_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_studio_mcp_play_screenshot_missing_ui`: Both concern Roblox screenshots and UI visibility.; `pairs_with` `ch_playwright_screenshot_diff_tolerance`: Both concern screenshot checks.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/ScreenshotHud)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Phaser DOM Elements are not clipped correctly when the camera size differs from the canvas (`ch_phaser_dom_elements_not_clipped_when_camera_size_differs`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** HTML UI placed as DOM Elements spills outside a camera viewport that was resized to be smaller than the canvas.
- **Root cause:** The DOM container is sized to match the game canvas and clipped accordingly. DOM Elements respect camera scrolling and scrollFactor, but if the camera size is changed so it no longer matches the canvas, they won't be clipped accordingly. DOM Elements also cannot be enabled for input with setInteractive; native listeners are added with addListener.
- **Fix:** Keep camera sizes equal to the canvas when DOM Elements must be clipped to the camera, or clip the DOM container with CSS, and test screenshots at each camera size.
- **Self-check (runtime):** Add a DOM Element near a camera edge, resize that camera to be smaller than the canvas, and capture the screen. Pass when: The DOM Element is clipped at the intended boundary, or the test flags the mismatch.
- **Micro-insights:** Synopsis: Visual and input checks that miss GUI or layers (syn_D14_3_w45). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `fm_clipping_silently_disabled_by_rotation`: Both concern clipping that does not apply as expected.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/gameobjects/domelement/DOMElement.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Phaser Layer.setInteractive() does nothing, so a Layer cannot receive input (`ch_phaser_layer_setinteractive_does_nothing`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A menu puts buttons in a Layer and calls setInteractive() on the Layer to catch clicks, but no events fire.
- **Root cause:** A Phaser Layer cannot be enabled for input. Layer.setInteractive() does nothing and exists only so the Layer has the same shape as a Game Object.
- **Fix:** Enable input on the child Game Objects inside the Layer instead of on the Layer itself.
- **Self-check (runtime):** Call setInteractive() on a Layer, click it, and check for input events; then enable input on its children and click again. Pass when: Input events come from the interactive children, and no test depends on input from the Layer.
- **Micro-insights:** Synopsis: Visual and input checks that miss GUI or layers (syn_D14_3_w45). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `fm_ui_hit_test_gated_by_render_or_pointer_state`: Both concern UI input that does not respond.; `pairs_with` `ch_phaser_invisible_camera_skips_input_tests`: Both concern Phaser input checks.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/gameobjects/layer/Layer.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

## Wave 49: Challenge Playbook & Micro-Insights

### Phaser clicks and taps land in the wrong place when the canvas or a parent is rotated or scaled with CSS (`ch_phaser_pointer_position_wrong_with_css_transformed_canvas`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** When the game canvas or one of its parent elements has a CSS transform, for example rotate(90deg) to force landscape in a portrait-locked webview, pointer and touch positions are wrong, so buttons react in the wrong place.
- **Root cause:** Pointer coordinates were converted with separate transformX and transformY calls, which assume the canvas is not rotated, scaled or skewed by CSS.
- **Fix:** Update Phaser to 4.3.0 or later (PR #7278). ScaleManager gains transformXY(), which accounts for CSS rotation, scale and skew through DOMMatrix, and InputManager.transformPointer() uses it. When no CSS transform is present it falls back to the old math, so there is no extra cost.
- **Self-check (runtime):** Apply a CSS transform such as rotate(90deg) or scale(1.5) to the canvas and to a parent element, then tap known buttons and log the pointer's game coordinates. Pass when: Each tap reports the game coordinates of the point that was touched, for every tested transform.
- **Micro-insights:** Synopsis: Input, timing and device testing problems found in playtests (syn_D14_2_w49). API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Linked challenges:** `pairs_with` `ch_phaser_scale_manager_refreshes_bounds_every_interval_after_scroll`: Both are Phaser ScaleManager coordinate problems.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/scale/ScaleManager.js), [2](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/input/InputManager.js), [3](https://github.com/phaserjs/phaser/pull/7278)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

### A Phaser object at world (0, 0) gets pointerover and pointerout events with no input when setPollAlways is on (`ch_phaser_poll_always_phantom_pointer_events_at_world_origin`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** With scene.input.setPollAlways() enabled, an interactive object whose hit area covers world (0, 0) receives pointerover and pointerout events even though the mouse never moves and nothing is touched.
- **Root cause:** updatePoll hit-tested every pointer in input.manager.pointers each frame, including the spare touch pointer (id 1) that Phaser allocates but keeps parked at world (0, 0) with active false until the first real touch.
- **Fix:** Update Phaser to 4.3.0 or later (PR #7320), which skips inactive pointers when polling.
- **Self-check (runtime):** Enable setPollAlways(), place an interactive sprite at (0, 0), and wait several seconds without moving the mouse or touching the screen while logging pointerover and pointerout. Pass when: No pointerover or pointerout events fire without real input.
- **Micro-insights:** Synopsis: Input, timing and device testing problems found in playtests (syn_D14_2_w49). API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Linked challenges:** `pairs_with` `ch_phaser_left_button_released_true_on_press`: Both are Phaser pointer state reported wrongly.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/input/InputPlugin.js), [2](https://github.com/phaserjs/phaser/pull/7320)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

### Phaser Pointer.leftButtonReleased() returns true when the left button is pressed (`ch_phaser_left_button_released_true_on_press`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** Code that checks pointer.leftButtonReleased() to detect a click release also sees true at the moment the left button is pressed, so release actions fire on press.
- **Root cause:** In the branch where buttons is not zero, the check looked only at which button changed and did not check that the left button was no longer held.
- **Fix:** Update Phaser to 4.3.0 or later (PR #7367). The nonzero-buttons branch now also checks that the left button is not down, and release detection still works when another mouse button stays pressed.
- **Self-check (runtime):** Press and release the left mouse button, alone and while holding the right button, and log leftButtonReleased() on each event; also test touch start and end. Pass when: leftButtonReleased() is true only on a left-button release, including when another button stays held.
- **Micro-insights:** Synopsis: Input, timing and device testing problems found in playtests (syn_D14_2_w49). API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/input/Pointer.js), [2](https://github.com/phaserjs/phaser/pull/7367)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

### A Phaser timer runs a frame late when another timer's callback removes an event (`ch_phaser_clock_skips_next_timer_when_callback_removes_event`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** When a timer callback removes an event from the Clock, for example by restarting its own timer with this.time.addEvent(timer) or calling removeEvent, the next timer in the list is skipped for that frame and runs late.
- **Root cause:** Clock.update spliced the _active list in the middle of its loop, so the event that moved into the removed slot was skipped.
- **Fix:** Update Phaser to 4.3.0 or later (PR #7410), which steps the loop index back when the current slot no longer holds the event that was just processed.
- **Self-check (runtime):** Create several timers due on the same frame, make the first one's callback remove or restart itself, and record the frame on which each later timer fires. Pass when: Every timer fires on its due frame, even when an earlier callback removes an event.
- **Micro-insights:** Synopsis: Input, timing and device testing problems found in playtests (syn_D14_2_w49). API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Linked challenges:** `pairs_with` `ch_phaser_fps_limit_makes_game_time_run_fast`: Both make Phaser timers fire at the wrong time.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/time/Clock.js), [2](https://github.com/phaserjs/phaser/pull/7410)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

### Phaser scene timers run fast when an FPS limit is set (`ch_phaser_fps_limit_makes_game_time_run_fast`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** With fps.limit set, scene timers and other delta-driven systems finish early; at 75 Hz with fps.limit 91 and smoothing disabled, about 1406 ms of game time passed during 1000 ms of real time.
- **Root cause:** The FPS limiter kept a modulo remainder to preserve its update cadence, but that remainder had already been delivered in the previous game-step delta, so it was counted twice.
- **Fix:** Update Phaser to 4.3.0 or later (PR #7395), which tracks the limiter phase separately from the elapsed time waiting for the next game update, so each accumulated delta is delivered once.
- **Self-check (runtime):** Run the game with fps.limit set to a value that does not divide the display rate, start a delayed call for 1000 ms, and compare when it fires with a real clock. Pass when: Game time advances at the same rate as real time, within normal frame jitter.
- **Micro-insights:** Synopsis: Input, timing and device testing problems found in playtests (syn_D14_2_w49). API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/core/TimeStep.js), [2](https://github.com/phaserjs/phaser/pull/7395)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

### Phaser keeps refreshing the canvas bounds after the page is scrolled (`ch_phaser_scale_manager_refreshes_bounds_every_interval_after_scroll`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** After the page scrolls, ScaleManager treats an unchanged canvas as if it had moved and refreshes it on every resize interval, causing needless work.
- **Root cause:** ScaleManager stores canvas bounds in page coordinates, but getParentBounds() compared them with viewport-relative coordinates from getBoundingClientRect().
- **Fix:** Update Phaser to 4.3.0 or later (PR #7342). The bounds check now converts the current canvas rectangle to page coordinates, the same way updateBounds() does, before comparing it with the cached bounds.
- **Self-check (runtime):** Scroll the page horizontally and vertically with the game running, and count bounds refreshes while the canvas does not move. Pass when: No repeated refreshes happen after scrolling unless the canvas actually moves or its parent resizes.
- **Micro-insights:** Synopsis: Event dispatch and layout refresh regressions (syn_D14_5_w49). API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/scale/ScaleManager.js), [2](https://github.com/phaserjs/phaser/pull/7342)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

### PixiJS background loading stops forever after one background asset fails (`ch_pixijs_background_loader_stalls_after_failed_asset`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** If one asset loaded in the background fails, later background assets never load, and adding more or re-enabling background loading does not restart it.
- **Root cause:** BackgroundLoader._next() awaited the load with no error handling. With the Loader's default strategy 'throw', one failed background asset rejected _next(), _isLoading stayed true forever, and later add() or active = true calls did nothing because both check !this._isLoading.
- **Fix:** Update PixiJS to 8.24.0 or later (PR #12560). The load is wrapped in try/catch/finally: failures are reported through the existing warn() logger, _isLoading is always reset, and the queue continues with the next asset.
- **Self-check (runtime):** Queue several background assets where one URL is missing, then add another background asset after the failure. Pass when: A warning is logged for the failed asset, and the remaining and newly added background assets still load.
- **Micro-insights:** Synopsis: Automated tests and loading or rendering failures at startup (syn_D14_1_w49). API names were checked against PixiJS 8.24.0 source (faa85b9).
- **Linked challenges:** `pairs_with` `ch_phaser_loader_gives_up_too_quickly_on_flaky_network`: Both are web asset loading failures after a failed request.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/assets/BackgroundLoader.ts), [2](https://github.com/pixijs/pixijs/pull/12560)
- **Attribution:** PixiJS source, licensed MIT; content paraphrased

### A PixiJS parent's onpointerdown, onclick or onpointertap handler runs twice for one event on a child (`ch_pixijs_parent_on_handler_runs_twice_per_child_event`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A toggle on a parent container flips twice and cancels itself, a counter doubles, and the child's stopPropagation() cannot stop the first call.
- **Root cause:** propagate() called notifyTarget for every ancestor in the capturing walk and again while bubbling, and notifyTarget called currentTarget['on' + type] every time, whatever the phase. The property handlers were meant to mimic v6 and the DOM, where they run once, at the target or while bubbling.
- **Fix:** Update PixiJS to 8.24.0 or later (PR #12526), which skips the property handler call during the capturing walk. Capture listeners added with addEventListener(type, fn, true) or oncapture behave as before. Behavior change: a parent's property handler can no longer run before the child and stop it with stopPropagation(); use a capture listener for that.
- **Self-check (runtime):** Put a toggle in a parent's onclick handler, click a child, and count how many times the parent handler runs. Pass when: The parent handler runs once per event.
- **Micro-insights:** Synopsis: Event dispatch and layout refresh regressions (syn_D14_5_w49). API names were checked against PixiJS 8.24.0 source (faa85b9).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/events/EventBoundary.ts), [2](https://github.com/pixijs/pixijs/pull/12526)
- **Attribution:** PixiJS source, licensed MIT; content paraphrased

### PixiJS stencil masks crash after a failed render that is retried (`ch_pixijs_stencil_mask_crash_after_rejected_render_target_bind`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** When the first render on a renderer throws, for example because mipLevel 1 is not supported on an antialiased RenderTexture, retrying the same target with valid options crashes as soon as a stencil mask draws, on WebGL and WebGPU.
- **Root cause:** RenderTargetSystem.bind() recorded the target as current before the pass started. After a failed start, the retry looked like a rebind of the same target, so onRenderTargetChange did not fire and the stencil system never received the target.
- **Fix:** Update PixiJS to 8.24.0 or later (PR #12552). bind() now records the binding only after the pass starts, and the WebGL adaptor receives the target being opened.
- **Self-check (runtime):** Force a render to fail on its first bind, retry with valid options, and draw a stencil-masked sprite; check pixels inside and outside the mask. Pass when: The retry renders without a crash, and the stencil mask clips correctly.
- **Micro-insights:** Synopsis: Automated tests and loading or rendering failures at startup (syn_D14_1_w49). API names were checked against PixiJS 8.24.0 source (faa85b9).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/rendering/renderers/shared/renderTarget/RenderTargetSystem.ts), [2](https://github.com/pixijs/pixijs/pull/12552)
- **Attribution:** PixiJS source, licensed MIT; content paraphrased

### A PixiJS DOMContainer throws a TypeError on every render when the renderer uses an OffscreenCanvas (`ch_pixijs_domcontainer_throws_on_offscreencanvas`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** When the renderer draws to an OffscreenCanvas, each render that includes a DOMContainer throws a TypeError.
- **Root cause:** CanvasObserver left its canvas unset for an OffscreenCanvas, but ensureAttached read the canvas's parentNode without checking, and DOMPipe calls ensureAttached after every render that has a DOMContainer.
- **Fix:** Update PixiJS to 8.24.0 or later (PR #12431). ensureAttached now does nothing when there is no canvas to attach to, and the constructor skips a canvas without getBoundingClientRect. On such a canvas a DOMContainer is not shown.
- **Self-check (runtime):** Create a renderer on an OffscreenCanvas, add a DOMContainer, and render several frames while watching the console. Pass when: No TypeError is thrown; the DOMContainer is simply not displayed on the OffscreenCanvas.
- **Micro-insights:** Synopsis: Automated tests and loading or rendering failures at startup (syn_D14_1_w49). API names were checked against PixiJS 8.24.0 source (faa85b9).
- **Linked challenges:** `pairs_with` `ch_pixijs_text_measurement_fails_when_offscreencanvas_cannot_measure`: Both are PixiJS failures on OffscreenCanvas.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/dom/DOMContainer.ts), [2](https://github.com/pixijs/pixijs/pull/12431)
- **Attribution:** PixiJS source, licensed MIT; content paraphrased

### PixiJS text measurement fails on a host whose OffscreenCanvas cannot measure text (`ch_pixijs_text_measurement_fails_when_offscreencanvas_cannot_measure`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** On some hosts, every text measurement fails, so text layout and sizing break.
- **Root cause:** CanvasTextMetrics chose its measuring canvas by checking that the OffscreenCanvas 2D context had a measureText member, without calling it. The canvas is cached for the life of the page, so on a host whose context has the member but throws or returns no width, every later measurement failed.
- **Fix:** Update PixiJS to 8.24.0 or later (PR #12432). The check now calls measureText once and keeps the OffscreenCanvas only if it returns a width; otherwise it uses the canvas from DOMAdapter.
- **Self-check (runtime):** On the affected host, measure several Text objects and compare their widths with the same text on a normal browser. Pass when: Text widths are measured correctly and match the normal browser.
- **Micro-insights:** Synopsis: Automated tests and loading or rendering failures at startup (syn_D14_1_w49). API names were checked against PixiJS 8.24.0 source (faa85b9).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/scene/text/canvas/CanvasTextMetrics.ts), [2](https://github.com/pixijs/pixijs/pull/12432)
- **Attribution:** PixiJS source, licensed MIT; content paraphrased

### three.js TrackballControls pinch zooms the wrong way, and a cancelled pointer leaves controls stuck (`ch_threejs_trackball_pinch_wrong_direction_and_pointercancel_stuck`)
- **Platforms / Engine / Language:** web, mobile | `threejs` | js_ts
- **Symptom:** With TrackballControls, a two-finger pinch can zoom the wrong way or jump. After a cancelled pinch the mouse wheel does nothing, after a cancelled mouse press hovering rotates the camera, and a stray touch move can throw a TypeError.
- **Root cause:** onTouchStart() took the two-finger start distance and midpoint from the stored pointerdown events, while onTouchMove() measured from the tracked current positions, so if the first finger moved before the second landed, the start distance was off. pointercancel only removed the pointer and did not reset state or remove the document listeners.
- **Fix:** Update three.js to r188 or later (PR #36028). The pinch start now uses the tracked current positions, and pointercancel resets the state and removes the listeners, the same fix OrbitControls received earlier.
- **Self-check (runtime):** On a touch screen, start a pinch where the first finger moves slightly before the second lands, and check the zoom direction. Cancel a pinch and a mouse press, for example with a system gesture, then use the wheel and hover. Pass when: Pinch zoom follows the fingers, and after a cancelled pointer the wheel and hover behave normally with no TypeError.
- **Micro-insights:** Synopsis: Input, timing and device testing problems found in playtests (syn_D14_2_w49). API names were checked against three.js source at 631b2cb (after r188).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/631b2cbac5456bc34d128fdb139f682f29c2da7b/examples/jsm/controls/TrackballControls.js), [2](https://github.com/mrdoob/three.js/pull/36028)
- **Attribution:** three.js source, licensed MIT; content paraphrased

### Roblox Luau tests registered with TestService do not run, time out, or collide with another run (`ch_roblox_testservice_automated_luau_tests_in_studio`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Automated tests written with TestService never register or run, a slow test is reported as failed, or a second run started while one is in progress does not behave as expected.
- **Root cause:** The test APIs only work while TestService.Enabled is true: during Studio playtests (Play, Play Here or Run) and on a Team Test server. Enabled is false in Edit mode and in published games. A test that runs longer than its TimeoutSec, 30 seconds by default, is reported as timed out. Only one run can be in progress at a time.
- **Fix:** Register tests with TestService:RegisterTest() or group them with RegisterSuite(), run them with TestService:RunTestsAsync(), optionally filtered by suite, and read the results it returns. Guard registration with if not TestService.Enabled then return end so the code does nothing in published games. Give slow tests a larger TimeoutSec, and start a new run only after the previous one finishes.
- **Self-check (runtime):** Run the tests in a Studio playtest and check the printed summary, then run the same place as a published game and confirm nothing registers or runs. Pass when: In Studio every test reports pass, fail or timeout as expected, and in a published game the test code does nothing.
- **Micro-insights:** Synopsis: Automated tests and loading or rendering failures at startup (syn_D14_1_w49). RunTestsAsync yields until every test finishes and prints a summary. Tests registered while a run is in progress wait for the next run. API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Linked challenges:** `pairs_with` `ch_roblox_controller_emulator_vr_poses_without_headset`: Both are Roblox Studio testing tools.; `pairs_with` `ch_roblox_scripted_studio_tests_noop_in_published_game`: Both concern Studio-only Roblox testing that does nothing in published games.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/TestService.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox VR or gamepad controls cannot be tested in Studio without the hardware (`ch_roblox_controller_emulator_vr_poses_without_headset`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A Roblox game with gamepad or VR controls is hard to test in Studio when no controller or headset is connected, and VR interactions that depend on where the player looks are hard to reproduce.
- **Root cause:** Studio input normally comes from the real devices. The Controller Emulator provides emulated devices driven by the keyboard and mouse instead.
- **Fix:** Open the Controller Emulator in Studio and pick the device to emulate, such as a gamepad or a Quest 2 or Quest 3 headset. While the widget has focus, keyboard input goes to the emulated device using its mappings. For VR, the Headset, Left Controller and Right Controller each have a toggle; enabled parts respond to keyboard and mouse while disabled parts hold still, so the head and one hand can move independently. Use Translation sensitivity (1 to 10) for fine hand placement, Reset Positions to restore the default pose, and Edit mappings to change keys.
- **Self-check (runtime):** In a Studio playtest with the emulator, move the emulated head and each hand separately, and check that VR interactions that depend on gaze or hand position behave as designed. Pass when: The emulated head and hands move independently and the VR interactions respond as they would on the headset.
- **Micro-insights:** Synopsis: Input, timing and device testing problems found in playtests (syn_D14_2_w49). Click the 3D viewport to interact with the VR scene. Emulated poses are a convenience; confirm final behavior on a real headset. API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/studio/controller-emulator.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

## Wave 53: Challenge Playbook & Micro-Insights

### A PixiJS empty polygon reports bounds that break later checks (`ch_pixijs53_empty_polygon_bounds_not_finite`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A hit test, culling check or layout calculation that reads the bounds of a polygon with no points gets non-finite values, and objects disappear or checks always fail.
- **Root cause:** Polygon.getBounds() computed minimum and maximum over an empty point list, which produced infinite values instead of an empty rectangle.
- **Fix:** Update to PixiJS 8.24.0 or later, which contains pull request #12482. An empty polygon now returns an empty rectangle at 0, 0 with zero width and height, and a reused output rectangle is reset.
- **Self-check (runtime):** Call getBounds() on a polygon with no points, and on a polygon that was cleared, including with a reused output rectangle. Pass when: All four bounds values are finite and equal to an empty rectangle.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D14_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12482), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/maths/shapes/Polygon.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### Destroying PixiJS Graphics with options can leak or double-destroy its context (`ch_pixijs53_graphics_destroy_leaks_or_double_destroys_context`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A game destroys many Graphics objects with a destroy options object and GPU memory keeps growing, or destroying shared fill patterns throws.
- **Root cause:** Graphics.destroy(options) did not release a GraphicsContext it owned when the options object left out the context flag. Destroying owned contexts with texture: true could destroy the same FillPattern twice and throw on its null texture.
- **Fix:** Update to PixiJS 8.24.0 or later, which contains pull requests #12551 and #12549. Owned contexts are released when the options omit context, and shared fill patterns are destroyed safely.
- **Self-check (measure):** Create and destroy many Graphics objects with destroy({ texture: true }) and with an options object without context, including ones with fill patterns, and track GPU resources. Pass when: No error is thrown, and GPU resource counts return to the baseline after destruction.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D14_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Linked challenges:** `pairs_with` `ch_pixijs53_blurfilter_destroy_leaves_blur_passes`: Both are PixiJS destroy paths that leak or double-free GPU resources.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/issues/12549), [2](https://github.com/pixijs/pixijs/pull/12551), [3](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/prepare/PrepareUpload.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### A buffer shared by two PixiJS WebGPU renderers misses updates on one of them (`ch_pixijs53_shared_webgpu_buffer_update_missed_by_second_renderer`)
- **Platforms / Engine / Language:** web | `pixijs` | js_ts
- **Symptom:** Two PixiJS applications or renderers share a Buffer on WebGPU, and geometry or uniform changes show on one canvas but not the other.
- **Root cause:** The buffer system reset the buffer's shared update id once it had uploaded an update, so the first renderer to see an update consumed it and the second never wrote it.
- **Fix:** Update to PixiJS 8.24.0 or later, which contains pull request #12416. Each GPU buffer now keeps the update id it holds, as WebGL already did.
- **Self-check (runtime):** Share one Buffer between two WebGPU renderers, update it, render both, and read back both results. Pass when: Both renderers show the updated data.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D14_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12416), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/rendering/renderers/gpu/buffer/GpuBufferSystem.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS WebGPU loses the device on Safari 27 when antialiasing is on (`ch_pixijs53_safari_27_webgpu_transient_msaa_device_lost`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** On Safari 27.x with WebGPU and antialias enabled, the device is lost soon after init and restoring it loops forever.
- **Root cause:** A WebKit change in the Safari 27 release branch zero-fills an unsubmitted pass on a transient attachment with a blit, and a memoryless texture cannot be blitted into, so the device is lost.
- **Fix:** Update to PixiJS 8.23.0 or later, which contains pull request #12348. PixiJS no longer uses transient attachments on WebKit from Safari 27.1 up to 28. If updating is not possible, turning off antialiasing avoids the transient attachments; treat that as a workaround to test.
- **Self-check (runtime):** On Safari 27.x, start a WebGPU PixiJS app with antialias true and run for several minutes, watching for device loss. Pass when: The device stays valid and the canvas keeps rendering.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D14_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/issues/12344), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/rendering/renderers/gpu/GpuDeviceSystem.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS accessibleText is ignored for buttons and lost on recycled elements (`ch_pixijs53_accessible_text_ignored_for_buttons_and_recycled_elements`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** Screen reader text set with accessibleText is not read for default accessible objects, and disappears after an accessible element is reused.
- **Root cause:** accessibleText was only written when a fresh element was created for a non-button type. The default type is button, and a pooled element had its text cleared without writing it back.
- **Fix:** Update to PixiJS 8.23.0 or later, which contains pull request #12221.
- **Self-check (runtime):** Set accessibleText on a default accessible container and on one whose element is recycled from the pool, then inspect the accessibility elements. Pass when: The accessible text is present in both cases.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D14_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12221), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/accessibility/AccessibilitySystem.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### Pressing Tab does not activate the PixiJS accessibility layer on a fresh page (`ch_pixijs53_tab_cannot_activate_accessibility_on_fresh_page`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A keyboard user presses Tab on a newly loaded game and nothing becomes accessible, although activateOnTab is on by default.
- **Root cause:** The Tab key listener was only added when the accessibility layer was activated, which Tab itself was meant to trigger.
- **Fix:** Update to PixiJS 8.23.0 or later, which contains pull request #12220.
- **Self-check (runtime):** Load the game fresh, press Tab, and check that accessible elements appear and receive focus. Pass when: Tab activates the accessibility layer on the first press.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D14_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/issues/12217), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/accessibility/AccessibilitySystem.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### Cocos Creator Vec3.equals gives different answers from Vec2 and Vec4 equals for large coordinates (`ch_cocos53_vec3_equals_differs_from_vec2_and_vec4`)
- **Platforms / Engine / Language:** web, mobile, pc | `cocos` | js_ts
- **Symptom:** A test or gameplay check that compares Vec3 values with equals() fails or passes differently from the same check on Vec2 or Vec4, especially for large coordinates.
- **Root cause:** The Vec3 instance equals used a fixed absolute tolerance, while the static Vec3.equals and the Vec2 and Vec4 checks scale the tolerance with the size of the values.
- **Fix:** Use a Cocos Creator engine build from the v3.8.9 branch that contains commit e91c978, where the instance equals calls the static relative check. On 3.8.8, use Vec3.equals(a, b) for comparisons that must match the other vector types.
- **Self-check (runtime):** Compare large Vec3 values that differ slightly, with the instance method and the static method, and compare with Vec2 and Vec4. Pass when: The instance and static results agree, and match the behavior of Vec2 and Vec4.
- **Micro-insights:** Synopsis: Cocos Creator fixes may be on the v3.8.9 branch but not in 3.8.8 (syn_D14_cocos_w53). API names were checked against Cocos Creator engine source on the v3.8.9 branch (14bdffb; latest GitHub release 3.8.8) and cocos4 v4.0.0 (860bdec, latest published tag 4.0.0-beta.5).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/core/math/vec3.ts)
- **Attribution:** Cocos Creator engine source, licensed MIT; content paraphrased

### Cocos Creator keeps image assets alive because texture dependency references are not balanced (`ch_cocos53_texture_image_dependency_refs_not_balanced`)
- **Platforms / Engine / Language:** web, mobile, pc | `cocos` | js_ts
- **Symptom:** Memory grows as textures are loaded and released, because image assets that textures depend on are never released.
- **Root cause:** When the image cache cleanup removed a texture's dependency on an image, it removed only the first matching entry, so duplicate dependency entries kept the image referenced.
- **Fix:** Use a Cocos Creator engine build from the v3.8.9 branch that contains pull request #19226. Every matching dependency entry is now removed and released.
- **Self-check (measure):** Load and release textures that share images many times, with image cache cleanup enabled, and track image reference counts. Pass when: Image reference counts return to the baseline after the textures are released.
- **Micro-insights:** Synopsis: Cocos Creator fixes may be on the v3.8.9 branch but not in 3.8.8 (syn_D14_cocos_w53). API names were checked against Cocos Creator engine source on the v3.8.9 branch (14bdffb; latest GitHub release 3.8.8) and cocos4 v4.0.0 (860bdec, latest published tag 4.0.0-beta.5).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/cocos/cocos-engine/pull/19226), [2](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/asset/assets/simple-texture.ts), [3](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/asset/assets/simple-texture.jsb.ts)
- **Attribution:** Cocos Creator engine source, licensed MIT; content paraphrased

### A Cocos Creator SkinnedMeshBatchRenderer fails when reading or setting its mesh or skeleton (`ch_cocos53_skinned_mesh_batch_renderer_accessor_recursion`)
- **Platforms / Engine / Language:** web, mobile, pc | `cocos` | js_ts
- **Symptom:** Code that reads or sets the mesh or skeleton of a SkinnedMeshBatchRenderer fails with a recursion error or does not reach the base renderer.
- **Root cause:** The overridden accessors called super.mesh and super.skeleton, which went back into the override.
- **Fix:** Use a Cocos Creator engine build from the v3.8.9 branch that contains pull request #19230. The accessors now call the base class accessors directly.
- **Self-check (runtime):** Read and set mesh and skeleton on a SkinnedMeshBatchRenderer and check the result. Pass when: No recursion error occurs, and the values match the base renderer.
- **Micro-insights:** Synopsis: Cocos Creator fixes may be on the v3.8.9 branch but not in 3.8.8 (syn_D14_cocos_w53). API names were checked against Cocos Creator engine source on the v3.8.9 branch (14bdffb; latest GitHub release 3.8.8) and cocos4 v4.0.0 (860bdec, latest published tag 4.0.0-beta.5).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/cocos/cocos-engine/pull/19230), [2](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/3d/skinned-mesh-renderer/skinned-mesh-batch-renderer.ts)
- **Attribution:** Cocos Creator engine source, licensed MIT; content paraphrased

### A Roblox Studio Network Simulator preset does not change the playtest until Apply is selected (`ch_roblox53_network_simulator_preset_not_applied_until_apply`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A tester picks a poor-network preset, plays the game, and sees no lag, so a network problem is missed.
- **Root cause:** Selecting a preset only stages its values. The active playtest connection does not change until Apply is selected, and dismissing the popover discards the staged changes.
- **Fix:** Select Apply after choosing a preset or editing values, then confirm the change with the ping shown in the Developer Console. Network Simulator is a Studio beta feature enabled under File, Beta Features.
- **Self-check (runtime):** Choose a preset without applying it, check the ping, then select Apply and check the ping again. Pass when: The ping changes only after Apply, and matches the chosen condition.
- **Micro-insights:** Synopsis: Roblox Studio simulation and sound settings can mislead tests or players (syn_D14_roblox_w53). Network Simulator affects Studio playtests only, not published experiences. API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Linked challenges:** `pairs_with` `ch_roblox53_ideal_fiber_preset_adds_latency`: Both are Roblox Studio Network Simulator behaviors that can make a latency test misleading.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-53-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/studio/network-simulator)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### The Roblox Studio Ideal Fiber preset is not a zero-delay baseline (`ch_roblox53_ideal_fiber_preset_adds_latency`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A network test compares against Ideal Fiber and treats it as no added delay, so measured delays include extra latency.
- **Root cause:** Ideal Fiber is the default and least-impaired preset, but it adds 8 ms in each direction.
- **Fix:** For a zero-added-delay comparison, set every Network Simulator value to 0 as a custom configuration and apply it.
- **Self-check (measure):** Apply Ideal Fiber and measure round-trip ping, then apply a custom configuration with all values at 0 and measure again. Pass when: The zero configuration shows lower ping than Ideal Fiber, and the baseline is labeled correctly.
- **Micro-insights:** Synopsis: Roblox Studio simulation and sound settings can mislead tests or players (syn_D14_roblox_w53). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-53-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/studio/network-simulator)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### An Unreal automation test passes or fails depending on what ran before it (`ch_unreal53_automation_test_assumes_previous_state`)
- **Platforms / Engine / Language:** pc, console | `unreal` | cpp, blueprint
- **Symptom:** A test passes alone but fails in a full run, or passes on one machine and fails on another.
- **Root cause:** Automation tests can run out of order or in parallel across machines, so a test that assumes the state left by another test, or files left on disk, is unreliable.
- **Fix:** Follow Epic's test design guidelines: do not assume the state of the game or the Editor, leave files on disk as they were, delete files the test creates, and create and delete expected files before the test starts in case the last run ended badly.
- **Self-check (runtime):** Run the test alone, run it in the full suite in different orders, and run it after a deliberately failed earlier run. Pass when: The test gives the same result in every order and leaves no files behind.
- **Micro-insights:** Synopsis: Unreal tests and audio depend on setup, plugins and collision (syn_D14_unreal_w53). API names were checked against Unreal Engine 5.9 documentation on dev.epicgames.com.
- **Linked challenges:** `pairs_with` `ch_unreal53_functional_test_starts_before_setup_finishes`: Both make Unreal automated tests unreliable because of setup or order.
- **Playbooks:** [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://dev.epicgames.com/documentation/en-us/unreal-engine/automation-test-framework-in-unreal-engine)
- **Attribution:** Unreal Engine documentation, copyright Epic Games; content paraphrased

### An Unreal functional test starts before its setup has finished (`ch_unreal53_functional_test_starts_before_setup_finishes`)
- **Platforms / Engine / Language:** pc, console | `unreal` | cpp, blueprint
- **Symptom:** A functional test fails or gives random results when setup needs several frames, such as streaming a level, building pathing data or connecting to a server.
- **Root cause:** By default IsReady returns true, so the test starts immediately after PrepareTest even if setup started there is not finished.
- **Fix:** Start long setup in PrepareTest, and override IsReady to return false until that setup is complete. Call FinishTest at the end of the test.
- **Self-check (runtime):** Run the functional test with slow setup, such as a level that streams in, several times. Pass when: The test starts only after setup finishes, and results are stable across runs.
- **Micro-insights:** Synopsis: Unreal tests and audio depend on setup, plugins and collision (syn_D14_unreal_w53). API names were checked against Unreal Engine 5.9 documentation on dev.epicgames.com.
- **Playbooks:** [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://dev.epicgames.com/documentation/en-us/unreal-engine/functional-testing-in-unreal-engine)
- **Attribution:** Unreal Engine documentation, copyright Epic Games; content paraphrased

### An Unreal screenshot test warns on its first run because no ground truth exists (`ch_unreal53_screenshot_test_first_run_needs_ground_truth`)
- **Platforms / Engine / Language:** pc, console | `unreal` | cpp, blueprint
- **Symptom:** The first run of a screenshot automation test reports a warning instead of a clear pass, and later runs can fail because of old reports or hardware differences.
- **Root cause:** A screenshot test compares against a ground truth image, which does not exist until someone approves the first screenshot. Reports accumulate between runs, and screenshots are grouped only by platform, RHI and shader model, so hardware differences can make two correct images differ.
- **Fix:** Approve the first screenshot as ground truth, use Delete All Reports before a fresh set of tests, and use Add As Alternative when two images are both correct for different hardware.
- **Self-check (runtime):** Run the screenshot test twice on the same hardware after approving ground truth, and once on different hardware. Pass when: The second run passes, and a correct image on different hardware is accepted as an alternative rather than a failure.
- **Micro-insights:** Synopsis: Unreal tests and audio depend on setup, plugins and collision (syn_D14_unreal_w53). API names were checked against Unreal Engine 5.9 documentation on dev.epicgames.com.
- **Playbooks:** [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://dev.epicgames.com/documentation/en-us/unreal-engine/screenshot-comparison-tool-in-unreal-engine)
- **Attribution:** Unreal Engine documentation, copyright Epic Games; content paraphrased

### An OpenXR automated input test assumes a simulated button press or pose is applied immediately (`ch_openxr53_conformance_automation_state_change_not_guaranteed`)
- **Platforms / Engine / Language:** vr | `agnostic` | none
- **Symptom:** An automated VR input test sets a button state or controller pose through the conformance automation extension, then checks the result right away and fails even though the runtime is correct.
- **Root cause:** The runtime must do its best to honor requests from XR_EXT_conformance_automation, but it does not guarantee that a state change is reflected immediately, at all, or with the exact value requested.
- **Fix:** After requesting a state change, wait until the change is observable through the normal input queries, and do not assume the requested value is the value observed. Use this extension only for conformance testing; it is not intended for normal apps, and a runtime may require a developer mode before supporting it.
- **Self-check (runtime):** In an automated test, request a button press and poll xrSyncActions and the action state each frame until it changes or a timeout passes. Pass when: The test passes when the observed state matches, and fails only after the timeout.
- **Micro-insights:** Synopsis: OpenXR state must be read from the runtime, not assumed (syn_D14_agnostic_w53). Calling any function of this extension removes input control from the physical hardware. API names were checked against the primary sources named in this node.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/ext/ext_conformance_automation.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### A WebGL 1 context does not have the depth, stencil or antialias setting the game requested (`ch_webgl53_webgl1_depth_stencil_antialias_attributes_may_be_ignored`)
- **Platforms / Engine / Language:** web, mobile | `webgl` | js_ts, glsl_hlsl_wgsl
- **Symptom:** A WebGL 1 game asks for a stencil buffer or antialiasing, but masks or smooth edges do not work on some devices, while the same request works in WebGL 2.
- **Root cause:** In WebGL 1, only the alpha, premultipliedAlpha and preserveDrawingBuffer attributes must be obeyed. In WebGL 2, the depth, stencil and antialias attributes must also be obeyed.
- **Fix:** After creating the context, read the actual settings with getContextAttributes() and check framebuffer attachments or samples, and provide a fallback when a requested buffer is missing. Prefer WebGL 2 when the feature is required.
- **Self-check (runtime):** Create WebGL 1 and WebGL 2 contexts requesting stencil and antialias on several devices, call getContextAttributes(), and test a stencil mask. Pass when: The game detects a missing stencil or antialias setting and uses its fallback instead of rendering wrongly.
- **Micro-insights:** Synopsis: WebGL context settings and restore timing are not always what the game requested (syn_D14_webgl_w53). API names were checked against Khronos WebGL specification.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/WebGL/blob/2b9666b8a8d14939e0f3133b6b1e74f0e41b8d4b/specs/latest/1.0/index.html), [2](https://github.com/KhronosGroup/WebGL/blob/2b9666b8a8d14939e0f3133b6b1e74f0e41b8d4b/specs/latest/2.0/index.html)
- **Attribution:** Khronos WebGL specification registry; content paraphrased Khronos WebGL specification registry; content paraphrased

### A WebGL test calls restoreContext and expects the context to be usable immediately (`ch_webgl53_restore_context_not_immediate`)
- **Platforms / Engine / Language:** web, mobile | `webgl` | js_ts, glsl_hlsl_wgsl
- **Symptom:** An automated context-loss test calls restoreContext() and then uses GL resources, and fails because the context is still lost.
- **Root cause:** restoreContext() only enqueues the webglcontextrestored event. The context is first usably restored inside that event callback. It fails with INVALID_OPERATION if preventDefault was not called on webglcontextlost, or if the context was not lost through loseContext().
- **Fix:** Call preventDefault() on the webglcontextlost event, call restoreContext(), and rebuild resources only inside the webglcontextrestored handler.
- **Self-check (runtime):** Use WEBGL_lose_context to lose the context, call restoreContext(), check isContextLost() immediately and again inside webglcontextrestored. Pass when: Resources are rebuilt only after webglcontextrestored, and the test does not use the context while it is still lost.
- **Micro-insights:** Synopsis: WebGL context settings and restore timing are not always what the game requested (syn_D14_webgl_w53). API names were checked against Khronos WebGL specification.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/WebGL/blob/2b9666b8a8d14939e0f3133b6b1e74f0e41b8d4b/extensions/WEBGL_lose_context/extension.xml)
- **Attribution:** Khronos WebGL specification registry; content paraphrased

### Players' text in a Roblox game is replaced with clock symbols and limited to one submission per 60 seconds (`ch_roblox53_temporary_text_limit_from_non_chat_surfaces`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Players see their submitted text replaced with clock symbols, and the game's Creator Hub page shows a banner about a text limit.
- **Root cause:** Roblox temporarily limits text features when it detects players holding conversations through a surface other than TextChatService. The limit lasts at least 24 hours and needs a game update before it is lifted. While it is active, text that players enter, that is filtered, and that other players see is limited to one submission per player every 60 seconds.
- **Fix:** Find every surface where players enter text that others can see, such as signs, names, comments, trading windows and admin tools. Send communication features through TextChatService in a TextChannel. For features not meant for communication, remove them or rate-limit them to one submission per player every 60 seconds. Then publish a new version of the root place. Roblox lifts the limit in under 24 hours after that publish, and can apply it again if it still sees conversations outside TextChatService.
- **Self-check (static):** Search the code for FilterStringAsync, FilterStringForBroadcast and FilterStringForPlayerAsync calls on player text, and list each surface that shows that text to other players. Pass when: Every listed surface either goes through TextChatService or is removed or limited to one submission per player every 60 seconds.
- **Micro-insights:** Synopsis: Roblox Studio simulation and sound settings can mislead tests or players (syn_D14_roblox_w53). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-53-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/ui/temporary-limits)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased
