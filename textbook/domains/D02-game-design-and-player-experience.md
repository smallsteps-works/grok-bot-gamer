# D02 — Game Design & Player Experience

> **Scope:** Making the first 60 seconds unmistakable, the core loop genuinely fun in greybox, and progression balanced by math rather than guesswork.

## 1. Subdomains
- **Core Loop & First-Principles Fun:** action → feedback → reward → escalation.
- **60-Second FTUE (First-Time User Experience):** players know what to do within 5 seconds of spawning, with zero wall-of-text tutorials.
- **Difficulty Curve, Pacing & Rewards:** scripted progression tables and retention hooks.
- **Greybox Fun Validation:** Junior Curiosity (diverge on ≥2–3 loop variants) → Senior Rigor (kill-gate in greybox before spending time on polish).

## 2. Smart Defaults (Silent)
- Never start art polish until the greybox core loop is playable and fun.
- Run all progression, drop-rate, and economy math through scripts (Protocol 1 — no mental arithmetic).
- Give every player an immediate sightline from spawn to the main objective.
- **5-Step Simplification (Protocol 17):** question every feature → delete mechanics, menus, and currencies the core loop does not need → simplify what remains → speed up the playable loop → automate last. Every extra tap, menu, or tutorial wall between the player and the fun is a flaw to remove.
- **Story Plan Before More Areas (§6.15):** after the first polished cell, agree on the hero's goal, opposition, the question that keeps the player going, twist and ending, side quests, and difficulty rewards; keep it retellable in one minute; then split it into cells, one cell per chapter, before building more ([CROSS_ENGINE §6.15](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#615-polish-one-complete-cell-then-multiply-it-waves-plain-words-feedback-and-parallel-copies-vetted-december-28-2026)).
- Respawn or retry immediately and offer an opt-in assist rather than a hidden punishment (`ch_difficulty_assist`).

## 3. Verified AI / Superintelligence Integrations
- **Simulated Player & Economy Runs:** headless Luau/Python simulations (`economy_sim.luau`) to catch runaway inflation or dead-end progression.
- **Autoresearch Balance Loops (Protocol 11):** structured keep-or-discard parameter sweeps for pacing, speed, and reward tuning.

