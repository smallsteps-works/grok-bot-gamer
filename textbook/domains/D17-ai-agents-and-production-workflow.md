# D17 — AI Agents & Production Workflow

> **Scope:** Running a disciplined, context-lean multi-agent game studio with file-based handoffs, PRN required review, live upstream sync, and quiet weekly discovery.

## 1. Subdomains
- **Multi-Agent Studio & File Handoffs:** split complex work across focused roles (Director/Spec, Builder/Animator, Asset/Modeler, Independent Reviewer) exchanging structured files (`GAME_SPEC.md`, `shots.md`, handoff briefs), never raw chat dumps.
- **PRN Required-Review Routing:** consult `GRAPH.md` and `scripts/qr.py` only on Triggers A–E (phase entry, pre-freeze, post-failure, new resource, pre-report).
- **Live Upstream Sync:** pull `smallsteps-works/grok-bot-gamer` non-destructively via `scripts/sync_upstream.sh`.
- **Retroactive Ontology & Weekly Discovery:** periodically re-link prior X posts across domains; run a weekly outward sweep and stay quiet if nothing is better. Drive the sweep with [DISCOVERY_SEARCH_STRATEGY.md](../DISCOVERY_SEARCH_STRATEGY.md) and [search_strategy.json](../../scripts/search_strategy.json), and update their query weights and yield stats after each run. Pair that open-net search with the [Open-Source Producer & In-Development Radar](../OPEN_SOURCE_PRODUCER_RADAR.md) and [producer_radar.json](../../scripts/producer_radar.json): check tracked producers and the in-development watch queue for each domain, re-audit every new release under Protocol 20 regardless of producer tier, and keep the radar strictly additive so broad, non-gatekept search for unknown, first-time contributors is never reduced (Unknown-Contributor Principle).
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

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` or `failure_mode` node in `ontology/shards/`.

### Wave 3 challenge nodes (19)

Merged from the Wave 3 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Coding agent says the game is done, but it was never played (`ch_agent_game_unplayed_done`)
- **Symptom:** The agent's summary lists every rule as implemented, but opening the game shows it already over, unresponsive, or different from what was asked.
- **Fix:** Write every player-visible rule as a testable sentence in one design file, ask for a state hook (for browser games, window.gameState updated every frame), and add to the prompt: before you say done, write a play-test that opens the game, plays with real inputs, reads the state hook, checks every rule, and repeat until it passes. Then verify with a separate checker, not the agent's summary.
- **Concrete settings & micro-insights:**
  - In 20 Claude Code builds (Sonnet, Nov 2026), a one-line prompt produced playable Breakout 4/4, but the four games differed in screen size, brick count (60 vs 48), scoring and restart key: every unwritten rule is chosen by the agent.
  - A 34-line GAME.md made all four design-doc builds follow every stated rule, yet on a novel 2048-like game (Merge Lock) 2 of 4 design-doc builds opened already showing 'Game over': new-game code loaded an empty board, the no-moves check marked it over, and the two starting tiles arrived afterwards. Each rule was right alone; the order broke the game.
  - Both broken builds' summaries said plainly that the game had not been opened in a browser.
  - Adding a self-written Playwright play-test took Merge Lock from 2/4 broken to 0/4; median 98 s vs 33 s and $0.32 vs $0.13 per build. On familiar Breakout it only confirmed what was fine (160 s vs 32 s).
  - Agent-written tests are a second opinion, not a judge: in two runs the first test run had 7 failures and only 1 was a real game bug; the rest were wrong expectations in the test.
  - All 12 Breakout builds used delta time unprompted; a deliberately fixed-step copy ran 5.6x faster at 144 FPS, so keep the elapsed-time rule in the design doc anyway.
- **Trade-off:** Play-testing multiplies build time 3-5x and cost about 1.4-2.4x; worth it for novel mechanics, less for well-known genres.
- **Sources:** [1](https://reposquare.com/make-a-game-with-claude-code/)
- **Linked challenges:** `pairs_with` `ch_agent_playtest_report_replay_confirm`: Agent bug reports still need replay confirmation.; `requires` `proto_07_maker_checker`: Independent check beats the builder's own report.; `pairs_with` `ch_scope_one_page`: A one-page scope becomes the testable design doc.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.62.

### Parallel agent sessions collide or silently diverge on a game project (`ch_agent_parallel_subagents_file_ownership`)
- **Symptom:** Parallel agent work produces mismatched names, swapped tags, an editor crash, or a closed editor while someone is playing.
- **Fix:** Split by file ownership, have one lead agent review and verify the merged result in play, pin any order that generated names depend on, and check whether the user is in a play session before closing or packaging the editor.
- **Concrete settings & micro-insights:**
  - Unreal jam devlog (True Story, Nov 2026): three Claude Code subagents ran in parallel, each owning separate files (story proofread, voice-line manifest of 501 lines, asset placement); the lead reviewed and verified in PIE.
  - The lead caught a mismatch because Unreal JSON objects merge keys that differ only in case, so engine token names are case-insensitive; the Python checker was changed to match.
  - Re-spacing a skull row changed placement order, and generated actor numbers followed that order, so two skulls swapped story tags; the fix pinned the emission order.
  - The editor crashed once when another session restored its minimized window during a play session (D3D12 access violation in Slate).
  - Packaging closed the editor in the same step that checked for a play session, closing it while the user was playing.
  - A deterministic checker that played all 90,175 story paths in 0.2 s caught a line that was wrong only after paying twice.
- **Trade-off:** Parallelism saves wall-clock time but needs a lead review pass and disjoint ownership; tightly coupled changes are better done by one agent.
- **Sources:** [1](https://deathkebab.itch.io/true-story/devlog/1779512/the-agents-devlog) [2](https://joxo.ai/blog/stop-agents-editing-same-files)
- **Linked challenges:** `pairs_with` `ch_parallel_agent_semantic_conflicts`: Ownership prevents textual and semantic collisions.; `pairs_with` `sub_d17_handoffs`: File-based handoffs between roles.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.66.

### Unreal MCP and editor Python silently ignore or misapply agent edits (`ch_unreal_mcp_agent_editor_gotchas`)
- **Symptom:** An agent reports success, but actors are not attached, trees lie on their sides, materials use world space, the camera is inside the head, or screenshots show the wrong state.
- **Fix:** Read back the result of each scripted edit (connections, transforms, attachments), use keyword arguments for Unreal Python structs, turn rig constants into functions so Live Coding patches them, split level-wide queries, and give each state change its own frame before capturing.
- **Concrete settings & micro-insights:**
  - Actors cannot be attached to each other through the Unreal MCP tools (parent ignored, reparent fails); the jam worked around it by giving every object its own story tags.
  - MCP write_file wants a real disk path under Content/Saved, not a /Game/... asset path.
  - Level-wide queries over about 300 actors exceeded the 120 s tool timeout and continued in the background; tools cannot add actors while the user is in PIE.
  - unreal.Rotator(0, yaw, 0) sets pitch, not yaw, because the positional order is roll, pitch, yaw; trees were laid over until keyword arguments were used.
  - A material noise input named 'Position' in older versions is 'World Position' in UE 5.8; the UV connection failed silently and grain fell back to world space, so the script now checks the connection.
  - Live Coding kept the old copy of global data after a struct layout change, putting the camera inside the head; renaming the data or a full build fixed it, and rig constants became functions.
  - Quick consecutive console commands in PIE ran in one frame, so screenshots caught the wrong set; each set change now gets its own frame.
  - Epic's guidance: for many edits (widget trees, dozens of Material Instances) have the agent write and run one Python script instead of many tool calls, and keep single tool calls for inspection, screenshots and compile errors. execute_python requires top-level imports, rejects star imports, and print output goes to the Output Log, not the tool result.
- **Trade-off:** Read-back checks and full builds cost time, but silent successes are the expensive failure.
- **Sources:** [1](https://deathkebab.itch.io/true-story/devlog/1779512/the-agents-devlog) [2](https://dev.epicgames.com/documentation/unreal-engine/using-python-with-ai-agents-in-unreal-engine?lang=en-US)
- **Linked challenges:** `pairs_with` `sub_d04_mcp`: Engine MCP bridge behavior.; `pairs_with` `ch_hot_reload_state_pitfalls`: Live Coding and hot reload keep stale state.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.78.

### Unity MCP call drops on domain reload and a retry applies the write twice (`ch_unity_mcp_domain_reload_retry`)
- **Symptom:** After the agent edits a script, the MCP call times out or reports 'transport closed'; retrying creates Cube (1), runs several builds, or tests hang for minutes.
- **Fix:** Treat reads as safe to repeat and writes that create, append, increment, build or bake as unsafe. After a disconnect, inspect the Hierarchy, Undo History, Console and git diff before resending a write. Keep one overall deadline per command and drop half-open sockets when the editor reports reloading.
- **Concrete settings & micro-insights:**
  - On Unity 6.5 a script rewrite plus compile plus domain reload took a median 2.55 s (max 3.02 s) in one lab; larger projects take longer.
  - CoplayDev #1130: a broker resent a long menu-item call under a 30 s timeout and one BuildPipeline.BuildPlayer request (~6 minutes) produced 6 consecutive Android builds.
  - CoplayDev #1217: after a reload the Unity process keeps running, so the old loopback socket looks connected but is dead; recv waits stacked with no overall limit and calls hung 10+ minutes. The fix drops the socket when status reports reloading and adds command_total_timeout (default 90 s).
  - IvanMurzak #945: entering EditMode tests drops the SignalR connection for 16-20 s while the retry budget was 10 x 1 s (~10 s), so tests-run reported failure while tests actually ran.
  - IvanMurzak #840 (v0.81.1): tests-run deadlocked the editor main thread; the reporter's workaround ran tests through script-execute with NUnit reflection. A modal dialog such as a save prompt or 'Enter Safe Mode?' also blocks the main thread and makes calls hang.
  - Turning off Reload Domain on Play Mode entry stops only that reload; compiles still reload, and statics are not reset (Unity 6.6 defaults new projects to scene reload only). Measured Play Mode probes: 0.57-0.73 s without reload vs 2.4-2.6 s with it.
  - CoplayDev #1322: the test runner forces DisableDomainReload for PlayMode runs; a PlayMode run right after an EditMode run then failed scene-loading tests with NullReferenceException in SetUp, and the temporary flip leaked m_EnterPlayModeOptions into EditorSettings.asset as spurious VCS diffs. Workaround: run PlayMode tests right after a forced recompile.
- **Trade-off:** Reload-safe retries and idempotency keys add server complexity; disabling reloads speeds Play Mode but changes static-state behavior.
- **Sources:** [1](https://www.strayspark.studio/blog/unity-mcp-keeps-disconnecting-domain-reload) [2](https://gitmemories.com/CoplayDev/unity-mcp/issues/1217) [3](https://gitmemories.com/CoplayDev/unity-mcp/issues/1322) [4](https://gitmemories.com/IvanMurzak/Unity-MCP/issues/840)
- **Linked challenges:** `pairs_with` `ch_hot_reload_state_pitfalls`: Skipped domain reload leaves stale static state.; `pairs_with` `sub_d04_mcp`: Unity MCP bridge reliability.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.85, novelty 0.7.

### Godot MCP tools listed but cannot reach the editor, or clients fight over the bridge (`ch_godot_mcp_bridge_connection`)
- **Symptom:** Tools appear in the client but every call says it cannot reach Godot, a second agent session is rejected, or the bridge never reconnects.
- **Fix:** Confirm the editor is open and the plugin enabled, match ports and bind mode, let one client own the bridge, and use the server's stdio smoke test to separate server problems from bridge problems.
- **Concrete settings & micro-insights:**
  - satelliteoflove/godot-mcp: the addon listens on 6550 by default; a port override must be matched by GODOT_PORT in the client config.
  - One editor bridge serves a single client. A second client is rejected with WebSocket close code 4001 and retries with backoff; a crashed client is considered stale after 45 s of silence, while live clients heartbeat every 30 s. Relevant when subagents inherit the same MCP config.
  - WSL2 server with Godot on Windows: localhost does not cross the boundary; set Bind mode: WSL so the addon listens on the vEthernet (WSL) interface.
  - Tools are registered even when Godot is unreachable, so a present tool list does not prove a connection.
  - hybridindie/godot-mcp issue #274: the server connected to the bridge once at startup, so a server started before the editor never reconnected.
  - hi-godot/godot-ai issue #764: in a headless editor session, reloading the plugin killed the WebSocket bridge and the reconnect loop never re-established it.
  - Editor-side errors (@tool, import, addon) and running-game console output surface through different channels; missing 3D geometry can render nothing and log nothing, so check live bounds before changing lights.
- **Trade-off:** Single-client bridges are simple and safe but serialize parallel agents; run separate editor instances on separate ports for parallel work.
- **Sources:** [1](https://raw.githubusercontent.com/satelliteoflove/godot-mcp/main/docs/troubleshooting.md) [2](https://raw.githubusercontent.com/hybridindie/godot-mcp/main/README.md)
- **Linked challenges:** `pairs_with` `sub_d04_mcp`: Godot MCP bridge setup.; `pairs_with` `ch_godot_agent_scripted_playtest`: Once connected, scripted playtests verify behavior.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### Headless Roblox Studio agent session loses edits or tests the wrong state (`ch_roblox_headless_studio_mcp_limits`)
- **Symptom:** Edits vanish, save_place answers NotNeeded, a reopened Team Create place shows an old version, a client call hangs, or a recording is cut short.
- **Fix:** Copy the place file before launching, save often, make edits in Edit mode, stop recordings before screenshots or stopping play, and wait before reopening Team Create places.
- **Concrete settings & micro-insights:**
  - Early Access (Dec 2026), Windows and Mac only. One headless Studio process works on one place; run one per place for parallel agents, each with its own studio_id.
  - ChangeHistoryService is disabled, so there is no undo. Killing the process loses unsaved edits; always finish with close_place.
  - A missing -localPlaceFile path opens an empty place without an error. Changes made inside a playtest are discarded, and save_place during a playtest saves the Edit place.
  - A change that only sets attributes is not saved (save_place answers NotNeeded); change something else in the same session, then save.
  - The screen is always 1920 x 1080 and the device emulator is unavailable; recordings stop at 30 seconds (status: partial) and finished mp4s are temporary, so copy them immediately.
  - Reopening a Team Create place within a few seconds of closing it can load the previous version; wait 30 seconds.
  - If the game opens on a menu or spawns no character, a Client call hangs; screenshot, then click through with user_mouse_input. Purchase prompts cannot be clicked; call the receipt handler directly.
  - Studio staff noted on Dec 25, 2026 that publishing a Team Create place through MCP is possible via execute_luau calling AssetService:SavePlaceAsync({SaveWithoutPublish = false}); treat publishing as a human-approved step.
- **Trade-off:** Headless mode saves memory and CPU for parallel agents but removes undo and device emulation, so it suits scripted edits and fixed-size checks more than device-specific QA.
- **Sources:** [1](https://devforum.roblox.com/t/early-access-program-headless-roblox-studio-mcp/5038555) [2](https://create.roblox.com/docs/studio/mcp)
- **Linked challenges:** `pairs_with` `tool_studio_mcp`: Built-in Studio MCP tool surface.; `pairs_with` `ch_roblox_headless_smoke_test`: Headless Roblox testing limits.; `pairs_with` `ch_roblox_playtest_edit_sync_loss`: Play-mode edits and sync mirrors.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.68.

### Roblox fix made during a playtest never reaches the file mirror or git (`ch_roblox_playtest_edit_sync_loss`)
- **Symptom:** A fix made during a playtest seems committed, but the mirrored file and git still hold the old code.
- **Fix:** Stop the playtest and re-apply persistent changes in Edit mode, or export changed scripts directly from the live DataModel; verify by searching the mirror for the new content rather than trusting timestamps or sync status.
- **Concrete settings & micro-insights:**
  - weppy-roblox-mcp issue #208 (v2.17.10, Studio 0.740, Windows 11): Edit-mode writes reached the mirror in under 3 s, but every change made during Play (script source, attribute, new instance) was missing during play and 45-120 s after stop.
  - It happened whichever way play started: built-in Studio MCP start_stop_play, weppy's play_start, or F5 by hand.
  - The watcher still observed changes during Play, but sending was suppressed and stop did not flush; a later different Edit-mode write to the same script carried the lost change along, while re-assigning identical source sent nothing.
  - The maintainer replied that pausing Studio-to-local sync during Play is intentional, to keep temporary play-time objects out of the mirror and git.
  - The reporter's bypass hashed live sources and pulled only differing scripts from Studio into git.
  - Roblox's Dec 16, 2026 Studio update says agents can now edit during playtests and keep the change; behavior differs by tool path, so verify persistence after stopping.
- **Trade-off:** Pausing sync during Play avoids polluting git with runtime objects, at the cost of silently dropping intentional fixes.
- **Sources:** [1](https://gitmemories.com/hope1026/weppy-roblox-mcp/issues/208)
- **Linked challenges:** `pairs_with` `tool_rojo`: File-to-DataModel sync workflows.; `fails_via` `ch_roblox_headless_studio_mcp_limits`: Playtest changes are discarded in headless Studio too.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.8.

### Screenshot-driven playtest agent files bug reports that do not reproduce (`ch_agent_playtest_report_replay_confirm`)
- **Symptom:** The playtest agent reports bugs that cannot be reproduced, or replays diverge from the original run.
- **Fix:** Record expected vs observed during play, replay each report twice on a fresh game copy with the game advancing only when the harness asks, and require a second model to answer yes or no with a quoted piece of evidence; a yes without a quote counts as no.
- **Concrete settings & micro-insights:**
  - Midknight56/playtest-agent (MIT): a report is confirmed only when replay and judge both pass; other checked reports are rejected.
  - Early hunts found 2 of 5 planted bugs; after a hunt-method prompt, a reload action and a frame lock (the game runs a frame only when asked, so replays match), hunts h11 and h12 found 5 of 5, with 0 false confirms on clean hunts.
  - Median time per step fell from about 10.7 s with a stored chain to 1.88 s with the agent's own history.
  - Goal runs cost $0.16-$0.49 and hunts $0.99-$1.28 on the test game; the default per-run cap is $2.50 and is checked before each call, so the last call can overshoot slightly (one run spent $0.5457 on a $0.50 cap).
  - A local 30B vision model as judge agreed with the API judge on 19 of 22 verdicts, but as the player found 0 of 4 planted-bug runs; use a stronger model to play and a local one to judge when builds must stay private.
  - The local 30B server held 15.4 GB on a 16 GB GPU plus 14.6 GB of system memory.
- **Trade-off:** Replay and judging multiply cost and time, but they remove most false bug reports before a human looks.
- **Sources:** [1](https://raw.githubusercontent.com/Midknight56/playtest-agent/HEAD/README.md)
- **Linked challenges:** `pairs_with` `sub_d14_veracity`: Independent verification of reported results.; `pairs_with` `ch_agent_playtest_structured_state`: Structured state reduces screenshot guesswork.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.74.

### Playtest agent guesses from screenshots, clicks platform UI, or loops (`ch_agent_playtest_structured_state`)
- **Symptom:** The playtest agent jumps once, opens engine or platform menus, guesses button positions, or repeats the same action.
- **Fix:** Expose visible GUI and world elements with stable IDs and labels, act on IDs, read values directly, keep screenshots for visual-only checks, filter scene objects with rules before summarizing, and auto-fail after repeated no-progress actions.
- **Concrete settings & micro-insights:**
  - Roblox DevForum bug report (May 2026): asked to 'check out my game', the Assistant playtest subagent jumped once and then interacted with CoreGui settings; the reporter proposed query visible elements -> IDs -> command on ID -> structured result, and excluding hidden UI by default to avoid context bloat.
  - Buttons often have empty Text with the label in a child TextLabel, so labels must be resolved from context (for example 'Buy Sword' vs repeated 'Buy').
  - AWS game-testing agent: perception snapshots over 1,400 Unity scene objects, and a rule-based filter cuts them to roughly 42 meaningful ones (units, buttons, health displays).
  - Its reflection step scans the last 10 actions for stuck patterns: the same tool call three times in a row, or three consecutive no-change results; only then does the model revise strategy, and after being stuck three times it auto-fails instead of looping.
  - Riot's Buddy playtester: issuing a move command is not proof of arrival, so each action returns an outcome and updated world snapshot; successful traces convert to scripted hierarchical task networks that replay without model calls (one full-game replay took 7.6 minutes), but recorded coordinates for moving NPCs and inventory-slot references broke replays.
  - Persona conditioning (for example aggressive vs diplomatic) produced different routes, which can reveal thin areas for one playstyle.
  - Roblox screen_capture can record video during playtests for motion issues, but screenshots stay the default because they are much cheaper.
- **Trade-off:** State-based control is faster and more reliable but tests the game's internal API rather than every player-facing input path; keep some raw-input checks.
- **Sources:** [1](https://devforum.roblox.com/t/roblox-assistant-playtest-subagent-is-too-unreliable-for-practical-playtesting-%E2%80%94-includes-suggested-fix/4655005) [2](https://aws.amazon.com/blogs/gametech/building-an-ai-game-testing-agent-with-amazon-bedrock/) [3](https://arxiv.org/html/2611.31570) [4](https://create.roblox.com/docs/studio/mcp)
- **Linked challenges:** `pairs_with` `proto_05_playtest_legibility`: Playtest checks for legibility and stuck states.; `pairs_with` `fm_single_frame_animation_review`: Motion issues need video or traces, not one still.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.83, novelty 0.66.

### Agent cannot tell a Godot gameplay bug from a passing script check (`ch_godot_agent_scripted_playtest`)
- **Symptom:** The agent checks the script, sees no errors, and reports the bug fixed, but holding contact still drains health every frame.
- **Fix:** Write a playtest plan that waits physics frames, holds an input action for a chosen number of frames, and asserts node properties; run it on the broken and fixed versions and keep it in the repo.
- **Concrete settings & micro-insights:**
  - Input.is_action_pressed is true every physics frame while held, so damage with no cooldown killed a 3-health player in three frames.
  - Fix: 0.5 s invincibility counted down by physics delta; the test holds hurt for 20 frames, less than the 30-frame cooldown, so each hold causes exactly one hit. A 90-frame hold correctly causes three hits, so choose hold lengths on purpose.
  - wait_frames counts physics frames, not seconds: 60 frames is about one second at the default 60 ticks per second.
  - Assert paths start at the scene root (World/Player, not /root/Main/World/Player). JSON numbers print as 2.0 on Godot 4.4 and 4.7.2 and as 2 on 4.3.
  - The Godot process exits with code 2 when a step fails; the plan failed on the buggy script and passed in 12 steps on the fixed one across Godot 4.3, 4.4 and 4.7.2.
  - Headless Godot has no pixels; screenshots need a display, for example xvfb-run -a -s "-screen 0 1280x720x24", which renders with Mesa llvmpipe.
  - A write guard refused a GDScript file with a syntax error and left the previous file unchanged, with a backup saved.
- **Trade-off:** Scripted plans are deterministic and cheap (about a second) but only check what they assert; pair with screenshots for layout.
- **Sources:** [1](https://dev.to/darrellbest/godot-mcp-tutorial-playtest-your-game-from-a-script-catch-a-health-bug-and-check-it-stays-fixed-1eni)
- **Linked challenges:** `pairs_with` `ch_godot_headless_ci_export`: Headless Godot runs in automation.; `pairs_with` `proto_09_codebase_gardening`: Each bug becomes a permanent deterministic check.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.58.

### Agent cannot reproduce what the creator saw in a browser game (`ch_web_agent_deterministic_replay_notes`)
- **Symptom:** The agent cannot recreate the moment a creator reported, or a replay diverges from the original run.
- **Fix:** Run the game headless with a fixed tick, seeded random generator and recorded input events; save traces and recordings with notes; replay the note's recording to inspect nodes at that tick.
- **Concrete settings & micro-insights:**
  - prometheion/draum (Apache-2.0, three.js, Godot-style nodes): runs are repeatable through a fixed tick, a seeded generator (Math.random included), Rapier's deterministic build, and input recorded as [tick, action, strength] events.
  - A CLI run, a playtest and the person's play in the studio give the same result from the same seed and input, which makes replaying a note exact.
  - A pinned note is saved with a screenshot and the recording up to that moment; the agent can replay it.
  - draum run reports errors, signals, sounds, HUD text and cost per tick, and --trace samples values over time (the sample showed the player walking off an edge at 1.7 s).
  - When a file changes, the running game reloads and replays to the same tick, holding the old frame until the new one is ready.
  - Caveat: skap, a dependency, is referenced as a local checkout (file:../threeforge) and was not on npm at the time read.
- **Trade-off:** Determinism constrains engine choice and physics builds, but it turns vague feedback into exact reproductions.
- **Sources:** [1](https://raw.githubusercontent.com/prometheion/draum/HEAD/README.md)
- **Linked challenges:** `pairs_with` `ch_cross_platform_determinism`: Deterministic simulation enables exact replays.; `pairs_with` `sub_d17_handoffs`: Creator notes replayed by the agent.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### Mobile agent build-check loop spends most of its time waiting on the emulator (`ch_mobile_agent_emulator_feedback_loop`)
- **Symptom:** An agent spends most of a mobile test flow waiting for screenshots, UI tree dumps, taps and resets.
- **Fix:** Measure where loop time goes; consider a faster emulator control layer for the check step, keep stock device images, and pin a reviewed version instead of installing @latest.
- **Concrete settings & micro-insights:**
  - agentic-emulator (agemu, MIT, small contributor): reported screenshot 4-5 ms vs ~150 ms via adb/simctl; UI tree read 2-23 ms vs 2.0 s (uiautomator) or 7.1 s (Maestro on iOS).
  - Return to a clean state: 2.1 s vs 14 s Android cold boot or 36 s iOS erase and boot; crash notice under 0.2 s instead of waiting for a timeout.
  - An 18-step Android flow took 10.6 s vs 24-74 s for other stacks (author's own benchmark on an M2 Pro Mac).
  - Limits: emulator and simulator only, no real phones; a new Android device takes 7-8 minutes to prepare once; throughput levels off around 2.5 devices on a 16 GB Mac; iOS needs Apple Silicon and private Xcode APIs.
  - Headless Android with 2 GB guest RAM and host GPU: 4.3-5.4 GB memory vs 7.5 GB for the standard emulator.
- **Trade-off:** Speed gains come with closed prebuilt binaries and platform limits; standard adb/simctl remain the transparent fallback.
- **Sources:** [1](https://raw.githubusercontent.com/piotr-graczyk-dev/agentic-emulator/HEAD/README.md)
- **Linked challenges:** `pairs_with` `sub_d14_headless`: Automated device checks.; `requires` `proto_20_assume_compromised_security_gate`: Prebuilt binaries need a supply-chain audit.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.6.

### AI-generated 'pixel art' has blurry, uneven pixels and drifting palettes (`ch_ai_pixel_art_grid_cleanup`)
- **Symptom:** Sprites shimmer or break apart when scaled, frames flicker in color, or directional sprites look like different characters.
- **Fix:** Downscale to the detected logical grid, quantize colors, upscale by an integer factor with nearest neighbor, force binary alpha for keyed backgrounds, and check both a numeric report and a zoomed crop before accepting.
- **Concrete settings & micro-insights:**
  - Acceptance test is grid alignment (one logical pixel as one solid square), not color count.
  - Normal mode: BOX-average downscale to the grid, median-cut color reduction, integer nearest-neighbor upscale. Logical width around 320 for scene art, 128-192 for icons.
  - Palette cap defaults to 256; tightening to 64 or 128 crushed small-area colors, so treat quantization as noise cleanup.
  - Sprite mode detects the image's own grid with an FFT and comb filter; images with cells under 8 px stop with an error by default rather than converting unreadable edges.
  - Keyed background becomes binary alpha 0/255; fringe, holes and isolated islands are removed; output is cropped with a feet_anchor.
  - Consistency across directions: generate one canonical south-facing hero, rotate once into 8 views, animate the 5 unique directions and mirror East to West, SE to SW, NE to NW (vendor reports saving 37.5% of animation calls; 8-direction set $3.64).
  - Expression sheets: generate one master portrait, then edit passes anchored to that image so only the expression changes (vendor workflow, $0.95).
- **Trade-off:** Cleanup is deterministic and cheap but cannot fix art whose logical pixels are too small to read; regenerate instead.
- **Sources:** [1](https://dev.to/gogashare/ai-pixel-art-isnt-pixel-art-yet-fixing-it-with-palette-quantization-and-grid-detection-29pn) [2](https://retrodiffusion.ai/blog/design-studio-pixel-art-workflows)
- **Linked challenges:** `pairs_with` `ch_godot_texture_import_pixel_art`: Import settings must keep cleaned pixel art crisp.; `pairs_with` `asset_ai_cleanup_gate`: Generated assets pass a cleanup gate.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.64.

### AI-generated full-body characters break when sliced, rigged or decimated (`ch_ai_3d_character_modular_retopo`)
- **Symptom:** Shoulder holes, wrist gaps, seams tearing open during animation, melted fingers after remeshing, or texture bleed at clothing hems.
- **Fix:** Match the concept pose to the animation rest pose, use overlapping tuck-in sockets instead of edge-to-edge cuts, weld coincident UV-seam vertices before decimation, retopologize with quad joint loops, bake high-poly color via emission, and have a separate reviewer grade full-size renders.
- **Concrete settings & micro-insights:**
  - Slicing an A-pose generated body and forcing the arms up 42 degrees to a T-pose folded pauldrons into the torso; fixed-plane cuts sliced wrists and boot cuffs; boot edge |x| = 0.31 exceeded the pants split width 0.30 and was misclassified, dropping mesh scraps when walking.
  - Thumbnail contact sheets hid defects that full-size 720x720 renders showed.
  - Tripo GLB split vertices along UV seams: 3,634 of 53,618 vertices were coincident duplicates; bmesh remove_doubles with dist=1e-4 before decimation and rigging made it watertight (49,984 vertices) and kept UVs.
  - GLB export without texture_size skipped a resize queue and returned quickly; gltf-transform copy stripped Meshopt compression unsupported by that Blender version.
  - Moving existing armature joints to new 3.5-head proportions while keeping bone names, hierarchy and roll preserved all 76 animations, because they are mostly local relative rotations.
  - Uniform Quadriflow remesh melted fingers, toes and ears (QA 5.4/10); X=0 mirroring, 12-sided quad limb loops and standard smooth normals reached 9.5/10; final 4,204 tris from 100,000 (95.8% fewer).
  - 8-NN custom normal projection created dark patches between the brows and was rejected.
  - A reference turnaround locked the image model to old proportions; cropping only the face as style reference avoided it.
- **Trade-off:** A shared base body and manual retopo take more setup than slicing generated meshes, but modular outfits and animation survive.
- **Sources:** [1](https://terryl.in/en/blog/ai-3d-base-body-retopo)
- **Linked challenges:** `pairs_with` `asset_ai_cleanup_gate`: Triangle budgets for generated assets.; `pairs_with` `fm_character_identity_drift`: Reference images can lock unwanted proportions.; `pairs_with` `qr_review_independently`: Independent reviewer graded renders.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.8.

### New agent session forgets decisions, reopens rejected ideas, or builds on half-done work (`ch_agent_long_project_memory_files`)
- **Symptom:** A fresh session asks what is being worked on, suggests an approach rejected earlier, or starts new work on top of an unfinished migration.
- **Fix:** Keep repo memory files: done with evidence, half-done with the exact stop point, decisions already made with reasons, and traps learned. Mark unverified items as assumptions. Start each session by reading them and finishing half-done work first; archive old sections when the file grows.
- **Concrete settings & micro-insights:**
  - Keep the continuity file small: past about 150 lines, move old sections to a dated archive; a long stale memory is worse than a short current one.
  - Write the why behind decisions, not just the what, so later sessions do not reopen them.
  - Summaries keep what seemed important when written; exact error strings, paths and numbers are often lost. Retrieve from the full record when the next step depends on exact strings.
  - Measured on a ~400,000-token session (Opus 5.5, Oct 2026): compaction took 38 s and $1.99 with an expired cache vs 29 s and $0.17 warm; a new session retrieving from the old session's file took 15 s and $0.10.
  - Tool-result clearing drops old re-fetchable results while keeping the record of the call; defaults are trigger 100K tokens and keep 3 tool uses. Clearing 2 of 3 large reads cut a demo message list from ~128,740 to ~43,060 tokens (67%).
  - usage.input_tokens alone excludes cached tokens, so context-size plots can show dips that are only cache hits.
  - Vendor eval of extractive compaction: a fresh start with a pointer searched by grep answered 94% of session questions vs 86% for an LLM summary; treat as vendor-reported.
- **Trade-off:** Memory files need discipline to update at session close; stale files mislead more than none.
- **Sources:** [1](https://dev.to/thebuilderspatch/bigger-context-windows-wont-fix-your-agents-amnesia-two-markdown-files-will-2bed) [2](https://www.maximem.ai/blog/context-compaction-vs-retrieval) [3](https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools) [4](https://www.nace.ai/blog/coding-agent-context-compaction)
- **Linked challenges:** `pairs_with` `sub_d17_handoffs`: File-based handoffs carry state between sessions.; `pairs_with` `fm_tool_overload_context_bloat`: Context budget management.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.55.

### Large engine MCP tool lists consume context before work starts (`ch_mcp_tool_surface_budget`)
- **Symptom:** The agent starts with a large share of its context spent on tool schemas and picks tools poorly.
- **Fix:** Start with inspection tools, enable tool groups on demand, and avoid connecting many MCP servers at once.
- **Concrete settings & micro-insights:**
  - hybridindie/godot-mcp (MIT) exposes 208 tools across 29 categories; only core and inspection are enabled by default and the rest stay gated until requested.
  - CoplayDev unity-mcp groups tools (vfx, animation, ui, testing) into tool groups, and reports 50 focused tool entrypoints.
  - Anthropic reported a five-server setup with 58 tools consuming approximately 55K tokens before the conversation starts (as cited by secondary write-ups).
- **Trade-off:** Gated tools save context but add a discovery step before the agent can use them.
- **Sources:** [1](https://raw.githubusercontent.com/hybridindie/godot-mcp/main/README.md) [2](https://github.com/CoplayDev/unity-mcp)
- **Linked challenges:** `solves` `fm_tool_overload_context_bloat`: Gated toolsets implement the minimal-stack rule.; `pairs_with` `qr_tool_stack_minimal`: Start with 3, not 20.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.45.

### Runtime LLM NPC replies start slowly, cut off, or can be talked into game-changing actions (`ch_runtime_llm_npc_latency_safety`)
- **Symptom:** NPCs take many seconds to start speaking, long replies stop mid-sentence, or players convince an NPC to hand over a protected item.
- **Fix:** Pick the smallest model that holds persona within the VRAM left after rendering, disable thinking modes for conversation, cap reply length, and keep state-changing decisions in code the model cannot reach.
- **Concrete settings & micro-insights:**
  - Convai forum (Unity 6, SDK 3.3.0, Quest 3, free plan): one developer measured about 20 s before speech at first; later Llama-3-70B often started under 5 s but 5-10 s in another test, while GPT-4o followed instructions better at 5-15 s.
  - Long replies were truncated when generated audio exceeded about 6 MB; the first chunk arrived, then the stream closed with an error.
  - Six simultaneous sessions on one character ID and key all returned correct audio, but slot accounting was not documented.
  - Qwen3, SmolLM3 and Granite have thinking modes that delay the first word; switch them off for dialogue. Measure tokens per second with the renderer running at minimum spec.
  - Ollama defaults context to 4k on GPUs under 24 GiB VRAM, 32k for 24-48 GiB and 256k at 48 GiB or more; a per-request context change can force a reload.
  - Local model memory: a 3B model measured about 3 GB VRAM and a 2B under 1 GB in one on-device runtime; 4-bit files are the floor before KV cache.
  - License notes: Gemma 4, Qwen and SmolLM3 are Apache 2.0; Llama 3.2 requires shipping its agreement and 'Built with Llama' attribution; LFM Open License limits commercial use by revenue.
  - A deterministic decision layer computes the verdict from game-state values, the model only writes dialogue for that verdict, and no path leads from dialogue back to game state, so persuasion cannot change outcomes.
- **Trade-off:** Smaller or local models cut latency and cost but break persona sooner; deterministic outcomes protect the game but limit how much the conversation can change.
- **Sources:** [1](https://forum.convai.com/t/balancing-latency-and-safety-in-npcs/4847) [2](https://neocortex.link/blog/best-local-llms-for-game-npcs) [3](https://docs.ollama.com/context-length) [4](https://veriprajna.com/demos/game-ai-npc-intelligence)
- **Linked challenges:** `pairs_with` `sub_d06_ai`: NPC behavior and dialogue systems.; `pairs_with` `proto_19_inherent_player_safety`: Player-facing generated dialogue safety.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.77, novelty 0.66.

### Parallel agents merge cleanly in git but break each other's meaning (`ch_parallel_agent_semantic_conflicts`)
- **Symptom:** Two agent branches pass their own tests and merge without conflicts, but the merged game misbehaves.
- **Fix:** Have each agent claim its task, branch and expected files before editing; give frequently colliding files one owner; land signature, schema or unit changes as their own merged task first; check overlap with git merge-tree before review; run the whole test suite after merging.
- **Concrete settings & micro-insights:**
  - Worktrees move collisions from edit time to merge time; by then both agents have finished and one branch may be redone.
  - Example semantic conflict: one branch changed formatPrice to take cents; another added a new file calling it with whole units; git merged cleanly and invoices showed 0.42 instead of 42.00.
  - git merge-tree --write-tree (Git 2.38+) checks whether two branches merge cleanly without touching the working tree; run overlap checks when a branch opens, not when approved.
  - Files that collide often: lockfiles, migrations, route registration, barrel index files and generated code.
  - Claims are advisory, expire, and can race; file locks can deadlock. Let types carry meaning (a Cents type or amountInCents name) so mismatches become build errors.
  - Past about three agents per human reviewer, reviews start approving diffs nobody read.
- **Trade-off:** Claims and serial merges reduce parallelism slightly but avoid expensive rework.
- **Sources:** [1](https://joxo.ai/blog/stop-agents-editing-same-files)
- **Linked challenges:** `pairs_with` `sub_d17_handoffs`: Coordinated multi-agent work.; `pairs_with` `proto_09_codebase_gardening`: Merged results need deterministic checks.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.7.

### Research or build agents duplicate work, over-spawn, or lose findings in handoffs (`ch_multiagent_research_orchestration`)
- **Symptom:** Subagents duplicate searches, spawn too many helpers, or the coordinator receives summaries missing key details.
- **Fix:** Write delegation briefs with objective, output format, tool guidance and boundaries; set effort rules by task size; have workers write outputs to files and return references; checkpoint so failures resume instead of restarting.
- **Concrete settings & micro-insights:**
  - Anthropic's research system: agents used about 4x more tokens than chat, and multi-agent systems about 15x; token usage alone explained 80% of performance variance on BrowseComp.
  - Early versions spawned 50 subagents for simple queries and searched endlessly for nonexistent sources.
  - Subagents writing outputs to a filesystem and passing lightweight references reduced the 'game of telephone'.
  - Coding tasks usually have fewer truly parallel parts and shared context, so they fit multi-agent splitting less well than research.
  - Synchronous lead agents wait for every subagent, blocking on the slowest one.
  - Resume from checkpoints rather than restarting after failures.
- **Trade-off:** Parallel subagents buy breadth and separate context at a large token cost; use them for separable research, not tightly coupled code.
- **Sources:** [1](https://www.anthropic.com/research/multi-agent-research-system)
- **Linked challenges:** `pairs_with` `sub_d17_maintenance`: Discovery sweeps and research organization.; `pairs_with` `ref_discovery_search_strategy`: Search strategy for research workers.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.86, novelty 0.5.

### Wave 3 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Done means played: give coding agents a one-page design doc of testable rules and a game-state test hook, and require a scripted play-test before 'done'. In one 20-build test, 2 of 4 novel-game builds that passed every rule test opened already game-over; self play-testing cut that to 0 of 4.
- Agent-written tests are a second opinion: many first-run failures are wrong test expectations. Confirm reported bugs by replaying them on a fresh copy (frame-locked) and require quoted evidence.
- Playtest agents work better on structured state and element IDs than on screenshot-and-coordinate clicking; filter irrelevant scene objects before the model sees them, and auto-fail after repeated no-change actions (3 identical calls or 3 no-change results).
- Unity MCP: after a timeout across a domain reload, read state before retrying a write; creates, appends, builds and bakes can run twice (one request produced 6 Android builds). Reload-orphaned sockets can hang calls for minutes.
- Unity MCP test ordering: a PlayMode run right after an EditMode run can fail with SetUp NullReferenceException because PlayMode runs force DisableDomainReload; run PlayMode tests after a forced recompile.
- Godot MCP: one editor bridge serves one client (second client rejected, stale after 45 s); match port overrides; WSL2 needs Bind mode: WSL. Headless Godot screenshots need a display such as xvfb.
- Roblox Headless Studio MCP: no undo, playtest changes discarded, attribute-only changes not saved, fixed 1920x1080, recordings capped at 30 s, wait 30 s before reopening a Team Create place, missing local file opens an empty place silently.
- Roblox sync plugins may pause Studio-to-file sync during Play, so fixes made during a playtest can be missing from the mirror and git; re-apply in Edit mode or pull from the live place and grep for the change.
- Unreal MCP/Python: verify edits by reading back; Rotator positional order is roll, pitch, yaw; Live Coding can keep stale globals; MCP cannot attach actors; long level queries exceed the 120 s timeout.
- Context: keep short repo memory files (done with evidence, half-done first, decisions with reasons, assumptions marked), archive past ~150 lines, and retrieve exact lines instead of trusting summaries.
- Generated pixel art: accept by grid alignment, not color count; quantize gently (64-128 colors crushed small areas); derive 8 directions from one hero plus mirroring.
- Generated 3D characters: generate in the rig rest pose, weld UV-seam duplicate vertices before decimation, review full-size animation renders with an independent reviewer.
- Runtime LLM NPCs: measure time to first response in the running game, disable thinking modes for dialogue, cap reply length to avoid TTS cutoffs, and keep game-state decisions in deterministic code.
- Parallel agents: claim work before editing, land contract changes first, check overlap with git merge-tree, and run the full suite on the merged result.
- Review agent progress by opening the scene that demonstrates the latest slice, and check that separate demo scenes are being integrated into one game. For art, give a concrete reference and say what to preserve instead of adding adjectives.

## Subdomain Synopses & Meta-Thoughts

Category-level synthesis written by the subdomain leads and domain stewards over the Wave 3 worker findings. Each synopsis explains the recurring mechanism behind a group of challenges; each meta-thought records the design principle or process lesson that follows. Hypotheses are labelled and remain untested until a playtest or field report confirms them.

### AI coding agents building whole games

The recurring failure is verification, not generation: agents produce plausible games and confident summaries without playing them, and rules that are individually correct can fail together (a game-over check running before starting tiles spawn). What works is writing player-visible rules as testable sentences, exposing game state through a hook, and requiring a scripted play run before 'done', with a separate checker because agent-written tests often fail on their own wrong expectations. Parallel sessions help only with disjoint file ownership and a lead review. Practitioner check-ins add two patterns: ask the agent to open the scene that shows the latest slice instead of accepting a progress summary, and watch for vertical slices delivered as separate demo scenes that never become one game (Dev Leader, Oct 2026). Vague art briefs ('make it professional') fail where the reviewer lacks the domain skill to judge early; a concrete reference asset beats more adjectives.

**Meta-thought (steward synthesis at merge):** For coding agents the bottleneck is verification, not generation. Define done as a played game: testable player-visible rules, a game-state hook, a scripted play run, and an independent checker, and ask to see the running scene rather than accept a progress summary.

### Engine MCP and editor automation

Across Unity, Godot, Roblox and Unreal the root cause is that editor bridges sit inside processes that reload, restart or change mode, while agents treat tool replies as truth. Unity domain reloads drop connections and make retries ambiguous, so writes must be checked before resending. Godot bridges fail on startup order, ports, WSL boundaries and second clients. Roblox headless and sync paths silently drop or discard edits (no undo, attribute-only saves, sync paused during Play). Unreal automation fails silently on ignored parenting, argument order and stale Live Coding data. Design principle: read back the resulting state after every mutation, and treat mode transitions (play, reload, close) as points where persistence must be verified. Thread-level workarounds: CoplayDev #1217 drops the half-open socket when status reports reloading and adds command_total_timeout (default 90 s) after calls hung 10+ minutes; CoplayDev #1130 one build request became 6 Android builds after a 30 s timeout resend; CoplayDev #1322 PlayMode after EditMode fails SetUp with NullReferenceException and leaks m_EnterPlayModeOptions into EditorSettings.asset, fixed by running PlayMode tests after a forced recompile; IvanMurzak #945 EditMode entry drops SignalR for 16-20 s while the retry budget was about 10 s, so tests-run reported failure while tests ran; IvanMurzak #840 tests-run deadlocked the main thread, worked around via script-execute with NUnit reflection, and modal dialogs cause the same hang. Godot: hybridindie #274 a server started before the editor never reconnected; hi-godot #764 reloading the plugin in a headless editor killed the bridge permanently; satelliteoflove second client gets close code 4001, stale after 45 s, WSL needs Bind mode WSL. Roblox weppy #208: sync paused during Play is intentional, and the reporter's bypass hashed live sources and pulled only changed scripts into git. Unreal: unreal.Rotator(0, yaw, 0) sets pitch; a renamed material input ('Position' to 'World Position' in UE 5.8) failed silently.

**Meta-thought (steward synthesis at merge):** Editor bridges live inside processes that reload, restart or change mode, so tool replies are not proof. Read back resulting state after every mutation, check before retrying writes, and treat play, reload and close transitions as persistence checkpoints.

### Visual/playtest feedback loops for agents

Screenshot-driven play is the weakest interface: agents guess coordinates, wander into platform UI and file unreproducible reports. Strong loops combine structured state and element IDs for actions, deterministic stepping (fixed tick, seed, frame lock) so runs and replays match, replay plus evidence-quoting judges to confirm bugs, and cheap deterministic stuck detection before asking the model. Screenshots and video remain for visual-only issues. Creator notes become useful when pinned to a replayable recording. Measured details: frame lock raised planted-bug finds from 2 of 5 to 5 of 5 with 0 false confirms; a local 30B judge agreed with the API judge on 19 of 22 verdicts but found 0 of 4 as the player; AWS filter cut 1,400 scene objects to about 42; Riot traces replay without model calls but broke on moving-NPC coordinates and inventory-slot references; Godot contact damage with no cooldown killed a 3-health player in three frames, and a 20-frame hold inside a 30-frame, 0.5 s invincibility window asserts exactly one hit.

**Meta-thought (steward synthesis at merge):** Replace screenshot guessing with structured state, deterministic stepping and replay-confirmed bug reports. Cheap deterministic checks should run before model judgment, and screenshots stay for visual-only issues.

### Automated asset generation pipelines

Generators are good at producing candidates; deterministic post-processing and strict review make them game-ready. AI pixel art fails on grid alignment rather than color count, and over-aggressive palette reduction destroys small details. Generated 3D characters fail downstream when sliced, re-posed or decimated across UV seams; matching rest pose, welding seam duplicates and reviewing full-size animation renders with an independent reviewer fixed them. Consistency comes from deriving variants from one anchor asset (one hero sprite, one master portrait, one base body) rather than regenerating. Specific fixes: bmesh remove_doubles dist=1e-4 welded 3,634 coincident UV-seam duplicates; uniform Quadriflow remesh scored 5.4/10 and melted fingers, while mirrored quad loops reached 9.5/10 at 4,204 tris from 100,000; thumbnail sheets hid defects visible in 720x720 renders. Pixel sprite mode refuses cells under 8 px; a strict shared palette (7 colors in one roguelite case study) kept generated art cohesive.

**Meta-thought (steward synthesis at merge):** Generators produce candidates; deterministic post-processing and strict review make them game-ready. Derive variants from one anchor asset for consistency, and review at full size with an independent reviewer because thumbnails hide defects.

### Context management and token efficiency

Bigger windows postpone forgetting; they do not fix it. Durable project state belongs in short repo files with evidence, half-done work first, decisions with reasons and assumptions labeled. Summaries drop exact strings, so keep full records retrievable. Tool outputs and large MCP tool lists are the main bloat sources; clearing re-fetchable results and gating toolsets keep the working set small. Compaction cost depends heavily on whether the prompt cache is warm.

**Meta-thought (steward synthesis at merge):** Bigger context windows postpone forgetting but do not fix it. Keep durable project state in short repo files with evidence and decisions, keep full records retrievable, and control bloat from tool outputs and large tool lists.

### Runtime AI NPCs

Player experience is dominated by time to first response and delivery reliability, not model size alone: hosted NPCs showed multi-second starts and long-audio cutoffs, and local runtimes have context defaults and thinking modes that add delay. Safety is architectural: when deterministic game code decides outcomes and the model only writes dialogue, persuasion cannot change game state. Model choice must also fit VRAM beside the renderer and license terms for shipping.

**Meta-thought (steward synthesis at merge):** Runtime NPC quality is dominated by time to first response and delivery reliability. Keep game outcomes in deterministic code and let the model write dialogue only, so persuasion cannot change game state.

### Multi-agent coordination hierarchies

Hierarchies scale breadth through separate contexts but cost many times more tokens and fail through vague delegation, over-spawning, duplicated work and lossy relay. Effective patterns: explicit delegation briefs, effort scaled to task size, file artifacts with references instead of retelling, claims before editing, contract changes landed first, and merged-result tests to catch semantic conflicts. For our research organization this supports staging files per worker, overlap checks before merge, and synthesis passes that turn overlaps into links.

**Meta-thought (steward synthesis at merge):** Multi-agent hierarchies scale breadth but fail through vague delegation, duplicated work and lossy relay. Use explicit briefs, file artifacts with references, claims before editing, and merged-result tests to catch semantic conflicts.

### Open hypotheses (not wired as edges)

- Use deterministic replay traces from agent playtests as synapse evidence: a node whose fix is confirmed by a replayed playtest gets a field-report 'helpful' vote automatically. (hypothesis, untested)
- Apply the frame-lock replay idea to research itself: store fetched pages once (already done by the shared cache) and have synthesis stewards re-read cached pages for cross-domain links rather than re-fetching. (hypothesis, partially already implemented by web-cache)
- Treat editor mode transitions (Play/Edit, domain reload, close) as a generic 'persistence checkpoint' tag across engine MCP nodes so preflight can warn agents to verify saves after transitions. (hypothesis, untested)

### Cross-domain links

Typed edges that connect this domain to other domains after the Wave 3 merge. Hypothesis links are untested.

- `ch_agent_game_unplayed_done` (D17) **pairs_with** `ch_scope_one_page` (D01): A one-page scope becomes the testable design doc.
- `ch_agent_game_unplayed_done` (D17) **requires** `proto_07_maker_checker` (router): Independent check beats the builder's own report.
- `ch_agent_long_project_memory_files` (D17) **pairs_with** `fm_tool_overload_context_bloat` (router): Context budget management.
- `ch_agent_long_project_memory_files` (D17) **pairs_with** `sub_d17_handoffs` (router): File-based handoffs carry state between sessions.
- `ch_agent_parallel_subagents_file_ownership` (D17) **pairs_with** `sub_d17_handoffs` (router): File-based handoffs between roles.
- `ch_agent_playtest_report_replay_confirm` (D17) **pairs_with** `sub_d14_veracity` (router): Independent verification of reported results.
- `ch_agent_playtest_structured_state` (D17) **pairs_with** `fm_single_frame_animation_review` (router): Motion issues need video or traces, not one still.
- `ch_agent_playtest_structured_state` (D17) **pairs_with** `proto_05_playtest_legibility` (router): Playtest checks for legibility and stuck states.
- `ch_ai_3d_character_modular_retopo` (D17) **pairs_with** `asset_ai_cleanup_gate` (router): Triangle budgets for generated assets.
- `ch_ai_3d_character_modular_retopo` (D17) **pairs_with** `fm_character_identity_drift` (router): Reference images can lock unwanted proportions.
- `ch_ai_3d_character_modular_retopo` (D17) **pairs_with** `qr_review_independently` (router): Independent reviewer graded renders.
- `ch_ai_brain_architecture_choice` (D06) **pairs_with** `ch_runtime_llm_npc_latency_safety` (D17): LLM-driven move selection adds decision latency that changes outcomes: measured boss win rate fell from 57% to 6% (D17).
- `ch_ai_pixel_art_grid_cleanup` (D17) **pairs_with** `asset_ai_cleanup_gate` (router): Generated assets pass a cleanup gate.
- `ch_ai_pixel_art_grid_cleanup` (D17) **pairs_with** `ch_godot_texture_import_pixel_art` (D04): Import settings must keep cleaned pixel art crisp.
- `ch_deterministic_replay_bug_reports` (D14) **pairs_with** `ch_web_agent_deterministic_replay_notes` (D17): Agent replay of creator notes (D17, staged).
- `ch_godot_agent_scripted_playtest` (D17) **pairs_with** `ch_godot_headless_ci_export` (D04): Headless Godot runs in automation.
- `ch_godot_agent_scripted_playtest` (D17) **pairs_with** `proto_09_codebase_gardening` (router): Each bug becomes a permanent deterministic check.
- `ch_godot_headless_ci_exit_zero` (D14) **pairs_with** `ch_godot_agent_scripted_playtest` (D17): Agent playtest plans must not trust exit codes (D17, staged in Wave 3 stream-d).
- `ch_godot_mcp_bridge_connection` (D17) **pairs_with** `sub_d04_mcp` (router): Godot MCP bridge setup.
- `ch_mcp_tool_surface_budget` (D17) **pairs_with** `qr_tool_stack_minimal` (router): Start with 3, not 20.
- `ch_mcp_tool_surface_budget` (D17) **solves** `fm_tool_overload_context_bloat` (router): Gated toolsets implement the minimal-stack rule.
- `ch_mobile_agent_emulator_feedback_loop` (D17) **pairs_with** `sub_d14_headless` (router): Automated device checks.
- `ch_mobile_agent_emulator_feedback_loop` (D17) **requires** `proto_20_assume_compromised_security_gate` (router): Prebuilt binaries need a supply-chain audit.
- `ch_multiagent_research_orchestration` (D17) **pairs_with** `ref_discovery_search_strategy` (router): Search strategy for research workers.
- `ch_multiagent_research_orchestration` (D17) **pairs_with** `sub_d17_maintenance` (router): Discovery sweeps and research organization.
- `ch_parallel_agent_semantic_conflicts` (D17) **pairs_with** `proto_09_codebase_gardening` (router): Merged results need deterministic checks.
- `ch_parallel_agent_semantic_conflicts` (D17) **pairs_with** `sub_d17_handoffs` (router): Coordinated multi-agent work.
- `ch_roblox_headless_studio_mcp_limits` (D17) **pairs_with** `ch_roblox_headless_smoke_test` (D14): Headless Roblox testing limits.
- `ch_roblox_headless_studio_mcp_limits` (D17) **pairs_with** `tool_studio_mcp` (router): Built-in Studio MCP tool surface.
- `ch_roblox_playtest_edit_sync_loss` (D17) **pairs_with** `tool_rojo` (router): File-to-DataModel sync workflows.
- `ch_runtime_llm_npc_latency_safety` (D17) **pairs_with** `proto_19_inherent_player_safety` (router): Player-facing generated dialogue safety.
- `ch_runtime_llm_npc_latency_safety` (D17) **pairs_with** `sub_d06_ai` (router): NPC behavior and dialogue systems.
- `ch_unity_mcp_domain_reload_retry` (D17) **pairs_with** `ch_hot_reload_state_pitfalls` (D04): Skipped domain reload leaves stale static state.
- `ch_unity_mcp_domain_reload_retry` (D17) **pairs_with** `sub_d04_mcp` (router): Unity MCP bridge reliability.
- `ch_unity_test_framework_ci_traps` (D14) **pairs_with** `ch_unity_mcp_domain_reload_retry` (D17): Domain reload also drops Unity MCP calls (D17, staged).
- `ch_unreal_mcp_agent_editor_gotchas` (D17) **pairs_with** `ch_hot_reload_state_pitfalls` (D04): Live Coding and hot reload keep stale state.
- `ch_unreal_mcp_agent_editor_gotchas` (D17) **pairs_with** `sub_d04_mcp` (router): Engine MCP bridge behavior.
- `ch_web_agent_deterministic_replay_notes` (D17) **pairs_with** `ch_cross_platform_determinism` (D05): Deterministic simulation enables exact replays.
- `ch_web_agent_deterministic_replay_notes` (D17) **pairs_with** `sub_d17_handoffs` (router): Creator notes replayed by the agent.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_tool_stack_minimal`, `qr_skill_install_safety`, `qr_review_independently`, `qr_after_failure` (Triggers A–E).
- **Detailed References:** [PRN_REVIEW_ROUTING.md](../PRN_REVIEW_ROUTING.md) · [LIVE_UPSTREAM_SYNC.md](../../LIVE_UPSTREAM_SYNC.md) · [AI_SKILLS_AND_KNOWLEDGE.md](../../engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md) · [scripts/qr.py](../../scripts/qr.py)
