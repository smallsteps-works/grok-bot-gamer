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

- **Competing-Approach Comparison & Usage-Aware Parallel Trials (Protocol 22):** when contrasting bot-management approaches compete for the same purpose, check usage headroom with `python3 scripts/approach_compare.py budget`, run isolated parallel agents on a small slice when headroom allows, judge outputs blindly on efficacy, quality/creativity, efficiency, creator effort, and speed, deliver only the winner, and export anonymized outcomes through Protocol 21. See [textbook/APPROACH_COMPARISON.md](../APPROACH_COMPARISON.md).
- **Nearby-Solution Reasoning (Protocol 25):** when no node solves a technical problem, transfer underlying mechanisms from nearby nodes, test them within budget, and record the [insight trace](../../playbooks/nearby-solution-reasoning.md). Stewards review and may reformulate versioned core insights using community feedback.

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
- **Sources:** [1](https://create.roblox.com/docs/studio/mcp)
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
- **Evidence status:** consider_but_test (low confidence) for the detail drawn only from the DevForum report; the provenance link is kept as a reference. Test: Give the playtest agent the same task with screenshot-only input and with structured state and stable IDs, and compare false passes, platform-UI clicks and repeated actions.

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

### Wave 5 challenge nodes (32)

Merged from the Wave 5 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Agent's Godot parse check passes scripts that fail only when the scene runs (`ch_godot_agent_parse_check_runtime_legacy`)
- **Symptom:** The agent reports the script is fine because godot --headless --check-only passed, but the game errors or silently misbehaves when the scene runs.
- **Fix:** Run the parse check, then run the scene headless for a fixed number of frames and read the log for SCRIPT ERROR lines instead of trusting the exit code; keep a list of Godot 3 forms that pass the parse check.
- **Concrete settings & micro-insights:**
  - Ziva ran every Godot 3 form through Godot 4.7.2: --check-only rejects export var, onready var, tool, setget, yield, remote func, the string connect() form, File.new(), Directory.new(), OS.get_ticks_msec(), rand_range(), update(), BUTTON_LEFT, .empty() on a typed Array, move_and_slide(velocity, Vector2.UP), and classes such as KinematicBody2D, Spatial, Position2D and PoolStringArray.
  - Forms that pass Godot 4.7.2 --check-only and fail only when the line runs: scene.instance(), get_tree().change_scene() and change_scene_to(), Tween.new() and the Tween node's interpolate_property(), yield(get_tree(), "idle_frame") rewritten as await get_tree().idle_frame, TileMap set_cellv() and world_to_map(), and rect_position or .empty() on an untyped variable.
  - Ziva's headless run godot --headless --path <project> --quit-after 120 res://main.tscn: a scene calling change_scene() printed "Invalid call. Nonexistent function 'change_scene' in base 'SceneTree'." and Godot still exited with code 0, so the log, not the exit code, is the verdict.
  - The BUTTON_LEFT to MOUSE_BUTTON_LEFT rename is described by Ziva as a runtime-only failure that no static linter catches because the comparison is syntactically valid; Ziva's later 4.7.2 run lists BUTTON_LEFT among forms --check-only rejects, so check which engine version the project's gate uses.
  - Ziva's editor-side agent check is a parse (GDScript language server plus script reload), the same kind of check as --check-only; on all 21 writes in its build-it chats it returned "No problems in this file or its callers."
- **Trade-off:** Running every scene costs time per edit; a parse check is cheap but blind to runtime-only legacy calls and to logic bugs.
- **Sources:** [1](https://ziva.sh/blogs/chatgpt-godot-3-code) [2](https://dev.to/ziva/7-godot-4-api-calls-your-ai-assistant-still-gets-wrong-3ep6)
- **Linked challenges:** `pairs_with` `ch_ai_godot_version_drift_review`: D05 review list of Godot 3 patterns; this node covers which checks catch them.; `pairs_with` `ch_godot_headless_ci_exit_zero`: Headless Godot failures that exit 0.; `pairs_with` `ch_godot_agent_scripted_playtest`: Scripted play adds behavior checks beyond parse and log.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.7.

### Complaints that AI writes Godot 3 code may come from older models, while current models fail differently (`ch_godot_agent_model_currency_legacy_rate`)
- **Symptom:** A creator asks an AI for Godot code and expects KinematicBody2D or yield, or the agent passes checks yet the scene misbehaves.
- **Fix:** Pin the engine version in the agent instructions, but judge output by running it: check for parse errors and for runtime-only bugs rather than only scanning for Godot 3 names.
- **Concrete settings & micro-insights:**
  - Ziva asked GPT-6 Luna 10 beginner Godot prompts, captured on 10 November 2026 and checked on Godot 4.7.2: 0 Godot 3 API errors in 150 answers across setups that said "Godot 4", said only "Godot", or used web search.
  - Seven of the 150 plain-chat answers had code that does not work in Godot 4.7.2: four fail to parse and three parse cleanly and break at runtime; two more gave wrong setup instructions.
  - Without a version in the prompt and without search, 18 of 30 plain-chat answers said they target Godot 4 and none targeted Godot 3; docs pages for Godot 3 or older appeared in search results of 23 of 60 web-search answers, and none of those answers cited one or used Godot 3 code.
  - Ziva notes 0 in 150 bounds the rate below about 2% at 95% confidence only if answers were independent, and answers to the same prompt are not; one model on one date was tested, through the Codex endpoint rather than the ChatGPT app.
  - Complaints Ziva cites: October 2024 forum code with onready var and string connect() from GPT-4o; September 2025 and September 2026 forum replies about Godot 3/4 mixes that do not name the model.
- **Trade-off:** Dropping legacy-API guards because one current model scored zero would leave older models, other providers and chat apps uncovered.
- **Sources:** [1](https://ziva.sh/blogs/chatgpt-godot-3-code)
- **Linked challenges:** `pairs_with` `ch_godot_agent_parse_check_runtime_legacy`: Runtime-only failures replace most legacy-syntax failures.; `pairs_with` `ch_ai_godot_version_drift_review`: D05 legacy review list.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.72.

### AI-written Godot 4 code uses valid syntax that errors at runtime (`ch_godot_agent_runtime_traps_valid_syntax`)
- **Symptom:** The script parses, but the Output shows an error when the player touches an object or when an exported value is set in the Inspector.
- **Fix:** Use deferred changes inside in/out signal handlers, guard child-node access in setters with is_node_ready(), and run the scene to read runtime errors.
- **Concrete settings & micro-insights:**
  - Ziva saw this line in five places across plain chat and its agent, in coin and trap prompts: monitoring = false inside _on_body_entered. --check-only accepts it; Godot 4.7.2 prints "ERROR: Function blocked during in/out signal. Use set_deferred(\"monitoring\", true/false)." and monitoring stays true.
  - A health-bar script with an @export setter that writes $ProgressBar.max_value parses; when Health is set to 50 in the Inspector the saved value is applied before the ProgressBar child is added, giving "Node not found: \"ProgressBar\"" and the bar shows 0 until health changes in code. Fix: wrap the child writes in if is_node_ready(): and update once in _ready().
  - Four answers failed to parse, three of them on an untyped loop variable such as for direction in [Vector2i.UP, ...]: var neighbor := cell + direction; writing for direction: Vector2i in [...] fixes it, and --check-only catches this one.
  - scoyoc5's MIT Godot rules list add_child(coin) inside body_entered ("Can't change this state while flushing queries", fix add_child.call_deferred(coin)) and .bind("weapon") with handler (slot, index) ("Cannot convert argument 1 from int to String"; bound args come last).
- **Trade-off:** Deferred calls fix the signal-time state change but run later in the frame, so order-sensitive logic must account for the delay.
- **Sources:** [1](https://ziva.sh/blogs/chatgpt-godot-3-code) [2](https://raw.githubusercontent.com/scoyoc5/godot-ai-agent-rules/HEAD/README.md)
- **Linked challenges:** `pairs_with` `ch_godot_agent_parse_check_runtime_legacy`: Same gap between parse checks and runtime behavior.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.74.

### Agent instructions do not pin the engine version, so generated code drifts to older APIs (`ch_agent_instruction_version_pin`)
- **Symptom:** The agent writes code for a different engine version than the project uses, or says done without running a check.
- **Fix:** Add a short project instruction file that names the engine version source (project.godot config/features, or ProjectVersion.txt and manifest.json), lists banned legacy forms, and names the verification command.
- **Concrete settings & micro-insights:**
  - scoyoc5 Godot AGENTS.md (MIT): read project.godot for the engine version (config/features), [autoload] singletons and [input] actions; require @export, @onready, await, instantiate(), CharacterBody2D/3D with the velocity property and move_and_slide() with no arguments; before saying done run godot --headless --check-only --script on each changed script.
  - scoyoc5 Unity AGENTS.md (MIT): read ProjectSettings/ProjectVersion.txt and Packages/manifest.json first and target that version and only installed packages; Unity 6 uses linearVelocity/linearDamping, 2022 LTS uses velocity/drag.
  - gamedevaihub suggests stating the exact version, pasting the scene tree, and adding an explicit negative instruction such as not using KinematicBody2D; it says this reduces Godot 3 leakage but gives no measurement.
  - gamedevaihub advises that one Godot 3 reference in AI output usually means the rest of the response follows a Godot 3 model, so re-prompt rather than patch by hand; this is practitioner advice without a measured rate.
  - Security: both rule repos were read only as raw text; their AGENTS.md and priming header contain engine rules and no install commands, hooks or network calls. Instruction files can carry hidden instructions, so review any third-party rules file before copying it in.
- **Trade-off:** Long rule files consume context on every turn; keep the version pin and banned-form list short and put detail in on-demand files.
- **Sources:** [1](https://raw.githubusercontent.com/scoyoc5/godot-ai-agent-rules/HEAD/AGENTS.md) [2](https://raw.githubusercontent.com/scoyoc5/godot-ai-agent-rules/HEAD/PRIMING_HEADER.md) [3](https://raw.githubusercontent.com/scoyoc5/unity-ai-agent-rules/HEAD/AGENTS.md) [4](https://gamedevaihub.com/how-to-use-ai-with-godot/)
- **Linked challenges:** `requires` `ch_agent_instruction_file_poisoning`: Review third-party instruction files before an agent reads them.; `pairs_with` `ch_ai_godot_version_drift_review`: D05 legacy review list.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.55.

### Unity agent mixes 2022 LTS and Unity 6 APIs, drops usings, or uses fake null checks (`ch_unity_agent_version_api_mixup`)
- **Symptom:** After an agent edit Unity reports CS0246, obsolete-API warnings appear, or prefab values quietly reset after a field rename.
- **Fix:** Have the agent read ProjectVersion.txt and manifest.json first, keep existing using directives, match API names to the project's Unity version, and recompile and read the console before done.
- **Concrete settings & micro-insights:**
  - scoyoc5 Unity rules (MIT) name missing or deleted using directives as the top cause of CS0246 after an AI edit, and list invented APIs such as GameObject.FindByTag, transform.GetChildByName and Rigidbody.AddVelocity.
  - Version table in those rules: rb.velocity (2022.3 LTS) vs rb.linearVelocity (Unity 6); rb.drag and rb.angularDrag vs rb.linearDamping and rb.angularDamping; FindObjectOfType is obsolete in favor of FindFirstObjectByType or FindAnyObjectByType.
  - Bugs that compile: target?.TakeDamage(1) throws MissingReferenceException after Destroy because ?. cannot see Unity's fake null, so use target != null; renaming serialized speed to moveSpeed resets every prefab's tuned value unless [FormerlySerializedAs("speed")] is added; += on an event in Start with no -= errors after a scene reload, so subscribe in OnEnable and unsubscribe in OnDisable.
  - The rules suggest that after script changes the agent recompiles and reads the Editor console, for example unity recompile then unity logs --console when the Unity CLI and a running Editor are available.
- **Trade-off:** Version tables age as Unity releases; re-check renames against the project's version rather than trusting a static list.
- **Sources:** [1](https://raw.githubusercontent.com/scoyoc5/unity-ai-agent-rules/HEAD/README.md) [2](https://raw.githubusercontent.com/scoyoc5/unity-ai-agent-rules/HEAD/AGENTS.md)
- **Linked challenges:** `pairs_with` `ch_unity_mcp_domain_reload_retry`: Recompiles after agent edits trigger domain reloads.; `pairs_with` `ch_agent_instruction_version_pin`: Version pinning in instruction files.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Agent writes legacy Input Manager calls for a project set to the Input System, or the reverse (`ch_unity_agent_input_backend_mismatch`)
- **Symptom:** Input code compiles or partly works in the editor but keys, axes or clicks do nothing, or the console reports that the input backend is disabled.
- **Fix:** Check Edit > Project Settings > Player > Other Settings > Active Input Handling (or the ENABLE_INPUT_SYSTEM and ENABLE_LEGACY_INPUT_MANAGER symbols) and write input code for the enabled backend.
- **Concrete settings & micro-insights:**
  - Unity Input System migration docs: when installing the new Input System, Unity prompts to enable it and disable the old one; the setting can be changed later under Edit > Project Settings > Player > Other Settings > Active Input Handling.
  - Scripting symbols ENABLE_INPUT_SYSTEM and ENABLE_LEGACY_INPUT_MANAGER allow conditional compilation; both systems can be enabled at the same time, in which case both code paths are active.
  - The migration table maps old calls such as Input.GetAxis and Input.anyKey to Input System equivalents in the UnityEngine.InputSystem namespace, for example InputSystem.onAnyButtonPress for Input.anyKey.
  - No measured report of agents specifically writing the wrong input backend was found in this pass; treat the backend check as a preventive rule derived from the engine setting.
- **Trade-off:** Enabling both backends avoids breakage during migration but ships two input paths and hides which one the project intends.
- **Sources:** [1](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.10/manual/Migration.html) [2](https://raw.githubusercontent.com/scoyoc5/unity-ai-agent-rules/HEAD/README.md)
- **Linked challenges:** `pairs_with` `ch_unity_agent_version_api_mixup`: Same version-awareness rule for Unity agents.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### Generated Luau uses throttled wait(), spawn() or delay() instead of the task library (`ch_roblox_agent_legacy_scheduler_globals`)
- **Symptom:** Timers, cooldowns or loops written by an agent run later or less precisely than intended, or a migration scan flags every task.wait as legacy.
- **Fix:** Replace wait, spawn and delay with task.wait, task.spawn and task.delay, and when scanning, confirm each wait( hit is the global rather than task.wait.
- **Concrete settings & micro-insights:**
  - Roblox globals reference: wait yields with throttling; the delay has a minimum duration of 29 milliseconds, which may be higher depending on target framerate and throttling; if seconds is not specified the minimum duration is used, and the seconds default is 0.03.
  - Roblox globals reference: spawn runs its callback the next time the Task Scheduler runs an update cycle, at least 29 milliseconds later but arbitrarily longer; delay has the same minimum of 29 milliseconds.
  - task.wait yields without throttling and guarantees resumption on the first Heartbeat that occurs when it is due; with no duration it resumes on the very next step, like RunService.Heartbeat:Wait().
  - roblox-dev-skill (MIT) migration table lists spawn(func) to task.spawn(func), delay(n, func) to task.delay(n, func) and wait(n) to task.wait(n) as drop-in replacements, and notes task.wait() returns actual elapsed time.
  - roblox-dev-skill detection note: script_grep("wait(") also matches task.wait(; confirm each result with script_read, or use a regex such as \bwait\s*\((?!.*task\.).
- **Trade-off:** Mechanical replacement is safe for scheduling, but code that relied on the legacy throttle timing can change pace after migration.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/globals/RobloxGlobals.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/libraries/task.yaml) [3](https://raw.githubusercontent.com/MSayib/roblox-dev-skill/HEAD/references/legacy-migration.md)
- **Linked challenges:** `pairs_with` `ch_ai_roblox_legacy_api_review`: D05 legacy Roblox review list.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.5.

### AI-written Roblox client code sits in a server Script, so LocalPlayer UI never appears (`ch_roblox_agent_client_code_wrong_container`)
- **Symptom:** A UI or input script from an AI does nothing in Play, and the Output points to code that touches the local player.
- **Fix:** Decide whether code runs on the client or server before placing it; put client code in a LocalScript in a client container or a Script with RunContext Client, and check the placement when AI code 'does nothing'.
- **Concrete settings & micro-insights:**
  - DevForum thread 'Issue with an AI code' (topic 2613255, September 2023; archive snapshot): a beginner used AI for a touch-triggered UI frame transition; the script created a ScreenGui parented to game.Players.LocalPlayer:WaitForChild("PlayerGui"). A helper judged from the output that it was running on a server script and had to be local; moving the same code into a LocalScript in StarterCharacterScripts made it work, and the helper wrote that nothing was wrong with the original code, only the placing.
  - Roblox script locations docs: a Script's default RunContext is Legacy, meaning it is server-side and only runs in a server container such as ServerScriptService or Workspace.
  - A Script with RunContext Client can run in ReplicatedStorage; in StarterCharacterScripts or StarterPlayerScripts the original script and its copy both run, which is not desirable.
  - Roblox recommends ModuleScripts for most client and server code, required from one client entry script and one server entry script, and LocalScripts sparingly.
- **Trade-off:** Moving code to the client fixes UI access but makes it exploitable if it also decides game state; keep state changes on the server.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/locations.md)
- **Linked challenges:** `pairs_with` `ch_roblox_agent_remote_trusts_client`: Client/server placement also decides where validation must live.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.62.

### Agent-written remotes let the client decide rewards, hits or purchases (`ch_roblox_agent_remote_trusts_client`)
- **Symptom:** A shop, damage or reward remote works in a solo playtest, but an exploiter can fire it with any arguments.
- **Fix:** Add a server review pass for every RemoteEvent and RemoteFunction: check permission and context, argument types and values, and rate limits, and never let the client state what it received or hit.
- **Concrete settings & micro-insights:**
  - Roblox remote events docs warn that the server can't trust anything a client sends through FireServer() or InvokeServer(), because exploiters can call them with any arguments.
  - Client-server boundary docs: validate context and permission (for example distance to a shop), type and structure, and values; for combat, the client should send shot origin and claimed hit and the server validates, including fire-rate checks.
  - The same docs recommend rate limiting any server logic a client can trigger, with a token bucket as a common approach, and note ProximityPrompts, ClickDetectors and DragDetectors can be triggered by exploiters from any distance.
  - A Roblox Cursor rules example tells agents: the server owns the truth; validate remote argument types and ranges; do not trust the client to say what item it received; reject a bad remote with a warn naming the player and reason rather than kicking for one bad packet.
  - roblox-dev-skill agent-safety notes that validation belongs at the capability, not the parser: a well-typed call to a dangerous function is still dangerous.
- **Trade-off:** Strict server validation adds round trips and code, but client-side checks alone are not security.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/events/remote.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/client-server-boundary.md) [3](https://vibespell.com/cursor-rules/roblox) [4](https://raw.githubusercontent.com/MSayib/roblox-dev-skill/HEAD/references/agent-safety.md)
- **Linked challenges:** `pairs_with` `ch_roblox_agent_client_code_wrong_container`: Placement decides which side runs the logic.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.55.

### Roblox Studio MCP agent writes to the wrong place, touches live data, or relies on undo (`ch_roblox_studio_mcp_agent_write_safety`)
- **Symptom:** An agent edit lands in another open place, a test writes live DataStore data, or an undo removes more than the last change.
- **Fix:** Publish or save a version before large agent requests, resolve studio_id with list_roblox_studios before mutating, prefer multi_edit for script changes, and confirm before persistence, upload or bulk destructive calls.
- **Concrete settings & micro-insights:**
  - Studio MCP docs: MCP clients can read and modify content in any place you can open in Studio, not only the place you have open; connect only clients you trust.
  - save_place saves a new place version for places opened from Roblox, or back to the file for local rbxl/rbxlx places, and never publishes, so players don't see changes until you publish.
  - roblox-dev-skill agent-safety (MIT, re-verified against Studio 0.749 on 2026-12-06): execute_luau runs at plugin privilege; there is no dry-run, diff preview or transaction, and multi_edit is atomic only within one call.
  - Measured there in Studio 0.742 (2026-10-11): each execute_luau call leaves an undo waypoint named Assistant N, but a multi_edit did not leave its own waypoint, and one Undo after it removed a script an earlier execute_luau call had created.
  - With Studio API access enabled and data scopes on, execute_luau reaches production DataStores in Edit as well as in playtests; open_cloud_invoke can publish, set prices, ban players and upload assets that Open Cloud cannot delete.
  - A skill is documentation and cannot enforce anything; enforcement comes from the host's permission system and Studio's MCP Permissions.
- **Trade-off:** Frequent save points and confirmations slow iteration but make agent mistakes recoverable.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/studio/mcp.md) [2](https://raw.githubusercontent.com/MSayib/roblox-dev-skill/HEAD/references/agent-safety.md)
- **Linked challenges:** `pairs_with` `ch_roblox_headless_studio_mcp_limits`: Headless Studio limits on undo and saves.; `pairs_with` `ch_roblox_fresh_vs_existing_place_detection`: Targeting the right Studio instance.; `requires` `ch_mcp_tool_description_poisoning`: Treat MCP tool metadata as untrusted.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### Reviewer that shares the builder's context or fixes its own findings stops being independent (`ch_reviewer_fresh_context_no_stake`)
- **Symptom:** Review passes work that later fails in play, and the review reads like a defense of the implementation.
- **Fix:** Start the reviewer fresh, name the exact commit, forbid edits other than the report, and hand fixes to a different fresh session; check with git status that the reviewer changed nothing else.
- **Concrete settings & micro-insights:**
  - Game Code School's reviewer chapter: a fresh session that did not write the code or brief and has not read the builder's report has nothing to defend; a reviewer that fixed what it found would be a builder again.
  - In the book's build, Chapter 8's work had passed every test and its review; the reviewer still found five problems in about 22 minutes and about 368,000 tokens, after the builder changed 31 files and added 2,587 lines.
  - The reviewer writes one report file; git status --short should show only that new report, and any other change is reverted while the report is kept.
  - The fixer is a second fresh session that works from the report alone, so every finding must carry file, line, what is wrong and why it matters; the book's fixer took about 11 minutes and about 220,000 tokens.
  - Anthropic's evaluator agent definition: 'You did not see how it was built and you should not trust the builder's own assessment'; it has no Write/Edit tools, and its Bash is granted for git diff only and is not a hard read-only boundary.
- **Trade-off:** Separate reviewer and fixer sessions add token cost and handoff steps.
- **Sources:** [1](https://gamecodeschool.com/with-ai/the-reviewer.html) [2](https://raw.githubusercontent.com/anthropics/cwc-long-running-agents/main/claude-code-config/.claude/agents/evaluator.md)
- **Linked challenges:** `pairs_with` `ch_agent_game_unplayed_done`: Builder self-reports are not verification.; `requires` `proto_07_maker_checker`: Maker-checker separation.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.66.

### Reviewer judges builder-supplied screenshots and logs instead of running checks itself (`ch_reviewer_runs_checks_itself`)
- **Symptom:** The review passes because the builder's screenshot or log is labeled as passing, or a bug lives in another file or repository.
- **Fix:** Allow the reviewer to build and run tests and replays without editing source, require each finding to say whether it was observed, and ask for the commands that show a finding.
- **Concrete settings & micro-insights:**
  - Anthropic's evaluator reads screenshots or console logs the builder saved and is told to look at what they actually show, not what the filenames imply; a file that fails to open counts as missing evidence, and missing evidence for any acceptance criterion is NEEDS_WORK. It cannot run the application.
  - Game Code School lets the reviewer build the game and run its tests and runner, since a build writes only to an ignored out folder; a finding the reviewer watched happen is worth more than one worked out by reading.
  - In that build the fixer reproduced finding 4 itself: replaying a bats-fight record with no foe named printed 37b704190e530cfa and exited 0, while naming the bats printed 8de2a8f44c599389.
  - Virtual Elephant: the Vault-token finding was not in the diff; the reviewer opened another repository's Ansible role, found the executor token lives 1,200 seconds, and read a bootstrap script that waits up to 40 minutes, so a build slower than twenty minutes would lose the new cluster's credentials.
- **Trade-off:** Letting reviewers run code widens their permissions; keep them unable to edit source.
- **Sources:** [1](https://raw.githubusercontent.com/anthropics/cwc-long-running-agents/main/claude-code-config/.claude/agents/evaluator.md) [2](https://gamecodeschool.com/with-ai/the-reviewer.html) [3](https://www.virtualelephant.com/articles/cross-model-code-review-ai-agents)
- **Linked challenges:** `pairs_with` `ch_reviewer_fresh_context_no_stake`: Independence needs both fresh context and its own checks.; `pairs_with` `ch_agent_playtest_report_replay_confirm`: Replay confirmation of reported bugs.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.7.

### Reviewer's severity marks underrate a check that passes when it should fail (`ch_reviewer_severity_marks_misranked`)
- **Symptom:** A review report says nothing must be fixed, yet a verification tool prints success for a case that never ran.
- **Fix:** Treat marks as a first opinion; promote any finding where a test, replay or runner can say all is well when it isn't, and record which findings are left and why.
- **Concrete settings & micro-insights:**
  - Game Code School: the reviewer marked 'the runner could print a hash for the wrong fight' as could fix; the lead called it the finding worth paying for the reviewer to get, because a check telling a lie is worse than no check.
  - The failing case: a record with version 1, seed 7 and nine 'end' lines, replayed with no foe named, printed a hash and exited with 0 for a fight that never happened; after the fix, a replay whose choices run out before the fight is over prints a message and exits with 1.
  - The finding had lived through 117 contract test cases; the fixer added six tests, taking the test program from 117 to 123 cases.
  - The fixer improved a suggested test by reading the caver's health from the data's tuning instead of writing 50, and proved the new tests could fail by breaking starterFight() for one build, where the new tests failed 7 checks while all 117 contract tests still passed.
- **Trade-off:** Re-ranking needs a person who knows the design; automated severity alone can bury silent-pass bugs.
- **Sources:** [1](https://gamecodeschool.com/with-ai/the-reviewer.html)
- **Linked challenges:** `pairs_with` `ch_reviewer_fresh_context_no_stake`: Human judges the reviewer's report.; `pairs_with` `ch_agent_game_unplayed_done`: Checks that pass without playing.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.78.

### Review approval survives later commits, or findings quietly disappear (`ch_cross_model_review_commit_bound`)
- **Symptom:** A change pushed after approval ships unreviewed, or a finding vanishes between review rounds.
- **Fix:** Record base SHA, head SHA and diff hash in the review; mark approval stale when HEAD moves; require each finding to end verified, open, disputed or accepted_risk, with accepted risk tied to a person's recorded decision.
- **Concrete settings & micro-insights:**
  - Virtual Elephant: from late October to mid-December 2026, Codex reviewed 1,853 commits across 47 repositories written by Claude; first verdicts were 1,031 approved (56%), 530 changes requested (29%) and 292 insufficient evidence (16%).
  - The 530 reviews that asked for changes raised 706 findings: 183 high, 486 medium and 37 low; 452 of those items ended approved after fixes, 302 needed one verification round and 39 needed more than three, the longest thirteen.
  - At each item's last verification, 665 findings were verified fixed, 27 were still open, 8 were accepted as risk by an operator decision and 4 were disputed.
  - A verified finding must cite a later fix commit with a non-empty diff; a merge that leaves the reviewed tree unchanged doesn't count as a fix.
  - The relay stops for a person on a disputed finding, an accepted risk, a provider failure, any validation failure, or after three fix rounds; the Codex reviewer seat could reach loopback only, so it could run local tests but not the network.
- **Trade-off:** Commit-bound review re-runs after every small follow-up commit, which costs review time.
- **Sources:** [1](https://www.virtualelephant.com/articles/cross-model-code-review-ai-agents)
- **Linked challenges:** `pairs_with` `ch_reviewer_fresh_context_no_stake`: Reviewer from another maker.; `pairs_with` `ch_parallel_agent_semantic_conflicts`: Later changes can invalidate earlier checks.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.72.

### Reviewer approves when a needed check could not run (`ch_reviewer_not_run_is_not_pass`)
- **Symptom:** The reviewer writes passed, but schema validation, a browser test or a build never executed in its environment.
- **Fix:** Require the review to list checks run and not run, treat not run as insufficient evidence, and have reviewers state their limitations.
- **Concrete settings & micro-insights:**
  - Virtual Elephant: 292 of 1,853 reviews (16%) had no findings but would not approve, because a needed check couldn't run in the sandbox, such as Kubernetes schema validation that needs downloads or a site build whose browser wouldn't launch; they wrote 'not run'.
  - A verification of a lease fix said exactly what it hadn't proved: 'This is offline evidence, not a Kubernetes integration test.'
  - A reviewer can be wrong from a stale checkout: a high finding cited line numbers from an old commit where the producer lacked arguments it already sent on the current branch; the finding was recorded as disputed.
  - When a handoff claimed the operator accepted two findings but the reviewer could not read the referenced note, it marked them disputed rather than accepted.
- **Trade-off:** Blocking on every unrun check slows merges; scope required checks to the change.
- **Sources:** [1](https://www.virtualelephant.com/articles/cross-model-code-review-ai-agents)
- **Linked challenges:** `pairs_with` `ch_cross_model_review_commit_bound`: Same review protocol.; `pairs_with` `ch_godot_headless_ci_exit_zero`: A check that did not run can look like success.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.7.

### Review loop repeats rounds with the same reviewer or never stops (`ch_review_loop_fresh_reviewer_round_cap`)
- **Symptom:** Later review rounds repeat earlier comments, or fixes cycle without converging.
- **Fix:** Give each round a brand-new reviewer that reads the diff since the last check plus earlier findings, cap the loop (for example stop at round 3), and keep a misses list of bugs found later.
- **Concrete settings & micro-insights:**
  - Aleksandr Nariadchikov's agentic game development write-up: every round gets a new reviewer, because one resumed from an earlier round tends to recheck its own old findings; later rounds get a new reviewer that reads only the diff since the last check.
  - Round cap: if round 3 still fails, the loop stops and the human gets the question of approach instead of round 4.
  - Reviewers judge code and tech only, never design decisions; review reports are written to a file and posted by a script that checks the hosted copy byte for byte, so nobody paraphrases a verdict.
  - He refused to drop the second reviewer in round 1 because on one PR each reviewer found a blocker the other missed.
  - A bug found in the human's playtest after review goes on a misses list with the check that should have caught it.
- **Trade-off:** Fresh reviewers each round repeat some reading cost.
- **Sources:** [1](https://sashanaria.com/agentic-game-development)
- **Linked challenges:** `pairs_with` `ch_cross_model_review_commit_bound`: Round limits and finding tracking.; `pairs_with` `ch_reviewer_roles_judge_tech_not_design`: Reviewer scope.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.68.

### Large studio-style agent rosters add coordination cost without measured benefit (`ch_agent_studio_role_roster_overhead`)
- **Symptom:** A project loads dozens of role agents, and work slows in handoffs and queues.
- **Fix:** Start with a few roles tied to real handoffs (plan, build, test, review), measure where time goes before adding agents, and add a role only when a repeated handoff needs it.
- **Concrete settings & micro-insights:**
  - Claude Code Game Studios roster (MIT): 3 leadership agents, 8 department leads, 23 specialists and engine-specific leads and sub-specialists for Unreal, Unity and Godot.
  - The Menon Lab counted 48 agent definitions, 37 slash commands, 8 hooks, 11 path-scoped rules and 29 templates, and 247 forks out of 1,978 stars; it describes model tiers per role as cost routing, not a measured outcome.
  - Nariadchikov measured: 16 minutes per full render with only one Godot running at a time; 45-66% of an author's time went to Godot, build and verify runs, and queueing with reviewers; 3-5 hours per item from brief to merge when nothing waited on him; one playtest of his held up three stacked PRs.
  - Rene Fengler: the role system required adaptation between projects, and additional roles were expected to consume more tokens per feature, a trade-off documented but not measured.
- **Trade-off:** Too few roles mixes concerns in one context; too many adds relay loss and token cost.
- **Sources:** [1](https://raw.githubusercontent.com/Donchitos/Claude-Code-Game-Studios/HEAD/.claude/docs/agent-roster.md) [2](https://themenonlab.blog/blog/claude-code-game-studios-48-agents-model-tiers-org-chart) [3](https://sashanaria.com/agentic-game-development) [4](https://renefengler.dev/blog/ai-agent-teams-godot-margin-call/)
- **Linked challenges:** `pairs_with` `ch_multiagent_research_orchestration`: Orchestration overhead and over-spawning.; `pairs_with` `ch_agent_parallel_subagents_file_ownership`: Parallel sessions need file ownership.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.62.

### One long agent conversation does design, art, balance and QA and produces muddled results (`ch_agent_roles_skills_two_hats`)
- **Symptom:** A single conversation mixes code, art direction, balance and QA, and the same agent declares its own work good.
- **Fix:** Define each role as a written job description with what it owns, reads, may use and must hand back; run review in a fresh review mode; let QA play in a real browser and UX play as a new player.
- **Concrete settings & micro-insights:**
  - K3 Games Studio (Kelvin Biffi): asking one long conversation to do everything produced mush; each role became a skill that says what the role owns, which files it reads, which tools it may use and what it has to hand back.
  - Two hats rule: whoever creates does not approve their own work; each creative skill has a create mode and a review mode, and the review re-derives everything from the design document.
  - game-qa plays the game through a real browser and reports bugs with steps and screenshots; game-ux plays it as a brand new player; game-balance proves numbers with a headless simulator that plays thousands of runs.
  - A game moves to done only when quality gates pass, for example no open blockers from QA and a minimum UX score; publishing needs the human's explicit approval.
- **Trade-off:** Role skills add setup and handoff files; for tiny changes a single agent is cheaper.
- **Sources:** [1](https://k3gamesstudio.com/blog/how-the-studio-works/)
- **Linked challenges:** `pairs_with` `ch_reviewer_fresh_context_no_stake`: Review mode with fresh eyes.; `pairs_with` `ch_agent_studio_role_roster_overhead`: Role count versus overhead.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.6.

### Specialist agent team reports success from tests that never ran or measured the wrong thing (`ch_agent_team_director_gates_fact_checker`)
- **Symptom:** The team shows a green test report, but tests were skipped or checks measured the wrong thing.
- **Fix:** Have the director own integration and commits, keep subagents from committing, escalate to a human after repeated QA rejection, and check what a passing check actually ran.
- **Concrete settings & micro-insights:**
  - Rene Fengler's Godot 4.7 trading roguelite: one coordinating main agent and nine specialist subagents (product owner, game designer, developer, copywriter, test writer, QA tester, balancing analyst, decision recorder, Godot fact checker); as of December 9, 2026 the project recorded 713 tests and 51 decision records.
  - Subagents neither spawn more subagents nor create commits; the director owns integration. Small fixes go developer then QA; if QA still rejects after two rounds, a person gets involved.
  - The test framework could exit successfully when it hadn't executed any tests; the project's wrapper now treats a missing test summary as failure. Broken test files can be skipped while the framework still reports passing, and a dedicated detection check remained outstanding.
  - Layout checks measured text using the wrong font and reported that it fit even though the in-game window already scrolled.
  - The Godot fact checker verifies engine assumptions with the installed engine version, small experiments and official sources, because the editor and exported web build differed (an empty text field type in the browser, runtime audio buses interfering with muting).
  - Parallel feature branches were given separate decision-number ranges, yet some index entries were missing and shared files remained conflict points.
- **Trade-off:** More roles and records add overhead; the author says total human effort and cost were not measured.
- **Sources:** [1](https://renefengler.dev/blog/ai-agent-teams-godot-margin-call/)
- **Linked challenges:** `pairs_with` `ch_godot_headless_ci_exit_zero`: Passing results that did not run checks.; `pairs_with` `ch_agent_long_project_memory_files`: Decision records as durable memory.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.7.

### Reviewer agents overrule design decisions or the human loses track of who decided what (`ch_reviewer_roles_judge_tech_not_design`)
- **Symptom:** A reviewer flags a deliberate design choice as a bug, or an agent claims the human decided something that was only proposed.
- **Fix:** Write down who decides what; record each decision with the human's words, date and channel, and treat anything without a quote as a proposal; restrict reviewers to technical findings.
- **Concrete settings & micro-insights:**
  - Nariadchikov: only he decides how the game plays, every name, number and word a player sees, look, scope and order, and merges; agents handle code structure, tests, CI, review process and fixes that change nothing a player sees.
  - Every decision is written down with his words quoted, the date and the channel; without a quote it is a proposal, whoever wrote it.
  - Reviewers judge code and tech only: correctness, tests, gates and security, never the design or his decisions.
  - Seven check layers end with his own playtest: rule tests, preview equals outcome, headless smoke, rendered review, readability bar, bots, and his playtest; machines prove the wiring, he judges the feel.
  - A bot once read its own picks to him as another agent's, so every proposal now names its author.
- **Trade-off:** Human design review is the throughput limit when many PRs wait on one playtest.
- **Sources:** [1](https://sashanaria.com/agentic-game-development)
- **Linked challenges:** `pairs_with` `ch_agent_long_project_memory_files`: Recorded decisions prevent reopening.; `pairs_with` `ch_review_loop_fresh_reviewer_round_cap`: Review loop rules.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.66.

### Roblox Studio MCP build run hands one agent every studio role and trusts its own checks (`ch_roblox_studio_mcp_role_seats_workflow`)
- **Symptom:** An agent builds a Roblox game through Studio MCP, reports it tested, and the creator cannot tell which checks actually ran.
- **Fix:** Give the agent one seat at a time from a one-page design file, save a version before big requests, check on-screen results yourself, and treat automated playtest reports as leads.
- **Concrete settings & micro-insights:**
  - Studio MCP docs list a subagent tool with types explore and playtest; playtest runs gameplay scenarios and verifies outcomes.
  - screen_capture returns the Studio viewport and during a playtest can record video for motion and timing; screenshots remain the default because they're much cheaper.
  - save_place never publishes, so a saved version is not visible to players until publishing.
  - A bookmarked workflow article describes one seat at a time, a private publish before every big request, and checking on-screen results because the agent's Play screenshots may not work; its author ran part of the flow once on one Mac in 69 minutes and $11.36 at API list prices, and says the game earned nothing.
  - The article's claims that the Playtest Agent can report false passes, has a daily cap and does not cover multiplayer, leaderboards or data stores remain leads for the Roblox Studio MCP lane to confirm against Roblox docs.
- **Trade-off:** Seat-by-seat work is slower than one large request but keeps each step reviewable.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/studio/mcp.md) [2](https://x.com/0xKense1/status/2116639754598903932)
- **Linked challenges:** `pairs_with` `ch_roblox_studio_mcp_agent_write_safety`: Write safety for Studio MCP agents.; `pairs_with` `ch_agent_playtest_structured_state`: Playtest subagent reliability.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.6.

### Knowledge lookup misses the right challenge node when the query lacks the code's identifiers (`ch_retrieval_lexical_vs_dense_code_queries`)
- **Symptom:** A symptom query like 'player falls through floor' misses a node titled with engine identifiers, or embedding search returns loosely related nodes.
- **Fix:** Keep a fair lexical index (BM25 or FTS) alongside embeddings, fuse both, and expand symptom queries with likely engine identifiers before lexical search.
- **Concrete settings & micro-insights:**
  - arXiv 2611.20455 (Repo-Premium, 91 repositories, pull requests from 2022 to 2026) traces dense retrieval's advantage to evaluation choices that favor it, such as splitting files into chunks for BM25 and counting edited tests as relevant, and to queries that lack the code's rare identifiers.
  - Expanding the query with LLM-written identifiers (generate-then-grep) helps BM25 far more than dense retrieval, letting it match dense retrieval in every Python pool, even on pull requests opened after the LLM was released.
  - No method the authors tried predicts which retriever will win on a given query; their guidelines are to measure dense gains against a fair lexical baseline, fuse dense retrieval with BM25, and add the code's words to queries that lack them.
  - For a game-dev challenge index, symptom phrasing rarely contains identifiers such as CharacterBody2D or task.wait, so identifier expansion or tags on nodes can close that gap.
- **Trade-off:** Hybrid retrieval and query expansion add indexing and latency cost over a single lexical index.
- **Sources:** [1](https://arxiv.org/abs/2611.20455)
- **Linked challenges:** `pairs_with` `ch_agent_long_project_memory_files`: Retrieving exact lines from saved records.; `pairs_with` `sub_d17_prn`: Knowledge retrieval routing.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.66.

### Keyword search scores zero on code-style names because identifiers are not split (`ch_retrieval_code_identifier_tokenization`)
- **Symptom:** A search for 'factors' or 'wait' misses nodes or tools whose names are compound identifiers.
- **Fix:** Tokenize identifiers into parts and keep the compound; index full descriptions rather than trimmed ones.
- **Concrete settings & micro-insights:**
  - Towards Data Science tool-retrieval test: if text is split on spaces, get_factors stays one word and no plain-English question contains it, so the tool scores zero, which looks like a bad result rather than a bug; the fix splits on underscores and capital letters and keeps the original.
  - On the full pile of 3,794 tools, BM25, BGE-large, Qwen3-Embedding-8B and BGE plus reranker landed between 0.481 and 0.494 nDCG@10, treated as ties over 200 questions.
  - BM25 built its index in 9 ms and answered in 0.47 ms per question on CPU; BGE-large took 19 ms and Qwen3-8B 192 ms per question.
  - Full tool documentation beat trimmed descriptions in every row by about 0.02 to 0.04 nDCG; BM25 on full documentation reached 0.533 on the full pile.
  - Even the best setup got every needed tool into the top ten only 65% of the time on the full pile.
- **Trade-off:** Splitting identifiers increases index size and can add false matches on common word parts.
- **Sources:** [1](https://towardsdatascience.com/keyword-search-tied-an-8b-embedding-model-at-picking-agent-tools/)
- **Linked challenges:** `pairs_with` `ch_retrieval_lexical_vs_dense_code_queries`: Lexical retrieval quality depends on tokenization.; `pairs_with` `ch_mcp_tool_surface_budget`: Large tool lists motivate retrieval.
- **Evidence prior:** single practitioner report, validity 0.74, novelty 0.6.

### Retrieval quality drops as the knowledge base or tool list grows (`ch_retrieval_corpus_growth_degrades_ranking`)
- **Symptom:** Lookups that worked on a small index return worse top results after many nodes or tools are added.
- **Fix:** Track ranking quality as the corpus grows, keep descriptions rich, and evaluate rerankers on order, not only recall.
- **Concrete settings & micro-insights:**
  - Towards Data Science: going from 1,000 to 3,794 tools cost BGE-large 0.118, BM25 0.128, the reranker 0.139 and Qwen3-8B 0.151 nDCG@10, and none of the lines levelled off; roughly 0.04 nDCG per extra thousand tools.
  - Qwen3-8B started on top and fell furthest, so being 24 times bigger did not help it ignore extra junk.
  - The reranker got the right tool into the top ten more often (Recall@10 from 0.742 to 0.798 at 1,000 tools) but had lower nDCG on four of five piles because it ordered them worse.
  - Putting every tool in the prompt: at 1,000 tools the prompt was 53,160 tokens and a local Gemma 3 12B took 215 seconds to read it.
- **Trade-off:** Sharding or filtering by domain can offset growth but risks hiding cross-domain matches.
- **Sources:** [1](https://towardsdatascience.com/keyword-search-tied-an-8b-embedding-model-at-picking-agent-tools/)
- **Linked challenges:** `pairs_with` `ch_retrieval_code_identifier_tokenization`: Same tool-retrieval experiment.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.62.

### Agent memory retrieves an outdated engine fact alongside the current one (`ch_memory_stale_fact_supersession`)
- **Symptom:** The agent cites an old API name or setting after the engine changed it, because both old and new notes are retrieved.
- **Fix:** Store facts with validity over time and retire the older value when a newer assertion contradicts the same subject and relation, instead of relying on similarity.
- **Concrete settings & micro-insights:**
  - arXiv 2606.26511: cosine similarity distinguishes a contradicted fact from a duplicated one with AUROC 0.59, near chance, because contradictions are often more embedding-similar to the original than rephrased duplicates.
  - MemStrata uses a deterministic (subject, relation, object) supersession rule in a bi-temporal ledger, with no similarity threshold and no LLM call.
  - Across six benchmarks with a local 7B model, it ties RAG on static knowledge and reaches 0.95-1.00 accuracy on evolving knowledge, where RAG reaches 0.20-0.47.
  - When required to answer, RAG serves superseded values 15-40% of the time; MemStrata drives this to about 0%, at about 2.1 s retrieval latency versus about 16-18 s for LLM-reranking baselines.
- **Trade-off:** Supersession needs consistent subject and relation keys; inconsistent naming leaves stale facts active.
- **Sources:** [1](https://arxiv.org/abs/2606.26511)
- **Linked challenges:** `pairs_with` `ch_agent_long_project_memory_files`: Continuity files can also hold stale decisions.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.74.

### Agent memory creates duplicate nodes for the same engine, tool or concept (`ch_memory_duplicate_entity_resolution`)
- **Symptom:** Lookups return partial information because related notes hang off separate duplicate entries.
- **Fix:** Normalize names into blocking keys, gather a small candidate set, score with name, identifier, type and neighbor overlap, and merge only above a threshold with provenance kept.
- **Concrete settings & micro-insights:**
  - HelixDB guide: prompting the LLM to check for duplicates before writing won't fix duplicates; use a deterministic entity resolution pipeline.
  - Pairwise comparison is O(n^2): 50,000 entities means over 1.2 billion comparisons; blocking keeps the candidate list under 50 records per incoming entity.
  - Blocking uses type filters, normalized names with sorted tokens, and exact BM25 queries for high-entropy identifiers.
  - Embedding a bare name creates false matches; embed the name plus context, and never merge on vector similarity alone.
- **Trade-off:** Aggressive merging can fuse distinct concepts; keep a review band between merge and keep-separate.
- **Sources:** [1](https://www.helix-db.com/content/guides/deduplicate-entities-in-an-agent-memory-knowledge-graph)
- **Linked challenges:** `pairs_with` `ch_memory_derived_cleanup_receipts`: Merges are derived artifacts that must be revisited on retraction.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.58.

### Retracting a source leaves merged or summarized memory built on it (`ch_memory_derived_cleanup_receipts`)
- **Symptom:** A source is corrected or removed, yet summaries and merged nodes still repeat it.
- **Fix:** Record source evidence per derived artifact at creation, keep one receipt per summary sentence, and audit receipts by re-derivation.
- **Concrete settings & micro-insights:**
  - arXiv 2610.17719: deployed pipelines delete only directly extracted facts; on its corpus that reduces contaminated queries from 32.2% to 28.0% under a real retraction and changes nothing under predicate revocation.
  - Two builds of the same 300-document corpus differ in 29,475 artifacts, five times the 6,248 that removing the 61 retracted documents changes, so rebuilding is no repair for a sampling constructor.
  - Merge receipts agreed with re-derivation 68% and 85% of the time; summary receipts stored as one flat list were wrong about two thirds of the time, almost always by keeping dead content; one receipt per sentence was 100% and 88% faithful and kept 33 of 35 touched summaries.
  - Distrusting the summary layer cuts contaminated queries to 0.4% and 0.8% at 99.8 to 100% of the recall of a perfect maintainer.
- **Trade-off:** Receipts add storage and bookkeeping to every write.
- **Sources:** [1](https://arxiv.org/abs/2610.17719)
- **Linked challenges:** `pairs_with` `ch_memory_stale_fact_supersession`: Stale and retracted knowledge both need maintenance.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.76.

### Graph memory extraction loses exact wording, and pruning can remove useful nodes (`ch_memory_graph_pruning_recall`)
- **Symptom:** The agent cannot recall an exact earlier message, error string or decision wording from graph memory.
- **Fix:** Keep raw records alongside extracted graphs for exact recall, and prune by a measured score while checking recall on exact-wording questions.
- **Concrete settings & micro-insights:**
  - arXiv 2608.28978 on LongMemEval: the graph did not outperform a flat vector baseline at five retrieval roots; token F1 0.417 against 0.468, paired bootstrap difference -0.050 (95% CI [-0.085, -0.016]).
  - The gap is widest on questions recalling a specific prior assistant turn, where judged correctness falls from 0.911 to 0.607.
  - Applied once to a persistent 27,021-node graph, pruning by recency, access frequency, degree centrality and age removed 9.8% of nodes and 9.5% of stored bytes; token F1 unchanged (+0.001) and judged correctness fell 1.6 points.
  - The authors note a single small extractor on one benchmark, so results characterize this pipeline rather than graph memory in general.
- **Trade-off:** Keeping raw records costs storage; extracting graphs helps relational queries but can lose wording.
- **Sources:** [1](https://arxiv.org/abs/2608.28978)
- **Linked challenges:** `pairs_with` `ch_agent_long_project_memory_files`: Exact strings are often lost in summaries.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.66.

### More agent compute on one procedural 3D asset buys less visible detail per dollar (`ch_ai_3d_compute_budget_diminishing_returns`)
- **Symptom:** An agent keeps refining a code-generated 3D asset while time and token cost climb faster than visible improvement.
- **Fix:** Record cost and time per refinement step, compare versions at the size players will see, and stop or switch to human cleanup when the next step adds detail nobody sees.
- **Concrete settings & micro-insights:**
  - astra-hand REFERENCE.md (MIT): six versions, each developed from the previous one; added cost and time per version were $9.95 in 0:47:20, $19.94 in 1:47:23, $39.90 in 3:41:18, $68.26 in 6:21:26, $149.82 in 14:33:10 and $212.05 in 25:37:19, with running totals rounded to $10, $30, $70, $140, $290 and $500.
  - All six versions took 52 h 47 min 55 s and 833,949,574 tokens, including 832,696,533 input tokens; the code was developed on a Codex subscription and priced at $8 per million uncached input, $0.40 per million cached input and $40 per million output tokens, total estimate $499.92.
  - Version 6 alone took about 48.5% of total development time (25:37:19 of 52:47:55) and about 42% of the estimated cost.
  - The README says labels show cumulative API-equivalent cost rounded to the nearest $10, and the final hand has visible tendons, veins and cuticles.
  - Replies to the post question whether the curve repeats on other objects, say fingers look oddly shaped even at the top tier, and note the spend is API-equivalent rather than money actually spent.
- **Trade-off:** Higher budgets can add close-up detail that matters for hero renders but not for small in-game assets.
- **Sources:** [1](https://raw.githubusercontent.com/petergpt/astra-hand/main/REFERENCE.md) [2](https://raw.githubusercontent.com/petergpt/astra-hand/main/README.md) [3](https://x.com/petergostev/status/2137330455955337246)
- **Linked challenges:** `pairs_with` `ch_ai_3d_character_modular_retopo`: Generated 3D assets still need cleanup and review.; `pairs_with` `ch_ai_3d_review_cycle_cost_driver`: Review cycles drive token cost.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.76.

### Procedural 3D generation cost is dominated by render-review cycles (`ch_ai_3d_review_cycle_cost_driver`)
- **Symptom:** Generating one code-built 3D prop consumes far more tokens than expected.
- **Fix:** Write a detailed spec and detail inventory before code generation, gate codegen on spec completeness, and limit review cycles.
- **Concrete settings & micro-insights:**
  - img2threejs TOKEN_COST.md (Apache-2.0) gives engineering estimates, not a measured benchmark: deterministic scripts about 2k-5k tokens, spec and assessment about 15k-25k, writing the Three.js factory about 20k-45k, and the render-review loop of 5-8 cycles about 30k-70k, for about 80k-180k per object.
  - One render-review cycle is estimated at about 5k-12k tokens, mostly vision inspection of a comparison sheet and writing the review.
  - Characters are estimated at about 150k-350k tokens because of more review cycles plus landmark and projection checks.
  - The doc says each avoided bad render saves roughly one full cycle (about 10k-20k tokens), and the biggest lever is review-cycle count.
  - 3DCodeBench (arXiv 2606.01057) reports failures mostly arise from API mismatches, successful renders still suffer from disconnected or floating components, and test-time scaling such as higher thinking budgets and multi-turn refinement improves performance overall.
- **Trade-off:** Fewer review cycles save tokens but can leave floating or mismatched parts.
- **Sources:** [1](https://raw.githubusercontent.com/img2threejs/img2threejs/main/docs/TOKEN_COST.md) [2](https://arxiv.org/abs/2606.01057)
- **Linked challenges:** `pairs_with` `ch_ai_3d_compute_budget_diminishing_returns`: Cost per refinement step.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.64.

### X listicle and roundup posts hide most of their list in note text or images (`ch_listicle_discovery_pointer_protocol`)
- **Symptom:** A 'top repos' post shows a truncated list, and useful repos are missed or adopted without checks.
- **Fix:** Fetch the post by id, read note text and attached images, resolve every repo, mark duplicates, read LICENSE and README from raw hosts without cloning or running anything, and keep distinct items with caveats.
- **Concrete settings & micro-insights:**
  - Example post by sarthakforges listing 10 open-source GitHub repos: the full list sat in note text and an image; it was not present in 593 timeline posts, 700 likes or 98 bookmarks, so it was fetched directly by id.
  - Of the 10, four were absent from the knowledge base: Effekseer (MIT), Voxel Tools (MIT), ozz-animation (MIT) and FastNoise2 (MIT); the other six were duplicates already covered.
  - Security notes from raw files: Voxel Tools is a C++ module or GDExtension built from source or CI builds, so review build scripts; FastNoise2 publishes prebuilt Node Editor binaries on Releases, so prefer building from source; Effekseer plugins should be audited before use.
  - The X API home timeline is the reverse-chronological Following feed, not the algorithmic For You feed; six timeline pages covered about 58 minutes, so likes and bookmarks are the better proxy for what the owner was shown.
- **Trade-off:** Expanding every listicle costs lookups; prioritize posts the owner liked or bookmarked.
- **Sources:** [1](https://x.com/sarthakforges/status/2137446703406223535) [2](https://raw.githubusercontent.com/effekseer/Effekseer/HEAD/LICENSE) [3](https://raw.githubusercontent.com/Zylann/godot_voxel/HEAD/LICENSE.md) [4](https://raw.githubusercontent.com/guillaumeblanc/ozz-animation/HEAD/LICENSE.md) [5](https://raw.githubusercontent.com/Auburn/FastNoise2/HEAD/LICENSE)
- **Linked challenges:** `pairs_with` `ch_multiagent_research_orchestration`: Discovery sweeps feed the research backlog.; `pairs_with` `ref_discovery_search_strategy`: Discovery search strategy.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.7.

### Agent skills, rules and MCP servers from roundups may be compromised or unlicensed (`ch_agent_skill_registry_supply_chain`)
- **Symptom:** A recommended skill or MCP server changes agent behavior, installs packages, or has no license.
- **Fix:** Allowlist sources, read instruction and config files as text, reject items without a verifiable license, offer items whose verified license has conditions with informed choice (playbooks/informed-license-choice.md), and keep enforcement in host permissions rather than in skill text.
- **Concrete settings & micro-insights:**
  - roblox-dev-skill agent-safety: a skill is documentation and cannot enforce anything; enforcement comes from the host's permission system and Studio's MCP Permissions.
  - Rule repos audited in this pass (scoyoc5 Godot and Unity rules, MIT) contained only markdown rules and plugin metadata in the files read; no install hooks were present in those files.
  - Roblox Studio MCP docs warn that connected clients can read and modify content in any place the user can open.
- **Trade-off:** Manual audits slow adoption of useful community skills.
- **Sources:** [1](https://raw.githubusercontent.com/MSayib/roblox-dev-skill/HEAD/references/agent-safety.md) [2](https://raw.githubusercontent.com/scoyoc5/godot-ai-agent-rules/HEAD/AGENTS.md) [3](https://raw.githubusercontent.com/scoyoc5/unity-ai-agent-rules/HEAD/README.md) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/studio/mcp.md)
- **Linked challenges:** `requires` `ch_agent_instruction_file_poisoning`: Instruction files can carry planted instructions.; `requires` `ch_mcp_tool_description_poisoning`: MCP tool descriptions can carry hidden instructions.; `pairs_with` `ch_listicle_discovery_pointer_protocol`: Roundups are a common source of skills and MCP servers.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.6.

### Wave 5 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Godot: --check-only catches most Godot 3 syntax, but scene.instance(), change_scene(), Tween.new() and TileMap set_cellv()/world_to_map() fail only at runtime; a headless run can print SCRIPT ERROR and exit 0.
- Godot 4.7.2 runtime traps in AI code: monitoring = false inside body_entered needs set_deferred; @export setters touching children need is_node_ready().
- Unity: read ProjectVersion.txt and manifest.json first; Unity 6 uses linearVelocity/linearDamping; use == null, not ?., on UnityEngine.Object; check Active Input Handling before writing input code.
- Roblox: legacy wait/spawn/delay have a minimum of 29 ms and throttle; task.wait does not throttle. Check script type, location and RunContext when AI client code does nothing.
- Roblox Studio MCP: resolve studio_id before writes, prefer multi_edit, do not rely on undo, and confirm before DataStore, upload or Open Cloud writes.
- Reviewers: fresh session, report only, separate fixer, allowed to run tests; bind approval to a commit; treat not-run checks as insufficient evidence; re-rank severity for checks that pass falsely.
- Roles: start small, measure bottlenecks (engine slot, human playtest), keep design authority with the creator.
- Retrieval: split identifiers for BM25, index full text, expand symptom queries with engine identifiers, fuse lexical and dense.
- Memory: supersede stale facts by subject and relation, dedupe deterministically, keep per-claim provenance, keep raw records for exact wording.
- Code 3D budget: track cost and time per refinement; the last hand version took 25:37:19 and $212.05 of $499.92 API-equivalent.
- Listicles: expand note text and images, dedupe, audit each repo's license and security from raw files.

### Wave 7 challenge nodes (4)

Merged from the Wave 7 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Saving a scene writes a class object into an exported variable and the scene can no longer be parsed (`fm_godot_scene_saved_class_object_in_export`)
- **Symptom:** The scene will not open, and the item that used it fails to appear.
- **Failure class:** script_errors
- **Root cause:** The editor serializes whatever value an exported property holds. A class object is not a valid saved resource, so the next load cannot parse the scene.
- **Fix:** Type the export instead of assigning the class as a default, for example export a Texture2D variable rather than assigning Texture. Repair an already broken scene by removing the line that stores the GDScriptNativeClass value, then reload the project.
- **Signals:** Class 'GDScriptNativeClass' isn't exposed; Parse Error: Parse error.; Error while parsing file
- **Versions:** Reported on Godot 4.6.1.
- **Self-check (static):** Scan scripts for exported variables whose default is a class name such as Texture. Scan scene files for GDScriptNativeClass. Load each scene headless and scan for Parse Error. Pass when: No scene file contains GDScriptNativeClass, and every scene loads without a parse error.
- **Concrete settings & micro-insights:**
  - Godot forum, solved, 4.6.1: the scene failed to parse after an inspector change. The log included: Class 'GDScriptNativeClass' isn't exposed, and Parse Error on the scene file.
  - Accepted fix: do not use the class Texture as a default value; type hint the variable. To repair, delete the line that assigns the GDScriptNativeClass object.
  - If corruption returns, another script may still assign a class object to an export, or the editor may still be using the old script until reload.
- **Trade-off:** Text repair is fast, but it must be repeated if the script still writes the bad value on the next save.
- **Sources:** [1](https://forum.godotengine.org/t/my-scene-keeps-getting-corrupted-and-unable-to-parse/141337.json)
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.74.

### A scene is reported corrupt with node count 0, while loading it with load still works (`fm_godot_preload_reports_scene_node_count_zero`)
- **Symptom:** The editor says the scene is broken, but the file still contains its nodes.
- **Failure class:** script_errors
- **Root cause:** A load path can report a scene as empty or corrupt even when the file still has nodes. The failure follows the preload path rather than the file contents.
- **Fix:** Open the scene file and confirm the nodes are present. If the failure is tied to preload, use load for that scene, or upgrade past the affected 4.2 builds. Reload the project after the change. Do not delete the scene until the file has been inspected.
- **Signals:** node count is 0; Make sure the PackedScene resource is valid; Failed to instantiate scene state
- **Versions:** Reported on Godot 4.2.1 and 4.2.2. One solved thread said a 4.3 development build fixed the false dependency error.
- **Self-check (log):** Open or instantiate the scene and scan for node count is 0. If the scene file still lists nodes, compare preload and load, and record the engine version. Pass when: The scene instantiates and the node count is not reported as 0.
- **Concrete settings & micro-insights:**
  - Godot forum, solved, 4.2.2: scenes alternated between corrupted across restarts. The accepted reply said preload caused it and switching to load stopped it; the project had to be reloaded.
  - Godot forum, solved, 4.2.1: room scenes reported node count 0. The accepted fix was changing preload to load.
  - Godot forum, 4.2.2: the scene could be instantiated from the FileSystem dock, while preload instantiate failed and can_instantiate returned false. Changing preload to load worked.
  - Godot forum, 4.2.1: a missing-dependency message and node count 0 went away after switching to a 4.3 development build.
  - Another reply said node count 0 can also mean an exported node reference points at a deleted node.
- **Trade-off:** load defers loading until runtime, unlike preload which loads at parse time.
- **Sources:** [1](https://forum.godotengine.org/t/godot-keeps-switching-between-two-scenes-being-corrupted/76175.json) [2](https://forum.godotengine.org/t/room-scenes-keep-getting-corrupted-node-count-is-0-error/77282.json) [3](https://forum.godotengine.org/t/failed-to-instantiate-scene-state-of-snake-body-tscn-node-count-is-0-make-sure-the-packedscene-resource-is-valid/70264.json) [4](https://forum.godotengine.org/t/godot-falsely-mislabels-dependency-issue-and-scene-corrupts/51105.json)
- **Linked challenges:** `same_root_cause` `fm_godot_scene_saved_class_object_in_export`: Both present as a corrupt scene, but one is a bad serialized value and one is a load-path failure.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.7.

### A hand-edited Unity scene or prefab loses internal links because a local file ID no longer matches (`fm_unity_yaml_local_fileid_must_stay_consistent`)
- **Symptom:** After a file edit or merge, a prefab or scene loses references between its own objects.
- **Failure class:** script_errors
- **Root cause:** Serialized scenes link objects by local identifiers. If an identifier changes without updating references, the link breaks without a script error at edit time.
- **Fix:** When editing Unity YAML, keep each object's file ID and every reference to it consistent. Do not renumber IDs casually. Prefer editor operations for structural changes, and reimport and check for missing references afterwards.
- **Signals:** fileID; Missing
- **Self-check (static):** Parse scene and prefab YAML. Collect declared file IDs and referenced local file IDs. Flag references whose local file ID is not declared in the same file. Pass when: Every local file ID reference resolves to an object in the same file.
- **Concrete settings & micro-insights:**
  - Unity YAML article: each object in a YAML file has a file ID unique within that file, used to resolve references between objects in the file, such as a GameObject and its components.
  - Animation curves identify targets by hierarchy path strings, so renaming an animated object can detach the curve even when file IDs are untouched.
- **Trade-off:** Text edits can fix many references at once, but one changed file ID can break every internal link to that object.
- **Sources:** [1](https://unity.com/blog/engine-platform/understanding-unitys-serialization-language-yaml)
- **Linked challenges:** `pairs_with` `ch_unity_serialized_asset_agent_context`: Agents editing serialized assets need the GUID and file ID links, and those files can carry hidden instructions.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.58.

### A headless Unity run looks successful because batch mode hides logs and a failed build still exits 0 (`fm_unity_batchmode_hides_logs_and_failed_build_exit`)
- **Symptom:** The automatic check said the build succeeded, but the game was not built.
- **Failure class:** script_errors
- **Root cause:** The process exit code and the console are not a complete record of a headless editor run. Failures can be reported only in a log file or a build report.
- **Fix:** Run batch mode with -logFile, using - to write to the console where supported. After BuildPipeline.BuildPlayer, check report.summary.result and call EditorApplication.Exit with a non-zero code, or throw, when the build failed. Do not treat exit code 0 as proof.
- **Signals:** exit code 0; -batchmode; -logFile; BuildReport
  - Variant (godot, Measured on 4.4.1, 4.5.2, 4.6.3 and 4.7.2.): Godot headless runs can also exit 0 after script or import failures. Judge the log and an expected success marker, not the exit code. Import before checks.
- **Self-check (log):** Run Unity with -batchmode and -logFile pointing at a file. Read that log for compiler errors and exceptions, and require the build method to record report.summary.result. Fail the check if the log is missing. Pass when: The log exists, contains no compile errors, and the build report result is success.
- **Concrete settings & micro-insights:**
  - Unity command line manual: -batchmode turns output logs off. Use -logFile to create the log. On Windows, -logFile - sends output to stdout, which by default is not the console.
  - The same manual: -quit can hide error messages, but they still appear in the Editor.log file.
  - Unity Support, October 26, 2026: a failed BuildPipeline.BuildPlayer returns a failed BuildReport and the method continues. If it neither calls EditorApplication.Exit nor throws, -quit exits with code 0.
  - Unity exits with code 1 on its own for an exception in the executed script, or for compiler errors.
  - A practitioner automation note matches compile errors in the log, and treats a crash on exit after a successful batchmode quit separately. Its watchdog killed Unity if the log was silent for 15 seconds. That timing is that author's choice, not an engine limit.
- **Trade-off:** Log scanning catches failures the exit code misses, but it needs the log file to have been written.
- **Sources:** [1](https://docs.unity3d.com/2022.3/Documentation/Manual/EditorCommandLineArguments.html) [2](https://support.unity.com/hc/en-us/articles/211195263-Why-doesn-t-a-failed-BuildPipeline-BuildPlayer-return-an-error-code-in-the-command-line) [3](https://partiallydisassembled.net/posts/unity-headless-script.html)
- **Linked challenges:** `same_root_cause` `ch_godot_headless_ci_exit_zero`: Same principle: exit code 0 does not prove the headless run succeeded.; `same_root_cause` `ch_godot_test_framework_cli_traps`: A test runner can exit 0 when no test ran.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### Wave 8 challenge nodes (5)

Merged from the Wave 8 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A button changes a value on the player's screen, but the server and other players never see it (`fm_client_writes_shared_state_locally`)
- **Symptom:** I press the button and my stage or score changes on my screen, but it resets or other players don't see it.
- **Failure class:** script_errors
- **Root cause:** In a client-server engine, writes made on the client to replicated state stay local. Shared state must be changed by the server.
- **Fix:** Let the client ask, and let the server change shared state. Fire a RemoteEvent from the LocalScript, and change leaderstats or other shared values in a server Script that validates the request.
- **Signals:** Leaderstats broken when changed by local script; local scripts only work for the client and not the server
- **Self-check (runtime):** In a local server playtest with one player, press each UI control that changes progress, then compare the value in the server view and the client view. Pass when: Server and client show the same value after each control is used.
- **Concrete settings & micro-insights:**
  - Scripting Helpers archive, accepted, 2018: a GUI LocalScript increased the stage value only in the player's Studio window; the server window stayed at 0. The fix was a RemoteEvent to a server Script in ServerScriptService. Historical thread; filtering is always on in current Roblox.
- **Trade-off:** Server validation adds a round trip, but stops exploiters from setting their own values.
- **Sources:** [1](https://scriptinghelpers.org/questions/61461/leaderstats-broken-when-changed-by-local-script/)
- **Linked challenges:** `same_root_cause` `fm_roblox_module_state_not_shared_across_sides`: Both assume state changed on one side is seen on the other.; `same_root_cause` `ch_roblox_agent_client_code_wrong_container`: Agent placement mistakes put client and server logic on the wrong side.; `pairs_with` `fm_reward_granted_from_client_trusted_time_or_state`: Shared and reward state belongs on the server.; `pairs_with` `ch_server_authoritative_validation`: Validate the client request on the server before changing shared state.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.45.

### The server changes a replicated value but its own reaction to the change never runs (`fm_change_callback_skipped_on_authority_side`)
- **Symptom:** The health bar updates for other players, but the host or server logic does not react when health changes.
- **Failure class:** script_errors
- **Root cause:** A change notification tied to receiving a replicated update does not fire on the side that made the change, so local reactions are skipped there.
- **Fix:** In C++, call the RepNotify function yourself on the server after changing the value, or put the reaction in a shared function called from both the setter and the notify. Blueprints run RepNotify on the server.
- **Signals:** RepNotify; doesn't run on the server
- **Self-check (runtime):** On the server or listen-server host, change each RepNotify property and check that the reaction ran on the server as well as on clients. Pass when: The reaction runs on the server and on clients for every change.
- **Concrete settings & micro-insights:**
  - Unreal Directive, checked for UE 5.9: in C++ the RepNotify function doesn't run on the server, so you'll need to call it there yourself; in a Blueprint it will run on the server.
  - Same page: several notifies don't run in a fixed order; put values that belong together in one struct.
  - Same page: RPCs run before the property updates that arrive with them, so a value set in one can be overwritten.
- **Trade-off:** Calling the notify manually can run it twice if replication also triggers it on a listen server; guard against double reactions.
- **Sources:** [1](https://unrealdirective.com/resources/unreal-decoder/systems/replicated-property-vs-rpc/)
- **Linked challenges:** `same_root_cause` `fm_rpc_call_remote_skips_sender_state`: A notification or call tied to remote delivery skips the side that originated it.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.6.

### An automated playthrough reaches the expected screen while the game logs errors (`fm_test_passes_while_runtime_errors_logged`)
- **Symptom:** The test says the game works, but the console shows errors and something breaks later.
- **Failure class:** script_errors
- **Root cause:** A visible success condition can hold while errors occur in parts of the program the check does not observe. Verification must include runtime error output, not only the end screen.
- **Fix:** Collect console warnings and errors and uncaught page exceptions during the whole playthrough, and fail the run if any appear. Keep console and page-error collection separate, because an uncaught exception is not always printed as console.error, and a console.error is not always an uncaught exception.
- **Signals:** console.error; pageerror
- **Self-check (log):** Run the scripted playthrough with console and uncaught-exception listeners attached from before page load, then assert both lists are empty. Pass when: The playthrough reaches its goal and no console error, unexplained warning or uncaught exception was recorded.
- **Concrete settings & micro-insights:**
  - Qiita, React and TypeScript web RPG series: an E2E run can reach the town after character creation while React threw an exception or the console kept warning; the run should also require no console warnings or errors and no pageerror events.
  - Same article: listen to the Playwright console event for type error and warning, and to pageerror for uncaught exceptions, then assert both lists are empty at the end.
  - Same article: put the monitoring in shared E2E setup so individual tests cannot forget it; console.log is not treated as a failure.
- **Trade-off:** Failing on warnings can flag harmless third-party messages; keep an allowlist of explained warnings.
- **Sources:** [1](https://qiita.com/mild_bonobo5557/items/57647eb7b494f0458940)
- **Linked challenges:** `same_root_cause` `ch_agent_game_unplayed_done`: Both let an agent declare success without observing the running game fully.; `same_root_cause` `ch_godot_headless_ci_exit_zero`: Both trust a coarse pass signal while the log holds the failure.; `same_root_cause` `fm_ci_test_run_exit_status_not_propagated`: A nominal pass signal can hide failures recorded only in the logs.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.6.

### The agent's playtest says it clicked a button, but the click never landed (`fm_automated_action_reports_success_without_effect`)
- **Symptom:** The automated test says it pressed the button, but the game did not react.
- **Failure class:** script_errors
- **Root cause:** An action API reports that it ran, not that it had an effect. Without checking the resulting state or errors, a blocked or rejected action counts as success.
- **Fix:** After each automated action, check its effect: the target was enabled and not covered, and the expected state changed. Attach engine errors raised during a tool call to that call's result, and treat a call that produced errors as failed or suspect.
- **Signals:** click on a covered/disabled button reports success, never landed; returns normally
- **Self-check (runtime):** For each automated input in a playtest, record the target state before and after, and collect engine errors during the call. Mark the action failed if nothing changed or an error was raised. Pass when: Every automated action that reports success changed the expected state and raised no engine error.
- **Concrete settings & micro-insights:**
  - Beckett Godot MCP devlog thread, v1.10.0: a click on a covered or disabled button reported success but never landed; the fix refuses the click and names the blocker. ui_snapshot flags what covers each control.
  - Same thread, v1.11.0 (Godot 4.5+): Godot pushes many failures to the console and returns normally, so a tool could report success while the engine rejected the work; error echo attaches engine errors raised during a call to its response.
  - Same thread: injected events drive the action system and _input callbacks, not raw polling APIs such as Input.get_joy_axis, so a replay can miss polling-based controls.
- **Trade-off:** Effect checks add steps, but prevent false passes.
- **Sources:** [1](https://forum.godotengine.org/t/beckett-zero-sidecar-mcp-server-for-godot-4-2-the-ai-sees-and-optionally-playtests-your-game/141177.json)
- **Linked challenges:** `same_root_cause` `fm_roblox_playtest_agent_false_pass_coverage_caps`: Both accept a reported pass without independent evidence.; `same_root_cause` `fm_ui_blocked_by_noninteractive_overlay`: A covered button is the underlying UI cause.; `pairs_with` `fm_mcp_plugin_not_loaded_or_editor_modal_blocks_commands`: Confirm the effect of an automated editor action instead of trusting its response.; `pairs_with` `fm_mcp_command_routed_to_wrong_editor_instance`: A successful agent command may have no effect on the intended project.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.62.

### Changes made while testing in Play mode disappear when play stops (`fm_play_mode_scene_changes_discarded_on_exit`)
- **Symptom:** I changed things while testing, stopped, and all my changes were gone.
- **Failure class:** script_errors
- **Root cause:** Play mode runs on a temporary copy of the scene. Changes to scene objects in that copy are thrown away when play stops unless copied back.
- **Fix:** Before leaving Play mode, copy the changed component (Copy Component) and paste its values in Edit mode, or save the object as a prefab. Remember that ScriptableObject assets do keep changes made in Play mode, which can cause the opposite problem.
- **Signals:** changes you make are temporary; reset when you exit Play Mode
- **Self-check (runtime):** Record which scene objects changed during a playtest, stop play, and compare those objects with the recorded values. Pass when: Every intended play-mode change is present in Edit mode after stopping.
- **Concrete settings & micro-insights:**
  - Unity, huh, how: in Play Mode, any changes you make are temporary, and are reset when you exit Play Mode.
  - Same page: right-click a component header, Copy Component, exit Play Mode, and Paste Component Values; some properties can be copied individually.
  - Same page: ScriptableObject assets persist changes across Play Mode, so treat them as immutable data; creating a prefab from an object at runtime keeps its state.
  - Same page: a Play Mode tint colour makes it easier to notice you are editing in Play mode.
- **Trade-off:** Copying component by component is slow for many objects; a prefab captures a whole object but is crude.
- **Sources:** [1](https://unity.huh.how/play-mode/scene-changes)
- **Linked challenges:** `same_root_cause` `ch_roblox_playtest_edit_sync_loss`: Both lose edits made while a playtest is running.; `same_root_cause` `ch_unity_scriptableobject_progress_lost_in_build`: ScriptableObject changes persist in the editor, the opposite surprise.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.55.

### Wave 9 challenge nodes (3)

Merged from the Wave 9 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Two agents or people change the same Unity scene or prefab, and a plain text merge loses one side's work or leaves a file that opens broken (`fm_unity_scene_prefab_line_merge_drops_or_breaks_changes`)
- **Symptom:** After combining changes, things one helper added to my level disappeared, or the level won't open.
- **Failure class:** build_publish_toolchain
- **Root cause:** Structured asset files merged as plain text can combine lines into a result that parses but drops or mislinks objects from one side.
- **Fix:** Serialize assets as Force Text and use UnityYAMLMerge (Smart Merge) for .unity, .prefab and .meta files, or use exclusive checkout so two workers cannot edit the same scene at once. Reduce conflicts by splitting work into additive scenes and nested prefabs. After merging, open the scene and check that both sides' objects and references are present.
- **Signals:** merge conflict; broken merge in scene; semantically broken
- **Self-check (static):** Check that the project uses Force Text and that the merge tool for .unity and .prefab is UnityYAMLMerge, or that those files use exclusive locks. After any merge touching scenes or prefabs, open them in batch mode and compare object and reference counts from each side. Pass when: Scene and prefab merges use a structure-aware merge or locks, merged scenes open without errors, and objects changed on each side are present.
- **Concrete settings & micro-insights:**
  - Unity Support help centre: a plain-text merge of scenes and prefabs risks losing work because a line-based merge does not understand their structure; it can produce a file that is syntactically valid but semantically broken, or silently drop changes. UnityYAMLMerge merges them while understanding their structure, and needs text serialization (Force Text).
  - Unity Smart Merge manual: it is useful when two people change the same scene or prefab in parallel, on separate branches or when version control doesn't lock files on checkout. Teams that lock scene and prefab files with exclusive checkout don't need it for those files.
  - Same manual: by default UnityYAMLMerge doesn't merge other YAML files such as .asset, .mat or .controller; it hands them to a fallback merge tool unless --force is used.
- **Trade-off:** Exclusive checkout avoids conflicts but makes parallel agents wait for each other on shared scenes.
- **Sources:** [1](https://support.unity.com/hc/en-us/articles/207332543-What-are-the-solutions-to-scene-prefab-conflict-merging) [2](https://docs.unity3d.com/6000.6/Documentation/Manual/SmartMerge.html)
- **Linked challenges:** `pairs_with` `ch_parallel_agent_semantic_conflicts`: Clean text merges can still break meaning; scenes add structural breakage.; `pairs_with` `fm_unity_yaml_local_fileid_must_stay_consistent`: Broken internal file IDs are another way a merged scene loses links.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.64.

### Reverting a collaborative Roblox place to an earlier version is undone because collaborators still editing auto-save over it (`fm_roblox_revert_overwritten_by_collaborator_autosave`)
- **Symptom:** I restored an older version of my game, but the newer changes came back.
- **Failure class:** build_publish_toolchain
- **Root cause:** A restore writes an earlier version while other writers keep saving their current state, so a later automatic save replaces the restored version.
- **Fix:** Before reverting, make sure nobody else is editing the place; Roblox advises disabling collaboration for the revert. Afterwards, check that the restored version is still in place.
- **Signals:** overwrite the revert action
- **Self-check (runtime):** Before a revert, list active collaborators or check whether collaboration is enabled. After the revert, wait longer than the auto-save interval and compare the place contents with the restored version. Pass when: No other collaborator was editing during the revert, and the place still matches the restored version after the auto-save interval.
- **Concrete settings & micro-insights:**
  - Roblox collaboration docs: during a collaborative session, Studio automatically saves the project to the cloud every four minutes.
  - Same docs, error alert: when reverting changes, if anyone is currently editing the game in a collaborative session, their changes may still auto-save and overwrite the revert action; disable collaboration to ensure nobody else is editing.
- **Trade-off:** Disabling collaboration interrupts other editors, so coordinate the revert.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/collaboration.md)
- **Linked challenges:** `pairs_with` `ch_roblox_drafts_not_committed_before_publish`: Other collaboration traps where local or shared script state differs from what is published.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.57.

### One agent's change quietly alters parts of the running game that another agent or the creator owns, and a plain merge does not show it (`fm_parallel_agent_change_lands_outside_declared_scope`)
- **Symptom:** One helper's change also changed something another helper was working on, and nobody noticed until later.
- **Failure class:** build_publish_toolchain
- **Root cause:** Parallel edits can each be valid alone yet change behaviour outside their intended scope; landing must compare the replayed result against the declared scope, not only merge text.
- **Fix:** Have each agent work in its own copy and declare which parts its change may alter. Before landing, replay the recorded run on the copy beside the accepted game and land the change only if the game differs solely where the agent said it would; otherwise hold it and report the step, thing and value. When two copies touch the same field, show both and test them alone and together. Undo one landed change by its inverse while keeping later independent edits, and refuse if a later edit touched the same field.
- **Signals:** differs only where the agent said it would; parallel agent change outside scope
  - Variant (core): Engine-independent pattern: isolate each agent's edits in a copy, require a declared change list, replay a recorded run, and land only when the behavioural diff stays inside the declared list; undo a landing by inverse merge that refuses when later edits touched the same field.
- **Self-check (runtime):** For each agent change, record the declared parts, replay the recorded run before and after the change in isolation, and list every part that differs. Repeat with other pending changes applied. Pass when: Every differing part is in the declared list, both alone and together with other pending changes, or the change is held with the differing step, thing and value.
- **Concrete settings & micro-insights:**
  - Coldwave editor agents guide: each agent can work in its own copy, and a change lands only if the game differs only where the agent said it would; one that fails is Held, and the row says at which step, thing and value. Nothing lands by itself.
  - Same guide: when two copies wait, the Two hands card tests them alone and together and offers to land one and build the other on it, to send one back, or hold both.
  - Coldwave undo-landing guide: the Stage shows the changes of all copies at once before any lands; two copies that change different fields, different functions, or different lines of one function are both shown, and 'under' says when both changed the same field and whose shows. A change that fails to load or fails a next step waits with the reason.
  - Same guide: a copy that follows the Stage keeps others' changes when it saves a whole file from text it read earlier, and is told of each kept place; a landing that changed a line another unlanded copy made is refused (E0477).
  - Same guide: undoing one landing reverses it while retaining later independent edits; a later edit to the same field, or an inverse that moves an unsaid part, is refused (E0470).
  - Coldwave protocol guide: requests are carried out one at a time in arrival order, so two clients never see half a step; in plan mode every command that would change the game is refused (E0447).
- **Trade-off:** Declared-scope checks need a recorded run and a way to name parts; without a recording the check cannot compare behaviour.
- **Sources:** [1](https://coldwave.sh/editor/agents.md) [2](https://coldwave.sh/guides/undo-landing.md) [3](https://coldwave.sh/concepts/protocol.md)
- **Linked challenges:** `pairs_with` `ch_parallel_agent_semantic_conflicts`: Semantic conflicts merge cleanly in git; a replay diff against declared parts catches them.; `pairs_with` `ch_agent_parallel_subagents_file_ownership`: File ownership prevents many collisions; declared-scope replay checks the ones ownership misses.; `pairs_with` `fm_git_undo_discards_uncommitted_work`: Undoing one agent's change must not discard other work.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.78.

### Wave 9 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Merge Unity scenes and prefabs with UnityYAMLMerge or lock them; disable collaboration before reverting a Roblox place.
- Land a parallel agent's change only if a replay differs only where the agent said it would.

### Wave 10 challenge nodes (2)

Merged from the Wave 10 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Edits made in Studio to a Rojo-managed script or content are wiped by the next Rojo sync, and a stale Syncback import can overwrite newer files (`fm_rojo_live_sync_overwrites_studio_edits`)
- **Symptom:** I fixed a script in Studio, but after syncing with Rojo my fix was gone and the old code came back.
- **Failure class:** build_publish_toolchain
- **Root cause:** A one-way sync tool treats one side as the source of truth and rebuilds the other side from it, so edits made on the receiving side are discarded on the next sync. The reverse import is a separate snapshot operation that can itself overwrite newer work if the snapshot is stale.
- **Fix:** Edit Rojo-managed scripts and managed content in the files on disk, not in Studio. To bring Studio-made changes into the repository, save the place to a file, run rojo syncback on a clean disposable branch with a dry run first, review the diff, rebuild and check the result. Record which commit the saved place came from, and never import an older snapshot over newer files. If the team wants Studio and disk to stay in sync both ways for scripts, use Studio's Script Sync, and when it reports a conflict choose Keep Studio or Keep Disk deliberately.
- **Signals:** Studio edits are overwritten on the next sync; Never hand-edit a Rojo-managed script or ManagedContent in Studio. The next sync wipes it.; Rojo deleted content that artists added.
- **Versions:** Syncback added in Rojo 7.7; Syncback limitations observed with Rojo 7.7.1.
  - Variant (roblox): Studio Script Sync is two-way for scripts and folders. When Studio and disk differ on start or resume, read the conflict dialog and choose Keep Studio or Keep Disk; leave the default that does not resume conflicted sync automatically. Do not have several people sync and edit the same script at once.
- **Self-check (static):** If the project has a Rojo project file, list the scripts and managed content it maps from disk. Before and after a Rojo sync, compare the Studio script source of each mapped script with its file on disk, and flag any Studio-side difference that is not in the file. After a syncback, review the staged Git diff for deleted or rewritten script files. Pass when: Every mapped script in Studio matches its file on disk after sync, no Studio-only edit to a Rojo-managed script is missing from disk, and any syncback diff was reviewed before commit.
- **Concrete settings & micro-insights:**
  - Roblox partially managed Rojo guide: for managed content, Rojo rebuilds it from disk, so Studio edits are overwritten on the next sync; edit the files on disk.
  - Same guide: never hand-edit a Rojo-managed script or managed content in Studio, because the next sync wipes it.
  - Roblox Rojo guide: Rojo syncs files on disk into the Studio data model; changes made in the text editor sync to Studio.
  - Roblox Rojo troubleshooting: Rojo deleted content that artists added; set ignoreUnknownInstances to true on services that both Rojo and artists use.
  - Roblox Syncback guide: Syncback imports supported changes from a saved place or model file into a Rojo project, updating, creating and removing files. It is a one-time snapshot import, not continuous two-way sync, and the filesystem and Git stay the reviewed source of truth.
  - Same guide: Syncback can delete or rewrite repository files; run it on a clean disposable branch and preview every change. Syncback does not compare the snapshot against Git history, so importing an older snapshot silently overwrites newer repository edits.
  - Same guide, observed with Rojo 7.7.1: if an instance has two children with the same name, Syncback writes the whole instance as one model file and deletes its directory, including scripts that were previously text files.
  - Rojo changelog: Rojo 6.0 release candidates added an experimental Two-Way Sync toggle that tried to save Studio changes back to the filesystem, labelled very early and very broken; Syncback arrived later as a separate command in 7.7.
  - Roblox Script Sync guide: Script Sync synchronizes scripts both ways between Studio and local files. When starting or resuming, if Studio and disk differ, a dialog lists what will be added, modified or deleted on each side so the user can choose Keep Studio or Keep Disk. The default resume setting does not resume conflicted sync, to avoid data loss.
  - Roblox file-based workflow comparison: in a partially managed setup Git is the source of truth for code and the place on Roblox is the source of truth for models, terrain and UI; teammates overwrite each other's script changes when two people sync the same scripts into one Team Create session.
- **Trade-off:** Treating disk as the only source of truth prevents silent loss but means Studio-side edits must be exported on purpose. Continuous two-way sync is more convenient but needs an explicit conflict choice.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/rojo/partially-managed.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/rojo/index.md) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/rojo/syncback.md) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/sync.md) [5](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/file-based-workflows.md) [6](https://raw.githubusercontent.com/rojo-rbx/rojo/master/CHANGELOG.md)
- **Linked challenges:** `same_root_cause` `ch_roblox_playtest_edit_sync_loss`: Both lose Studio-side edits in a file-mirror workflow, but for different reasons: here the next file-to-Studio sync overwrites them; there Studio-to-file sync is paused during play.; `pairs_with` `tool_rojo`: Rojo file-to-DataModel sync tool.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.68.

### After an engine upgrade the project still compiles, but stored values, defaults or tuned behavior changed (`fm_upgrade_behavior_change_survives_successful_compile`)
- **Symptom:** After updating the engine, the game still opens and the scripts still compile, but some files, settings or gameplay no longer behave the way they did before.
- **Failure class:** build_publish_toolchain
- **Root cause:** An engine release can change runtime behavior, stored formats or defaults without removing the API the project calls, so the upgrade compiles while results differ from the previous version.
- **Fix:** Do not treat a successful compile as a successful upgrade. For every engine version between the old one and the new one, read both the breaking-changes list and the behavior-changes notes. Look for changes that keep source compatible: stored path formats, defaults that flipped, serialization formats, and physics or query results. Record reference behavior before the upgrade, upgrade on a copy, and compare. Apply the migration note's compatibility option when one exists, such as keeping the old path format or restoring the old force mode.
- **Signals:** The behavior of @export_file changed; Android sensor events are no longer enabled by default; Android permissions are no longer requested automatically; Changed how torque is computed when ForceMode.VelocityChange or ForceMode.Acceleration is used; no longer ignore default query filters
- **Versions:** Godot 4.3 and 4.4 behavior-change notes; Unity 6.0 upgrade from 2022 LTS; Bevy 0.17.
  - Variant (godot, Godot 4.4 for @export_file and sensors; Godot 4.3 for automatic permission requests; @export_file_path from Godot 4.5.): Read the Behavior changes section of each upgrading guide, not only the compatibility table. For @export_file values assigned in the Inspector on 4.4, expect uid:// references, and use @export_file_path from 4.5 to keep res:// paths. Re-enable Android sensors if the project uses them, and request Android permissions explicitly from 4.3.
  - Variant (unity, Unity 6.0 compared with Unity 2022 LTS.): Read the Unity upgrade guide for behavior changes that still compile. If torque from AddForceAtPosition or AddExplosionForce changed under ForceMode.VelocityChange or ForceMode.Acceleration, multiply the force by mass and use Force or Impulse to recreate the earlier result.
  - Variant (bevy, Bevy 0.17.): Read the migration guide for each minor step. If queries of EntityRef or EntityMut used to include Disabled entities, add Allows<Disabled> or Has<Disabled>. If smooth normals changed, use the area-weighted method when the old result is required.
- **Self-check (build):** Record the project engine version and the target version. Open the migration guide for each version step and list behavior changes separately from compile-breaking API changes. Build the project, then compare reference checks that a compiler does not see: exported file paths, default project settings such as sensors or permissions, serialization round-trips, and tuned physics or query results. Fail the upgrade check if a behavior-change note applies and the reference result changed. Pass when: The project builds, every behavior-change note for the crossed versions has been reviewed, and reference checks of stored values, defaults and tuned behavior match the pre-upgrade results or the documented new behavior.
- **Concrete settings & micro-insights:**
  - Godot 4.4 migration guide: the behavior of @export_file changed. When assigning a new value from the Inspector, the path is stored and returned as a uid:// reference instead of a res:// path. Exported arrays of files may contain a mix of uid:// and res:// paths if they were partly edited in the Inspector.
  - Same guide: in 4.4, the only way to retain the res:// format is to edit the .tscn or .tres files in a text editor. Starting in Godot 4.5, @export_file_path can keep raw res:// paths.
  - Same guide, behavior changes: the Curve resource now enforces its value range, so min_value and max_value need to be changed if points fall outside the default 0 to 1 range.
  - Same guide: Android sensor events are no longer enabled by default. Projects that use sensor events can enable them in Project Settings under Input Devices > Sensors.
  - Godot 4.3 migration guide: behavior changes include binary serialization of scripted Objects and typed Arrays, and a more compact PackedByteArray encoding that older versions may not open.
  - Same guide: Android permissions are no longer requested automatically. Use OS.request_permission and the on_request_permissions_result signal on MainLoop.
  - Same guide: decals now convert the modulate color from sRGB to linear, like other inputs, so existing projects can see a visual change.
  - Unity 6.0 upgrade guide: Rigidbody.AddForceAtPosition and Rigidbody.AddExplosionForce apply a different amount of torque when using ForceMode.VelocityChange or ForceMode.Acceleration than in Unity 2022 LTS and earlier.
  - Same guide: to recreate the earlier logic, multiply the force by the body's mass and switch Acceleration to Force, or VelocityChange to Impulse.
  - Bevy 0.16 to 0.17 migration guide: EntityRef, EntityMut and Option<&Disabled> no longer ignore default query filters. To include entities with Disabled, add an Allows<Disabled> filter or Has<Disabled> query data.
  - Same guide: the default smooth-normal calculation switched from triangle area-weighted to corner angle-weighted. The old algorithm remains available as a separate method.
  - Godot marks many added optional parameters as still compatible, and separates those from behavior changes. A compatibility check mark does not mean runtime behavior stayed the same.
- **Trade-off:** Compatibility methods and annotations preserve old behavior, but only where the migration guide provides them. Where it does not, the project must adopt the new behavior or pin the old engine version.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/migrating/upgrading_to_godot_4.4.rst) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/migrating/upgrading_to_godot_4.3.rst) [3](https://docs.unity.com/en-us/engine/6000.0/manual/upgrade-guides/upgrade-guide-unity6.md) [4](https://bevyengine.org/learn/migration-guides/0-16-to-0-17)
- **Linked challenges:** `same_root_cause` `fm_upgrade_runtime_textures_ignore_mipmap_limits`: The mipmap-limit change is one Unity 6 default flip that compiles and changes runtime results.; `same_root_cause` `fm_upgrade_stops_automatic_environment_lighting_bake`: Removed automatic lighting bake is another Unity 6 behavior change that does not fail compilation.; `same_root_cause` `ch_engine_version_probe_before_generation`: Version probing catches removed or renamed APIs. This node covers changes that still compile.; `same_root_cause` `ch_bevy_minor_version_breaking_changes`: The Bevy upgrade node focuses on compile breakage across minor versions. This node covers behavior changes that still compile.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.64.

### Wave 10 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Edit Rojo-managed scripts on disk. Use syncback on a disposable branch, preview it, and never import an older snapshot over newer files.
- After an engine upgrade, read behavior-change notes and compare reference runs. A clean compile does not mean stored values and defaults stayed the same.

### Wave 11 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Keep a reviewing agent read-only; the sandbox is the safety boundary.

### Wave 12 challenge nodes (1)

Merged from the Wave 12 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Rojo 7.7.1 crashes while watching files when a file disappears during change processing (`fm_rojo_crash_on_missing_file_during_change_processing`)
- **Symptom:** My Roblox sync tool suddenly crashes with an error about a missing file while I edit or switch branches.
- **Failure class:** build_publish_toolchain
- **Root cause:** File watchers can report changes for files that are already gone by the time they are processed. A tool that treats a missing file as impossible crashes instead of skipping it.
- **Fix:** Update Rojo to a version that includes the fix for the unhandled missing-file error (resolved in PR 1381). In 7.7.1, a file that vanished while changes were processed caused an unhandled unwrap panic. Until updating, restart Rojo after the crash and avoid deleting or moving watched files while sync is active.
- **Signals:** Rojo crashed!; NotFound; change_processor
- **Versions:** Rojo 7.7.1; resolved in PR 1381.
- **Self-check (log):** Run Rojo serve, delete, rename and switch branches on watched files repeatedly, and watch the Rojo log. Pass when: Rojo keeps running through missing-file events.
- **Concrete settings & micro-insights:**
  - Rojo issue 1338 (Rojo 7.7.1): crash with an unhandled unwrap on an OS NotFound error while monitoring or processing file changes.
  - Issue log: "called Result::unwrap() on an Err value: Os { code: 2, kind: NotFound".
  - Maintainer reply: resolved in PR 1381.
- **Trade-off:** Restarting is quick but interrupts live sync.
- **Sources:** [1](https://github.com/rojo-rbx/rojo/issues/1338)
- **Linked challenges:** `same_root_cause` `fm_rojo_live_sync_overwrites_studio_edits`: Both are Rojo toolchain failures that interrupt or corrupt a synced Roblox project.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.86, novelty 0.62.

### Wave 14 challenge nodes (4)

Merged from the Wave 14 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### The Luau linter cannot find its standard library files when run from a different working directory than its config (`fm_selene_standard_library_files_not_found_outside_config_directory`)
- **Symptom:** The linter reports that standard library files could not be found, unless I run it from the folder that holds its config.
- **Failure class:** build_publish_toolchain
- **Root cause:** Resolving supporting files relative to the process working directory breaks when a tool is launched from elsewhere, such as by an editor.
- **Fix:** Older Selene versions looked for standard library files relative to the working directory, so passing --config from another directory failed with "Could not find all standard library files". Update to a Selene version that includes the fix that checks the config directory for library files. As a workaround on older versions, run the linter from the directory that contains the config.
- **Signals:** Could not find all standard library files; selene; --config
- **Versions:** Fixed by Selene PR 462.
- **Self-check (build):** Run the linter from the project root and from another directory with --config, and compare results. Pass when: The linter finds its standard library files from any working directory.
- **Concrete settings & micro-insights:**
  - Selene issue: running selene with --config pointing at a config in another directory reported that standard library files could not be found; running from the config directory succeeded.
  - Maintainer reply: it is the standard library that cannot be found, and the config itself is fine.
  - Solution: fixed by merged pull request 462, "Check config directory for library files".
- **Trade-off:** Changing the working directory can affect other relative paths used by editor integrations.
- **Sources:** [1](https://github.com/Kampfkarren/selene/issues/339)
- **Linked challenges:** `pairs_with` `fm_rojo_sync_silently_not_running`: Both are Roblox toolchain setup problems.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Unity Addressables are silently missing from the build because group schema or template folders were excluded from version control (`ch_addressables_group_schemas_must_stay_in_version_control`)
- **Symptom:** After cloning the project, the build succeeds but addressable assets are missing.
- **Failure class:** build_publish_toolchain
- **Root cause:** Generated-looking settings folders can hold required configuration; excluding them removes packing rules without an error.
- **Fix:** Keep the Addressables settings that define groups and packing in version control: AssetGroups, DataBuilders, the Schemas inside AssetGroups, and AssetGroupTemplates. Removing Schemas produced no obvious errors, but the build silently left out packed addressables because each group's packing schema was missing. Ignore only generated packed binaries, for example with a rule matching the .bin files under AddressableAssetsData.
- **Signals:** AddressableAssetsData; Schemas; addressables missing
- **Versions:** Reported on Unity Addressables.
- **Self-check (build):** Clone the repository fresh, build the project, and check that every addressable asset loads. Pass when: All addressable assets are packed and load in a build from a fresh clone.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question: asked which generated Addressables files can be excluded from Git while keeping builds identical.
  - Accepted answer: removing AssetGroups or DataBuilders broke the setup.
  - Same answer: removing Schemas or AssetGroupTemplates showed no obvious errors, but the built application was missing Addressables because group packing schemas were missing.
  - Same answer: an ignore rule for the generated .bin files removes only packed binaries and keeps the settings.
- **Trade-off:** Committing settings adds files to the repository but keeps builds reproducible.
- **Sources:** [1](https://gamedev.stackexchange.com/q/179103)
- **Linked challenges:** `same_root_cause` `fm_vcs_ignore_rules_miss_generated_or_secret_files`: Both concern ignore rules that exclude needed files or include unwanted ones.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Unreal team members overwrite each other's work because binary assets cannot be merged (`ch_unreal_binary_assets_need_exclusive_checkout_and_split_files`)
- **Symptom:** Two people edit the same level or asset, and one person's changes are lost.
- **Failure class:** build_publish_toolchain
- **Root cause:** Binary files cannot be combined line by line, so concurrent edits to one file force one version to replace the other.
- **Fix:** Unreal assets use a binary format that does not merge well, if at all. Use source control integration with exclusive checkout so only one person edits an asset at a time. Split work into separate asset files, and use sub-levels to divide a world, for example terrain, large environment art, set dressing and audio in separate sub-levels, so several people can work on the same area at once.
- **Signals:** binary assets; exclusive checkout; sub-levels
- **Versions:** Reported on Unreal Engine 4.
- **Self-check (static):** Check that binary assets use locking in source control and that large levels are split into sub-levels. Pass when: Binary assets are locked while edited, and shared levels are split so people edit different files.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange accepted answer: stock Unreal uses a binary file format for assets, and binary assets do not merge well, if at all.
  - Same answer: source control integration encourages exclusive checkout so only one developer modifies a file at a time; merging support is not really a thing.
  - Same answer: break data into different asset files and use sub-levels to partition the world so different people can work concurrently.
- **Trade-off:** Exclusive checkout avoids lost work but makes people wait for locked files.
- **Sources:** [1](https://gamedev.stackexchange.com/q/146399)
- **Linked challenges:** `pairs_with` `fm_unity_scene_prefab_line_merge_drops_or_breaks_changes`: Both concern merging scene and asset files.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A game repository is cluttered with generated build outputs, or loses source assets, because it is unclear what belongs in version control (`ch_version_control_source_content_not_rebuildable_outputs`)
- **Symptom:** My repository is huge, or teammates cannot rebuild the game from it.
- **Failure class:** build_publish_toolchain
- **Root cause:** Version control should hold the inputs needed to rebuild the game; storing rebuildable outputs adds noise and conflicts, while missing inputs break builds.
- **Fix:** Put assets loaded by the game, source data used to build those assets, and design or process documents in version control. Leave out files that can be rebuilt from versioned sources, such as executables, compiled objects and generated output folders. For libGDX projects, generated bin, war and Android gen folders can be ignored, and IDE settings folders often contain local paths. Share temporary files with collaborators outside version control.
- **Signals:** generated files; version control; ignore
- **Versions:** General practice.
- **Self-check (build):** Clone the repository fresh and build the game, and list tracked files that are generated outputs. Pass when: A fresh clone builds the game, and no rebuildable outputs are tracked.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange accepted answer: assets loaded by the game, data used to build them, and design documents belong in version control; files that can be rebuilt, such as executables and linker objects, generally do not.
  - Game Dev Stack Exchange accepted answer for libGDX: ignore bin directories and the war hierarchy, which contain generated files, and the Android gen directory; settings folders can contain local paths.
  - Game Dev Stack Exchange accepted answer on continuous integration: binary assets are replaced as a whole, and validation tests should load art assets to reveal corruption.
- **Trade-off:** Ignoring outputs keeps the repository small, but builds must be reproducible from the stored sources.
- **Sources:** [1](https://gamedev.stackexchange.com/q/20402) [2](https://gamedev.stackexchange.com/q/44901) [3](https://gamedev.stackexchange.com/q/31634)
- **Linked challenges:** `same_root_cause` `fm_vcs_ignore_rules_miss_generated_or_secret_files`: Both concern which files version control should track.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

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

### D17.5 Coding-agent failure modes: deprecated engine APIs, Luau mistakes, compute budget for code 3D

**Nodes:** `ch_godot_agent_parse_check_runtime_legacy`, `ch_godot_agent_model_currency_legacy_rate`, `ch_godot_agent_runtime_traps_valid_syntax`, `ch_agent_instruction_version_pin`, `ch_unity_agent_version_api_mixup`, `ch_unity_agent_input_backend_mismatch`, `ch_roblox_agent_legacy_scheduler_globals`, `ch_roblox_agent_client_code_wrong_container`, `ch_roblox_agent_remote_trusts_client`, `ch_roblox_studio_mcp_agent_write_safety`, `ch_ai_3d_compute_budget_diminishing_returns`, `ch_ai_3d_review_cycle_cost_driver`

Deprecated-API failures split by what catches them. In Godot, Ziva ran every Godot 3 form through 4.7.2: --check-only rejects export var, onready var, yield, string connect(), KinematicBody2D and move_and_slide(velocity, Vector2.UP), but scene.instance(), change_scene(), Tween.new(), TileMap set_cellv() and world_to_map() pass the parse check and fail only when the line runs. A headless scene run that hit change_scene() printed the error and still exited 0, so the log is the verdict. In 150 answers from one current model (GPT-6 Luna, 10 November 2026) there were 0 Godot 3 API errors, but seven answers failed in Godot 4.7.2, four at parse and three only at runtime, including monitoring = false inside body_entered (needs set_deferred) and an @export setter touching a child before it exists (needs is_node_ready()). Unity agents mix 2022.3 and Unity 6 names (velocity vs linearVelocity, drag vs linearDamping), drop usings (CS0246), and use ?. on fake-null objects; input code must match Active Input Handling. In Roblox, legacy wait, spawn and delay have a minimum of 29 ms and throttle, while task.wait does not throttle; script_grep("wait(") also matches task.wait(. A 2023 DevForum thread shows AI client UI code placed in a server Script, fixed only by moving it to a LocalScript. Generated remotes need server-side context, type, value and rate checks. Studio MCP writes have no dry run, coarse tool-dependent undo, and silent studio_id targeting. For code-generated 3D, the astra-hand table shows version 6 alone taking 25:37:19 and $212.05 of a 52:47:55, $499.92 API-equivalent total, and img2threejs estimates the render-review loop at 30k-70k of 80k-180k tokens per object.

**Meta-thought:** The useful question is not whether agents still write old APIs, but which check can see the failure. Parse checks, exit codes and self-reports each miss a different class: runtime-only legacy calls, valid syntax that errors when run, and checks that never ran. Version pins and rename tables reduce drift, but the durable guard is running the scene and reading its log. For asset generation the same budget logic applies: spend is dominated by review cycles, and the last refinement step can cost nearly half the time.

### D17.1 Multi-agent studio: reviewer independence and role splits

**Nodes:** `ch_agent_roles_skills_two_hats`, `ch_agent_studio_role_roster_overhead`, `ch_agent_team_director_gates_fact_checker`, `ch_cross_model_review_commit_bound`, `ch_review_loop_fresh_reviewer_round_cap`, `ch_reviewer_fresh_context_no_stake`, `ch_reviewer_not_run_is_not_pass`, `ch_reviewer_roles_judge_tech_not_design`, `ch_reviewer_runs_checks_itself`, `ch_reviewer_severity_marks_misranked`, `ch_roblox_studio_mcp_role_seats_workflow`

Reviewer independence comes from fresh context, no stake, its own checks, and a human who re-ranks findings. Game Code School's reviewer was a fresh session that wrote only a report; on work that had passed every test and its review it found five problems in about 22 minutes and about 368,000 tokens, including a runner that printed a hash and exited 0 for a fight that never happened, which the reviewer marked could fix and the lead promoted. Anthropic's evaluator reads the builder's saved screenshots and logs but cannot run the application, so evidence it cannot open counts as missing. Virtual Elephant bound reviews to commits: across 1,853 cross-model reviews, 56% were approved, 29% requested changes and 16% were insufficient evidence because a needed check could not run. Nariadchikov uses a new reviewer each round, stops at round 3, and kept a second round-1 reviewer because each found a blocker the other missed. Role splits help when they match real handoffs: K3 uses role skills with a two-hats rule; Fengler's director plus nine specialists hit a test framework that exited 0 with zero tests executed; a 48-agent roster is a template without measured outcomes, and measured bottlenecks were one Godot slot (16 minutes per full render) and the human's playtest.

**Meta-thought:** Independence is structural, not a prompt tone: separate sessions, separate fixers, commit-bound approvals, and explicit not-run states. More roles do not fix a single shared engine instance or a human review queue, so role design should follow measured bottlenecks. Reviewers should judge technical correctness and leave design authority with the creator.

### D17.2 Knowledge retrieval and agent memory maintenance

**Nodes:** `ch_retrieval_lexical_vs_dense_code_queries`, `ch_retrieval_code_identifier_tokenization`, `ch_retrieval_corpus_growth_degrades_ranking`, `ch_memory_stale_fact_supersession`, `ch_memory_duplicate_entity_resolution`, `ch_memory_derived_cleanup_receipts`, `ch_memory_graph_pruning_recall`

Retrieval quality depends on query wording, tokenization and corpus size. arXiv 2611.20455 finds dense retrieval's benchmark advantage comes partly from evaluation choices and from queries lacking rare identifiers; expanding queries with LLM-written identifiers lets BM25 match dense retrieval in every Python pool. A tool-retrieval test found BM25, BGE-large, Qwen3-8B and a reranker tied between 0.481 and 0.494 nDCG@10 on 3,794 tools, while BM25 answered in 0.47 ms on CPU; identifier splitting matters because unsplit names like get_factors score zero, and full descriptions beat trimmed ones by about 0.02-0.04. Ranking fell for every method as the pile grew from 1,000 to 3,794. Memory maintenance has three failure types: stale facts (cosine similarity separates contradictions from duplicates at AUROC 0.59; deterministic supersession cut stale-fact serving from 15-40% to about 0%), duplicates (blocking keeps candidates under 50 per entity instead of O(n^2) comparisons), and derived artifacts left after retraction (deleting only direct facts moved contaminated queries from 32.2% to 28.0%; per-sentence receipts were far more faithful than flat summary receipts). Graph extraction lost exact prior-turn recall (judged correctness 0.911 to 0.607), while pruning 9.8% of nodes left token F1 unchanged.

**Meta-thought:** For symptom-style game-dev queries, the cheap wins are lexical: split identifiers, index full node text, expand symptom phrases with engine identifiers, and fuse with embeddings rather than replacing lexical search. Memory should keep raw records for exact wording, retire superseded facts by key rather than similarity, and track provenance so corrections propagate to merges and summaries.

### D17.3 Discovery sweeps: listicles as pointers and supply-chain audit of skills and MCP servers

**Nodes:** `ch_listicle_discovery_pointer_protocol`, `ch_agent_skill_registry_supply_chain`, `ch_roblox_studio_mcp_agent_write_safety`

Roundup posts are pointers. The sarthakforges 10-repo post kept its full list in note text and an image and was absent from the timeline, likes and bookmarks sample, so it had to be fetched by id. Four of the ten repos (Effekseer, Voxel Tools, ozz-animation, FastNoise2) were new to the knowledge base and all four are MIT by their own license files; build scripts and prebuilt release binaries were flagged for review. The X API home timeline is the Following feed, not For You, and six pages covered about 58 minutes, so likes and bookmarks are the better signal. Skills, rules files and MCP servers discovered this way are instructions or tool access for agents: audited rule repos contained only markdown rules in the files read, and a Roblox skill notes that skill text cannot enforce anything; enforcement belongs to host permissions and Studio MCP Permissions.

**Meta-thought:** Discovery and security are one step: expand the pointer fully, dedupe, then judge each item from its own raw files. Popularity signals such as stars or install counts are not evidence of safety, and instruction files deserve the same review as code.

### Wave 10 Build, publish and toolchain failures (build_publish_toolchain)

**Nodes:** `fm_rojo_live_sync_overwrites_studio_edits`

Rojo live sync sends files on disk into Studio. For scripts and managed content that Rojo owns, the files are the source of truth, so a hand edit made in Studio is overwritten on the next sync. Bringing Studio changes back is a separate one-time Syncback from a saved place file, and an older snapshot can silently overwrite newer repository files. Studio Script Sync is the two-way option for scripts, and it asks Keep Studio or Keep Disk when the two sides differ.

**Meta-thought:** Decide which side owns each part of the project before syncing. After a sync, compare Rojo-managed Studio scripts with their files, and review every Syncback diff on a disposable branch before committing.

### Wave 41 domain synopsis: D17

D17: Automated production work needs reversible edits, isolated test data and verification in the published environment.

**Domain meta-thought (steward-D17):** Treat a successful editor action as incomplete until it can be undone and the published or fully rendered result has been checked.

### Wave 41: Safe and verifiable automated production changes (syn_D17_5_w41)

*D17.5 Coding-Agent Failure Modes in Game Production; synthesized for lead-D17-5 and steward-D17.*

Automated changes can succeed in the editor while failing later or affecting the wrong data. Studio edits are undoable as a group only when recorded; places in the same Roblox game share data stores; copied scripts keep their old code after another copy is fixed. Editable meshes can work in Studio and fail in a published game. Generated Phaser code can request wrong asset URLs if a path lacks a trailing slash, and screenshots taken before shaders are ready can omit objects and mislead a visual check.

**Setup conditions:** phaser (4.3.0), roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_agent_plugin_edits_without_undo_recording`, `ch_roblox_dev_place_shares_production_datastores`, `ch_roblox_copied_scripts_do_not_receive_later_fixes`, `ch_roblox_editable_mesh_fails_only_in_published_game`, `ch_phaser_loader_path_missing_trailing_slash`, `ch_phaser_skip_unready_shaders_hides_objects_from_agent_screenshots`.

**Backlog assignments:** `D17.4-008`, `D17.5-021`.

**Disagreements and trade-offs:** Phaser skipUnreadyShaders reduces stutter during play but can hide objects from early screenshots; the preferred value depends on whether the goal is smooth play or a deterministic check.

**Meta-thought:** An agent should make each change reversible, prove it is writing to a test environment, and verify the result in the environment where players will run the game.

**Hypotheses:** Untested: a shared preflight that checks target environment, undo support and published-game permissions would catch several automated-edit failures before any write.

### Wave 41 cross-domain links

- `ch_roblox_dev_place_shares_production_datastores` (D17) **pairs_with** `fm_roblox_studio_mcp_open_cloud_permissions_live_data` (D04): Both protect live player data from automated tools.
- `ch_roblox_dev_place_shares_production_datastores` (D17) **constrains** `ch_roblox_datastore_scope_partitions_keys_and_defaults_to_global` (D12): Environment separation should be considered together with data store partitioning.
- `ch_roblox_copied_scripts_do_not_receive_later_fixes` (D17) **pairs_with** `ch_roblox_shared_module_server_branch` (D05): Shared modules must separate server and client behavior.
- `ch_roblox_editable_mesh_fails_only_in_published_game` (D17) **pairs_with** `fm_roblox_http_requests_disabled_by_default` (D01): Both depend on experience security settings.
- `ch_roblox_editable_mesh_fails_only_in_published_game` (D17) **pairs_with** `ch_roblox_asset_privacy_grants_are_irreversible` (D15): Review asset permissions before granting access.
- `ch_phaser_loader_path_missing_trailing_slash` (D17) **pairs_with** `fm_import_model_texture_files_not_alongside` (D04): Both prevent an asset from being found at the expected path.
- `ch_phaser_skip_unready_shaders_hides_objects_from_agent_screenshots` (D17) **trades_off_against** `ch_pipeline_stutter` (D13): Skipping unready shaders trades missing early visuals for fewer stutters.

### Wave 45 domain synopsis: D17

D17: Studio editing APIs and cached tool state have limits that automated edits can miss, such as read-only reasons that do not block writes or caches that reloads do not bypass.

**Domain meta-thought (steward-D17):** Read the text the editor holds, verify writes and saved settings, and clear the cache that actually holds the data.

### Wave 45: Studio script editing APIs used by coding agents (syn_D17_5_w45)

*D17.5 Coding-Agent Failure Modes in Game Production; synthesized for lead-D17-5 and steward-D17.*

Roblox script editor APIs have limits that automated edits must respect. ScriptDocument read-only reasons do not block Script.Source or UpdateSourceAsync(). ReviewableTextEditsAsync() requires at least one unchanged line between edits. FindScriptDocument() returns nil when the script tab is closed. Script.Source does not include Drafts Mode changes that ScriptDocument shows.

**Setup conditions:** roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_scriptdocument_readonly_does_not_block_source_writes`, `ch_roblox_reviewable_text_edits_must_be_separated_by_unchanged_line`, `ch_roblox_findscriptdocument_nil_when_script_tab_closed`, `ch_roblox_script_source_misses_drafts_mode_changes`.

**Backlog assignments:** `D17.5-022`.

**Meta-thought:** Read the text the editor actually holds, verify writes afterward, and handle missing documents.

**Hypotheses:** 

### Wave 45: Tool state and asset reloads that do not reset as expected (syn_D17_6_w45)

*D17.6 Agent Verification Loops, Engine Feedback & Automated Play; synthesized for lead-D17-6 and steward-D17.*

Saved or cached tool state can persist or fail quietly. Roblox Plugin:SetSetting() can silently fail when several plugin instances write settings. An EditableMesh created from existing content is fixed size by default and rejects Clear() and added vertices. Phaser LightsManager keeps lighting enabled after scene shutdown. three.js Loader.setCache() does not bypass the three.js Cache.

**Setup conditions:** phaser (4.3.0), roblox (creator docs, January 1, 2027), threejs (r188).

**Nodes:** `ch_roblox_plugin_setsetting_can_silently_fail`, `ch_roblox_editablemesh_fixed_size_rejects_clear_and_added_vertices`, `ch_phaser_lights_stay_enabled_after_scene_shutdown`, `ch_threejs_loader_setcache_does_not_bypass_three_cache`.

**Backlog assignments:** `D17.6-014`.

**Meta-thought:** Read back saved settings, check creation options, and clear the cache that actually holds the data.

**Hypotheses:** 

### Wave 45 cross-domain links

- `ch_roblox_scriptdocument_readonly_does_not_block_source_writes` (D17) **pairs_with** `fm_roblox_studio_mcp_stale_read_multiedit` (D04): Both concern automated Roblox script edits.
- `ch_roblox_script_source_misses_drafts_mode_changes` (D17) **pairs_with** `ch_roblox_drafts_not_committed_before_publish` (D16): Both concern uncommitted Roblox drafts.
- `ch_roblox_script_source_misses_drafts_mode_changes` (D17) **pairs_with** `fm_roblox_drafts_mode_setting_needs_collaborators_to_leave` (D04): Both concern Roblox Drafts Mode.
- `ch_roblox_plugin_setsetting_can_silently_fail` (D17) **pairs_with** `fm_save_write_failure_ignored_while_memory_updates` (D05): Both concern writes that fail without an obvious error.
- `ch_phaser_lights_stay_enabled_after_scene_shutdown` (D17) **pairs_with** `ch_phaser_scene_event_listener_duplication_on_restart` (D04): Both concern Phaser state that survives a scene restart.
- `ch_threejs_loader_setcache_does_not_bypass_three_cache` (D17) **pairs_with** `ch_threejs_texturesource_dataready_false_needs_another_update` (D13): Both concern three.js asset loading state.
- `ch_threejs_loader_setcache_does_not_bypass_three_cache` (D17) **pairs_with** `fm_cocos_creator_bundle_load_repeats_work_for_cached_asset` (D13): Both concern cached assets.

### Wave 50 domain synopsis: D17

D17: Scene loads, linked scene names, debug runtimes, saves and replication timing can stall production or lose progress.

**Domain meta-thought (steward-D17):** Give scene loads an error path, stop builds on export-name collisions, and write saves to a checked new file before replacing the old one.

### Wave 50: Save, scene-load and runtime failures that lose progress or stall production (syn_D17_5_w50)

*D17.5 Coding-Agent Failure Modes in Game Production; synthesized for lead-D17-5 and steward-D17.*

Production failures in this group hide the error or destroy a save. Armory could wait forever when a scene failed to load, and two linked scenes with the same name could overwrite each other until the build learned to stop on a collision. The Windows HL/JIT debug runtime could compute wrong float constants or NaN comparisons. GameMaker could crash when saving a zero-size buffer, never finish zip_save under system timing, or leave a save file full of null bytes after power loss. The documented GameMaker response to power loss is a safe-save pattern, not an engine guarantee.

**Setup conditions:** armory (armory_legacy de80adb), gamemaker (GameMaker bug tracker and manual 1deab73).

**Nodes:** `ch_armory_missing_scene_load_never_reports_error`, `ch_armory_linked_scenes_same_name_overwrite_export`, `ch_armory_hl_jit_fastfloat_constants_and_nan_comparisons`, `ch_gamemaker_zero_size_buffer_save_silently_crashes`, `ch_gamemaker_zip_save_async_never_finishes_with_system_timing`, `ch_gamemaker_save_file_all_null_bytes_after_power_loss`.

**Backlog assignments:** `D17.5-024`.

**Meta-thought:** Give scene loads an error path, stop builds on export-name collisions, and write saves to a new file that is checked before it replaces the old one.

**Hypotheses:** 

### Wave 50: bevy_replicon replication timing, removals and tick cleanup (syn_D17_6_w50)

*D17.6 Agent Verification Loops, Engine Feedback & Automated Play; synthesized for lead-D17-6 and steward-D17.*

bevy_replicon clients and servers can apply, drop or leak replication state when timing or component lifetime differs from the default. ShouldApplyReplication lets a client defer a message until its own timeline is ready. A despawn lookup regression used the client-to-server map and skipped client despawns. Entities that stopped replicating before despawn leaked tick entries. Replicated removals leave required components attached by default unless overridden with receive_fns::remove_with_requires.

**Setup conditions:** bevy_replicon (bevy_replicon 0.45.11 source 808a095).

**Nodes:** `ch_bevy_replicon_replication_applied_before_external_timeline_ready`, `ch_bevy_replicon_ticks_leak_for_entities_unreplicated_before_despawn`, `ch_bevy_replicon_client_despawn_looked_up_wrong_entity_map`, `ch_bevy_replicon_replicated_removal_leaves_required_components`.

**Backlog assignments:** `D17.6-016`.

**Meta-thought:** Check replicon versions for despawn, tick cleanup and required-component removal, and test deferred apply against the game's own timeline.

**Hypotheses:** 

### Wave 50 cross-domain links

- `ch_armory_linked_scenes_same_name_overwrite_export` (D17) **pairs_with** `ch_armory_linked_collection_camera_missing_after_export` (D04): Both come from linked blend content during Armory export.

### Wave 52 domain synopsis: D17

**Blender glTF export can drop properties or fail on missing files (syn_D17_blender_w52):** Custom properties, missing radius attributes, beta unlit materials and deleted images can drop data or stop export. Check extras and the export log after updating.

**Nodes:** `ch_blender52_boolean_apply_modifiers_drops_registered_custom_properties`, `ch_blender52_point_cloud_without_radius_fails_export`, `ch_blender52_unlit_color_node_custom_properties_attribute_error`, `ch_blender52_deleted_image_file_fails_export`

**Colyseus startup and event delivery can drop requests or handlers (syn_D17_colyseus_w52):** Vite matchmaking can run before rooms exist, and signal removal can skip a handler. Update the package and test startup, reload and handler removal.

**Nodes:** `ch_colyseus52_vite_matchmaking_before_rooms_registered`, `ch_colyseus52_signal_handler_skipped_when_removed_during_invoke`

**GDevelop paths, variables, previews and large projects can fail to load or save (syn_D17_gdevelop_w52):** Special characters, empty string variables, query parameters and large serialization can break previews or saves. Use the release that contains each fix.

**Nodes:** `ch_gdevelop52_hash_in_file_path_breaks_preview`, `ch_gdevelop52_query_parameters_break_network_preview`, `ch_gdevelop52_large_project_serialization_stack_overflow`

**MonoGame content loading can fail on offsets and WAV chunk sizes (syn_D17_monogame_w52):** Compressed native content and oversized WAV fmt chunks fail to load. Use a build that contains the fix, and load every shipped asset on the target backend.

**Nodes:** `ch_monogame52_native_compressed_content_offset_ignored`, `ch_monogame52_wav_oversized_fmt_chunk_end_of_stream`

**Netcode serialization and prefab registration can lose or duplicate data (syn_D17_unity_ngo_w52):** BitWriter growth and prefabs added during a session can corrupt bits or register a prefab twice. Round-trip the data and register prefabs before the session when possible.

**Nodes:** `ch_ngo52_bitwriter_growth_loses_earlier_bits`, `ch_ngo52_prefab_added_during_session_duplicate_hash`

**Wave 52 cross-domain links:**

- `ch_blender52_point_cloud_without_radius_fails_export` (D17) **pairs_with** `ch_blender52_point_cloud_rotated_and_missing_color` (D08): Both are Blender glTF point cloud export failures.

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
- `ch_agent_instruction_version_pin` (D17) **requires** `ch_agent_instruction_file_poisoning` (D04): Review third-party instruction files before an agent reads them.
- `ch_agent_instruction_version_pin` (D17) **pairs_with** `ch_ai_godot_version_drift_review` (D05): D05 legacy review list.
- `ch_agent_skill_registry_supply_chain` (D17) **requires** `ch_agent_instruction_file_poisoning` (D04): Instruction files can carry planted instructions.
- `ch_agent_skill_registry_supply_chain` (D17) **requires** `ch_mcp_tool_description_poisoning` (D04): MCP tool descriptions can carry hidden instructions.
- `ch_agent_team_director_gates_fact_checker` (D17) **pairs_with** `ch_godot_headless_ci_exit_zero` (D14): Passing results that did not run checks.
- `ch_code_authored_realistic_human_reuse_cost` (D08) **pairs_with** `ch_ai_3d_compute_budget_diminishing_returns` (D17): Spend and time curve for code-authored 3D refinement (D17, staged by Wave 5 stream 7; stream 3 left it there instead of duplicating).
- `ch_godot_agent_model_currency_legacy_rate` (D17) **pairs_with** `ch_ai_godot_version_drift_review` (D05): D05 legacy review list.
- `ch_godot_agent_parse_check_runtime_legacy` (D17) **pairs_with** `ch_ai_godot_version_drift_review` (D05): D05 review list of Godot 3 patterns; this node covers which checks catch them.
- `ch_godot_agent_parse_check_runtime_legacy` (D17) **pairs_with** `ch_godot_headless_ci_exit_zero` (D14): Headless Godot failures that exit 0.
- `ch_malicious_agent_skill_install_steps` (D15) **pairs_with** `ch_agent_skill_registry_supply_chain` (D17): General skill and MCP registry audit protocol; this node adds measured malicious-skill patterns (D17).
- `ch_reviewer_fresh_context_no_stake` (D17) **requires** `proto_07_maker_checker` (router): Maker-checker separation.
- `ch_reviewer_not_run_is_not_pass` (D17) **pairs_with** `ch_godot_headless_ci_exit_zero` (D14): A check that did not run can look like success.
- `ch_roblox_agent_legacy_scheduler_globals` (D17) **pairs_with** `ch_ai_roblox_legacy_api_review` (D05): D05 legacy Roblox review list.
- `ch_roblox_studio_mcp_agent_write_safety` (D17) **requires** `ch_mcp_tool_description_poisoning` (D04): Treat MCP tool metadata as untrusted.
- `ch_roblox_studio_mcp_agent_write_safety` (D17) **pairs_with** `ch_roblox_fresh_vs_existing_place_detection` (D01): Targeting the right Studio instance.
- `fm_agent_skill_library_referenced_before_raw_audit` (D15) **pairs_with** `ch_agent_skill_registry_supply_chain` (D17): Registry and license checks for skills and MCP servers.
- `fm_destroyed_unity_object_compares_unequal_with_csharp_null` (D05) **same_root_cause** `ch_unity_agent_version_api_mixup` (D17): The agent review node mentions fake null checks among several version mistakes; this node is the lifetime mechanism itself.
- `fm_moved_asset_sidecar_identity_lost` (D04) **same_root_cause** `fm_godot_preload_reports_scene_node_count_zero` (D17): Both can be reported as a corrupt or missing scene dependency.
- `fm_script_silent_wrong_execution_container` (D05) **same_root_cause** `ch_roblox_agent_client_code_wrong_container` (D17): The agent-specific case of client code placed in a server container.
- `fm_unity_batchmode_hides_logs_and_failed_build_exit` (D17) **same_root_cause** `ch_godot_headless_ci_exit_zero` (D14): Same principle: exit code 0 does not prove the headless run succeeded.
- `fm_unity_batchmode_hides_logs_and_failed_build_exit` (D17) **same_root_cause** `ch_godot_test_framework_cli_traps` (D14): A test runner can exit 0 when no test ran.
- `fm_unity_yaml_local_fileid_must_stay_consistent` (D17) **pairs_with** `ch_unity_serialized_asset_agent_context` (D04): Agents editing serialized assets need the GUID and file ID links, and those files can carry hidden instructions.
- `fm_automated_action_reports_success_without_effect` (D17) **pairs_with** `fm_mcp_command_routed_to_wrong_editor_instance` (D04): A successful agent command may have no effect on the intended project.
- `fm_automated_action_reports_success_without_effect` (D17) **pairs_with** `fm_mcp_plugin_not_loaded_or_editor_modal_blocks_commands` (D04): Confirm the effect of an automated editor action instead of trusting its response.
- `fm_automated_action_reports_success_without_effect` (D17) **same_root_cause** `fm_roblox_playtest_agent_false_pass_coverage_caps` (D04): Both accept a reported pass without independent evidence.
- `fm_automated_action_reports_success_without_effect` (D17) **same_root_cause** `fm_ui_blocked_by_noninteractive_overlay` (D11): A covered button is the underlying UI cause.
- `fm_change_callback_skipped_on_authority_side` (D17) **same_root_cause** `fm_rpc_call_remote_skips_sender_state` (D03): A notification or call tied to remote delivery skips the side that originated it.
- `fm_ci_test_run_exit_status_not_propagated` (D04) **same_root_cause** `fm_unity_batchmode_hides_logs_and_failed_build_exit` (D17): Both are headless runs whose exit code does not report the real result.
- `fm_client_writes_shared_state_locally` (D17) **pairs_with** `ch_server_authoritative_validation` (D15): Validate the client request on the server before changing shared state.
- `fm_client_writes_shared_state_locally` (D17) **pairs_with** `fm_reward_granted_from_client_trusted_time_or_state` (D03): Shared and reward state belongs on the server.
- `fm_client_writes_shared_state_locally` (D17) **same_root_cause** `fm_roblox_module_state_not_shared_across_sides` (D05): Both assume state changed on one side is seen on the other.
- `fm_frame_step_tool_advances_no_game_tick` (D14) **same_root_cause** `ch_godot_agent_scripted_playtest` (D17): Both concern scripted Godot playtests that must advance physics frames deliberately.
- `fm_mcp_bridge_blocked_by_host_setting_or_port_conflict` (D04) **same_root_cause** `ch_godot_mcp_bridge_connection` (D17): Same bridge-connection family on Godot.
- `fm_mcp_plugin_not_loaded_or_editor_modal_blocks_commands` (D04) **same_root_cause** `ch_unity_mcp_domain_reload_retry` (D17): Both interrupt MCP calls inside the editor.
- `fm_package_upgrade_drops_runtime_state_holder` (D01) **same_root_cause** `ch_unity_agent_input_backend_mismatch` (D17): Both leave Unity input not responding because of configuration or package state.
- `fm_play_mode_scene_changes_discarded_on_exit` (D17) **same_root_cause** `ch_unity_scriptableobject_progress_lost_in_build` (D02): ScriptableObject changes persist in the editor, the opposite surprise.
- `fm_reward_granted_from_client_trusted_time_or_state` (D03) **same_root_cause** `ch_roblox_agent_remote_trusts_client` (D17): Server trusts client-supplied reward data.
- `fm_test_passes_while_runtime_errors_logged` (D17) **same_root_cause** `ch_godot_headless_ci_exit_zero` (D14): Both trust a coarse pass signal while the log holds the failure.
- `fm_test_passes_while_runtime_errors_logged` (D17) **same_root_cause** `fm_ci_test_run_exit_status_not_propagated` (D04): A nominal pass signal can hide failures recorded only in the logs.
- `fm_caught_error_result_ignored` (D05) **pairs_with** `fm_test_passes_while_runtime_errors_logged` (D17): That node fails runs that log errors; caught errors never reach the log unless reported.
- `fm_parallel_agent_change_lands_outside_declared_scope` (D17) **pairs_with** `fm_git_undo_discards_uncommitted_work` (D01): Undoing one agent's change must not discard other work.
- `fm_roblox_revert_overwritten_by_collaborator_autosave` (D17) **pairs_with** `ch_roblox_drafts_not_committed_before_publish` (D16): Other collaboration traps where local or shared script state differs from what is published.
- `fm_visual_check_passes_because_region_masked_or_baseline_replaced` (D14) **pairs_with** `ch_reviewer_not_run_is_not_pass` (D17): A skipped check is not a pass.
- `fm_rojo_live_sync_overwrites_studio_edits` (D17) **pairs_with** `tool_rojo` (router): Rojo file-to-DataModel sync tool.
- `fm_upgrade_behavior_change_survives_successful_compile` (D17) **same_root_cause** `ch_bevy_minor_version_breaking_changes` (D04): The Bevy upgrade node focuses on compile breakage across minor versions. This node covers behavior changes that still compile.
- `fm_upgrade_behavior_change_survives_successful_compile` (D17) **same_root_cause** `ch_engine_version_probe_before_generation` (D01): Version probing catches removed or renamed APIs. This node covers changes that still compile.
- `fm_upgrade_behavior_change_survives_successful_compile` (D17) **same_root_cause** `fm_upgrade_runtime_textures_ignore_mipmap_limits` (D04): The mipmap-limit change is one Unity 6 default flip that compiles and changes runtime results.
- `fm_upgrade_behavior_change_survives_successful_compile` (D17) **same_root_cause** `fm_upgrade_stops_automatic_environment_lighting_bake` (D04): Removed automatic lighting bake is another Unity 6 behavior change that does not fail compilation.
- `fm_rojo_sync_silently_not_running` (D04) **pairs_with** `fm_rojo_live_sync_overwrites_studio_edits` (D17): Other Rojo sync surprises.
- `ch_addressables_group_schemas_must_stay_in_version_control` (D17) **same_root_cause** `fm_vcs_ignore_rules_miss_generated_or_secret_files` (D01): Both concern ignore rules that exclude needed files or include unwanted ones.
- `ch_version_control_source_content_not_rebuildable_outputs` (D17) **same_root_cause** `fm_vcs_ignore_rules_miss_generated_or_secret_files` (D01): Both concern which files version control should track.
- `fm_selene_standard_library_files_not_found_outside_config_directory` (D17) **pairs_with** `fm_rojo_sync_silently_not_running` (D04): Both are Roblox toolchain setup problems.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_tool_stack_minimal`, `qr_skill_install_safety`, `qr_review_independently`, `qr_after_failure` (Triggers A–E).
- **Detailed References:** [PRN_REVIEW_ROUTING.md](../PRN_REVIEW_ROUTING.md) · [LIVE_UPSTREAM_SYNC.md](../../LIVE_UPSTREAM_SYNC.md) · [AI_SKILLS_AND_KNOWLEDGE.md](../../engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md) · [scripts/qr.py](../../scripts/qr.py)

### Wave 15 challenge nodes (1)

Merged from the Wave 15 research streams (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **A Cocos Creator command-line build does not find the project** (`fm_cocos_cli_build_uses_wrong_project_flag`; engine cocos; platforms web, pc, mobile; code type js_ts; game types any)
  - Symptom: My command-line build fails because it cannot find the project.
  - Fix: Cocos Creator 3.8.6 expects --project for the project path, not --path. Replace --path with --project in the command.
  - Root cause: A command-line tool reads only the flags it defines, so a guessed flag name is ignored or rejected.
  - Self-check (build): Run the command-line build in CI. Pass when: The build finds the project and completes.
  - Sources: https://forum.cocosengine.org/t/command-line-build-with-cocoscreator-3-8-6/62463

### Wave 18 challenge nodes (2)

Added by Wave 18 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Colyseus process stays alive after shutdown** (`fm_colyseus_disposed_room_keeps_seat_and_reconnection_timers`; engine colyseus; platforms web, mobile; code type js_ts; game types multiplayer)
  - Symptom: After a clean shutdown the Node process did not exit for up to 30 seconds, so deploys hang and may be killed by the orchestrator.
  - Fix: Update to @colyseus/core 0.18.21 or later, which clears these timers when a room is disposed.
  - Root cause: Disposing a room cleared its patch, simulation and auto-dispose timers and clock, but not its seat-reservation timers, 15 seconds by default, or its allowReconnection holds, so the process could not exit until the oldest of them fired.
  - Self-check (runtime): Reserve seats and allow reconnection, then shut the server down. Pass when: The process exits promptly after shutdown.
  - Sources: https://github.com/colyseus/colyseus/issues/991
- **Rojo live sync silently stops updating after the initial sync** (`fm_rojo_project_path_case_mismatch_silently_stops_live_sync`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: On macOS with a case-insensitive file system, changes to files stop reaching Studio during live sync, while the initial sync worked fine.
  - Fix: Make the paths in default.project.json match the real folder names exactly, including letter case, or update to a Rojo version that canonicalizes all paths used for file watching.
  - Root cause: A case mismatch between a path in default.project.json and the actual filesystem path broke live sync on a case-insensitive file system, and it failed silently.
  - Self-check (runtime): Edit a synced file and check that Studio updates. Pass when: Every file change appears in Studio during live sync.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1188

### Wave 20 challenge nodes (12)

Added by Wave 20 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Blender glTF export turns vertex colors white on later material slots** (`ch_blender_gltf_vertex_colors_white_on_later_material_slots`; engine blender; platforms pc; code type python; game types any)
  - Symptom: A mesh with two or more material slots exports correct COLOR_0 for the first material's primitive, but primitives for later material slots export constant white vertex colors. Regression in Blender 5.2; 5.1 exported correctly.
  - Fix: Update to Blender 5.2.1 LTS or 5.3, which contain the fix for the related report. Check exported vertex colors after upgrading Blender.
  - Root cause: A 5.2 change to vertex color export for materials mishandled primitives of non-first material slots.
  - Self-check (build): Export a multi-material mesh with painted vertex colors and inspect the COLOR_0 accessors of each primitive. Pass when: Every primitive has its painted vertex colors, not constant white.
  - Sources: https://projects.blender.org/blender/blender/issues/162665
- **Exporting a subdivided mesh renames its mesh data to Mesh** (`ch_blender_subdivision_export_renames_mesh_data`; engine blender; platforms pc; code type python; game types any)
  - Symptom: Exporting an object whose only modifier is Subdivision, with Apply Modifiers on, renames the mesh data to Mesh. This breaks tools that match meshes by name, such as texture baking by mesh name. Affects glTF and FBX export.
  - Fix: Update to Blender 5.2, where the reporter confirmed it was fixed. On older versions, adding another modifier such as Smooth By Angle or Weighted Normal kept the given name.
  - Root cause: The export path for a lone subdivision modifier replaced the mesh data name.
  - Self-check (build): Export subdivided objects and check mesh names after importing into the target tool. Pass when: Mesh data names match the names given in Blender.
  - Sources: https://projects.blender.org/blender/blender/issues/161064
- **Blender glTF export raises an error when an object name contains a superscript character** (`ch_blender_gltf_export_fails_on_superscript_in_object_name`; engine blender; platforms pc; code type python; game types any)
  - Symptom: Exporting a scene as glTF fails with ValueError: invalid literal for int() with base 10: '²' when an object name contains a superscript character.
  - Fix: Update to a Blender build that includes the fix (pull request 165719), or rename objects to avoid superscript characters.
  - Root cause: Object names were sorted during export, and the superscript character could not be parsed as a number.
  - Self-check (build): Export a scene containing an object named with a superscript character. Pass when: The export finishes without the ValueError.
  - Sources: https://projects.blender.org/blender/blender/issues/165682
- **Blender crashes on exit after a glTF export when a material links Thickness** (`ch_blender_headless_gltf_export_crash_on_exit_thickness`; engine blender; platforms pc; code type python; game types any)
  - Symptom: After a successful glTF export of a material with any node linked to the Material Output Thickness input, Blender crashes with an access violation while quitting. In headless mode the exported file is complete, but the process exits with 0xC0000005. Regression from 5.1 to 5.2.
  - Fix: Update to Blender 5.3, or to 5.2.5 LTS where the fix was backported. For automation on affected versions, ending the script with os._exit(0) gave a clean exit in the reporter's tests; timers do not fire under background mode.
  - Root cause: The crash happened during shutdown after export when the Thickness input was linked; an unlinked default value did not crash.
  - Self-check (build): Run the headless export in CI and check the process exit code. Pass when: The export writes the file and the process exits with code 0.
  - Sources: https://projects.blender.org/blender/blender/issues/166158, https://projects.blender.org/blender/blender/issues/165595
- **The new Blender FBX importer drops animation for one of several objects sharing a take** (`ch_blender_new_fbx_importer_drops_sibling_object_animation`; engine blender; platforms pc; code type python; game types any)
  - Symptom: Importing an FBX with the new importer leaves one of several animated top-level objects with no animation, while the legacy importer animates it correctly. Present in 5.1.2.
  - Fix: Update to a Blender 5.2 release build that includes the fix, which the reporter confirmed. Until then, use the legacy FBX importer for affected files.
  - Root cause: The new importer created one slotted action for the shared take but omitted a slot for one sibling object.
  - Self-check (build): Import the FBX with both importers and compare which objects have animation data. Pass when: Every animated object has animation after import.
  - Sources: https://projects.blender.org/blender/blender/issues/160660
- **Rojo can sync into a production place by accident** (`ch_rojo_place_id_blacklist_protects_production`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A team keeps a production place and several development places, and wants to prevent Rojo from syncing into production.
  - Fix: Use servePlaceIds to whitelist places a project can sync to, or use the place ID blacklist added in pull request 1021 (merged 2025-04-03) to block specific places such as production while leaving new development places open.
  - Root cause: Without a restriction, a sync can target any open place, including production.
  - Self-check (static): Open the production place and try to connect Rojo. Pass when: Rojo refuses to sync to the production place.
  - Sources: https://github.com/rojo-rbx/rojo/issues/961, https://github.com/rojo-rbx/rojo/pull/1021
- **Rojo removes a trailing newline when syncing scripts to Studio** (`ch_rojo_trailing_newline_trimmed_on_sync`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A script ending with a blank line in the editor loses that trailing newline after syncing to Studio, which breaks comparisons of script sources. Regression in Rojo 7.4.1.
  - Fix: Update to a Rojo release with the fix that uses string replacement when normalizing line endings (pull request 903, merged 2024-04-17). The earlier workaround was to add a second trailing empty line.
  - Root cause: The line iterator returned an empty string for a lone trailing newline, and the normalization dropped it.
  - Self-check (static): Sync a script with a trailing newline and compare the source in Studio with the file. Pass when: The trailing newline is preserved.
  - Sources: https://github.com/rojo-rbx/rojo/issues/899, https://github.com/rojo-rbx/rojo/pull/903
- **rojo build changes Lighting.Brightness to an unexpected value** (`ch_rojo_build_changes_lighting_brightness_without_technology`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Building a place file with rojo build changes Lighting.Brightness to a different float, while rojo serve notices the difference. Rojo 7.5.1.
  - Fix: Specify Lighting.Technology explicitly in the Lighting properties, for example Voxel. A maintainer explained the lighting migration runs when no Technology is specified, and the reporter confirmed that was the issue.
  - Root cause: A lighting migration ran during build when Technology was unspecified and changed brightness.
  - Self-check (build): Build the place and compare Lighting.Brightness with the project value. Pass when: The built brightness matches the project value.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1064
- **A new libGDX project fails to resolve desktop native libraries** (`ch_libgdx_mavenlocal_hides_remote_native_artifacts`; engine libgdx; platforms pc; code type java_kotlin; game types any)
  - Symptom: A new libGDX 1.11.0 project fails because Gradle cannot find natives-linux-arm64 jars for LWJGL modules, and the log shows it only searched the local Maven repository.
  - Fix: Check the repositories order. A maintainer noted the dependency exists on Maven Central, and another said removing mavenLocal() from repositories usually fixes it after syncing again.
  - Root cause: mavenLocal() was listed first and a partial local copy hid the remote artifacts.
  - Self-check (build): Run a Gradle build or sync after changing repository order. Pass when: All native classifier artifacts resolve.
  - Sources: https://github.com/libgdx/libgdx/issues/6878
- **GameMaker command-line iOS builds require a remote Mac** (`ch_gamemaker_cli_ios_project_without_remote_mac`; engine gamemaker; platforms mobile, pc; code type none; game types any)
  - Symptom: From 2023.8.2, building iOS from the command line on Ubuntu fails without a macOS remote, although earlier it could create the Xcode project without one.
  - Fix: Use runtime 2024.1100.0.650 or later, which can create the Xcode project on Ubuntu without a remote host. Staff said that if no remote host is set up, it should not attempt to run commands remotely.
  - Root cause: The build tool tried to contact a remote Mac even when only project generation was needed.
  - Self-check (build): Run the command-line iOS build on a machine without a Mac remote. Pass when: The Xcode project is generated.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/2235
- **Unused assets make GameMaker builds larger** (`ch_gamemaker_unused_asset_stripping_only_affects_build`; engine gamemaker; platforms pc, mobile, web; code type none; game types any)
  - Symptom: Assets that are not used in the game are still packaged into builds.
  - Fix: Enable the Game Option added in 2024.11 that excludes unused assets. It strips them only from the final compiled game, not from the project, and the build still loads all assets to decide what is used.
  - Root cause: Unused assets are included unless the compile step strips them.
  - Self-check (build): Build with the option enabled and compare the packaged assets. Pass when: Unused assets are absent from the built game but still present in the project.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/3597
- **GDevelop cannot import a local extension that depends on another local extension** (`ch_gdevelop_import_local_extensions_with_dependencies`; engine gdevelop; platforms pc, web, mobile; code type visual_scripting; game types any)
  - Symptom: Importing a custom extension that depends on another custom extension fails because GDevelop looks for the dependency in the official extension list.
  - Fix: Select both extension files and import them in one go. A collaborator also suggested removing an origin block that marks an extension as coming from the extension store, if present. Import fixes were merged in pull request 9007 (2026-08-25).
  - Root cause: The dependency lookup searched the official registry instead of extensions imported together or already in the project.
  - Self-check (build): Import the dependent extensions and check the project extension list. Pass when: Both extensions are installed without the registry error.
  - Sources: https://github.com/4ian/GDevelop/issues/8692

### Wave 22 challenge nodes (12)

Added by Wave 22 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Rojo sync resets Script RunContext to Legacy** (`fm_rojo_sync_forces_script_runcontext_legacy`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: Syncing with Rojo forces Script.RunContext back to Legacy, undoing client or server run contexts set in Studio.
  - Fix: Since Rojo 7.3.0 set emitLegacyScripts to false. Since 7.5.0, syncRules can emit runContextClientScript or runContextServerScript for chosen paths.
  - Root cause: The project file mapping wrote a default RunContext for scripts unless told otherwise.
  - Self-check (build): Sync a script with RunContext set to Client and read the property in Studio. Pass when: RunContext stays Client after sync.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1048

- **Imported mesh shows in rojo build but not in rojo serve** (`fm_rojo_serve_mesh_missing_because_meshid_readonly`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: An imported mesh renders after rojo build but not when synced live with rojo serve.
  - Fix: Update to a Rojo version that includes the mesh sync fix from pull request 1030. MeshPart.MeshId is read-only from scripts, so the plugin could not set it during live sync the way a build file can.
  - Root cause: Live sync applies properties through the plugin API, which cannot write read-only properties that a saved place file can contain.
  - Self-check (runtime): Sync the mesh with serve and with build and compare. Pass when: The mesh renders the same in both.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1095

- **LuauTypeCheckMode Strict syncs as Nonstrict** (`fm_rojo_strict_typecheck_mode_synced_as_nonstrict`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A script with LuauTypeCheckMode set to Strict arrives in Studio as Nonstrict after Rojo sync.
  - Fix: Update to Rojo 7.7.0-rc.1 or later. Roblox added a Default enum value and shifted the other enum values, so older Rojo wrote the wrong mode.
  - Root cause: Enum values are not stable identifiers when the platform inserts a new value.
  - Self-check (build): Sync a Strict script and read LuauTypeCheckMode. Pass when: The mode is Strict.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1168

- **Model saved by newer Studio fails with Property Tags should be SharedString** (`fm_rojo_newer_rbxm_tags_sharedstring`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: Rojo fails to load an rbxm saved by a newer Studio version, reporting that Property Tags should be SharedString.
  - Fix: Update to Rojo 7.7.0 or later, which reads the new Tags encoding.
  - Root cause: The file format changed how Tags are stored, and older readers expected the previous type.
  - Self-check (build): Load the newer rbxm through Rojo. Pass when: The model loads without the Tags error.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1284

- **Optimized Luau miscompiles x = id(f(x))** (`fm_luau_o2_move_elision_miscompiles_self_assignment`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: At optimization level 2, Luau move elision miscompiles assignments like x = id(f(x)), giving a wrong result. This is a regression from 0.736.
  - Fix: Update to the release with pull request 3038. Until then compile the affected script at --!optimize 1.
  - Root cause: Move elision reused a register that still held the old value of x while the call arguments were evaluated.
  - Self-check (runtime): Run the assignment at --!optimize 2 and compare with --!optimize 1. Pass when: Both optimization levels give the same result.
  - Sources: https://github.com/luau-lang/luau/issues/2999, https://github.com/luau-lang/luau/pull/3038

- **Replication pass cost grows with total world size** (`fm_bevy_replicon_replication_cost_scales_with_world_size`; engine bevy_replicon; platforms pc, web; code type rust; game types multiplayer)
  - Symptom: The replication pass gets expensive as the world grows, even for entities that did not change.
  - Fix: Update to 0.45.0 or later, which skips unchanged work early. On a station of about 47k entities, stock 0.42.3 used 65% of a core, the early skip in 0.45.0 used 10%, and an experimental change scan used 4.8%, but the change scan was 1.4x to 2.6x slower when every entity changes every tick.
  - Root cause: Scanning every entity each tick costs time proportional to world size rather than to the number of changes.
  - Self-check (measure): Profile the replication pass on a large world with few changes. Pass when: Cost stays near the unchanged-skip level and does not grow with total entities.
  - Sources: https://github.com/simgine/bevy_replicon/issues/780

- **Losing visibility despawns replicated entities on the client** (`fm_bevy_replicon_visibility_loss_despawns_entities`; engine bevy_replicon; platforms pc, web; code type rust; game types multiplayer)
  - Symptom: When an entity leaves a client's visibility, the client despawns it, even if it should stay.
  - Fix: Set VisibilityFilter::LIFETIME to ScopeLifetime::AfterFirstVisibility so entities remain after they stop being visible. Fixed through pull request 735.
  - Root cause: Visibility scope was also used as lifetime, so leaving visibility meant removal.
  - Self-check (runtime): Move an entity out of a client's visibility and back. Pass when: The client keeps the entity.
  - Sources: https://github.com/simgine/bevy_replicon/issues/711, https://github.com/simgine/bevy_replicon/pull/735

- **last_confirmed_tick can go backwards** (`fm_bevy_replicon_last_confirmed_tick_goes_backwards`; engine bevy_replicon; platforms pc, web; code type rust; game types multiplayer)
  - Symptom: last_confirmed_tick can move backwards because mutate messages arrive out of order.
  - Fix: Update to the version with pull request 746, or do not assume the confirmed tick only increases.
  - Root cause: Confirmations were recorded in arrival order rather than by tick order.
  - Self-check (runtime): Deliver mutate confirmations out of order and log last_confirmed_tick. Pass when: The confirmed tick never decreases.
  - Sources: https://github.com/simgine/bevy_replicon/issues/745, https://github.com/simgine/bevy_replicon/pull/746

- **Exporting a custom object omits nested required extensions** (`fm_gdevelop_custom_object_export_omits_nested_extensions`; engine gdevelop; platforms pc, web; code type visual_scripting; game types any)
  - Symptom: Exporting a custom object leaves out the requiredExtensions of custom objects nested inside it, so importing it elsewhere misses extensions.
  - Fix: Update to the version with pull request 7821, or install the nested extensions manually in the target project.
  - Root cause: The export collected dependencies only one level deep.
  - Self-check (build): Export a custom object that contains another custom object from an extension, then import it into a clean project. Pass when: All nested required extensions are installed.
  - Sources: https://github.com/4ian/GDevelop/issues/7817, https://github.com/4ian/GDevelop/pull/7821

- **Blender 5.2 GLB export duplicates instanced objects** (`fm_blender_52_glb_renderable_objects_duplicates_instances`; engine blender; platforms pc; code type python; game types any)
  - Symptom: In Blender 5.2, GLB export with Renderable Objects writes extra or duplicate instanced objects compared with 5.1.
  - Fix: Update to a fixed 5.2 build, or export with the 5.1 behavior and compare object counts.
  - Root cause: Instance handling in the exporter counted instances both as instances and as separate objects.
  - Self-check (build): Export a scene with instances from 5.1 and 5.2 and compare object counts. Pass when: The counts match.
  - Sources: https://projects.blender.org/blender/blender/issues/163936

- **Copied glTF Material Output group drops ambient occlusion** (`fm_blender_gltf_material_output_group_suffix_ignored`; engine blender; platforms pc; code type python; game types any)
  - Symptom: A glTF export ignores a copied or appended glTF Material Output node group whose name gained a .001 suffix, so ambient occlusion is dropped.
  - Fix: Rename the node group back to the exact expected name, or update to a Blender version that matches the group regardless of the suffix.
  - Root cause: The exporter identified the special node group by exact name, and Blender appends .001 when a name already exists.
  - Self-check (build): Export a material using an appended glTF Material Output group and inspect the occlusion texture. Pass when: The occlusion texture is present in the glTF.
  - Sources: https://projects.blender.org/blender/blender/issues/164260

- **USD export makes a 30 fps animation play at 24 fps in Unreal** (`fm_blender_usd_export_missing_frames_per_second`; engine blender; platforms pc; code type python; game types any)
  - Symptom: A 30 fps Blender animation exported to USD imports into Unreal as 24 fps animation.
  - Fix: The export writes timeCodesPerSecond but omits framesPerSecond, which then defaults to 24. Add framesPerSecond to the USD file, or update to a Blender version that writes it.
  - Root cause: USD separates time codes per second from frames per second, and a missing framesPerSecond falls back to 24.
  - Self-check (build): Export a 30 fps scene to USD and read framesPerSecond. Pass when: framesPerSecond is 30 and the animation plays at the original speed.
  - Sources: https://projects.blender.org/blender/blender/issues/164371

### Wave 24 challenge nodes (12)

Added by Wave 24 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Rojo plugin turns very large integers into tables** (`fm_rojo_large_integers_decoded_as_tables`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: Values of 4294967296 or more arrive in Studio as tables instead of numbers after syncing through the Rojo plugin.
  - Fix: Update to the version with pull request 1255. Until then keep synced numeric properties below 4294967296 or set them in Studio.
  - Root cause: The plugin decoded integers at or above the 32-bit unsigned maximum with the table path.
  - Self-check (build): Sync a property with value 4294967296. Pass when: The property is a number equal to 4294967296.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1250, https://github.com/rojo-rbx/rojo/pull/1255

- **syncRules stop matching files outside the project folder** (`fm_rojo_syncrules_ignore_paths_outside_project`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: In Rojo 7.7.0, syncRules no longer match path files that live outside the project folder, a regression from pull request 1201 that the maintainer said was not deliberate.
  - Fix: Update to a release that restores outside-path matching, or move the files inside the project folder.
  - Root cause: Path matching was changed to be relative to the project root, which dropped paths that resolve outside it.
  - Self-check (build): Sync a project whose syncRules target a path outside the project folder. Pass when: The rule applies to that path.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1289

- **Error thrown in onJoin loses its message on the client** (`fm_colyseus_onjoin_error_message_not_sent_to_client`; engine colyseus; platforms web, mobile; code type js_ts; game types multiplayer)
  - Symptom: An error thrown in onJoin does not pass its message to the client.
  - Fix: Update to Colyseus 0.16.0 or later.
  - Root cause: The join rejection path dropped the error message before sending it.
  - Self-check (runtime): Throw an error with a message in onJoin and read the client rejection. Pass when: The client receives the message.
  - Sources: https://github.com/colyseus/colyseus/issues/732

- **Reloading a scene with a manually spawned NetworkObject hangs** (`fm_unity_ngo_scene_reload_hangs_with_manual_network_object`; engine unity_ngo; platforms pc, mobile, console, vr; code type csharp; game types multiplayer)
  - Symptom: Reloading a scene that contains a manually spawned NetworkObject hangs.
  - Fix: Check destroyWithScene combined with LoadSceneMode.Single, and wait for NetworkSceneManager completion events instead of Unity SceneManager events.
  - Root cause: Scene unload destroys network objects tied to the scene while code waits on the wrong completion signal.
  - Self-check (runtime): Reload the scene with the manually spawned object. Pass when: The reload completes and objects respawn.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/4095

- **Disabled traits marked fake user still run at start** (`fm_armory_disabled_traits_with_fake_user_still_run`; engine armory; platforms pc, web; code type haxe; game types any)
  - Symptom: Traits that are disabled but marked with fake user are still active when the game starts.
  - Fix: Update to the version with pull request 2335, or remove fake user from disabled traits.
  - Root cause: Fake user kept the trait referenced, and the startup path skipped the disabled check for it.
  - Self-check (runtime): Disable a trait with fake user and start the game. Pass when: The trait does not run.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2327, https://github.com/armory3d/armory_legacy/pull/2335

- **Disabling stop music at scene start does not persist** (`fm_gdevelop_stop_music_scene_option_not_saved`; engine gdevelop; platforms pc, web, mobile; code type visual_scripting; game types any)
  - Symptom: Turning off Stop music and sounds at the beginning of this scene does not persist after saving and reopening.
  - Fix: Update to the next version that saves the option, and recheck the setting after reopening the project.
  - Root cause: The scene option was not written to the project file.
  - Self-check (build): Disable the option, save, reopen, and inspect it. Pass when: The option stays disabled.
  - Sources: https://github.com/4ian/GDevelop/issues/7717

- **Caught out-of-range read makes later array_get calls throw** (`fm_gamemaker_yyc_stale_array_error_after_caught_out_of_range`; engine gamemaker; platforms pc; code type none; game types any)
  - Symptom: In YYC, after an out-of-range read of a struct member array is caught, every later array_get throws the stale error.
  - Fix: Update to the runtime with fix GMS2-Runner-Main#1251, or read a[i] directly instead of array_get.
  - Root cause: The error state from the caught read was not cleared, so later calls reported it again.
  - Self-check (runtime): Catch an out-of-range read, then call array_get on a valid index. Pass when: The later call succeeds.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/16504

- **Blink client listener throws when a reliable packet arrived before it connected** (`fm_blink_client_listener_misses_packet_queued_before_connect`; engine luau; platforms roblox; code type luau; game types multiplayer)
  - Symptom: On the Blink client (v1.0.0-pre.12), if a reliable server packet arrives before On() is connected, calling On() later throws "attempt to index nil with number" instead of delivering the queued packet. The server side was not affected.
  - Fix: Update to a Blink build that includes the fix to the generated client drain, and connect listeners as early as possible during client startup.
  - Root cause: The generated client drain read columns[1] and columns[2], but the client queue stores one column for a one-field event and none for a zero-field event; the column count must come from the event's data parameters.
  - Self-check (runtime): In a test, have the server fire a one-field and a zero-field reliable event, wait several seconds before connecting On() on the client, and check that both queued values are delivered. Pass when: Both listeners receive the queued packets without error.
  - Sources: https://github.com/1Axen/blink/issues/114

- **Blink cannot fire to players who were already in the server when its module loaded** (`fm_blink_players_present_before_server_module_loads_break_fires`; engine luau; platforms roblox; code type luau; game types multiplayer)
  - Symptom: If players are in the server before the Blink server module is required, fire and fire_list to them error with "attempt to index nil with 'unknown'", and fire_all and fire_except silently skip them.
  - Fix: Update to Blink pre.8 or later, which seeds its player map from Players:GetPlayers() when the module is required. Firing to a player who has left still errors, which the maintainer kept on purpose.
  - Root cause: The player map was filled only by PlayerAdded, so players who joined earlier had no entry.
  - Self-check (runtime): Start a server with a player already present, require the Blink server module afterwards, and fire a reliable event to that player and to all players. Pass when: Every present player receives the event.
  - Sources: https://github.com/1Axen/blink/issues/92

- **A validation error inside a Blink fire leaves partial bytes that corrupt the next batch** (`fm_blink_validation_error_in_fire_corrupts_batch`; engine luau; platforms roblox; code type luau; game types multiplayer)
  - Symptom: If a value fails validation inside a client fire, the bytes written before the error stay in the outgoing buffer, so the next reliable flush sends a corrupted batch. On the unreliable path the temporary 296-byte buffer was not restored after an error.
  - Fix: Update to a Blink build containing commit 788c83e, which catches the error internally, rolls the buffer back, and then rethrows it. Wrap fires of untrusted values in pcall on older versions.
  - Root cause: Writes went straight into the shared outgoing buffer with no snapshot, so an error mid-write left a partial packet behind.
  - Self-check (runtime): Fire an event with a value that fails validation inside pcall, then fire a valid event and decode it on the server. Pass when: The valid event decodes correctly.
  - Sources: https://github.com/1Axen/blink/issues/91

- **With drafts mode on, new scripts sync empty and CPU usage stays high** (`fm_rojo_drafts_mode_new_scripts_empty_high_cpu`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: With Team Create drafts mode enabled, a newly created script (for example compiled by roblox-ts) syncs as an empty script and CPU usage stays high, with a trace message spammed in the console.
  - Fix: Update Roblox Studio so it includes the drafts-mode fix, or turn drafts mode off while syncing. Parenting instances before setting other properties was also reported as a workaround.
  - Root cause: Setting a new script's source and then parenting it failed under drafts mode, and the sync kept retrying.
  - Self-check (build): With drafts mode enabled, add a new script file and sync it. Pass when: The script in Studio has the file's source and CPU usage returns to idle.
  - Sources: https://github.com/rojo-rbx/rojo/issues/897

- **Rojo sync floods the console with Live Scripting kick errors on Windows line endings** (`fm_rojo_live_scripting_crlf_illegal_atomic_operation`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: Syncing with Rojo while the Live Scripting beta is on floods the console with "Kicked from Live Scripting Session: Server received illegal atomic operation", and script source changes fail to apply. Only script sources show differences.
  - Fix: Set Workspace.EditorLiveScripting to Disabled and start a new Team Create session, or use a version where UpdateSourceAsync converts line endings to LF.
  - Root cause: Live Scripting only supported Unix-style line endings, so sources containing Windows carriage returns were rejected.
  - Self-check (log): Sync a project whose scripts use CRLF line endings with Team Create on and watch the output. Pass when: No illegal atomic operation errors appear and sources update.
  - Sources: https://github.com/rojo-rbx/rojo/issues/817

### Wave 26 challenge nodes (13)

Added by Wave 26 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Rojo server and Studio plugin refuse to connect because their protocol versions differ** (`fm_rojo_switching_versions_marketplace_plugin_protocol`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: Rojo reports that the dev server uses a different protocol version and is incompatible with the Studio plugin.
  - Fix: Pin the Rojo CLI in the project's tool manifest to the same version as the installed plugin, or install the matching rojo.rbxm plugin from the official Rojo release.
  - Root cause: The CLI server and the Studio plugin communicate over a versioned protocol. A release-candidate CLI can be newer than the plugin distributed through the Roblox store.
  - Self-check (build): In a preflight script, compare the Rojo version in the tool manifest with the version expected by the team, then open a test connection. Pass when: The plugin connects without a protocol mismatch.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1254

- **Wally installs a different package version than the developer intended** (`fm_wally_caret_version_installs_newer_package`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A Wally install brings in a different version of a Roblox package, and the developer cannot return to the expected older version.
  - Fix: Use an exact version requirement, such as sleitnick/knit@=1.4.7, for packages that must stay fixed.
  - Root cause: A caret requirement such as ^1.4.3 allows compatible newer versions rather than naming one exact release.
  - Self-check (build): After installing, compare the versions recorded in wally.lock and the installed package manifests with the versions expected by the project. Pass when: Every pinned package is installed at exactly the requested version.
  - Sources: https://github.com/UpliftGames/wally/issues/182

- **Renaming a Rojo-synced script deletes Studio objects stored with it** (`fm_rojo_script_children_deleted_on_rename`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: When a developer renamed a script in an external editor, Rojo deleted a related Studio object that was not defined in the Rojo project.
  - Fix: Keep assets separate from script files, or group a script and its children by creating a folder with the script's name and renaming the script to init.client.luau or init.server.luau inside it.
  - Root cause: Rojo treats the file system as the source of truth for the trees it manages and removes instances that are not represented there unless they are explicitly ignored.
  - Self-check (runtime): In a disposable test place, sync the project, rename a script, and compare the Studio hierarchy before and after. Pass when: No unmanaged assets disappear after the rename.
  - Sources: https://github.com/rojo-rbx/rojo/issues/506, https://github.com/rojo-rbx/rojo/issues/375

- **Modified Roblox package copies stop receiving automatic updates** (`fm_roblox_packages_modified_copy_stops_autoupdate`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A Roblox package is updated, but some copies in the game keep the old content, including old bugs.
  - Fix: Find modified package copies and either publish or undo their local changes, then restore automatic updating. Keep each copy's PackageLink object in place.
  - Root cause: Modifying a package instance disables its AutoUpdate property. Deleting or moving PackageLink turns the copy into a normal object.
  - Self-check (static): Scan the place for package copies and report those whose PackageLink is missing or whose AutoUpdate is disabled. Pass when: Every copy that should track the source package has a PackageLink and the expected package version.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/assets/packages.md

- **PixiJS fails to load in the Vite development server because of a CommonJS dependency** (`fm_pixi_vite_dev_commonjs_parse_svg_path`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: PixiJS 8.18.1 failed at runtime under the Vite development server because parse-svg-path could not be imported as a default module.
  - Fix: Update to a PixiJS version containing PR #12071, or add parse-svg-path to Vite's optimizeDeps.include.
  - Root cause: PixiJS imported parse-svg-path as an ES module default import, but parse-svg-path 0.1.2 was a CommonJS package. Vite's prebundling step creates the needed interop wrapper.
  - Self-check (build): Start the Vite development server in a clean browser test and wait for the game to render. Pass when: The game renders with no module import errors.
  - Sources: https://github.com/pixijs/pixijs/issues/12068

- **MonoGame build cannot find the content builder tool across multiple projects** (`fm_monogame_mgcb_tool_manifest_per_project`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: A MonoGame solution failed with a message to run dotnet tool restore when building content, even though the MGCB tool was restored, while calling mgcb directly worked.
  - Fix: Add the MGCB tool configuration to the .config/dotnet-tools.json file of every project that participates in the build.
  - Root cause: The build target appeared to choose its working directory from the project being built, not from the project containing the .mgcb content file.
  - Self-check (build): Run a clean dotnet build of the whole solution from the solution root. Pass when: Every project builds and its content is generated without tool-restore errors.
  - Sources: https://github.com/MonoGame/MonoGame/issues/9353

- **libGDX project fails to build with Java 21 because its Gradle version is too old** (`fm_libgdx_java21_gradle_version`; engine libgdx; platforms pc, web, mobile; code type java_kotlin; game types any)
  - Symptom: A newly generated libGDX project used Gradle 7.5.1, which does not support Java 21, so the build failed.
  - Fix: Upgrade the project's Gradle version. One developer confirmed that Gradle 8.5, libGDX 1.12.1 and Java 21 work together.
  - Root cause: Gradle versions support only certain Java versions, and the generated project was tied to an older Gradle release.
  - Self-check (build): Run the desktop and HTML builds in CI with the project's declared Java and Gradle versions. Pass when: All build targets complete successfully.
  - Sources: https://github.com/libgdx/libgdx/issues/7300

- **Blink network colors decode incorrectly because writer and reader use different ranges** (`fm_blink_color3_written_0_255_read_with_color3_new`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: Blink wrote Color3 channels to buffers as 0-255 values, but its reader reconstructed them with Color3.new, which expects values from 0 to 1.
  - Fix: Update Blink to v0.14.15 or later, which reads the serialized color with Color3.fromRGB, and regenerate the networking code.
  - Root cause: The encoder and decoder used incompatible numeric ranges for the same color data.
  - Self-check (runtime): Round-trip several colors with unequal red, green and blue channels through the generated serializer and compare each channel. Pass when: Every decoded channel matches the original within the precision of one byte.
  - Sources: https://github.com/1Axen/blink/issues/22

- **ByteNet sends CFrames to the server with the wrong orientation** (`fm_bytenet_client_to_server_cframe_orientation_malformed`; engine luau; platforms roblox; code type luau; game types multiplayer)
  - Symptom: A CFrame sent with ByteNet from the client arrived on the server with a different orientation, including when the CFrame was nested in a struct.
  - Fix: In ByteNet's CFrame writer, multiply the axis by the angle before copying the axis components into rx, ry and rz.
  - Root cause: The writer copied the axis components before scaling the axis by the rotation angle, so the angle was omitted from the transmitted data.
  - Self-check (runtime): Serialize and deserialize several CFrames with different positions and rotations, both directly and inside a struct. Pass when: Decoded positions and rotations match the originals within floating-point tolerance.
  - Sources: https://github.com/ffrostfall/ByteNet/issues/15

- **Roact leaves old children in place when an update changes children to nil** (`fm_roact_nil_children_do_not_remove_children`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: While upgrading Rojo to Roact 1.0, updating an element from having children to nil children left the previous children mounted.
  - Fix: Use a Roact version containing the fix from PR #210. On the affected version, initialize the conditional children variable to an empty table instead of nil.
  - Root cause: A performance change had introduced the regression. Passing an empty table removed the old children, but nil did not.
  - Self-check (runtime): Mount a Roact element with a child, update it with nil children, and in a separate case update it with an empty table. Pass when: The old child is removed in both cases.
  - Sources: https://github.com/Roblox/roact/issues/209

- **Roblox Studio cannot open places serialized by older Lune versions because of UniqueID collisions** (`fm_lune_place_serialization_uniqueid_collision`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: Places serialized with older Lune versions crashed Roblox Studio with RBXCRASH: UniqueID collision detected.
  - Fix: Upgrade Lune to 0.7.6 or later and regenerate the affected place.
  - Root cause: Lune 0.7.2 removed UniqueIDs and similar data when serializing models, but place serialization still retained them. Transferring objects between files could also cause conflicts.
  - Self-check (build): Generate a place with Lune, transfer objects from another file into it, serialize it and inspect the resulting UniqueIDs. Pass when: No two instances share a UniqueID, including instances copied between files.
  - Sources: https://github.com/lune-org/lune/issues/69

- **libGDX HTML build fails when the generator and libGDX version expect different GWT releases** (`fm_libgdx_gwt_version_mismatch_html_build`; engine libgdx; platforms web; code type java_kotlin; game types any)
  - Symptom: A libGDX project created by gdx-setup failed to compile for HTML with an error that setProperty(Object, String, double) was undefined for JsUtils.
  - Fix: Generate new projects with gdx-liftoff, which replaced gdx-setup, and pin a stable libGDX release compatible with the selected GWT version.
  - Root cause: gdx-setup had moved to GWT 2.10.0 before an official libGDX release supported that GWT version.
  - Self-check (build): Run the HTML build in a clean environment using the pinned dependency versions. Pass when: The HTML build compiles without missing-method errors.
  - Sources: https://github.com/libgdx/libgdx/issues/7283

- **GameMaker command-line builds ignore the configured HTML5 runtime** (`fm_gamemaker_cli_html5_custom_runtime_ignored`; engine gamemaker; platforms web; code type unknown; game types any)
  - Symptom: A command-line GameMaker build used the standard HTML5 runtime even though local_settings.json specified a custom runtime path.
  - Fix: Update to GameMaker IDE v2024.1300.0.784 and runtime v2024.1300.0.789, or a later version.
  - Root cause: Not stated in the source.
  - Self-check (build): Run the command-line HTML5 build with a custom runtime and check the build log for the HTMLRunner path it selected. Pass when: The log shows the configured runtime path.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/8292

### Wave 29 challenge nodes (8)

Added by Wave 29 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Knit RemoteEvents can drop events for clients that are not ready yet** (`fm_knit_remote_event_queue_exhausted_for_unready_clients`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A client misses RemoteEvent calls, and the output shows that the remote event invocation queue was exhausted and events were dropped.
  - Fix: Do not fire client events before that client has connected its handler, or update the communication library to a version that addresses the queue. Events fired before the client connects are queued, and the queue has a size limit.
  - Root cause: Events for a client that has not connected yet are queued until it connects. When the queue limit is reached, later events for that client are dropped.
  - Self-check (runtime): Fire events during client startup and watch for queue exhausted warnings and missing events. Pass when: No events are dropped during client startup.
  - Sources: https://github.com/Sleitnick/Knit/issues/205

- **Luau string.format with %c and 0 returns an empty string** (`fm_luau_string_format_c_zero_returns_empty_string`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: Formatting a zero byte with %c produces an empty string instead of a one-character string, which can shorten binary strings.
  - Fix: Do not expect string.format("%c", 0) to produce a null character. It returns an empty string, matching Lua 5.1. Build binary data with a method that preserves zero bytes, such as the buffer library, when a zero byte must be kept.
  - Root cause: Luau follows Lua 5.1 format behavior, where %c with 0 yields a zero-length string.
  - Self-check (runtime): Format zero bytes and check the resulting string length. Pass when: Binary output keeps zero bytes and has the expected length.
  - Sources: https://github.com/luau-lang/luau/issues/1650

- **The three.js WebGPURenderer WebGL2 fallback never deletes GL programs, shaders or vertex arrays** (`fm_threejs_webgl2_fallback_never_deletes_programs_or_vaos`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: An app using WebGPURenderer on a device without WebGPU, such as older iOS, keeps accumulating GL programs, shaders and vertex arrays as materials and geometries come and go.
  - Fix: Update to a three.js version that calls program destruction on the fallback backend, and until then avoid frequent creation and disposal of materials on the fallback path, or reuse materials.
  - Root cause: WebGPURenderer uses its WebGL2 fallback backend when WebGPU is unavailable. destroyProgram was implemented but never called, and the legacy WebGLRenderer reference-counted release path does not run on the fallback.
  - Self-check (runtime): Patch the public WebGL2RenderingContext prototype to count created and deleted programs, shaders and vertex arrays, create and dispose materials repeatedly on the fallback, and compare counts. Pass when: Deleted program, shader and vertex array counts rise with disposals.
  - Sources: https://github.com/mrdoob/three.js/issues/34597

- **A three.js WebGPURenderer geometry frees its buffers only on its first dispose** (`fm_threejs_geometry_buffers_freed_only_on_first_dispose`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: A geometry that is disposed, rendered again and disposed again keeps its GPU buffers, and memory grows when tiles are unloaded and shown repeatedly.
  - Fix: Update three.js to a version that resets geometry initialization on dispose, or avoid relying on reusing a disposed geometry until then.
  - Root cause: initGeometry adds a dispose listener that removes itself, and nothing resets the initialized flag, so the second dispose has no listener. Rendering again re-uploads attributes, and the strong memory map keeps them alive.
  - Self-check (runtime): Dispose a geometry, render it, dispose it again, and compare GPU buffer counts and renderer memory. Pass when: Each dispose frees the geometry buffers, including after reuse.
  - Sources: https://github.com/mrdoob/three.js/issues/34646

- **Rojo 7.7.0 sourcemap --absolute writes Windows UNC paths that break luau-lsp require types** (`fm_rojo_sourcemap_absolute_unc_paths_break_luau_lsp_requires`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: After generating a sourcemap with --absolute on Windows using Rojo 7.7.0, luau-lsp shows broken types for requires.
  - Fix: Update Rojo to a release that writes normal drive paths again, or generate the sourcemap without --absolute if absolute paths are not needed.
  - Root cause: Rojo 7.7.0 changed absolute paths to the UNC form //?/C:/ instead of C:/, which luau-lsp did not match. The release candidate 7.7.0-rc.1 was not affected.
  - Self-check (runtime): Generate the sourcemap with --absolute on Windows and check require types in luau-lsp. Pass when: Require types resolve in luau-lsp.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1291

- **Luau -O2 can read an upvalue after a call that writes it when the function is inlined** (`fm_luau_o2_inlined_upvalue_read_sees_later_write`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: An expression such as n + h(), where h writes n, gives a different result at optimization level 2 than at levels 0 and 1.
  - Fix: Avoid depending on evaluation order between an upvalue read and a call that writes that upvalue, or check results at the optimization level used in production. The difference appeared only when the calling function was inlined into the scope that owns the upvalue.
  - Root cause: At -O2, inlining the caller into the scope that owns the upvalue changed when the left operand was read relative to the call on the right.
  - Self-check (runtime): Run the same code at -O0, -O1 and -O2 and compare results for expressions that read an upvalue and call a function that writes it. Pass when: Results match across optimization levels.
  - Sources: https://github.com/luau-lang/luau/issues/3253

- **An error inside a Promise finally handler can hide a timeout rejection from later catch handlers** (`fm_promise_error_in_finally_swallows_timeout_rejection`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A promise with :timeout() appears to yield forever: the catch handler never runs when the finally handler throws.
  - Fix: Update the Promise library to a version that fixes finally error propagation, and keep finally handlers from throwing.
  - Root cause: An error thrown in the finally handler propagated into the Promise library internals and stopped execution, so the timeout rejection never reached later catch handlers.
  - Self-check (runtime): Time out a promise whose finally handler throws an error, and check the catch handler runs. Pass when: The timeout rejection reaches the catch handler even when finally throws.
  - Sources: https://github.com/evaera/roblox-lua-promise/issues/96

- **OpenGL ES draws nothing when a malloc vertex array is uploaded with sizeof the pointer** (`fm_ios_sizeof_malloc_pointer_uploads_wrong_vertex_buffer_size`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: Geometry renders when vertices are a static array, but not when the same vertices are allocated with malloc.
  - Fix: Pass the byte size of the vertex data, such as sizeof(Vertex) times the vertex count, to glBufferData instead of sizeof the pointer.
  - Root cause: sizeof on a static array is the size of the array, but sizeof on a pointer is only the size of the pointer, so glBufferData uploads too few bytes.
  - Self-check (runtime): Upload the same vertices once from a static array and once from a malloc pointer, and compare the size passed to glBufferData with the data size. Pass when: Both uploads pass the full vertex data size and both draw the object.
  - Sources: https://stackoverflow.com/questions/13112452, https://stackoverflow.com/a/13112812, Attribution: Stack Overflow question 13112452 by 1781344; answer 13112812 by 1738119; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/13112452; content paraphrased

### Wave 32 challenge nodes (7)

Added by Wave 32 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Rojo duplicates an rbxm file in Studio on the first sync when its folder ignores unknown instances** (`fm_rojo_rbxm_duplicates_on_first_sync_with_ignore_unknown_instances`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: An rbxm file appears twice in Studio after syncing, when the folder linked in default.project.json contains an init.meta.json with ignoreUnknownInstances set to true. It happens only on the first sync of the file.
  - Fix: Update to a Rojo version that fixes the duplicate. Until then, check the folder after the first sync and delete the duplicate, or avoid ignoreUnknownInstances on folders that contain rbxm files.
  - Root cause: On the first sync, the rbxm content was added even though an instance from that file was already present, because unknown instances were ignored.
  - Self-check (runtime): Sync a project whose linked folder has an rbxm and an init.meta.json with ignoreUnknownInstances true, into a fresh place, and count the instances. Pass when: The rbxm content appears once after the first sync.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1114

- **Roblox Assistant makes a requested change at edit time instead of during play** (`fm_roblox_assistant_acts_at_edit_time_instead_of_run_time`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Asking Assistant to change something, such as the time of day, changes the place in the editor, but the change does not happen when the game runs.
  - Fix: Ask Assistant to insert a script that takes the action at run time, for example "add a script to make the time of day 8:00 AM" instead of "make the time of day 8:00 AM".
  - Root cause: Assistant sometimes confuses edit time and run time, and when asked to take an action it likely biases towards doing it at edit time.
  - Self-check (runtime): Ask Assistant for a gameplay change, then playtest and check whether the change happens during play. Pass when: The change happens at run time through a script.
  - Sources: https://create.roblox.com/docs/assistant/prompt-engineering

- **Roblox Assistant procedural model generation hits a rolling limit or rejects a combined prompt** (`fm_roblox_assistant_procedural_model_limit_and_image_input`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Procedural model generation stops working after many requests, or a request that includes both text and an image is not accepted as intended.
  - Fix: Plan for up to 50 procedural models within a 24-hour rolling window; the limit updates continuously based on the past 24 hours. Send /generate_mesh either a text prompt or an image, not both. For image input, use PNG images with good lighting, a clear focus, a simple background, and isometric or 3/4 angles.
  - Root cause: Generation is limited per rolling 24-hour window, and /generate_mesh accepts a text prompt or an image but not both in the same request.
  - Self-check (runtime): Send a generate request with both text and an image, and track the number of generations in the past 24 hours. Pass when: Requests use one input type, and generation stays within the rolling limit.
  - Sources: https://create.roblox.com/docs/assistant/guide, https://create.roblox.com/docs/assistant/prompt-engineering

- **Roblox Assistant chat history conflicts when Studio is open on multiple devices** (`fm_roblox_assistant_chats_conflict_across_devices`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Assistant conversations change unexpectedly or conflict when the same place is open in Studio on more than one device.
  - Fix: Work in one chat at a time when Studio is open on multiple devices, because chat history syncs through the cloud. Remember that chats are scoped to the place, and deleted chats cannot be recovered.
  - Root cause: Chat history syncs through the cloud, so edits from multiple devices can conflict.
  - Self-check (runtime): Open the same place on two devices, use Assistant chats on both, and check whether the history stays consistent. Pass when: Chat history stays consistent when only one chat is used at a time.
  - Sources: https://create.roblox.com/docs/assistant/guide

- **Clients fail to spawn network objects locally when NetworkObject components were added to objects at runtime** (`fm_unity_ngo_networkobject_added_at_runtime_breaks_client_spawn_hash`; engine unity_ngo; platforms pc; code type csharp; game types multiplayer)
  - Symptom: A host spawns many objects during play, and a joining client logs errors about a suspicious hash id and does not spawn those objects locally. Regenerating the network prefab list does not help, and turning scene management on does not help.
  - Fix: Create network prefabs in the editor, with the NetworkObject component already on the prefab, and register them in the network prefab list. Do not build objects in code and add the NetworkObject component at runtime, which is not supported. Warnings about destroying spawned objects during shutdown can be ignored, and current versions no longer log them.
  - Root cause: A NetworkObject added at runtime has no prefab hash that clients know, so the client cannot match the spawn message to a registered prefab.
  - Self-check (runtime): Join a client after the host has spawned objects that were created in code with a runtime-added NetworkObject, then repeat with editor-made prefabs registered in the prefab list. Pass when: The client spawns every host object locally and logs no missing-hash errors.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3911

- **An RPC sent from OnNetworkSpawn fails with "The given key was not present in the dictionary" after upgrading Netcode for GameObjects** (`fm_unity_ngo_rpc_in_onnetworkspawn_key_not_found_without_scene_management`; engine unity_ngo; platforms pc; code type csharp; game types multiplayer)
  - Symptom: After upgrading to 2.6.0 or 2.7, sending an RPC from a spawned NetworkBehaviour, in the same frame as OnNetworkSpawn, throws a KeyNotFoundException naming that behaviour. Downgrading to 2.5.1 makes it work again.
  - Fix: Move RPCs that target other NetworkBehaviours on the same NetworkObject into OnNetworkPostSpawn, so every NetworkBehaviour is initialized first. The maintainers also found that turning scene management on avoided the error, and offered a temporary branch build for projects that keep scene management disabled.
  - Root cause: The RPC is sent before all NetworkBehaviours on the object are registered, so the lookup by behaviour key fails. The timing changed after 2.5.1.
  - Self-check (runtime): Spawn a prefab whose child NetworkBehaviour sends an RPC during OnNetworkSpawn, with scene management disabled, on Netcode 2.6 or later. Pass when: The RPC is delivered and no KeyNotFoundException is logged.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3742

- **Colyseus RoomPlugin lifecycle hooks never run in the first room when the room defines onUncaughtException** (`fm_colyseus_plugin_hooks_skipped_in_first_room_with_exception_handler`; engine colyseus; platforms web; code type js_ts; game types multiplayer)
  - Symptom: A plugin's onJoin hook is skipped, with no error, in the first room created for a room class that defines onUncaughtException. Later rooms of the same class run the hook. Without onUncaughtException, every room runs it.
  - Fix: Update Colyseus past 0.18.9 so plugin hooks are installed before the exception handler wraps the room. Until then, check that plugin hooks actually ran in the first room, or avoid relying on plugin hooks in a room class that defines onUncaughtException.
  - Root cause: The constructor wraps onUncaughtException before __init() calls setupRoomPlugins, so the first room keeps lifecycle hooks that do not include the plugin hooks.
  - Self-check (runtime): Define a plugin with onJoin and a room with onUncaughtException, create two rooms, and record which rooms ran the plugin hook. Pass when: The plugin hook runs in both the first and the second room.
  - Sources: https://github.com/colyseus/colyseus/issues/988

### Wave 34 Thin-Coverage Challenge Playbook & Micro-Insights

#### Agent-written saves, tables, and data files can silently drop entries unless deterministic integrity checks run (consider_but_test) (`ch_agent_deterministic_integrity_check_for_written_saves_and_data`)
- **Symptom:** A migration or content-edit PR passes JSON/compile validation yet silently deletes dozens of existing items, quests, or save fields.
- **Fix:** Run a deterministic pre/post integrity script on every agent-edited data file asserting: (1) valid schema parse, (2) row/key count did not drop unexpectedly without an explicit deletion allowlist, (3) every existing ID/key is conserved or explicitly migrated, and (4) round-trip save load/save preserves checksum.
- **Micro-insights:**
  - Tagged `consider_but_test` (D17.5-014): benchmark false-positive rate and caught-truncation rate across 20 agent data-edit tasks before making hard-blocking on every file type.
  - Syntax validity (`json.loads`) never catches silent row truncation—conservation of existing IDs does.
- **Self-check (static):** Run a pre/post diff validator on agent-modified JSON/JSONL/CSV game data asserting `len(new_ids) >= len(old_ids)` and `old_ids - new_ids == explicit_deletions`.
- **Sources:** [1](https://github.com/smallsteps-works/grok-bot-gamer/pull/50)

#### Reset to a fresh-context diagnosis-first agent after 2–3 failed fix attempts to break stuck loops (consider_but_test) (`ch_agent_fresh_context_diagnosis_after_repeated_failed_fixes`)
- **Symptom:** An agent repeatedly edits the same function or flips back and forth between two broken patches while test failures remain unchanged.
- **Fix:** Enforce a hard retry cap (2–3 failed attempts on the same error signature): stop patching, spawn a fresh-context agent given ONLY the minimal failing reproduction, error log, and relevant source files (no prior failed reasoning), require a root-cause hypothesis + falsifiable check before any new edit.
- **Micro-insights:**
  - Tagged `consider_but_test` (D17.5-015 / D17.5-005): compare stuck-loop escape rate and token cost of fresh-context reset at 2 vs 3 failures against continued in-thread debugging.
  - Passing the failed agent's chat history re-anchors the second agent on the same wrong mental model—pass only artifacts (repro + stderr + code).
- **Self-check (runtime):** Track consecutive identical test-failure signatures in the agent harness and assert automatic escalation to a fresh-context diagnosis turn after N=2 failed patches.
- **Sources:** [1](https://github.com/smallsteps-works/grok-bot-gamer/pull/50)

#### Blinded alternate-route independent verification catches shared blind spots missed by self-checks (`ch_agent_blinded_alternate_route_verification_gate`)
- **Symptom:** Review passes green on paper yet the shipped game still fails on device, violates a live platform rule, or cites details invented from a question instead of an answer.
- **Fix:** Per Protocol 27, blind the rechecking agent to the first agent's answer and rationale (give it only the task, goal, and finished artifact) and verify by an alternate objective route: running the game instead of reading code, reading live official docs instead of summaries, or checking raw source answers before seeing drafts. Turn every confirmed failure into a permanent regression test.
- **Micro-insights:**
  - In Wave 34 blind verification of 60 grounding-flagged local-AI drafts, reading the raw source answer first caught 11 real hallucinations/API typos that looked plausible in the draft alone.
  - Every confirmed failure should append to an append-only regression suite so the same class of mistake never recurs silently.
- **Self-check (static):** Verify the verification harness strips author rationale from reviewer prompts and logs an alternate-route check plus regression-test append on any confirmed failure.
- **Sources:** [1](https://github.com/smallsteps-works/grok-bot-gamer/pull/50)

#### Agents hallucinate deprecated engine APIs from training priors unless pinned version + compile-lint gate runs (`ch_agent_outdated_engine_api_version_drift_guard`)
- **Symptom:** Generated scripts look idiomatic but fail to compile, trigger deprecation warnings, or silently misbehave on the project's actual engine version.
- **Fix:** Pin the exact target engine/SDK version in a one-page project manifest loaded before codegen, maintain a short banned-deprecated-API lint list per engine, and run a headless compile/typecheck (e.g., `luau-analyze`, `tsc`, `cargo check`, `godot --headless --check-only`) on every generated file.
- **Micro-insights:**
  - Deterministic compiler/linter checks catch version drift far more reliably than adding long 'do not use X' prose to agent prompts.
  - Whenever an agent invents a deprecated API in a real project, add a 1-line regex/linter rule for that API so it can never slip in again.
- **Self-check (static):** Run engine-specific headless compile/analyze (`luau-analyze`, `tsc --noEmit`, `cargo check`) plus deprecated-API grep in CI and fail on any deprecation error.
- **Sources:** [1](https://create.roblox.com/docs/animation/using) [2](https://github.com/phaserjs/phaser/issues/6856)

#### Agents mix Y-up/Z-up, degrees/radians, and top-left/bottom-left origins without a single coordinate contract (`ch_agent_coordinate_system_and_unit_convention_manifest`)
- **Symptom:** Imported meshes face backwards, hex/isometric tile clicks land on the wrong row, or procedural Box2D/Matter polygons invert winding.
- **Fix:** Declare a 5-line coordinate and unit contract at the top of the project architecture doc (up axis, forward axis, handedness, angle unit, 2D origin, meters-per-unit) and ship round-trip unit tests for every world<->screen and import<->engine conversion helper.
- **Micro-insights:**
  - Name angle variables explicitly with `_rad` or `_deg` suffixes (e.g., `yaw_rad`, `fov_deg`) so agents never pass degrees into `math.sin`.
  - One shared `Coords` utility module with round-trip tests prevents scattered ad-hoc Y-flips across rendering, input, and physics.
- **Self-check (runtime):** Run round-trip unit tests (`screenToWorld(worldToScreen(p)) == p`, positive CCW polygon area, known forward-vector rotation) in CI.
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/4891) [2](https://stackoverflow.com/q/7546117)

#### Automated agent playtests report false passes when assertions only check 'process exited 0' (`ch_agent_playtest_false_pass_assertion_hardening`)
- **Symptom:** CI playtest says 'PASSED' while a human opening the build sees a blank canvas, stuck input, or broken score loop.
- **Fix:** Require every automated playtest to assert at least four objective invariants: (1) zero uncaught errors/console error spam, (2) non-blank rendered frame (pixel variance > threshold), (3) measurable gameplay state delta after simulated input (player moved, score/timer advanced), and (4) clean teardown.
- **Micro-insights:**
  - A single black-screen frame has pixel variance = 0; checking `stdDev(framebuffer) > 5` catches black-screen XR/WebGL bugs automatically.
  - Always verify the playtest FAILS when you intentionally break the tested mechanic (mutation/negative check) before trusting a green pass.
- **Self-check (runtime):** Run the automated playtest and assert: zero stderr/console errors, non-uniform rendered screenshot variance > 5, and positive player-position/state delta after input.
- **Sources:** [1](https://github.com/smallsteps-works/grok-bot-gamer/pull/50)

#### Unity NGO spawning prefabs from in-scene NetworkObject inside OnClientConnectedCallback races and throws duplicate NetworkObjectId (`ch_unity_ngo_in_scene_networkobject_spawn_duplicate_id_race`)
- **Symptom:** Joining a multiplayer session or additively loading a level throws duplicate `NetworkObjectId` errors or fails to spawn player/scene objects on clients.
- **Fix:** Do not trigger gameplay prefab spawns from raw `OnClientConnectedCallback` RPCs before scene sync finishes; gate server-authoritative spawning on `NetworkManager.SceneManager.OnLoadEventCompleted` and keep spawn authority strictly on the server/host.
- **Micro-insights:**
  - Agents frequently place spawn RPCs in `OnClientConnectedCallback` because it works in single-host editor playtests, then breaks under ParrelSync or NetworkSimulator latency.
  - Always test additive scene loading with artificial 100–200 ms latency in Unity's `NetworkSimulator`.
- **Self-check (runtime):** Run a 2-client ParrelSync/headless test with 150 ms simulated latency loading an additive scene and assert zero duplicate `NetworkObjectId` errors.
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/4087)

#### Unity NGO calling TrySetParent() and NetworkTransform.Teleport() multiple times in one frame corrupts InLocalSpace transforms (`ch_unity_ngo_multiple_reparent_teleport_local_space_corruption`)
- **Symptom:** Equipped weapons, carried objects, or boarded vehicles snap to wrong offsets or drift wildly on remote clients after rapid parent swaps.
- **Fix:** Coalesce reparent and teleport state changes so each `NetworkObject` executes at most one authoritative `TrySetParent()` + `Teleport()` pair per network tick (deferring intermediate state swaps inside a single server tick handler).
- **Micro-insights:**
  - Derived classes calling base `TrySetParent()` and then overriding parent again in the same frame silently trigger this multi-reparent corruption.
  - Log a debug warning if `TrySetParent` or `Teleport` is called twice on the same `NetworkObjectId` within one `NetworkTimeSystem.Tick`.
- **Self-check (runtime):** Run a multiplayer test rapidly swapping an item between two players and assert client vs server world position delta stays < 0.01 m after settle.
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3653)

#### Unity NGO Distributed Authority sessions created by WebGL hosts fail peer joins without WebSocket transport parity (`ch_unity_ngo_webgl_distributed_authority_session_join_failure`)
- **Symptom:** WebGL host shows 'Connected' and 'Listening', yet no other browser or desktop client can join the session.
- **Fix:** Configure `UnityTransport` with `UseWebSockets = true` (and Relay/WebSocket protocol) consistently on BOTH host and joining builds for any WebGL-accessible session, and run a 2-browser headless join smoke test before shipping.
- **Micro-insights:**
  - Browsers cannot open raw UDP sockets; a WebGL peer requires WebSockets/WSS over TLS on every participating endpoint.
  - Do not treat host `IsListening == true` as proof that a session is joinable—always verify a second peer completes handshake.
- **Self-check (runtime):** Host a session from a WebGL build and connect a second browser client; assert both reach `OnClientConnectedCallback` and exchange one synced variable.
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/4111)

#### Unity Multiplayer Tools package introduces per-frame GC string allocations if left active in release builds (`ch_unity_ngo_multiplayer_tools_gc_string_allocation_spike`)
- **Symptom:** Periodic GC frame-time spikes appear as soon as Multiplayer Tools is added to a Unity NGO project, hurting mobile and VR smoothness.
- **Fix:** Update to the resolved NGO/Multiplayer Tools release, disable runtime network-profiler/metric hooks in non-development release builds (`#if DEVELOPMENT_BUILD`), and gate releases with a Profiler GC-allocation budget check.
- **Micro-insights:**
  - Even small per-frame string allocations (e.g., metric labels) accumulate rapidly at 60–90 FPS and trigger Gen0/Gen1 GC pauses on mobile.
  - Always profile release builds—not just Editor Play Mode—when measuring multiplayer GC allocations.
- **Self-check (measure):** Profile a 60-second release-build multiplayer session and assert per-frame managed GC allocations from networking stay at 0 B/frame steady-state.
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/2896)

#### Bevy Replicon custom write functions must see prior confirmed tick before `confirm_mutate_tick` advances (`ch_bevy_replicon_confirm_mutate_tick_ordering_in_write_fn`)
- **Symptom:** Client-side prediction or custom component interpolation computes zero tick delta or drops out-of-order updates inside custom `write` handlers.
- **Fix:** Use a `bevy_replicon` version containing the #748 ordering fix (updating `confirm_mutate_tick` *after* applying mutations in `apply_mutate_messages`), and read the incoming message tick separately from the prior confirmed `ServerMutateTick`.
- **Micro-insights:**
  - Distinguishing `prior_confirmed_tick` from `incoming_message_tick` is essential for deterministic client rollback and snapshot interpolation.
  - Write a unit test feeding two sequential mutate messages into a custom `write` fn and asserting `ServerMutateTick` equals `t0` while applying `t1`.
- **Self-check (runtime):** Run a `cargo test` feeding ticks `t0` then `t1` into a custom `bevy_replicon` write function and assert `ServerMutateTick` reports `t0` during `t1` application and `t1` afterward.
- **Sources:** [1](https://github.com/simgine/bevy_replicon/issues/748)

#### Bevy Replicon interest management and receive metadata should use ClientVisibility getters and DeferredEntity (`ch_bevy_replicon_client_visibility_getter_and_deferred_userdata`)
- **Symptom:** Custom visibility crates or replication-metadata systems fail to compile or duplicate entity-tracking tables unnecessarily.
- **Fix:** Query per-client entity visibility through `ClientVisibility`'s public getter API (added in PR #752) and queue post-receive metadata/userdata handling via `DeferredEntity` inside custom receive/removal hooks.
- **Micro-insights:**
  - `DeferredEntity` lets custom receive hooks enqueue structural ECS changes safely without needing raw `World` access during packet decoding.
  - Always test interest-management enter/leave visibility transitions so hidden entities despawn cleanly on remote clients without leaking state.
- **Self-check (runtime):** Run a `cargo test` toggling `ClientVisibility` for a client entity and asserting `ClientVisibility` getter reflects enter/leave state and deferred commands execute cleanly.
- **Sources:** [1](https://github.com/simgine/bevy_replicon/issues/732) [2](https://github.com/simgine/bevy_replicon/issues/776)

## Wave 41: Challenge Playbook & Micro-Insights

### An automated Roblox Studio edit cannot be undone as one step or happens during a playtest (`ch_roblox_agent_plugin_edits_without_undo_recording`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A plugin or agent changes many objects in Studio, and the creator cannot undo the whole change, or the edit runs when Studio cannot record it.
- **Root cause:** Studio plugins must group their changes with ChangeHistoryService recordings. TryBeginRecording returns nil when a recording cannot start, such as during a solo playtest.
- **Fix:** Call ChangeHistoryService:TryBeginRecording() before making changes and stop without editing if it returns nil. Finish with ChangeHistoryService:FinishRecording(), using Enum.FinishRecordingOperation.Commit on success or Enum.FinishRecordingOperation.Cancel to revert a failed edit. ChangeHistoryService has no effect at runtime.
- **Self-check (runtime):** Run the editing tool in edit mode and then undo once; run it again with a forced error midway, and once during a solo playtest; compare the scene before and after. Pass when: One undo reverts the whole successful edit, the failed edit leaves no partial changes, and the playtest run makes no edits.
- **Micro-insights:** Synopsis: Safe and verifiable automated production changes (syn_D17_5_w41). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_studio_mcp_agent_write_safety`: Combine undo recordings with checks on which place an agent edits.; `pairs_with` `fm_roblox_revert_overwritten_by_collaborator_autosave`: Undoing an edit can still conflict with other collaborators.
- **Playbooks:** [roblox/TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/ChangeHistoryService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox automated tests in a development place change live player data (`ch_roblox_dev_place_shares_production_datastores`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An agent or tester runs a playtest in a separate development place, and afterward real players' saved data has test values.
- **Root cause:** Data stores are shared by all places in the same Roblox game. Separate places are not separate data environments.
- **Fix:** Put each development and testing environment in its own Roblox game. Keep an explicit allowlist of game identifiers where automated tests may write saved data, and refuse destructive test actions when game.GameId is not on that list.
- **Self-check (static):** Run the test launcher against configuration entries for development and production identifiers, with storage mocked, and assert that only development identifiers permit writes. Pass when: Tests write only to the development game's data, and a production identifier blocks the test before any write.
- **Micro-insights:** Synopsis: Safe and verifiable automated production changes (syn_D17_5_w41). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_studio_mcp_open_cloud_permissions_live_data`: Both protect live player data from automated tools.; `constrains` `ch_roblox_datastore_scope_partitions_keys_and_defaults_to_global`: Environment separation should be considered together with data store partitioning.
- **Playbooks:** [roblox/TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/projects/file-based-workflows), [2](https://create.roblox.com/docs/reference/engine/classes/DataModel)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Fixing one copied Roblox script leaves the same bug in its copies (`ch_roblox_copied_scripts_do_not_receive_later_fixes`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An agent fixes a coin or door script, but other coins or doors that received a copy of the original script still show the bug.
- **Root cause:** Copying a script creates an independent copy, so later edits do not propagate to the other copies.
- **Fix:** Put shared behavior in a ModuleScript and attach it to instances through CollectionService tags, or maintain one script and link instances with tags. Keep server-only modules in ServerScriptService or ServerStorage.
- **Self-check (static):** Scan scripts for identical or near-identical duplicated source, and run the same behavior test against every instance carrying the tag. Pass when: All tagged instances use the shared module and pass the behavior test.
- **Micro-insights:** Synopsis: Safe and verifiable automated production changes (syn_D17_5_w41). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_shared_module_server_branch`: Shared modules must separate server and client behavior.; `pairs_with` `ch_roblox_agent_plugin_edits_without_undo_recording`: An automated fix should find every copy and remain undoable.
- **Playbooks:** [roblox/TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/projects/file-based-workflows), [2](https://create.roblox.com/docs/reference/engine/classes/CollectionService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox editable meshes work in Studio but fail in the published game (`ch_roblox_editable_mesh_fails_only_in_published_game`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A procedural terrain or damage system using EditableMesh works during Studio development, but creating the mesh fails after publishing or on a lower-memory device.
- **Root cause:** Editable mesh APIs are disabled by default in published games, loading existing assets requires permission, and client devices have memory budgets that Studio does not apply in the same way.
- **Fix:** Enable Allow Mesh / Image APIs in the experience security settings when the game needs it, and use assets owned by or shared with the game owner. Wrap creation in pcall, handle a nil result from AssetService:CreateEditableMeshAsync() with a fallback mesh, keep meshes fixed size when possible, and call EditableMesh:Destroy() when finished.
- **Self-check (runtime):** Run the system in a published test experience, and in a mocked test simulate an error, a nil result and repeated creation; assert that every created editable mesh is destroyed after use. Pass when: The published test shows the mesh or the fallback, and no editable mesh remains after repeated cycles.
- **Micro-insights:** Synopsis: Safe and verifiable automated production changes (syn_D17_5_w41). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_http_requests_disabled_by_default`: Both depend on experience security settings.; `pairs_with` `ch_roblox_asset_privacy_grants_are_irreversible`: Review asset permissions before granting access.
- **Playbooks:** [roblox/TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md#wave-41-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/EditableMesh), [2](https://create.roblox.com/docs/reference/engine/classes/AssetService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Phaser assets fail to load after a generated script changes the loader path (`ch_phaser_loader_path_missing_trailing_slash`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** After an agent sets the loader's path or base URL directly, images and audio fail to load because the requested addresses join the folder and file name together.
- **Root cause:** LoaderPlugin.path and LoaderPlugin.baseURL must end with a slash when assigned directly.
- **Fix:** Use this.load.setPath() and this.load.setBaseURL(), which add the trailing slash, and set them before queuing the files that should use them. Reset the path between groups of assets stored in different folders.
- **Self-check (runtime):** Queue files from two folders with and without trailing slashes, record the requested URLs, and fail the test on any loader error. Pass when: Every requested URL contains exactly one slash between the folder and the file name, and all files load.
- **Micro-insights:** Synopsis: Safe and verifiable automated production changes (syn_D17_5_w41). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `fm_import_model_texture_files_not_alongside`: Both prevent an asset from being found at the expected path.; `pairs_with` `ch_phaser_skip_unready_shaders_hides_objects_from_agent_screenshots`: Check loading errors and shader readiness when objects are missing from a screenshot.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/loader/LoaderPlugin.js), [2](https://github.com/phaserjs/phaser/blob/v4.3.0/src/scene/Scene.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Phaser screenshot checks miss objects that are waiting for shader compilation (`ch_phaser_skip_unready_shaders_hides_objects_from_agent_screenshots`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** An automated visual check reports missing sprites or effects on the first frames, or a player sees objects pop into view.
- **Root cause:** With the Phaser render setting skipUnreadyShaders enabled, objects whose shaders are not ready are not drawn, which reduces stutter but can cause pop-in.
- **Fix:** For deterministic screenshot tests, leave skipUnreadyShaders disabled, or wait until shaders are ready and capture a later frame. If using it in the released game, pre-render important scenes or objects during loading so their shaders are ready before play.
- **Self-check (runtime):** Capture the first frames of a scene with the setting on and off, and compare the number of visible test objects after a readiness wait. Pass when: The checked screenshot contains every expected object, and the test does not pass or fail solely because a shader was still compiling.
- **Micro-insights:** Synopsis: Safe and verifiable automated production changes (syn_D17_5_w41). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `trades_off_against` `ch_pipeline_stutter`: Skipping unready shaders trades missing early visuals for fewer stutters.; `pairs_with` `ch_roblox_editable_mesh_fails_only_in_published_game`: Visual checks by an agent must wait for rendering before judging whether a mesh is missing.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/core/Config.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

## Wave 45: Challenge Playbook & Micro-Insights

### A read-only Roblox ScriptDocument can still be changed through Script.Source or UpdateSourceAsync (`ch_roblox_scriptdocument_readonly_does_not_block_source_writes`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A plugin marks a script editor read-only while an automated edit runs, but another tool still changes the script.
- **Root cause:** ScriptDocument read-only mode (PluginSecurity Studio API) only prevents changes from the editor UI and ScriptDocument edit functions such as EditTextAsync(). It doesn't prevent changes made by other means, such as setting Script.Source or calling ScriptEditorService:UpdateSourceAsync(). Read-only state is a set of named reasons, and the editor stays read-only until every reason is removed.
- **Fix:** Do not treat read-only reasons as a lock against script changes. Automated tools should check the document text before and after editing, and coordinate writes through one editing path.
- **Self-check (runtime):** Add a read-only reason to an open script, then set Script.Source from a plugin and call UpdateSourceAsync(), and read the document text. Pass when: The test detects that source writes still change the script, and automated edits verify the text rather than relying on read-only state.
- **Micro-insights:** Synopsis: Studio script editing APIs used by coding agents (syn_D17_5_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_studio_mcp_stale_read_multiedit`: Both concern automated Roblox script edits.; `pairs_with` `ch_roblox_agent_plugin_edits_without_undo_recording`: Both concern plugin edits to scripts.
- **Playbooks:** [roblox/TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/ScriptDocument)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox ScriptDocument:ReviewableTextEditsAsync() rejects edits that overlap or touch (`ch_roblox_reviewable_text_edits_must_be_separated_by_unchanged_line`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An automated review proposes edits on neighboring lines, and the reviewable edit call throws.
- **Root cause:** ReviewableTextEditsAsync() (PluginSecurity) applies line-based edits shown as reviewable inline diffs. The edits must not overlap or border each other; there must be at least one unchanged line between any two edits. Edits are applied atomically, and invalid fields throw. The method cannot be used on the Command bar.
- **Fix:** Merge edits on adjacent or overlapping line ranges into one edit, or leave at least one unchanged line between edits, before calling ReviewableTextEditsAsync().
- **Self-check (runtime):** Submit two edits on consecutive lines, then the same change merged into one edit, and record success or error. Pass when: Separated or merged edits are applied, and adjacent edits are merged before submission instead of failing.
- **Micro-insights:** Synopsis: Studio script editing APIs used by coding agents (syn_D17_5_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_scriptdocument_readonly_does_not_block_source_writes`: Both concern ScriptDocument editing methods.
- **Playbooks:** [roblox/TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/ScriptDocument)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox ScriptEditorService:FindScriptDocument() returns nil when the script's editor tab is closed (`ch_roblox_findscriptdocument_nil_when_script_tab_closed`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An editor tool looks up a script's ScriptDocument and gets nil even though the script exists.
- **Root cause:** A ScriptDocument (PluginSecurity Studio API) only exists while the script has an open tab in the Script Editor. If the tab is closed, FindScriptDocument() returns nil even if the script instance still exists in the DataModel.
- **Fix:** Handle a nil result by opening the script with ScriptEditorService or by reading Script.Source, remembering that Script.Source does not include uncommitted Drafts mode changes.
- **Self-check (runtime):** Close a script's editor tab, call FindScriptDocument() on it, then open the tab and call again. Pass when: The tool handles nil for a closed tab and obtains the document after the tab is open.
- **Micro-insights:** Synopsis: Studio script editing APIs used by coding agents (syn_D17_5_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_script_source_misses_drafts_mode_changes`: Both concern reading script text through ScriptDocument.
- **Playbooks:** [roblox/TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/ScriptEditorService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox Plugin:SetSetting() can silently fail when several instances of the plugin write settings (`ch_roblox_plugin_setsetting_can_silently_fail`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A plugin saves a setting, but later the value is missing or old when several Studio windows run the plugin.
- **Root cause:** Plugin:SetSetting() and GetSetting() can silently fail if multiple instances of the same plugin are actively reading and writing data; GetSetting() can return nil. Settings are stored as JSON, and backslashes, newlines, quotes or periods in keys can corrupt the settings file. Arrays are converted to maps with string keys.
- **Fix:** Avoid characters that corrupt the settings file, and after writing a setting read it back with GetSetting() and retry if the stored value does not match.
- **Self-check (runtime):** Open two Studio windows with the same plugin, write settings from both, and read each value back. Pass when: Every written setting is read back with the expected value, or the mismatch is detected and retried.
- **Micro-insights:** Synopsis: Tool state and asset reloads that do not reset as expected (syn_D17_6_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_save_write_failure_ignored_while_memory_updates`: Both concern writes that fail without an obvious error.
- **Playbooks:** [roblox/TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Plugin)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox Script.Source does not include Drafts mode changes that ScriptDocument shows (`ch_roblox_script_source_misses_drafts_mode_changes`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An automated review reads Script.Source and checks an older version of a script that has uncommitted draft edits.
- **Root cause:** ScriptDocument (PluginSecurity Studio API) reflects any changes made to the open script in Drafts Mode, which the protected Script.Source property doesn't. ScriptDocument replicates the open editor and can lag slightly behind it.
- **Fix:** When a script is open in Drafts Mode, read its text from the ScriptDocument with GetText() instead of Script.Source, and account for the small replication delay.
- **Self-check (runtime):** Edit an open script in Drafts Mode without committing, then compare Script.Source with ScriptDocument:GetText(). Pass when: The review uses the ScriptDocument text when drafts differ from Script.Source.
- **Micro-insights:** Synopsis: Studio script editing APIs used by coding agents (syn_D17_5_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_drafts_not_committed_before_publish`: Both concern uncommitted Roblox drafts.; `pairs_with` `fm_roblox_drafts_mode_setting_needs_collaborators_to_leave`: Both concern Roblox Drafts Mode.
- **Playbooks:** [roblox/TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/ScriptDocument)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A fixed-size Roblox EditableMesh cannot add or remove vertices (`ch_roblox_editablemesh_fixed_size_rejects_clear_and_added_vertices`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A procedural mesh tool calls Clear() or AddVertex() on an EditableMesh created from existing content and gets an error.
- **Root cause:** By default, an EditableMesh created with AssetService:CreateEditableMeshAsync() from existing content is fixed size, so mesh data can only be modified, not added or removed. EditableMesh:Clear() cannot be called on a fixed-size mesh and throws. The FixedSize option defaults to true; setting it to false allows topology changes at the cost of more memory.
- **Fix:** If the tool must add or remove vertices, create the EditableMesh with the option FixedSize set to false, or create an empty one with AssetService:CreateEditableMesh(), whose FixedSize is always false, and check EditableMesh.FixedSize before topology changes.
- **Self-check (runtime):** Create an EditableMesh from existing mesh content with default options and call Clear(); repeat with FixedSize false. Pass when: Topology changes run only on meshes whose FixedSize is false, and fixed-size meshes are only modified in place.
- **Micro-insights:** Synopsis: Tool state and asset reloads that do not reset as expected (syn_D17_6_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_editable_mesh_fails_only_in_published_game`: Both concern Roblox EditableMesh limits.
- **Playbooks:** [roblox/TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AssetService), [2](https://create.roblox.com/docs/reference/engine/classes/EditableMesh)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Phaser lighting stays enabled when a scene starts again after shutdown (`ch_phaser_lights_stay_enabled_after_scene_shutdown`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** After restarting a scene, objects are lit even though the new scene never enabled lights.
- **Root cause:** When a Scene shuts down, the Lights Manager clears its lights, but it is not disabled and keeps its active state and ambientColor. If lighting was enabled, it is still on when the Scene starts again.
- **Fix:** Call this.lights.disable() when a restarted scene should start without lighting, or enable lighting explicitly for each scene start.
- **Self-check (runtime):** Enable lights in a scene, shut it down and start it again without enabling lights, and check lights.active and the rendered lighting. Pass when: A restarted scene has the lighting state it explicitly sets.
- **Micro-insights:** Synopsis: Tool state and asset reloads that do not reset as expected (syn_D17_6_w45). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_phaser_scene_event_listener_duplication_on_restart`: Both concern Phaser state that survives a scene restart.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/gameobjects/lights/LightsManager.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### three.js Loader.setCache() does not bypass the three.js Cache or image element requests (`ch_threejs_loader_setcache_does_not_bypass_three_cache`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** A build or test tool sets loader.setCache('no-store') to force fresh assets, but still gets previously loaded content.
- **Root cause:** Loader.setCache() sets the HTTP cache mode passed to fetch(). It does not affect the three.js Cache (whose Cache.enabled flag defaults to false) or loaders using HTMLImageElement. When Cache.enabled is true, FileLoader returns an entry already stored in Cache under 'file:' + resolvedUrl before making a request, and ImageLoader checks 'image:' + resolvedUrl.
- **Fix:** To reload an asset held by the three.js Cache, remove its type-prefixed resolved URL key (such as Cache.remove('file:' + resolvedUrl) for FileLoader or 'image:' for ImageLoader), call Cache.clear(), or set Cache.enabled = false, and remember image loaders that use HTMLImageElement are not affected by setCache().
- **Self-check (runtime):** Set THREE.Cache.enabled = true, load a file with FileLoader, change the file on the server, call setCache('no-store') and load it again; then remove the Cache entry with Cache.remove('file:' + resolvedUrl) (or set Cache.enabled = false) and load again. Pass when: The second load returns fresh content only after the three.js Cache entry is removed or the cache is disabled.
- **Micro-insights:** Synopsis: Tool state and asset reloads that do not reset as expected (syn_D17_6_w45). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `ch_threejs_texturesource_dataready_false_needs_another_update`: Both concern three.js asset loading state.; `pairs_with` `fm_cocos_creator_bundle_load_repeats_work_for_cached_asset`: Both concern cached assets.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/loaders/Loader.js), [2](https://github.com/mrdoob/three.js/blob/r188/src/loaders/FileLoader.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

## Wave 50: Challenge Playbook & Micro-Insights

### An Armory scene change to a missing scene silently never finishes (`ch_armory_missing_scene_load_never_reports_error`)
- **Platforms / Engine / Language:** pc, web | `armory` | haxe
- **Symptom:** Scene.setActive or addScene is called with a scene name that does not exist, for example a saved game that names a scene removed in an update. The done callback never runs and no error is reported, so the game waits forever on a loading screen or an empty scene.
- **Root cause:** Before the fix, the scene loading path only had a success callback. When the scene asset failed to load, the failure was swallowed, the loading flags were left as they were, and nothing told the game.
- **Fix:** Use an Armory build that includes commit a6864e8 (PR #3368, merged 2026-12-19, after the 26.12 release). Scene.setActive, Scene.addScene, Data.getSceneRaw and Data.getBlob take an optional onError callback that receives the kha.AssetError. On a failed addScene with no parent, the temporary parent object is removed. Pass an onError that loads a fallback scene, such as the main menu.
- **Self-check (runtime):** In an automated run, call Scene.setActive with a scene name that does not exist and pass an onError that loads the menu scene. Then load a real scene normally. Pass when: onError runs once for the missing scene and the fallback scene becomes active; a valid scene still loads and onError is not called.
- **Micro-insights:** Synopsis: Save, scene-load and runtime failures that lose progress or stall production (syn_D17_5_w50). The PR describes the motivating case: loaded game data references an initial scene that was removed in a game update. API names were checked against Armory 3D armory_legacy main source (de80adb).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/armory3d/armory_legacy/blob/de80adb52036cf42849579030e4b19100448a11e/armory/Sources/iron/Scene.hx), [2](https://github.com/armory3d/armory_legacy/blob/de80adb52036cf42849579030e4b19100448a11e/armory/Sources/iron/data/Data.hx), [3](https://github.com/armory3d/armory_legacy/pull/3368), [4](https://github.com/armory3d/armory_legacy/commit/a6864e830106091860c19599093538332c9f4bca)
- **Attribution:** Armory 3D source (armory_legacy), licensed zlib; content paraphrased

### Two Armory scenes with the same name from different linked blend files overwrite each other in the build (`ch_armory_linked_scenes_same_name_overwrite_export`)
- **Platforms / Engine / Language:** pc, web | `armory` | haxe
- **Symptom:** A project links scenes from external blend files. Two scenes share a name, and after export one of them loads the other's content, or a scene switch goes to the wrong scene.
- **Root cause:** Scenes from external blend files were exported under a name built from the scene name and the blend file name only. Scenes with the same name in blend files that share a file name, or in folders that were not part of the name, produced the same export name, so one exported asset replaced the other.
- **Fix:** Update to Armory 26.12 or later. Linked scenes are now named [scene_name]_[blend_subdir_path]_[blend_name] by linked_utils.get_scene_name, and the build stops with an error naming both scenes if two exported scenes still share a name. Update any code that loads a linked scene by its old exported name.
- **Self-check (runtime):** Build a project that links two external blend files containing scenes with the same name, then load each scene by its exported name and compare object names. Also force a remaining collision and check the build log. Pass when: Each linked scene loads its own content, and a remaining name collision stops the build with an error that names both scenes.
- **Micro-insights:** Synopsis: Save, scene-load and runtime failures that lose progress or stall production (syn_D17_5_w50). API names were checked against Armory 3D armory_legacy main source (de80adb).
- **Linked challenges:** `pairs_with` `ch_armory_linked_collection_camera_missing_after_export`: Both come from linked blend content during Armory export.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/armory3d/armory_legacy/blob/de80adb52036cf42849579030e4b19100448a11e/armory/blender/arm/linked_utils.py), [2](https://github.com/armory3d/armory_legacy/blob/de80adb52036cf42849579030e4b19100448a11e/armory/blender/arm/make.py), [3](https://github.com/armory3d/armory_legacy/pull/3345), [4](https://github.com/armory3d/armory_legacy/pull/3352)
- **Attribution:** Armory 3D source (armory_legacy), licensed zlib; content paraphrased

### An Armory HL/JIT debug build computes wrong float values or compares NaN wrongly (`ch_armory_hl_jit_fastfloat_constants_and_nan_comparisons`)
- **Platforms / Engine / Language:** pc | `armory` | haxe
- **Symptom:** On Windows, a game run with the Armory HL/JIT runtime shows wrong results from float math: float constants come out wrong, comparisons involving NaN behave differently from other targets, or callbacks through dynamic values misbehave.
- **Root cause:** The HL/JIT runtime added for debugging used HashLink JIT code with known FastFloat bugs: float constants were moved instead of converted, single-precision float comparisons were not handled like double comparisons, and a float read through a dynamic value was converted incorrectly.
- **Fix:** Use an Armory build that includes commit 26f1f75 (2026-12-24, after 26.12). The HL/JIT build patches jit.c with the FastFloat fixes from newer HashLink versions and stops with an error if jit.c has changed, so the patch cannot silently stop applying. HL/JIT is a Windows-only debug runtime; HL/C is still used for publishing.
- **Self-check (runtime):** Run a small script in the HL/JIT runtime that prints a float constant, compares a NaN float with a number using <, > and ==, and calls a function through a Dynamic value holding a float. Run the same script in the publishing target. Pass when: The HL/JIT output matches the publishing target for constants, NaN comparisons and the dynamic callback.
- **Micro-insights:** Synopsis: Save, scene-load and runtime failures that lose progress or stall production (syn_D17_5_w50). The exact symptoms of each patched JIT bug are described only by the source comment (constants, NaN comparisons and dynamic callbacks); test all three. API names were checked against Armory 3D armory_legacy main source (de80adb).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/armory3d/armory_legacy/blob/de80adb52036cf42849579030e4b19100448a11e/lib/armory_tools/hashlink/bridge/hl.js), [2](https://github.com/armory3d/armory_legacy/commit/26f1f756fb845a77fed2b25fb7eed33248b5b29f), [3](https://github.com/armory3d/armory_legacy/pull/3373)
- **Attribution:** Armory 3D source (armory_legacy), licensed zlib; content paraphrased

### Saving a GameMaker buffer of zero size silently crashes the runner (`ch_gamemaker_zero_size_buffer_save_silently_crashes`)
- **Platforms / Engine / Language:** pc, web, mobile | `gamemaker` | none
- **Symptom:** A file of 0 bytes is loaded into a buffer and the buffer is saved with buffer_save. The runner closes without an error message.
- **Root cause:** A buffer cannot be created with size 0 directly, but loading an empty file produces a buffer of size 0. Saving that buffer hit a path that crashed the runner instead of reporting an error.
- **Fix:** Update to GameMaker LTS 2026.2 or later, where YoYo staff marked the bug fixed for both GMS2 and GMRT. On older runtimes, check the buffer size with buffer_get_size before saving, and skip or replace empty saves.
- **Self-check (runtime):** Load an empty file with buffer_load, save it with buffer_save, and check that the game keeps running. Also save a normal non-empty buffer. Pass when: The game keeps running after saving the empty buffer (with an error or an empty file), and the non-empty buffer saves correctly.
- **Micro-insights:** Synopsis: Save, scene-load and runtime failures that lose progress or stall production (syn_D17_5_w50). API names were checked against GameMaker bug tracker staff replies and the GameMaker manual source (1deab73).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/16219)
- **Attribution:** GameMaker bug tracker reports and staff replies, and GameMaker manual (copyright YoYo Games); content paraphrased

### A GameMaker zip_save never reports completion when the timing method is system timing (`ch_gamemaker_zip_save_async_never_finishes_with_system_timing`)
- **Platforms / Engine / Language:** pc | `gamemaker` | none
- **Symptom:** With display_set_timing_method(tm_systemtiming), the Async Save/Load event never reports the result of zip_save. Switching back to tm_countvsyncs makes the event fire again.
- **Root cause:** The async save/load completion was tied to the frame timing method, so with system timing the completion status was not delivered.
- **Fix:** Update to GameMaker LTS 2026.1 or later, where YoYo staff marked the bug fixed. On older runtimes, keep tm_countvsyncs while waiting for zip_save, or check for the output file instead of waiting for the async event.
- **Self-check (runtime):** Set tm_systemtiming, call zip_save, and wait up to a few seconds for the Async Save/Load event with the matching async_load id. Repeat with tm_countvsyncs. Pass when: The Async Save/Load event reports the zip_save id and status with both timing methods.
- **Micro-insights:** Synopsis: Save, scene-load and runtime failures that lose progress or stall production (syn_D17_5_w50). API names were checked against GameMaker bug tracker staff replies and the GameMaker manual source (1deab73).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/15793)
- **Attribution:** GameMaker bug tracker reports and staff replies, and GameMaker manual (copyright YoYo Games); content paraphrased

### A GameMaker save file is left full of null bytes after a power loss during writing (`ch_gamemaker_save_file_all_null_bytes_after_power_loss`)
- **Platforms / Engine / Language:** pc, mobile, web | `gamemaker` | none
- **Symptom:** If the device loses power or is turned off while the game writes a save with buffer_save or file_text_open_write, the save file can end up filled with null bytes, and the player's progress is lost.
- **Root cause:** Overwriting a save file in place is not crash-safe. If the write is interrupted, the file system can leave a file of the right size whose content was never written.
- **Fix:** YoYo staff said there is no way to guarantee writes during exceptional failures, and added a Preventing Data Loss section to The File System manual page. Follow it: validate a save before loading (checksum or schema), keep files open only briefly, write to a new file such as game.sav.new, verify it, then delete the old file and rename the new one. On load, if game.sav is missing, look for game.sav.new. Keep more than one save copy and use the valid one.
- **Self-check (runtime):** In a test build, write saves in a loop and cut power to a test VM (or kill the process and discard unflushed writes) at random times. Restart and load. Pass when: Every restart loads either the previous valid save or the new valid save, never a file of null bytes, and a corrupt file is detected by validation.
- **Micro-insights:** Synopsis: Save, scene-load and runtime failures that lose progress or stall production (syn_D17_5_w50). The report says players had reported saves rarely going missing for years without a known cause. API names were checked against GameMaker bug tracker staff replies and the GameMaker manual source (1deab73).
- **Linked challenges:** `pairs_with` `ch_gamemaker_zero_size_buffer_save_silently_crashes`: Both are GameMaker save failures.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/15970), [2](https://github.com/YoYoGames/GameMaker-Manual/blob/1deab7357f3a4aeafa5ef7a83d35eb1a01b23f9b/Manual/contents/Additional_Information/The_File_System.htm)
- **Attribution:** GameMaker bug tracker reports and staff replies, and GameMaker manual (copyright YoYo Games); content paraphrased

### A bevy_replicon client applies replication before an external timeline, such as rollback, is ready (`ch_bevy_replicon_replication_applied_before_external_timeline_ready`)
- **Platforms / Engine / Language:** pc, web | `bevy_replicon` | rust
- **Symptom:** A game that combines bevy_replicon with its own timeline, such as rollback or interpolation keyed by user data, applies replication messages as soon as they arrive, so state is applied for a tick the game is not ready for.
- **Root cause:** Receiving a replication message and applying it used to be one step, so the game could not hold a message until its own timeline caught up.
- **Fix:** Update to bevy_replicon 0.44.1 or later. Add an observer for the ShouldApplyReplication event on the client. It can read message_tick and userdata, and set should_apply to false to defer the message. Deferred updates stay in order, a mutation is applied only after all earlier updates, the ack is sent on receive, and confirm ticks update only when the message is applied.
- **Self-check (runtime):** Attach a tick number as userdata, defer messages whose tick is ahead of a test timeline, then advance the timeline. Record the order in which updates are applied. Pass when: No message is applied before the timeline reaches its tick, deferred updates are applied in tick order, and ServerMutateTicks change only when a message is applied.
- **Micro-insights:** Synopsis: bevy_replicon replication timing, removals and tick cleanup (syn_D17_6_w50). API names were checked against bevy_replicon 0.45.11 source (808a095).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/simgine/bevy_replicon/blob/808a09535dc39c33320484230c38d49a2bcb7b17/src/client.rs), [2](https://github.com/simgine/bevy_replicon/blob/808a09535dc39c33320484230c38d49a2bcb7b17/src/lib.rs), [3](https://github.com/simgine/bevy_replicon/pull/754), [4](https://github.com/simgine/bevy_replicon/issues/736)
- **Attribution:** bevy_replicon source, licensed MIT OR Apache-2.0; content paraphrased

### bevy_replicon server memory grows when entities stop replicating before they are despawned (`ch_bevy_replicon_ticks_leak_for_entities_unreplicated_before_despawn`)
- **Platforms / Engine / Language:** pc, web | `bevy_replicon` | rust
- **Symptom:** A server pauses replication for entities by removing Replicated and later despawns them. Over a long session the server's per-client tick tracking keeps growing.
- **Root cause:** Despawned entities with Replicated were removed from each client's ClientTicks, but an entity whose Replicated was removed first was not despawned through replication, so its tick entries stayed in ClientTicks.
- **Fix:** Update to bevy_replicon 0.42.0 or later. The server marks every Replicated entity with a required TicksTracked component, and an observer removes a despawned entity from all ClientTicks when it no longer has Replicated.
- **Self-check (runtime):** On a server with a connected client, repeatedly spawn entities, remove Replicated, and despawn them. Record the server memory or the size of the client tick maps after each batch. Pass when: Tick tracking returns to its baseline after each batch instead of growing.
- **Micro-insights:** Synopsis: bevy_replicon replication timing, removals and tick cleanup (syn_D17_6_w50). API names were checked against bevy_replicon 0.45.11 source (808a095).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/simgine/bevy_replicon/blob/808a09535dc39c33320484230c38d49a2bcb7b17/src/server.rs), [2](https://github.com/simgine/bevy_replicon/pull/717), [3](https://github.com/simgine/bevy_replicon/pull/716)
- **Attribution:** bevy_replicon source, licensed MIT OR Apache-2.0; content paraphrased

### A bevy_replicon client ignores server despawns after a despawn lookup regression (`ch_bevy_replicon_client_despawn_looked_up_wrong_entity_map`)
- **Platforms / Engine / Language:** pc, web | `bevy_replicon` | rust
- **Symptom:** After updating bevy_replicon, entities that the server despawns stay alive on the client, so removed enemies or items linger.
- **Root cause:** A change to despawn handling for entities that were not replicating switched the lookup of the server entity to to_server(), which maps client entities to server entities. Looking up a server entity there usually finds nothing, so the client despawn was skipped.
- **Fix:** Update to bevy_replicon 0.44.1 or later, which includes PR #761. It restores the lookup in to_client(), the server-to-client map.
- **Self-check (runtime):** Connect a client, spawn several replicated entities on the server, despawn them on the server, and count the matching entities on the client after the messages are applied. Pass when: Every entity despawned on the server is also despawned on the client.
- **Micro-insights:** Synopsis: bevy_replicon replication timing, removals and tick cleanup (syn_D17_6_w50). API names were checked against bevy_replicon 0.45.11 source (808a095).
- **Linked challenges:** `pairs_with` `ch_bevy_replicon_ticks_leak_for_entities_unreplicated_before_despawn`: Both involve despawn handling in bevy_replicon.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/simgine/bevy_replicon/blob/808a09535dc39c33320484230c38d49a2bcb7b17/src/client.rs), [2](https://github.com/simgine/bevy_replicon/pull/761), [3](https://github.com/simgine/bevy_replicon/pull/760)
- **Attribution:** bevy_replicon source, licensed MIT OR Apache-2.0; content paraphrased

### A bevy_replicon replicated removal leaves required components on the client (`ch_bevy_replicon_replicated_removal_leaves_required_components`)
- **Platforms / Engine / Language:** pc, web | `bevy_replicon` | rust
- **Symptom:** The server removes a replicated component together with its required components, or expects required client components to disappear with it, but on the client the required components remain attached.
- **Root cause:** Bevy cannot tell a removal of a single component from a removal together with its required components, so bevy_replicon's default_remove removes only the component itself and leaves required components untouched (commit 76a824c reverted an earlier pre-0.41.0 experiment before 0.41.0 shipped).
- **Fix:** Treat leaving required components intact as the default in bevy_replicon. When a replicated removal should also remove required components on the client, override the receive removal function with receive_fns::remove_with_requires via AppMarkerExt::set_receive_fns.
- **Self-check (runtime):** Replicate a component that requires another component, remove the first component on the server, and check both components on the client. Repeat with the receive function overridden. Pass when: By default the required component stays on the client when the replicated component is removed, and overriding with receive_fns::remove_with_requires removes both.
- **Micro-insights:** Synopsis: bevy_replicon replication timing, removals and tick cleanup (syn_D17_6_w50). API names were checked against bevy_replicon 0.45.11 source (808a095).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/simgine/bevy_replicon/blob/808a09535dc39c33320484230c38d49a2bcb7b17/src/lib.rs), [2](https://github.com/simgine/bevy_replicon/blob/808a09535dc39c33320484230c38d49a2bcb7b17/src/shared/replication/registry/receive_fns.rs), [3](https://github.com/simgine/bevy_replicon/blob/808a09535dc39c33320484230c38d49a2bcb7b17/src/shared/replication/deferred_entity.rs), [4](https://github.com/simgine/bevy_replicon/commit/76a824c37d257f03650b9b427529bbff8e6af564)
- **Attribution:** bevy_replicon source, licensed MIT OR Apache-2.0; content paraphrased

## Wave 52: Challenge Playbook & Micro-Insights

### Compressed MonoGame content fails to load on the Native platform (`ch_monogame52_native_compressed_content_offset_ignored`)
- **Platforms / Engine / Language:** pc | `monogame` | csharp
- **Symptom:** A MonoGame game built on a Native backend, including DesktopVK, fails to load compressed .xnb content, while the same content loads on other backends.
- **Root cause:** On the Native platform, ReadOnlyAssetStream.Read wrote the bytes it read at the start of the buffer and ignored the offset argument. The LZ4 decoder reads into its scratch buffer at a nonzero offset, so it decoded the wrong bytes.
- **Fix:** Use a MonoGame build that contains the fix for issue #9578 (commit 16cfb48, merged 2026-12-14). That fix is newer than 3.8.6.1 and 3.8.7-preview.1, so confirm the build includes it. Until then, rebuild the affected content without compression, or test the content on the target backend before shipping.
- **Self-check (runtime):** Load every compressed content asset on each Native backend the game ships, and compare the loaded data with the same asset loaded on DesktopGL or WindowsDX. Pass when: Every compressed asset loads without an exception, and its data matches the reference backend.
- **Micro-insights:** Synopsis: MonoGame content loading can fail on offsets and WAV chunk sizes (syn_D17_monogame_w52). Most callers passed offset 0, which is why the bug stayed hidden until the LZ4 decoder read at offset 0x10000. API names were checked against MonoGame develop source 7ab2d32 (latest stable release 3.8.6.1, latest preview 3.8.7-preview.1).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/MonoGame/MonoGame/issues/9578), [2](https://github.com/MonoGame/MonoGame/blob/7ab2d32f8fa14d929f6a8395ca2bb05e6067b02e/MonoGame.Framework/Platform/Native/TitleContainer.Interop.cs)
- **Attribution:** MonoGame source (Microsoft Public License, Ms-PL) and MonoGame issue reports; content paraphrased

### MonoGame SoundEffect.FromStream throws EndOfStreamException for some WAV files (`ch_monogame52_wav_oversized_fmt_chunk_end_of_stream`)
- **Platforms / Engine / Language:** pc | `monogame` | csharp
- **Symptom:** Loading a WAV file exported by some professional audio tools fails with EndOfStreamException, even though other players open the file.
- **Root cause:** The WAV parser read the standard PCM fmt fields but did not advance to the end of an oversized PCM fmt chunk, so the RIFF parser lost alignment and ran past the end of the stream.
- **Fix:** Use MonoGame 3.8.6.1 or later, which contains the fix from pull request #9389 (merged 2026-06-27). It advances to the end of the fmt chunk regardless of the chunk's extra size. Otherwise, re-export the sound as a standard 16-byte PCM fmt chunk.
- **Self-check (runtime):** Load each shipped WAV file, including files with fmt chunks larger than 16 bytes, through SoundEffect.FromStream. Pass when: Every WAV file loads and plays, and none throws EndOfStreamException.
- **Micro-insights:** Synopsis: MonoGame content loading can fail on offsets and WAV chunk sizes (syn_D17_monogame_w52). API names were checked against MonoGame develop source 7ab2d32 (latest stable release 3.8.6.1, latest preview 3.8.7-preview.1).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/MonoGame/MonoGame/issues/9388)
- **Attribution:** MonoGame source (Microsoft Public License, Ms-PL) and MonoGame issue reports; content paraphrased

### Bits written with BitWriter are lost when the buffer grows (`ch_ngo52_bitwriter_growth_loses_earlier_bits`)
- **Platforms / Engine / Language:** pc, web, mobile | `unity_ngo` | csharp
- **Symptom:** Custom serialized data written bit by bit arrives corrupted: bytes written earlier in the same bitwise context become zeros or uninitialized memory.
- **Root cause:** When a later BitWriter.TryBeginWriteBits call in the same bitwise context grew the FastBufferWriter, the bytes written earlier in that context were replaced.
- **Fix:** Update to Netcode for GameObjects 3.3.0 or later, which lists the fix for pull request #4226. On older versions, start the writer with enough capacity for all bits written in one bitwise context, and add a round-trip test.
- **Self-check (runtime):** Write a known bit pattern that forces the buffer to grow in the middle of a bitwise context, then read it back. Pass when: Every bit reads back exactly as written.
- **Micro-insights:** Synopsis: Netcode serialization and prefab registration can lose or duplicate data (syn_D17_unity_ngo_w52). API names were checked against Netcode for GameObjects changelog and develop-3.x.x source 76330f0 (3.3.1).
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-52-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/76330f01e5cf442329043fd35a52f380af1b5d58/com.unity.netcode.gameobjects/CHANGELOG.md)
- **Attribution:** Unity Netcode for GameObjects changelog and source (Unity Companion License); content paraphrased

### Adding a prefab to a NetworkPrefabsList during a session logs a duplicate hash error (`ch_ngo52_prefab_added_during_session_duplicate_hash`)
- **Platforms / Engine / Language:** pc, web, mobile | `unity_ngo` | csharp
- **Symptom:** Adding a prefab to a NetworkPrefabsList while a session is running logs a duplicate GlobalObjectIdHash error.
- **Root cause:** A prefab added to the list while a session was running was registered more than once.
- **Fix:** Update to Netcode for GameObjects 3.2.0 or later, which lists the fix for pull request #4184. On older versions, register all network prefabs before the session starts.
- **Self-check (runtime):** Start a session, add a prefab to the NetworkPrefabsList, spawn it, and capture the console. Pass when: No duplicate GlobalObjectIdHash error is logged, and the prefab spawns on clients.
- **Micro-insights:** Synopsis: Netcode serialization and prefab registration can lose or duplicate data (syn_D17_unity_ngo_w52). API names were checked against Netcode for GameObjects changelog and develop-3.x.x source 76330f0 (3.3.1).
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-52-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/76330f01e5cf442329043fd35a52f380af1b5d58/com.unity.netcode.gameobjects/CHANGELOG.md)
- **Attribution:** Unity Netcode for GameObjects changelog and source (Unity Companion License); content paraphrased

### Blender glTF export drops Python-registered mesh custom properties when a Boolean modifier is applied (`ch_blender52_boolean_apply_modifiers_drops_registered_custom_properties`)
- **Platforms / Engine / Language:** pc | `blender` | python
- **Symptom:** A mesh exports its registered custom properties to glTF extras, but after a Boolean modifier is enabled and the export uses Apply Modifiers, those properties disappear. Custom properties created in the Custom Properties panel are not affected.
- **Root cause:** With Apply Modifiers on, the exporter read the evaluated mesh. Properties generated by the Boolean modifier made that mesh look as if it already had properties, so the exporter skipped copying the custom properties from the original mesh.
- **Fix:** Use a Blender glTF exporter that contains pull request #2768 (merged 2026-10-10), described as better management of custom properties. The option is Include > Data > Custom Properties. After updating, export again with Apply Modifiers on and check the extras.
- **Self-check (build):** Export a mesh that has a Boolean modifier and a Python-registered mesh property, once with Apply Modifiers on and once off, and compare the extras in the glTF file. Pass when: The registered property appears in extras in both exports.
- **Micro-insights:** Synopsis: Blender glTF export can drop properties or fail on missing files (syn_D17_blender_w52). API names were checked against Blender glTF I/O source 18ed65a (add-on version 5.4.25).
- **Linked challenges:** `pairs_with` `ch_blender52_unlit_color_node_custom_properties_attribute_error`: Both involve exporting custom properties from the Blender glTF exporter.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF-Blender-IO/issues/2700)
- **Attribution:** Khronos glTF Blender I/O source, licensed Apache-2.0; content paraphrased

### Blender glTF export fails for a point cloud that has no radius attribute (`ch_blender52_point_cloud_without_radius_fails_export`)
- **Platforms / Engine / Language:** pc | `blender` | python
- **Symptom:** Exporting a point cloud to GLB or glTF fails unless the point cloud has a radius attribute.
- **Root cause:** The point cloud exporter assumed the radius attribute existed.
- **Fix:** Use a Blender glTF exporter that contains pull request #2771 (merged 2026-10-10). Point clouds are exported when the Point Clouds option (export_pointclouds, on by default) is enabled. A later change also removed the earlier requirement to enable Loose Points for point clouds.
- **Self-check (build):** Delete the radius attribute from a point cloud, export to GLB with Point Clouds enabled, and reimport the file. Pass when: The export finishes without an error, and the points are present in the reimported file.
- **Micro-insights:** Synopsis: Blender glTF export can drop properties or fail on missing files (syn_D17_blender_w52). API names were checked against Blender glTF I/O source 18ed65a (add-on version 5.4.25).
- **Linked challenges:** `pairs_with` `ch_blender52_point_cloud_rotated_and_missing_color`: Both are Blender glTF point cloud export failures.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF-Blender-IO/issues/2769)
- **Attribution:** Khronos glTF Blender I/O source, licensed Apache-2.0; content paraphrased

### Blender 5.2 beta glTF export fails on unlit materials with custom properties (`ch_blender52_unlit_color_node_custom_properties_attribute_error`)
- **Platforms / Engine / Language:** pc | `blender` | python
- **Symptom:** In a Blender 5.2 beta build, exporting a material that has custom properties and takes its output directly from a Color node fails with AttributeError: 'BlenderMaterialIndentifier' object has no attribute 'keys'.
- **Root cause:** A typo in the exporter affected unlit materials only, when custom properties were included.
- **Fix:** Use Blender 5.2 or later with the fixed exporter. The maintainer confirmed the bug, said it happens for unlit materials only, and said the fix would be in 5.2. If the export must run on the affected beta, turn off Custom Properties for that export only if the extras are not needed, and test the result.
- **Self-check (build):** Export an unlit material whose surface comes from a Color node and that has a custom property, with Custom Properties enabled. Pass when: The export finishes without an AttributeError, and the custom property appears in the material extras.
- **Micro-insights:** Synopsis: Blender glTF export can drop properties or fail on missing files (syn_D17_blender_w52). API names were checked against Blender glTF I/O source 18ed65a (add-on version 5.4.25).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF-Blender-IO/issues/2707)
- **Attribution:** Khronos glTF Blender I/O source, licensed Apache-2.0; content paraphrased

### Blender glTF export fails after an image file is deleted from disk (`ch_blender52_deleted_image_file_fails_export`)
- **Platforms / Engine / Language:** pc | `blender` | python
- **Symptom:** A material references an image that was loaded from disk. After that file is deleted, glTF export fails with an error that the image has no image data.
- **Root cause:** The exporter did not check that the image file was still present.
- **Fix:** Use a Blender glTF exporter that contains the fix for issue #2019 (commit 50804b52), which checks that the file is still there. Restore missing image files when the texture is required, and review the export log for missing images.
- **Self-check (build):** Load an image into a material, delete the file from disk, and export to glTF. Pass when: The export finishes, and any missing image is reported instead of stopping the export.
- **Micro-insights:** Synopsis: Blender glTF export can drop properties or fail on missing files (syn_D17_blender_w52). API names were checked against Blender glTF I/O source 18ed65a (add-on version 5.4.25).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF-Blender-IO/issues/2019)
- **Attribution:** Khronos glTF Blender I/O source, licensed Apache-2.0; content paraphrased

### Colyseus matchmaking fails while the Vite server module is still loading (`ch_colyseus52_vite_matchmaking_before_rooms_registered`)
- **Platforms / Engine / Language:** web | `colyseus` | js_ts
- **Symptom:** A Colyseus server started through the Vite integration rejects matchmaking at startup with a room-not-defined error, and during a hot reload it can return an empty 503 response.
- **Root cause:** Matchmaking requests were handled before the server entry module had finished loading and registering rooms, and route reloads were not coordinated with that load.
- **Fix:** Use the colyseus package 0.18.11 or later, which contains pull request #997 (merged 2026-11-05). It holds matchmaking while the server entry loads and reloads Express routes.
- **Self-check (build):** Start the server through Vite and send matchmaking requests immediately, then trigger a hot reload and send matchmaking requests during the reload. Pass when: Matchmaking succeeds after startup and during hot reload, with no room-not-defined error and no empty 503 response.
- **Micro-insights:** Synopsis: Colyseus startup and event delivery can drop requests or handlers (syn_D17_colyseus_w52). API names were checked against Colyseus source cf24d8b (colyseus 0.18.13).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/colyseus/colyseus/issues/996)
- **Attribution:** Colyseus source, licensed MIT; content paraphrased

### A Colyseus SDK signal skips a handler when another handler removes itself (`ch_colyseus52_signal_handler_skipped_when_removed_during_invoke`)
- **Platforms / Engine / Language:** web | `colyseus` | js_ts
- **Symptom:** A listener registered on a Colyseus client signal is sometimes not called. Separately, removing a handler that was never registered can remove a different handler.
- **Root cause:** The Signal event emitter changed its handler list while invoking it, so removing one handler during invocation skipped the next handler, and removing an unregistered handler removed another one.
- **Fix:** Use @colyseus/sdk 0.18.5 or later, which the maintainer named as the fix for issue #980.
- **Self-check (runtime):** Register several handlers on one signal, have one handler remove itself while the signal is invoked, and record which handlers ran. Also call remove for a handler that was never registered. Pass when: Every handler that is still registered runs once, and removing an unregistered handler leaves the other handlers in place.
- **Micro-insights:** Synopsis: Colyseus startup and event delivery can drop requests or handlers (syn_D17_colyseus_w52). API names were checked against Colyseus source cf24d8b (colyseus 0.18.13).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/colyseus/colyseus/issues/980), [2](https://github.com/colyseus/colyseus/blob/cf24d8be653483915303c8be8f9eca70d04da734/packages/sdk/src/core/signal.ts)
- **Attribution:** Colyseus source, licensed MIT; content paraphrased

### A # character in a GDevelop file path breaks resource previews (`ch_gdevelop52_hash_in_file_path_breaks_preview`)
- **Platforms / Engine / Language:** pc, web | `gdevelop` | visual_scripting
- **Symptom:** An image or other resource does not show in the scene editor or the resource panel when its file path contains #, although the file can still load in the game preview.
- **Root cause:** The # character in a local file path was treated as the start of a URL fragment, so the preview requested the wrong path.
- **Fix:** Use GDevelop 5.6.283 or later, which contains pull request #9099 (merged 2026-09-14) to encode and decode special characters in resource paths. If updating is not possible, rename folders and files so they do not contain #.
- **Self-check (runtime):** Place a resource in a folder whose name contains #, open the scene editor and the resource panel, and check that the preview image appears. Pass when: The resource preview appears for paths that contain #.
- **Micro-insights:** Synopsis: GDevelop paths, variables, previews and large projects can fail to load or save (syn_D17_gdevelop_w52). API names were checked against GDevelop source 7cbb3b0 (release 5.7.290).
- **Linked challenges:** `pairs_with` `ch_gdevelop52_query_parameters_break_network_preview`: Both break a GDevelop preview because a URL or path is parsed incorrectly.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/4ian/GDevelop/issues/4015), [2](https://github.com/4ian/GDevelop/issues/6195)
- **Attribution:** GDevelop source, licensed MIT; content paraphrased

### GDevelop network preview ignores URL query parameters (`ch_gdevelop52_query_parameters_break_network_preview`)
- **Platforms / Engine / Language:** pc, web | `gdevelop` | visual_scripting
- **Symptom:** Opening a game preview over the network with query parameters in the URL shows a directory listing instead of the game. Earlier versions passed the query parameters to the game.
- **Root cause:** The preview server treated the query string as part of the route.
- **Fix:** Use GDevelop 5.6.258 or later, which contains pull request #8285 (merged 2026-02-16). The problem was reported in 5.6.256 and later before that fix.
- **Self-check (runtime):** Start a network preview and open the game URL with a query parameter, then read that parameter from the game. Pass when: The game loads, and the query parameter is available to the game.
- **Micro-insights:** Synopsis: GDevelop paths, variables, previews and large projects can fail to load or save (syn_D17_gdevelop_w52). API names were checked against GDevelop source 7cbb3b0 (release 5.7.290).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/4ian/GDevelop/issues/8283)
- **Attribution:** GDevelop source, licensed MIT; content paraphrased

### Saving or serializing a large GDevelop project can overflow the stack (`ch_gdevelop52_large_project_serialization_stack_overflow`)
- **Platforms / Engine / Language:** pc, web | `gdevelop` | visual_scripting
- **Symptom:** Serializing a large project can crash with a stack overflow.
- **Root cause:** Serialization used a variable-length array on the stack that could become too large for a large project.
- **Fix:** Use GDevelop 5.6.273 or later, which contains pull request #8749 (merged 2026-06-22), which fixes possible crashes when serializing large projects.
- **Self-check (build):** Open and save a large project, and export it, several times. Pass when: Saving and exporting finish without a crash.
- **Micro-insights:** Synopsis: GDevelop paths, variables, previews and large projects can fail to load or save (syn_D17_gdevelop_w52). API names were checked against GDevelop source 7cbb3b0 (release 5.7.290).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/4ian/GDevelop/issues/8740)
- **Attribution:** GDevelop source, licensed MIT; content paraphrased

## Wave 56: Challenge Playbook & Micro-Insights

Added by Wave 56 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### libGDX LWJGL3 desktop game crashes at startup when no primary monitor is available (`fm_libgdx56_lwjgl3_startup_npe_when_primary_monitor_unavailable`)
- **Platforms / Engine / Language:** pc | `libgdx` | java_kotlin
- **Symptom:** A windowed LWJGL3 game crashes with a NullPointerException in Lwjgl3Application startup, for example on an Apple silicon Mac when the screen is locked right after launch.
- **Root cause:** Startup centered the window using glfwGetPrimaryMonitor(), which returns NULL when no monitor is found, and passed that handle on (libgdx/libgdx issue #7794).
- **Fix:** Use a libGDX build that includes pull request #7826 (merged on master after libGDX 1.14.2 (released 2026-06-05), so it is not in any release yet), which checks the primary monitor handle against MemoryUtil.NULL and falls back to window position (0, 0).
- **Trade-off:** When no monitor is available the window may open at the corner instead of centered.
- **Self-check (runtime):** On an Apple silicon Mac, launch a windowed LWJGL3 build and lock the screen immediately (Control-Command-Q) during startup. Pass when: The game starts without a NullPointerException.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/7794), [2](https://github.com/libgdx/libgdx/pull/7826)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### libGDX Hiero freezes and uses all RAM when no glyph fits on a page (`fm_libgdx56_hiero_infinite_loop_when_no_glyph_fits_page`)
- **Platforms / Engine / Language:** pc | `libgdx` | java_kotlin
- **Symptom:** Hiero stops responding and memory grows until it runs out when the glyph page is small relative to the font size, for example a 128x128 page with font size 128.
- **Root cause:** When not even one glyph could be placed, Hiero kept creating additional pages in an infinite loop (libgdx/libgdx issue #7740).
- **Fix:** Update to libGDX 1.14.2 or later, which includes pull request #7741 and stops creating pages when no glyph could be placed.
- **Trade-off:** Glyphs larger than the page are still not packed; increase the page size.
- **Self-check (runtime):** In Hiero set the glyph cache page to 128x128 and the font size to 128. Pass when: Hiero stays responsive and memory stays bounded.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/7740), [2](https://github.com/libgdx/libgdx/pull/7741)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

## Wave 57: Challenge Playbook & Micro-Insights

Added by Wave 57 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### Roblox package ownership cannot be transferred after creation (`ch_roblox57_package_owner_cannot_transfer`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A package created under a personal account cannot later be handed to a development group.
- **Root cause:** The Roblox asset system does not support ownership transfers, and package ownership is fixed when the package is created.
- **Fix:** Decide which user or group should own the shared asset before converting it into a package, and create team packages under the group.
- **Trade-off:** The publishing owner must be chosen before the package is created.
- **Self-check (runtime):** List packages in the project and record each package asset ID and owning user or group. Pass when: Every shared package belongs to the intended owning user or group.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-57-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/projects/assets/packages)
- **Attribution:** Roblox Creator Docs prose, licensed CC BY 4.0; content paraphrased

### Roblox Studio plugin edits have no effect because the original script copy was edited (`ch_roblox57_plugin_debug_edits_wrong_script`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Changes to a saved local plugin do not change how the plugin behaves.
- **Root cause:** Save as Local Plugin copies the script into the local Plugins folder. Editing the original script left in ServerStorage does not edit the saved plugin.
- **Fix:** Enable Plugin Debugging Enabled, delete the original script from ServerStorage, edit the plugin under PluginDebugService, and use Save and Reload Plugin.
- **Trade-off:** Keeping the deleted original for version control requires storing a separate source copy.
- **Self-check (runtime):** Make a distinguishable change to the plugin in PluginDebugService, save and reload it, and click its toolbar button. Pass when: The running plugin shows the new behavior, and no duplicate original plugin script remains in ServerStorage.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-57-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/studio/plugins)
- **Attribution:** Roblox Creator Docs prose, licensed CC BY 4.0; content paraphrased

### WebXR hit-test subscriptions accumulate when the game relies on garbage collection (`ch_webxr57_hit_test_source_explicit_cancel`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** Repeatedly switching AR placement modes slows the session or causes hit-test requests to fail.
- **Root cause:** Each XRHitTestSource is an active subscription. A browser may cancel unreferenced sources at an unspecified time or never, and may reject an unreasonable number of requests with NotAllowedError.
- **Fix:** Create one persistent XRHitTestSource per pointing mode and reuse it. Call cancel() once when that mode ends, and do not cancel the same source again because canceling an inactive source throws InvalidStateError.
- **Trade-off:** Every mode exit path must handle cleanup.
- **Self-check (runtime):** In an emulated AR session, switch between two placement modes repeatedly while counting created and canceled hit-test sources. Pass when: Only the current mode has an active source, and repeated switching produces no NotAllowedError or InvalidStateError.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://immersive-web.github.io/hit-test/)
- **Attribution:** immersive-web/hit-test specification, licensed under the W3C Software and Document License; content paraphrased

### Web game script with several valid integrity hashes is blocked by CSP (`ch_web57_csp_integrity_hashes_all_must_match`)
- **Platforms / Engine / Language:** web, mobile | `web` | js_ts
- **Symptom:** An external game script fails to execute even though one of its Subresource Integrity hashes appears in the CSP.
- **Root cause:** If a script specifies multiple recognized integrity metadata items, every item must match the policy hash sources. CSP inline-script hashes use UTF-8, whereas SRI hashes the raw fetched bytes.
- **Fix:** Generate integrity attributes and CSP hash sources together during the build. Include every recognized integrity hash of each external script in script-src, and recompute hashes from the correct representation when converting between inline and external scripts.
- **Trade-off:** Each build must keep HTML integrity attributes and response policies synchronized.
- **Self-check (runtime):** Build a page with a script containing two integrity hashes and run it under the generated CSP; then alter one hash or remove one matching CSP entry. Pass when: The unmodified script runs, and the altered script or inconsistent policy blocks execution.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://w3c.github.io/webappsec-csp/)
- **Attribution:** w3c/webappsec-csp specification, licensed under the W3C Software and Document License; content paraphrased

### glTF textures load on the authoring computer but fail or duplicate after web deployment (`ch_gltf57_relative_uri_case_normalization`)
- **Platforms / Engine / Language:** web, vr, pc | `agnostic` | js_ts, cpp
- **Symptom:** A model texture is missing on a deployed browser game, or the same texture is downloaded more than once.
- **Root cause:** glTF external resources resolve relative to the asset location. Filesystems differ in case sensitivity, and non-normalized relative paths can cause security warnings or cache misses.
- **Fix:** Write normalized relative paths, match filename capitalization exactly, percent-encode non-ASCII characters for maximum compatibility, and resolve each path against the glTF asset URL.
- **Trade-off:** Percent-encoded paths are slightly harder to read by hand.
- **Self-check (runtime):** Upload the asset to a case-sensitive static server under a nested subdirectory and load every external buffer and image; compare decoded URIs with the exact directory listing. Pass when: Every resource loads from the expected URL, and references to the same resource use one normalized URI.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc)
- **Attribution:** Khronos glTF 2.0 specification, licensed CC BY 4.0; content paraphrased

### A file named .glb is uploaded alone but still depends on external textures (`ch_gltf57_glb_external_dependencies`)
- **Platforms / Engine / Language:** web, vr, pc | `agnostic` | js_ts, cpp
- **Symptom:** A supposedly self-contained model loses textures when the single GLB file is moved or published.
- **Root cause:** A binary glTF container can still refer to external buffers and images; the .glb extension alone does not guarantee that all resources are embedded.
- **Fix:** Inspect the JSON chunk of every GLB. Embed external images and buffers when a self-contained asset is required, or publish all referenced files while preserving their relative paths.
- **Trade-off:** Embedding everything prevents sharing the same external texture cache across multiple assets.
- **Self-check (runtime):** Parse each shipped GLB and list buffer and image uri values that are not embedded data URLs; load a copy of the GLB from an empty directory. Pass when: Assets marked self-contained have no external URIs and render completely in isolation.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc)
- **Attribution:** Khronos glTF 2.0 specification, licensed CC BY 4.0; content paraphrased

### Compressed or extended glTF assets load incorrectly because extension requirements are undeclared (`ch_gltf57_required_extensions_manifest`)
- **Platforms / Engine / Language:** web, vr, pc | `agnostic` | js_ts, cpp
- **Symptom:** A loader receives a glTF asset whose extension declarations do not match the data, and the asset is rejected or rendered without required features.
- **Root cause:** Every extension used by an asset must appear in extensionsUsed. Extensions essential to loading or rendering must also appear in extensionsRequired, which must be a subset of extensionsUsed.
- **Fix:** After export or optimization, rebuild both extension arrays from the asset. Put optional visual enhancements only in extensionsUsed and essential extensions in both arrays, then compare the required list with the target loader capabilities.
- **Trade-off:** Providing core-format fallbacks allows optional extensions but can increase asset size.
- **Self-check (runtime):** Scan exported assets for extension objects, compare them with both arrays, and load a fixture requiring an unsupported extension. Pass when: The arrays are unique and consistent, and unsupported required extensions stop loading with a clear error instead of silently producing a broken asset.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc)
- **Attribution:** Khronos glTF 2.0 specification, licensed CC BY 4.0; content paraphrased

### glTF loader rejects compatible assets or accepts assets requiring a newer version (`ch_gltf57_version_and_minversion`)
- **Platforms / Engine / Language:** web, vr, pc | `agnostic` | js_ts, cpp
- **Symptom:** A model loader refuses a later minor-version glTF file, or tries to read a file that requires newer loader capabilities.
- **Root cause:** glTF separates asset.version from optional asset.minVersion. If minVersion exists, both its major and minor versions must be supported; otherwise the client checks the major version of asset.version.
- **Fix:** Implement the documented version check: evaluate minVersion when present, otherwise compare the major component of asset.version. Require minVersion to be no greater than version.
- **Trade-off:** Assets omitting optional newer fields remain simpler to support across loaders.
- **Self-check (runtime):** Run the loader against fixtures with a supported version, a later compatible minor version without minVersion, an unsupported minVersion, and an unsupported major version. Pass when: Compatible fixtures load and unsupported fixtures fail with a version error.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc)
- **Attribution:** Khronos glTF 2.0 specification, licensed CC BY 4.0; content paraphrased

### OpenXR keeps running on a lost headset because session loss returns a success code (`ch_openxr57_session_loss_pending_success_code`)
- **Platforms / Engine / Language:** vr | `vr` | cpp
- **Symptom:** After a headset disconnects, the VR game appears to continue but renders nothing or later fails repeatedly.
- **Root cause:** XR_SESSION_LOSS_PENDING is a success result returned during a grace period, although the runtime is no longer able to operate normally with that session.
- **Fix:** Handle XR_SESSION_STATE_LOSS_PENDING and XR_SESSION_LOSS_PENDING explicitly even when a generic check considers the call successful. Destroy the old session, poll xrGetSystem at a reasonable cadence for a new system, recreate graphics resources, and create a new session.
- **Trade-off:** Recreating the session interrupts gameplay and requires rebuilding device-dependent resources.
- **Self-check (runtime):** Inject a session-loss event and subsequent XR_SESSION_LOSS_PENDING results into the frame loop. Pass when: The game saves necessary state, destroys the old session, and either recovers with newly created resources or exits cleanly.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/session.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### Roblox Assistant ignores a custom skill or applies it to the wrong project (`ch_roblox57_assistant_skill_discovery`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A custom Assistant skill does not load automatically, or project-specific instructions affect a different Roblox game.
- **Root cause:** Assistant automatically loads enabled skills by matching requests to their frontmatter description. Skills belong to the Roblox account and are available in every place opened in Studio; custom names cannot use the reserved rbx- prefix.
- **Fix:** Give each custom skill a unique lowercase name without rbx-, write a description stating both what it does and when to use it, and state any project restrictions in the instructions. Disable enabled when the skill should not run.
- **Trade-off:** Project-specific skills must be managed manually because they are account-wide.
- **Self-check (runtime):** Parse all custom skill frontmatter and send matching and nonmatching requests to Assistant, checking the Loaded skill indicator. Pass when: Skill names are valid and unique, and the intended skill loads for matching requests without appearing as a match for unrelated work.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-57-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/assistant/skills)
- **Attribution:** Roblox Creator Docs prose, licensed CC BY 4.0; content paraphrased

### Some Tiled template instances keep old values after the shared template changes (`ch_tiled57_template_instance_overrides`)
- **Platforms / Engine / Language:** web, pc, mobile | `agnostic` | none
- **Symptom:** Editing a Tiled template updates most level objects but leaves particular instances unchanged.
- **Root cause:** Changing a property on a template instance marks that property as overridden. Detached instances are also disconnected from future template edits.
- **Fix:** Inspect template instance data for overridden properties and detached state. Keep shared values on the template, and replace an unintentionally overridden instance with a fresh instance of the template.
- **Trade-off:** Replacing an instance requires preserving its position and any intentional instance-specific settings.
- **Self-check (runtime):** Before exporting, list each template instance property stored locally and compare it with the expected per-instance override list. Pass when: Only intentional overrides differ from the template, and shared edits reach every connected instance.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://doc.mapeditor.org/en/stable/manual/using-templates/)
- **Attribution:** Tiled manual, copyright Tiled contributors; content paraphrased

### Godot exported game cannot parse a shared tool script that names EditorInterface (`ch_godot57_exported_tool_script_editorinterface`)
- **Platforms / Engine / Language:** pc, web | `godot` | gdscript
- **Symptom:** A tool script works in the Godot editor, but the exported game reports that EditorInterface does not exist.
- **Root cause:** Editor-only classes are absent from exported builds. The parser still sees a direct EditorInterface reference even when the surrounding runtime check uses Engine.is_editor_hint().
- **Fix:** Separate editor-only code into editor scripts, or inside shared code check Engine.is_editor_hint(), retrieve EditorInterface with Engine.get_singleton("EditorInterface"), and use it only if it is not null.
- **Trade-off:** Dynamic singleton access prevents static typing with the editor-only classes.
- **Self-check (runtime):** Export and launch a build containing the shared tool script, and also run the same scene inside the editor. Pass when: The exported game parses and runs the script, and the editor still connects to the inspector.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://forum.godotengine.org/t/editorinferface-class-not-available-on-exported-games/135435), [2](https://github.com/godotengine/godot/blob/master/doc/classes/Engine.xml)
- **Attribution:** Godot Engine source documentation, licensed MIT, and Godot community forum solution; content paraphrased

### An automated formatter should be checked for changes to Luau comments and escaped strings (`ch_roblox57_stylua_preserve_comments_and_escapes`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** After automated formatting, a Roblox script stops compiling or changes the value of a string containing backslashes and quotes.
- **Root cause:** Formatting can rewrite line breaks and string delimiters. Historical StyLua bugs attached following code to a line comment and produced incorrect escaping when changing string delimiters.
- **Fix:** Use a current pinned StyLua version, and make agent formatting checks compile the formatted script and compare literal values. Keep representative comment and escaped-string fixtures in the formatter test suite.
- **Trade-off:** Additional regression fixtures increase formatting test time slightly.
- **Self-check (runtime):** Format fixtures containing inline comments, long expressions with trailing comments, and strings with consecutive backslashes and quotes; compile each result and compare evaluated string values. Pass when: Every formatted fixture compiles, preserves literal values, and remains unchanged when formatted a second time.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-57-troubleshooting)
- **Sources:** [1](https://github.com/JohnnyMorganz/StyLua/issues/23), [2](https://github.com/JohnnyMorganz/StyLua/pull/29), [3](https://github.com/JohnnyMorganz/StyLua/issues/26), [4](https://github.com/JohnnyMorganz/StyLua/commit/aed953d7b580037d07e20052dbd52aeb3c0a3dcf)
- **Attribution:** StyLua source, issues and pull requests, licensed MPL-2.0; content paraphrased

## Wave 58: Challenge Playbook & Micro-Insights

Added by Wave 58 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### A web game service worker update misses changes in imported scripts (`ch_web58_service_worker_imported_scripts_use_http_cache`)
- **Platforms / Engine / Language:** web | `web` | js_ts
- **Symptom:** The main service worker file is unchanged, but an imported script changed, and players keep the old imported code.
- **Root cause:** updateViaCache is imports, all or none, and starts as imports. Imported classic scripts are fetched with cache mode no-cache only when updateViaCache is none, a force-bypass flag is set, or the registration is stale. A registration is stale when its last update check time is more than 86400 seconds ago. With the default imports mode, imported scripts can be served from the HTTP cache.
- **Fix:** Register the service worker with updateViaCache: 'none' when imported scripts must be checked on every update, or change the main service worker bytes so an update is detected. Serve update-sensitive scripts with short cache lifetimes.
- **Trade-off:** Bypassing the HTTP cache uses more network on update checks.
- **Self-check (runtime):** Change only an imported service worker script, check for updates with updateViaCache imports and none, and record whether the new import is installed. Pass when: Imported script changes are detected with updateViaCache none or an equivalent cache bypass.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/service-workers/#service-worker-registration-updateviacache)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### Moving a canvas to a worker fails after a rendering context was created (`ch_web58_transfer_control_to_offscreen_after_context`)
- **Platforms / Engine / Language:** web | `web` | js_ts
- **Symptom:** Calling transferControlToOffscreen() throws InvalidStateError.
- **Root cause:** transferControlToOffscreen() throws InvalidStateError if the canvas element's context mode is not none, which happens after a rendering context has already been created.
- **Fix:** Call transferControlToOffscreen() before getContext() on that canvas, then create the context on the OffscreenCanvas in the worker.
- **Trade-off:** The main thread can no longer draw on that canvas directly.
- **Self-check (runtime):** Call getContext() and then transferControlToOffscreen(), and repeat in the opposite order, recording errors. Pass when: Transfer succeeds only before a context exists, and worker rendering starts on the OffscreenCanvas.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://html.spec.whatwg.org/multipage/canvas.html#dom-canvas-transfercontroltooffscreen)
- **Attribution:** WHATWG HTML Standard, licensed CC BY 4.0; content paraphrased

### A canvas transferred to an OffscreenCanvas cannot be resized or given a context on the page (`ch_web58_placeholder_canvas_cannot_resize_or_get_context`)
- **Platforms / Engine / Language:** web | `web` | js_ts
- **Symptom:** After moving rendering to a worker, changing the canvas size or calling getContext() on the original canvas fails.
- **Root cause:** Once a canvas element has become a placeholder for an OffscreenCanvas, its natural size can no longer be changed, and it cannot have a rendering context.
- **Fix:** Resize the OffscreenCanvas in the worker instead of the placeholder canvas, and do not call getContext() on the placeholder. Send size changes to the worker by message.
- **Trade-off:** Resize logic must move to the worker.
- **Self-check (runtime):** Transfer a canvas, then try to change its width and call getContext() on the placeholder, and resize the OffscreenCanvas instead. Pass when: The placeholder is not resized or given a context, and the OffscreenCanvas size changes in the worker.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://html.spec.whatwg.org/multipage/canvas.html#dom-canvas-transfercontroltooffscreen)
- **Attribution:** WHATWG HTML Standard, licensed CC BY 4.0; content paraphrased

### Roblox tags set by a LocalScript are overwritten when tags replicate (`ch_roblox58_client_tags_overwritten_by_server_replication`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A client-side tag disappears after the server changes another tag on the same instance, or after the instance streams back in.
- **Root cause:** When tags replicate, all tags on an instance replicate at the same time. If a client sets a tag and the server later adds or removes a different tag on the same instance, the client's local tags are overwritten. In StreamingEnabled places, an instance that streams back in has properties and tags re-synchronized from the server, which can overwrite LocalScript tag changes.
- **Fix:** Treat server tags as authoritative. Keep client-only markers in a local table or attribute that the server does not replicate, or apply client tags again after streaming and server tag changes.
- **Trade-off:** Local-only markers are not visible to server queries such as GetTagged on the server.
- **Self-check (runtime):** Add a client tag, then change a different server tag on the same instance, and stream the instance out and back, recording the client's tags. Pass when: Client-only state survives server tag replication and streaming, or is restored afterward.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/CollectionService)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Roblox code assumes property replication arrives before a remote event (`ch_roblox58_next_generation_replication_order`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A client reads a property right after a remote event and sometimes sees the old value.
- **Root cause:** When Workspace.NextGenerationReplication is true, an alternate replication system changes how properties are replicated, and code should not rely on the ordering of property replication and remote events.
- **Fix:** Send the needed values in the remote event payload, or wait until the property change is observed, instead of assuming the property arrives before the event.
- **Trade-off:** Sending values in events duplicates data that also replicates as properties.
- **Self-check (runtime):** With NextGenerationReplication enabled, fire a remote after changing a property and record whether the client sees the new value when the event arrives. Pass when: Client logic does not depend on property updates arriving before remote events.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Workspace)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Roblox client code runs before persistent models have been sent (`ch_roblox58_loaded_does_not_mean_persistent_models_ready`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A client script looks for a persistent model after the game reports loaded, and the model is missing.
- **Root cause:** Workspace.PersistentLoaded fires when a player has been sent all current persistent models and part-less atomic models. Experience loading happens before persistent loading, and DataModel.Loaded does not indicate that all persistent models are present.
- **Fix:** Wait for Workspace.PersistentLoaded before client code depends on persistent models, rather than using only game.Loaded.
- **Trade-off:** Waiting can delay startup until persistent content arrives.
- **Self-check (runtime):** On a streaming-enabled client, check for persistent models at Loaded and again at PersistentLoaded. Pass when: Persistent models are accessed only after PersistentLoaded.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Workspace)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Assigning Roblox Workspace.CurrentCamera destroys other cameras in Workspace (`ch_roblox58_currentcamera_assignment_destroys_other_cameras`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Switching cameras makes previously created Camera objects disappear.
- **Root cause:** When Workspace.CurrentCamera is set, all other Camera objects in the Workspace are destroyed, including the previous CurrentCamera. Setting it to nil, or to a camera that is not a descendant of Workspace, creates and assigns a new Camera.
- **Fix:** Store extra cameras outside Workspace, such as in a Folder, and parent a camera to Workspace only when it should become current. Avoid setting CurrentCamera to nil.
- **Trade-off:** Cameras stored outside Workspace are not rendered until moved back.
- **Self-check (runtime):** Create two cameras in Workspace, assign CurrentCamera to one, and record whether the other still exists. Pass when: Spare cameras remain available because they are stored outside Workspace.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Workspace)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Roblox Massless is ignored when the part is its own assembly root (`ch_roblox58_massless_ignored_on_assembly_root`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A part marked Massless still adds mass and changes vehicle or character handling.
- **Root cause:** Massless stops a part from contributing mass or inertia only while it is welded to another part that has mass. If the part is its own assembly root, Massless is ignored and the part still contributes mass and inertia.
- **Fix:** Weld massless parts to a part that has mass, and make sure the massless part is not the assembly root unless every part in the assembly is massless.
- **Trade-off:** Weld setup must keep a massive root part.
- **Self-check (runtime):** Set Massless on a lone part and on a part welded to a heavier part, and compare assembly mass. Pass when: Massless reduces assembly mass only when the part is not the assembly root.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/BasePart)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Roblox bans tested in Studio do not apply to the published game (`ch_roblox58_banasync_studio_tests_not_production`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A ban tested in Studio, collaborative editing or Team Test does not ban the player in the live game.
- **Root cause:** Players:BanAsync can be tested in Studio, Team Create and Team Test, but those bans do not apply to production. Ban requests are attempted on production servers, not in Studio testing.
- **Fix:** Verify ban behavior on a production server with a test account, and do not treat a Studio ban as proof that live bans work. Keep BanningEnabled in mind, since it controls whether banning is enabled.
- **Trade-off:** Production tests need care so real players are not banned.
- **Self-check (runtime):** Call BanAsync in a Studio test and on a production test server, and record whether the ban applies in the live experience. Pass when: Live ban behavior is confirmed on a production server.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Players)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### A browser game logs a ResizeObserver loop error when resize callbacks change layout (`ch_web58_resize_observer_loop_undelivered_notifications`)
- **Platforms / Engine / Language:** web | `web` | js_ts
- **Symptom:** The console reports: ResizeObserver loop completed with undelivered notifications.
- **Root cause:** The Resize Observer specification reports that message when a resize loop finishes with undelivered notifications. This happens when observer callbacks keep changing sizes so notifications cannot all be delivered in the same loop.
- **Fix:** Avoid changing the observed element's size inside its own ResizeObserver callback, or defer the layout change to the next animation frame. Treat the message as a layout loop, not as a missing observer.
- **Trade-off:** Deferring layout changes can delay a resize by one frame.
- **Self-check (runtime):** Resize a canvas from inside its ResizeObserver callback and record whether the loop error appears, then defer the change and check again. Pass when: The loop error no longer appears during resize.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/resize-observer/)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### WebXR getDepthInformation throws when depth sensing is GPU optimized (`ch_webxr58_cpu_depth_requires_cpu_optimized_usage`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** Reading depth data on the CPU throws InvalidStateError.
- **Root cause:** XRFrame.getDepthInformation(view) throws InvalidStateError if the session's depthUsage is not cpu-optimized. cpu-optimized depth is intended for CPU access through XRCPUDepthInformation, while gpu-optimized depth is intended for GPU access.
- **Fix:** Request depth sensing with cpu-optimized in usagePreference when the game reads depth on the CPU, and use the GPU depth path when usage is gpu-optimized. Check session.depthUsage before calling getDepthInformation.
- **Trade-off:** CPU depth reads can cost more than GPU sampling.
- **Self-check (runtime):** Start depth sensing as gpu-optimized and as cpu-optimized, call getDepthInformation, and record errors. Pass when: CPU depth reads happen only when depthUsage is cpu-optimized.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/webxr-depth-sensing-1/)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### Deleting a WebXR persistent anchor fails for an unknown UUID (`ch_webxr58_delete_persistent_anchor_unknown_uuid`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** Removing a saved AR anchor rejects with InvalidStateError.
- **Root cause:** deletePersistentAnchor(uuid) rejects with InvalidStateError if the session's map of persistent anchors does not contain a mapping for that UUID. Otherwise it removes the mapping and calls delete() on the anchor.
- **Fix:** Delete only UUIDs returned by the current session's persistent anchor list, and handle InvalidStateError when the UUID is missing or already deleted.
- **Trade-off:** Tracking saved UUIDs adds persistence bookkeeping.
- **Self-check (runtime):** Call deletePersistentAnchor with a known UUID and with an unknown UUID, and record the results. Pass when: Known anchors are deleted, and unknown UUIDs are handled without breaking the session.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://immersive-web.github.io/anchors/)
- **Attribution:** Immersive Web Community Group specification, W3C Document License; content paraphrased
