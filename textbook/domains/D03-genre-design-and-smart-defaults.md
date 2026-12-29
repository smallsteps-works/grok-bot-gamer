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

### Wave 4 challenge nodes (33)

Merged from the Wave 4 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Variable jump height: release cut, hold window, and double-cut bugs (`ch_variable_jump_release_cut`)
- **Symptom:** Tapping jump and holding jump produce the same arc, or releasing early makes the character stop dead in the air.
- **Fix:** Pick one release model and keep it. Celeste-style: hold the launch speed while the button stays down for up to a fixed window. Velocity cut: multiply remaining upward speed once on release. Gravity scaling: raise gravity while rising with the button released.
- **Concrete settings & micro-insights:**
  - Celeste holds the take-off speed while jump is held for up to VarJumpTime 0.2 s (12 ticks at 60 Hz), with JumpSpeed -105 px/s and Gravity 900 px/s^2; releasing ends the hold (varJumpTimer = 0) and gravity takes over. Unlike halving speed on release, height then varies smoothly with hold length.
  - Phaser tutorial velocity cut: gravity 1250 px/s^2, launch -735 px/s, full-hold jump rises about 216 px in 588 ms. A 95 ms tap releases at about -616 px/s, multiplied by 0.42 gives -259 px/s, and the short hop tops out after about 207 ms.
  - Phaser cut tuning: 0.30-0.38 gives razor-tight micro-hops, 0.55-0.65 a gentler tap/hold contrast. Only cut while rising faster than -180 px/s; raise toward -100 for late-release control, lower to -250 for smoother apex rounding. Never cut when velocity.y > 0 or releasing mid-fall acts like a parachute.
  - Phaser double-cut guard: clear the isHolding flag as soon as the cut fires so releasing a second key or mouse button cannot multiply by 0.42 twice. With mixed keyboard and pointer input, let one poll of 'no jump input held' own the release.
  - Softer alternative: while rising and released, raise gravity from 1250 to 2600-3200 px/s^2 and restore it once falling. gamecodex suggests reusing the fall multiplier (typically 1.5-2.5) for the early-release cut.
  - Ceiling hits: Celeste cancels the variable-jump hold on a ceiling bonk unless the timer is still within CeilingVarJumpGrace 0.05 s of its start.