## 4. Failure Modes & Trade-Offs
- **Scope vs. Time-to-Playable:** adding features before the 1-minute loop feels good wastes builds.
- **Unclear goal on spawn:** caught by Protocol 5 (spawn sightline check).

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` node in `ontology.json`.

### Flat or relentless pacing: an AI pacing director (`ch_pacing_director`)
- **Symptom:** Encounters never let up or never build tension.
- **Fix:** Track a player intensity score and cycle spawns through Build Up, Sustain Peak, Peak Fade and Relax.
- **Concrete settings & micro-insights:**
  - Left 4 Dead intensity rises with damage taken, incapacitation and nearby enemy deaths, and does not decay while enemies are actively engaging the player.
  - Sustain Peak keeps the full threat for 3–5 s after the peak threshold.
  - Peak Fade stops new threats and waits for intensity to leave the peak range, so the ongoing fight does not consume the rest period.
  - Relax lasts 30–45 s or until the players travel far enough.
- **Trade-off:** A director shapes drama per run but gives up hand-authored encounter timing.
- **Options:** `res_godot_limboai`
- **Sources:** [1](https://archive.org/stream/valve-publications/2009/ai_systems_of_l4d_mike_booth_djvu.txt)

### Players stuck or quitting on difficulty (`ch_difficulty_assist`)
- **Symptom:** Repeated failure drives players away, or a fixed difficulty bores skilled players.
- **Fix:** Choose between an opt-in assist mode and hidden adaptive difficulty, and make retries nearly instant.
- **Concrete settings & micro-insights:**
  - Hades God Mode is opt-in: 20% damage reduction plus 2% per death up to 80%, and the accrued bonus survives toggling it off.
  - Original Resident Evil 4 secretly adjusted difficulty with player performance, an opposite, hidden approach.
  - Super Meat Boy respawns instantly and shows all failed attempts together only after the level is finished.
- **Trade-off:** Opt-in assist is transparent and keeps the base challenge intact; hidden adaptation is seamless but can feel patronizing once discovered.
- **Sources:** [1](https://www.rockpapershotgun.com/hades-god-mode-hell-mode) [2](https://www.supergiantgames.com/blog/hades-faq/) [3](https://www.engadget.com/2015-06-03-resident-evil-4-difficulty.html) [4](https://gamesbeat.com/a-minor-inconvenience-made-major/)

### Wave 4 challenge nodes (14)

Merged from the Wave 4 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### No written pass/kill rule for the greybox, so a weak core loop survives into art and systems (`ch_greybox_kill_gate_criteria`)
- **Symptom:** The team keeps polishing a loop nobody chose to replay, or argues about fun without evidence.
- **Fix:** Write the pass condition first, test a greybox with 3 to 5 players who have not seen it, watch silently, and record goal understanding, voluntary replay and stuck points.
- **Concrete settings & micro-insights:**
  - Game Designers Hub: hand the greybox to three to five players who haven't seen the game and watch without coaching; record whether they understand the goal, replay by choice, and where they get stuck or bored. Example pass condition: 'Four of five players replay at least twice without prompting.' Write it down before the session so the standard is not bent afterward.
  - Same source: in a jam build you can usually tell within two minutes of watching a stranger play whether they understand the objective; if they stop to ask you, it is not clear. A loop of pure execution with no choice turns into a chore after about ten minutes.
  - Second Nature: build one room with plain shapes and do not make art or levels until people play in it by choice; allow 1 to 2 weeks, or the first day of a jam. Give the game to someone new and stay silent, about 5 new players per round, and trust what they do more than what they suggest.
  - bandurart: 'Is the game fun?' is too broad; write a yes-or-no question such as whether a three-hit combo with a slow final strike creates a useful risk decision, and use observable signs such as testers choosing the mechanic voluntarily.
  - Mario 64 spent months as a greybox with only Mario moving in a test room until moving him in 3D felt fun (Videogame Workshop).
- **Trade-off:** A strict gate can kill a loop that only works with feedback or art, so check placeholder bias before killing.
- **Sources:** [1](https://game-designers.net/game-design-layers-inside-out-approach/) [2](https://secondnature.sunilpai.dev/) [3](https://bandurart.com/prioritizing-mechanics-before-art-polish/) [4](https://videogameworkshop.substack.com/p/greybox-your-game)
- **Linked challenges:** `pairs_with` `ch_greybox_placeholder_feedback_bias`: Missing feedback can make a good loop look bad.; `pairs_with` `ch_scope_one_page`: The scope's definition of done sets the gate.; `verifies` `sub_d02_loop`: Playtest gate for the core loop.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.77, novelty 0.55.

### Greybox judged unfairly because feedback (animation, sound, UI) is missing (`ch_greybox_placeholder_feedback_bias`)
- **Symptom:** Testers call controls slow or hits weak in a prototype that has no animation, sound or readable UI.
- **Fix:** Add immediate placeholder feedback: squash, flash, temporary sound and simple readable UI. Keep debug readouts from changing how testers play.
- **Concrete settings & micro-insights:**
  - Awesomenauts (Joost, 2011): to add weight, jump got a 0.5 s pause before takeoff and 0.5 s after landing. Without animation it felt like lagging controls and was thrown out after short internal playtests; with animation the character would react immediately by bending its knees. Squashing before and after the jump would already have helped.
  - Same post: for Swords & Soldiers the team temporarily used Warcraft III sound effects until real ones arrived, giving a better feel for the game. Joost estimates about 80% of a gun's impact feeling comes from graphics and sound and only 20% from gameplay and damage (practitioner estimate).
  - Same post: music feels wrong until it starts and stops together with the level, not when played from outside the game.
  - Debug UI article (Game Developer, 2020): a team left verbose debug text on screen during play sessions and nobody thought to turn it off; placeholder UI informs players' opinions and strategies. Debug readouts are numeric, exact and persistent, while final UI favors approximate, fast-to-read displays. The author suggests turning off everyone's debug readout for play sessions, and asks which game was fun: the design imagined, or the stat-heavy game inside it.
  - bandurart: feedback in a mechanics-first prototype can be temporary sound, colour flashes and basic animation, enough to test whether players can interpret cause and effect.
- **Trade-off:** Adding feedback early costs time and can hide a weak core, so test both with and without effects from time to time.
- **Sources:** [1](http://joostdevblog.blogspot.com/2011/11/how-lack-of-art-influences-prototyping.html) [2](https://www.gamedeveloper.com/design/when-debug-ui-ruins-game-design-and-what-to-do-about-it-) [3](https://bandurart.com/prioritizing-mechanics-before-art-polish/)
- **Linked challenges:** `pairs_with` `ch_greybox_kill_gate_criteria`: Judge the loop only after minimal feedback is present.; `pairs_with` `ch_hit_impact`: Impact feedback is part of what testers judge.; `pairs_with` `ch_feel_words_to_tuning_parameters`: Feedback timing shapes feel words like snappy.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.66.

### Systems, economy or content built before the core action is proven fun (`ch_core_systems_content_order`)
- **Symptom:** Progression, economy or art is built while the basic action still feels dull.
- **Fix:** Test the core first, add one system and rerun the same test, then build one polished slice and ask again whether the core is fun.
- **Concrete settings & micro-insights:**
  - Game Designers Hub: layers run core, then systems, then content; the cheapest layer to test goes first and the most expensive to rework goes last. Layers are a build-and-validate order, not a waterfall: a progression track can make the core trivial once upgrades stack.
  - Same source: add one system at a time so you can tell which one helped or hurt; adding three at once loses attribution.
  - Same source: a weak day 1 usually reads as an onboarding problem, a weak day 7 as habit formation, and a weak day 30 as depth and live ops (attributed to Heroic Labs, diagnostic starting points).
  - Roblox core loops doc: a core loop has minute-to-minute interaction, the most repeated set of actions, and a progression engine; without progression a game becomes repetitive.
  - Second Nature: spend polish where the time goes; the top 3 actions get half the polish time, and do not start with the intro movie.
- **Trade-off:** Narrative-led games may prototype story and mechanics together, so the order bends for content-first projects.
- **Sources:** [1](https://game-designers.net/game-design-layers-inside-out-approach/) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/game-design/core-loops.md) [3](https://secondnature.sunilpai.dev/)
- **Linked challenges:** `pairs_with` `ch_greybox_kill_gate_criteria`: The core layer is gated by the greybox test.; `constrains` `ch_economy_sink_source_tautness`: Economy is a systems-layer decision after the core passes.; `pairs_with` `proto_17_simplification_5step`: Both remove work that the core loop does not need.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.45.

### Player spawns facing a wall, walks past a pickup, or is forced to turn before orienting (`ch_spawn_first_seconds_orientation`)
- **Symptom:** New players start confused, backtrack for items they passed, or lose their goal in the first seconds.
- **Fix:** Spawn facing the route and a landmark, keep perspective changes minimal for the first seconds, and place starting items ahead rather than beside or behind.
- **Concrete settings & micro-insights:**
  - Level Design Lesson 11 (Game Developer, 2010): when a player spawns he must take a few seconds to adjust; do not disturb his train of thought or change anything in those first few seconds until he is ready to make decisions.
  - Same lesson: players are more likely than not holding forward on the stick at spawn, so do not let them drop off cliffs, force them to turn as soon as they spawn, or bump into corners.
  - Same lesson: spawning next to a weapon the player walks past causes a stop and backtrack that loses the goal.
  - Second Nature landmarks: place one tall or unusual shape per area, visible from about 70% of it; if every landmark is grand, none of them is.
- **Trade-off:** A calm spawn delays early action slightly, but confusion at spawn costs more.
- **Sources:** [1](https://www.gamedeveloper.com/design/level-design-lesson-11-smooth-spawning) [2](https://secondnature.sunilpai.dev/)
- **Linked challenges:** `pairs_with` `ch_level_wayfinding_readability`: Spawn framing is the first wayfinding cue.; `pairs_with` `ch_tutorial_text_prompts_overlooked`: The first seconds should show the goal without text.; `requires` `proto_05_playtest_legibility`: Spawn sightline check.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.55.

### Players skip or overlook text tutorial prompts (`ch_tutorial_text_prompts_overlooked`)
- **Symptom:** Players ignore pop-up instructions, then get stuck or ask what to do.
- **Fix:** Use prominent in-world visuals, spotlight the target control, and design the first space so the only sensible action is the one being taught.
- **Concrete settings & micro-insights:**
  - Roblox onboarding techniques: pop-up text can be easily overlooked depending on location, color, contrast and focus; players generally don't like to read instructions and skip through text prompts.
  - Color or Die places a sign explaining its core survival mechanic directly in the line of sight as players collect their first paint bucket: impossible to miss, but it does not block play.
  - Hello Kitty Cafe spotlights the desired button, dims the rest of the screen, adds a pink outline and an arrow, instead of telling players to click the backpack button.
  - Jailbreak uses footprints as visual hints that imply an escape route without telling players explicitly, letting them feel clever.
  - Second Nature: teach by placement, one new idea at a time (Super Mario Bros. World 1-1, Mega Man X first stage); watch someone new play in silence, and if you want to speak, the level needs work.
  - Hodent (GDC 2016): voice-over and tutorial text require only shallow processing; players read them but may not encode them, and later report not knowing the rule.
- **Trade-off:** Visual guidance can feel hand-holding if overused; keep it temporary and only while it communicates.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/game-design/onboarding-techniques.md) [2](https://secondnature.sunilpai.dev/) [3](https://celiahodent.com/gamers-brain-ux-onboarding/)
- **Linked challenges:** `pairs_with` `ch_timed_hint_delay`: Hints for struggling players come after a delay.; `pairs_with` `ch_contextual_tutorial_timing`: Teach in context rather than in a text block.; `pairs_with` `ch_level_wayfinding_readability`: In-world cues guide without text.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### Hint appears too early and annoys players, or too late and they quit (`ch_timed_hint_delay`)
- **Symptom:** Hints pop up before players can try, or stuck players wait without help and leave.
- **Fix:** Measure how long most players take to complete the step, show the hint shortly after that, show it only the first time, and let players turn hints off.
- **Concrete settings & micro-insights:**
  - Roblox onboarding techniques, Plant example: if playtesting shows most players find and press the button within 10 seconds, adding a highlight at 11 seconds helps the remaining players without annoying the majority.
  - Same doc: timed hints should appear only after the majority of players have completed the objective, only the first time the task is presented, and should be enough after being shown once.
  - Same doc: balance showing hints so quickly that players feel they had no chance to figure it out against waiting so long that they get frustrated; A/B test a 5-second versus 10-second delay with Experiments.
  - Second Nature late hints: offer a nudge after 3 failures or 60 to 90 s stuck (the Super Guide in New Super Mario Bros. Wii), and let players turn hints off for good.
  - Roblox: a timed hint can also surface overlooked features, for example highlighting the trade button if a player has not used trade in their first two sessions.
- **Trade-off:** A fixed delay cannot fit every player; measure per step and per audience.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/game-design/onboarding-techniques.md) [2](https://secondnature.sunilpai.dev/)
- **Linked challenges:** `pairs_with` `ch_tutorial_text_prompts_overlooked`: Hints should be visual, not more text.; `pairs_with` `ch_roblox_onboarding_funnel_dropoff`: Funnel drops show where hints are needed.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.58.

### Tutorial teaches features before the player needs them, overloading the first minutes (`ch_contextual_tutorial_timing`)
- **Symptom:** Players forget instructions given early, or quit during a long scripted tutorial.
- **Fix:** Teach essentials up front, delay non-essential features until the player encounters them, avoid splitting attention, and repeat in spaced, varied contexts.
- **Concrete settings & micro-insights:**
  - Hodent (GDC 2016): working memory span is about 5 items, more or less 2; many games fire multiple inputs at once during onboarding, such as an NPC talking while the player learns to drive.
  - Same talk: loading screens should stick to about 3 elements to process and focus on the why; players won't read or remember too much information.
  - Same talk: in Warframe, 80% of all players kept playing after one hour, meaning about 20% were lost during the first-time experience, in a successful free-to-play game.
  - Roblox onboarding techniques: contextual (just-in-time) tutorials trigger on normal play, such as entering a new zone or picking up a weapon; in Squishmallows the combination-station tutorial triggers when the player has two identical Squishmallows, because teaching it earlier would be too long and forgotten.
  - Hodent: reminders work better spaced out and in varied contexts, for example shooting still targets, then moving, then partly occluded, then while dodging; a Fortnite tester could not remember how to open the craft screen about 20 minutes after learning it, so a recall hint was needed.
- **Trade-off:** Contextual teaching depends on players finding the feature; pair it with gentle guidance.
- **Sources:** [1](https://celiahodent.com/gamers-brain-ux-onboarding/) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/game-design/onboarding-techniques.md)
- **Linked challenges:** `pairs_with` `ch_tutorial_text_prompts_overlooked`: Both reduce reliance on early text instruction.; `pairs_with` `ch_roblox_onboarding_funnel_dropoff`: Early overload shows up as funnel drop-off.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.5.

### New players drop between onboarding steps and nobody knows which step loses them (`ch_roblox_onboarding_funnel_dropoff`)
- **Symptom:** Day 1 retention is weak, but it is unclear whether players quit at spawn, at the first action, or later in the tutorial.
- **Fix:** Define ordered steps from spawn to the first reward, log them server-side in the published game, find the step with the outsized drop, and add contextual guidance or restructure that step.
- **Concrete settings & micro-insights:**
  - Roblox funnel events doc: events can only be sent from the server and in published games; they can't be sent from the client or Studio.
  - Same doc, Plant example: the onboarding funnel chart shows a 70% drop-off between 'In Farm' (step 1) and 'Plant Seed' (step 2), the largest drop-off. Suggested fixes: add contextual indicators to direct users to plant seeds, or design a new-user experience that requires planting and growing a plant before exploring the rest of the game.
  - Same doc: if a step is skipped, earlier steps automatically complete; if step 3 is logged without steps 1 or 2, the funnel considers steps 1 and 2 completed. Repeated steps count only the first instance.
  - Same doc: add server-side validation before logging steps reported by the client through a RemoteEvent, to stop exploiters sending invalid data.
  - GameRebellion: compare each step's drop with its neighbours, not with the start; the step that loses far more than the steps around it is where players quit. Retention only says that players left, not where.
  - Roblox onboarding doc: Day 1 retention is gauged by how many players make it through the FTUE funnel; Experiments can A/B test specific tutorial steps.
- **Trade-off:** Funnels show where players leave, not why; watch play sessions or interview players before redesigning the step.
- **Sources:** [1](https://create.roblox.com/docs/production/analytics/funnel-events) [2](https://gamerebellion.com/resources/blog/where-players-quit) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/game-design/onboarding.md)
- **Linked challenges:** `verifies` `design_ftue_60s`: Funnel steps measure whether the first-minute FTUE holds players.; `pairs_with` `ch_timed_hint_delay`: A drop at one step points to where a delayed hint belongs.; `pairs_with` `ch_roblox_discovery_early_bounce`: Early quits also feed discovery signals.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### Short first sessions hurt Roblox discovery, and playtime metrics are capped (`ch_roblox_discovery_early_bounce`)
- **Symptom:** A game gets impressions but few plays turn into longer sessions, and discovery stays low.
- **Fix:** Make the first minute deliver the core action and a clear goal, track bounce in the under-60-second and 61-180-second bands, and remember playtime per user is capped.
- **Concrete settings & micro-insights:**
  - Roblox discovery doc: first play bounce rate is the rate at which users leave after a short play session. It is a negative signal; high bounce rates suggest players aren't finding enough to stay engaged early in their session.
  - Same doc: the bounce rate is reported as a '< 60 seconds' average rate and a '61-180 seconds' average rate.
  - Same doc: playtime per user has a maximum of 60 minutes per user, per game, per day.
  - Roblox core loops doc: without progression, a game becomes repetitive; the core loop is the most repeated set of actions and needs a progression engine.
  - Linking bounce bands to specific loop changes is a design inference; the doc names the signal, not a fix threshold.
- **Trade-off:** Optimizing the first minute can front-load rewards and flatten later pacing.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/discovery.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/game-design/core-loops.md)
- **Linked challenges:** `pairs_with` `ch_roblox_onboarding_funnel_dropoff`: Funnel steps locate the early exits that bounce counts.; `pairs_with` `ch_spawn_first_seconds_orientation`: The first seconds shape whether a new player stays.; `pairs_with` `ch_core_systems_content_order`: Early engagement depends on a proven core loop.; `pairs_with` `ch_roblox_kids_select_publish`: Hypothesis: audience restrictions for younger players may change which discovery signals matter. Not verified.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### Death or failure sends the player through lives, loading or long respawns, and they quit (`ch_instant_retry_after_failure`)
- **Symptom:** Players stop after repeated deaths because each failure costs time, progress or a loading screen.
- **Fix:** Remove lives where failure is the learning loop, reset in place without loading, keep music playing, accept input at once, keep levels short and the goal in sight, and place checkpoints close to the hard part.
- **Concrete settings & micro-insights:**
  - Super Meat Boy postmortem (Team Meat): at its core the idea was basic: remove lives, reduce respawn time, keep the levels short and keep the goal always in sight. They added constant positive feedback, and even death became something to enjoy through the replay of past deaths.
  - Second Nature instant retry: reset in place without loading, keep the music playing, accept input at once; target under 1 s from failure to control (Super Meat Boy, Celeste, Hotline Miami). Skip death speeches after the first time.
  - Second Nature checkpoints: save just before each challenge, after any story or slow section; 20 to 60 s of play between them; Celeste saves on every screen.
  - Hodent (GDC 2016): avoid punishing states during onboarding unless punishment is the main pillar; players who die or struggle during onboarding are less likely to retain, based on Fortnite alpha analytics.
- **Trade-off:** Cheap failure reduces tension; games built on risk may want a real cost, but not during learning.
- **Sources:** [1](https://www.gamedeveloper.com/audio/postmortem-team-meat-s-i-super-meat-boy-i-) [2](https://secondnature.sunilpai.dev/) [3](https://celiahodent.com/gamers-brain-ux-onboarding/)
- **Linked challenges:** `pairs_with` `ch_difficulty_assist`: Fast retry and assists both keep stuck players playing.; `pairs_with` `ch_platformer_forgiveness`: Forgiveness reduces unfair deaths; retry reduces the cost of fair ones.; `pairs_with` `ch_contextual_tutorial_timing`: Punishment during learning lowers retention.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.5.

### Hidden dynamic difficulty is discovered and feels patronizing or exploitable (`ch_hidden_dda_backlash`)
- **Symptom:** Players notice the game easing off or punishing success, feel cheated, or deliberately play badly to lower difficulty.
- **Fix:** Let players choose difficulty or turn adjustment off, consider showing the current difficulty, keep adjustments narrow and between encounters, and make harder states tougher opponents rather than weaker player stats.
- **Concrete settings & micro-insights:**
  - Ernest Adams (Designer's Notebook): the number one reason to think twice about DDA, especially if it can't be switched off, is that many players feel patronized when they discover a game is going easy on them, and some enjoy beating a very difficult game even if it means dying 500 times.
  - Same article: players can learn to exploit DDA by pretending to be worse than they are. Also: make the game harder by beefing up the opposition, not by weakening the player.
  - Game Changers (Saltsman): invisible algorithmic DDA can make hardcore players feel a sense of dishonesty or betrayal, and it is reactive, needing a stretch of poor play before it adjusts.
  - Same article, God Hand: the skull meter shows the actual difficulty; it rises as the player beats thugs and falls as thugs beat the player. There are 4 difficulty levels, the final labeled 'DIE!'. The visible system keeps the player informed of what they are up against.
  - Second Nature adaptive pressure: adjust drops, enemy accuracy or numbers within narrow limits, up to plus or minus 20%, changing between encounters (Resident Evil 4, Left 4 Dead). If players can see it, they will game it or feel insulted.
- **Trade-off:** Visible difficulty can be gamed and breaks immersion for some players; hidden difficulty preserves flow but risks distrust.
- **Sources:** [1](https://www.gamedeveloper.com/design/the-designer-s-notebook-difficulty-modes-and-dynamic-difficulty-adjustment) [2](https://www.gamedeveloper.com/design/game-changers-dynamic-difficulty) [3](https://secondnature.sunilpai.dev/)
- **Linked challenges:** `pairs_with` `ch_difficulty_assist`: Player-chosen assists avoid secret adjustment.; `pairs_with` `ch_pacing_director`: Directors adjust pressure and face the same visibility trade-off.; `pairs_with` `ch_rubber_banding_noticeable`: Racing catch-up is a visible-to-players form of DDA.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.55.

### Racing catch-up keeps races close but punishes skillful play and invites exploits (`ch_rubber_banding_noticeable`)
- **Symptom:** Skilled players lose late to catch-up items, or players learn to hang back on purpose.
- **Fix:** Limit AI speed changes, weight strong items toward trailing racers without guaranteeing them, ease catch-up near the finish, and test whether the best strategy is to avoid first place.
- **Concrete settings & micro-insights:**
  - Game Changers (Saltsman): Mario Kart rubber banding modulates CPU speed, sometimes to extremes, and gives last place a much better chance of a massively powerful item. Benefits: accessible, keeps battles frequent, easy to implement.
  - Same article: the downsides are that it is easily exploitable and frequently punishes skillful play. In the Wii iteration, a player in first place at the start of the final lap will get hit by a blue shell or other devastating items, so the best strategy is to be in second place at the start of the final lap.
  - Second Nature: adjust rival speed by distance, within limits, and give stronger items to those behind; up to plus or minus 5 to 8% speed (Mario Kart). Players spot it when leads vanish. Ease it off near the finish.
  - Wikipedia: Mario Kart items are distributed based on position; a driver near the bottom is likely to get an item that boosts speed or slows opponents, while first or second place rarely gets them.
- **Trade-off:** Less catch-up rewards skill but can leave weaker players far behind and bored.
- **Sources:** [1](https://www.gamedeveloper.com/design/game-changers-dynamic-difficulty) [2](https://secondnature.sunilpai.dev/) [3](https://en.wikipedia.org/wiki/Rubberband_effect)
- **Linked challenges:** `pairs_with` `ch_hidden_dda_backlash`: Both are difficulty adjustments players may notice and resent.; `pairs_with` `ch_pacing_director`: Catch-up shapes race pacing.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.52.

### Currency piles up or runs dry because sources and sinks are unbalanced or the value chain breaks (`ch_economy_sink_source_tautness`)
- **Symptom:** Players hoard currency with nothing to buy, cannot afford basics, or stop caring about rewards.
- **Fix:** Draw the value chain, mark sources and sinks, size sinks slightly above sources, and check that every resource leads toward a motivation the player cares about.
- **Concrete settings & micro-insights:**
  - Lostgarden (Value Chains): when balancing sources and sinks, you typically want the sinks to be a little larger than the sources.
  - Same article: if the chain is broken, imbalanced or obfuscated, players will stop finding value in the early steps of the chain.
  - Same article: players in a creative mode with abundant resources find this intrinsically rewarding and don't need the careful scaffolding of motivations that a taut value chain provides; most players benefit from practicing an activity long enough to know they enjoy it.
  - Notation: a minus marks consumption (a sink), a plus marks production (a source), and ampersand marks inputs that are all required.
  - No single sink-to-source ratio is given; 'a little larger' is the stated guidance.
- **Trade-off:** Taut economies keep motivation but can feel grindy; creative or sandbox modes may deliberately remove scarcity.
- **Sources:** [1](https://lostgarden.com/2021/12/12/value-chains/)
- **Linked challenges:** `pairs_with` `ch_idle_cost_growth_curve`: Idle costs are a recurring sink against production.; `requires` `ch_core_systems_content_order`: Economy belongs to the systems layer after the core is proven.; `pairs_with` `qr_save_data`: Currency integrity depends on save and economy data handling.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.5.

### Idle or incremental upgrades get cheap too fast or stall because cost growth is mistuned (`ch_idle_cost_growth_curve`)
- **Symptom:** Players buy everything quickly and run out of goals, or wait too long for the next upgrade.
- **Fix:** Model cost as base cost times growth rate to the power of owned, compare it with production, and tune the growth rate so purchase intervals stay engaging.
- **Concrete settings & micro-insights:**
  - Pecorella (Game Developer, The Math of Idle Games, Part I): cost of next = cost_base x rate_growth^owned; production_total = (production_base x owned) x multipliers.
  - Same article, AdVenture Capitalist Lemonade Stands: rate_growth = 1.07, cost_base = 4, production_base = 1.67/sec. Owning 10 stands, the next costs 4 x 1.07^10 = 7.87, and production is 16.7/sec.
  - Same article footnote: the base cost is technically 3.738, since the first one is free.
  - Cost grows exponentially with owned count while base production grows linearly, so waiting time per purchase rises unless multipliers intervene (follows from the formulas).
- **Trade-off:** Higher growth rates stretch progression but can create walls; lower rates speed progress but exhaust content.
- **Sources:** [1](https://www.gamedeveloper.com/design/the-math-of-idle-games-part-i)
- **Linked challenges:** `pairs_with` `ch_economy_sink_source_tautness`: Upgrade costs act as sinks against production sources.; `pairs_with` `ch_core_systems_content_order`: Idle progression is a systems-layer loop.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.55.

### Wave 4 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Write the greybox pass condition before the playtest, for example four of five fresh players replaying at least twice without prompting.
- Before killing a greybox, add minimum feedback; missing animation made 0.5 s weight pauses feel like lag in Awesomenauts.
- Spawn players facing the route; they are usually holding forward and need a few seconds to orient.
- Prefer in-world visual cues over text prompts; delay hints until after most players succeed (Plant example: highlight at 11 s when most succeed within 10 s).
- Read onboarding funnels by comparing each step with its neighbours; Plant showed a 70% drop between step 1 and step 2.
- Instant retry: remove lives, reset in place, under 1 s from failure to control.
- Hidden DDA can feel patronizing and be exploited; visible or optional difficulty preserves trust.
- Keep sinks a little larger than sources; idle next-cost = cost_base x rate_growth^owned.

## Subdomain Synopses & Meta-Thoughts

Category-level synthesis written by the subdomain leads and domain stewards over the Wave 4 worker findings. Each synopsis explains the recurring mechanism behind a group of challenges; each meta-thought records the design principle or process lesson that follows. Hypotheses are labelled and remain untested until a playtest or field report confirms them.

### Core loop, greybox gates and early engagement

**Nodes:** `ch_greybox_kill_gate_criteria`, `ch_greybox_placeholder_feedback_bias`, `ch_core_systems_content_order`, `ch_roblox_discovery_early_bounce`

A greybox gate is only useful if the pass rule is written first and the prototype is judged with enough feedback to be fair. Game Designers Hub suggests three to five fresh players, recording goal understanding, voluntary replay and stuck points, with an example pass condition of four of five players replaying at least twice without prompting, written before the session. Second Nature says to stay in plain shapes for 1 to 2 weeks until people play by choice, and to watch about 5 new players per round in silence. Placeholder bias cuts the other way: Awesomenauts' 0.5 s jump and landing pauses felt like lag without animation and were removed, and Joost estimates about 80% of a gun's impact comes from graphics and sound. Debug readouts can also change how testers play. Build order follows risk: core, then one system at a time, then content, though a new system can send the team back to the core. On Roblox, first play bounce rate is a negative discovery signal measured under 60 seconds and at 61 to 180 seconds, and playtime per user is capped at 60 minutes per user, per game, per day.

**Meta-thought:** The greybox decision has two failure directions: keeping a loop nobody replays, and killing a loop that only lacked readable feedback. A gate should therefore record both the written pass condition and whether minimum feedback (flash, temporary sound, simple animation, non-debug UI) was present. Early-session discovery signals make the first minute part of loop validation on Roblox, but the discovery doc names the signal without giving a fix threshold, so linking bounce bands to specific loop changes remains an inference.

### First-time user experience: spawn, tutorials, hints and funnels

**Nodes:** `ch_spawn_first_seconds_orientation`, `ch_tutorial_text_prompts_overlooked`, `ch_timed_hint_delay`, `ch_contextual_tutorial_timing`, `ch_roblox_onboarding_funnel_dropoff`

FTUE problems cluster in the first seconds and in how instructions are delivered. Players need a few seconds to orient at spawn and are more likely than not holding forward, so spawns should not force turns, drops or walks past needed items. Text prompts are easily overlooked and often skipped; Roblox recommends in-world visuals, such as Color or Die's sign in the line of sight and Hello Kitty Cafe's spotlighted button. Hints should wait until most players would have succeeded: in the Plant example, if most press the button within 10 seconds, a highlight at 11 seconds helps the rest, and the delay can be A/B tested at 5 versus 10 seconds. Contextual tutorials teach when the feature is first needed, as Squishmallows does when the player holds two identical Squishmallows. Hodent notes working memory span of about 5 items plus or minus 2, says 3 items is the maximum while learning, and reports that 80% of Warframe players kept playing after one hour. Funnels locate the leak: Roblox's Plant chart shows a 70% drop-off between 'In Farm' and 'Plant Seed', and funnel events are server-only in published games.

**Meta-thought:** The FTUE sources agree on timing more than on content: show less, show it where the player is looking, and show extra help only after the player has had a chance to act. A useful steward rule is to pair every tutorial element with a trigger condition and a funnel step, so a drop at one step points to a specific cue rather than a general 'improve onboarding' task. Funnel data says where players leave, not why, so observation stays necessary.

### Failure cost, difficulty adjustment, racing catch-up and economy curves

**Nodes:** `ch_instant_retry_after_failure`, `ch_hidden_dda_backlash`, `ch_rubber_banding_noticeable`, `ch_economy_sink_source_tautness`, `ch_idle_cost_growth_curve`

Balance here is about how failure, challenge and resources feel over repeated attempts. Super Meat Boy's postmortem reduces failure cost to four moves: remove lives, reduce respawn time, keep levels short and keep the goal in sight; Second Nature targets under 1 s from failure to control and checkpoints 20 to 60 s apart. Hidden DDA has a trust cost: Adams says many players feel patronized when a game goes easy on them and that players can exploit DDA by pretending to be worse, and advises making the game harder by beefing up the opposition rather than weakening the player. God Hand instead shows a difficulty meter with 4 levels, the last labeled 'DIE!'. Mario Kart rubber banding is accessible but exploitable: in the Wii version the best strategy could be second place at the start of the final lap; Second Nature suggests catch-up within plus or minus 5 to 8% speed, eased near the finish. Economies stay motivating when sinks are a little larger than sources (Lostgarden). Idle costs grow as cost_base times rate_growth to the power of owned; AdVenture Capitalist lemonade stands use 1.07, base cost 4 and 1.67/sec.

**Meta-thought:** Across failure, difficulty and economy, players react to whether the system feels honest and whether effort still matters. Fast retry keeps failure cheap without changing the rules; hidden adjustment changes the rules without telling the player; catch-up can invert the reward for skill; sinks keep rewards meaningful. The design choice is not whether to help, but whether the help is chosen, visible, or secret, and whether it removes the value of playing well.

### Cross-domain links

Typed edges that connect this domain to other domains after the Wave 4 merge. Hypothesis links are untested.

- `ch_core_systems_content_order` (D02) **pairs_with** `proto_17_simplification_5step` (router): Both remove work that the core loop does not need.
- `ch_economy_sink_source_tautness` (D02) **pairs_with** `qr_save_data` (router): Currency integrity depends on save and economy data handling.
- `ch_greybox_kill_gate_criteria` (D02) **pairs_with** `ch_scope_one_page` (D01): The scope's definition of done sets the gate.
- `ch_greybox_kill_gate_criteria` (D02) **verifies** `sub_d02_loop` (router): Playtest gate for the core loop.
- `ch_greybox_placeholder_feedback_bias` (D02) **pairs_with** `ch_feel_words_to_tuning_parameters` (D01): Feedback timing shapes feel words like snappy.
- `ch_greybox_placeholder_feedback_bias` (D02) **pairs_with** `ch_hit_impact` (D10): Impact feedback is part of what testers judge.
- `ch_horror_tension_release_pacing` (D03) **pairs_with** `ch_pacing_director` (D02): Pacing direction across genres.
- `ch_instant_retry_after_failure` (D02) **pairs_with** `ch_platformer_forgiveness` (D03): Forgiveness reduces unfair deaths; retry reduces the cost of fair ones.
- `ch_roblox_discovery_early_bounce` (D02) **pairs_with** `ch_roblox_kids_select_publish` (D16): Hypothesis: audience restrictions for younger players may change which discovery signals matter. Not verified.
- `ch_roblox_onboarding_funnel_dropoff` (D02) **verifies** `design_ftue_60s` (router): Funnel steps measure whether the first-minute FTUE holds players.
- `ch_spawn_first_seconds_orientation` (D02) **pairs_with** `ch_level_wayfinding_readability` (D07): Spawn framing is the first wayfinding cue.
- `ch_spawn_first_seconds_orientation` (D02) **requires** `proto_05_playtest_legibility` (router): Spawn sightline check.
- `ch_tutorial_text_prompts_overlooked` (D02) **pairs_with** `ch_level_wayfinding_readability` (D07): In-world cues guide without text.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_start_new_game`, `qr_playtest_ready` (Triggers A & B).
- **Detailed References:** [ROBLOX_LIFECYCLE_OUTLINE.md](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md) · [GENERAL_GAMING_LIFECYCLE.md](../../lifecycle/GENERAL_GAMING_LIFECYCLE.md) · [DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md) · [economy_sim.luau](../../engines/roblox/templates/tests/economy_sim.luau)
- **Challenge Nodes:** `ch_pacing_director`, `ch_difficulty_assist` (look up with `scripts/qr.py --id` or `--neighbors`).
