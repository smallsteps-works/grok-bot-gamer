# D03 — Genre Design & Smart Defaults

> **Scope:** Giving every game player-expected Roblox/indie conventions out of the box so low-bandwidth creators only need to bring their 1–2 unique creative ideas.

## 1. Subdomains
- **7 Core Genre Playbooks:** round-based/party, lane runners/racers, obbies, tycoons, simulators, tower defense, social/RP, plus FPS/action and mixed-genre rules.
- **Lobby & Match Flow:** dismiss welcome card → roam lobby → glowing floor **Play Zone / queue pad** with countdown (never yank players immediately).
- **Role-Decomposed Genre Stack:** pick **one vetted commercial-safe piece per role** (engine control, assets, gameplay systems, AI brains, world, sky, VFX, SFX, and **tester**).

## 2. Smart Defaults (Silent)
- **Lane runners / track racers:** lock character facing forward down the track (~5° yaw lean on lane change); keep 360° free-roam in lobbies.
- **Obbies:** generous coyote time, instant checkpoint feedback, zero progress-wiping traps.
- **Mixed genres:** pick one primary genre's camera and HUD; borrow only mechanics from the secondary genre.
- **Question Genre Cargo Cults (Protocol 16):** genre conventions are player expectations, not laws. Keep a convention only if it helps this game's players; drop copied systems (extra currencies, battle passes, daily-reward mazes) that add friction without fun.
- For platformers, start with about 100 ms coyote time and about 120 ms jump buffering (`ch_platformer_forgiveness`).

## 3. Verified AI / Superintelligence Integrations
- **Automatic Genre Classification & Kit Retrieval:** map the creator's plain-English pitch to the matching genre UX playbook and vetted starter kit.
- **Role-Decomposed Stack Assembly:** assemble a complete MIT/CC0 stack (e.g., Godot FPS: `godot-mcp` + `Godot-simple-FPS-weapon-system` + `LimboAI` + `Terrain3D` + `Sky3D` + `maneki-vfx` + `jsfxr` + `GUT`).
- **Racing roads and story games (§6.16):** for racing or driving games in Godot, the MIT Godot Road Generator builds editable roads and lane traffic on top of a racing starter kit. For visual novels, Dialogic 2 (MIT) stays the Godot default; Ren'Py (MIT with LGPL portions) is an optional dedicated story engine ([CROSS_ENGINE §6.16](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#616-godot-road-generator-protonscatter-gdevelop-a-frame-and-renpy-plus-webcam-steering-and-push--kill--leave-alone-notes-vetted-december-28-2026)).

## 4. Failure Modes & Trade-Offs
- **Reuse vs. Originality:** reuse vetted mechanics and CC0 kits for the 80% expected baseline, then customize the creator's 1–2 signature twists.
- **Multi-repo integration drift:** combining repos lowers the floor, but quality is won in integration (frame budget, feel, unified lighting mood).

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` node in `ontology.json`.

### Jumps that feel unfair: coyote time, buffering and corner correction (`ch_platformer_forgiveness`)
- **Symptom:** Players swear they pressed jump in time, bonk on ledges, or miss a wall jump by a pixel.
- **Fix:** Add small grace windows and spatial nudges in real units and milliseconds, then scale them to your resolution.
- **Concrete settings & micro-insights:**
  - Celeste (320x180 world): coyote JumpGraceTime 0.1 s; UpwardCornerCorrection 4 px; DashCornerCorrection 4 px.
  - Celeste holds upward jump speed for up to 0.2 s while held (VarJumpTime) and halves gravity near the apex when holding, below 40 px/s vertical speed (Gravity 900, JumpSpeed -105, MaxRun 90).
  - Celeste WallJumpCheckDist is 3 in code; the designer described wall jumps about 2 px off a wall, a quarter of an 8 px tile.
  - Celeste caps moving-platform momentum (LiftXCap 250, LiftYCap -130) and stores it a few frames after the platform stops.
  - Celeste converts an upward climb jump into a wall jump and refunds stamina if the player presses away shortly after.
  - Starting points: coyote about 100 ms, jump buffer about 120 ms. game-feel-lab keeps 45% of upward speed on release.
  - One scripted demo of 200 identical jump presses reported falls dropping from 41 to 4 with 100 ms coyote time and a 100 ms jump buffer.
- **Trade-off:** Forgiveness makes controls feel fair, but too much makes movement mushy or undermines precision challenges. Celeste's source is for study only; reimplement the ideas.
- **Options:** `res_game_feel_lab`
- **Sources:** [1](https://www.maddymakesgames.com/articles/celeste_and_forgiveness/index.html) [2](https://github.com/matsulabo-dev/game-feel-lab) [3](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs)

### Match-3 input and board generation (`ch_match3_board_feel`)
- **Symptom:** Swaps feel fiddly, the opening board clears itself, or the board has no moves.
- **Fix:** Use a swipe threshold relative to cell size, lock input during resolution, animate invalid swaps back, generate boards without initial matches and reshuffle dead boards.
- **Concrete settings & micro-insights:**
  - Kenney Match-3 kit: swipe threshold 32 px on a 68 px cell (about half a cell), 0.3 s swap.
  - Invalid swaps revert with a pitch 2 sound; successive combo clears raise pitch by 0.1.
  - The kit's simple random fill has no guard, so add an initial no-match fill and a no-valid-move reshuffle before shipping.
- **Trade-off:** Longer lockouts read clearly but frustrate fast players; allow queued or parallel moves in advanced designs.
- **Options:** `res_kenney_match3_kit`
- **Sources:** [1](https://github.com/KenneyNL/Starter-Kit-Match-3)

### Auto-battler / survivors-like loop structure (`ch_survivors_loop_pacing`)
- **Symptom:** A survivors-like stalls in the middle of a run or scaling spirals out of control.
- **Fix:** Nest four loops on separate clocks and cap multiplicative stats.
- **Concrete settings & micro-insights:**
  - Vampire Survivors: micro loop of a few seconds, meso level-up loop of about 30–120 s, macro loop of one run, meta loop of gold and unlocks.
  - Weapons fire on their own cooldowns (Whip 1.35 s, Knife 1.0 s base), and cooldown reduction floors at 10% of base.
  - Armor is flat reduction floored so a hit still deals at least 1.
- **Trade-off:** Auto-fire lowers input burden but shifts all agency onto movement and build choices.
- **Sources:** [1](https://teemo.dev/game-design/vampire-survivors/systems/core-gameplay-loops/)

### Structuring turn-based RPG combat (`ch_turn_based_combat`)
- **Symptom:** Combat turns, targeting and effects tangle into one script.
- **Fix:** Separate a selection phase from an execution phase sorted by speed, model actions as data resources, and communicate through event buses.
- **Concrete settings & micro-insights:**
  - Godot Open RPG uses BattlerAction resources with SELF, SINGLE and ALL targeting.
  - Restore the previous music after combat.
- **Trade-off:** Data-driven actions scale to many skills but add indirection for a tiny game.
- **Options:** `res_godot_open_rpg`
- **Sources:** [1](https://github.com/gdquest-demos/godot-open-rpg)

### Audited Resources

| Resource | Repo & Commit Audited | License | Protocol 20 Verdict | Best Fit & Trade-Offs |
| --- | --- | --- | --- | --- |
| **game-feel-lab** | [`matsulabo-dev/game-feel-lab`](https://github.com/matsulabo-dev/game-feel-lab) (`74ae865`, 2026-12-14) | **MIT** | Clean | Teaching and tuning feel effects; values are hypotheses to retune per game. |
| **Starter Kit Match-3** | [`KenneyNL/Starter-Kit-Match-3`](https://github.com/KenneyNL/Starter-Kit-Match-3) (`4ddb3d2`, 2026-08-22) | **MIT (code); CC0 (assets)** | Clean | Fast prototype for a puzzle loop; add no-initial-match generation and reshuffles. |
| **Godot Open RPG** | [`gdquest-demos/godot-open-rpg`](https://github.com/gdquest-demos/godot-open-rpg) (`d59f2f7`, 2026-10-13) | **MIT (code); demo assets licensed separately** | Caveated: vendored dialogic has no top-level license file and an editor update check; one derived sprite credit cites a source that is normally CC-BY; reuse code and replace assets | Learning turn-based architecture; large to fork wholesale. |

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_genre_defaults`, `qr_genre_stack` (Trigger A; verified at Trigger B).
- **Detailed References:** [GENRE_UX_CONVENTIONS.md](../../engines/roblox/GENRE_UX_CONVENTIONS.md) · [GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md)
- **Challenge Nodes:** `ch_platformer_forgiveness`, `ch_match3_board_feel`, `ch_survivors_loop_pacing`, `ch_turn_based_combat` (look up with `scripts/qr.py --id` or `--neighbors`).