- **Trade-off:** Velocity cutting feels crisp but adds a visible kink; gravity scaling is rounder but less immediate. A very short hold window makes the high jump feel random.
- **Sources:** [1](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs) [2](https://phaser.io/tutorials/game-mechanics/variable-jump-height) [3](https://raw.githubusercontent.com/kumi0708/2d-platformer-jump-lab/main/README.md) [4](https://unpkg.com/gamecodex@2.0.1/docs/core/concepts/character-controller-theory.md) [5](https://platformeratlas.dev/mechanics/variable-jump)
- **Linked challenges:** `pairs_with` `ch_platformer_forgiveness`: Coyote time and buffering decide whether a jump starts; the release model decides how high it goes.; `pairs_with` `ch_apex_hang_gravity`: Apex hang shapes the top of the same arc.; `pairs_with` `ch_fixed_timestep_input`: Hold windows counted in ticks need presses latched between ticks.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### Apex hang and asymmetric fall gravity (`ch_apex_hang_gravity`)
- **Symptom:** The jump arc is a symmetric parabola: the descent feels slow, and the player has no moment at the top to line up a landing.
- **Fix:** Multiply gravity while falling, and while |vertical speed| is below an apex threshold and jump is held, reduce gravity.
- **Concrete settings & micro-insights:**
  - Celeste: gravity is halved (mult 0.5) when |Speed.Y| < HalfGravThreshold 40 px/s and jump is held (or AutoJump); Gravity is 900 px/s^2.
  - Jump lab reimplementation of Celeste values: apex hang stretches time near the top from 4 ticks to 8 ticks (about 67 ms to 133 ms at 60 Hz).
  - Jump lab: falling uses 2x gravity and raises max fall speed from 160 to 320 px/s, so the descent is snappier than the rise.
  - gamecodex suggests an apex gravity multiplier of typically 0.4-0.7 and a fall multiplier of typically 1.5-2.5.
  - Count the window in fixed ticks, not render frames: the jump lab runs physics at 1/60 s regardless of 60 or 144 Hz display.
- **Trade-off:** More hang time helps precision but slows the pace; heavier falling gravity feels responsive but shortens air control.
- **Sources:** [1](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs) [2](https://raw.githubusercontent.com/kumi0708/2d-platformer-jump-lab/main/README.md) [3](https://unpkg.com/gamecodex@2.0.1/docs/core/concepts/character-controller-theory.md)
- **Linked challenges:** `pairs_with` `ch_variable_jump_release_cut`: Both are gravity-curve modifiers on one jump.; `pairs_with` `ch_2d_camera_vertical_jump_stability`: Hang time changes how long the camera sees the apex.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.66.

### Wall jump snaps back: missing input lockout, slide cap and wall proximity (`ch_wall_jump_input_lockout`)
- **Symptom:** The player wall jumps while holding toward the wall and immediately sticks back to it; wall slides drop too fast to react.
- **Fix:** After a wall kick, ignore horizontal input for a short lock timer; clamp downward speed while sliding; accept wall jumps slightly away from the wall; give floor jumps priority in corners.
- **Concrete settings & micro-insights:**
  - Phaser tutorial: wallLockMs 160 ms after each kick. Kick is 390 px/s horizontal, so about 62 px (390 x 0.16) of clean push-off before air steering (+/-260 px/s) returns. 100-130 ms suits tighter single-wall climbs, 160-200 ms deliberate wall-to-wall rebounds.
  - Phaser: wall-slide cap 90 px/s downward; 50-70 px/s feels like sticky grip, 140-180 px/s slippery. Only clamp when falling faster than the cap so upward momentum brushing a wall is untouched.
  - Phaser: 6 px wall-proximity forgiveness acts like horizontal coyote time. Kick (-510 px/s vertical) with 1050 px/s^2 gravity gives about 124 px climb per bounce. Keep the horizontal kick faster than run speed (390 vs 260).
  - Phaser: check floor first so standing in a bottom corner next to a wall does a normal vertical jump (-520 px/s). Do not gate wall jumps on wallLockMs, or narrow shafts become sticky; shafts narrower than about 62 px still bounce fine.
  - Celeste values: WallJumpForceTime 0.16 s of forced horizontal movement, WallJumpCheckDist 3 px, WallSlideStartMax 20 px/s slide cap that lerps toward MaxFall 160 over WallSlideTime 1.2 s. Jump lab: wall kick 130 px/s away and 0.16 s (10 ticks) ignoring left/right input.
- **Trade-off:** Longer lockouts make rebounds reliable but reduce mid-air correction; slower slides give thinking time but feel sluggish.
- **Sources:** [1](https://phaser.io/tutorials/game-mechanics/wall-jump-wall-slide) [2](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs) [3](https://raw.githubusercontent.com/kumi0708/2d-platformer-jump-lab/main/README.md)
- **Linked challenges:** `pairs_with` `ch_platformer_forgiveness`: Wall-jump distance forgiveness is part of the platformer forgiveness set.; `pairs_with` `ch_combat_input_buffer_windows`: Both rely on short timed input windows.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.86, novelty 0.7.

### One-way platforms: fall-through at speed, jitter on descending platforms, drop-through (`ch_one_way_platform_margin_drop`)
- **Symptom:** A fast fall passes through a one-way platform; landing on a platform moving down makes is_on_floor flicker every frame.
- **Fix:** Make the one-way collision shape and margin thick enough for the per-tick travel distance, cap fall speed, and for drop-through disable the platform or its collision mask briefly.
- **Concrete settings & micro-insights:**
  - Godot forum (Godot 4.2): landing on a one-way AnimatableBody2D while it moved downward made is_on_floor flip true/false every frame. Raising the platform's One Way Collision Margin from the default 1 px to 5 px fixed it for a high-speed platform.
  - Bugnet: at 800 px/s and 60 Hz the character moves 13.3 px per tick, so a one-way platform with a 2 px margin can be skipped; once below, the one-way rule never pushes it back up. Suggested: floor_snap_length 4-8 px (default 1), cap fall speed (example 600 px/s = 10 px per tick), platform shape at least 4-8 px tall.
  - Bugnet drop-through example disables the platform CollisionShape2D for 0.2 s and nudges the player down 1 px. Disabling the shape affects every character on that platform, so prefer per-character collision exceptions or mask bits in multiplayer.
  - Godot forum: a larger one-way margin gives more leeway but can cause unintended side collisions at shallow angles; a flat, zero-height collision line avoids side hits.
  - Rapier2D issue: with a 1 px margin, Godot let a CharacterBody2D pass after a 1 px drop but Rapier needed about 3 px, so drop-through distances tuned on one physics backend may fail on the other.
- **Trade-off:** Bigger margins and snap lengths prevent tunneling but increase side-collision and sticky-floor risk.
- **Sources:** [1](https://forum.godotengine.org/t/how-to-make-moving-platforms-with-one-way-collision/69883) [2](https://bugnet.io/blog/fix-godot-characterbody2d-one-way-collision-falling-through) [3](https://forum.godotengine.org/t/how-do-i-stop-colliding-with-one-way-collisions-from-the-side/101791) [4](http://www.gitmemories.com/appsinacup/godot-rapier-2d/issues/335)
- **Linked challenges:** `pairs_with` `ch_character_on_descending_platform_jitter`: Descending platforms cause related floor-contact flicker.; `pairs_with` `ch_ccd_thin_wall_tunneling`: Fast motion skipping a thin shape is the same tunneling mechanism.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.68.

### One-way platforms block from the side (`ch_one_way_platform_side_collision`)
- **Symptom:** The player jumps next to a one-way platform and collides with its edge instead of passing through.
- **Fix:** Use a flat collision line for the platform, keep margins modest, keep the player shape unrotated, and check whether tile collisions are separate boxes with seams.
- **Concrete settings & micro-insights:**
  - Godot forum (4.3): side collisions happened at close to flat approach angles; one reply flattened the tile collision shape to zero vertical height, and noted a larger margin can cause unintended collisions at shallow angles.
  - Same thread: a RigidBody moving very fast clipped through the top of one tile's square collider and hit the side of the next tile's separate collider; later Godot versions merge connected tile collisions, which reduces seams.
  - A mask-bit workaround enabled the fall-through floor layer only when downward speed was at least 70 or the player was already on the floor, but another user reported side collisions remained.
- **Trade-off:** Zero-height shapes avoid side hits but are easier to tunnel through at speed.
- **Sources:** [1](https://forum.godotengine.org/t/how-do-i-stop-colliding-with-one-way-collisions-from-the-side/101791)
- **Linked challenges:** `pairs_with` `ch_one_way_platform_margin_drop`: Margin tuning trades tunneling against side collisions.; `pairs_with` `ch_mesh_internal_edge_ghosts`: Collider seams between adjacent shapes cause phantom hits.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.64.

### Pixel-perfect movement and camera: subpixel remainders and shimmer (`ch_pixel_perfect_subpixel_motion`)
- **Symptom:** Slow movement looks steppy, jump heights change when using integer movement, or the camera jitters and pixels change size while scrolling.
- **Fix:** Accumulate fractional motion in a remainder, apply only whole-pixel steps to the integer position, and render sprites and camera snapped while the simulation stays precise.
- **Concrete settings & micro-insights:**
  - GameMaker forum: integer-only movement needs a stored speed remainder; a buggy remainder made gravity 0.25 produce slightly lower acceleration and jump heights than built-in hspeed/vspeed.
  - Same thread: keep collisions precise and draw instances at rounded x/y, which avoids a staircase shimmer because there is no half pixel on screen.
  - Moonflower Games (Godot): snapping the camera to the pixel grid causes jitter for springy cameras. Render into a SubViewport 1 px larger on each side (2 px total), set canvas_transform origin to the rounded camera position, and offset the container by the fractional remainder for smooth sub-pixel camera motion.
  - Same article: shimmer also comes from non-integer window scaling, which makes pixels different sizes; a shader that snaps to texel edges with a narrow bilinear band keeps pixels uniform.
- **Trade-off:** Smooth sub-pixel cameras need an oversized viewport and shader work; snapped cameras are simpler but jitter when damped.
- **Sources:** [1](https://forum.gamemaker.io/index.php?threads/subpixel-movement.13087/) [2](https://apples.moonflowergames.com/articles/pixel-art-smooth-camera-anti-aliasing/)
- **Linked challenges:** `pairs_with` `ch_godot_texture_import_pixel_art`: Pixel-art import settings decide whether snapping stays crisp.; `pairs_with` `ch_camera_follow_interpolated_target`: Camera smoothing interacts with pixel snapping.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.66.

### Obby checkpoints: stage skipping, respawn point and saved progress (`ch_obby_checkpoint_stage_order`)
- **Symptom:** Players touch a later checkpoint and jump ahead, respawn at the start or wrong stage, or saved stages disappear.
- **Fix:** Keep Stage on the server, increment only when the touched checkpoint equals current + 1, let one server script own spawning, and save with UpdateAsync that refuses to lower the stored stage.
- **Concrete settings & micro-insights:**
  - RoCode checkpoint guide: accept only stage == current + 1 (unless ALLOW_SKIPPING is true for courses with shortcuts). Repeated Touched events are then harmless, so no cooldown is needed.
  - Stages must run 1, 2, 3 with no gaps; any checkpoint after a gap can never be reached, and duplicate stage numbers are warned about.
  - Default RESPAWN_DELAY is 2 s after dying or falling off; the script spawns every character itself, so it must be the only script that spawns, otherwise another spawn path can override the checkpoint.
  - Save with UpdateAsync and cancel the write if the saved stage is already as far; a failed load starts at stage 1 but cannot wipe progress because saves never lower a stage. Autosave every 60 s.
  - Skip-stage developer products: remember up to 50 purchase receipts per player and record each PurchaseId so a repeated receipt does not skip twice.
  - A cheater changing their own Stage value changes only their own screen; they can still walk onto each checkpoint in order, one stage at a time.
- **Trade-off:** Strict next-only ordering blocks shortcuts unless ALLOW_SKIPPING is enabled deliberately.
- **Sources:** [1](https://www.rocode.app/guides/roblox-obby-checkpoints)
- **Linked challenges:** `pairs_with` `ch_server_authoritative_validation`: Stage progress is a server-owned value.; `pairs_with` `ch_roblox_processreceipt_idempotency`: Paid stage skips must record receipts idempotently.; `pairs_with` `ch_roblox_datastore_ordered_retries`: Saving stages depends on reliable data store writes.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.72.

### Obby respawn flashes at the default spawn before the checkpoint (`ch_obby_respawn_spawn_flash`)
- **Symptom:** After dying, the character briefly appears at the start spawn and then teleports to the checkpoint.
- **Fix:** Set the checkpoint CFrame immediately once HumanoidRootPart exists, remove arbitrary wait() calls where possible, and make sure only one system positions the character.
- **Concrete settings & micro-insights:**
  - DevForum thread (archived): the character sometimes appeared at the original spawn for a few seconds, sometimes faster; the script waited for HumanoidRootPart and then set its CFrame from ServerStorage.CheckpointData.
  - A reply suspected the delay came from character loading plus waits, and asked whether other CharacterAdded handlers existed. Removing wait() made the character load at spawn every time, so the timing is setup-dependent.
  - RoCode's approach avoids the race by having the checkpoint script spawn every character itself and pivot it onto its checkpoint, with a 2 s respawn delay.
- **Trade-off:** Taking over spawning gives control but conflicts with other scripts that also respawn characters.
- **Sources:** [1](https://web.archive.org/web/2025/https://devforum.roblox.com/t/character-appears-for-a-few-seconds-on-initial-spawn-before-checkpoint/1646238) [2](https://www.rocode.app/guides/roblox-obby-checkpoints)
- **Linked challenges:** `pairs_with` `ch_obby_checkpoint_stage_order`: Respawn placement depends on the stored stage.; `pairs_with` `fm_stray_spawn_location`: Default spawn placement can override intended spawn points.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.6.

### Kill bricks: delayed kills, R15 hitboxes, ForceField and moving hazards (`ch_roblox_kill_brick_touch`)
- **Symptom:** Players jump on lava and survive briefly, die without visibly touching, or survive because of a ForceField.
- **Fix:** Run kill logic on the server, set Humanoid.Health = 0 for instant kills, and if R15 hitboxes or animations delay or extend contact, weld an invisible touch detector under HumanoidRootPart.
- **Concrete settings & micro-insights:**
  - DevForum 'Kill Brick Sensitivity' (archived): players could hold jump on kill bricks without dying; replies blamed R15 hitboxes and animations, and suggested welding an invisible detector part below HumanoidRootPart.
  - Same thread: one reply said CanCollide false lets the character enter the brick; a later reply said CanCollide false does not necessarily remove the delay. Another said a working-but-delayed kill is latency, and handling it locally lowers latency but moves authority to the client.
  - RoCode kill brick guide: setting Humanoid.Health = 0 kills even through a ForceField, while Humanoid:TakeDamage does nothing while a ForceField is on, so spawn protection blocks damage bricks but not Health = 0 kills.
  - RoCode: a part that moves into a standing player may not fire Touched, so rising lava should check positions instead of relying on Touched. Use a server Script, not a LocalScript, so the death counts for everyone.
  - Damage bricks example: 20 damage per hit against default 100 health, with a half-second cooldown per player.
- **Trade-off:** Bigger detectors or non-collidable bricks kill more reliably but can kill players who only brushed the hazard.
- **Sources:** [1](https://web.archive.org/web/2024/https://devforum.roblox.com/t/kill-brick-sensitivity/284173) [2](https://www.rocode.app/guides/roblox-kill-brick)
- **Linked challenges:** `pairs_with` `ch_obby_checkpoint_stage_order`: Death sends the player back to the stored checkpoint.; `pairs_with` `ch_hitbox_hurtbox_separation`: Hazard volumes, like hitboxes, should match what the player sees.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.7.

### Match-3 cascade timing, input lock and hardcoded delays (`ch_match3_cascade_timing`)
- **Symptom:** Tiles swap while gems are still falling, ghost tiles appear, or the grid stops responding after a cascade.
- **Fix:** Use one busy flag from swap start until the last cascade settles, release it only in the completion of bounce-back or final settle, pair delays with tween durations, and run dead-board detection before unlocking input.
- **Concrete settings & micro-insights:**
  - Phaser match-3 tutorial (6x6, five gem types): swap tween 190 ms, invalid bounce-back 170 ms; matched gems shrink over 220 ms and are removed after 260 ms; fall tween 260 ms, refill drop 280 ms, next match scan after 340 ms.
  - Phaser: keep 260 ms > 220 ms and 340 ms > 280 ms. If fall duration scales with distance (180 + rowsFallen x 45 ms), track the maximum tween duration or a completion counter instead of a hardcoded 340 ms.
  - Phaser: release busy only in the bounce-back tween's onComplete so another swap cannot start while rejected gems are mid-flight. Five gem types on 6x6 is a middle ground; 4 types cause runaway chains, 6-7 increase reshuffles.
  - Godot match-3 config (deepaanna/match3, 8x8, 60 px cells): swap 0.2 s, clear 0.3 s, fall 0.12 s per cell with 0.1 s minimum, spawn 0.3 s, cascade delay 0.05 s, shuffle 0.4 s.
  - Same config: hint after 5.0 s idle with 0.4 s pulse; swipe threshold 40 px; cascade multiplier increment 0.5.
- **Trade-off:** Longer animations read clearly but slow play; scaling delays by fall distance needs completion tracking.
- **Sources:** [1](https://phaser.io/tutorials/game-mechanics/match-3) [2](https://raw.githubusercontent.com/deepaanna/match3/main/scripts/data/game_config.gd)
- **Linked challenges:** `pairs_with` `ch_match3_board_feel`: Extends board feel with cascade timing values.; `pairs_with` `ch_sfx_mix_control`: Cascade combos drive escalating sound feedback.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.58.

### Sokoban undo restores the player but not pushed boxes or facing (`ch_sokoban_undo_transactions`)
- **Symptom:** Pressing undo after a push puts the player back but the box stays pushed, or facing and goal markers are wrong.
- **Fix:** Use an undo stack with one entry per player turn. Open a transaction on each input, let each state change register its inverse (player move, box move, facing, placed/unplaced), then close the transaction and push the combined inverse.
- **Concrete settings & micro-insights:**
  - Dev.to Sokoban write-up: storing only the inverse player move works until a box is pushed; facing direction also changes and must be undone.
  - A single input can move the player, push a box, change facing, and change a box between unplaced and placed on a goal.
  - The author stores inverse actions rather than forward actions, and groups all inverses from one turn into one composite undo entry, so one undo key restores exactly one turn.
  - Each piece of logic registers its own inverse during the transaction, which keeps undo correct as new rules are added.
- **Trade-off:** Inverse actions use little memory but must be written for every rule; full snapshots are simpler but heavier.
- **Sources:** [1](https://dev.to/sebnozzi/multiple-undo-actions-356f)
- **Linked challenges:** `pairs_with` `ch_match3_board_feel`: Board state changes should be atomic from the player's view.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.62.

### Level-up choice screen: pause semantics, timers and input (`ch_levelup_choice_pause_semantics`)
- **Symptom:** While the level-up choices are open, enemies still attack, a delayed action fires, or pressing a gameplay key does something behind the menu.
- **Fix:** Pause gameplay while the choice UI stays active, audit every timer and tween for pause behavior, animate the menu with unscaled or always-processing time, and block gameplay input while paused.
- **Concrete settings & micro-insights:**
  - Vampire Survivors wiki: upon leveling up, the game is paused and the player gets 3 or 4 unique options; a fourth option depends on Luck. Reroll, Skip and Banish appear if unlocked.
  - Godot proposal #9924: SceneTree.create_timer() defaults to process_always = true, so timers keep running while the tree is paused and can fire during a pause screen unless created with process_always false; Tweens pause by default.
  - Godot forum (4.3): get_tree().paused = true appeared not to pause because another UI node's code kept unpausing the game; check for competing pause writes before blaming process modes.
  - Unity: Time.timeScale = 0 stops FixedUpdate, animations, Invoke and WaitForSeconds, but Update and coroutines still run, so input checks in Update still fire. Use unscaled time, WaitForSecondsRealtime or Animator Unscaled Time for menus, and guard gameplay input with a paused check.
  - Slay the Robot's action handler uses its own Timer with PROCESS_MODE_PAUSABLE instead of create_timer, so queued action delays stop when paused.
- **Trade-off:** A full pause makes choices safe but stops spectacle; some games keep the world running for tension.
- **Sources:** [1](https://vampire.survivors.wiki/w/Level_up) [2](http://gitmemories.com/godotengine/godot-proposals/issues/9924) [3](https://forum.godotengine.org/t/get-tree-paused-true-not-working-when-setting-unrelated-node-process-mode-to-when-paused/96925) [4](https://gamedevbeginner.com/the-right-way-to-pause-the-game-in-unity/) [5](https://raw.githubusercontent.com/DesirePathGames/Slay-The-Robot/main/autoload/ActionHandler.gd)
- **Linked challenges:** `pairs_with` `ch_godot_pause_timer_default`: Godot scene tree timers ignore pause by default.; `pairs_with` `ch_gamepad_menu_focus`: Choice screens need an initial gamepad focus.; `pairs_with` `ch_survivors_loop_pacing`: Level-up drafts are the meso loop of a survivors run.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.64.

### Horde enemies clump into one blob (`ch_horde_separation_clumping`)
- **Symptom:** A horde walks as one stacked blob, or attempts to spread them cause flinging, jitter or server lag.
- **Fix:** Check collision settings first, then apply a capped separation push computed from neighbors in nearby spatial-grid cells, and keep cohesion weaker than separation.
- **Concrete settings & micro-insights:**
  - Roblox DevForum (archived, 2024): zombies could not collide with each other because of a collision group, so they stood in the same spot. Enabling colliders made them squish together and face diagonally; a reply suggested zero-friction colliders.
  - Same thread: a separation force flung a few zombies into the void while the rest were unaffected; raycasting ahead and slowing down created evenly spaced chains that looked unnatural; PathfindingModifier costs did not separate them.
  - Same thread boids attempt: separation weight 2.5, cohesion 3.5, alignment 10, with separation 1000 / (distance + 1)^1.5. Cohesion stronger than separation pulls the crowd back together. The author reported jitter and server cost from the math and from replicating enemy CFrames, at about 150 enemies.
  - Neighbor queries should use a spatial grid rather than scanning all tagged enemies.
- **Trade-off:** Strong separation spreads crowds but can push enemies away from the target or cause jitter; physics colliders separate naturally but cost more.
- **Sources:** [1](https://web.archive.org/web/2025/https://devforum.roblox.com/t/enemy-horde-ai-is-clumping-together/3244146) [2](https://forum.godotengine.org/t/thousands-of-2d-enemies-in-plain-gdscript-flat-arrays-a-counting-sort-grid-and-multimesh/146378)
- **Linked challenges:** `pairs_with` `ch_local_avoidance_rvo_orca_deadlocks`: Dense groups break reciprocal avoidance and need simpler pushing.; `pairs_with` `ch_horde_spatial_grid_data_layout`: Neighbor lookups for separation need a spatial grid.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.72.

### Thousands of enemies: node overhead, neighbor queries and stable ids (`ch_horde_spatial_grid_data_layout`)
- **Symptom:** Frame time grows steeply as enemy counts reach thousands.
- **Fix:** Represent each enemy as an index into packed arrays, rebuild a flat spatial grid with counting sort every frame, remove dead enemies by swap-with-last, and draw each type with one MultiMesh.
- **Concrete settings & micro-insights:**
  - Godot forum (Spare Parts Studio, Godot 4.3, CPU frame time excluding drawing, 2.1 GHz server CPU): arrays + grid vs one CharacterBody2D + Sprite2D + CollisionShape2D per enemy: 1,000 enemies 3.2 ms vs 6.9 ms; 2,000 6.5 ms vs 25.3 ms; 4,000 12.5 ms vs 91.3 ms.
  - Counting-sort grid: count enemies per cell, prefix-sum counts into start offsets, then place indices into one flat array; no dictionaries or arrays of arrays.
  - Swap-with-last removal changes indices, so give each enemy a uid that never changes plus a uid-to-index lookup; use the index within a frame and the uid for anything following an enemy over time.
  - One MultiMeshInstance2D per enemy type; per-instance custom data carries animation frame, tint and hit flash.
  - The approach has no physics collision with walls or tiles; hits use grid queries.
- **Trade-off:** Data-oriented hordes are fast but give up engine physics and per-node scripting convenience.
- **Sources:** [1](https://forum.godotengine.org/t/thousands-of-2d-enemies-in-plain-gdscript-flat-arrays-a-counting-sort-grid-and-multimesh/146378)
- **Linked challenges:** `pairs_with` `ch_ecs_entity_lifetime`: Swap removal and stable ids are entity lifetime concerns.; `pairs_with` `ch_horde_separation_clumping`: Separation queries run on this grid.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.6.

### Survivors spawn placement, wave table and enemy caps (`ch_survivors_spawn_ring_caps`)
- **Symptom:** Enemies pop into view, pressure comes from one direction, or late-game enemy counts tank performance.
- **Fix:** Place periodic spawns in a ring just outside the camera around the player, use a minute-by-minute table of minimum alive counts and spawn intervals, and enforce alive caps; despawn stragglers left behind but relocate bosses.
- **Concrete settings & micro-insights:**
  - teemo.dev Spawn Director: Vampire Survivors has no dynamic difficulty director; each stage has a fixed minute-by-minute wave table (Mad Forest: 31 rows from 0:00 to 30:00+).
  - Mad Forest bands: 0:00-4:00 holds 15-40 alive with spawn interval no faster than 1 per second; 5:00-10:00 minimum climbs toward 100 and interval drops to 0.5 s; 11:00-20:00 interval falls to 0.1 s; 21:00-29:00 holds 200-300 alive at the 0.1 s floor.
  - The 300 minimum at 11:00 falls back to 20 a minute later, giving the player a breather.
  - Two caps: a soft cap of 300 stops the periodic spawner, while bosses and events can still add enemies; total enemy quantity is hard-capped at 500 regardless of Curse.
  - Periodic spawns appear just outside the visible screen around the player. Enemies left far behind can despawn; bosses are teleported back instead of removed.
- **Trade-off:** Fixed tables are predictable and tunable but do not adapt to player skill.
- **Sources:** [1](https://teemo.dev/game-design/vampire-survivors/systems/spawn-director/)
- **Linked challenges:** `pairs_with` `ch_survivors_loop_pacing`: Spawn density shapes the run's pacing.; `pairs_with` `ch_horde_spatial_grid_data_layout`: Caps bound the horde size the data layout must handle.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.66.

### Auto-battler shop odds, interest and streak economy (`ch_autobattler_shop_odds_interest`)
- **Symptom:** Players cannot find units at the expected rate, or gold income from interest and streaks is mis-tuned.
- **Fix:** Use a level-to-tier odds table for each independent shop slot, draw from a shared pool, and compute interest and streaks at round end.
- **Concrete settings & micro-insights:**
  - TFT Ninja roll odds (Set 18, patch 18.3; values shift by set): each of five shop slots rolls independently. Level 5: 45/33/20/2/0% for 1- to 5-cost; level 7: 16/30/43/10/1%; level 8: 15/20/32/30/3%; level 9: 10/17/25/33/15%.
  - Same page: with 14 distinct four-cost champions in Set 18, a four-cost slot has roughly a 1/14 chance of a specific unit, so finding one can take 30-50 gold of rolling.
  - TFT Ninja economy: interest is 1 gold per 10 held at round end, capped at 5 (50+ gold). Streaks: 3-4 gives +1, 5 gives +2, 6+ gives +3; a PvP win adds 1 gold.
  - Selling: 1-cost champions and any 1-star unit sell for full cost; other 2-star or 3-star units sell for cost minus 1 (a 2-star 4-cost returns 11 gold).
- **Trade-off:** Interest rewards saving but slows board strength; odds tables are set-specific.
- **Sources:** [1](https://tft.ninja/guides/advanced/roll-odds) [2](https://tft.ninja/guides/game-mechanics/economy)
- **Linked challenges:** `pairs_with` `ch_survivors_loop_pacing`: Economy pacing sits beside survivors loop pacing.; `pairs_with` `ch_loot_box_odds_store_disclosure`: Random offers need clear odds when monetized.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.64.

### Tactics movement range: flood fill vs Dijkstra with terrain and diagonal costs (`ch_tactics_reachable_range_costs`)
- **Symptom:** The highlighted movement range is a diamond or square that ignores walls, or diagonal moves cost the same as straight ones.
- **Fix:** Compute reachable cells with a budgeted search from the unit: BFS for uniform costs, Dijkstra when diagonal or terrain costs differ. Keep terrain pricing in a movement profile separate from the grid.
- **Concrete settings & micro-insights:**
  - Red Blob Games: BFS works for movement range when all costs are 1 (4-way or 8-way); if diagonals cost 1.5 or sqrt(2), switch to Dijkstra. Demo diagonal options: 1, 4/3, sqrt(2), 3/2, infinity.
  - Godot forum: a naive loop drawing straight lines missed diagonals; replies suggested expanding neighbors step by step, and noted it ignored obstacles and terrain costs, recommending Dijkstra.
  - Godot AStarGrid2D defaults to DIAGONAL_MODE_ALWAYS; DIAGONAL_MODE_NEVER is orthogonal only; AT_LEAST_ONE_WALKABLE prevents cutting between diagonal obstacles; ONLY_IF_NO_OBSTACLES allows diagonals only in open areas. Call update() after changing properties.
  - Vav Labs: Fire Emblem-style movement uses a unit profile that decides whether terrain is blocked and what entering costs; share the grid and range solver but keep pricing, budgets and commit timing outside it.
- **Trade-off:** Dijkstra handles varied costs but costs more than BFS; diagonal rules change tactics feel.
- **Sources:** [1](https://www.redblobgames.com/x/2037-dijkstra-movement/) [2](https://forum.godotengine.org/t/grid-based-movement-how-to-limit-and-display-potential-move-distance/18096) [3](https://kidscancode.org/godot_recipes/4.x/2d/grid_pathfinding/) [4](https://vav-labs.com/blog/fire-emblem-into-the-breach-and-xcom-movement-in-godot/)
- **Linked challenges:** `pairs_with` `ch_tactics_zone_of_control`: Zone of control changes which reachable steps are legal.; `pairs_with` `ch_navmesh_bake_parameters`: Grid legality should not be redefined by a navmesh.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.66.

### Zone of control stops movement: path rules on a tactics grid (`ch_tactics_zone_of_control`)
- **Symptom:** Movement ranges ignore enemy zones of control, letting units walk around blockers.
- **Fix:** Mark cells adjacent to enemies as controlled. Allow free-to-free, free-to-controlled, and controlled-to-not-controlled-by-the-same-enemy moves; run the search for N-1 steps with these rules, then one final step allowing any move.
- **Concrete settings & micro-insights:**
  - Red Blob Games Civ V-style rules: hexes adjacent to an enemy are controlled by it; stepping into a hex controlled by an enemy and then into another hex controlled by the same enemy ends movement.
  - Algorithm: BFS for N-1 steps with edges (a) free to free, (b) free to controlled, (c) controlled to not controlled by the same enemy; then one final BFS round without zone-of-control restrictions.
  - In the example map, a northern gap lets a unit step from one enemy's zone into another's; a southern gap allows the step but consumes all remaining movement.
- **Trade-off:** Zone of control adds tactical positioning but complicates range previews.
- **Sources:** [1](https://www.redblobgames.com/x/1920-zone-of-control-paths/)
- **Linked challenges:** `pairs_with` `ch_tactics_reachable_range_costs`: Zone rules filter the reachable set.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.74.

### Tactics movement contracts: terrain budgets, telegraphed intents, action-point bands (`ch_tactics_movement_contracts_intents`)
- **Symptom:** Adding a second tactics mode requires booleans in the path function, or enemy intents resolve from stale state.
- **Fix:** Share adjacency, terrain, blockers and occupancy, and a profile-aware range solver; keep pricing, budgets, intent queues, commit timing and interrupts in separate layers.
- **Concrete settings & micro-insights:**
  - Vav Labs: Fire Emblem Shadow Dragon alternates Player and Enemy phases and shows movement range in blue; class and terrain affect range, and costs vary across the series, so put them in a movement profile.
  - Into the Breach shows enemy attacks, has no hit/miss chance, and is deterministic in the player turn. An intent records actor, attack rule, target or direction, and a stable ordering key; player actions mutate the board immediately and predictions refresh.
  - Enemy phase resolves in a declared total order and revalidates each actor: a destroyed actor cannot still attack from a late animation callback, and a displaced actor resolves from its current cell.
  - XCOM 2 gives each soldier two action points; blue outline is one-AP movement, yellow is two-AP dash. Query reachable sets at each budget rather than assuming the second is twice the first.
- **Trade-off:** Separate contract layers add structure but keep rules from conflicting across modes.
- **Sources:** [1](https://vav-labs.com/blog/fire-emblem-into-the-breach-and-xcom-movement-in-godot/)
- **Linked challenges:** `pairs_with` `ch_enemy_intent_telegraph_readability`: Visible intents depend on deterministic resolution.; `pairs_with` `ch_turn_based_combat`: Turn structure frames movement contracts.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.66.

### Deckbuilder effect order: action queue, top vs bottom insertion, nested queues (`ch_deckbuilder_action_queue_order`)
- **Symptom:** A card's damage, debuff and discard happen out of order, or a reactive effect like thorns fires after a whole multi-hit instead of between hits.
- **Fix:** Queue actions instead of executing effects inline. Add to the bottom by default from card use; add to the top from inside an action when the reaction must happen before the next queued action.
- **Concrete settings & micro-insights:**
  - BasicMod wiki: Slay the Spire combat runs on an action queue. Playing Bash queues DamageAction, ApplyPowerAction (2 Vulnerable), then UseCardAction to move the card to discard, processed in that order.
  - Two insertion points: bottom (after everything queued) and top (before everything queued). Rule of thumb: in a card's use add to bottom; in an action's update add to top; if unsure, add to bottom. Powers and relics usually add to bottom.
  - Thorns adds to the top, so against a multi-hit each thorns hit happens before the next hit of the attack, rather than all thorns damage after the attack ends.
  - Slay the Robot (Godot) ActionHandler keeps a stack of queues: add_actions can push actions as their own queue on the stack, append to the current queue (enqueue), or put them at the front of the current queue (front_of_queue). A flag prevents multiple simultaneous processing loops.
  - Same handler: actions can be async and awaited, optional time_delay waits on a pausable timer, otherwise it waits one process frame; short-circuited actions are skipped when no enemies remain.
- **Trade-off:** A queue makes order explicit and animatable but adds indirection compared with direct calls.
- **Sources:** [1](https://raw.githubusercontent.com/wiki/Alchyr/BasicMod/Action-Queue.md) [2](https://raw.githubusercontent.com/DesirePathGames/Slay-The-Robot/main/autoload/ActionHandler.gd)
- **Linked challenges:** `pairs_with` `ch_deckbuilder_trigger_phase_order`: Phase ordering decides which triggers enter the queue first.; `pairs_with` `ch_turn_based_combat`: Queue resolution sits inside turn structure.; `pairs_with` `ch_godot_pause_timer_default`: Action delays should use pausable timers.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.74.

### Deckbuilder trigger phases and stacking order (`ch_deckbuilder_trigger_phase_order`)
- **Symptom:** Two relics that trigger at the same time give different results across runs, or a multiplier applies before a flat bonus.
- **Fix:** Split resolution into named phases, order effects within a phase by type and acquisition order, and declare stacking phases such as base, additive, multiplicative, override and final clamp.
- **Concrete settings & micro-insights:**
  - Slay the Spire 2 relic order page: end-of-turn hand effects run orb end-of-turn effects, then Ethereal cards are exhausted, then cards that trigger while in hand (e.g. Burn).
  - Same page: within the same step, effects resolve powers, then relics in the order obtained, then potions, then orbs, then cards. Enemy turns have the same start/end steps, but relics only trigger on your own turn.
  - Slay the Spire board game FAQ: players choose the order of start-of-turn, end-of-turn and end-of-combat abilities, e.g. Orichalcum before Frost Orbs. Digital versions need a fixed order instead.
  - MEKAI Games devlog: send every game event through an effect resolver that finds eligible cards, orders them, checks conditions, applies effects and returns a result log; UI replays the log. A flat bonus before a multiplier differs from the reverse.
- **Trade-off:** Fixed order is predictable for digital play; player-chosen order adds decisions but is hard to automate.
- **Sources:** [1](https://flex.shunshu-labo.org/en/sts2_app/mechanics/combat-flow/) [2](https://rulespal.com/slay-the-spire/faq/order-of-simultaneous-triggers) [3](https://mekaigames.com/devlog/designing-a-card-system-in-godot)
- **Linked challenges:** `pairs_with` `ch_deckbuilder_action_queue_order`: Phase order feeds the action queue.; `pairs_with` `ch_deckbuilder_resolution_loop_guard`: Ordered triggers can still loop.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.7.

### Deckbuilder resolution never ends: combos, stale actions and cleanup (`ch_deckbuilder_resolution_loop_guard`)
- **Symptom:** Combat hangs resolving endless triggers, or an enemy acts after dying.
- **Fix:** Give the action processor explicit cancellation points: clear all actions when combat ends, the player is killed or the run ends; skip short-circuited actions; add a maximum number of resolved actions per chain as a safety guard.
- **Concrete settings & micro-insights:**
  - Slay the Robot ActionHandler: clear_all_actions force-ends the current async action and clears the stack and queue; combat_ended clears the current async action, player_killed clears all actions, run_ended clears interceptors and actions.
  - Same handler: short-circuited actions are skipped if no enemies remain, so queued follow-ups do not run on an empty board.
  - Interceptors should generally have one registration source; delegate multiples to status effects with charges.
  - No source read here gave a numeric loop cap; a per-chain action limit is a recommended guard, not a verified shipped value.
- **Trade-off:** Hard caps stop hangs but can cut off legitimate long combos; design infinites deliberately.
- **Sources:** [1](https://raw.githubusercontent.com/DesirePathGames/Slay-The-Robot/main/autoload/ActionHandler.gd)
- **Linked challenges:** `pairs_with` `ch_deckbuilder_action_queue_order`: Cleanup operates on the action queue.; `pairs_with` `ch_tactics_movement_contracts_intents`: Revalidating actors at resolution time prevents stale actions.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.68.

### Enemy intent icons in turn-based combat (`ch_enemy_intent_telegraph_readability`)
- **Symptom:** Turn-based fights feel like guessing; players cannot decide between blocking and attacking.
- **Fix:** Display an intent icon above each enemy that names its next move, show exact attack damage and multi-hit counts, and keep most enemy patterns scripted so intents are trustworthy.
- **Concrete settings & micro-insights:**
  - MGN guide on Slay the Spire 2: draw 5 cards, spend 3 Energy, hand limit 10; the intent icon over each enemy says what it will do on its turn.
  - Game data v0.111.1 (as printed by Spire Codex on Dec 25, 2026) defines 14 intents, and only 19 of 115 enemy entries pick moves at random; none of the 15 boss entries is labeled random.
  - Attack intents state 'Attack for' the damage shown, with a count when it hits more than once; other intents include debuff, powerful debuff, and adding Status cards.
  - Block lasts until next turn: unused Block is gone when the next turn starts, so intent damage directly informs blocking.
- **Trade-off:** Full information shifts difficulty from prediction to planning; hidden intents add uncertainty.
- **Sources:** [1](https://mgn.gg/slaythespire2/combat-and-enemy-intents)
- **Linked challenges:** `pairs_with` `ch_boss_telegraph_fairness`: Telegraph fairness applies to turn-based intents too.; `pairs_with` `ch_tactics_movement_contracts_intents`: Intent queues need deterministic resolution.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.62.

### Tycoon cash exploits from client-side drops and collectors (`ch_tycoon_client_drop_cash_exploit`)
- **Symptom:** Players gain cash far faster than droppers produce, or drops teleport into collectors.
- **Fix:** Store each drop's value on the server, pay only for drops the tycoon created, keep drops in the tycoon's own folder, and set server network ownership of drops.
- **Concrete settings & micro-insights:**
  - DevForum (archived, 2022): to avoid lag, drops were client-side and visible only to the owner, with the value parented to the drop on the client, so exploiters could change it.
  - A proposed running total of client drop values failed because the owner could swap upgraders between spawn and collection, making the total wrong.
  - Replies suggested storing each dropper's money server-side in ServerStorage and having the client report collection; the acknowledged remaining exploit was getting money earlier than the drop arrives.
  - CyberMax tutorial: drops call SetNetworkOwner(nil) so the server moves them and a client cannot fling them into the collector; MAX_DROPS = 60 per tycoon stops a jammed belt lagging the server.
  - CyberMax upgraders multiply a drop's value once per upgrader using a weak-keyed seen table, so repeated Touched events do not multiply again.
  - RoCode: pay only for drops this tycoon made, keep them in the tycoon's own Drops folder, and let the server own their physics.
- **Trade-off:** Server-side drops cost server performance with many tycoons; client-side drops save lag but need careful server accounting.
- **Sources:** [1](https://web.archive.org/web/2025/https://devforum.roblox.com/t/avoiding-exploits-on-client-side-tycoon-drops/2087670) [2](https://cybermaxtools.com/how/roblox-tycoon-dropper-tutorial/) [3](https://www.rocode.app/guides/roblox-tycoon-script)
- **Linked challenges:** `pairs_with` `ch_server_authoritative_validation`: Economy changes must be server transactions.; `pairs_with` `ch_tycoon_claim_reset_duplicate_loops`: Ownership decides who gets paid.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.76.

### Tycoon claiming, ownership checks and duplicate dropper loops after reset (`ch_tycoon_claim_reset_duplicate_loops`)
- **Symptom:** Plots end up with conflicting owners, non-owners buy upgrades, or after the owner leaves and someone reclaims, droppers spawn twice as fast.
- **Fix:** Keep the owner as a server attribute, allow one tycoon per player, free and reset the plot on PlayerRemoving, validate button purchases on the server, and mark running dropper loops so a new claim does not start a second one.
- **Concrete settings & micro-insights:**
  - CyberMax: claim pad gives the tycoon to the first player who steps on it if it has no owner and the player owns none; it stores OwnerUserId and disables the pad's CanTouch.
  - RoCode: store the owner as an OwnerId attribute, allow one tycoon per player, and set OwnerId back to 0 in PlayerRemoving so the plot frees up.
  - RoCode buttons: a touch only asks to buy; the server checks the player owns the plot, the button is showing and they have enough Cash, and reads the price from the button's own attribute.
  - Coddy Factory Tycoon lesson: after reset the first dropper never left Workspace, so its old loop kept running and the next claim started it again, giving two loops and two ore a second. Fix: an attribute on the dropper marking that a loop is running.
  - DevForum reset thread: store the default unowned tycoon in ServerStorage or ReplicatedStorage and replace the built tycoon with it when the owner leaves; save purchases as booleans plus cash.
- **Trade-off:** Resetting by recloning is simple and reliable but costs instantiation; partial resets risk leftover state like running loops.
- **Sources:** [1](https://cybermaxtools.com/how/roblox-tycoon-dropper-tutorial/) [2](https://www.rocode.app/guides/roblox-tycoon-script) [3](https://coddy.tech/learn/courses/roblox_game_factory_tycoon/free_the_factory) [4](https://web.archive.org/web/2025/https://devforum.roblox.com/t/reset-tycoon-when-a-player-leaves-the-game/2178846)
- **Linked challenges:** `pairs_with` `ch_tycoon_client_drop_cash_exploit`: Ownership and payout security go together.; `pairs_with` `ch_server_authoritative_validation`: Purchases are server-validated transactions.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.74.

### Simulator click loops: autoclickers and server-side click limits (`ch_simulator_click_rate_limit`)
- **Symptom:** Players earn currency far faster than a human can click, including while AFK.
- **Fix:** Make the click remote carry no numbers, have the server compute click value from server-owned stats, and enforce a per-player click rate limit on the server.
- **Concrete settings & micro-insights:**
  - RoCode simulator guide: a click sends nothing but the click; the server works out what it is worth. Count at most 15 clicks a second from the Click RemoteEvent and drop extras as autoclicker or loop spam.
  - Same guide: save the whole data table on a timer and when players leave, never on each click; Roblox allows each server 60 + 40 x players data store writes a minute.
  - DevForum autoclicker thread (archived): client-side detection can be bypassed, and click timing sent through remotes is distorted by latency. One reply suggested watching for consistent clicking over 5-10 seconds rather than clicks per second; another warned fast human clickers could be falsely banned.
  - Server rate limits cap the gain from autoclickers even if detection is bypassed.
- **Trade-off:** A strict cap can clip very fast legitimate clickers; detection can punish innocent players.
- **Sources:** [1](https://www.rocode.app/guides/roblox-simulator-game) [2](https://web.archive.org/web/2025/https://devforum.roblox.com/t/how-do-you-detect-autoclickers/1529215)
- **Linked challenges:** `pairs_with` `ch_roblox_remote_nan_payload`: Remote handlers must validate payloads and rates.; `pairs_with` `ch_server_authoritative_validation`: Cooldowns belong on server clocks.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.72.

### Simulator pets: equip limits and server-computed multipliers (`ch_simulator_pet_equip_validation`)
- **Symptom:** Players equip more pets than allowed or get boosted earnings from pets they do not own.
- **Fix:** Have the client send only a request; the server checks the pet is an instance inside that player's Pets, enforces MaxEquipped, and derives multipliers from the server's equipped set.
- **Concrete settings & micro-insights:**
  - Coddy Pet Simulator lesson: the client fires remotes.Equip with the pet itself; the server stops unless the pet's Parent is player.Pets, because an exploiter could send anything, and puts one out only while fewer than Settings.MaxEquipped are equipped.
  - Equipped state is stored as an attribute on the pet and replicates back so the list redraws.
  - RoCode simulator: rebirths trade coins and upgrades for a permanent multiplier, with cost checked on the server through a RemoteFunction.
- **Trade-off:** Server checks add round trips but prevent multiplier inflation.
- **Sources:** [1](https://coddy.tech/learn/courses/roblox_game_pet_simulator/equip_up_to_three) [2](https://www.rocode.app/guides/roblox-simulator-game)
- **Linked challenges:** `pairs_with` `ch_simulator_click_rate_limit`: Both keep simulator economy decisions on the server.; `pairs_with` `ch_roblox_remote_nan_payload`: Instance arguments from clients must be validated.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.66.

### Tower defense maze building: flow fields and placement that blocks the path (`ch_tower_defense_maze_flow_field`)
- **Symptom:** Enemies get stuck or lag when many pathfind, or a player walls off the core completely.
- **Fix:** Build a Dijkstra distance field from the exit and let enemies walk downhill; before placing a tower, run a BFS from the exit with the candidate cell blocked and reject if the entry is unreachable; rebuild once per maze change.
- **Concrete settings & micro-insights:**
  - DEV Community (Void Parry, Null Grid): open 32x18 grid = 576 cells. Plain O(n^2) Dijkstra without a heap runs in well under a millisecond and only runs when a tower is built or sold; bigger grids would need a heap.
  - Each enemy looks at its 8 neighbours and steps to the lowest distance + step cost; straight runs are merged so paths have few corners.
  - Before placement, a BFS from the exit with the new cell blocked checks the maze stays open.
  - After placement the field is rebuilt once and every enemy gets a new path from its current cell; flying enemies ignore it. Hover preview blocks the cell temporarily and draws the route, recomputing only when the hovered cell or maze changes.
  - Red Blob Games: many enemies heading to one destination suit one distance field or flow field computed from the destination instead of A* per enemy.
- **Trade-off:** Flow fields scale to many enemies but need rebuilds when the maze changes.
- **Sources:** [1](https://dev.to/nightdrivelabs/let-the-player-build-the-maze-a-576-cell-flow-field-for-a-tower-defense-map-242b) [2](https://redblobgames.com/pathfinding/tower-defense/)
- **Linked challenges:** `pairs_with` `ch_tactics_reachable_range_costs`: Both use budgeted grid searches.; `pairs_with` `ch_procgen_dungeon_connectivity`: Placement checks are connectivity checks.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.7.

### Round-based loops: intermission timing, minimum players and late joiners (`ch_round_intermission_late_join`)
- **Symptom:** The round loop stops for everyone when a player joins as intermission hits zero, or clients show different countdowns.
- **Fix:** Model Waiting, Intermission, Playing and Results on the server; replicate Phase and PhaseEndsAt attributes so clients count down locally; recheck player count after intermission; remove leaving players from participants.
- **Concrete settings & micro-insights:**
  - roblox-skills round-system reference: MIN_PLAYERS = 2, INTERMISSION = 15 s, ROUND_LENGTH = 180 s, RESULTS = 8 s; PhaseEndsAt = workspace:GetServerTimeNow() + duration so clients count down without per-second remotes.
  - Same reference: after intermission, recheck player count and go back to waiting if below MIN_PLAYERS; PlayerRemoving removes the player from participants so leaving mid-round does not break win checks.
  - DevForum (archived): an intermission script broke for all players when a new player joined right as the intermission timer hit zero, and did not continue until the server closed; the thread ended without a confirmed cause.
  - Keep phase transitions in one loop rather than scattered timers so a join at a boundary cannot start a second loop.
- **Trade-off:** A single authoritative loop is robust but less flexible than event-driven phases.
- **Sources:** [1](https://cdn.jsdelivr.net/npm/roblox-skills@1.2.0/skills/roblox-game-systems/references/round-system.md) [2](https://web.archive.org/web/2025/https://devforum.roblox.com/t/intermission-script-breaks-when-player-joins-at-the-end-of-intermission/1611447)
- **Linked challenges:** `pairs_with` `ch_queue_pad_teleport_flush`: Rounds often start from lobby queues.; `pairs_with` `ch_roblox_session_lock_shutdown`: Server lifecycle affects round state.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.68.

### Lobby queue and teleport: players left in queue, leaks after destroy (`ch_queue_pad_teleport_flush`)
- **Symptom:** Players who failed to teleport remain in a queue, or memory grows as queues are created and abandoned.
- **Fix:** Use a queue object that removes players on leave, flush with TeleportAsync and check results, remove players who did not teleport if they should not stay queued, and destroy the queue to disconnect its connections.
- **Concrete settings & micro-insights:**
  - TeleportQueue README (MIT): the queue automatically removes a player who leaves the game.
  - After a successful flush, players teleport out but potentially not immediately; if something goes wrong and they did not teleport, they remain in the queue. Call RemoveAll if they should not stay.
  - Not destroying a queue can leak memory because the connections that auto-remove players are not disconnected.
  - Queue membership can be exposed with a tag and attribute on players so clients can show who is queued together.
- **Trade-off:** Keeping failed teleporters queued allows retry but can strand them if never retried.
- **Sources:** [1](https://raw.githubusercontent.com/mvyasu/TeleportQueue/main/README.md)
- **Linked challenges:** `pairs_with` `ch_round_intermission_late_join`: Queues feed round starts.; `pairs_with` `ch_roblox_streamout_cleanup_leak`: Undisconnected connections are a common leak source.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### Controller aim assist: rotational assist, slowdown and magnetism (`ch_controller_aim_assist_mechanisms`)
- **Symptom:** Controller players overshoot targets, or aim assist feels inconsistent across settings.
- **Fix:** Choose mechanisms deliberately: rotational assist adds rotation to follow a moving target while the stick is deflected; slowdown reduces turn rate near a target; magnetism pulls without input.
- **Concrete settings & micro-insights:**
  - Gear Geeks: rotational assist is active only while the stick is deflected and is described as the strongest; slowdown/friction reduces turn rate near a target and needs input; magnetism/snap pulls without input and is rare in competitive PC titles.
  - Because rotational assist and slowdown need stick movement, controller players keep the stick moving in small circles in close fights.
  - Larger deadzones discard small inputs so rotational assist activates less; exponential curves can keep small deflections below activation thresholds.
  - Assistance is often a fixed rotation rate, so higher sensitivity makes it a smaller proportion of total turn rate; high FOV makes targets subtend fewer degrees, so assist zones are angularly smaller.
- **Trade-off:** Stronger assist narrows the mouse-controller gap but raises fairness concerns in cross-input play.
- **Sources:** [1](https://geargeeksgaming.com/controllers/aim-assist/)
- **Linked challenges:** `pairs_with` `ch_lock_on_target_switching`: Target acquisition assistance across genres.; `pairs_with` `ch_input_accessibility_options`: Assist strength is also an accessibility option.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.66.

### Fighting game input buffers and motion leniency (`ch_fighting_input_buffer_leniency`)
- **Symptom:** Frame-perfect links and wakeup reversals fail, or quarter-circle inputs are misread as other motions.
- **Fix:** Buffer inputs for a few frames around actionable moments, and define motion windows explicitly.
- **Concrete settings & micro-insights:**
  - SF6 input notes: universal buffer for links after normal recovery and reversals on wakeup is 5 possible frames (1 frame-perfect + 4 buffered), similar to SFV; SFV buffered dashes for 8 frames.
  - SF4 was more lenient on special reversals but had no link buffer.
  - Some SF6 motion buffers are stricter than SFV: one pattern 10 frames vs 12, another 11 vs 12, another 7 vs 8.
  - Motion conflicts: QCF can be produced by an HCF input with higher priority, e.g. Ryu's fireball; conflicts occur where QCF and DP overlap.
- **Trade-off:** Longer buffers make execution easier but can cause unintended moves.
- **Sources:** [1](https://rentry.co/35ch3)
- **Linked challenges:** `pairs_with` `ch_combat_input_buffer_windows`: Combat buffers are covered in depth in D06.; `pairs_with` `ch_rollback_input_delay_budget`: Rollback delay changes perceived input timing.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.55.

### Horror pacing: tension waves, release and quiet beats (`ch_horror_tension_release_pacing`)
- **Symptom:** Players stop being scared after constant scares, or tension never builds.
- **Fix:** Alternate build-up, peak and recovery, with each build-up slightly higher; vary scare types; include quiet beats and safe spaces.
- **Concrete settings & micro-insights:**
  - ThreeFlavors design article: fear is not constant; a flat high line becomes numb, while waves of build-up, peak, recovery and a slightly higher build-up keep danger.
  - Release is not always a jump scare; without release tension has nowhere to go, and too much release too soon prevents build-up.
  - A sudden drop in sound signals something is coming; spatial audio gives the threat a direction.
  - Mixed-reality horror needs rest beats because constant swinging and ducking is tiring; peaks with loud sounds and flashing light carry content warnings (not suitable for children, epilepsy, heart conditions or anxiety).
- **Trade-off:** More quiet time builds tension but can feel slow.
- **Sources:** [1](https://three-flavors.com/articles/haunted/horror-game-design-tension-and-pacing/)
- **Linked challenges:** `pairs_with` `ch_adaptive_music`: Music and silence shape tension.; `pairs_with` `ch_pacing_director`: Pacing direction across genres.
- **Evidence prior:** single practitioner report, validity 0.6, novelty 0.55.

### Wave 4 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Variable jump: Celeste holds launch speed while jump is held for up to 0.2 s, then gravity takes over; velocity-cut designs multiply upward speed once (about 0.42) and must not cut while falling or twice.
- Apex hang: halve gravity while |vy| < 40 px/s and jump is held; fall gravity about 2x.
- Wall jump: lock horizontal input about 160 ms after a kick; cap slide speed; allow a few px of wall proximity.
- Godot one-way margin defaults to 1 px; raising to 5 px fixed jitter on a fast descending platform but larger margins can cause side collisions.
- Obby: server accepts only the next checkpoint, one script owns respawn, saves never lower a stage.
- Level-up pause: Godot create_timer defaults to running while paused; Unity timeScale 0 leaves Update (and input checks) running.
- Hordes: packed arrays + counting-sort grid, 4,000 enemies 12.5 ms vs 91.3 ms node-per-enemy (Godot 4.3 CPU).
- Tactics: BFS for uniform costs, Dijkstra for diagonal/terrain costs; zone of control ends movement on a second controlled hex of the same enemy.
- Deckbuilder: action queue; add to bottom from card use, add to top for reactions inside actions; clear queues on combat end and death.
- Roblox economies: server stores drop values and stage, caps clicks (e.g. 15/s), validates pet ownership and equip limits, and stops loops on reset.

## Subdomain Synopses & Meta-Thoughts

Category-level synthesis written by the subdomain leads and domain stewards over the Wave 4 worker findings. Each synopsis explains the recurring mechanism behind a group of challenges; each meta-thought records the design principle or process lesson that follows. Hypotheses are labelled and remain untested until a playtest or field report confirms them.

### D03.1

**Nodes:** `ch_variable_jump_release_cut`, `ch_apex_hang_gravity`, `ch_wall_jump_input_lockout`, `ch_one_way_platform_margin_drop`, `ch_one_way_platform_side_collision`, `ch_pixel_perfect_subpixel_motion`, `ch_obby_checkpoint_stage_order`, `ch_obby_respawn_spawn_flash`, `ch_roblox_kill_brick_touch`

Platformer feel problems cluster into curve shaping and collision edge cases. Jump curves: Celeste does not cut velocity on release; it holds the -105 px/s launch speed while jump stays held for up to 0.2 s (12 ticks), then gravity takes over, and halves gravity (900) while |vy| < 40 px/s and jump is held. Velocity-cut designs instead multiply upward speed once on release (Phaser example 0.42; 0.30-0.38 for micro-hops, 0.55-0.65 for gentle contrast) and must guard against double cuts and cuts while falling (only cut above -180 px/s). Gravity-scaling cuts raise gravity to about 2600-3200 px/s^2 while released and rising. Apex hang extends time near the top from about 4 to 8 ticks in the Celeste-derived lab, with 2x fall gravity and max fall 160 -> 320 px/s. Wall jumps need a post-kick horizontal input lock (160 ms, about 62 px of push-off at 390 px/s; Celeste WallJumpForceTime 0.16 s), a slide cap (90 px/s in the Phaser example; Celeste starts at 20 px/s and lerps to 160 over 1.2 s) and a few pixels of wall proximity (6 px; Celeste 3 px). Collision edges: Godot one-way margin defaults to 1 px; 5 px fixed jitter when landing on a fast descending one-way platform, but larger margins can cause side collisions at shallow angles. Fast falls (800 px/s = 13.3 px/tick at 60 Hz) can skip thin one-way margins. Rapier2D needed about 3 px of drop where Godot needed 1 px. Roblox obbies: server decides Stage, accepts only current+1, one script owns spawning, saves never lower a stage (respawn delay 2 s, autosave 60 s). Kill bricks: R15 hitboxes and animations delay or extend contact; Health = 0 ignores ForceField while TakeDamage does not; moving hazards may not fire Touched.

**Setup conditions:** Celeste source: 8 px tiles, 60 Hz ticks; Godot 4.2-4.3 CharacterBody2D one-way collisions; Rapier2D backend differs; Roblox R15 vs R6 avatars.

**Disagreements:** Release cut: velocity multiply (crisp) vs gravity scaling (round) vs Celeste hold-speed timer; choose one per game. Kill bricks: CanCollide false reported as a fix by one poster and as not removing delay by another.

**Meta-thought:** Most platformer 'feel' bugs are timing windows and per-tick travel distances expressed in the wrong unit: frames vs fixed ticks, pixels per tick vs collision margins, or client vs server ownership of progress. The best evidence came from primary controller source (Celeste Player.cs) cross-checked against a reimplementation lab that states the same constants in ticks, plus engine forum threads where a poster reports the fix and its side effect (margin 5 px fixes jitter but invites side hits). Genre defaults should therefore be stored as (value, unit, tick rate, engine/backend) tuples, and every forgiveness or margin tweak should record the opposite failure it can cause.

### D03.2

**Nodes:** `ch_match3_cascade_timing`, `ch_sokoban_undo_transactions`

Puzzle board bugs come from state and animation getting out of sync. Match-3: one busy flag spans swap through final cascade; Phaser timings are swap 190 ms, bounce-back 170 ms, clear 220 ms removed at 260 ms, fall 260 ms, refill 280 ms, rescan at 340 ms; delays must exceed tween durations, and distance-scaled falls (180 + rows x 45 ms) need completion tracking. A Godot config uses swap 0.2 s, clear 0.3 s, fall 0.12 s per cell, cascade delay 0.05 s, hint after 5 s idle. Gem count vs board size tunes cascade frequency (5 types on 6x6 middle ground). Sokoban undo fails when only the player move is inverted: pushes, facing and goal state must be inverted too, grouped as one transaction per input.

**Setup conditions:** Tween-driven boards.

**Meta-thought:** Puzzle correctness is about atomic turns: input lock for the duration of resolution, and undo that restores every consequence of one input. Timing constants are only safe when paired with the animation durations they wait for.

### D03.3

**Nodes:** `ch_levelup_choice_pause_semantics`, `ch_horde_separation_clumping`, `ch_horde_spatial_grid_data_layout`, `ch_survivors_spawn_ring_caps`, `ch_autobattler_shop_odds_interest`

Survivors and auto-battler loops hinge on time control, crowd structure and authored pacing. Level-up: Vampire Survivors pauses the game and offers 3 or 4 options. Godot SceneTree.create_timer defaults to process_always = true, so timers fire behind pause screens; Tweens pause by default. A Godot 4.3 thread showed paused = true apparently failing because other UI code kept unpausing. Unity timeScale 0 stops FixedUpdate, animation and WaitForSeconds, but Update keeps running so gameplay input must be gated; menus use unscaled time. Hordes: clumping can start from collision groups that disable enemy-enemy collision; separation forces flung enemies away, slowdown chains looked unnatural, and a boids attempt with cohesion 3.5 > separation 2.5 jittered and cost server time at about 150 enemies. Data layout: packed arrays plus a counting-sort grid ran 4,000 enemies in 12.5 ms vs 91.3 ms for nodes (Godot 4.3, CPU only). Spawns: Vampire Survivors uses a fixed minute-by-minute table, spawns just outside the screen around the player, soft cap 300 and hard cap 500; the 11:00 peak of 300 drops to 20 a minute later. Auto-battler economy: TFT interest 1 per 10 gold capped at 5; streaks +1/+2/+3; level-based shop odds per independent slot.

**Setup conditions:** Godot 4 SceneTree timers; Unity timeScale pause; Roblox server-side NPC hordes.

**Disagreements:** Whether level-up should fully pause is a design choice; Vampire Survivors pauses.

**Meta-thought:** Pause is not one switch: each engine has timers, tweens, physics and input that respond differently, so a level-up screen needs an explicit list of what stops and what keeps running. Horde performance and horde behavior share one structure: a spatial grid makes both neighbor separation and hit queries cheap, so fix the data layout before tuning steering weights. Pacing comes from authored tables with deliberate breathers rather than reactive directors.

### D03.4

**Nodes:** `ch_tactics_reachable_range_costs`, `ch_tactics_zone_of_control`, `ch_tactics_movement_contracts_intents`, `ch_deckbuilder_action_queue_order`, `ch_deckbuilder_trigger_phase_order`, `ch_deckbuilder_resolution_loop_guard`, `ch_enemy_intent_telegraph_readability`

Turn-based genres depend on explicit ordering. Tactics range: BFS only when every step costs 1; Dijkstra when diagonals cost 1.5 or sqrt(2) or terrain varies. Godot AStarGrid2D defaults to diagonals always; NEVER, AT_LEAST_ONE_WALKABLE and ONLY_IF_NO_OBSTACLES change corner behavior. Zone of control (Civ V-style): moving from one enemy's controlled hex into another controlled by the same enemy ends movement; search N-1 steps with ZoC rules then one unrestricted step. Movement contracts differ: Fire Emblem terrain profiles, Into the Breach visible intents resolved in a declared order with revalidation, XCOM 2 two action points with one-AP and two-AP bands. Deckbuilders: Slay the Spire resolves through an action queue; add to bottom from card use, add to top from inside an action for reactions such as Thorns between multi-hits. Slay the Robot uses a stack of queues with enqueue and front-of-queue insertion, pausable delay timer, and clears actions on combat end, player death and run end. Trigger phases: within a step StS2 resolves powers, relics in acquisition order, potions, orbs, cards; end-of-turn hand effects run orbs, then Ethereal exhaust, then in-hand triggers. The board game lets players choose order, which digital games must fix. Intents: StS2 data defines 14 intents; only 19 of 115 enemies pick randomly and no boss is labeled random.

**Setup conditions:** Square vs hex grids; Digital vs board-game rules.

**Disagreements:** Board game lets players order simultaneous triggers; digital Slay the Spire fixes the order.

**Meta-thought:** Ordering is the core mechanic of turn-based design, not an implementation detail. Bugs appear where order is implicit: recursive effect calls, animation callbacks firing after an actor died, or BFS used with non-uniform costs. The reliable pattern is data-shaped actions in queues with explicit insertion points, declared phase order, and revalidation at resolution time. Code from open reimplementations plus modding wikis gave the most precise ordering rules.

### D03.5

**Nodes:** `ch_tycoon_client_drop_cash_exploit`, `ch_tycoon_claim_reset_duplicate_loops`, `ch_simulator_click_rate_limit`, `ch_simulator_pet_equip_validation`, `ch_tower_defense_maze_flow_field`, `ch_round_intermission_late_join`

Roblox genre economies fail where the client is trusted or lifecycle state leaks. Tycoons: client-side drops carrying their value can be edited; a client running-total check broke when owners swapped upgraders mid-belt; server-owned drops use SetNetworkOwner(nil) so clients cannot fling them, with a cap such as 60 live drops per tycoon; upgraders must multiply once per drop. Claiming: owner stored as a server attribute, one tycoon per player, freed on PlayerRemoving; after reset a dropper loop that never stopped restarted on the next claim, doubling output (two ore a second), fixed by a running-loop attribute. Simulators: click remote carries no numbers, server computes value and caps at 15 clicks per second; client autoclicker detection is bypassable and latency distorts timing; saves on timer, with 60 + 40 x players writes per minute. Pets: server checks the pet is inside the player's Pets and enforces MaxEquipped. Tower defense mazes: one distance field from the exit (576 cells, under 1 ms, rebuilt on change) and a BFS placement check to prevent sealing the route. Rounds: server phases with PhaseEndsAt from GetServerTimeNow, MIN_PLAYERS 2, intermission 15 s, round 180 s, results 8 s; a join exactly at intermission zero stalled a loop in one thread with no confirmed cause.

**Setup conditions:** Roblox server/client model; DataStore write budgets.

**Disagreements:** Client-side drops reduce lag (Miners Haven cited) but need server accounting; server-side drops are simpler to secure.

**Meta-thought:** Across Roblox genres the same rule recurs: the client may request, the server decides and stores. The subtler failures are lifecycle bugs rather than exploits: loops, connections and participant lists that survive a reset, leave or join at a phase boundary. Reviews should check both authority (who owns the value) and lifetime (what keeps running after the owner leaves). DevForum threads read through web.archive.org gave the failure reports; tutorial guides gave the hardened patterns.

### D03.6

**Nodes:** `ch_queue_pad_teleport_flush`

Lobby queues must handle membership changes and teleport failure. TeleportQueue removes players who leave, notes that after a flush players may not leave immediately and remain queued if teleport fails (RemoveAll if unwanted), and warns that undestroyed queues leak connections. Tags and attributes can expose queue membership to clients.

**Setup conditions:** Roblox TeleportService.

**Meta-thought:** Queue logic is mostly failure handling: leaving, failed teleport, and cleanup. Only one source was read for this subdomain; queue pad countdown and reserved-server retry assignments remain open.

### D03.7

**Nodes:** `ch_controller_aim_assist_mechanisms`, `ch_fighting_input_buffer_leniency`, `ch_horror_tension_release_pacing`

Shooter, fighting and horror defaults are about assistance windows and pacing. Aim assist splits into rotational assist (only while the stick is deflected), slowdown/friction near targets, and magnetism without input; deadzones, exponential curves, sensitivity and FOV change how much assist applies. Fighting games: SF6 buffers links and wakeup reversals for 5 frames (1 perfect + 4 buffered); some motion buffers tightened vs SFV (12 to 10, 12 to 11, 8 to 7). Horror: fear works in waves of build-up, peak and recovery; silence signals threat.

**Setup conditions:** Controller vs mouse input.

**Meta-thought:** These defaults are input-window and pacing choices that interact with settings the player controls (deadzone, sensitivity, FOV). Record the dependency, not just the strength. Evidence here is thinner than other subdomains; vehicle handling (D03.7-003) and recoil (D03.7-006) were not covered.

### Cross-domain links

Typed edges that connect this domain to other domains after the Wave 4 merge. Hypothesis links are untested.

- `ch_apex_hang_gravity` (D03) **pairs_with** `ch_2d_camera_vertical_jump_stability` (D06): Hang time changes how long the camera sees the apex.
- `ch_autobattler_shop_odds_interest` (D03) **pairs_with** `ch_loot_box_odds_store_disclosure` (D16): Random offers need clear odds when monetized.
- `ch_controller_aim_assist_mechanisms` (D03) **pairs_with** `ch_input_accessibility_options` (D11): Assist strength is also an accessibility option.
- `ch_controller_aim_assist_mechanisms` (D03) **pairs_with** `ch_lock_on_target_switching` (D06): Target acquisition assistance across genres.
- `ch_deckbuilder_action_queue_order` (D03) **pairs_with** `ch_godot_pause_timer_default` (D05): Action delays should use pausable timers.
- `ch_enemy_intent_telegraph_readability` (D03) **pairs_with** `ch_boss_telegraph_fairness` (D06): Telegraph fairness applies to turn-based intents too.
- `ch_feel_words_to_tuning_parameters` (D01) **pairs_with** `ch_platformer_forgiveness` (D03): 'Kind' or 'fair' maps to coyote time and buffers.
- `ch_fighting_input_buffer_leniency` (D03) **pairs_with** `ch_combat_input_buffer_windows` (D06): Combat buffers are covered in depth in D06.
- `ch_fighting_input_buffer_leniency` (D03) **pairs_with** `ch_rollback_input_delay_budget` (D12): Rollback delay changes perceived input timing.
- `ch_horde_separation_clumping` (D03) **pairs_with** `ch_local_avoidance_rvo_orca_deadlocks` (D06): Dense groups break reciprocal avoidance and need simpler pushing.
- `ch_horde_spatial_grid_data_layout` (D03) **pairs_with** `ch_ecs_entity_lifetime` (D05): Swap removal and stable ids are entity lifetime concerns.
- `ch_horror_tension_release_pacing` (D03) **pairs_with** `ch_adaptive_music` (D10): Music and silence shape tension.
- `ch_horror_tension_release_pacing` (D03) **pairs_with** `ch_pacing_director` (D02): Pacing direction across genres.
- `ch_instant_retry_after_failure` (D02) **pairs_with** `ch_platformer_forgiveness` (D03): Forgiveness reduces unfair deaths; retry reduces the cost of fair ones.
- `ch_levelup_choice_pause_semantics` (D03) **pairs_with** `ch_gamepad_menu_focus` (D11): Choice screens need an initial gamepad focus.
- `ch_levelup_choice_pause_semantics` (D03) **pairs_with** `ch_godot_pause_timer_default` (D05): Godot scene tree timers ignore pause by default.
- `ch_match3_cascade_timing` (D03) **pairs_with** `ch_sfx_mix_control` (D10): Cascade combos drive escalating sound feedback.
- `ch_obby_checkpoint_stage_order` (D03) **pairs_with** `ch_roblox_datastore_ordered_retries` (D12): Saving stages depends on reliable data store writes.
- `ch_obby_checkpoint_stage_order` (D03) **pairs_with** `ch_roblox_processreceipt_idempotency` (D16): Paid stage skips must record receipts idempotently.
- `ch_obby_checkpoint_stage_order` (D03) **pairs_with** `ch_server_authoritative_validation` (D15): Stage progress is a server-owned value.
- `ch_obby_respawn_spawn_flash` (D03) **pairs_with** `fm_stray_spawn_location` (router): Default spawn placement can override intended spawn points.
- `ch_one_way_platform_margin_drop` (D03) **pairs_with** `ch_ccd_thin_wall_tunneling` (D06): Fast motion skipping a thin shape is the same tunneling mechanism.
- `ch_one_way_platform_margin_drop` (D03) **pairs_with** `ch_character_on_descending_platform_jitter` (D06): Descending platforms cause related floor-contact flicker.
- `ch_one_way_platform_side_collision` (D03) **pairs_with** `ch_mesh_internal_edge_ghosts` (D06): Collider seams between adjacent shapes cause phantom hits.
- `ch_pixel_perfect_subpixel_motion` (D03) **pairs_with** `ch_camera_follow_interpolated_target` (D06): Camera smoothing interacts with pixel snapping.
- `ch_pixel_perfect_subpixel_motion` (D03) **pairs_with** `ch_godot_texture_import_pixel_art` (D04): Pixel-art import settings decide whether snapping stays crisp.
- `ch_queue_pad_teleport_flush` (D03) **pairs_with** `ch_roblox_streamout_cleanup_leak` (D13): Undisconnected connections are a common leak source.
- `ch_reference_game_feeling_vs_surface` (D01) **pairs_with** `ch_survivors_loop_pacing` (D03): Survivors-like requests map to nested loop clocks.
- `ch_roblox_kill_brick_touch` (D03) **pairs_with** `ch_hitbox_hurtbox_separation` (D06): Hazard volumes, like hitboxes, should match what the player sees.
- `ch_round_intermission_late_join` (D03) **pairs_with** `ch_roblox_session_lock_shutdown` (D12): Server lifecycle affects round state.
- `ch_simulator_click_rate_limit` (D03) **pairs_with** `ch_roblox_remote_nan_payload` (D12): Remote handlers must validate payloads and rates.
- `ch_simulator_click_rate_limit` (D03) **pairs_with** `ch_server_authoritative_validation` (D15): Cooldowns belong on server clocks.
- `ch_simulator_pet_equip_validation` (D03) **pairs_with** `ch_roblox_remote_nan_payload` (D12): Instance arguments from clients must be validated.
- `ch_tactics_reachable_range_costs` (D03) **pairs_with** `ch_navmesh_bake_parameters` (D07): Grid legality should not be redefined by a navmesh.
- `ch_tower_defense_maze_flow_field` (D03) **pairs_with** `ch_procgen_dungeon_connectivity` (D07): Placement checks are connectivity checks.
- `ch_tycoon_claim_reset_duplicate_loops` (D03) **pairs_with** `ch_server_authoritative_validation` (D15): Purchases are server-validated transactions.
- `ch_tycoon_client_drop_cash_exploit` (D03) **pairs_with** `ch_server_authoritative_validation` (D15): Economy changes must be server transactions.
- `ch_variable_jump_release_cut` (D03) **pairs_with** `ch_fixed_timestep_input` (D05): Hold windows counted in ticks need presses latched between ticks.
- `ch_wall_jump_input_lockout` (D03) **pairs_with** `ch_combat_input_buffer_windows` (D06): Both rely on short timed input windows.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_genre_defaults`, `qr_genre_stack` (Trigger A; verified at Trigger B).
- **Detailed References:** [GENRE_UX_CONVENTIONS.md](../../engines/roblox/GENRE_UX_CONVENTIONS.md) · [GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md)
- **Challenge Nodes:** `ch_platformer_forgiveness`, `ch_match3_board_feel`, `ch_survivors_loop_pacing`, `ch_turn_based_combat` (look up with `scripts/qr.py --id` or `--neighbors`).
