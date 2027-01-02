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

### Wave 7 challenge nodes (6)

Merged from the Wave 7 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Undoing an agent's bad change with git checkout, reset or clean also deletes the creator's own uncommitted work (`fm_git_undo_discards_uncommitted_work`)
- **Symptom:** The assistant's change was wrong, and when it was undone, my own unsaved edits disappeared too.
- **Failure class:** build_publish_toolchain
- **Root cause:** Git can only restore what it has stored; commands that reset to the last commit treat every uncommitted change as disposable, so they remove the creator's unsaved work along with the agent's.
- **Fix:** Before any agent edit session, record the git state: current branch or detached HEAD, uncommitted changes, untracked files and stashes. Save a restore point that includes the creator's uncommitted work, such as a commit on a temporary branch or a snapshot copy, instead of discarding changes. Never use git checkout -- ., git reset --hard or git clean -fd as an undo, because they delete everything uncommitted, including work the agent did not make. Keep a separate copy of ignored files that cannot be recreated.
- **Signals:** HEAD detached at; nothing to commit, working tree clean; Changes not staged for commit
- **Self-check (static):** Before editing, run git rev-parse --abbrev-ref HEAD, git status --porcelain --untracked-files=all and git stash list, and record the result. If anything is uncommitted or untracked, create a snapshot commit on a temporary ref (for example git stash create stored under refs) or copy the working tree, including untracked files, before changing anything. Block reset, checkout and clean undo commands unless a snapshot exists. Pass when: A restore point containing all pre-edit uncommitted and untracked work exists before the first edit.
- **Concrete settings & micro-insights:**
  - Practitioner experiment with 40 scripted cases of agent turns going bad: git checkout -- . && git clean -fd lost something for good in 27 of 40 cases, passed 10 and lost but recoverable in 1.
  - Same experiment: git stash -u passed 9, left 21 recoverable and lost 8 for good; a checkpoint copy of the project passed 20, left 16 recoverable and lost 2; the author's own undo tool passed 30.
  - Same experiment: checkout throws away everything uncommitted, including edits the creator made while the agent worked, and cannot bring back a file the agent overwrote if it was never committed.
  - Same experiment: none of the four undo methods saved an ignored folder, and a nested git repository deleted with its uncommitted work was also lost.
  - Same experiment's advice: commit before prompting; do not treat git checkout -- . as undo.
  - Existing related node: an editor can save its older buffer over an agent's disk edit, which is another way uncommitted work is lost.
