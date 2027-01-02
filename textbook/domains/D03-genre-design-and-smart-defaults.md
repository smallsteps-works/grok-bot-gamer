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
- **Fix:** Prefer setting Player.RespawnLocation to the checkpoint SpawnLocation on the server so the player respawns there. For custom spawning, set the checkpoint CFrame immediately once HumanoidRootPart exists, remove arbitrary wait() calls where possible, and make sure only one system positions the character.
- **Concrete settings & micro-insights:**
  - DevForum thread (archived): the character sometimes appeared at the original spawn for a few seconds, sometimes faster; the script waited for HumanoidRootPart and then set its CFrame from ServerStorage.CheckpointData.
  - A reply suspected the delay came from character loading plus waits, and asked whether other CharacterAdded handlers existed. Removing wait() made the character load at spawn every time, so the timing is setup-dependent.
  - RoCode's approach avoids the race by having the checkpoint script spawn every character itself and pivot it onto its checkpoint, with a 2 s respawn delay.
  - Evidence status: consider_but_test, low confidence, because no official source confirms this report. Test: Spawn a character with a saved checkpoint, with and without extra waits and with one versus several CharacterAdded handlers, and record whether the character is visible at the default SpawnLocation before it reaches the checkpoint.
  - Roblox Creator Documentation: Player.RespawnLocation makes the player respawn at a given SpawnLocation, which must be in Workspace and must be neutral or match the player's team. Prefer this for checkpoint spawns; custom spawning can move the character with PVInstance:PivotTo().
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased
- **Trade-off:** Taking over spawning gives control but conflicts with other scripts that also respawn characters.
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Player#RespawnLocation) [2](https://www.rocode.app/guides/roblox-obby-checkpoints)
- **Linked challenges:** `pairs_with` `ch_obby_checkpoint_stage_order`: Respawn placement depends on the stored stage.; `pairs_with` `fm_stray_spawn_location`: Default spawn placement can override intended spawn points.
- **Evidence prior:** single practitioner report, validity 0.56, novelty 0.6. Evidence status: consider_but_test (low confidence); official Roblox documentation was added in Wave 41; the earlier report remains unconfirmed.

### Kill bricks: delayed kills, R15 hitboxes, ForceField and moving hazards (`ch_roblox_kill_brick_touch`)
- **Symptom:** Players jump on lava and survive briefly, die without visibly touching, or survive because of a ForceField.
- **Fix:** Run kill logic on the server, set Humanoid.Health = 0 for instant kills, and if R15 hitboxes or animations delay or extend contact, weld an invisible touch detector under HumanoidRootPart.
- **Concrete settings & micro-insights:**
  - DevForum 'Kill Brick Sensitivity' (archived): players could hold jump on kill bricks without dying; replies blamed R15 hitboxes and animations, and suggested welding an invisible detector part below HumanoidRootPart.
  - Same thread: one reply said CanCollide false lets the character enter the brick; a later reply said CanCollide false does not necessarily remove the delay. Another said a working-but-delayed kill is latency, and handling it locally lowers latency but moves authority to the client.
  - RoCode kill brick guide: setting Humanoid.Health = 0 kills even through a ForceField, while Humanoid:TakeDamage does nothing while a ForceField is on, so spawn protection blocks damage bricks but not Health = 0 kills.
  - RoCode: a part that moves into a standing player may not fire Touched, so rising lava should check positions instead of relying on Touched. Use a server Script, not a LocalScript, so the death counts for everyone.
  - Damage bricks example: 20 damage per hit against default 100 health, with a half-second cooldown per player.
  - Evidence status: consider_but_test, low confidence, because no official source confirms this report. Test: Have an R15 character stand and jump on the kill brick, with and without a welded invisible detector under HumanoidRootPart, and measure the delay before death; repeat with a ForceField active using both TakeDamage and Health = 0.
  - Roblox Creator Documentation: Humanoid:TakeDamage() lowers Health only if the humanoid is not protected by a ForceField, and to damage a humanoid irrespective of any ForceFields present, set Humanoid.Health directly. SpawnLocation.Duration sets how long the spawn ForceField lasts, and a Duration of zero never creates it. The delayed-kill and R15 hitbox reports remain consider but test.
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased
- **Trade-off:** Bigger detectors or non-collidable bricks kill more reliably but can kill players who only brushed the hazard.
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Humanoid#TakeDamage) [2](https://create.roblox.com/docs/reference/engine/classes/SpawnLocation#Duration) [3](https://www.rocode.app/guides/roblox-kill-brick) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ForceField.yaml) [5](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/BasePart.yaml)
- **Linked challenges:** `pairs_with` `ch_obby_checkpoint_stage_order`: Death sends the player back to the stored checkpoint.; `pairs_with` `ch_hitbox_hurtbox_separation`: Hazard volumes, like hitboxes, should match what the player sees.
- **Evidence prior:** single practitioner report, validity 0.56, novelty 0.7. Evidence status: consider_but_test (low confidence); official Roblox documentation was added in Wave 42; the earlier report remains unconfirmed.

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
  - Roblox forum thread (December 2026, MacBook harvester capture): a separation script that steered NPCs through MoveTo fought the pathfinding module's own movement, so only one of the two took effect.
  - Solution reply: restore the pathfinding module's original movement and add a VectorForce on each NPC's HumanoidRootPart that pushes nearby NPCs apart, so waypoint following and separation act independently; the example used a radius of 5 and a strength of 18 to tune.
  - Evidence status: consider_but_test, low confidence, because no official source confirms this report. Test: Spawn about 150 horde NPCs toward one target, with collision groups that disable NPC-to-NPC collision and with separation applied as a VectorForce, and check whether they overlap, get flung away, or jitter.
