# D01 — Creator Intent & Onboarding

> **Scope:** Turning an unskilled creator's spark (or an existing game folder) into a clear, confirmed `GAME_SPEC.md` with zero jargon or overwhelm.

## 1. Subdomains
- **Fresh Start vs. Non-Destructive Drop-In:** silently inspect the workspace before asking anything.
- **Outcome-First Intake:** when a creator says *"make it like X"*, separate the surface mechanism from the fun feeling they actually want, and confirm *"So what you actually want is…"* in plain words.
- **5-Card Onboarding & Echo-Back:** one single-question card at a time (≤2 plain sentences above it), ending with a plain-English echo-back of `GAME_SPEC.md`.
- **Adaptive Facilitation & Progressive Disclosure (L0–L3):** silent creator-mode detection, 3 human-native goal signals, live up-shift to full technical depth on fluency, and instant down-shift on fatigue. See [CREATOR_FACILITATION_FRAMEWORK.md](../CREATOR_FACILITATION_FRAMEWORK.md).

## 2. Smart Defaults (Silent)
- Never show internal audits, tool lists, or textbook prose to beginners (Core Principle #0).
- Save detailed workspace audits quietly to a file; reply in 1–2 friendly sentences + one simple card.
- Protect the creator's 1–2 unique creative ideas while auto-filling standard genre UX defaults.
- **Question the Request, Keep the Dream (Protocol 16):** when a creator asks for a huge feature list or copies a hyped game, gently separate what they want players to *feel* from the literal list, and confirm the smaller playable version in plain words.
- Keep a one-page scope behind the intake: the player's action, must-haves, won't-haves and done (`ch_scope_one_page`).

## 3. Verified AI / Superintelligence Integrations
- **Silent Context Audit:** automated file/engine detection before the first reply.
- **Intent Extraction & Plain-Language Summarization:** translate rough ideas or voice notes into structured `GAME_SPEC.md` milestones without asking technical questions.

## 4. Failure Modes & Trade-Offs
- **Overwhelm / wall-of-text drop-off:** cured by Core Principle #0 cards.
- **Scope creep vs. time-to-playable:** lock a 60-second playable vertical slice first; defer extra worlds/modes to v2.
- **`fm_platform_jargon_wall`:** quizzing an unskilled creator on Roblox vs. Godot vs. Unity vs. WebGL or Steam vs. itch.io before the fun is defined causes paralysis and drop-off; use the 3 plain-English signals + silent inference instead.
- **`fm_creator_overwhelm_dropoff`:** dumping walls of text, failing to down-shift when replies grow short or hesitant, or locking a fluent developer inside beginner scaffolding breaks trust; adapt with the bidirectional L0–L3 depth dial.

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` node in `ontology.json`.

### Scoping a game idea before building (`ch_scope_one_page`)
- **Symptom:** The idea keeps growing, or the team cannot say what done looks like.
- **Fix:** Write one page: a single sentence describing what the player does, the must-haves, an explicit won't-have list and a definition of done. Prove the core with a throwaway prototype before investing in art.
- **Concrete settings & micro-insights:**
  - List won't-haves explicitly so cut features stay cut.
  - Thomas Was Alone began as a 24-hour prototype; later attempts to replace its rectangles with costumed characters felt worse, so the essential look stayed.
  - Reuse of a starter kit still needs a distinct hook; near-identical reskins risk App Store guideline 4.3.
- **Trade-off:** A tight scope ships sooner but leaves some appealing ideas for later.
- **Sources:** [1](https://unity.com/blog/one-page-game-design-document) [2](https://www.gamedeveloper.com/business/-i-thomas-was-alone-i-from-24-hour-prototype-to-fully-fledged-game)

### Wave 4 challenge nodes (11)

Merged from the Wave 4 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Drop-in setup or agent edit silently changes project config (autoloads, play-mode options, client config) (`ch_dropin_config_overwrite_recovery`)
- **Symptom:** After an automated install or agent session, autoloads are missing, editor play-mode options changed, or a tool config lost custom entries.
- **Fix:** Commit or copy the project before any automated setup. After each setup step, diff project.godot, ProjectSettings/*.asset and tool config files against the baseline, and restore only the changed keys.
- **Concrete settings & micro-insights:**
  - godot-mcp-go issue #5: from versions 0.6.0 through 0.8.2, install --enable wrote the enabled line into project.godot but never ran the plugin's _enable_plugin hook, so the two game-side autoloads (MCPGameInspector, MCPGameInput) were missing. Editor-side commands still worked, so the install looked fine; runtime and input calls failed with a missing-singleton error that blamed the wrong cause.
  - Same issue: injecting the autoloads from _enter_tree was worse because it rewrote project.godot on every launch. The fix writes both autoloads in the installer, is a no-op when rerun, and leaves a same-named autoload that points at the user's own script alone.
  - CoplayDev unity-mcp issue #932 (Unity 6000.3.10f1): TestRunnerService saved and restored EditorSettings.enterPlayModeOptionsEnabled and enterPlayModeOptions around test runs, but an interrupted run skipped the restore, leaving m_EnterPlayModeOptionsEnabled: 1 and m_EnterPlayModeOptions: 1 in ProjectSettings.asset across editor sessions and polluting version-control diffs.
  - CoplayDev unity-mcp issue #7: clicking 'Configure Claude' rewrote claude_desktop_config.json from scratch and lost the user's custom config; the fix adds the entry instead of replacing the file.
  - Recovery order that follows from these reports: stop the tool, compare config files with git diff, restore only the changed keys, then rerun the tool's own check (godot-mcp doctor added a 'game autoloads' check that names missing entries).
- **Trade-off:** Diffing config after every automated step costs a little time, but config damage is quiet and often shows up later as an unrelated error.
- **Sources:** [1](https://gitmemories.com/regiellis/godot-mcp-go/issues/5) [2](https://gitmemories.com/CoplayDev/unity-mcp/issues/932) [3](https://gitmemories.com/CoplayDev/unity-mcp/issues/7)
- **Linked challenges:** `pairs_with` `ch_dropin_editor_stale_buffer_overwrite`: Both are silent losses of project state during agent edits.; `pairs_with` `ch_godot_mcp_bridge_connection`: Godot MCP bridge setup touches project.godot.; `requires` `qr_drop_in_existing`: Drop-in flow audits before editing.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.62.

### Editor saves its older copy over an agent's disk edit, or a crashed VCS plugin leaves merge markers in project files (`ch_dropin_editor_stale_buffer_overwrite`)
- **Symptom:** An agent's change disappears after the editor saves, or the project fails to parse and shows as missing after a crash.
- **Fix:** Save in the editor before asking an agent to edit an open file, and choose Reload when the editor reports a disk change. Commit to git before each agent session. If files stop parsing, search for conflict markers before deleting anything.
- **Concrete settings & micro-insights:**
  - Flockbay guide: if a script is open in the Godot editor while an agent changes it on disk, Godot asks whether to reload it; answering Reload keeps the agent's change, while saving the editor's copy writes the old text back over it.
  - Same guide: commit to git before each session in any setup, because editor undo covers one change while version control covers a bad afternoon.
  - godot-mcp guide (abyo.net): most node and property edits in the open scene go through UndoRedo, so Ctrl+Z also reverts agent edits, but scripts and other files are written to disk, so commit before a big change. Some bridges auto-dismiss 'Reload from disk?' dialogs that would otherwise stall a session.
  - godot-git-plugin issue #170: after the editor crashed during a commit, project.godot and every changed scene, resource and script contained leftover conflict markers, causing parse errors and a 'missing project' state. Recovery meant inspecting the files as text and removing the markers.
  - Godot docs: .godot/ and *.translation are the generated files to ignore in Godot 4.1 and later; Godot 3.x and 4.0 may store credentials in export_presets.cfg, so do not copy ignore rules across major versions.
- **Trade-off:** Reloading from disk discards unsaved editor changes, so save first; committing often adds small commits but makes recovery exact.
- **Sources:** [1](https://flockbay.com/blog/claude-for-godot/) [2](https://godot-mcp.abyo.net/guides/claude-code-godot) [3](https://gitmemories.com/godotengine/godot-git-plugin/issues/170) [4](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/best_practices/version_control_systems.rst)
- **Linked challenges:** `pairs_with` `ch_atomic_save_write_recovery`: Both recover lost file content from a known-good copy.; `pairs_with` `ch_agent_parallel_subagents_file_ownership`: Concurrent writers raise the same stale-copy risk.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.6.

### Agent treats an existing Roblox place as a fresh baseplate, or opens the wrong Studio instance (`ch_roblox_fresh_vs_existing_place_detection`)
- **Symptom:** A drop-in starts building as if the place were empty, or edits land in a different open Studio window.
- **Fix:** Before editing, list Studio instances and pick the intended studio_id; read PlaceId, GameId and PlaceVersion; list Workspace children and scripts in ServerScriptService; treat the place as existing if anything beyond the template defaults is present.
- **Concrete settings & micro-insights:**
  - DataModel.PlaceVersion is 0 for all unpublished experiences, and it matches the version shown in the place's Version History; it is not the client version.
  - DataModel.PlaceId: if the place has not been published to Roblox, this ID corresponds to the template being used. So a template place ID does not mean the place is new work, and a missing place ID does not mean it is empty.
  - The Baseplate template includes only two default objects, a SpawnLocation and the Baseplate (4x4 grid texture); Classic Baseplate includes only a baseplate with a legacy stud texture. Extra Workspace children, or any scripts, are evidence of existing work.
  - Studio MCP: list_roblox_studios returns each instance's name, Studio instance ID and place ID; local places without a place ID are listed by name only. Every tool call takes studio_id, and an instance can get a new ID when its place closes, so list again after closing.
  - Studio MCP: a template ID from list_place opens a new unpublished place from that template, and open_place closes any place already open in that instance first. Opening a template is therefore a fresh start, not a drop-in.
  - search_game_tree explores the instance hierarchy as flat JSON with filters by path, instance type and keyword, which lets an audit count scripts and Workspace children without editing.
- **Trade-off:** Combining several signals costs a few read-only calls, but a false 'fresh' result risks overwriting a creator's existing place.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/DataModel.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/resources/templates.md) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/studio/mcp.md)
- **Linked challenges:** `pairs_with` `ch_roblox_headless_studio_mcp_limits`: Headless Studio has no undo, so a wrong fresh/existing call is costly.; `requires` `qr_drop_in_existing`: Drop-in detection precedes edits.; `pairs_with` `ch_dropin_config_overwrite_recovery`: Both protect existing work during automated setup.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### Generated code uses APIs removed or renamed in the project's engine version (`ch_engine_version_probe_before_generation`)
- **Symptom:** Scripts fail to parse or warn as obsolete after generation, for example TileMap in Godot 4.3+ or FindObjectOfType in Unity 6.
- **Fix:** Probe the version from project files before writing code: Godot project.godot config_version and config/features, Unity ProjectSettings/ProjectVersion.txt. Then generate against that version and scan for names changed since.
- **Concrete settings & micro-insights:**
  - Godot: a third-party migration skill reads project.godot and maps config_version=5 with config/features=PackedStringArray("4.N", ...) to Godot 4.N, config_version=5 without config/features to 4.x with unknown minor, and config_version=4 to Godot 3.x. It also says never open a project with an older engine than the one that saved it.
  - Godot 4.3: TileMap layers moved to individual TileMapLayer nodes (GH-87379, GH-89179); TileMap is deprecated but stays for a while, and scripts must be updated.
  - Same migration skill: the 3-to-4 converter makes no backup, so the tree must be committed first; it also reports that --check-only exits 0 even on errors, so never trust that exit code.
  - Unity 6.0 upgrade guide: Object.FindObjectsOfType and Object.FindObjectOfType are obsolete; use FindObjectsByType, or FindFirstObjectByType / FindAnyObjectByType. The old calls sorted by Instance ID, which is slow above about 100 objects; FindObjectsSortMode.None is recommended.
  - Unity 6.0: DepthAuto, ShadowAuto and VideoAuto graphics formats are obsolete and produce compile errors; Enlighten baked GI and auto-generated lighting were removed.
  - The migration skill notes that after an upgrade, version control is the only way back for some mesh and resource formats, so commit before upgrading.
- **Trade-off:** Version probing and migration scans add a step, but they prevent a batch of avoidable compile errors and silent behavior changes.
- **Sources:** [1](https://www.skillsdirectory.com/skills/mattmakes-godot-version-migration) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/migrating/upgrading_to_godot_4.3.rst) [3](https://gamefromscratch.com/godot-tilemap-replaced-with-tilelayers/) [4](https://docs.unity.com/en-us/engine/6000.0/manual/upgrade-guides/upgrade-guide-unity6.md)
- **Linked challenges:** `pairs_with` `ch_dropin_config_overwrite_recovery`: Opening or converting a project can rewrite project.godot, so probe on a committed copy.; `pairs_with` `qr_pick_engine`: Engine and version choice constrains generated code.; `pairs_with` `ch_roblox_playtest_edit_sync_loss`: Hypothesis: version or place-state probes should also check whether a Roblox playtest session holds unsynced edits before drop-in changes. Not verified in this pass.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### 'Make it like X' copies the surface theme instead of the feeling that makes X work (`ch_reference_game_feeling_vs_surface`)
- **Symptom:** The creator names a hit game, and the build copies its look or theme while missing why players keep playing.
- **Fix:** Restate the request as a feeling plus a core action, list which surface features are optional, and confirm the smaller version in plain words.
- **Concrete settings & micro-insights:**
  - Balatro (LocalThunk, Rogueliker interview): the poker theme 'was slapped on top of the game I was already creating mainly as an onboarding tool'; real poker players say it has almost no mechanical similarities to poker apart from hand rankings. The game grew from Big Two, a Cantonese shedding game.
  - Same interview: the central mechanic is scoring as many chips as possible to beat an ever rising required score, with interlocking mechanics and synergies. Early on there were no Jokers; the main strategic mechanic was a shop that upgraded card levels, and that iteration was lacking.
  - Same interview: balance is judged by feel ('if the picture FEELS level but actually isn't, that is better than it being technically level but feeling askew'), and almost all balance changes are number changes (cost, rarity, chip or mult bonus).
  - Vampire Survivors (Game Developer, reporting a Game Informer interview): Galante was first inspired by the mobile game Magic Survival; his gambling-app background influenced the treasure chest openings, not the whole design. He built basics with default engine assets and kept the chaotic look of mis-sized sprites.
  - Celeste (Maddy Thorson): the feel comes from many small forgiveness rules that widen timing and positioning windows, not from the difficulty label.
- **Trade-off:** Asking about the feeling adds one question, but it avoids building a look-alike that lacks the reference game's hook.
- **Sources:** [1](https://rogueliker.com/balatro-interview/) [2](https://www.gamedeveloper.com/design/vampire-survivors-development-sounds-like-an-open-source-fueled-fever-dream) [3](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html)
- **Linked challenges:** `pairs_with` `ch_scope_one_page`: The feeling statement feeds the one-page scope.; `pairs_with` `ch_reference_game_ip_boundaries`: Borrowing the feeling is safer than copying expression.; `pairs_with` `ch_survivors_loop_pacing`: Survivors-like requests map to nested loop clocks.; `solves` `fm_hype_cargo_cult`: Separates the desired feeling from copying a hyped game's surface.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.58.

### A reference-game request drifts into copying art, names, UI or distinctive expression (`ch_reference_game_ip_boundaries`)
- **Symptom:** The creator asks for the same characters, art style, icons, name or screen layout as a named game.
- **Fix:** Keep the mechanic and feeling, replace names, art, music, characters, icons and UI layout with original work, and flag anything that would make a layperson mistake it for the original.
- **Concrete settings & micro-insights:**
  - Tetris Holding v. Xio Interactive (2012): falling blocks, lines, a grid and a next-piece box were not protectable on their own, but the court held that protection can cover the way rules are expressed; Mino copied the style, look, movement, rotation, colors and texture of the blocks, grid size, ghost pieces and field dimensions, and lost.
  - Spry Fox v. Lolapps (Triple Town vs Yeti Town): the defendant argued basic gameplay was not protectable; the court refused to dismiss the copyright claim, finding Yeti Town appropriated expressive elements even though cosmetic changes (bears to yetis, 2D to 3D) were made. The case later settled.
  - Argo Law: copyright protects expression, not ideas; game mechanics are usually the domain of patents, and mechanic patents are rare. Individual assets are protected, so clones need original assets.
  - Roblox IP guidelines: you can still infringe even if you did not monetize, credited the original creator, downloaded it from the internet, or saw others use it. Repeat infringers can lose accounts.
  - Dire Decks vs Wildcard (discussed by Argo Law): the dispute centered on copied graphical style, UI elements, color choices and card iconography, not just shared rules.
- **Trade-off:** Original presentation takes more effort than copying, but it avoids takedowns and keeps the creator's own identity. This is general information, not legal advice.
- **Sources:** [1](https://argolawyer.com/legality-of-cloning-games-dire-decks-wildcard-and-tetris/) [2](https://en.wikipedia.org/wiki/Spry_Fox,_LLC_v._Lolapps,_Inc.) [3](https://arstechnica.com/gaming/2012/10/legal-landscape-gets-tougher-for-blatant-game-clones/) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/publishing/ip-guidelines.md)
- **Linked challenges:** `constrains` `ch_reference_game_feeling_vs_surface`: The feeling can be borrowed; protected expression cannot.; `pairs_with` `qr_license_check`: Asset licensing checks complement clone boundaries.; `pairs_with` `ch_asset_license_cc_gpl_traps`: Borrowed assets carry their own license terms.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.5.

### Creator describes the game with feel words ('floaty', 'snappy', 'juicy', 'kind') that do not map to settings (`ch_feel_words_to_tuning_parameters`)
- **Symptom:** The creator says it feels floaty, sluggish, weightless or not juicy, and nobody knows which number to change.
- **Fix:** Map the word to its layer (tuning, juice or forgiveness), pick the matching parameters, start from published ranges, and change one value per build while logging it.
- **Concrete settings & micro-insights:**
  - Floaty jump: use stronger gravity while falling, about 2x rising gravity; for a 3-tile jump reaching its top in 0.36 s the fall takes about 30% less time. Second Nature gives 1.5 to 2.2 times gravity when falling, with a fall cap.
  - Short hop: on release while rising, multiply upward speed by about 0.35 (GameDev.net); Second Nature gives a cut to 40 to 50%, and says to guarantee a minimum hop so fast taps are not ignored.
  - Snappy movement: reach full speed in 0.05 to 0.12 s, stop in 0.04 to 0.08 s, and turn at twice that rate; answer input under 100 ms press-to-visible-change, under 50 ms for action games.
  - Juicy hit: hitstop light 50 ms, medium 80 ms, heavy 120 to 150 ms, never over 200 ms (wefav); Second Nature gives light 2 to 4, medium 5 to 8, heavy 9 to 14 frames at 60 fps. Hit flash is pure white for 2 frames.
  - Kind but hard (Celeste): widen timing and positioning windows slightly in the player's favor; Second Nature gives coyote time about 80 to 120 ms and jump buffer 80 to 130 ms.
  - Juice has limits: in Kao's 2020 study of 3,018 players, medium and high juice beat none and extreme; feedback scaled to success helps, and juice cannot fix a floaty jump.
  - Camera damping starting point: lambda about 6 for position and 10 for rotation (wefav). Live tuning tip: change one value at a time and double or halve it first, because tiny changes tell you nothing.
- **Trade-off:** Starting values are defaults to tune by feel on the target device, not fixed rules; some games want floaty on purpose.
- **Sources:** [1](https://gamedev.net/tutorials/programming/general-and-gameplay-programming/why-your-jump-feels-floaty-three-fixes-with-real-numbers-r6180) [2](https://secondnature.sunilpai.dev/) [3](https://wefav.com/notes/game-feel/) [4](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html)
- **Linked challenges:** `pairs_with` `ch_hit_impact`: 'Juicy' maps to hitstop, shake, squash and flash values.; `pairs_with` `ch_platformer_forgiveness`: 'Kind' or 'fair' maps to coyote time and buffers.; `pairs_with` `ch_reference_game_feeling_vs_surface`: Feel words often appear inside 'make it like X' requests.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.6.

### First intake question is open-ended, technical or sensitive, and beginners stall or drop off (`ch_intake_first_question_easy_choice`)
- **Symptom:** A beginner faces an open question or an engine/platform question first and gives a thin answer or stops.
- **Fix:** Open with a multiple-choice card that anyone can answer in seconds, keep wording plain, and move technical or sensitive questions later or infer them silently.
- **Concrete settings & micro-insights:**
  - SurveyMonkey, across more than 25,000 surveys: surveys starting with a multiple-choice question had completion rates more than 5 percentage points higher than those starting with an open-ended question, and nearly 2 points higher than those starting with matrix or dropdown questions.
  - Qualtrics: start with straightforward, easy, non-sensitive questions; leave sensitive questions until near the end; keep a survey short, typically under five minutes, about 15 simple questions.
  - Qualtrics: an open-ended text question counts for about three multiple-choice questions, and respondents average about 3 multiple-choice questions per minute.
  - These are survey findings, not game-creator studies; applying them to creator intake is a reasonable transfer, not a measured result (untested hypothesis for this context).
- **Trade-off:** Choice cards are easy to answer but can bias the creator toward listed options, so keep a free-text path.
- **Sources:** [1](https://www.surveymonkey.com/curiosity/want-higher-completion-rates-get-your-first-question-right/) [2](https://www.qualtrics.com/articles/strategy-research/question-sequence-flow-style/)
- **Linked challenges:** `solves` `fm_platform_jargon_wall`: An easy first card avoids opening with engine or store jargon.; `pairs_with` `qr_facilitation_inference`: Infer platform silently instead of asking first.; `pairs_with` `ch_creator_question_fatigue_signals`: Question count and difficulty drive drop-off.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.55.

### Creator tires of questions or long replies during an AI-assisted build (`ch_creator_question_fatigue_signals`)
- **Symptom:** Replies get shorter, the creator repeats themselves, or they stop responding after several questions.
- **Fix:** Limit questions per turn, keep answers brief, confirm progress often, and switch to defaults plus one simple choice when fatigue appears.
- **Concrete settings & micro-insights:**
  - arXiv 2411.09916 (26 participants, complex web development task): nine failure types grouped into incorrect or incomplete responses, cognitive overload and context loss; 17 participants ultimately abandoned ChatGPT due to persistent failures.
  - Same study: unhelpful responses increased the likelihood of abandonment by a factor of 11, while each additional prompt reduced abandonment probability by 17%.
  - Qualtrics: long questionnaires are mostly left unfinished, and plain language lowers fatigue; one open text question costs about as much effort as three multiple-choice questions.
  - Transfer to game-creator onboarding is untested here; treat the numbers as signals from software-engineering assistant use.
- **Trade-off:** Fewer questions reduce fatigue but risk guessing wrong, so echo back assumptions for correction.
- **Sources:** [1](https://arxiv.org/abs/2411.09916) [2](https://www.qualtrics.com/articles/strategy-research/question-sequence-flow-style/)
- **Linked challenges:** `solves` `fm_creator_overwhelm_dropoff`: Short replies and fewer questions counter overwhelm.; `pairs_with` `qr_progressive_disclosure`: Down-shift depth when fatigue appears.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.77, novelty 0.52.

### Spec misses fields (audience, session length, platform, input, engine version) and rework follows (`ch_game_spec_completeness_fields`)
- **Symptom:** Late changes to platform, controls, session length or audience force redesign of UI, loop or content.
- **Fix:** Before prototyping, fill a short brief: pitch, target player, core loop, pillars, first playable goal, expected session length, target platform and hardware, input plan and engine version.
- **Concrete settings & micro-insights:**
  - StraySpark GDD template: a short brief before prototyping needs pitch, target player, core loop, pillars and first playable goal. 'For everyone who likes games' is not an audience.
  - Same template: write boring technical decisions early, including engine version, target platforms, target hardware, save format and input plan, because they affect scope and production risk.
  - Same template: use three design pillars, not seven; pillars should reject features. List content as counts, and if the demo needs 12 enemy types, the demo is too large.
  - Same template: for each system, name its first playable version; 'inventory' can secretly mean drag-and-drop UI, weight, stacks, crafting, equipment, hotbar, sorting, rarity, vendors, containers and multiplayer replication.
  - Prompt guidance for AI game makers (nilo.io): define a complete loop (start, play, win or lose, score, restart), because if the prompt skips a stage the generator usually skips it too; specify controls, and scope to one screen or a 60-second round.
  - Related repo finding (ch_agent_game_unplayed_done): every unwritten rule is chosen by the agent, so missing spec fields become silent choices.
- **Trade-off:** A fuller spec reduces rework but can overwhelm beginners, so fill defaults silently and confirm them in the echo-back.
- **Sources:** [1](https://www.strayspark.studio/blog/game-design-document-template-indie-developers-2026) [2](https://nilo.io/articles/rosebud-ai-prompt-examples)
- **Linked challenges:** `pairs_with` `ch_scope_one_page`: Completeness fields sit inside the one-page scope.; `pairs_with` `ch_agent_game_unplayed_done`: Unwritten rules get chosen by the agent.; `solves` `fm_over_engineered_scope`: Explicit cut rules and counts keep scope bounded.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.5.

### Latest tester feedback overrides the original design intent and the spec drifts (`ch_spec_drift_from_feedback`)
- **Symptom:** The game slowly becomes something else, and the original hook is gone.
- **Fix:** Keep the core intent and won't-haves written down; investigate the reason behind feedback before changing design; keep the design document updated.
- **Concrete settings & micro-insights:**
  - The Grove postmortem (Game Developer, 2017): the team listed 'lackluster updating of the Game Design Document' and took faculty feedback at face value. The pitch had players with no direct control over characters, like Lemmings; one tester suggested direct control, the team followed it, and the result wandered from the concept.
  - Same postmortem: sprint deliverables were not explicitly communicated, which led to over-scoping; features were not cut early enough; there was no code or art lock.
  - Balatro interview: LocalThunk balances by feel and patches what testers or the community show is clearly wrong, then reassesses, rather than changing direction on single comments.
- **Trade-off:** Holding the core intent can ignore useful feedback, so log feedback and decide against the written pillars.
- **Sources:** [1](https://www.gamedeveloper.com/design/good-but-not-great-the-grove-postmortem) [2](https://rogueliker.com/balatro-interview/)
- **Linked challenges:** `pairs_with` `ch_scope_one_page`: Written won't-haves resist drift.; `pairs_with` `ch_game_spec_completeness_fields`: A maintained spec records intent and decisions.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.55.

### Wave 4 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Drop-in preflight: commit first, probe engine version and existing-project signals, then diff project.godot, ProjectSettings and tool config after every automated setup step.
- Godot editor can save an older open buffer over an agent's disk edit; choose Reload, and commit before sessions.
- Roblox fresh-place detection combines PlaceVersion (0 if unpublished), template contents and script counts; a template ID opens a new unpublished place.
- Restate 'make it like X' as feeling plus core action; keep mechanics, replace protected expression such as art, names, UI layout and distinctive look.
- Map feel words to starting ranges: falling gravity about 2x, short-hop cut about 0.35 to 50%, full speed in 0.05 to 0.12 s, light hitstop about 50 ms.
- Open intake with an easy multiple-choice question; keep replies short; record missing spec fields such as session length, platform and input plan.

## Subdomain Synopses & Meta-Thoughts

Category-level synthesis written by the subdomain leads and domain stewards over the Wave 4 worker findings. Each synopsis explains the recurring mechanism behind a group of challenges; each meta-thought records the design principle or process lesson that follows. Hypotheses are labelled and remain untested until a playtest or field report confirms them.

### Drop-in upgrade of an existing project

**Nodes:** `ch_dropin_config_overwrite_recovery`, `ch_dropin_editor_stale_buffer_overwrite`, `ch_roblox_fresh_vs_existing_place_detection`, `ch_engine_version_probe_before_generation`

Drop-in work fails quietly more often than loudly. Setup tools and agent bridges rewrite project.godot, ProjectSettings.asset or client config and leave the project looking fine: godot-mcp-go 0.6.0 through 0.8.2 enabled the plugin without running _enable_plugin, so game autoloads were missing and runtime errors blamed the wrong cause; an interrupted unity-mcp test run left enterPlayModeOptions changed in ProjectSettings.asset; unity-mcp 'Configure Claude' rewrote claude_desktop_config.json from scratch. A second loss path is the editor itself: saving an open script writes the editor's older copy over an agent's disk edit, and a crashed Godot Git plugin left merge markers in project.godot and every changed file. On Roblox, no single signal proves a place is fresh: PlaceVersion is 0 for unpublished places, an unpublished PlaceId is the template's ID, and the Baseplate template ships only a SpawnLocation and the Baseplate, so detection must combine publish state, template contents and script counts, aimed at the right studio_id. Engine version mismatches add a third path: Godot 4.3 deprecated TileMap for TileMapLayer, and Unity 6 made FindObjectOfType obsolete. The shared fix is a committed baseline, a read-only probe of state and version, and a diff of config after every automated step.

**Meta-thought:** The pattern across these reports is that automated setup is trusted because it reports success, while the damage sits in files nobody diffs. A drop-in steward should treat 'the tool said OK' as unverified until config, autoloads and open editor buffers are compared with a committed baseline. Roblox needs the same stance with different signals, because publish metadata can look like a template even when the place holds work. Version probing belongs in the same preflight: generating code before reading config/features or ProjectVersion.txt turns a version mismatch into a batch of compile errors that look like logic bugs.

### Creator intent: reference games, IP boundaries and feel words

**Nodes:** `ch_reference_game_feeling_vs_surface`, `ch_reference_game_ip_boundaries`, `ch_feel_words_to_tuning_parameters`

Creators describe intent by naming a game or a feeling, and both need translation. Balatro's designer says the poker theme was added mainly as an onboarding tool over a game inspired by Big Two, and that the core is scoring chips against an ever rising required score; Vampire Survivors was first inspired by Magic Survival and was built with default engine assets. So 'make it like X' should be restated as a feeling plus a core action, with the theme treated as optional presentation. The same request has a legal edge: Tetris v. Xio held that falling blocks and a grid are not protectable alone, yet Mino's copied look, colors, ghost pieces and field dimensions infringed; Spry Fox v. Lolapps refused dismissal even though bears became yetis and 2D became 3D; Roblox notes that credit or non-monetization does not excuse infringement. Feel words map to parameters: floaty jumps use about 2x falling gravity, short hops cut upward speed to about 0.35 or 40 to 50%, snappy movement reaches full speed in 0.05 to 0.12 s, hitstop starts near 50 ms for light hits and stays under 200 ms, and Kao's 3,018-player study found medium and high juice beat none and extreme.

**Meta-thought:** Intent capture is a translation layer, not a transcription layer. The useful output is a small table: the feeling, the core action, the optional surface, the protected expression to avoid, and the parameters that carry each feel word. Keeping IP boundaries in the same step as reference-game intake matters because the moment a creator says 'like Tetris' is when copied art and layout are most likely to be requested. Feel-word mappings should be stored as starting ranges with their source, since several published values are the author's own defaults.

### Intake questions, fatigue and spec completeness

**Nodes:** `ch_intake_first_question_easy_choice`, `ch_creator_question_fatigue_signals`, `ch_game_spec_completeness_fields`, `ch_spec_drift_from_feedback`

Beginner intake works best when the first question is easy and the conversation stays short. SurveyMonkey, across more than 25,000 surveys, found multiple-choice first questions had completion rates more than 5 percentage points higher than open-ended first questions and nearly 2 points higher than matrix or dropdown starts. Qualtrics advises easy, non-sensitive opening questions, surveys under five minutes (about 15 simple questions), and notes an open text answer costs about as much as three multiple-choice questions. In AI-assisted software work (arXiv 2411.09916, 26 participants), 17 abandoned the assistant, and unhelpful responses raised abandonment likelihood by a factor of 11. Specs then need the boring fields: StraySpark lists target player, expected session length, engine version, target platforms, hardware and input plan, and says 'for everyone who likes games' is not an audience; prompt guidance says a skipped loop stage is usually skipped by the generator. The Grove postmortem shows drift: feedback taken at face value moved a no-direct-control concept toward direct control.

**Meta-thought:** There is a tension between asking less and specifying more. The resolution used here is to ask one easy choice first, infer or default the technical fields, and echo them back inside a short spec that records intent and won't-haves. The survey and assistant-abandonment numbers come from outside game-creator onboarding, so their transfer is an untested hypothesis and should be validated with creator sessions before being treated as a rule. Spec drift is a maintenance problem: a spec that is not updated becomes a record of the latest tester rather than the creator's intent.

### Cross-domain links

Typed edges that connect this domain to other domains after the Wave 4 merge. Hypothesis links are untested.

- `ch_creator_question_fatigue_signals` (D01) **pairs_with** `qr_progressive_disclosure` (router): Down-shift depth when fatigue appears.
- `ch_creator_question_fatigue_signals` (D01) **solves** `fm_creator_overwhelm_dropoff` (router): Short replies and fewer questions counter overwhelm.
- `ch_dropin_config_overwrite_recovery` (D01) **pairs_with** `ch_godot_mcp_bridge_connection` (D17): Godot MCP bridge setup touches project.godot.
- `ch_dropin_config_overwrite_recovery` (D01) **requires** `qr_drop_in_existing` (router): Drop-in flow audits before editing.
- `ch_dropin_editor_stale_buffer_overwrite` (D01) **pairs_with** `ch_agent_parallel_subagents_file_ownership` (D17): Concurrent writers raise the same stale-copy risk.
- `ch_dropin_editor_stale_buffer_overwrite` (D01) **pairs_with** `ch_atomic_save_write_recovery` (D05): Both recover lost file content from a known-good copy.
- `ch_engine_version_probe_before_generation` (D01) **pairs_with** `ch_roblox_playtest_edit_sync_loss` (D17): Hypothesis: version or place-state probes should also check whether a Roblox playtest session holds unsynced edits before drop-in changes. Not verified in this pass.
- `ch_engine_version_probe_before_generation` (D01) **pairs_with** `qr_pick_engine` (router): Engine and version choice constrains generated code.
- `ch_feel_words_to_tuning_parameters` (D01) **pairs_with** `ch_hit_impact` (D10): 'Juicy' maps to hitstop, shake, squash and flash values.
- `ch_feel_words_to_tuning_parameters` (D01) **pairs_with** `ch_platformer_forgiveness` (D03): 'Kind' or 'fair' maps to coyote time and buffers.
- `ch_game_spec_completeness_fields` (D01) **pairs_with** `ch_agent_game_unplayed_done` (D17): Unwritten rules get chosen by the agent.
- `ch_game_spec_completeness_fields` (D01) **solves** `fm_over_engineered_scope` (router): Explicit cut rules and counts keep scope bounded.
- `ch_greybox_kill_gate_criteria` (D02) **pairs_with** `ch_scope_one_page` (D01): The scope's definition of done sets the gate.
- `ch_greybox_placeholder_feedback_bias` (D02) **pairs_with** `ch_feel_words_to_tuning_parameters` (D01): Feedback timing shapes feel words like snappy.
- `ch_intake_first_question_easy_choice` (D01) **pairs_with** `qr_facilitation_inference` (router): Infer platform silently instead of asking first.
- `ch_intake_first_question_easy_choice` (D01) **solves** `fm_platform_jargon_wall` (router): An easy first card avoids opening with engine or store jargon.
- `ch_reference_game_feeling_vs_surface` (D01) **pairs_with** `ch_survivors_loop_pacing` (D03): Survivors-like requests map to nested loop clocks.
- `ch_reference_game_feeling_vs_surface` (D01) **solves** `fm_hype_cargo_cult` (router): Separates the desired feeling from copying a hyped game's surface.
- `ch_reference_game_ip_boundaries` (D01) **pairs_with** `ch_asset_license_cc_gpl_traps` (D15): Borrowed assets carry their own license terms.
- `ch_reference_game_ip_boundaries` (D01) **pairs_with** `qr_license_check` (router): Asset licensing checks complement clone boundaries.
- `ch_roblox_fresh_vs_existing_place_detection` (D01) **pairs_with** `ch_roblox_headless_studio_mcp_limits` (D17): Headless Studio has no undo, so a wrong fresh/existing call is costly.
- `ch_roblox_fresh_vs_existing_place_detection` (D01) **requires** `qr_drop_in_existing` (router): Drop-in detection precedes edits.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_start_new_game`, `qr_drop_in_existing`, `qr_facilitation_inference`, `qr_progressive_disclosure` (Trigger A; progressive disclosure also Trigger E).
- **Detailed References:** [CREATOR_FACILITATION_FRAMEWORK.md](../CREATOR_FACILITATION_FRAMEWORK.md) · [SKILL.md](../../skills/gamer-getting-started/SKILL.md) · [UPGRADE_PATCH_DROP_IN.md](../../UPGRADE_PATCH_DROP_IN.md) · [GAMING_BOT_OPERATING_MANUAL.md](../../GAMING_BOT_OPERATING_MANUAL.md) · [ROBLOX_LIFECYCLE_OUTLINE.md](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md)
- **Challenge Nodes:** `ch_scope_one_page` (look up with `scripts/qr.py --id` or `--neighbors`).