- **Trade-off:** Committing or snapshotting before each agent session costs a step but makes every later undo safe.
- **Sources:** [1](https://dev.to/arshadk07/i-tested-40-ways-an-ai-coding-agent-can-wreck-a-repo-git-checkout-lost-work-for-good-in-27-452d)
- **Linked challenges:** `same_root_cause` `ch_dropin_editor_stale_buffer_overwrite`: Both lose uncommitted work during agent edits.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.68.

### Textures, models or audio are broken after cloning or switching branches because the files are Git LFS pointer text instead of the real assets (`fm_git_lfs_pointer_checked_out_instead_of_asset`)
- **Symptom:** After getting the project from version control, pictures, models or sounds are broken or missing.
- **Failure class:** build_publish_toolchain
- **Root cause:** With LFS, the repository stores a small text pointer and the real content is fetched by a filter during checkout; if that filter is missing or skipped, the working tree keeps the pointer text, which engines cannot read as an asset.
- **Fix:** Install Git LFS and run git lfs install before checkout, make sure the LFS filters are configured and GIT_LFS_SKIP_SMUDGE is not set, then run git lfs pull and reopen the project so assets reimport. Set up LFS tracking before committing large binary assets, and add an explicit git lfs pull step in automated checkouts.
- **Signals:** version https://git-lfs.github.com/spec/v1; Encountered 1 file(s) that should have been pointers, but weren't
- **Self-check (static):** Scan asset files tracked by LFS patterns and flag any file under 1024 bytes whose first line is 'version https://git-lfs.github.com/spec/v1'; also check git lfs version succeeds. Pass when: No tracked asset file contains LFS pointer text.
- **Concrete settings & micro-insights:**
  - Git LFS specification: instead of large blobs, Git stores a pointer text file; a v1 pointer starts with 'version https://git-lfs.github.com/spec/v1', followed by oid sha256 and size, and pointer files are less than 1024 bytes.
  - Unity LFS guide: after cloning or checking out, textures, audio or models appear broken and files contain pointer text like 'version https://git-lfs.github.com/spec/v1' instead of binary data.
  - Same guide: causes include LFS not installed, smudge disabled by GIT_LFS_SKIP_SMUDGE=1 or broken filter config, missing track rules in .gitattributes, and remote or authentication mismatch.
  - Same guide: rehydrate with git lfs fetch --all and git lfs pull, then reopen the editor to reimport; add a preflight that fails the build when pointer text is detected in the assets folder.
  - Godot version control docs: install Git LFS on any machine that clones the repository to access LFS files, and set it up before committing files; the sample .gitattributes tracks fbx, gltf, glb, blend, common image, audio and font formats.
- **Trade-off:** LFS keeps repositories small, but every machine and automation that checks out must have LFS installed and pulling.
- **Sources:** [1](https://raw.githubusercontent.com/git-lfs/git-lfs/master/docs/spec.md) [2](https://gamineai.com/help/git-lfs-checkout-shows-pointer-files-unity-smudge-filter-lfsconfig-fix) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/best_practices/version_control_systems.rst)
- **Linked challenges:** `pairs_with` `fm_git_undo_discards_uncommitted_work`: Include an LFS pointer scan in the git preflight.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.66.

### Work committed while git was in detached HEAD disappears after switching back to a branch (`fm_git_detached_head_commits_orphaned`)
- **Symptom:** Changes that were saved earlier are gone after switching versions.
- **Failure class:** build_publish_toolchain
- **Root cause:** Commits are kept reachable by branch references; in detached HEAD no branch moves forward with new commits, so leaving that state strands them.
- **Fix:** Before editing, check whether HEAD is detached. If it is, create a branch at the current commit before committing, or if commits were already made while detached, create a branch on the current commit before switching away. Recover orphaned commits through the reflog by creating a branch at the lost commit.
- **Signals:** HEAD detached at; HEAD detached from; You are in 'detached HEAD' state; not connected to any of your branches
- **Self-check (static):** Run git symbolic-ref -q HEAD before editing; if it fails, HEAD is detached. Create a working branch before committing, and after an agent session check git reflog for commits not reachable from any branch. Pass when: HEAD is on a branch, or detached-HEAD commits are held by a branch.
- **Concrete settings & micro-insights:**
  - Git guide on detached HEAD: in detached HEAD, HEAD points straight at a commit with no branch in between, so no branch follows new commits made there.
  - Same guide, quoting Git 2.43 advice: commits made in the detached state can be discarded by switching back to a branch, and git switch -c with a new branch name creates a branch to retain them.
  - Same guide: after committing while detached and switching away, Git warns that commits are left behind, not connected to any branch; git reflog lists where HEAD has been so the commit can be found and given a branch.
  - Detached HEAD happens after checking out a commit hash or tag, checking out a remote-tracking branch, or during a paused interactive rebase.
- **Trade-off:** Working detached is fine for inspection, but any edits made there need a branch to stay reachable.
- **Sources:** [1](https://www.jeysingh.com/learn/git-head-detached)
- **Linked challenges:** `pairs_with` `fm_git_undo_discards_uncommitted_work`: Git state before an agent edits determines whether work is kept.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.55.

### Version control commits generated caches or secret export credentials, or leaves out files the project needs, because ignore rules do not match the engine version (`fm_vcs_ignore_rules_miss_generated_or_secret_files`)
- **Symptom:** The project folder in version control has files it should not, or is missing files it needs.
- **Failure class:** build_publish_toolchain
- **Root cause:** Ignore rules encode which files are generated, secret or required, and those sets change between engine versions, so copied rules either leak secrets and caches or drop sidecar files that other machines need.
- **Fix:** Use ignore rules for the project's engine version. In Godot 4.1 and later, ignore the .godot/ cache and keep .godot/export_credentials.cfg, which holds confidential export options such as passwords and encryption keys, out of version control; Godot 3.x and 4.0 may store credentials in export_presets.cfg. Commit Godot .import files and, from Godot 4.4, .uid files. Commit Unity .meta files.
- **Signals:** export_credentials.cfg
- **Versions:** Godot 4.1+ credentials file; Godot 4.4+ .uid files
- **Self-check (static):** Detect the engine and version, then run git ls-files and git status --ignored: fail if tracked files include cache folders or credential files, or if .import, .uid or .meta sidecars exist on disk but are ignored or untracked. Pass when: No cache or credential file is tracked, and every sidecar file is tracked.
- **Concrete settings & micro-insights:**
  - Godot version control docs: the list of files to ignore in Godot 3.x and Godot 4.0 is entirely different from later versions, because Godot 3.x and 4.0 may store sensitive credentials in export_presets.cfg.
  - Godot export docs: export_presets.cfg can be committed, while .godot/export_credentials.cfg contains confidential export options like passwords and encryption keys.
  - Godot UID article: if .uid files are not committed, the project works locally, but UID references break when cloned elsewhere; paths still resolve as a fallback with a warning.
  - Bugnet Godot UID guide: always commit .import files and, from Godot 4.4, .uid files; exclude only the regenerated .godot/ cache.
- **Trade-off:** Ignoring too much loses sidecar files that keep references stable; ignoring too little commits caches or secrets.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/best_practices/version_control_systems.rst) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/export/exporting_projects.rst) [3](https://godotengine.org/article/uid-changes-coming-to-godot-4-4/) [4](https://bugnet.io/blog/fix-godot-resource-uid-broken-after-folder-move)
- **Linked challenges:** `same_root_cause` `fm_moved_asset_sidecar_identity_lost`: Sidecar files carry asset identity and must be committed and moved together.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### An automated setup or agent changes dependency, package or add-on files without being asked, breaking the build or adding unreviewed packages (`fm_agent_silently_changes_dependencies_or_addons`)
- **Symptom:** After the assistant worked on my game, packages or add-ons changed and something stopped working.
- **Failure class:** build_publish_toolchain
- **Root cause:** Dependency and add-on files are ordinary project files that automated tools can rewrite, and their effects arrive through transitive packages and install scripts that the visible change does not show.
- **Fix:** Before a drop-in or agent session, inventory dependency manifests, lockfiles, add-on folders and packages folders, and commit them. Afterwards diff those files, count added lockfile entries rather than lines, resolve the tree to see which package pulled in each new one, check licenses of new packages and their children, and read install scripts without running them. Restore unintended changes from the committed version and reinstall from the lockfile.
- **Signals:** npm ci can only install packages when your package.json and package-lock.json are in sync; files conflict with your project and won't be installed
- **Self-check (static):** Snapshot hashes of package manifests, lockfiles, addons/ folders, Packages/manifest.json and Packages/packages-lock.json before the session; afterwards diff them, list added, removed and changed packages and add-ons, and report any change not requested, including license changes. Pass when: Every dependency or add-on change is requested and reviewed, or none occurred.
- **Concrete settings & micro-insights:**
  - Dependency review article: an agent's description of a dependency change is generated text and can be wrong about what it did; count added lockfile records, because one direct bump can pull in several transitive packages.
  - Same article: check the license of the added package and every new child; a package with no declared license is not public domain.
  - Same article: preinstall, install and postinstall scripts run during install, before tests or review, with whatever credentials the install step has; inspect them without installing, or install with lifecycle scripts disabled.
  - Practitioner guide on agent dependency rewrites: agents may mistake an old pin for an outdated dependency; suggested guardrails include a policy against editing dependency files without an explicit request and installing from the lockfile.
  - Godot proposals (search excerpt only, lead): upgrading an add-on from the Asset Library treats files that kept the same name as conflicts, reported as files that conflict with the project and won't be installed.
- **Trade-off:** Letting agents update dependencies can fix problems, but unreviewed changes add supply-chain and license risk.
- **Sources:** [1](https://quantaintelligence.ai/blog/how-to-read-a-dependency-change-an-agent-made) [2](https://antigravitylab.net/en/articles/tips/antigravity-ai-package-version-overwrite-fix)
- **Linked challenges:** `same_root_cause` `ch_dropin_config_overwrite_recovery`: Both are silent project-file changes made by automated setup or agents.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.62.

### A third-party asset pack or add-on loses its license file or attribution notice when it is moved, upgraded or cleaned up by an automated tool (`fm_third_party_asset_license_notice_lost`)
- **Symptom:** I can no longer tell which license an art pack or add-on came with.
- **Failure class:** build_publish_toolchain
- **Root cause:** License terms travel in files stored next to third-party content; automated moves, upgrades and cleanups treat those files as clutter, and once removed the applicable terms can no longer be proven.
- **Fix:** During drop-in, inventory every third-party asset folder and add-on with its LICENSE, NOTICE or attribution file, source and version. Keep license files beside the assets, and after any upgrade, move or cleanup, check that each recorded license file still exists unchanged.
- **Self-check (static):** Build an inventory of third-party folders (addons/, asset packs, vendored code) with the license files found in each; after changes, compare and fail if a previously recorded license or notice file is missing or changed. Pass when: Every inventoried third-party folder still contains its recorded license or notice file.
- **Concrete settings & micro-insights:**
  - Existing node on asset license drift: keep the license file shipped inside each download next to the asset, and record title, author, source page, license, version and download date.
  - Dependency review article: license review is often skipped, and a license obligation does not go away when the code is deleted later.
  - Same article: vendored dependencies appear as large blocks of new files that reviewers tend to skim.
  - The audited skills repository ships a NOTICE file stating Apache-2.0 and listing trademark notices, which is the kind of file an inventory should keep.
- **Trade-off:** Keeping license files adds files to the project, but losing them makes later commercial release checks impossible.
- **Sources:** [1](https://quantaintelligence.ai/blog/how-to-read-a-dependency-change-an-agent-made) [2](https://raw.githubusercontent.com/gamedev-skills/awesome-gamedev-agent-skills/v3.1.0/NOTICE)
- **Linked challenges:** `pairs_with` `ch_asset_license_drift_keep_downloaded_license`: Keeping downloaded license files.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.5.

### Wave 7 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Before an agent edits, record git status, whether HEAD is on a branch, and whether assets are LFS pointers; never undo with checkout, reset or clean over uncommitted work.
- Inventory dependency manifests, lockfiles, add-on folders and license files before a drop-in, and diff them afterwards.

### Wave 8 challenge nodes (5)

Merged from the Wave 8 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A landscape mobile game refuses to flip when the phone is turned the other way (`fm_mobile_orientation_locked_to_one_direction`)
- **Symptom:** The game stays upside down when I turn my phone around.
- **Failure class:** input_platform
- **Root cause:** Mobile orientation is controlled by project and platform settings that can permit only one direction, so export options alone may not allow rotation between the two landscape directions.
- **Fix:** Choose a sensor orientation that allows both directions of the intended orientation, and test both rotations on iOS and Android.
- **Signals:** locked to only one of the two landscape orientations; sensor_landscape
- **Versions:** not version-specific in the source
- **Self-check (static):** Read the project orientation setting and compare with the intended orientations; for landscape games that should flip, require a sensor landscape mode. Pass when: Orientation setting allows every intended direction.
- **Concrete settings & micro-insights:**
  - Godot forum, ios landscape locked to only one orientation: on iOS, with both landscape options selected in export options, the app stayed in one landscape orientation; the reporter fixed it by setting Project Settings display/window orientation to sensor_landscape.
- **Trade-off:** Allowing both directions needs layouts that handle either notch side.
- **Sources:** [1](https://forum.godotengine.org/t/ios-landscape-locked-to-only-one-orientation/13695.json)
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.6.

### A web game keeps the old size or cuts off edges after the phone is rotated (`fm_web_canvas_not_resized_after_orientation_change`)
- **Symptom:** After I rotate my phone, part of the game is cut off or there is blank space.
- **Failure class:** input_platform
- **Root cause:** Mobile browsers can report stale viewport sizes around orientation changes, so a canvas sized from those values keeps the old dimensions.
- **Fix:** Listen for resize and orientation changes, clear stale canvas CSS sizes before resizing, and re-check the canvas size shortly after rotation; keep aspect ratio with a rotate prompt when one orientation is unsupported.
- **Signals:** not filling the window; Playcanvas not filling window on iOS when orientation changes
- **Versions:** not version-specific in the source
- **Self-check (runtime):** In mobile emulation, rotate portrait to landscape and back, then compare canvas client size with the viewport size after each rotation. Pass when: Canvas fills the viewport after every rotation.
- **Concrete settings & micro-insights:**
  - PlayCanvas forum, not filling window on iOS when orientation changes: window.innerWidth/innerHeight reported different heights across rotations on iPhone XR/XS; a Samsung browser case was fixed by clearing canvas CSS width and height before resize. Later replies show remaining iPad issues, so treat the workaround as partial.
  - PlayCanvas forum, scale game to portrait and landscape: keep-aspect fill mode does not fit all landscape ratios; another developer paused and showed a rotate prompt in portrait.
- **Trade-off:** Polling size catches missed resize events but costs a timer.
- **Sources:** [1](https://forum.playcanvas.com/t/playcanvas-not-filling-window-on-ios-when-orientation-changes/14917.json) [2](https://forum.playcanvas.com/t/solved-scale-game-to-portrait-and-landscape/12211.json)
- **Linked challenges:** `same_root_cause` `fm_godot_portrait_landscape_stretch_scale_mismatch`: Orientation changes that leave scaling wrong.
- **Evidence prior:** single practitioner report, validity 0.65, novelty 0.6.

### After an automatic engine upgrade, some scripts or settings still use the old version because the converter skipped large files or only partly converts certain syntax (`fm_upgrade_converter_leaves_files_or_settings_unconverted`)
- **Symptom:** After upgrading the engine, some parts of my game break, even though the upgrade said it finished.
- **Failure class:** build_publish_toolchain
- **Root cause:** An automatic project converter applies mechanical rewrites within limits and cannot translate every construct, so files beyond its size limits and partly supported syntax stay in the old form while the upgrade reports completion.
- **Fix:** Back up the project before upgrading, because the converter makes none. Run the converter's validation mode first and read its list. Raise the size limits so large files are converted, then check the items the converter documents as partial or unsupported, such as setters and getters, built-in tool scripts and moved settings.
- **Signals:** --convert-3to4; --validate-conversion-3to4; tool
  - Variant (godot, Godot 3 to 4 conversion): Validate with --validate-conversion-3to4, convert with raised limits when files exceed 4 MB or 100,000 lines, then fix setters, getters and built-in tool scripts by hand.
- **Self-check (build):** Before converting, list project files larger than the converter limits. After converting, run the engine headless to import and check scripts, and scan converted scripts for old setter/getter syntax and bare tool keywords in built-in scripts. Pass when: No file was skipped for size, the headless check reports no parse errors, and no leftover old syntax remains.
- **Concrete settings & micro-insights:**
  - Godot upgrading to Godot 4 docs: make a full backup first; the project upgrade tool will not perform any backups.
  - Same docs: the converter's default limits are 4 MB and 100,000 lines; a file that hits either limit will not be upgraded. Running --convert-3to4 40000 1000000 raises both limits tenfold.
  - Same docs: --validate-conversion-3to4 lists planned upgrades without changing files.
  - Same docs: GDScript setter and getter syntax is only partially converted, and in most cases manual changes are required.
  - Same docs: built-in scripts that are tool scripts do not get the tool keyword converted to the @tool annotation.
  - Same docs: old Environment quality settings aren't converted automatically to project settings; removed nodes such as AnimationTreePlayer and BakedLightmap must be set up again.
- **Trade-off:** Raising limits makes conversion slower on large resources, which is why the defaults exist.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/migrating/upgrading_to_godot_4.rst)
- **Linked challenges:** `same_root_cause` `ch_bevy_minor_version_breaking_changes`: Both are engine upgrades that break existing projects.; `same_root_cause` `fm_agent_silently_changes_dependencies_or_addons`: Both change project files during setup or upgrade.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.68.

### After upgrading an engine package, input or another runtime system stops working until the editor restarts, because the upgrade renamed the object that kept its state (`fm_package_upgrade_drops_runtime_state_holder`)
- **Symptom:** After an update, the keyboard, mouse or controller suddenly does nothing, and playing again does not help.
- **Failure class:** build_publish_toolchain
- **Root cause:** Editor state that survives reloads lives in objects found by type; a package upgrade that renames or removes that type discards the state, and if the native side reports devices only once per process, the loss lasts until restart.
- **Fix:** After a package or engine upgrade, restart the editor before judging whether input works, and test input in the editor and in a build. If devices stay missing, check the package changelog for upgrade fixes and update to the fixed version.
- **Signals:** ISX-2569; InputSystemObject; InputSystemStateManager
  - Variant (unity): Restart the editor after the Input System upgrade; if devices remain lost, update to the Input System version that restores and migrates InputSystemObject.
- **Self-check (runtime):** After any package upgrade, restart the editor, enter play mode and check that expected input devices are listed and respond; repeat in a clean build. Pass when: Keyboard, mouse and controller are detected and respond after the upgrade, in the editor and in the build.
- **Concrete settings & micro-insights:**
  - Unity Input System fix PR for ISX-2569 (gitmemories mirror): upgrading a working project from a pre-change Input System to the version with the change broke all input because all devices were lost during the upgrade.
  - Same PR: native code only communicates the current devices once per Unity process, so once devices are lost it is permanent until the editor restarts; entering play mode does not list devices again.
  - Same PR: the loss happened because an in-memory ScriptableObject class that kept state across domain reloads was renamed from InputSystemObject to InputSystemStateManager, so on upgrade recompilation Unity dropped it and the devices died with it.
  - Same PR: the fix reintroduces the legacy class and migrates its state to the new manager.
  - Practitioner guide (gamineai): after upgrading to Unity 6.4, input actions can keep working in editor play mode but fail in a standalone build because of stale action asset import state or an outdated generated wrapper; treat as a single practitioner report.
- **Trade-off:** Restarting the editor is cheap, but a real regression needs the fixed package version.
- **Sources:** [1](https://gitmemories.com/Unity-Technologies/InputSystem/issues/2438) [2](https://gamineai.com/help/unity-6-4-upgrade-broke-input-actions-build-reimport-generated-wrapper-fix)
- **Linked challenges:** `same_root_cause` `ch_unity_agent_input_backend_mismatch`: Both leave Unity input not responding because of configuration or package state.; `same_root_cause` `fm_unity_domain_reload_off_static_event_duplicates`: Both involve state that survives or is lost across domain reloads.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.66.

### Automated exports fail or export the wrong thing because the export preset file is missing from version control or the preset name does not match the build script (`fm_ci_export_preset_file_missing_or_name_mismatch`)
- **Symptom:** The automatic build cannot find my export settings, or says my platform is not available even though I set it up.
- **Failure class:** build_publish_toolchain
- **Root cause:** Command-line export selects presets by exact name from a file that lives in the project; if that file is not shared through version control, or the name differs in case or wording, automation cannot find the preset.
- **Fix:** Commit the export preset file, but keep credentials in the separate credentials file and out of version control. Make preset names match the names the build script expects exactly, including case, and quote names with spaces.
- **Signals:** Export presets file NOT found; is not available in export_presets.cfg; export_presets.cfg
  - Variant (godot): Commit export_presets.cfg, keep export_credentials.cfg ignored, and use the exact preset name in the export command.
- **Self-check (static):** Check that the export preset file is tracked by version control, list its preset names, and compare them exactly with the names used in CI scripts; also check that credential files are not tracked. Pass when: The preset file is tracked, every preset name used by CI exists exactly, and no credential file is tracked.
- **Concrete settings & micro-insights:**
  - godot-ci README troubleshooting: check that export_presets.cfg is committed to version control and not in .gitignore.
  - Same README: do not accidentally commit Android release keystore or Windows codesigning credentials, which cannot be revoked if leaked.
  - Same README: export names in export_presets.cfg must match the ones used in the CI script (case-sensitive), and preset names with spaces must be quoted.
  - Godot build pipeline notes (rk042): a pipeline reported "Export platform 'windows' is not available" when the preset was named 'Windows Desktop' or 'Android (APK)', because it matched preset names exactly.
- **Trade-off:** Exact preset names keep scripts simple but break when presets are renamed.
- **Sources:** [1](https://raw.githubusercontent.com/abarichello/godot-ci/master/README.md) [2](https://raw.githubusercontent.com/rk042/godot-build-pipeline-python/Master/Common%20Errors%20%26%20Mistakes.md)
- **Linked challenges:** `same_root_cause` `fm_vcs_ignore_rules_miss_generated_or_secret_files`: Both concern which project files version control keeps or leaks.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.55.

### Wave 8 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Godot 3 to 4 converter skips files over 4 MB or 100,000 lines and makes no backup.

### Wave 9 challenge nodes (4)

Merged from the Wave 9 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Web requests from a Roblox game fail with 'Http requests are not enabled' because Allow HTTP Requests is off by default (`fm_roblox_http_requests_disabled_by_default`)
- **Symptom:** My game's link to a website never works, and the output says HTTP requests are not enabled.
- **Failure class:** build_publish_toolchain
- **Root cause:** A network capability that is disabled by default for safety fails every call with a settings error, which looks like a code bug unless the project setting is checked.
- **Fix:** Publish the experience, then turn on Allow HTTP Requests under File > Experience Settings > Security and save. Make the request from a server Script, wrap it in pcall, and check the response Success field. If the message instead says HttpService is not allowed to access ROBLOX resources, the URL is a Roblox site, which is blocked regardless of the setting.
- **Signals:** Http requests are not enabled; Http requests are not enabled. Enable via game settings; HttpService is not allowed to access ROBLOX resources
- **Self-check (static):** Search server scripts for HttpService GetAsync, PostAsync and RequestAsync calls and for calls from LocalScripts. In a Studio playtest, make one harmless request inside pcall and read the error text. Pass when: Either no HttpService request is used, or the probe does not fail with 'Http requests are not enabled', and no LocalScript calls HttpService.
- **Concrete settings & micro-insights:**
  - Roblox HTTP requests guide: GetAsync, PostAsync and RequestAsync aren't enabled by default; to send requests, Allow HTTP Requests must be turned on under File > Experience Settings > Security in Studio.
  - Luablox fix guide (practitioner): the message 'Http requests are not enabled. Enable via game settings' means HttpService is off for the experience; the setting is stored per experience and the place must be published first. A stale Studio session can keep the old value, so reopen the place if it still fails.
  - Same guide: 'HttpService is not allowed to access ROBLOX resources' is a different error for roblox.com or robloxlabs.com URLs, and no setting unlocks it. HttpService can't be used from a LocalScript.
- **Trade-off:** Allowing HTTP lets server scripts send game data to outside servers; enable it only when the game needs it.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/http-service.md) [2](https://luablox.dev/learn/fix-httpservice-not-allowed/)
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.55.

### A Unity scene switches in the project but fails with 'couldn't be loaded because it has not been added' because it is missing from the scene list the build or profile uses (`fm_unity_scene_missing_from_scene_list_or_profile_override`)
- **Symptom:** My next level or menu never opens, and the console says the scene couldn't be loaded.
- **Failure class:** build_publish_toolchain
- **Root cause:** A build includes only scenes registered in a list, and more than one list can apply (shared list, profile override, build script), so a scene that exists in the project can be unloadable.
- **Fix:** Add the scene to the Scene List (File > Build Profiles in Unity 6 and later) and keep it checked. If the error stays, check whether the active build profile has its own Scene List, and whether a build script passes BuildPlayerOptions.scenes. Load scenes by name without the folder or .unity extension, because reordering or unchecking scenes changes build indexes.
- **Signals:** couldn't be loaded because it has not been added to the active build profile or shared scene list; Scene with build index:
- **Versions:** Unity 6 moved the scene list from Build Settings to Build Profiles.
- **Self-check (static):** Collect every scene name and index passed to SceneManager.LoadScene or LoadSceneAsync, read the shared scene list, any build profile scene list and any BuildPlayerOptions.scenes in build scripts, and compare. Pass when: Every loaded scene is present and checked in each scene list that a build or Play session can use, and no call passes a folder path or .unity extension.
- **Concrete settings & micro-insights:**
  - VerveCode guide (practitioner): the error reads "Scene 'Level2' couldn't be loaded because it has not been added to the active build profile or shared scene list or the AssetBundle has not been loaded." followed by advice to use File > Build Profiles. LoadScene can load only scenes checked in the list.
  - Same guide: passing a path such as Assets/... without the extension fails with the same error as a scene missing from the list. 'Scene with build index: N couldn't be loaded' means no scene has that number, and reordering or unchecking changes later numbers.
  - Same guide: a build profile uses the global scene list unless it was given its own; while it is active, Play mode uses its list too. A build script that sets BuildPlayerOptions.scenes includes only those scenes, and a command-line build with -activeBuildProfile uses that profile's list and leaves the profile active afterwards.
  - Unity manual (Unity 6): on build profiles the Scene List isn't visible by default, because build profiles do not override the scene list unless it is added; when it is not added, the global scene list is used. Unchecking a scene excludes it from the build but not from the list.
- **Trade-off:** Loading by build index is short but breaks when the list is reordered; names are safer.
- **Sources:** [1](https://vervecode.dev/en/gamedev/unity-load-scene/) [2](https://docs.unity.com/en-us/engine/7000.0/manual/building-and-publishing/build-settings/build-profile-scene-list)
- **Linked challenges:** `pairs_with` `fm_unreal_packaged_game_starts_wrong_default_map`: In both engines the project-level list of scenes or maps that a build uses can differ from what the editor shows.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.62.

### An Unreal game plays fine in the editor but the packaged game opens an empty black world because Game Default Map is not the first level (`fm_unreal_packaged_game_starts_wrong_default_map`)
- **Symptom:** My game works when I press Play in the editor, but the packaged game opens to a black screen.
- **Failure class:** build_publish_toolchain
- **Root cause:** The editor runs whatever content is open, but a packaged build starts from a configured start map, so a wrong or default start setting only shows after packaging.
- **Fix:** Set Game Default Map under Project Settings > Maps & Modes to the level the game should start in; Editor Startup Map only affects the editor. Test with Play > Standalone Game, then read the packaged Development build log for errors and failed loads.
- **Signals:** Game Default Map; Failed to load; black screen packaged
- **Versions:** Guide states Unreal Engine 5.0 to 5.8.
- **Self-check (build):** Read GameDefaultMap from the project's DefaultEngine.ini, confirm the map asset exists, package a Development build, launch it, and check the log for the map that was loaded. Capture the first frames and confirm the scene is not a single flat colour. Pass when: Game Default Map names an existing level that is the intended first level, the packaged build log shows that map loaded, and the first seconds render scene content rather than a flat black frame.
- **Concrete settings & micro-insights:**
  - Algosyntax UE5 tutorial (practitioner, says it covers UE 5.0 to 5.8): when you press Play in the editor, Unreal plays the level you have open; the packaged game ignores that and starts with the Game Default Map, and contains only cooked levels and assets.
  - Same tutorial: Editor Startup Map only affects the editor. A level opened with Open Level (by Name) is only a name string, so the cooker may leave it out; add such levels to List of maps to include in a packaged build.
  - Same tutorial: Shipping builds write little or no log, so test with a Development build first; the log is under the packaged folder's Saved/Logs.
  - Same guide: black screen with sound or music can be a loading or fade widget never removed; black screen with UI can be a camera inside a wall or a pawn that did not spawn because there is no Player Start.
  - Same guide: a world that is there but very dark can mean only static lights and lighting never built; Shipping builds write little or no log, so test Development builds first.
- **Trade-off:** Standalone Game in the editor behaves more like the packaged game but still does not prove cooking included every level.
- **Sources:** [1](https://store.algosyntax.com/tutorials/unreal-engine/ue5-packaged-game-black-screen-fix/)
- **Linked challenges:** `pairs_with` `fm_cooked_build_missing_runtime_referenced_assets`: Both show a black or broken packaged build. This node is the configured start map; content the cooker never discovered is the other node.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.58.

### A first-person or third-person request ends up with the wrong mouse look: cursor locked, or camera not turning with the mouse (`fm_camera_mode_changes_mouse_look_behavior`)
- **Symptom:** I asked for a third-person game like the reference, but the mouse is stuck in the middle and the view spins whenever I move it; or in first person the camera does not follow the mouse.
- **Failure class:** input_platform
- **Root cause:** A camera perspective setting can also select the look-control scheme, so choosing the wrong perspective silently changes how mouse movement maps to camera rotation.
- **Fix:** Set the camera mode to match the requested perspective, and check the control scheme that comes with it: first person locks the mouse and turns the camera with mouse movement; third person leaves the cursor free and rotates by right-drag. If a menu must free the cursor in first person, show a visible GuiButton with Modal enabled.
- **Signals:** the mouse will be locked and the user's camera will turn as the mouse moves; your camera does not change (unless you move the mouse to the end of the screen)
  - Variant (roblox): Use CameraMode LockFirstPerson only for first-person requests; keep Classic for third person. Show a visible Modal GuiButton when a first-person menu needs the cursor.
- **Self-check (runtime):** Read StarterPlayer.CameraMode and compare it with the perspective requested for the game. Simulate mouse movement without buttons in play mode and record whether the camera rotates and whether the cursor is locked. Pass when: The camera mode matches the requested perspective, and mouse-look behaviour matches that perspective (locked mouse-look for first person, free cursor with drag-to-rotate for third person) unless the design says otherwise.
- **Concrete settings & micro-insights:**
  - Roblox StarterPlayer.CameraMode docs: in first person mode the player's camera is zoomed all the way in; unless there is a visible GUI present with the GuiButton.Modal property set to true, the mouse will be locked and the user's camera will turn as the mouse moves.
  - Same docs: in third person mode (default) the character can be seen; players may right-click and drag to rotate the camera; when the mouse moves, the camera does not change unless the mouse moves to the end of the screen.
  - Roblox camera tutorial: set CameraMode to LockFirstPerson so the camera does not move away from the head; if the cursor is stuck in the middle while testing, free it with Escape.
- **Trade-off:** Locking the mouse gives direct aiming but blocks clicking UI unless a modal GUI is shown.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/StarterPlayer.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/tutorials/use-case-tutorials/input-and-camera/control-the-users-camera.md)
- **Linked challenges:** `pairs_with` `ch_reference_game_feeling_vs_surface`: Reference requests need the perspective and control scheme checked, not only the theme.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.66.

### Wave 9 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Preflight hidden project settings before blaming code: Roblox Studio API access and HTTP requests, Unity scene lists and build profile overrides, Unreal Game Default Map.
- Roblox CameraMode changes mouse-look behaviour as well as perspective.

### Wave 12 challenge nodes (3)

Merged from the Wave 12 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### After pulling a Unity project from git, scripts are missing and prefabs turn pink because meta files were not tracked (`fm_unity_meta_files_disabled_loses_references_in_git`)
- **Symptom:** My teammate pulled the project and everything is pink, with missing scripts.
- **Failure class:** build_publish_toolchain
- **Root cause:** Unity identifies assets by GUIDs stored in .meta files. If those files are not shared, each checkout creates new GUIDs, and references saved with the old GUIDs point to nothing.
- **Fix:** Set Version Control Mode to Meta Files in Edit > Project Settings > Editor, and commit the .meta files with their assets. Set Asset Serialization to Force Text so scenes and prefabs merge better. Without meta files, each machine generates new GUIDs and references break.
- **Signals:** Version Control Mode; Meta Files; missing scripts
- **Versions:** Unity 4.2 and later for Force Text without Pro.
- **Self-check (static):** Check the Version Control setting and confirm .meta files are tracked in git; clone the project fresh and open it. Pass when: A fresh clone opens with no missing scripts or pink materials.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 59802 (Unity, git, accepted answer): after pulling, scripts were missing and prefabs and graphical elements appeared pink.
  - Accepted answer: set Version Control Mode to Meta Files, not Disabled; from Unity 4.2 Asset Serialization Mode can be set to Force Text without a Pro license.
  - Game Dev Stack Exchange question 34245 (accepted answer): commit the Assets and ProjectSettings folders, and do not commit Library or top-level generated files.
- **Trade-off:** Tracking meta files adds files to the repository but keeps references stable.
- **Sources:** [1](https://gamedev.stackexchange.com/q/59802) [2](https://gamedev.stackexchange.com/q/34245)
- **Linked challenges:** `same_root_cause` `fm_moved_asset_sidecar_identity_lost`: Both lose asset references when sidecar identity files are missing or regenerated.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.77, novelty 0.62.

### A change made to a file inside a Unity package is lost every time the project reloads (`fm_unity_package_cache_edit_reset_on_reload`)
- **Symptom:** I edited a rendering package script, but my change disappears whenever I reopen the project.
- **Failure class:** build_publish_toolchain
- **Root cause:** Package cache contents are managed by the package manager and restored from the package source. Edits there are overwritten, and machine-specific paths break on other machines.
- **Fix:** Do not edit files inside the package cache, because the Package Manager restores them. Copy the package to a folder outside the project, edit the copy, and add it with Package Manager > Add package from disk. For shared repositories, keep the local package inside the repository and reference it by a relative path, so other machines can find it.
- **Signals:** PackageCache; Add package from disk
- **Versions:** Unity Package Manager.
- **Self-check (static):** Search for modified files under the package cache and check local package references for absolute paths; reload the project and compare. Pass when: Custom package changes live in a repository-local package referenced by a relative path, and survive reloads.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 186169 (Unity URP ShadowCaster2D.cs in Library/PackageCache, accepted answer): the edited file reset every time the project reloaded.
  - Accepted answer: copy the package outside the project structure and add it from disk through its package.json.
  - Accepted answer update: referencing a local package by an absolute path made Unity crash on startup on another machine, because the path did not exist there.
- **Trade-off:** A local package copy no longer receives upstream package updates automatically.
- **Sources:** [1](https://gamedev.stackexchange.com/q/186169)
- **Linked challenges:** `same_root_cause` `ch_unity_library_cache_restore_traps`: Both involve Unity regenerating or restoring Library contents.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A project crashes the editor every time it is opened after a script save crashed or scripts were removed (`fm_editor_crash_on_open_from_stale_script_cache`)
- **Symptom:** My project won't open anymore; the editor crashes as soon as I try.
- **Failure class:** build_publish_toolchain
- **Root cause:** An editor cache can reference files that no longer exist or are damaged. If loading a missing cache entry is not handled, opening the project crashes every time.
- **Fix:** Update Godot to a version that reports a failure to load a script from cache as an error instead of crashing (merged August 2021). To recover an affected project, clear the editor cache in the project's hidden cache folder so stale script entries are rebuilt.
- **Signals:** handle_crash: Program crashed with signal 11; failed to load script from cache
- **Versions:** Godot 4.0 dev; fixed by merged PR 51762 (August 2021).
- **Self-check (build):** Open the project from the command line and check the log for crashes during load. Pass when: The project opens without crashing.
- **Concrete settings & micro-insights:**
  - Godot issue 50587 (Godot 4.0 dev, fixed by merged PR 51762): the editor crashed while saving a GDScript, and afterwards crashed whenever the project was opened.
  - Merged PR: turns a consistent crash when loading a project into an error when a script fails to load from cache.
  - Maintainer comment: the crash could happen when cached scripts no longer existed after pulling a new version.
- **Trade-off:** Clearing the cache forces a reimport, which takes time on large projects.
- **Sources:** [1](https://github.com/godotengine/godot/issues/50587)
- **Linked challenges:** `same_root_cause` `ch_dropin_editor_stale_buffer_overwrite`: Both are editor file-state problems that leave a project unusable until the stale state is cleared.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### Wave 12 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Track Unity .meta files and keep package edits in a local package outside the cache.

### Wave 13 challenge nodes (1)

Merged from the Wave 13 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A game runs in slow motion instead of dropping frames when a slow frame is clamped to a maximum delta time (`fm_slow_frame_clamped_delta_makes_game_slow_motion`)
- **Symptom:** When the game gets heavy, everything slows down instead of just becoming choppy.
- **Failure class:** script_errors
- **Root cause:** Simulation time follows accumulated frame time. Clamping that accumulation drops time, so the game clock runs slower than real time.
- **Fix:** Movement added once per frame without multiplying by elapsed time runs in slow motion when the frame rate drops. Scaling by delta time or using a fixed step avoids that while frames are only somewhat slow. A fixed-step loop can still slow down if the engine clamps elapsed time: when one frame takes longer than the maximum delta time, the extra time is discarded, so simulation falls behind real time. Profile the slow frame, and treat a clamp as a hitch limit rather than a speed control.
- **Signals:** slow mo; maximumDeltaTime
- **Versions:** Engines that clamp frame delta, including Unity maximum delta time.
- **Self-check (measure):** Force frames longer than the maximum delta time and compare simulation time with wall-clock time. Pass when: Either simulation time stays aligned with wall-clock time, or the clamp and its slow-motion effect are an intentional, documented choice.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 208938 (accepted answer): adding a constant amount each update makes speed depend on frame rate, and slow frames produce slow motion.
  - Same answer: in Unity, if a frame takes longer than the maximum delta time, elapsed time is clipped, and even fixed updates fall behind real time.
- **Trade-off:** Not clamping lets a hitch advance the simulation by a large step, which can cause tunneling or a spiral of death.
- **Sources:** [1](https://gamedev.stackexchange.com/q/208938)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Wave 14 challenge nodes (3)

Merged from the Wave 14 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A nearly finished game stalls because the remaining work keeps growing and the creator loses motivation (`ch_unfinished_game_stalls_without_good_enough_playable_release`)
- **Symptom:** My game has been almost done for months, and I keep finding more bugs and features.
- **Failure class:** script_errors
- **Root cause:** Without a defined good-enough target, remaining polish expands indefinitely and delays all feedback.
- **Fix:** Get something working, write a to-do list of what remains, and bring it to a good-enough state rather than a perfect one. Have people play it and release it, then fix what players find. Concrete feedback that something was finished, and where work is still needed, helps restore motivation. Keep bug fixes from being held back by large feature updates.
- **Signals:** nearly there; neverending; finish
- **Versions:** General practice.
- **Self-check (static):** Check that the project has a written list of remaining must-fix items and a playable build that others have tried. Pass when: A good-enough playable build exists and remaining items are listed and prioritized.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange accepted answer: get something working, organize a to-do list of remaining elements, get it to good-enough condition, then release it.
  - Same answer: anything missed will be found and can be patched, and feedback that something got done helps motivation.
  - Roblox Developer Forum thread: a game lost players while bug fixes were held in a long update; a reply suggested separating bug fixes from new updates.
- **Trade-off:** Releasing earlier means some rough edges are fixed after release.
- **Sources:** [1](https://gamedev.stackexchange.com/q/56741) [2](https://devforum.roblox.com/t/passion-project-that-got-players-but-then-died-off/5046351)
- **Linked challenges:** `pairs_with` `ch_creator_cannot_judge_own_game_fun_objectively`: Both rely on having other people play the game.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.
- **Evidence status:** consider_but_test (low confidence) for the detail drawn only from the DevForum report; the provenance link is kept as a reference. Test: Compare player retention for a project that ships bug fixes separately from long feature updates against one that holds fixes for a big update.

### A prototype keeps gaining features that are easy to add, and without a basic design the game loses direction and coherence (`ch_feature_creep_without_basic_design_wastes_prototypes`)
- **Symptom:** Every time I prototype, new features get added, and the game never settles into what it is supposed to be.
- **Failure class:** script_errors
- **Root cause:** Features added because they are easy to build are not chosen for how they serve the game, so without a basic design the scope grows while the game loses focus.
- **Fix:** Do some design before building, but leave parts of the design for later. Write down the main features and where the basic mechanics should lead, so planning guides the work. Building with no plan wastes time on dead ends from trial and error, and features added only because they are easy can break the coherence of the gameplay. Adding features discovered during prototyping is fine when they fit that basic design.
- **Signals:** feature creep; prototype; design
- **Versions:** General practice.
- **Self-check (static):** Compare the current feature list with the basic design and mark features added without a design reason. Pass when: Every feature supports the basic design, or is listed as a deliberate later addition.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question: asked whether features that get added during prototyping can be used deliberately, starting from basic mechanics and adding features as they appear.
  - Accepted answer: never build a game before some designing, but parts of the design can be saved for later; treat it as a matter of degree.
  - Same answer: some planning helps resources and time, because repeated dead ends from trial and error waste as much as unforeseen features.
  - Same answer: good game design has conceptual coherence, so features should fit the overall gameplay.
- **Trade-off:** Upfront design gives direction but should stay light enough to change when prototyping reveals better ideas.
- **Sources:** [1](https://gamedev.stackexchange.com/q/112511)
- **Linked challenges:** `pairs_with` `ch_scope_one_page`: Both keep a game idea within a workable scope.; `pairs_with` `ch_unfinished_game_stalls_without_good_enough_playable_release`: Both concern finishing a game rather than expanding it.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A gameplay prototype is slow to iterate because it is built with the final production tools instead of the fastest way to test the idea (`ch_prototype_tool_chosen_for_iteration_speed`)
- **Symptom:** Testing a simple game idea takes a long time because setting up the final engine and language is slow.
- **Failure class:** script_errors
- **Root cause:** A prototype exists to answer a question quickly; tools chosen for the final product can slow down the answers the prototype is meant to give.
- **Fix:** Choose the prototype tools based on the goal. If the goal is to prove gameplay, iteration speed matters most, so use a language and environment that let ideas be tried quickly, even if it is not the final one. If the goal is to prove technology, the final language and middleware matter. Learn basic game mechanics and design concepts as well as tools, because tools do not replace understanding the concepts.
- **Signals:** prototype; iteration; language
- **Versions:** General practice.
- **Self-check (static):** Check that the prototype's goal is written down and that the chosen tools match that goal. Pass when: The prototype goal is stated, and the tools fit proving gameplay or proving technology.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange accepted answer: if the goal is to prove gameplay, speed of iteration is probably the most important goal, so pick a language and environment to suit that.
  - Same answer: if the goal is to prove technology, the choice of language is also part of the goal.
  - Game Dev Stack Exchange accepted answer to a beginner: learn both concepts and tools, starting with the basics of game mechanics and game design, because tools do no good without knowledge of the concepts.
- **Trade-off:** A prototype in a different language usually cannot become production code and may need to be rebuilt.
- **Sources:** [1](https://gamedev.stackexchange.com/q/13) [2](https://gamedev.stackexchange.com/q/33339)
- **Linked challenges:** `pairs_with` `ch_feature_creep_without_basic_design_wastes_prototypes`: Both concern early prototyping decisions.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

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

### Wave 9 Build, publish and toolchain failures (build_publish_toolchain)

**Nodes:** `fm_roblox_studio_datastore_api_access_off`, `fm_roblox_http_requests_disabled_by_default`, `fm_unity_scene_missing_from_scene_list_or_profile_override`, `fm_unreal_packaged_game_starts_wrong_default_map`, `fm_unity_scene_prefab_line_merge_drops_or_breaks_changes`, `fm_roblox_revert_overwritten_by_collaborator_autosave`, `fm_parallel_agent_change_lands_outside_declared_scope`

Beginner projects break on settings the creator never sees: Roblox Studio refuses data stores until Studio access to API services is on (403 StudioAccessToApisNotAllowed), HttpService is off until Allow HTTP Requests is on, a Unity scene must be in the scene list that the active build profile or build script uses, and a packaged Unreal game starts the Game Default Map rather than the level open in the editor. Parallel edits lose work structurally: a line-based merge of Unity scenes or prefabs can drop or mislink objects, a Roblox revert can be overwritten by collaborators' auto-saves, and parallel agents need each change replayed against the parts it declared it would change.

**Meta-thought:** Preflight the project settings a build or playtest depends on (Studio API access, HTTP, scene lists, default map) before blaming code, and after combining parallel work open the result and replay it rather than trusting a clean merge.

### Wave 46 domain synopsis: D01

D01: Project setup and VR startup can ignore feature overrides, load patches too late, activate more than one XR origin, read client-only VR state on the server, or use the wrong tracking origin or frame pacing.

**Domain meta-thought (steward-D01):** Read settings through the API that applies overrides, load packs before preloads, keep one active XR origin, and match VR origin and frame settings to the device.

### Wave 46: Project settings, packs and VR project setup that ignore overrides or timing (syn_D01_1_w46)

*D01.1 Fresh Start vs Non-Destructive Drop-In Audit; synthesized for lead-D01-1 and steward-D01.*

Project configuration can be stored correctly and still be ignored by the code or timing that reads it. Godot ProjectSettings.get_setting() does not apply feature-tag overrides; get_setting_with_override() does. A Godot resource pack loaded after a menu has preloaded scenes does not change those scenes, so the pack belongs in an autoload _init(). Unreal VR projects can have their own frame pacing disturbed by Smooth Frame Rate, Use Fixed Frame Rate, or a Custom TimeStep.

**Setup conditions:** godot (4.8 docs), unreal (5.9 docs).

**Nodes:** `ch_godot_project_setting_feature_override_ignored_by_get_setting`, `ch_godot_resource_pack_loaded_after_preload_has_no_effect`, `ch_unreal_vr_smooth_or_fixed_frame_rate_interferes`.

**Backlog assignments:** `D01.1-009`.

**Meta-thought:** Check the API or project setting that actually applies an override, and apply patches and VR frame settings before later systems lock in earlier values.

**Hypotheses:** 

### Wave 46: VR origin and client-only VR state at startup (syn_D01_4_w46)

*D01.4 Adaptive Facilitation & Progressive Disclosure (L0-L3); synthesized for lead-D01-4 and steward-D01.*

VR startup depends on which origin is active and which side of the client-server boundary owns headset state. Unity says never to have more than one active XR Origin in a scene. Roblox VRService.VREnabled and the touchpad and navigation methods work only in a LocalScript. Unreal seated VR uses an Eye Level tracking origin with a raised camera, while standing VR uses Floor Level with the camera origin at ground level.

**Setup conditions:** roblox (creator-docs 5ed90bf), unity (6000.7 manual), unreal (5.9 docs).

**Nodes:** `ch_unity_more_than_one_active_xr_origin`, `ch_roblox_vrservice_client_only_members_from_server_script`, `ch_unreal_vr_tracking_origin_mismatch_seated_standing`.

**Backlog assignments:** `D01.4-008`.

**Meta-thought:** Keep one active XR origin, read headset state on the client, and match the tracking origin to seated or standing play.

**Hypotheses:** 

### Wave 46 cross-domain links

- `ch_godot_resource_pack_loaded_after_preload_has_no_effect` (D01) **pairs_with** `fm_godot_export_includes_nonresource_secret_files` (D04): Both concern what a Godot export or resource pack actually contains.
- `ch_unreal_vr_smooth_or_fixed_frame_rate_interferes` (D01) **pairs_with** `ch_roblox_vr_comfort_settings_and_performance_practices` (D18): Both concern keeping VR frame rate stable.
- `ch_unreal_vr_smooth_or_fixed_frame_rate_interferes` (D01) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_unity_more_than_one_active_xr_origin` (D01) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_roblox_vrservice_client_only_members_from_server_script` (D01) **pairs_with** `ch_roblox_vr_recenter_only_works_in_localscript` (D03): Both are Roblox VRService members that work only in a LocalScript.
- `ch_roblox_vrservice_client_only_members_from_server_script` (D01) **pairs_with** `ch_roblox_model_getpersistentplayers_differs_between_script_and_localscript` (D07): Both Roblox APIs behave differently in a Script and a LocalScript.
- `ch_roblox_vrservice_client_only_members_from_server_script` (D01) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_unreal_vr_tracking_origin_mismatch_seated_standing` (D01) **pairs_with** `ch_godot_xr_room_scale_characterbody_parent_checks_wrong_location` (D07): Both concern where the VR player is relative to the tracking origin.
- `ch_unreal_vr_tracking_origin_mismatch_seated_standing` (D01) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.

### Wave 48 domain synopsis: D01

D01: Setup, preview and reconnection flows can fail because of duplicate dependency copies, missing crate features, editor modes that skip scripts, missed resize events, lobby listings without metadata, or undo and navigation edge cases.

**Domain meta-thought (steward-D01):** Check dependency copies, feature flags and editor or preview modes before debugging game logic, and test undo, reconnect and lobby paths explicitly.

### Wave 48: Setup and dependency problems that break joining or building (syn_D01_1_w48)

*D01.1 Fresh Start vs Non-Destructive Drop-In Audit; synthesized for lead-D01-1 and steward-D01.*

Setup problems can look like game bugs. A second copy of Colyseus core made every join fail with seat reservation expired. Postcard 1.2.0 stopped enabling serde's derive feature, breaking Bevy Replicon builds. GDevelop extension JavaScript files did not load in the real-time editor. libGDX on iOS did not call resize when only safe area insets changed.

**Setup conditions:** bevy_replicon (0.45.11 source 808a095), colyseus (core 0.18.33 source cf24d8b), gdevelop (source 7cbb3b0), libgdx (1.14.3 source 57ff8e8).

**Nodes:** `ch_colyseus_second_core_copy_makes_every_join_fail_seat_reservation_expired`, `ch_bevy_replicon_postcard_derive_feature_missing_breaks_build`, `ch_gdevelop_extension_extra_js_files_not_loaded_in_realtime_editor`, `ch_libgdx_ios_resize_not_called_when_only_safe_area_insets_change`.

**Backlog assignments:** `D01.1-010`.

**Meta-thought:** Check dependency copies, feature flags and editor modes before debugging game logic.

**Hypotheses:** None recorded for this synopsis.

### Wave 48: Preview, lobby and reconnection flows that drop or delay changes (syn_D01_4_w48)

*D01.4 Adaptive Facilitation & Progressive Disclosure (L0-L3); synthesized for lead-D01-4 and steward-D01.*

Editor previews, lobbies and reconnection can drop changes or get stuck. A Colyseus lobby filter threw when a listed room had no metadata, and health checks removed listings of stalled processes. leave() while reconnecting kept retrying. GDevelop hot-reload missed changes undone to the launch state and reloaded physics libraries. Tile maps crashed without WebGL. libGDX undo did not fire ChangeEvent, and Bevy directional navigation got stuck with no focus.

**Setup conditions:** bevy (main 2ff3ec1 (0.20.0-dev)), colyseus (core 0.18.33 source cf24d8b), gdevelop (source 7cbb3b0), libgdx (1.14.3 source 57ff8e8).

**Nodes:** `ch_colyseus_lobby_filter_throws_when_listed_room_has_no_metadata`, `ch_colyseus_health_check_removes_room_listings_of_stalled_process`, `ch_colyseus_leave_while_reconnecting_keeps_retrying`, `ch_gdevelop_hot_reload_ignores_changes_undone_to_launch_state`, `ch_gdevelop_physics_library_reloaded_when_behavior_added_back_during_hot_reload`, `ch_gdevelop_tilemap_crashes_when_webgl_unavailable`, `ch_libgdx_textfield_undo_does_not_fire_change_event`, `ch_bevy_auto_directional_navigation_stuck_when_nothing_focused`.

**Backlog assignments:** `D01.4-009`.

**Meta-thought:** Restart previews to compare, and test undo, reconnect and lobby paths explicitly.

**Hypotheses:** None recorded for this synopsis.

### Wave 48 cross-domain links

- `ch_colyseus_second_core_copy_makes_every_join_fail_seat_reservation_expired` (D01) **pairs_with** `fm_colyseus_disposed_room_keeps_seat_and_reconnection_timers` (D17): Both are Colyseus seat reservation problems.
- `ch_libgdx_ios_resize_not_called_when_only_safe_area_insets_change` (D01) **pairs_with** `ch_libgdx_glframebuffer_dispose_leaks_color_renderbuffers` (D13): Both are libGDX cases where screen or framebuffer changes need correct handling.
- `ch_colyseus_leave_while_reconnecting_keeps_retrying` (D01) **pairs_with** `fm_colyseus_disposed_room_keeps_seat_and_reconnection_timers` (D17): Both are Colyseus reconnection lifecycle problems.
- `ch_libgdx_textfield_undo_does_not_fire_change_event` (D01) **pairs_with** `ch_libgdx_gwt_textfield_spritebatch_regression` (D08): Both are libGDX TextField problems.

### Wave 53 domain synopsis: D01

**Cocos Creator fixes may be on the v3.8.9 branch but not in 3.8.8 (syn_D01_cocos_w53):** Layout, sliders, tilemaps, particles, meshes and native iOS builds fail in specific cases. Check whether the installed version contains the fix, and treat unmerged workarounds as consider-but-test.

**Nodes:** `ch_cocos53_frozen_color_constant_overwritten_by_property_default`, `ch_cocos53_native_texture_init_default_loses_image`

**PixiJS and @pixi/sound fixes depend on the installed release (syn_D01_pixijs_w53):** Audio state, filters, textures, hit tests and WebGPU paths fail in specific cases. Update to a build that contains the fix, and keep a regression check for the reported case.

**Nodes:** `ch_pixijs53_fontfamily_array_quoted_in_place`, `ch_pixijs53_safari_video_upload_default_fixed_at_import`, `ch_pixijs53_worker_check_failure_breaks_image_loading`, `ch_pixijs53_uncompressed_ktx_mipmaps_throw`, `ch_pixijs53_splittext_empty_text_error`, `ch_pixijs53_webgpu_large_buffer_black_canvas`

### Wave 55 domain synopsis: D01

**Clearer plugin permissions, XR mode naming, Camera3D XR error messages, async startup hooks, and safer editor project/scene lifecycles remove early-onboarding dead ends. (syn_D01_onboarding_w55)**

**Nodes:** `ch_rojo55_plugin_update_check_silent_when_github_blocked`, `ch_openxrvendors55_hybrid_app_immersive_renamed_to_spatial`, `ch_godot55_camera3d_on_xr_viewport_renders_nothing`, `ch_aframe55_async_bootstrap_requires_emitready_not_ready`, `ch_godot55_web_editor_drag_drop_copies_git_and_import_bloat`, `ch_godot55_editor_exit_crash_during_script_doc_generation`, `ch_godot55_editornode_progress_dialog_inadvertently_freed`, `ch_godot55_save_on_focus_loss_recreates_deleted_open_scenes`, `ch_playcanvas55_destroyed_mesh_passed_to_meshinstance_silent_bug`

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
- `fm_third_party_asset_license_notice_lost` (D01) **pairs_with** `ch_asset_license_drift_keep_downloaded_license` (D08): Keeping downloaded license files.
- `fm_vcs_ignore_rules_miss_generated_or_secret_files` (D01) **same_root_cause** `fm_moved_asset_sidecar_identity_lost` (D04): Sidecar files carry asset identity and must be committed and moved together.
- `fm_build_plugin_duplicate_copy_breaks_build_rules` (D04) **same_root_cause** `fm_agent_silently_changes_dependencies_or_addons` (D01): Both break builds through unexpected plugin or dependency state.
- `fm_bundled_font_or_third_party_component_missing_license_copy` (D15) **same_root_cause** `fm_third_party_asset_license_notice_lost` (D01): Both end with a release missing required license notices.
- `fm_package_manager_resolves_private_name_from_public_registry` (D15) **same_root_cause** `fm_agent_silently_changes_dependencies_or_addons` (D01): Both involve dependency changes that alter what code runs.
- `fm_package_upgrade_drops_runtime_state_holder` (D01) **same_root_cause** `ch_unity_agent_input_backend_mismatch` (D17): Both leave Unity input not responding because of configuration or package state.
- `fm_package_upgrade_drops_runtime_state_holder` (D01) **same_root_cause** `fm_unity_domain_reload_off_static_event_duplicates` (D04): Both involve state that survives or is lost across domain reloads.
- `fm_physics_backend_change_alters_tuned_behavior` (D06) **pairs_with** `fm_upgrade_converter_leaves_files_or_settings_unconverted` (D01): Engine upgrades can change behaviour without code changes.
- `fm_upgrade_converter_leaves_files_or_settings_unconverted` (D01) **same_root_cause** `ch_bevy_minor_version_breaking_changes` (D04): Both are engine upgrades that break existing projects.
- `fm_web_canvas_not_resized_after_orientation_change` (D01) **same_root_cause** `fm_godot_portrait_landscape_stretch_scale_mismatch` (D11): Orientation changes that leave scaling wrong.
- `fm_parallel_agent_change_lands_outside_declared_scope` (D17) **pairs_with** `fm_git_undo_discards_uncommitted_work` (D01): Undoing one agent's change must not discard other work.
- `fm_roblox_studio_datastore_api_access_off` (D04) **same_root_cause** `fm_roblox_http_requests_disabled_by_default` (D01): Two Roblox Experience Settings security toggles are off by default and make network or storage calls fail until enabled.
- `fm_scene_activation_held_stalls_loading_and_queue` (D02) **pairs_with** `fm_unity_scene_missing_from_scene_list_or_profile_override` (D01): Two causes of a Unity scene transition that never arrives: a missing scene-list entry and held activation.
- `fm_unreal_packaged_game_starts_wrong_default_map` (D01) **pairs_with** `fm_cooked_build_missing_runtime_referenced_assets` (D04): Both show a black or broken packaged build. This node is the configured start map; content the cooker never discovered is the other node.
- `fm_upgrade_runtime_textures_ignore_mipmap_limits` (D04) **same_root_cause** `fm_upgrade_converter_leaves_files_or_settings_unconverted` (D01): Both leave a project behaving differently after an upgrade until settings or code are updated.
- `fm_upgrade_behavior_change_survives_successful_compile` (D17) **same_root_cause** `ch_engine_version_probe_before_generation` (D01): Version probing catches removed or renamed APIs. This node covers changes that still compile.
- `fm_unity_meta_files_disabled_loses_references_in_git` (D01) **same_root_cause** `fm_moved_asset_sidecar_identity_lost` (D04): Both lose asset references when sidecar identity files are missing or regenerated.
- `fm_unity_package_cache_edit_reset_on_reload` (D01) **same_root_cause** `ch_unity_library_cache_restore_traps` (D04): Both involve Unity regenerating or restoring Library contents.
- `ch_addressables_group_schemas_must_stay_in_version_control` (D17) **same_root_cause** `fm_vcs_ignore_rules_miss_generated_or_secret_files` (D01): Both concern ignore rules that exclude needed files or include unwanted ones.
- `ch_licensed_marketplace_assets_kept_out_of_public_repository` (D15) **pairs_with** `fm_vcs_ignore_rules_miss_generated_or_secret_files` (D01): Both concern what version control should exclude.
- `ch_unfinished_game_stalls_without_good_enough_playable_release` (D01) **pairs_with** `ch_creator_cannot_judge_own_game_fun_objectively` (D14): Both rely on having other people play the game.
- `ch_version_control_source_content_not_rebuildable_outputs` (D17) **same_root_cause** `fm_vcs_ignore_rules_miss_generated_or_secret_files` (D01): Both concern which files version control should track.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_start_new_game`, `qr_drop_in_existing`, `qr_facilitation_inference`, `qr_progressive_disclosure` (Trigger A; progressive disclosure also Trigger E).
- **Detailed References:** [CREATOR_FACILITATION_FRAMEWORK.md](../CREATOR_FACILITATION_FRAMEWORK.md) · [SKILL.md](../../skills/gamer-getting-started/SKILL.md) · [UPGRADE_PATCH_DROP_IN.md](../../UPGRADE_PATCH_DROP_IN.md) · [GAMING_BOT_OPERATING_MANUAL.md](../../GAMING_BOT_OPERATING_MANUAL.md) · [ROBLOX_LIFECYCLE_OUTLINE.md](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md)
- **Challenge Nodes:** `ch_scope_one_page` (look up with `scripts/qr.py --id` or `--neighbors`).

### Wave 15 challenge nodes (1)

Merged from the Wave 15 research streams (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Early testers give no feedback, so the creator cannot tell what to fix** (`ch_early_playtest_silence_and_automatic_metrics`; engine core; platforms roblox, web, pc, mobile, console, vr; code type unknown; game types any)
  - Symptom: I sent my early build to testers and nobody replied.
  - Fix: Treat silence as feedback: testers may not find the game engaging enough to write comments, the testers may not be the target players, or the game may not be fun yet. Make feedback nearly effortless, ideally only an opt-in, and collect automatic metrics such as death locations or heat maps, session length and time to complete levels. For example, short average sessions where most players die or get stuck early in the first level point to an early difficulty or clarity problem.
  - Root cause: Players often do not report problems, so absence of comments and behavioural data must be read together.
  - Self-check (measure): Record session length, level completion and failure locations for early testers, including those who send no comments. Pass when: Each early test produces behavioural data even when no written feedback arrives.
  - Sources: https://gamedev.stackexchange.com/q/10674

### Wave 18 challenge nodes (3)

Added by Wave 18 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Roblox Assistant puts a generated script somewhere unexpected** (`ch_roblox_assistant_places_generated_script_on_selected_object`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A script generated by Assistant ends up on an object the creator did not intend.
  - Fix: Select the target object in the data model before asking Assistant to generate the script; the new script instance is added to the currently selected object. If nothing is selected, Assistant decides where to place it based on the prompt.
  - Root cause: Assistant adds generated scripts to the currently selected object, and chooses a location itself only when nothing is selected.
  - Self-check (static): After generation, check the parent of the new script in the Explorer. Pass when: The script is under the intended object.
  - Sources: https://create.roblox.com/docs/assistant/guide
- **Roblox Assistant chat history is lost after deletion** (`ch_roblox_assistant_deleted_chats_cannot_be_recovered`; engine roblox; platforms roblox; code type none; game types any)
  - Symptom: A creator deletes an Assistant chat and later wants its contents back.
  - Fix: Copy any useful prompts, plans or explanations out of a chat before deleting it, because deleted chats are removed permanently and cannot be recovered.
  - Root cause: Deleted Assistant chats are removed permanently.
  - Self-check (static): Before deleting a chat, check that needed content was saved elsewhere. Pass when: No needed prompt or plan exists only in a deleted chat.
  - Sources: https://create.roblox.com/docs/assistant/guide
- **New Roblox players leave during a long tutorial** (`ch_roblox_first_time_experience_gets_to_fun_quickly`; engine roblox; platforms roblox; code type none; game types any)
  - Symptom: New players bounce off the game before reaching the fun part.
  - Fix: Get players into the fun quickly, keep any tutorial short and as visual as possible, and follow the norms of the genre so seasoned players need less explanation.
  - Root cause: Games on Roblox are easy to join and leave, so lengthy, detailed tutorials bore users who can quickly move to another game.
  - Self-check (measure): Watch new players' first session and track where they leave. Pass when: New players reach the core gameplay quickly and few leave during the tutorial.
  - Sources: https://create.roblox.com/docs/production/game-design/design-for-roblox

### Wave 20 challenge nodes (8)

Added by Wave 20 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **luau-analyze rejects type functions as unsupported syntax** (`ch_luau_analyze_type_functions_need_new_solver`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: luau-analyze reports This syntax is not supported for a user type function, or unknown type keyof when using keyof.
  - Fix: Type functions only work in the New Type Solver. Enable it with the fast flag, for example luau-analyze --fflags=LuauSolverV2=true. The report was closed as by design.
  - Root cause: The default solver in the command-line analyzer did not support type functions.
  - Self-check (build): Run luau-analyze with the New Type Solver flag on a file using type functions. Pass when: No unsupported-syntax error is reported for type functions.
  - Sources: https://github.com/luau-lang/luau/issues/2051
- **Loading a very large Lua file crashes Luau** (`ch_luau_large_script_crashes_on_load`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: Some large Lua files crash inside luau_load when loaded. Luau 0.685.
  - Fix: Update to a Luau release with the fix, which maintainers said was releasing that week. For a local build, a maintainer gave a one-line change in Compiler.cpp that assigns the shape key entry.
  - Root cause: The crash happened while loading bytecode for large files, a known issue at the time.
  - Self-check (build): Load the largest project scripts with the Luau version in use. Pass when: Large scripts load without crashing.
  - Sources: https://github.com/luau-lang/luau/issues/1944
- **Building Luau for the web fails with an LLVM clear_cache error** (`ch_luau_web_build_should_not_include_codegen`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: Compiling the Luau web module with Emscripten fails with fatal error: error in backend: llvm.clear_cache is not supported on wasm, in the CodeGen module.
  - Fix: Do not build the CodeGen library for Emscripten. A maintainer closed the report as a duplicate and said CodeGen should not be built for Emscripten.
  - Root cause: Native code generation uses cache flushing that WebAssembly does not support.
  - Self-check (build): Configure the web build without CodeGen and compile. Pass when: The web build compiles.
  - Sources: https://github.com/luau-lang/luau/issues/1869
- **A Rojo project cannot seem to place a LocalScript in ReplicatedFirst for a loading screen** (`ch_rojo_localscript_in_replicatedfirst_loading_screen`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A creator wants a custom loading screen driven by a LocalScript in ReplicatedFirst, but defining the script in the project file as a LocalScript class did not work as expected.
  - Fix: Put the client script in a folder as init.client.luau and map that folder under ReplicatedFirst with a path in the project file; the reporter confirmed this worked. Changing all init.client files into Scripts with RunContext Client was rejected by a maintainer because it would break existing Rojo projects.
  - Root cause: The project file definition used for the script did not produce the intended LocalScript, while the init.client file convention did.
  - Self-check (build): Build the project and check the class of the script under ReplicatedFirst. Pass when: The loading screen script is a LocalScript under ReplicatedFirst and runs.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1361
- **PixiJS v8 world transform is not updated right after changing scale** (`ch_pixijs_v8_world_transform_not_updated_immediately`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: After migrating from PixiJS 7 to 8.9, changing a container's scale and calling updateTransform no longer updates worldTransform immediately, so code that centers the view reads old values.
  - Fix: Read the current transform with container.getGlobalTransform(new Matrix(), false), which a maintainer suggested and the reporter confirmed fixed it.
  - Root cause: In v8, transforms are updated during rendering rather than immediately on updateTransform.
  - Self-check (runtime): Change the scale and immediately read the transform used for positioning. Pass when: The read transform reflects the new scale.
  - Sources: https://github.com/pixijs/pixijs/issues/11412
- **A beginner fears hitting bugs they cannot solve and abandoning the game** (`ch_minimal_working_examples_for_risky_features`; engine agnostic; platforms unknown; code type none; game types any)
  - Symptom: Adding pieces into an existing game makes it hard to know what comes next or how to fix bugs, especially when the base code is not fully understood.
  - Fix: Build small experiments or minimal working examples, separate from the game codebase, that prove one part of the game can work; they should take 1-3 days and no more than 10 days, otherwise split them. Integrate them later if they work. For bugs, reduce the code to a minimal reproducible example.
  - Root cause: Combining unproven features with the full game increases complexity and makes bugs harder to isolate.
  - Self-check (static): Check that risky features were proven in a separate small project before integration. Pass when: Each risky feature has a working minimal example.
  - Sources: https://gamedev.stackexchange.com/q/210979
- **GDevelop preview takes 30 seconds or more to start on an unstable connection** (`ch_gdevelop_preview_slow_on_unstable_connection`; engine gdevelop; platforms pc, web; code type visual_scripting; game types any)
  - Symptom: With an unstable internet connection, starting a preview can take 30 seconds or more; disconnecting Wi-Fi makes it start instantly. GDevelop 5.6.269.
  - Fix: Update to a release that includes the fix for previews slow to start with a slow or unstable connection (pull request 9594, merged 2026-12-22). Before that, reporters found that disabling a screenshot-related preference stopped a blocking POST request and made previews start instantly.
  - Root cause: A network request made when starting the preview blocked preview loading until it finished or timed out.
  - Self-check (runtime): Start a preview with a slow or unstable connection. Pass when: The preview starts promptly.
  - Sources: https://github.com/4ian/GDevelop/issues/8639, https://github.com/4ian/GDevelop/pull/9594
- **PixiJS 8 crashes on browsers without the WebGL2 context type** (`ch_pixijs_crash_when_webgl2_context_type_missing`; engine pixijs; platforms web, mobile; code type js_ts; game types any)
  - Symptom: PixiJS 8 fails to start on older browsers without WebGL 2 support with ReferenceError: WebGL2RenderingContext is not defined. Reported for older connected TVs, and for iOS 13.3 Safari, which supports WebGL2 but has no global WebGL2RenderingContext.
  - Fix: Update to PixiJS 8.1.0 or later, which restored WebGL 1 support.
  - Root cause: The renderer referenced the WebGL2RenderingContext global even when it did not exist.
  - Self-check (runtime): Start the game on the oldest target browsers and TV browsers. Pass when: The game starts or shows a clear unsupported message.
  - Sources: https://github.com/pixijs/pixijs/issues/10391, https://github.com/pixijs/pixijs/pull/10410

### Wave 21 challenge nodes (14)

Added by Wave 21 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Cocos Creator 3.8 Android APK build fails with a newer or older JDK** (`fm_cocos_creator_38_android_build_needs_jdk_17`; engine cocos; platforms mobile; code type js_ts; game types any)
  - Symptom: Building an Android APK from Cocos Creator 3.8 fails during the Gradle step.
  - Fix: Starting with Cocos Creator 3.8.0, Gradle and the Android Gradle Plugin moved to 8.0.2, which needs JDK 17. Set the JDK used for Android builds to 17 and use Android Studio 2022.2.1 or later. A follow-up reply confirmed that switching from JDK 20 to JDK 17 fixed the build.
  - Root cause: Cocos Creator 3.8 raised its Android toolchain versions, so a JDK other than 17 no longer matches what Gradle 8.0.2 expects.
  - Self-check (build): Build the Android project with the configured JDK and print java -version from that JDK. Pass when: The build completes and the JDK reports version 17.
  - Sources: https://forum.cocos.org/t/how-to-build-an-apk-from-cocos-creator-3-8/59417
- **Cocos Creator 3.6.2 Android release build crashes on loadBundle when the bundle name is all Chinese** (`fm_cocos_android_bundle_name_all_chinese_crashes_loadbundle`; engine cocos; platforms mobile; code type js_ts; game types any)
  - Symptom: On a 3.6.2 Android build, calling assetManager.loadBundle crashes the app in release mode, while the debug build runs normally.
  - Fix: The reporter found that the bundle name must not be entirely Chinese characters. Rename the bundle so it includes non-Chinese characters.
  - Root cause: A bundle whose name is all Chinese characters breaks loading in the release Android build.
  - Self-check (runtime): Build a release Android package and load each bundle by name. Pass when: Every bundle loads without a crash in the release build.
  - Sources: https://forum.cocos.org/t/topic/144384
- **Cocos Android release build breaks code that looks up classes by name** (`fm_cocos_android_release_obfuscation_breaks_class_name_lookup`; engine cocos; platforms mobile, web; code type js_ts; game types any)
  - Symptom: The game works on the web and in an Android build with debug mode on, but fails in a normal Android build.
  - Fix: Release Android builds obfuscate code, so a class name such as Fighting becomes something like a, and a.name no longer returns Fighting. Use cc.js.getClassName(a) to get the original class name, and avoid looking up classes or methods by string names that obfuscation renames.
  - Root cause: Obfuscation renames classes, so code that depends on the runtime name of a class stops matching.
  - Self-check (build): Run the release Android build through every feature that looks up a class or method by name. Pass when: Lookups find the same classes as the debug build.
  - Sources: https://forum.cocos.org/t/topic/126584
- **Cocos Creator 3.8.4 command-line build from a symlinked project path loses scene scripts** (`fm_cocos_symlink_project_path_drops_scene_scripts`; engine cocos; platforms mobile; code type js_ts; game types any)
  - Symptom: A 3.8.4 build made from the command line on macOS starts to a black screen, and scripts attached to scenes are missing.
  - Fix: The project path was a symlink used by the build server. Resolving it to the real path, for example with fs.realpathSync, before building fixed the package. The same symlink had built correctly in 3.6.
  - Root cause: The 3.8.4 build compares paths, and a symlinked path does not match the real location of scene scripts, so they are left out.
  - Self-check (build): Build once from the symlinked path and once from the resolved real path, then compare the packaged scripts. Pass when: Both builds contain the same scene scripts and start normally.
  - Sources: https://forum.cocos.org/t/topic/163149
- **Cocos 3.x hot update check returns code 5 when the remote version is not higher** (`fm_cocos_hot_update_check_returns_code_5_when_remote_version_not_higher`; engine cocos; platforms mobile; code type js_ts; game types any)
  - Symptom: In Cocos Creator 3.8.0 on Android, checkUpdate finishes with event code 5 and no update is offered.
  - Fix: The version field in project.manifest and version.manifest on the server must be greater than the local version. Raise the remote version.
  - Root cause: The hot update only downloads when the remote manifest version compares as newer than the installed one.
  - Self-check (runtime): Publish a manifest whose version is higher than the installed version and run checkUpdate. Pass when: checkUpdate reports that a new version is available.
  - Sources: https://forum.cocos.org/t/topic/156652
- **Cocos Creator 3.8.5 concurrent AssetsManager instances stop sub-bundle hot updates** (`fm_cocos_385_concurrent_assetsmanager_instances_overwrite_each_other`; engine cocos; platforms mobile; code type js_ts; game types any)
  - Symptom: After upgrading from 3.8.3 to 3.8.5, checkUpdate for sub-bundles built by other projects gives no callback and no error, while the main bundle still updates.
  - Fix: The project created several native AssetsManager instances that ran hot updates at the same time. In 3.8.5 the AssetsManager source added a static variable that each init overwrote, so earlier instances lost their later update steps. The reporter removed the highlighted code and updates worked again. Another reply noted that a cached CDN manifest can also hide updates, and adding a timestamp to the manifest download avoids that cache.
  - Root cause: A static variable shared by all AssetsManager instances makes concurrent instances overwrite each other's state.
  - Self-check (runtime): Start hot update checks for the main bundle and every sub-bundle at the same time. Pass when: Every bundle reports its check result.
  - Sources: https://forum.cocos.org/t/topic/164970
- **Cocos Creator 3.8.6 hot update rolls back after sys.localStorage.clear** (`fm_cocos_localstorage_clear_rolls_back_hot_update`; engine cocos; platforms mobile; code type js_ts; game types any)
  - Symptom: On Cocos Creator 3.8.6 on Android and iOS, a hot update is applied and later the game falls back to older files.
  - Fix: The reporter traced the rollback to sys.localStorage.clear(), which removed data the hot update relies on. Avoid clearing all local storage in a game that uses hot updates. Another reply warned that version files must be generated after building the version, and because the hot update depends on the version file, the build and generate steps may need to run twice before upload.
  - Root cause: Clearing all local storage also deletes the stored hot update state.
  - Self-check (runtime): Apply a hot update, call the storage-clearing code, then restart the game. Pass when: The game still runs the updated files after restart.
  - Sources: https://forum.cocos.org/t/topic/170624
- **Rojo syncback keeps a stale property when the Studio value is the engine default** (`fm_rojo_syncback_keeps_stale_property_when_studio_value_is_default`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A property in the project file's $properties has a non-default value. After Studio changes it back to the engine default, rojo syncback leaves the old value in the project file.
  - Fix: Update Rojo to a version that includes the syncback fix (pull request 1244). Until then, check $properties after syncback when a value was reset to its default in Studio.
  - Root cause: The binary place format leaves out properties that are at their engine default, so syncback saw no value and did not update the entry.
  - Self-check (build): Set a property to a non-default value in the project, reset it to the default in Studio, run rojo syncback. Pass when: The project file no longer holds the old non-default value.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1243, https://github.com/rojo-rbx/rojo/pull/1244
- **Rojo reconnect sync creates MeshParts and UnionOperations without mesh data** (`fm_rojo_meshpart_loses_mesh_on_reconnect_sync`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: When reconnecting Rojo for the initial sync, MeshPart and UnionOperation instances arrive with an empty MeshId.
  - Fix: Two causes were reported: Instance.new("MeshPart") now succeeds and creates an empty MeshPart instead of failing, and the fallback serialization fails with a URL too long error when many instances are serialized. Check mesh data after a reconnect sync, and follow the linked continuation issue 1191 for the fix status.
  - Root cause: Rojo relied on MeshPart creation failing to trigger its fallback, and the fallback itself hit a URL length limit.
  - Self-check (runtime): Reconnect Rojo to a place with MeshParts and compare MeshId values with the source files. Pass when: Every MeshPart keeps its mesh data.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1182, https://github.com/rojo-rbx/rojo/issues/1191
- **Rojo live sync loses a model's PrimaryPart when fallback serialization is used** (`fm_rojo_live_sync_loses_primarypart_with_fallback_serialization`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Adding an .rbxm file during live sync gives a Model whose PrimaryPart is nil, when the model contains a MeshPart or UnionOperation. A fresh sync after disconnect and reconnect is correct.
  - Fix: Until fixed, reconnect Rojo after adding such models, or set PrimaryPart again after the live sync. The reporter confirmed the bug in the current repo for deeply nested paths and linked issue 1191.
  - Root cause: Instances that cannot be made with Instance.new go through the serialize endpoint, and the live-sync replace path does not restore the PrimaryPart reference.
  - Self-check (runtime): Live sync an .rbxm model with a MeshPart and a PrimaryPart, then read Model.PrimaryPart. Pass when: PrimaryPart points to the intended part.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1181
- **Rojo does not sync changes to files referenced with ../ in the project file** (`fm_rojo_parent_directory_paths_do_not_sync_changes`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Files in a folder referenced with ../ from the project file build correctly, but later edits to them are not synced.
  - Fix: Update to a Rojo version that includes pull request 1201, which fixes change detection for parent paths. The same fix also addressed missed changes outside the project folder on macOS, a longstanding bug first reported in issue 518.
  - Root cause: The file watcher matched changed paths against the project folder, so paths that go up a directory were not linked to their instances.
  - Self-check (runtime): Edit a file referenced through ../ while rojo serve is connected. Pass when: The change appears in Studio without reconnecting.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1200, https://github.com/rojo-rbx/rojo/pull/1201, https://github.com/rojo-rbx/rojo/issues/1213
- **Luau --!optimize 2 changes results when an argument changes a captured local** (`fm_luau_optimize_2_side_effect_in_fastcall_argument_changes_result`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: print(math.max(a, rebind())) prints 100 with --!optimize 2 but 2 with --!optimize 1, because rebind sets a to 100. The difference was reproduced on Roblox and other Luau hosts.
  - Fix: The maintainers described this as known behavior of fast calls, similar to binary operators. Avoid side effects on captured locals inside a single expression, or lower the optimization level for affected code.
  - Root cause: At optimization level 2, fast calls can read an argument before a later argument runs its side effect.
  - Self-check (static): Run the same expression at optimize levels 1 and 2 and compare results. Pass when: Both levels print the same value.
  - Sources: https://github.com/luau-lang/luau/issues/3079
- **Luau -O2 loop unrolling turns a -0 loop start into +0** (`fm_luau_o2_unrolled_loop_turns_negative_zero_into_positive_zero`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: At -O2, a numeric for loop whose start folds to -0, such as for dx = -RADIUS, RADIUS when RADIUS is 0, uses +0 in the first iteration. Keys built by joining the loop variable, like dx .. "," .. dy, then read "0,0" differently and a lookup returns nil instead of true. Reproduced on Luau 0.744.
  - Fix: Update to a Luau version with pull request 3128. Until then, avoid relying on the sign of zero in string keys, or compile the affected code below -O2.
  - Root cause: The unroller computed the first value as from + 0 * step, and -0 + 0 gives +0, while the VM copies the start value unchanged.
  - Self-check (runtime): Run a loop from -RADIUS to RADIUS with RADIUS 0 at -O0 and -O2 and compare string keys. Pass when: Both optimization levels produce the same keys.
  - Sources: https://github.com/luau-lang/luau/issues/3082, https://github.com/luau-lang/luau/pull/3128
- **Luau -O2 constant folding rounds vector floor division up** (`fm_luau_o2_vector_floor_division_rounds_up`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: At -O2, vector.create(3, 3, 3) // 0.30000001192092896 prints 10 10 10 instead of the documented 9 9 9. -O0 and -O1 give 9. Reported on Luau 0.742.
  - Fix: If constant vector floor division gives an off-by-one result only at -O2, compute the value at runtime or compile that code at a lower optimization level until the fix is released.
  - Root cause: Constant folding divided the float operands before applying floor, and the division rounded the quotient up to 10.
  - Self-check (runtime): Evaluate the same constant vector floor division at -O1 and -O2. Pass when: Both levels give the same result.
  - Sources: https://github.com/luau-lang/luau/issues/3047

### Wave 22 challenge nodes (12)

Added by Wave 22 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Indexed drawing breaks when an index equals 255 in WebGL2** (`fm_webgl2_index_255_is_primitive_restart`; engine webgl2; platforms web, mobile; code type js_ts, glsl_hlsl_wgsl; game types any)
  - Symptom: An indexed draw in WebGL2 drops or joins triangles when a vertex index is 255, 65535 or 4294967295.
  - Fix: Do not use the maximum value of the index type as a vertex index. In WebGL2 primitive restart is always enabled, so 0xFF for UNSIGNED_BYTE, 0xFFFF for UNSIGNED_SHORT and 0xFFFFFFFF for UNSIGNED_INT end the current strip or fan instead of naming a vertex.
  - Root cause: WebGL2 turns primitive restart on permanently, reserving the all-ones index value of each index type.
  - Self-check (static): Scan index buffers for the maximum value of their index type. Pass when: No index equals 255, 65535 or 4294967295 unless a restart is intended.
  - Sources: https://stackoverflow.com/questions/76914554

- **Integer vertex attribute arrives wrong in WebGL2** (`fm_webgl2_integer_attribute_read_with_float_pointer`; engine webgl2; platforms web, mobile; code type js_ts, glsl_hlsl_wgsl; game types any)
  - Symptom: An integer shader input such as a uint attribute gets wrong values because the attribute was set up with vertexAttribPointer.
  - Fix: Use vertexAttribIPointer for integer attributes. vertexAttribPointer converts the data to float, which integer inputs do not expect.
  - Root cause: vertexAttribPointer describes float conversion, while integer attributes must be passed through unconverted.
  - Self-check (static): For every attribute declared as int or uint in the shader, check the setup call. Pass when: Each integer attribute is bound with vertexAttribIPointer.
  - Sources: https://stackoverflow.com/questions/78203199

- **flat is an illegal reserved word in a WebGL shader** (`fm_webgl2_flat_qualifier_requires_glsl_300_es`; engine webgl2; platforms web, mobile; code type glsl_hlsl_wgsl; game types any)
  - Symptom: Using the flat interpolation qualifier to stop UV interpolation fails to compile with an illegal use of reserved word error.
  - Fix: Compile the shader as GLSL ES 3.00 by putting #version 300 es first, and use a WebGL2 context. In three.js ShaderMaterial set glslVersion to THREE.GLSL3.
  - Root cause: flat exists only in GLSL ES 3.00; in ES 1.00 it is reserved, so the compiler rejects it.
  - Self-check (build): Compile shaders that use flat and confirm the version directive. Pass when: Shaders compile and the value is constant across each primitive.
  - Sources: https://stackoverflow.com/questions/78009489

- **sampler3D causes a syntax error in WebGL2** (`fm_webgl2_sampler3d_needs_version_300_es`; engine webgl2; platforms web, mobile; code type glsl_hlsl_wgsl; game types any)
  - Symptom: A WebGL2 fragment shader using sampler3D fails with a syntax error.
  - Fix: Put #version 300 es as the very first line of the shader source, with no blank line or spaces before it, and declare the sampler after it.
  - Root cause: Without the version directive the shader is compiled as GLSL ES 1.00, which has no 3D samplers.
  - Self-check (build): Check that shaders using sampler3D start with #version 300 es at the first character. Pass when: The shader compiles.
  - Sources: https://stackoverflow.com/questions/37540707

- **Rendering to a float texture fails in WebGL2** (`fm_webgl2_float_render_target_needs_color_buffer_float`; engine webgl2; platforms web, mobile; code type js_ts; game types any)
  - Symptom: A framebuffer with a float or R32F color attachment is incomplete in WebGL2, or readPixels on it fails.
  - Fix: Enable the EXT_color_buffer_float extension before creating float render targets; R32F is not color-renderable by default. For multiple render targets call readBuffer to choose which attachment readPixels reads.
  - Root cause: Float color rendering is an optional capability exposed through an extension, and readPixels reads only the buffer selected by readBuffer.
  - Self-check (runtime): Create the float framebuffer and call checkFramebufferStatus. Pass when: Status is FRAMEBUFFER_COMPLETE and readPixels returns the written floats.
  - Sources: https://stackoverflow.com/questions/50032813, https://stackoverflow.com/questions/45571488

- **drawBuffers entry must be NONE or its own color attachment** (`fm_webgl2_drawbuffers_entry_must_match_attachment_index`; engine webgl2; platforms web, mobile; code type js_ts; game types any)
  - Symptom: Setting drawBuffers so that output i goes to a different attachment than COLOR_ATTACHMENTi fails.
  - Fix: Each drawBuffers entry i must be NONE or COLOR_ATTACHMENTi. Also note that discard drops the fragment for all draw buffers, so one output cannot be discarded alone.
  - Root cause: WebGL2 requires draw buffer indices to match their position, unlike desktop GL.
  - Self-check (runtime): Configure multiple render target outputs and draw, then check getError. Pass when: No error occurs, and discarded fragments write no attachment.
  - Sources: https://stackoverflow.com/questions/65604904, https://stackoverflow.com/questions/65591942

- **readPixels always returns 0,0,0,0** (`fm_webgl_readpixels_zero_after_present`; engine webgl; platforms web, mobile; code type js_ts; game types any)
  - Symptom: Reading the canvas with readPixels returns all zeros even though the scene is visible.
  - Fix: Read before the browser presents the frame, or create the context with preserveDrawingBuffer true. After presenting, the default drawing buffer may be cleared.
  - Root cause: The default framebuffer contents are not guaranteed to survive compositing unless preservation is requested.
  - Self-check (runtime): Call readPixels inside the render callback right after drawing. Pass when: The pixel matches the drawn color.
  - Sources: https://stackoverflow.com/questions/7156971

- **Insufficient buffer size after a variable number of render calls** (`fm_webgl_element_array_buffer_is_global_without_vao`; engine webgl; platforms web, mobile; code type js_ts; game types any)
  - Symptom: Drawing fails with INVALID_OPERATION: Insufficient buffer size after some number of draw calls, depending on what else rendered.
  - Fix: Bind the index buffer while the matching vertex array object is bound, or rebind ELEMENT_ARRAY_BUFFER before each draw. Without VAOs the element array binding is global state that other rendering code can change.
  - Root cause: The index buffer binding belongs to the VAO only when a VAO is bound; otherwise it is context-wide state shared with other code.
  - Self-check (runtime): Draw the object after another library renders, with and without VAOs. Pass when: No insufficient buffer size error occurs.
  - Sources: https://stackoverflow.com/questions/63850805

- **Choosing shadow atlas size 512 fails to compile Armory** (`fm_armory_shadow_atlas_512_missing_return`; engine armory; platforms pc, web; code type haxe; game types any)
  - Symptom: Setting the shadow atlas size to 512 in the Armory UI makes the Haxe build fail with Missing return: Int.
  - Fix: Update to the version with pull request 2254, which handles 512 in GetMaxAtlasSize. Until then pick 1024 or larger.
  - Root cause: The UI offered a size that the lookup function did not handle, so a code path returned no value.
  - Self-check (build): Export with shadow atlas size 512. Pass when: The build compiles and shadows render.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2252, https://github.com/armory3d/armory_legacy/pull/2254

- **Second UV map fails to compile on mobile** (`fm_armory_second_uv_map_undeclared_on_mobile`; engine armory; platforms mobile; code type haxe; game types any)
  - Symptom: A material using multiple UV maps works on desktop but the mobile shader fails with texCoord1 undeclared identifier.
  - Fix: Update to the version with pull request 2280, which declares the extra UV coordinate for mobile targets.
  - Root cause: Shader generation declared extra UV inputs only for some targets, so mobile shaders referenced a coordinate that was never declared.
  - Self-check (build): Export a material with two UV maps for mobile. Pass when: The shader compiles and both UV maps are sampled.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2279, https://github.com/armory3d/armory_legacy/pull/2280

- **Lamps from the previous scene stay active in the next scene on HTML5** (`fm_armory_lights_leak_into_next_scene_on_html5`; engine armory; platforms web; code type haxe; game types any)
  - Symptom: On OpenGL and HTML5, lights from scene A remain on scene B when the second scene has no light of that type.
  - Fix: Update to the version with the iron pull request 138. Enabling the shadow map atlas hid the problem visually but did not fix the uniforms.
  - Root cause: Light uniforms were not reset when the next scene lacked a light of that type, so old values stayed bound.
  - Self-check (runtime): Load a lit scene, then a scene without that light type, on HTML5. Pass when: The second scene shows no lighting from the first.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2292

- **Hover check on a custom object is offset by its X position** (`fm_gdevelop_custom_object_hover_offset_grows_with_x`; engine gdevelop; platforms pc, web, mobile; code type visual_scripting; game types any)
  - Symptom: The cursor hover check on a custom object is offset in X, and the offset grows with the object's X position. The same check in the main scene is correct.
  - Fix: Update to the version with pull request 7712. Until then test a point inside the object or check a child object.
  - Root cause: The hover test mixed local and scene coordinates, so the error scaled with position.
  - Self-check (runtime): Hover custom objects placed at small and large X positions. Pass when: Hover is detected only over the object at every position.
  - Sources: https://github.com/4ian/GDevelop/issues/7702, https://github.com/4ian/GDevelop/pull/7712

### Wave 23 challenge nodes (12)

Added by Wave 23 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Default framebuffer is linear, so colors look wrong without sRGB conversion** (`fm_webgl2_default_framebuffer_is_linear_in_chrome`; engine webgl2; platforms web, mobile; code type glsl_hlsl_wgsl; game types any)
  - Symptom: A gamma-correct pipeline looks wrong on the canvas because the default framebuffer is treated as linear in Chrome, and there is no FRAMEBUFFER_SRGB control.
  - Fix: Convert linear output to sRGB in the shader when writing to the default framebuffer. FRAMEBUFFER_ATTACHMENT_COLOR_ENCODING_EXT (from EXT_sRGB, built into WebGL2) tells whether a framebuffer attachment encodes sRGB.
  - Root cause: The browser does not apply sRGB encoding to the default framebuffer, so linear values are displayed directly.
  - Self-check (runtime): Render a known mid-gray through the pipeline and read the canvas pixel. Pass when: The displayed value matches the sRGB-encoded expected color.
  - Sources: https://stackoverflow.com/questions/51032480

- **getAttribLocation returns -1** (`fm_webgl_getattriblocation_minus_one_when_unused`; engine webgl; platforms web, mobile; code type js_ts, glsl_hlsl_wgsl; game types any)
  - Symptom: getAttribLocation returns -1 for an attribute that is declared in the shader.
  - Fix: Check that the attribute actually affects the output. The compiler removes attributes that are unused, and a removed attribute has no location. Also check the name for typos.
  - Root cause: Unused inputs are stripped at link time, so their locations do not exist.
  - Self-check (static): Log attribute locations after linking and compare with shader usage. Pass when: Every attribute that is used has a location of 0 or higher.
  - Sources: https://stackoverflow.com/questions/9008291

- **Creating an empty texture unbinds the previous texture on unit 0** (`fm_webgl_texture_creation_leaves_new_texture_bound`; engine webgl; platforms web, mobile; code type js_ts; game types any)
  - Symptom: A helper that creates an empty texture leaves the new texture bound on unit 0, so the previous texture is no longer bound and a later draw fails with 'Source and destination textures of the draw are the same'.
  - Fix: Bind the texture you intend to read before drawing with the second program, or restore the previously bound texture after creating a new one. Set up buffers, textures and programs during initialization and only bind and draw in the render loop.
  - Root cause: Texture creation binds the new texture to the active unit as a side effect.
  - Self-check (runtime): Create a texture between two draws that expect another texture. Pass when: Both draws sample the intended texture.
  - Sources: https://stackoverflow.com/questions/70780656

- **Trait Vec4 properties are not applied on HTML5** (`fm_armory_html5_trait_vec4_properties_not_applied`; engine armory; platforms web; code type haxe; game types any)
  - Symptom: Vec4 properties set on a trait are not applied on HTML5 and stay at zero, while the same example works on Krom.
  - Fix: Update to the version with iron pull request 142.
  - Root cause: The HTML5 export did not apply Vec4 trait properties the way the native target did.
  - Self-check (runtime): Set a Vec4 trait property and print it on HTML5. Pass when: The printed value matches the editor value.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2364

- **Saving a global variable fails because GlobalVarToJSON is gone** (`fm_gdevelop_globalvartojson_removed_use_tojson`; engine gdevelop; platforms pc, web, mobile; code type visual_scripting; game types any)
  - Symptom: A save feature cannot save global variables because the GlobalVarToJSON expression used before is gone, and saving a value or text did not work.
  - Fix: Use the ToJSON expression instead of GlobalVarToJSON.
  - Root cause: The expression was renamed or replaced, so older instructions refer to a name that no longer exists.
  - Self-check (static): Search the project's events for GlobalVarToJSON. Pass when: No event uses GlobalVarToJSON and saved globals load back.
  - Sources: https://forum.gdevelop.io/t/solved-cant-save-a-global-variable-s/76778

- **tilemap_get outside the map returns undefined on HTML5** (`fm_gamemaker_html5_tilemap_get_outside_returns_undefined`; engine gamemaker; platforms web; code type none; game types any)
  - Symptom: On HTML5, tilemap_get outside the tilemap returns undefined instead of -1, while the macOS runner returns -1. Passing it on, for example to tile_get_empty, stops the game with 'unable to convert undefined to a number'.
  - Fix: Update to 2026.2, which fixes it, or bounds-check the cell with tilemap_get_width and tilemap_get_height before calling tilemap_get.
  - Root cause: The HTML5 runner did not apply the same outside-map result as the native runner.
  - Self-check (runtime): Call tilemap_get with a cell outside the map on HTML5, for example tilemap_get(map, -1, 0). Pass when: The result is -1, or the code handles the result without errors.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/16374

- **Canvas renderer reads image_blend with red and blue swapped** (`fm_gamemaker_html5_canvas_image_blend_red_blue_swapped`; engine gamemaker; platforms web; code type none; game types any)
  - Symptom: On the HTML5 canvas renderer (WebGL disabled or unavailable), reading image_blend back gives red and blue swapped, and default-drawn instances with a non-white image_blend are tinted the wrong color. WebGL is not affected. layer_particle_get_blend has the same swap.
  - Fix: Update to the release with GameMaker-HTML5 pull requests 798 and 799, or use the WebGL renderer.
  - Root cause: The canvas path stored colors in a different channel order than the value exposed to scripts.
  - Self-check (runtime): Set image_blend to c_red and read it back on the canvas renderer. Pass when: The read value equals c_red.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/16421, https://github.com/YoYoGames/GameMaker-Bugs/issues/16422

- **OBJ import in Blender 5.1 disables UV maps** (`fm_blender_obj_import_disables_uv_maps`; engine blender; platforms pc; code type python; game types any)
  - Symptom: Importing an OBJ file in Blender 5.1 brings in meshes whose UV maps are disabled, so a textured object shows a single color. It worked in 5.0.
  - Fix: Update to a fixed Blender build (fix submitted as pull request 154735), or re-enable the UV map in Object Data Properties, UV Maps, where the camera icon is off.
  - Root cause: The way the UV map status is stored changed in 5.1, and a side effect of an earlier commit left imported OBJ UV maps disabled. The FBX importer had a similar fix.
  - Self-check (runtime): Import a UV-mapped OBJ and inspect the UV maps list. Pass when: The UV map is present and enabled.
  - Sources: https://projects.blender.org/blender/blender/issues/154706

- **Shaders using ddx, ddy or fwidth crash on the MonoGame WebGL target** (`fm_monogame_webgl2_shader_derivatives_crash`; engine webgl2; platforms web, mobile; code type csharp; game types any)
  - Symptom: On the MonoGame 3.8.6.1 WebGL platform, an effect that calls fwidth, ddx or ddy fails at runtime with 'GL_OES_standard_derivatives: extension is not supported' and 'dFdx: no matching overloaded function found'.
  - Fix: Update to the version with pull request 9655, which fixes shader derivatives for WebGL2. WebGL2 shaders must use #version 300 es, where dFdx, dFdy and fwidth are built in, instead of enabling GL_OES_standard_derivatives.
  - Root cause: The generated GLSL still requested the WebGL1 derivative extension, which WebGL2 does not support.
  - Self-check (runtime): Run a WebGL build whose effect uses fwidth in the browser. Pass when: The shader compiles and the effect draws.
  - Sources: https://github.com/MonoGame/MonoGame/issues/9653, https://github.com/MonoGame/MonoGame/pull/9655

- **Degree-based math functions lose precision on HTML5** (`fm_gamemaker_html5_degree_functions_truncated_pi`; engine gamemaker; platforms web; code type none; game types any)
  - Symptom: On HTML5, degtorad, radtodeg, dcos, dsin, dtan, darcsin, darccos, darctan, darctan2 and lengthdir_x/y are off by about 1e-9 relative, and point_direction rounds to 6 decimals, so the same code gives different numbers on web and desktop.
  - Fix: Until updated, compute degrees by hand with the built-in pi, for example cos(a * pi / 180), which is correct on HTML5, and do not rely on exact equality of degree-function results across platforms.
  - Root cause: The HTML5 runner converts between degrees and radians with truncated constants such as Pi = 3.14159265, 0.0174532925 and 57.2957795.
  - Self-check (runtime): Compare dcos(30.1) with cos(30.1 * pi / 180) on HTML5. Pass when: The two results agree to full double precision.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/16403

- **Tilemap hitboxes are wrong when the tilemap is at x = 0, y = 0** (`fm_gdevelop_tilemap_hitboxes_wrong_at_origin`; engine gdevelop; platforms pc, web, mobile; code type visual_scripting; game types platformer)
  - Symptom: When a Tilemap object is positioned exactly at x = 0, y = 0, its hitboxes are not generated correctly and collisions misbehave, for example in level 3 of the Duck Game sample.
  - Fix: Update to the version with pull request 8196, which fixes simple tile map collision at position (0, 0). The reporter's workaround was moving the tilemap slightly away from the origin.
  - Root cause: not stated
  - Self-check (runtime): Place a tilemap at (0, 0), preview, and test platformer collisions. Pass when: Collisions match the tiles.
  - Sources: https://github.com/4ian/GDevelop/issues/8191, https://github.com/4ian/GDevelop/pull/8196

- **Legacy Chat service appears in places built by rojo build** (`fm_rojo_legacy_chat_in_built_place_needs_textchatservice`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A place built with rojo build in Rojo 7.7.0-rc.1 contains the legacy Chat service, and pressing Play raises 'The current thread cannot call GetEngineFeature (lacking capability LocalUser)' in BubbleChat and ChatScript.
  - Fix: Set Chat.ChatVersion to TextChatService.
  - Root cause: The built place keeps the legacy chat version, whose scripts fail with a capability error.
  - Self-check (runtime): Build the place with rojo build, open it in Studio and press Play. Pass when: No legacy Chat errors appear.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1241

### Wave 24 challenge nodes (12)

Added by Wave 24 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **layer_sequence_create plays the wrong sequence for a runtime sequence struct on HTML5** (`fm_gamemaker_html5_layer_sequence_create_struct_plays_wrong_sequence`; engine gamemaker; platforms web; code type none; game types any)
  - Symptom: On HTML5, passing the sequence struct returned by sequence_create to layer_sequence_create plays a sequence asset from the project instead, so none of the tracks built at runtime are evaluated.
  - Fix: Do not pass a sequence_create struct to layer_sequence_create on HTML5 until the runner handles structs there; the C++ runner accepts the struct and plays the right sequence.
  - Root cause: layer_sequence_create starts with sequence_id = yyGetInt32(sequence_id), which does not turn a sequence struct into its index in the sequence manager.
  - Self-check (runtime): Create a sequence with sequence_create, add it with layer_sequence_create, and compare layer_sequence_get_instance(elm).sequence with the struct. Pass when: The instance's sequence is the struct that was passed.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/16381

- **room_get_info returns 0 for instance rotation on HTML5** (`fm_gamemaker_html5_room_get_info_missing_rotation`; engine gamemaker; platforms web; code type none; game types any)
  - Symptom: On HTML5, room_get_info does not return an instance's rotation: a value of -39.92 on the C++ runner comes back as 0.
  - Fix: Update to runtime 2026.100.0.1076 or later (IDE 2026.100.0.1112), where the fix from GameMaker-HTML5 pull request 578 is verified.
  - Root cause: The HTML5 room_get_info implementation did not fill in the instance angle.
  - Self-check (runtime): Place a rotated instance and read its angle from room_get_info on HTML5. Pass when: The angle matches the instance rotation.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/15685

- **array_unique returns only the first element on GX.games** (`fm_gamemaker_gx_games_array_unique_returns_first_only`; engine gamemaker; platforms web; code type none; game types any)
  - Symptom: On GX.games exports, array_unique([1, 2, 3, 4, 5]) prints [1] instead of the full array.
  - Fix: Update to a runtime that includes the nightly fix.
  - Root cause: not stated
  - Self-check (runtime): Call array_unique on an array of distinct values in a GX.games build. Pass when: All distinct values are returned.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/16633

- **Rojo live sync turns infinite property values into 0** (`fm_rojo_inf_properties_synced_as_zero`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: In Rojo 7.5.1, a property set to math.huge on disk arrives in Studio as 0 after live sync. A fix had landed in Rojo 7.4 and was lost when 7.5 was prepared.
  - Fix: Update to Rojo 7.7.0 or later, whose live sync protocol uses msgpack and can represent INF and NaN. On older versions, avoid infinite values in synced properties or set them in Studio.
  - Root cause: The JSON-based live sync protocol could not represent infinity, and the 7.4 fix was not carried forward into 7.5.
  - Self-check (build): Sync a NumberRange or number property set to inf through the plugin and read it in Studio. Pass when: The property is still infinite after sync.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1041

- **Building an instance with an EnumItem attribute produces a malformed rbxm** (`fm_rojo_enumitem_attribute_malformed_rbxm`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A rojo build of an instance that stores an EnumItem in an attribute writes a malformed rbxm file, reported as invalid value type 21.
  - Fix: Update to Rojo 7.5.0 or later, where EnumItem attributes are supported.
  - Root cause: The attribute serializer did not know the EnumItem attribute type, so it wrote an unsupported type id.
  - Self-check (build): Build a project containing an instance with an EnumItem attribute and open the output in Studio. Pass when: The file opens and the attribute keeps its enum value.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1024

- **rojo serve fails on places containing CollisionGroupData in 7.6.1** (`fm_rojo_serve_fails_on_collisiongroupdata`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: After upgrading to Rojo 7.6.1, rojo serve fails when the project contains CollisionGroupData.
  - Fix: Update to Rojo 7.7.0-rc.1 or later, where the underlying types library bug is fixed.
  - Root cause: JSONC support added in 7.6.1 exposed a bug in the underlying types library when decoding this data.
  - Self-check (build): Run rojo serve on a project whose place has collision groups and connect the plugin. Pass when: The server starts and the plugin connects.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1152

- **Casting the result of unpack makes it return only the first value** (`fm_luau_cast_on_unpack_returns_first_value`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A function that returns unpack(t) returns every element, but adding a type cast such as unpack(t) :: any makes it return only the first element at runtime.
  - Fix: Do not cast a multi-value expression. Assign the results to variables first, or cast each value separately.
  - Root cause: A type cast turns a value pack into a single value, so the extra return values are dropped. This is by design.
  - Self-check (static): Search for casts applied directly to unpack or other multi-return calls, then run the function and count returned values. Pass when: Every multi-return call keeps all of its values.
  - Sources: https://github.com/luau-lang/luau/issues/2221

- **GX.games command-line builds put external texture files where the runtime cannot find them** (`fm_gamemaker_gx_cli_external_yytex_at_zip_root`; engine gamemaker; platforms web; code type none; game types any)
  - Symptom: When a GX.games VM build is made with gm-cli, external .yytex texture group files are placed at the root of the exported package, but the runtime requests them from the assets/ folder, so textures fail to load.
  - Fix: Update to LTS 2026.1 (verified with runtime 2026.100.0.1098), or move the .yytex files into assets/ after export.
  - Root cause: The command-line export wrote texture group files to the package root while the runtime looked in assets/.
  - Self-check (build): Build with gm-cli for GX.games and list where the .yytex files are in the package, then load the game. Pass when: Every .yytex file is under assets/ and textures load.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/15930

- **GX.games cannot find included files because they land one folder above the runner** (`fm_gamemaker_gx_included_files_one_folder_higher`; engine gamemaker; platforms web; code type none; game types any)
  - Symptom: An included file such as an .ogg in datafiles plays on Windows and HTML5, but on GX.games the game reports that it cannot find the file. The files are placed one folder above the runner.
  - Fix: Update to LTS 2026.1 (verified on runtime 2026.100.0.1087 for both GX.games VM and YYC).
  - Root cause: The GX.games export placed included files a level above the runner, outside the folder the runner reads.
  - Self-check (build): Run the GX.games build and load each included file by name. Pass when: Every included file loads.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/15760

- **Audio groups never load on GX.games in 2026.100 betas** (`fm_gamemaker_gx_audiogroups_never_load`; engine gamemaker; platforms web; code type none; game types any)
  - Symptom: A sound in an audio group plays on GX.games in 2026.0, but in the 2026.1 beta the audio group never loads and the sound does not play.
  - Fix: Update to LTS 2026.1 (verified on runtime 2026.100.0.1133), and check audio group loading on GX.games after any runtime upgrade.
  - Root cause: A regression in the 2026.100 beta GX.games runtime stopped audio groups from finishing loading.
  - Self-check (runtime): Load an audio group on GX.games and play one of its sounds from the async load event. Pass when: The group reports loaded and the sound plays.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/16330

- **Rojo-built place lacks defaults that a new Studio place has** (`ch_rojo_build_does_not_apply_studio_defaults`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A place built by Rojo from a minimal project has SoundService.RespectFilteringEnabled disabled, even though it is enabled by default in Studio.
  - Fix: Rojo does not prescribe any defaults for a project file, partly because changing defaults would break existing projects. Set required service properties explicitly in the project file.
  - Root cause: A Rojo build creates only what the project file declares, so Studio's defaults are not applied.
  - Self-check (static): Compare service properties in the built place with a new Studio place. Pass when: Every property the game relies on is set explicitly.
  - Sources: https://github.com/rojo-rbx/rojo/issues/608

- **rojo build places a model's pivot wrongly when no PrimaryPart is set** (`fm_rojo_build_model_pivot_wrong_without_primarypart`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A model saved as .rbxm with a pivot offset from its center and no PrimaryPart looks right when inserted in Studio, but rojo build puts its pivot in the wrong place in the built place. A copy of the same model with a PrimaryPart builds correctly.
  - Fix: Update to Rojo 7.4.1 or later on the 7.4 line (fixed by pull request 865), or set a PrimaryPart on models with custom pivots.
  - Root cause: Rojo did not fully support model pivots, so a pivot stored without a PrimaryPart was not restored during build.
  - Self-check (build): Build a project containing a model with an offset pivot and no PrimaryPart, and compare its pivot with the source .rbxm. Pass when: The pivot matches the source model.
  - Sources: https://github.com/rojo-rbx/rojo/issues/628

### Wave 25 challenge nodes (12)

Added by Wave 25 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Rojo 7.4.2 live serve corrupts refs, meshes and part positions** (`fm_rojo_742_serve_corrupts_refs_meshes_and_positions`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: With Rojo v7.4.2, connecting the Studio plugin to rojo serve corrupts some models: parts get mispositioned, refs such as HingeConstraint.Attachment0 are set to nil with warnings, and meshes sometimes revert to the standard cube. rojo build of the same project is fine.
  - Fix: Update to Rojo v7.4.3, which contains the fix. If a project must stay on 7.4.2, build the place with rojo build instead of live serve, and compare the served result against the built place.
  - Root cause: The bug was in the CLI serve path, not the plugin: downgrading only the plugin to 7.4.1 with Rojo 7.4.2 still corrupted the model, and rojo build did not.
  - Self-check (build): Serve the project, connect the plugin, and compare refs, MeshIds and part positions of affected models with the same project produced by rojo build. Pass when: The served place matches the built place: no nil refs, no cube fallback meshes and no moved parts.
  - Sources: https://github.com/rojo-rbx/rojo/issues/953

- **Rojo sets the new SurfaceAppearance.Color default to black** (`fm_rojo_surfaceappearance_color_defaults_black`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: SurfaceAppearance instances synced by Rojo rendered entirely black, because Rojo's out-of-date reflection database gave the new SurfaceAppearance.Color property a default of (0,0,0) instead of (1,1,1), multiplying the appearance by black.
  - Fix: Update to Rojo v7.4.2 or later, which ships an updated reflection database. Until then, set SurfaceAppearance.Color explicitly to white (1,1,1) on synced instances.
  - Root cause: When a tool's reflection database predates a new engine property, it can write that property's zero value as the default instead of the engine default.
  - Self-check (runtime): Sync a model that has a SurfaceAppearance without an explicit Color and read SurfaceAppearance.Color in Studio. Pass when: SurfaceAppearance.Color is (1,1,1) and the textured appearance is visible.
  - Sources: https://github.com/rojo-rbx/rojo/issues/942

- **Rojo FontFace from a marketplace font does not apply** (`fm_rojo_marketplace_fontface_needs_asset_id`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A TextLabel whose FontFace family was set in a Rojo model file to a built-in family path such as rbxasset://fonts/families/Poppins.json did not show the intended marketplace font and produced errors.
  - Fix: For a marketplace font, set the FontFace family to that font's own asset id, for example rbxassetid://11702779409 for Poppins, instead of the rbxasset:// family path.
  - Root cause: Marketplace fonts are addressed by their own asset id; a built-in family path does not resolve to the marketplace font.
  - Self-check (runtime): Sync the TextLabel and check in Studio that its FontFace family is the marketplace asset id and the text renders in that font. Pass when: The label renders with the intended marketplace font and no font errors appear.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1161

- **Rojo 7.6 sync fallback halts on TouchTransmitter inside Accessories** (`fm_rojo_sync_fallback_touchtransmitter_in_accessories`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: When syncing .rbxm files, the Sync Fallback feature added in Rojo 7.6.0 crashed with 'Cannot change Parent of type TouchTransmitter', completely halting sync and leaving the models malformed.
  - Fix: Update to the Rojo release that includes fix #1135. Until then, remove TouchTransmitter instances from accessories in synced model files, or avoid the fallback path for those models.
  - Root cause: TouchTransmitter instances inside accessories lock their Parent property, so a sync step that tries to reparent them errors and stops the whole sync.
  - Self-check (build): Sync a project containing an accessory with a TouchTransmitter through the fallback path and read the plugin output. Pass when: Sync completes with no 'Cannot change Parent of type TouchTransmitter' error and models are not malformed.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1143

- **Studio-saved rbxmx renamed MeshId to MeshContent and broke Rojo sync** (`fm_rojo_rbxmx_meshcontent_rename_breaks_sync`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: After a Studio change, newly saved .rbxmx and .rbxm files stored MeshContent and TextureContent instead of MeshId and TextureID, so Rojo could not sync them, and ImageButton or ImageLabel images were stripped with an 'Unknown value type ID 0x22' warning.
  - Fix: Use model files saved before the format change or re-save them after Roblox reverted it, and update Rojo to a release that reads and writes the Content format. Check mesh and image ids after syncing.
  - Root cause: A file format change on the engine side renamed serialized Content properties before the sync tool could read the new encoding.
  - Self-check (build): Sync the saved model files and inspect MeshPart.MeshId, TextureID and ImageLabel.Image in Studio, and check the output for unknown value type warnings. Pass when: Mesh, texture and image ids are present and no unknown value type warning is logged.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1015

- **Luau O1 fastcall fallback overwrites unpack results when string is a local upvalue** (`fm_luau_fastcall_fallback_upvalue_overwrites_registers`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: In Luau 0.708 at optimization level 1, string.char(unpack(tbl)) with more than 7 items takes the fastcall fallback, and when the string library is stored in a local upvalue the fallback overwrites registers holding the unpack results, causing runtime errors.
  - Fix: Update Luau past the fix. As a temporary workaround from the maintainer, disable CompileFastcallsSurvivePolyfills or run without flags enabled.
  - Root cause: The fallback path of a fastcall reused registers that still held results from the preceding multi-return call.
  - Self-check (runtime): Run the reproduction: local string = string; string.char(unpack(tbl)) with an 8-item table at --!optimize 1. Pass when: The call returns the expected string with no runtime error.
  - Sources: https://github.com/luau-lang/luau/issues/2248

- **Luau interpolated strings containing NUL become empty since 0.710** (`fm_luau_interpolation_strips_nul_bytes`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: Since Luau 0.710, an interpolated string that contains a NUL byte (\0), for example from a numeric constant, becomes an empty string with no length or bytes. The same text built with a string constant, concatenation or string.format did not lose the bytes.
  - Fix: Apply the maintainer's compiler patch or update to a release that includes it. Until then, build strings that may contain NUL with concatenation or string.format instead of interpolation.
  - Root cause: The compiler stored the interpolated format string through a path that stopped at the first NUL byte when the format string was not empty.
  - Self-check (runtime): Compare the length of an interpolated string containing \0 with the same string built by concatenation. Pass when: Both strings have the same length and bytes.
  - Sources: https://github.com/luau-lang/luau/issues/2293

- **Luau -O2 changes == between vector constants in 3-wide builds** (`fm_luau_o2_vector_constant_equality_differs_in_3_wide_builds`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: In a LUA_VECTOR_SIZE 3 build, vector.create(1, 2, 3) == vector.create(1, 2, 3, 9) is true at -O0 and -O1 but false at -O2, although both values print 1, 2, 3 and their x, y and z compare equal. At -O2, == and rawequal disagree on the same pair.
  - Fix: Do not rely on == between vector constants that carry a surplus fourth argument; compare components, or avoid passing a fourth argument to vector.create in 3-wide builds. The issue does not affect operands that are not constant-folded.
  - Root cause: Constant folding at -O2 kept information from the surplus fourth argument that runtime vector construction in a 3-wide build ignores.
  - Self-check (runtime): Run the comparison at -O0, -O1 and -O2 in a 3-wide build and compare with rawequal. Pass when: == gives the same result at every optimization level and agrees with rawequal.
  - Sources: https://github.com/luau-lang/luau/issues/2967

- **Luau require leaks memory in LUA_USE_LONGJMP builds when it errors** (`fm_luau_require_leaks_memory_in_longjmp_builds`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: The new require implementation uses C++ objects whose destructors release memory. When Luau is built with LUA_USE_LONGJMP, an error such as requiring a nonexistent module jumps past those destructors, so the memory is not freed.
  - Fix: Update to a Luau release where require is usable in no-exception mode. The maintainer also planned to error if that require implementation is used with LUA_USE_LONGJMP, and to disable HugeFunctionLoadFailure under that define.
  - Root cause: longjmp unwinds the stack without running C++ destructors, so resource cleanup tied to destructors is skipped on errors.
  - Self-check (measure): Build with the address sanitizer and nativelj=1, then require a nonexistent module from the REPL and check for leaks. Pass when: No leak is reported after the failed require.
  - Sources: https://github.com/luau-lang/luau/issues/1827

- **MonoGame project content builder lets .ttf output override .spritefont** (`fm_monogame_project_content_builder_ttf_overrides_spritefont`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: After upgrading to MonoGame 3.8.5 and switching from MGCB to the project-based content builder, fonts rendered incorrectly. Both the .ttf files and the .spritefont files were processed, and the .ttf output overrode the .spritefont output.
  - Fix: Exclude the .ttf files from the project content builder so only the .spritefont files produce the font output.
  - Root cause: MonoGame 3.8.5 added a default processor for .ttf files, so source fonts were built as content and replaced the spritefont built from the same name.
  - Self-check (build): Build content with the project-based builder and compare the produced spritefont .xnb with one built by MGCB in 3.8.4. Pass when: The spritefont output matches the MGCB build and text renders correctly.
  - Sources: https://github.com/MonoGame/MonoGame/issues/9493

- **Knit Timer fires its first two Tick events at the same time** (`fm_knit_timer_first_two_ticks_fire_together`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A Knit Timer with a 1 second interval fires its first two Tick events at the same moment, so code that counts ticks or starts a round on the first tick runs twice at once.
  - Fix: Update Knit to the release that includes the maintainer's fix. Until then, ignore or merge Tick events that arrive in the same instant.
  - Root cause: Not stated in the source beyond the observed double first tick.
  - Self-check (runtime): Create timer.new(1), connect Tick to a counter, start it, and record timestamps of the first ticks. Pass when: The first two Tick events are about one interval apart.
  - Sources: https://github.com/Sleitnick/Knit/issues/133

- **Roact setState with nil does not remove a state value** (`fm_roact_setstate_nil_does_not_remove_state`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: Calling setState({ foo = nil }) in Roact does nothing, so a state value cannot be removed the way React removes one with null.
  - Fix: Set the key to Roact.None to remove it from state.
  - Root cause: Lua tables cannot distinguish a key set to nil from an absent key, so Roact cannot tell that the caller wants the value removed.
  - Self-check (runtime): Set a state key, then remove it with setState and read the state. Pass when: The key is absent after removal with Roact.None.
  - Sources: https://github.com/Roblox/roact/issues/30

### Wave 27 challenge nodes (8)

Added by Wave 27 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Collision groups registered in several Roblox scripts race at startup** (`fm_roblox_collision_groups_split_across_scripts_race`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Sometimes a collision group assignment or a collision rule fails at startup because the group has not been registered yet, and the failure depends on script order.
  - Fix: Register every collision group in one script, then configure group collisions and assign objects to groups, so registration always happens before use.
  - Root cause: Scripts are not guaranteed to run in any particular order, so splitting group registration across scripts creates a race between registration and configuration.
  - Self-check (static): Static scan: find every collision-group registration call and confirm they all live in one script that runs before assignments. Pass when: All group registrations are in a single script, and no assignment or rule references a group registered elsewhere.
  - Sources: https://create.roblox.com/docs/workspace/collisions

- **A weak Luau table cannot tell whether a Roblox instance still exists** (`fm_luau_weak_table_cannot_track_live_instance`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: Code that uses a weak table to track instances decides an instance is gone while it is still alive in the data model.
  - Fix: Do not use weak tables to track instance lifetime. Connect to AncestryChanged to observe hierarchy changes, and use CollectionService:GetInstanceRemovedSignal() to observe a tagged instance losing its tag or leaving the data model.
  - Root cause: Garbage collection applies to the Luau reference, not the instance. The engine stores instance data outside the Luau VM, so a reference can be collected while the instance is alive, and an instance in the data model does not keep its Luau reference alive.
  - Self-check (static): Static scan for weak-keyed or weak-valued tables used as instance registries, and check that removal is driven by signals. Pass when: Instance lifetime tracking uses AncestryChanged or GetInstanceRemovedSignal, not weak tables.
  - Sources: https://create.roblox.com/docs/luau/metatables

- **Roblox BindableFunction copies tables and keeps only the last OnInvoke** (`fm_roblox_bindable_tables_are_copied_and_last_oninvoke_wins`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A table passed through a BindableFunction is not the same table on the other side, identity comparisons fail, and an earlier OnInvoke callback never runs.
  - Fix: Do not compare table identity across bindable calls; compare contents. Define OnInvoke only once, because only the last assigned callback runs, and return a value, because a callback without a return gives nil. Avoid nil values inside passed tables.
  - Root cause: Bindable communication copies table arguments and results, and a BindableFunction holds a single OnInvoke callback.
  - Self-check (static): Test a bindable call with a table argument and check identity versus contents; count OnInvoke assignments per BindableFunction. Pass when: Code compares table contents rather than identity, each BindableFunction has one OnInvoke, and that callback returns a value.
  - Sources: https://create.roblox.com/docs/scripting/events/bindable

- **Knit.GetController called before controllers start fails intermittently** (`fm_knit_getcontroller_before_knitstart`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Calling Knit.GetController from another controller sometimes raises a Promise error while the game loads.
  - Fix: Call GetController only from controller methods or KnitStart, not from KnitInit or at module load time, because the other controller may not exist yet.
  - Root cause: Controllers are registered during startup; a lookup made before KnitStart can run before the target controller exists.
  - Self-check (static): Static scan for GetController calls at module scope or inside KnitInit. Pass when: Every GetController call is inside KnitStart or a later method.
  - Sources: https://github.com/Sleitnick/Knit/issues/175

- **Knit client GetService fails for a service with no Client table** (`fm_knit_client_getservice_requires_client_table`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: The client reports that it could not find a Knit service even though the service exists on the server.
  - Fix: Expose client-facing members in the service's Client table. A service with nothing exposed to clients is intentionally hidden from them, so keep it server-only or add the Client table.
  - Root cause: Knit only replicates services that expose client members, so a missing Client table makes the service invisible to client GetService.
  - Self-check (static): For each service requested by client code, check that the service defines a Client table. Pass when: Every service fetched on the client has a Client table.
  - Sources: https://github.com/Sleitnick/Knit/issues/155

- **The old Rojo toolbox plugin silently ignores RunContext** (`fm_rojo_toolbox_plugin_silently_ignores_runcontext`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A Script with RunContext set in its .meta.json file stays on the legacy context after syncing, with no error.
  - Fix: Write the enum as a string, for example "RunContext": "Client", and install the Studio plugin from the Rojo GitHub releases or let the VS Code extension manage it. The older plugin listed on Roblox as "Rojo 7" did not apply RunContext.
  - Root cause: The plugin that applies synced properties was out of date in the toolbox listing, so the property was dropped silently while the CLI was current.
  - Self-check (static): After syncing, read RunContext on each script that sets it in a meta file. Pass when: Each synced script has the RunContext written in its meta file.
  - Sources: https://github.com/rojo-rbx/rojo/issues/667

- **Rojo sync fails on an existing PackageLink when the Studio plugin is older than the CLI** (`fm_rojo_packagelink_sync_fails_with_old_studio_plugin`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: Connecting Rojo fails with an error that it could not compute a diff, naming SerializedDefaultAttributes on a PackageLink.
  - Fix: Update to Rojo 7.4.1 or later, and update the Roblox Studio plugin as well, either with rojo plugin install or through Studio's plugin management. A plugin left at 7.4.0 still fails even if the CLI is newer.
  - Root cause: The CLI and the Studio plugin are separate installs; sync runs in the plugin, so updating only the CLI leaves the old plugin behavior in place.
  - Self-check (static): Record the plugin version shown in the sync error path and compare it with the CLI version. Pass when: The Studio plugin version matches the installed Rojo version and is 7.4.1 or later when PackageLinks are synced.
  - Sources: https://github.com/rojo-rbx/rojo/issues/841

- **MonoGame NativeAOT fails to load effects because the effect reader is registered under the wrong name** (`fm_monogame_nativeaot_effect_reader_registered_wrong_name`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: A NativeAOT build throws when loading an effect, because the content manager falls back to reflection and cannot find the reader.
  - Fix: Register the effect reader under the simplified reader name that content files store, using the ContentReader namespace. The reporter's registration under that name fixed loading.
  - Root cause: NativeAOT cannot use reflection to find readers, so readers must be registered manually under the exact name stored in the content.
  - Self-check (runtime): Load every effect in a NativeAOT build. Pass when: Effects load without a type initializer exception.
  - Sources: https://github.com/MonoGame/MonoGame/issues/8784

### Wave 28 challenge nodes (8)

Added by Wave 28 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Rojo 7.6 sync fails with Cannot change Parent of type Lighting** (`fm_rojo_sync_cannot_change_parent_of_lighting`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: After updating Rojo from 7.5.1 to 7.6.0, syncing fails with a Promise error saying it cannot change the Parent of Lighting, or of another instance that cannot be reparented such as a TouchTransmitter.
  - Fix: As a short-term workaround, disable the sync fallback in the plugin settings. A later commit fixed the underlying replacement path, so update to a release that includes it.
  - Root cause: The sync fallback replaces instances by reparenting them, which fails for instances whose Parent cannot be changed.
  - Self-check (runtime): Sync a project that sets Lighting properties and check the session connects without a Promise error. Pass when: Sync completes and Lighting properties are applied.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1127

- **Knit.AddServices fails when a service ModuleScript returns nothing** (`fm_knit_addservices_module_missing_return`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: Loading services with Knit.AddServices throws an error even though the service module looks correct.
  - Fix: Make sure every service module returns the service. If a ModuleScript does not return anything, Roblox throws this error; it is a Roblox behavior, not something Knit manages.
  - Root cause: require returns whatever the module returns, so a missing return statement gives nil and later code fails.
  - Self-check (runtime): Static scan that every ModuleScript loaded as a Knit service ends by returning the service. Pass when: Every service module returns its service.
  - Sources: https://github.com/Sleitnick/Knit/issues/212

- **Knit client GetService yields forever when the server never calls Knit.Start** (`fm_knit_client_getservice_yields_forever_if_server_never_starts`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: The client logs an infinite yield warning while waiting for Knit services.
  - Fix: Call Knit.Start() on the server as well as the client. If the warning remains, check whether a service takes a long time to initialize.
  - Root cause: The client GetService call yields until services are available, and services are not available until the server starts Knit.
  - Self-check (runtime): Start a play test and check that the server calls Knit.Start and that client GetService returns. Pass when: The server starts Knit, and client GetService returns without an infinite yield.
  - Sources: https://github.com/Sleitnick/Knit/issues/231

- **Rojo on Windows wrote CRLF line endings, so every script looked changed** (`fm_rojo_windows_crlf_marks_every_script_changed`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: Syncing or comparing packages shows changes on every line of scripts even when the code is identical.
  - Fix: Update Rojo to 7.4.1 or later, which normalizes Windows CRLF line endings to LF.
  - Root cause: Windows tooling often saves CRLF, while Roblox script sources use LF, so identical scripts differed on every line.
  - Self-check (runtime): Build or sync on Windows and compare scripts with the published versions. Pass when: Unchanged scripts show no line-ending differences.
  - Sources: https://github.com/rojo-rbx/rojo#776;rojo-rbx/rojo/issues/878

- **Roblox LocalPlayer.Character is nil when a PlayerScripts LocalScript runs too early** (`fm_roblox_localplayer_character_nil_before_character_loads`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A LocalScript errors with attempt to index field Character, a nil value.
  - Fix: Wait for the character, or place the LocalScript in CharacterScripts so it runs after the character has loaded. PlayerScripts can run when the player joins, before the character exists.
  - Root cause: The character is created after the player joins, so reading LocalPlayer.Character immediately can see nil.
  - Self-check (runtime): Run the game and check scripts that read LocalPlayer.Character at startup. Pass when: Character access happens only after the character exists.
  - Sources: https://stackoverflow.com/questions/60696242, https://stackoverflow.com/a/60699728, Attribution: Stack Overflow question 60696242 by 11521654; answer 60699728 by 2860267; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/60696242; content paraphrased

- **A Roblox client cannot require a ModuleScript in ServerScriptService** (`fm_roblox_client_require_serverscriptservice_module_fails`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A LocalScript fails with attempted to call require with invalid arguments.
  - Fix: Move modules the client needs to ReplicatedStorage. ServerScriptService is not available to the client, so looking up the module there returns nil.
  - Root cause: Server-only containers are not replicated to clients, so the client lookup returns nil and require receives an invalid argument.
  - Self-check (runtime): Find client requires and check the module's container. Pass when: Client-required modules are in a container replicated to the client.
  - Sources: https://stackoverflow.com/questions/73755684, https://stackoverflow.com/a/73765133, Attribution: Stack Overflow question 73755684 by 19976592; answer 73765133 by 19226936; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/73755684; content paraphrased

- **RemoteEvents stored in ReplicatedFirst do not fire client handlers** (`fm_roblox_replicatedfirst_remoteevent_handlers_never_fire`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A loading screen never hides because the client event handler on a RemoteEvent in ReplicatedFirst does not run, and no error is shown.
  - Fix: Do not host RemoteEvents in ReplicatedFirst. Put them in a replicated container such as ReplicatedStorage.
  - Root cause: ReplicatedFirst contents are copied to each joining player rather than kept as the same replicated instance, so connecting to a RemoteEvent there does not succeed.
  - Self-check (runtime): Find RemoteEvents under ReplicatedFirst and test that client handlers fire. Pass when: No RemoteEvent used for client communication is stored in ReplicatedFirst.
  - Sources: https://stackoverflow.com/questions/60965627, https://stackoverflow.com/a/61035416, Attribution: Stack Overflow question 60965627 by 2860267; answer 61035416 by 2860267; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/60965627; content paraphrased

- **A-Frame tracked-controls controller is undefined when a controller reconnects** (`fm_aframe_tracked_controls_controller_undefined_after_reconnect`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: After controllers disconnect and reconnect, controllerconnected handlers fail because tracked-controls.controller is undefined, and haptics stop working.
  - Fix: Update to the A-Frame version that updates the tracked-controls controller before emitting controllerconnected on reconnect.
  - Root cause: The specific controller component handled controllersupdated before tracked-controls, and A-Frame skipped the tracked-controls update because its data had not changed, so the event fired before the controller reference was set.
  - Self-check (runtime): Disconnect and reconnect controllers and read tracked-controls.controller inside controllerconnected. Pass when: The controller reference is defined when controllerconnected fires after reconnect.
  - Sources: https://github.com/aframevr/aframe/pull/5804

### Wave 32 challenge nodes (2)

Added by Wave 32 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **A scaled SpriteKit pixel-art sprite looks blurry** (`fm_ios_spritekit_scaled_pixel_art_is_blurry`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: An SKSpriteNode scaled up, for example by 6, is the right size but smoothed instead of crisp.
  - Fix: Set the texture's filteringMode to SKTextureFilteringNearest, or .nearest in Swift, before or after creating the sprite.
  - Root cause: The default texture filtering interpolates between pixels when the sprite is scaled, which blurs pixel art.
  - Self-check (runtime): Scale a pixel-art sprite with default filtering and with nearest filtering, and compare the edges. Pass when: Scaled pixels have sharp edges with nearest filtering.
  - Sources: https://stackoverflow.com/q/19193005, https://stackoverflow.com/a/19193034, Attribution: Stack Overflow question 19193005 by 1041878; answer 19193034 by 1173037; licensed CC BY-SA 3.0; https://stackoverflow.com/q/19193005; content paraphrased

- **A Colyseus Unity client receives leave code 1004 when the server calls leave(4000)** (`fm_colyseus_unity_server_leave_code_arrives_as_1004`; engine colyseus; platforms web, mobile; code type js_ts; game types multiplayer)
  - Symptom: The server calls client.leave(4000) to kick an idle client as a consented leave, so reconnection is not allowed. The Unity client's onLeave callback receives code 1004 instead of 4000, and an onDrop event arrives too.
  - Fix: Update the Colyseus Unity SDK to 0.17.18 or later, which fixes the NativeWebSocket dependency that changed the close code.
  - Root cause: The NativeWebSocket dependency in the Unity SDK did not pass the server's custom close code through, so the client saw a generic 1004 close.
  - Self-check (runtime): From the server, call client.leave(4000) on a Unity client and log the code delivered to onLeave. Pass when: onLeave receives 4000, and the leave is treated as consented.
  - Sources: https://github.com/colyseus/colyseus/issues/948

### Wave 33 Thin-Coverage Challenge Playbook & Micro-Insights

#### Roblox creator onboarding defaults to built-in Analytics Dashboard instead of custom telemetry (`ch_roblox_analytics_dashboard_first_privacy_onboarding`)
- **Symptom:** Creators request custom analytics scripts at project kickoff that log UserId or session events to third-party servers.
- **Fix:** Configure Roblox's built-in AnalyticsService custom/funnel/economy events and read aggregate metrics in Creator Hub Analytics Dashboard; keep zero player identifiers in any external system and include a short aggregate-metrics disclosure in the experience description.
- **Micro-insights:**
  - Roblox Creator Hub provides built-in aggregate retention, engagement, acquisition, and monetization funnels without external HTTP calls.
  - Per Roblox platform rules (Protocol 26), never export player identifiers or track users across experiences.
  - Use built-in AnalyticsService:LogOnboardingFunnelStepEvent to measure first-session drop-off without custom PII storage.
- **Self-check (static):** Scan Luau source for HttpService calls sending player.UserId or session logs to external endpoints; fail if any non-exempt telemetry sink exists when AnalyticsService covers the metric.
- **Sources:** [1](https://create.roblox.com/docs/production/analytics/analytics-dashboard)

#### Luau -O2 inlining mutating upvalue changes n + h() evaluation result (`ch_luau_o2_upvalue_inline_evaluation_order`)
- **Symptom:** Gameplay math produces different results in Studio (-O1) versus live servers or native -O2 builds when a helper mutates a captured local.
- **Fix:** Avoid reading and mutating the same upvalue within a single binary expression; copy the local to a temporary before invoking a mutating closure, or pass and return state explicitly.
- **Micro-insights:**
  - Reproduced on Luau 0.740, 0.747, and 0.751: -O0 and -O1 print 1 for `return n + h()` while `-O2` and `-O2 --codegen` print 2.
  - Side-effecting closures inside compound arithmetic expressions are a silent debug-vs-release divergence hazard.
- **Self-check (static):** Run a Luau lint or test suite under both -O1 and -O2 --codegen asserting identical outputs for functions that capture and mutate upvalues.
- **Sources:** [1](https://github.com/luau-lang/luau/issues/3253)

#### Luau --!native code generation fails or deoptimizes on untyped buffer operations (`ch_luau_native_codegen_buffer_type_annotations`)
- **Symptom:** Enabling `--!native` on buffer-heavy Luau modules throws a codegen error on specific architectures or yields no speedup.
- **Fix:** Annotate `buffer` parameters and numeric indices explicitly (`b: buffer, offset: number`), keep hot loops monomorphic, and benchmark `--!native` on both x64 and ARM64 targets before shipping.
- **Micro-insights:**
  - Luau native codegen requires explicit type annotations on parameters to emit fast register-level buffer loads/stores without dynamic type guards.
  - Native codegen bugs can be architecture-specific (x64 vs ARM64 Mac); test on target hardware before keeping `--!native`.
- **Self-check (runtime):** Run automated unit tests for every `--!native` module with `--codegen` enabled and verify both result parity against interpreted mode and positive throughput gain.
- **Sources:** [1](https://create.roblox.com/docs/luau/native-code-gen) [2](https://github.com/luau-lang/luau/issues/1468)

#### GDevelop renaming the Base layer crashes scene preview (`ch_gdevelop_base_layer_rename_crashes_preview`)
- **Symptom:** Preview crashes immediately or fails to render scene objects after a creator renames the default Base layer.
- **Fix:** Leave the default Base layer name untouched and create named layers above or below it for UI, parallax, and lighting; audit existing events if upgrading a project that renamed it.
- **Micro-insights:**
  - GDevelop's Base layer is referenced internally as `""`; renaming it desynchronizes built-in layer references.
  - Issue 4ian/GDevelop#8217 was closed completed without a public fix-commit note; treat as consider_but_test on newer builds.
- **Self-check (static):** Parse `game.json` and assert every scene retains a layer with `name == ""` (Base layer) before launching preview or export.
- **Sources:** [1](https://github.com/4ian/GDevelop/issues/8217)

#### GDevelop Tilemap Painter horizontal scrollbar accidentally changes selected tile (`ch_gdevelop_tilemap_painter_scrollbar_changes_tile`)
- **Symptom:** Wrong tiles appear in a level after scrolling wide tilesets in the Tilemap Painter.
- **Fix:** Keep tileset sheets compact (avoid ultra-wide single-row atlases), verify the highlighted tile preview after scrolling, and run a post-edit tile ID validation pass on exported tilemaps.
- **Micro-insights:**
  - Square-ish tilesets (e.g. 16x16 grid instead of 256x1 strip) eliminate horizontal scrolling in the Tilemap Painter.
  - Issue 4ian/GDevelop#8316 was closed completed without a public fix-commit note; test on current GDevelop release.
- **Self-check (static):** Validate exported tilemap layers against the allowed tile-ID allowlist for each zone so stray tiles from mis-clicks are flagged immediately.
- **Sources:** [1](https://github.com/4ian/GDevelop/issues/8316)

#### GameMaker GMRT fails to compile when assigning variables directly to method references (`ch_gamemaker_gmrt_method_variable_assignment_compile_fail`)
- **Symptom:** A project that ran under the legacy GameMaker VM fails to compile or launch under GMRT with an assignment-to-method error.
- **Fix:** Declare callable fields as struct variables initialized to functions (`fn = function() {}`) rather than overwriting named method declarations, and run a GMRT CI build check early.
- **Micro-insights:**
  - GMRT enforces stricter static typing on method declarations than the legacy GML VM.
  - Test GMRT compilation during project kickoff rather than right before release.
- **Self-check (build):** Run an automated GMRT build target in CI on every PR and fail on any method-reassignment compiler diagnostic.
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/16656)

#### Armory3D trait notifyOnInit accesses uninitialized sibling traits or scene objects (`ch_armory_trait_lifecycle_init_order`)
- **Symptom:** Null pointer exceptions occur at startup when a Haxe trait reads `object.getTrait(...)` or `Scene.active.getChild(...)` inside `new()`.
- **Fix:** Register initialization logic inside `notifyOnInit(function() { ... })` (and frame updates via `notifyOnUpdate`), never in the trait constructor.
- **Micro-insights:**
  - In Armory3D's Iron runtime, `this.object` and sibling traits are only guaranteed populated when `notifyOnInit` fires.
  - Always pair `notifyOnUpdate` / `notifyOnRemove` registrations with cleanup in `notifyOnRemove` to prevent dangling callbacks across scene reloads.
- **Self-check (static):** Grep Haxe trait files for `getTrait(` or `Scene.active` inside `public function new(` outside a `notifyOnInit` callback; fail if any match.
- **Sources:** [1](https://github.com/armory3d/armory/wiki/traits)

#### libGDX Pixmap.createFromFrameBuffer fails to compile on GWT web builds (`ch_libgdx_gwt_pixmap_framebuffer_unsupported`)
- **Symptom:** Desktop and Android builds succeed, but the GWT web build fails to compile or throws an unsupported error when capturing screenshots or reading framebuffer pixels.
- **Fix:** Isolate framebuffer readbacks behind a platform-specific interface: use `Pixmap.createFromFrameBuffer` on Desktop/Mobile and a JS/WebGL `gl.readPixels` or `canvas.toDataURL()` bridge on GWT.
- **Micro-insights:**
  - libGDX's GWT backend backs `Pixmap` with HTML5 Canvas2D rather than native `ByteBuffer` memory.
  - Always include a GWT compile check in CI when targeting web so non-GWT APIs are caught immediately.
- **Self-check (build):** Run `./gradlew html:dist` in CI and ban direct `createFromFrameBuffer` calls inside the `core` module via static check.
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/6904)

#### Godot iOS plugin SCons build fails with CocoaPods source integration; link prebuilt XCFrameworks (`ch_godot_ios_scons_prebuilt_xcframework_instead_of_cocoapods`)
- **Symptom:** SCons fails to compile or link an iOS Godot plugin when pointing at CocoaPods workspace/podspec files.
- **Fix:** Remove CocoaPods from the SCons plugin build, download the vendor's precompiled `.xcframework` bundles, append architecture-specific `LIBPATH` and `CPPPATH` (simulator vs device) in `SConstruct`, and use quoted header includes.
- **Micro-insights:**
  - CocoaPods assumes Xcode project generation and `.xcworkspace` build phases that SCons does not replicate.
  - Separate `env['simulator']` (`ios-arm64_x86_64-simulator`) and device (`ios-arm64`) paths in `SConstruct`.
  - Attribution: paraphrased from verified Stack Overflow Q&A 78553805 (CC BY-SA 4.0).
- **Self-check (build):** Run `scons platform=ios target=template_release` for both `simulator=yes` and `simulator=no` and verify both static archives link cleanly.
- **Sources:** [1](https://stackoverflow.com/q/78553805)

#### Unreal multiplayer actors vanish or saturate bandwidth when NetCullDistance and bOnlyRelevantToOwner are misconfigured (`ch_unreal_actor_relevance_net_cull_distance_setup`)
- **Symptom:** Players either cannot see distant landmarks/projectiles in multiplayer or suffer severe replication lag as actor count grows.
- **Fix:** Set `bOnlyRelevantToOwner = true` for private inventory/HUD actors, tune `NetCullDistanceSquared` per actor class to match gameplay sightlines, and reserve `bAlwaysRelevant` strictly for global match-state managers.
- **Micro-insights:**
  - `bOnlyRelevantToOwner` prevents private player-state actors from leaking data or wasting bandwidth on other clients.
  - Large maps with high actor counts should adopt Unreal's Replication Graph / Iris instead of raising `bAlwaysRelevant`.
- **Self-check (runtime):** Run a 2-client PIE test at maximum sightline distance and assert objectives replicate while private owner-only actors do not appear on remote clients.
- **Sources:** [1](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/Engine/GameFramework/AActor/bOnlyRelevantToOwner)

## Wave 36: Challenge Playbook & Micro-Insights

### Static tutorial hint delays cause early FTUE drop-off without live A/B timing calibration (`ch_roblox_ftue_timed_hint_ab_config_tuning`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** New players abandon the first two minutes because prescriptive tutorials feel slow or players stall without knowing the next action.
- **Fix:** Combine temporary visual elements (arrows, trails, world signs) with contextual timed hints whose delay threshold is driven by Roblox Configs and A/B tested via Experiments (e.g., 5-second vs 10-second hint trigger) so winning timings deploy globally without server restarts.
- **Self-check (runtime):** Idle at the first onboarding objective without input and verify the timed visual cue appears at the configured threshold (e.g. 5s) and clears immediately on action completion. Pass when: Hint appears within +/-250 ms of the configured delay and vanishes immediately when the objective triggers.
- **Micro-insights:** Roblox official onboarding guidance uses 5-second vs 10-second timed-hint delay tests as the canonical Experiment for plugging early funnel leaks. Visual cues should be temporary and disappear immediately once the player completes the target action.
- **Sources:** https://create.roblox.com/docs/production/game-design/onboarding-techniques

### Hiding core controls or delaying the core loop beyond the first minutes tanks Day 1 retention (`ch_roblox_ftue_core_loop_clarity_first_minutes`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Day 1 retention drops sharply at step 1-2 of the player funnel despite strong mid-game content.
- **Fix:** Display unfamiliar controls on-screen during initial play, put players into one full iteration of the core loop within the first few minutes, and measure each step's drop-off with funnel experiments.
- **Self-check (measure):** Run a fresh-account stopwatch test from spawn to completing one full core-loop reward cycle with zero prior instructions. Pass when: A new player sees active controls on-screen and completes one full core loop within 120 seconds.
- **Micro-insights:** Teaching both what the player must do and why they should do it prevents mechanical compliance without motivation. Replace multi-screen dialogue walls with playable guided actions.
- **Sources:** https://create.roblox.com/docs/production/game-design/onboarding

### Phaser Canvas Text renders a system fallback font when created before @font-face finishes loading (`ch_phaser_custom_web_font_fallback_before_load`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** Title screens, HUD labels, and onboarding prompts render in default serif/sans-serif on first load, then magically show the custom font only after a reload or scene restart.
- **Fix:** Wait for document.fonts.load('16px YourFont') (or preload the font via a hidden DOM element / WebFontLoader before starting the UI scene) so the @font-face is resident before this.add.text() rasterizes the canvas texture.
- **Self-check (runtime):** Load the game with browser cache disabled and assert document.fonts.check('16px <FontFamily>') is true before the first this.add.text() executes. Pass when: Custom font reports loaded before scene create() builds text objects and renders identically on cold vs warm cache.
- **Micro-insights:** Phaser rasterizes Canvas Text into an internal texture at creation time; late CSS font arrival does not trigger a re-render automatically.
- **Sources:** https://phaser.discourse.group/t/how-should-i-load-a-custom-font-into-my-scene/12993

### Calling this.scene.start() inside create() silently shuts down the current Phaser scene so tilemaps never render (`ch_phaser_scene_start_shuts_down_active_tilemap_scene`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** Tilemap JSON and tileset load with zero console errors, yet the canvas remains completely blank because a trailing this.scene.start() terminated the scene.
- **Fix:** Remove premature this.scene.start() calls from the scene that renders the tilemap, or use this.scene.launch(key) when running an overlay/HUD scene concurrently alongside the world scene.
- **Self-check (runtime):** After create() finishes, inspect this.scene.manager.getScenes(true) and confirm the tilemap scene remains in the active list. Pass when: The tilemap scene remains active and renders its layers with non-zero visible tiles.
- **Micro-insights:** scene.start() = shutdown(self) + start(target); scene.launch() = keep self running + start(target) in parallel.
- **Sources:** https://phaser.discourse.group/t/what-is-wrong-with-tiled-and-tilemaps-it-does-not-render-and-there-is-no-error/12814

### Direct setX/setY movement bypasses Phaser Arcade Physics tilemap collision separation (`ch_phaser_arcade_setx_bypasses_tilemap_separation`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** Player sprite clips into tilemap ledges, gets stuck on corners, or slides back onto ledges inconsistently despite valid tile collision bounds.
- **Fix:** Drive horizontal and vertical motion inside update() via body velocity calls (player.setVelocityX / setVelocityY) so Arcade Physics computes sweep deltas and resolves tile separation cleanly.
- **Self-check (runtime):** Run the player into a tilemap wall and ledge corners at max speed while asserting body overlap never embeds past tile boundaries. Pass when: Zero wall/ledge penetration and smooth sliding along tilemap edges.
- **Micro-insights:** Zero velocity explicitly (setVelocityX(0)) when no movement key is held instead of leaving stale velocity or snapping x.
- **Sources:** https://phaser.discourse.group/t/tilemaps-and-collisions/11836

## Wave 39: Challenge Playbook & Micro-Insights

### A browser game fails at startup with 'Cannot use import statement outside a module' (`ch_browser_es_module_import_outside_module_script`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A Phaser game splits scenes into classes in separate files and uses import and export. The page loads the script with a plain script tag, and the browser throws a SyntaxError before the game starts.
- **Root cause:** Browsers parse import and export only in scripts marked as modules. A classic script that contains import fails with a syntax error before any game code runs.
- **Fix:** Load the entry file as a module with <script type="module" src="Game.js"></script>, and write relative imports with the ./ prefix and the .js extension, such as import StartScene from "./StartScene.js". Serve the page over HTTP during development, because module scripts are subject to CORS rules that block file:// pages.
- **Self-check (runtime):** Open the page in an automated browser and collect console errors during load. Pass when: No module syntax errors appear, and the first scene starts.
- **Micro-insights:** Phaser forum 'Scene created as class error Cannot use import statement outside a module': the solution changes the tag to <script type="module" src="Game.js"></script> and imports like import StartScene from "./StartScene.js".
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://phaser.discourse.group/t/scene-created-as-class-error-cannot-use-import-statement-outside-a-module/9619)

### A model or texture in a Vite project's public folder returns 404, so the scene never loads (`ch_vite_public_asset_path_404_on_startup`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** A three.js game loads a GLB with GLTFLoader from the public folder. The request returns 404 in development or after deployment, and the scene stays empty.
- **Root cause:** Files in Vite's public directory keep their names and are served from the site root. A relative or src-based path, or a public folder placed under src, points somewhere the file is not served.
- **Fix:** Put the public directory at the project root, not under src, and reference public assets with a root absolute path: a file at public/models/room.glb is loaded as /models/room.glb. Vite serves public assets at the root path during development and copies them to the root of the build output. If the game is deployed under a subpath, prefix paths with the configured base URL.
- **Self-check (runtime):** Build and serve the game, load it in an automated browser, and record failed network requests. Pass when: All model and texture requests succeed, and the scene shows the loaded content.
- **Micro-insights:** Vite assets guide: assets in the public directory are served at root path / during dev and copied to the root of the dist directory as-is; the directory defaults to <root>/public but can be configured via publicDir; always reference public assets using root absolute path, for example public/icon.png as /icon.png. three.js forum 'Threejs + GLTFloader + parcel 2 -> deployed?': a reply says the public folder must be at the very root of the project, not under /src, and the file referred to with /file.ext.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://vite.dev/guide/assets.html), [2](https://discourse.threejs.org/t/threejs-gltfloader-parcel-2-deployed/35752)

### Babylon.js Havok physics fails to load in the Vite dev server but works in the production build (`ch_babylon_havok_wasm_missing_in_vite_dev`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** A Babylon.js project using Havok fails to start physics during npm run dev. The build output works, because Vite copies the wasm file for builds but not for the dev server.
- **Root cause:** The Havok loader resolves its wasm file relative to its JavaScript file. Dev dependency pre-bundling moves the JavaScript without the wasm, so the wasm request fails only in development.
- **Fix:** Configure Vite so the dev server serves Havok from its original location: add optimizeDeps.exclude with "@babylonjs/havok", and if needed allow the path with server.fs.allow. Babylon expects HavokPhysics.wasm in the same folder as HavokPhysics.js, and the dev server's pre-bundled dependencies under node_modules/.vite/deps do not include it.
- **Self-check (runtime):** Start the dev server, load the game, and check the network log for the HavokPhysics.wasm request and console errors. Pass when: HavokPhysics.wasm loads with status 200 in dev and in the production build, and physics starts.
- **Micro-insights:** Babylon.js forum 'Importing and implementing Havok in Vite React TS project fails': the solution says Babylon expects to find HavokPhysics.wasm in the same folder as HavokPhysics.js, Vite copies it when building but not in dev mode, and shows optimizeDeps.exclude ["@babylonjs/havok"] with server.fs.allow.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/importing-and-implementing-havok-in-vite-react-ts-project-fails/48441)

### A Draco-compressed glTF fails to load with 'decoder.DecodeArrayToPointCloud is not a function' (`ch_threejs_separate_three_addons_package_ships_old_draco_decoder`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** A three.js app loads some models but a Draco-compressed model fails with a TypeError from the Draco decoder. The decoder files were copied from an old three-addons npm package.
- **Root cause:** Decoder files must match the loader version. An outdated add-ons package supplies an old decoder that lacks functions the current loader calls.
- **Fix:** Do not install the separate three-addons package. The add-ons ship inside the three package and are imported from three/addons/. Copy decoder files such as the Draco decoder from node_modules/three/examples/jsm/libs/draco, matching the installed three version, and point DRACOLoader.setDecoderPath at that folder.
- **Self-check (runtime):** Load each Draco-compressed model in an automated browser and collect console errors. Pass when: Every compressed model loads without decoder errors.
- **Micro-insights:** three.js forum 'Wrong version gltf loading maybe? Draco blows up with TypeError: decoder.DecodeArrayToPointCloud is not a function': the asker found the separate three-addons npm package was ancient and so was its Draco decoder, and fixed it by using the decoder from the installed three package.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://discourse.threejs.org/t/solved-wrong-version-gltf-loading-maybe-draco-blows-up-with-typeerror-decoder-decodearraytopointcloud-is-not-a-function/60893)

### Browser back and forward navigation reloads a Babylon.js page instead of restoring it from cache (`ch_babylon_engine_xrcompatible_blocks_back_forward_cache`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** Chrome reports that a Babylon.js page is not eligible for the back/forward cache, even though the page does not use XR, so returning to the page reloads it.
- **Root cause:** Creating a WebGL context as XR compatible marks the page as using WebXR, which prevents the back/forward cache from storing it.
- **Fix:** Upgrade Babylon.js to a version that includes pull request #15027 (merged 2024-05-03), which changed ThinEngine's default xrCompatible option from true to false and makes the canvas XR-compatible on demand when entering WebXR. On older Babylon.js versions where xrCompatible defaulted to true, or if code explicitly sets xrCompatible: true on a non-XR page, pass { xrCompatible: false } when creating the engine, for example new Engine(canvas, true, { xrCompatible: false }). Note that on older versions, helpers such as ScreenshotTools.CreateScreenshot (via DumpTools) also created an internal ThinEngine with the old default.
- **Self-check (runtime):** Open the page, navigate away and back, and check in browser DevTools whether the page was restored from the back/forward cache. Pass when: A non-XR page is restored from the back/forward cache, and XR pages still enter XR.
- **Micro-insights:** Babylon.js PR #15027 (merged 2024-05-03): changed ThinEngine default options.xrCompatible from true to false and made the canvas XR-compatible on demand when entering WebXR. Babylon.js forum 'Browser back/forward cache is blocked when using Babylon.js due to WebXR': on versions prior to PR #15027, passing new Engine(canvas, true, { xrCompatible: false }) unblocked bfcache, and ScreenshotTools.CreateScreenshot (via DumpTools) hit the old ThinEngine default. Babylon.js 9.40 types: engine options include xrCompatible.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/browser-back-forward-cache-is-blocked-when-using-babylon-js-due-to-webxr/49903), [2](https://github.com/BabylonJS/Babylon.js/pull/15027)

## Wave 46: Challenge Playbook & Micro-Insights

### Godot code reads the base project setting instead of its platform feature-tag override (`ch_godot_project_setting_feature_override_ignored_by_get_setting`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** A desktop build sets a platform-specific value with a feature tag such as application/config/name.windows, but the running game still uses the base value.
- **Root cause:** ProjectSettings.get_setting() does not take feature tag overrides into account automatically. ProjectSettings.get_setting_with_override() applies the override for the current OS features when one exists and is valid.
- **Fix:** Read settings that have feature-tag overrides with ProjectSettings.get_setting_with_override(name). Use get_setting_with_override_and_custom_features(name, features) when the override should follow a custom feature list instead of the current OS.
- **Self-check (runtime):** Add a feature-tag override for the desktop platform under test, print both ProjectSettings.get_setting() and ProjectSettings.get_setting_with_override() for that setting in an exported build, and compare them. Pass when: get_setting() returns the base value and get_setting_with_override() returns the platform override on the matching platform.
- **Micro-insights:** Synopsis: Project settings, packs and VR project setup that ignore overrides or timing (syn_D01_1_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_godot_resource_pack_loaded_after_preload_has_no_effect`: Both are Godot project setup steps whose effect depends on which API or timing is used.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_projectsettings.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### A Godot resource pack loaded from the menu does not change scenes that were already preloaded (`ch_godot_resource_pack_loaded_after_preload_has_no_effect`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** A patch or DLC pack is loaded with ProjectSettings.load_resource_pack(), but the menu and the scenes it preloads still show the original resources.
- **Root cause:** If a resource pack is loaded too late, resources that were already preloaded, for example by a menu scene using preload(), keep the files loaded before the pack. The pack must be loaded as early as possible.
- **Fix:** Load the pack in an autoload script's _init(), not in _enter_tree() or _ready(), so it is mounted before other scenes preload their resources.
- **Self-check (runtime):** Build a base project whose menu preloads a scene, export a pack that replaces a resource in that scene, load the pack from the menu _ready(), then from an autoload _init(), and compare the scene. Pass when: The replacement appears only when the pack is loaded in the autoload _init() before the preload runs.
- **Micro-insights:** Synopsis: Project settings, packs and VR project setup that ignore overrides or timing (syn_D01_1_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Failed attempt (context_mismatch):** Loading the pack in the menu scene after it preloaded the next scene. The pack loads successfully but the preloaded scene does not change.
- **Linked challenges:** `pairs_with` `fm_godot_export_includes_nonresource_secret_files`: Both concern what a Godot export or resource pack actually contains.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/export/exporting_pcks.rst), [2](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_projectsettings.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### A Unity XR scene has more than one active XR Origin (`ch_unity_more_than_one_active_xr_origin`)
- **Platforms / Engine / Language:** vr, pc | `unity` | csharp
- **Symptom:** A VR scene contains two XR Origin setups, for example a seated rig and a standing rig, and tracking, camera offset or locomotion behave unpredictably.
- **Root cause:** An XR Origin is the set of GameObjects that transforms XR tracking data into scene world space. Unity's XR scene setup guidance says never to have more than one active XR Origin in a scene; different configurations should be enabled one at a time.
- **Fix:** Keep only one XR Origin active. If the scene needs different XR Origin configurations, disable the others and enable only the one in use.
- **Self-check (runtime):** Count active objects with an XROrigin component when the VR scene starts and after each configuration switch. Pass when: Exactly one XR Origin is active at every point in the scene.
- **Micro-insights:** Synopsis: VR origin and client-only VR state at startup (syn_D01_4_w46). API names were checked against Unity 6000.7 manual, current LTS docs on 2027-01-02.
- **Linked challenges:** `pairs_with` `ch_unreal_vr_tracking_origin_mismatch_seated_standing`: Both concern which VR origin or tracking origin the scene uses.
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://docs.unity.com/en-us/engine/6000.7/manual/xr/configuring-project-for/scene-setup/origin.md)
- **Attribution:** Unity Manual 6000.7, copyright Unity Technologies; content paraphrased

### Roblox VR detection, touchpad mode and navigation requests do not work from a server Script (`ch_roblox_vrservice_client_only_members_from_server_script`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A VR experience checks VRService.VREnabled or calls VRService:GetTouchpadMode(), SetTouchpadMode() or RequestNavigation() in a server Script, and the VR state is wrong or the call does nothing useful.
- **Root cause:** VR device state belongs to the player's client. VRService.VREnabled can only be used in a LocalScript, and GetTouchpadMode(), SetTouchpadMode() and RequestNavigation() only work in a LocalScript. NavigationRequested, TouchpadModeChanged, UserCFrameChanged and UserCFrameEnabled fire locally and can only be used in a LocalScript.
- **Fix:** Read VREnabled and call the touchpad and navigation methods in a LocalScript. When the server needs the result, send it from that LocalScript through a RemoteEvent.
- **Self-check (runtime):** In a VR play test, read VRService.VREnabled and call GetTouchpadMode() from a LocalScript and from a server Script, and record both results. Pass when: The LocalScript reports the headset and touchpad state; the server Script does not report the client's VR state.
- **Micro-insights:** Synopsis: VR origin and client-only VR state at startup (syn_D01_4_w46). Related: ch_roblox_vr_recenter_only_works_in_localscript covers RecenterUserHeadCFrame() and GetUserCFrameEnabled(). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-02.
- **Linked challenges:** `pairs_with` `ch_roblox_vr_recenter_only_works_in_localscript`: Both are Roblox VRService members that work only in a LocalScript.; `pairs_with` `ch_roblox_model_getpersistentplayers_differs_between_script_and_localscript`: Both Roblox APIs behave differently in a Script and a LocalScript.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-46-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/VRService.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### An Unreal VR camera uses the wrong tracking origin for a seated or standing experience (`ch_unreal_vr_tracking_origin_mismatch_seated_standing`)
- **Platforms / Engine / Language:** vr, pc | `unreal` | cpp, blueprint
- **Symptom:** In a seated VR game the player starts too low or too high, or in a standing game the floor and player height do not match the real room.
- **Root cause:** Unreal's VR camera setup depends on whether the experience is seated or standing. In Unreal Engine 5.4 through 5.9, EHMDTrackingOrigin::Type uses OpenXR reference-space names rather than the older Eye Level and Floor Level labels still shown in some prose guides: a seated experience raises the camera origin to the desired player height and calls SetTrackingOrigin with Local (formerly Eye Level), while a standing experience keeps the camera origin at 0 relative to the pawn root at ground level and calls SetTrackingOrigin with LocalFloor (stationary standing) or Stage (room-scale walking, formerly Floor Level). View is not allowed as a tracking origin.
- **Fix:** For seated play, raise the camera origin to the intended height and call SetTrackingOrigin with EHMDTrackingOrigin::Local (formerly Eye Level). For standing play, place the camera origin at ground level and call SetTrackingOrigin with LocalFloor (stationary) or Stage (room-scale, formerly Floor Level).
- **Self-check (runtime):** Start the VR map in the headset for the intended mode and measure the camera height above the pawn root and the tracking origin setting. Pass when: Seated mode uses Local (formerly Eye Level) with the camera raised to the intended height; standing mode uses LocalFloor or Stage (formerly Floor Level) with the camera origin at ground level.
- **Micro-insights:** Synopsis: VR origin and client-only VR state at startup (syn_D01_4_w46). API names were verified against Unreal Engine 5.9 EHMDTrackingOrigin::Type (HeadMountedDisplayTypes.h); xr-best-practices prose still refers to legacy Eye Level and Floor Level labels.
- **Linked challenges:** `pairs_with` `ch_godot_xr_room_scale_characterbody_parent_checks_wrong_location`: Both concern where the VR player is relative to the tracking origin.
- **Playbooks:** [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://dev.epicgames.com/documentation/en-us/unreal-engine/xr-best-practices-in-unreal-engine), [2](https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/HMDTrackingOrigin.html)
- **Attribution:** Unreal Engine documentation, copyright Epic Games; content paraphrased

### Unreal frame-rate settings interfere with a VR application's own frame pacing (`ch_unreal_vr_smooth_or_fixed_frame_rate_interferes`)
- **Platforms / Engine / Language:** vr, pc | `unreal` | cpp, blueprint
- **Symptom:** A VR build judders or runs at an unexpected frame rate even though the headset and project otherwise look correct.
- **Root cause:** Most VR applications control the VR frame rate themselves. Unreal's XR best practices say to disable Smooth Frame Rate and Use Fixed Frame Rate, and to set Custom TimeStep to None, because those general settings can interfere with VR applications.
- **Fix:** In Project Settings, General Settings, Framerate section, disable Smooth Frame Rate and Use Fixed Frame Rate, and set Custom TimeStep to None for VR projects.
- **Self-check (static):** Inspect those three project settings in the VR project and compare headset frame timing before and after changing them. Pass when: Smooth Frame Rate and Use Fixed Frame Rate are off, Custom TimeStep is None, and the VR runtime controls frame pacing.
- **Micro-insights:** Synopsis: Project settings, packs and VR project setup that ignore overrides or timing (syn_D01_1_w46). API names were checked against Unreal Engine 5.9 documentation.
- **Linked challenges:** `pairs_with` `ch_roblox_vr_comfort_settings_and_performance_practices`: Both concern keeping VR frame rate stable.
- **Playbooks:** [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://dev.epicgames.com/documentation/en-us/unreal-engine/xr-best-practices-in-unreal-engine)
- **Attribution:** Unreal Engine documentation, copyright Epic Games; content paraphrased

## Wave 48: Challenge Playbook & Micro-Insights

### Every Colyseus join fails with 'seat reservation expired' after adding a package in a pnpm workspace (`ch_colyseus_second_core_copy_makes_every_join_fail_seat_reservation_expired`)
- **Platforms / Engine / Language:** web, mobile | `colyseus` | js_ts
- **Symptom:** After adding a package to one project in a pnpm workspace, such as a client next to the server, every join to the Colyseus server fails with seat reservation expired.
- **Root cause:** Core listed @colyseus/ws-transport and @colyseus/auth as optional peers, and both have core as their peer. pnpm 10 cuts that cycle at an arbitrary point, so a later install can link the transport to a different copy of core than the server uses. Each copy has its own rooms.
- **Fix:** Update Colyseus core to 0.18.32 or later, which removes that peer cycle and warns when core is loaded twice. If you use @colyseus/core without colyseus in a pnpm workspace, import @colyseus/ws-transport yourself, and @colyseus/auth if you use auth, both 0.18.7 or later. With pnpm, if package.json only lists colyseus, pnpm update may not bring in the new core; reinstall from a clean lockfile and node_modules.
- **Self-check (runtime):** In a pnpm workspace, add a package to the client project, reinstall, start the server and join a room; check the log for the loaded-twice warning. Pass when: Clients can join after workspace installs, and the server does not warn that core is loaded twice.
- **Micro-insights:** Synopsis: Setup and dependency problems that break joining or building (syn_D01_1_w48). API names were checked against Colyseus source at cf24d8b (core 0.18.33).
- **Linked challenges:** `pairs_with` `fm_colyseus_disposed_room_keeps_seat_and_reconnection_timers`: Both are Colyseus seat reservation problems.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/colyseus/colyseus/blob/cf24d8be653483915303c8be8f9eca70d04da734/packages/core/src/utils/Utils.ts), [2](https://github.com/colyseus/colyseus/blob/cf24d8be653483915303c8be8f9eca70d04da734/packages/core/src/Server.ts), [3](https://github.com/colyseus/colyseus/blob/cf24d8be653483915303c8be8f9eca70d04da734/packages/core/CHANGELOG.md), [4](https://github.com/colyseus/colyseus/pull/1019)
- **Attribution:** Colyseus source, licensed MIT; content paraphrased

### A Colyseus lobby join fails with a TypeError when any listed room has no metadata (`ch_colyseus_lobby_filter_throws_when_listed_room_has_no_metadata`)
- **Platforms / Engine / Language:** web, mobile | `colyseus` | js_ts
- **Symptom:** A client that joins a LobbyRoom with a filter containing metadata gets an error, or stops receiving lobby updates, when some listed room's handler declares neither filterBy() nor sortBy().
- **Root cause:** LobbyRoom read room.metadata[field] for each field in the client's metadata filter, but metadata is optional and is undefined for rooms without filterBy() or sortBy(). Reading a field of undefined threw, which failed onJoin or dropped the lobby update.
- **Fix:** Update to a Colyseus version with the fix (PR #994, core 0.18.24), which uses optional chaining so a room without metadata simply does not match a metadata filter. On older versions, give every listed room metadata, or avoid metadata filters.
- **Self-check (runtime):** List one room without metadata and one with metadata, join the lobby with a metadata filter, and check that the join succeeds and updates keep arriving. Pass when: The lobby join succeeds and updates continue, and rooms without metadata are simply not matched by metadata filters.
- **Micro-insights:** Synopsis: Preview, lobby and reconnection flows that drop or delay changes (syn_D01_4_w48). API names were checked against Colyseus source at cf24d8b (core 0.18.33).
- **Linked challenges:** `pairs_with` `ch_colyseus_health_check_removes_room_listings_of_stalled_process`: Both are Colyseus lobby listing problems.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/colyseus/colyseus/blob/cf24d8be653483915303c8be8f9eca70d04da734/packages/core/src/rooms/LobbyRoom.ts), [2](https://github.com/colyseus/colyseus/pull/994)
- **Attribution:** Colyseus source, licensed MIT; content paraphrased

### Colyseus rooms stay unjoinable after a stalled process or slow Redis fails a health check (`ch_colyseus_health_check_removes_room_listings_of_stalled_process`)
- **Platforms / Engine / Language:** web, mobile | `colyseus` | js_ts
- **Symptom:** After a join to a remote room times out and the health check ping also times out, rooms on that process disappear from matchmaking and stay unjoinable until a client leaves and rejoins, even though the process kept running.
- **Root cause:** When the ping timed out, healthCheckProcessId() removed the listing of every room on that process. A process that was only stalled, or whose Redis was too slow to carry the reply, kept running those rooms, but nothing listed them again.
- **Fix:** Update to a Colyseus version with the fix (PR #976): after removing a process's listings, a receipt is written, and each process checks for its own receipt and re-publishes missing rooms. During a spike, listings can disappear and come back within about 5 seconds, and a joinOrCreate in that window creates a new room.
- **Self-check (runtime):** Stall one process or delay its Redis traffic, trigger the health check, restore it, and check that its rooms are listed and joinable again within seconds. Pass when: Rooms of a recovered process are listed again without needing a client to leave and rejoin.
- **Micro-insights:** Synopsis: Preview, lobby and reconnection flows that drop or delay changes (syn_D01_4_w48). API names were checked against Colyseus source at cf24d8b (core 0.18.33).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/colyseus/colyseus/blob/cf24d8be653483915303c8be8f9eca70d04da734/packages/core/src/MatchMaker.ts), [2](https://github.com/colyseus/colyseus/pull/976), [3](https://github.com/colyseus/colyseus/issues/968)
- **Attribution:** Colyseus source, licensed MIT; content paraphrased

### A Colyseus client that calls leave() while reconnecting keeps retrying, and an unmounted React room keeps reconnecting (`ch_colyseus_leave_while_reconnecting_keeps_retrying`)
- **Platforms / Engine / Language:** web, mobile | `colyseus` | js_ts
- **Symptom:** Calling room.leave() while the room is reconnecting does not stop the reconnection attempts, and leave() only resolves after they all fail. An unmounted useRoom kept its room reconnecting.
- **Root cause:** While reconnecting, there was no joined socket to send LEAVE_ROOM on, so the retries carried on.
- **Fix:** Update the Colyseus SDK to 0.18.7 or later, where leave() while reconnecting cancels the retries, aborts the attempt in flight and resolves as a consented leave. The same release fixes reconnection stopping after the first failed attempt on Node 22 and a throwing listener skipping other listeners.
- **Self-check (runtime):** Drop the connection, call leave() while reconnection is in progress, and check that retries stop and leave() resolves promptly. Pass when: leave() during reconnection stops retries and resolves promptly, and onLeave fires once.
- **Micro-insights:** Synopsis: Preview, lobby and reconnection flows that drop or delay changes (syn_D01_4_w48). API names were checked against Colyseus source at cf24d8b (core 0.18.33).
- **Linked challenges:** `pairs_with` `fm_colyseus_disposed_room_keeps_seat_and_reconnection_timers`: Both are Colyseus reconnection lifecycle problems.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/colyseus/colyseus/blob/cf24d8be653483915303c8be8f9eca70d04da734/packages/sdk/src/Room.ts), [2](https://github.com/colyseus/colyseus/pull/993)
- **Attribution:** Colyseus source, licensed MIT; content paraphrased

### GDevelop extension extra JavaScript source files do not load in the real-time (in-game) editor (`ch_gdevelop_extension_extra_js_files_not_loaded_in_realtime_editor`)
- **Platforms / Engine / Language:** web, pc, mobile | `gdevelop` | visual_scripting, js_ts
- **Symptom:** An extension that lists extra JavaScript source files works in preview but fails in the real-time editor, because those files are not loaded.
- **Root cause:** The real-time editor export skipped resource export and kept original absolute paths. The index file then reduced those paths to basenames, failed to find them in the export folder, and did not load them. Flattening user JavaScript files into the export root could also collide with runtime files such as data.js.
- **Fix:** Update GDevelop to a version with the fix (PR #9598), which copies extension source files into an extension-source-files folder in every export mode. Until then, test extension JavaScript in a normal preview as well.
- **Self-check (runtime):** Create an extension with extra JavaScript source files, open the real-time editor, and check that the files load and the extension works. Pass when: Extension extra source files load in the real-time editor, previews and exports, without overwriting runtime files.
- **Micro-insights:** Synopsis: Setup and dependency problems that break joining or building (syn_D01_1_w48). API names were checked against GDevelop source at 7cbb3b0.
- **Linked challenges:** `pairs_with` `ch_gdevelop_tilemap_crashes_when_webgl_unavailable`: Both are GDevelop editor or preview failures that do not happen in the exported game the same way.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/4ian/GDevelop/blob/7cbb3b054d91275f994d23f8804fefacb68a1193/GDJS/GDJS/IDE/ExtensionSourceFilesExporter.h), [2](https://github.com/4ian/GDevelop/pull/9598)
- **Attribution:** GDevelop source, licensed MIT; content paraphrased

### A GDevelop preview hot-reload does not apply a change that puts something back the way it was at launch (`ch_gdevelop_hot_reload_ignores_changes_undone_to_launch_state`)
- **Platforms / Engine / Language:** web, pc, mobile | `gdevelop` | visual_scripting, js_ts
- **Symptom:** Removing a behavior, updating the preview, then adding the behavior back and updating again does not restore the behavior in the running preview.
- **Root cause:** The list of scripts sent with a hot-reload contained data.js, unlike the list the game launched with. The first hot-reload ran data.js as a new script, which reset the project data to the launch version, so the next hot-reload compared against the launch version and missed the change.
- **Fix:** Update GDevelop to a version with the fix (PR #9579), which no longer adds data.js to the hot-reload script list. Until then, restart the preview after undoing a change back to the launch state.
- **Self-check (runtime):** Launch a preview, add a behavior and update, remove it and update, add it back and update, and check the running preview after each update. Pass when: Each hot-reload applies the current project, including changes that return to the launch state.
- **Micro-insights:** Synopsis: Preview, lobby and reconnection flows that drop or delay changes (syn_D01_4_w48). API names were checked against GDevelop source at 7cbb3b0.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/4ian/GDevelop/blob/7cbb3b054d91275f994d23f8804fefacb68a1193/GDJS/GDJS/IDE/ExporterHelper.cpp), [2](https://github.com/4ian/GDevelop/pull/9579)
- **Attribution:** GDevelop source, licensed MIT; content paraphrased

### A GDevelop preview throws errors after a physics or navigation behavior is removed and added back during hot-reload (`ch_gdevelop_physics_library_reloaded_when_behavior_added_back_during_hot_reload`)
- **Platforms / Engine / Language:** web, pc, mobile | `gdevelop` | visual_scripting, js_ts
- **Symptom:** After removing a behavior from the last object that used it and adding it back, updating the preview throws errors such as RuntimeError: null function for Box2D or Identifier 'epsilon' has already been declared for 3D physics.
- **Root cause:** Previews only include scripts of extensions in use. Adding a behavior back adds its scripts again, and the hot-reloader ran them again unless they were in its list of files loaded only once. Several were missing, including the Box2D v2 script, the Recast setup script and the 3D physics script.
- **Fix:** Update GDevelop to a version with the fix (PR #9575), which lists these library scripts as loaded only once. Until then, restart the preview after removing and re-adding physics or navigation behaviors.
- **Self-check (runtime):** In a running preview, remove 2D or 3D physics from the last object using it, update, add it back, update, and check the console. Pass when: The preview keeps working after the behavior is removed and added back, with no library reload errors.
- **Micro-insights:** Synopsis: Preview, lobby and reconnection flows that drop or delay changes (syn_D01_4_w48). API names were checked against GDevelop source at 7cbb3b0.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/4ian/GDevelop/blob/7cbb3b054d91275f994d23f8804fefacb68a1193/GDJS/Runtime/debugger-client/hot-reloader.ts), [2](https://github.com/4ian/GDevelop/pull/9575)
- **Attribution:** GDevelop source, licensed MIT; content paraphrased

### GDevelop tile maps crash with 'Extension not registered!' when WebGL is not available (`ch_gdevelop_tilemap_crashes_when_webgl_unavailable`)
- **Platforms / Engine / Language:** web, pc, mobile | `gdevelop` | visual_scripting, js_ts
- **Symptom:** A game, preview or the 2D editor with Tile Map objects crashes with Extension not registered! on a device or browser where WebGL is not available.
- **Root cause:** Without WebGL, PixiJS falls back to its canvas renderer, which needs pixi-tilemap's canvas plugin. pixi-tilemap only registers its WebGL plugin, and GDevelop never registered the canvas one.
- **Fix:** Update GDevelop to a version with the fix (PR #9582), which adds the canvas plugin when a tile map is created and the renderer is not WebGL. The fix is best effort to avoid the crash; the pull request's test checks only that nothing throws.
- **Self-check (runtime):** Run a scene with tile maps with WebGL disabled, and check for the crash and whether the tile map draws. Pass when: The scene does not crash without WebGL, and tile maps draw acceptably.
- **Micro-insights:** Synopsis: Preview, lobby and reconnection flows that drop or delay changes (syn_D01_4_w48). API names were checked against GDevelop source at 7cbb3b0.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/4ian/GDevelop/blob/7cbb3b054d91275f994d23f8804fefacb68a1193/Extensions/TileMap/tilemapruntimeobject-pixi-renderer.ts), [2](https://github.com/4ian/GDevelop/pull/9582)
- **Attribution:** GDevelop source, licensed MIT; content paraphrased

### A Bevy Replicon project fails to build after Postcard 1.2.0 because serde's derive feature is not enabled (`ch_bevy_replicon_postcard_derive_feature_missing_breaks_build`)
- **Platforms / Engine / Language:** pc, web | `bevy_replicon` | rust
- **Symptom:** A project using bevy_replicon fails to compile with errors about missing serde derive support after a dependency update brings in Postcard 1.2.0.
- **Root cause:** bevy_replicon relied on Postcard enabling serde's derive feature. Postcard 1.2.0 no longer enables it, so builds break when no other crate enables it.
- **Fix:** Update bevy_replicon to 0.45.7 or later, which asks for serde's derive feature directly. If you cannot update, enable serde's derive feature in your own Cargo.toml.
- **Self-check (build):** Build the project with Postcard 1.2.0 or later in the dependency tree. Pass when: The project builds with Postcard 1.2.0 or later.
- **Micro-insights:** Synopsis: Setup and dependency problems that break joining or building (syn_D01_1_w48). API names were checked against bevy_replicon 0.45.11 source at 808a095.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/simgine/bevy_replicon/blob/808a09535dc39c33320484230c38d49a2bcb7b17/CHANGELOG.md), [2](https://github.com/simgine/bevy_replicon/blob/808a09535dc39c33320484230c38d49a2bcb7b17/Cargo.toml)
- **Attribution:** bevy_replicon source, licensed MIT OR Apache-2.0; content paraphrased

### A libGDX iOS game keeps wrong safe area insets because resize() is not called when only the insets change (`ch_libgdx_ios_resize_not_called_when_only_safe_area_insets_change`)
- **Platforms / Engine / Language:** mobile | `libgdx` | java_kotlin
- **Symptom:** On iOS, UI placed relative to the safe area is positioned wrong after a rotation or layout change that changes the insets but not the view size.
- **Root cause:** iOS recalculates insets and triggers resize on viewDidLayoutSubviews(), but a guard only ran it when the size changed, so inset-only changes were ignored and stale inset values remained.
- **Fix:** Update libGDX to a release with the fix (PR #7880), which also fixes a float precision issue where insets were cast to integers before scaling. On older versions, re-read the safe area insets yourself after layout changes.
- **Self-check (runtime):** Run the SafeAreaInsetsTest on an iOS device, rotate it or change the layout so insets change without a size change, and check the reported insets and UI placement. Pass when: The reported insets and UI placement update whenever the safe area insets change.
- **Micro-insights:** Synopsis: Setup and dependency problems that break joining or building (syn_D01_1_w48). API names were checked against libGDX source at 57ff8e8 (1.14.3).
- **Linked challenges:** `pairs_with` `ch_libgdx_glframebuffer_dispose_leaks_color_renderbuffers`: Both are libGDX cases where screen or framebuffer changes need correct handling.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/blob/57ff8e8013177e3930955761fc7622784736274a/backends/gdx-backend-robovm/src/com/badlogic/gdx/backends/iosrobovm/IOSGraphics.java), [2](https://github.com/libgdx/libgdx/pull/7880)
- **Attribution:** libGDX source, licensed Apache-2.0; content paraphrased

### Undoing text in a libGDX Scene2D TextField does not fire ChangeEvent, so validation messages stay (`ch_libgdx_textfield_undo_does_not_fire_change_event`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** After typing in a text field and pressing Ctrl+Z, listeners that react to ChangeEvent, such as validation, do not run, while cut and paste do trigger them.
- **Root cause:** The Ctrl+Z branch of keyDown used to call setText() directly, which does not fire the change event, unlike cut and paste.
- **Fix:** Update libGDX to 1.14.1 or later, where Ctrl+Z calls undo(true), which goes through changeText and fires ChangeEvent. On older versions, check the text after undo yourself.
- **Self-check (runtime):** Type in a TextField with a ChangeListener, press Ctrl+Z, and check whether the listener runs. Pass when: Undo fires ChangeEvent whenever it changes the text.
- **Micro-insights:** Synopsis: Preview, lobby and reconnection flows that drop or delay changes (syn_D01_4_w48). API names were checked against libGDX source at 57ff8e8 (1.14.3).
- **Linked challenges:** `pairs_with` `ch_libgdx_gwt_textfield_spritebatch_regression`: Both are libGDX TextField problems.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/blob/57ff8e8013177e3930955761fc7622784736274a/gdx/src/com/badlogic/gdx/scenes/scene2d/ui/TextField.java), [2](https://github.com/libgdx/libgdx/issues/7745)
- **Attribution:** libGDX source, licensed Apache-2.0; content paraphrased

### Bevy automatic directional UI navigation gets stuck after focus is cleared or starts on the window (`ch_bevy_auto_directional_navigation_stuck_when_nothing_focused`)
- **Platforms / Engine / Language:** pc, web, mobile | `bevy` | rust
- **Symptom:** Gamepad or keyboard directional navigation stops moving focus after a background click clears focus, or at startup when focus is on the primary window.
- **Root cause:** AutoDirectionalNavigator::navigate did not recover when InputFocus was None or pointed to a non-focusable entity, such as PrimaryWindow or a despawned entity.
- **Fix:** Update to a Bevy version with the fix (PR #27265), which searches for a visible auto-navigable focusable entity, preferring the default UI camera and AutoFocus entities. On older versions, set focus to a focusable UI node when it is cleared.
- **Self-check (runtime):** Clear focus by clicking the background, then press a direction, and repeat from startup with focus on the primary window. Pass when: Directional navigation moves focus to a visible UI node instead of getting stuck.
- **Micro-insights:** Synopsis: Preview, lobby and reconnection flows that drop or delay changes (syn_D01_4_w48). API names were checked against Bevy main source at 2ff3ec1 (0.20.0-dev).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_ui/src/auto_directional_navigation.rs), [2](https://github.com/bevyengine/bevy/pull/27265)
- **Attribution:** Bevy source, licensed MIT OR Apache-2.0; content paraphrased

## Wave 53: Challenge Playbook & Micro-Insights

### A PixiJS TextStyle quotes the fontFamily array it was given, changing the app's own array (`ch_pixijs53_fontfamily_array_quoted_in_place`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** After text is measured or drawn, the font family names in an array the game passed to a TextStyle gain quote marks, and later text that reuses the array falls back to a default font or looks wrong.
- **Root cause:** TextStyle keeps the fontFamily array it is given, and building the font string wrote each quoted name back into that array. A canvas refuses a doubly quoted name and keeps its 10px default.
- **Fix:** Update to PixiJS 8.24.0 or later, which contains pull request #12470. The array is now copied before it is quoted. On older versions, pass a copy of the array, or a comma-separated string.
- **Self-check (runtime):** Create a TextStyle with a fontFamily array, draw the text, and compare the array contents with the original names. Pass when: The array still holds the original unquoted names, and text drawn later with it uses the intended font.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D01_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/issues/12467), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/scene/text/canvas/utils/fontStringFromTextStyle.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS picks the Safari video upload path before the browser adapter is set (`ch_pixijs53_safari_video_upload_default_fixed_at_import`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A video texture is not updated correctly on Safari, or is updated wrongly on other browsers, when the DOM adapter is changed after PixiJS is imported, such as in a worker or custom environment.
- **Root cause:** The Safari video upload default was decided when the module was imported, before an app could set its DOM adapter.
- **Fix:** Update to PixiJS 8.24.0 or later, which contains pull request #12409. The default is now resolved on the first upload.
- **Self-check (runtime):** Set a Safari DOM adapter after import, upload a video frame, and check the upload path; repeat with a non-Safari adapter. Pass when: Safari reallocates with texImage2D and other browsers update in place with texSubImage2D, regardless of import order.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D01_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12409), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/rendering/renderers/gl/texture/uploaders/glUploadVideoResource.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS image loading fails or hangs when its Worker check cannot start (`ch_pixijs53_worker_check_failure_breaks_image_loading`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** Under a content security policy that blocks blob workers, or when a worker script fails to load, every image load rejects or never finishes.
- **Root cause:** The image bitmap support check built its worker without error handling. A throwing Worker constructor cached a rejection, and a worker whose script failed to load never settled the promise.
- **Fix:** Update to PixiJS 8.24.0 or later, which contains pull request #12433. The check now resolves false in both cases, so images load on the main thread.
- **Self-check (runtime):** Serve the game with a CSP that blocks blob workers, and load images; also simulate a worker script that fails to load. Pass when: Images load through the main-thread path, and no load hangs.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D01_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12433), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/assets/loader/workers/WorkerManager.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### A valid uncompressed KTX texture with mipmaps throws in PixiJS (`ch_pixijs53_uncompressed_ktx_mipmaps_throw`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** Loading an uncompressed KTX1 texture that has more than one mip level throws a RangeError.
- **Root cause:** Mip levels after the first were sized with 4x4 block padding, which only applies to compressed formats, so the second level was read past its data.
- **Fix:** Update to PixiJS 8.23.0 or later, which contains pull request #12313.
- **Self-check (runtime):** Load an uncompressed RGBA8 KTX file with mipmaps and check that it loads and every mip level has the right size. Pass when: The texture loads without an error and renders correctly.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D01_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/issues/12236), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/compressed-textures/ktx/parseKTX.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS SplitText throws when created with empty text (`ch_pixijs53_splittext_empty_text_error`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A SplitText created with an empty string, such as a label that fills in later, throws an error.
- **Root cause:** SplitText added its lines as children even when there were no lines.
- **Fix:** Update to PixiJS 8.23.0 or later, which contains pull request #12338. Lines are added only when there is at least one.
- **Self-check (runtime):** Create a SplitText with empty text, then set text later. Pass when: No error is thrown, and the later text appears split correctly.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D01_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12338), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/scene/text-split/AbstractSplitText.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### A large PixiJS WebGPU buffer turns the whole canvas black (`ch_pixijs53_webgpu_large_buffer_black_canvas`)
- **Platforms / Engine / Language:** web | `pixijs` | js_ts
- **Symptom:** A game with large geometry or storage buffers renders nothing on WebGPU, even though the adapter supports large buffers.
- **Root cause:** The device was requested without the adapter's maxBufferSize and maxStorageBufferBindingSize, so it got the spec defaults. A buffer past maxBufferSize is invalid, and so is every command buffer that draws from it.
- **Fix:** Update to PixiJS 8.24.0 or later, which contains pull request #12414. PixiJS now requests the adapter's limits.
- **Self-check (runtime):** On WebGPU, create a buffer larger than the default limit on a device that supports more, draw from it, and check for validation errors. Pass when: The buffer is valid and the scene renders.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D01_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12414), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/rendering/renderers/gpu/GpuDeviceSystem.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### A Cocos Creator Color constant used as a property default is overwritten when a prefab loads (`ch_cocos53_frozen_color_constant_overwritten_by_property_default`)
- **Platforms / Engine / Language:** web, mobile, pc | `cocos` | js_ts
- **Symptom:** A component uses Color.WHITE as the default of a Color property. After a prefab with a different saved color loads, Color.WHITE has that saved color everywhere, with no error.
- **Root cause:** The property holds a reference to the constant, and deserialization writes the saved value into that object. Object.freeze does not protect the contents of the typed array that stores the color channels, so the write succeeds silently.
- **Fix:** Give each property its own copy, for example Color.WHITE.clone(), as suggested in the issue discussion. The v3.8.9 branch still writes into the existing object, so do not rely on the constant being protected.
- **Self-check (runtime):** Load a prefab whose saved Color property differs from the constant default, then read the constant and compare it with its original value. Pass when: The constant keeps its original value after the prefab loads.
- **Micro-insights:** Synopsis: Cocos Creator fixes may be on the v3.8.9 branch but not in 3.8.8 (syn_D01_cocos_w53). The clone workaround comes from the issue discussion and is not an engine fix, so it is marked consider but test. API names were checked against Cocos Creator engine source on the v3.8.9 branch (14bdffb; latest GitHub release 3.8.8) and cocos4 v4.0.0 (860bdec, latest published tag 4.0.0-beta.5).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/cocos/cocos-engine/issues/19220), [2](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/serialization/compiled/builtin-value-type.ts), [3](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/core/math/color.ts)
- **Attribution:** Cocos Creator engine source, licensed MIT; content paraphrased

### A Cocos Creator texture loses its image on native platforms after initDefault (`ch_cocos53_native_texture_init_default_loses_image`)
- **Platforms / Engine / Language:** mobile, pc | `cocos` | js_ts
- **Symptom:** On native platforms, reading texture.image after a texture is reset to its default fails or returns nothing.
- **Root cause:** initDefault on native platforms did not refresh the texture's mipmap list, so the image could not be retrieved.
- **Fix:** Use a Cocos Creator engine build from the v3.8.9 branch that contains commit e09b9b9. The fix is not in the 3.8.8 release.
- **Self-check (runtime):** On a native build, call initDefault on a texture and then read its image. Pass when: The image is available after initDefault.
- **Micro-insights:** Synopsis: Cocos Creator fixes may be on the v3.8.9 branch but not in 3.8.8 (syn_D01_cocos_w53). API names were checked against Cocos Creator engine source on the v3.8.9 branch (14bdffb; latest GitHub release 3.8.8) and cocos4 v4.0.0 (860bdec, latest published tag 4.0.0-beta.5).
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/asset/assets/texture-2d.jsb.ts)
- **Attribution:** Cocos Creator engine source, licensed MIT; content paraphrased

## Wave 55: Challenge Playbook & Micro-Insights

Added by Wave 55 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### Rojo Studio plugin 'Check for Updates' toggle silently does nothing when api.github.com is blocked in Studio permissions (`ch_rojo55_plugin_update_check_silent_when_github_blocked`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A creator denies Roblox Studio's HTTP permission prompt for api.github.com, yet the Rojo plugin Settings page still shows 'Check for Updates' as an active toggle that silently fails.
- **Root cause:** The Settings UI did not detect that Roblox Studio's plugin security layer blocked requests to api.github.com, leaving the toggle interactive with no feedback.
- **Fix:** Update to Rojo v7.7.1 or later (verified in v7.8.1, pull request #1297), which locks the 'Check for Updates' setting with clear status feedback when api.github.com access is denied.
- **Trade-off:** Creators who intentionally block external HTTP calls keep full local sync functionality without confusing dead settings.
- **Self-check (runtime):** Deny api.github.com in Roblox Studio's Manage Plugins HTTP permissions for Rojo and open Rojo's Settings tab. Pass when: The 'Check for Updates' toggle is locked and explains that api.github.com access is blocked, while local serve sync still works.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/rojo-rbx/rojo/pull/1297), [2](https://github.com/rojo-rbx/rojo/commit/a30a8ecd0f75)
- **Attribution:** Rojo source and pull requests, licensed MPL-2.0; content paraphrased

### Godot OpenXR Vendors 5.2.0+ renames hybrid app 'immersive' mode API and docs to 'spatial' (`ch_openxrvendors55_hybrid_app_immersive_renamed_to_spatial`)
- **Platforms / Engine / Language:** vr, mobile | `godot` | gdscript, cpp
- **Symptom:** Scripts or onboarding templates referencing OpenXRHybridApp's old 'immersive' mode name break after upgrading Godot OpenXR Vendors to 5.2.0-stable or later.
- **Root cause:** Pull request #543 renamed hybrid app 'immersive' mode to 'spatial' in OpenXRHybridApp so it accurately covers both bounded and immersive spatial sessions.
- **Fix:** Update OpenXRHybridApp mode references and hybrid-app configuration from 'immersive' to 'spatial' when targeting Godot OpenXR Vendors 5.2.0-stable / 5.2.1-stable or newer.
- **Trade-off:** Breaking API rename on upgrade, but eliminates terminology confusion between bounded and full immersive spatial modes.
- **Self-check (static):** Grep project scripts and export configs for hybrid_app 'immersive' references after upgrading OpenXR Vendors to 5.2.x. Pass when: Zero stale 'immersive' hybrid-mode symbols remain and the project compiles cleanly.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-55-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/GodotVR/godot_openxr_vendors/pull/543), [2](https://github.com/GodotVR/godot_openxr_vendors/commit/c8d7c706e90d)
- **Attribution:** Godot OpenXR Vendors plugin source and pull requests, licensed MIT; content paraphrased

### Godot renders a blank screen when a standard Camera3D is set current on an XR-enabled Viewport instead of XRCamera3D (`ch_godot55_camera3d_on_xr_viewport_renders_nothing`)
- **Platforms / Engine / Language:** vr | `godot` | gdscript
- **Symptom:** A beginner setting up a VR scene enables use_xr on the Viewport but leaves a regular Camera3D active, resulting in nothing rendered in the headset with an unhelpful log message.
- **Root cause:** XR viewports require an XRCamera3D to supply stereoscopic projection and pose matrices; a plain Camera3D cannot drive XR rendering.
- **Fix:** Replace Camera3D with XRCamera3D under an XROrigin3D on any viewport with use_xr enabled. Godot 4.8-stable (pull request #124680) also emits an explicit error message identifying this misconfiguration.
- **Trade-off:** If you need a non-XR spectator camera alongside VR, render it inside a separate SubViewport with use_xr = false.
- **Self-check (log):** Inspect the scene tree and runtime console of any Viewport with use_xr = true. Pass when: The active camera is an XRCamera3D under XROrigin3D and no Camera3D-on-XR-viewport error is logged.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-55-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/124680), [2](https://github.com/godotengine/godot/commit/9ddb3d42c227)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### A-Frame async initialization (AFRAME_ASYNC) hangs if startup code calls AFRAME.ready() instead of AFRAME.emitReady() (`ch_aframe55_async_bootstrap_requires_emitready_not_ready`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** A WebXR page using window.AFRAME_ASYNC = true to register custom components before scene boot throws TypeError or never initializes the <a-scene>.
- **Root cause:** A-Frame's FAQ code snippet previously showed calling ready(), which does not exist; the real startup signal method is emitReady() (corrected in A-Frame v1.8.0 via pull request #5834).
- **Fix:** When using window.AFRAME_ASYNC = true, register custom components and then invoke AFRAME.emitReady() to start scene initialization.
- **Trade-off:** Delays scene mount until async modules finish loading, so keep pre-ready work minimal to protect first-frame time.
- **Self-check (runtime):** Set window.AFRAME_ASYNC = true, dynamically import a custom component, and call AFRAME.emitReady(). Pass when: The <a-scene> emits 'loaded' and initializes the custom component with zero TypeErrors.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-55-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/aframevr/aframe/pull/5834), [2](https://github.com/aframevr/aframe/commit/273a1cd27db7)
- **Attribution:** A-Frame source and pull requests, licensed MIT; content paraphrased

### Godot Web Editor Project Manager copies .git and .import folders on drag-and-drop and exhausts browser storage (`ch_godot55_web_editor_drag_drop_copies_git_and_import_bloat`)
- **Platforms / Engine / Language:** web | `godot` | cpp, js_ts
- **Symptom:** Dragging a local project folder into the Godot Web Editor stalls or runs out of browser memory/storage because huge .git history and local .import caches are copied into the browser filesystem.
- **Root cause:** library_godot_editor.js and ProjectManager did not filter out .git and .import directories during web drag-and-drop project import.
- **Fix:** On Godot 4.8-stable and earlier, strip .git and .import (or zip only project files) before dropping a project into the Web Editor. Pull request #126272 (merged on master after 4.8-stable, unreleased) filters out .git and .import automatically on web drag-and-drop.
- **Trade-off:** Assets reimport cleanly in the browser without copying hundreds of megabytes of desktop cache and git objects.
- **Self-check (runtime):** Drop a project folder containing .git/ and .import/ into the Godot Web Editor Project Manager. Pass when: Only source project files are imported into the browser virtual filesystem and .git/.import are skipped.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/126272), [2](https://github.com/godotengine/godot/commit/121da1b8009e)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot Editor crashes on exit if closed while EditorHelp is generating script documentation (`ch_godot55_editor_exit_crash_during_script_doc_generation`)
- **Platforms / Engine / Language:** pc | `godot` | cpp
- **Symptom:** Closing the Godot Editor shortly after opening a new project or regenerating script docs triggers a crash on shutdown.
- **Root cause:** EditorHelp background script documentation generation continued accessing freed editor filesystem state when the editor began tearing down.
- **Fix:** On Godot 4.8-stable and earlier, wait for initial script documentation scan to complete before closing the editor. Pull request #126531 (merged on master after 4.8-stable, unreleased) coordinates EditorHelp and EditorFileSystem shutdown cleanly.
- **Trade-off:** Adds a brief synchronization wait on shutdown while doc generation stops, eliminating crash dialogs.
- **Self-check (runtime):** Open a medium GDScript project, trigger script doc regeneration, and immediately quit the Godot Editor. Pass when: The editor exits with code 0 and no crash stack trace.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/126531), [2](https://github.com/godotengine/godot/commit/f83f47d10e02)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot EditorNode's internal ProgressDialog can be freed inadvertently during nested scene save or import operations (`ch_godot55_editornode_progress_dialog_inadvertently_freed`)
- **Platforms / Engine / Language:** pc | `godot` | cpp
- **Symptom:** Long scene-save or project-import workflows in the Godot Editor crash when EditorNode accesses its private ProgressDialog pointer after it was unexpectedly freed.
- **Root cause:** EditorNode held a raw pointer to its private ProgressDialog instance without guarding against inadvertent tree/ownership teardown.
- **Fix:** Pull request #108077 (merged on master after Godot 4.8-stable, unreleased) hardens EditorNode's ProgressDialog lifetime management against inadvertent freeing.
- **Trade-off:** None; prevents intermittent editor crashes during heavy asset imports and saves.
- **Self-check (runtime):** Trigger overlapping scene saves and asset reimports in the Godot Editor that display the progress dialog. Pass when: All save/import operations complete cleanly with zero null-pointer or freed-object crashes.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/108077), [2](https://github.com/godotengine/godot/commit/93acef1c56e8)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot 'Save on Focus Loss' silently recreates scene files that the creator already deleted from disk (`ch_godot55_save_on_focus_loss_recreates_deleted_open_scenes`)
- **Platforms / Engine / Language:** pc | `godot` | cpp
- **Symptom:** A creator deletes an unwanted .tscn file (via OS file manager or git checkout) while its tab is still open in Godot, then alt-tabs away — and 'Save on Focus Loss' writes the deleted file right back onto disk.
- **Root cause:** EditorNode's save-on-focus-loss handler saved all open scene tabs without verifying that the backing scene file still existed on disk.
- **Fix:** Update to Godot 4.8-stable or later (pull request #124931), which prevents 'Save on Focus Loss' from recreating deleted open scenes.
- **Trade-off:** Eliminates phantom resurrection of deleted scenes during git branch switches and cleanup.
- **Self-check (runtime):** Enable 'Save on Focus Loss', open a test scene, delete its .tscn file externally, and alt-tab away from Godot. Pass when: The deleted .tscn file is NOT recreated on disk.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/124931), [2](https://github.com/godotengine/godot/commit/047dc3ff2553)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### PlayCanvas MeshInstance destroys its Mesh when the last entity is destroyed, silently breaking pooled meshes without debug diagnostics (`ch_playcanvas55_destroyed_mesh_passed_to_meshinstance_silent_bug`)
- **Platforms / Engine / Language:** web, mobile | `playcanvas` | js_ts
- **Symptom:** A creator pools a procedural Mesh across multiple entities, destroys the first entity, and subsequent MeshInstances render nothing or crash with opaque WebGL errors because the Mesh was automatically destroyed.
- **Root cause:** MeshInstance decrements the Mesh reference count and destroys it when the last MeshInstance releases it; pools that did not increment refCount ended up holding a destroyed Mesh.
- **Fix:** Call mesh.incRefCount() when retaining a Mesh in a pool (and mesh.decRefCount() when disposing the pool). Pull request #10498 (merged on main after PlayCanvas v2.25.0, unreleased) also reports passing a destroyed Mesh to MeshInstance in debug builds.
- **Trade-off:** Explicit reference counting prevents premature GPU buffer teardown in object pools.
- **Self-check (runtime):** Create a procedural Mesh, call incRefCount(), attach to entity A, destroy entity A, then attach the same Mesh to entity B. Pass when: Entity B renders cleanly with zero destroyed-Mesh warnings or WebGL errors.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/pull/10498), [2](https://github.com/playcanvas/engine/commit/6fb5ee6c40e4)
- **Attribution:** PlayCanvas Engine source and pull requests, licensed MIT; content paraphrased

## Wave 58: Challenge Playbook & Micro-Insights

Added by Wave 58 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### A second WebXR immersive session request fails while one is pending or active (`ch_webxr58_overlapping_immersive_session_request`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** Clicking Enter VR again, or two scripts both requesting VR, rejects with InvalidStateError instead of starting a session.
- **Root cause:** Only one immersive session can be pending or active. An immersive requestSession() request is rejected with InvalidStateError when an immersive session request is already pending or an active immersive session is not null.
- **Fix:** Keep a single Enter VR handler, ignore extra clicks while a request is pending, and call session.end() before requesting another immersive session. Treat InvalidStateError here as already starting or already in VR, not as missing hardware.
- **Trade-off:** Ignoring repeat clicks slightly delays a deliberate quick re-entry after exit.
- **Self-check (runtime):** Click Enter VR twice quickly, and request immersive-vr again while a session is active, logging each rejection name. Pass when: The second request is ignored or reported as already active, and exactly one immersive session runs.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/webxr/#dom-xrsystem-requestsession)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### A WebXR session request fails because an unsupported feature was listed as required (`ch_webxr58_required_feature_fails_optional_feature_skips`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** The VR or AR session request is rejected with NotSupportedError on devices that lack an extra feature such as hand tracking, anchors or depth sensing, even though the basic session would work.
- **Root cause:** An unsupported, unknown or policy-blocked entry in requiredFeatures makes feature resolution fail and the session request is rejected. The same entry in optionalFeatures is skipped and the session starts without it.
- **Fix:** Put only features the experience cannot run without in requiredFeatures, put enhancements in optionalFeatures, and after the session starts read session.enabledFeatures to see which optional features were granted.
- **Trade-off:** Optional features need a fallback path when they are not granted.
- **Self-check (runtime):** Request a session with an unsupported feature once in requiredFeatures and once in optionalFeatures, and record the result and enabledFeatures. Pass when: The required request rejects with NotSupportedError, the optional request resolves, and enabledFeatures omits the unsupported feature.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/webxr/#feature-dependencies)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### A WebXR DOM overlay request fails when no overlay root element is supplied (`ch_webxr58_dom_overlay_requires_root_element`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** Requesting an immersive session with the DOM overlay feature rejects with NotSupportedError, or the HTML menu never appears in the headset or on the phone.
- **Root cause:** If dom-overlay is a required feature but the session init has no domOverlay member, the user agent treats it as an unresolved required feature and rejects requestSession with NotSupportedError. If dom-overlay was optional and no root was supplied, the feature is ignored and no overlay is enabled.
- **Fix:** Pass domOverlay: { root: element } in the requestSession options, request dom-overlay as optional when the game can fall back to in-world UI, and confirm the overlay is enabled by checking that session.domOverlayState is not null.
- **Trade-off:** DOM overlay placement differs by device; the overlay type can be screen, floating or head-locked and stays unchanged for the session.
- **Self-check (runtime):** Request dom-overlay as required without a root, as optional without a root, and as optional with a root, recording errors and domOverlayState. Pass when: Only the request with a root reports a non-null domOverlayState, and the missing-root required request is handled without breaking startup.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/webxr-dom-overlays-1/)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### An inline WebXR session with extra features is rejected without user activation (`ch_webxr58_inline_session_features_need_user_intent`)
- **Platforms / Engine / Language:** web, vr | `web` | js_ts
- **Symptom:** An inline, non-immersive XR preview that starts automatically on page load is rejected with SecurityError once it asks for features such as local-floor.
- **Root cause:** An inline session request needs user intent when it lists any required or optional feature other than inline-stereo. Without transient activation or an application launch, the inline session request is not allowed and is rejected with SecurityError.
- **Fix:** Start feature-bearing inline sessions from a click or tap handler, or request a plain inline session with no features other than inline-stereo for automatic previews.
- **Trade-off:** Requiring a click adds one step before the preview appears.
- **Self-check (runtime):** Request an inline session with local-floor on page load and again from a click handler, and record the outcomes. Pass when: The automatic request is handled as a SecurityError and the click-driven request starts the inline session.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/webxr/#inline-session-request-is-allowed)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### Creating a WebXR base layer fails because the WebGL context is not XR compatible (`ch_webxr58_xr_layer_requires_compatible_context`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** Entering VR throws InvalidStateError when the game creates its XRWebGLLayer, although the session itself started.
- **Root cause:** For an immersive session, the XRWebGLLayer constructor throws InvalidStateError when the WebGL context's XR compatible flag is false, and also when the context is lost.
- **Fix:** Call gl.makeXRCompatible() and await it before creating the XRWebGLLayer for an immersive session, or create the context with xrCompatible: true. Prefer makeXRCompatible(), which returns a promise, over setting xrCompatible at context creation.
- **Trade-off:** Making a context XR compatible can switch to a high-power GPU, so call it only when an immersive session is intended.
- **Self-check (runtime):** Start an immersive session with a plain WebGL context, then repeat after awaiting makeXRCompatible(), and log layer creation errors. Pass when: The layer is created without InvalidStateError after the context is made XR compatible.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/webxr/#xrwebgllayer-interface)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### A mobile web game cannot lock landscape or portrait orientation (`ch_web58_screen_orientation_lock_preconditions`)
- **Platforms / Engine / Language:** web, mobile | `web` | js_ts
- **Symptom:** Calling screen.orientation.lock() rejects, and the game stays in the wrong orientation on phones.
- **Root cause:** User agents may require pre-lock conditions, commonly fullscreen or an installed web app, and lock() is restricted to simple fullscreen documents. Unmet pre-lock conditions reject with NotAllowedError, and an unsupported orientation rejects with NotSupportedError.
- **Fix:** Enter fullscreen from a user gesture first, then call screen.orientation.lock() with the desired orientation, and handle NotAllowedError and NotSupportedError by showing a rotate-device prompt. Expect the lock to be released when the document exits fullscreen.
- **Trade-off:** Fullscreen and orientation prompts add steps on mobile browsers, and some browsers do not support locking.
- **Self-check (runtime):** Call lock() in a normal tab, then after entering fullscreen from a tap, on a phone or mobile emulation, and record the promise results and orientation. Pass when: The lock succeeds in fullscreen where supported, and failures show the rotate prompt instead of breaking play.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/screen-orientation/#lock-method)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### A WebXR room-scale setup treats a temporarily empty boundsGeometry as a zero-sized play area (`ch_webxr58_bounded_floor_bounds_temporarily_empty`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** A room-scale VR level reads boundsGeometry at startup and gets an empty array, so safety markers or the play area collapse or are placed wrong.
- **Root cause:** For an XRBoundedReferenceSpace, boundsGeometry reports an empty array when the native bounds geometry is temporarily unavailable, such as during device initialization, extended tracking loss, or movement between pre-configured spaces. Bounds points are offsets from the native origin in meters, clockwise as viewed from above.
- **Fix:** Do not treat an empty boundsGeometry as a real boundary. Keep the last known bounds or use a default play area, and re-read boundsGeometry when the reference space fires reset, which is also dispatched when boundsGeometry changes.
- **Trade-off:** A fallback play area may be smaller than the real room until bounds return.
- **Self-check (runtime):** In an emulated session, start with bounds unavailable, then make bounds available, and record how the play area is sized at each step. Pass when: The empty-bounds case uses the fallback or last known bounds, and the available case uses the reported polygon.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/webxr/#bounded-reference-spaces)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### WebXR layers requested for an inline session are not available (`ch_webxr58_layers_not_supported_for_inline_sessions`)
- **Platforms / Engine / Language:** web, vr | `web` | js_ts
- **Symptom:** A page tries to create quad or cylinder layers for an inline XR preview, but the layers feature is not enabled.
- **Root cause:** The layers feature descriptor applies to immersive sessions. Layers are supported only for XRSessions created with immersive-vr or immersive-ar, and inline sessions must not support layers. XRProjectionLayer is always supported for immersive sessions regardless of the layers feature.
- **Fix:** Use layers only in immersive-vr or immersive-ar sessions, request the layers feature as optional for non-projection layers, and fall back to drawing into the projection layer or the inline canvas for inline previews.
- **Trade-off:** Inline previews cannot use compositor layers and must draw UI into the canvas.
- **Self-check (runtime):** Request an inline session with the layers feature and an immersive session with the layers feature, and record enabledFeatures and layer creation results. Pass when: The inline session does not enable layers and still renders through its fallback, while the immersive session can create requested layers when granted.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://immersive-web.github.io/layers/)
- **Attribution:** Immersive Web Community Group specification, W3C Document License; content paraphrased

### Changing a Roblox player's movement or camera mode from a LocalScript fails (`ch_roblox58_player_movement_mode_server_only`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A client script that tries to switch a player to scriptable movement or a custom camera mode errors or has no effect.
- **Root cause:** Player.DevComputerMovementMode cannot be set from a LocalScript; it must be set on the server with a Script. It does not affect players on TouchEnabled devices, which use DevTouchMovementMode.
- **Fix:** Set DevComputerMovementMode and the matching touch properties from a server Script, for example when the player joins, and use a RemoteEvent if the client decides when the change happens.
- **Trade-off:** Server-side changes must cover both computer and touch properties if both device classes should change.
- **Self-check (runtime):** Set DevComputerMovementMode from a LocalScript and from a server Script, and record errors and the resulting value on keyboard and touch emulation. Pass when: Server changes apply, and client attempts are removed or reported instead of silently leaving controls unchanged.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Player)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Changing Roblox character appearance settings after spawn does nothing (`ch_roblox58_character_appearance_change_after_spawn`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Setting Player.CanLoadCharacterAppearance after the character has spawned does not change how the avatar looks.
- **Root cause:** CanLoadCharacterAppearance only affects the next character load. Setting it after the character has spawned does not change the current character.
- **Fix:** Set CanLoadCharacterAppearance before the character loads, or call Player:LoadCharacterAsync() after changing it to reload the character with the new appearance.
- **Trade-off:** Reloading the character respawns the player, so do it at a safe moment such as a lobby.
- **Self-check (runtime):** Change CanLoadCharacterAppearance after spawn, observe the avatar, then call LoadCharacterAsync() and observe again. Pass when: The avatar changes only after the character is reloaded.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Player)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Disabling the Roblox default PlayerModule leaves players unable to move or look (`ch_roblox58_default_player_module_disabled`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** After turning off the default camera and controls, the character does not move and the camera does not follow the player.
- **Root cause:** When StarterPlayer.CreateDefaultPlayerModule is false, the default camera and control scripts are not added to the place. The property is only visible when Workspace.PlayerScriptsUseInputActionSystem is enabled, and it defaults to true.
- **Fix:** Leave CreateDefaultPlayerModule enabled unless the game supplies its own camera and control scripts, and if it is disabled, add and test replacement controls for keyboard, touch and gamepad.
- **Trade-off:** Custom controls must cover every input device the default scripts handled.
- **Self-check (runtime):** Playtest with CreateDefaultPlayerModule off on keyboard, touch emulation and gamepad, and check movement and camera control. Pass when: Players can move and look with every supported input device.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### A WebXR game assumes a DOM overlay is active without checking domOverlayState (`ch_webxr58_optional_dom_overlay_state_null`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** The game shows HTML menus meant for the headset overlay, but on a device that did not enable the overlay the menus are missing or drawn on the wrong surface.
- **Root cause:** session.domOverlayState is null if the DOM overlay feature is not supported or not enabled. An optional dom-overlay request without a root is ignored, so the session can start without an overlay.
- **Fix:** After the session starts, check session.domOverlayState. If it is null, use in-world UI. If it is present, read its type, which is screen, floating or head-locked, and lay out the overlay for that type.
- **Trade-off:** Maintaining both overlay and in-world UI paths adds UI work.
- **Self-check (runtime):** Start sessions on a runtime with DOM overlay and one without it, and record domOverlayState and which UI path is shown. Pass when: The UI path matches domOverlayState, and menus remain usable when the overlay is not enabled.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/webxr-dom-overlays-1/)
- **Attribution:** W3C specification, W3C Document License; content paraphrased
