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

**Consider but test (kept under trust-but-verify, never dropped for lacking proof):**

| ID | Idea | Test that would prove or refute it | Prior (p0 / n0) |
|---|---|---|---|
| `restored_cbt_first_person_head_bob_feel` | Subtle first-person head-bob for walking feel, always with an off toggle | Blind playtest of on vs off: comfort rating and motion-sickness reports | 0.42 / 1.5 |
| `restored_cbt_enemy_first_shot_miss_forgiveness` | Newly aggroed or off-screen enemies telegraph and miss their first shot | Compare deaths-before-reaction and perceived fairness in shooter/action playtests | 0.42 / 1.5 |
| `ethos_cbt_outcome_weighting` | Weighting anonymous outcome metrics into Protocol 22 scores (see OUTCOME_FEEDBACK.md §6) | Check that outcome-informed choices beat prior-only choices on later games of the same genre and mood | 0.42 / 1.5 |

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
