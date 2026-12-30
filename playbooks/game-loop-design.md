# Game Loop Design: The Game-Loop Completeness Gate

> **Order of work: no glitches, then loops, then visuals.** Run this gate after the game passes every glitch self-check ([Stability-Before-Polish Gate](../GAMING_BOT_OPERATING_MANUAL.md#stability-before-polish-gate)) and before finesse or visual polish. A game that runs cleanly but has no loop gets finished and then not replayed. Loop systems come before new content or visual polish.

A **game loop** is the cycle a player repeats: do something, see what happened, get something, choose what comes next, and do it again. Games built quickly with AI often look good in the first minute or two and then lose players, because the repeated cycle was never designed. This playbook makes the bot design that cycle itself, check it with a script, and ask the creator at most one or two simple questions.

## 1. Three nested loops

| Loop | Time scale | Must have | Fails when |
|---|---|---|---|
| **Core loop** | seconds | One main verb that feels good on its own, with immediate feedback (sound, flash, particles, shake, numbers). | The main action feels flat; it is only fun because of the rewards around it. |
| **Session loop** | minutes | A clear start, a clear goal, and a clear end (win, lose, timer or goal reached), with at least one meaningful choice per cycle. | Play drifts with no ending; every cycle plays the same way. |
| **Meta loop** | across sessions | Persistent progress that changes what the player can do next time, not only bigger numbers. | Players finish one session and see no reason to come back. |

Each loop feeds the next: the core verb earns progress inside a session, the end of a session banks progress into the meta loop, and the meta loop unlocks new options for the next session's core verb.

## 2. The loop spec the bot fills in

The bot writes `docs/GAME_LOOP_SPEC.json` (or `.yaml`) silently, from the creator's idea and the genre defaults. The creator never has to fill it in. Fields:

| Field | Meaning |
|---|---|
| `genre` | Generic genre label, e.g. "auto-fire survival roguelite", "farming sim", "obby course". |
| `core_verb.action` | The one thing players do over and over. |
| `core_verb.feedback_events` | Feedback for each use of the verb: hit flash, sound, knockback, particles, popup numbers. |
| `core_verb.fun_without_rewards_minutes` | Result of the reward-free test (section 4). Target: 5 or more. |
| `session.start`, `session.goal`, `session.end_condition` | How a session begins, what the player aims for, and what ends it. |
| `session.choices_per_cycle` | Choices offered each cycle; a meaningful choice has at least two different options that change how play goes. |
| `meta.persisted`, `meta.persistence`, `meta.persisted_keys` | Whether progress survives leaving, where it is saved, and which keys. |
| `meta.changes_future_options` | `true` when saved progress unlocks new options or verbs, not only larger stats. |
| `meta.loss_banks` | What a loss still keeps or earns for next time. |
| `economy.resources` | Each currency or resource with its `faucets` (where it comes from) and `sinks` (where it is spent). |
| `progression.upgrades` | Each upgrade or unlock, with `adds_option_or_verb: true` when it changes decisions or adds a verb. |
| `escalation.new_behaviors`, `escalation.tradeoffs` | How challenge grows through new behaviors and tradeoffs, not only bigger numbers. |
| `feedback` | Whether the game shows what the player did, what they got, and what comes next. |
| `return_hooks` | What invites the player back next session. |

The generated economy config (`docs/ECONOMY_CONFIG.json`, or the data inside the currency config module) uses `currencies`, `faucets` (each with a `currency`), `sinks` (each with a `currency`) and `upgrades`. The checker reads both files and compares them.

Worked examples: [good loop spec](game-loop-examples/good-loop-spec.json) with its [economy config](game-loop-examples/good-economy-config.json), and a [bad loop spec](game-loop-examples/bad-loop-spec.json) with its [economy config](game-loop-examples/bad-economy-config.json).

## 3. Design rules

- **Economy: design sinks first.** List every resource, then every faucet and sink. Every faucet needs a meaningful sink, and every sink needs a faucet that can pay for it. Aim for a mild pinch: sinks a little larger than faucets, so players usually want a bit more than they have. Too many faucets cause inflation; too few starve the player. See `ch_economy_sink_source_tautness`.
- **Progression: vertical plus horizontal.** Vertical upgrades add power; horizontal upgrades add options. At least some upgrades must change decisions or verbs (a new weapon behavior, a new move, a new route). Avoid treadmills where every upgrade is "+10%".
- **No dead resources.** A currency with no sink, or one that nothing produces, is removed or given a purpose.
- **Escalation through behavior.** Later cycles add new enemy behaviors, hazards or tradeoffs, not only more health and damage.
- **One meaningful choice per cycle.** For example, pick one of three level-up options, or choose a safe route or a risky one.
- **Clear feedback.** After each action the player can tell what they did, what they got, and what comes next.
- **Return hooks, and losses that bank something.** Show the next unlock on the results screen. A lost run still keeps meta currency or unlock progress.
- **Loops before content.** Fix a weak loop before adding levels, items or visual polish.

## 3a. Engagement patterns (healthy by design)

Engagement patterns make the loops above more fun to repeat. Use them to add clear feedback, goals, fair rewards, mastery and social play. Genuine fun is what keeps players coming back, so the aim is to **keep the pull, drop the trick**: risky-but-legitimate mechanics such as bank-or-risk, near-miss feedback, surprise rewards, streaks, timers and scarcity in play are welcome, and each is built so it keeps its full pull without manipulating the player. Many players on Roblox are children, so err toward goodness, but not so far that the game loses its tension. The guard at the end is checked by the script, which only warns and always suggests an honest way to build the mechanic.

**Healthy patterns**

| Pattern | Use it well | Watch out for | Node |
|---|---|---|---|
| Risk and reward | Put a risky route beside a safe one that anyone can finish; the risky route pays clearly more, and both risk and prize are visible before the choice. | Paying so much for risk that safe play is pointless, or hiding the danger. | `ch_risk_reward_route_choice` |
| Bank or risk | Keep an unbanked pot that grows with each success; one always-available button banks it; a slip loses only the unbanked pot. | Banking automatically (no decision), or a paid continue that rescues the pot. Honest version: let the player earn a continue through play, or offer a fresh run with a small head start, so the bet keeps its stakes. | `ch_press_your_luck_banking` |
| Combo meter | A short timer (about 2 s) refills on each success and raises a multiplier; louder feedback as the combo grows; reward variety. | One repeated move keeping the combo alive forever. A combo is in-session skill feedback, not a daily streak. | `ch_combo_meter_momentum_feedback` |
| Perfect timing | Normal timing still gives a good result; a small perfect window (about 80-120 ms, then playtest) gives a bigger one with a flash, sound and visible bonus. | Hiding the timing cue. | `ch_parry_iframe_windows` |
| Pick one of a few | Offer about three upgrades, keep one, pause the action, and prefer options that change how play goes. | One option that is always best. | `ch_loop_session_without_end_or_choice` |
| Synergy | Tag upgrades and let some react to other tags; let a few combinations multiply. | Balancing until nothing is ever exciting. | `ch_upgrade_synergy_multiplicative` |
| Counters | Give each strong option a clear weakness, make counters readable by shape and colour, and mix types. | Counters so strong the fight is decided before it starts. | `ch_counter_triangle_dominant_strategy` |
| One resource, two uses | One earned pool pays for two needs, such as healing and a special attack, and refills through active play. | Refilling it for free over time, which rewards hiding and waiting. | `ch_shared_resource_competing_uses` |
| Power spike | Build pressure, then let the player be briefly unstoppable (about 10 s), and warn before it ends. | Handing it out so often that strong becomes normal. | `ch_power_spike_contrast` |
| Comeback help | Give trailing players a chance, not a win, and fade the help as they catch up. | Secretly slowing the leader. | `ch_rubber_banding_noticeable` |
| Closing space | In multiplayer matches, start wide, shrink the safe area in announced steps, and end in a small space. | Closing so fast that players die to the zone instead of each other. | `ch_shrinking_zone_match_pacing` |
| Honest near miss | On the loss screen, show how far the player got, their best attempt and the goal, with retry right below. | Faking a near miss; players notice and stop trusting the game. Honest version: show the real gap to the goal, which is often close enough on its own to invite one more try. | `ch_honest_near_miss_loss_feedback` |
| Instant retry | Return control in under a second, restart near the hard part, and reset state cleanly. | A long death animation nobody can skip. | `ch_instant_retry_after_failure` |
| Earned surprise reward | Earned rewards always give something; the big one is rare (about 1 in 20) and guaranteed after a set number (about 30). | Hiding what a paid random reward can give. Honest version: keep earned surprise rewards free and exciting; if a random reward is sold, show every outcome and its odds and respect `PolicyService`, or sell the direct item. | `ch_earned_variable_reward_pity` |
| Skill that looks like luck | Make the outcome look chancy at first, but drive it with consistent, learnable physics and inputs (grip or power, angle, release timing) with tight timing windows and readable feedback, so mastery shows over time. Prefer this over pure RNG when a game wants that thrill; it is the honest alternative to paid randomness. | The outcome really is random, or a failed try does not show why it failed. Self-check: the same input gives the same result (deterministic simulation, seeded if any noise), the success rate rises with practice in playtests, and feedback shows why a try failed. | `ch_skill_disguised_as_chance_mastery` |
| Race your ghost | Replay the player's own best run as a see-through, non-colliding ghost and show the live gap. | Offering only the world record, which most players never reach. | `ch_ghost_replay_personal_best` |
| Hidden shortcut | Leave a small clue, make using it take skill, and make it save real time. | Hiding it so well nobody finds it. | `ch_metroidvania_backtracking_connections` |
| Tension and release | Follow intense moments with quiet ones, and make each peak a little higher than the last. | Constant action, which turns into noise. | `ch_pacing_director` |
| Tools that open the world | Show a place the player cannot reach yet, later give a movement tool that opens it, and lead them back. | A tool that opens one door and is never used again. | `ch_metroidvania_ability_gating_optional_powerups` |
| Systems that collide | Write a few global rules between elements and apply them everywhere, so players invent solutions. | Blocking every clever solution so only the intended one works. | `ch_systemic_rules_emergent_play` |

**Keep the pull, drop the trick**

Healthy engagement comes from clear feedback, juice, goals, fair variable rewards, mastery and social play. Most legitimate mechanics can be built in a manipulative form, so the fix is the honest version, not dropping the mechanic. Each line keeps the pull:

| Risky pattern | The trick to drop | Honest version that keeps the pull |
|---|---|---|
| Bank or risk | A paid continue, revive or insurance that rescues a lost pot. | Keep the pot, the tension and the real loss of the unbanked pot; offer an earned continue or a fresh run instead of a paid rescue. |
| Near-miss feedback | Showing a loss as closer than it really was. | Show the true progress, best attempt and goal; a real close call is a strong reason to retry. |
| Surprise or variable rewards | Paid random rewards with hidden outcomes or odds. | Keep earned surprise rewards with a pity guarantee; if random rewards are sold, show every outcome and its odds and respect `PolicyService`, or sell the direct item. |
| Streaks | Taking away saved progress or earned rewards after a missed day. | Keep the streak and its growing reward, add a grace day, freeze or repair, and never remove what the player earned. |
| Timers | A countdown or urgency wording on a purchase offer. | Keep timers inside play, where they create tension (combos, races, shrinking zones); show offers calmly with what they contain and any real end date. |
| Scarcity | Fake limited stock or fake "only today" claims on offers. | Keep scarcity inside play, such as rare drops or limited in-game resources; if an offer really is limited, show the true amount. |
| Comeback help | Secretly changing outcomes. | Give trailing players a visible chance, not a win, and fade the help as they catch up. |

GL15 to GL17 are warnings, not blocks, and each warning names the honest way to build the mechanic.
- **Roblox rules:** paid randomized virtual items, including items bought with currency bought with Robux, must show all possible outcomes and their numerical odds before purchase, and players restricted by `PolicyService` must get an allowed alternative ([paid random items policy](https://create.roblox.com/docs/production/monetization/paid-random-items)). Roblox advises avoiding pushy or urgent messages when interacting with minors ([promoting items to younger audiences](https://en.help.roblox.com/hc/en-us/articles/47965190783892-Promoting-Items-to-Younger-Audiences)). The [Community Standards](https://about.roblox.com/community-standards) also require that every paid random outcome gives some benefit.

Optional `engagement` block in the loop spec, read by the checker:

```json
"engagement": {
  "streaks": [{ "id": "daily_login", "on_miss": "keep", "miss_protection": "grace_day" }],
  "random_rewards": [{ "id": "chest", "paid": false }],
  "purchase_offers": [{ "id": "starter_pack", "message": "See what is inside" }]
}
```

## 4. The reward-free test

Turn off rewards (currency, drops, unlocks) in a test build and play the core verb alone for 5 minutes. If it stops being fun, improve the verb and its feedback before tuning rewards. Record the result in `core_verb.fun_without_rewards_minutes`.

## 5. Creator-facing cards (at most two)

The bot designs the loops itself. It asks only when the creator's idea leaves the core verb or the long-term goal open, and never more than two cards. Use everyday words, and keep the usual escape hatches from the getting-started skill.

**Card 1: the core verb**
> **"What's the fun thing players do over and over?"**
> - Move and dodge while attacks fire by themselves
> - Plant, grow and collect things
> - Jump and climb through obstacle courses
> - Build and upgrade your own place
> - You pick for me

(Swap the four suggestions for ones that fit the creator's idea and platform.)

**Card 2: the meta loop, only if still needed**
> **"What should players look forward to next time they play?"**
> - Unlock new ways to play
> - Grow their place or collection
> - Try harder challenges
> - You pick for me

After the gate passes, tell the creator in one short sentence, for example: *"Your game now has a reason to keep playing and a reason to come back tomorrow!"* Never paste the spec, the check output or rule numbers into chat.

## 6. Roblox data structures

**leaderstats is a display, not a save.** A `leaderstats` folder shows values on the player list and resets when the player leaves. Meta progress must live in a saved profile.

**Saved profile (DataStore, preferably through a session-locking profile library).** Extend the profile template from [LUAU_ARCHITECTURE_AND_PATTERNS §3](../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#3-profilestore--marketplaceserviceprocessreceipt-double-entry-economy-ledger):

```luau
--!strict
-- Part of the saved profile template (meta loop state)
export type MetaState = {
	MetaCoins: number,
	UnlockedWeapons: { [string]: boolean },
	UnlockedArenas: { [string]: boolean },
	UpgradeLevels: { [string]: number },
	RunsPlayed: number,
	BestRunSeconds: number,
}

local PROFILE_TEMPLATE_META: MetaState = {
	MetaCoins = 0,
	UnlockedWeapons = { starter = true },
	UnlockedArenas = { meadow = true },
	UpgradeLevels = {},
	RunsPlayed = 0,
	BestRunSeconds = 0,
}
```

Keep run-only values (run XP, current level, temporary picks) out of the profile. When a run ends, bank its meta rewards into the profile first, then clear the run state (`fm_run_reset_clears_persistent_meta_progress`). Only write while the profile session is active (`fm_profilestore_write_after_session_end`), and never save default data after a failed load (`fm_roblox_failed_load_default_overwrite`). Mirror saved currencies into `leaderstats` for display only.

**Currency config module (shared, read by server and client):**

```luau
--!strict
-- src/shared/EconomyConfig.luau
export type Currency = { id: string, scope: "run" | "profile", persisted: boolean }
export type Flow = { id: string, currency: string, amount: number? , cost: number? }

local EconomyConfig = {
	currencies = {
		{ id = "run_xp", scope = "run", persisted = false },
		{ id = "meta_coins", scope = "profile", persisted = true },
	} :: { Currency },
	faucets = {
		{ id = "enemy_defeat", currency = "run_xp", amount = 1 },
		{ id = "run_end_payout", currency = "meta_coins", amount = 10 },
	} :: { Flow },
	sinks = {
		{ id = "level_up_pick", currency = "run_xp", cost = 10 },
		{ id = "weapon_unlock", currency = "meta_coins", cost = 120 },
	} :: { Flow },
}

return EconomyConfig
```

**Upgrade and unlock table:**

```luau
--!strict
-- src/shared/UpgradeTable.luau
export type Upgrade = {
	id: string,
	currency: string,
	cost: number,
	kind: "vertical" | "horizontal",
	adds_option_or_verb: boolean, -- true when it changes decisions or adds a new action
	unlocks: string?,
}

local UpgradeTable: { Upgrade } = {
	{ id = "damage_up", currency = "meta_coins", cost = 40, kind = "vertical", adds_option_or_verb = false },
	{ id = "orbiting_weapon", currency = "meta_coins", cost = 120, kind = "horizontal", adds_option_or_verb = true, unlocks = "orbit" },
	{ id = "dash_unlock", currency = "meta_coins", cost = 200, kind = "horizontal", adds_option_or_verb = true, unlocks = "dash" },
}

return UpgradeTable
```

All currency changes are server-authoritative and use whole numbers (Protocol 3). Export the config tables to `docs/ECONOMY_CONFIG.json` (or keep a JSON copy beside them) so the checker can read them.

## 7. Automated self-check

```bash
python3 scripts/check_game_loop.py docs/GAME_LOOP_SPEC.json docs/ECONOMY_CONFIG.json
python3 scripts/check_game_loop.py --self-test
```

| Rule | Severity | Flags |
|---|---|---|
| GL01 | error | A currency or resource with no sink (dead resource). |
| GL02 | error | A sink that spends a currency nothing produces, or a sink that names no currency. |
| GL03 | error | No upgrades, or every upgrade only scales numbers (none sets `adds_option_or_verb: true`). |
| GL04 | error | No persisted meta state: not persisted, saved only in leaderstats or memory, or no persisted keys. |
| GL05 | error | No session end condition. |
| GL06 | error | No meaningful choice per cycle (needs at least two different options). |
| GL07 | error | The core verb has no feedback events. |
| GL08 | warning | Escalation by number inflation only (no new behaviors or tradeoffs). |
| GL09 | warning | No return hook, or a loss banks nothing. |
| GL10 | warning | Meta progress is saved but never changes future options. |
| GL11 | warning | A faucet that lists no sink that spends it. |
| GL12 | warning | The session loop has no clear start or goal. |
| GL13 | warning | A currency appears in the loop spec but not the economy config, or the reverse. |
| GL14 | warning | The reward-free test is missing or under 5 minutes. |
| GL15 | warning | Ethical engagement: a missed streak takes away saved progress or earned rewards, or a streak is a return hook with no miss protection. The warning suggests a grace day, freeze or repair, and keeping earned progress. |
| GL16 | warning | Ethical engagement: a paid random reward without `odds_disclosed: true`, or without `respects_policy_service: true`. The warning suggests showing every outcome and its odds and respecting `PolicyService`, or selling the direct item. |
| GL17 | warning | Ethical engagement: a purchase offer with a countdown or urgency timer, urgency wording, or fake limited stock. The warning suggests removing the countdown from offers while keeping in-play timers, and showing real stock or dropping the claim. |

Exit code 0 means no errors, 1 means at least one error (or a warning with `--strict`), and 2 means the input could not be read. `--self-test` checks that the good example is clean, the bad example trips GL01 to GL07, and each single planted fault trips only its own rule, each ethical engagement fault trips only GL15, GL16 or GL17, and a healthy engagement spec stays clean; `scripts/verify_repo.py` runs it. A passing check proves the loop is *specified*; the greybox playtest still proves it is *fun*.

When a separate agent verifies the game loop, have it follow [Blinded Independent Verification (Protocol 27)](blind-independent-verification.md): for example, play a full session and recompute the currency changes without seeing the builder's result, then compare both views.
Ethos fit by genre and mood: after the loop passes, choose ethos principles likelihood-first with `python3 scripts/genre_mood_priors.py pick --genre <genre> --mood <mood>` ([Game Ethos](../textbook/GAME_ETHOS.md)); post-release anonymous outcomes are described in [Outcome Feedback](../textbook/OUTCOME_FEEDBACK.md).

Platform rules (Protocol 26): at project start and before publishing or updating, read the live rules of each target platform ([platform rules précis](../textbook/platform-rules/README.md) is a guide only) and have an independent compliance-checker agent complete the [compliance report](../textbook/platform-rules/COMPLIANCE_REPORT_TEMPLATE.md). That checker is blinded and uses an alternate route ([Blinded Independent Verification (Protocol 27)](blind-independent-verification.md)).

## 8. Where it sits in the lifecycle

1. **Stage 1 (Concept, Core Loop & GDD):** draft the loop spec with the GDD.
2. **Stage 3 (Greybox):** build the core verb and one full session in greybox.
3. **Glitch self-checks pass** (Stability-Before-Polish Gate).
4. **Game-loop gate:** fill or update the spec and economy config, run `check_game_loop.py`, fix every error, and run the reward-free test.
5. **Finesse and visual polish**, then rerun both the glitch checks and the loop check after each pass.

## 9. Phase 2 and 3 note (PC, mobile, VR)

The same spec and checker apply on every engine. Only storage and feedback change:

- **PC and Steam Deck:** save meta state to a local save file written atomically, with cloud saves as a copy (`ch_atomic_save_write_recovery`).
- **Mobile:** sessions are shorter, so keep the session loop short and make return hooks gentle; browser builds should not rely only on browser storage that can be evicted.
- **VR:** feedback must stay comfortable (avoid strong camera shake); use controller haptics and spatial sound for core-verb feedback.

## References

- Idea source: https://x.com/jasteinerman/status/2137911043787468819 (paraphrased; wording here is original)
- Economy sources and sinks: https://lostgarden.com/2021/12/12/value-chains/
- Core loops and progression: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/game-design/core-loops.md
- Engagement patterns source (paraphrased): https://x.com/gognaa/status/2137959034422776174