- **Trade-off:** Strong separation spreads crowds but can push enemies away from the target or cause jitter; physics colliders separate naturally but cost more.
- **Sources:** [1](https://web.archive.org/web/2025/https://devforum.roblox.com/t/enemy-horde-ai-is-clumping-together/3244146) [2](https://forum.godotengine.org/t/thousands-of-2d-enemies-in-plain-gdscript-flat-arrays-a-counting-sort-grid-and-multimesh/146378)
- **Linked challenges:** `pairs_with` `ch_local_avoidance_rvo_orca_deadlocks`: Dense groups break reciprocal avoidance and need simpler pushing.; `pairs_with` `ch_horde_spatial_grid_data_layout`: Neighbor lookups for separation need a spatial grid.
- **Evidence prior:** single practitioner report, validity 0.56, novelty 0.72. Evidence status: consider_but_test (low confidence); the DevForum provenance link is kept as a reference.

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
- **Sources:** [1](https://create.roblox.com/docs/scripting/security/client-server-boundary) [2](https://cybermaxtools.com/how/roblox-tycoon-dropper-tutorial/) [3](https://www.rocode.app/guides/roblox-tycoon-script)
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
  - Evidence status: consider_but_test, low confidence, because no official source confirms this report. Test: Have two players touch one claim pad in the same moment, then have the owner leave and another player claim the plot, and check that only one owner is stored and the dropper produces ore at the single-loop rate.
- **Trade-off:** Resetting by recloning is simple and reliable but costs instantiation; partial resets risk leftover state like running loops.
- **Sources:** [1](https://cybermaxtools.com/how/roblox-tycoon-dropper-tutorial/) [2](https://www.rocode.app/guides/roblox-tycoon-script) [3](https://coddy.tech/learn/courses/roblox_game_factory_tycoon/free_the_factory) [4](https://web.archive.org/web/2025/https://devforum.roblox.com/t/reset-tycoon-when-a-player-leaves-the-game/2178846)
- **Linked challenges:** `pairs_with` `ch_tycoon_client_drop_cash_exploit`: Ownership and payout security go together.; `pairs_with` `ch_server_authoritative_validation`: Purchases are server-validated transactions.
- **Evidence prior:** single practitioner report, validity 0.56, novelty 0.74. Evidence status: consider_but_test (low confidence); the DevForum provenance link is kept as a reference.

### Simulator click loops: autoclickers and server-side click limits (`ch_simulator_click_rate_limit`)
- **Symptom:** Players earn currency far faster than a human can click, including while AFK.
- **Fix:** Make the click remote carry no numbers, have the server compute click value from server-owned stats, and enforce a per-player click rate limit on the server.
- **Concrete settings & micro-insights:**
  - RoCode simulator guide: a click sends nothing but the click; the server works out what it is worth. Count at most 15 clicks a second from the Click RemoteEvent and drop extras as autoclicker or loop spam.
  - Same guide: save the whole data table on a timer and when players leave, never on each click; Roblox allows each server 60 + 40 x players data store writes a minute.
  - DevForum autoclicker thread (archived): client-side detection can be bypassed, and click timing sent through remotes is distorted by latency. One reply suggested watching for consistent clicking over 5-10 seconds rather than clicks per second; another warned fast human clickers could be falsely banned.
  - Server rate limits cap the gain from autoclickers even if detection is bypassed.
- **Trade-off:** A strict cap can clip very fast legitimate clickers; detection can punish innocent players.
- **Sources:** [1](https://www.rocode.app/guides/roblox-simulator-game) [2](https://create.roblox.com/docs/scripting/security/client-server-boundary)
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
  - Evidence status: consider_but_test, low confidence, because no official source confirms this report. Test: Join a new player in the same moment the intermission timer reaches zero, repeatedly, and check that the round loop continues and does not stall for everyone.
  - Roblox Creator Documentation: Workspace:GetServerTimeNow() gives a synchronized server time for clients, server changes to attributes replicate to clients, and Players.PlayerRemoving fires right before a player leaves.
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased
- **Trade-off:** A single authoritative loop is robust but less flexible than event-driven phases.
- **Sources:** [1](https://cdn.jsdelivr.net/npm/roblox-skills@1.2.0/skills/roblox-game-systems/references/round-system.md) [2](https://create.roblox.com/docs/reference/engine/classes/Workspace#GetServerTimeNow) [3](https://create.roblox.com/docs/reference/engine/classes/Players#PlayerRemoving) [4](https://create.roblox.com/docs/onboarding/developers)
- **Linked challenges:** `pairs_with` `ch_queue_pad_teleport_flush`: Rounds often start from lobby queues.; `pairs_with` `ch_roblox_session_lock_shutdown`: Server lifecycle affects round state.
- **Evidence prior:** single practitioner report, validity 0.56, novelty 0.68. Evidence status: consider_but_test (low confidence); official Roblox documentation was added in Wave 41; the earlier report remains unconfirmed.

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

### Wave 6 challenge nodes (34)

Merged from the Wave 6 parallel research streams (December 29, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Queue pad counts a player twice, keeps a player who left, or starts with the wrong count (`ch_roblox_queue_pad_touch_membership_drift`)
- **Symptom:** The pad says 3/4 players but only two are standing on it, the countdown starts early, or a player who walked off is still counted.
- **Fix:** Resolve every touch to a Player through the character model, add the player to a set once, and remove by player rather than by part. Because TouchEnded only fires from physical simulation, poll on a short interval (or use a zone library) whether each queued character is still inside the pad volume, and drop players who left, died or disconnected.
- **Concrete settings & micro-insights:**
  - Roblox collisions docs: Touched can fire multiple times in quick succession from subtle physical collisions, such as a moving object settling or a multi-part model; the docs suggest a debounce attribute with a cooldown.
  - Roblox collisions docs: TouchEnded only fires as a result of physical simulation and will not fire when the part's Position or CFrame is explicitly set so it stops intersecting. A player moved off the pad by script (respawn, teleport to lobby spawn) can stay counted.
  - Roblox collisions docs model sample: a character is a multi-part model, so collisions are tracked per child BasePart; count distinct players, not touch events.
  - TeleportQueue README (MIT): the queue automatically removes a player who leaves the game, which covers disconnects but not stepping off a pad.
  - Self-check: in a Studio multi-client test, walk a client on and off the pad, reset the character on the pad, and move a queued character away by script; assert the server membership set equals the players whose root part is inside the pad bounds after each step.
- **Trade-off:** Polling adds a small recurring cost but removes dependence on missed exit events; pure event counting is cheaper but drifts.
- **Sources:** [1](https://create.roblox.com/docs/workspace/collisions) [2](https://raw.githubusercontent.com/mvyasu/TeleportQueue/main/README.md)
- **Linked challenges:** `pairs_with` `ch_queue_pad_teleport_flush`: Existing queue node covers flush failure and cleanup; this node covers pad membership.; `fails_via` `ch_roblox_queue_countdown_reset_on_change`: Wrong membership makes the countdown start or continue incorrectly.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.62.

### Queue countdown keeps running after someone leaves, or restarts constantly (`ch_roblox_queue_countdown_reset_on_change`)
- **Symptom:** The timer hits zero with too few players, the countdown text stays on screen after leaving the pad, or the countdown never finishes because it keeps resetting.
- **Fix:** Keep one server countdown per pad. Start it only when membership reaches the minimum; when membership falls below the minimum, cancel it and clear the display for everyone who was queued. Do not restart it on repeated Touched events from the same player. Replicate the end time (for example a pad attribute) so clients draw the countdown locally.
- **Concrete settings & micro-insights:**
  - Round-system reference used by the existing round node: recheck player count after the wait and return to waiting if below MIN_PLAYERS; the same rule applies to a pad countdown.
  - Roblox collisions docs: Touched fires multiple times in quick succession, so a countdown restarted inside Touched can be reset repeatedly by one player standing still.
  - TeleportQueue README (MIT): membership can be exposed with a tag and attribute on players so clients show who is queued together; a pad attribute with the countdown end time serves the same purpose for the timer.
  - DevForum threads on countdown reset and countdowns still showing after exit (topic ids 3065975 and 3890225) could not be opened because the DevForum host is blocked for this pass; their content is not used as evidence.
  - Self-check: scripted test with two clients: both enter, one leaves mid-countdown, assert the countdown is cancelled and the label clears; have one client stand still on the pad for the full countdown and assert it reaches zero exactly once.
- **Trade-off:** Cancelling on any drop is strict and fair but can delay starts in busy lobbies; allowing a short grace period is smoother but needs extra state.
- **Sources:** [1](https://create.roblox.com/docs/workspace/collisions) [2](https://raw.githubusercontent.com/mvyasu/TeleportQueue/main/README.md)
- **Linked challenges:** `pairs_with` `ch_round_intermission_late_join`: Same minimum-player recheck pattern as round intermissions.; `requires` `ch_roblox_queue_pad_touch_membership_drift`: Countdown logic depends on correct membership.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.55.

### Friends in a party end up in different match servers (`ch_roblox_party_split_across_servers`)
- **Symptom:** A player queues with friends but loads into a match without them.
- **Fix:** Collect party members on the server with Player.PartyId and SocialService:GetPlayersByPartyId, generate one ReservedServerId, and teleport all members in a single TeleportAsync call with that id. Retry failed members with the TeleportOptions returned by TeleportInitFailed, which target the same destination. Check that every member arrived on the destination.
- **Concrete settings & micro-insights:**
  - Roblox teleport docs: to teleport a whole group, use Player.PartyId with SocialService:GetPlayersByPartyId(); SocialService docs: GetPlayersByPartyId returns connected players whose PartyId matches, and party features are tested with the Studio Party Simulator or in the published experience.
  - Player docs: PartyId is an empty string when the player is not in a party.
  - Roblox TeleportService docs: no more than 50 players can be teleported with a single TeleportAsync call, and groups can only be teleported within a single experience.
  - TeleportService docs: the TeleportOptions given by TeleportInitFailed is a new object populated to retry to the exact same destination; for a group teleport, once a server has been chosen, the retry options use ServerInstanceId.
  - DataModel docs: players with different MatchmakingTypes cannot be in or teleport to the same server; MatchmakingType is only valid on the server DataModel.
  - GetJoinData returns Members, the UserIds teleported alongside the player, only if the player teleported as part of a group; the destination can compare it with the expected party.
  - Self-check: with the Party Simulator, queue a party of three and assert all three arrive with the same game.PrivateServerId; repeat with one member forced to fail and assert the retry lands on the same server.
- **Trade-off:** Teleporting the party together can make the party wait for its slowest member.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/teleport.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/SocialService.yaml) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Player.yaml) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/TeleportService.yaml) [5](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/DataModel.yaml) [6](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/teleport-private-servers.md)
- **Linked challenges:** `requires` `ch_roblox_reserved_server_id_reuse_arrival`: Party routing depends on a shared reserved server id.; `pairs_with` `ch_roblox_teleport_init_failed_retry`: Failed party members are retried to the same destination.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### Players stay in the lobby after the teleport screen, or a failed teleport is never retried (`ch_roblox_teleport_init_failed_retry`)
- **Symptom:** The loading screen flashes and the player is back in the lobby with no message, or the queue says teleporting forever.
- **Fix:** Wrap TeleportAsync in pcall and retry a limited number of times with a delay. Connect TeleportInitFailed on the server: wait longer for Flooded than for Failure, and do not retry invalid results such as GameNotFound or Unauthorized; instead report them and return the players to the queue or lobby. Restore queue and UI state for players who stay.
- **Concrete settings & micro-insights:**
  - Roblox teleport docs SafeTeleport sample: ATTEMPT_LIMIT = 5, RETRY_DELAY = 1 second, FLOOD_DELAY = 15 seconds; the pcall loop retries thrown errors up to the attempt limit.
  - Same sample, TeleportInitFailed handler: waits FLOOD_DELAY for Enum.TeleportResult.Flooded, RETRY_DELAY for Failure, and otherwise raises an error instead of retrying because the teleport is invalid.
  - Roblox teleport docs: even if a call succeeds and the teleport initiates, it can still fail at the last moment without throwing an error and leave the user in the server; that triggers TeleportInitFailed.
  - TeleportService docs: TeleportInitFailed fires on both client and server; if a group teleport fails, the event fires once per player.
  - TeleportResult enum: Success 0, Failure 1, GameNotFound 2, GameEnded 3, GameFull 4, Unauthorized 5, Flooded 6, IsTeleporting 7.
  - TeleportQueue README (MIT): after a successful flush, players who did not teleport remain in the queue; call RemoveAll if they should not stay.
  - Self-check: stub TeleportAsync to throw twice then succeed, and fire TeleportInitFailed with Flooded, Failure and GameNotFound; assert retry counts, the longer flooded wait, no retry for GameNotFound, and that players left behind are back in a known queue or lobby state.
- **Trade-off:** Automatic retries recover transient failures but can hammer a flooded service if the delay is too short.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/teleport.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/TeleportService.yaml) [3](https://robloxapi.github.io/ref/enum/TeleportResult.html) [4](https://raw.githubusercontent.com/mvyasu/TeleportQueue/main/README.md)
- **Linked challenges:** `pairs_with` `ch_queue_pad_teleport_flush`: Existing node notes failed teleporters remain queued.; `pairs_with` `ch_roblox_teleport_error_code_triage`: Player-facing error codes map to these results.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.58.

### Players report teleport error codes and the bot cannot tell a retryable failure from a broken destination (`ch_roblox_teleport_error_code_triage`)
- **Symptom:** Players say the portal shows an error code and they stay where they were.
- **Fix:** Map the code to its cause. If the same portal fails for everyone every time, check the destination place id, the destination access settings and request rate before retrying. Retry GameFull or flooded cases after a wait.
- **Concrete settings & micro-insights:**
  - Bloxodes player guide: codes 769 to 774 stop a move from happening and correspond to an unknown error, a missing destination, an ended server, a full server, a restricted place and too many requests.
  - Same guide: 770 points at a deleted or inactive place, 773 at a destination not open to outside teleports, 774 at a script firing teleport requests too fast; it cites a game that threw 770 because an installed free model teleported players to a dead place.
  - Roblox teleport docs: Allow Third Party Teleports controls teleports to games you do not own, and Access Control for Places controls players teleporting into your game.
  - The guide also says teleports do not run in Studio playtesting, which conflicts with current Roblox docs that say TeleportAsync can be tested in Studio Test and Team Test; follow the current official docs.
  - Self-check: scan scripts for hardcoded destination place ids and confirm each is in the experience's place list; flag client-side Teleport calls and loops that call TeleportAsync without a delay.
- **Trade-off:** Treating every failure as retryable hides configuration errors; treating every failure as permanent strands players after transient errors.
- **Sources:** [1](https://bloxodes.com/articles/how-to-fix-roblox-teleport-failed-errors) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/teleport.md) [3](https://robloxapi.github.io/ref/enum/TeleportResult.html)
- **Linked challenges:** `pairs_with` `ch_roblox_teleport_init_failed_retry`: Retry policy depends on the failure result.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.5.

### Players sent to the same reserved server land in different servers, or rejoining creates a new one (`ch_roblox_reserved_server_id_reuse_arrival`)
- **Symptom:** The second group of players arrives in an empty copy of the match, or a player rejoining a match ends up alone.
- **Fix:** Generate the ReservedServerId once on the server with HttpService:GenerateGUID(false), store it keyed by match or lobby id, and reuse that stored id for every later teleport to the same reserved server. On arrival, identify a reserved server by PrivateServerId ~= "" and PrivateServerOwnerId == 0.
- **Concrete settings & micro-insights:**
  - Roblox private server docs: the first teleport using a new ReservedServerId creates the server, and reusing the same ID routes subsequent teleports to that same server.
  - Same docs: persist the reserved server ID in a data store so it survives across sessions and servers; generate IDs on the server so clients cannot predict or control them.
  - Same docs: PrivateServerId matches the ReservedServerId supplied and stays constant across server instances for that reserved server; JobId is unique per running instance and changes when the server restarts.
  - Roblox teleport docs, Studio limits: ReservedServerId and PrivateServerId can differ in Team Test though they match in production; reuse the original ReservedServerId, not the destination's PrivateServerId. Reserved-server behavior should be confirmed in a published experience.
  - Same docs: ReserveServerAsync and ReservedServerAccessCode are legacy; ReserveServerAsync does not reserve a server in advance but generates a random GUID.
  - Self-check: static scan flags teleports that set ReservedServerId from game.PrivateServerId or a freshly generated GUID when a stored match id exists; published-experience test sends two waves of players with the stored id and asserts one shared PrivateServerId.
- **Trade-off:** Persisting ids needs cleanup of stale match records.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/teleport-private-servers.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/teleport.md)
- **Linked challenges:** `pairs_with` `ch_roblox_teleport_routing_fields_conflict`: Only one routing field may be set.; `pairs_with` `ch_reconnect_session_lock_stale_load`: Moving between servers also risks stale player data.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.66.

### Teleport throws an incompatible parameters error or sends players to the wrong kind of server (`ch_roblox_teleport_routing_fields_conflict`)
- **Symptom:** The teleport fails with an error in the output, or players returning from a match end up in someone's private server.
- **Fix:** Set exactly one routing field per teleport. Use ReservedServerId for developer-created reserved servers and VipServerId for player-purchased VIP servers. When returning players to a VIP server, carry that VIP id explicitly, because a reserved server's PrivateServerId is its own reserved id.
- **Concrete settings & micro-insights:**
  - TeleportService docs error table: Incompatible Parameters means conflicting teleport options were used; only one of ReservedServerId, VipServerId, ReservedServerAccessCode, ShouldReserveServer and ServerInstanceId may be set.
  - Private server docs: when no routing field is set, the engine chooses the destination, which can be a public server or, if the player recently joined a VIP server of that experience, that VIP server.
  - Same docs: a reserved server's game.PrivateServerId is its own reserved ID rather than the origin VIP server's, so carry the VIP id in teleport data or a data store for the return trip.
  - Same docs: VIP access is checked per player at connect time; players without access fail individually while the rest teleport, and TeleportInitFailed fires for them.
  - Self-check: static scan counts routing fields set on each TeleportOptions and flags more than one; playtest a reserved-server match started from a VIP server and assert returning players reach the intended server.
- **Trade-off:** Explicit routing is predictable but requires carrying ids between places.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/TeleportService.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/teleport-private-servers.md)
- **Linked challenges:** `pairs_with` `ch_roblox_reserved_server_id_reuse_arrival`: Reserved routing depends on reusing the id.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.6.

### Match settings or party info are missing or nil when players arrive (`ch_roblox_teleport_data_missing_or_stripped`)
- **Symptom:** The match starts in the wrong mode, or the server errors on arrival with an attempt to index nil.
- **Fix:** Treat TeleportData as optional: check it exists and contains each expected key, and fall back to data stored server-side (MemoryStore or DataStore keyed by reserved server id) for anything important. Send only plain value types; convert Instances to ids or paths. Never put secure data in teleport data.
- **Concrete settings & micro-insights:**
  - Player docs GetJoinData: TeleportData reflects the teleportData specified in the original teleport and is only present if teleportData was specified and a server calls the teleport function.
  - TeleportOptions docs: allowed types are primitives, value types such as Vector3 and CFrame, Enum items, and tables of those; Instances, connections, functions, SharedTable and types referencing engine state are removed before the teleport completes, and an error is written to the developer console.
  - Roblox teleport docs: teleport data is visible to the client and unencrypted; use data stores or memory stores for secure data such as currency or inventory.
  - GetJoinData Members lists the UserIds teleported alongside the player, only if the player teleported as part of a group.
  - No numeric size limit for teleport data was found in the TeleportOptions or teleport docs read for this pass.
  - Self-check: static scan flags arrival code that indexes GetJoinData().TeleportData without a nil check; test arrival with no teleport data, with an Instance inside the data, and with a normal payload.
- **Trade-off:** Server-side storage is safer but adds a read on arrival.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Player.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/TeleportOptions.yaml) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/teleport.md)
- **Linked challenges:** `pairs_with` `ch_roblox_reserved_server_id_reuse_arrival`: Reserved server id can key server-side match settings.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.6.

### Teleports work in one place but fail or are exploitable because they start on the client or access settings block them (`ch_roblox_teleport_client_call_or_access_settings`)
- **Symptom:** A portal does nothing in the live game, exploiters jump straight into a locked area, or friends joining each other land in the start place.
- **Fix:** Call TeleportAsync only from server scripts, triggered by server-side events or remotes validated on the server. Choose Access Control for Places deliberately: Secure within universe only suits places that exclusively use reserved servers.
- **Concrete settings & micro-insights:**
  - Roblox teleport docs: TeleportAsync can only be called from server scripts; client-side Teleport is deprecated and should not be used for new work.
  - Same docs: Secure within universe only allows non-start places to be joined only through server-initiated teleports within the game, and suits places that exclusively use reserved servers.
  - Same docs: Fully open lets players join any place through teleports from any game; otherwise friends joining a friend in a non-start place join the start place.
  - TeleportService docs error table: TeleportAsync called from Client is an error.
  - Self-check: static scan flags TeleportService calls in LocalScripts and client-triggered teleport remotes without server validation; review the access setting against whether match places are reserved-only.
- **Trade-off:** Secure access blocks convenient friend joins into match places.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/teleport.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/TeleportService.yaml)
- **Linked challenges:** `pairs_with` `ch_roblox_owned_part_exploit_surface`: Client authority is a recurring exploit surface.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.45.

### The same player is matched twice, or a queued player disappears from matchmaking (`ch_roblox_memorystore_queue_duplicate_match`)
- **Symptom:** A player gets two match assignments, or a player waits forever after matchmaking picked them.
- **Fix:** Give each ticket a unique id and record assignment state separately. Before matching, check the ticket is still eligible (not cancelled, not already assigned, party unchanged). Keep the lifecycle QUEUED, CLAIMED, ASSIGNED, TELEPORTING, ARRIVED, with timeouts that requeue or cancel, and mark arrival from the destination.
- **Concrete settings & micro-insights:**
  - Roblox memory store queue docs: the invisibility timeout (30 seconds by default) hides an item being processed; if it remains after the timeout it becomes visible again, so items can be processed more than once.
  - Same docs: remove items with the id returned by ReadAsync right after processing; all memory store calls are asynchronous network calls that can fail and should be wrapped in pcall.
  - Crux guide: make tickets idempotent, keep them compact, and assume a queue item can be delivered more than once over its lifetime.
  - Same guide: the anti-pattern is read queue, remove queue item, attempt teleport, teleport fails, player is lost; create the assignment first and only retire the claim when the player can be recovered.
  - Same guide: MessagingService delivery is best effort, so a message should mean check shared state now, not carry the only copy of the assignment; each source lobby can only teleport Player objects local to it.
  - Self-check: simulate a worker that reads tickets and crashes before removal; assert the ticket is processed again without creating a second match, and simulate a failed teleport and assert the player returns to QUEUED.
- **Trade-off:** Idempotent tickets and assignment records add storage and state transitions.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/memory-stores/queue.md) [2](https://crux.supercraft.host/blog/roblox-matchmaking-with-memorystore-and-reserved-servers)
- **Linked challenges:** `pairs_with` `ch_roblox_teleport_init_failed_retry`: Failed handoffs must requeue.; `pairs_with` `ch_matchmaking_skill_window_expansion`: Skill matching runs on top of the queue.; `same_root_cause` `fm_roblox_memorystore_queue_duplicate_processing`: MemoryStore queue items can be delivered again or expire, so matchmaking tickets need idempotent claiming.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.68.

### Players wait forever for a fair match, or matches are unfair because the skill window is fixed (`ch_matchmaking_skill_window_expansion`)
- **Symptom:** The queue never finds a match at odd hours, or a quick match pairs a beginner with an expert.
- **Fix:** Run matchmaking in periodic passes. Give each ticket a search radius based on wait time, widening in steps and finally accepting anyone. Keep the radius server-side. Relax minimum player counts only after a short wait.
- **Concrete settings & micro-insights:**
  - Nakama SBMM guide: example bands for a 1v1 duel are within 100 MMR under 5 s waited, 500 under 10 s, 1000 under 15 s, and anyone from 15 s; the processor runs once per matchmaker.interval_sec, 15 seconds by default.
  - Same guide: widening is done server-side so players cannot widen their own search or spoof a better match.
  - Edgegap matchmaker docs: expansions are keyed by seconds since ticket creation and must be lower than ticket expiration; its example widens skill difference from 50 to 150 at 30 s and 200 at 60 s, and allows 1-4 players at 180 s.
  - Same docs: if a partial match is possible shortly before expanding or expiring, the match is made with players in the same expansion stage.
  - Self-check: replay a recorded ticket pool through the matcher and assert no ticket waits past the last-resort threshold without matching when any opponent is available, and that early matches stay within the initial radius.
- **Trade-off:** Wider windows shorten waits but reduce match fairness.
- **Sources:** [1](https://heroiclabs.com/docs/nakama/guides/concepts/skill-based-matchmaking/llm.md) [2](https://docs.edgegap.com/learn/matchmaking/matchmaker-in-depth)
- **Linked challenges:** `trades_off_against` `ch_matchmaking_one_sided_acceptance`: Widening interacts with whose radius accepts the match.; `pairs_with` `ch_lobby_waiting_without_activity`: Long waits need lobby activity.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### A fresh player is pulled into a match far outside their skill range (`ch_matchmaking_one_sided_acceptance`)
- **Symptom:** A player who just queued is matched against someone much stronger or weaker.
- **Fix:** Decide explicitly whether acceptance is one-sided or mutual. For fair matches, require both tickets to accept the gap, or cap how far a last-resort ticket may reach toward fresh tickets. Also keep one ticket per player, since successive submissions can add tickets.
- **Concrete settings & micro-insights:**
  - Nakama SBMM guide: in its sample logic acceptance is one-sided; a 400-MMR player who waited two intervals accepts an 800-point gap that the 1200-MMR player, on a smaller radius, would refuse, and the match forms.
  - Same guide trace: a ticket that waited 15 s accepts anyone and matches a fresh ticket 2300 points away.
  - Same guide: submitting successive tickets adds a new ticket rather than replacing the last, so keep only the most permissive ticket per player.
  - Self-check: feed the matcher pairs with very different wait times and assert the skill gap of each match is within the stricter ticket's radius, unless the design explicitly allows one-sided acceptance.
- **Trade-off:** Mutual acceptance is fairer but increases waits for outliers.
- **Sources:** [1](https://heroiclabs.com/docs/nakama/guides/concepts/skill-based-matchmaking/llm.md)
- **Linked challenges:** `trades_off_against` `ch_matchmaking_skill_window_expansion`: Faster matching versus fairness.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### Players get bored or confused while waiting for a match (`ch_lobby_waiting_without_activity`)
- **Symptom:** Players alt-tab or leave during matchmaking, or start a match without knowing the mode.
- **Fix:** Show the maximum or estimated wait. Let players stay in the lobby or menus with chat, loadouts, practice or replays instead of a loading screen. If a wait ends without a full match, start with fewer players or bots only if the design accepts it.
- **Concrete settings & micro-insights:**
  - Awesomenauts postmortem (Joost van Dongen, Game Developer): before 2016 players waited in a loading screen until the match had 6 players, sometimes several minutes, with no interaction.
  - Same post: the old screen showed the maximum waiting time left; if the match was still not full it started with fewer players and added bots. In the new system the worst case until the next matchmaking round can be 7 minutes.
  - Same post: players disliked joining matches in progress because bots might already have lost ground; waiting before start rose to 2 minutes, then 4 minutes.
  - Black Shell Media: Brawlhalla used queue time as a practice round against AI; Call of Duty allowed loadout changes before the match and for 30 seconds after players are in the game lobby.
  - Self-check: verify the lobby shows a wait estimate or queue state, and that queued players can still move or open menus rather than being locked on a loading screen.
- **Trade-off:** Activities in the lobby can distract from the match start; interrupting them abruptly frustrates players.
- **Sources:** [1](https://www.gamedeveloper.com/design/entertaining-players-while-waiting-for-matchmaking) [2](https://blackshellmedia.com/2016/04/match-queue-time-not-dead-time/)
- **Linked challenges:** `pairs_with` `ch_matchmaking_skill_window_expansion`: Skill matching creates longer waits.; `pairs_with` `ch_backfill_late_join_disadvantage`: Joining in progress is the alternative to waiting.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.45.

### Every player gets their own server, or backfill never fills matches (`ch_backfill_min_players_one_splits_servers`)
- **Symptom:** Players queue for a multiplayer match but each ends up alone in an empty server.
- **Fix:** Set the minimum player count to the smallest group that should share a server, or enable backfill so allocated servers request more players. For backfill, prefer a large minimum that relaxes to a lower number after a short wait.
- **Concrete settings & micro-insights:**
  - Unity Matchmaker backfill docs: setting minimum players to 1 without backfill enabled allocates a separate server for every player, and those servers never request additional players.
  - Same docs: for backfilling it is not recommended to set the minimum to 1; set it large or equal to the maximum and relax it after a little while (at least four seconds). Example: 60 players initially, then after five seconds at least one player.
  - Self-check: read the matchmaking configuration and flag minimum players of 1 without backfill; in a test, queue three clients at once and assert they share a server.
- **Trade-off:** Higher minimums fill servers better but lengthen waits.
- **Sources:** [1](https://docs.unity.com/matchmaker/advanced-topics-backfill)
- **Linked challenges:** `pairs_with` `ch_backfill_ticket_lifecycle_stale`: Backfill depends on ticket upkeep.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Backfill sends players to dead servers, or servers stop receiving replacements (`ch_backfill_ticket_lifecycle_stale`)
- **Symptom:** A player joins a match that already ended, or a match stays short-handed after players leave.
- **Fix:** Have the game server approve its backfill ticket regularly, update it when players join or leave outside the matchmaker, create a new ticket when players leave and none exists, and delete it when the match is full.
- **Concrete settings & micro-insights:**
  - Unity Matchmaker backfill docs: the game server approves the backfill ticket every second to prove it is still running.
  - Same docs: if a backfill ticket isn't approved regularly, the Matchmaker automatically deletes it; unassigned tickets are put back into the pool.
  - Same docs: the game server must update the backfill ticket when a player leaves or joins outside Matchmaker, and delete it after the match is full.
  - Self-check: stop approvals in a test and assert the ticket disappears and no new players are routed to it; remove a player outside matchmaking and assert the ticket's player count updates.
- **Trade-off:** Frequent approvals add requests but keep tickets accurate.
- **Sources:** [1](https://docs.unity.com/matchmaker/advanced-topics-backfill)
- **Linked challenges:** `pairs_with` `ch_backfill_min_players_one_splits_servers`: Backfill configuration.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Late joiners or respawning players die instantly even though spawn protection seems on (`ch_roblox_late_join_spawn_protection_bypass`)
- **Symptom:** A player appears in a match and is killed right away, although a shield effect was expected.
- **Fix:** Route all weapon and hazard damage through Humanoid:TakeDamage, or check for a ForceField before applying damage. Set SpawnLocation.Duration for the intended protection, and give late joiners a protected spawn away from active fighting.
- **Concrete settings & micro-insights:**
  - SpawnLocation docs: Duration is the time a ForceField is applied to a character spawning there; default 10 seconds; if Duration is zero the ForceField is never created.
  - ForceField docs: it protects Humanoids only from damage dealt through Humanoid:TakeDamage(); Humanoids can still be damaged by setting Humanoid.Health directly, so use TakeDamage while accounting for force field protection.
  - SpawnLocation docs: if multiple eligible spawns are available, a random one is chosen, and players may spawn on top of each other if they spawn right after one another.
  - Self-check: scan weapon and hazard scripts for direct Health assignment or subtraction; in a test, spawn a player, deal damage through each damage path during protection, and assert Health is unchanged until the ForceField ends.
- **Trade-off:** Longer protection prevents spawn kills but lets protected players act aggressively.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/SpawnLocation.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ForceField.yaml)
- **Linked challenges:** `pairs_with` `ch_round_intermission_late_join`: Late joiners enter running rounds.; `pairs_with` `ch_roblox_kill_brick_touch`: Hazards must respect protection too.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.64.

### Players added to a match in progress start behind and complain (`ch_backfill_late_join_disadvantage`)
- **Symptom:** A player joins mid-match on the losing side and quits.
- **Fix:** Prefer full matches at start for competitive modes; if backfill is used, place late joiners on the smaller team, protect their spawn, and avoid dropping them into a nearly finished match.
- **Concrete settings & micro-insights:**
  - Awesomenauts postmortem: the developers expected starting with bots and adding players later to be fun, but players saw joining a match in progress as a disadvantage because bots might have lost ground; matchmaking became the top complaint.
  - Unity Matchmaker backfill docs: backfill can start a match faster without all required players, or keep a steady number of players as players leave.
  - Spawn protection details for Roblox are in the spawn protection node.
  - Self-check: simulate a player leaving mid-match and a backfill join; assert the joiner is placed on the smaller team and has spawn protection.
- **Trade-off:** Backfill keeps matches full but can feel unfair to joiners or to teams receiving weaker replacements.
- **Sources:** [1](https://www.gamedeveloper.com/design/entertaining-players-while-waiting-for-matchmaking) [2](https://docs.unity.com/matchmaker/advanced-topics-backfill)
- **Linked challenges:** `pairs_with` `ch_roblox_late_join_spawn_protection_bypass`: Protection for late joiners.; `trades_off_against` `ch_lobby_waiting_without_activity`: Waiting for full matches versus joining in progress.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.77, novelty 0.5.

### Car is launched into the air after a respawn, teleport or moving platform (`ch_raycast_vehicle_suspension_teleport_damper_kick`)
- **Symptom:** After respawning or being teleported, the car jumps or flips for no visible reason.
- **Fix:** Measure compression speed from the velocity of the body at the contact point relative to the ground, not from the change of spring length. Reset suspension history when teleporting the vehicle.
- **Concrete settings & micro-insights:**
  - Vehicle Fundamentals spring and damper docs (MIT-0): a teleport, respawn or lifting platform changes spring length in one step by a lot; measured from spring length, that is a huge compression speed and a damper kick that throws the car into the air.
  - Same docs: the controller uses the velocity of the body at the contact point minus the ground's velocity there.
  - Godot forum Halo vehicle thread: a helper fixed the suspension velocity calculation to metres per second, noting the earlier version probably made suspension frame-rate dependent.
  - Self-check: teleport the vehicle onto flat ground in a test and assert vertical velocity stays near zero for the next second; repeat onto a moving platform.
- **Trade-off:** Velocity-based damping needs correct relative ground velocity on moving platforms.
- **Sources:** [1](https://vehicle-fundamentals.prototypeeverything.com/suspension/spring-damper/) [2](https://forum.godotengine.org/t/how-can-i-make-halo-like-vehicle-physics/112349.json)
- **Linked challenges:** `pairs_with` `ch_raycast_vehicle_high_speed_pitch_bounce`: Both come from how compression speed is measured.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.7.

### Fast car bounces or wheels leave the road on flat ground, or suspension misbehaves in loops (`ch_raycast_vehicle_high_speed_pitch_bounce`)
- **Symptom:** At high speed the car starts hopping on flat road, or behaves oddly on loops.
- **Fix:** At high speed remove the road-speed component along the body before measuring compression speed; on non-level ground blend to the exact speed at which the ray to the ground shortens, clamping the divisor for rays grazing edges.
- **Concrete settings & micro-insights:**
  - Vehicle Fundamentals: at 300 km/h, 0.5 degrees of pitch adds 0.7 m/s; in Unity a 600 kg single-seater pitched by 0.5 degrees at 300 km/h got 11,400 N of suspension force instead of 6,100 N.
  - Same docs: the share removed is 0 up to 35 m/s (about 125 km/h) and 1 from 42 m/s (about 150 km/h); below 125 km/h the part stays because braking and drifting are tuned with it.
  - Same docs: in a loop the road curves under the front and rear wheels by 5-10 degrees; blend from the strut's own speed up to 3 degrees of slope to the exact speed from 10 degrees, dividing by at least 0.25.
  - Self-check: drive the vehicle at top speed over flat ground and record chassis vertical velocity; assert no growing oscillation; repeat in a loop section.
- **Trade-off:** Removing the along-road part changes braking and drift feel if applied at low speed.
- **Sources:** [1](https://vehicle-fundamentals.prototypeeverything.com/suspension/spring-damper/)
- **Linked challenges:** `pairs_with` `ch_raycast_vehicle_suspension_teleport_damper_kick`: Compression speed measurement.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.72.

### Car floats, sinks or wheels lose contact because suspension rays hit the wrong thing (`ch_raycast_vehicle_ray_hits_own_body_or_stale_aabb`)
- **Symptom:** The car sits at the wrong height, wheels flicker between grounded and airborne, or the car falls through ramps.
- **Fix:** Exclude the chassis and its colliders from wheel rays and return the nearest remaining hit on ground layers. Update static body AABBs after placing them, and use boxes or trimeshes rather than rotated planes for ground.
- **Concrete settings & micro-insights:**
  - Rapier vehicle controller docs: strongly recommended to exclude the chassis from the ray-casts, otherwise the ray might hit it and be misinterpreted as the floor; the Bevy plugin always excludes chassis colliders.
  - Vehicle Fundamentals raycast docs: the ray starts inside the car's own collider, so skip the vehicle's own body and triggers and return the nearest remaining hit; only ground layers should be tested, not triggers, pickups or the camera.
  - Raycast RC Car README (MIT): rays fail against rotated CANNON.Plane bodies; a body's AABB is computed once at construction, and position.set() afterwards leaves it stale so rays are broadphase-culled; call body.updateAABB().
  - Same README: CANNON.Trimesh only collides with spheres and planes, so a box chassis needs embedded corner spheres to hit trimesh walls.
  - Self-check: at spawn, assert every wheel reports contact on flat ground and the ride height is within expected travel; log any wheel ray whose hit belongs to the vehicle.
- **Trade-off:** Filtering adds setup but prevents subtle contact bugs.
- **Sources:** [1](https://rapier.rs/docs/user_guides/bevy_plugin/vehicle_controller) [2](https://vehicle-fundamentals.prototypeeverything.com/suspension/raycast/) [3](https://raw.githubusercontent.com/icurtis1/raycast-vehicle/main/README.md)
- **Linked challenges:** `pairs_with` `ch_godot_vehicle_edge_bounce_and_sideways_wheels`: Wheel contact problems in engine vehicles.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### Unity car sinks, bottoms out or wobbles after changing its mass (`ch_unity_wheelcollider_mass_suspension_mismatch`)
- **Symptom:** The car sits on the ground with no suspension travel, or bounces excessively after a mass change.
- **Fix:** Keep the Rigidbody mass near 1500 kg, or scale spring and damper by the same proportion as the mass change.
- **Concrete settings & micro-insights:**
  - Unity wheel collider suspension manual: default Spring is 35000 and Damper 4500, assuming total mass 1500 kg; for mass 15 use 350 and 45.
  - Same manual: default target position is 0.5; typical values are between 0.3 and 0.7.
  - Self-check: read Rigidbody mass and wheel spring/damper; flag ratios far from the documented proportion; drop the car from a small height and assert it settles without bottoming out.
- **Trade-off:** Scaling keeps behavior but realistic values depend on the vehicle.
- **Sources:** [1](https://docs.unity3d.com/Manual/wheel-colliders-suspension.html)
- **Linked challenges:** `pairs_with` `ch_vehicle_suspension_rest_sag_and_damping_ratio`: Mass-based starting values.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.55.

### Suspension is too soft and bobs, or too stiff and harsh, and ride height is wrong (`ch_vehicle_suspension_rest_sag_and_damping_ratio`)
- **Symptom:** The car bobs like a boat, slams to the ground, or sits too low or too high.
- **Fix:** Start from mass: choose spring stiffness so the standing car sinks to about half its travel, set damping from the damping ratio, and recompute when mass changes (for example when players sit in a Roblox vehicle).
- **Concrete settings & micro-insights:**
  - Vehicle Fundamentals: starting spring k = (m/n) * 2g / travel, damping c = k/10; damping ratio below about 0.2 keeps bouncing, around 0.3-0.5 settles after one swing, at 1 settles without overshoot and feels stiff; the rule lands near 0.35.
  - Godot forum Halo vehicle thread: a rest length of 50% gives a maximum spring output of 1/(1-0.5) = 2 times the supported weight, while 90% gives 10 times; too high stiffness made the vehicle sit at the wrong fraction of ray length.
  - Roblox raycast suspension script (no license found, not adopted): recomputes stiffness from AssemblyMass after occupants change, with normal damping ratio 0.8.
  - Self-check: let the car settle on flat ground and assert compression is near the target sag and vertical oscillation decays within about one swing.
- **Trade-off:** Stiffer springs respond faster but transmit bumps.
- **Sources:** [1](https://vehicle-fundamentals.prototypeeverything.com/suspension/spring-damper/) [2](https://forum.godotengine.org/t/how-can-i-make-halo-like-vehicle-physics/112349.json)
- **Linked challenges:** `pairs_with` `ch_unity_wheelcollider_mass_suspension_mismatch`: Mass scaling.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### Godot vehicle bounces or flips on floor edges, or wheels keep working when the car is on its side (`ch_godot_vehicle_edge_bounce_and_sideways_wheels`)
- **Symptom:** The car randomly jumps when driving over seams in the floor, or flips itself back over like a hovercraft.
- **Fix:** Check ground collision seams, tune damping, and consider a custom raycast vehicle on RigidBody3D when the built-in vehicle misbehaves. Disable wheel forces when the suspension direction is not roughly aligned with the contact normal so wheels on their sides do not push.
- **Concrete settings & micro-insights:**
  - Godot VehicleWheel3D and VehicleBody3D class docs: this class has known issues and isn't designed to provide realistic 3D vehicle physics; custom integration with another PhysicsBody3D may be needed.
  - Godot forum (4.2): a VehicleBody3D bounced or flipped when wheels ran over edges in the static body floor; the reporter found compression/relaxation damping above 2 helped, but not completely.
  - Godot forum Halo vehicle thread: raycast wheels continue to function on their sides, which tends to flip the vehicle back over and feels like a hovercraft.
  - VehicleWheel3D docs: suspension_max_force should be higher than a quarter of the vehicle mass or the spring will not carry the weight; wheel_roll_influence 1.0 resists body roll.
  - Self-check: drive across a floor made of adjacent colliders and record vertical velocity spikes; tip the car onto its side and assert it does not right itself through wheel forces.
- **Trade-off:** Custom vehicles take more work but avoid built-in limitations.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/VehicleWheel3D.xml) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/VehicleBody3D.xml) [3](https://forum.godotengine.org/t/wheel3d-suspension-vs-edges/75613.json) [4](https://forum.godotengine.org/t/how-can-i-make-halo-like-vehicle-physics/112349.json)
- **Linked challenges:** `pairs_with` `ch_raycast_vehicle_ray_hits_own_body_or_stale_aabb`: Ray contact issues.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.62.

### Arcade car snaps sideways on landing or ramp compression, or tall vehicles tip over in turns (`ch_arcade_vehicle_landing_grip_snap_and_rollover`)
- **Symptom:** After a jump the car suddenly jerks sideways, or a truck or bus tips over when turning.
- **Fix:** Cap lateral grip by wheel load and fade grip back in after landing. Add anti-roll forces on tall vehicles, and lower the center of gravity where possible.
- **Concrete settings & micro-insights:**
  - Raycast RC Car source (MIT): lateral grip is capped at gripLoadCap (2) times static wheel load; after airborne time over 0.15 s, grip starts at landingGripFactor 0.4 and fades back over landingGripTime 0.35 s.
  - Same source: without this, suspension force spikes on landings and ramp compressions multiply into lateral grip and the car snaps to the wheel direction on touchdown.
  - Vehicle Fundamentals anti-roll docs: shipped minibus and box truck use 70,000-200,000 N/m anti-roll; in full lock at 25 to 60 km/h both tipped repeatedly before bars, with bars the truck never tipped and the minibus only with handbrake.
  - Godot VehicleBody3D docs: the origin is the center of gravity and is usually kept low to make the vehicle more grounded.
  - Self-check: jump the car and land while steering; assert lateral velocity change on touchdown stays bounded; drive tall vehicles through full-lock turns at several speeds and assert no rollover.
- **Trade-off:** Grip caps and anti-roll make handling more forgiving but less realistic.
- **Sources:** [1](https://raw.githubusercontent.com/icurtis1/raycast-vehicle/main/src/Vehicle.js) [2](https://vehicle-fundamentals.prototypeeverything.com/suspension/anti-roll-bar/) [3](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/VehicleBody3D.xml)
- **Linked challenges:** `pairs_with` `ch_arcade_handbrake_drift_spin_assist`: Arcade assists.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.66.

### Keyboard players spin out when drifting, or drifts end immediately (`ch_arcade_handbrake_drift_spin_assist`)
- **Symptom:** The car spins around when the player holds the handbrake, or a drift straightens as soon as they counter-steer.
- **Fix:** Release the handbrake as the slide approaches the angle counter-steering can still catch, scaled by speed and hold time. Keep rear side grip while spinning under drive during a held drift, and reduce counter-steer straightening while the player holds throttle in a drift.
- **Concrete settings & micro-insights:**
  - Vehicle Fundamentals handbrake drift: catch angle 30 degrees, let-go band 10 degrees, slide taken 0.2 s ahead; at 35 degrees the rear-wheel-drive coupe spun again at 120 km/h; limit starts at 50 km/h and is full from 80 km/h; held longer than 0.8 s it gives way and is gone at 1.5 s.
  - Vehicle Fundamentals drift hold: held drifts lasted about 6 s instead of 0.6 s on its key-driven drift grid; a hold angle of 45 degrees or a steeper gain spun more cars.
  - Vehicle Fundamentals: keyboard and fully pressed triggers are switches, so WASD driving spins wheels and locks brakes.
  - Raycast RC Car README: lower frictionSlip means more drifty.
  - Self-check: script a half-second handbrake pull with counter-steer at 80-120 km/h and assert the car does not spin past the catch angle; hold throttle and counter-steer in a drift and measure drift duration.
- **Trade-off:** Assists make drifting accessible but reduce manual control for skilled players.
- **Sources:** [1](https://vehicle-fundamentals.prototypeeverything.com/llms-full.txt) [2](https://raw.githubusercontent.com/icurtis1/raycast-vehicle/main/README.md)
- **Linked challenges:** `pairs_with` `ch_arcade_vehicle_landing_grip_snap_and_rollover`: Arcade stability assists.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.64.

### Car shakes or creeps while standing still (`ch_raycast_wheel_low_speed_jitter`)
- **Symptom:** The parked car trembles or slowly slides.
- **Fix:** Switch to a simple model at very low speed that cancels the remaining velocity, and stop wheel spin when braking torque exceeds net torque at low angular speed.
- **Concrete settings & micro-insights:**
  - nani-raycast-wheel source (MIT, Godot 4.1.2): switches to a simpler tire model when abs(forward_vel) < 0.1 and abs(lateral velocity) < 0.1 to suppress shaking caused by equation divergence; low-speed lateral force becomes -lateral velocity / delta * wheel mass.
  - Same source: if abs(angular velocity) < 5 and brake torque exceeds net torque, angular velocity is set to 0.
  - Self-check: leave the car stationary on flat ground and on a slope for several seconds and assert position drift and velocity stay near zero.
- **Trade-off:** Low-speed clamps can make slow maneuvers feel sticky.
- **Sources:** [1](https://raw.githubusercontent.com/tokyogeometry/nani-raycast-wheel/main/nani_raycast_wheel.gd)
- **Linked challenges:** `pairs_with` `ch_godot_circle_corner_drift_zero_velocity`: Low-speed drift in physics bodies.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Online fighting match desyncs after rollbacks: stun, hitstop or facing differs between players (`ch_fighting_rollback_unsaved_combat_state`)
- **Symptom:** In online matches one player sees a hit that the other does not, or the game drifts apart after lag spikes.
- **Fix:** Keep combat state in plain saved fields counted in integer frames. Mark stun and hitstop counters as rollback state. Avoid engine physics, timers, latent actions and unseeded randomness inside the simulation, and run the simulation on fixed frames.
- **Concrete settings & micro-insights:**
  - Rollback Core README (MIT, UE5): example fighter marks HitstunFramesRemaining, Health, Velocity and FacingDirection as SaveGame so they are captured and restored on every rollback.
  - Same README determinism rules: unsafe items include CharacterMovementComponent, Chaos physics on the rolled-back actor, latent Blueprint actions, Delay, FTimerManager callbacks, unseeded Rand, FDateTime::Now, async loads gating gameplay, and float ops depending on rounding mode; use integer-tick countdowns and seeded streams.
  - coherence docs: pitfalls include running simulation in Update, coroutines or system time, Unity physics, unsynced RNG seeds, non-symmetrical processing such as spawn order, and floats across platforms; use fixed simulation frames.
  - Rollback Core defaults: fixed tick 60 Hz, max rollback depth 12 frames.
  - Self-check: run a rollback sync test that rolls back and resimulates every frame and compares checksums; a mismatch points to unsaved state. Existing rollback determinism node covers the general checklist.
- **Trade-off:** Saving more state is safer but costs memory and time per frame.
- **Sources:** [1](https://raw.githubusercontent.com/gregorik/Rollback-Core/main/README.md) [2](https://docs.coherence.io/manual/advanced-topics/competitive-games/determinism-prediction-rollback)
- **Linked challenges:** `pairs_with` `ch_rollback_determinism`: General rollback determinism checklist in D12.; `pairs_with` `ch_rollback_state_scope_and_serialization`: State scope for rollback saves.; `same_root_cause` `fm_lockstep_iteration_order_and_input_desync`: Determinism depends on every piece of simulation state being saved and ordered the same way.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Frame data in the game disagrees with the design sheet or between testers (`ch_fighting_frame_data_counts_off_by_one`)
- **Symptom:** A move listed as safe gets punished, or testers report different frame numbers for the same move.
- **Fix:** Pick one counting convention, document it in the frame data export, and compute startup, active, recovery, hitstun and blockstun from integer simulation frames. Measure advantage from the end of hitstop.
- **Concrete settings & micro-insights:**
  - Mak'gora fighting-game design reference (MIT): a frame is 1/60 s; many communities count the first active frame inside startup, so 8-frame startup hits on its 8th frame; zero-based exports exist, so state the convention.
  - Same reference: frame advantage A = S - R measured from the end of hitstop; hitstop frames sit outside startup, active and recovery.
  - Same reference: timing alone does not make a punish or link; the follow-up must also reach after pushback.
  - Self-check: a frame-data dump from the running game records the first frame each hitbox is active and compares it with the design table under the declared convention.
- **Trade-off:** Conventions differ across communities; consistency matters more than which one.
- **Sources:** [1](https://raw.githubusercontent.com/tompassarelli/makgora/main/docs/design/fighting-games.md)
- **Linked challenges:** `pairs_with` `ch_attack_phase_frame_data`: D06 covers frame data conventions and fixed-update hitboxes.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.45.

### Inputs pressed slightly early are dropped, or buffered inputs cause unintended moves (`ch_fighting_input_buffer_window_bounds`)
- **Symptom:** Combos drop even when the player pressed in time, or a special comes out when the player wanted a normal.
- **Fix:** Buffer inputs for a few frames and consume them once. Keep required ordinary-play timings at several frames, and resolve motion conflicts with explicit priorities.
- **Concrete settings & micro-insights:**
  - Mak'gora execution windows reference (MIT): adopted input buffer bounds 4 to 10 frames at 60 fps, citing Strive 5, SFV smallest 5, Tekken 8, Ultimate 9 and Brawl 10; several of those figures are marked secondary in the source.
  - Same reference: required ordinary-play inputs have at least 3 accepted frames; reaction-based options have at least 15 frames after the first visible cue.
  - Same reference: visual reaction about 190 to 250 ms is 11 to 15 frames before display and input latency.
  - Existing fighting buffer node: SF6 universal buffer for links and wakeup reversals is 5 possible frames.
  - Self-check: automated input playback presses the follow-up 1 to 10 frames early and records which offsets produce the move; assert the window matches the design value and no unintended move appears.
- **Trade-off:** Longer buffers help beginners but can cause ghost inputs.
- **Sources:** [1](https://raw.githubusercontent.com/tompassarelli/makgora/main/docs/design/execution-windows.md)
- **Linked challenges:** `pairs_with` `ch_fighting_input_buffer_leniency`: Existing fighting buffer node.; `pairs_with` `ch_combat_input_buffer_windows`: Combat buffers in D06.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.45.

### Hits feel weak, or hitstop feels like lag or freezes the whole online match (`ch_fighting_hitstop_duration_and_scope`)
- **Symptom:** Hits feel like the weapon passes through, or the game stutters on every hit.
- **Fix:** Freeze only the fighters involved for a few 60 Hz frames, restore state exactly, and cap maximum freeze length. Count hitstop in simulation frames so rollback can save it.
- **Concrete settings & micro-insights:**
  - valdemird hitstop article: about 50 ms per hit, 3 frames at 60 fps, and 90 ms for a finisher; past 120 ms it feels like a hitch; two hits on the same tick do not add up.
  - godot-hitstop README (MIT): durations are in 60 Hz frames so 4 means 67 ms at any frame rate; default max_frames cap 12; drive_manually and advance(delta) run it on a custom clock for replays, lockstep games and tests.
  - Self-check: log hitstop length per hit in frames and flag values above the cap; in rollback tests, assert hitstop counters are restored identically after resimulation.
- **Trade-off:** Longer hitstop feels heavier but slows fast combat.
- **Sources:** [1](https://valdemird.com/blog/hit-confirm-hitstop/) [2](https://raw.githubusercontent.com/Cobo-Makes-Games/godot-hitstop/main/README.md)
- **Linked challenges:** `pairs_with` `ch_hitstop_scope_and_duration`: D06 covers hitstop scope and duration in depth.; `pairs_with` `ch_fighting_rollback_unsaved_combat_state`: Hitstop counters must be rollback state.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.4.

### Jumpscare plays several times in a row, or plays again when the player respawns or re-enters (`ch_horror_scare_trigger_repeat_fires`)
- **Symptom:** The monster pops out two or three times at once, or the same scare repeats every time the player walks back.
- **Fix:** Resolve touches to the player, gate the scare with a per-player or per-trigger fired flag, and debounce repeated touch events. Decide explicitly whether the scare resets on respawn or checkpoint reload.
- **Concrete settings & micro-insights:**
  - Roblox collisions docs: Touched can fire multiple times in quick succession from subtle collisions or multi-part models; a debounce cooldown is suggested.
  - Horror level design article (Jared Mitchell): a scare tied to a mechanic makes players anticipate it later, so limit using that specific loop to once or twice a game.
  - Self-check: walk a test character through each scare trigger, back out and in again, and respawn; assert each scare plays at most the designed number of times and never overlaps itself.
- **Trade-off:** One-shot scares are predictable on replay; repeatable scares need cooldowns.
- **Sources:** [1](https://create.roblox.com/docs/workspace/collisions) [2](https://www.gamedeveloper.com/design/creating-horror-through-level-design-tension-jump-scares-and-chase-sequences)
- **Linked challenges:** `pairs_with` `ch_roblox_queue_pad_touch_membership_drift`: Same multi-fire touch behavior.; `pairs_with` `ch_horror_scare_placement_in_gameplay_loop`: Where scares belong.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.58.

### Scares feel cheap or stop working after the first time (`ch_horror_scare_placement_in_gameplay_loop`)
- **Symptom:** Playtesters laugh at scares or say they saw them coming.
- **Fix:** Introduce each interaction safely first, then place the scare while the player is busy solving or expecting a reward. Use each setup sparingly and vary the mechanic.
- **Concrete settings & micro-insights:**
  - Jared Mitchell (Game Developer): jump scares were triggered when the player was trying to achieve a goal or anticipating a reward, in loops already established, such as Outlast's second narrow gap.
  - Same article: limit using a specific loop to once or twice a game; more mechanics allow more setups.
  - Chris Pruett (Dead Secret): one or two startling events early are enough to put players on their toes; too many pop-out scares release tension prematurely.
  - Self-check: list scare triggers and the mechanic each interrupts; flag scares on a mechanic never shown safely first and mechanics reused for scares more than twice.
- **Trade-off:** Scripted scares are reliable but predictable on replay.
- **Sources:** [1](https://www.gamedeveloper.com/design/creating-horror-through-level-design-tension-jump-scares-and-chase-sequences) [2](https://www.gamedeveloper.com/design/the-mechanics-of-tension)
- **Linked challenges:** `pairs_with` `ch_horror_tension_release_pacing`: Existing horror pacing node.; `pairs_with` `ch_horror_scare_trigger_repeat_fires`: Trigger implementation.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.5.

### Horror exhausts players with no safe place, or safe rooms stop feeling safe by accident (`ch_horror_safe_room_trust_and_relief`)
- **Symptom:** Players quit because it never lets up, or enemies wander into the save room.
- **Fix:** Provide safe spaces with clear cues (music, lighting) where enemies cannot attack. Keep enemies and damage out of them unless a deliberate one-time violation is designed.
- **Concrete settings & micro-insights:**
  - Goomba Stomp: Resident Evil save rooms let players breathe; without quiet valleys between terrifying peaks players switch off. Hiding places such as lockers give shorter breaks and can be discovered.
  - Chris Pruett (Dead Secret): removed the concept of a safe room so the antagonist could appear anywhere, at least as the player should believe.
  - Mason Smith (FAITH), quoted in Game Developer's horror lessons: identify spaces the player considers safe and invade them, but find those moments.
  - Self-check: during automated or bot playthroughs, record damage events and enemy entries inside safe-room volumes; flag any not marked as a designed violation.
- **Trade-off:** Fewer safe rooms raise dread but risk burnout.
- **Sources:** [1](https://goombastomp.com/safe-spaces-in-horror-games/) [2](https://www.gamedeveloper.com/design/the-mechanics-of-tension) [3](https://www.gamedeveloper.com/design/10-horror-game-design-tips)
- **Linked challenges:** `pairs_with` `ch_horror_tension_release_pacing`: Tension and release pacing.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.77, novelty 0.5.

### Chase sequence feels flat or unfair (`ch_horror_chase_without_prior_threat_or_route_choice`)
- **Symptom:** Playtesters say the chase is boring, or they die at dead ends they could not know about.
- **Fix:** Introduce the monster as an obstacle before the chase. Preview the route before the chase, or use branching paths that rejoin without dead ends, and add optional actions such as closing or blocking doors.
- **Concrete settings & micro-insights:**
  - Jared Mitchell: The Cursed Forest's chase failed partly because the monster was not an obstacle before the chase and there was only one path forward.
  - Same article: Amnesia's water chase has two choice points whose paths converge, adding stress without adding difficulty; SOMA previews the level but discourages exploration.
  - Same article: Outlast's chase lets players block doors, creating risk/reward for going back.
  - Self-check: verify each chase monster appears in a non-chase encounter earlier; check chase routes for dead ends not seen before the chase.
- **Trade-off:** More route choices add stress but need layout work.
- **Sources:** [1](https://www.gamedeveloper.com/design/creating-horror-through-level-design-tension-jump-scares-and-chase-sequences)
- **Linked challenges:** `pairs_with` `ch_horror_scare_placement_in_gameplay_loop`: Scare and chase setup.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.55.

### Wave 6 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Queue pads: track queued players in an explicit set keyed by player; Touched can fire repeatedly and TouchEnded does not fire when a part is moved by setting CFrame, so reconcile membership against the pad volume.
- Teleports: pcall TeleportAsync and retry up to 5 times with 1 s delay; on TeleportInitFailed wait 15 s for Flooded and 1 s for Failure, and do not retry invalid results.
- Reserved servers: reuse the original ReservedServerId; PrivateServerId matches it in production but can differ in Team Test; set only one routing field.
- TeleportData is present only if set by a server teleport; disallowed types are removed; keep secure data in data stores.
- MemoryStore queue reads are at-least-once; make tickets idempotent and track arrival separately from removal.
- Spawn protection: SpawnLocation.Duration defaults to 10 s, and ForceField only blocks Humanoid:TakeDamage.
- Vehicles: measure suspension compression speed from contact-point velocity, exclude the chassis from wheel rays, scale Unity WheelCollider spring and damper with mass (defaults assume 1500 kg).
- Fighting: save hitstun, blockstun and hitstop counters as rollback state; declare the frame counting convention.
- Horror: scare triggers need one-shot flags; safe rooms should not admit enemies unless a violation is designed.

### Wave 7 challenge nodes (4)

Merged from the Wave 7 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A shot or tracker follows the wrong enemy because removing an enemy swaps another into its array slot (`fm_swap_remove_changes_enemy_index`)
- **Symptom:** The shot was aimed at one enemy, then flies toward a different one.
- **Failure class:** script_errors
- **Root cause:** A packed array that fills a hole by moving the last element changes the index of a surviving element. Any saved index then refers to a different object.
- **Fix:** Do not store an enemy's array index across time if removal uses swap-with-last. Store a stable id, and look up the current index when the shot needs the target.
- **Signals:** swaps the last one into its slot; index can change
- **Self-check (runtime):** Fire a homing shot, kill a different enemy that causes a swap, and assert the shot still tracks the original target id. Pass when: The shot's target id is unchanged after unrelated removals.
- **Concrete settings & micro-insights:**
  - Godot forum tower-defense write-up: enemies are arrays such as position, health and path distance. Removing an enemy swaps the last one into its slot, so an index can change.
  - Shots keep the target uid, which never changes, and look up its index when needed.
  - The same write-up uses fixed steps of 1/60 second so results do not depend on frame rate.
- **Trade-off:** Swap-remove is cheap and keeps arrays packed, but it makes indices unstable.
- **Sources:** [1](https://forum.godotengine.org/t/tower-defense-in-gdscript-enemies-as-arrays-targeting-buckets-and-waves-built-from-a-budget/146397)
- **Linked challenges:** `same_root_cause` `fm_stored_reference_used_after_node_freed`: A saved handle no longer names the object it was saved for.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.72.

### A tower set to target the first or last enemy ranks them by path distance, with health as a tie-break for strongest (`fm_tower_first_target_by_path_progress`)
- **Symptom:** The tower ignores the enemy that is about to reach the end and shoots a farther one.
- **Failure class:** script_errors
- **Root cause:** First means furthest along the route to the goal. A local waypoint number measures position on one path, not progress toward the goal, so it can rank enemies incorrectly.
- **Fix:** Score First by path distance travelled, and Last by the opposite. Score Strong by health, with a small path-distance tie-break. Re-evaluate when the current target dies or leaves range. Do not compare waypoint indices across paths of different lengths.
- **Signals:** First; e_dist
- **Self-check (runtime):** Place two enemies in a tower's range with different path progress. Set the tower to First and record the chosen target. Repeat for Last. Pass when: First selects the enemy with the greatest path progress, and Last selects the enemy with the least.
- **Concrete settings & micro-insights:**
  - Godot forum tower-defense write-up: First scores path distance, Last scores the negative of path distance, Strong scores health plus path distance times 0.001, and Close scores negative squared distance to the tower.
  - The same write-up splits the field into 80-pixel buckets and only checks buckets the tower range touches. A stress case of 600 enemies and 30 towers cost about 1 ms per step.
  - Search excerpts of Unity discussions describe multi-path maps where comparing waypoint index and distance to the next waypoint picks the wrong first enemy. Those threads were not opened because that forum is on the backoff list; treat the multi-path detail as a lead, not a confirmed measurement.
- **Trade-off:** Re-picking every step tracks movement accurately and costs more than re-picking when the target dies or leaves range.
- **Sources:** [1](https://forum.godotengine.org/t/tower-defense-in-gdscript-enemies-as-arrays-targeting-buckets-and-waves-built-from-a-budget/146397)
- **Linked challenges:** `pairs_with` `ch_tower_defense_maze_flow_field`: Flow-field distance to the exit is a remaining-distance measure that works across routes.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.66.

### Enemies slip diagonally through the corner between two towers (`fm_flow_field_diagonal_slips_between_towers`)
- **Symptom:** Enemies squeeze through a corner between two towers.
- **Failure class:** script_errors
- **Root cause:** An eight-direction step can pass between two blocked orthogonal cells. If that diagonal is allowed, the path crosses a corner the obstacles were meant to close.
- **Fix:** Allow a diagonal step only if both orthogonal cells beside that diagonal are free. Apply the same rule when building the distance field and when walking it. Before placing a tower, reject the placement if the exit can no longer reach the entry and every enemy already on the grid.
- **Signals:** slip through the corner; diagonal
- **Self-check (runtime):** Place two towers that touch only at a corner, spawn an enemy, and record whether its path uses the diagonal between them. Pass when: No path takes a diagonal whose two adjacent side cells are blocked.
- **Concrete settings & micro-insights:**
  - Practitioner write-up of a 32 by 18 grid, 576 cells: a plain Dijkstra without a heap runs in well under a millisecond and only when a tower is built or sold.
  - A diagonal step is allowed only if both cells it squeezes between are free. Without that rule, enemies slip through the corner between two towers.
  - Placement check: temporarily block the cell and breadth-first search from the exit. The exit must still reach the entry and every ground enemy already on the grid. Placing a tower on an enemy is refused.
  - After placement, rebuild the field once and repath each enemy from its current cell. Flying enemies ignore the maze.
- **Trade-off:** Blocking diagonal corner cuts makes paths slightly longer and matches what players see as a wall.
- **Sources:** [1](https://dev.to/nightdrivelabs/let-the-player-build-the-maze-a-576-cell-flow-field-for-a-tower-defense-map-242b) [2](https://redblobgames.com/pathfinding/tower-defense/)
- **Linked challenges:** `same_root_cause` `ch_tower_defense_maze_flow_field`: The existing maze node covers sealing the path; this node is the diagonal corner leak.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.7.

### Lobby players get match controls while a round runs elsewhere (`fm_zone_rules_gated_on_phase_only`)
- **Symptom:** In the lobby the character sometimes moves freely and sometimes is locked to lanes, depending on whether a round is active.
- **Failure class:** script_errors
- **Root cause:** Mode-specific movement rules are gated only on the round phase, so players outside the match inherit match rules.
- **Fix:** Gate mode rules on the phase, on whether the player is participating, and on the player's zone; keep separate rule profiles for lobby free play and the match area.
- **Self-check (runtime):** Start a round with one player in the match and another in the lobby; check the lobby player across every phase. Pass when: The lobby player keeps full free movement and lobby settings in every phase.
- **Concrete settings & micro-insights:**
  - Separate lobby and match rule profiles avoid leaking movement constraints between areas.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Humanoid.yaml)
- **Linked challenges:** `pairs_with` `ch_lobby_waiting_without_activity`: Lobby behavior.
- **Evidence prior:** single practitioner report, validity 0.6, novelty 0.58.

### Wave 8 challenge nodes (6)

Merged from the Wave 8 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A lobby or ready state changes for everyone except the player who changed it (`fm_rpc_call_remote_skips_sender_state`)
- **Symptom:** When I press Ready, other players see me as ready but my own screen still says not ready, so the game never starts.
- **Failure class:** replication_desync
- **Root cause:** Remote calls run on remote peers only unless local execution is requested. State that the sender also displays must be applied locally or broadcast with local execution.
- **Fix:** Update the sender's own state locally, or declare the RPC with call_local when every peer including the sender should run it. Keep the authoritative copy on the server and have it confirm the change.
- **Signals:** ready state not updated locally; call_local missing; lobby never starts because one player shows not ready
- **Self-check (runtime):** Start a host and two clients in the lobby. Toggle each player's ready state from each peer, including the host, and compare the ready list shown on every peer, including the one that toggled. Pass when: Every peer, including the sender, shows the same ready state for every player, and a late joiner sees the current states.
- **Concrete settings & micro-insights:**
  - Godot forum, solved (4.2.2): pressing Ready showed the player as ready on other players' screens but not on their own; the player_ready RPC was missing call_local, and adding it as rpc("any_peer", "call_local", "reliable") fixed it.
  - Same thread: a newly connected client did not receive the ready states of players already in the room; the fix requests synchronization of all ready statuses on connection.
  - Godot 4.0 multiplayer report: call_local makes an RPC also execute locally on the sending peer.
- **Trade-off:** call_local keeps every peer's view consistent, but the sender must still accept a server rejection if the server is authoritative.
- **Sources:** [1](https://forum.godotengine.org/t/multiplayer-lobby-not-updating-local-ready-state/70692) [2](https://godotengine.org/article/multiplayer-changes-godot-4-0-report-2/)
- **Linked challenges:** `pairs_with` `fm_late_joiner_missing_current_state`: Late joiners also need the current lobby state.
- **Evidence prior:** single practitioner report, validity 0.74, novelty 0.65.

### A player who joins a friend lands straight in a match without the lobby checks (`fm_friend_follow_bypasses_lobby_admission`)
- **Symptom:** My friend joined me in the middle of a match and showed up without a team, or someone got into a private match without being invited.
- **Failure class:** replication_desync
- **Root cause:** Admission checks placed only in the lobby are skipped by any join path that lands a player directly in the destination server. Every arrival path must be validated where the player arrives.
- **Fix:** On reserved match servers, treat an arriving player with FollowUserId not equal to 0 as a late join: run the same server-side setup and checks as the lobby (team, level requirement, invite or ranked rules), or send them back to the lobby with TeleportAsync. Do not enroll ranked or invite-only places in the feature.
- **Signals:** FollowUserId; friend join reserved server; arrived with no TeleportData
- **Versions:** Friend joins into reserved servers beta from December 14, 2026
- **Self-check (static):** Check whether the place uses reserved servers and whether PlayerAdded on the match server validates arrivals that did not come through the lobby, including players with FollowUserId not equal to 0 and players with no TeleportData. Simulate such an arrival in a test. Pass when: Every arriving player is assigned a team and passes the match's entry rules, or is sent back to the lobby, regardless of how they joined.
- **Concrete settings & micro-insights:**
  - roblox-skills teleport and matchmaking reference (MIT): friend joins into reserved servers are in beta from December 14, 2026, enrolled per place; a player who joins a friend lands directly in that friend's reserved server.
  - Same reference: they skip the lobby, so they arrive with no TeleportData and without the lobby's checks; treat player.FollowUserId ~= 0 as a late join and run the same server-side setup or send them back to the lobby.
  - Same reference: do not enroll ranked or invite-only places.
- **Trade-off:** Allowing friend joins makes it easy to play together, but every arrival path needs the same server-side checks.
- **Sources:** [1](https://raw.githubusercontent.com/EL4CTEO/roblox-skills/HEAD/skills/roblox-teleport-matchmaking/SKILL.md)
- **Linked challenges:** `pairs_with` `ch_roblox_teleport_data_missing_or_stripped`: Arrivals without teleport data.; `pairs_with` `ch_backfill_late_join_disadvantage`: Late join handling.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.8.

### A daily reward or round reward can be claimed repeatedly or never arrives because the client decides it (`fm_reward_granted_from_client_trusted_time_or_state`)
- **Symptom:** Some players get the daily reward over and over, or my reward didn't save after I claimed it.
- **Failure class:** persistence_data_loss
- **Root cause:** The client controls its own code and messages, so any reward decision or timestamp it supplies can be forged or lost before the server saves it.
- **Fix:** Handle reward claims on the server: read the saved last-claim time from the player's data, compare with server time, grant, and save the new claim time and streak in the same server step. Ignore any time, amount or eligibility sent by the client.
- **Signals:** daily reward claimed repeatedly; reward not saved after claim
  - Variant (roblox): Server RemoteFunction or RemoteEvent handler reads saved last-claim time, checks os.time() on the server, grants and saves the claim time.
- **Self-check (static):** Scan reward claim handlers for client-side eligibility checks, and for server handlers that use a time, amount or streak value passed from the client. Then call the claim remote twice quickly and with a forged time. Pass when: Eligibility and timestamps come from server state and server time, and repeated or forged claims grant nothing extra.
- **Concrete settings & micro-insights:**
  - Scripting Helpers archive question 85103 (2019): the daily reward claim check ran in a client script, and the client sent its own time to the server to save; a commenter noted saving failed because of the queue and advised saving when the player is removed.
  - Same thread accepted answer: server-side check compares os.time() minus the saved last time against 60 * 60 * 24 seconds.
  - Existing guidance keeps tycoon drop values and payouts on the server.
- **Trade-off:** Server checks add a remote call, but they are the only trustworthy place for rewards.
- **Sources:** [1](https://scriptinghelpers.org/questions/85103/how-can-i-make-my-daily-reward-timer-after-claiming-the-reward-start-again-at-24-hours/)
- **Linked challenges:** `same_root_cause` `ch_roblox_agent_remote_trusts_client`: Server trusts client-supplied reward data.; `pairs_with` `ch_tycoon_client_drop_cash_exploit`: Client-side reward values in tycoons.
- **Evidence prior:** single practitioner report, validity 0.6, novelty 0.5.

### Phaser moving platforms made by a Physics Group slide out from under the player (`fm_phaser_group_created_body_friction_defaults_zero`)
- **Symptom:** I stand on a moving platform and it slides away under my feet instead of carrying me.
- **Failure class:** physics_collision
- **Root cause:** A container that creates bodies can apply different defaults than a body created on its own; a carry rule that multiplies by the platform's friction then multiplies by zero.
- **Fix:** If moving platforms should carry riders, set their horizontal friction explicitly: put frictionX: 1 in the Physics Group config, or call setFrictionX(1) on each platform. Use 0 for ice and values in between for slippery platforms.
- **Signals:** moving platforms refuse to carry anyone; platform slides out from under your feet
  - Variant (phaser, Phaser 4.3 guide; friction on Body since Phaser 2): Set frictionX: 1 in the group config or call setFrictionX(1) on rideable platforms; setFrictionX(0) makes ice.
- **Self-check (runtime):** Find moving immovable Arcade bodies created through this.physics.add.group. For each, read body.friction.x. In a test scene, stand the player on each moving platform for one second and compare the player's x displacement with the platform's. Pass when: Every moving platform meant to carry riders has friction.x 1 (or the intended value), and the test rider moves with the platform.
- **Concrete settings & micro-insights:**
  - Phaser ride-on platforms guide: when a body is separated vertically from an immovable body that moves, Arcade multiplies the platform's travel in that step by the platform body's friction.x and adds it to the rider's x position.
  - A new Arcade Body starts with friction 1 on x and 0 on y. With friction.x 1 the rider moves exactly as far as the platform; at 0 the rider does not move; at 0.5 the rider goes half as far.
  - The same guide: a Physics Group sets defaults from its config on every body it creates, and frictionX and frictionY both default to 0 there, so every platform the group makes is ice until changed. The guide names this as the first thing to check when moving platforms refuse to carry anyone.
  - friction.y does the same for a body pressed against the side of an immovable body moving up or down, and is 0 by default.
- **Trade-off:** Full friction carries riders exactly, which is wrong for ice or conveyor-style platforms.
- **Sources:** [1](https://phaser.io/tutorials/guides/ride-on-platforms)
- **Linked challenges:** `same_root_cause` `ch_character_moving_platform_carry`: Carry depends on platform motion being transferred to the rider.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### A character sinks into, slides on, or is left behind by a moving platform (`fm_moving_platform_not_synchronized_with_physics`)
- **Symptom:** Riding an elevator or moving platform, my character sinks into it, slides off, or stays behind.
- **Failure class:** physics_collision
- **Root cause:** A character can only follow a platform whose motion the physics step and the controller both see; motion applied outside that path, or a surface the controller does not classify as moving, leaves the character behind or inside the platform.
- **Fix:** Use the engine's moving-platform body and keep its physics synchronization on, move platforms through physics rather than by teleporting the transform, and meet the character controller's requirements for recognizing moving surfaces.
- **Signals:** characters sinking into or floating above moving platforms; character does not follow the platform
  - Variant (godot, Godot 4): In Godot 4, make moving platforms AnimatableBody2D/3D and enable sync_to_physics.
  - Variant (unity): Opsive Ultimate Character Controller: put the platform and any child surface collider on the MovingPlatform layer, keep the collider inside the synchronized hierarchy, and drive motion with either Moving Platform or Animator Update.
- **Self-check (runtime):** Find moving platforms and check their body type and sync setting, and whether they move by transform. For controller assets, check the surface collider layer and hierarchy. In a test, stand the character still on each moving platform for several seconds and measure the gap and sideways drift. Pass when: The character stays on every moving platform without sinking, floating or drifting.
- **Concrete settings & micro-insights:**
  - Godot 4 migration write-up: characters sinking into or floating above moving platforms after migrating from Godot 3; the sync to physics option of KinematicBody is no longer on CharacterBody, and the fix is AnimatableBody2D/3D with sync_to_physics enabled.
  - Opsive Ultimate Character Controller docs: while grounded, Character Locomotion recognizes a surface collider whose hit transform is on the MovingPlatform layer and tracks that transform's position and rotation.
  - Same docs: the component warns and corrects its own GameObject's layer at runtime, but it does not change child layers, so a separate child surface collider must be set to the MovingPlatform layer.
  - Same docs troubleshooting: the character does not follow when the moving surface is not on the MovingPlatform layer, its collider is outside the synchronized hierarchy, or two systems drive the same transform.
- **Trade-off:** Physics synchronization for many moving bodies costs some performance.
- **Sources:** [1](https://openillumi.com/en/en-godot4-moving-platform-slide-fix/) [2](https://opsive.com/support/documentation/ultimate-character-controller/moving-platforms/)
- **Linked challenges:** `same_root_cause` `ch_character_moving_platform_carry`: Carry needs the platform's motion to be visible to the controller.; `same_root_cause` `ch_character_on_descending_platform_jitter`: Update order between platform and character.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.62.

### The player can jump again in mid-air shortly after jumping (`fm_coyote_window_reopens_after_jump`)
- **Symptom:** Right after I jump, pressing jump again makes me jump a second time in the air.
- **Failure class:** physics_collision
- **Root cause:** Leaving the ground happens both by walking off and by jumping; a grace window keyed only on leaving the ground also opens after a jump and grants an extra jump.
- **Fix:** Start coyote time only when the character leaves the ground without jumping, for example when vertical velocity is zero or downward, and close the window as soon as a jump starts.
- **Signals:** second jump in mid-air; coyote time gives double jump
  - Variant (phaser): Start the edge timer only when wasStanding && !standing && body.velocity.y >= 0, and clear it after a jump.
- **Self-check (runtime):** In a test, jump from flat ground and press jump again within the coyote window while still rising and again near the apex; also walk off a ledge and press within the window. Pass when: The mid-air second press does not jump, and the ledge press within the window does.
- **Concrete settings & micro-insights:**
  - Phaser ride-on platforms guide: the coyote timer starts only if the player was standing last frame, is not standing now, and body.velocity.y >= 0; a jump sets velocity.y to -500, so leaving the ground upward is a jump.
  - Same guide: without the velocity check, the frame after a jump would start the timer as well, giving a second jump in mid-air; the earlier 2015 code started it on every take-off and needed a second timer of 750 ms to stop that.
  - Same guide: clearing the edge timer after a jump stops the window being used twice.
  - SpriteCook: coyote time must not give a double jump; close the window the moment a jump starts, and set air_ticks to a large value after jumping so there is one jump per time on the ground.
- **Trade-off:** Checking take-off direction also treats being launched upward by a spring as a jump, so tune for those cases.
- **Sources:** [1](https://phaser.io/tutorials/guides/ride-on-platforms) [2](https://www.spritecook.ai/blog/coyote-time-jump-buffering-corner-correction)
- **Linked challenges:** `same_root_cause` `ch_platformer_forgiveness`: Coyote window rules belong with platformer forgiveness.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.66.

### Wave 8 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Godot lobby RPCs without call_local do not update the sender.
- Friend joins into reserved servers skip the lobby; validate arrivals with FollowUserId ~= 0 on the match server.
- Reward eligibility and claim times are decided on the server.
- Phaser Physics Group defaults frictionX and frictionY to 0; standalone Arcade bodies start at friction.x 1.
- Coyote time must start only when leaving the ground without jumping (velocity.y >= 0), or it grants a mid-air jump.

### Wave 9 challenge nodes (3)

Merged from the Wave 9 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### After undoing and then making a new move, pressing redo replays an old move that no longer fits the board (`fm_redo_stack_not_cleared_after_new_action`)
- **Symptom:** I undid a move, did something else, and then redo brought back an old move that didn't make sense.
- **Failure class:** script_errors
- **Root cause:** Redo replays commands from a history branch that a new action has invalidated, unless every new action clears the redo history.
- **Fix:** Clear the redo stack whenever a new command is executed. Keep undo and redo as two stacks: undo pushes to redo, redo pushes back to undo, and any new action empties redo.
- **Signals:** redo stack; redo replays old move
- **Self-check (runtime):** Script a sequence: do three actions, undo twice, do a different action, then redo. Compare the state with the state before the redo. Pass when: Redo after a new action changes nothing.
- **Concrete settings & micro-insights:**
  - Codezup command pattern tutorial: running any new command clears the redo stack; once you've branched off, the old future no longer applies. Forgetting to clear it is called the single most common undo/redo bug: after undoing and doing something new, redo replays an action that no longer makes sense, often reinserting at a position that has since shifted.
- **Trade-off:** Clearing redo loses the abandoned branch; that is the expected behaviour for players.
- **Sources:** [1](https://codezup.com/command-pattern-tutorial-implementing-undo-redo-functionality/)
- **Linked challenges:** `pairs_with` `ch_sokoban_undo_transactions`: Undo must restore every part of one turn; redo must not revive an abandoned branch.; `pairs_with` `fm_undo_command_did_not_record_actual_previous_value`: Both are undo/redo history traps: one fails to discard an invalidated branch, the other records a wrong inverse.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.6.

### Undo puts back the wrong value because the action assumed what it changed instead of recording what was really there (`fm_undo_command_did_not_record_actual_previous_value`)
- **Symptom:** Undo sometimes puts back the wrong thing, and nothing reports an error.
- **Failure class:** script_errors
- **Root cause:** An inverse that is derived from an assumption rather than from the state observed at execution time restores the wrong state whenever the assumption does not hold.
- **Fix:** When an action runs, record the actual values it replaces or removes. Undo restores exactly those recorded values. Test that doing an action and then undoing it returns the exact original state for many different starting states, not one example.
- **Signals:** wrong state after undo
- **Self-check (runtime):** For each undoable action, run it from several different starting states, undo it, and compare the full state with the starting state. Pass when: Every action followed by undo returns exactly the starting state.
- **Concrete settings & micro-insights:**
  - Codezup command pattern tutorial: a delete command's undo works only because execute captured the actual removed text. A command that assumes or hardcodes what it will delete undoes correctly against what it was tested with and silently produces the wrong contents for anything else, with no exception.
  - Same tutorial: test that execute followed by undo returns the exact original state for every command, not just a happy-path example.
- **Trade-off:** Recording previous values uses more memory per action than recomputing them, but recomputation is where assumptions creep in.
- **Sources:** [1](https://codezup.com/command-pattern-tutorial-implementing-undo-redo-functionality/)
- **Linked challenges:** `pairs_with` `ch_sokoban_undo_transactions`: Each state change registers its own inverse during the turn's transaction.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.55.

### The game slows to a crawl when many enemies pile up on the player, even though collision layers look correct (`fm_collision_pairs_explode_when_crowd_overlaps`)
- **Symptom:** When lots of enemies surround me, the game suddenly becomes very laggy, even though it was smooth before.
- **Failure class:** performance_memory
- **Root cause:** Broad-phase collision pairing grows with the number of nearby shape pairs, so a crowd packed into one area creates quadratic collision work unless shape layers are narrow or collision is disabled where it does not matter.
- **Fix:** Give each shape type its own collision layer (body, hurt box, attack box) and mask only what it must detect. Watch the Collision Pairs monitor while enemies crowd. Disable enemy-to-enemy collision when they are close to the player or far off screen, cap alive enemies, and replace distant stragglers with new spawns.
- **Signals:** Collision Pairs; collision pairs spike
- **Versions:** Godot 4.2 forum report; described as applicable to any Godot version.
  - Variant (godot): Separate layers per shape type, monitor Physics Collision Pairs, disable crowd collision near the player and off screen, and cap enemies.
- **Self-check (measure):** Run a horde stress scene that spawns the maximum enemy count around the player, read the physics Collision Pairs monitor (Godot Performance monitor or engine equivalent) and frame time, and compare with the same scene where enemy-to-enemy collision is disabled. Pass when: Collision pair counts stay within the project's budget at maximum crowd density, and frame time does not collapse when enemies converge.
- **Concrete settings & micro-insights:**
  - Godot forum tips post (Godot 4.2, applicable to any Godot version): for every collision shape the engine creates a collision pair for every other nearby shape it may collide with; 100 enemies next to each other means about 10,000 collision pairs checked every frame.
  - Same post: if the Collision Pairs monitor goes above about 5k, optimization is likely possible; depending on hardware the problematic number can be 25k or higher.
  - Same post: if a body Collision Shape collides with enemies and a Hurt Box lives on the same layer, two nearby enemies create four collision pairs instead of two; use a separate layer for each shape type.
  - Same post: disabling enemy collision shapes near the player (collision_shape.disabled = distance_to_player < threshold) gave about a 10x improvement in the author's game; off-screen enemies can also have collision disabled.
  - Reply in the same thread: with enemies stacked on each other and about 28k to 30k collision pairs, disabling the collision shape dropped the count sharply.
- **Trade-off:** Letting enemies overlap near the player removes pushing between them, which can change how the crowd looks.
- **Sources:** [1](https://forum.godotengine.org/t/collision-pairs-optimizing-performance-of-bullet-hell-enemy-hell-games/)
- **Linked challenges:** `same_root_cause` `ch_horde_separation_clumping`: Crowds clumping on the player is also where pair counts peak.; `pairs_with` `ch_survivors_spawn_ring_caps`: Enemy caps limit the crowd density that drives pair counts.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.78.

### Wave 9 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Clear redo on every new action, and record the actual previous value for undo.
- Crowds packed together create collision pairs that grow quadratically; separate layers per shape type and disable unneeded crowd collision.

### Wave 10 challenge nodes (1)

Merged from the Wave 10 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Units with the same initiative act in a different order from one run to the next (`fm_turn_order_tie_left_to_unstable_sort`)
- **Symptom:** Two characters with the same speed sometimes act in one order and sometimes in the other, so replays and retries play out differently.
- **Failure class:** script_errors
- **Root cause:** An unstable sort may reorder elements that compare equal, so any tie the comparator does not break is resolved by the algorithm's internal state. Order between tied items then depends on run, input arrangement or implementation rather than on game rules.
- **Fix:** Sort the turn queue with a comparison that never leaves ties unresolved: compare the main priority, then any design tie-breakers, and finally a unique, stable key such as the order commands were issued or a unit id. Do not rely on the sort keeping the previous order, and do not use scene-tree position, dictionary iteration order, network arrival time or a random comparator as the hidden final tie-breaker.
- **Signals:** The sorting algorithm used is not stable; This implementation performs an unstable sort; Equal-initiative units change order
  - Variant (godot): Array.sort() and sort_custom() are unstable; in the comparator, fall through to command_sequence and then unit_id so no two entries compare equal.
  - Variant (unity): List<T>.Sort and Array.Sort are unstable; include a unique tie-break key in the Comparison, or use LINQ OrderBy/ThenBy, which preserve order for equal keys.
- **Self-check (runtime):** Build a turn queue containing several units with identical initiative, resolve the order, then rebuild the same queue with the tied units inserted in different orders and on a second run. Compare the resolved order each time. Statically flag turn-order sorts whose comparator returns equal without a unique final key. Pass when: Tied units resolve in the same order regardless of insertion order or run, and every turn-order comparator ends in a unique stable key.
- **Concrete settings & micro-insights:**
  - Godot Array docs: the sorting algorithm used by sort() and sort_custom() is not stable, so values considered equal may have their order changed.
  - Microsoft .NET List<T>.Sort docs: this implementation performs an unstable sort; if two elements are equal, their order might not be preserved, unlike a stable sort.
  - Godot tactical turn-order write-up (verified for Godot 4.7): because sort_custom() is not stable, initiative needs secondary and final keys, and the comparison must end in a unique, stable key; its example compares initiative descending, then command_sequence ascending, then unit_id ascending.
  - Same write-up: never use scene-tree position, dictionary iteration order, network arrival timing or a random comparator as an accidental final tie-breaker.
  - Godot forum thread on stable sorting: sort() and sort_custom() use heap sort, which is unstable; later replies note that a hand-written merge sort is stable only if the merge comparison keeps equal elements from the left half first (use <= rather than <).
- **Trade-off:** A fixed final key makes ties deterministic but always favours the same unit; if fairness matters, rotate the tie-break by round using a stored value rather than leaving it to the sort.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_array.rst) [2](https://learn.microsoft.com/en-us/dotnet/api/system.collections.generic.list-1.sort?view=net-9.0) [3](https://vav-labs.com/blog/turn-order-and-movement-planning-in-godot/) [4](https://forum.godotengine.org/t/what-do-yall-do-when-you-need-a-stable-sorting-algorithm/63057)
- **Linked challenges:** `same_root_cause` `fm_lockstep_iteration_order_and_input_desync`: Both come from an order the engine leaves undefined, such as hash iteration or unstable sorting.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.7.

### Wave 10 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Give turn order a total ordering that ends in a unique stable key, because built-in sorts are not stable.


### Engagement patterns for genre design

Added after Wave 12 from an engagement-pattern assessment (paraphrased).

- **One unit, weapon or strategy wins everywhere, so players stop adapting** (`ch_counter_triangle_dominant_strategy`): counter loops with readable counters, mixed groups, and counters that tilt rather than decide.
- **Multiplayer matches stall or end by hiding, or players die to the zone instead of to each other** (`ch_shrinking_zone_match_pacing`): a safe area that starts wide, shrinks in announced steps and ends small.
- **Time trials and courses give players no reachable rival** (`ch_ghost_replay_personal_best`): replay the player's own best run as a see-through ghost with the live gap.
- **World interactions are scripted one by one, so players cannot invent solutions** (`ch_systemic_rules_emergent_play`): a few global rules between elements, applied everywhere.
- Source (paraphrased): https://x.com/gognaa/status/2137959034422776174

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

### D03.6 Lobby, queue and match flow

**Nodes:** `ch_roblox_queue_pad_touch_membership_drift`, `ch_roblox_queue_countdown_reset_on_change`, `ch_roblox_party_split_across_servers`, `ch_roblox_teleport_init_failed_retry`, `ch_roblox_teleport_error_code_triage`, `ch_roblox_reserved_server_id_reuse_arrival`, `ch_roblox_teleport_routing_fields_conflict`, `ch_roblox_teleport_data_missing_or_stripped`, `ch_roblox_teleport_client_call_or_access_settings`, `ch_matchmaking_skill_window_expansion`, `ch_matchmaking_one_sided_acceptance`, `ch_roblox_memorystore_queue_duplicate_match`, `ch_lobby_waiting_without_activity`, `ch_backfill_min_players_one_splits_servers`, `ch_backfill_ticket_lifecycle_stale`, `ch_roblox_late_join_spawn_protection_bypass`, `ch_backfill_late_join_disadvantage`

Lobby and queue failures are mostly state drift and unhandled teleport outcomes. Pad membership built on Touched/TouchEnded drifts because Touched fires repeatedly, characters touch with several parts, and TouchEnded does not fire when a part is moved by setting CFrame; keep an explicit per-player set and reconcile it against the pad volume. Countdowns should start and cancel from membership versus the minimum, not restart on repeated touches. TeleportAsync can throw, and can also initiate and then fail late without an error, which fires TeleportInitFailed; the documented SafeTeleport retries thrown errors up to 5 times with a 1 s delay, waits 15 s after Flooded and 1 s after Failure, and does not retry invalid results. Reserved servers are routed by the original ReservedServerId, which stays equal to PrivateServerId in production but can differ in Team Test; routing fields are mutually exclusive, and unset routing can land returning players on a recently joined VIP server. TeleportData is absent unless set by a server teleport, and disallowed types are removed. Parties are gathered with PartyId and GetPlayersByPartyId and should share one reserved id in one call (limit 50 players). Cross-server matchmaking on MemoryStore queues is at-least-once, so tickets must be idempotent and removal is not arrival. Skill windows widen with wait (Nakama example 100/500/1000 MMR at 5/10/15 s, then anyone); one-sided acceptance can pull fresh players into wide matches. Backfill with minimum players 1 and backfill disabled gives every player a separate server. Spawn protection from SpawnLocation.Duration (default 10 s) only blocks Humanoid:TakeDamage.

**Meta-thought:** Treat lobby flow as a state machine with explicit membership, assignment and arrival states, and test it with scripted multi-client scenarios (step off pad, reset on pad, forced teleport failure, party of three). Most lobby bugs are silent: the player just stays behind or arrives alone, so self-checks must assert arrival and membership rather than the absence of errors.

### D03.7 Shooter, racing, horror and fighting genre defaults: vehicles, fighting frame data, horror technical triggers

**Nodes:** `ch_raycast_vehicle_suspension_teleport_damper_kick`, `ch_raycast_vehicle_high_speed_pitch_bounce`, `ch_raycast_vehicle_ray_hits_own_body_or_stale_aabb`, `ch_unity_wheelcollider_mass_suspension_mismatch`, `ch_vehicle_suspension_rest_sag_and_damping_ratio`, `ch_godot_vehicle_edge_bounce_and_sideways_wheels`, `ch_arcade_vehicle_landing_grip_snap_and_rollover`, `ch_arcade_handbrake_drift_spin_assist`, `ch_raycast_wheel_low_speed_jitter`, `ch_fighting_rollback_unsaved_combat_state`, `ch_fighting_frame_data_counts_off_by_one`, `ch_fighting_input_buffer_window_bounds`, `ch_fighting_hitstop_duration_and_scope`, `ch_horror_scare_trigger_repeat_fires`, `ch_horror_scare_placement_in_gameplay_loop`, `ch_horror_safe_room_trust_and_relief`, `ch_horror_chase_without_prior_threat_or_route_choice`

Vehicle failures come from contact and velocity measurement. Damper speed measured from spring-length change launches cars after teleports or respawns; body pitch adds an along-road velocity that grows with speed (at 300 km/h, 0.5 degrees of pitch adds 0.7 m/s; a 600 kg single-seater got 11,400 N instead of 6,100 N). Rays must exclude the chassis, and cannon-es rays fail on rotated planes and stale AABBs. Unity WheelCollider defaults (spring 35000, damper 4500) assume 1500 kg. Godot's VehicleBody3D has known issues, including edge bounces and wheels working on their sides. Landing spikes snap arcade cars sideways unless grip is load-capped and faded in; tall vehicles need anti-roll (shipped minibus and truck 70,000-200,000 N/m). Keyboard handbrakes spin cars unless released near a 30 degree catch angle. Fighting games need integer-frame state saved for rollback, including hitstun and hitstop counters, fixed-step simulation and a declared frame-count convention; buffers of about 4 to 10 frames fit human precision. Horror scare triggers share the touch multi-fire problem and need one-shot flags; scares work when they interrupt an established loop, safe rooms must stay safe unless deliberately violated, and chases need a previously known threat and previewed routes.

**Meta-thought:** Genre defaults should ship with genre-specific self-checks: teleport the car and watch vertical velocity, land while steering, tip tall vehicles, run rollback sync tests, and walk through scare triggers twice. Design advice is useful only when it maps to a checkable condition, such as a scare on a mechanic never shown safely or an enemy entering a safe room.

### Wave 10 Script errors and silent non-execution failures (script_errors)

**Nodes:** `fm_turn_order_tie_left_to_unstable_sort`, `fm_playthrough_passes_while_progress_stalled`

Both findings are about checks that assume an implicit guarantee the engine does not give: an unstable sort does not keep tied units in order, and a playthrough that sees no crash or error does not know whether progress happened.

**Meta-thought:** Make the implicit explicit: end every ordering comparator in a unique key, and declare which state counts as progress so a stall can be measured.

### Wave 44 domain synopsis: D03

D03: Shared gameplay state, lobby transitions and player interactions fail when terrain snapshots, role identifiers, teleport events or coordinate conversions are handled by the wrong side or method.

**Domain meta-thought (steward-D03):** Keep shared state on the authoritative side, identify roles and servers with stable identifiers, and test interactions across client types, including VR.

### Wave 44: Joining other players and arriving after a teleport (syn_D03_6_w44)

*D03.6 Lobby, Queue & Match Flow; synthesized for lead-D03-6 and steward-D03.*

Roblox returns a JobId when locating another player, which cannot substitute for a reserved-server identifier. A destination client can miss the teleport arrival event if it connects late, so it should read the arrival data directly.

**Setup conditions:** roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_getplayerplaceinstance_returns_jobid_not_reserved_id`, `ch_roblox_localplayer_arrived_from_teleport_missed_by_late_connection`.

**Backlog assignments:** `D03.6-009`.

**Meta-thought:** Store routing identifiers when a match is created, and make destination initialization independent of catching a single arrival event.

**Hypotheses:** Consider but test: An automated published-build teleport test could catch mismatched server identifiers and missed arrival data. Test: run it against public and reserved servers with delayed destination initialization.

### Wave 44: Terrain state, group roles and tile selection in shared games (syn_D03_5_w44)

*D03.5 Roblox Genre Playbooks: Tycoon, Simulator, Tower Defense, Round-Based; synthesized for lead-D03-5 and steward-D03.*

Roblox TerrainRegion snapshots do not replicate between server and client. Roblox group roles should be identified by role ID rather than Rank, and role results are cached per peer. Phaser needs both coordinates to convert world positions on non-orthogonal tilemaps, and its Arcade Image cannot play frame animations.

**Setup conditions:** phaser (4.3.0), roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_terrain_region_snapshots_do_not_replicate`, `ch_roblox_group_roles_rank_not_hierarchy_and_cached`, `ch_phaser_worldtotilex_returns_null_for_isometric_maps`, `ch_phaser_arcade_image_cannot_play_sprite_animations`.

**Backlog assignments:** `D03.5-010`.

**Meta-thought:** Use identifiers and server-owned state for shared gameplay, and choose object and conversion methods that match the map or animation required.

**Hypotheses:** Consider but test: Testing several map orientations and terrain restoration scenarios in one project scene could catch gameplay state errors sooner. Test: run the selection and restoration scenarios with intentionally incorrect conversions and confirm that the tests fail.

### Wave 44: VR controls and range checks that depend on client or ray state (syn_D03_7_w44)

*D03.7 Shooter, Racing, Horror & Fighting Genre Defaults; synthesized for lead-D03-7 and steward-D03.*

Roblox VR recentering and device checks work only in a LocalScript. Babylon.js ray-to-box tests ignore ray length. Babylon.js may never emit the controller mesh-loaded event, so VR interactions should not depend on that model.

**Setup conditions:** babylon (9.40.0), roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_vr_recenter_only_works_in_localscript`, `ch_babylon_ray_intersectsbox_ignores_ray_length`, `ch_babylon_webxr_controller_mesh_loaded_may_never_fire`.

**Backlog assignments:** `D03.7-009`.

**Meta-thought:** Keep VR interaction independent of optional visuals, run device calls on the client, and enforce gameplay distances explicitly.

**Hypotheses:** Consider but test: A VR test that simulates missing controller models and distant targets could cover these interaction failures together. Test: run the simulated cases and confirm that interactions remain usable and distant targets are ignored.

### Wave 44 cross-domain links

- `ch_roblox_localplayer_arrived_from_teleport_missed_by_late_connection` (D03) **pairs_with** `ch_roblox_playeradded_missed_for_players_already_present` (D02): A late connection can miss an event that already fired.
- `ch_roblox_localplayer_arrived_from_teleport_missed_by_late_connection` (D03) **pairs_with** `ch_roblox_event_rsvp_fails_after_event_starts` (D16): Both connect players to live multiplayer events or matches.
- `ch_roblox_terrain_region_snapshots_do_not_replicate` (D03) **pairs_with** `ch_roblox_created_surface_appearance_maps_fixed_and_editable_images_checkerboard` (D08): Some Roblox data does not replicate from one side to the other.
- `ch_roblox_group_roles_rank_not_hierarchy_and_cached` (D03) **pairs_with** `ch_roblox_playerownsasset_inventory_visibility_and_wrong_item_types` (D16): Both use Roblox web-backed player information for access decisions.
- `ch_phaser_worldtotilex_returns_null_for_isometric_maps` (D03) **pairs_with** `fm_phaser_isometric_tiles_clipped_when_camera_moves` (D08): Isometric maps need projection-specific handling.
- `ch_phaser_arcade_image_cannot_play_sprite_animations` (D03) **pairs_with** `ch_phaser_arcade_static_body_not_updated_after_origin_change` (D06): Both concern choosing and using Phaser Arcade objects.
- `ch_roblox_vr_recenter_only_works_in_localscript` (D03) **pairs_with** `ch_roblox_replication_focus_calls_from_localscript_do_nothing` (D13): Both APIs work only on one side of the client-server boundary.
- `ch_roblox_vr_recenter_only_works_in_localscript` (D03) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_babylon_ray_intersectsbox_ignores_ray_length` (D03) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_babylon_webxr_controller_mesh_loaded_may_never_fire` (D03) **pairs_with** `fm_xr_input_source_kind_lacks_expected_pose_or_axis` (D18): Controller visuals depend on the XR input source.
- `ch_babylon_webxr_controller_mesh_loaded_may_never_fire` (D03) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.

### Wave 49 domain synopsis: D03

D03: Tile-based genre mechanics can select, place or draw tiles wrongly on staggered, isometric and hexagonal maps, and Roblox custom matchmaking has fixed attribute and signal limits.

**Domain meta-thought (steward-D03):** Compare tilemap results with Tiled, test every tile orientation, animation and device, and plan matchmaking attributes within documented limits.

### Wave 49: Tile-based board and map mechanics in Phaser tilemaps (syn_D03_2_w49)

*D03.2 Puzzle & Match-3 Board Feel; synthesized for lead-D03-2 and steward-D03.*

Phaser 4 tilemaps had several bugs that put tiles, objects or clicks in the wrong place. Staggered world-to-tile conversion returned the wrong tile for most points, isometric createFromObjects misplaced Tiled objects, and hexagonal maps with 120-degree rotated tiles failed to load. The GPU tilemap layer ignored tile rotation, showed wrong animated tiles after the first, painted empty cells with tile 0, bled neighboring texels on flipped tiles, and was invisible on some Android GPUs because of sampler precision. Setting flipY from code shifted WebGL tiles sideways, and camera worldView was wrong with a custom origin and zoom.

**Setup conditions:** phaser (Phaser 4.3.0 source 8ae5a21).

**Nodes:** `ch_phaser_staggered_world_to_tile_returns_wrong_tile`, `ch_phaser_isometric_create_from_objects_misplaces_tiled_objects`, `ch_phaser_hexagonal_120_rotation_flag_breaks_map_load`, `ch_phaser_gpu_tilemap_layer_ignores_tile_rotation`, `ch_phaser_gpu_tilemap_layer_wrong_animated_tiles_after_first`, `ch_phaser_gpu_tilemap_layer_empty_cells_paint_tile_zero`, `ch_phaser_gpu_tilemap_layer_flipped_tiles_bleed_neighbor_texels`, `ch_phaser_gpu_tilemap_layer_invisible_on_some_android_gpus`, `ch_phaser_tile_flipy_set_from_code_shifts_webgl_tile`, `ch_phaser_camera_worldview_wrong_with_custom_origin_and_zoom`.

**Backlog assignments:** `D03.2-007`.

**Disagreements and trade-offs:** On hexagonal maps the anti-diagonal flag means a 60 degree rotation rather than a flip, so rotation and flipped from ParseGID are only correct for other maps; ParseTileLayers sets hexagonal tile rotation from the flags instead.

**Meta-thought:** Compare tilemap results with Tiled's own rendering, test every tile orientation and animation, and test GPU layers on Android devices.

**Hypotheses:** 

### Wave 49: Roblox custom matchmaking configuration (syn_D03_6_w49)

*D03.6 Lobby, Queue & Match Flow; synthesized for lead-D03-6 and steward-D03.*

Roblox custom matchmaking groups players by custom attributes and signals with fixed limits: at most 5 server attributes, 5 player attributes and 2 custom signals per game. Weights are relative, player attributes are read from data stores, and the preview scores mock servers.

**Setup conditions:** roblox (creator-docs 5ed90bf).

**Nodes:** `ch_roblox_custom_matchmaking_attribute_and_signal_limits`.

**Backlog assignments:** `D03.6-010`.

**Meta-thought:** Plan matchmaking attributes within the documented limits, and preview weight combinations before applying a configuration.

**Hypotheses:** 

### Wave 49 cross-domain links


### Wave 53 domain synopsis: D03

**Cocos Creator fixes may be on the v3.8.9 branch but not in 3.8.8 (syn_D03_cocos_w53):** Layout, sliders, tilemaps, particles, meshes and native iOS builds fail in specific cases. Check whether the installed version contains the fix, and treat unmerged workarounds as consider-but-test.

**Nodes:** `ch_cocos53_layout_ignores_child_scale_change`, `ch_cocos53_slider_progress_wrong_with_other_anchors`, `ch_cocos53_multiple_tilemaps_not_displayed`, `ch_cocos53_tilemap_texture_offset_after_resize`

**SpriteKit defaults can silently disable lights, contacts and music use (syn_D03_ios_w53):** Lighting and contact masks default to zero, and playSoundFileNamed is for short sounds. Set the masks and use a music player for background music.

**Nodes:** `ch_ios53_spritekit_contact_callback_missing_default_mask`

**PixiJS and @pixi/sound fixes depend on the installed release (syn_D03_pixijs_w53):** Audio state, filters, textures, hit tests and WebGPU paths fail in specific cases. Update to a build that contains the fix, and keep a regression check for the reported case.

**Nodes:** `ch_pixijs53_circle_stroke_contains_misses_center`, `ch_pixijs53_svg_polygon_decimal_points_shift`, `ch_pixijs53_point_rotate_in_place_wrong`, `ch_pixijs53_remove_children_nonzero_start_wrong`

### Wave 55 domain synopsis: D03

**Godot XR Tools 4.6.0-dev2+ fixes world_scale sizing/pointer bugs, while A-Frame v1.8.0 prevents recycled sky material flips. (syn_D03_xr_world_scale_w55)**

**Nodes:** `ch_godotxr55_function_pointer_unscaled_by_world_scale`, `ch_godotxr55_world_scale_breaks_xr_body_and_pointer_sizing`, `ch_aframe55_asky_loses_backside_material_on_object_recycling`

**Three.js r188 fixes OrbitControls damped reset and mouse-dolly zoomToCursor, while Phaser v4.3.0 documents RandomDataGenerator.weightedPick front-weighted probabilities. (syn_D03_web_camera_rng_w55)**

**Nodes:** `ch_threejs55_orbitcontrols_reset_drifts_with_damping`, `ch_threejs55_orbitcontrols_zoomtocursor_mouse_dolly_wrong_axis`, `ch_phaser55_weightedpick_front_biased_nonuniform_distribution`

**Godot master (post-4.8-stable) clarifies CharacterBody global-space velocity, computes GodotPhysics2D inertia from true polygon geometry instead of AABBs, and aligns Camera3D previews with viewport project settings. (syn_D03_godot_physics_camera_w55)**

**Nodes:** `ch_godot55_camera3d_inspector_preview_mismatches_viewport_settings`, `ch_godot55_characterbody_velocity_is_global_not_local_space`, `ch_godot55_physics2d_polygon_inertia_computed_from_aabb_not_shape`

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
- `ch_checkpoint_respawn_resets_or_repeats` (D02) **pairs_with** `ch_obby_checkpoint_stage_order` (D03): Checkpoint ordering.
- `ch_fighting_frame_data_counts_off_by_one` (D03) **pairs_with** `ch_attack_phase_frame_data` (D06): D06 covers frame data conventions and fixed-update hitboxes.
- `ch_fighting_hitstop_duration_and_scope` (D03) **pairs_with** `ch_hitstop_scope_and_duration` (D06): D06 covers hitstop scope and duration in depth.
- `ch_fighting_input_buffer_window_bounds` (D03) **pairs_with** `ch_combat_input_buffer_windows` (D06): Combat buffers in D06.
- `ch_fighting_rollback_unsaved_combat_state` (D03) **pairs_with** `ch_rollback_determinism` (D12): General rollback determinism checklist in D12.
- `ch_fighting_rollback_unsaved_combat_state` (D03) **pairs_with** `ch_rollback_state_scope_and_serialization` (D12): State scope for rollback saves.
- `ch_fighting_rollback_unsaved_combat_state` (D03) **same_root_cause** `fm_lockstep_iteration_order_and_input_desync` (D12): Determinism depends on every piece of simulation state being saved and ordered the same way.
- `ch_godot_pause_survives_scene_change_menu_frozen` (D02) **pairs_with** `ch_levelup_choice_pause_semantics` (D03): Pause semantics.
- `ch_raycast_wheel_low_speed_jitter` (D03) **pairs_with** `ch_godot_circle_corner_drift_zero_velocity` (D14): Low-speed drift in physics bodies.
- `ch_roblox_checkpoint_respawnlocation_ignored` (D02) **pairs_with** `ch_obby_checkpoint_stage_order` (D03): Checkpoint stage order in obbies.
- `ch_roblox_checkpoint_respawnlocation_ignored` (D02) **pairs_with** `ch_obby_respawn_spawn_flash` (D03): Respawn presentation.
- `ch_roblox_memorystore_queue_duplicate_match` (D03) **same_root_cause** `fm_roblox_memorystore_queue_duplicate_processing` (D12): MemoryStore queue items can be delivered again or expire, so matchmaking tickets need idempotent claiming.
- `ch_roblox_reserved_server_id_reuse_arrival` (D03) **pairs_with** `ch_reconnect_session_lock_stale_load` (D14): Moving between servers also risks stale player data.
- `ch_roblox_teleport_client_call_or_access_settings` (D03) **pairs_with** `ch_roblox_owned_part_exploit_surface` (D12): Client authority is a recurring exploit surface.
- `ch_roblox_tutorial_gui_reset_on_respawn` (D02) **pairs_with** `ch_obby_respawn_spawn_flash` (D03): Respawn behavior in obbies.
- `ch_trail_connects_across_teleport` (D10) **same_root_cause** `ch_raycast_vehicle_suspension_teleport_damper_kick` (D03): Systems that keep motion history must reset it on teleport or respawn.
- `ch_unity_death_screen_timescale_softlock` (D02) **pairs_with** `ch_levelup_choice_pause_semantics` (D03): Pause semantics for menus.
- `fm_roblox_teleport_data_insecure_or_stale` (D12) **pairs_with** `ch_roblox_teleport_data_missing_or_stripped` (D03): TeleportData is neither secure nor guaranteed to arrive; keep important data server-side.
- `fm_departed_peer_objects_not_cleaned_up` (D12) **pairs_with** `ch_queue_pad_teleport_flush` (D03): Players left behind in queues after leaving.
- `fm_late_joiner_missing_current_state` (D12) **pairs_with** `ch_round_intermission_late_join` (D03): Late joiners in round-based games.
- `fm_roblox_touch_requires_physics_motion_and_cantouch` (D06) **pairs_with** `ch_roblox_kill_brick_touch` (D03): Kill bricks moved into players.
- `fm_roblox_touch_requires_physics_motion_and_cantouch` (D06) **pairs_with** `ch_roblox_queue_pad_touch_membership_drift` (D03): TouchEnded also depends on physical simulation.
- `fm_spawn_overlap_depenetration_launch` (D06) **pairs_with** `ch_raycast_vehicle_suspension_teleport_damper_kick` (D03): Launches after respawn or teleport.
- `fm_swap_remove_changes_enemy_index` (D03) **same_root_cause** `fm_stored_reference_used_after_node_freed` (D05): A saved handle no longer names the object it was saved for.
- `fm_change_callback_skipped_on_authority_side` (D17) **same_root_cause** `fm_rpc_call_remote_skips_sender_state` (D03): A notification or call tied to remote delivery skips the side that originated it.
- `fm_client_writes_shared_state_locally` (D17) **pairs_with** `fm_reward_granted_from_client_trusted_time_or_state` (D03): Shared and reward state belongs on the server.
- `fm_moving_platform_not_synchronized_with_physics` (D03) **same_root_cause** `ch_character_moving_platform_carry` (D06): Carry needs the platform's motion to be visible to the controller.
- `fm_moving_platform_not_synchronized_with_physics` (D03) **same_root_cause** `ch_character_on_descending_platform_jitter` (D06): Update order between platform and character.
- `fm_phaser_group_created_body_friction_defaults_zero` (D03) **same_root_cause** `ch_character_moving_platform_carry` (D06): Carry depends on platform motion being transferred to the rider.
- `fm_reward_granted_from_client_trusted_time_or_state` (D03) **same_root_cause** `ch_roblox_agent_remote_trusts_client` (D17): Server trusts client-supplied reward data.
- `fm_rpc_call_remote_skips_sender_state` (D03) **pairs_with** `fm_late_joiner_missing_current_state` (D12): Late joiners also need the current lobby state.
- `fm_saved_cooldown_or_reward_trusts_device_clock` (D02) **same_root_cause** `fm_reward_granted_from_client_trusted_time_or_state` (D03): Clock or eligibility supplied by the player device can be forged.
- `fm_scene_search_by_type_repeated_every_frame` (D13) **same_root_cause** `ch_horde_spatial_grid_data_layout` (D03): Both are per-frame costs that grow faster than the object count in crowd scenes.
- `fm_teleport_loading_gui_scripts_do_not_run` (D02) **pairs_with** `ch_roblox_teleport_init_failed_retry` (D03): A failed teleport leaves players on the teleport screen; recovery should also clear it.
- `fm_turn_order_tie_left_to_unstable_sort` (D03) **same_root_cause** `fm_lockstep_iteration_order_and_input_desync` (D12): Both come from an order the engine leaves undefined, such as hash iteration or unstable sorting.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_genre_defaults`, `qr_genre_stack` (Trigger A; verified at Trigger B).
- **Detailed References:** [GENRE_UX_CONVENTIONS.md](../../engines/roblox/GENRE_UX_CONVENTIONS.md) · [GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md)
- **Challenge Nodes:** `ch_platformer_forgiveness`, `ch_match3_board_feel`, `ch_survivors_loop_pacing`, `ch_turn_based_combat` (look up with `scripts/qr.py --id` or `--neighbors`).

### Wave 25 challenge nodes (11)

Added by Wave 25 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **GDevelop platformer jumps again beside a wall when its width or animation changes** (`fm_gdevelop_platformer_resizing_beside_wall_allows_extra_jump`; engine gdevelop; platforms web, pc, mobile; code type visual_scripting; game types platformer)
  - Symptom: A platformer character beside a wall can jump again in mid-air while holding the direction into the wall and jump, when its width or angle changes, for example because an animation changes the collision mask.
  - Fix: Use a hidden object with a stable shape as the hitbox so animation changes do not alter the collision mask, and avoid resizing the character while it touches walls.
  - Root cause: Changing the character's width or angle, or an animation changing the collision mask, can push it into the wall, and the engine then treats it as standing on a floor and allows another jump.
  - Self-check (runtime): Stand beside a wall, change animation or width while holding toward the wall, press jump repeatedly in the air. Pass when: The character cannot jump again until it lands on a floor.
  - Sources: https://github.com/4ian/GDevelop/issues/5448

- **GDevelop platformer low fall speed raises jump height** (`ch_gdevelop_platformer_low_fall_speed_raises_jump_height`; engine gdevelop; platforms web, pc, mobile; code type visual_scripting; game types platformer)
  - Symptom: Setting a very low maximum fall speed for a gliding effect noticeably increases the platformer jump height.
  - Fix: Use the abort jump action to cut a jump short, and tune jump and fall settings with the platformer jump evaluator example rather than lowering fall speed alone.
  - Root cause: A low fall speed acts as a brake during the upward part of the jump, so the character rises higher.
  - Self-check (measure): Measure jump height with the normal fall speed and with the low gliding fall speed. Pass when: Jump height stays within the designed range when fall speed is lowered.
  - Sources: https://github.com/4ian/GDevelop/issues/3575

- **GDevelop pixel art distorts while a lerp camera slows down** (`fm_gdevelop_pixel_art_lerp_camera_rounding_distortion`; engine gdevelop; platforms web, pc, mobile; code type visual_scripting; game types platformer)
  - Symptom: An enlarged low-resolution pixel-perfect game with lerp camera motion shows distortions: pixel thickness, such as a character's eye, varies until the camera stops.
  - Fix: Use the pixel-perfect behavior for platformer and top-down games, the camera follow behavior, and the rounding option in game preferences. One report also fixed it by doubling the game's resolution, for example from 96x64.
  - Root cause: Fractional camera positions during lerp make nearest-neighbor scaling sample pixels unevenly from frame to frame.
  - Self-check (runtime): Move the character with the lerp camera and watch thin pixel features as the camera slows. Pass when: Pixel thickness stays constant while the camera moves and stops.
  - Sources: https://github.com/4ian/GDevelop/issues/2155

- **Colyseus maxClients exceeded while async onAuth runs** (`fm_colyseus_maxclients_exceeded_during_async_join`; engine colyseus; platforms web; code type js_ts; game types multiplayer)
  - Symptom: A room with maxClients 1000 reached 1500 players while clients constantly left and entered, because maxClients was not strictly enforced.
  - Fix: Update @colyseus/core to 0.15.22 or later, which fixes it.
  - Root cause: The reserved seat was cleared before the awaited onAuth call, and the client was added to clients only after it finished, leaving a window where extra clients could be accepted.
  - Self-check (runtime): Fill a room to maxClients with slow async onAuth and many simultaneous join attempts. Pass when: The room never holds more clients than maxClients.
  - Sources: https://github.com/colyseus/colyseus/issues/678

- **Colyseus MapSchema delete during player join makes a client delete the wrong id** (`fm_colyseus_mapschema_delete_during_join_removes_wrong_id`; engine colyseus; platforms web; code type js_ts; game types multiplayer)
  - Symptom: When the server deleted a value from a MapSchema while a client was joining, the joining client sometimes deleted the wrong id. Adding at the same time was fine. A workaround delayed bot management with setTimeout.
  - Fix: Update to Colyseus 0.14.0 or later, which fixed the race. Avoid relying on a fixed delay such as 500 ms.
  - Root cause: A delete from the map during the player-add lifecycle raced with the joining client's initial state.
  - Self-check (runtime): Open several clients while the server deletes map entries in onJoin, and compare each client's map with the server. Pass when: Every client map matches the server after joining.
  - Sources: https://github.com/colyseus/colyseus/issues/337

- **Colyseus state set after the first client joins breaks the handshake** (`fm_colyseus_state_set_after_first_client_breaks_handshake`; engine colyseus; platforms web; code type js_ts; game types multiplayer)
  - Symptom: When a room had no state when the first client connected, that client received no state and hit an error such as Cannot read property 'length' of undefined in fossilDelta.
  - Fix: Call this.setState() before the first client joins, for example in onCreate, so the client receives the correct handshake information.
  - Root cause: setState switches the serializer to match the state structure, and the schema structure is sent during the handshake, so a client that joins before setState gets the wrong serializer setup.
  - Self-check (runtime): Connect the first client to a room and check that it receives the initial state without decode errors. Pass when: The first client receives the full initial state.
  - Sources: https://github.com/colyseus/colyseus/issues/350

- **Colyseus client callbacks can fire out of server mutation order** (`ch_colyseus_client_callbacks_fire_out_of_server_mutation_order`; engine colyseus; platforms web; code type js_ts; game types multiplayer)
  - Symptom: When the server pushes to an ArraySchema and then changes a number, the client can receive the number change callback before the array onAdd callback.
  - Fix: Use onStateChange, which runs after all schema callbacks, or send a message after mutating, when logic depends on the order of changes. The maintainer noted the current schema version continues to behave this way.
  - Root cause: Schema callbacks are delivered grouped by field rather than in the order the server mutated them.
  - Self-check (runtime): Mutate an array and a scalar in one server step and log the order of client callbacks. Pass when: Dependent client logic runs only after all related changes are applied.
  - Sources: https://github.com/colyseus/colyseus/issues/702

- **Bevy Replicon dependent event carries an outdated init tick** (`fm_bevy_replicon_dependent_event_carries_outdated_init_tick`; engine bevy_replicon; platforms pc; code type rust; game types multiplayer)
  - Symptom: If the server spawns an entity and immediately sends a dependent event, and replication runs a few frames later because of the tick rate, the client receives the event with the previous init tick. Tests missed it because replication ran every frame in them.
  - Fix: Update to a Replicon release that fixes the init tick. Mark events that do not depend on replicated entities as independent so they are not buffered.
  - Root cause: The tracked init tick was updated when the replication system ran, so an event sent before the next replication run carried the older tick.
  - Self-check (runtime): Configure a low replication tick rate, spawn an entity and send a dependent event in the same frame, and log the event's init tick on the client. Pass when: The event carries the init tick of the spawn and is applied after the entity exists.
  - Sources: https://github.com/simgine/bevy_replicon/issues/333, https://github.com/simgine/bevy_replicon/issues/313

- **Bevy Replicon drains mapped client events before sending** (`fm_bevy_replicon_mapped_client_events_drained_before_send`; engine bevy_replicon; platforms pc; code type rust; game types multiplayer)
  - Symptom: A client system that read events added with add_mapped_client_event never found any, because the sending system drained them first. Non-mapped client events and server events were only read.
  - Fix: Update to a Replicon version where mapped client events are not drained, or read the events before the sending system runs.
  - Root cause: Mapped client events were drained to avoid requiring Clone, unlike the other default network event sending systems.
  - Self-check (runtime): Send a mapped client event and read it from a separate client system in the same frame. Pass when: The client system sees the mapped event.
  - Sources: https://github.com/simgine/bevy_replicon/issues/195

- **NGO NetworkAnimator loses a parameter that changes too fast** (`fm_unity_ngo_networkanimator_loses_fast_parameter_change`; engine unity_ngo; platforms pc; code type csharp; game types multiplayer)
  - Symptom: NetworkAnimator loses a parameter value if it changes too fast, for example when a logical state sets and unsets the same bool in the same frame or a few frames later.
  - Fix: Wait for the next fixed update, for example yield return new WaitForFixedUpdate(), before changing the parameter again, or use animation events or triggers to avoid timing-dependent changes.
  - Root cause: NetworkAnimator checks the Animator at a point in the update order that can miss changes that happen and revert within one full frame.
  - Self-check (runtime): Toggle an animator bool twice within one frame on the owner and compare the value on other clients. Pass when: Clients end with the same parameter value as the owner.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/2354

- **NGO NetworkAnimator fails to sync when the Animator has more than 58 parameters** (`fm_unity_ngo_networkanimator_fails_with_more_than_58_parameters`; engine unity_ngo; platforms pc; code type csharp; game types multiplayer)
  - Symptom: With more than 58 Animator parameters, NetworkAnimator throws during synchronization serialization when the second player connects, and that NetworkBehaviour is skipped and not synchronized. With 58 or fewer there is no error.
  - Fix: Update to an NGO version that removes the limit, or reduce the Animator to 58 or fewer parameters.
  - Root cause: A legacy NetworkAnimator limit provided only up to 32 float values, or 256 bytes, for serialized parameters.
  - Self-check (runtime): Connect a second client to a host whose player Animator has more than 58 parameters and read the console. Pass when: No synchronization serialization exception appears and animations sync.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3095

### Wave 27 challenge nodes (6)

Added by Wave 27 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Coloring a Roblox SpawnLocation does not assign it to a team** (`fm_roblox_spawnlocation_color_does_not_assign_team`; engine roblox; platforms roblox; code type luau; game types multiplayer)
  - Symptom: Players spawn at a SpawnLocation meant for another team, or team spawning does not follow the spawn pad's visible color.
  - Fix: Set SpawnLocation.TeamColor to the team's BrickColor and enable AllowTeamChangeOnTouch if touching should switch teams. BrickColor and Color only change how the spawn looks.
  - Root cause: Team assignment uses the TeamColor property, which is separate from the visual BrickColor and Color properties.
  - Self-check (static): For each team SpawnLocation, compare TeamColor with the intended team and check Neutral and AllowTeamChangeOnTouch. Pass when: Each team spawn has TeamColor equal to its team, regardless of its visual color.
  - Sources: https://create.roblox.com/docs/players/teams

- **Bevy Replicon panics when a client triggers a mapped event with an unmapped entity** (`fm_bevy_replicon_unmapped_client_trigger_panics`; engine bevy_replicon; platforms pc; code type rust; game types multiplayer)
  - Symptom: Triggering a mapped event from the client with an entity that has no mapping crashes the game.
  - Fix: Update to the version that includes pull request 430, which stops treating an unmapped entity as a crash. Until then, only trigger mapped events with entities that are mapped.
  - Root cause: The mapping lookup assumed the entity was mapped and panicked instead of skipping an event that cannot be constructed.
  - Self-check (runtime): Trigger a mapped client event with an unmapped entity. Pass when: The event is skipped or logged, and the game does not crash.
  - Sources: https://github.com/simgine/bevy_replicon/issues/424

- **Bevy Replicon visibility filters ignore updates or removal of the client component** (`fm_bevy_replicon_visibility_filter_misses_client_component_changes`; engine bevy_replicon; platforms pc; code type rust; game types multiplayer)
  - Symptom: Changing or removing a client component used by a visibility filter does not recompute visibility, so entities stay hidden or visible incorrectly.
  - Fix: Update to the version that includes pull request 678, which watches client component changes and removals. Previously only insertion was observed.
  - Root cause: Visibility is recomputed only when watched components change; missing change and removal hooks leave stale visibility.
  - Self-check (runtime): Insert, change and remove the client component and check which replicated entities the client sees. Pass when: Visibility updates after every insert, change and removal.
  - Sources: https://github.com/simgine/bevy_replicon/issues/677

- **NGO 2.13 no longer treats NetworkObjects created before StartHost as in-scene placed** (`fm_unity_ngo_prestart_network_objects_lose_parent_since_2_13`; engine unity_ngo; platforms pc; code type csharp; game types multiplayer)
  - Symptom: With scene management disabled, NetworkObjects instantiated before StartHost are not spawned automatically, and objects parented before the server starts lose their parent.
  - Fix: Spawn those NetworkObjects manually after the server starts, and reparent them on server start. Before 2.13 they counted as in-scene placed and kept their parents.
  - Root cause: The rule for which objects count as in-scene placed changed, so objects created before the network session starts are no longer spawned or parented by that path.
  - Self-check (runtime): Instantiate and parent NetworkObjects before StartHost with scene management off, start the host, and check spawn state and parents. Pass when: Objects are spawned and keep their intended parents.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/4063

- **On an NGO dedicated server, a mixed-authority NetworkTransform never updates** (`fm_unity_ngo_dedicated_server_mixed_authority_networktransform_frozen`; engine unity_ngo; platforms pc; code type csharp; game types multiplayer)
  - Symptom: On a dedicated server, an owner-authoritative NetworkTransform stays at its spawn position when the same NetworkObject has server-authoritative NetworkTransforms on children. A host is unaffected.
  - Fix: Update to an NGO version that includes the registration fix, or move the differently authoritative transforms onto their own NetworkObject. The update list is keyed per NetworkObject without a reference count, so an authority-side transform removes the whole object, including non-authority siblings.
  - Root cause: Registration adds per instance but removal is per object, so mixed authority on one object evicts transforms that still need interpolation.
  - Self-check (runtime): Run a dedicated server with a mixed-authority prefab and compare the server transform with the owner's position. Pass when: The server copy follows the owner.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/4159

- **An NGO NetworkVariable of a custom struct hangs when it is on the player object** (`fm_unity_ngo_custom_struct_networkvariable_needs_memcpy_interface`; engine unity_ngo; platforms pc; code type csharp; game types multiplayer)
  - Symptom: A NetworkVariable holding a custom struct freezes the editor when it is on the spawned player object, while built-in types work.
  - Fix: Make the custom struct implement INetworkSerializeByMemcpy, and implement equality. Generating serialization for the type did not work for the reporter.
  - Root cause: NGO needs to know how to serialize a custom type; without a serialization contract, the variable cannot be handled correctly.
  - Self-check (runtime): Spawn the player object with the custom NetworkVariable and check that the session starts and the value replicates. Pass when: The session starts and the custom value replicates.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/4008

### Wave 28 challenge nodes (8)

Added by Wave 28 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **A-Frame camera FOV changes are ignored once immersive VR starts** (`fm_aframe_camera_fov_ignored_in_immersive_vr`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: The FOV set on a-camera is visible before entering VR, but in VR on a headset the view returns to the original FOV.
  - Fix: This is intended. In immersive mode the WebXR API dictates the projection matrix, including the FOV. To show more of the scene, change the scene layout rather than the FOV.
  - Root cause: The headset runtime supplies the projection that matches its lenses, so an app-chosen FOV would show an incorrect view.
  - Self-check (runtime): Enter VR and compare the rendered projection with the headset's projection. Pass when: The app does not depend on overriding FOV in immersive VR.
  - Sources: https://github.com/aframevr/aframe/issues/5621

- **A Roblox tool with several parts named Handle grips a random one** (`fm_roblox_multiple_parts_named_handle_pick_random_grip`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A character holds a tool by the wrong part, such as a sword blade instead of the hilt.
  - Fix: Include only one part named Handle, as a direct child of the Tool, and weld the other parts to it.
  - Root cause: If multiple parts are named Handle, one is chosen at random as the attachment point for the character's hand.
  - Self-check (runtime): Count descendants named Handle under each Tool. Pass when: Each physical tool has exactly one part named Handle.
  - Sources: https://create.roblox.com/docs/players/tools

- **Roblox pathfinding fails for long distances, exhausted node budgets or extreme heights** (`fm_roblox_pathfinding_limits_fail_long_or_complex_paths`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: An NPC path computation fails or returns no path even though a route seems to exist.
  - Fix: Keep the direct distance from start to finish at or below 3,000 studs, split longer trips into shorter requests, simplify large open areas or mazes that exhaust the 20,000 node budget, check agent parameters such as AgentCanJump and AgentHeight, and keep waypoints within vertical Y of -65,536 to 65,536.
  - Root cause: The pathfinding engine caps direct distance, limits the nodes a computation may explore, fails when agent parameters cannot be satisfied, and ignores waypoints outside the vertical boundary.
  - Self-check (runtime): Log path status, direct distance, and waypoint heights for failed NPC paths. Pass when: Path requests stay within the distance, node and height limits, and agent parameters allow the route.
  - Sources: https://create.roblox.com/docs/characters/pathfinding

- **A Roblox NPC keeps following an old position because path recomputation waits for the whole path** (`fm_roblox_npc_path_not_recomputed_while_waiting_for_move_finished`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A chasing NPC goes to the player's previous position, then starts chasing, instead of updating as the player moves.
  - Fix: Do not block the next path computation on MoveToFinished for the whole route. Recalculate the path frequently and asynchronously so the NPC retargets while moving.
  - Root cause: Waiting for MoveToFinished made the NPC walk every point of the current path before computing the path again.
  - Self-check (runtime): Move the target while the NPC chases and measure how long until the NPC's path aims at the new position. Pass when: The NPC updates its path soon after the target moves.
  - Sources: https://stackoverflow.com/questions/67350103, https://stackoverflow.com/a/67396513, Attribution: Stack Overflow question 67350103 by 10560251; answer 67396513 by 2860267; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/67350103; content paraphrased

- **Godot character movement on iOS feels delayed because of the default touch delay** (`fm_godot_ios_touch_delay_makes_movement_feel_late`; engine godot; platforms mobile; code type gdscript; game types any)
  - Symptom: Touch controls respond late on iOS but not on Android.
  - Fix: Lower the iOS touch delay project setting, input_devices/pointing/ios/touch_delay, and export to iOS again. The default delay is 150 ms.
  - Root cause: iOS imposes a default 150 ms delay on touches, which Godot exposes as a project setting.
  - Self-check (runtime): Measure time from touch to movement response on an iOS device. Pass when: Touch response delay is within the intended threshold.
  - Sources: https://stackoverflow.com/questions/68079417, https://stackoverflow.com/a/68106348, Attribution: Stack Overflow question 68079417 by 14137110; answer 68106348 by 5090885; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/68079417; content paraphrased

- **A-Frame cursor clicks can fire on the other controller's hovered entity** (`fm_aframe_cursor_click_uses_other_controllers_hovered_entity`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: With two VR controllers, pressing the trigger on one controller clicks the entity hovered by the other controller.
  - Fix: Update to the A-Frame version that filters cursor select events by handedness, and set the cursor hand to match the controller. laser-controls passes its hand to the cursor.
  - Root cause: The cursor listened to WebXR select events that fire for any input source, without checking which controller produced them.
  - Self-check (runtime): Hover different entities with each controller, press each trigger, and record which entity receives the click. Pass when: A trigger click goes only to the entity hovered by the same controller.
  - Sources: https://github.com/aframevr/aframe/pull/5782

- **Moving the A-Frame camera directly is overridden by the headset pose in VR** (`fm_aframe_camera_moved_directly_is_overridden_in_vr`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: Camera movement or teleport works on desktop but not in VR mode, or animation driven by a timer looks choppy.
  - Fix: Put the camera inside a rig and move or teleport the rig. Drive continuous motion from a component tick instead of a slow interval.
  - Root cause: In VR the headset pose overrides the camera position, so direct camera changes do not stick. A 100 ms interval animates at 10 fps.
  - Self-check (runtime): Enter VR, move or teleport, and check the rig position and the resulting view. Pass when: Movement and teleports change the view in VR, and motion updates every frame.
  - Sources: https://stackoverflow.com/questions/53957443, https://stackoverflow.com/a/53958511, Attribution: Stack Overflow question 53957443 by 527541; answer 53958511 by 717508; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/53957443; content paraphrased, https://stackoverflow.com/questions/54390197, https://stackoverflow.com/a/54393639, Attribution: Stack Overflow question 54390197 by 10847244; answer 54393639 by 717508; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/54390197; content paraphrased

- **A-Frame teleport on a navmesh snaps back unless the navigation location is updated** (`fm_aframe_teleport_without_nav_location_update_snaps_back`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: After jumping to another floor or position, moving soon afterward teleports the player back.
  - Fix: After teleporting, update the navigation location on movement-controls, for example by calling updateNavLocation.
  - Root cause: The navmesh movement logic still used the old navigation location, so it pulled the player back toward the previous position.
  - Self-check (runtime): Teleport to each shortcut destination, move immediately, and check the player stays there. Pass when: The player remains at the teleport destination after moving.
  - Sources: https://stackoverflow.com/questions/57058442, https://stackoverflow.com/a/57073770, Attribution: Stack Overflow question 57058442 by 7936424; answer 57073770 by 2425787; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/57058442; content paraphrased

### Wave 32 challenge nodes (7)

Added by Wave 32 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **SpriteKit contact delegate methods never fire for static physics bodies** (`fm_ios_spritekit_static_bodies_do_not_generate_contacts`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: SKPhysicsContactDelegate is set, but didBeginContact is never called when bodies touch.
  - Fix: Make the bodies involved dynamic. Static, non-dynamic bodies do not generate contact events. Also avoid strong references from a child node back to the scene, which can create a retain cycle; use self.scene instead.
  - Root cause: A physics body with dynamic set to NO does not generate contact events.
  - Self-check (runtime): Set the contacting bodies to dynamic and check whether the contact delegate is called. Pass when: Contact callbacks fire when the bodies touch.
  - Sources: https://stackoverflow.com/q/21195151, https://stackoverflow.com/a/21195448, Attribution: Stack Overflow question 21195151 by 1219868; answer 21195448 by 201863; licensed CC BY-SA 3.0; https://stackoverflow.com/q/21195151; content paraphrased

- **Netcode for GameObjects 2.13.0 reports an in-scene placed soft synchronization failure for the default player prefab** (`fm_unity_ngo_spawned_player_marked_in_scene_placed_by_second_scene_pass`; engine unity_ngo; platforms pc; code type csharp; game types multiplayer)
  - Symptom: After upgrading to 2.13.0, a client joining through Multiplayer Play Mode logs "NetworkPrefab hash was not found! In-Scene placed NetworkObject soft synchronization failure" for the hash of the default player prefab. Removing the default player prefab makes it go away, and 2.12.0 works without changes.
  - Fix: Keep the spawned player out of the scene that gets processed again. The reporter stopped the failure by calling DontDestroyOnLoad on the player in Awake, so it leaves the common scene. With scene management enabled, the maintainers suggested ActiveSceneSynchronization so spawned players move into the active scene, and SceneMigrationSynchronization so that move is synced to clients.
  - Root cause: A common scene holding the NetworkManager is loaded additively, and both it and the active scene are processed for in-scene placement. SetInScenePlaced.OnProcessScene then runs again for the common scene after Host() has spawned the player there, so the spawned player is flagged as in-scene placed.
  - Self-check (runtime): Use a common scene that loads additively with the active scene, start a host, and join a client. Watch for the soft synchronization failure naming the player prefab hash. Pass when: Clients join without an in-scene placed synchronization failure for the player prefab.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/4049

- **Colyseus WebTransport sessions stay open but datagrams silently stop arriving** (`fm_colyseus_h3_read_loop_stops_silently_on_transient_read_error`; engine colyseus; platforms web; code type js_ts; game types multiplayer)
  - Symptom: With the H3/WebTransport transport and game positions on the unreliable datagram channel, a session under lossy traffic keeps working on the reliable channel, but datagrams stop arriving. No error is logged.
  - Fix: Update @colyseus/h3-transport and @colyseus/sdk to 0.18.3 or later. Before that, both the server and client read loops ended permanently on the first rejected reader.read(), without restarting, while readyState stayed open.
  - Root cause: The read loops treated any read rejection as the end of the stream: the server returned silently and the client logged and broke out. A transient failure under loss or backpressure therefore killed the loop while the session still reported itself open.
  - Self-check (runtime): Run a WebTransport room with about 50% outgoing datagram loss injected, and watch whether datagrams keep arriving while the reliable channel still works. Pass when: Datagrams continue to arrive after transient read errors, or the failure is logged and the session closes.
  - Sources: https://github.com/colyseus/colyseus/issues/975

- **Colyseus WebTransport clients fail the handshake or fail to decode patches when a frame is split across reads** (`fm_colyseus_h3_frame_split_across_reads_breaks_decode`; engine colyseus; platforms web; code type js_ts; game types multiplayer)
  - Symptom: On WebTransport over HTTP/3, clients sporadically fail the handshake with "no welcome data", or ROOM_STATE_PATCH decoding fails with stale refId or missing fields, especially on rooms with a larger initial state.
  - Fix: Update the SDK and transport to versions that reassemble frames, such as @colyseus/sdk 0.17.42 and @colyseus/h3-transport 0.17.11. The fix buffers a pending byte tail across reads and emits only complete length-prefixed frames.
  - Root cause: The reader assumed every stream read contained one or more whole length-prefixed frames. A read can end mid-payload, which truncates the message, or inside the varint length prefix, which throws and aborts the read loop.
  - Self-check (runtime): Connect a WebTransport client to a room with a large initial state under local latency, and repeat joins while checking for handshake and patch decode errors. Pass when: Every frame is decoded whole, and joins and patches succeed.
  - Sources: https://github.com/colyseus/colyseus/issues/934, https://github.com/colyseus/colyseus/issues/946

- **Colyseus clients fail schema decoding with "refId" not found or drift out of sync when a queued frame is overwritten** (`fm_colyseus_encoded_patch_view_mutated_by_next_tick`; engine colyseus; platforms web; code type js_ts; game types multiplayer)
  - Symptom: Clients intermittently fail to decode state with "refId" not found, or their state falls out of sync, when an earlier frame is still waiting in the socket queue or compression buffer as the next tick encodes.
  - Fix: Update to a Colyseus core version that detaches encoded state and patch buffers from the reused internal buffers. The fix copies each patch, full state and unreliable patch so every recipient gets an independent snapshot.
  - Root cause: SchemaSerializer patches and full states were views (subarray) of reused buffers, Encoder.sharedBuffer and fullEncodeBuffer. When timing is not configured, the default for rooms not using defineInput, those views were passed straight to client.raw(), so the next encode mutated a frame that had not been sent yet. The socket then sent a frame with the first patch length but the second patch bytes.
  - Self-check (runtime): Send patches to a slow client so frames queue, and decode every received frame on the client across many ticks. Pass when: Every received frame decodes, with no "refId" not found errors and no divergence from server state.
  - Sources: https://github.com/colyseus/colyseus/issues/987

- **Colyseus calls the onAdd callback twice per object for the first client after a second client joins** (`fm_colyseus_onadd_called_twice_for_first_client_after_second_joins`; engine colyseus; platforms web; code type js_ts; game types multiplayer)
  - Symptom: In the state handler example, the first player in a room sees onAdd fire twice for each object added to a collection once a second player joins, so the UI shows duplicate entries.
  - Fix: Update @colyseus/schema to 4.0.13 or later. The fix was also applied to the JavaScript, Defold and Haxe SDKs. Until then, make onAdd handlers idempotent, for example by keying created views by object id.
  - Root cause: The client callback fired again for objects the first client had already been told about when another client joined.
  - Self-check (runtime): Open the state handler example in two tabs, join from both, and count onAdd calls and created views on the first client. Pass when: onAdd runs once per added object on every client.
  - Sources: https://github.com/colyseus/colyseus/issues/915

- **MonoGame reports gamepad triggers as never pressed on the DX12 and Vulkan backends** (`fm_monogame_dx12_vulkan_trigger_buttons_never_down`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: GamePadState.IsButtonDown(Buttons.LeftTrigger) and RightTrigger always return false on MonoGame 3.8.5.1 Windows DX12, and the same happens on Desktop Vulkan with an Xbox controller. The OpenGL backend still reports the triggers.
  - Fix: Update to a MonoGame version that maps trigger buttons on DX12 and Vulkan. Until then, read the analog Triggers values and compare them with a threshold yourself, or use the OpenGL backend.
  - Root cause: In the DX12 backend, the analog trigger readings were not compared against the trigger threshold when the button mask of GamePadState was built, so the LeftTrigger and RightTrigger bits stayed unset.
  - Self-check (runtime): On DX12 and Vulkan, press each trigger fully and check IsButtonDown for LeftTrigger and RightTrigger. Pass when: Both trigger buttons report down when pressed past the threshold.
  - Sources: https://github.com/MonoGame/MonoGame/issues/9543

### Wave 34 Thin-Coverage Challenge Playbook & Micro-Insights

#### Phaser Matter.js bodies produce inverted collisions when scaled negatively or to zero (`ch_phaser_matterjs_negative_scale_collision_inversion`)
- **Symptom:** Character or enemy hitboxes pass through floors, stick to walls, or bounce in the wrong direction after flipping horizontally via negative scale.
- **Fix:** Keep physics body scale strictly positive (`> 0`) and flip visuals with `sprite.setFlipX(true)` instead of `setScale(-1, 1)`; if asymmetric physics hulls must flip, upgrade to Phaser 4.3+ (Matter PR #713 fix) and never pass `0` scale.
- **Micro-insights:**
  - Passing `scaleX === 0` or `scaleY === 0` can still trigger vertex-flip logic in Matter.js; guard scale inputs with `Math.max(minScale, Math.abs(s))`.
  - Separating visual `flipX` from physics body transforms is a universal 2D platformer/action best practice.
- **Self-check (runtime):** Flip a Matter.js character left and right across a sloped floor in a headless physics test and assert positive signed polygon area and zero floor penetration.
- **Sources:** [1](https://github.com/phaserjs/phaser/issues/7247)

#### libGDX hexagonal Tiled maps misalign staggered rows when top-left TMX origin is not Y-flipped (`ch_libgdx_hexagonal_tiled_map_y_axis_flip_offset`)
- **Symptom:** Strategy/tactics hex tiles render shifted relative to click/touch picking coordinates or leave zigzag gaps at map edges.
- **Fix:** Use a current libGDX `HexagonalTiledMapRenderer` (includes PR #6607 fix) and ensure world-to-hex picking converts screen Y into the same bottom-left space and parity (`staggerindex` odd/even) as the renderer.
- **Micro-insights:**
  - Flipping Y on an even-height hex map flips odd/even stagger parity (`(mapHeight - 1 - row) % 2 != row % 2`), shifting every row by half a tile if overlooked.
  - Write a round-trip unit test: `hexToWorld(worldToHex(p))` must land inside the exact same cell for both even and odd map heights.
- **Self-check (runtime):** Run a unit test picking the center of every cell in both 5x5 and 6x6 staggered hex maps and assert 100% exact `(col, row)` round-trip matches.
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/4891)

#### GDevelop Shift modifier key stays stuck pressed after focus loss or key combo (`ch_gdevelop_shift_key_stuck_released_in_game`)
- **Symptom:** Player stays permanently sprinting or crouching even after releasing Shift until they press and release Shift again.
- **Fix:** Reset held-key input state on window `blur` / `visibilitychange` events, and where possible sync modifier state from `KeyboardEvent.shiftKey` on subsequent events rather than trusting `keyup` alone.
- **Micro-insights:**
  - Holding Shift + Alt-Tab (or Cmd+Shift+4 screenshot on macOS) delivers `keydown` to the game but swallows `keyup` at the OS level.
  - Every web/desktop game needs a global `blur` handler that clears all held movement and modifier flags.
- **Self-check (runtime):** Simulate `keydown('Shift')` followed by `window.dispatchEvent(new Event('blur'))` and assert `isKeyPressed('Shift')` returns `false`.
- **Sources:** [1](https://github.com/4ian/GDevelop/issues/5273)

#### GDevelop HUD logic drifts when trying to branch on rendered Text/BBText color instead of state variables (`ch_gdevelop_text_color_getter_missing_state_drift`)
- **Symptom:** Event sheets break or fail to toggle UI states cleanly when attempting to read back text color to decide whether a button/status is active or locked.
- **Fix:** Store semantic UI state in an object variable (e.g., `status = "ready" | "cooldown" | "disabled"`) and drive both gameplay conditions and text color actions purely from that variable.
- **Micro-insights:**
  - Color formats (`"255;0;0"`, `#FF0000`, alpha variations) make visual-property readbacks brittle across engine updates.
  - One-way data flow (variable -> visual styling) prevents UI/gameplay desync in visual-scripting engines.
- **Self-check (static):** Review event sheets to confirm all HUD/button branches read semantic object/scene variables rather than visual text properties.
- **Sources:** [1](https://github.com/4ian/GDevelop/issues/3283)

#### MonoGame iOS `while (TouchPanel.IsGestureAvailable)` deadlocks because gesture flag stays constant during Update (`ch_ios_monogame_isgestureavailable_while_loop_lockup`)
- **Symptom:** Game freezes completely on the first swipe/tap gesture on iOS MonoGame.
- **Fix:** Replace unbounded `while (TouchPanel.IsGestureAvailable)` loops with an `if (TouchPanel.IsGestureAvailable)` check (or a strictly bounded `for` loop consuming at most N gestures per tick via `TouchPanel.ReadGesture()`).
- **Micro-insights:**
  - Bounding per-frame input-queue drains (`maxGestures = 8`) protects against both MonoGame iOS gesture lockups and touch-flood stalls.
  - Attribution: paraphrased from verified Stack Overflow Q&A 16268246 (CC BY-SA 4.0).
- **Self-check (static):** Lint C# input handlers for `while (TouchPanel.IsGestureAvailable)` and require `if` or a bounded iteration cap.
- **Sources:** [1](https://stackoverflow.com/q/16268246)

#### Box2D custom polygon shapes crash with area assertion if vertices are wound clockwise (`ch_ios_box2d_clockwise_polygon_winding_assert_crash`)
- **Symptom:** Game crashes immediately inside `b2PolygonShape::Set()` with an area/epsilon assertion when spawning custom-shaped terrain or hitboxes.
- **Fix:** Compute the signed shoelace area of every procedural or imported polygon before calling `shape.Set(vertices, count)` and reverse the vertex array automatically if `signedArea < 0` (also asserting `abs(signedArea) > b2_epsilon` and `3 <= count <= b2_maxPolygonVertices`).
- **Micro-insights:**
  - Flipping Y coordinates between top-left UI editors and bottom-left Box2D world space silently reverses CCW polygons into CW polygons.
  - Attribution: paraphrased from verified Stack Overflow Q&A 7546117 (CC BY-SA 4.0).
- **Self-check (runtime):** Run unit tests on all exported/procedural polygon hitboxes asserting CCW positive signed area `> 1e-5` and convexity before `b2PolygonShape::Set`.
- **Sources:** [1](https://stackoverflow.com/q/7546117)

#### Roblox StreamingEnabled causes client nil-index errors when scripts assume full world replication at join (`ch_roblox_client_server_streaming_missing_instance_nil`)
- **Symptom:** LocalScripts work in small Studio test maps or near spawn, then throw nil-index errors in full multiplayer worlds or after teleporting.
- **Fix:** Never assume distant world instances exist on the client at join: use `CollectionService:GetInstanceAddedSignal()` for reactive binding, `:WaitForChild(name, timeout)` with nil guards, or `ModelStreamingMode.Persistent` sparingly for critical global landmarks.
- **Micro-insights:**
  - Instances can also stream *out* when the player walks away, so pair `GetInstanceAddedSignal` with `GetInstanceRemovedSignal` to disconnect listeners and prevent memory leaks.
  - Test every genre loop in Studio with StreamingEnabled on and a low `StreamingTargetRadius` (e.g., 64 studs) to expose hidden startup assumptions.
- **Self-check (runtime):** Run a Studio playtest with `StreamingEnabled = true` and `StreamingMinRadius = 64` while teleporting across map extremes and assert zero nil-index errors.
- **Sources:** [1](https://create.roblox.com/docs/projects/client-server)

#### Roblox MemoryStoreService data vanishes on TTL expiry and must never hold durable progression (`ch_roblox_memorystore_sorted_map_ephemeral_matchmaking_ttl`)
- **Symptom:** Matchmaking queues stall on stale entries or player progression disappears when stored in MemoryStore instead of DataStore.
- **Fix:** Use `MemoryStoreService` exclusively for short-lived cross-server coordination (matchmaking queues, active trade locks, live session rosters) with tight TTLs and `pcall` exponential-backoff retries; persist all durable player progress in `DataStoreService`.
- **Micro-insights:**
  - Choose the right primitive: `Queue` for FIFO matchmaking, `SortedMap` for skill-bracketed matching or live top-N boards, and `HashMap` for fast key-value session state.
  - Keep TTLs short (e.g., 60–300 s with heartbeat refresh) so crashed servers do not leave ghost players in matchmaking queues.
- **Self-check (static):** Audit all `MemoryStoreService` calls to confirm every write specifies a bounded TTL, wraps calls in `pcall` backoff, and never stores permanent inventory/currency.
- **Sources:** [1](https://create.roblox.com/docs/cloud-services/memory-stores)

#### Roblox genre loops miss 16.67 ms (60 FPS) budget unless hot Luau/physics scopes are profiled in MicroProfiler (`ch_roblox_microprofiler_frame_budget_target_16_6ms`)
- **Symptom:** Game feels smooth on a developer desktop PC but stutters below 30 FPS on phones or during wave/enemy spikes.
- **Fix:** Wrap every major gameplay subsystem (`Heartbeat` AI, projectile step, UI update) in `debug.profilebegin(label)` / `debug.profileend()`, capture a MicroProfiler HTML dump under peak enemy count, and optimize any bar exceeding its frame-budget slice.
- **Micro-insights:**
  - Exact budget math: `1000 ms / 60 FPS = 16.67 ms` total frame time; leave at least 30% headroom on desktop (~10–11 ms) to stay smooth on mobile devices.
  - Always pair `debug.profilebegin` with `debug.profileend` on every return path so MicroProfiler labels do not leak across frames.
- **Self-check (measure):** Capture a 300-frame MicroProfiler dump during peak gameplay load and assert 95th-percentile frame time stays <= 16.67 ms.
- **Sources:** [1](https://create.roblox.com/docs/studio/microprofiler)

#### Godot toggling Viewport.use_xr on then off leaves the main viewport rendering black (`ch_vr_godot_use_xr_toggle_black_screen`)
- **Symptom:** Switching from VR mode back to flat-screen mode (e.g., for menus or hybrid desktop play) produces a permanent black screen.
- **Fix:** Avoid toggling `use_xr` repeatedly on the root viewport; host XR rendering inside a dedicated `SubViewport` or cleanly shut down and reinitialize the XRInterface/window render target when switching modes (and update past the #125983 fix).
- **Micro-insights:**
  - Hybrid flat+VR games should treat XR session teardown as an explicit scene/viewport transition, not a boolean flip mid-frame.
  - Always test VR -> flat -> VR round-trip transitions in automated smoke runs.
- **Self-check (runtime):** Enable `use_xr`, render 10 frames, disable `use_xr`, render 10 frames, and assert non-black desktop framebuffer output.
- **Sources:** [1](https://github.com/godotengine/godot/issues/126164)

#### Godot non-1.0 scaling_3d_scale breaks stereo XR rendering (`ch_vr_godot_scaling_3d_breaks_xr_viewport`)
- **Symptom:** XR headset view renders corrupted, cropped, or completely broken after enabling 3D resolution scaling or FSR in project settings.
- **Fix:** Lock `viewport.scaling_3d_scale = 1.0` on XR viewports and control headset render resolution through the OpenXR interface (`XRInterface.render_target_size_multiplier`) instead.
- **Micro-insights:**
  - Desktop FSR/3D scaling presets copied into a VR project are a frequent hidden culprit behind broken headset output.
  - Use `XRInterface.render_target_size_multiplier` (e.g., 0.8–1.0) so the OpenXR compositor handles stereo upscaling and foveation cleanly.
- **Self-check (static):** Assert `rendering/scaling_3d/scale == 1.0` in `project.godot` (or on the XR viewport at runtime) for all XR export presets.
- **Sources:** [1](https://github.com/godotengine/godot/issues/124808)

#### WebXR `updateTargetFrameRate()` resolves asynchronously; do not assume immediate refresh switch (`ch_vr_webxr_update_target_frame_rate_promise_timing`)
- **Symptom:** Comfort vignette, motion prediction, or fixed-timestep accumulators hitch during 72 Hz <-> 90 Hz / 120 Hz WebXR refresh-rate transitions.
- **Fix:** Await `session.updateTargetFrameRate(target)` only for supported values in `session.supportedFrameRates`, handle promise rejection gracefully, and update frame-budget heuristics inside the `frameratechange` event using `session.frameRate`.
- **Micro-insights:**
  - Always check `session.supportedFrameRates` first; requesting an unsupported rate rejects the promise with `InvalidStateError`.
  - Keep simulation physics on a fixed timestep decoupled from `session.frameRate` so refresh changes never alter jump height or speed.
- **Self-check (runtime):** Mock `XRSession.updateTargetFrameRate` with a delayed promise and assert physics step size stays constant and UI budget updates only on `frameratechange`.
- **Sources:** [1](https://github.com/immersive-web/webxr/issues/1449)

## Wave 44: Challenge Playbook & Micro-Insights

### A copied Roblox TerrainRegion cannot be sent between client and server (`ch_roblox_terrain_region_snapshots_do_not_replicate`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A building or puzzle game saves a level state as a TerrainRegion on one side and expects to restore that same snapshot on the other side.
- **Root cause:** Terrain:CopyRegion() stores terrain in a TerrainRegion. The documentation for CopyRegion() and PasteRegion() states that TerrainRegion data does not replicate between server and client.
- **Fix:** Keep the TerrainRegion on the side that created it. Copy and paste shared gameplay terrain in a server Script, and send only identifiers or instructions between client and server.
- **Self-check (runtime):** Create a server-side terrain snapshot, change the terrain, paste the snapshot back on the server, and compare the resulting terrain on the server and two clients. Pass when: Shared terrain returns to the saved state for every client, and no RemoteEvent carries a TerrainRegion.
- **Micro-insights:** Synopsis: Terrain state, group roles and tile selection in shared games (syn_D03_5_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_created_surface_appearance_maps_fixed_and_editable_images_checkerboard`: Some Roblox data does not replicate from one side to the other.
- **Playbooks:** [roblox/GENRE_UX_CONVENTIONS.md](../../engines/roblox/GENRE_UX_CONVENTIONS.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Terrain)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox group roles checked by Rank or cached results give the wrong team or permissions (`ch_roblox_group_roles_rank_not_hierarchy_and_cached`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A social game assigns the wrong role, misses a player's second role, or still sees an old membership after the player joins a group.
- **Root cause:** GroupService:GetRolesInGroupAsync() returns only public roles, ordered from highest to lowest. A role's Rank is kept for backward compatibility and does not determine its position in the hierarchy. Results are cached separately per peer. If the player joins through GroupService:PromptJoinAsync(), only the client cache where the prompt appeared is cleared.
- **Fix:** Identify allowed roles by their stable Id and inspect the whole Roles array. Treat a newly joined player's server-side cached result as possibly stale, and do not use client results alone to authorize server actions.
- **Self-check (runtime):** Check a mock or test response containing several roles whose numeric Rank order differs from the returned order, and compare access decisions by role Id. Pass when: Access depends on configured role IDs, and every relevant public role is considered.
- **Micro-insights:** Synopsis: Terrain state, group roles and tile selection in shared games (syn_D03_5_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_playerownsasset_inventory_visibility_and_wrong_item_types`: Both use Roblox web-backed player information for access decisions.
- **Playbooks:** [roblox/GENRE_UX_CONVENTIONS.md](../../engines/roblox/GENRE_UX_CONVENTIONS.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/GroupService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Joining a friend through Roblox GetPlayerPlaceInstanceAsync fails for reserved servers (`ch_roblox_getplayerplaceinstance_returns_jobid_not_reserved_id`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A lobby's join-friend button works for public servers but fails when the friend is in a reserved match server.
- **Root cause:** TeleportService:GetPlayerPlaceInstanceAsync() returns the JobId of the player's server, not a reserved-server identifier. Only the server can call it, it does not work in Studio playtests, and it can return incorrect information while the user is teleporting.
- **Fix:** On the server, wrap the lookup in pcall and inspect the returned error. For a public server, pass the returned JobId as TeleportOptions.ServerInstanceId to TeleportService:TeleportAsync(). For reserved matches, save the TeleportOptions.ReservedServerId in server-controlled storage when creating the match and use that stored value.
- **Self-check (runtime):** In a published test experience, locate players in a public server and in a reserved server, join each one, and verify the destination; also test an offline player. Pass when: Both destination types work, and a failed lookup leaves the player in the lobby with a clear error.
- **Micro-insights:** Synopsis: Joining other players and arriving after a teleport (syn_D03_6_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_localplayer_arrived_from_teleport_missed_by_late_connection`: Both are parts of the teleport flow between lobbies and matches.
- **Playbooks:** [roblox/GENRE_UX_CONVENTIONS.md](../../engines/roblox/GENRE_UX_CONVENTIONS.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/TeleportService), [2](https://create.roblox.com/docs/reference/engine/classes/TeleportOptions)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox round or race misses teleport arrival because its client connects too late (`ch_roblox_localplayer_arrived_from_teleport_missed_by_late_connection`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Some players arrive in a match without receiving the starting loadout display or the data sent with the teleport.
- **Root cause:** TeleportService.LocalPlayerArrivedFromTeleport can fire before a late LocalScript connects to it. The documentation says to connect immediately in a LocalScript parented to ReplicatedFirst.
- **Fix:** Read TeleportService:GetLocalPlayerTeleportData() from the client when the destination scene initializes, and connect to the arrival event immediately in ReplicatedFirst only if the event itself is needed. Treat teleport data as untrusted and store important values such as currency on the server.
- **Self-check (runtime):** Delay the destination script's startup in a published teleport test and compare the event-based reader with a reader that calls GetLocalPlayerTeleportData() during initialization. Pass when: The destination always recovers the arrival data, regardless of when its initialization runs.
- **Micro-insights:** Synopsis: Joining other players and arriving after a teleport (syn_D03_6_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_playeradded_missed_for_players_already_present`: A late connection can miss an event that already fired.; `pairs_with` `ch_roblox_event_rsvp_fails_after_event_starts`: Both connect players to live multiplayer events or matches.
- **Playbooks:** [roblox/GENRE_UX_CONVENTIONS.md](../../engines/roblox/GENRE_UX_CONVENTIONS.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/TeleportService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox VR recentering or headset-state checks do not work from a server script (`ch_roblox_vr_recenter_only_works_in_localscript`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A seated racing or cockpit game tries to recenter the player's view at the start of a round, but the VR view stays offset.
- **Root cause:** VRService:RecenterUserHeadCFrame() and VRService:GetUserCFrameEnabled() work only when used in a LocalScript, because VR device state belongs to the client.
- **Fix:** Have the server notify the intended player through a RemoteEvent when a round or seat change occurs, and call VRService:RecenterUserHeadCFrame() in that player's LocalScript. Check Enum.UserCFrame.Head with VRService:GetUserCFrameEnabled() on the same client.
- **Self-check (runtime):** Run a VR play test that triggers recentering from the server and then through a client handler, and record the headset availability check on the client. Pass when: Every recenter and headset-availability call executes in the local player's LocalScript, and the recenter request changes that player's view.
- **Micro-insights:** Synopsis: VR controls and range checks that depend on client or ray state (syn_D03_7_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_replication_focus_calls_from_localscript_do_nothing`: Both APIs work only on one side of the client-server boundary.; `pairs_with` `ch_babylon_webxr_controller_mesh_loaded_may_never_fire`: Both concern VR device and controller state.
- **Playbooks:** [roblox/GENRE_UX_CONVENTIONS.md](../../engines/roblox/GENRE_UX_CONVENTIONS.md#wave-44-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/VRService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Phaser Arcade physics Image cannot play the animations needed by a character or enemy (`ch_phaser_arcade_image_cannot_play_sprite_animations`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** Enemies, coins or power-ups created with this.physics.add.image() move and collide but cannot show their frame animations.
- **Root cause:** Phaser.Physics.Arcade.Image extends Image and adds physics components only. It does not include the animation component used by Phaser.Physics.Arcade.Sprite.
- **Fix:** Create animated characters and pickups with this.physics.add.sprite(). Keep this.physics.add.image() for objects that do not need frame animation, such as static scenery or simple bullets.
- **Self-check (runtime):** Scan the scene's physics objects and flag any object created as an Arcade Image that gameplay tries to animate. Pass when: Every physics object that plays frame animations is an Arcade Sprite.
- **Micro-insights:** Synopsis: Terrain state, group roles and tile selection in shared games (syn_D03_5_w44). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_phaser_arcade_static_body_not_updated_after_origin_change`: Both concern choosing and using Phaser Arcade objects.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/physics/arcade/ArcadeImage.js), [2](https://github.com/phaserjs/phaser/blob/v4.3.0/src/physics/arcade/ArcadeSprite.js), [3](https://github.com/phaserjs/phaser/blob/v4.3.0/src/physics/arcade/Factory.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Clicking a Phaser isometric, hexagonal or staggered map fails to select a tile (`ch_phaser_worldtotilex_returns_null_for_isometric_maps`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A strategy or puzzle game converts a pointer position with worldToTileX() or worldToTileY() and gets null instead of the clicked tile.
- **Root cause:** Phaser's GetWorldToTileXFunction returns a converter only for orthogonal maps and returns null for isometric, hexagonal and staggered maps; GetWorldToTileYFunction supports orthogonal and staggered maps (via StaggeredWorldToTileY) and returns null for isometric and hexagonal maps. Because non-orthogonal projections generally require both coordinates, single-axis conversion fails on those maps.
- **Fix:** Use Tilemap.worldToTileXY() with both world coordinates for isometric, hexagonal and staggered maps, and handle a missing result before placing units or changing tiles.
- **Self-check (runtime):** For each supported map orientation, convert several tile centers to world coordinates and back, and compare the resulting tile coordinates. Pass when: Every round trip returns the original tile coordinates.
- **Micro-insights:** Synopsis: Terrain state, group roles and tile selection in shared games (syn_D03_5_w44). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `fm_phaser_isometric_tiles_clipped_when_camera_moves`: Isometric maps need projection-specific handling.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/tilemaps/Tilemap.js), [2](https://github.com/phaserjs/phaser/blob/v4.3.0/src/tilemaps/components/GetWorldToTileXFunction.js), [3](https://github.com/phaserjs/phaser/blob/v4.3.0/src/tilemaps/components/GetWorldToTileYFunction.js), [4](https://github.com/phaserjs/phaser/blob/v4.3.0/src/tilemaps/components/GetWorldToTileXYFunction.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### A short-range Babylon.js ray hits boxes beyond its intended length (`ch_babylon_ray_intersectsbox_ignores_ray_length`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** A melee reach check, proximity sensor or VR grabbing test reports targets that are far away along the same direction.
- **Root cause:** Ray.intersectsBox() calls Ray.intersectsBoxMinMax(), which tests the forward direction without using the ray's length. The documentation says this is by design, for performance.
- **Fix:** Treat Ray.intersectsBox() as a broad-phase test. Follow it with a distance check against the intended range, or calculate the entry distance of the ray into the box and reject distances greater than the allowed range.
- **Self-check (runtime):** Cast a ray with a short length toward one box inside that length and another box farther along the same line, and record both the raw box result and the filtered result. Pass when: The filtered gameplay check accepts only the box within range.
- **Micro-insights:** Synopsis: VR controls and range checks that depend on client or ray state (syn_D03_7_w44). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `ch_babylon_webxr_controller_mesh_loaded_may_never_fire`: VR controllers commonly cast rays to select or grab objects.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/Culling/ray.core.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

### A Babylon.js VR game waits forever for a controller model to load (`ch_babylon_webxr_controller_mesh_loaded_may_never_fire`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** A VR interaction system attaches its tools only after onMeshLoadedObservable fires, and players using some input types never get those tools.
- **Root cause:** Babylon WebXRInputSource loads a motion controller only for a tracked-pointer input with a gamepad. It notifies onMeshLoadedObservable once, only after loadModel() succeeds and a root mesh exists. If model loading is disabled or rendering is skipped, the event does not fire, and subscribing after it fired misses it.
- **Fix:** Initialize essential VR interactions without requiring the controller model. Subscribe to onMeshLoadedObservable when the input source is added, and also check the input source's existing motionController root mesh. Attach fallback visuals or interaction objects to the input source's pointer or grip.
- **Self-check (runtime):** Create test input sources with controller model loading enabled, disabled, and already completed before subscription, and check that each usable input source receives its interaction objects. Pass when: Every supported input source can use the interaction, whether or not a controller model loads.
- **Micro-insights:** Synopsis: VR controls and range checks that depend on client or ray state (syn_D03_7_w44). API names were checked against Babylon.js 9.40.0. Consider but test (consider_but_test, low confidence): Attaching fallback interaction objects to the pointer or grip immediately may feel the same to players as waiting for the controller model. Test: Run the same grabbing task with and without controller models and record whether the interaction object appears at the expected place and responds to input.
- **Linked challenges:** `pairs_with` `fm_xr_input_source_kind_lacks_expected_pose_or_axis`: Controller visuals depend on the XR input source.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/XR/webXRInputSource.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

## Wave 49: Challenge Playbook & Micro-Insights

### Clicking or hovering a Phaser staggered isometric map selects the wrong tile (`ch_phaser_staggered_world_to_tile_returns_wrong_tile`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** On a staggered map, getTileAtWorldXY() returns a neighboring tile for most points, so clicks, hover highlights and tile placement land on the wrong cell.
- **Root cause:** StaggeredWorldToTileXY picked the row from the tile's bounding box, but the boxes of neighboring rows overlap by half a tile, so a point in the top half of a box is often in the row above. It also added half a tile for odd rows instead of taking it off, so odd rows were one tile off to the right.
- **Fix:** Update Phaser to 4.3.0 or later (PR #7404). With snapToFloor, the function now finds the diamond the point is in: in half-tile units the diamond centers are where u + v and u - v are both even, so it rounds to that grid and converts back to tile x and y. The unsnapped fractional result is unchanged.
- **Self-check (runtime):** For every tile in a staggered test map, convert the tile's center and its four inner corners to world coordinates and back with getTileAtWorldXY(..., true), including odd rows and a layer with offset, scale and scroll. Pass when: Every center and inner corner maps back to its own tile.
- **Micro-insights:** Synopsis: Tile-based board and map mechanics in Phaser tilemaps (syn_D03_2_w49). In the fix's tests, 2295 of 3034 sampled points mapped to the wrong tile before the change. The old tests expected the wrong results, for example (32, 32), the center of tile (0, 1), was expected to be (1, 2). API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Linked challenges:** `pairs_with` `ch_phaser_worldtotilex_returns_null_for_isometric_maps`: Both are Phaser tile coordinate conversions on non-orthogonal maps.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/tilemaps/components/StaggeredWorldToTileXY.js), [2](https://github.com/phaserjs/phaser/pull/7404)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

### Objects from a Tiled isometric map appear in the wrong place in Phaser (`ch_phaser_isometric_create_from_objects_misplaces_tiled_objects`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** When a Phaser isometric map is built from a Tiled JSON file, objects created with createFromObjects() are shifted or placed at the wrong positions compared with how Tiled shows them.
- **Root cause:** On isometric maps Tiled stores object positions unprojected, in units of tileHeight along both map axes, and projects them with pixelToScreenCoords. createFromObjects() used x - y and (x + y) / (tileWidth / tileHeight), which only matches 2:1 tiles and still leaves every object half a tile to the left, because tile (0, 0)'s top corner is at tileWidth / 2 in Phaser's isometric layer.
- **Fix:** Update Phaser to 4.3.0 or later (PR #7408). The position is now projected the way Tiled does it, relative to that top corner, and tile objects on isometric maps use the bottom center. Orthogonal and other orientations are unchanged.
- **Self-check (runtime):** Render the same isometric Tiled map with Tiled's tmxrasterizer and with Phaser, using tiles that are not 2:1, and compare the positions of point and tile objects. Pass when: Every object appears at the same place in Phaser as in Tiled.
- **Micro-insights:** Synopsis: Tile-based board and map mechanics in Phaser tilemaps (syn_D03_2_w49). API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Linked challenges:** `pairs_with` `ch_phaser_staggered_world_to_tile_returns_wrong_tile`: Both are Phaser positions on isometric-style Tiled maps.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/tilemaps/Tilemap.js), [2](https://github.com/phaserjs/phaser/pull/7408)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

### A Tiled hexagonal map with tiles rotated by 120 degrees fails to load in Phaser (`ch_phaser_hexagonal_120_rotation_flag_breaks_map_load`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** Loading a hexagonal Tiled map that contains tiles rotated by 120 degrees throws: TypeError: Cannot read properties of undefined (reading '2') at AssignTileProperties.
- **Root cause:** On hexagonal maps Tiled marks a tile rotated by 120 degrees with a fourth GID bit, 0x10000000. ParseGID cleared only the three flip flags, so the bit stayed in the GID and the tile lookup failed. Tile objects with the bit kept the wrong gid the same way.
- **Fix:** Update Phaser to 4.3.0 or later (PR #7440). ParseGID now clears the 0x10000000 bit and records it as rotatedHexagonal120 in the parsed GID data.
- **Self-check (runtime):** Load a hexagonal Tiled map with at least one tile and one tile object rotated by 120 degrees, and check that the map loads and the parsed flags. Pass when: The map loads without error, and 120-degree rotated tiles report rotatedHexagonal120.
- **Micro-insights:** Synopsis: Tile-based board and map mechanics in Phaser tilemaps (syn_D03_2_w49). ParseTileLayers sets the rotation of tiles on hexagonal maps from the flags: the anti-diagonal flag adds 60 degrees and rotatedHexagonal120 adds 120 degrees, with horizontal and vertical flips applied before the rotation. API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Linked challenges:** `pairs_with` `ch_libgdx_hexagonal_tiled_map_y_axis_flip_offset`: Both are hexagonal Tiled map import problems.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/tilemaps/parsers/tiled/ParseGID.js), [2](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/tilemaps/typedefs/GIDData.js), [3](https://github.com/phaserjs/phaser/pull/7440)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

### Tiles rotated in Tiled draw unrotated on a Phaser TilemapGPULayer (`ch_phaser_gpu_tilemap_layer_ignores_tile_rotation`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** On a TilemapGPULayer, tiles placed with a rotation in Tiled, such as arrows made from one base tile, draw in their unrotated direction, and rotated multi-tile art looks torn apart. The CPU TilemapLayer draws the same map correctly.
- **Root cause:** Tiled encodes 90-degree tile rotations with the anti-diagonal flip flag, which the parser turns into tile.rotation (0, 90, 180 or 270 degrees) plus tile.flipX. generateLayerDataTexture packed only flipX and flipY into the layer data texture and dropped rotation, so the shader could not know a tile was rotated.
- **Fix:** Update Phaser to 4.3.0 or later (PR #7338). The rotation is now stored as a 0 to 3 quadrant in bits 24 and 25 of the layer data texel, and the fragment shader rotates the sampling UV around the tile center before applying the flip flags, matching the CPU path's rotate-then-flip order.
- **Self-check (runtime):** Build a Tiled map with tiles rotated 90, 180 and 270 degrees, including a multi-tile object, and render it once with TilemapGPULayer and once with TilemapLayer. Pass when: The GPU layer matches the CPU layer for every rotated tile.
- **Micro-insights:** Synopsis: Tile-based board and map mechanics in Phaser tilemaps (syn_D03_2_w49). API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Linked challenges:** `pairs_with` `ch_phaser_tile_flipy_set_from_code_shifts_webgl_tile`: Both are Phaser tile flip or rotation rendering bugs.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/tilemaps/TilemapGPULayer.js), [2](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/renderer/webgl/shaders/src/TilemapGPULayer.frag), [3](https://github.com/phaserjs/phaser/pull/7338)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

### Every animated tile after the first shows the wrong frames on a Phaser TilemapGPULayer (`ch_phaser_gpu_tilemap_layer_wrong_animated_tiles_after_first`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** On a TilemapGPULayer with more than one animated tile type, only the first animated tile animates correctly; the others show wrong tiles or frames.
- **Root cause:** createAnimationDataTexture stored the raw animation ordinal in _animationDataIndexMap, but each animation header takes 2 texels (duration and frame offset) and the shader reads the header at that index. Only ordinal 0 landed on a valid header.
- **Fix:** Update Phaser to 4.3.0 or later (PR #7337). The map now stores the texel offset, ordinal times 2, the same way the frame offset is already stored.
- **Self-check (runtime):** Use a TilemapGPULayer with at least three different animated tiles and watch each one through a full animation cycle. Pass when: Every animated tile cycles through its own frames.
- **Micro-insights:** Synopsis: Tile-based board and map mechanics in Phaser tilemaps (syn_D03_2_w49). API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/tilemaps/Tileset.js), [2](https://github.com/phaserjs/phaser/pull/7337)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

### Empty cells of a Phaser TilemapGPULayer cover what is drawn beneath them (`ch_phaser_gpu_tilemap_layer_empty_cells_paint_tile_zero`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** On a TilemapGPULayer, empty cells are painted with the first tile of the tileset, hiding sprites or lower layers, and stacked GPU layers hide one another.
- **Root cause:** Empty cells were not discarded in the fragment shader. getTileTexelCoord() returns (0, 0) for an empty tile, so it sampled the top-left texel of tile 0, which is opaque in most tilesets.
- **Fix:** Update Phaser to 4.3.0 or later (PR #7336), which discards empty fragments in the fragment shader.
- **Self-check (runtime):** Put a sprite under a TilemapGPULayer that has empty cells, and stack two GPU layers with empty cells in the upper one. Pass when: Empty cells are transparent and show what is beneath them.
- **Micro-insights:** Synopsis: Tile-based board and map mechanics in Phaser tilemaps (syn_D03_2_w49). API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/renderer/webgl/shaders/src/TilemapGPULayer.frag), [2](https://github.com/phaserjs/phaser/pull/7336)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

### Flipped tiles on a Phaser TilemapGPULayer show thin lines of other tiles along their edges (`ch_phaser_gpu_tilemap_layer_flipped_tiles_bleed_neighbor_texels`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** On a TilemapGPULayer, tiles flipped in Tiled show a one-pixel line of an unrelated tile along an edge: horizontal lines for flipY and vertical lines for flipX. Unflipped tiles are fine, and the lines can appear only briefly while the page loads.
- **Root cause:** When sampling a flipped tile, the shader could pick a texel just outside the tile's own frame in the tileset.
- **Fix:** Update Phaser to 4.3.0 or later (PR #7360), which keeps sampling inside the flipped tile's frame.
- **Self-check (runtime):** Render a TilemapGPULayer with tiles flipped horizontally, vertically and both ways, with extrusion or padding as in your tileset, and inspect tile edges at several zoom levels. Pass when: No flipped tile shows a line from a neighboring tile along its edges.
- **Micro-insights:** Synopsis: Tile-based board and map mechanics in Phaser tilemaps (syn_D03_2_w49). API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Linked challenges:** `pairs_with` `ch_phaser_gpu_tilemap_layer_empty_cells_paint_tile_zero`: Both are TilemapGPULayer fragment shader sampling bugs.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/renderer/webgl/shaders/src/TilemapGPULayer.frag), [2](https://github.com/phaserjs/phaser/pull/7360)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

### A Phaser TilemapGPULayer does not appear on some Android phones (`ch_phaser_gpu_tilemap_layer_invisible_on_some_android_gpus`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** A TilemapGPULayer that works on desktop and on some Android phones, such as a Pixel 9 Pro, is not displayed at all on others, such as Galaxy S23, S23 Ultra and Z Fold 7.
- **Root cause:** The fragment shader declared its layer data sampler without a precision qualifier, so it used the default precision. The layer data holds flags, not colors, and needs more than the 8-bit absolute precision that lowp guarantees; a driver that takes that default literally reads the wrong data.
- **Fix:** Update Phaser to 4.3.0 or later (PR #7349), which declares the layer data sampler with highp precision.
- **Self-check (runtime):** Open the game on an affected Android phone, such as a Galaxy S23, and on a phone that worked before, and check that every TilemapGPULayer draws. Pass when: TilemapGPULayer draws correctly on both kinds of device.
- **Micro-insights:** Synopsis: Tile-based board and map mechanics in Phaser tilemaps (syn_D03_2_w49). API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/renderer/webgl/shaders/src/TilemapGPULayer.frag), [2](https://github.com/phaserjs/phaser/pull/7349)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

### A Phaser tile with flipY set from code is drawn off to the side on WebGL (`ch_phaser_tile_flipy_set_from_code_shifts_webgl_tile`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** When game code sets tile.flipY on a WebGL TilemapLayer, the tile is drawn shifted sideways instead of flipped vertically in place. The Canvas renderer draws it correctly.
- **Root cause:** TransformerTile offset x by the frame height when a tile had flipY, instead of offsetting y.
- **Fix:** Update Phaser to 4.3.0 or later (PR #7403), which offsets y, the same way the flipX branch offsets x. Tiled maps are not affected, because their flip flags become rotation plus flipX in ParseGID; only tile.flipY set from code goes through this branch.
- **Self-check (runtime):** Render a small layer with a plain tile, a tile with flipY, and a tile with flipX and flipY, once with WebGL and once with Canvas, and compare the images. Pass when: The WebGL image matches the Canvas image.
- **Micro-insights:** Synopsis: Tile-based board and map mechanics in Phaser tilemaps (syn_D03_2_w49). API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/renderer/webgl/renderNodes/transformer/TransformerTile.js), [2](https://github.com/phaserjs/phaser/pull/7403)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

### Phaser camera worldView covers the wrong area when the origin is not centered and zoom is not 1 (`ch_phaser_camera_worldview_wrong_with_custom_origin_and_zoom`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** Code that reads camera.worldView, such as culling, works on the wrong rectangle when the camera origin is not 0.5 and the zoom is not 1.
- **Root cause:** Camera.preRender builds the view matrix around the camera origin but always computed worldView as if the origin were 0.5.
- **Fix:** Update Phaser to 4.3.0 or later (PR #7406), which computes worldView from the camera origin.
- **Self-check (runtime):** Set a camera origin of 0 and zoom 3 on an 800 x 600 camera scrolled to (100, 50), and compare worldView with the area actually rendered. Pass when: worldView starts at the rendered top-left, (100, 50) in this case, instead of (366.7, 250).
- **Micro-insights:** Synopsis: Tile-based board and map mechanics in Phaser tilemaps (syn_D03_2_w49). API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/cameras/2d/Camera.js), [2](https://github.com/phaserjs/phaser/pull/7406)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

### A Roblox custom matchmaking setup fails because attributes or signals are missing, over the limit, or weighted as if weights were absolute (`ch_roblox_custom_matchmaking_attribute_and_signal_limits`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A Roblox game that customizes matchmaking cannot add more custom signals or attributes, players are not grouped by the intended skill or preference, or a configuration behaves differently from what its weights seemed to promise.
- **Root cause:** Custom matchmaking reads custom attributes, and each game can have at most 5 server attributes and 5 player attributes and 2 custom signals. Signal weights are relative to each other, so raising every weight by the same factor changes nothing. Player attribute values are read from a data store, and server attributes are set through MatchmakingService.
- **Fix:** Plan the attributes first: at most 5 server and 5 player attributes, and at most 2 custom signals per game. Store each player attribute in the chosen data store under the key template, where {UserId} is replaced by the player's user ID. Choose the aggregation for player numerical attributes (Average, Median or Sum) and the distribution for player categorical attributes (Cluster groups players with the same value, Diversify mixes different values). Tune weights relative to one another, and use Preview and Test, which scores three mock servers and highlights the winning one, before applying the configuration to places.
- **Self-check (runtime):** Check the attribute and signal counts against the limits, confirm player attribute values exist in the data store for test users, run Preview and Test with several weight combinations, and in Studio initialize server attributes with MatchmakingService's Studio helper before testing. Pass when: The configuration stays within 5 server attributes, 5 player attributes and 2 custom signals, test players are grouped as intended, and the preview's winning mock server matches the design.
- **Micro-insights:** Synopsis: Roblox custom matchmaking configuration (syn_D03_6_w49). Server attributes can be initialized for Studio testing with MatchmakingService:InitializeServerAttributesForStudio(). The preview uses mock servers, so it shows how weights score, not real player data. API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Linked challenges:** `pairs_with` `ch_roblox_memorystore_queue_duplicate_match`: Both concern Roblox matchmaking.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/matchmaking/customize-matchmaking.md), [2](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/matchmaking/attributes-and-signals.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

## Wave 53: Challenge Playbook & Micro-Insights

### A PixiJS circle hit test misses the center when the stroke fills the circle (`ch_pixijs53_circle_stroke_contains_misses_center`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A thick circular outline used as a button or target does not respond to a tap in its middle, even though the stroke covers the center.
- **Root cause:** Circle.strokeContains required the distance to be greater than the inner radius, even when the inner radius was zero or negative because the stroke filled the circle.
- **Fix:** Update to PixiJS 8.24.0 or later, which contains pull request #12546. The center is included once the stroke fills the inner radius.
- **Self-check (runtime):** Create a circle whose stroke width is at least twice its radius, and test strokeContains at the center and just outside the outer edge. Pass when: The center is inside the stroke, and points outside the outer edge are not.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D03_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12546), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/maths/shapes/Circle.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS draws SVG polygons and polylines wrongly when points have decimals (`ch_pixijs53_svg_polygon_decimal_points_shift`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A level shape, path or hit area imported from an SVG polygon or polyline is distorted when its coordinates include decimals.
- **Root cause:** The SVG parser read polygon and polyline points as whole numbers, so a value such as 180.5 was split into 180 and 5, and every coordinate after it shifted by one.
- **Fix:** Update to PixiJS 8.23.0 or later, which contains pull request #12387. Points are read with the number pattern used for path data, which keeps decimals, negative numbers and exponents.
- **Self-check (runtime):** Draw an SVG polygon with decimal coordinates and compare its points with the same shape drawn from parsed path data. Pass when: Both shapes have the same points.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D03_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12387), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/scene/graphics/shared/svg/SVGParser.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS Point.rotate gives the wrong result when it writes into the same point (`ch_pixijs53_point_rotate_in_place_wrong`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** Rotating a point in place, or into an output that is the same point, moves it to the wrong position, so orbits, aiming or steering drift.
- **Root cause:** The rotation wrote the new x before reading the old x for the y calculation when the output was the same point.
- **Fix:** Update to PixiJS 8.23.0 or later, which contains pull request #12335. The original x and y are saved before writing. On older versions, rotate into a different output point.
- **Self-check (runtime):** Rotate a point by a known angle into itself and into a separate output, and compare. Pass when: Both results match the expected rotated point.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D03_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12335), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/math-extras/pointExtras.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS Container.removeChildren removes the wrong children when the start index is not zero (`ch_pixijs53_remove_children_nonzero_start_wrong`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** Removing a range of children that does not start at the first child removes or keeps the wrong children.
- **Root cause:** removeChildren passed the end index where the range length was expected, so a nonzero start removed the wrong span.
- **Fix:** Update to PixiJS 8.23.0 or later, which contains pull request #12361. The end index is exclusive.
- **Self-check (runtime):** Add five children, call removeChildren(1, 3), and compare the remaining and removed children. Pass when: Children at indexes 1 and 2 are removed, and the others stay with their parent.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D03_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/issues/12355), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/scene/container/container-mixins/childrenHelperMixin.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### A Cocos Creator Layout does not rearrange when a child node's scale changes (`ch_cocos53_layout_ignores_child_scale_change`)
- **Platforms / Engine / Language:** web, mobile, pc | `cocos` | js_ts
- **Symptom:** A UI layout leaves gaps or overlaps after a child is scaled, until something else triggers a layout update.
- **Root cause:** The layout's transform listener only marked the layout dirty when both the scale and position bits were set, so a scale-only change was ignored.
- **Fix:** Use a Cocos Creator engine build from the v3.8.9 branch that contains commit 68818ea, or call the layout update yourself after scaling a child. The fix is not in the 3.8.8 release.
- **Self-check (runtime):** Scale a child inside a Layout with affected-by-scale enabled, without moving it, and check the positions of the other children. Pass when: The layout rearranges after the scale change.
- **Micro-insights:** Synopsis: Cocos Creator fixes may be on the v3.8.9 branch but not in 3.8.8 (syn_D03_cocos_w53). API names were checked against Cocos Creator engine source on the v3.8.9 branch (14bdffb; latest GitHub release 3.8.8) and cocos4 v4.0.0 (860bdec, latest published tag 4.0.0-beta.5).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/ui/layout.ts)
- **Attribution:** Cocos Creator engine source, licensed MIT; content paraphrased

### A Cocos Creator Slider sets the wrong progress when its anchor is not centered (`ch_cocos53_slider_progress_wrong_with_other_anchors`)
- **Platforms / Engine / Language:** web, mobile, pc | `cocos` | js_ts
- **Symptom:** Dragging a slider whose anchor point is not at the center moves the handle to the wrong position or jumps.
- **Root cause:** The touch position was converted as if the anchor were centered, adding half the size instead of the anchor offset.
- **Fix:** Use a Cocos Creator engine build from the v3.8.9 branch that contains commit dbd3c43, or keep the slider anchor centered. The fix is not in the 3.8.8 release.
- **Self-check (runtime):** Set the slider anchor to several values, drag to the start, middle and end, and compare progress with the touch position. Pass when: Progress matches the touch position for every anchor.
- **Micro-insights:** Synopsis: Cocos Creator fixes may be on the v3.8.9 branch but not in 3.8.8 (syn_D03_cocos_w53). API names were checked against Cocos Creator engine source on the v3.8.9 branch (14bdffb; latest GitHub release 3.8.8) and cocos4 v4.0.0 (860bdec, latest published tag 4.0.0-beta.5).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/ui/slider.ts)
- **Attribution:** Cocos Creator engine source, licensed MIT; content paraphrased

### Cocos Creator does not display every tilemap when several are rendered (`ch_cocos53_multiple_tilemaps_not_displayed`)
- **Platforms / Engine / Language:** web, mobile, pc | `cocos` | js_ts
- **Symptom:** A level made of more than one Tiled map shows only some of the maps, or shows tiles from the wrong place.
- **Root cause:** The tile layer computed its index offset from a shared mesh buffer offset that was reset before drawing, so later tilemaps used the wrong index offset.
- **Fix:** Use Cocos Creator 3.8.8 or later, which contains commit d5053e9. The index offset is computed from the vertex id.
- **Self-check (runtime):** Show two or more tilemaps in one scene and compare with each tilemap shown alone. Pass when: Every tilemap is displayed completely and in the right place.
- **Micro-insights:** Synopsis: Cocos Creator fixes may be on the v3.8.9 branch but not in 3.8.8 (syn_D03_cocos_w53). API names were checked against Cocos Creator engine source on the v3.8.9 branch (14bdffb; latest GitHub release 3.8.8) and cocos4 v4.0.0 (860bdec, latest published tag 4.0.0-beta.5).
- **Linked challenges:** `pairs_with` `ch_cocos53_tilemap_texture_offset_after_resize`: Both are Cocos Creator tilemap rendering failures.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/tiledmap/tiled-layer.ts), [2](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/tiledmap/assembler/simple.ts)
- **Attribution:** Cocos Creator engine source, licensed MIT; content paraphrased

### A Cocos Creator tilemap shows shifted textures after the window is resized (`ch_cocos53_tilemap_texture_offset_after_resize`)
- **Platforms / Engine / Language:** web, mobile, pc | `cocos` | js_ts
- **Symptom:** After resizing the game window or rotating the device, tiles show parts of neighboring tiles or shifted textures.
- **Root cause:** The tile layer did not mark its render data for update when the canvas or window was resized.
- **Fix:** Use Cocos Creator 3.8.8 or later, which contains commit e20e7cd. The layer listens for canvas and window resize and marks its render data for update.
- **Self-check (runtime):** Resize the window and rotate the device several times while a tilemap is visible, and compare tiles with the original view. Pass when: Tiles keep the correct textures after every resize.
- **Micro-insights:** Synopsis: Cocos Creator fixes may be on the v3.8.9 branch but not in 3.8.8 (syn_D03_cocos_w53). API names were checked against Cocos Creator engine source on the v3.8.9 branch (14bdffb; latest GitHub release 3.8.8) and cocos4 v4.0.0 (860bdec, latest published tag 4.0.0-beta.5).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/tiledmap/tiled-layer.ts)
- **Attribution:** Cocos Creator engine source, licensed MIT; content paraphrased

### SpriteKit never reports contacts because the contact test mask defaults to zero (`ch_ios53_spritekit_contact_callback_missing_default_mask`)
- **Platforms / Engine / Language:** mobile | `ios` | swift_objc
- **Symptom:** Two physics bodies overlap, but the contact delegate is never called.
- **Root cause:** A contact is reported only when one body's category mask shares a bit with the other body's contactTestBitMask. The contact test mask defaults to 0, so no contacts are reported.
- **Fix:** Set contactTestBitMask on the bodies whose contacts the game handles, to the categories it cares about.
- **Self-check (runtime):** Move two bodies into contact with default masks, then set the contact test mask, and log delegate calls. Pass when: The delegate receives the contact after the mask is set.
- **Micro-insights:** Synopsis: SpriteKit defaults can silently disable lights, contacts and music use (syn_D03_ios_w53). This is different from static bodies not generating contacts; here the bodies can collide but the game is not told. API names were checked against Apple developer documentation and the engine sources named in this node.
- **Linked challenges:** `pairs_with` `playbook_mobile_ios_android`: Engine guidance for this challenge.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://developer.apple.com/documentation/spritekit/skphysicsbody/contacttestbitmask)
- **Attribution:** Apple developer documentation, copyright Apple; content paraphrased

## Wave 55: Challenge Playbook & Micro-Insights

Added by Wave 55 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### Godot XR Tools FunctionPointer ray distance and suppression radius break when XRServer.world_scale != 1.0 (`ch_godotxr55_function_pointer_unscaled_by_world_scale`)
- **Platforms / Engine / Language:** vr | `godot` | gdscript
- **Symptom:** In miniature or giant-scale VR games (XRServer.world_scale != 1.0), laser pointers stop too short or overshoot interactables and hand-proximity suppression triggers at the wrong distance.
- **Root cause:** function_pointer.gd applied distance and suppression_radius directly in unscaled meters without multiplying by XRServer.world_scale.
- **Fix:** On Godot XR Tools 4.6.0-dev2 and earlier, scale FunctionPointer distance and suppression_radius manually when changing XRServer.world_scale. Pull request #898 (merged on master after 4.6.0-dev2, unreleased) scales distance and suppression radius by world_scale automatically.
- **Trade-off:** Pointer reach stays proportional to the player's perceived arm length across scale transitions.
- **Self-check (runtime):** Set XRServer.world_scale to 0.25 and 4.0 in a test XR scene and aim a FunctionPointer at a target panel. Pass when: Laser raycast reach and suppression radius match perceived player scale in both configurations.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-55-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/GodotVR/godot-xr-tools/pull/898), [2](https://github.com/GodotVR/godot-xr-tools/commit/6c6189bdfcdf)
- **Attribution:** Godot XR Tools source and pull requests, licensed MIT; content paraphrased

### Godot XR Tools locomotion and pointer sizing misalign when XRServer.world_scale is changed from 1.0 (`ch_godotxr55_world_scale_breaks_xr_body_and_pointer_sizing`)
- **Platforms / Engine / Language:** vr | `godot` | gdscript
- **Symptom:** Changing XRServer.world_scale causes VR pointer geometry, laser widths, and player-relative sizes to appear oversized or misaligned with tracked hands.
- **Root cause:** Multiple XR Tools components assumed a fixed 1.0 world_scale when sizing meshes and computing controller offsets.
- **Fix:** Update to Godot XR Tools 4.6.0-dev2 or later (pull request #895), which applies XRServer.world_scale consistently across pointer and locomotion components.
- **Trade-off:** Requires testing custom third-party XR addons against non-1.0 world_scale to confirm they do not double-scale.
- **Self-check (runtime):** Launch a Godot XR Tools scene with XRServer.world_scale = 2.0 and inspect hand alignment, pointer thickness, and movement speed. Pass when: Pointers align with tracked controllers and scale cleanly with the player's world_scale.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-55-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/GodotVR/godot-xr-tools/pull/895), [2](https://github.com/GodotVR/godot-xr-tools/commit/6fc5361db295)
- **Attribution:** Godot XR Tools source and pull requests, licensed MIT; content paraphrased

### A-Frame <a-sky> turns invisible because recycled component attrValue objects clobber material.side = 'back' (`ch_aframe55_asky_loses_backside_material_on_object_recycling`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** In VR scenes that dynamically swap environments or recycle entities, <a-sky> renders completely invisible from inside the sphere because material.side reverts from 'back' to 'front'.
- **Root cause:** mergeComponentData recycled prior component attrValue objects without preserving primitive default component properties like <a-sky>'s material.side: 'back'.
- **Fix:** Update to A-Frame v1.8.0 or later (pull request #5831), which prevents recycled attrValue objects from clobbering primitive default components.
- **Trade-off:** None; preserves skybox rendering across dynamic environment swaps.
- **Self-check (runtime):** Toggle or recreate an <a-sky> or aframe-environment-component multiple times and inspect skyEl.getAttribute('material').side. Pass when: material.side stays 'back' and the sky sphere remains visible from inside.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-55-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/aframevr/aframe/pull/5831), [2](https://github.com/aframevr/aframe/commit/0c1277f6ca8d)
- **Attribution:** A-Frame source and pull requests, licensed MIT; content paraphrased

### Three.js OrbitControls.reset() drifts away from the saved view when enableDamping is true (`ch_threejs55_orbitcontrols_reset_drifts_with_damping`)
- **Platforms / Engine / Language:** web, mobile | `threejs` | js_ts
- **Symptom:** Calling controls.reset() while the camera still has damped rotational or pan inertia restores the saved pose for one frame and then drifts off-target.
- **Root cause:** OrbitControls.reset() restored target, camera position, and zoom, but failed to zero out pending _sphericalDelta and _panOffset accumulated for damping.
- **Fix:** Update to Three.js r188 or later (pull request #35455), which clears pending damping deltas inside OrbitControls.reset().
- **Trade-off:** None; makes 'Reset Camera' buttons stop cleanly on the saved framing.
- **Self-check (runtime):** Enable enableDamping on OrbitControls, flick-rotate the camera, and immediately call controls.reset() followed by controls.update(). Pass when: The camera remains stationary at the saved position and target with zero residual drift.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/pull/35455), [2](https://github.com/mrdoob/three.js/commit/6e3e9ab23822)
- **Attribution:** Three.js source and pull requests, licensed MIT; content paraphrased

### Three.js OrbitControls zoomToCursor misaims when dollying with the middle mouse button (`ch_threejs55_orbitcontrols_zoomtocursor_mouse_dolly_wrong_axis`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** With zoomToCursor = true in OrbitControls or MapControls, scroll-wheel zooming targets the cursor properly, but middle-mouse-button drag dollying pulls the camera off toward the wrong point.
- **Root cause:** _handleMouseDownDolly() passed event.clientX as both X and Y coordinates when computing the cursor ray for zoomToCursor.
- **Fix:** Update to Three.js r188 or later (pull request #34856), which passes both clientX and clientY properly when initializing mouse-dolly zoomToCursor.
- **Trade-off:** None; aligns middle-mouse dolly behavior with scroll-wheel zoom in strategy and editor cameras.
- **Self-check (runtime):** Enable controls.zoomToCursor = true, place the cursor near the bottom-left corner of the viewport, and dolly with the middle mouse button. Pass when: The camera zooms directly toward the world point under the cursor rather than drifting horizontally.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/pull/34856), [2](https://github.com/mrdoob/three.js/commit/5088b1c274e1)
- **Attribution:** Three.js source and pull requests, licensed MIT; content paraphrased

### Phaser RandomDataGenerator.weightedPick() strongly favors early array elements via squared uniform mapping, not custom weights (`ch_phaser55_weightedpick_front_biased_nonuniform_distribution`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** Designers using RandomDataGenerator.weightedPick(array) for loot drops or enemy spawns get unexpected skew toward index 0 because the method squares a uniform random number rather than accepting explicit weights.
- **Root cause:** weightedPick() maps Math.pow(frac(), 2) * array.length into an index (documented explicitly in Phaser v4.3.0 via pull request #7366), giving earlier items sharply higher selection probabilities.
- **Fix:** Order input arrays from most common (index 0) to rarest (last index) when using weightedPick(), or implement an explicit cumulative-weight table when exact drop-rate percentages are required.
- **Trade-off:** Zero allocation for quick rarity-ordered lists, but unsuitable for exact disclosed drop rates without a custom weight table.
- **Self-check (measure):** Sample weightedPick([A, B, C, D]) 10,000 times and verify the empirical frequencies match your intended rarity curve. Pass when: Empirical drop rates match design expectations (roughly 50% / 20.7% / 15.9% / 13.4% for a 4-element array).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/pull/7366), [2](https://github.com/phaserjs/phaser/commit/bf1b6f621e45)
- **Attribution:** Phaser source and pull requests, licensed MIT; content paraphrased

### Godot Camera3D inspector preview ignores viewport transparency, MSAA, screen-space AA, debanding, and shadow quality project settings (`ch_godot55_camera3d_inspector_preview_mismatches_viewport_settings`)
- **Platforms / Engine / Language:** pc, mobile, web | `godot` | cpp
- **Symptom:** Creators tuning camera framing and lighting in the Camera3D inspector preview see jagged edges, banding, or wrong shadow/transparency quality that does not match the actual running game viewport.
- **Root cause:** camera_3d_editor_plugin.cpp created the preview SubViewport without mirroring the project's transparency, MSAA, screen-space AA, debanding, and positional shadow quality settings.
- **Fix:** On Godot 4.8-stable and earlier, verify final framing and lighting in the live play window rather than the small Camera3D preview. Pull request #118532 (merged on master after 4.8-stable, unreleased) applies those viewport project settings to the Camera3D inspector preview.
- **Trade-off:** Slightly higher GPU cost for the inspector preview when MSAA is enabled, in exchange for WYSIWYG framing.
- **Self-check (runtime):** Enable MSAA 4x and debanding in Project Settings, select a Camera3D, and compare its inspector preview against the running game. Pass when: The Camera3D inspector preview reflects the project's MSAA, debanding, transparency, and shadow quality settings.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/118532), [2](https://github.com/godotengine/godot/commit/5401a43087f9)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot CharacterBody2D and CharacterBody3D velocity and get_real_velocity() are in global coordinates, not local node space (`ch_godot55_characterbody_velocity_is_global_not_local_space`)
- **Platforms / Engine / Language:** pc, mobile, web, vr | `godot` | gdscript
- **Symptom:** A character parented under a rotated platform, vehicle, or tilted world moves in the wrong direction because movement code assigns local-space vectors directly to CharacterBody.velocity.
- **Root cause:** CharacterBody2D/3D's velocity property and get_real_velocity() operate strictly in global coordinates (explicitly documented in doc/classes/CharacterBody2D.xml and CharacterBody3D.xml via pull request #119149, merged on master after 4.8-stable).
- **Fix:** Transform local input directions into global space (e.g., global_transform.basis * local_dir in 3D or global_transform.basis_xform(local_dir) in 2D) before assigning to velocity, and convert get_real_velocity() back to local space if needed.
- **Trade-off:** Prevents subtle directional bugs when characters ride rotating ships, elevators, or non-identity parent nodes.
- **Self-check (runtime):** Parent a CharacterBody3D under a Node3D rotated 90 degrees around Y, press forward, and check travel direction relative to the character's facing. Pass when: The character moves along its facing direction rather than world -Z.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/119149), [2](https://github.com/godotengine/godot/commit/f90d12b34c4b)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### GodotPhysics2D computes rotated polygon RigidBody2D inertia from its axis-aligned bounding box (AABB) instead of true shape geometry (`ch_godot55_physics2d_polygon_inertia_computed_from_aabb_not_shape`)
- **Platforms / Engine / Language:** pc, mobile, web | `godot` | cpp, gdscript
- **Symptom:** A square or beam CollisionPolygon2D rotated 45 degrees spins noticeably slower than an identical axis-aligned square because its AABB is larger, producing inconsistent 2D rigid-body feel.
- **Root cause:** godot_shape_2d.cpp approximated polygon moment of inertia from the shape's AABB rather than integrating over the actual polygon vertices.
- **Fix:** On Godot 4.8-stable and earlier, override RigidBody2D.inertia explicitly for rotated polygons or use RectangleShape2D primitives. Pull request #99570 (merged on master after 4.8-stable, unreleased) computes GodotPhysics2D mass and inertia directly from shape geometry.
- **Trade-off:** Exact geometric inertia changes rotational response slightly for existing polygon scenes on upgrade, so re-verify angular impulses.
- **Self-check (runtime):** Spawn two identical square CollisionPolygon2D RigidBody2Ds, one rotated 0 degrees and one rotated 45 degrees, apply equal torque, and compare angular velocity. Pass when: Both bodies accelerate angularly at the same rate.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/99570), [2](https://github.com/godotengine/godot/commit/bb0d1484c928)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

## Wave 58: Challenge Playbook & Micro-Insights

Added by Wave 58 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### A Roblox client path fails because the destination object is not streamed in (`ch_roblox58_client_path_to_unstreamed_destination`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A client-side path to a chest or marker fails when the player is far away, while the same path works on the server.
- **Root cause:** Using an existing object's coordinates as a path destination works on the server, which sees the whole world, but LocalScripts and client ModuleScripts may fail if the destination object is not streamed in.
- **Fix:** For client-side paths, use the position of a BasePart inside a persistent model, which loads soon after the player joins and never streams out, and wait for Workspace.PersistentLoaded before reading it.
- **Trade-off:** Persistent models stay loaded and use client memory.
- **Self-check (runtime):** On a streaming-enabled place, compute a client path to a distant non-persistent object and to a persistent marker, before and after PersistentLoaded. Pass when: Client paths use a streamed-in or persistent destination and succeed after persistent models are loaded.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/characters/pathfinding)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Setting Roblox Player.TeamColor to an unused color leaves the player teamless (`ch_roblox58_teamcolor_without_matching_team`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A player assigned by TeamColor does not join the intended team, and team checks fail.
- **Root cause:** Player.TeamColor associates the player with the Team whose TeamColor matches that BrickColor. If no Team has that BrickColor, the player is not associated with a team.
- **Fix:** Set Player.Team to the Team instance instead of Player.TeamColor, and if TeamColor is used, verify that a Team with that BrickColor exists.
- **Trade-off:** Using Team instances requires keeping references to Team objects.
- **Self-check (runtime):** Set TeamColor to a color no Team uses, then set Player.Team, and record Player.Team. Pass when: The player is associated with the intended Team.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Player)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### A Roblox ProximityPrompt never appears because of its parent (`ch_roblox58_proximity_prompt_invalid_parent`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An interaction prompt does not show when the player approaches the object.
- **Root cause:** A ProximityPrompt works when parented to a BasePart, an Attachment, or a Model with PrimaryPart set, in the workspace.
- **Fix:** Parent the prompt to a BasePart or Attachment, or to a Model whose PrimaryPart is set, and keep that parent in Workspace.
- **Trade-off:** Models without a PrimaryPart need one assigned before the prompt can work.
- **Self-check (runtime):** Parent prompts to a part, an attachment, a model with PrimaryPart, and a model without PrimaryPart, and record whether each prompt appears. Pass when: Prompts appear for valid parents, and invalid parents are fixed or reported.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Nearby Roblox prompts hide each other because of Exclusivity (`ch_roblox58_proximity_prompt_exclusivity_hides_prompts`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Only one interaction prompt shows when several interactable objects are close together.
- **Root cause:** ProximityPrompt.Exclusivity controls which prompts can be shown at the same time and defaults to OnePerButton, which shows one prompt per input KeyCode. OneGlobally shows only one prompt, and AlwaysShow shows the prompt whenever it is in range and visible.
- **Fix:** Set Exclusivity to AlwaysShow on prompts that must remain visible beside others, or give competing prompts different KeyboardKeyCode values if OnePerButton is intended.
- **Trade-off:** Showing many prompts at once can clutter the screen.
- **Self-check (runtime):** Place two prompts with the same key close together, test default Exclusivity and AlwaysShow, and record which prompts are visible. Pass when: Prompts that should appear together are visible together.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt), [2](https://create.roblox.com/docs/reference/engine/enums/ProximityPromptExclusivity)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Roblox UIGridLayout ignores scripted Size and Position of grid items (`ch_roblox58_uigridlayout_overrides_sibling_size_position`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Inventory or level-select icons do not keep the Size or Position a script sets.
- **Root cause:** A UIGridLayout takes sibling UI elements' Size and Position under its control. While under control, those properties are not editable in the Properties window, and cell sizes are the same for all cells.
- **Fix:** Set item size with UIGridLayout.CellSize instead of each sibling's Size, and control order with LayoutOrder or Name. Use UISizeConstraint if an item must span multiple cells.
- **Trade-off:** Uniform cells limit per-item sizing.
- **Self-check (runtime):** Set Size and Position on a child of a UIGridLayout, then set CellSize, and record the displayed size and position. Pass when: Grid items follow CellSize and layout order rather than scripted sibling Size and Position.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/UIGridLayout)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### A Roblox DragDetector set to RunLocally does not replicate drags to the server (`ch_roblox58_dragdetector_runlocally_not_replicated`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A player drags an object and sees it move, but other players and server logic do not see the drag.
- **Root cause:** When DragDetector.RunLocally is false, the client sends drag signals to the server, which processes them and replicates changes. When RunLocally is true, the client processes those signals itself and does not replicate them to the server.
- **Fix:** Leave RunLocally false when drags must be shared. If RunLocally is true for responsiveness, send the resulting changes to the server with a RemoteEvent and validate them there.
- **Trade-off:** Local drags are more responsive but need explicit replication and validation.
- **Self-check (runtime):** Drag an object with RunLocally false and true, and compare the server and other clients. Pass when: Shared drags reach the server, and local-only drags are replicated deliberately when needed.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/DragDetector)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Roblox ComputeRawPathAsync throws when MaxDistance is greater than 512 (`ch_roblox58_compute_raw_path_maxdistance_limit`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A raw path computation errors instead of returning a path.
- **Root cause:** PathfindingService:ComputeRawPathAsync computes a path between two Vector3 points. If the given MaxDistance is greater than 512, an error is thrown.
- **Fix:** Keep MaxDistance at or below 512 when calling ComputeRawPathAsync, and wrap the call in pcall so a bad argument does not stop the script.
- **Trade-off:** A smaller MaxDistance can reject paths that would otherwise be accepted.
- **Self-check (runtime):** Call ComputeRawPathAsync with MaxDistance 512 and 513, and record errors. Pass when: Calls above 512 are avoided or caught, and valid calls return a path.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/PathfindingService)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Roblox swimming state stays active because Humanoid.Swimming may not fire speed 0 (`ch_roblox58_swimming_event_may_not_report_stop`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A swim animation or underwater effect continues after the character leaves the water.
- **Root cause:** Humanoid.Swimming fires when swimming speed in Terrain water changes, but it will not always fire with a speed of 0 when the humanoid stops swimming. Humanoids swim at 87.5% of WalkSpeed.
- **Fix:** Detect leaving the water with Humanoid.StateChanged rather than waiting for Swimming to report speed 0.
- **Trade-off:** StateChanged must be filtered for the swimming state.
- **Self-check (runtime):** Swim out of Terrain water and log Swimming speeds and StateChanged states. Pass when: Swimming effects stop when the humanoid leaves the Swimming state.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Humanoid)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Roblox AutoAssignable teams become uneven after players leave (`ch_roblox58_autoassignable_does_not_rebalance_on_leave`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Teams start balanced, but after some players leave one team has many more players.
- **Root cause:** When a player joins, Roblox assigns them to the AutoAssignable team with the fewest players. If no such team is available, Player.Neutral is set to true. AutoAssignable evens teams when players are added, but it does nothing when players are removed.
- **Fix:** If teams must stay balanced after players leave, rebalance explicitly by setting Player.Team, for example by moving players from the larger team. Do not use the deprecated Teams:RebalanceTeams().
- **Trade-off:** Moving players between teams during play can interrupt a round.
- **Self-check (runtime):** Fill two AutoAssignable teams, remove players from one team, and record team sizes before and after a new player joins. Pass when: Team sizes are corrected after departures when balance matters, without calling RebalanceTeams().
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Team)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### A WebXR unbounded reference space drifts, so saved world positions slowly move (`ch_webxr58_unbounded_reference_space_origin_drift`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** In a large-area VR or AR experience, objects placed earlier no longer line up with the real world after the player walks far.
- **Root cause:** An unbounded reference space is for moving freely, potentially long distances. Tracking is optimized for stability around the user's current position, so the native origin may drift over time. Small adjustments that keep space stable near the user do not fire reset unless a significant discontinuity occurs.
- **Fix:** Use unbounded only when the experience needs large areas, and anchor important content with anchors or frequently refreshed local poses instead of assuming one origin stays fixed. Use bounded-floor or local-floor for room-scale play.
- **Trade-off:** Anchors add feature requirements and lifecycle handling.
- **Self-check (runtime):** In an emulated unbounded session, move far from the start and compare a stored origin-relative position with an anchored position. Pass when: World-locked content that matters is anchored or refreshed, and drift does not permanently misplace it.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/webxr/#dom-xrreferencespacetype-unbounded)
- **Attribution:** W3C specification, W3C Document License; content paraphrased

### Restoring a WebXR persistent anchor fails for an unknown or already pending UUID (`ch_webxr58_restore_persistent_anchor_unknown_uuid`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** Loading a saved AR anchor rejects with InvalidStateError, and the placed object does not return.
- **Root cause:** restorePersistentAnchor(uuid) rejects with InvalidStateError if the persistent anchor map does not contain that UUID, if the session has ended, if a restore for that anchor is already pending, or if the user agent maximum for new anchors has been reached.
- **Fix:** Restore only UUIDs listed in session.persistentAnchors, avoid starting a second restore for the same anchor while one is pending, and handle InvalidStateError by recreating the anchor.
- **Trade-off:** Recreating an anchor loses the previously saved placement unless the player places it again.
- **Self-check (runtime):** Restore a listed UUID, an unknown UUID, and the same UUID twice at once, and record the results. Pass when: Listed anchors restore, and unknown or duplicate restores are handled without stopping the session.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://immersive-web.github.io/anchors/)
- **Attribution:** Immersive Web Community Group specification, W3C Document License; content paraphrased

### Roblox camera framing changes on resize depending on FieldOfViewMode (`ch_roblox58_camera_fov_mode_changes_visible_view_on_resize`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** After the screen rotates or the window resizes, the camera shows more or less of the scene than intended.
- **Root cause:** FieldOfView is the vertical field of view in degrees, clamped from 1 to 120, and defaults to 70. FieldOfViewMode decides which field of view stays constant when ViewportSize changes. Vertical keeps the vertical FOV constant and updates the horizontal FOV. Diagonal may change both horizontal and vertical FOV to keep the diagonal FOV constant.
- **Fix:** Choose Camera.FieldOfViewMode for the framing the game needs, and recheck important UI and sightlines after orientation or viewport changes. Remember FieldOfView is in degrees, not radians.
- **Trade-off:** A constant diagonal FOV can change vertical framing on different aspect ratios.
- **Self-check (runtime):** Set FieldOfViewMode to Vertical and Diagonal, resize or rotate the viewport, and record vertical and horizontal framing. Pass when: Framing after resize matches the chosen FieldOfViewMode.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Camera)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased
