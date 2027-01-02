# D02 — Game Design & Player Experience

> **Scope:** Making the first 60 seconds unmistakable, the core loop genuinely fun in greybox, and progression balanced by math rather than guesswork.

## 1. Subdomains
- **Core Loop & First-Principles Fun:** action → feedback → reward → escalation.
- **60-Second FTUE (First-Time User Experience):** players know what to do within 5 seconds of spawning, with zero wall-of-text tutorials.
- **Difficulty Curve, Pacing & Rewards:** scripted progression tables and retention hooks.
- **Greybox Fun Validation:** Junior Curiosity (diverge on ≥2–3 loop variants) → Senior Rigor (kill-gate in greybox before spending time on polish).

- **Game Greatness, Narrative Craft & Honest Player Resonance (D02.6):** what elevates a glitch-free game into an unforgettable one — causal *"because / but"* quest and chapter beats instead of flat *"and then"* chains, *in medias res* openings (scenes over lore dumps), emotional contrast and pacing valleys, environmental storytelling/subtext, relatable human-scale stakes, and earned curiosity gaps with real payoffs. **Strict ethics guardrail:** honest, healthy engagement only — never dark patterns, FOMO pressure on kids, punishing streaks, fake scarcity, or undisclosed paid randomness.
- **Game Ethos & Genre-Mood Priors (Protocol 24):** the principles behind a game's ethos, tagged by genre and mood, chosen likelihood-first and then tested; see [GAME_ETHOS.md](../GAME_ETHOS.md) and [OUTCOME_FEEDBACK.md](../OUTCOME_FEEDBACK.md) (`ch_genre_mood_ethos_mismatch`, `ch_ethos_metrics_reward_pressure_mechanics`).

## 2. Smart Defaults (Silent)
- Never start art polish until the greybox core loop is playable and fun.
- Run all progression, drop-rate, and economy math through scripts (Protocol 1 — no mental arithmetic).
- Give every player an immediate sightline from spawn to the main objective.
- **5-Step Simplification (Protocol 17):** question every feature → delete mechanics, menus, and currencies the core loop does not need → simplify what remains → speed up the playable loop → automate last. Every extra tap, menu, or tutorial wall between the player and the fun is a flaw to remove.
- **Story Plan Before More Areas (§6.15):** after the first polished cell, agree on the hero's goal, opposition, the question that keeps the player going, twist and ending, side quests, and difficulty rewards; keep it retellable in one minute; then split it into cells, one cell per chapter, before building more ([CROSS_ENGINE §6.15](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#615-polish-one-complete-cell-then-multiply-it-waves-plain-words-feedback-and-parallel-copies-vetted-december-28-2026)).
- Respawn or retry immediately and offer an opt-in assist rather than a hidden punishment (`ch_difficulty_assist`).
- **Game-loop gate (no glitches, then loops, then visuals):** after the glitch self-checks pass and before polish, the nested loops (core verb, session, meta) must pass `python3 scripts/check_game_loop.py`; see [Game Loop Design](../../playbooks/game-loop-design.md).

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

### Wave 6 challenge nodes (27)

Merged from the Wave 6 parallel research streams (December 29, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### After a retry each pickup scores more than before (Godot signal connections pile up) (`ch_godot_retry_duplicate_signal_connections`)
- **Symptom:** The first run scores normally, but after dying and retrying each coin or kill gives two points, then three, and the score climbs far too fast.
- **Fix:** Connect a named method rather than a lambda to long-lived signals such as autoloads, because Godot removes method connections when the connecting node is freed. If a lambda is required, connect in _enter_tree and disconnect in _exit_tree, or guard with is_connected before connecting.
- **Concrete settings & micro-insights:**
  - Cause: the level connects a lambda to an autoload signal in _ready every time the level starts; connections pile up and each coin fires the handler once per connection.
  - Godot warns about duplicate connections of the same method but not about duplicate lambda connections, so the bug is silent.
  - Self-check: print the autoload signal's get_connections().size(), restart or retry the level five times, and assert the count is unchanged; then collect one coin and assert the score rises by exactly the per-coin value.
  - Source is a Bugnet worked example that states the game, players and reports are made up while the bug is common and the fix real; treat as a practitioner write-up, not a measured incident.
- **Trade-off:** Lambdas are convenient for inline handlers but are not cleaned up by node lifetime the way method connections are.
- **Sources:** [1](https://bugnet.io/blog/coins-count-double-after-retry-godot-signal-investigation)
- **Linked challenges:** `pairs_with` `ch_instant_retry_after_failure`: Instant retry multiplies how often level setup runs.; `pairs_with` `ch_browser_restart_listener_leak`: Same restart-leak pattern for DOM listeners.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.55.

### A browser game gets slower and reacts many times per key press after repeated restarts (`ch_browser_restart_listener_leak`)
- **Symptom:** The game gets laggier the more times it is restarted, and one key press makes the character jump or shoot several times.
- **Fix:** Create one AbortController per run and pass its signal to every addEventListener of that run; abort the previous controller when a new run starts. Clear intervals and timeouts created by the run in the same place.
- **Concrete settings & micro-insights:**
  - Cause: keydown listener added each run and never removed; after 20 deaths one key runs the handler 20 times.
  - Self-check: instrument the handler with a counter, start 50 runs, press one key once, and assert the handler ran exactly once; also assert active interval count returns to the baseline.
  - Source is a Bugnet worked example that states the game, players and reports are made up while the bug is common and the fix real; treat as a practitioner write-up, not a measured incident.
- **Trade-off:** A single global listener registered once avoids the leak entirely but must route input to whichever run state is current.
- **Sources:** [1](https://bugnet.io/blog/game-gets-slower-with-every-restart-investigation)
- **Linked challenges:** `pairs_with` `ch_instant_retry_after_failure`: Fast retries repeat run setup.; `pairs_with` `ch_godot_retry_duplicate_signal_connections`: Same class of per-restart subscription leak.; `same_root_cause` `fm_godot_csharp_lambda_event_cannot_unsubscribe`: Listeners that are never removed pile up across restarts or scene changes.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.5.

### Items or upgrades from the last run are still there when a new run starts (`ch_run_state_shared_mutable_default`)
- **Symptom:** Starting a new run, the hero already holds items or upgrades from the previous run.
- **Fix:** Never use a mutable object as a default argument or class attribute for per-run state. Use a None default and create a new list inside, or dataclass field(default_factory=list); copy shared templates explicitly.
- **Concrete settings & micro-insights:**
  - Cause: the default list is created once and shared across all instances.
  - Self-check: create a hero, append an item, then assert a newly created Hero().items == []; repeat after a simulated new run.
  - Static check: search generated code for default arguments '= []' and '= {}' and for mutable class attributes used as per-run state.
  - Source is a Bugnet worked example that states the game, players and reports are made up while the bug is common and the fix real; treat as a practitioner write-up, not a measured incident.
- **Trade-off:** Shared defaults are harmless for read-only constants; the risk is only when code mutates them.
- **Sources:** [1](https://bugnet.io/blog/items-from-last-run-still-there-python-investigation)
- **Linked challenges:** `pairs_with` `ch_instant_retry_after_failure`: New runs must reset per-run state.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.4.

### A counter or objective stops updating in the second level or after a retry (Unity static event) (`ch_unity_static_event_stale_listener_next_level`)
- **Symptom:** Collecting items updates the counter in level 1, but in level 2 or after a retry the counter stays at zero and the goal cannot be completed.
- **Fix:** Subscribe in OnEnable and unsubscribe in OnDisable, using a named method so the same delegate can be removed. If Enter Play Mode Options disables domain reload, reset static events with RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration).
- **Concrete settings & micro-insights:**
  - Cause: static event keeps a reference to a destroyed level-1 counter; invoking it throws and stops the remaining listeners, so the level-2 counter never receives the event.
  - Self-check: play level 1, go to level 2 and collect one item; die, retry and collect one item; assert the counter increments and the console has no MissingReferenceException.
  - Source is a Bugnet worked example that states the game, players and reports are made up while the bug is common and the fix real; treat as a practitioner write-up, not a measured incident.
- **Trade-off:** Static events are simple global buses but outlive scenes, so every subscriber must manage its own lifetime.
- **Sources:** [1](https://bugnet.io/blog/error-only-in-the-second-level-unity-event-investigation)
- **Linked challenges:** `pairs_with` `ch_godot_retry_duplicate_signal_connections`: Subscription lifetime across reloads.; `same_root_cause` `ch_unity_static_state_persists_domain_reload_off`: Static events that outlive their subscribers, here across levels rather than Play mode sessions.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.55.

### Upgrades or unlocks persist while testing in the editor but reset for players in the build (`ch_unity_scriptableobject_progress_lost_in_build`)
- **Symptom:** In testing, upgrades carry over between sessions, but players report that every upgrade is gone after restarting the game.
- **Fix:** Use ScriptableObjects only for design-time data. Store player progress in a serializable object written as JSON under Application.persistentDataPath, and load it at startup.
- **Concrete settings & micro-insights:**
  - Cause: progress written into the asset; the editor keeps asset changes after play mode, the build reloads the asset.
  - An asset modified during editor play can be saved and shipped with upgraded values, so new players start with unlocks.
  - Self-check: run the exported build, buy an upgrade, quit, relaunch and assert the upgrade is still owned; also assert the shipped asset values equal the design defaults.
  - Source is a Bugnet worked example that states the game, players and reports are made up while the bug is common and the fix real; treat as a practitioner write-up, not a measured incident.
- **Trade-off:** ScriptableObject state is handy for quick prototypes but hides the missing save system until export.
- **Sources:** [1](https://bugnet.io/blog/upgrades-save-in-editor-but-not-in-build-unity-investigation)
- **Linked challenges:** `pairs_with` `ch_save_storage_location_traps`: Where the save file lives also decides whether it survives.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.5.

### Saved inventory or unlocks are missing after loading even though the save file contains them (Godot JSON) (`ch_godot_json_save_numeric_keys_lost`)
- **Symptom:** The player saved with 12 potions and loads with none, but picking up one potion afterwards works.
- **Fix:** Normalize the parsed data in one function directly after JSON.parse_string: convert numeric keys with int(key) and amounts with int(value). Alternatively use FileAccess.store_var/get_var, leaving get_var's object-decoding option off, or use string names as keys from the start.
- **Concrete settings & micro-insights:**
  - Observed after load: keys changed from numbers to text and amounts gained a decimal point, for example { 3: 12 } became { "3": 12.0 }.
  - After one pickup the bag held both "3" and 3, and the next save wrote the same key twice.
  - Self-check: save, load and assert load_state(path) == state with a full bag, an empty bag and a Vector2 position; plain JSON also turns Vector2 into text.
  - Leave get_var's second parameter alone: allowing objects means a save from someone else could run code.
  - Source is a Bugnet worked example that states the game, players and reports are made up while the bug is common and the fix real; treat as a practitioner write-up, not a measured incident.
- **Trade-off:** JSON is readable and portable; store_var preserves types but is Godot-specific and binary.
- **Sources:** [1](https://bugnet.io/blog/items-missing-after-loading-a-save-godot-json-investigation)
- **Linked challenges:** `pairs_with` `ch_save_schema_versioning`: Load-time normalization belongs with save migrations.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.6.

### Browser game progress disappears after about a week away, mostly on Safari and iPhone (`ch_browser_save_safari_seven_day_eviction`)
- **Symptom:** A player returns after a holiday and their whole farm or progress is gone, with no error.
- **Fix:** Keep a copy outside browser storage: an account with server storage, or a save code the player can copy and paste. Encode with TextEncoder before base64 so non-ASCII names work; offer a file download for saves above about 50 KB. Tell players on the save screen that Safari may delete saves after a week without a visit.
- **Concrete settings & micro-insights:**
  - No error occurs: the game looks for a save, finds none and starts a new game.
  - A tester who plays daily cannot reproduce it; compare the time since the last visit and the browser.
  - A web app added to the Home Screen is counted separately and is affected far less. navigator.storage.persist() asks the browser to keep data, but the browser decides.
  - Games embedded on itch.io run in a frame on another domain, where storage rules are stricter; test the embedded page in Safari.
  - Self-check: export a save code, delete the site's data, reload, import the code and assert the state matches; repeat with a save containing an accented name.
  - Source is a Bugnet worked example that states the game, players and reports are made up while the bug is common and the fix real; treat as a practitioner write-up, not a measured incident.
- **Trade-off:** Save codes are cheap but rely on the player copying them; server accounts are reliable but need backend and sign-in.
- **Sources:** [1](https://bugnet.io/blog/browser-game-progress-gone-after-a-week-investigation)
- **Linked challenges:** `pairs_with` `ch_web_save_on_hidden_not_unload`: Browser save timing and storage limits.; `pairs_with` `ch_save_storage_location_traps`: Storage location decides persistence.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.6.

### Daily reward can be claimed twice, then not at all, and streaks break for players in some time zones (`ch_daily_reward_utc_day_boundary`)
- **Symptom:** The daily reward resets in the middle of the afternoon for some players, can be claimed twice, and streaks break.
- **Fix:** For single-player daily rewards compute the day from the local calendar date; for a shared daily challenge use one global UTC midnight and show a countdown. Compare calendar days, not a 24-hour difference, so daylight saving changes do not shift the boundary.
- **Concrete settings & micro-insights:**
  - Cause: toISOString() returns UTC; a Los Angeles evening is already the next UTC day.
  - Self-check: run the claim logic with the clock set to late evening in America/Los_Angeles, Asia/Tokyo and Europe/London, and across a daylight saving change; assert one claim per local day and that the streak survives.
  - Source is a Bugnet worked example that states the game, players and reports are made up while the bug is common and the fix real; treat as a practitioner write-up, not a measured incident.
- **Trade-off:** Local days feel fair to each player; a global UTC reset keeps shared challenges synchronized.
- **Sources:** [1](https://bugnet.io/blog/daily-reward-given-twice-then-not-at-all-investigation)
- **Linked challenges:** `pairs_with` `ch_browser_save_safari_seven_day_eviction`: Both are retention features that lose or duplicate progress through storage and time handling.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.55.

### Level select or chapter list is empty in the downloaded game but full in the editor (Godot export) (`ch_level_select_empty_in_exported_build`)
- **Symptom:** The level select page shows only a back button and no levels, for everyone who downloaded the game.
- **Fix:** When listing files, trim the .remap suffix before checking the extension and skip duplicates. From Godot 4.4, ResourceLoader.list_directory returns the original names. For control over order and titles, keep the level list in a resource file instead of scanning a folder.
- **Concrete settings & micro-insights:**
  - Printed names: editor level_01.tscn, exported level_01.tscn.remap; load() still works because Godot follows the pointer, only name-reading code breaks.
  - Images and sounds appear as .import files after export, for example icon.png.import.
  - An empty list caused no error, so nothing was reported automatically.
  - Self-check: export headless (godot --headless --export-release), run the exported build, count levels at startup and assert the count equals the expected number and is not zero.
  - Source is a Bugnet worked example that states the game, players and reports are made up while the bug is common and the fix real; treat as a practitioner write-up, not a measured incident.
- **Trade-off:** Folder scanning picks up new levels automatically but depends on export file names; an explicit list is stable but must be maintained.
- **Sources:** [1](https://bugnet.io/blog/level-list-empty-in-exported-godot-game-investigation)
- **Linked challenges:** `pairs_with` `ch_unity_scriptableobject_progress_lost_in_build`: Both work in the editor and fail only in the exported build.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.6.

### Choosing between variants of the same core loop without a test that separates skill from decoration (`ch_loop_variant_skill_outcome_test`)
- **Symptom:** A prototype loop looks fine but plays itself, is solved at random, or repeats the same content.
- **Fix:** Prototype two or three variants quickly, including on paper. Keep the variant where different skill levels produce different outcomes, where small patterns chain well, and where new content arrives before repetition; cut mechanics that do not change outcomes.
- **Concrete settings & micro-insights:**
  - LD43 QUELTRIS postmortem: pushing whole columns made most moves match at random because seven pieces change; paper prototypes of side-push variants were still too easy; rotating 2x2 groups felt fun even before matching.
  - Same postmortem: small tetromino patterns beat large 4x5 or 6x6 runes because chaining smaller patterns felt better; equal square counts keep assembly probability similar.
  - Come Closer, It's Cold design post: 'If a mechanic doesn't change outcomes at different skill levels, it's decoration.' The first build was a screensaver; passive sparks, an eternal-fire win and click-to-stoke were removed.
  - Same post: tuning used a simulation bench of 300 to 500 Monte Carlo runs per pass; Night 1 introductory and Night 5 intentionally near 0% for careless play.
  - GMTK 2025 RROD postmortem: a first Gyruss-like concept needed 9 loops and was judged boring because players want new content; it was dropped after about 5 hours.
  - Design evidence only; it does not by itself prevent technical failures.
- **Trade-off:** Fast variant comparison finds a better loop, but jam timelines limit how many variants can be tested.
- **Sources:** [1](https://0xc0de.fr/2018/12/21/ld43-post-mortem.html) [2](https://itch.io/blog/1562441/designing-come-closer-its-cold-what-we-burned-down-to-find-the-game) [3](https://itch.io/blog/1004428/gmtk-2025-postmortem-red-ring-of-death)
- **Linked challenges:** `pairs_with` `ch_greybox_kill_gate_criteria`: Kill-gate criteria decide whether a variant survives.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.4.

### No baseline for judging whether a Roblox first session completes the core loop early enough (`ch_roblox_first_session_loop_retention_benchmarks`)
- **Symptom:** A creator cannot tell whether early exits come from the loop, onboarding or performance, and has no comparison numbers.
- **Fix:** Track completion of each core-loop step, get players to the fun in five minutes or less, end the first loop with a moment of joy, and compare D1 and first-session minute-by-minute retention against published medians before changing the loop.
- **Concrete settings & micro-insights:**
  - Roblox retention doc: D1 is the percentage of new users who come back after their first visit; improve it through the core loop, FTUE and performance; track completion of each core-loop step.
  - Roblox engagement doc: get users into the fun within the first five minutes and avoid long tutorials; the New User First Session Retention chart shows how many new users are still playing X minutes after first join.
  - Roblox onboarding doc: D1 is gauged by players who make it through the FTUE funnel; Experiments can A/B test tutorial steps.
  - GameAnalytics 2026 Roblox Benchmark Report (500+ titles with 1M+ MAU, August 2025 to July 2026): median D1 10.3%, D7 1.6%, D30 0.5%; D1 p75 to p90 12.9% to 15.9%.
  - Same report: median game session length 9.8 minutes, p90 14.7, p99 21.1; median 1.56 game sessions per player per day.
  - Gap: no DevForum thread correlating first-session loop completion with D1 retention was readable because DevForum and archive snapshots are blocked.
- **Trade-off:** Benchmarks from large titles may not fit small new games; use them as context, not targets.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/analytics/retention.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/analytics/engagement.md) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/game-design/onboarding.md) [4](https://www.gameanalytics.com/reports/2026-roblox-report)
- **Linked challenges:** `pairs_with` `ch_roblox_onboarding_funnel_dropoff`: Funnel steps show where the first loop loses players.; `verifies` `design_ftue_60s`: Early fun supports the first-minute FTUE goal.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.4.

### Tutorial prompts, highlights or dismissed hints come back or vanish after the player dies (Roblox respawn) (`ch_roblox_tutorial_gui_reset_on_respawn`)
- **Symptom:** After dying, the tutorial starts over, a hint the player closed pops up again, or the tutorial arrow disappears.
- **Fix:** Store tutorial step and dismissal in player data or a client module in PlayerScripts, not in GUI instances. Set ResetOnSpawn false and keep the ScreenGui a direct child of StarterGui if it must persist, or re-apply the saved step on CharacterAdded. Re-acquire GUI references after each respawn.
- **Concrete settings & micro-insights:**
  - On-screen containers doc: ResetOnSpawn determines whether the ScreenGui deletes itself and re-clones into PlayerGui every time the character respawns; it is true by default.
  - Same doc: a ScreenGui that is an indirect descendant of StarterGui, for example inside a Folder, resets; only ResetOnSpawn false and a direct descendant of StarterGui does not reset.
  - Players doc: if StarterGui.ResetPlayerGuiOnSpawn is true, all contents of PlayerGui are cleared and replaced from StarterGui on every respawn.
  - Self-check: in a Studio playtest, advance the tutorial one step, dismiss a hint, kill the character, wait for respawn, and assert the tutorial step is unchanged, the dismissed hint stays hidden and the current hint is visible; also assert PlayerGui has exactly one copy of each tutorial ScreenGui.
- **Trade-off:** Resetting UI on respawn gives a clean slate for per-life HUD, but tutorial and preference state must survive.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/ui/on-screen-containers.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ScreenGui.yaml) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/players/index.md)
- **Linked challenges:** `pairs_with` `ch_roblox_starter_script_respawn_lifecycle`: Respawn lifecycle decides which client code and GUI survive.; `pairs_with` `ch_obby_respawn_spawn_flash`: Respawn behavior in obbies.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### Menus or tutorial UI never appear when the game controls character spawning (Roblox CharacterAutoLoads) (`ch_roblox_ui_missing_until_character_loads`)
- **Symptom:** The player joins and sees no menu, HUD or tutorial, even though the UI exists in Studio.
- **Fix:** If the game sets Players.CharacterAutoLoads to false, call Player:LoadCharacterAsync() when the player should spawn, or create and parent the ScreenGui to PlayerGui from a LocalScript. Do not assume StarterGui has cloned before the character exists.
- **Concrete settings & micro-insights:**
  - Players doc: StarterGui contents automatically copy into PlayerGui when the character spawns; if CharacterAutoLoads is false, the character won't spawn and StarterGui contents won't copy over until LoadCharacterAsync is called.
  - Self-check: join a playtest and, before any character spawn, assert PlayerGui contains each expected ScreenGui or that the game is intentionally in a pre-spawn state; after spawn, assert each ScreenGui exists exactly once.
- **Trade-off:** Manual character loading enables lobbies and custom spawn flows but moves UI initialization responsibility to the game.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/players/index.md)
- **Linked challenges:** `pairs_with` `ch_roblox_starter_script_respawn_lifecycle`: Client container lifecycle.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### Tutorial spotlight or dim overlay makes the highlighted button impossible to press (`ch_tutorial_overlay_blocks_target_input`)
- **Symptom:** The tutorial says to press a highlighted button, but tapping or clicking it does nothing and the player cannot continue.
- **Fix:** Unity uGUI: disable Raycast Target on decorative Images and on Text or TextMeshProUGUI labels, or put the overlay under a CanvasGroup with blocksRaycasts false; alpha 0 alone still blocks. Godot: set decorative overlays to MOUSE_FILTER_IGNORE and containers that should pass input to MOUSE_FILTER_PASS; for a forced step, cover everything with input-consuming Controls except the target, or set non-target controls to IGNORE and the target group to STOP.
- **Concrete settings & micro-insights:**
  - Unity: the EventSystem sends pointer events to the topmost object under the cursor; an element with Raycast Target and no handler consumes the event silently.
  - Unity: Text and TextMeshProUGUI have Raycast Target enabled by default; CanvasGroup.interactable false grays out controls but still blocks raycasts, while blocksRaycasts false lets them pass.
  - Godot forum thread on forcing interaction during a tutorial: a transparent Control on top of elements consumes input, leaving one uncovered; another reply toggles mouse_filter between IGNORE and STOP per tutorial group.
  - Godot issue 84696: buttons with PROCESS_MODE_DISABLED still respond to hover and focus, because GUI input is separate from processing; disabling process mode does not disable buttons.
  - Self-check: for each tutorial step, raycast or simulate a click at the center of the highlighted target and assert the target receives it and the step advances; assert clicks outside the target do not trigger other controls; add a timeout that logs a softlock if a step does not advance.
- **Trade-off:** Blocking everything except the target forces the lesson but turns any overlay mistake into a softlock; non-blocking hints avoid softlocks but players can wander.
- **Sources:** [1](https://bugnet.io/blog/fix-unity-ui-raycast-blocked) [2](https://unity.huh.how/ugui/input-issues.html) [3](https://bugnet.io/blog/fix-godot-control-mouse-filter-pass-blocking-button-clicks) [4](https://forum.godotengine.org/t/how-to-disable-input-to-parts-of-screen-ui-during-game-tutorial-to-force-interaction/37472.json) [5](https://www.gitmemories.com/godotengine/godot/issues/84696)
- **Linked challenges:** `pairs_with` `ch_tutorial_text_prompts_overlooked`: Visual highlighting replaces text prompts but must stay clickable.; `pairs_with` `ch_timed_hint_delay`: Highlights used as timed hints.; `pairs_with` `ch_godot_mouse_filter_pass_vs_ignore`: Godot overlay Controls need mouse_filter Ignore so input reaches the target.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.6.

### Roblox onboarding funnel shows steps as completed that players skipped, or mixes old and new tutorial versions (`ch_roblox_onboarding_funnel_misleading_reads`)
- **Symptom:** The onboarding chart says most players finished early tutorial steps, yet many players clearly never did them, or the chart changes oddly after a tutorial update.
- **Fix:** Log each step only when it actually happens, on the server, and log a separate event for skips instead of logging the last step. Validate client-reported step numbers on the server. After changing steps, set the dashboard date range to start after the change.
- **Concrete settings & micro-insights:**
  - Funnel events doc: if step 3 is logged without steps 1 or 2, the funnel considers steps 1 and 2 completed.
  - Same doc: repeated steps are ignored by the funnel but still logged and count toward the global rate limit.
  - Same doc: filters only apply to the first step of the funnel; funnels display by cohort.
  - Same doc: if a date range includes a funnel step update, a warning displays on the relevant step.
  - Same doc: validate client-sent steps on the server, for example reject a step above the maximum, to protect funnels from exploiters.
  - Self-check: in a test session, complete steps out of order and press skip; assert the logged events match the steps actually performed and that skip is recorded as its own event; assert no client step above the maximum is logged.
- **Trade-off:** Auto-completing skipped steps keeps funnels monotonic but hides skipped or out-of-order tutorial steps.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/analytics/funnel-events.md)
- **Linked challenges:** `pairs_with` `ch_roblox_onboarding_funnel_dropoff`: Drop-off reading depends on correctly logged steps.; `pairs_with` `ch_tutorial_skip_completion_evidence`: Skip behavior changes what funnel steps mean.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.6.

### Tutorial highlights stop appearing when many are used, or cause hitches when toggled by adding and removing (`ch_roblox_tutorial_highlight_limits_and_rebuilds`)
- **Symptom:** The glow around the tutorial target sometimes does not show, or the game hitches each time a hint appears or disappears.
- **Fix:** Keep a small pool of Highlight instances, move them by setting Adornee, and show or hide them with Enabled or transparency instead of creating and destroying them. Use DepthMode AlwaysOnTop when the target can be behind walls.
- **Concrete settings & micro-insights:**
  - Highlighting doc: Studio only displays 255 simultaneous Highlight instances on the client at a time; additional instances are silently ignored.
  - Same doc: adding or removing a Highlight can cause a geometry rebuilding step that might lead to performance spikes; changing properties is lightweight.
  - Same doc: the first Highlight rendered incurs most of the cost, up to 1 millisecond of GPU time on mobile; on mobile, highlights cost more when they cover more of the screen.
  - Self-check: count enabled Highlight instances on the client during the tutorial and assert the count stays well below 255; count Highlight InstanceAdded/Removed events during a tutorial run and assert hints toggle without creating or destroying instances.
- **Trade-off:** AlwaysOnTop makes targets easy to find but shows them through walls.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/effects/highlighting.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/game-design/onboarding-techniques.md)
- **Linked challenges:** `pairs_with` `ch_tutorial_text_prompts_overlooked`: Highlights are a visual alternative to text.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.55.

### A tutorial action works on PC but not on phone or controller (Roblox prompts and action buttons) (`ch_roblox_tutorial_actions_mobile_gamepad`)
- **Symptom:** On a phone the tutorial says to interact, but there is no button to tap, or a mobile action button is missing.
- **Fix:** Prefer default ProximityPrompt UI, which provides touch and gamepad activation; if Style is Custom, build and test the touch button yourself. Keep the number of ContextActionService touch buttons at or below 7, and unbind actions that are no longer needed. Test the tutorial with touch and gamepad emulation.
- **Concrete settings & micro-insights:**
  - ProximityPrompt reference: ClickablePrompt false prevents click/tap activation except on mobile.
  - ProximityPrompt reference: Style Custom provides no default UI.
  - ContextActionService reference: a maximum of 7 touch buttons can be created through BindAction; touch buttons are parented to ContextButtonFrame inside a ScreenGui named ContextActionGui.
  - ProximityPrompt defaults: keyboard E, gamepad ButtonX.
  - DevForum reports about custom prompts not working on mobile were seen only as search snippets because DevForum is blocked; not verified.
  - Self-check: run the tutorial in Studio device emulation for a phone and a gamepad; for each taught interaction assert an activatable prompt or touch button exists and that completing it advances the tutorial; assert bound touch buttons are 7 or fewer.
- **Trade-off:** Custom prompt UI allows branding but must reimplement device-specific activation.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ProximityPrompt.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ContextActionService.yaml) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/tutorials/use-case-tutorials/ui/proximity-prompts.md)
- **Linked challenges:** `pairs_with` `ch_roblox_touch_drag_enters_gui`: Touch input differences on Roblox UI.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.55.

### Players skip or ignore tutorials, and completion differs widely between games (`ch_tutorial_skip_completion_evidence`)
- **Symptom:** Many new players skip the tutorial or click through text, and some never use the help button.
- **Fix:** Keep tutorials short, contextual and visual; allow skipping; make sure skipping or ignoring the tutorial cannot block later progression; measure completion per step.
- **Concrete settings & micro-insights:**
  - Thermometers Puzzles, Game Developer behavior analysis of 50,128 Android players: tutorial Done was reached by 58% of players attempting the tutorial; many who did not complete it still played a few levels.
  - Andersen et al., CHI 2012, over 45,000 players: tutorials increased play time by as much as 29% and progress by as much as 75% in the complex game Foldit, with no significant engagement improvement in the simpler games; only 31% of Refraction players who had the help button ever used it.
  - devtodev tutorial dynamics (vendor guidance): examples of 75% and 40% passing the tutorial, with 70-80% described as optimal.
  - Roblox onboarding techniques: players generally don't like to read instructions and skip through text prompts to get to gameplay.
  - Come Closer design post: 'Players skip text. Always.'
  - Gap: no telemetry fraction specific to Roblox tutorials was verified; DevForum was not reachable.
- **Trade-off:** Forcing tutorials guarantees exposure but annoys players who skip; optional tutorials respect skippers but leave some players untaught.
- **Sources:** [1](https://www.gamedeveloper.com/business/behavior-analysis-of-50-000-mobile-players) [2](https://grail.cs.washington.edu/projects/game-abtesting/chi2012/) [3](https://devtodev.com/resources/articles/how-to-optimize-your-game-tutorial) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/game-design/onboarding-techniques.md) [5](https://itch.io/blog/1562441/designing-come-closer-its-cold-what-we-burned-down-to-find-the-game)
- **Linked challenges:** `pairs_with` `ch_tutorial_text_prompts_overlooked`: Skipped text prompts.; `pairs_with` `ch_contextual_tutorial_timing`: Contextual tutorials reduce unwanted instruction.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.4.

### Mobile gesture hints either nag players or never appear when the player is stuck (`ch_mobile_gesture_hint_repeat_rules`)
- **Symptom:** A hand animation keeps showing after the player already swiped, or a stuck player never gets a hint.
- **Fix:** Show a gesture hint only if the gesture has not been performed; dismiss it when the taught gesture is detected; repeat it only when the player stalls; teach one interaction at a time.
- **Concrete settings & micro-insights:**
  - Material Design gesture education (archived): show only to users who have not performed the gesture; for a critical gesture, up to two prompts in first-run experience and up to two times in distinct sessions; most prompts once; the indicator pauses then disappears once the gesture is detected.
  - Unity playable ads best practices: teach with one visual hint then remove it; repeat the hint only if the player stalls; players should understand the core mechanic within the first 3 to 5 seconds.
  - Invisible tutorials (Game Developer): if a player does not move for 5 to 10 seconds, they probably do not understand movement.
  - No verified numeric hint delay specific to mobile gesture tutorials beyond these ranges.
- **Trade-off:** Frequent hints help stuck players but annoy those who already know the gesture.
- **Sources:** [1](https://material.io/archive/guidelines/growth-communications/gesture-education.html) [2](https://docs.unity.com/acquire/en-us/manual/playable-ads-best-practices) [3](https://www.gamedeveloper.com/design/methods-of-creating-invisible-tutorials)
- **Linked challenges:** `pairs_with` `ch_timed_hint_delay`: Hint delay timing.; `pairs_with` `ch_tutorial_overlay_blocks_target_input`: Hint overlays must not block the gesture.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.35.

### VR first-time tutorial overwhelms newcomers or lets them skip lessons by accident (`ch_vr_onboarding_lesson_state`)
- **Symptom:** New VR players do not know which button to press, finish a tutorial step without learning it, or feel sick early.
- **Fix:** Focus the intro on tools and controls and move advanced lessons later; show controller models pointing at the required input; disable irrelevant mechanics until the lesson; store completion per lesson; offer comfort settings before the first unavoidable locomotion; default to teleport and snap turning.
- **Concrete settings & micro-insights:**
  - Homeworld VR tutorial case (Josh Squires): dialogue-only instructions were hard for VR newcomers; focusing the intro on controls decreased tutorial completion time by about 10 minutes; accidental completion skipped learning; demo mission completion went from 1/10 before to 8/8 after.
  - exoa VR onboarding: timeouts should trigger assistance, not silent success; store completion per lesson, not one tutorial-complete flag; prevent stale input from completing the next lesson.
  - XR Interaction Toolkit examples locomotion setup: defaults are continuous movement on the left hand and teleportation plus snap turning on the right; instant locomotion is the most comfortable for most users.
  - nullstud.io: teleport and snap turning on by default, smooth opt-in; teach pause and exit in the first minute.
  - Self-check: drive each lesson with simulated input, including a stale press held from the previous lesson, and assert the next lesson does not complete; assert saved completion is tracked per lesson.
- **Trade-off:** Locking mechanics until a lesson is done prevents accidental skips but reduces freedom.
- **Sources:** [1](https://www.joshsquiresdesign.com/homeworld-vast-reaches-tutorial) [2](https://exoa.dev/blog/vr-xr-onboarding-in-unity) [3](https://raw.githubusercontent.com/Unity-Technologies/XR-Interaction-Toolkit-Examples/main/Documentation/LocomotionSetup.md) [4](https://nullstud.io/blog/vr-motion-sickness/)
- **Linked challenges:** `pairs_with` `ch_vr_snap_turn_angle_options`: Snap turn comfort options.; `pairs_with` `ch_vr_teleport_fade_duration`: Teleport comfort.; `pairs_with` `ch_vr_grab_interactable_setup_requirements`: Grab lessons fail if grab setup is incomplete.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.5.

### A VR tutorial tells the player to grab an object, but the object cannot be picked up (`ch_vr_grab_interactable_setup_requirements`)
- **Symptom:** The tutorial says to pick up an object, but grabbing it does nothing and the player cannot continue.
- **Fix:** Add a Rigidbody and a non-trigger Collider to every grab interactable, make mesh colliders convex, make sure the interactable and interactor Interaction Layer Masks overlap, and keep Throw On Detach only when the Rigidbody is not kinematic.
- **Concrete settings & micro-insights:**
  - XR Grab Interactable docs: Rigidbody is required for all grab interactables; Collider is required for all interactables; mesh colliders must be convex.
  - Same docs: if the Colliders list is empty, any child colliders are used.
  - Same docs: Throw On Detach requires the Rigidbody not to be isKinematic.
  - Self-check: for each object a tutorial step asks the player to grab, assert it has an XRGrabInteractable, a Rigidbody and at least one enabled collider, and that its interaction layers overlap a player interactor; add a timeout that offers an alternate way past the step.
- **Trade-off:** Requiring physics components is strict but keeps grabbing predictable.
- **Sources:** [1](https://raw.githubusercontent.com/needle-mirror/com.unity.xr.interaction.toolkit/master/Documentation~/xr-grab-interactable.md)
- **Linked challenges:** `pairs_with` `ch_vr_onboarding_lesson_state`: Grab lessons in VR onboarding.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.5.

### The player dies, the picture freezes and the death or retry screen never appears (Unity time scale) (`ch_unity_death_screen_timescale_softlock`)
- **Symptom:** After dying the game freezes and nothing happens; sometimes the next level starts frozen.
- **Fix:** Use WaitForSecondsRealtime for delays while time is stopped, set animators to Unscaled Time, and use unscaledDeltaTime for UI motion. Reset Time.timeScale to 1 in the scene loader before loading a retry or the next level.
- **Concrete settings & micro-insights:**
  - Also stopped at scale 0: Invoke, FixedUpdate, normal animators and particles.
  - A boss freeze that restored scale with WaitForSeconds never fired if the hero died during the freeze.
  - Self-check: die by the boss, die during a freeze effect, die while pause opens, and with scale forced to 0; assert the death screen appears each time and that a retry starts with timeScale 1.
  - Watchdog: if timeScale is 0 and no pause menu is open for more than 5 seconds of unscaled time, log it and restore the scale.
  - Source is a Bugnet worked example that states the game, players and reports are made up while the bug is common and the fix real; treat as a practitioner write-up, not a measured incident.
- **Trade-off:** Freezing time gives dramatic deaths but couples every timer to the time scale.
- **Sources:** [1](https://bugnet.io/blog/death-screen-never-appears-unity-time-scale-investigation)
- **Linked challenges:** `pairs_with` `ch_instant_retry_after_failure`: Retry must return control quickly.; `pairs_with` `ch_levelup_choice_pause_semantics`: Pause semantics for menus.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.5.

### After quitting to the menu from pause, the main menu does not respond (Godot pause) (`ch_godot_pause_survives_scene_change_menu_frozen`)
- **Symptom:** The player pauses, quits to the main menu, and the menu buttons do not react.
- **Fix:** Set get_tree().paused = false before change_scene, and route every scene change through one function that also resets Engine.time_scale = 1.0 and the mouse mode.
- **Concrete settings & micro-insights:**
  - Self-check: take every exit path (pause quit, game over, victory, disconnect, load from pause), then press a menu button and start a new game; assert the tree is not paused and the button responds.
  - Source is a Bugnet worked example that states the game, players and reports are made up while the bug is common and the fix real; treat as a practitioner write-up, not a measured incident.
- **Trade-off:** A global pause flag is simple but leaks across scenes unless every exit resets it.
- **Sources:** [1](https://bugnet.io/blog/main-menu-frozen-after-quitting-from-pause-godot-investigation)
- **Linked challenges:** `pairs_with` `ch_godot_pause_timer_default`: Pause behavior of timers and menus.; `pairs_with` `ch_levelup_choice_pause_semantics`: Pause semantics.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.45.

### Respawning at a checkpoint brings back collected items, or respawn fires again and again (`ch_checkpoint_respawn_resets_or_repeats`)
- **Symptom:** After falling, the coins the player already collected are back, doors are closed again, or the player keeps respawning over and over.
- **Fix:** Respawn by moving only the player to the checkpoint and resetting player values such as velocity, rather than reloading the scene. If the scene must reload, keep the checkpoint position in an autoload. Guard fall handling with a dying flag so respawn starts only once.
- **Concrete settings & micro-insights:**
  - UhiyamaLab checkpoint basics: reloading the scene rebuilds everything, so collected coins are back and opened doors close again.
  - Same source: reset velocity to zero so falling speed is not carried over, and reset other per-life values such as remaining double jumps.
  - Same source: the fall check is true every frame while past the line, so set a dying flag and exit early while it is set.
  - Same source: to restore coins and still restart from the flag, keep the respawn position in an Autoload, which survives a reload.
  - Self-check: collect a coin, open a door, reach a checkpoint, fall, and assert the player is at the checkpoint, the coin count is unchanged, the door stays open and respawn ran exactly once.
- **Trade-off:** Reloading is simpler and fully resets the world; moving only the player preserves world state but needs explicit per-life resets.
- **Sources:** [1](https://uhiyama-lab.com/en/notes/godot/checkpoint-respawn-system/)
- **Linked challenges:** `pairs_with` `ch_obby_checkpoint_stage_order`: Checkpoint ordering.; `pairs_with` `ch_instant_retry_after_failure`: Cheap retries.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.5.

### Roblox checkpoint is touched but the player respawns at the start or somewhere else (`ch_roblox_checkpoint_respawnlocation_ignored`)
- **Symptom:** The player reaches a checkpoint, dies, and is sent back to the beginning.
- **Fix:** Place checkpoint SpawnLocations in Workspace, set Neutral true unless teams are used, and assign player.RespawnLocation on touch from the server. Alternatively move the character with PivotTo.
- **Concrete settings & micro-insights:**
  - Player.RespawnLocation reference: the SpawnLocation must be a descendant of Workspace, and its TeamColor must match the player's TeamColor or its Neutral property must be true.
  - Spawn and respawn tutorial: in a game with checkpoints, use Player.RespawnLocation to specify where players respawn after health reaches zero.
  - Self-check: for every checkpoint SpawnLocation assert it is under Workspace and Neutral or team-matched; simulate touching checkpoint N, kill the character and assert it respawns at checkpoint N.
- **Trade-off:** Team-based spawns support team games but add a matching condition to checkpoints.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Player.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/tutorials/curriculums/gameplay-scripting/spawn-respawn.md)
- **Linked challenges:** `pairs_with` `ch_obby_checkpoint_stage_order`: Checkpoint stage order in obbies.; `pairs_with` `ch_obby_respawn_spawn_flash`: Respawn presentation.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.55.

### A sudden difficulty spike or long boss runback makes players quit (`ch_difficulty_spike_checkpoint_spacing_evidence`)
- **Symptom:** Players die far more on one level or boss than on its neighbours and stop playing.
- **Fix:** Measure deaths per level start and attempts per boss, look for levels far above their neighbours, ease those, and keep respawn close enough that retries stay quick.
- **Concrete settings & micro-insights:**
  - Shadow Blade platformer analytics (Game Developer): Level Difficulty = total player deaths in level / total level starts; ideal sawtooth across chapters; level 14 had a high drop and sudden high difficulty.
  - Elden Ring one-year figures via Den of Geek: 5.9 billion boss attempts; Malenia 329 million, Margit 281 million, Limgrave Tree Sentinel 277 million; attempts are not deaths.
  - Dan Felder: difficult runbacks of 30 to 60 seconds can be engaging; early Hollow Knight runbacks can be trivial tedium.
  - Design evidence; checkpoint correctness is covered by the checkpoint failure-mode nodes.
- **Trade-off:** Long runbacks can build mastery but cost time and patience.
- **Sources:** [1](https://www.gamedeveloper.com/design/closing-the-loop-validating-design-decisions-using-player-data-for-a-platformer) [2](https://www.denofgeek.com/games/elden-ring-developers-deadliest-boss-fight-numbers/) [3](https://danfelder.net/2017/12/31/designing-for-mastery-the-case-for-annoying-checkpoints/)
- **Linked challenges:** `pairs_with` `ch_difficulty_assist`: Assist options for spikes.; `pairs_with` `ch_boss_telegraph_fairness`: Fair boss difficulty.; `pairs_with` `ch_checkpoint_respawn_resets_or_repeats`: Checkpoint state bugs.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.35.

### Discovery changes are misread because signals use moving windows, first-session cohorts and capped playtime (`ch_roblox_discovery_signal_windows_and_session_caps`)
- **Symptom:** A creator changes session length or onboarding and cannot tell whether discovery responded.
- **Fix:** Compare discovery signals over their moving windows, separate organic Home first sessions from other traffic, and remember playtime per user is capped at 60 minutes per day.
- **Concrete settings & micro-insights:**
  - Discovery FAQ: play through rate and first play bounce only measure users acquired organically from Home recommendations in their first session.
  - Same FAQ: signals use a moving window, with no penalty for initially poor performance; new games do not wait 28 days.
  - Same FAQ: an impression drop typically follows a drop in play through rate, play days and playtime, and an increase in bounce.
  - Discovery doc: playtime per user has a maximum of 60 minutes per user, per game, per day.
  - Gap: DevForum threads linking session length changes to discovery outcomes were not reachable.
- **Trade-off:** Moving windows smooth noise but delay visible effects of changes.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/discovery-faq.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/discovery.md)
- **Linked challenges:** `pairs_with` `ch_roblox_discovery_early_bounce`: Bounce bands.; `pairs_with` `liveops_discovery_config`: Discovery configuration.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.4.

### Wave 6 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Retry and restart leaks: connect methods rather than lambdas to long-lived Godot signals, abort per-run browser listeners, unsubscribe Unity static events in OnDisable, and avoid shared mutable defaults for per-run state; test by repeating the loop and comparing counts with the first run.
- Roblox tutorial UI: ScreenGui ResetOnSpawn is true by default and indirect descendants of StarterGui reset anyway; StarterGui copies only when the character spawns.
- Tutorial overlays must not block the highlighted target: disable Raycast Target on Unity decorations, use MOUSE_FILTER_IGNORE on Godot decorations.
- Roblox funnels auto-complete earlier steps when a later step is logged; log skips separately.
- Global time scale and paused flags survive scene changes; reset them in one scene changer.
- Checkpoints should move only the player or keep state outside the scene; Roblox RespawnLocation requires a Workspace SpawnLocation that is Neutral or team-matched.

### Wave 7 challenge nodes (1)

Merged from the Wave 7 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Players see the world popping in before the game is ready (`fm_roblox_default_loading_screen_removed_too_early`)
- **Symptom:** At the start, the player sees unfinished scenery loading in instead of a loading screen.
- **Failure class:** build_publish_toolchain
- **Root cause:** The default loading screen is removed before the game shows its own, or content in ReplicatedFirst causes the default screen to be removed after a few seconds while the world is still loading.
- **Fix:** Remove the default loading screen only when showing a replacement, and keep the replacement until essential assets are ready; let players skip after a timeout.
- **Self-check (runtime):** Record the join sequence and check a loading screen covers the view until the starting area is loaded. Pass when: No unfinished world is visible before the game is ready.
- **Concrete settings & micro-insights:**
  - If any object is placed in ReplicatedFirst, the default loading screen is removed after a few seconds even if RemoveDefaultLoadingScreen was not called.
  - Preload essential assets, not the entire world.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ReplicatedFirst.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ContentProvider.yaml)
- **Linked challenges:** `pairs_with` `ch_roblox_boot_replication_order`: Startup replication order.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### Wave 8 challenge nodes (8)

Merged from the Wave 8 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### After leaving a paused game, the next scene never updates (`fm_game_level_pause_survives_scene_switch`)
- **Symptom:** I pause or finish, go to another screen, and nothing moves or responds there.
- **Failure class:** script_errors
- **Root cause:** A pause held by the game or tree is global state. A scene change replaces scenes but does not clear that pause, so the next scene stays frozen.
- **Fix:** Resume the game before or while switching scenes, for example if the game is paused call resume in the scene-switch helper. Keep scene-level pause separate from game-level pause.
- **Signals:** update lifecycle method does NOT run again; game.pause called by TestScene before swithing scenes
- **Self-check (runtime):** Pause the game, switch to each other scene through every exit path, and check that the new scene's update runs and responds to input. Pass when: Every scene reached from a paused state updates and responds.
- **Concrete settings & micro-insights:**
  - Phaser forum, solved, 'update not working after restart a scene': update did not run after switching because game.pause had been called by the scene before switching; the fix resumed the game in the reset helper when pGame.isPaused.
  - Phaser scenes skill: a paused Scene doesn't update and takes no input, but still renders; a sleeping Scene doesn't update or render and keeps its state.
- **Trade-off:** Resuming automatically can unpause a game the player meant to keep paused; resume only on transitions that leave the paused screen.
- **Sources:** [1](https://phaser.discourse.group/t/update-not-working-after-restart-a-scene/14310.json) [2](https://raw.githubusercontent.com/phaserjs/phaser/master/skills/scenes/SKILL.md)
- **Linked challenges:** `same_root_cause` `ch_godot_pause_survives_scene_change_menu_frozen`: Same principle on Godot: the tree stays paused after changing scenes.; `same_root_cause` `fm_sounds_keep_playing_after_scene_switch_shared_audio_engine`: State owned above the scene survives a scene switch unless cleaned up.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.55.

### The retry or resume button does nothing because the game is paused and the button pauses with it (`fm_menu_button_inherits_paused_processing`)
- **Symptom:** I die or pause, the menu appears, but clicking Retry or Resume does nothing.
- **Failure class:** script_errors
- **Root cause:** Pausing stops processing for nodes that inherit the paused state. A menu shown while paused inherits that state unless it opts out, so its buttons never receive input.
- **Fix:** Set the pause or game-over menu root, or each button, to process mode Always or When Paused, so it still receives input while the tree is paused. Unpause before reloading or changing scenes.
- **Signals:** button wasn't even having it's click registered; buttons won't work; Process Mode
- **Self-check (runtime):** Trigger death and pause, then click each menu button in the shown menu and check that its action happens. Statically, check the process mode of each menu root shown while paused. Pass when: Every button on a menu shown while paused responds.
- **Concrete settings & micro-insights:**
  - Godot forum, solved, Godot 4.2, Pong restart button: the click was not registered at all while the tree was paused; the accepted fix set the button's process mode to Always or When Paused.
  - Godot forum, solved, 'play again' button: if the game is paused the buttons won't work; set Node.process_mode to Always or When Paused on them or on a parent. If not paused, another Control may eat the click; Debugger > Misc shows the last clicked Control.
  - Godot forum, solved, Godot 4.5.1: setting the pause menu root to Always lets child buttons work while paused.
- **Trade-off:** Always also lets the node keep processing, which is fine for menus but wrong for gameplay nodes.
- **Sources:** [1](https://forum.godotengine.org/t/my-restart-button-wont-work/67889.json) [2](https://forum.godotengine.org/t/having-trouble-getting-a-play-again-button-in-my-menu-to-work-when-clicked/119230.json) [3](https://forum.godotengine.org/t/button-input-on-pause/129003.json)
- **Linked challenges:** `same_root_cause` `ch_godot_pause_survives_scene_change_menu_frozen`: Both leave menus unresponsive because of pause state, at different moments.; `same_root_cause` `fm_ui_blocked_by_noninteractive_overlay`: The other reason a shown button does nothing: another Control takes the click.; `pairs_with` `fm_control_itself_ignores_pointer`: A dead button may be paused rather than ignoring pointer input.; `pairs_with` `fm_ui_hit_test_gated_by_render_or_pointer_state`: Check pause state when a visible control receives no input.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.5.

### After dying, the player can still move, or dies again right after respawning (`fm_dead_actor_keeps_processing_or_overlapping`)
- **Symptom:** After I die, my character still moves around, or I come back and die again straight away.
- **Failure class:** script_errors
- **Root cause:** Death is a state change that must also stop the actor's inputs, processing and physical presence. Leaving any of them active lets the dead actor act or be hit again.
- **Fix:** On death, stop the player's processing and input (set_process, set_physics_process, set_process_input and set_process_unhandled_input false) and move it to a safe place away from hazards until respawn. Restore processing on respawn, and guard the death handler so it runs once.
- **Signals:** you can still move around; _on_body_entered fires again after respawn; Too far, won't kill player
- **Self-check (runtime):** Kill the player while holding a movement input and check it does not move during the death sequence. Respawn it several times next to hazards and count death events per life. Pass when: A dead player does not move, and each life produces at most one death.
- **Concrete settings & micro-insights:**
  - Godot forum, solved, Godot 4.3: the player could still move right after dying; set_block_signals did not stop movement. The accepted fix turned off process, physics process, input and unhandled input on death and turned them back on after reload.
  - Godot forum, solved, Godot 4.2: body_entered fired again after respawn, sometimes, with the player far from the asteroid at the second hit. The fix, from the tutorial, was to move the player to a safe place on death so it is not hit again at its old location.
  - Same thread: the second hit happened even though the player had set process_mode to disabled while dead, so disabling processing did not stop the overlap callback.
- **Trade-off:** Moving the dead player away can be visible unless it is hidden first.
- **Sources:** [1](https://forum.godotengine.org/t/death-and-respawn-all-in-one-but-buggin/133190.json) [2](https://forum.godotengine.org/t/on-body-entered-fires-again-after-respawn/64009.json)
- **Linked challenges:** `same_root_cause` `ch_godot_double_death_before_free`: Both cause death to be handled more than once.; `same_root_cause` `ch_checkpoint_respawn_resets_or_repeats`: That node guards repeated respawn with a dying flag.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.6.

### Claimed offline or idle earnings come back after restarting the game (`fm_offline_progress_timestamp_not_persisted_on_claim`)
- **Symptom:** I claimed my idle money, closed the game and opened it again right away, and the same money was waiting to be claimed again.
- **Failure class:** persistence_data_loss
- **Root cause:** Elapsed-time rewards are derived from a stored reference time, so if the reference time is advanced only in memory, the next launch recomputes the same interval and grants it again.
- **Fix:** When offline progress is claimed or recalculated, write the new reference timestamp to storage in the same step. On load, compute elapsed time from the saved timestamp, clamp negative elapsed time to zero, and cap the total.
- **Signals:** claim button shows the same amount after restart; offline cash claimed again
  - Variant (godot): Save user_lastplayed whenever lastplayed changes and on NOTIFICATION_APPLICATION_PAUSED; compute increments from the saved value.
- **Self-check (runtime):** Accumulate offline progress, claim it, save, restart the game immediately, and read the claimable amount; also restart without claiming and check the amount is unchanged. Pass when: After a claim and immediate restart the claimable amount is zero or only newly earned, and unclaimed progress is preserved.
- **Concrete settings & micro-insights:**
  - Godot forum 53171 (Godot 4.1, Android): after claiming, closing and reopening within seconds, the claim button showed the same amount as before; the reply said the latest last_played value was not being saved to user_lastplayed and should be updated on app exit or whenever it changes.
  - Same thread: the design paid every two minutes, including while not playing, capped at 21600 after 24 hours.
  - Godot forum 21101: the usual approach is to save the current time on quit and compare it with the current time on the next open.
- **Trade-off:** Saving the timestamp on every change adds writes; saving on claim and on pause is usually enough.
- **Sources:** [1](https://forum.godotengine.org/t/my-system-for-earning-cash-every-two-minutes-even-while-not-playing-the-game-isnt-working/53171.json) [2](https://forum.godotengine.org/t/how-to-handle-time-in-an-idle-game/21101.json)
- **Linked challenges:** `same_root_cause` `ch_idempotency_key_retry_grants`: A reward that can be granted again because its claimed state was not stored.
- **Evidence prior:** single practitioner report, validity 0.6, novelty 0.75.

### Daily rewards, offline earnings or cooldowns can be skipped or broken by changing the device clock (`fm_saved_cooldown_or_reward_trusts_device_clock`)
- **Symptom:** Someone changed the clock on their device and got the daily reward again, or my timer shows a strange negative time after the clock changed.
- **Failure class:** persistence_data_loss
- **Root cause:** Wall-clock time from the device is player-controlled input, so any saved cooldown or reward keyed to it can be moved forward or backward at will.
- **Fix:** For rewards with value, decide eligibility with server time (Roblox server os.time, a backend, or a trusted time source). For offline single-player, store UTC timestamps, clamp negative elapsed time to zero, remember the latest seen time, and use monotonic ticks only for timing within one session.
- **Signals:** daily reward claimed again after changing date; negative time left; clock changed
  - Variant (godot): Use UTC unix time for saved timestamps, clamp negative elapsed time, store the latest seen time, and fetch trusted time for valuable rewards.
  - Variant (unity): Save DateTime.UtcNow rather than local time for persisted cooldowns, and validate against server time when rewards matter.
- **Self-check (runtime):** Start a cooldown or daily reward, close the game, move the test device clock forward past the cooldown and relaunch, then move it back before the saved time and relaunch. For server-authoritative rewards, repeat with a modified client clock. Pass when: Forward changes do not grant server-authoritative rewards, and backward changes never produce negative timers or extra rewards.
- **Concrete settings & micro-insights:**
  - Godot Time docs: the _from_system methods use the system clock that the user can manually set, and results are subject to automatic adjustments by the user or the operating system; get_unix_time_from_system always uses UTC.
  - Godot forum 51934 (Godot 4): replies warned that closing the game, changing the date and reopening gives more daily rewards, and suggested an online time server for the harder, cheat-resistant version.
  - Godot forum 8549: a daily chest answer noted the approach assumes fair play and is susceptible to time hacks such as changing the system's clock.
  - Radiator Blog Unity cooldown: a saved system timestamp compared with DateTime.Now persists across restarts but is trivially bypassed by changing the clock; a more secure version would store it on a server.
  - Godot forum 53171: saving a newer last-played time than expected produced a negative earned amount, showing negative elapsed time must be handled.
- **Trade-off:** Server time needs connectivity; offline games can only make clock changes less rewarding, not impossible.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_time.rst) [2](https://forum.godotengine.org/t/how-i-make-daily-rewards-help/51934.json) [3](https://forum.godotengine.org/t/how-can-i-make-a-daily-rewards-system-in-gdscript/8549.json) [4](https://www.blog.radiator.debacle.us/2015/03/implementing-real-world-real-time.html) [5](https://forum.godotengine.org/t/my-system-for-earning-cash-every-two-minutes-even-while-not-playing-the-game-isnt-working/53171.json)
- **Linked challenges:** `same_root_cause` `ch_daily_reward_utc_day_boundary`: Both are daily reward timing errors, from different clock problems.; `pairs_with` `fm_offline_progress_timestamp_not_persisted_on_claim`: Other saved-timestamp reward bug.; `same_root_cause` `fm_reward_granted_from_client_trusted_time_or_state`: Clock or eligibility supplied by the player device can be forged.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.75, novelty 0.6.

### A cooldown or energy timer resets when the game is restarted (`fm_session_clock_used_for_persistent_cooldown`)
- **Symptom:** I closed the game during a cooldown and when I opened it again the cooldown had started over, or it was already finished.
- **Failure class:** persistence_data_loss
- **Root cause:** Session-relative clocks have no meaning across process launches, so persisting their values makes a saved cooldown restart or expire incorrectly.
- **Fix:** Store the UTC time when the cooldown ends, or the remaining seconds plus the UTC time of saving. On launch compute the remaining time from the current UTC time. Use session clocks only for timers that do not need to survive a restart.
- **Signals:** cooldown reset after restart; timer starts over when reopening
  - Variant (unity): Save the cooldown end as DateTime.UtcNow plus duration (for example with ToBinary) and compare with DateTime.UtcNow on load.
  - Variant (godot): Save Time.get_unix_time_from_system() timestamps for persistent cooldowns; use ticks only within a session.
- **Self-check (static):** Scan save code for cooldown or timer end values taken from Time.realtimeSinceStartup, Time.time, get_ticks_msec, os.clock or tick() without adding a wall-clock base. Then start a cooldown, restart the game and compare remaining time. Pass when: Every persisted cooldown is stored as an absolute timestamp or remaining time plus save time, and remaining time after restart matches elapsed real time.
- **Concrete settings & micro-insights:**
  - Unity docs: Time.realtimeSinceStartup is the real time in seconds since the game started, so it restarts from zero each launch.
  - Godot Time docs: get_ticks_usec and get_ticks_msec are monotonic and meant for precise time calculation, but they count from engine start.
  - Radiator Blog: real-world cooldown timers that persist even if the player restarts the program save a system timestamp and compare it on loading.
- **Trade-off:** Absolute timestamps survive restarts but depend on the device clock unless checked against server time.
- **Sources:** [1](https://docs.unity3d.com/6000.7/Documentation/ScriptReference/Time-realtimeSinceStartup.html) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_time.rst) [3](https://www.blog.radiator.debacle.us/2015/03/implementing-real-world-real-time.html)
- **Linked challenges:** `same_root_cause` `fm_saved_cooldown_or_reward_trusts_device_clock`: Persistent timers depend on which clock is saved.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Quest or progression counters jump ahead or roll back after a save retry or rejoin (`fm_progress_counter_delta_reapplied_on_retry`)
- **Symptom:** My quest says I killed more enemies than I did, or it went back to an earlier number after I rejoined.
- **Failure class:** persistence_data_loss
- **Root cause:** Increment operations depend on the previous value, so replaying them is not safe; absolute state writes are.
- **Fix:** Apply increments only to the in-memory profile, mark it dirty, and save the whole current counter values on a schedule, on completion, on leave and on shutdown. Never write increments as deltas to storage, and make any retry write the latest snapshot.
- **Signals:** quest counter too high after rejoin; quest progress rolled back
  - Variant (roblox): Dirty-flag write-behind of the profile snapshot every 30 seconds, immediate flush on quest completion, PlayerRemoving and BindToClose.
- **Self-check (runtime):** Increment a quest counter several times, force the save to fail and retry, then rejoin and compare the counter with the number of increments. Scan storage writes for delta updates to counters. Pass when: Counters equal the number of increments after retries and rejoins, and storage writes save absolute values.
- **Concrete settings & micro-insights:**
  - Roblox quest systems guide: an inventory write like {sword = 1} is idempotent, but kills = kills + 1 applied twice produces 2; a quest retry that re-applies a delta double-counts, and one that re-applies a stale snapshot rolls the player backward.
  - Same guide: increments mutate the in-memory profile and set a dirty flag; a loop flushes dirty profiles every 30 seconds, and BindToClose plus PlayerRemoving force a flush, bounding crash loss to the flush interval.
  - Same guide: quest completion gets an immediate forced flush because losing a completed reward is worse than losing one kill.
  - Same guide: objective counters lost between the last write and a disconnect are silently lost, for example 10 wolves showing as 3 after a crash.
- **Trade-off:** Snapshot saves write more data than deltas, but they are safe to retry.
- **Sources:** [1](https://simplified.media/guides/roblox-quest-systems)
- **Linked challenges:** `same_root_cause` `ch_roblox_datastore_ordered_retries`: Retries can restore stale data.; `pairs_with` `fm_roblox_datastore_throttle_queue_dropped`: Saving on intervals instead of every event.; `pairs_with` `ch_idempotency_key_retry_grants`: Retries need either idempotent writes or an idempotency key.
- **Evidence prior:** single practitioner report, validity 0.6, novelty 0.7.

### Dying or starting a new run wipes permanent unlocks or meta currency (`fm_run_reset_clears_persistent_meta_progress`)
- **Symptom:** I died and lost all the permanent upgrades and currency I had earned over many runs.
- **Failure class:** persistence_data_loss
- **Root cause:** A reset that clears all saved state cannot distinguish temporary run data from permanent progress when both share storage or reset paths.
- **Fix:** Store the active run in a run save that is deleted on death, and permanent currency, unlocks and achievements in a profile save that is only added to. On death, add the run's earned meta rewards to the profile and save it before deleting the run file.
- **Signals:** meta progression wiped on death; unlocks lost after new run
  - Variant (godot): Use run.save for the active run and profile.save for persistent meta; bank rewards into profile.save before deleting run.save.
- **Self-check (runtime):** Earn meta currency and unlocks, die or start a new run, restart the game, and check the profile values; repeat with a kill between banking and deleting the run. Pass when: Profile currency and unlocks never decrease on death or new run, and banked rewards survive a crash during the reset.
- **Concrete settings & micro-insights:**
  - Bugnet Godot fix: keep two separate saves, a volatile run save deleted on death and a persistent profile save that is only appended to; permadeath should erase the run, not the account.
  - Same article: on death, first add the run's meta currency to the profile and flush it, then delete the run file, so a crash mid-death cannot lose both.
  - Same article: audit death and game-over code for any call that touches profile data; the only profile write on death should be additive.
- **Trade-off:** Two saves need clear ownership of each field, but they prevent one reset from erasing long-term progress.
- **Sources:** [1](https://bugnet.io/blog/how-to-fix-permadeath-wiping-meta-progression-currency)
- **Linked challenges:** `pairs_with` `ch_atomic_save_write_recovery`: Banking order matters for crash safety.
- **Evidence prior:** single practitioner report, validity 0.6, novelty 0.7.

### Wave 8 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Persist cooldowns and offline rewards as UTC timestamps, save the timestamp when claiming, and treat the device clock as untrusted.
- Roguelite run resets must not clear the permanent profile.

### Wave 9 challenge nodes (2)

Merged from the Wave 9 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Loading screen waits forever at the end, or later loads never start, because scene activation is held (`fm_scene_activation_held_stalls_loading_and_queue`)
- **Symptom:** The loading bar stops near the end and the game never starts, or the next scene or unload never happens after a loading screen.
- **Failure class:** ui_scaling
- **Root cause:** An async load held before activation reports a fixed partial progress and never reports done, and it blocks every later async operation, so completion checks written for normal loads wait forever.
- **Fix:** Treat progress of 0.9 with allowSceneActivation false as loaded and waiting to activate. Finish the loading screen or wait for the player's continue input at that point, then set allowSceneActivation true, and keep waiting for isDone only after activation is allowed. Do not leave an operation with activation disabled if later async operations must run.
- **Signals:** stops AsyncOperation.progress at 0.9; AsyncOperation.isDone remains false; the AsyncOperation queue is stalled
  - Variant (unity): When progress >= 0.9 and activation is held, consider the scene loaded; set allowSceneActivation = true when ready, then wait for isDone before hiding the loading screen if the screen should cover activation.
- **Self-check (runtime):** Trigger every scene transition that uses a loading screen. Record progress and isDone of each load operation and whether allowSceneActivation is false. Add a timeout on the loading screen. Pass when: Every loading screen is dismissed within the timeout, no load sits at progress 0.9 with isDone false after the continue condition is met, and later async operations complete.
- **Concrete settings & micro-insights:**
  - Unity AsyncOperation.allowSceneActivation docs: when allowSceneActivation is false, Unity stops AsyncOperation.progress at 0.9, and AsyncOperation.isDone remains false; when allowSceneActivation is true, isDone can complete.
  - Same docs: while isDone is false, the AsyncOperation queue is stalled; if one allowSceneActivation is false and another operation such as SceneManager.UnloadSceneAsync initializes, Unity does not call the second until the first allowSceneActivation becomes true.
  - Same docs: recommended to set and use allowSceneActivation in coroutines; do not do so from a lifecycle callback like MonoBehaviour.Awake(), which only runs once, synchronously.
  - Same docs sample: waits while progress is below 0.9, shows 'Press the space bar to continue', and sets allowSceneActivation true on input.
- **Trade-off:** Holding activation lets the game show a continue prompt, but it blocks the async queue, so keep the hold short and never hold it across other loads.
- **Sources:** [1](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/AsyncOperation-allowSceneActivation.html)
- **Linked challenges:** `same_root_cause` `fm_scene_starts_before_shared_assets_loaded`: Both are loading-lifecycle ordering faults; this one is a held activation, the other is a scene starting too early.; `pairs_with` `fm_unity_scene_missing_from_scene_list_or_profile_override`: Two causes of a Unity scene transition that never arrives: a missing scene-list entry and held activation.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.7.

### Custom teleport loading screen shows but its animation, progress or dismiss logic never runs (`fm_teleport_loading_gui_scripts_do_not_run`)
- **Symptom:** Between places the loading screen appears frozen: the spinner does not spin and the progress text never changes.
- **Failure class:** ui_scaling
- **Root cause:** A GUI carried across a teleport is displayed without starting the scripts inside it, so behaviour that depends on those scripts never happens.
- **Fix:** Do not rely on scripts inside a teleport GUI. Use content that needs no script, or drive animation from outside the GUI before teleporting. After arriving, remove or replace the teleport screen from a LocalScript that runs in the destination place.
- **Signals:** Any scripts within the ScreenGui do not run
  - Variant (roblox): Keep teleport GUIs script-free, and clean up the screen from destination-place client code.
- **Self-check (static):** Find every SetTeleportGui call and the ScreenGui it passes. Check that ScreenGui for descendant LocalScript, Script or ModuleScript instances that drive animation, progress or removal. Pass when: No teleport GUI depends on scripts inside it, or the dependent behaviour is also provided without those scripts.
- **Concrete settings & micro-insights:**
  - Roblox teleport docs: a custom teleport screen is added by calling TeleportService:SetTeleportGui() on the client; any scripts within the ScreenGui do not run.
  - Roblox loading screens docs: custom join loading screens are LocalScripts in ReplicatedFirst, which replicates before anything else, and they wait for game.Loaded before destroying the screen.
- **Trade-off:** Static teleport screens are reliable but less lively; animated content must not depend on a script inside the GUI.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/teleport.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/players/loading-screens.md)
- **Linked challenges:** `pairs_with` `ch_roblox_teleport_init_failed_retry`: A failed teleport leaves players on the teleport screen; recovery should also clear it.; `same_root_cause` `fm_roblox_default_loading_screen_removed_too_early`: Both are loading-screen lifecycle problems in Roblox with different mechanisms.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.74.

### Wave 9 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Treat Unity async progress 0.9 with activation held as loaded, and never wait for isDone while activation is disabled.
- Teleport GUIs in Roblox do not run their scripts.


### Game-loop completeness gate

Added after Wave 11. Order of work: no glitches, then loops, then visuals. After the glitch self-checks pass and before finesse or visual polish, the bot fills in a nested loop spec (core verb, session, meta loop, economy, progression, escalation, choices, feedback, return hooks) and runs `python3 scripts/check_game_loop.py`. Full spec, Roblox data structures and creator cards: [Game Loop Design](../../playbooks/game-loop-design.md).

- **Players enjoy the first session but quit and never return because there is no meta loop** (`ch_loop_no_meta_players_quit_after_one_session`): persist progress that changes future options, show the next unlock, and let a loss bank something. Check: GL04, GL09, GL10.
- **Upgrade treadmill: every upgrade only raises numbers, so choices never change** (`ch_loop_upgrade_treadmill_numbers_only`): mix vertical power with horizontal options or verbs. Check: GL03.
- **Core verb feels dead because each use gives little or no feedback** (`ch_loop_core_verb_feels_dead_missing_feedback`): define feedback events and run the 5-minute reward-free test. Check: GL07, GL14.
- **Difficulty escalates only by inflating numbers, so later cycles feel the same but longer** (`ch_loop_escalation_by_number_inflation_only`): add new behaviors and tradeoffs. Check: GL08.
- **Session loop has no clear end, or every cycle repeats with no meaningful choice** (`ch_loop_session_without_end_or_choice`): give the session a start, goal and end, and one meaningful choice per cycle. Check: GL05, GL06, GL12.
- Enriched: `ch_economy_sink_source_tautness` (dead resources and sinks with no faucet; GL01, GL02), `fm_run_reset_clears_persistent_meta_progress` (lost meta progress breaks the return loop; linked to the DataStore and session-lock nodes), `ch_core_systems_content_order` (gate order), and in D03 `ch_survivors_loop_pacing` (nested-loop frame).
- Idea source (paraphrased): https://x.com/jasteinerman/status/2137911043787468819

#### Engagement patterns and ethical engagement

Added after Wave 12 from an engagement-pattern assessment (paraphrased). See [Game Loop Design, section 3a](../../playbooks/game-loop-design.md#3a-engagement-patterns-healthy-by-design).

- **Risky choices are pointless: the safe route pays the same, or the risk is hidden until it is too late** (`ch_risk_reward_route_choice`): keep a finishable safe route, make the risky one pay clearly more, and show both before the choice.
- **Bank-or-continue decisions are missing or hollow** (`ch_press_your_luck_banking`): an unbanked pot, a manual bank action, and a slip that loses only the unbanked pot; no paid rescue, use an earned continue or a fresh run instead.
- **Repeated actions feel flat, or a combo can be kept alive forever by repeating one move** (`ch_combo_meter_momentum_feedback`): a short combo timer, rising feedback, and variety.
- **Upgrades only add up, so no combination ever feels exciting** (`ch_upgrade_synergy_multiplicative`): tagged upgrades with some multiplicative interactions.
- **Resources have only one use, so spending them is never a decision** (`ch_shared_resource_competing_uses`): one earned pool for two needs.
- **Power-ups feel ordinary because they are common, or end without warning** (`ch_power_spike_contrast`): rare, brief spikes with an end warning.
- **A loss screen says only that the player lost** (`ch_honest_near_miss_loss_feedback`): show true progress, best attempt and goal, with retry below.
- **Earned rewards are predictable and flat, or variable rewards are sold for money** (`ch_earned_variable_reward_pity`): earned variable rewards with a pity guarantee; a paid random reward shows every outcome and its odds and respects player restrictions, or the direct item is sold instead.
- **An outcome looks like luck, but practice never improves it** (`ch_skill_disguised_as_chance_mastery`): skill that looks like luck. Drive a seemingly chancy outcome with consistent, learnable physics and inputs, tight timing windows and readable feedback, so mastery shows over time; prefer it over pure RNG, as the honest alternative to paid randomness.
- **Engagement features pressure young players** (`ch_ethical_engagement_kids_dark_patterns`): keep the pull, drop the trick. Streaks, surprise rewards, timers, scarcity and risk stay, built in their honest form (grace day, disclosed odds or the direct item, timers kept in play, real scarcity). Checks: GL15, GL16, GL17, which warn and suggest the honest version.
- Enriched: `ch_loop_session_without_end_or_choice` (offer about three options, none always best), and in D06 `ch_parry_iframe_windows` (perfect-timing bonus on top of normal timing) and in D07 `ch_metroidvania_backtracking_connections` and `ch_metroidvania_ability_gating_optional_powerups` (hinted shortcuts; tools that reopen earlier places).
- Source (paraphrased): https://x.com/gognaa/status/2137959034422776174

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

### D02.1 Core loop and retention: retry, restart, run reset, progression saves, daily rewards, loop variants, Roblox first-session retention

**Nodes:** `ch_godot_retry_duplicate_signal_connections`, `ch_browser_restart_listener_leak`, `ch_run_state_shared_mutable_default`, `ch_unity_static_event_stale_listener_next_level`, `ch_unity_scriptableobject_progress_lost_in_build`, `ch_godot_json_save_numeric_keys_lost`, `ch_browser_save_safari_seven_day_eviction`, `ch_daily_reward_utc_day_boundary`, `ch_level_select_empty_in_exported_build`, `ch_loop_variant_skill_outcome_test`, `ch_roblox_first_session_loop_retention_benchmarks`

Following the technical-failure override, the core-loop leftovers were re-read as places where loop design choices break technically. Loops built around instant retry, new runs and level changes re-run setup code, and setup that subscribes without cleaning up leaks: Godot lambda connections to autoload signals stack on each retry so coins score more each time; browser keydown listeners stack so one key runs many times; Unity static events keep destroyed listeners and break the next level's counter. New runs leak state through shared mutable defaults. Progression and retention features fail at save boundaries: Unity ScriptableObject progress survives only in the editor, Godot JSON turns numeric dictionary keys into text so loaded inventories look empty, Safari deletes script storage after seven days of browser use without a visit, Godot exports rename scenes to .remap so folder-scanned level lists are empty, and UTC day keys make daily rewards reset mid-afternoon for western time zones. Each node carries a symptom, cause, fix and an automated check. Design leftovers are kept short: jam devlogs chose loop variants where skill changed outcomes, and Roblox retention guidance plus the GameAnalytics 2026 benchmark (median D1 10.3%, median session 9.8 minutes) give context without a DevForum correlation thread.

**Meta-thought:** The retry loop is the most repeated code path in many generated games, so any per-run subscription or state leak compounds exactly where players spend time. A standard bot check should be: run the loop five or more times, then assert subscription counts, handler counts and fresh-run state equal the first-run baseline. Editor-only success (ScriptableObject saves, folder scans) is a second recurring trap, so checks must run exported builds.

### D02.2 FTUE, tutorials and onboarding: tutorial UI lifecycle, overlay input, funnel logging, highlights, mobile/gamepad actions, skip evidence, gesture hints, VR onboarding

**Nodes:** `ch_roblox_tutorial_gui_reset_on_respawn`, `ch_roblox_ui_missing_until_character_loads`, `ch_tutorial_overlay_blocks_target_input`, `ch_roblox_onboarding_funnel_misleading_reads`, `ch_roblox_tutorial_highlight_limits_and_rebuilds`, `ch_roblox_tutorial_actions_mobile_gamepad`, `ch_tutorial_skip_completion_evidence`, `ch_mobile_gesture_hint_repeat_rules`, `ch_vr_onboarding_lesson_state`, `ch_vr_grab_interactable_setup_requirements`

Tutorials add UI layers, forced steps and per-player state, and each creates failure modes. On Roblox, ScreenGuis reset on respawn by default and also when nested in a Folder, so tutorial progress kept in the GUI replays or disappears after death; with CharacterAutoLoads false, StarterGui does not copy until the character loads, so menus never appear. Forced spotlight overlays can sit above the highlighted button with raycasts enabled (Unity) or mouse_filter STOP (Godot), softlocking the step; Godot PROCESS_MODE_DISABLED does not stop button input. Roblox funnels mark earlier steps complete when a later step is logged, so a skip that logs the last step hides drop-off. Highlights are silently ignored past 255 on the client, and ContextActionService creates at most 7 touch buttons. VR grab lessons fail if the interactable lacks a Rigidbody or Collider. Design evidence on skipping: 58% of 50,128 Thermometers Puzzles players finished the tutorial, and only 31% of Refraction players with a help button used it.

**Meta-thought:** Tutorial bugs are softlocks that new players hit first, which is the worst place for them. The bot should treat every tutorial step as a state machine test: advance, respawn or reload, skip, and switch input device, then assert the step is still reachable and the highlighted target actually receives input.

### D02.3 Difficulty, failure and retry: death screens, pause exits, checkpoint respawn state, Roblox checkpoint respawn, difficulty spike evidence

**Nodes:** `ch_unity_death_screen_timescale_softlock`, `ch_godot_pause_survives_scene_change_menu_frozen`, `ch_checkpoint_respawn_resets_or_repeats`, `ch_roblox_checkpoint_respawnlocation_ignored`, `ch_difficulty_spike_checkpoint_spacing_evidence`

Failure handling is where difficulty design meets engine state. Unity death freezes set Time.timeScale to 0 and WaitForSeconds never completes, so the death screen never appears, and the scale survives scene changes. Godot's paused flag survives scene changes, so quitting from pause leaves the main menu frozen. Checkpoint respawn implemented by reloading the scene restores collected coins and opened doors, and an unguarded fall check retriggers respawn every frame. On Roblox, Player.RespawnLocation only works if the SpawnLocation is in Workspace and is Neutral or team-matched. Design evidence on spikes (deaths per level start, Elden Ring attempt counts, 30 to 60 second runbacks) is kept as context.

**Meta-thought:** Death, pause and respawn are state transitions that cross scenes, and global flags such as time scale and paused leak across them. A single scene-change routine that resets global time and pause state, plus a test that dies in every special state, covers most of these softlocks.

### D02.5 Roblox discovery and session length

**Nodes:** `ch_roblox_discovery_signal_windows_and_session_caps`

The discovery FAQ clarifies that play through rate and first play bounce only measure users acquired organically from Home recommendations in their first session, that signals are per-user averages over moving windows, and that new games do not wait 28 days. Playtime per user is capped at 60 minutes per user, per game, per day. No creator thread linking a session-length change to impressions could be read.

**Meta-thought:** Discovery reads are easy to misattribute because of cohort and window rules; for a bot, the actionable part is making sure analytics and session tracking are implemented correctly rather than tuning for an algorithm it cannot observe.

### Wave 9 UI layout and scaling failures (ui_scaling)

**Nodes:** `fm_scene_activation_held_stalls_loading_and_queue`, `fm_teleport_loading_gui_scripts_do_not_run`, `fm_preferred_text_size_ignored_or_capped_by_text_settings`

Loading screens hang when the completion signal they wait for cannot arrive: Unity holds progress at 0.9 and isDone false while activation is disabled, and stalls later async operations behind it. Roblox teleport screens display without running their scripts, so scripted animation or progress never runs. Accessibility text-size preferences are overridden by TextScaled and UITextSizeConstraint, so some labels ignore the setting while others grow and clip.

**Meta-thought:** Use a loading-screen timeout that records the awaited operation's progress, isDone and activation flag; a static scan for scripts inside teleport GUIs; and a text-size sweep across every PreferredTextSize level comparing rendered bounds and clipping.

### Wave 41 domain synopsis: D02

D02: Player experience changes should be tested across transitions and device choices.

**Domain meta-thought (steward-D02):** Keep restart, pause, localization and comfort behavior under explicit, testable controls.

### Wave 41: Restarts, pauses and checkpoint state (syn_D02_5_w41)

*D02.5 Session Shape, Failure & Retry; synthesized for lead-D02-5 and steward-D02.*

State survives or fails to propagate across transitions when several systems own part of it. Roblox can auto-assign a new player to a later checkpoint team if that team allows auto-assignment. A paused Phaser clock stays paused when the scene restarts, and pausing a Phaser timeline does not pause tweens that already started.

**Setup conditions:** phaser (4.3.0), roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_team_checkpoint_autoassign_starts_players_later`, `ch_phaser_paused_clock_stays_paused_after_restart`, `ch_phaser_timeline_pause_leaves_started_tweens_running`.

**Backlog assignments:** `D02.5-008`, `D02.6-020`.

**Meta-thought:** Use one central transition function for pause, resume and restart, and test every subsystem after each transition.

**Hypotheses:** Untested: centralizing pause and resume would also help audio and animation systems that were not covered by these nodes.

### Wave 41: Player comfort settings, feedback and readable interfaces (syn_D02_6_w41)

*D02.6 Game Greatness, Narrative Craft & Honest Player Resonance; synthesized for lead-D02-6 and steward-D02.*

Player-facing feedback depends on strict configuration and, in some cases, on choices the player owns. Roblox localization tables must be reachable through LocalizationService or the GUI root, and custom haptic waveforms need the Custom type and times in milliseconds. The Roblox VR third-person camera is a user setting, and Babylon.js movement follows the viewer until that option is turned off in favor of the controller. A custom three.js VR reference space must be applied after the session starts, otherwise the session start replaces it.

**Setup conditions:** babylon (9.40.0), roblox (creator docs, January 1, 2027), threejs (r188).

**Nodes:** `ch_roblox_localization_table_outside_service_ignored`, `ch_roblox_haptic_custom_waveform_wrong_type_or_time_units`, `ch_roblox_vr_third_person_follow_camera_is_user_setting`, `ch_babylon_vr_controller_relative_movement_ignored`, `ch_threejs_xr_custom_reference_space_cleared_on_session_start`.

**Backlog assignments:** `D02.6-028`.

**Meta-thought:** Respect the player's comfort choices and test feedback on more than one device or language. Check units and prerequisite modes whenever a setting appears to do nothing.

**Hypotheses:** Untested: offering a visual alternative to every haptic cue would give players a consistent fallback across Roblox and browser VR.

### Wave 41 cross-domain links

- `ch_roblox_team_checkpoint_autoassign_starts_players_later` (D02) **pairs_with** `ch_obby_respawn_spawn_flash` (D03): Both concern where a Roblox player appears after spawning.
- `ch_roblox_team_checkpoint_autoassign_starts_players_later` (D02) **pairs_with** `fm_roblox_team_spawn_left_neutral_spawns_any_team` (D07): Team spawn locations need matching team settings.
- `ch_phaser_paused_clock_stays_paused_after_restart` (D02) **pairs_with** `ch_godot_pause_timer_default` (D05): Pause behavior of timers in another engine.
- `ch_phaser_timeline_pause_leaves_started_tweens_running` (D02) **pairs_with** `fm_particles_and_waits_follow_scaled_time` (D10): Different subsystems respond differently to time changes.
- `ch_roblox_localization_table_outside_service_ignored` (D02) **pairs_with** `fm_roblox_translator_load_failure_breaks_localized_ui` (D16): Handle translator loading failures after attaching the table.
- `ch_roblox_localization_table_outside_service_ignored` (D02) **pairs_with** `ch_localization_text_expansion` (D11): Test translated interfaces for layout as well as missing translations.
- `ch_roblox_haptic_custom_waveform_wrong_type_or_time_units` (D02) **pairs_with** `ch_vr_haptic_effect_design` (D18): Design the haptic pattern after the waveform plays correctly.
- `ch_roblox_haptic_custom_waveform_wrong_type_or_time_units` (D02) **pairs_with** `ch_haptic_touch_feedback` (D11): Related touch feedback guidance.
- `ch_roblox_vr_third_person_follow_camera_is_user_setting` (D02) **pairs_with** `ch_roblox_vr_comfort_settings_and_performance_practices` (D18): General Roblox VR comfort guidance.
- `ch_roblox_vr_third_person_follow_camera_is_user_setting` (D02) **pairs_with** `ch_vr_snap_turn_angle_options` (D18): Players should retain control over VR comfort choices.
- `ch_babylon_vr_controller_relative_movement_ignored` (D02) **pairs_with** `ch_babylon_webxr_controller_behavior_changes_need_state` (D08): Related Babylon.js controller behavior settings.
- `ch_threejs_xr_custom_reference_space_cleared_on_session_start` (D02) **pairs_with** `fm_threejs_xrbutton_defaults_to_local_floor_so_origin_is_on_floor` (D08): Choose the reference space type before the session and apply a custom space afterward.

### Wave 43 domain synopsis: D02

D02: Player-facing spawn, teleport, input and VR scale behavior can fail because another setting controls it.

**Domain meta-thought (steward-D02):** Test spawn pads, loading screens, drag, camera visibility, scrolling, input actions and VR scale in their disabled, hidden or automatically overridden states.

### Wave 43: Spawn and teleport screens that do not apply (syn_D02_2_w43)

*D02.2 60-Second FTUE & Sightlines; synthesized for lead-D02-2 and steward-D02.*

SpawnLocation.AllowTeamChangeOnTouch does not work when the SpawnLocation is disabled. A custom teleport ScreenGui set with SetTeleportGui is not used for a place in a different game and must be set before each teleport, on the client.

**Setup conditions:** roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_spawnlocation_team_change_disabled_when_spawn_disabled`, `ch_roblox_teleport_gui_not_used_for_different_game_or_later_teleports`.

**Backlog assignments:** `D02.2-008`.

**Meta-thought:** Test spawn pads and loading screens in the disabled, repeated and cross-game cases.

**Hypotheses:** 

### Wave 43: Input, scrolling and VR scale that depend on another state (syn_D02_6_w43)

*D02.6 Game Greatness, Narrative Craft & Honest Player Resonance; synthesized for lead-D02-6 and steward-D02.*

Player-facing controls depend on hidden state. Phaser drag start waits for pointer movement unless polling is increased, and an invisible Phaser camera skips input tests. Roblox CanvasPosition does nothing when scroll bars are not visible, and InputBinding:Fire is silently ignored when the action or context is disabled. Camera.HeadScale is overridden by VRService.AutomaticScaling unless it is set to VRScaling.Off. Babylon.js meshes generated by WebXRMeshDetector are not disposed automatically when the feature detaches or the session ends.

**Setup conditions:** babylon (9.40.0), phaser (4.3.0), roblox (creator docs, January 1, 2027).

**Nodes:** `ch_phaser_drag_start_waits_for_pointer_move_by_default`, `ch_phaser_invisible_camera_skips_input_tests`, `ch_roblox_scrollingframe_canvasposition_ignored_when_scrollbars_hidden`, `ch_roblox_inputbinding_fire_silently_ignored_when_action_or_context_disabled`, `ch_roblox_vr_headscale_overridden_by_automatic_scaling`, `ch_babylon_webxr_mesh_detector_meshes_not_disposed_automatically`.

**Backlog assignments:** `D02.6-029`.

**Meta-thought:** When input or view settings seem ignored, check visibility, enabled state, polling and automatic overrides, and clean up XR resources on session end.

**Hypotheses:** 

### Wave 43 cross-domain links

- `ch_roblox_spawnlocation_team_change_disabled_when_spawn_disabled` (D02) **pairs_with** `fm_roblox_spawnlocation_color_does_not_assign_team` (D03): SpawnLocation team assignment depends on specific properties.
- `ch_phaser_drag_start_waits_for_pointer_move_by_default` (D02) **pairs_with** `fm_tap_and_drag_confused_without_distance_threshold` (D11): Drag start depends on thresholds and polling.
- `ch_phaser_invisible_camera_skips_input_tests` (D02) **pairs_with** `fm_ui_hit_test_gated_by_render_or_pointer_state` (D11): Input tests can be skipped when rendering state hides the view.
- `ch_roblox_scrollingframe_canvasposition_ignored_when_scrollbars_hidden` (D02) **pairs_with** `fm_nested_scroll_or_parent_drag_swallows_drag` (D11): Scroll behavior depends on container state and input routing.
- `ch_roblox_inputbinding_fire_silently_ignored_when_action_or_context_disabled` (D02) **pairs_with** `ch_roblox_inputaction_analog_statechanged_fires_once` (D06): InputAction signals depend on binding and enabled state.
- `ch_roblox_vr_headscale_overridden_by_automatic_scaling` (D02) **pairs_with** `ch_roblox_vr_avatar_tracking_limits` (D18): VR avatar scale affects how the player sees and tracks the world.
- `ch_roblox_vr_headscale_overridden_by_automatic_scaling` (D02) **pairs_with** `fm_aframe_camera_moved_directly_is_overridden_in_vr` (D03): VR systems can override values the game sets directly.
- `ch_roblox_vr_headscale_overridden_by_automatic_scaling` (D02) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_babylon_webxr_mesh_detector_meshes_not_disposed_automatically` (D02) **pairs_with** `ch_babylon_webxr_quest3_plane_detection_initiate_room_capture` (D16): WebXR detection features create resources that need lifecycle handling.
- `ch_babylon_webxr_mesh_detector_meshes_not_disposed_automatically` (D02) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.

### Wave 46 domain synopsis: D02

D02: Gameplay helpers can be deprecated, limited by parenting, named for behavior they do not report, or dependent on flags, ownership and frame timing.

**Domain meta-thought (steward-D02):** Use explicit team assignment, check helper defaults, and avoid short Timer nodes when frame rate is unstable.

### Wave 46: Team, movement and timing APIs that do not do what their names suggest (syn_D02_1_w46)

*D02.1 Core Loop & Greybox Fun Gate; synthesized for lead-D02-1 and steward-D02.*

Some Roblox gameplay APIs are deprecated, limited by parenting, or named for behavior they do not report. Teams:RebalanceTeams() does not work correctly and should not be used. Teams:GetTeams() returns only Team objects directly parented to Teams. Humanoid.Strafing does not fire when the character strafes.

**Setup conditions:** roblox (creator-docs 5ed90bf).

**Nodes:** `ch_roblox_teams_rebalanceteams_does_not_work_correctly`, `ch_roblox_teams_getteams_only_direct_children`, `ch_roblox_humanoid_strafing_event_does_not_fire_when_strafing`.

**Backlog assignments:** `D02.1-008`.

**Meta-thought:** Prefer explicit team assignment, keep Team objects directly under Teams, and detect strafing from movement direction rather than Humanoid.Strafing.

**Hypotheses:** 

### Wave 46: Godot group calls, child searches and short timers (syn_D02_5_w46)

*D02.5 Session Shape, Failure & Retry; synthesized for lead-D02-5 and steward-D02.*

Godot helpers used by gameplay loops have defaults and timing limits. GROUP_CALL_UNIQUE works only together with GROUP_CALL_DEFERRED and ignores different arguments. find_child() and find_children() default owned to true, so nodes created at runtime without an owner are skipped. Timer nodes process once per frame, so waits under about 0.05 seconds are inconsistent when the frame rate is unstable.

**Setup conditions:** godot (4.8 docs).

**Nodes:** `ch_godot_group_call_unique_needs_deferred_and_ignores_arguments`, `ch_godot_find_children_owned_default_skips_runtime_nodes`, `ch_godot_timer_short_wait_depends_on_frame_rate`.

**Backlog assignments:** `D02.5-010`.

**Meta-thought:** Check flag combinations, ownership defaults, and frame-based timer resolution before relying on these helpers for gameplay timing or spawned objects.

**Hypotheses:** 

### Wave 46 cross-domain links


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
- `ch_browser_restart_listener_leak` (D02) **same_root_cause** `fm_godot_csharp_lambda_event_cannot_unsubscribe` (D05): Listeners that are never removed pile up across restarts or scene changes.
- `ch_browser_save_safari_seven_day_eviction` (D02) **pairs_with** `ch_save_storage_location_traps` (D05): Storage location decides persistence.
- `ch_browser_save_safari_seven_day_eviction` (D02) **pairs_with** `ch_web_save_on_hidden_not_unload` (D05): Browser save timing and storage limits.
- `ch_checkpoint_respawn_resets_or_repeats` (D02) **pairs_with** `ch_obby_checkpoint_stage_order` (D03): Checkpoint ordering.
- `ch_difficulty_spike_checkpoint_spacing_evidence` (D02) **pairs_with** `ch_boss_telegraph_fairness` (D06): Fair boss difficulty.
- `ch_godot_json_save_numeric_keys_lost` (D02) **pairs_with** `ch_save_schema_versioning` (D05): Load-time normalization belongs with save migrations.
- `ch_godot_pause_survives_scene_change_menu_frozen` (D02) **pairs_with** `ch_godot_pause_timer_default` (D05): Pause behavior of timers and menus.
- `ch_godot_pause_survives_scene_change_menu_frozen` (D02) **pairs_with** `ch_levelup_choice_pause_semantics` (D03): Pause semantics.
- `ch_roblox_checkpoint_respawnlocation_ignored` (D02) **pairs_with** `ch_obby_checkpoint_stage_order` (D03): Checkpoint stage order in obbies.
- `ch_roblox_checkpoint_respawnlocation_ignored` (D02) **pairs_with** `ch_obby_respawn_spawn_flash` (D03): Respawn presentation.
- `ch_roblox_discovery_signal_windows_and_session_caps` (D02) **pairs_with** `liveops_discovery_config` (router): Discovery configuration.
- `ch_roblox_first_session_loop_retention_benchmarks` (D02) **verifies** `design_ftue_60s` (router): Early fun supports the first-minute FTUE goal.
- `ch_roblox_tutorial_actions_mobile_gamepad` (D02) **pairs_with** `ch_roblox_touch_drag_enters_gui` (D11): Touch input differences on Roblox UI.
- `ch_roblox_tutorial_gui_reset_on_respawn` (D02) **pairs_with** `ch_obby_respawn_spawn_flash` (D03): Respawn behavior in obbies.
- `ch_roblox_tutorial_gui_reset_on_respawn` (D02) **pairs_with** `ch_roblox_starter_script_respawn_lifecycle` (D05): Respawn lifecycle decides which client code and GUI survive.
- `ch_roblox_ui_missing_until_character_loads` (D02) **pairs_with** `ch_roblox_starter_script_respawn_lifecycle` (D05): Client container lifecycle.
- `ch_tutorial_overlay_blocks_target_input` (D02) **pairs_with** `ch_godot_mouse_filter_pass_vs_ignore` (D11): Godot overlay Controls need mouse_filter Ignore so input reaches the target.
- `ch_unity_death_screen_timescale_softlock` (D02) **pairs_with** `ch_levelup_choice_pause_semantics` (D03): Pause semantics for menus.
- `ch_unity_scriptableobject_progress_lost_in_build` (D02) **pairs_with** `ch_save_storage_location_traps` (D05): Where the save file lives also decides whether it survives.
- `ch_unity_static_event_stale_listener_next_level` (D02) **same_root_cause** `ch_unity_static_state_persists_domain_reload_off` (D13): Static events that outlive their subscribers, here across levels rather than Play mode sessions.
- `ch_vr_onboarding_lesson_state` (D02) **pairs_with** `ch_vr_snap_turn_angle_options` (D18): Snap turn comfort options.
- `ch_vr_onboarding_lesson_state` (D02) **pairs_with** `ch_vr_teleport_fade_duration` (D18): Teleport comfort.
- `fm_godot_csharp_lambda_event_cannot_unsubscribe` (D05) **same_root_cause** `ch_unity_static_event_stale_listener_next_level` (D02): Stale listener (D02).
- `fm_godot_lambda_capture_freed_object_error` (D05) **pairs_with** `ch_godot_retry_duplicate_signal_connections` (D02): Duplicate lambda connections on retry (D02).
- `fm_indexeddb_private_mode_or_quota_write_failure` (D05) **pairs_with** `ch_browser_save_safari_seven_day_eviction` (D02): Browser storage eviction (D02).
- `fm_safari_indexeddb_background_internal_error` (D05) **pairs_with** `ch_browser_save_safari_seven_day_eviction` (D02): Safari storage behaviour (D02).
- `ch_godot_json_save_numeric_keys_lost` (D02) **pairs_with** `fm_json_drops_maps_sets_and_nonfinite_numbers` (D12): Pick a save format that preserves types without decoding arbitrary objects.
- `fm_action_missing_binding_for_device` (D11) **pairs_with** `ch_roblox_tutorial_actions_mobile_gamepad` (D02): Roblox tutorial actions missing on phone or controller.
- `fm_asset_path_case_mismatch_export_or_deploy` (D04) **same_root_cause** `ch_level_select_empty_in_exported_build` (D02): Both are export-only failures invisible in the editor.
- `fm_cross_site_iframe_storage_not_persisted` (D05) **same_root_cause** `ch_browser_save_safari_seven_day_eviction` (D02): Both lose browser saves through browser storage policy rather than game code.
- `fm_destroyed_unity_object_compares_unequal_with_csharp_null` (D05) **same_root_cause** `ch_unity_static_event_stale_listener_next_level` (D02): A static event can keep a destroyed listener and throw when invoked.
- `fm_export_nonresource_data_read_by_filesystem_path` (D04) **same_root_cause** `ch_level_select_empty_in_exported_build` (D02): Packed files change how names and paths appear after export.
- `fm_godot_pause_cleared_by_other_script` (D05) **pairs_with** `ch_godot_pause_survives_scene_change_menu_frozen` (D02): Pause left on.
- `fm_json_drops_maps_sets_and_nonfinite_numbers` (D12) **same_root_cause** `ch_godot_json_save_numeric_keys_lost` (D02): JSON key type changes.
- `fm_particles_and_waits_follow_scaled_time` (D10) **pairs_with** `ch_unity_death_screen_timescale_softlock` (D02): Timers that restore time scale must use unscaled time.
- `fm_roblox_default_loading_screen_removed_too_early` (D02) **pairs_with** `ch_roblox_boot_replication_order` (D05): Startup replication order.
- `fm_roblox_proximityprompt_not_clickable_on_desktop` (D11) **pairs_with** `ch_roblox_tutorial_actions_mobile_gamepad` (D02): Prompt actions across devices.
- `fm_save_written_to_readonly_project_path` (D05) **same_root_cause** `ch_unity_scriptableobject_progress_lost_in_build` (D02): Both pass in the editor and lose progress only in the shipped build.
- `fm_serializer_silently_drops_unsupported_members` (D12) **same_root_cause** `ch_godot_json_save_numeric_keys_lost` (D02): Both lose saved values because the format cannot represent the original types.
- `fm_stale_previous_action_state_replayed` (D05) **pairs_with** `ch_run_state_shared_mutable_default` (D02): State carried across runs.
- `fm_ui_blocked_by_noninteractive_overlay` (D11) **same_root_cause** `ch_tutorial_overlay_blocks_target_input` (D02): Tutorial overlays swallow the target click.
- `fm_ui_container_disabled_or_not_delivered` (D11) **same_root_cause** `ch_roblox_ui_missing_until_character_loads` (D02): Roblox-specific case where StarterGui is not cloned until the character loads.
- `fm_dead_actor_keeps_processing_or_overlapping` (D02) **same_root_cause** `ch_godot_double_death_before_free` (D05): Both cause death to be handled more than once.
- `fm_feedback_animation_replay_ignored_while_already_playing` (D10) **pairs_with** `fm_dead_actor_keeps_processing_or_overlapping` (D02): Hit feedback and actor processing continue while states overlap.
- `fm_game_level_pause_survives_scene_switch` (D02) **same_root_cause** `fm_sounds_keep_playing_after_scene_switch_shared_audio_engine` (D10): State owned above the scene survives a scene switch unless cleaned up.
- `fm_handler_registered_repeatedly` (D11) **same_root_cause** `ch_godot_retry_duplicate_signal_connections` (D02): Repeated registration runs one handler several times per event.
- `fm_menu_button_inherits_paused_processing` (D02) **pairs_with** `fm_control_itself_ignores_pointer` (D11): A dead button may be paused rather than ignoring pointer input.
- `fm_menu_button_inherits_paused_processing` (D02) **same_root_cause** `fm_ui_blocked_by_noninteractive_overlay` (D11): The other reason a shown button does nothing: another Control takes the click.
- `fm_menu_button_inherits_paused_processing` (D02) **pairs_with** `fm_ui_hit_test_gated_by_render_or_pointer_state` (D11): Check pause state when a visible control receives no input.
- `fm_offline_progress_timestamp_not_persisted_on_claim` (D02) **same_root_cause** `ch_idempotency_key_retry_grants` (D14): A reward that can be granted again because its claimed state was not stored.
- `fm_play_mode_scene_changes_discarded_on_exit` (D17) **same_root_cause** `ch_unity_scriptableobject_progress_lost_in_build` (D02): ScriptableObject changes persist in the editor, the opposite surprise.
- `fm_progress_counter_delta_reapplied_on_retry` (D02) **pairs_with** `ch_idempotency_key_retry_grants` (D14): Retries need either idempotent writes or an idempotency key.
- `fm_progress_counter_delta_reapplied_on_retry` (D02) **same_root_cause** `ch_roblox_datastore_ordered_retries` (D12): Retries can restore stale data.
- `fm_progress_counter_delta_reapplied_on_retry` (D02) **pairs_with** `fm_roblox_datastore_throttle_queue_dropped` (D12): Saving on intervals instead of every event.
- `fm_render_loop_started_again_on_restart` (D05) **same_root_cause** `ch_browser_restart_listener_leak` (D02): Per-run registrations that survive a restart accumulate with every retry.
- `fm_restart_keeps_state_outside_restarted_scope` (D05) **same_root_cause** `ch_checkpoint_respawn_resets_or_repeats` (D02): Respawn by reload rebuilds the scene but not autoload state.
- `fm_run_reset_clears_persistent_meta_progress` (D02) **pairs_with** `ch_atomic_save_write_recovery` (D05): Banking order matters for crash safety.
- `fm_saved_cooldown_or_reward_trusts_device_clock` (D02) **same_root_cause** `fm_reward_granted_from_client_trusted_time_or_state` (D03): Clock or eligibility supplied by the player device can be forged.
- `fm_manual_physics_simulation_skips_grab_overlap_update` (D18) **same_root_cause** `ch_vr_grab_interactable_setup_requirements` (D02): Both make a VR object impossible to grab, for different reasons.
- `fm_scene_activation_held_stalls_loading_and_queue` (D02) **same_root_cause** `fm_scene_starts_before_shared_assets_loaded` (D14): Both are loading-lifecycle ordering faults; this one is a held activation, the other is a scene starting too early.
- `fm_scene_activation_held_stalls_loading_and_queue` (D02) **pairs_with** `fm_unity_scene_missing_from_scene_list_or_profile_override` (D01): Two causes of a Unity scene transition that never arrives: a missing scene-list entry and held activation.
- `fm_shared_cached_resource_carries_runtime_edits` (D05) **same_root_cause** `ch_run_state_shared_mutable_default` (D02): A mutable default shared by every instance carries state between runs.
- `fm_shared_cached_resource_carries_runtime_edits` (D05) **same_root_cause** `ch_unity_scriptableobject_progress_lost_in_build` (D02): Same shared asset, seen as progress that survives editor play but not a build.
- `fm_sticky_grab_blocks_normal_release` (D18) **same_root_cause** `ch_vr_grab_interactable_setup_requirements` (D02): Both leave a VR object not behaving as the player expects when grabbing or releasing.
- `fm_teleport_loading_gui_scripts_do_not_run` (D02) **pairs_with** `ch_roblox_teleport_init_failed_retry` (D03): A failed teleport leaves players on the teleport screen; recovery should also clear it.
- `fm_godot_save_with_resourcesaver_allows_code_execution` (D15) **pairs_with** `ch_godot_json_save_numeric_keys_lost` (D02): JSON saves are safer but have their own data pitfalls.
- `fm_godot_state_setter_reconnects_signal_already_connected` (D05) **same_root_cause** `ch_godot_retry_duplicate_signal_connections` (D02): Both are duplicate signal connections in Godot.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_start_new_game`, `qr_playtest_ready` (Triggers A & B).
- **Detailed References:** [ROBLOX_LIFECYCLE_OUTLINE.md](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md) · [GENERAL_GAMING_LIFECYCLE.md](../../lifecycle/GENERAL_GAMING_LIFECYCLE.md) · [DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md) · [economy_sim.luau](../../engines/roblox/templates/tests/economy_sim.luau)
- **Challenge Nodes:** `ch_pacing_director`, `ch_difficulty_assist` (look up with `scripts/qr.py --id` or `--neighbors`).

### Wave 18 challenge nodes (3)

Added by Wave 18 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Roguelike players reload saves to undo mistakes** (`ch_roguelike_autosave_prevents_save_scumming`; engine agnostic; platforms unknown; code type none; game types roguelike)
  - Symptom: Players repeatedly save and load to get the result they want, which removes the stakes of mistakes.
  - Fix: Make saving automatic: save progress whenever feasible, including after something goes wrong, and delete the save on game over, without letting players create manual saves. Reduce frustration by making restarts feel fair and worthwhile, for example with procedural levels, varied character options, avoiding instant unfair deaths, and progression that carries across runs.
  - Root cause: If players cannot restore an older state, they can still quit and continue later, but cannot undo mistakes.
  - Self-check (runtime): Try to reload an earlier state after a mistake. Pass when: No manual save can be restored; only the latest automatic save loads.
  - Sources: https://gamedev.stackexchange.com/q/177312
- **RPG players get lost during onboarding** (`ch_onboarding_shows_story_through_play_not_exposition`; engine agnostic; platforms unknown; code type none; game types rpg)
  - Symptom: New players get lost at certain points, for example not knowing which hotkeys open things, and some quests are unclear.
  - Fix: Avoid long exposition in cutscenes and introduce the world as players play, showing rather than telling. Keep NPC hints natural instead of awkwardly stating controls, and give returning players a way to refresh mechanics and keys.
  - Root cause: Players learn and remember more from experiencing the world than from being told about it in a cutscene.
  - Self-check (runtime): Watch new players during onboarding. Pass when: Players find the next step and the needed controls without getting lost.
  - Sources: https://gamedev.stackexchange.com/q/118141
- **Roblox event floods the economy with currency** (`ch_roblox_event_rewards_estimated_with_expected_value`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: After an event that rewards extra currency, players hold a surplus, spend freely and have little incentive to buy currency.
  - Fix: Estimate the event's impact before launch with expected value: multiply each possible reward by its chance, add them up for the value per attempt, and scale by expected attempts. Compare with a normal day, and plan resource sinks such as limited event cosmetics, a follow-up event that spends earlier event currency, or an event shop.
  - Root cause: An event that increases earning without matching sinks adds more currency than players spend.
  - Self-check (measure): Compare currency earned and spent during the event with a normal period. Pass when: Currency earned and spent stay in balance through the event.
  - Sources: https://create.roblox.com/docs/production/game-design/balance-virtual-economies

### Wave 21 challenge nodes (12)

Added by Wave 21 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **VR smooth turning and speed ramps cause motion sickness** (`fm_vr_smooth_turning_and_acceleration_cause_motion_sickness`; engine core; platforms vr; code type unknown; game types vr_interaction)
  - Symptom: Players feel sick when moving or turning with the thumbstick in VR.
  - Fix: Use snap turning in steps of 30 to 45 degrees with a brief blackout instead of continuous turning. Smooth every ramp up and ramp down in speed, because acceleration causes more sickness than steady speed. Never smooth or delay head-tracking rotation. Offer a comfort vignette that players can adjust. Test with VR newcomers, because their comfort tolerance differs a lot from veterans. Teleportation is often requested but still causes problems for most newcomers.
  - Root cause: Motion seen without matching body motion is strongest during rotation and acceleration, and lag in head tracking breaks the link between head and view.
  - Self-check (measure): Have first-time VR players play a session with each turning and movement option and record comfort ratings. Pass when: New players can finish the session without discomfort, and head tracking shows no added lag.
  - Sources: https://exoa.dev/blog/vr-locomotion-without-motion-sickness
- **Babylon.js clicks, virtual joystick and GUI stop working after exiting WebXR** (`fm_babylon_input_stops_working_after_exiting_webxr`; engine babylon; platforms web, vr; code type js_ts; game types vr_interaction)
  - Symptom: After leaving a WebXR session started with createDefaultXRExperienceAsync, the camera returns, but objects using ActionManager, the virtual joystick and GUI elements are visible and no longer respond.
  - Fix: Update Babylon.js to a version that includes pull request 17423, which fixes input after exiting WebXR.
  - Root cause: Leaving the XR session left the scene's input handling in the XR state, so normal pointer input no longer reached the old handlers.
  - Self-check (runtime): Enter and exit WebXR, then click an ActionManager object, use the joystick and press a GUI button. Pass when: All three respond as they did before entering XR.
  - Sources: https://forum.babylonjs.com/t/issues-after-exiting-webxr-actionmanager-virtual-joystick-and-gui-stop-working/61337
- **Unity Netcode for GameObjects reliable time sync resets the client clock backwards and freezes movement** (`fm_unity_ngo_reliable_time_sync_resets_client_clock_backwards`; engine unity_ngo; platforms pc, mobile, console, vr; code type csharp; game types multiplayer)
  - Symptom: Under packet loss, other players see one player's NetworkTransforms freeze for up to about 0.5 seconds and then jump. Reported on Netcode 2.13.3 and also present in 3.x development branches.
  - Fix: TimeSyncMessage is sent reliably even though it is meant to be unreliable. A late sync makes the client treat an old host tick as current, the offset passes HardResetThresholdSec (0.2 seconds by default), and the clock resets backwards; owned NetworkTransforms then send nothing until the clock catches up. The reporting team raised HardResetThresholdSec to 1 second on each client at start, and backward resets went from about two a minute to none in three minutes. The fix is in pull request 4262.
  - Root cause: A reliable, possibly retransmitted time sync can arrive stale, and a stale sync pushes the client clock backwards.
  - Self-check (runtime): Run two clients with simulated packet loss and watch owned objects on the other client. Pass when: No owned object freezes and jumps, and no backward clock reset is logged.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/4249, https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/pull/4262
- **Colyseus 0.18 SeatReservationError says the room is full when it is not** (`fm_colyseus_seat_reservation_error_falsely_says_room_full`; engine colyseus; platforms web, mobile; code type js_ts; game types multiplayer)
  - Symptom: Joining fails with a SeatReservationError saying the room is already full, even though the room has space.
  - Fix: Update @colyseus/core to 0.18.28 or later, which includes pull request 1001. The fix reports the real reason, such as the room id and why the seat could not be reserved.
  - Root cause: The matchmaker's reserveSeatFor used room full as the default error for any failed reservation, including ipc_timeout after a passed health check and errors thrown by _reserveSeat.
  - Self-check (runtime): Force a reservation failure that is not caused by a full room, such as a room handler error. Pass when: The error message names the real reason instead of room full.
  - Sources: https://github.com/colyseus/colyseus/issues/1000, https://github.com/colyseus/colyseus/pull/1001
- **Colyseus createRoom timeout fallback creates a duplicate room** (`fm_colyseus_ipc_timeout_fallback_creates_duplicate_room`; engine colyseus; platforms web, mobile; code type js_ts; game types multiplayer)
  - Symptom: One create request produces two rooms on two processes. In a game with autoDispose off, the orphan room held 8 players who were playing in the other room, ran the match and wrote rating results even though nobody connected.
  - Fix: Update both @colyseus/core to 0.18.17 or later and @colyseus/redis-driver to 0.18.4 or later. A process that answers late now ends up with the same room. Mixing either package with an older version keeps the old behavior.
  - Root cause: createRoom waited a short IPC timeout and then created the room locally, but never cancelled the request it had sent, so a stalled process created the room too when it recovered.
  - Self-check (runtime): Stall one process briefly while creating rooms, then list rooms. Pass when: Each create request results in exactly one room.
  - Sources: https://github.com/colyseus/colyseus/issues/978
- **Colyseus 0.18 devMode makes existing rooms show as not defined** (`fm_colyseus_018_devmode_rooms_not_defined`; engine colyseus; platforms web, mobile; code type js_ts; game types multiplayer)
  - Symptom: After upgrading from 0.17 to 0.18, clients cannot find rooms that worked before, and the playground shows no room types defined.
  - Fix: Turn off devMode as a workaround, or update @colyseus/core to 0.18.12 or later, which fixes it.
  - Root cause: devMode in early 0.18 builds did not register room definitions correctly.
  - Self-check (runtime): Start the server with devMode on and list room types in the playground. Pass when: All defined room types are listed and clients can join.
  - Sources: https://github.com/colyseus/colyseus/issues/964
- **GDevelop multiplayer PlayerPing never updates on non-host clients** (`fm_gdevelop_multiplayer_ping_never_updates_on_non_host`; engine gdevelop; platforms web, pc, mobile; code type visual_scripting; game types multiplayer)
  - Symptom: Multiplayer::PlayerPing() shows correct values on the host, but non-host clients keep the ping from the first heartbeat forever.
  - Fix: Update GDevelop to a release that includes pull request 8536.
  - Root cause: The host sends updated player info in heartbeats, but the non-host heartbeat handler read that info only to detect joins and leaves, not to update ping.
  - Self-check (runtime): Play a multiplayer session as a non-host and watch the ping value over time. Pass when: The ping changes as network conditions change.
  - Sources: https://github.com/4ian/GDevelop/issues/8530, https://github.com/4ian/GDevelop/pull/8536
- **GDevelop lobby join can hang forever and block later join attempts** (`fm_gdevelop_lobby_join_hangs_and_blocks_later_joins`; engine gdevelop; platforms web, pc, mobile; code type visual_scripting; game types multiplayer)
  - Symptom: A player joins a lobby, the fullscreen loader never goes away, and every later join attempt is silently ignored until the page is reloaded.
  - Fix: Update GDevelop to a release that includes pull request 9524.
  - Root cause: After sending joinGame, the client waited for a peerId message with no timeout, so a missing reply left the join unfinished and blocked new attempts.
  - Self-check (runtime): Join a lobby that never replies with peerId, then try to join again. Pass when: The join times out with an error and a later join attempt works.
  - Sources: https://github.com/4ian/GDevelop/issues/8968, https://github.com/4ian/GDevelop/pull/9524
- **Procedural endless runner sections can be impossible or exhausting** (`ch_endless_runner_sections_need_path_and_breather_checks`; engine core; platforms unknown; code type unknown; game types arcade)
  - Symptom: Randomly placed obstacles and coins in an endless runner sometimes block every path or put rewards where they cannot be reached.
  - Fix: Build sections ahead of time that transition smoothly, and pick them at random during play. Fill spawn points with obstacles and coins, then test that there is a path through and that coins or power-ups are not stuck in front of an obstacle. Add a stretch of free space now and then so the player can rest, and show a lead-in before each hard section so the obstacle is announced. Varying the look of obstacles that play the same keeps variety without new rules.
  - Root cause: Pure randomness does not check whether the player can pass, so impossible layouts appear.
  - Self-check (runtime): Generate many sections and run a path check on each. Pass when: Every section has a passable path, and reachable rewards.
  - Sources: https://gamedev.stackexchange.com/q/158124
- **PixiJS WebGPU sibling sprite masks use each other's mask matrix** (`fm_pixijs_webgpu_sibling_sprite_masks_share_matrix`; engine pixijs; platforms web, mobile; code type js_ts; game types any)
  - Symptom: When several sprite-masked containers render in the same frame on WebGPU, some are clipped with another mask's matrix, cropping content at a straight edge. In one measured case a panel was cropped at 68.4 percent of its width. WebGL renders the same scene correctly.
  - Fix: Update PixiJS to a version that includes pull request 12149.
  - Root cause: A pooled mask effect was reused by sibling masks in one frame, so a later mask's matrix overwrote an earlier one.
  - Self-check (runtime): Render several sprite-masked panels in one frame on WebGPU and on WebGL. Pass when: Both renderers clip each panel with its own mask.
  - Sources: https://github.com/pixijs/pixijs/issues/12145, https://github.com/pixijs/pixijs/pull/12149
- **GDevelop 3D renderer lost its stencil buffer after the Three.js 0.185.1 upgrade** (`fm_gdevelop_3d_renderer_without_stencil_breaks_stencil_effects`; engine gdevelop; platforms web, pc, mobile; code type js_ts; game types any)
  - Symptom: After the upgrade to Three.js 0.185.1, 3D extensions that use the stencil buffer, such as cross-section caps, portals and masks, silently stop working.
  - Fix: Update GDevelop to a release that includes pull request 9253, which passes stencil: true when creating the WebGL renderer.
  - Root cause: GDevelop did not set the stencil option, and the Three.js default changed from true in r160 to false in r163 and later.
  - Self-check (runtime): Run a 3D scene with a stencil-based effect. Pass when: The stencil effect renders as before.
  - Sources: https://github.com/4ian/GDevelop/issues/9252, https://github.com/4ian/GDevelop/pull/9253
- **GDevelop 3D point light shadows show acne since version 5.6.282** (`fm_gdevelop_point_light_shadow_acne_since_282`; engine gdevelop; platforms web, pc, mobile; code type js_ts; game types any)
  - Symptom: Since GDevelop 5.6.282, shadows from 3D point lights show streaks and shadow acne, especially on walls and floors near the light and on surfaces lit at grazing angles.
  - Fix: Upgrade the Light3D extension to 3.0.0, which adds a shadow normal bias for point and spot lights with a default of 1.
  - Root cause: Version 282 ships three.js r185, where point light shadows use a cube depth texture, but the point light still set a bias tuned for the old linear distance shadows and had no normal bias.
  - Self-check (runtime): Light a scene with point lights near walls and floors. Pass when: Shadows show no streaks or acne.
  - Sources: https://github.com/4ian/GDevelop/issues/9413

### Wave 22 challenge nodes (12)

Added by Wave 22 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Trap damages a player many times on one touch** (`ch_roblox_touched_fires_repeatedly_without_debounce`; engine roblox; platforms roblox; code type luau; game types obby)
  - Symptom: A trap meant to deal 10 damage on touch deals far more because Touched fires multiple times in quick succession from subtle physical collisions.
  - Fix: Add a debounce, for example an attribute cooldown with RESET_TIME = 1 second, so damage applies once per cooldown. For sounds, check Sound.IsPlaying before playing again.
  - Root cause: Physics contact events fire per contact change, not once per logical touch.
  - Self-check (runtime): Walk a character across the trap once and log health. Pass when: Health drops by exactly 10.
  - Sources: https://create.roblox.com/docs/scripting/debounce

- **Simultaneous joins fail with room is already full** (`fm_colyseus_simultaneous_joins_room_already_full`; engine colyseus; platforms web, mobile; code type js_ts; game types multiplayer)
  - Symptom: Players joining at the same time get room is already full even when seats remain, because of a halfway zombie seat reservation. This was a regression.
  - Fix: Update to @colyseus/core 0.15.37 or later.
  - Root cause: A reservation left half-finished still counted as an occupied seat.
  - Self-check (runtime): Join several clients at the same moment into a room with free seats. Pass when: Every client joins until the room is truly full.
  - Sources: https://github.com/colyseus/colyseus/issues/726

- **Constant arrays shared across rooms leak state** (`fm_colyseus_shared_constant_arrays_leak_state_between_rooms`; engine colyseus; platforms web, mobile; code type js_ts; game types multiplayer)
  - Symptom: Rooms see state left by other rooms because a module-level constant array is mutated by room logic.
  - Fix: Clone shared constants per room, for example with Array.from or spread, before mutating them.
  - Root cause: Module-level objects are shared by every room in the process, so a mutation in one room changes all of them.
  - Self-check (runtime): Run two rooms that mutate the shared list and compare. Pass when: Each room keeps its own copy.
  - Sources: https://github.com/colyseus/colyseus/issues/689

- **Half-float updates with unreliable deltas jump by meters** (`fm_unity_ngo_half_float_unreliable_deltas_decode_offset`; engine unity_ngo; platforms pc, mobile, console, vr; code type csharp; game types multiplayer)
  - Symptom: With half-float precision and UseUnreliableDeltas on, a base update can be dropped as out of order, and later deltas decode about 2 m off. In a test with about 75 ms delay, plus or minus 20 ms jitter and 2% loss, the host copy normally trails by about 0.6 m but jumped 2.5 to 4.6 m.
  - Fix: Do not combine half floats with unreliable deltas, or update to the version with pull request 4252.
  - Root cause: Deltas are relative to a base state; if the base is discarded, later deltas are applied to the wrong reference.
  - Self-check (runtime): Run with about 75 ms delay, 20 ms jitter and 2% loss using half floats and unreliable deltas. Pass when: No position jumps of several meters occur.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/4248, https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/pull/4252

- **Distributed authority ownership requests fail after matches** (`fm_unity_ngo_distributed_authority_ownership_request_stuck`; engine unity_ngo; platforms pc, mobile, console, vr; code type csharp; game types multiplayer)
  - Symptom: In distributed authority, ownership requests intermittently fail after matches because an already requested flag is left over.
  - Fix: Call SetOwnershipStatus with Distributable and RequestRequired, passing true, in OnNetworkSpawn to reset the status.
  - Root cause: State from a previous request survived into the next session.
  - Self-check (runtime): Request ownership across several matches. Pass when: Every request succeeds.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3803

- **Timer node Out and Done look the same with one repetition** (`ch_armory_timer_out_vs_done_with_one_repetition`; engine armory; platforms pc, web; code type haxe; game types any)
  - Symptom: Logic wired to a timer's Done output behaves like the Out output when the timer repeats once, so the difference is missed until repetitions increase.
  - Fix: Use Out for an action on every repetition and Done for an action after all repetitions finish. With repetition 1 the two fire together, so test with more than one repetition.
  - Root cause: Per-step and completion signals coincide when there is only one step.
  - Self-check (runtime): Run the timer with 3 repetitions and count triggers on each output. Pass when: Out fires 3 times and Done fires once at the end.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2516

- **Platformer can double jump on a slope** (`fm_gdevelop_platformer_double_jump_on_slope`; engine gdevelop; platforms pc, web, mobile; code type visual_scripting; game types platformer)
  - Symptom: With repeated jumping while holding jump disabled, the platformer character can still double jump on a slope.
  - Fix: Update to the version with pull request 7687.
  - Root cause: Slope contact briefly counted as leaving and regaining the ground, which reset the jump while the button stayed held.
  - Self-check (runtime): Hold jump while standing on a slope with repeated jumping disabled. Pass when: The character jumps only once.
  - Sources: https://github.com/4ian/GDevelop/issues/7676, https://github.com/4ian/GDevelop/pull/7687

- **Shake object ignores layer time scale** (`fm_gdevelop_shake_extension_ignores_layer_time_scale`; engine gdevelop; platforms pc, web, mobile; code type visual_scripting; game types any)
  - Symptom: Setting a layer time scale does not slow or stop the Shake object extension, while tweens keep moving too.
  - Fix: Pause or stop shake effects explicitly when the layer time scale changes, and do not rely on layer time scale for slow motion of shakes.
  - Root cause: The extension advanced its timer with real time instead of the layer's scaled time.
  - Self-check (runtime): Set the layer time scale to 0 while an object shakes. Pass when: The shake stops with the layer.
  - Sources: https://github.com/4ian/GDevelop/issues/7762

- **Tilemap collisions use wrong masks when tile separation is above 0** (`fm_gamemaker_tilemap_collision_wrong_masks_with_tile_separation`; engine gamemaker; platforms pc, web, mobile; code type none; game types platformer)
  - Symptom: Tilemap collisions use the wrong collision masks when Tile Separation is greater than 0. A separation of 0 is correct.
  - Fix: Set tile separation to 0, or update to a fixed runtime. The regression is similar to issue 12219.
  - Root cause: Collision lookup computed tile indices with the separation included, shifting which mask was read.
  - Self-check (runtime): Collide with tiles on a tileset whose separation is above 0. Pass when: Collisions match the tile masks.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/16420

- **collision_point against a tilemap rounds to the nearest pixel** (`fm_gamemaker_collision_point_tilemap_rounds_to_nearest`; engine gamemaker; platforms pc, web, mobile; code type none; game types platformer)
  - Symptom: collision_point against a tile map rounds coordinates to the nearest pixel, with halves rounded to even, so testing pixel centers gives wrong results. collision_rectangle is correct.
  - Fix: Use collision_rectangle for tilemap checks, or avoid coordinates exactly on half pixels.
  - Root cause: Rounding to nearest with ties to even moves a point on a pixel boundary into a neighboring tile.
  - Self-check (runtime): Test collision_point at pixel centers along tile edges. Pass when: Results match collision_rectangle.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/16423

- **Test players struggle with simple controls** (`ch_players_struggle_with_simple_controls`; engine agnostic; platforms pc, mobile, web, console; code type none; game types any)
  - Symptom: Test players cannot find or cannot use controls that the designer considers simple.
  - Fix: First tell apart discovery from use. If players do not discover a control, show a prompt, which can appear only after the player stays idle so it does not bother players who do not need it. If they struggle to use it, offer a practice or free mode with no pressure, consider sensitivity options and remapping, and consider an optional simpler control scheme that still leaves depth for high scores.
  - Root cause: Not knowing a control exists and not being able to perform it are different problems with different fixes.
  - Self-check (runtime): Watch new players and note whether failures come from not finding a control or from failing to use it. Pass when: Players find and use the controls, with help offered only when they stall.
  - Sources: https://gamedev.stackexchange.com/q/172819

- **Randomly generated toggle puzzles may be unsolvable** (`ch_generate_solvable_puzzles_by_playing_in_reverse`; engine agnostic; platforms pc, mobile, web; code type none; game types puzzle)
  - Symptom: A lights-out style puzzle built from random boards can be unsolvable.
  - Fix: Start from the solved board and apply random moves in reverse. Because doing the same move twice undoes it, replaying those moves in reverse order solves the board, so at least one solution is guaranteed. Avoid clicking the same square more than once, or give each square a chance to be toggled.
  - Root cause: Moves that are their own inverse can be generated backward from the solution, which guarantees reachability.
  - Self-check (runtime): Generate many boards and replay the stored reverse moves. Pass when: Every generated board reaches the solved state.
  - Sources: https://gamedev.stackexchange.com/q/154074

### Wave 25 challenge nodes (12)

Added by Wave 25 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **A-Frame hand-tracking grab is offset after teleporting the rig away from the origin** (`fm_aframe_hand_tracking_grab_offset_after_teleporting_rig`; engine threejs; platforms vr, web; code type js_ts; game types vr_interaction)
  - Symptom: In A-Frame 1.8.0, grabbing with hand-tracking-grab-controls works at the origin, but after teleporting the rig away from the origin the grabbed object's position and rotation are off.
  - Fix: Update to the A-Frame release that includes PR #5855. Until then, apply the monkey patch linked in the issue.
  - Root cause: The wristObject of hand-tracking-controls did not take the world transform into account, so it stayed near the origin and acted as a pivot when grabbing and moving objects.
  - Self-check (runtime): Grab and move an object at the origin, teleport the rig away, and grab and move it again. Pass when: The grabbed object follows the hand the same way at the origin and away from it.
  - Sources: https://github.com/aframevr/aframe/issues/5854

- **A-Frame hand child collider triggers every collider when the hand has no joint pose** (`fm_aframe_hand_collider_triggers_all_when_no_joint_pose`; engine threejs; platforms vr, web; code type js_ts; game types vr_interaction)
  - Symptom: On Quest 3, when a hand-tracking hand leaves the headset view, a child collider on that hand causes every other collider in the scene to trigger.
  - Fix: Update to the A-Frame release that includes PR #5438.
  - Root cause: The trigger happened when the hand had no joint pose information, not merely when it stopped rendering. hand-tracking-controls did not check for a missing pose when updating the wrist objects, producing invalid values that threw off the collider logic.
  - Self-check (runtime): Move a tracked hand with a child collider out of view until tracking is lost, and log collider trigger events. Pass when: No unrelated colliders trigger while the hand has no joint pose.
  - Sources: https://github.com/aframevr/aframe/issues/5437

- **Vision Pro hand tracking updates at 30 Hz on visionOS 1** (`ch_aframe_vision_pro_hand_tracking_30hz_on_visionos_1`; engine threejs; platforms vr, web; code type js_ts; game types vr_interaction)
  - Symptom: Hand tracking in A-Frame felt jittery and low frame rate on Vision Pro while Quest 3 was smooth.
  - Fix: Treat 30 Hz hand updates as a platform limit on visionOS 1: smooth or interpolate hand motion rather than expecting per-frame updates. visionOS 2 updates hand tracking at the display refresh rate, 90 Hz.
  - Root cause: On visionOS 1, Vision Pro updated hand tracking only at 30 Hz, a platform behavior rather than an A-Frame bug.
  - Self-check (measure): Record hand joint update timestamps on Vision Pro and compare the update rate with the display refresh rate. Pass when: Hand poses update at the expected rate for the OS version, or smoothing hides the lower rate.
  - Sources: https://github.com/aframevr/aframe/issues/5445

- **A-Frame hand-controls and laser-controls misaligned on Quest 2** (`fm_aframe_quest2_hand_and_laser_controls_misaligned`; engine threejs; platforms vr, web; code type js_ts; game types vr_interaction)
  - Symptom: In A-Frame 1.4.2 on Meta Quest 2, hand-controls models were about 45 degrees off on the x axis, and laser-controls hands were off by about -48.67 degrees. The hand model also blocked the raycaster.
  - Fix: Update to the A-Frame release that includes PR #5766. As a workaround for the blocked ray, set the raycaster near value to about 0.1.
  - Root cause: The controller model orientation did not match the Quest 2 controller pose, and the ray started inside the hand model.
  - Self-check (runtime): Hold Quest 2 controllers and compare the virtual hand and laser orientation with the physical controllers, and check that the ray hits targets. Pass when: Virtual hands and lasers align with the controllers and the ray is not blocked by the hand model.
  - Sources: https://github.com/aframevr/aframe/issues/5321, https://github.com/aframevr/aframe/issues/5570

- **Godot XR Tools button animation ignores node process mode while paused** (`fm_godot_xr_tools_button_tween_ignores_pause_mode`; engine godot; platforms vr; code type gdscript; game types vr_interaction)
  - Symptom: XRToolsInteractableAreaButton on a pause menu does not animate while the scene tree is paused, even when the node's process mode is set to always.
  - Fix: Create the tween with the node's own create_tween(), which binds it to the current node, instead of get_tree().create_tween().
  - Root cause: A tween created from the scene tree follows the tree's pause state, not the process mode of the node that owns the button.
  - Self-check (runtime): Open the pause menu so the tree is paused, press the button, and observe its press animation. Pass when: The button animates while the tree is paused when its process mode is always.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/657

- **Godot XR Tools desktop turn resets camera X rotation in full XR** (`fm_godot_xr_tools_desktop_turn_resets_camera_x_in_xr`; engine godot; platforms vr; code type gdscript; game types vr_interaction)
  - Symptom: movement_desktop_turn.gd resets the player body camera X rotation to 0 even when a headset drives XR. The view looks unchanged, but gaze-pointer actions and other code that reads the camera rotation are affected.
  - Fix: Set clear_cam_x_when_body_not_active to false so desktop turn does not clear the camera X rotation in XR mode.
  - Root cause: Desktop movement code ran and cleared camera rotation even when the user was not in desktop mode.
  - Self-check (runtime): In a headset session with desktop turn present, tilt the head and read the camera X rotation used by the gaze pointer. Pass when: The camera X rotation follows the headset and is not reset to 0.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/684

- **Godot XR Tools grip interactables fail on Quest export with Jolt** (`fm_godot_xr_tools_grip_interactables_fail_with_jolt_on_quest`; engine godot; platforms vr, mobile; code type gdscript; game types vr_interaction)
  - Symptom: On Quest 2 and Quest 3S Android exports of the Godot XR Tools demo, gripping interactables does nothing, although the hand makes a fist from the same grip input. Grip works in SteamVR PC exports.
  - Fix: Switch the physics engine from Jolt back to the default Godot physics, which restored climbing and interaction. A suggested alternative is to build the mechanic with a 6DOF joint and lock the axes that should not move.
  - Root cause: The interactable grip behavior depended on the physics engine; with Jolt active the interactables did not respond, possibly related to the hinge implementation.
  - Self-check (runtime): Export the demo to a Quest headset with each physics engine and try to grip and climb interactables. Pass when: Grip interactions work on the Quest export.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/706

- **Godot XR Tools hands lag behind the body when moving** (`fm_godot_xr_tools_hands_lag_behind_body_when_moving`; engine godot; platforms vr; code type gdscript; game types vr_interaction)
  - Symptom: Hands lag behind the body as if interpolating the body's movement, only while moving, turning or jumping, with any Godot physics engine.
  - Fix: Instantiate the player_body.tscn scene from Godot XR Tools instead of using an XRToolsPlayerBody node directly.
  - Root cause: Not stated in the source; the reporter found that using the packaged player body scene removed the lag.
  - Self-check (runtime): Move, turn and jump while watching the hands relative to the body. Pass when: Hands stay aligned with the body during movement.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/886

- **Anchored tool parts freeze the character when equipped** (`fm_roblox_anchored_tool_freezes_character_on_equip`; engine roblox; platforms roblox; code type none; game types any)
  - Symptom: If any part of a tool is Anchored, the player character gets stuck in place when picking up or equipping the tool.
  - Fix: Make sure no tool parts are Anchored when the tool is carried. A collectible tool placed in the world may be anchored, but a script in the tool must unanchor its parts when it is collected.
  - Root cause: An anchored part cannot move, and once welded into the character it holds the whole character in place.
  - Self-check (runtime): Equip each tool and try to walk; for collectible pickups, collect the tool and then walk. Pass when: The character moves normally after equipping or collecting every tool.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/players/tools.md

- **Multiple parts named Handle make a tool attach at a random point** (`fm_roblox_multiple_handle_parts_attach_randomly`; engine roblox; platforms roblox; code type none; game types any)
  - Symptom: If a tool contains more than one part named Handle, one is chosen at random as the attachment point for the character's hand, so the character may hold a sword by its blade instead of its hilt.
  - Fix: Include only one part named Handle in each tool, and adjust grip position and orientation on that handle.
  - Root cause: The tool attaches to the hand through the part named Handle, and duplicate names leave the choice undefined.
  - Self-check (static): Count descendants named Handle in each Tool. Pass when: Every Tool has exactly one part named Handle.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/players/tools.md

- **Leaderboard skips a player whose leaderstats folder is not lowercase** (`fm_roblox_leaderstats_folder_wrong_case_hides_player`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A player does not appear on the leaderboard when the stats folder is named anything other than leaderstats in all lowercase letters.
  - Fix: Name the folder leaderstats with all lowercase letters.
  - Root cause: The leaderboard looks up a folder with an exact, case-sensitive name.
  - Self-check (static): Check each player's children for a folder named exactly leaderstats. Pass when: Every player with stats has a folder named exactly leaderstats and appears on the leaderboard.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/players/leaderboards.md

- **Character name and health display needs a Head part beside the Humanoid** (`ch_roblox_name_health_display_requires_head_sibling`; engine roblox; platforms roblox; code type none; game types any)
  - Symptom: A character's name and health display does not appear unless the Humanoid is inside a Model that contains a BasePart named Head, with both at the same level of the hierarchy. Occlusion also does not hide the display behind objects with Transparency above 0.99, or behind a Model that contains a Humanoid.
  - Fix: Keep the Humanoid and a BasePart named Head as siblings in the character Model. For hiding names behind cover, do not rely on nearly invisible parts or on other characters.
  - Root cause: The display locates its anchor by a Head part at the Humanoid's level, and occlusion ignores objects above 0.99 Transparency and other humanoid models.
  - Self-check (runtime): Spawn the character or NPC and check that the name and health display appears; test occlusion behind cover parts. Pass when: The display appears above the Head, and occlusion behaves as designed for the cover used.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/characters/name-health-display.md

### Wave 27 challenge nodes (6)

Added by Wave 27 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **A negative Roblox RopeConstraint WinchSpeed stops the winch instead of reversing it** (`fm_roblox_rope_negative_winch_speed_becomes_zero`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A winch rope stops moving when code sets a negative WinchSpeed to reverse direction.
  - Fix: Keep WinchSpeed positive and change WinchTarget to reel in or pay out. A negative WinchSpeed is reset to 0 rather than reversing the servo.
  - Root cause: WinchSpeed is a speed magnitude; direction comes from whether WinchTarget is shorter or longer than the current length.
  - Self-check (static): Scan scripts that write WinchSpeed and flag any assignment that can be negative. Pass when: WinchSpeed is always positive, and direction changes are made through WinchTarget.
  - Sources: https://create.roblox.com/docs/physics/constraints/rope

- **A Roblox PlaneConstraint keeps position in a plane but still lets the assembly tip out of it** (`fm_roblox_plane_constraint_does_not_restrict_rotation`; engine roblox; platforms roblox; code type luau; game types platformer)
  - Symptom: In a side-view game, a crate or character constrained to a plane still rotates out of that plane.
  - Fix: Add an AlignOrientation constraint, with RigidityEnabled turned on so the assembly never tilts out of the plane. PlaneConstraint only keeps one attachment on the plane and does not restrict rotation. Do not add AlignOrientation to avatars, whose controller already keeps them upright and needs to turn them left or right.
  - Root cause: PlaneConstraint is a positional constraint on one attachment; orientation is a separate degree of freedom handled by AlignOrientation.
  - Self-check (runtime): Push plane-constrained assemblies diagonally and measure rotation away from the plane normal. Pass when: Assemblies stay in the plane and do not tilt out of it, while avatars can still turn to face left or right.
  - Sources: https://create.roblox.com/docs/physics/2d-physics

- **Godot XR Tools snap zone never reacts because its body-entered signal is hooked up wrong** (`fm_godot_xr_snap_zone_body_entered_signal_typo`; engine godot; platforms vr, pc; code type gdscript; game types any)
  - Symptom: A snap zone does not snap objects that enter it.
  - Fix: Update Godot XR Tools to a version that includes the fix from pull request 727, which corrected the signal connection in the snap zone's body-entered handler. The bug was a simple typo in the connection.
  - Root cause: A misspelled signal handler name means the signal is never connected, so the snap logic never runs and no error is obvious.
  - Self-check (runtime): Move a pickable object into the snap zone and check that it snaps. Pass when: Objects entering the snap zone are snapped.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/728

- **A nearby Godot XR snap zone steals an item as the player grabs it** (`fm_godot_xr_nearby_snap_zone_steals_grabbed_item`; engine godot; platforms vr, pc; code type gdscript; game types any)
  - Symptom: When the player grabs an object out of one snap zone, a second nearby snap zone immediately grabs it.
  - Fix: Update to the XR Tools version that defers a snap zone's pickup attempt by one frame, so a direct grab can finish before another snap zone claims the object.
  - Root cause: When a snap zone drops an object for the player, other snap zones see the drop in the same frame and can claim it before the hand grab completes.
  - Self-check (runtime): Place two snap zones close together, snap an object in one, grab it, and check which hand or zone holds it. Pass when: The grabbed object ends up in the player's hand, not in the neighboring snap zone.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/359

- **Godot XR snap zones catch objects that fall or are thrown into them** (`fm_godot_xr_snap_zone_catches_thrown_or_falling_objects`; engine godot; platforms vr, pc; code type gdscript; game types any)
  - Symptom: Pickable objects fall or are thrown into a snap zone and snap there, and objects placed in snap zones at load can fall out on a standalone headset.
  - Fix: Update to the XR Tools version that resolved this with pull request 319, which added snap modes so a zone can require the object to be dropped in it, plus a way to snap objects on load.
  - Root cause: A snap zone that snaps on enter treats any object entering its area as placed, including ones that fell in, and proximity snapping on load is not reliable on every device.
  - Self-check (runtime): Drop and throw objects near snap zones, and load the scene on a standalone headset. Pass when: Only objects placed or dropped deliberately snap, and objects meant to start snapped stay snapped on load.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/311

- **Godot XR Tools grapple raycast passes through UI** (`fm_godot_xr_grapple_raycast_passes_through_ui`; engine godot; platforms vr, pc; code type gdscript; game types any)
  - Symptom: In the grappling demo, the grapple can attach through UI panels, so pointing at UI still moves the player.
  - Fix: Add the UI collision layers, reported as layers 21 and 23, to the grapple's collision mask so the grapple raycast is blocked by UI.
  - Root cause: A raycast only hits bodies on the layers in its collision mask; UI on layers outside the mask is invisible to it.
  - Self-check (runtime): Point the grapple at a UI panel and try to grapple. Pass when: The grapple does not pass through UI.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/760

### Wave 29 challenge nodes (10)

Added by Wave 29 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **A-Frame hand controllers parented to the camera do not follow rig movement** (`fm_aframe_hands_parented_to_camera_do_not_follow_rig_movement`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: The player moves through the VR world, but the hands stay behind.
  - Fix: Parent the hand-controls entities to the movement rig, alongside the camera, rather than to the camera.
  - Root cause: Movement controls move the rig. Hands parented to the camera do not share that rig transform in the reported setup, while hands placed in the rig move with it.
  - Self-check (runtime): Move with the controllers and compare hand positions with the rig. Pass when: Hands move with the player rig.
  - Sources: https://stackoverflow.com/questions/70401740, https://stackoverflow.com/a/70409750, Attribution: Stack Overflow question 70401740 by 17642402; answer 70409750 by 17642402; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/70401740; content paraphrased

- **A Roblox death check on HealthChanged stops working after respawn** (`fm_roblox_healthchanged_death_check_stops_after_respawn`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A script that detects death through HealthChanged works once, then stops after the character respawns.
  - Fix: Use the Humanoid Died event, and connect it again for each new character through CharacterAdded.
  - Root cause: Respawning replaces the character, so a connection to the old Humanoid no longer receives events.
  - Self-check (runtime): Kill and respawn the character, then trigger death again and check the handler runs. Pass when: Death is detected for every respawned character.
  - Sources: https://stackoverflow.com/questions/51041889, https://stackoverflow.com/a/51124848, Attribution: Stack Overflow question 51041889 by 8916091; answer 51124848 by 10018042; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/51041889; content paraphrased

- **Objects get clipped after re-entering WebXR because the session resets the far plane** (`fm_webxr_depthfar_resets_on_reentering_vr`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: A three.js WebXR scene looks correct the first time the player enters VR, but on the second and later entries objects are cut off.
  - Fix: When the session starts again, set the XR render state far depth to the scene camera far value, for example with session.updateRenderState({ depthFar: 10000 }). Do not assume the session keeps the scene camera settings between entries.
  - Root cause: The WebXR session copies the scene camera parameters only on the first entry. Later sessions start with default camera settings, and the default far plane of 1000 clipped geometry that the scene camera far plane of 10000 kept.
  - Self-check (runtime): Enter and exit VR several times and compare the XR camera far plane and visible geometry with the first entry. Pass when: Every VR entry uses the intended far plane and no object is clipped.
  - Sources: https://stackoverflow.com/questions/61846229, https://stackoverflow.com/a/61853849, Attribution: Stack Overflow question 61846229 by 6482496; answer 61853849 by 6482496; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/61846229; content paraphrased

- **A WebXR session never calls its animation frame callback until a base layer is set** (`fm_webxr_animation_callback_never_runs_without_base_layer`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: After requesting an immersive VR session, the callback passed to XRSession.requestAnimationFrame is never called, so the VR loop never starts.
  - Fix: Create a WebGL context with xrCompatible true, create an XRWebGLLayer from the session and that context, and set it as the session base layer with session.updateRenderState({ baseLayer }). The callback then runs even before anything is drawn.
  - Root cause: A WebXR session does not deliver animation frames until it is configured to render, which means it needs a base layer.
  - Self-check (runtime): Start an immersive session and check that the frame callback runs after the base layer is set. Pass when: The session frame callback runs repeatedly once the base layer is configured.
  - Sources: https://stackoverflow.com/questions/78998624, https://stackoverflow.com/a/78998667, Attribution: Stack Overflow question 78998624 by 19642323; answer 78998667 by 19642323; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/78998624; content paraphrased

- **Moving the A-Frame camera works on desktop but stops in VR mode** (`fm_aframe_camera_position_move_stops_in_vr_mode`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: A component moves the camera continuously toward the view direction on desktop, but the movement stops after switching to VR mode.
  - Fix: Move the rig or set the entity position through setAttribute instead of mutating the camera position directly. In the reported case, writing the new position with setAttribute on the entity made VR movement work.
  - Root cause: In VR mode the headset pose drives the camera, so directly changing the camera position is overwritten or ignored; moving the parent rig through the entity attribute updates the player position.
  - Self-check (runtime): Run the movement on desktop and in VR mode and compare the rig position over several seconds. Pass when: The player moves in the view direction in both desktop and VR mode.
  - Sources: https://stackoverflow.com/questions/48815937, https://stackoverflow.com/a/48819278, Attribution: Stack Overflow question 48815937 by 9046625; answer 48819278 by 8005106; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/48815937; content paraphrased

- **Armory crashes when a rigid body is removed inside its contact callback** (`fm_armory_removing_rigidbody_in_contact_callback_crashes`; engine armory; platforms pc; code type haxe; game types any)
  - Symptom: Calling object.remove() inside notifyOnContact crashes the game.
  - Fix: Do not remove the rigid body directly inside the contact callback; defer removal until after physics updates, or update Armory to a version that skips removed bodies in the physics late update.
  - Root cause: The physics world still runs lateUpdate over rigid bodies after the contact callback removed one, and then uses the removed body.
  - Self-check (runtime): Remove a rigid body from its contact callback during play and check for crashes. Pass when: The object is removed after contact without a crash.
  - Sources: https://github.com/armory3d/armory_legacy/issues/3044

- **A respawning NGO player appears at the death position for a frame on other clients when interpolation is on** (`fm_unity_ngo_respawn_by_reactivating_shows_old_position_one_frame`; engine unity_ngo; platforms pc; code type csharp; game types any)
  - Symptom: A player is disabled on death, moved to a spawn point and reactivated. With NetworkTransform interpolation on, other clients briefly see the player where they died before it moves to the spawn.
  - Fix: Teleport the player to the spawn with NetworkTransform.SetState and teleport enabled before making it visible again, or despawn with NetworkObject.Despawn(false) and respawn after repositioning.
  - Root cause: Reactivating an interpolated NetworkTransform lets remote clients interpolate from the last received position, so the old position shows for a tick.
  - Self-check (runtime): Kill and respawn a client-owned player with interpolation on, and watch remote clients frame by frame. Pass when: Remote clients see the player at the spawn point from the first visible frame.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3204

- **An in-scene NGO NetworkObject disabled when despawned does not respawn on clients** (`fm_unity_ngo_in_scene_object_disabled_when_despawned_never_respawns_on_clients`; engine unity_ngo; platforms pc; code type csharp; game types any)
  - Symptom: If an in-scene placed NetworkObject was disabled when it was despawned, clients never run OnNetworkSpawn when the server respawns it.
  - Fix: Update Netcode for GameObjects to a version with the fix, and re-enable anything disabled on the server before respawning the same in-scene object.
  - Root cause: The client-side respawn of an in-scene object did not handle the object being disabled at despawn time.
  - Self-check (runtime): Despawn an in-scene NetworkObject while disabled, respawn it from the server, and check OnNetworkSpawn on clients. Pass when: Clients invoke OnNetworkSpawn when the in-scene object respawns.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/2239

- **Pooled NGO NetworkObjects keep disconnected clients as observers and throw on respawn** (`fm_unity_ngo_pooled_object_keeps_disconnected_observers`; engine unity_ngo; platforms pc; code type csharp; game types any)
  - Symptom: With NetworkObject pooling, a client disconnect causes a KeyNotFoundException when a pooled object respawns.
  - Fix: Update to a Netcode for GameObjects version that clears observers before a pooled object respawns. As a workaround, hide the object from each connected client before despawning it into the pool.
  - Root cause: Observers were added on spawn or connect but not removed on despawn, so a pooled object kept client ids of clients that later disconnected.
  - Self-check (runtime): Pool objects, disconnect a client, respawn a pooled object, and check for errors. Pass when: Pooled objects respawn without errors after clients disconnect.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/2007

- **Destroying an NGO client player object instead of despawning it removes the client as an observer** (`fm_unity_ngo_destroying_player_object_removes_client_observer`; engine unity_ngo; platforms pc; code type csharp; game types any)
  - Symptom: After the host destroys a client player object, that client stops receiving RPCs and NetworkVariable updates from other network objects.
  - Fix: Despawn player objects instead of destroying them, and update to a version that handles destroyed player objects.
  - Root cause: In NGO 2.0.0, destroying the client player object removed the client from the observer lists of objects it was observing. NGO 1.11 kept the client observing.
  - Self-check (runtime): Have the host destroy a client player object, respawn the player, and check the client still receives RPCs and variable updates. Pass when: The client keeps receiving updates after its player object is replaced.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3059

### Wave 33 Thin-Coverage Challenge Playbook & Micro-Insights

#### Roblox TeleportService failures softlock players without TeleportInitFailed retry and backoff (`ch_roblox_teleport_init_failed_retry_softlock`)
- **Symptom:** Players click Play or enter a match portal, the UI locks into a loading overlay, and nothing happens when the teleport fails.
- **Fix:** Wrap `TeleportAsync` in `pcall`, connect `TeleportService.TeleportInitFailed` to retry only on transient `TeleportResult` codes (such as `Failure` or `Flooded`) with exponential backoff and a max-retry cap, and always restore player input/UI if retries exhaust.
- **Micro-insights:**
  - Roblox official Teleport docs recommend retrying `TeleportAsync` with a delay on `Flooded` or `Failure`, never on `Unauthorized` or `GameEnded`.
  - Always pass a `TeleportOptions` instance and check `ReservedServerAccessCode` validity before retrying.
- **Self-check (runtime):** Simulate a failed `TeleportAsync` in Studio and verify the loading overlay dismisses, controls unlock, and a clean retry prompt appears within the retry cap.
- **Sources:** [1](https://create.roblox.com/docs/projects/teleport)

#### Rojo resync shifts welded parts that share identical names at the same location (consider_but_test) (`ch_roblox_rojo_welded_same_name_parts_resync_shift`)
- **Symptom:** Welded level props or character attachments drift out of alignment after disconnecting and reconnecting Rojo.
- **Fix:** Give every welded sibling part inside a synced model a unique deterministic name (e.g. `Frame_Left`, `Frame_Right`), and assert part CFrame invariants after sync.
- **Micro-insights:**
  - Rojo matches instances by path/name when syncing; duplicate sibling names are ambiguous during reconciliation.
  - Maintainer could not reproduce on Win11 in rojo-rbx/rojo#1257 (reported on Win10 with 7.7.0-rc.1); kept as consider_but_test.
- **Self-check (static):** Run a model-tree check before Rojo sync that flags any parent containing two or more child BaseParts with the same Name.
- **Sources:** [1](https://github.com/rojo-rbx/rojo/issues/1257)

#### Roblox default 20 Hz character replication adds fixed mobile interpolation delay to responsive action loops (`ch_roblox_chrono_interpolation_delay_lag_comp`)
- **Symptom:** Fast-paced Roblox action games show noticeable hit-registration delay and rubbery remote character positions even on low-ping PCs.
- **Fix:** For competitive action games where default interpolation hurts feel, adopt a custom snapshot-replication and lag-compensation layer (such as Chrono's Native or Custom mode) that exposes dynamic interpolation delay and historical snapshots for server validation.
- **Micro-insights:**
  - Chrono's Native mode layers custom CFrame forwarding and snapshot history on top of Roblox replication for drop-in testing.
  - Chrono's Custom mode disables default replication for server-controlled NPCs to send compressed snapshots at lower bandwidth.
- **Self-check (measure):** Measure end-to-end visual-to-server hit latency on a moving target at 60 ms simulated RTT and verify server rewind aligns with rendered client pose.
- **Sources:** [1](https://github.com/Parihsz/Chrono)

#### GDevelop multiplayer server keeps player stuck in lobby when exiting without Back-to-Lobbies button (`ch_gdevelop_multiplayer_stale_lobby_on_back_navigation`)
- **Symptom:** Players who back out of a lobby cannot join or create a new match because the server reports they are already seated in a lobby.
- **Fix:** Route every exit path (UI button, Escape key, Android back button, scene unload) through a single Leave-Lobby action and wait for confirmation before changing scenes.
- **Micro-insights:**
  - Reproduced and confirmed in 4ian/GDevelop#6709; custom scene switches bypass lobby-leave cleanup.
  - Always bind keyboard/gamepad Cancel to the same leave-lobby event sheet function.
- **Self-check (runtime):** Enter a lobby, exit via Escape/custom menu button, and immediately attempt to join a second lobby; assert join succeeds without stale-lobby errors.
- **Sources:** [1](https://github.com/4ian/GDevelop/issues/6709)

#### GDevelop retry/scene-change leaves global timers and music overlapping when not reset explicitly (`ch_gdevelop_scene_transition_event_cleanup`)
- **Symptom:** After dying and retrying a level, two background music tracks play simultaneously or a previous round's global countdown fires immediately.
- **Fix:** Create a single reusable `ResetRunState` external event sheet called on scene start (and before retry) that resets all run-scoped global variables, clears timers, and checks `SoundOnChannelPlaying` before starting BGM.
- **Micro-insights:**
  - GDevelop scene timers reset on scene change, but global variables and playing audio channels persist across scenes.
  - Idempotent `ResetRunState` prevents retry bugs regardless of whether the player arrived from Title, Pause, or Game Over.
- **Self-check (runtime):** Trigger Game Over -> Retry three times in a row and assert active BGM channel count equals 1 and run timer starts at 0.0 s.
- **Sources:** [1](https://github.com/4ian/GDevelop/issues/6709)

#### GameMaker Box2D physics throws recurring production errors when NaN or Infinity reaches physics_apply_* (`ch_gamemaker_box2d_nan_infinity_physics_crash`)
- **Symptom:** Rare, hard-to-reproduce Box2D assertion/physics errors appear in production crash logs on players' devices.
- **Fix:** Wrap every `physics_apply_*` call in a guard helper that rejects `is_nan(v) || is_infinity(v)` and checks vector magnitude `> 1e-5` before dividing to normalize.
- **Micro-insights:**
  - Zero-distance knockback (`target.x == source.x && target.y == source.y`) is the #1 source of `0/0 = NaN` in `physics_apply_impulse`.
  - Reproduced cleanly in YoYoGames/GameMaker-Bugs#16641 by feeding NaN/Infinity to `physics_apply_*`.
- **Self-check (runtime):** Unit-test knockback and movement helpers with coincident source/target coordinates and `dt = 0`; assert no NaN/Infinity reaches any `physics_apply_*` call.
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/16641)

#### GameMaker silent event-execution skip when runtime script fails without visible player feedback (`ch_gamemaker_silent_code_execution_failure_syntax`)
- **Symptom:** A GameMaker build launches and renders, but a specific object or event stops running with no on-screen error message.
- **Fix:** Register a `exception_unhandled_handler` during boot to log and surface fatal script faults in dev/QA builds, and enable strict GML compiler checks before export.
- **Micro-insights:**
  - Silent non-execution in exported builds hides root-cause stack traces unless an explicit unhandled-exception hook logs them.
  - Run headless smoke playtests that assert core gameplay state transitions advance within a timeout.
- **Self-check (log):** Install `exception_unhandled_handler` in QA builds and fail automated playtests on any logged exception or stalled gameplay tick.
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/16646)

#### Armory3D removing a RigidBody object directly inside notifyOnContact crashes Bullet physics (`ch_armory_rigidbody_remove_in_notifyoncontact_crash`)
- **Symptom:** Game crashes immediately when a projectile or pickup destroys itself inside a `notifyOnContact` handler.
- **Fix:** Queue the object for removal (e.g. push to a `pendingRemove` array) inside `notifyOnContact` and call `object.remove()` in the next `notifyOnUpdate` or `notifyOnLateUpdate` pass after the physics step completes.
- **Micro-insights:**
  - Bullet physics iterates active contact manifolds during the step; freeing a rigid body inline invalidates live pointers.
  - Deferring `remove()` by one frame also allows audio/VFX spawn hooks to read the contact transform safely.
- **Self-check (runtime):** Spawn 20 fast projectiles that destroy on impact in a single frame and verify zero physics crashes or duplicate pickup triggers.
- **Sources:** [1](https://github.com/armory3d/armory/issues/3044)

#### Armory3D Bullet physics leaks native body/shape memory across repeated scene reloads (`ch_armory_bullet_physics_memory_leak_on_scene_reload`)
- **Symptom:** Memory usage climbs steadily after each level retry or wave clear until HTML5/WASM throws an out-of-memory error.
- **Fix:** Pool frequently spawned physics bodies (projectiles, debris) by disabling/repositioning them instead of allocating new Bullet bodies, and verify `PhysicsWorld.active.removeRigidBody` runs in `notifyOnRemove`.
- **Micro-insights:**
  - HTML5/WASM exports have fixed linear memory ceilings, making native Bullet allocations fail much sooner than on desktop.
  - Object pooling eliminates both GC spikes and native Bullet shape leaks.
- **Self-check (measure):** Reload a physics-heavy scene 20 times in a row and assert RSS/WASM heap growth stays below 5% after warm-up.
- **Sources:** [1](https://github.com/armory3d/armory/issues/1574)

#### D02.6 Opening lore walls cause first-session abandonment; drop players into an active 30-second verb (`ch_d026_active_opening_30s_no_lore_wall`)
- **Symptom:** First-session playtesters skip dialogue rapidly, miss the goal, or quit during the opening 60 seconds.
- **Fix:** Put the player in control of the core verb within 30 seconds of launch, frame one unmistakable visual goal in the opening camera view, and deliver backstory only as optional environmental details or post-action beats.
- **Micro-insights:**
  - Measure 'time to first meaningful player verb' in every onboarding playtest; target <= 30 seconds.
  - Scenes that demonstrate stakes through immediate action outperform text summaries in comprehension tests.
- **Self-check (measure):** Time a fresh playtest from app launch to first core-verb input; fail the onboarding gate if passive text blocks input past 30 seconds.
- **Sources:** [1](https://www.gamedeveloper.com/design/environmental-storytelling-creating-immersive-3d-worlds-using-lessons-learned-from-the-theme-park-industry)

#### D02.6 Environmental storytelling fails readability when props lack clear sightlines and contrast (`ch_d026_environmental_storytelling_sightline_cues`)
- **Symptom:** Players walk past carefully placed lore props or fail to understand why an area is dangerous without a pop-up explanation.
- **Fix:** Stage environmental story beats directly along the forward sightline at choke points, use value/lighting contrast (warm vs cool accents) to separate focal props from background geometry, and pair visual before/after states with a subtle spatial audio cue.
- **Micro-insights:**
  - Theme-park 'weenies' (tall, lit focal landmarks) pull player attention naturally without HUD arrows.
  - Test environmental readability by muting dialogue/text and asking a fresh tester what happened in the room.
- **Self-check (runtime):** Capture a screenshot from the player's entry camera, convert to grayscale, and verify the focal story prop stands out in the top contrast band along the center-third sightline.
- **Sources:** [1](https://www.gamedeveloper.com/design/environmental-storytelling-creating-immersive-3d-worlds-using-lessons-learned-from-the-theme-park-industry)

#### D02.6 Earned curiosity gaps and pacing valleys sustain retention without manipulative FOMO (`ch_d026_honest_curiosity_payoff_no_dark_patterns`)
- **Symptom:** Players either burn out from relentless combat/noise or disengage because mystery teasers never pay off or feel like manipulative FOMO traps.
- **Fix:** Alternate high-intensity encounters with brief safe recovery valleys (10–30 s) where players inspect rewards or spot the next visible landmark; ensure every teased mystery resolves into a real gameplay discovery, with zero punishing login streaks or fake scarcity.
- **Micro-insights:**
  - Contrast makes peaks memorable: a quiet breathing room right before a boss or reveal amplifies perceived scale.
  - Hard rule (GAME_ETHOS): never use punishing streaks, countdown FOMO on kids, or undisclosed paid randomness to manufacture retention.
- **Self-check (static):** Audit progression and daily-reward configs to confirm zero streak-punishment penalties, zero fake scarcity timers, and explicit recovery beats between consecutive encounters.
- **Sources:** [1](https://www.gamedeveloper.com/design/environmental-storytelling)

### Wave 35 Thin-Coverage Challenge Playbook & Micro-Insights

#### Roblox SurfaceGui buttons ignore clicks when the SurfaceGui is parented to the part (`fm_roblox_surfacegui_buttons_need_playergui_and_canquery`)
- **Symptom:** TextButtons or ImageButtons drawn on a part through a SurfaceGui never fire Activated or MouseButton1Click, even though they render correctly.
- **Fix:** Parent the SurfaceGui to the player's PlayerGui (normally by placing it in StarterGui) and set its Adornee to the part, and make sure the part's CanQuery is true.
- **Core insight:** SurfaceGui buttons only receive input when the SurfaceGui lives under PlayerGui and the adornee part keeps CanQuery true.
- **Micro-insights:**
  - A SurfaceGui parented directly to the part still renders, so the failure looks like a broken button script rather than a parenting problem.
  - CanQuery=false on the adornee part blocks input to the SurfaceGui even when the parenting is correct.
  - BillboardGui buttons follow the same PlayerGui parenting rule.
- **Self-check (runtime):** In a play test, click each SurfaceGui button and assert Activated fires; assert the SurfaceGui is a descendant of PlayerGui and the adornee part has CanQuery true. Pass when: Every interactive SurfaceGui button fires its click event and passes both parenting and CanQuery checks.
- **Sources:** [1](https://create.roblox.com/docs/ui/in-experience-containers)

#### Roblox BillboardGui buttons ignore input when the BillboardGui is not under PlayerGui (`fm_roblox_billboardgui_buttons_need_playergui`)
- **Symptom:** Buttons inside a BillboardGui floating above a part render but never respond to clicks or taps.
- **Fix:** Parent the BillboardGui to the player's PlayerGui (via StarterGui) and set its Adornee to the part or attachment it should float over.
- **Core insight:** BillboardGui buttons receive input only when the BillboardGui is parented under PlayerGui.
- **Micro-insights:**
  - Rendering does not prove interactivity: a BillboardGui parented to the part displays normally but receives no input.
  - This is separate from the Active default: script-created BillboardGuis also default Active to false.
- **Self-check (runtime):** Click each BillboardGui button in play mode and assert the click event fires; assert the BillboardGui is a descendant of PlayerGui. Pass when: All BillboardGui buttons respond and are parented under PlayerGui.
- **Sources:** [1](https://create.roblox.com/docs/ui/in-experience-containers)

#### Roblox DragDetector movement limits drift because each drag resets them (`fm_roblox_dragdetector_limits_reset_without_reference_instance`)
- **Symptom:** A draggable part with MinDragTranslation/MaxDragTranslation can be dragged farther and farther, because the allowed range moves with the object after every drag.
- **Fix:** Set the DragDetector's ReferenceInstance to a fixed part that defines the reference frame, so limits stay relative to that frame instead of the object's current position.
- **Core insight:** Give a limited DragDetector a fixed ReferenceInstance, or its limits reset to the object's current pose on every drag.
- **Micro-insights:**
  - Without a ReferenceInstance, each drag resets the limits to the object's own current world position and orientation.
  - For draggable children of a model, use a part inside the model (for example a desk top) as ReferenceInstance so dragging stays consistent when the model is rotated.
  - DragDetectors do not respond in Studio while the Select, Move, Scale or Rotate tools are active, which can look like the same bug.
- **Self-check (runtime):** Drag the object to its limit, release, and drag again in the same direction; assert its position does not pass MaxDragTranslation relative to ReferenceInstance. Pass when: Repeated drags never move the object beyond the configured limits.
- **Sources:** [1](https://create.roblox.com/docs/ui/3D-drag-detectors)

#### Roblox UIListLayout silently overrides scripted Position, Rotation and Size of siblings (`fm_roblox_uilistlayout_overrides_sibling_position`)
- **Symptom:** Setting Position or Size on a UI element inside a list does nothing or is reverted, so menus ignore scripted placement.
- **Fix:** Control placement through the layout (LayoutOrder, padding, alignment) instead of Position, or remove the layout from that container.
- **Core insight:** Inside a UI layout, place children with LayoutOrder and layout settings, because the layout overrides their Position and Size.
- **Micro-insights:**
  - Once inserted, a UIListLayout overrides or influences Position, Rotation and/or Size of all sibling GuiObjects.
  - UIGridLayout and UITableLayout override Position and/or Size of siblings the same way.
- **Self-check (runtime):** After the layout runs, set Position on a child and assert the child's AbsolutePosition follows the layout, then assert placement changes are made through LayoutOrder. Pass when: No script relies on Position or Size writes for children controlled by a layout.
- **Sources:** [1](https://create.roblox.com/docs/ui/list-flex-layouts) [2](https://create.roblox.com/docs/ui/grid-table-layouts)

#### Roblox UISizeConstraint or UIAspectRatioConstraint overrides the layout's size (`fm_roblox_ui_size_constraint_overrides_layout`)
- **Symptom:** A list or grid item ends up a different size than the layout assigns, and changing the layout settings has no effect.
- **Fix:** Remove or adjust the UISizeConstraint/UIAspectRatioConstraint on the item, or accept that the constraint controls its size.
- **Core insight:** A UISizeConstraint or UIAspectRatioConstraint on a layout item wins over the layout's size.
- **Micro-insights:**
  - When an item is controlled by both a layout such as UIListLayout and a UISizeConstraint, the constraint overrides the layout.
  - UIAspectRatioConstraint overrides the layout the same way.
  - Constraints must be children of the GuiObject they constrain.
- **Self-check (static):** Scan GuiObjects that are siblings of a UIListLayout/UIGridLayout and flag any that also contain a UISizeConstraint or UIAspectRatioConstraint not documented as intended. Pass when: No unintended size or aspect constraint sits on a layout-controlled item.
- **Sources:** [1](https://create.roblox.com/docs/ui/size-modifiers)

#### Roblox localization removes rich text formatting tags (`fm_roblox_localization_strips_rich_text_tags`)
- **Symptom:** Colored or bold rich text displays correctly in the source language but loses its formatting in translated languages.
- **Fix:** Re-apply the rich text tags manually to each localized string in the localization table.
- **Core insight:** Localization strips rich text tags, so re-add them to every translated string.
- **Micro-insights:**
  - Localizing a game removes rich text formatting tags from the translated strings.
  - Rich text must also be enabled per object through its RichText property, and every tag needs an opening and closing tag.
- **Self-check (static):** For each localized entry whose source contains rich text tags, assert the translated value contains the same tags. Pass when: Every translated rich text string keeps its formatting tags.
- **Sources:** [1](https://create.roblox.com/docs/ui/rich-text)

#### Roblox TV remote players are treated as full gamepad players (`fm_roblox_tv_remote_misdetected_as_gamepad`)
- **Symptom:** A game shows thumbstick prompts or expects thumbstick input for a player using a TV remote, because the remote arrives as a gamepad.
- **Fix:** Detect a micro gamepad by checking that the preferred gamepad (Gamepad1) supports neither Thumbstick1 nor Thumbstick2. To identify a TV remote specifically, also check that it supports ButtonCenter. Do not rely on PreferredInput MicroGamepad yet, because it is not currently set for these devices.
- **Core insight:** Identify a TV remote by missing thumbsticks on the preferred gamepad, plus ButtonCenter, not by input type or PreferredInput.
- **Micro-insights:**
  - TV remote button events currently map to legacy gamepad keycodes before reaching experience code.
  - Gamepad1 is always the most preferred connected gamepad; if another gamepad is connected, it occupies Gamepad1 instead of the remote.
  - Bind actions to the legacy events through the Input Action System or ContextActionService.
- **Self-check (runtime):** With the TV remote emulated, assert the game detects a micro gamepad; with a full gamepad connected, assert it does not. Pass when: TV remote and full gamepad players are classified correctly.
- **Sources:** [1](https://create.roblox.com/docs/input/micro-gamepad)

#### Bevy Replicon client events are queued on wasm but never delivered (`fm_bevy_replicon_wasm_client_events_stuck_waiting_for_tick`)
- **Symptom:** On a wasm32 browser client, logs show a server event queued with its replication tick, but no EventReader or observer ever receives it, while a native client against the same server works.
- **Fix:** Treat a queued-but-undelivered event as a sign that replication for that tick never arrived. Check the browser transport for lost or failed fragments (the reported case was a WebSocket transport failing to reassemble a message with InvalidPayloadLength) and report it to the transport. Events that must arrive before replication starts should be marked independent.
- **Core insight:** A Replicon event that is queued but never read means its tick's replication update never arrived, often because the transport lost it.
- **Micro-insights:**
  - A queued event means the client did not receive replication for that tick; events wait for the replication data of their tick.
  - Replication updates travel on a reliable channel, so a lost update leaves the event stuck in the queue.
  - The failure was specific to the wasm WebSocket transport, not to the event API.
- **Self-check (log):** On the wasm client, enable trace logging for the replication crate and transport; assert no event stays queued across ticks and no fragment reassembly errors appear. Pass when: Every queued client event is delivered, and the transport logs no fragment failures.
- **Sources:** [1](https://github.com/simgine/bevy_replicon/issues/470)

#### Colyseus client room.state is undefined because the ESM schema build ignored class-field settings (`fm_colyseus_esm_schema_build_leaves_client_state_undefined`)
- **Symptom:** The room returned by Client.create has state undefined on the client, while the server room.state is fine.
- **Fix:** Update @colyseus/schema to a version that includes the ESM build fix. If state is still missing, check that legacy decorators are preserved by the build, because without them the server does not identify @type() properties.
- **Core insight:** An undefined Colyseus client state can come from the schema package's ESM build mishandling class fields, not from room code.
- **Micro-insights:**
  - The ESM build of @colyseus/schema was not using the useDefineForClassFields config; fixed in a later schema release.
  - Lost legacy decorators are a second way the server fails to recognize schema properties.
- **Self-check (build):** Build the client and server with the production bundler, join a room, and assert room.state is defined and contains the schema fields. Pass when: Client room.state is defined and matches the server schema after a production build.
- **Sources:** [1](https://github.com/colyseus/colyseus/issues/739)

#### Colyseus state stops syncing when TypeScript compiles class fields for ES2022 or ESNext (`fm_colyseus_ts_class_fields_clobber_schema_setters`)
- **Symptom:** A TypeScript Colyseus server compiles, but clients stop receiving state updates.
- **Fix:** Set "useDefineForClassFields": false in tsconfig.json, or avoid declaring schema fields as class fields that overwrite the accessors installed by @type().
- **Core insight:** ES2022 class fields overwrite Colyseus schema accessors, so state changes stop syncing unless useDefineForClassFields is false.
- **Micro-insights:**
  - The problem only appears for TypeScript compiled to ES2022/ESNext.
  - Public instance fields are added with Object.defineProperty right after super() returns, which replaces the schema accessors.
  - The documented workaround is useDefineForClassFields false in tsconfig.json.
- **Self-check (build):** Compile with the project tsconfig, connect a client, change a server state field, and assert the client receives the change. Pass when: Client state updates after server changes under the project's TypeScript target.
- **Sources:** [1](https://github.com/colyseus/colyseus/issues/510)

#### Colyseus static onAuth does not run when a client joins with joinById (`fm_colyseus_static_onauth_skipped_by_joinbyid`)
- **Symptom:** Authentication logic in a static onAuth is skipped when players join a specific room by id, so unauthorized clients can enter.
- **Fix:** Do not rely on static onAuth for joins made with joinById; put authorization in the instance onAuth, and test every join path.
- **Core insight:** Static onAuth did not run for joinById, so authorization must be checked on every join path.
- **Micro-insights:**
  - The maintainer confirmed static onAuth not firing for joinById was an oversight in the static onAuth design.
  - joinById still performs a room lookup, so the room exists but the static auth hook is bypassed.
- **Self-check (runtime):** Attempt joinById with invalid credentials and assert the join is rejected. Pass when: Every join method, including joinById, rejects unauthorized clients.
- **Sources:** [1](https://github.com/colyseus/colyseus/issues/677)

#### MonoGame WindowsGL sprites stutter even at 60 fps (`fm_monogame_windowsgl_sprite_stutter_timer_resolution`)
- **Symptom:** On the WindowsGL platform, a sprite moving at constant speed stutters, although the game runs at 60 fps. DirectX builds did not show it.
- **Fix:** Check the Windows timer resolution. The stutter was tied to the default ~15.6 ms timer resolution; it disappeared when another application had raised the resolution to 1 ms. On DirectX, disabling SynchronizeWithVerticalRetrace was separately found to cause choppiness.
- **Core insight:** WindowsGL sprite stutter tracked the coarse 15.6 ms Windows timer resolution used for frame pacing.
- **Micro-insights:**
  - ClockRes read 1 ms while other applications were open and 15.625 ms after they were closed, and the stutter returned.
  - The OpenGL test kept the 15.625 ms resolution while running.
  - For DirectX builds, graphics.SynchronizeWithVerticalRetrace = false caused choppiness.
- **Nearby-solution trace:** ch_fixed_timestep_spiral_guard
- **Self-check (measure):** Log frame intervals while a sprite moves at constant speed and read the timer resolution; assert frame intervals are even. Pass when: Frame intervals stay even and sprite motion shows no stutter.
- **Sources:** [1](https://github.com/MonoGame/MonoGame/issues/4202)

#### GameMaker Windows delta_time still fluctuates and causes visible stutter (`fm_gamemaker_windows_delta_time_fluctuation_stutter`)
- **Symptom:** On Windows, delta_time fluctuates and movement visibly stutters, even on runtime 2024.13.1.242 which included an earlier pacing fix.
- **Fix:** Update to runtime 2024.1400.1.909 or later, where the remaining fluctuation was verified fixed. Do not enable the legacy DXGI_SWAP_EFFECT_DISCARD option as a workaround, because it can crash the game.
- **Core insight:** Remaining Windows delta_time stutter was fixed in GameMaker runtime 2024.1400.1.909; the legacy swap-effect flag crashes instead.
- **Micro-insights:**
  - The earlier fix in #9376 reduced but did not remove the fluctuation.
  - The pacing changes were in beta runtime 907 even though the release notes did not mention them.
  - Enabling DXGI_SWAP_EFFECT_DISCARD makes the game crash.
- **Self-check (measure):** Log delta_time each frame on Windows and assert the variation stays within a small tolerance. Pass when: delta_time stays stable and motion shows no stutter.
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/11343)

#### GameMaker pong ball gets stuck inside the paddle (`fm_gamemaker_pong_ball_stuck_inside_paddle`)
- **Symptom:** When the ball hits the top or bottom of a paddle, it stays inside, reversing x speed every step but never leaving.
- **Fix:** On collision, move the ball to the correct distance outside the paddle, and force its horizontal speed away from the paddle, for example with abs() or by setting direction from paddle to ball.
- **Core insight:** Separate the ball from the paddle and force it away, or repeated reversals trap it inside.
- **Micro-insights:**
  - Reversing speed while still overlapping makes the next step reverse it again.
  - Separating the ball from the paddle stops repeated collisions.
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Drive the ball into paddle edges repeatedly and assert it leaves the paddle within one step after each hit. Pass when: The ball never remains overlapping a paddle.
- **Sources:** [1](https://stackoverflow.com/questions/52789219)

#### Netcode for GameObjects sends a stale NetworkList event when a hidden object is shown again (`fm_unity_ngo_stale_networklist_event_when_object_reshown`)
- **Symptom:** When a client re-observes an object whose NetworkList changed while hidden, the client receives a stale list event.
- **Fix:** Update to an NGO version that includes the fix merged to develop for stale NetworkList events on re-shown objects.
- **Core insight:** A re-shown network object must deliver current NetworkList state, not stale queued events.
- **Micro-insights:**
  - The server kept removing list entries while the object was hidden from the client.
  - The reporter confirmed the fix in the main project after it was merged to develop.
- **Self-check (runtime):** Hide an object from a client, change its NetworkList, show it again, and assert the client's list events match the current list. Pass when: Clients see only current NetworkList state after an object is shown again.
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/2306)

#### Unreal AddDynamic in a constructor does not bind the overlap event (`fm_unreal_adddynamic_in_constructor_not_bound`)
- **Symptom:** An overlap handler bound with AddDynamic in the actor constructor is never called, but works when bound in BeginPlay.
- **Fix:** Move AddDynamic bindings out of the constructor into PostInitializeComponents() or BeginPlay().
- **Core insight:** Bind dynamic delegates in PostInitializeComponents or BeginPlay, not in the constructor.
- **Micro-insights:**
  - AddDynamic in the constructor can also cause Blueprint corruption.
  - Binding in BeginPlay made the overlap fire.
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (static):** Scan constructors for AddDynamic calls and flag them. Pass when: No constructor binds dynamic delegates.
- **Sources:** [1](https://stackoverflow.com/questions/64839138)

## Wave 38: Challenge Playbook & Micro-Insights

### Levels are built before the core fight feels good (`ch_tune_short_combat_loop_before_building_levels`)
- **Platforms / Engine / Language:** roblox, web, vr | `core` | none
- **Symptom:** Many levels or encounters are built, but the basic fight feels weak, so later content cannot rescue it.
- **Root cause:** Content multiplies the core interaction. If the core interaction is not satisfying, more content repeats the weakness.
- **Fix:** Consider, but test: tune one short, satisfying combat loop first, then vary terrain and enemies around that same loop.
- **Self-check (measure):** Play the core encounter alone for several minutes with placeholder art, then compare player behavior and ratings before and after tuning. Pass when: Players keep choosing to repeat the core encounter, and the tuned version rates higher than the untuned one.
- **Micro-insights:** Evidence status: consider_but_test, low confidence. Test: prototype the lesson in a small encounter and compare player behavior with and without it. Related to testing the core before adding systems.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://x.com/PlainQuote/status/2138503401361252597)

### Players play too cautiously, or damage has no lasting cost (`ch_regenerating_shield_over_persistent_health`)
- **Platforms / Engine / Language:** roblox, web, vr | `core` | none
- **Symptom:** Players avoid fights because every hit is permanent, or they rush in because damage never matters.
- **Root cause:** Separating recoverable damage from lasting damage lets players take short risks while keeping a long-term cost for mistakes.
- **Fix:** Consider, but test: give a regenerating shield on top of slower-recovering health, so players can enter fights boldly while reckless damage still has a lasting cost.
- **Self-check (measure):** Playtest the same encounter with health only and with shield plus health, and record how often players engage, retreat and die. Pass when: Players engage more readily with the shield, while repeated mistakes still reduce health.
- **Micro-insights:** Evidence status: consider_but_test, low confidence. Test: prototype both versions in one encounter and compare engagement and deaths.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://x.com/PlainQuote/status/2138503401361252597)

### Build variety is missing because upgrades are handed out without choice (`ch_distinct_upgrade_draft_choices`)
- **Platforms / Engine / Language:** roblox, web, vr | `core` | none
- **Symptom:** Players receive upgrades automatically or see options that feel the same, so runs play alike.
- **Root cause:** Choice creates ownership and variety when options lead to different play styles.
- **Fix:** Consider, but test: offer a few distinct upgrades and let the player choose one. Make options differ in how they change play, not only in numbers, and never tie the choice to timers or pressure.
- **Self-check (measure):** Offer drafts across several runs and record which options are picked and how builds differ. Pass when: Players pick different options across runs and builds play differently.
- **Micro-insights:** Evidence status: consider_but_test, low confidence. Test: measure enjoyment and clarity, and reject it if it relies on pressure, fake progress or compulsion.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://x.com/Jessica74087045/status/2138373765947916457)

### Upgrades only add numbers, so choices are obvious (`ch_tradeoff_upgrade_shows_downside_before_accepting`)
- **Platforms / Engine / Language:** roblox, web, vr | `core` | none
- **Symptom:** Every upgrade is purely positive, so there is no interesting decision.
- **Root cause:** A trade-off makes a choice meaningful only when the player can see and weigh both sides honestly.
- **Fix:** Consider, but test: pair a strong upgrade with a clear downside, show the downside before accepting, and allow refusal.
- **Self-check (static):** Check that each trade-off upgrade shows its downside on the offer screen and has a refuse option; record acceptance and refusal rates. Pass when: Downsides are visible before accepting, refusal is possible, and players sometimes refuse.
- **Micro-insights:** Evidence status: consider_but_test, low confidence. Test: measure enjoyment and clarity, and reject hidden downsides.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://x.com/Jessica74087045/status/2138373765947916457)

### Death has no immediate goal, so players quit after dying (`ch_recoverable_death_drop_gives_immediate_goal`)
- **Platforms / Engine / Language:** roblox, web, vr | `core` | none
- **Symptom:** After dying, players lose progress with nothing to aim for right away.
- **Root cause:** A reachable recovery goal turns a setback into a short objective, while a safety net keeps the loss fair.
- **Fix:** Consider, but test: drop recoverable currency at the death location, with a small safety net so one mistake does not erase everything. Show clearly what was dropped and where.
- **Self-check (measure):** Record whether players go back for dropped currency and whether they quit after deaths, with and without the drop. Pass when: Players often recover drops, and quitting after death does not increase.
- **Micro-insights:** Evidence status: consider_but_test, low confidence. Test: compare retry and quit rates with and without recoverable drops. Do not use loss to pressure purchases.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://x.com/Jessica74087045/status/2138373765947916457)

### The maker cannot see their own game's confusion (`ch_watch_strangers_play_without_helping`)
- **Platforms / Engine / Language:** roblox, web, vr | `core` | none
- **Symptom:** The creator knows how everything works, so confusing spots go unnoticed.
- **Root cause:** Familiarity hides usability problems. First-time players reveal them only when they are not guided.
- **Fix:** Consider, but test: watch people who have never seen the game play it, without helping or explaining, and note where they hesitate, get lost or misread controls.
- **Self-check (measure):** Record silent playtests and list moments of hesitation or wrong actions with timestamps. Pass when: Each confusing moment is logged and linked to a fix or a decision to keep it.
- **Micro-insights:** Evidence status: consider_but_test, low confidence. Test: compare issues found by silent observation with issues reported by guided testers.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://x.com/leolee_log/status/2138579163963633759)

### One strategy beats every other, so competitive play becomes one-note (`ch_intransitive_counters_prevent_single_dominant_strategy`)
- **Platforms / Engine / Language:** roblox, web, vr | `core` | none
- **Symptom:** Balancing options by making them equally strong is fragile: a small mismatch leaves one option strictly best, and everyone picks it.
- **Root cause:** With transitive strength and a finite set of options, some option is never weaker than the others. Cycles of counters remove a single best option and let the player community balance itself.
- **Fix:** Use intransitive counters, where each option beats some options and loses to others, like rock, paper and scissors, so players can switch strategies to counter popular choices.
- **Self-check (measure):** Simulate or log matches between strategies and build a win matrix; check for cycles and for any strategy with no counter. Pass when: Every strategy has at least one counter, and usage is spread across strategies.
- **Micro-insights:** Paraphrased from Game Development Stack Exchange, CC BY-SA. This fits games where players compete against each other.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://gamedev.stackexchange.com/q/149195), [2](https://gamedev.stackexchange.com/a/149211)
- **Attribution:** Game Development Stack Exchange question 149195 and answer 149211, licensed CC BY-SA; content paraphrased

### Quest lines become rigid sequences that break when players act out of order (`ch_model_quests_as_npc_and_world_state`)
- **Platforms / Engine / Language:** roblox, web, vr | `core` | none
- **Symptom:** Quests are scripted as ordered steps, so players who discover things differently get stuck or see contradictions.
- **Root cause:** Ordered quest steps couple interactions together. State-based interactions are decoupled, so order and discovery path matter less.
- **Fix:** Model the state of NPCs and the world instead of a quest line. Let interactions change those states independently, so a goal can be approached in several ways and new alternatives can be added without rewriting existing NPCs.
- **Self-check (runtime):** Run scripted playthroughs that complete quest goals in different orders and check that each reaches a consistent end state. Pass when: Every valid order reaches a consistent state with no stuck quest.
- **Micro-insights:** Wide quests are lists of interactions that can happen independently. Paraphrased from Game Development Stack Exchange, CC BY-SA.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://gamedev.stackexchange.com/q/204311), [2](https://gamedev.stackexchange.com/a/204349)
- **Attribution:** Game Development Stack Exchange question 204311 and answer 204349, licensed CC BY-SA; content paraphrased

## Wave 39: Challenge Playbook & Micro-Insights

### After a Phaser scene restarts, only the last held key still counts as pressed (`ch_phaser_held_keys_lost_after_scene_restart`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** A local two-player game restarts the scene when a player falls. If both players keep holding their move keys, only the key pressed last is registered after the restart.
- **Root cause:** Held-key state lives in the Key objects. Destroying them on shutdown loses that state, and the OS key repeat only refreshes the most recently pressed key, so other held keys stay unregistered.
- **Fix:** Reuse the same Key objects across scene restarts instead of creating new ones. Remove them without destroying them before shutdown, and add them back with addKey, which accepts an existing Key object. The operating system repeats keydown only for the last key pressed, and Phaser destroys Key objects when the keyboard plugin shuts down, so newly created Key objects do not know about keys that are still held.
- **Self-check (runtime):** In an automated test, hold two movement keys, restart the scene, and read both Key objects' isDown without releasing. Pass when: Both held keys report isDown after the restart.
- **Micro-insights:** Phaser forum 'Issue when holding keyboard input as the scene restart': the solution says the OS sends a repeating keydown event for only the last key pressed and Key objects are destroyed when a scene is shutdown; the fix is to reuse the same Key objects across scene cycles by removing and readding them. Phaser 4.3 source: KeyboardPlugin.shutdown calls removeAllKeys(true); addKey accepts a Key object, a string or a key code.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://phaser.discourse.group/t/issue-when-holding-keyboard-input-as-the-scene-restart/12540)

### Running two Phaser scenes together logs 'Texture key already in use' and loads the same image twice (`ch_phaser_parallel_scenes_load_same_texture_key`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** A main scene and a minimap scene both preload the same image under the same key. The console warns that the texture key is already in use, and the file is requested twice.
- **Root cause:** The texture manager stores textures globally by key. A second load with the same key conflicts, and loading the same file again wastes a request.
- **Fix:** Load shared assets once. If one scene starts the other, load everything in the first scene. Otherwise use a preload scene that loads all assets and then starts the other scenes, which can be launched in parallel, for example with this.scene.launch.
- **Self-check (runtime):** Start the scenes together in an automated browser and collect console warnings and network requests for image files. Pass when: No 'Texture key already in use' warning appears, and each shared image is requested once.
- **Micro-insights:** Phaser forum 'Multi-scene texture key already in use': the solution says if one scene starts the other, load everything in the first scene, otherwise use a preload scene to load everything and start the others. The asker followed up by listing scenes in the config, marking the minimap inactive, and launching it from the main scene's create.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://phaser.discourse.group/t/multi-scene-texture-key-already-in-use/14344)

## Wave 40: Challenge Playbook & Micro-Insights

### Roblox join setup never runs in a solo Studio playtest, or skips players who joined before the script connected (`ch_roblox_playeradded_missed_for_players_already_present`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A server script connects Players.PlayerAdded to create leaderstats, load data or set up the player. In a live server with several players it works, but in a solo Studio playtest the handler never runs, so the player has no stats or data. The same gap appears when the script starts late, for example a module required after players have joined.
- **Root cause:** An event only delivers joins that happen after the listener connects. Any player created before the connection, which is the normal order in a solo Studio playtest, is never delivered to that listener.
- **Fix:** Put the per-player setup in a function, connect it to Players.PlayerAdded, and then call it for every player already in Players:GetPlayers(). The creator documentation says PlayerAdded does not work as expected in solo playtest mode because the player is created before scripts run that connect to PlayerAdded, and recommends an onPlayerAdded function that also covers scripts added after a player enters. Make the setup idempotent so a player handled by both paths is not set up twice.
- **Self-check (runtime):** In Studio, start a solo playtest and assert that the per-player setup objects (for example the leaderstats folder) exist for the local player within a few seconds. Repeat with a server that already has players before the setup script is enabled, and assert each player is set up exactly once. Pass when: Every player present at any point has the setup objects exactly once, including the solo playtest player.
- **Micro-insights:** Players.PlayerAdded reference: the event does not work as expected in solo playtest mode because the player is created before scripts run that connect to PlayerAdded; use an onPlayerAdded function for that case and for scripts added after a player enters. Players:GetPlayers returns the players currently in the experience, which is the list to process for players who joined before the connection. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Players#PlayerAdded), [2](https://create.roblox.com/docs/reference/engine/classes/Players#GetPlayers)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Changing StarterPlayer.CharacterWalkSpeed or jump settings during play does not change the current character (`ch_roblox_starterplayer_defaults_apply_only_to_future_spawns`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script sets StarterPlayer.CharacterWalkSpeed, CharacterJumpHeight or CharacterUseJumpPower to slow or boost players, for example during a round or after a power-up, but characters already spawned keep their old speed or jump.
- **Root cause:** Spawn templates supply initial values at spawn time. Editing the template later does not rewrite instances that were already created from it.
- **Fix:** StarterPlayer character properties are starting values for characters that spawn later. The reference says changing CharacterWalkSpeed, CharacterJumpHeight or CharacterUseJumpPower does not change existing player characters and only takes effect when a player respawns. To change a living character, set Humanoid.WalkSpeed, Humanoid.JumpHeight or Humanoid.UseJumpPower on that character, and also set the StarterPlayer property if future spawns should keep the change. Defaults: CharacterWalkSpeed 16, CharacterJumpHeight 7.2, CharacterUseJumpPower true.
- **Self-check (runtime):** In a playtest, change StarterPlayer.CharacterWalkSpeed while a character is alive and read that character's Humanoid.WalkSpeed; then respawn and read it again. If the design expects an immediate change, assert the live Humanoid.WalkSpeed changed without a respawn. Pass when: Live changes reach the current character's Humanoid when intended, and the StarterPlayer value is what newly spawned characters receive.
- **Micro-insights:** StarterPlayer.CharacterWalkSpeed: starting value of Humanoid.WalkSpeed, default 16; since it is only relevant for characters spawned in the future, changing it will not change existing player characters. StarterPlayer.CharacterJumpHeight: default 7.2, only visible in Properties when CharacterUseJumpPower is false; same future-spawn rule. StarterPlayer.CharacterUseJumpPower: defaults to true; same future-spawn rule. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer#CharacterWalkSpeed), [2](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer#CharacterJumpHeight), [3](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer#CharacterUseJumpPower)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox death or retry flow never starts because Humanoid.Died does not fire (`ch_roblox_humanoid_died_not_fired_outside_workspace_or_dead_state_disabled`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** The game waits for Humanoid.Died to show the retry screen, drop items or count a loss. For some characters the event never fires even though Health is 0, so the player is stuck with no retry.
- **Root cause:** An event can be gated by where its instance lives and by which states are enabled. Health reaching 0 is not by itself a guarantee that Died fires.
- **Fix:** Check the two documented conditions. Humanoid.Died only fires if the Humanoid is a descendant of Workspace, and it does not fire if the Dead HumanoidStateType is disabled. Characters stored outside Workspace, such as NPC templates in ServerStorage, or characters removed from Workspace at death, will not raise Died. If the game disables the Dead state, detect death from Health instead, or keep Dead enabled. Connect Died again for each new character.
- **Self-check (runtime):** For each death path in a playtest (player death, NPC death, character destroyed or moved), record whether Died fired within one second of Health reaching 0. Also log Humanoid:GetStateEnabled(Enum.HumanoidStateType.Dead) and whether the Humanoid is a descendant of Workspace at that moment. Pass when: Every intended death raises Died, or the fallback Health check runs when Died is documented not to fire.
- **Micro-insights:** Humanoid.Died reference: fires when the Humanoid dies, usually when Health reaches 0; it only fires if the Humanoid is a descendant of Workspace; if the Dead state is disabled it will not fire. Pair with reconnecting Died on each CharacterAdded, since the Humanoid is replaced on respawn. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Humanoid#Died)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Reloading a Roblox character with LoadCharacterAsync removes the player's tools and GUI (`ch_roblox_loadcharacterasync_clears_backpack_and_playergui`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A round or appearance change calls Player:LoadCharacterAsync() to respawn the player without killing them. Afterwards the player's tools are gone from the Backpack and ScreenGuis created or modified in PlayerGui have disappeared or reset.
- **Root cause:** A character reload can be a wider reset than the character model. APIs that replace the character may also clear containers owned by the player, such as Backpack and PlayerGui.
- **Fix:** The Player:LoadCharacterAsync reference says the method creates a new character, removes the old one, and also clears the player's Backpack and PlayerGui. Save any tools, GUI state or runtime-created GUI that must survive, and restore or re-clone them after the reload, or avoid LoadCharacterAsync when only the character should change. Do not call LoadCharacterAsync again for the same player until that player's CharacterAppearanceLoaded event has fired.
- **Self-check (runtime):** Before and after a LoadCharacterAsync call in a playtest, list the children of the player's Backpack and PlayerGui. Assert that every tool and GUI the design says should survive is present afterwards, and that no second LoadCharacterAsync starts before CharacterAppearanceLoaded. Pass when: Tools and GUI that should survive a reload are present afterwards, and reloads for one player do not overlap.
- **Micro-insights:** Player:LoadCharacterAsync reference: creates a new character for the player, removing the old one; it also clears the player's Backpack and PlayerGui. Same reference: after calling LoadCharacterAsync for a player, it is not recommended to call it again for that player until CharacterAppearanceLoaded has fired. Event order listed by the reference: Character is set, CharacterAdded fires, Changed fires on the Player with value Character, appearance initializes, CharacterAppearanceLoaded fires. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Player#LoadCharacterAsync)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Setting Players.RespawnTime does not change how long a Roblox retry takes (`ch_roblox_respawntime_ignored_when_characterautoloads_false`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A game sets Players.RespawnTime to shorten or lengthen the wait after death, but the delay stays the same, or players never respawn on their own.
- **Root cause:** A timing property can apply only inside one mode of a related setting. Changing it while that mode is off does nothing visible.
- **Fix:** Players.RespawnTime controls the respawn delay only when Players.CharacterAutoLoads is true; it defaults to 5.0 seconds. If the game sets CharacterAutoLoads to false to control spawning itself, RespawnTime has no effect, and the game's own code decides when to call Player:LoadCharacterAsync(). When CharacterAutoLoads is true, set RespawnTime for the automatic delay.
- **Self-check (runtime):** In a playtest, kill the character and measure the time until the new character appears, with CharacterAutoLoads true and with it false. Assert the measured delay matches RespawnTime only when CharacterAutoLoads is true, and that the custom spawn path runs when it is false. Pass when: Respawn timing matches the design in both modes, and no player is left without a respawn when CharacterAutoLoads is false.
- **Micro-insights:** Players.RespawnTime reference: controls the time in seconds it takes for a player to respawn when CharacterAutoLoads is true; defaults to 5.0 seconds. Players.CharacterAutoLoads reference: default true; when false, characters do not spawn until LoadCharacterAsync is called for each player, including when players join. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Players#RespawnTime), [2](https://create.roblox.com/docs/reference/engine/classes/Players#CharacterAutoLoads)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Setting StarterPlayer.CharacterBreakJointsOnDeath has no effect on how Roblox characters die (`ch_roblox_breakjointsondeath_needs_avatarjointupgrade`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A game sets StarterPlayer.CharacterBreakJointsOnDeath so characters stay in one piece, or break apart, on death, but dying characters behave as before.
- **Root cause:** Some starter properties are applied only when another engine feature is enabled. A property that is accepted without error can still be inactive.
- **Fix:** The StarterPlayer.CharacterBreakJointsOnDeath reference says StarterPlayer.AvatarJointUpgrade must be enabled for this property to take effect. AvatarJointUpgrade is RobloxScriptSecurity (Studio Properties only, not readable or writable by normal scripts), so check it in Studio's Properties window under StarterPlayer before relying on CharacterBreakJointsOnDeath. For a single character, Humanoid.BreakJointsOnDeath controls whether that humanoid's joints break in the Dead state and defaults to true.
- **Self-check (runtime):** In Studio's Properties window under StarterPlayer, check AvatarJointUpgrade (RobloxScriptSecurity, not scriptable), set CharacterBreakJointsOnDeath, respawn, kill the character and observe whether joints break. Assert the observed behavior matches the property only when AvatarJointUpgrade is enabled, and otherwise set Humanoid.BreakJointsOnDeath directly. Pass when: Death behavior matches the intended joint setting, and the dependency on AvatarJointUpgrade is recorded in the test.
- **Micro-insights:** StarterPlayer.CharacterBreakJointsOnDeath reference: starting value of Humanoid.BreakJointsOnDeath for a player's character; AvatarJointUpgrade must be enabled for this property to take effect. Humanoid.BreakJointsOnDeath reference: determines whether the humanoid's joints break when in the Dead state; defaults to true. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer#CharacterBreakJointsOnDeath), [2](https://create.roblox.com/docs/reference/engine/classes/Humanoid#BreakJointsOnDeath)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A delayed restart or spawn scheduled with window.setTimeout still fires after the Phaser scene stops or restarts (`ch_phaser_settimeout_survives_scene_stop_or_restart`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A game schedules a delayed action with window.setTimeout or setInterval, such as restarting after game over. If the player leaves, restarts or switches scenes before the delay ends, the old timer still fires and restarts, spawns or changes a scene that is no longer the active run.
- **Root cause:** A timer owned by the browser is outside the scene lifecycle. Stopping a scene cleans up only the objects and timers the engine created for that scene.
- **Fix:** Use the scene clock, this.time.delayedCall(delay, callback, args, callbackScope), for delays that belong to a scene. In Phaser 4.3.0 the Clock listens for the scene SHUTDOWN event and destroys its pending and active timer events, so scene timers do not outlive the scene. Browser timers are not tracked by Phaser and must be cleared manually with clearTimeout or clearInterval. If a browser timer must be used, store its id and clear it in a shutdown handler.
- **Self-check (runtime):** Start a run, trigger the delayed action, then restart or stop the scene before the delay ends. Count how many times the delayed callback runs after the restart. Repeat the restart several times. Pass when: The delayed callback from the previous run never fires after the scene stops or restarts, and the new run has exactly one pending delay.
- **Micro-insights:** Phaser 4.3.0 source, src/time/Clock.js: the Clock registers once on SceneEvents.SHUTDOWN and its shutdown destroys pending insertion, active and pending removal timer events. Phaser forum, 'Scene.stop() doesn't seem to work': setTimeout and setInterval callbacks keep running after a scene stops because Phaser does not track them; the suggested route is the scene Clock. Stack Overflow question 70490426 answer: for a delayed restart, use this.time.delayedCall(3000, restart, null, this) or bind the scene as this.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-40-troubleshooting)
- **Sources:** [1](https://phaser.discourse.group/t/scene-stop-doesnt-seem-to-work/751), [2](https://stackoverflow.com/q/70490426), [3](https://github.com/phaserjs/phaser/blob/master/src/time/Clock.js)
- **Attribution:** Phaser forum and Stack Overflow posts, licensed CC BY-SA; content paraphrased

### A Phaser scene launched and then hidden with setVisible(false) still appears (`ch_phaser_setvisible_false_overwritten_when_queued_scene_starts`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** Code calls this.scene.launch('UI') and then this.scene.setVisible(false, 'UI') (or this.scene.get('UI').sys.setVisible(false)), or the same after start, expecting the scene to run without being drawn. The scene is visible anyway.
- **Root cause:** Queued scene operations apply their own initial state later. A property set before the queued operation runs can be replaced by that later initialization.
- **Fix:** Scene start and launch are queued and run at the next Scene Manager update, and when a scene starts, Phaser 4.3.0 sets its settings.visible to true. A setVisible(false) call made right after launch or start therefore runs before the start and is overwritten. Hide the scene in its own create or init, or after its START event, or set visibility on the next frame after the scene has started.
- **Self-check (runtime):** Launch the scene, hide it immediately, and read scene.sys.isVisible() after the next Scene Manager update. Assert it is false when the design wants it hidden. Pass when: The scene reports not visible after the queued start has run.
- **Micro-insights:** Phaser 4.3.0 source: ScenePlugin.launch and ScenePlugin.start call manager.queueOp, and Systems.start sets settings.visible = true before emitting START. Phaser forum, solved, 'Can't make scene invisible by using setVisible(false)': hide the scene inside the target scene or after it has started, because the start happens later.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-40-troubleshooting)
- **Sources:** [1](https://phaser.discourse.group/t/cant-make-scene-invisible-by-using-setvisible-false/11121), [2](https://github.com/phaserjs/phaser/blob/master/src/scene/Systems.js)
- **Attribution:** Phaser forum post, licensed CC BY-SA; content paraphrased

### After a headset recenter or tracking recovery, world-locked objects in a WebXR game appear shifted or rotated (`ch_webxr_reference_space_reset_moves_world_locked_content`)
- **Platforms / Engine / Language:** vr, web | `core` | none
- **Symptom:** In a VR session the player recenters the view, or the headset loses and regains tracking. Afterwards objects that were placed in the room, such as a table, a menu anchored in the world or a checkpoint marker, are offset or turned relative to the player.
- **Root cause:** Reference-space coordinates are relative to an origin the runtime can move. Content stored in those coordinates moves with the origin unless the application reacts to the reset.
- **Fix:** The WebXR reset event on XRReferenceSpace fires when a discontinuity in the native or effective origin causes a jump in position or orientation, commonly when the user recalibrates or the device changes its origin after tracking loss; for XRBoundedReferenceSpace it can also fire when boundsGeometry changes. The event arrives before the animation frames that use the new origin. Listen for reset on the reference space in use and re-anchor world-locked content, using the event transform when stored offsets must be converted. In the three.js 0.188.0 and Babylon.js 9.40.0 XR sources checked, no listener for this reset event was found, so do not assume the engine re-anchors application content. Test on the target headset, because when a reset fires depends on the device and browser.
- **Self-check (runtime):** On a headset, place a world-locked marker, recenter the view with the system control, and compare the marker's position relative to a real-world spot before and after. Log whether a reset event fired. Pass when: World-locked markers stay at the same real-world place after recenter or tracking recovery, or the test records that the runtime did not fire reset and content did not move.
- **Micro-insights:** MDN XRReferenceSpace reset event: sent when a discontinuity in the native or effective origin causes a jump; common when the user calibrates or recalibrates, or the device changes origin after losing and regaining tracking; for bounded spaces also when boundsGeometry changes; sent before animation frames that use the new origin. Source check on 2027-01-01: three.js 0.188.0 src/renderers/webxr and @babylonjs/core 9.40.0 XR folders contain no listener for the reference space reset event. Hypothesis to test: some runtimes may recenter by moving the user rather than resetting the space; the headset test above shows which happens.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-40-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-40-troubleshooting)
- **Sources:** [1](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpace/reset_event), [2](https://github.com/mrdoob/three.js/tree/dev/src/renderers/webxr), [3](https://github.com/BabylonJS/Babylon.js/tree/master/packages/dev/core/src/XR)
- **Attribution:** MDN Web Docs, licensed CC BY-SA 2.5; content paraphrased

## Wave 41: Challenge Playbook & Micro-Insights

### A custom three.js VR reference space set before entering VR is lost (`ch_threejs_xr_custom_reference_space_cleared_on_session_start`)
- **Platforms / Engine / Language:** vr, web | `threejs` | js_ts
- **Symptom:** A VR game sets a custom reference space to align the play area before the user enters VR, but the session starts with the default alignment.
- **Root cause:** When WebXRManager.setSession() starts a session, three.js clears the custom reference space and requests the default reference space type.
- **Fix:** Set the reference space type with renderer.xr.setReferenceSpaceType() before the session starts. Apply any custom space with renderer.xr.setReferenceSpace() from the renderer.xr sessionstart event or later, once the session exists.
- **Self-check (runtime):** Use an emulated WebXR device to set a custom offset reference space before starting and again on sessionstart; record renderer.xr.getReferenceSpace() after each start, including a second session. Pass when: The active reference space after every session start is the intended custom space.
- **Micro-insights:** Synopsis: Player comfort settings, feedback and readable interfaces (syn_D02_6_w41). API names were checked against three.js r188.
- **Failed attempt (context_mismatch):** Calling renderer.xr.setReferenceSpace() before starting the VR session. The call stores the space, but three.js resets customReferenceSpace to null while starting the session.
- **Linked challenges:** `pairs_with` `ch_webxr_reference_space_reset_moves_world_locked_content`: Both require attaching reference-space behavior at the correct session lifecycle point.; `pairs_with` `fm_threejs_xrbutton_defaults_to_local_floor_so_origin_is_on_floor`: Choose the reference space type before the session and apply a custom space afterward.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/renderers/webxr/WebXRManager.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### Roblox players start at a later checkpoint in a team-based obstacle course (`ch_roblox_team_checkpoint_autoassign_starts_players_later`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An obstacle course uses teams to track checkpoints, but some new players begin partway through instead of at the first checkpoint, or touching a disabled checkpoint does nothing.
- **Root cause:** Roblox assigns joining players among all teams whose Team.AutoAssignable is true. A checkpoint SpawnLocation changes the player's team on touch only while AllowTeamChangeOnTouch and the SpawnLocation itself are enabled.
- **Fix:** Create the checkpoint teams manually and set Team.AutoAssignable to true only on the first checkpoint's team. Set AllowTeamChangeOnTouch on each checkpoint SpawnLocation and keep those spawn locations enabled.
- **Self-check (runtime):** Start a test with several new players and assert each receives the first team and spawns at the start; then move one player through each checkpoint and respawn after each. Pass when: Every new player starts at the first checkpoint, and each respawn occurs at the last checkpoint reached.
- **Micro-insights:** Synopsis: Restarts, pauses and checkpoint state (syn_D02_5_w41). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_obby_respawn_spawn_flash`: Both concern where a Roblox player appears after spawning.; `pairs_with` `fm_roblox_team_spawn_left_neutral_spawns_any_team`: Team spawn locations need matching team settings.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/SpawnLocation), [2](https://create.roblox.com/docs/reference/engine/classes/Team)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox menu text stays untranslated because its localization table is in the wrong place (`ch_roblox_localization_table_outside_service_ignored`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A game stores translations in a LocalizationTable under ReplicatedStorage or beside a menu, but the menu still displays the original language.
- **Root cause:** Automatic localization uses only LocalizationTable objects directly under LocalizationService unless the GUI points to another table, and AutoLocalize must be enabled on the GUI object and its ancestors.
- **Fix:** Parent shared tables to LocalizationService, or set GuiBase2d.RootLocalizationTable on the menu to the specific table. Enable AutoLocalize on that GUI object and its ancestors. For scripted text, wrap LocalizationService:GetTranslatorForPlayerAsync() in pcall because it can error.
- **Self-check (runtime):** Set the test locale to a supported language and open every menu; assert that each labeled text object shows a translated value from the table. Pass when: Every menu displays translated text for the test locale.
- **Micro-insights:** Synopsis: Player comfort settings, feedback and readable interfaces (syn_D02_6_w41). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_translator_load_failure_breaks_localized_ui`: Handle translator loading failures after attaching the table.; `pairs_with` `ch_localization_text_expansion`: Test translated interfaces for layout as well as missing translations.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-41-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/LocalizationService), [2](https://create.roblox.com/docs/reference/engine/classes/GuiBase2d)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox VR controller vibration fails or is over almost instantly (`ch_roblox_haptic_custom_waveform_wrong_type_or_time_units`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A VR game defines a custom controller vibration, but applying the waveform throws an error, or the vibration ends far sooner than intended.
- **Root cause:** Custom waveform keys require HapticEffect.Type to be HapticEffectType.Custom, and each FloatCurveKey time is measured in milliseconds.
- **Fix:** Set HapticEffect.Type to Enum.HapticEffectType.Custom before calling HapticEffect:SetWaveformKeys(). Build each FloatCurveKey with time in milliseconds and intensity from 0 to 1, then call HapticEffect:Play(). Provide a visual or audio cue as well for devices without haptics.
- **Self-check (runtime):** Create a custom effect, apply a waveform of a known duration, read it back with HapticEffect:GetWaveformKeys(), and assert the type and the last key's time. Pass when: The stored waveform ends at the intended millisecond value and all intensities are within range.
- **Micro-insights:** Synopsis: Player comfort settings, feedback and readable interfaces (syn_D02_6_w41). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_vr_haptic_effect_design`: Design the haptic pattern after the waveform plays correctly.; `pairs_with` `ch_haptic_touch_feedback`: Related touch feedback guidance.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-41-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/HapticEffect), [2](https://create.roblox.com/docs/reference/engine/classes/HapticService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox VR camera behaves differently between players because each chooses a comfort setting (`ch_roblox_vr_third_person_follow_camera_is_user_setting`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A third-person VR game looks correct for one player, while another player's view moves differently, and a script that tries to force the camera mode fails.
- **Root cause:** VRService.ThirdPersonFollowCamEnabled reflects the user's own VR comfort setting. It is read-only and cannot be set by a script.
- **Fix:** Read VRService.ThirdPersonFollowCamEnabled on the client and listen for its change to adapt camera-dependent gameplay. Design the game so both camera modes remain playable instead of trying to overwrite the user's comfort choice.
- **Self-check (runtime):** Run the scene with the follow-camera setting both on and off, toggle it during play, and assert that gameplay goals remain visible and no script error is logged. Pass when: The game adapts to both settings without errors or hidden objectives.
- **Micro-insights:** Synopsis: Player comfort settings, feedback and readable interfaces (syn_D02_6_w41). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_vr_comfort_settings_and_performance_practices`: General Roblox VR comfort guidance.; `pairs_with` `ch_vr_snap_turn_angle_options`: Players should retain control over VR comfort choices.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-41-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/VRService), [2](https://create.roblox.com/docs/production/publishing/vr-guidelines)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Babylon.js VR movement still follows where the headset looks after choosing controller direction (`ch_babylon_vr_controller_relative_movement_ignored`)
- **Platforms / Engine / Language:** vr, web | `babylon` | js_ts
- **Symptom:** A VR game sets movement to follow the controller so players can point where they walk, but moving the thumbstick still follows the headset.
- **Root cause:** movementOrientationFollowsViewerPose defaults to true and takes priority over movementOrientationFollowsController.
- **Fix:** Set movementOrientationFollowsViewerPose to false and movementOrientationFollowsController to true in the controller movement options. Optionally set orientationPreferredHandedness, and offer both choices in a comfort menu.
- **Self-check (runtime):** Point the emulated headset and controller in perpendicular directions, push the thumbstick forward, and compare the movement direction for both configurations. Pass when: Movement follows the controller when controller-relative mode is selected and follows the headset otherwise.
- **Micro-insights:** Synopsis: Player comfort settings, feedback and readable interfaces (syn_D02_6_w41). API names were checked against Babylon.js 9.40.0.
- **Failed attempt (context_mismatch):** Setting only movementOrientationFollowsController to true. The default viewer-pose setting takes priority, so the controller setting is ignored.
- **Linked challenges:** `pairs_with` `ch_roblox_vr_third_person_follow_camera_is_user_setting`: Both determine which direction a VR player moves or views from.; `pairs_with` `ch_babylon_webxr_controller_behavior_changes_need_state`: Related Babylon.js controller behavior settings.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/XR/features/WebXRControllerMovement.pure.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

### Phaser timers never run after restarting from a paused game (`ch_phaser_paused_clock_stays_paused_after_restart`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A player opens the pause menu and chooses restart. Animations and tweens play, but countdown timers, delayed spawns and level events never happen.
- **Root cause:** Phaser's scene Clock keeps its paused state when the Scene restarts or stops and starts again, whereas the Tween Manager resets its paused state.
- **Fix:** Set this.time.paused to false at the start of the Scene's create method, or resume the clock before restarting. Use one pause and resume function that updates the clock, tweens, physics and animations together.
- **Self-check (runtime):** Pause the scene, restart it, schedule a delayed timer, and advance time; also test a normal start without pausing. Pass when: The timer fires after both a normal start and a restart from pause.
- **Micro-insights:** Synopsis: Restarts, pauses and checkpoint state (syn_D02_5_w41). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_phaser_timeline_pause_leaves_started_tweens_running`: One pause controller should update the clock, timelines and tweens together.; `pairs_with` `ch_phaser_settimeout_survives_scene_stop_or_restart`: Both concern timers across scene restarts.; `pairs_with` `ch_godot_pause_timer_default`: Pause behavior of timers in another engine.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/time/Clock.js), [2](https://github.com/phaserjs/phaser/blob/v4.3.0/src/scene/Scene.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Phaser cutscene pauses but objects already moving keep moving (`ch_phaser_timeline_pause_leaves_started_tweens_running`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A cutscene or trap sequence built with a Phaser Timeline is paused, yet objects whose tweens already started continue across the screen; another newly created timeline does nothing at all.
- **Root cause:** In Phaser 4.3.0, Timeline.pause() pauses event.tweenInstance only for events still in Timeline.events; tweens started by once: true events (which are removed from Timeline.events immediately after firing), tweens created inside run callbacks, or tweens running when timeline.paused = true is assigned directly keep running (and Timeline.pause()'s JSDoc still warns that started tweens are not paused). A new Timeline also starts paused until play() is called.
- **Fix:** Call Timeline.play() after creating a timeline. When pausing the game, call Timeline.pause() rather than assigning timeline.paused = true directly, and also pause the scene's Tween Manager or any tweens launched by once: true events or run callbacks, then resume them together.
- **Self-check (runtime):** Start a timeline with both a normal event.tween and a once: true event (or run-callback tween), pause it midway, record each tweened property across several frames, then resume and record again. Pass when: The property remains constant while paused and continues after resume, and a newly created timeline begins after play.
- **Micro-insights:** Synopsis: Restarts, pauses and checkpoint state (syn_D02_5_w41). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `fm_particles_and_waits_follow_scaled_time`: Different subsystems respond differently to time changes.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/time/Timeline.js), [2](https://github.com/phaserjs/phaser/blob/v4.3.0/src/tweens/TweenManager.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

## Wave 43: Challenge Playbook & Micro-Insights

### A Roblox checkpoint or team pad stops changing teams when its SpawnLocation is disabled (`ch_roblox_spawnlocation_team_change_disabled_when_spawn_disabled`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A checkpoint pad that used to set the player's team or checkpoint stops working after the SpawnLocation is disabled to stop spawning there.
- **Root cause:** SpawnLocation.AllowTeamChangeOnTouch lets a player join the team, or become neutral, by touching the SpawnLocation, but it does not function when SpawnLocation.Enabled is false. Other Touched events on the part still fire.
- **Fix:** If a pad must keep assigning checkpoints or teams while spawning there is disabled, handle BasePart.Touched in a server script and set the checkpoint or team there, instead of relying on AllowTeamChangeOnTouch.
- **Self-check (runtime):** Disable a checkpoint SpawnLocation, touch it with a character, and check the player's respawn location or team; then add a Touched handler and repeat. Pass when: Checkpoints and team pads work as designed whether or not the SpawnLocation is enabled.
- **Micro-insights:** Synopsis: Spawn and teleport screens that do not apply (syn_D02_2_w43). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_spawnlocation_color_does_not_assign_team`: SpawnLocation team assignment depends on specific properties.; `pairs_with` `ch_roblox_checkpoint_respawnlocation_ignored`: Checkpoint behavior depends on spawn settings.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-43-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/SpawnLocation)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox custom teleport loading screen does not appear for another game or a later teleport (`ch_roblox_teleport_gui_not_used_for_different_game_or_later_teleports`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A custom loading screen set with TeleportService:SetTeleportGui shows on some teleports but not when teleporting to a different game, or on the second teleport.
- **Root cause:** The ScreenGui set by TeleportService:SetTeleportGui is not used if the destination place is in a different game. It also does not persist across multiple teleports and must be set before each one. SetTeleportGui should only be used on the client. Properties that reference instances outside the GUI tree are cleared during the teleport.
- **Fix:** Call SetTeleportGui on the client before each teleport, and only expect it for places in the same game. Keep references such as SoundGroups inside the GUI tree, or recreate them there.
- **Self-check (runtime):** Teleport within the same game twice and to a place in another game, with SetTeleportGui called before each teleport and only once, and record when the custom screen appears. Pass when: The custom loading screen appears on every teleport where it is supported, and its internal references still work at the destination.
- **Micro-insights:** Synopsis: Spawn and teleport screens that do not apply (syn_D02_2_w43). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_teleport_loading_gui_scripts_do_not_run`: Custom teleport loading screens have several conditions under which they do not behave as expected.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-43-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/TeleportService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Phaser drag does not start after holding still, only after the pointer moves (`ch_phaser_drag_start_waits_for_pointer_move_by_default`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** The player presses and holds a draggable object, but dragging only begins once the pointer moves, even after the hold threshold has passed.
- **Root cause:** The default input polling rate polls only on move, so once the drag time threshold is reached, the drag event does not start until the pointer moves. To start immediately when the threshold is reached, the polling rate must be increased with setPollAlways or setPollRate.
- **Fix:** If drag should start as soon as the hold threshold is reached, call this.input.setPollAlways() or setPollRate. Otherwise design the interaction so a small movement starts the drag.
- **Self-check (runtime):** Press and hold a draggable object without moving, and record whether dragstart fires after the threshold; repeat with setPollAlways. Pass when: Drag starts at the intended time for the game's interaction design.
- **Micro-insights:** Synopsis: Input, scrolling and VR scale that depend on another state (syn_D02_6_w43). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `fm_tap_and_drag_confused_without_distance_threshold`: Drag start depends on thresholds and polling.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-43-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/input/InputPlugin.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Objects stop responding to input when their Phaser camera is made invisible (`ch_phaser_invisible_camera_skips_input_tests`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A camera is hidden to pause drawing a layer or view, and buttons or objects seen through another camera stop receiving clicks.
- **Root cause:** A visible camera renders and performs input tests. An invisible camera does not render anything and skips input tests.
- **Fix:** Do not hide a camera that objects rely on for input. Hide the objects or use camera ignore lists instead, or keep the camera visible and skip drawing in another way.
- **Self-check (runtime):** Set a camera visible false and click objects that it normally tests for input; record whether events fire. Pass when: Interactive objects still receive input when views are hidden.
- **Micro-insights:** Synopsis: Input, scrolling and VR scale that depend on another state (syn_D02_6_w43). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `fm_ui_hit_test_gated_by_render_or_pointer_state`: Input tests can be skipped when rendering state hides the view.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-43-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/cameras/2d/BaseCamera.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Setting Roblox ScrollingFrame.CanvasPosition does nothing when scroll bars are not visible (`ch_roblox_scrollingframe_canvasposition_ignored_when_scrollbars_hidden`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script scrolls a list to the top or to a selected item by setting CanvasPosition, but the list does not move.
- **Root cause:** ScrollingFrame.CanvasPosition reflects the current positional offset of the canvas and sets scroll bar positions, but it does not do anything if scroll bars are not visible.
- **Fix:** Make sure the scroll bars are visible when setting CanvasPosition, for example by checking that the canvas content is larger than the frame, or size the content and frame so scrolling is possible.
- **Self-check (runtime):** Set CanvasPosition on a ScrollingFrame whose content fits inside it and on one whose content overflows, and read back CanvasPosition. Pass when: CanvasPosition changes take effect whenever the game expects the list to scroll.
- **Micro-insights:** Synopsis: Input, scrolling and VR scale that depend on another state (syn_D02_6_w43). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_nested_scroll_or_parent_drag_swallows_drag`: Scroll behavior depends on container state and input routing.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-43-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/ScrollingFrame)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox InputBinding:Fire is silently ignored when the action or context is disabled (`ch_roblox_inputbinding_fire_silently_ignored_when_action_or_context_disabled`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script triggers an input action programmatically, for example from an on-screen button or tutorial, but nothing happens and no error appears.
- **Root cause:** InputBinding:Fire updates the parent InputAction and fires its signals, but the parent InputAction must be enabled and its ancestor InputContext must also be enabled, otherwise the call is silently ignored. Fire can only be called on bindings whose Type is InputBindingType.Scriptable, and consecutive calls with the same state do not re-fire events.
- **Fix:** Set the binding's Type to Enum.InputBindingType.Scriptable, and make sure the InputAction and its InputContext are enabled before calling Fire. Check Enabled states when a programmatic input does nothing.
- **Self-check (runtime):** Call Fire with the action disabled, with the context disabled, and with both enabled, and record whether Pressed or StateChanged fires. Pass when: Programmatic input fires whenever intended, and disabled actions or contexts are detected.
- **Micro-insights:** Synopsis: Input, scrolling and VR scale that depend on another state (syn_D02_6_w43). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_inputaction_analog_statechanged_fires_once`: InputAction signals depend on binding and enabled state.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-43-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/InputBinding)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox VR game's custom Camera.HeadScale is overridden by automatic scaling (`ch_roblox_vr_headscale_overridden_by_automatic_scaling`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A VR experience sets Camera.HeadScale to control how large the world looks, but the scale changes with the player's avatar.
- **Root cause:** Camera.HeadScale is automatically controlled by VRService.AutomaticScaling to align the player's perspective with the size of their avatar. When AutomaticScaling is VRScaling.World, HeadScale adjusts so the world is seen from the avatar's perspective.
- **Fix:** If the game needs to control HeadScale itself, or uses custom characters, set VRService.AutomaticScaling to VRScaling.Off before setting Camera.HeadScale.
- **Self-check (runtime):** Set HeadScale with AutomaticScaling at World and at Off, using avatars of different sizes, and read back HeadScale. Pass when: HeadScale keeps the intended value, or automatic scaling is intentionally left on.
- **Micro-insights:** Synopsis: Input, scrolling and VR scale that depend on another state (syn_D02_6_w43). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_vr_avatar_tracking_limits`: VR avatar scale affects how the player sees and tracks the world.; `pairs_with` `fm_aframe_camera_moved_directly_is_overridden_in_vr`: VR systems can override values the game sets directly.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-43-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-43-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Camera), [2](https://create.roblox.com/docs/reference/engine/classes/VRService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Babylon.js WebXR mesh detector meshes stay in the scene after the session ends (`ch_babylon_webxr_mesh_detector_meshes_not_disposed_automatically`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** After leaving VR or AR, detected room meshes remain visible or in memory, and re-entering creates duplicates.
- **Root cause:** When WebXRMeshDetector generates meshes for detected data, the meshes are not disposed automatically when the feature is detached or the session ends.
- **Fix:** Keep references to generated detected meshes and dispose them when the feature is detached or the XR session ends, then clear the references.
- **Self-check (runtime):** Enter and exit an XR session with mesh detection several times and count detected meshes and memory after each exit. Pass when: No detected meshes remain after the session ends, and repeated sessions do not accumulate meshes.
- **Micro-insights:** Synopsis: Input, scrolling and VR scale that depend on another state (syn_D02_6_w43). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `ch_babylon_webxr_quest3_plane_detection_initiate_room_capture`: WebXR detection features create resources that need lifecycle handling.; `pairs_with` `fm_babylon_input_stops_working_after_exiting_webxr`: XR session end needs explicit cleanup or reinitialization.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-43-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-43-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/XR/features/WebXRMeshDetector.pure.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

## Wave 46: Challenge Playbook & Micro-Insights

### Roblox Teams:RebalanceTeams() does not balance teams correctly (`ch_roblox_teams_rebalanceteams_does_not_work_correctly`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A round-based game calls Teams:RebalanceTeams() to even the teams, but players stay uneven or are moved incorrectly.
- **Root cause:** Teams:RebalanceTeams() is deprecated, and the Roblox reference says it does not work correctly and should not be used.
- **Fix:** Do not call RebalanceTeams(). Assign players with Player.Team yourself, for example by counting each team's players with Team:GetPlayers() and moving players to the smaller team.
- **Self-check (static):** Search scripts for RebalanceTeams, replace each call with explicit team assignment, then start a round with an odd number of players and compare team sizes. Pass when: No script calls RebalanceTeams(), and the explicit assignment leaves team sizes differing by at most one.
- **Micro-insights:** Synopsis: Team, movement and timing APIs that do not do what their names suggest (syn_D02_1_w46). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-02.
- **Linked challenges:** `pairs_with` `ch_roblox_teams_getteams_only_direct_children`: Both concern Roblox Teams APIs that do not return or arrange teams as expected.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/Teams.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox Teams:GetTeams() misses Team objects that are not direct children of Teams (`ch_roblox_teams_getteams_only_direct_children`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A game stores Team objects inside a folder or under another Team, and the team list used for scoring or assignment is incomplete.
- **Root cause:** Teams:GetTeams() returns only Team objects that are directly parented to the Teams service. The reference recommends parenting Team objects only to Teams, not to other instances or to each other.
- **Fix:** Parent every Team directly to the Teams service. If a nested Team cannot be moved, collect teams explicitly instead of relying on GetTeams().
- **Self-check (runtime):** Parent one Team under a Folder inside Teams, call Teams:GetTeams(), and compare the result with the Team instances in the place. Pass when: Every Team used by the game is a direct child of Teams and appears in GetTeams().
- **Micro-insights:** Synopsis: Team, movement and timing APIs that do not do what their names suggest (syn_D02_1_w46). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-02.
- **Linked challenges:** `pairs_with` `ch_roblox_humanoid_strafing_event_does_not_fire_when_strafing`: Both are Roblox gameplay APIs whose documented behavior is narrower than the name suggests.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/Teams.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### The Roblox Humanoid.Strafing event does not fire when the character strafes (`ch_roblox_humanoid_strafing_event_does_not_fire_when_strafing`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A game listens to Humanoid.Strafing to detect sideways movement, but the event never fires while the character moves sideways.
- **Root cause:** Humanoid.Strafing does not fire when the Humanoid is strafing. It fires when the Humanoid enters or leaves the unused StrafingNoPhysics state, and it does not fire when the Humanoid moves perpendicular to the direction it faces.
- **Fix:** Do not use Humanoid.Strafing for gameplay. Detect sideways movement by comparing Humanoid.MoveDirection with the character's facing direction.
- **Self-check (runtime):** Connect Humanoid.Strafing, move the character sideways, and log whether the event fires; compare with a MoveDirection check. Pass when: Sideways movement is detected by the MoveDirection check, and no gameplay depends on Humanoid.Strafing.
- **Micro-insights:** Synopsis: Team, movement and timing APIs that do not do what their names suggest (syn_D02_1_w46). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-02.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/Humanoid.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Godot GROUP_CALL_UNIQUE does not collapse repeated group calls, or drops calls with different arguments (`ch_godot_group_call_unique_needs_deferred_and_ignores_arguments`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** A game calls the same method on a group several times in one frame and expects it to run once, but it runs every time; or calls with different arguments are reduced to the first call.
- **Root cause:** SceneTree.GROUP_CALL_UNIQUE calls nodes in a group only once even if the call is executed many times in the same frame, but it must be combined with GROUP_CALL_DEFERRED to work. Different arguments are not taken into account, so when the same call is executed with different arguments, only the first call is performed.
- **Fix:** Combine GROUP_CALL_UNIQUE with GROUP_CALL_DEFERRED. Do not use UNIQUE when later calls in the same frame pass different arguments that must all be applied.
- **Self-check (runtime):** Call a group method three times in one frame with GROUP_CALL_UNIQUE alone, then with UNIQUE plus DEFERRED, then with different arguments, and count how many times each node runs it. Pass when: The method runs once per node only when UNIQUE is combined with DEFERRED, and calls that need distinct arguments are not collapsed.
- **Micro-insights:** Synopsis: Godot group calls, child searches and short timers (syn_D02_5_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_godot_find_children_owned_default_skips_runtime_nodes`: Both are Godot scene-tree helpers whose defaults or flag rules drop nodes or calls.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_scenetree.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### Godot find_child() or find_children() misses nodes that were created by code (`ch_godot_find_children_owned_default_skips_runtime_nodes`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** A wave spawner creates enemies with add_child(), then find_children() returns none of them even though they are in the tree.
- **Root cause:** find_child() and find_children() default owned to true, and then only descendants with a valid owner are checked. Nodes added at runtime are not owned by the scene root unless code sets their owner, so the default search skips them.
- **Fix:** Pass owned as false when searching for nodes created at runtime, or set owner on those nodes when they must be found by the default search.
- **Self-check (runtime):** Add several nodes with add_child() without setting owner, call find_children() with the default arguments and with owned set to false, and compare the counts. Pass when: The default call skips the runtime nodes, and the call with owned false returns them.
- **Micro-insights:** Synopsis: Godot group calls, child searches and short timers (syn_D02_5_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_godot_timer_short_wait_depends_on_frame_rate`: Both affect gameplay code that looks up spawned nodes or waits for short delays.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_node.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### A short Godot Timer ends inconsistently when the frame rate is unstable (`ch_godot_timer_short_wait_depends_on_frame_rate`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** A cooldown or attack timer shorter than about 0.05 seconds fires early or late from run to run.
- **Root cause:** Timers can only process once per physics or process frame, depending on process_callback. An unstable frame rate can make the timer end inconsistently, especially when wait_time is lower than roughly 0.05 seconds.
- **Fix:** For very short timers, track elapsed time in code instead of using a Timer node. Keep Timer nodes for longer waits, and account for Engine.time_scale.
- **Self-check (measure):** Run a 0.02 second Timer repeatedly while the frame rate varies, record the actual elapsed time at timeout, and compare with a manual elapsed-time check. Pass when: Short delays used by gameplay come from elapsed-time code or stay within the allowed tolerance across frame-rate changes.
- **Micro-insights:** Synopsis: Godot group calls, child searches and short timers (syn_D02_5_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_timer.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

## Wave 56: Challenge Playbook & Micro-Insights

Added by Wave 56 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### Roblox physics tuning copied from metric values is wrong because of stud, RMU and gravity units (`ch_roblox56_units_stud_rmu_and_default_gravity`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Imported speeds, forces or gravity feel wrong because values in meters were entered as studs, or real-world gravity was assumed.
- **Root cause:** Roblox units differ from metric: 1 stud is 28 cm, 1 RMU is 21.952 kg, 1 m/s is 3.57 studs/s, the default gravity is 196.2 studs/s^2 (54.936 m/s^2), and realistic gravity is 35 studs/s^2 (9.8 m/s^2).
- **Fix:** Convert with the Roblox units tables before tuning velocities, forces, stiffness and damping, and decide deliberately whether to keep the default gravity or set Workspace.Gravity to 35 for realistic falls.
- **Trade-off:** Changing gravity changes jump heights and fall timing across the whole game.
- **Self-check (static):** Review physics constants in scripts against the Roblox units conversion tables. Pass when: Each constant is expressed in Roblox units, and gravity matches the intended feel.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/main/content/en-us/physics/units.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0; content paraphrased

### Regular content updates become unsustainable when each release needs new systems (`ch_roblox56_content_cadence_needs_existing_systems`)
- **Platforms / Engine / Language:** roblox | `roblox` | none
- **Symptom:** A plan for frequent updates stalls because every release adds new mechanics instead of small variations on existing ones.
- **Root cause:** A content cadence relies on existing gameplay systems to produce small, frequent releases; adding new systems turns the content into an expansion that is hard to sustain (Roblox Creator Docs, Content updates).
- **Fix:** Plan cadenced releases as art-based variations on existing systems, such as pets, items, maps or quests, choose content players regularly want using analytics and feedback, and keep new systems for larger expansions.
- **Trade-off:** Variations are smaller than new features, so bigger changes still need separate expansion planning.
- **Self-check (static):** For each planned update, list whether it needs new systems or only new assets for existing systems. Pass when: Cadenced updates need only assets or small variations on existing systems.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/content-updates.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0; content paraphrased

### A paper prototype seems fun but the digital version is not (`ch_roblox56_paper_prototype_false_positives`)
- **Platforms / Engine / Language:** roblox, pc, mobile, web | `agnostic` | none
- **Symptom:** A mechanic that was enjoyable with paper, dice or physical pieces feels flat or awkward on a phone or computer.
- **Root cause:** Paper prototyping can produce false positives because some activities are more fun with physical objects than on a device, and it cannot simulate every mechanic (Roblox Creator Docs, Prototyping).
- **Fix:** Use paper prototypes for quick system and UI exploration, then confirm the fun in a playable Studio or engine prototype before committing to production.
- **Trade-off:** Paper prototypes are not reusable in the final game and must be rebuilt digitally.
- **Self-check (runtime):** After a paper prototype playtest, build a small digital prototype of the same mechanic and playtest it on the target device. Pass when: The mechanic is still fun in the digital prototype on the target device.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-56-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/prototyping.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0; content paraphrased

## Wave 57: Challenge Playbook & Micro-Insights

Added by Wave 57 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### WebXR inline preview renders only one view when stereo output was expected (`ch_webxr57_inline_stereo_feature`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** An inline WebXR preview shows a monoscopic view instead of a separate view for each eye.
- **Root cause:** An inline session exposes a single view with eye none unless the inline-stereo feature is enabled.
- **Fix:** Use an immersive session for headset play. For a stereo inline preview, request inline-stereo when creating the inline session and render every view actually returned, with a monoscopic fallback.
- **Trade-off:** Stereo inline output depends on the browser granting the feature.
- **Self-check (runtime):** Start inline sessions with and without inline-stereo and record the returned views and their eye values. Pass when: Without the feature there is one view with eye none; with it, the renderer draws all available views without dropping or duplicating one.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://immersive-web.github.io/webxr/)
- **Attribution:** immersive-web/webxr specification, licensed under the W3C Software and Document License; content paraphrased

### Small browser-game vibration effects cut off stronger controller rumble (`ch_web57_gamepad_rumble_preemption`)
- **Platforms / Engine / Language:** web, mobile | `web` | js_ts
- **Symptom:** A large impact vibration ends immediately when a minor repeated event triggers another vibration.
- **Root cause:** Calling GamepadHapticActuator.playEffect() preempts the effect already playing on that actuator; the earlier promise resolves with preempted.
- **Fix:** Route all rumble requests through one controller mixer that decides priority before calling playEffect(). Use milliseconds for duration and startDelay, and do not treat preempted as a controller failure.
- **Trade-off:** A mixer adds scheduling logic and may discard minor feedback.
- **Self-check (runtime):** Trigger a long high-priority effect followed by a short low-priority effect, then an overlapping effect of higher priority. Pass when: The low-priority effect does not interrupt the stronger one, and the higher-priority effect replaces it as intended.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://w3c.github.io/gamepad/)
- **Attribution:** w3c/gamepad specification, licensed under the W3C Software and Document License; content paraphrased

### Browser controller vibration rejects when the tab is hidden or the effect is unsupported (`ch_web57_gamepad_haptics_hidden_or_unsupported`)
- **Platforms / Engine / Language:** web, mobile | `web` | js_ts
- **Symptom:** Triggering haptic feedback produces unhandled promise rejections or silent controller failure.
- **Root cause:** GamepadHapticActuator.playEffect() rejects with InvalidStateError when the document is hidden, NotSupportedError for an unsupported effect type, and TypeError for invalid effect parameters.
- **Fix:** Check that the actuator exists and that GamepadHapticActuator.effects includes the requested effect. Skip haptics while document visibility is hidden, and handle rejected promises with visual or audio feedback instead.
- **Trade-off:** Feedback events that occur while hidden are dropped.
- **Self-check (runtime):** Run mock tests with no actuator, an unsupported effect, a hidden document, and a valid visible effect. Pass when: Only the valid visible effect plays, and none of the cases produces an unhandled rejection.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://w3c.github.io/gamepad/)
- **Attribution:** w3c/gamepad specification, licensed under the W3C Software and Document License; content paraphrased

### Browser game misses VR controller buttons when polling only navigator.getGamepads() (`ch_webxr57_gamepads_not_in_navigator`)
- **Platforms / Engine / Language:** web, mobile | `web` | js_ts
- **Symptom:** Standard controllers work, but VR controller inputs never trigger actions.
- **Root cause:** WebXR exposes controller gamepads on XRInputSource. Gamepad objects returned by navigator.getGamepads() must not report the xr-standard mapping.
- **Fix:** Poll navigator.getGamepads() for ordinary controllers and read XRSession.inputSources to get each VR controller gamepad. Handle the standard and xr-standard mappings separately, and provide remapping or a fallback when mapping is empty.
- **Trade-off:** The input layer must maintain two sources of controller state.
- **Self-check (runtime):** Emulate one ordinary standard controller, one XR controller, and one controller with an empty mapping. Pass when: Both mapped controllers trigger their intended actions, and the unmapped controller does not trigger incorrectly assumed actions.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://w3c.github.io/gamepad/), [2](https://immersive-web.github.io/webxr-gamepads-module/)
- **Attribution:** w3c/gamepad specification, licensed under the W3C Software and Document License; content paraphrased

### OpenXR button action is missed when a control is held as an action set becomes active (`ch_openxr57_reactivated_action_change_flag`)
- **Platforms / Engine / Language:** vr | `vr` | cpp
- **Symptom:** A player holding a VR controller button while leaving a menu does not trigger the expected action, or the game state disagrees with the held button.
- **Root cause:** changedSinceLastSync is false if there was no previous sync or the action was inactive during the previous sync; changes are computed against that previous synchronized state.
- **Fix:** When activating an action set, initialize interaction state from both currentState and isActive. Use changedSinceLastSync only for transitions between active synchronized states, and decide explicitly whether a held button should trigger gameplay after leaving a menu.
- **Trade-off:** Each interaction needs a defined policy for controls already held during a transition.
- **Self-check (runtime):** Hold a controller button, switch from a menu action set to gameplay, synchronize input, and then release and press the button again. Pass when: The initial synchronized state reflects the held button, and subsequent presses and releases generate one transition each.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/input.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### Translating OpenXR action labels prevents VR input from initializing (`ch_openxr57_localized_action_names_unique`)
- **Platforms / Engine / Language:** vr | `vr` | cpp
- **Symptom:** A VR game initializes controller input in one language but fails in another.
- **Root cause:** Within an action set, both actionName and localizedActionName must be nonempty and unique. Duplicate display names return XR_ERROR_LOCALIZED_NAME_DUPLICATED, and internal names must follow OpenXR path-character rules.
- **Fix:** Keep internal action names stable and valid, translate only localizedActionName, and ensure every translated label in an action set is nonempty and distinct.
- **Trade-off:** Some translations need slightly more specific wording to distinguish similar actions.
- **Self-check (runtime):** For every supported locale, validate the action definitions and create the OpenXR action sets in a test. Pass when: Every locale creates all actions successfully with no invalid or duplicate name errors.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/input.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### OpenXR vibration for one hand fails because the hand path was not declared (`ch_openxr57_haptic_undeclared_subaction_path`)
- **Platforms / Engine / Language:** vr | `vr` | cpp
- **Symptom:** Sending haptics to the left or right controller returns XR_ERROR_PATH_UNSUPPORTED.
- **Root cause:** A hand-specific subaction path must have been declared when the action was created. XR_NULL_PATH targets all subaction paths.
- **Fix:** List both /user/hand/left and /user/hand/right in the haptic action subactionPaths at creation. Use the declared hand path for single-hand feedback or XR_NULL_PATH for both hands.
- **Trade-off:** Hand-specific routing must be planned when actions are created.
- **Self-check (runtime):** Trigger left-only, right-only, and both-hand haptic events in a mock OpenXR runtime. Pass when: Each event reaches exactly the intended controllers without XR_ERROR_PATH_UNSUPPORTED.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/input.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### Browser game menu or dialog expires before the player can respond (`ch_wcag57_adjustable_interface_time_limits`)
- **Platforms / Engine / Language:** web, mobile | `web` | js_ts
- **Symptom:** A timed prompt, room invitation, or account dialog disappears before some players can act.
- **Root cause:** A fixed time limit gives less flexibility to players who need more time to read or interact.
- **Fix:** For nonessential interface time limits, allow players beforehand to turn the limit off or adjust it to at least ten times the default. Alternatively, warn them and give at least 20 seconds to extend it with a simple action, allowing at least ten extensions. WCAG exceptions include essential timing and real-time events.
- **Trade-off:** Some core gameplay timers are essential and need to be documented as exceptions.
- **Self-check (runtime):** Use a test clock to open each interface timer, choose each accessibility setting, and measure warning and extension behavior. Pass when: Disabled timers do not expire, adjusted timers support the required range, and extendable timers allow repeated extensions without data loss.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html)
- **Attribution:** W3C WCAG 2.2 documentation, copyright W3C; content paraphrased

### Roblox daily quests expire before players can reasonably finish them (`ch_roblox57_daily_quest_scope`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Players start an optional daily quest and lose the opportunity to complete it, or receive disproportionately large rewards for a trivial repeatable task.
- **Root cause:** Daily quests are time-limited and repeat frequently, so assigning them long-term objectives or large rewards mismatches their duration and frequency.
- **Fix:** Use daily quests only for short objectives achievable in one play session with modest rewards. Put multi-session objectives into regular quest chains or achievements. As a player-friendly implementation policy, preserve earned progress and avoid penalties when a player skips an optional daily quest.
- **Trade-off:** Separating quest categories requires maintaining several progression systems.
- **Self-check (runtime):** Simulate shortened play sessions across daily reset boundaries and record completion, expiration, and total rewards per day. Pass when: Every daily objective fits a single session, longer objectives remain available through persistent quests, and skipping a day removes no previously earned rewards.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-57-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/production/game-design/introduction-to-quest-design)
- **Attribution:** Roblox Creator Docs prose, licensed CC BY 4.0; content paraphrased

### Browser game inventory or map controls work only by dragging (`ch_web57_drag_alternative_single_pointer`)
- **Platforms / Engine / Language:** web, mobile | `web` | js_ts
- **Symptom:** Players using a head pointer, switch device, or imprecise touch input cannot move inventory items or pan a map.
- **Root cause:** Dragging requires several coordinated pointer actions: selecting a start point, holding contact while moving, and releasing at the destination. Keyboard support alone does not provide an alternative for touchscreen users.
- **Fix:** For each nonessential dragging interaction, add a single-pointer alternative, such as tapping an inventory item and then tapping its destination, or using pan buttons on a map. Route both input methods through the same game action.
- **Trade-off:** Alternative controls need additional interface space and design.
- **Self-check (runtime):** Automate every inventory move and map-pan interaction twice, once with dragging and once with separate taps only. Pass when: Both methods produce the same game state, except for interactions explicitly documented as essentially based on dragging.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)
- **Attribution:** W3C WCAG 2.2 documentation, copyright W3C; content paraphrased

### Small browser game buttons cause missed or adjacent selections (`ch_web57_minimum_pointer_target_size`)
- **Platforms / Engine / Language:** web, mobile | `web` | js_ts
- **Symptom:** Players on small screens miss inventory, close, or map buttons or activate a neighboring control.
- **Root cause:** Small, closely spaced pointer targets are difficult to activate accurately.
- **Fix:** Make pointer targets at least 24 by 24 CSS pixels. If a target is smaller, provide enough spacing that a 24 CSS pixel diameter circle centered on it intersects neither another target nor the corresponding circle of another undersized target, or provide an equivalent larger control.
- **Trade-off:** Larger controls reduce the amount of information that fits in a compact layout.
- **Self-check (runtime):** Measure visible interactive target bounds at several viewport sizes and zoom levels, and check undersized targets against the spacing rule and documented exceptions. Pass when: Every pointer target meets the size requirement or a documented WCAG 2.5.8 exception.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)
- **Attribution:** W3C WCAG 2.2 documentation, copyright W3C; content paraphrased

### Automatically playing browser game audio drowns out screen reader speech (`ch_web57_auto_audio_independent_mute`)
- **Platforms / Engine / Language:** web, mobile | `web` | js_ts
- **Symptom:** A player using a screen reader cannot hear spoken navigation because the game starts music or ambient audio.
- **Root cause:** Automatically starting audio interferes with assistive speech unless the player can stop it or lower the game audio independently.
- **Fix:** Prefer starting audio after the player chooses to play. If audio plays automatically for more than 3 seconds, place an easily reachable keyboard-accessible control near the beginning of the page that pauses or mutes the game audio independently of system volume.
- **Trade-off:** The control must remain available across menus and gameplay scenes.
- **Self-check (runtime):** Load the page with automatic audio enabled, navigate by keyboard to the audio control, and toggle it while measuring game audio output. Pass when: The control stops or reduces game audio without changing system volume, and it is reachable before the main game content requires extended navigation.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://www.w3.org/WAI/WCAG22/Understanding/audio-control.html)
- **Attribution:** W3C WCAG 2.2 documentation, copyright W3C; content paraphrased

### Auto-rotating browser game menus and announcements distract players from reading (`ch_web57_pause_auto_moving_menu_content`)
- **Platforms / Engine / Language:** web, mobile | `web` | js_ts
- **Symptom:** A main-menu carousel, scrolling announcement, or animated background makes it difficult to read nearby text.
- **Root cause:** Automatically moving content competes for attention when it is presented alongside other content for a sustained period.
- **Fix:** Allow players to pause, stop, or hide nonessential automatic movement that lasts more than five seconds alongside other content. For auto-updating announcements, also allow pausing, stopping, hiding, or changing the update frequency.
- **Trade-off:** Animated menu content needs a controllable state separate from essential gameplay.
- **Self-check (runtime):** Open each menu with a test clock, activate its pause control, and compare animation and update state before and after resuming. Pass when: Paused decorative motion and announcements remain stable, and resuming restores their normal behavior.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)
- **Attribution:** W3C WCAG 2.2 documentation, copyright W3C; content paraphrased

## Wave 58: Challenge Playbook & Micro-Insights

Added by Wave 58 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### A WebXR grip or grab action never fires the select events the game listens for (`ch_webxr58_squeeze_events_are_not_select_events`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** Pressing the grip trigger or making a grab gesture does nothing, while the main trigger still selects.
- **Root cause:** An input source may define a primary squeeze action, such as pressing a grip trigger or making a grabbing hand gesture. Engaging it produces squeezestart, squeezeend and squeeze events, which are separate from the primary action's select events.
- **Fix:** Listen for squeezestart, squeeze and squeezeend for grab or squeeze actions, and keep selectstart, select and selectend for the primary action. Do not expect a squeeze to fire select events.
- **Trade-off:** Not every platform exposes a squeeze action, so grabbing needs a fallback input.
- **Self-check (runtime):** In an emulated session, perform the primary action and the squeeze action separately, and log which events fire. Pass when: Squeeze actions fire squeeze events and primary actions fire select events, and grab logic responds to the squeeze events.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/webxr/#primary-squeeze-action)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### WebXR code reads gripSpace for gaze or screen input and gets null (`ch_webxr58_grip_space_null_for_gaze_or_screen`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** A held-object or hand model fails to appear, or pose code throws, when the player uses gaze input or a screen tap instead of a tracked controller.
- **Root cause:** gripSpace must be null if the input source is not inherently trackable, such as input sources with targetRayMode gaze or screen. When present, gripSpace places its origin at the centroid of the user's curled fingers, with -Z along a held rod toward the thumb.
- **Fix:** Check inputSource.gripSpace before using it. If it is null, attach held objects to targetRaySpace or skip the held-object pose for that input source.
- **Trade-off:** Objects attached to targetRaySpace may not look held in the hand.
- **Self-check (runtime):** Use a tracked controller, gaze input and screen input, and log whether gripSpace is null and whether the held object still renders. Pass when: Null gripSpace is handled without errors, and tracked controllers still use gripSpace.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/webxr/#dom-xrinputsource-gripspace)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### A WebXR game treats an emulated controller position as real tracking (`ch_webxr58_emulated_position_on_3dof_input`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** On a 3DoF controller, reaching or throwing motions use a position that does not follow the player's real hand.
- **Root cause:** XRPose.emulatedPosition is false when the transform is an actively tracked 6DoF pose, and true when the position includes a computed offset, such as one from a neck or arm model. A 3DoF controller reports emulatedPosition true when its targetRaySpace or gripSpace is queried against an XRReferenceSpace, but false when targetRaySpace is queried in gripSpace, because that relative pose is known exactly.
- **Fix:** Read pose.emulatedPosition before using controller position for reaching, throwing or body placement, and use orientation or a ray instead when the position is emulated. Do not treat an estimated floor as the reason emulatedPosition is set.
- **Trade-off:** Fallbacks based on orientation are less precise for positional gestures.
- **Self-check (runtime):** Query controller poses on a 6DoF device and a 3DoF device, against a reference space and against gripSpace, and record emulatedPosition. Pass when: Positional gestures use tracked positions only, and emulated positions switch to the orientation or ray fallback.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/webxr/#dom-xrpose-emulatedposition)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### A browser game's screen wake lock is rejected or released when the page is hidden (`ch_web58_screen_wake_lock_released_when_hidden`)
- **Platforms / Engine / Language:** web, mobile | `web` | js_ts
- **Symptom:** The phone screen dims or sleeps during play, or requesting a wake lock rejects with InvalidStateError.
- **Root cause:** A screen wake lock request is rejected with InvalidStateError if the document's visibility state is hidden, and with NotAllowedError if the screen-wake-lock permissions policy disallows it. Active screen wake locks are released when the document becomes hidden.
- **Fix:** Request navigator.wakeLock.request('screen') only while the document is visible, listen for the sentinel's release event, and request the lock again when the document becomes visible.
- **Trade-off:** Reacquiring the lock on every return adds a small amount of lifecycle code.
- **Self-check (runtime):** Request a screen wake lock while visible, hide the tab, return to it, and record lock state and errors. Pass when: The lock is held while visible, released while hidden, and reacquired after the page is visible again.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/screen-wake-lock/)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### Browser game movement keys break on non-US keyboard layouts (`ch_web58_keyboard_code_vs_key_layout`)
- **Platforms / Engine / Language:** web, pc | `web` | js_ts
- **Symptom:** WASD movement works on a US keyboard but the same physical keys do something else, or nothing, on AZERTY or other layouts.
- **Root cause:** KeyboardEvent.code identifies the physical key and is not affected by the keyboard layout or modifier state, so a particular key always returns the same value. KeyboardEvent.key is the layout-dependent character value.
- **Fix:** Bind movement and other positional controls to event.code, such as KeyW, KeyA, KeyS and KeyD, and use event.key only when the typed character matters, such as text entry or shortcuts labeled by character.
- **Trade-off:** Physical-key bindings can disagree with labels printed on some keyboards, so show the binding in settings.
- **Self-check (runtime):** Dispatch key events with code KeyW and a key value of z, as on AZERTY, and check that movement still responds. Pass when: Movement follows the physical key through event.code regardless of the character in event.key.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/uievents/#dom-keyboardevent-code)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### A browser game assumes every gamepad uses the standard button order (`ch_web58_gamepad_mapping_empty_for_unknown_layout`)
- **Platforms / Engine / Language:** web, pc | `web` | js_ts
- **Symptom:** Buttons or sticks are swapped or do nothing on some controllers, even though a standard controller works.
- **Root cause:** Gamepad.mapping reports the mapping in use. If the user agent knows the device layout it should set mapping to the corresponding GamepadMappingType. The enum includes the empty string, which means no known mapping, and standard.
- **Fix:** Check gamepad.mapping before assuming standard button and axis indices. If mapping is the empty string, offer a remap screen or a conservative default instead of hard-coding standard indices.
- **Trade-off:** A remap screen adds setup for unusual controllers.
- **Self-check (runtime):** Connect a controller reported as standard and one reported with an empty mapping, and record button indices used by the game. Pass when: Standard controllers use standard indices, and unmapped controllers are remappable instead of silently mis-bound.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/gamepad/#dom-gamepad-mapping)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### Roblox landing logic runs too early because Humanoid.Jumping false is treated as landing (`ch_roblox58_jumping_false_is_not_landing`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A landing sound, dust effect or cooldown starts shortly after takeoff, before the character touches the ground.
- **Root cause:** Humanoid.Jumping fires with active true when a jump starts and shortly afterwards fires again with active false. That second firing does not correspond with landing.
- **Fix:** Detect landing by listening for the Landed state through Humanoid.StateChanged, and use Jumping only for the start of a jump.
- **Trade-off:** StateChanged fires for other state changes, so filter for Landed.
- **Self-check (runtime):** Jump from a high platform and log Jumping and StateChanged events with timestamps. Pass when: Landing effects run on the Landed state, not on the second Jumping event.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Humanoid)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Roblox HealthChanged does not fire when health rises at or above MaxHealth (`ch_roblox58_healthchanged_skips_heal_at_max_health`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A heal or health-bar update is missed when the character is already at full health, or when health is set above MaxHealth.
- **Root cause:** Humanoid.HealthChanged fires when Health changes, but it does not fire if health is increasing from a value equal to or greater than MaxHealth.
- **Fix:** Do not rely on HealthChanged for heals that start at or above MaxHealth. Clamp health to MaxHealth, and update full-health UI from the code that applies the heal or from GetPropertyChangedSignal if that path is needed.
- **Trade-off:** Extra update paths must avoid double-updating the health bar.
- **Self-check (runtime):** Set health to MaxHealth, apply a heal, and record whether HealthChanged fires. Pass when: Full-health heals update the intended UI or are ignored deliberately, without waiting for HealthChanged.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Humanoid)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Roblox 3D sounds go silent when the sound listener object is nil (`ch_roblox58_listener_object_nil_silences_3d_sounds`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Positional sounds stop being heard after the listener is changed to follow an object.
- **Root cause:** SoundService.ListenerObject is used only when ListenerType is ObjectPosition or ObjectCFrame. It can be set only to instances with a position, such as a BasePart or Attachment. If ListenerObject is nil, 3D sounds are not heard by the player.
- **Fix:** Set ListenerType to ObjectPosition or ObjectCFrame and assign ListenerObject to a BasePart or Attachment before expecting object-based listening. If the object is destroyed, assign a new listener or restore the default listener type.
- **Trade-off:** Tying the listener to an object means destroying that object silences 3D audio until it is replaced.
- **Self-check (runtime):** Set ListenerType to ObjectPosition with ListenerObject nil, then with a valid part, and record whether a nearby 3D sound is heard. Pass when: 3D sounds are heard when ListenerObject is a valid positioned instance.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/SoundService)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### WebXR hand poses disappear entirely when part of the hand is obscured (`ch_webxr58_partially_obscured_hand_all_or_nothing`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** A hand-tracked interaction loses the whole hand when fingers are partly hidden, rather than losing only the hidden joints.
- **Root cause:** When a hand is partially obscured, the user agent must either emulate the obscured joints or report null poses for all of the joints. Fetching poses therefore yields an entire hand or none of it.
- **Fix:** Treat a missing hand pose as the whole hand being unavailable. Hide or freeze the hand model and pause hand gestures until poses return, instead of expecting partial joint data.
- **Trade-off:** Freezing the hand can briefly hide a gesture in progress.
- **Self-check (runtime):** In an emulated hand-tracking session, obscure part of a hand and record whether joint poses are all present or all null. Pass when: The game handles all-null hand poses without errors and resumes when the full hand returns.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/webxr-hand-input-1/)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### A WebXR system keyboard pauses input because the session becomes visible-blurred (`ch_webxr58_system_keyboard_sets_visible_blurred`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** After a text field opens the headset keyboard, controllers stop responding and the game seems frozen until the keyboard closes.
- **Root cause:** If session.isSystemKeyboardSupported is true, APIs that trigger an overlay keyboard, such as focusing a text field, show the system keyboard and the session visibility becomes visible-blurred. In visible-blurred, input is not processed and animation frames may be throttled.
- **Fix:** Check isSystemKeyboardSupported before relying on the system keyboard, pause gameplay while visibilityState is visible-blurred, and resume when it returns to visible. Provide an in-world keyboard if text entry must not pause input.
- **Trade-off:** An in-world keyboard takes extra UI work.
- **Self-check (runtime):** Focus a text field in an immersive session that supports the system keyboard, and record visibilityState and whether input events arrive. Pass when: Gameplay pauses while the keyboard makes the session visible-blurred and resumes when visibility returns to visible.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/webxr/#dom-xrsession-issystemkeyboardsupported)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### Roblox climbing animation stays on because Humanoid.Climbing may not fire speed 0 (`ch_roblox58_climbing_event_may_not_report_stop`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A climb animation or sound keeps playing after the character leaves the ladder.
- **Root cause:** Humanoid.Climbing fires when climbing speed changes, but it will not always fire with a speed of 0 when the humanoid stops climbing. Humanoids climb at 70% of WalkSpeed.
- **Fix:** Detect the end of climbing with Humanoid.StateChanged and check whether the new state is Climbing, instead of waiting for Climbing to report speed 0.
- **Trade-off:** StateChanged fires for many states, so filter the state you care about.
- **Self-check (runtime):** Climb a ladder and step off, logging Climbing speeds and StateChanged states. Pass when: The climb animation stops when the humanoid leaves the Climbing state, even if Climbing never reports speed 0.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Humanoid)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased
