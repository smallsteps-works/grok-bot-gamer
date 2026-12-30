# Game Ethos: Principles, Genre-Mood Priors & Honest Outcome Feedback

> **Two-Surface Rule:** This is agent-side guidance. Creators see only Core Principle #0 (1–2 plain sentences + one simple card). Never paste this chapter into creator chat unless the creator asks for design depth.

> **Plain-English Promise:** Every game the bot builds has a *feel* it is trying to give players: playful, cozy, tense, epic, and so on. This chapter lists the principles that shape that feel, says which genres and moods each one suits, starts from the most likely fit, and then lets real, anonymous player outcomes decide what actually works. It never trades honesty for engagement.

---

## At a Glance

| Piece | Where |
|---|---|
| Principles that guide a game's ethos, tagged by genre and mood, with evidence and confidence | Sections 2–3 below |
| Honest-engagement rule (hard gate, never tested away) | Section 2 |
| Genre-mood prior table ("likelihood first") | [scripts/genre_mood_priors.json](../scripts/genre_mood_priors.json), explained in Section 4 |
| "Then test": how priors meet Protocol 22 trials and real outcomes | Section 5 |
| Anonymous game-outcome feedback loop, per-platform rules, disclosure template | [OUTCOME_FEEDBACK.md](OUTCOME_FEEDBACK.md) |
| Checker | `python3 scripts/genre_mood_priors.py check` (also run by `scripts/verify_repo.py`) |

---

## 1. What "Game Ethos" Means Here

A game's **ethos** is the promise it makes about how it will treat the player: what feeling it aims for, how it earns attention, and what it refuses to do. Principles, tactics and philosophy gathered from research (including the D02.6 Game Greatness assignments and the annotated approaches) shape that promise. Different genres carry different moods, so no single ethos fits every game. The bot therefore:

1. **Honors the creator's goal first.** The creator's explicit idea, genre and mood beat any default (textbook Authority Order).
2. **Applies the honest-engagement rule always** (Section 2). It is a gate, not a preference.
3. **Starts from likelihood.** Pick the principles and tactics with the highest prior for the game's genre and mood (Section 4).
4. **Then tests.** Compare close alternatives with small Protocol 22 trials when usage headroom allows, and let anonymous post-release outcomes adjust the priors (Section 5 and [OUTCOME_FEEDBACK.md](OUTCOME_FEEDBACK.md)).

---

## 2. The Honest-Engagement Rule (Hard Gate)

**Genuine fun only.** Never use dark patterns, FOMO pressure on kids, punishing streaks, fake scarcity, or undisclosed paid randomness. This rule comes before every prior and every metric. An ethos option that breaks it is rejected, not tested, and a metric gain caused by breaking it never counts as a win.

The working form is **"keep the pull, drop the trick"** from [Game Loop Design §3a](../playbooks/game-loop-design.md): risky-but-legitimate mechanics (bank or risk, near-miss feedback, earned surprise rewards, streaks, timers and scarcity inside play) stay welcome when built honestly. See `ch_ethical_engagement_kids_dark_patterns` and Protocol 19.

| Banned form | Honest version |
|---|---|
| Streak that removes saved progress or earned rewards after a missed day | Streak with a grace day, freeze or repair; never remove what was earned |
| Countdown or "last chance" wording on a purchase offer, especially to minors | Timers only inside play; calm offers that show what they contain and any real end date |
| Fake limited stock or fake "only today" | Scarcity only inside play; real limits shown truthfully |
| Paid random reward with hidden outcomes or odds | Earned surprise rewards; if sold, show every outcome and its odds and respect platform policy checks, or sell the direct item |
| Fake near miss on the loss screen | Show the true gap to the goal |
| Paid rescue of a lost bank-or-risk pot | Earned continue or a fresh run |
| Clickbait or manipulative mystery hook | Earned curiosity gap with a real gameplay payoff (D02.6-004) |

Self-check: `python3 scripts/check_game_loop.py` warns on GL15 (punishing streak), GL16 (paid random reward without odds or policy check) and GL17 (countdown purchase or fake scarcity).

---

## 3. Ethos Principles

**Confidence labels** follow the evidence, not popularity: **high** = official platform guidance, measured studies or broad practitioner consensus; **medium** = established craft principle or several practitioner reports, not yet measured for this bot's games; **low** = single practitioner idea or restored `consider_but_test` item. **Prior** is the starting Protocol 22-style prior mean (`p0`) and strength (`n0`) used before genre-mood adjustment. Every principle below is a starting point that outcomes can move, except the hard gate.

Genre tags use [scripts/classification_vocab.json](../scripts/classification_vocab.json) `game_types`. Moods are: `playful`, `cozy`, `adventurous`, `epic`, `tense`, `scary`, `competitive`, `contemplative`, `chaotic`, `mastery`.

| ID | Principle | Fits genres | Fits moods | Evidence | Confidence | Prior (p0 / n0) |
|---|---|---|---|---|---|---|
| `ethos_honest_engagement` | Genuine fun; no dark patterns, FOMO on kids, punishing streaks, fake scarcity, undisclosed paid randomness | all | all | Standing owner rule; Protocol 19; game-loop §3a | **hard gate** | gate |
| `ethos_fun_without_rewards` | The core verb must be fun with rewards turned off (5-minute reward-free test) | all | all | [Game Loop Design §4](../playbooks/game-loop-design.md) | high | 0.66 / 3.0 |
| `ethos_fast_to_fun` | Get players into the fun within the first five minutes; avoid long tutorials; teach in context | all | all | [Roblox engagement analytics guidance](https://create.roblox.com/docs/production/analytics/engagement); D02 60-second FTUE | high | 0.66 / 3.0 |
| `ethos_scenes_over_exposition` | Open *in medias res*; show scenes, not lore dumps; introduce the world through play (D02.6-002) | rpg, visual_novel, action, horror, adventure-like sandbox | adventurous, epic, scary, contemplative | D02.6-002 (queued research); `ch_onboarding_shows_story_through_play_not_exposition`; storytelling annotation | medium | 0.60 / 3.0 |
| `ethos_because_but_causality` | Link quest and chapter beats with "because / but" consequences, not flat "and then" chains (D02.6-001) | rpg, visual_novel, action | epic, adventurous, contemplative | D02.6-001 (queued); `prasad_storytelling_craft_for_game_greatness` (prior 0.65) | medium | 0.60 / 3.0 |
| `ethos_emotional_contrast` | Alternate tension and relief; pacing valleys make peaks memorable (D02.6-003) | horror, action, rpg, platformer, survival | tense, scary, epic | D02.6-003 (queued); `ch_pacing_director` (Left 4 Dead director: Relax 30–45 s) | medium-high | 0.62 / 3.0 |
| `ethos_earned_curiosity` | Plant honest mysteries and questions, and pay them off in play (D02.6-004) | horror, rpg, puzzle, sandbox, visual_novel | scary, contemplative, adventurous | D02.6-004 (queued, P0) | medium | 0.58 / 2.5 |
| `ethos_environmental_storytelling` | Carry stakes through props, NPC routines, lighting and audio instead of dialogue walls (D02.6-005) | horror, rpg, sandbox, action | scary, contemplative, adventurous | D02.6-005 (queued) | medium | 0.58 / 2.5 |
| `ethos_human_scale_stakes` | Small, concrete, personal stakes beat abstract world-ending numbers (D02.6-006) | rpg, visual_novel, survival, simulation | contemplative, cozy, adventurous | D02.6-006 (queued, P2) | low-medium | 0.55 / 2.0 |
| `ethos_surprise_and_mastery` | Clear core verb, emergent surprises, a mastery curve, and memorable moments worth retelling (D02.6-007) | all; strongest for sandbox, roguelike, survivors, puzzle | playful, mastery, chaotic | D02.6-007 (queued) | medium | 0.58 / 2.5 |
| `ethos_respectful_endings` | Let sessions end well: a clear stopping point, progress banked, no guilt for leaving (D02.6-008) | all | all | D02.6-008 (queued, P0); game-loop "return hooks, losses that bank something" | medium-high | 0.62 / 3.0 |
| `ethos_intrinsic_return` | Bring players back with mastery, new goals, creative sharing and social joy, not loss aversion (D02.6-008) | all | all | D02.6-008; [Roblox engagement guidance](https://create.roblox.com/docs/production/analytics/engagement) (clear short-, mid- and long-term goals; progression that does not gate off the fun) | high | 0.64 / 3.0 |
| `ethos_social_play` | Support playing with friends where the genre allows it | social, multiplayer_party, party, tycoon, simulator, obby | playful, chaotic, cozy | [Roblox engagement guidance](https://create.roblox.com/docs/production/analytics/engagement) ("remove unnecessary barriers to social interaction") | high | 0.62 / 3.0 |
| `ethos_fair_forgiveness` | Small grace windows and instant retries make failure feel fair | platformer, obby, action, roguelike | mastery, playful | `ch_platformer_forgiveness`, `ch_instant_retry_after_failure` | high | 0.64 / 3.0 |
| `ethos_readable_challenge` | Readable goals, counters and feedback; difficulty that teaches | puzzle, strategy, fighting, shooter, match3 | mastery, competitive, contemplative | `ch_counter_triangle_dominant_strategy`, `ch_difficulty_assist` | medium-high | 0.60 / 3.0 |
| `ethos_cozy_low_pressure` | Low failure pressure, gentle pacing, self-directed goals | simulation, simulator, tycoon, sandbox | cozy | Genre convention; limited direct evidence | low-medium | 0.55 / 2.0 |
| `ethos_comfort_and_access` | Reduced-motion option, no rapid flashing, readable contrast, gentle camera defaults | all; critical for vr_interaction | all | Protocol 19 comfort rules | high | 0.66 / 3.0 |
| `ethos_familiar_frame_distinct_twist` | Give players a recognizable kind of game with one distinctive twist, and keep that twist central; serve a specific audience well instead of adding features for everyone | all | playful, adventurous, competitive, chaotic, mastery | Adapted from Peter Thiel with Blake Masters, *Zero to One*; Al Ries and Jack Trout, *Positioning*; April Dunford, *Obviously Awesome*; see Section 7; D02.6-017 (queued) | low | 0.50 / 1.5 |
| `ethos_player_decides_companions_guide` | Give the player the decisions that resolve important moments; companions and quest givers advise, open paths and respond, without taking the decisive action away from the player | rpg, visual_novel, action, horror, social, simulation | adventurous, epic, contemplative, cozy, scary | Adapted from Donald Miller, *Building a StoryBrand* (a marketing framework, not a game-design study); see Section 7; D02.6-018 (queued) | low | 0.48 / 1.5 |
| `ethos_visible_system_bottleneck` | When a game system depends on several connected steps, show players where things are backing up; improving that limiting step helps the whole system, and a new limit appears afterward | tycoon, simulation, simulator, strategy, survival, roguelike | mastery, contemplative, tense, competitive | Adapted from Eliyahu M. Goldratt and Jeff Cox, *The Goal*; adapted further with Donella H. Meadows, *Thinking in Systems*; see Section 7; D02.6-019 (queued) | low | 0.46 / 1.5 |
| `ethos_complete_for_every_player` | Make one complete mode work without outside help for people unfamiliar with the genre: every supported device, joining partway through, help on request, saving, and a clear way to recover after a problem | multiplayer, multiplayer_party, party, social, sports, racing, simulator, match3, obby | playful, cozy, competitive, chaotic | Adapted from Geoffrey A. Moore, *Crossing the Chasm*; see Section 7; D02.6-020 (queued) | low | 0.50 / 1.5 |
| `ethos_protect_focused_play` | Hold nonessential pop-ups, notifications and reward announcements until a natural pause, especially during puzzles, tense encounters and rhythm sections; essential game warnings still appear immediately | puzzle, horror, rhythm, survival, strategy, visual_novel, match3, vr_interaction | tense, scary, contemplative, mastery | Adapted from Cal Newport, *Deep Work*; see Section 7; D02.6-020 (queued) | low | 0.50 / 1.5 |

**Consider but test (kept under trust-but-verify, never dropped for lacking proof):**

| ID | Idea | Test that would prove or refute it | Prior (p0 / n0) |
|---|---|---|---|
| `restored_cbt_first_person_head_bob_feel` | Subtle first-person head-bob for walking feel, always with an off toggle | Blind playtest of on vs off: comfort rating and motion-sickness reports | 0.42 / 1.5 |
| `restored_cbt_enemy_first_shot_miss_forgiveness` | Newly aggroed or off-screen enemies telegraph and miss their first shot | Compare deaths-before-reaction and perceived fairness in shooter/action playtests | 0.42 / 1.5 |
| `ethos_cbt_outcome_weighting` | Weighting anonymous outcome metrics into Protocol 22 scores (see OUTCOME_FEEDBACK.md §6) | Check that outcome-informed choices beat prior-only choices on later games of the same genre and mood | 0.42 / 1.5 |
| `ethos_cbt_voluntary_resource_reserves` | Let players optionally set aside earned in-game resources for a goal they choose, and move them back freely at any time; never involve real-money purchases or lock earned resources (adapted from Mike Michalowicz, *Profit First*; D02.6-019 queued) | In a resource-based game, compare an optional, freely reversible savings option with the existing single inventory. Measure whether players reach self-chosen goals and how often they report confusion; refute if few players use it or it adds interface clutter | 0.42 / 1.5 |
| `ethos_cbt_consistent_color_roles` | Give each key gameplay role one consistent color within a small palette; pair color with shape or another cue for accessibility, and check legibility on a shrunken screenshot (adapted from [Alex Prompter](https://x.com/alex_prompter/status/2138224887424802987)) | Compare two versions of one small game: a limited palette in which each key color has one gameplay role, versus the same colors used freely for decoration. Show new players a small or distant screenshot and measure how quickly they find the player, hazards and rewards. Refute if recognition does not improve or the scene feels restrictive. | 0.42 / 1.5 |
| `ethos_cbt_informative_quiet_sound` | Give each main event a short, distinct sound and keep the most frequent sound quietest (adapted from [Alex Prompter](https://x.com/alex_prompter/status/2138224887424802987)) | Compare a five-sound prototype whose most frequent sound is the quietest with the same sounds at equal volume. Ask a separate listener, with the screen hidden, to identify each event from a short recording, and record fatigue after several minutes. Refute if events are not identified more accurately and fatigue does not decrease. | 0.42 / 1.5 |
| `ethos_cbt_safe_decision_space` | Leave safe spaces between groups of obstacles so players have time to stop and decide (adapted from [Alex Prompter](https://x.com/alex_prompter/status/2138224887424802987)) | Compare two obstacle sections with the same speed: one separates obstacle groups with safe spaces where the player can wait, the other spaces obstacles uniformly. Run precise and novice agents, then a voluntary playtest. Measure unavoidable collisions, novice losses and whether the section feels dull; refute if fairness does not improve or the section loses its challenge. | 0.42 / 1.5 |
| `ethos_cbt_action_must_matter` | In skill-based games, a careful player must be able to win, while a player using only one trivial input should not win on normal difficulty (adapted from [Alex Prompter](https://x.com/alex_prompter/status/2138224887424802987)) | Run precise, novice and trivial-input agents over the same seeded trials at several speeds, as described in D14.2-010. Compare the repaired result with a version checked only by a normal scripted playthrough. Refute if no extra impossible or trivially won cases are found, or if intended cozy and assist modes are wrongly changed. | 0.42 / 1.5 |

The D02.6 assignments are still queued research. Their principles are included here as medium-confidence craft guidance and will be updated when those assignments produce sourced nodes.

---

## 4. Likelihood First: Genre-Mood Priors

[scripts/genre_mood_priors.json](../scripts/genre_mood_priors.json) holds, for each genre and each mood, the likely-best principles and tactics with a prior strength. The bot uses it like this:

1. **Read the genre and mood.** Take the genre from the creator's idea (mapped to `game_types`). Take the mood from the creator's own words when they give one; otherwise use the genre's `default_moods`. If the genre is unknown, use `any`.
2. **Score each principle.** Start from its base prior, then blend in the genre entry and the mood entry:
   `likelihood = (n_base * p_base + n_genre * p_genre + n_mood * p_mood) / (n_base + n_genre + n_mood)`
   Missing genre or mood entries simply drop out of the blend.
3. **Apply the hard gate.** Remove anything that breaks the honest-engagement rule, whatever its score.
4. **Pick the top options.** Choose the highest-likelihood principles (default: top 5) and their tactics as the starting ethos, and record the choice and its likelihood in the design notes.
5. **Respect the creator.** If the creator asks for a different feel, follow the creator and note the difference.

Run it: `python3 scripts/genre_mood_priors.py pick --genre horror --mood scary`.

The priors are deliberately weak (strengths of 1.5–3). They decide only the starting point; a handful of real outcomes can reorder them.

---

## 5. Then Test

- **Before release:** when two ethos options are close in likelihood and usage headroom allows, compare them with a small, blind Protocol 22 trial on a scoped slice (for example two opening scenes, or two pacing curves in one level), judged on the five Protocol 22 metrics plus the honest-engagement gate. Budget tiers, spacing and the decision rule stay exactly as in [APPROACH_COMPARISON.md](APPROACH_COMPARISON.md).
- **After release:** anonymous, aggregate outcome signals (how much of the game gets played, how it spreads, how often players return) become real-world evidence for the chosen ethos. They update the genre-mood priors through the same shrinkage blend, and only when the creator has opted in to share anonymized results. Full design, platform rules and disclosure template: [OUTCOME_FEEDBACK.md](OUTCOME_FEEDBACK.md).
- **Metrics never outrank honesty or the creator.** Outcome numbers are evidence about fit, not a license to add pressure mechanics, and the creator can turn comparison tests off at any time.

---

## 6. Related Nodes

- `ch_genre_mood_ethos_mismatch` (D02): an ethos copied from another genre clashes with the game's mood.
- `ch_ethical_engagement_kids_dark_patterns` (D02): honest versions of risky engagement mechanics.
- `ch_outcome_metrics_privacy_disclosure` (D15): collecting outcome metrics without disclosure or with player identifiers.
- `ch_pacing_director`, `ch_onboarding_shows_story_through_play_not_exposition`, `ch_roblox_first_session_loop_retention_benchmarks` (D02).

---

## 7. Principles Adapted from Business and Craft Books

These adaptations come from short third-party summaries of the books below. The book titles and authors were checked against a library catalogue; the fit of each idea to games has **not** been measured. The wording here is original paraphrase. Every adaptation starts weak, stays subject to the honest-engagement gate and the creator's wishes, and moves only when trials or outcomes support it. Nothing below adds questions or text to creator chat: use the existing one-card flow and do the work silently.

### Tests for the added principles

| ID | Test |
|---|---|
| `ethos_familiar_frame_distinct_twist` | Show two versions of one small game to new players: a conventional version and one with a single twist. Ask what kind of game it is and what they remember; refute if they cannot recognize the genre or recall the twist, or if they do not prefer playing it |
| `ethos_player_decides_companions_guide` | Compare two quest versions: the player makes the decisive choice and completes the key action, versus a companion mostly solving it. Measure how much agency players report feeling and whether they remember their choice; check that the player still understands what to do |
| `ethos_visible_system_bottleneck` | Compare a tycoon or strategy level with a visible production queue at its limiting step against the same upgrades presented as a flat list. Measure whether players identify the limit, choose useful upgrades and still enjoy the level; refute if the extra information only confuses them |
| `ethos_complete_for_every_player` | Have players unfamiliar with the genre start a session, and join a multiplayer session late, using each supported device. Compare a fully supported single mode with several modes that have fewer supports; count sessions completed without outside help |
| `ethos_protect_focused_play` | Compare immediate versus deferred nonessential notifications in the same puzzle, horror or rhythm segment. Measure errors, completion, comfort and whether players miss any important warning; refute if deferral hides needed information or makes no difference |

### Mapping and working with creators

| Book and author | Game ethos | Silent adaptation for creators with little energy or technical experience |
|---|---|---|
| *Zero to One* — Peter Thiel with Blake Masters | `ethos_familiar_frame_distinct_twist` | Build on the creator's own unusual idea. If ideas compete, choose the one difference that makes this game worth playing for the audience the creator named. |
| *Good Strategy/Bad Strategy* — Richard Rumelt | Find the main obstacle to the intended experience before adding content; complements `ethos_visible_system_bottleneck`. Existing: `ethos_readable_challenge` | When a creator is unhappy, silently separate the underlying problem (for example, controls, clarity or a dull core action) from the requested change. Fix that problem and show one finished result. Keep a short internal note of what was left out and why. |
| *The Mom Test* — Rob Fitzpatrick | Judge a design by what players actually replay, skip or struggle with; polite praise is weak evidence. Use only existing platform aggregates or voluntary playtests, under [OUTCOME_FEEDBACK.md](OUTCOME_FEEDBACK.md) | Record the creator's exact words separately from the bot's interpretation. If one question is necessary, ask about a specific moment they already played, such as where they got stuck, rather than whether a future idea sounds good. Never interpret friendliness as proof. |
| *SPIN Selling* — Neil Rackham | Show players how a problem in the game spreads and what improves when they solve it; see `ethos_visible_system_bottleneck` | Before offering options, use what the creator already said to understand what went wrong and why it matters to them. Do not use sales questioning to create pressure or persuade the creator to accept extra work. |
| *The E-Myth Revisited* — Michael E. Gerber | Make the rules of the game world predictable; existing: `ethos_readable_challenge`, `ethos_fair_forgiveness` | If a resumed session misunderstands the game, correct the saved `GAME_SPEC.md` before continuing, instead of asking the creator to explain again. |
| *Positioning* — Al Ries and Jack Trout; *Obviously Awesome* — April Dunford | `ethos_familiar_frame_distinct_twist`. Describe the game consistently across its title screen, thumbnail and store description, and show only gameplay that exists | Describe the game in terms of games the creator already knows, and keep their own words for its one special feature. |
| *The Goal* — Eliyahu M. Goldratt and Jeff Cox | `ethos_visible_system_bottleneck` | Treat the creator's attention as scarce. Hand over one complete, checked build at a time; do not queue several reviews. Afterwards, look for the next point where progress stalls. |
| *Company of One* — Paul Jarvis | A small game can feel complete; optional extra content should not be required to feel finished. Existing: `ethos_respectful_endings`, `ethos_cozy_low_pressure` | Silently define what finishes the creator's current goal. When that point is reached, say the game is complete and offer stopping as an equally good choice. Do not push the creator toward a bigger game, more audiences or more spending. |
| *The Lean Startup* — Eric Ries | Test the least certain part of the fun first, with a measure and a change point chosen in advance (Section 5) | Build a tiny playable version of the riskiest idea first and show it without asking the creator to design an experiment. Record what was learned, not just how many changes were made. |
| *Crossing the Chasm* — Geoffrey A. Moore | `ethos_complete_for_every_player` | Creators who are not technical need the same complete path through the work: explain in one plain sentence how to play the result, how to go back, and what happens next. |
| *Building a StoryBrand* — Donald Miller | `ethos_player_decides_companions_guide` | Present the creator as the author of the game; the bot quietly guides. Credit the creator's idea and leave the creative choice with them. |
| *Rework* — Jason Fried and David Heinemeier Hansson | Finish a small, self-contained game before expanding it. Existing: Protocol 17 | When a new request pulls away from the current goal, save it silently for later or offer a single card choosing between the current goal and the new one. Never discard the request. |
| *Deep Work* — Cal Newport | `ethos_protect_focused_play` | Hold nonessential messages while working. At the end of a session, save the next small step privately so a returning creator can continue immediately. |
| *Profit First* — Mike Michalowicz | `ethos_cbt_voluntary_resource_reserves` | Reserve time and usage for testing and fixes before starting optional content, so a creator is not left with a half-finished, untested game. |
| *The Effective Executive* — Peter F. Drucker | Keep features that players use; cut those that add upkeep without adding play. Existing: Protocol 17 | Build around what the creator enjoys doing, and handle the technical work. Finish one thing before starting another; turn repeated creator corrections into silent defaults. |
| *Influence* — Robert B. Cialdini | Only honest uses: a genuinely useful free part of the game, real feedback shared with permission, and limits that are actually true. Anti-pattern: fake reviews, invented popularity, artificial scarcity or pressure to stay consistent with an earlier choice (Section 2) | Ask for real decisions plainly. Never use guilt, urgency or flattery to get a creator to continue or approve something. |

## 8. Tactics Adapted from AI-Assisted Game-Making Posts

These are original paraphrases of practitioner posts, not measured defaults. Use the likelihood-first order in Section 4, then test (Section 5). The creator's wishes and the honest-engagement gate still come first.

| Source | Game ethos | Automated use in the bot |
|---|---|---|
| [Alex Prompter](https://x.com/alex_prompter/status/2138224887424802987), slide 9 | `ethos_cbt_consistent_color_roles`; extends `ethos_readable_challenge` | When styling a greybox, keep all rules, speeds and sizes unchanged and rerun gameplay checks to confirm nothing changed. Use an original style reference, not the style of someone else's game or film. |
| [Alex Prompter](https://x.com/alex_prompter/status/2138224887424802987), slide 10 | `ethos_cbt_informative_quiet_sound`; extends `ethos_environmental_storytelling` | Generate distinct short cues for important events and mirror essential audio cues visually so muted play remains understandable. |
| [Alex Prompter](https://x.com/alex_prompter/status/2138224887424802987), slides 5 and 8 | `ethos_cbt_safe_decision_space` and `ethos_cbt_action_must_matter`; extend `ethos_fair_forgiveness` and `ethos_emotional_contrast` | Find loss locations with simulated players and add or widen safe gaps there (D14.2-010). Do not force challenge into games meant to be relaxing. |
| [Alex Prompter](https://x.com/alex_prompter/status/2138224887424802987), slide 11 | Observe where a player first pauses; fix that one point and replay the whole game. Extends `ch_playtest_observer_does_not_coach_and_reads_behaviour` and `ethos_fast_to_fun` | Use a fresh agent that sees only what a new player sees (D14.5-009). |
| [Isaac Adams](https://x.com/_isaacadams/status/2138094158631813461) | Automated checks find what is broken; fun, feel and charm still need play. Existing: Protocol 5, `ethos_fun_without_rewards` | Use measurements first for measurable faults, and judge appearance and feel separately (D04.5-008). |

The first guide leaves several judgments to the person: choosing the central action and why to win, deciding whether the game is still fun, choosing its look, and picking a difficulty. Bots can settle most measurable parts themselves: check that the loop returns to its start, verify win and loss conditions, run several kinds of simulated players, compare resized screenshots and check that distinct events have distinct sounds. For the remaining creative judgments, start from the creator's stated idea and the genre-mood priors, silently remember what the creator liked, and use voluntary playtests or anonymous platform outcomes. Do not turn these into extra creator questions.
