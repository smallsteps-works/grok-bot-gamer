# D06 — Gameplay Systems, AI & Physics

> **Scope:** Responsive combat/weapons, inventories, economies, readable enemy/NPC AI, and predictable physics across genres.

## 1. Subdomains
- **Combat, Weapons & Abilities:** resource-based weapon configs, separate shoot/reload/ammo/animation modules, hit detection.
- **Inventory, Crafting & Economy:** single-source item definitions, double-entry currency ledgers, anti-dupe validation.
- **NPC AI & Pathfinding:** finite state machines, behavior trees, readable attack telegraphs, navigation meshes.
- **Physics & Movement Feel:** coyote time, jump buffering, braking vs. pickup-range tuning so movement feels snappy rather than slippery.

## 2. Smart Defaults (Silent)
- Tune braking distance against pickup/interaction radius so players do not overshoot coins, pads, or doors.
- Prefer deterministic behavior trees/FSMs (`LimboAI`, `Beehave`) over live LLM calls for real-time NPCs (zero latency, zero API cost, kid-safe).
- **Simplest Fun System (Protocol 17):** start with the smallest gameplay system that is fun (for example simple chase AI before behavior trees) and add depth only when playtests show the loop needs it.
- Use real-world units and a fixed 60 Hz physics step (`ch_rigid_body_stability`).

## 3. Verified AI / Superintelligence Integrations
- **Behavior-Tree Tooling:** `limbonaut/limboai` (MIT, C++ GDExtension) and `bitbrain/beehave` (MIT) for Godot; modular Luau state machines for Roblox.
- **Modular Weapon Starter:** `Jeh3no/Godot-simple-FPS-weapon-system` (MIT, Godot 4.4–4.7; code only — supply own CC0 sprites/SFX).
- **Narrative Scripting:** `ink-luau` (MIT), `godot_dialogue_manager` (MIT), `YarnSpinner-Godot-GDScript` (MIT).

## 4. Failure Modes & Trade-Offs
- **Wiring AI brains to maps:** always test enemy navmesh/obstacle edge cases (diagonal wall-walks, stuck corners) before calling AI done.
- **Realism vs. Responsiveness:** favor snappy arcade control and readable telegraphs over sluggish physics simulation.

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` node in `ontology.json`.

### Jittery hand tracking, pointer or motion input (`ch_motion_jitter_filter`)
- **Symptom:** Tracked hands, rays or motion input shake at rest, and heavy smoothing makes them lag.
- **Fix:** Use a 1 euro filter: an adaptive low-pass whose cutoff rises with speed, cutoff = min_cutoff + beta * |filtered speed|.
- **Concrete settings & micro-insights:**
  - Tune in two steps: start beta = 0 and min_cutoff = 1 Hz; lower min_cutoff until rest jitter is gone, then raise beta until fast motion stops lagging.
  - beta depends on units; probe by factors of 10 starting near 0.001 or 0.0001.
  - Guard against a zero time delta between samples (the reference divides by it). Filter quaternion components consistently; the Unity port handles non-continuous quaternions.
- **Trade-off:** Stability at rest vs. residual lag at low speed.
- **Options:** `res_one_euro_filter`, `res_one_euro_filter_unity`
- **Sources:** [1](https://cristal.univ-lille.fr/~casiez/1euro/) [2](https://github.com/jaantollander/OneEuroFilter) [3](https://github.com/DarioMazzanti/OneEuroFilterUnity)

### Jittery interpolated motion or frame-rate-dependent smoothing (`ch_interpolation_damping`)
- **Symptom:** Objects streak on teleport, fight the interpolator, or camera follow changes with FPS.
- **Fix:** Move interpolated nodes only in the physics step, reset interpolation after transforms jumps, and use exponential damping.
- **Concrete settings & micro-insights:**
  - Godot: test physics interpolation at 10 ticks/s to expose mistakes, and call reset_physics_interpolation() after setting a teleported transform.
  - Frame-rate-independent smoothing: lerp(a, b, 1 - pow(r, dt)), where r is the fraction left after one second.
- **Trade-off:** Smoothing hides noise and tick steps but adds latency.
- **Sources:** [1](https://docs.godotengine.org/en/stable/tutorials/physics/interpolation/using_physics_interpolation.html) [2](https://www.rorydriscoll.com/2016/03/07/frame-rate-independent-damping-using-lerp/)

### Unstable 2D physics: sinking, jitter and ghost collisions (`ch_rigid_body_stability`)
- **Symptom:** Stacks wobble, bodies snag on tile seams, fast objects tunnel, or joints explode.
- **Fix:** Work in metre-scale units, step at a fixed 60 Hz with substeps, use chain shapes for terrain and keep joints reasonably soft.
- **Concrete settings & micro-insights:**
  - Box2D: moving shapes about 0.1–20 m, static up to 50 m, world within 20 km of the origin; linear slop is 5 mm (one float step at 20 km is 1.95 mm).
  - Do not use pixels as meters; convert at draw time or call b2SetLengthUnitsPerMeter() before creating a world. b2MakeBox takes half extents.
  - Step at a fixed 60 Hz with 4 substeps and do not go slower.
  - constraintHertz is clamped to 0.25 x the substep rate (60 Hz by default); lowering it toward 30 Hz softens joints. Damping ratio 1 removes oscillation; keep connected mass ratios below about 10:1.
  - Create bodies at their final position and read events after every step. Use chain shapes for terrain to avoid ghost collisions at seams.
  - Bullets get continuous collision against dynamic and kinematic bodies but not against other bullets; a speed limit is a cheaper alternative.
- **Trade-off:** More substeps and bullets buy stability at CPU cost.
- **Options:** `res_box2d`, `res_rapier`
- **Sources:** [1](https://github.com/erincatto/box2d/blob/main/docs/best_practices.md)

### Character climbs walls or slides on gentle slopes (`ch_character_slope_slide_hysteresis`)
- **Symptom:** The player walks up walls, jitters on the slope limit, or slides backward on a gentle ramp.
- **Fix:** Use two slope angles: a max climb angle and a lower min slide angle, and remove the uphill component of desired velocity on contacts steeper than the climb limit.
- **Concrete settings & micro-insights:**
  - Rapier measures slope as the angle between the floor and the horizontal plane, equivalently the angle between the up vector and the floor normal. Angles are radians. Example defaults in the guide: do not climb above 45 degrees; auto-slide only when the slope is below 30 degrees.
  - The gap between max climb angle and min slide angle is hysteresis: between 30 and 45 degrees in that example the character neither climbs freely nor slides down, which stops slope-limit chatter.
  - Jolt CharacterBase default mMaxSlopeAngle is 50 degrees. Call CancelVelocityTowardsSteepSlopes on the desired velocity before SetLinearVelocity so input does not keep pushing into a steep face.
  - Jolt notes that different ground materials, such as ice, can be emulated by changing velocity and/or the max slope angle every frame from the ground material.
  - Rapier's up vector defaults to +Y and can be changed, for example to +Z, so slope tests stay correct in Z-up worlds.
- **Trade-off:** A higher climb angle lets players scale steep terrain but makes walls walkable; a wide hysteresis band feels stable but can trap the character on mid slopes.
- **Sources:** [1](https://rapier.rs/docs/user_guides/javascript/character_controller/) [2](https://raw.githubusercontent.com/jrouwe/JoltPhysics/master/Jolt/Physics/Character/CharacterVirtual.h) [3](https://github.com/jrouwe/JoltPhysics/blob/master/Jolt/Physics/Character/CharacterBase.h)

### Character sticks on stairs or steps up while airborne (`ch_character_stair_autostep`)
- **Symptom:** The character bumps into stair risers, climbs thin ledges, or teleports onto a platform while jumping.
- **Fix:** Enable autostep only when grounded, cap step height, and reject a step if the landing does not have enough forward width.
- **Concrete settings & micro-insights:**
  - Rapier autostep example: step height smaller than 0.5 m, top width larger than 0.2 m, and stepping onto dynamic bodies enabled. If the landing cannot move forward farther than the minimum width, the character is stopped instead of lifted.
  - Rapier autostep activates only if the character is touching the floor immediately before the obstacle, which prevents an airborne teleport onto a platform.
  - Disable autostep on dynamic bodies when the character should push small props instead of stepping over them.
  - Jolt ExtendedUpdate defaults: WalkStairs step up (0, 0.4, 0) m, minimum step forward 0.02 m, forward test 0.15 m, and StickToFloor step down (0, -0.5, 0) m. Zero disables that part.
  - Jolt: at a high simulation frequency the forward step can be tiny, so the downward probe hits the stair side and returns a normal steeper than the max slope. The forward test distance 0.15 m retries from the raised position. mWalkStairsCosAngleForwardContact defaults to cos(75 degrees).
  - Jolt step-down extra is zero by default; it lets the character step farther down than up, and should point opposite the up direction.
- **Trade-off:** Larger step heights smooth stairs but let the character climb waist-high props; a long forward test costs extra shape casts.
- **Sources:** [1](https://rapier.rs/docs/user_guides/javascript/character_controller/) [2](https://raw.githubusercontent.com/jrouwe/JoltPhysics/master/Jolt/Physics/Character/CharacterVirtual.h)

### Character launches off stairs or downhill slopes (`ch_character_snap_to_ground`)
- **Symptom:** The character bounces down stairs, loses grounded state on a downhill slope, or gets glued to the floor when trying to jump.
- **Fix:** Snap to ground only if the character started on the ground, the move has a slight downward component, and the end gap is within the snap distance.
- **Concrete settings & micro-insights:**
  - Rapier snap-to-ground requires all three: touching ground at the start of the move, a slight downward component, and an end separation smaller than the snap distance. Example snap distance is 0.5.
  - Because snap requires a downward component, an upward jump is not pulled back to the floor.
  - Jolt StickToFloor default step down is 0.5 m and can be set to zero to turn sticking off.
  - Jolt ExtendedUpdate comment: when OnGround and not moving away from the ground, velocity = GetGroundVelocity() + player horizontal speed + optional jump + dt * gravity; otherwise keep current vertical velocity.
- **Trade-off:** A large snap distance keeps contact on steep descents but can suck the character onto floors below a short drop.
- **Sources:** [1](https://rapier.rs/docs/user_guides/javascript/character_controller/) [2](https://raw.githubusercontent.com/jrouwe/JoltPhysics/master/Jolt/Physics/Character/CharacterVirtual.h)

### Character slides off or lags behind a moving platform (`ch_character_moving_platform_carry`)
- **Symptom:** The player drifts off a moving platform, visually lags it, or a platform passes through the character without pushing.
- **Fix:** Add the ground body's velocity to the character while grounded, move platforms by kinematic velocity, and interpolate the platform if the character is interpolated.
- **Concrete settings & micro-insights:**
  - Jolt CharacterVirtual: while OnGround and not moving away from the ground, set velocity to GetGroundVelocity() plus player horizontal speed, optional jump, and dt * gravity. Omitting GetGroundVelocity leaves the character behind.
  - Unity CharacterControllerSamples: a moving-platform rigidbody should be interpolated if the character position is interpolated.
  - The same Unity sample says moving a platform with PhysicsVelocity as a kinematic rigidbody lets it push the character and transfer velocity; teleporting the transform does not.
  - Celeste caps stored moving-platform momentum (LiftXCap 250, LiftYCap -130) and keeps it for a few frames after the platform stops; that related forgiveness detail is already on ch_platformer_forgiveness.
- **Trade-off:** Velocity-driven platforms interact correctly but need a controller that integrates velocity; transform animation is simpler and breaks pushing and carry.
- **Sources:** [1](https://raw.githubusercontent.com/jrouwe/JoltPhysics/master/Jolt/Physics/Character/CharacterVirtual.h) [2](https://github.com/Unity-Technologies/CharacterControllerSamples/blob/master/_Documentation/Tutorial/tutorial-movingplatforms.md)

### Kinematic character gets stuck or reports ghost hits (`ch_character_skin_and_predictive_contacts`)
- **Symptom:** The character sticks for no visible reason, leaves a visible gap from walls, or collides with nearby edges it should miss.
- **Fix:** Keep a small collision offset, increase it if the character sticks, and tune predictive contact distance between stuck-sliding and ghost contacts.
- **Concrete settings & micro-insights:**
  - Rapier character offset example is 0.01. It preserves a gap for stability. If the character seems stuck inexplicably, try increasing the offset. Do not change the offset after creation.
  - Jolt CharacterVirtual default padding is 0.02 m, collision tolerance 0.001 m, predictive contact distance 0.1 m.
  - Jolt: predictive contact distance 0 will most likely stick the character because it cannot compute a sliding direction. Too high causes ghost collisions.
  - Jolt max collision iterations default 5, constraint iterations 15, min time remaining 1e-4, penetration recovery speed 1.0 (resolve all penetration in one update).
  - Jolt character mass default 70 kg pushes down on objects; max push strength default 100 N.
  - Rapier: the offset means dynamic bodies hit by the character generally are not pushed unless setApplyImpulsesToDynamicBodies(true).
- **Trade-off:** A larger skin or predictive distance reduces sticking but creates a visible gap and ghost contacts.
- **Sources:** [1](https://rapier.rs/docs/user_guides/javascript/character_controller/) [2](https://raw.githubusercontent.com/jrouwe/JoltPhysics/master/Jolt/Physics/Character/CharacterVirtual.h)

### Character Cannot Push Dynamic Bodies (`fm_character_cannot_push_dynamics`)
- **Failure mode:** A kinematic character controller keeps a skin gap, so dynamic props are touched by queries but receive no contact impulse unless impulses are applied explicitly.
- **Handled by:** `res_rapier`

### Fast bodies tunnel through thin walls (`ch_ccd_thin_wall_tunneling`)
- **Symptom:** A fast projectile or ragdoll passes through a thin wall or floor in one frame.
- **Fix:** Use continuous collision or linear casts for bodies that move more than a fraction of their thickness per step, and cap extreme spin if CCD assumes limited rotation.
- **Concrete settings & micro-insights:**
  - Rapier marks a body fast when the farthest collider point can move more than half the body's thinnest extent (ccd_thickness) in one timestep. FAST_BODY_SAFETY_FACTOR is 0.5.
  - Rapier: fast dynamic bodies always sweep fixed colliders. ccd_enabled upgrades that body to also sweep kinematic and dynamic bodies.
  - Rapier clamps angular velocity each substep to about 45 degrees per step so CCD stays reliable. allow_fast_rotation opts out for wheels and other fast spinners.
  - Jolt LinearCast motion quality starts casting when the body moves more than 0.75 of its inner radius in a step, and allows penetration up to 0.25 of that inner radius.
  - Jolt speculative contacts look ahead mSpeculativeContactDistance default 0.02 m. Too large a distance creates ghost collisions because speculative contacts use closest points from collision detection, which may not be the closest points when the bodies actually meet.
  - Box2D b2ComputeTimeOfImpact prevents tunneling through static shapes. It can miss collisions that are clear at the final positions, and small rotations can miss glancing hits. A shape cast with fixed rotation does not miss collisions.
  - Existing Box2D note: bullets get continuous collision against dynamic and kinematic bodies but not against other bullets; a speed limit is cheaper.
- **Trade-off:** CCD and linear casts stop tunneling but cost sweeps; speculative margins are cheaper and can invent contacts that never happen.
- **Sources:** [1](https://docs.rs/rapier2d/0.35.3/rapier2d/dynamics/struct.RigidBodyCcd.html) [2](https://raw.githubusercontent.com/jrouwe/JoltPhysics/master/Jolt/Physics/PhysicsSettings.h) [3](https://github.com/erincatto/box2d/blob/main/docs/collision.md)

### Bodies snag on internal triangle edges of a mesh (`ch_mesh_internal_edge_ghosts`)
- **Symptom:** A character or rigid body bumps or catches while sliding across a flat triangulated floor.
- **Fix:** Ignore inactive internal edges, and turn on enhanced internal edge removal for characters moving over convex mesh edges.
- **Concrete settings & micro-insights:**
  - Jolt MeshShape active-edge threshold default is cos(5 degrees) = 0.996195. If the angle between two triangles is bigger than the threshold, the edge is active. A concave edge is always inactive.
  - Too small a threshold causes ghost collisions with edges; too big causes depenetration artifacts, where objects do not separate quickly.
  - Negative threshold makes all edges active. That speeds mesh build, but every body that can hit the mesh then needs enhanced internal edge removal.
  - Jolt CharacterVirtual enhanced internal edge removal is more expensive and makes movement smoother over convex mesh edges.
  - Mesh leaf size default is 8 triangles; 4 is suggested for better performance and 8 for less memory.
  - Box2D chain shapes for terrain avoid ghost collisions at tile seams, already recorded on ch_rigid_body_stability.
- **Trade-off:** Enhanced edge removal smooths mesh sliding at extra CPU cost; marking every edge active is cheaper to build and worse at runtime unless removal is enabled.
- **Sources:** [1](https://raw.githubusercontent.com/jrouwe/JoltPhysics/master/Jolt/Physics/Collision/Shape/MeshShape.h) [2](https://raw.githubusercontent.com/jrouwe/JoltPhysics/master/Jolt/Physics/Character/CharacterVirtual.h)

### 2D character mover sticks, accumulates wall velocity, or breaks rollback (`ch_box2d_character_mover_planes`)
- **Symptom:** The mover sticks when sliding along a surface it already touches, velocity grows while holding into a wall, or networked rollback disagrees with physics interactions.
- **Fix:** Cast with encroachment, solve collision planes together with depenetration, clip velocity against blocking planes, and choose a geometric mover for rollback.
- **Concrete settings & micro-insights:**
  - Box2D 3.2 character movers are a toolkit, not a full controller, and both geometric and dynamic movers are marked experimental.
  - The geometric mover is not a rigid body. It is assumed to be a capsule with a significant radius so movement stays smooth.
  - b2World_CastMover allows encroachment: the capsule can move slightly into a surface it already touches without the inner segment overlapping, so sliding does not fail the cast.
  - b2SolvePlanes finds the closest position to the target that satisfies the planes, combining depenetration and movement. This differs from iterative clip-and-slide.
  - A collision plane pushLimit of FLT_MAX is rigid. A smaller push limit lets the mover pass through other players or stops a door from shoving the mover through the floor.
  - After solving, b2ClipVector clips velocity so holding into a wall does not accumulate a huge velocity.
  - Dynamic mover uses a mover joint (velocity commands, separate x/y max force so gravity controls vertical motion) plus a pogo joint recreated every step from ray casts, with separate compression and tension limits so it sticks only when desired.
  - Erin Catto recommends the geometric mover for networked games that need rollback, and the dynamic mover for single-player games that want physics interaction.
- **Trade-off:** Geometric movers are controllable and rollback-friendly but do not naturally push dynamic bodies; dynamic movers interact physically and are harder to network.
- **Sources:** [1](https://box2d.org/documentation/md_character.html)

### Audited Resources

| Resource | Repo & Commit Audited | License | Protocol 20 Verdict | Best Fit & Trade-Offs |
| --- | --- | --- | --- | --- |
| **OneEuroFilter reference implementations** | [`jaantollander/OneEuroFilter`](https://github.com/jaantollander/OneEuroFilter) (`f96d1e7`, 2021-07-04) | **MIT** | Clean | Tiny smoothing for noisy motion; guard zero time steps and tune per unit system. |
| **Box2D** | [`erincatto/box2d`](https://github.com/erincatto/box2d) (`ce85c00`, 2026-12-28) | **MIT** | Clean (build script and docs wording were false positives) | Custom-engine 2D physics; engines with built-in physics rarely need it directly. |

### Wave 3 challenge nodes (38)

Merged from the Wave 3 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Hits feel unfair: shared collider, or hitboxes that do not match the swing (`ch_hitbox_hurtbox_separation`)
- **Symptom:** A big swing misses targets standing in front of it, or a small poke hits from farther than it looks.
- **Fix:** Use separate shapes for movement, hurtbox and hitbox; match the hitbox to the weapon, trail and impact effect; turn it on only during active frames.
- **Concrete settings & micro-insights:**
  - N-hance postmortem case: a bear's paw swipe used a small sphere on the wrist that lagged behind the big claw trail, and a goblin dagger used a box twice the dagger's size that stayed active after the poke ended; a day of resizing and retiming fixed both.
  - Player attacks can be slightly generous (hitbox a little larger than the weapon) and enemy attacks slightly strict (a little smaller than the visual); this asymmetry reads as fair from the player's side.
  - Hurtboxes are usually a few capsules (torso, head, sometimes limbs) and can shrink while rolling or switch off during invulnerable dodges. Stylized big heads, tails or wings need hurtboxes that match the silhouette.
  - Makko: at 12 fps animation each frame is about 83 ms, so two active frames give about a 167 ms hit window. If hits are hard to land, add an active frame before growing the box.
  - Enable hitboxes from animation events, notifies or method tracks so retiming the animation keeps the hit window in sync; enabling during startup makes hits land before the swing looks connected.
- **Trade-off:** Generous player hitboxes hide imprecision but can make hits look like they came from nowhere if pushed too far.
- **Sources:** [1](https://nhancestudio.com/articles/hitboxes-and-hurtboxes-for-melee-combat) [2](https://blog.makko.ai/hitbox-vs-hurtbox/) [3](https://ivxn.dev/en/blog/hitbox-hurtbox-fighting-games) [4](https://kellymears.me/knowledge/play/hitbox-and-hurtbox)
- **Linked challenges:** `pairs_with` `ch_melee_swept_hit_detection`: Correct size still misses if the hitbox tunnels between frames.; `pairs_with` `ch_attack_phase_frame_data`: Active windows define when the hitbox exists.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.55.

### Attack timing drifts with frame rate, or frame numbers disagree between people (`ch_attack_phase_frame_data`)
- **Symptom:** A move that is '4 frames startup' lasts different real times on different machines, or designers and players disagree about frame advantage.
- **Fix:** Count attack phases in fixed simulation frames (60 Hz), enable the hitbox by frame index, and document whether startup includes the first active frame.
- **Concrete settings & micro-insights:**
  - Fighting-game convention: a frame is 1/60 s. Many communities count the first active frame inside startup, so '8-frame startup' means it hits on its 8th frame and punishes anything at -8 or worse; zero-based exports exist, so state the convention.
  - Frame advantage A = S - R, measured from the end of hitstop: S is the defender's stun, R the attacker's remaining active plus recovery. Hitstop frames sit outside startup, active and recovery.
  - Reliably reacting to about 20 frames of startup is very good play; most attacks are faster, so most defence is pre-emptive rather than reactive.
  - Drive hitbox state from a frame counter in the fixed update rather than from 'is the animation playing', so frame data is reproducible.
  - Startup is what makes a telegraphed move punishable; recovery is what punishing a whiff exploits.
- **Trade-off:** Frame-exact data is predictable and learnable but ties combat to a fixed tick and needs interpolation for rendering.
- **Sources:** [1](https://raw.githubusercontent.com/tompassarelli/makgora/main/docs/design/fighting-games.md) [2](https://ivxn.dev/en/blog/hitbox-hurtbox-fighting-games)
- **Linked challenges:** `requires` `ch_fixed_timestep_input`: Frame counters need tick-aligned simulation and input.; `pairs_with` `ch_hitstop_scope_and_duration`: Advantage is measured after hitstop.; `pairs_with` `ch_deterministic_replay_bug_reports`: Hypothesis, untested: frame-counted combat should make replay bug reports reproducible if inputs are recorded per tick (D14).
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.6.

### Fast melee swings or projectiles miss, hit late, or reverse knockback (`ch_melee_swept_hit_detection`)
- **Symptom:** Fast attacks pass through enemies; hits register late; knockback points the wrong way.
- **Fix:** Sweep or shape-cast the hitbox between the previous and current transform each active step, record the contact point, and compute knockback from that point rather than the current hitbox position.
- **Concrete settings & micro-insights:**
  - Godot 4.5.1 forum case: a fast hitbox was detected only after it had passed behind the enemy, so knockback computed from the hitbox's current position was reversed. The working fix swept the shape with PhysicsShapeQueryParameters2D, motion = curr_pos - prev_pos, collide_with_areas = true, intersect_shape(..., 16), and passed the contact point to the damage handler.
  - ShapeCast2D was suggested as simpler, but one Godot fighter developer found spawned, code-rotated 2D shape casts worse than Areas because they did not reach the right orientation until a frame after spawning.
  - Godot Area3D forum case (4.4): an Area3D launched at another Area3D was never detected at high speed; a RayCast3D or ShapeCast3D checked every frame fixed it. Areas only test overlap at sampled positions.
  - Darktide's shipped melee sweep (action_sweep.lua) runs in fixed_update, evaluates the damage window at both time_in_action and time_in_action - dt, treats the step where the window just ended as a final frame with window t forced to 1, and sweeps from the spline pose at the previous window time to the pose at the current one, so the tail of the active window is not skipped.
  - Roblox ClientCast sweeps rays, spheres or the part shape from each DmgPoint attachment or bone position last frame to now; a stationary hitbox hits nothing, and jumps over 100 studs in one frame (teleports) are not swept.
  - Project M uses capsules (a swept circle between two bone points) for fast limbs so they do not tunnel between frames.
- **Trade-off:** Sweeps cost more than overlap checks and grow with simultaneous sweeps and returned hits; thin rays can still miss if the weapon is wide, so prefer shape sweeps.
- **Sources:** [1](https://forum.godotengine.org/t/hitbox-moves-too-fast-hits-register-late-wrong-direction/128618) [2](https://forum.godotengine.org/t/area3d-not-detecting-anything-at-high-speeds/135933) [3](https://raw.githubusercontent.com/Aussiemon/Darktide-Source-Code/master/scripts/extension_systems/weapon/actions/action_sweep.lua) [4](https://raw.githubusercontent.com/Pyseph/ClientCast/main/README.md) [5](https://raw.githubusercontent.com/avidrucker/pycats/main/docs/pm-reference/combat-hitboxes-priority.md) [6](https://nhancestudio.com/articles/hitboxes-and-hurtboxes-for-melee-combat)
- **Linked challenges:** `pairs_with` `ch_ccd_thin_wall_tunneling`: Same tunneling root cause for physics bodies.; `pairs_with` `ch_hitbox_hurtbox_separation`: Sweep the correctly sized shape.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.72.

### One swing damages the same target every frame, or simultaneous hits resolve inconsistently (`ch_multi_hit_registration_priority`)
- **Symptom:** A single swing deals damage repeatedly; sweetspot and sourspot both apply; two attacks meeting produce random or unfair trades.
- **Fix:** Keep a per-activation hit set, resolve overlapping hitboxes of one move by authored priority, and use deterministic clash rules for opposing attacks.
- **Concrete settings & micro-insights:**
  - Track targets already hit by each attack and ignore them for the rest of that swing; decide whether an attack can hit multiple targets and whether it stops at the first obstacle.
  - ClientCast fires Hit once per target per activation (one Start to Stop); a model with a Humanoid counts as one target whichever part or accessory was touched, and hit characters stop blocking so one swing cuts through a crowd.
  - Project M: one connect per move per target even if two of the move's hitboxes overlap on the same frame; the hitbox with the highest priority (lowest hitbox id) applies.
  - Project M clank: if two opposing ground attacks' damage is within 9% (including equal), both cancel and both fighters rebound; if one is more than 9% stronger, the stronger continues and the weaker rebounds. Aerials do not clank; transcendent-priority moves pass through.
  - The clank rebound carries freeze frames equal to the stronger attack's hitlag.
- **Trade-off:** Per-target hit sets need clearing on each new activation; clash rules add design complexity only fighting-style games need.
- **Sources:** [1](https://nhancestudio.com/articles/hitboxes-and-hurtboxes-for-melee-combat) [2](https://raw.githubusercontent.com/Pyseph/ClientCast/main/README.md) [3](https://raw.githubusercontent.com/avidrucker/pycats/main/docs/pm-reference/combat-hitboxes-priority.md)
- **Linked challenges:** `pairs_with` `ch_melee_swept_hit_detection`: Sweeps return the same target on consecutive steps.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.62.

### Hitstop freezes effects and other players, never ends, or makes combos feel sticky (`ch_hitstop_scope_and_duration`)
- **Symptom:** Hit sparks and shake stop during the freeze; a second hit stretches the freeze forever; co-op partners see the world stop; buffered combo inputs are lost.
- **Fix:** Use local hitstop on the participants, durations in 60 Hz frames, unscaled or real-time timers, input buffering through the freeze, and restore every modified value exactly.
- **Concrete settings & micro-insights:**
  - Shipped co-op values from Mytheria (godot-hitstop): sword 4 frames, heavy weapon 5, harpoon thrust 3, ranged 1, a kill a few more; default max_frames cap 12. Durations are in 60 Hz frames so 4 means about 67 ms at any frame rate.
  - Godot pitfall from that add-on: at speed zero an AnimationPlayer fires a method-track key on the frozen frame again, so an animation that calls hit code can freeze itself forever; pause and resume the player instead.
  - A second hit during a freeze extends it to whichever ends later, and every speed scale, process mode and AnimationTree state is restored to its prior value.
  - Starting ranges: light jab 2-3 frames (30-50 ms), standard 4-8 frames, heavy 8-12 frames, parry or perfect block 10-16 frames, killing blow 12-20 frames. Keep separate attackerFreeze and targetFreeze; target slightly longer (6 vs 4) sells a stun.
  - Smash Ultimate hitlag = floor(floor(floor((d x 0.65 + 6) x h x e x s) x p) x c); hitlag is capped at 20 frames in Melee and 30 frames from Brawl onward (20 for the victim if crouch cancelling); electric hits x1.5; shield hits x0.67.
  - In Smash the attack's hitboxes stay active during hitlag, extending detection for other targets; N-hance instead advises pausing hitbox timers during hitstop so active windows are not shortened. Pick one rule and apply it consistently.
  - Never freeze the input system: keep reading the buffer during a 10-frame heavy hitstop or the follow-up is eaten. Contact cues (sound, flash) land on frame 0; damage numbers land after the freeze.
- **Trade-off:** Longer hitstop adds weight but reads as lag in fast fights with dozens of hits per minute; global time-scale freezes are simpler but stop effects and other players.
- **Sources:** [1](https://raw.githubusercontent.com/Cobo-Makes-Games/godot-hitstop/main/README.md) [2](https://gamedesignerx.com/blog/hit-feedback-in-frames-designing-impact-with-hit-stop-shake-and-knockback) [3](https://www.ssbwiki.com/Hitlag) [4](https://vectraplay.com/blog/hit-stop-impact-frames) [5](https://vfxsmith.com/guides/hitstop-frame-hold/) [6](https://gdcs.coody.app/game-feel/timing/hit-stop) [7](https://nhancestudio.com/articles/hitboxes-and-hurtboxes-for-melee-combat)
- **Linked challenges:** `pairs_with` `ch_hit_impact`: Feel-side hitstop, shake and flash tuning (D10).; `pairs_with` `ch_stacking_feel_effects`: Stacked freezes and restore rules (D10).; `pairs_with` `ch_godot_pause_timer_default`: Timer pause behaviour decides whether the freeze timer itself stops.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.85, novelty 0.5.

### Attacks or dodges pressed slightly early are dropped, or buffered inputs fire as ghost actions (`ch_combat_input_buffer_windows`)
- **Symptom:** Players say inputs are eaten near the end of an animation, or an action comes out that they did not intend.
- **Fix:** Buffer presses with a per-action timeout, consume on the earliest cancellable frame, clear on hit reactions and state changes as designed, and tune separately for keyboard and gamepad.
- **Concrete settings & micro-insights:**
  - Practitioner baseline for third-person melee: about 150 ms, with recommendations from 100 to 200 ms by genre; long buffers cause ghost inputs, short ones feel dropped on latent controllers.
  - Consume at the earliest valid opportunity, not the latest: holding a buffered input until the last cancellable frame made chained hits feel sluggish even with the same window size.
  - Per-action windows: attacks tolerated 6-8 frames, dodges needed 3-4 frames at most, because a late dodge feels ignored.
  - Separate 'consumed on action' from 'consumed on opportunity': a buffered jump should not fire 8 frames later after walking off a ledge.
  - A 6-frame buffer felt snappy on keyboard but like reading ahead on a controller, because stick return-to-neutral is less clean than key-up.
  - Street Fighter 6 gives 5 possible input frames (1 exact + 4 buffered) for link, dash, special and wake-up reversal buffers; quarter-circle steps allow 1-11 frames each, dragon punch steps 1-7 with lenient diagonals.
  - Motion inputs have priority (623 beats 236), must be checked every frame, and must consume their inputs or shrink the buffer so a wave dash does not repeat. A 60-frame history buffer is a common implementation size.
  - Animancer's InputBuffer stores only one state at a time by design: the latest command wins, so attack then block executes only block.
- **Trade-off:** Longer buffers forgive timing but cause unintended actions; latest-wins single-slot buffers are simple but drop earlier queued commands.
- **Sources:** [1](https://moonjump.com/forum/game-dev/input-buffering-in-action-games-how-precise-is-precise-enough-and-what-s-your-actual-window-dbe216) [2](https://rentry.co/35ch3) [3](https://seung-cha.github.io/coding/2024/01/26/fighting-game-input-buffer.html) [4](https://kybernetik.com.au/animancer/docs/manual/fsm/utilities/input-buffer)
- **Linked challenges:** `pairs_with` `ch_platformer_forgiveness`: Jump buffering and coyote time are the platformer form (D03).; `pairs_with` `ch_fixed_timestep_input`: Presses must be latched across fixed ticks (D05).; `pairs_with` `ch_animation_cancel_windows`: Buffers feed cancel windows.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.66.

### Combat feels sluggish because actions wait for animations, or cancels make animations choppy (`ch_animation_cancel_windows`)
- **Symptom:** The character takes half a second to respond after a button press, or chained actions cut animations unnaturally.
- **Fix:** Shorten anticipation frames, define cancel points early with animators, and let buffered inputs fire at the first cancellable frame.
- **Concrete settings & micro-insights:**
  - Example from the source: a dodge with 30 frames of anticipation, spin and recovery delays movement by about half a second after the press.
  - The first frames of a movement delay response most; fewer anticipation frames feel more agile.
  - Recovery can be cancelled on certain frames to create combos; an input buffer stores the press made during the animation and executes it at the end of the window.
  - Too many cancels leave animations choppy and unnatural; Devil May Cry is cited for cancels that enable long expressive combos.
- **Trade-off:** More cancels raise responsiveness and skill depth but reduce animation readability.
- **Sources:** [1](https://gamedesign.isketi.com.br/en/game-feel-e-controles/animacao-vs-resposta/)
- **Linked challenges:** `pairs_with` `ch_combat_input_buffer_windows`: Buffered inputs execute when cancels open.; `pairs_with` `ch_root_motion_crossfade_drift`: Hypothesis, untested: cancelling into a crossfade may inherit root-motion drift during blends (D09).
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.5.

### Parries feel impossible or trivial, or mashing the guard button is rewarded or punished unpredictably (`ch_parry_iframe_windows`)
- **Symptom:** Players cannot land parries, or spam the parry button and succeed too often.
- **Fix:** Set windows in frames at 60 Hz using known shipped ranges, add lockout or shrink penalties for mashing if needed, and show clear success feedback.
- **Concrete settings & micro-insights:**
  - Sekiro deflect window is 12 frames (0.2 s before the hit) by default, but shrinks with each recent guard release, down to 4 frames or even 0 if spammed too fast; the penalty clears after 30 frames and immediately after a successful deflect.
  - CritPoints frame-window scale at 60 fps: 1 frame is the hardest single input; 2 frames (3rd Strike reversal, Melee power shield) is near-perfect but feasible; 3 frames is tight but consistent for mediocre players; 5 frames (SFIV reversal, DMC3/4 parry) can be hit by mashing unless a lockout exists.
  - 7 frames (3rd Strike parry, Melee L-cancel) gives wiggle room; about 15 frames is average human reaction time; 30 frames is the Metal Gear Rising and Rivals of Aether parry window; Arkham counter windows were described as about 40-50 frames.
  - Invincibility frames are a hurtbox switched off for a span of frames, distinct from the movement collision box.
- **Trade-off:** Wider windows are accessible but reduce mastery; mash penalties protect timing skill but punish panicked players.
- **Sources:** [1](https://sekiroshadowsdietwice.wiki.fextralife.com/Deflection) [2](https://critpoints.net/2016/08/19/frame-trainer-tool-how-long-are-frames/) [3](https://kellymears.me/knowledge/play/hitbox-and-hurtbox)
- **Linked challenges:** `pairs_with` `ch_boss_telegraph_fairness`: Parry windows must fit telegraph length.; `pairs_with` `ch_input_accessibility_options`: Tight windows can block some players (D11).
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.64.

### Attacks trade or lose in ways that look wrong because hurtboxes extend with the limb (`ch_extended_hurtboxes_disjoint`)
- **Symptom:** A punch hits an opponent's sword; an attack loses to a poke during its startup.
- **Fix:** Author hurtboxes per frame: extend them on committed attacks to add risk, shrink them on evasive or anti-air moves, and review with a hitbox viewer.
- **Concrete settings & micro-insights:**
  - Dustloop: a typical attack extends the character's hurtbox, so attacking from neutral carries risk; you can be hit out of startup or punished for whiffing.
  - Some moves shrink hurtboxes significantly, notably Guilty Gear 6P anti-airs; some shrink only before active frames (I-No's Stroke the Big Tree goes under attacks before becoming active).
  - Disjointed hitboxes reach beyond the hurtbox; Ky's 6P is not hittable above the knees and Slayer's 2H cannot be hit below the knees.
  - Hurtboxes can extend to weapons, capes or empty space; attack boxes can strike more or less area than they appear.
  - Street Fighter 6 patch notes tune per-frame hurtboxes, e.g. expanding feet hurtboxes between frames 6-24.
- **Trade-off:** Extended hurtboxes add counterplay but can feel unfair if the visual does not show the limb exposed.
- **Sources:** [1](https://dustloop.com/w/Hitboxes) [2](https://raw.githubusercontent.com/tompassarelli/makgora/main/docs/design/fighting-games.md)
- **Linked challenges:** `pairs_with` `ch_hitbox_hurtbox_separation`: Hurtbox sizing is separate from hitbox sizing.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.6.

### Client-side melee or shot detection feels responsive but lets exploiters report impossible hits (`ch_client_reported_hit_validation`)
- **Symptom:** Hits land where the player saw them on high ping, but exploiters can claim hits through walls or too often.
- **Fix:** Client reports shot origin and hit position; server checks proximity to its own view of the attacker with latency tolerance, hit position near the reported part, static obstructions only, rate limits and server-side ammo/state.
- **Concrete settings & micro-insights:**
  - Roblox security guidance: the client should send the origin and the part/position it thinks it hit, not who to damage.
  - Server and client positions differ due to latency, so origin checks need extra tolerance.
  - The obstruction check between origin and hit should test only static geometry, to avoid rejecting valid shots because of latency.
  - Also track last fire time for fire-rate checks, track ammo on the server, confirm enemy team and alive state, and confirm the attacker is not reloading or sprinting.
  - ClientCast computes hits on the swinging player's client so a swing lands where they saw it land whatever their ping, then tells the server what was hit; that report still needs the server checks above.
- **Trade-off:** Client detection is responsive but trusted less; server re-simulation is safer but adds latency or complexity.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/client-server-boundary.md) [2](https://raw.githubusercontent.com/Pyseph/ClientCast/main/README.md)
- **Linked challenges:** `pairs_with` `ch_lag_compensation_rewind`: Server rewind decides what the shooter saw (D12).; `pairs_with` `ch_roblox_remote_nan_payload`: Remote payloads need type and NaN checks (D12).; `pairs_with` `ch_server_authoritative_validation`: Combat-specific client hit reports overlap the general server-authority validation node (D15); kept as separate nodes and linked, with combat checks (origin, hit position, line of sight, fire rate, action state) on the combat node.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Choosing between FSM, behavior tree, utility AI, GOAP or HTN without knowing what actually changes outcomes (`ch_ai_brain_architecture_choice`)
- **Symptom:** Teams switch AI architectures hoping for smarter enemies, but behaviour barely changes or becomes harder to debug.
- **Fix:** Start with the simplest brain that expresses the design, measure with many seeded fights, and look for behaviour rules before blaming the architecture.
- **Concrete settings & micro-insights:**
  - vidar.games ran the same boss (Fenrir wolf) against two hunter bots. Side-by-side boss win rates over 4,000 seeded fights: hierarchical state machine 40.4%, behavior tree 41.7%, utility AI 45.2%, GOAP 35.3%, HTN 36.7%; CPU per tick 0.37-0.68 microseconds.
  - The gaps came from rules, not algorithms: GOAP and HTN held on to old plans (replanning every tick lifted them to 39.8% and 42.1%), and utility skipped poor pounces and rarely rested.
  - A gap under 4 points was seed luck: the same library swung from 12 to 27 wins between blocks of 50 fights, so 50 fights could not rank brains.
  - Attack range dominated: letting the wolf start its bite from 2.6 m gave 35-45% wins across brains; the page notes restricting the start distance changes results.
  - Shipped uses cited: F.E.A.R. GOAP, Halo 2 behavior trees, Horizon Zero Dawn HTN, Hollow Knight PlayMaker state machines, Guild Wars 2: Heart of Thorns IAUS utility.
  - An LLM choosing boss moves took about a second per answer: 57% wins when answers were replayed instantly, 6% with the real delay; a behavior tree slowed the same way fell from 45% to 5.5%.
- **Trade-off:** Planners and utility systems add emergence but cost tuning and debugging; trees and state machines are predictable but less emergent.
- **Sources:** [1](https://vidar.games/problems/game-ai/which-brain/) [2](https://tonogameconsultants.com/game-ai-planning/)
- **Linked challenges:** `pairs_with` `ch_utility_ai_oscillation_commitment`: Commitment rules change outcomes more than architecture.; `pairs_with` `ch_runtime_llm_npc_latency_safety`: LLM-driven move selection adds decision latency that changes outcomes: measured boss win rate fell from 57% to 6% (D17).
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.7.

### Behavior trees start actions a tick late, restart sequences, or cost more than expected (`ch_behavior_tree_tick_and_abort_semantics`)
- **Symptom:** An attack starts one tick after the condition, 'retreat then rest' restarts every tick, or the tree costs several times more than another library.
- **Fix:** Check composite memory and abort semantics, add memory nodes where sequences must resume, and budget event-driven condition checks.
- **Concrete settings & micro-insights:**
  - NPBehave (event-driven): a Condition decorator is a timer on its clock; when it flips, the lower branch stops on this tick and the new one starts on the next, so 91% of bites started one tick late. Empty clock cost 0.19 microseconds per update, 0.73 with six Conditions watching.
  - UnityBehaviourTreeEditor's Sequencer has no memory, so 'retreat, then rest' restarts at retreat every tick; 46% of rests were cut short versus 15-23% for other trees. A memory node cut broken rests to 22%.
  - AkiBT walks the whole tree three times per tick (PreUpdate, Update, PostUpdate), costing 2.6 times bananaparty's tree for the same decisions.
  - fluid-behavior-tree has no aborts, so attacks run to the end; the tick an attack ends is spent reporting it, so the next move starts a tick later.
  - Stateless FSM pitfall: one trigger per tick loses the tick an attack ends, spending one more tick on the finished attack.
- **Trade-off:** Reactive aborts respond faster but can interrupt actions that should finish; memory nodes preserve sequences but delay reactions.
- **Sources:** [1](https://vidar.games/problems/game-ai/which-brain/)
- **Linked challenges:** `pairs_with` `ch_ai_brain_architecture_choice`: Library semantics affect measured behaviour.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.74.

### Utility AI flickers between similar-scoring actions or never picks low-scoring needed actions (`ch_utility_ai_oscillation_commitment`)
- **Symptom:** An NPC flips between two behaviours many times per minute, or never rests because rest never beats the current action by the switch margin.
- **Fix:** Hold a chosen action for a minimum time, require the challenger to beat the current action by a margin, commit until an action finishes, and verify compensation for many multiplied considerations.
- **Concrete settings & micro-insights:**
  - Utility Worlds lists oscillation between decision-target pairs with similar scores as a core Utility AI drawback.
  - vidar.games dog demo: if-else rules flipped between 'go sniff' and 'go back' 111 times a minute; scoring every action and holding a new choice for 0.8 s made it walk like a dog.
  - ZorPastaman UtilityAI re-scores every tick and switches only when the best beats the current by a fixed 0.1; without a compensation factor a tired wolf's rest (0.41) never beat stalk (0.35) by 0.1, so it rested 1% of the fight versus about 4% for trees and state machines.
  - CrystalAI re-scores only when the current action finishes, so a close score cannot cut a rest.
  - Dual utility (Kevin Dill) picks a category by rank, then a weighted random choice inside it to avoid robotic behaviour.
- **Trade-off:** Commitment reduces flicker but delays reactions to sudden threats; random choice adds variety but can look indecisive.
- **Sources:** [1](https://blog.utilityworlds.com/Articles/WhyUseUtilityAI/) [2](https://vidar.games/problems/game-ai/which-brain/)
- **Linked challenges:** `pairs_with` `ch_ai_brain_architecture_choice`: Commitment rules dominate architecture choice.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.7.

### GOAP agents stutter the frame, allocate garbage, or idle between actions (`ch_goap_planning_cost_and_handover`)
- **Symptom:** Frame hitches with many planners, large per-tick allocations, or a visible pause after each action.
- **Fix:** Use an A*-based planner, replan only when needed, and make sure the next action starts immediately after the previous one ends.
- **Concrete settings & micro-insights:**
  - sploreg/goap builds the whole tree of action orders and copies a set at every node with no A* search: about 889 microseconds per tick and about 0.5 MB of garbage per tick in the vidar.games arena.
  - CrashKonijn GOAP plans in a job in Update, hands over in LateUpdate and runs next Update, so the wolf coasts for two ticks after every action.
  - F.E.A.R. GOAP runs on three FSM states; Half-Life FSMs had over 80 unique states. A 2014 analysis found continual replanning caused a small overhead in some levels because rats used the same planner and replanned regardless of whether the player was nearby.
  - GOAP validates a plan by executing it on a copy of the world state, and goals can override ReplanRequired to abandon plans.
- **Trade-off:** Frequent replanning keeps agents responsive but costs CPU; throttling saves CPU but leaves stale plans.
- **Sources:** [1](https://vidar.games/problems/game-ai/which-brain/) [2](https://www.gamedeveloper.com/design/building-the-ai-of-f-e-a-r-with-goal-oriented-action-planning)
- **Linked challenges:** `pairs_with` `ch_unity_gc_spikes_pooling`: Planner allocations cause GC spikes (D05).
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.72.

### Crowds oscillate, deadlock at corners or doorways, or get stuck in the middle of a group (`ch_local_avoidance_rvo_orca_deadlocks`)
- **Symptom:** Agents jitter back and forth, stop at corners unable to change passing side, or a player-controlled unit is trapped by followers.
- **Fix:** Diagnose whether the failure is oscillation, corner deadlock or crowding; adjust avoidance weights and iterations, mark manually controlled agents, or let agents physically slide past each other with zero friction.
- **Concrete settings & micro-insights:**
  - Original velocity obstacles oscillate because each agent fully avoids; RVO splits the dodge, but with three agents reciprocation can fail and oscillation lasts longer.
  - ORCA agents at corners often travel far from their desired trajectories to keep passing sides, or get stuck at the corner; this leads to frequent deadlocks.
  - Weights: both agents at 0.1 move slowly apart but settle stably; both at 0.9 dodge sharply and oscillate. If weights between two agents sum to less than 1.0 on a collision course, they are guaranteed not to fully resolve it and eventually veer sharply.
  - Substepping runs several avoidance iterations between movement steps so velocity flicker dies down before animation; start weights low and ramp toward 0.5.
  - The original RVO library ignores static-obstacle collisions farther than the agent's maximum stopping distance; others ignore collisions beyond a maximum time-to-collision.
  - A* Pathfinding Project forum: a WASD-controlled unit got stuck in the center of followers; the author advised setting rvoController.velocity directly so the agent is marked manually controlled and others move out of the way, which worked. Another developer replaced RVO with zero-friction physics materials so hundreds of agents could pass doors without sticking.
- **Trade-off:** Avoidance looks anticipatory but can deadlock; physical pushing is robust in funnels but looks less polite.
- **Sources:** [1](https://www.gameaipro.com/GameAIPro3/GameAIPro3_Chapter19_RVO_and_ORCA_How_They_Really_Work.pdf) [2](https://forum.arongranberg.com/t/agent-gets-stuck-in-center-of-crowd/14356)
- **Linked challenges:** `pairs_with` `ch_crowd_avoidance_sampling_defaults`: Sampling avoidance parameters.; `pairs_with` `ch_navmesh_chunk_maps_corner_cutting`: Hypothesis, untested: corner cutting in chunked navmeshes may interact with ORCA corner deadlocks (D07, staged by stream A).
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.72.

### Detour crowd agents bunch up, separate too aggressively, or steer poorly in tight spaces (`ch_crowd_avoidance_sampling_defaults`)
- **Symptom:** Agents overlap, spread too far apart, or struggle through narrow passages.
- **Fix:** Start from DetourCrowd defaults, tune separation weight and avoidance quality per agent type, and use carving for stationary blockers.
- **Concrete settings & micro-insights:**
  - DetourCrowd default avoidance params: velBias 0.4, weightDesVel 2.0, weightCurVel 0.75, weightSide 0.75, weightToi 2.5, horizTime 2.5, gridSize 33, adaptiveDivs 7, adaptiveRings 2, adaptiveDepth 5.
  - separationWeight: higher values keep agents farther apart at the cost of more difficult steering in tight spaces.
  - pathOptimizationRange is often based on agent radius, e.g. radius * 30.
  - Unity navigation uses RVO; moving obstacles are best handled by local avoidance, while stationary blockers should carve the navmesh, which is expensive.
- **Trade-off:** Higher avoidance quality costs CPU per agent; stronger separation reduces collisions but jams narrow paths.
- **Sources:** [1](https://raw.githubusercontent.com/recastnavigation/recastnavigation/main/DetourCrowd/Source/DetourCrowd.cpp) [2](https://recastnav.com/structdtCrowdAgentParams.html) [3](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/NavInnerWorkings.html)
- **Linked challenges:** `pairs_with` `ch_local_avoidance_rvo_orca_deadlocks`: Failure modes of avoidance.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.55.

### Enemy perception becomes tangled flags, forgets seen players too fast, or flickers at the edge of vision (`ch_perception_stimulus_memory_decay`)
- **Symptom:** Alert states fail to clear, enemies forget a player they just saw within seconds, or detection flickers when the player grazes the view cone.
- **Fix:** Use unidirectional stimulus flow into typed per-enemy buffers, decay each type with its own half-life, feed a confidence value to the state machine, and clear confirmed contact with an explicit lost-contact event.
- **Concrete settings & micro-insights:**
  - Moonjump thread: a shared blackboard became a dumping ground of last_heard_at, is_alert and investigation_target with no clear ownership, making alert clearing hard to debug.
  - Keep stimuli typed: an enemy that heard but never saw should investigate the last heard position; one that saw and lost the player should hold the last seen position.
  - Shared visual and audio decay made enemies forget a player they had just seen in about three seconds; players called the AI goldfish-brained. Audio decays fast, visual slow, confirmed position slowest.
  - Exponential decay with per-stimulus half-lives works but needs a priority queue of decaying signals per agent.
  - Suspicion meter example: detectTime 1.5 s of continuous sight to be spotted; suspicion falls at half that rate while hidden; spotted only when the meter fills. This also removes edge flicker.
- **Trade-off:** Gradual detection is fairer and smoother but delays reactions; per-type memory costs more per agent.
- **Sources:** [1](https://moonjump.com/forum/game-dev/enemy-perception-systems-always-end-up-a-tangled-mess-how-are-you-structuring-yours-b5b360) [2](https://uhiyama-lab.com/en/notes/unity/unity-stealth-fov-detection/)
- **Linked challenges:** `pairs_with` `ch_perception_query_budget`: Perception cost and memory are tuned together.; `pairs_with` `ch_ai_reaction_time_fairness`: Detection delay shapes perceived fairness.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.7.

### AI sight updates lag when many actors are registered as stimuli (`ch_perception_query_budget`)
- **Symptom:** Enemies react slowly even when targets are far away; sight query queues grow into the tens of thousands.
- **Fix:** Register only relevant stimuli, raise the sight budget only if needed, use cheaper distance and angle checks before raycasts, and spread checks across frames.
- **Concrete settings & micro-insights:**
  - Unreal forum case: sight time slice 1 ms, 700 actors registered as sight stimuli, 30 AI with sight; SightQueriesOutOfRange reached 30k entries and enemies reacted very slowly. Removing stimuli sources from buildings fixed it.
  - Epic staff: the sight system was designed for seeing hostiles such as enemy pawns rather than points of interest; alternatives include a custom sense for noticeables or MassLookAt.
  - FOV checks should run cheapest first: distance (one subtraction), then angle, then the raycast; with a 90-degree view angle the half-angle is 45 degrees to each side.
- **Trade-off:** More stimuli give richer awareness but increase query counts quadratically with listeners times sources.
- **Sources:** [1](https://forums.unrealengine.com/t/ai-sight-perception-slow-at-updating/2686700) [2](https://uhiyama-lab.com/en/notes/unity/unity-stealth-fov-detection/)
- **Linked challenges:** `pairs_with` `ch_perception_stimulus_memory_decay`: Perception structure.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.62.

### Enemy AI reacts instantly and feels unfair, or reacts so slowly it feels dumb (`ch_ai_reaction_time_fairness`)
- **Symptom:** Bots snap onto players instantly, or hesitate unrealistically.
- **Fix:** Pick reaction delays by context, add time for aiming and recognition, and vary them for attention lapses.
- **Concrete settings & micro-insights:**
  - Steve Rabin (Game AI Pro 2): simple reaction time is around 0.2 s; go/no-go recognition time around 0.4 s.
  - College-age means: auditory simple reaction 0.16 s, visual 0.19 s (Kosinski 2013); other research puts visual simple reaction at 0.22 s and visual go/no-go at 0.38 s (Laming 1968).
  - Reaction slows for weak stimuli (a far enemy), when the agent must aim after seeing, and during attentional lapses.
- **Trade-off:** Human-like delays feel fair but reduce difficulty; instant reactions feel cheap.
- **Sources:** [1](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter05_Agent_Reaction_Time_How_Fast_Should_An_AI_React.pdf)
- **Linked challenges:** `pairs_with` `ch_difficulty_assist`: Reaction delay is a difficulty lever (D02).
- **Evidence prior:** measured postmortem or peer consensus, validity 0.86, novelty 0.6.

### Groups of enemies all attack at once and overwhelm the player unfairly (`ch_attack_ticket_group_pacing`)
- **Symptom:** Several enemies strike simultaneously and the player cannot read or dodge.
- **Fix:** Give each target a reservation count, make each attack cost tickets, claim on choosing to attack, release on completion or interruption, and let waiting enemies reposition.
- **Concrete settings & micro-insights:**
  - A player with five reservations could be attacked by five enemies with 1-ticket attacks, or by one enemy with a 5-ticket attack.
  - Enemies usually claim tickets when they choose to attack, even if they still have to move into range, and revoke them when the attack completes or is interrupted.
  - Some special enemies can steal reservations from enemies whose attacks have not started; some attacks need no reservations.
  - Ticket cost can rise when an enemy is behind the player or vary with distance.
  - Enemy attack phases: perception, attacker role assignment, direction, action selection, preparation, anticipation frames, hit frames, inter-hit frames, resolution frames, return to idle.
- **Trade-off:** Ticket limits make group fights readable but can make crowds look passive.
- **Sources:** [1](https://signalsandlight.substack.com/p/what-is-an-enemy-attack)
- **Linked challenges:** `pairs_with` `ch_boss_telegraph_fairness`: Readability of incoming attacks.; `pairs_with` `ch_pacing_director`: Encounter pacing (D02).
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.74.

### Boss attacks feel unfair because warnings are ambiguous, too short for the input device, or damage lingers invisibly (`ch_boss_telegraph_fairness`)
- **Symptom:** Players cannot tell why they were hit or which direction would have saved them.
- **Fix:** Use shape language per attack type, minimum windups tuned on touch screens, fill-progress indicators, audio cues, and clean active-frame cutoffs.
- **Concrete settings & micro-insights:**
  - Swarmwave devlog: dashed lines for charges, circles for area slams, cones for sweeps; when two attacks share the same circular warning, players stop trusting telegraphs.
  - Minimum 450-700 ms windup on lethal attacks so mobile touch players can drag out of danger; mobile players need an extra 100-150 ms versus desktop to perceive, shift thumb and clear a hitbox.
  - A 600 ms windup with a fill-progress animation felt snappy on desktop and fair on 390x844 touchscreens.
  - Lingering invisible hitboxes after the visual explosion fades are called the fastest way to make a player quit.
  - Boss defence phases should also signal punish windows; brief 30-50 ms hitstop and subtle shake when a core shatters reward correct reads.
  - Psychonauts 2 structured boss attacks as maneuver chains of Telegraph, Attack and Recovery maneuvers, with conditions and cooldowns per maneuver and per phase.
- **Trade-off:** Longer telegraphs are fairer but easier; distinct shapes need art consistency.
- **Sources:** [1](https://harb.fun/guides/devlog-designing-readable-boss-attack-telegraphs) [2](https://media.gdcvault.com/gdc2023/Slides/CraftingEpicBoss_Vessal_Beca.pdf)
- **Linked challenges:** `pairs_with` `ch_parry_iframe_windows`: Defensive windows must match telegraphs.; `pairs_with` `ch_ui_contrast_color_cues`: Warnings must not rely on color alone (D11).; `pairs_with` `ch_haptic_touch_feedback`: Hypothesis, untested: touch haptics might shorten the extra 100-150 ms mobile telegraph allowance. Touch players need time and feedback (D11).
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.66.

### Third-person camera clips slightly through walls, especially with an over-the-shoulder offset (`ch_spring_arm_camera_wall_clipping`)
- **Symptom:** The camera edge shows through a wall when turned at an angle close to it.
- **Fix:** Keep the spring arm origin inside the character capsule and apply shoulder offsets with Socket Offset, give the probe enough radius for the near plane, thicken camera-only wall collision slightly, and rotate the camera in the physics step.
- **Concrete settings & micro-insights:**
  - Unreal forum: with probe size 12 and the camera offset to the right, the boom clipped slightly; the lasting fix was moving the spring arm attachment back inside the capsule, e.g. from (0, 40, 50) to (0, 0, 50), and setting Socket Offset to (0, 40, 0).
  - Godot issue #69771: SpringArm3D with a child Camera3D went through geometry at some angles; one user dropped SpringArm3D for a manual sphere cast with the camera at the end.
  - Godot forum (4.2.2): SpringArm3D margin appeared to do nothing without a shape; assigning a shape made margin work but changed behaviour so objects could sit between player and camera as long as the camera was not inside them.
  - Godot 4.6.1 forum: the camera frustum still clipped though the camera point did not; thickening wall collision by about 0.1 m fixed it, and another user said adding about 0.01 m to needed axes worked. A camera-only duplicate collider on a separate layer avoids changing gameplay collision.
  - Same thread: rotate the SpringArm/camera inside the physics process, storing input events and applying them there, because input can run faster than 60 fps and physics cannot process collisions correctly otherwise.
- **Trade-off:** Larger probes and thicker walls prevent clipping but push the camera closer to the character; extra player-side capsules restrict how close players get to walls.
- **Sources:** [1](https://forums.unrealengine.com/t/having-an-issue-with-a-third-person-spring-boom-camera-clipping-slightly-through-walls/49211) [2](https://gitmemories.com/godotengine/godot/issues/69771) [3](https://forum.godotengine.org/t/springarm3d-margin-not-working/67475) [4](https://forum.godotengine.org/t/camera3d-clipping-through-geometry-using-springarm3d/135806)
- **Linked challenges:** `pairs_with` `ch_spring_arm_collision_smoothing`: Collision response smoothing.; `pairs_with` `ch_roblox_poppercam_occlusion`: Roblox camera occlusion approach.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.66.

### Camera jumps when the spring arm hits a corner, or jitters against landscape and non-flat meshes (`ch_spring_arm_collision_smoothing`)
- **Symptom:** The camera snaps forward at corners, or shakes when pressed against terrain.
- **Fix:** Detect abrupt arm-length decreases and interpolate only then; snap otherwise; adjust socket/target offsets that cause ground contact; separate collision pull-in from return damping.
- **Concrete settings & micro-insights:**
  - Unreal forum: detaching the camera and chasing a dummy target with VInterpTo smoothed corner hits but caused a twitch when the character changed direction.
  - Suggested fix: compare previous and current spring arm length; if the decrease exceeds a threshold (possibly 0 or 0.1), interpolate, otherwise jump straight to the target position.
  - UE5 landscape jitter case: setting SocketOffset from 50 back to 0 and Target Offset to 100 reduced ground collisions; the reporter fixed it that way. Another team saw the same jitter only on PS5, Xbox Series X and Switch, not PC.
  - Cinemachine Collider exposes separate Damping (return after occlusion) and Damping When Occluded, Smoothing Time (minimum hold at nearest point), Minimum Occlusion Time, and Maximum Effort (about 4 hits enough in most environments).
- **Trade-off:** Smoothing collision pull-in avoids jumps but can briefly leave the camera inside geometry.
- **Sources:** [1](https://forums.unrealengine.com/t/how-do-i-prevent-the-camera-from-jumping-when-the-spring-arm-intersects-a-corner/294144) [2](https://forums.unrealengine.com/t/camera-bug-jitterring-with-a-spring-arm-against-landscape-or-mesh/2446226) [3](https://docs.unity3d.com/Packages/com.unity.cinemachine@2.10/manual/CinemachineCollider.html)
- **Linked challenges:** `pairs_with` `ch_spring_arm_camera_wall_clipping`: Clipping prevention.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.62.

### Camera or character appears to jitter or ghost while moving, and the spring arm gets blamed (`ch_camera_jitter_misattributed_motion_blur`)
- **Symptom:** The stock third-person camera looks jittery or leaves trails.
- **Fix:** Disable motion blur and check temporal AA before rewriting camera code.
- **Concrete settings & micro-insights:**
  - Unreal forum 'Camera Spring Arm Jitter': the reporter first suspected the spring arm, then AA, and finally found motion blur in the post-process volume; setting both Motion Blur Amount and Max to 0 fixed it. A later reply saw a similar issue only in UE 5.2.
- **Trade-off:** Disabling motion blur changes the visual style.
- **Sources:** [1](https://forums.unrealengine.com/t/camera-spring-arm-jitter/783298)
- **Linked challenges:** `pairs_with` `ch_camera_comfort_motion`: Motion blur also affects comfort.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.6.

### Roblox camera clips into walls or pops when geometry blocks the view (`ch_roblox_poppercam_occlusion`)
- **Symptom:** The camera goes through walls or zooms abruptly when occluded.
- **Fix:** Understand or reuse Poppercam behaviour; account for near plane distance and sample offsets around the view when writing custom occlusion.
- **Concrete settings & micro-insights:**
  - Popper.lua: hard limits are applied immediately and unconditionally, generally when level geometry intersects the near plane; soft limits apply only under conditions, when geometry occludes the subject without intersecting the near plane.
  - A soft limit is promoted to a hard limit if an obstruction lies between the current and target camera positions, or if the camera passed through it last frame.
  - The computed distance is increased by nearZ (camera near plane).
  - Volume visibility samples use offsets (0.4, 0), (-0.4, 0), (0, -0.4), (0, 0.4) and (0, 0.2) in view space.
  - All player characters are blacklisted so characters do not push the camera.
- **Trade-off:** Immediate hard limits avoid clipping but can pop; soft limits are smoother but can allow brief occlusion.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/Core-Scripts/master/PlayerScripts/StarterPlayerScripts_NewStructure/RobloxPlayerScript/CameraScript/Poppercam/Zoom/Popper.lua)
- **Linked challenges:** `pairs_with` `ch_spring_arm_camera_wall_clipping`: Same camera-wall problem in other engines.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.66.

### Camera trembles on high-refresh displays when physics interpolation is enabled (`ch_camera_follow_interpolated_target`)
- **Symptom:** Smooth character but trembling camera, visible on phones or 90-144 Hz displays and nearly invisible at 60 Hz.
- **Fix:** Follow get_global_transform_interpolated() of the target, opt out camera rigs that already move every render frame, and reset interpolation after teleports.
- **Concrete settings & micro-insights:**
  - Humza Tariq (Godot 4.7): global_position is still the last tick position; the camera solved for a different point than the drawn one. At 60 Hz the offset repeats identically and reads as still; at 90 or 120 Hz it alternates and reads as vibration.
  - Fix: goal = _target.get_global_transform_interpolated().origin + offset, with weight = 1 - exp(-follow_speed * delta).
  - Set physics_interpolation_mode = PHYSICS_INTERPOLATION_MODE_OFF on a camera rig driven in _process with its own smoothing; otherwise two filters in series add lag and a visible settle.
  - Godot forum: first-person camera jitter on a 144 Hz monitor with interpolation on; a December 2026 reply used CharacterBody3D > YawPivot > PitchPivot > Camera3D, rotated in _unhandled_input, and turned physics interpolation OFF on the YawPivot; then even a 10 FPS physics step was not noticeable.
  - Godot docs: viewers are very sensitive to camera movement; a Camera3D realigning every 1/10 s at 10 ticks/s is often noticeable, so move the camera each frame in _process following an interpolated target. Before Godot 4.5 parents did not propagate interpolated transforms to children.
- **Trade-off:** Manual camera interpolation gives smoothness but requires careful handling of teleports and node opt-outs.
- **Sources:** [1](https://humzatariq.ca/notes/godot-camera-jitter-physics-interpolation/) [2](https://forum.godotengine.org/t/camera-jitter-with-physics-interpolation/112186) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/interpolation/advanced_physics_interpolation.rst)
- **Linked challenges:** `pairs_with` `ch_interpolation_damping`: Interpolation and frame-rate independent damping (D05).
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.74.

### Camera motion causes nausea or makes combat harder to read (`ch_camera_comfort_motion`)
- **Symptom:** Players feel sick or lose track of enemies during camera movement.
- **Fix:** Raise FOV, disable motion blur and head bob, reduce shake, keep camera motion steady, and separate horizontal and vertical camera speeds.
- **Concrete settings & micro-insights:**
  - Consumer guidance: raise FOV to about 90-105, turn motion blur and depth of field off, disable head bob, and reduce camera shake.
  - Hu et al. (SIGGRAPH 2019) model discomfort from translational acceleration, rotational velocity and scene depth, and optimize paths that slow around turns and speed up on straights.
  - Soulslike setup guidance: make horizontal camera speed higher than vertical, because excessive vertical speed makes it easier to lose a locked target when correcting for jumps or slopes.
  - Pull the camera back enough to see the arena; reduce shake on small handheld displays.
- **Trade-off:** Comfort options reduce immersion for some players; wider FOV distorts edges.
- **Sources:** [1](https://dizzout.com/blog/game-settings-that-stop-motion-sickness) [2](https://www.immersivecomputinglab.org/wp-content/uploads/2021/01/siga19_simulator_sickness.pdf) [3](https://vgkami.com/how-to-set-up-your-controller-and-camera-for-faster-soulslike-combat/)
- **Linked challenges:** `pairs_with` `ch_vr_optic_flow_comfort`: Optic-flow comfort in VR (D18).; `pairs_with` `ch_screen_shake_trauma_curve`: Shake intensity settings.; `pairs_with` `ch_vr_camera_rotation_comfort_axes`: Camera comfort and VR rotation comfort axes share rotation-induced discomfort guidance (D18).
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.55.

### Lock-on flickers between targets, picks a seemingly random next target, or snaps to an unintended enemy (`ch_lock_on_target_switching`)
- **Symptom:** The camera jumps back and forth between targets, or switching goes to the wrong enemy.
- **Fix:** Trigger switching on a discrete flick or button with a cooldown, choose the candidate with the smallest signed angle on the requested side within a limit, and let players disable automatic switching on target death.
- **Concrete settings & micro-insights:**
  - GameDev.tv thread: cycling was invoked from OnLook, which fires any time the stick value changes, so targets jumped back and forth; mapping cycle to discrete left/right inputs fixed the trigger.
  - A short cooldown (targetSwitchCooldown = TargetSwitchCooldownDuration) stopped analog input from switching multiple times.
  - Selection compared Vector3.SignedAngle between the current target and candidates from the player position, considering only the requested side within 90 degrees and choosing the smallest angle.
  - Nioh 3 guidance: disable automatic switching to another target when the current target is defeated, so the camera does not snap to an unintended enemy in crowds.
  - Ocarina of Time Z-targeting frames Link to one side by rule of thirds and will clip into walls to keep the target framed, relying on not rendering obscuring geometry.
- **Trade-off:** Cooldowns prevent flicker but slow rapid switching; strict side cones can skip targets directly behind.
- **Sources:** [1](https://community.gamedev.tv/t/selectively-switching-targets-with-right-analogue/250803) [2](https://vgkami.com/how-to-set-up-your-controller-and-camera-for-faster-soulslike-combat/) [3](https://parryeverything.com/2021/12/10/how-to-fight-things-in-three-dimensions-zeldas-z-targeting/)
- **Linked challenges:** `pairs_with` `ch_controller_glyph_switching`: Hypothesis, untested as a combined rule: lock-on switching is bound to stick flicks; prompt glyphs should match the device (D11).
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.66.

### 2D camera jerks with every step, hides what is ahead, or shows empty space beyond level edges (`ch_2d_camera_deadzone_lookahead`)
- **Symptom:** The screen shakes with small movements, the camera lags behind fast movement, or half the screen shows a wall.
- **Fix:** Use a dead zone for small motions, shift the focus ahead of the player, smooth with frame-rate independent easing, clamp to limits, and vary parameters per level section.
- **Concrete settings & micro-insights:**
  - SpriteCook tested values for a 128x128 px view: dead zone +-22 px horizontal and +-18 px vertical; look-ahead lead 32 px (a quarter of the view) eased at rate 3.4, reaching 30.9 px after 1 s of walking and returning to 1.0 px after 1 s at rest.
  - Smooth follow rate 2.6 per second: a 100 px jump is within 1 px after about 104-107 ticks (1.73 s at 60). Godot drag margins are a share of half the screen: 22/64 = 0.34375 and 18/64 = 0.28125.
  - Points of interest: weight smoothstep from 0 at 60 px to 1 at 24 px, goal = player + sum(0.6 x weight x (object - player)); aim offset 0.45 x (cursor - player).
  - Tiny Thor (Asylum Square): camera closes distance/32 per update horizontally with a max speed, distance/16 vertically; the horizontal focus zone shifts with facing and further with x-velocity.
  - Unity Standard Assets Camera2DFollow defaults: damping 1, lookAheadFactor 3, lookAheadReturnSpeed 0.5, lookAheadMoveThreshold 0.1; look-ahead updates only when movement exceeds the threshold, otherwise returns toward zero.
  - Too large a drag window hides what is ahead; too small falls back to jittery direct follow. Celeste uses fixed room cameras, which constrains rooms to viewport size.
- **Trade-off:** More look-ahead shows danger earlier but shifts the player off-center; smoothing adds lag.
- **Sources:** [1](https://www.spritecook.ai/blog/2d-camera-follow-dead-zone-look-ahead) [2](https://www.gamedeveloper.com/design/camera-logic-in-a-2d-platformer) [3](https://raw.githubusercontent.com/Brackeys/Smooth-Camera-Follow/master/Smooth%20Camera/Assets/Standard%20Assets/2D/Scripts/Camera2DFollow.cs) [4](https://www.sandromaglione.com/articles/complete-platformer-game-camera-setup)
- **Linked challenges:** `pairs_with` `ch_2d_camera_vertical_jump_stability`: Vertical axis rules.; `pairs_with` `ch_interpolation_damping`: Frame-rate independent smoothing (D05).
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.6.

### 2D camera bobs up and down with every jump or loses the player in falls (`ch_2d_camera_vertical_jump_stability`)
- **Symptom:** Jumping makes the camera scroll up and down, causing nausea, or falling down shafts leaves the player off-screen.
- **Fix:** Move the vertical camera only when the player is grounded or crosses outer panic lines; size the vertical window around jump height; use manual lock regions for shafts and boss arenas.
- **Concrete settings & micro-insights:**
  - Tiny Thor: vertical smoothing divides the difference by 16 (horizontal by 32), and the camera only starts moving vertically when the player is standing on an object, preventing it from following every jump.
  - Two outer 'panic lines' make the camera quickly follow when a jumping or falling player crosses them.
  - Editor rectangles can lock the camera on one axis, useful to show whether a drop is safe, in falling shafts, or in boss fights where a steady camera helps dodging.
  - Rastan Saga's vertical camera window is as high as a standard jump, so jumps do not move the camera unless the player already moved within the window; Rayman gently snaps vertically when landing.
  - Sonic's narrow window keeps him centered at speed, taller vertically to limit motion from small jumps, with platform-snapping while grounded.
- **Trade-off:** Stable vertical cameras can hide threats above or below; panic lines add tuning.
- **Sources:** [1](https://www.gamedeveloper.com/design/camera-logic-in-a-2d-platformer) [2](https://gamedesignskills.com/game-design/camera-design-2d-side-scroller-games/)
- **Linked challenges:** `pairs_with` `ch_2d_camera_deadzone_lookahead`: Horizontal follow rules.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.66.

### Screen shake jitters randomly, drifts the camera, or overwhelms players sensitive to motion (`ch_screen_shake_trauma_curve`)
- **Symptom:** Shake looks like a broken camera, accumulates into the camera position, or affects aiming.
- **Fix:** trauma = clamp(trauma + impact, 0, 1); decay linearly; amplitude = trauma^2; offsets = max offset x amplitude x Perlin noise; apply relative to a stable pose.
- **Concrete settings & micro-insights:**
  - Each hit adds about 0.3-0.6 trauma, trauma decays by about 1 per second, and offsets use smooth Perlin noise rather than fresh random numbers each frame.
  - Raw trauma with random offsets makes every hit jitter; trauma squared makes two light hits move a few pixels and a heavy hit move far.
  - Apply shake as a visual camera offset so it does not change gameplay aiming, collision tests or the persistent follow position.
  - A shake that starts at full amplitude and falls to zero over 8-12 frames reads as an impact; constant-amplitude shake reads as a broken camera. A directional camera kick of two or three frames along the hit direction is an alternative to random shake.
- **Trade-off:** Stronger shake sells impact but harms comfort and readability.
- **Sources:** [1](https://gamedev-cheatsheet.com/concepts/screen-shake/) [2](https://gamedesignerx.com/blog/hit-feedback-in-frames-designing-impact-with-hit-stop-shake-and-knockback) [3](https://vectraplay.com/blog/hit-stop-impact-frames)
- **Linked challenges:** `pairs_with` `ch_hit_impact`: Shake as part of hit feedback (D10).; `pairs_with` `ch_camera_comfort_motion`: Shake affects comfort.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.35.

### Physics slows down or freezes after a hitch, tab switch or slow frame (`ch_fixed_timestep_spiral_guard`)
- **Symptom:** After alt-tab or a stall the game freezes catching up, or fast projectiles tunnel.
- **Fix:** Accumulate clamped frame time into fixed steps, limit substeps, drop excess accumulated time, render with alpha = accumulator / dt, and reset lastTime on visibility change.
- **Concrete settings & micro-insights:**
  - Gaffer on Games: the leftover accumulator is the blend factor alpha = accumulator / dt between previous and current physics state; slerp quaternions for orientations.
  - Browser guidance: clamp incoming frame deltas to 100 ms (0.1 s) and cap the inner loop at 5 substeps per frame; background tabs throttle requestAnimationFrame to 1 Hz or slower.
  - A single 250 ms pause or tab switch lets a fast projectile tunnel through a 16 px wall when using raw frame delta.
  - Unity default Maximum Allowed Timestep is 0.3333333 s, so a one-second stall reports delta time of 0.333 s; Unity default Fixed Timestep is 0.02 s (50 Hz).
  - Unity notes that a 35 ms frame with a 20 ms fixed step may need two physics steps, increasing load; larger fixed steps reduce CPU but increase tunneling and jitter.
- **Trade-off:** Clamping drops simulated time during stalls, so game time lags real time; more substeps cost CPU.
- **Sources:** [1](https://gafferongames.com/post/fix_your_timestep/) [2](https://jream.com/learn/interactive-games-and-web-publishing/browser-game-architecture/fixed-timestep-loops-and-input) [3](https://docs.unity3d.com/Documentation/Manual/time-handling-variations.html) [4](https://docs.unity3d.com/Manual/physics-optimization-cpu-frequency.html)
- **Linked challenges:** `pairs_with` `ch_fixed_timestep_input`: Fixed-step input latching (D05).; `pairs_with` `ch_interpolation_damping`: Render interpolation (D05).; `pairs_with` `fm_fixed_timestep_input_loss`: Fixed-step loops and input loss (D05).; `pairs_with` `ch_pc_vsync_input_lag`: Hypothesis, untested: interpolation delay from fixed steps adds to display latency (D13).
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.45.

### Godot character does not inherit moving-platform velocity when jumping off (`ch_godot_character_platform_velocity`)
- **Symptom:** Jumping off a moving platform loses its momentum, especially when the platform is a CharacterBody3D.
- **Fix:** Put platforms on layers included in platform_floor_layers, use AnimatableBody3D for moving platforms, and choose platform_on_leave behaviour.
- **Concrete settings & micro-insights:**
  - Godot source: platform velocity is excluded when (platform_floor_layers & platform_layer) == 0 for floors, or platform_wall_layers for walls.
  - Defaults: platform_floor_layers 4294967295 (all), platform_wall_layers 0, platform_on_leave 0 (add velocity). PLATFORM_ON_LEAVE_ADD_UPWARD_VELOCITY removes the downward component of platform velocity when leaving.
  - Forum case: the platform was a CharacterBody3D and velocity was not inherited as expected; replies pointed to platform_floor_layers (if not set up properly, platform velocity is ignored) and recommended AnimatableBody3D for the platform.
  - Other CharacterBody3D defaults: floor_snap_length 0.1, floor_max_angle 45 degrees, wall_min_slide_angle 15 degrees, safe_margin 0.001, max_slides 6.
  - apply_floor_snap returns immediately if already on the floor, and snaps by at least the collision margin (length = MAX(floor_snap_length, margin)) to keep floor state consistent.
- **Trade-off:** Inheriting platform velocity feels physical but can fling players off fast platforms.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/scene/3d/physics/character_body_3d.cpp) [2](https://raw.githubusercontent.com/godotengine/godot/master/scene/3d/physics/character_body_3d.h) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_characterbody3d.rst) [4](https://forum.godotengine.org/t/not-inhereting-platform-velocity/37759)
- **Linked challenges:** `pairs_with` `ch_character_moving_platform_carry`: General platform carry rules.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### Roblox characters do not keep platform velocity when jumping, slide on moving bridges, or report wrong assembly velocity (`ch_roblox_moving_platform_momentum`)
- **Symptom:** Jumping on a moving platform drops straight down relative to the world; characters slide off moving bridges.
- **Fix:** Add platform velocity explicitly on jump with a client script, be careful with excess momentum near walls, and do not trust AssemblyLinearVelocity for platform motion unless ownership matches; consider the newer character controller.
- **Concrete settings & micro-insights:**
  - Bug report (2021): a character jumping straight up from a platform with horizontal velocity vx leaves with (0, vy, 0) instead of (vx, vy, 0); angular velocity likewise. A constraint-driven rope bridge could not be stayed on.
  - Community workaround stores horizontal momentum while in Freefall and rescales velocity when it drops, but warns characters bounce off walls with too much momentum.
  - AssemblyLinearVelocity report (2022): if the platform is server-owned and the character client-owned, a platform moving at 32 gives character velocity 0 when standing still; a staff reply in 2024 called it expected for Humanoid and said the new character controller solves it.
  - Evidence status: consider_but_test, low confidence, because no official source confirms this report. Test: Stand a character on a platform moving horizontally, jump straight up, and compare the horizontal velocity after the jump with the platform velocity; also read AssemblyLinearVelocity while standing still on a server-owned platform.
  - Roblox Creator Documentation: Humanoid:GetRelativeVelocityAtFloor() returns the humanoid's actual physical velocity relative to the surface it stands on and accounts for moving platforms by subtracting floor velocity from the humanoid's body velocity; when airborne it uses the last cached floor velocity from when it was grounded. Use it to measure motion relative to a platform. The jump-momentum reports remain consider but test.
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased
- **Trade-off:** Scripted momentum fixes jumps but can add wall bounce and must be reconciled with server authority.
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Humanoid#GetRelativeVelocityAtFloor)
- **Linked challenges:** `pairs_with` `ch_character_moving_platform_carry`: General platform carry rules.
- **Evidence prior:** single practitioner report, validity 0.56, novelty 0.68. Evidence status: consider_but_test (low confidence); official Roblox documentation was added in Wave 42; the earlier report remains unconfirmed.

### Character jitters sideways on a platform moving down and sideways, or bounces and sinks into a vertical platform (`ch_character_on_descending_platform_jitter`)
- **Symptom:** Sideways jitter relative to a diagonally descending platform; bouncing or dipping into a vertical platform, sometimes falling through.
- **Fix:** Check update order of platform motion versus character update, avoid adding gravity on top of inherited ground velocity while supported, and test vertical platforms while standing still.
- **Concrete settings & micro-insights:**
  - Jolt issue #1514: jitter happened only when the platform moved down, not up. Cause: PhysicsSystem::Update moved the platform away before CharacterVirtual::Update, and gravity was unconditionally added to the inherited ground velocity, so the character hit the platform slightly to the side.
  - Moving gravity into the airborne branch fixed that case but delayed gravity by one frame after the platform changed direction, causing small hops; a later report said the character could become unsupported on moving and rotating platforms.
  - Rapier issue #488: a kinematic character on a vertically moving kinematic position-based platform bounced and dipped into it, cancelled out when constantly moving, and sometimes fell through; reported again after upgrading from 11.4.
- **Trade-off:** Platform-specific fixes can trade jitter for delayed gravity or lost ground contact.
- **Sources:** [1](https://gitmemories.com/jrouwe/JoltPhysics/issues/1514) [2](https://gitmemories.com/dimforge/rapier/issues/488) [3](https://gitmemories.com/idanarye/bevy-tnua/issues/99)
- **Linked challenges:** `pairs_with` `ch_character_moving_platform_carry`: General platform carry.; `pairs_with` `ch_character_snap_to_ground`: Ground snapping interacts with platform motion.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.74.

### Ragdolls explode apart, stretch, or keep twitching on the ground (`ch_ragdoll_explosion_jitter_guards`)
- **Symptom:** Limbs fly apart on spawn or impact; ragdolls shake and never sleep.
- **Fix:** Prevent initial interpenetration, disable collision between constrained neighbours, use stable joint limits, enable projection, tune solver iterations and damping, and clamp velocities.
- **Concrete settings & micro-insights:**
  - Unreal: exploding comes from interpenetrating bodies the solver tries to separate with massive force while constraints hold them together; disable collision between the offending bodies or fix position/scale. Welded bodies act as one regardless of interpenetration.
  - Unreal jitter: simulate with no gravity first to reveal misaligned constraints; small linear and angular damping helps sleep, but large linear damping slows falling; substepping helps many small bodies.
  - Unity: avoid small angular Y/Z limits; minimum stable angles are around 5-15 degrees, otherwise set the angle to zero to lock the axis.
  - Unity: uncheck joint Enable Preprocessing to prevent separation when constraints cannot be satisfied, e.g. a ragdoll spawned partly inside a wall; enable projection (ConfigurableJoint.projectionMode or CharacterJoint.enableProjection) against stretching.
  - Unity: raise Default Solver Iterations to 10-20 for jittering joints, and velocity iterations to 10-20 for inaccurate bounces.
  - Jolt defaults per body: mMaxLinearVelocity 500 m/s and mMaxAngularVelocity 0.25 x pi x 60 rad/s (about 47.1 rad/s), useful caps against explosion after large impulses.
- **Trade-off:** Projection and damping stabilize ragdolls but can look stiff or floaty; more iterations cost CPU.
- **Sources:** [1](https://dev.epicgames.com/documentation/unreal-engine/troubleshooting-common-physics-asset-errors-in-unreal-engine?lang=en-US) [2](https://docs.unity3d.com/Manual/RagdollStability.html) [3](https://raw.githubusercontent.com/jrouwe/JoltPhysics/master/Jolt/Physics/Body/BodyCreationSettings.h)
- **Linked challenges:** `fails_via` `fm_physics_scale_instability`: Scale and mass ratio problems destabilize joints.; `pairs_with` `ch_rigid_body_stability`: Joint softness and mass ratios.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Unity CharacterController gets stuck, jitters, or cannot climb intended steps (`ch_unity_character_controller_tuning`)
- **Symptom:** The character sticks on geometry, jitters, or fails to climb small steps.
- **Fix:** Set skin width to about 10% of radius and above 0.01, keep step offset between 0.1 and 0.4 for a 2 m human, keep min move distance at 0, and push rigidbodies via OnControllerColliderHit if needed.
- **Concrete settings & micro-insights:**
  - Skin Width: two colliders can penetrate as deep as their skin width; larger skin widths reduce jitter, low skin width can cause sticking; a good setting is 10% of the radius, and at least greater than 0.01.
  - Step Offset: the character steps up only if the step is closer to the ground than this value; it should not exceed the controller height; recommended 0.1-0.4 for a 2 m human.
  - Slope Limit should not be too small; the docs say 90 degrees often works best because the capsule cannot climb walls.
  - Min Move Distance stops tiny moves to reduce jitter but should usually be 0.
  - The controller does not react to forces and does not automatically push rigidbodies; apply forces in OnControllerColliderHit.
- **Trade-off:** Larger skin width avoids sticking but allows visible penetration.
- **Sources:** [1](https://docs.unity3d.com/Manual/class-CharacterController.html)
- **Linked challenges:** `pairs_with` `ch_character_skin_and_predictive_contacts`: Skin and contact offsets in other engines.; `pairs_with` `fm_character_cannot_push_dynamics`: Kinematic controllers do not push dynamics by default.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.5.

### Floating character controller climbs vertical corners when friction is enabled (`ch_floating_character_corner_climb`)
- **Symptom:** A small hop in a corner makes the character slide upward along the walls.
- **Fix:** Rotate the camera or visual pivot rather than the physics body, keep the character's up vector fixed, and treat zero friction only as a diagnostic workaround.
- **Concrete settings & micro-insights:**
  - Issue #93 (bevy 0.15.3, avian3d 0.2.1, bevy-tnua 0.22.0): walls were two Avian convex hulls; setting Friction dynamic and static coefficients to 0 with Multiply combine stopped the climb.
  - Follow-up from the reporter: it had nothing to do with jumping; the player was accidentally rotated on mouse movement, changing their up vector.
- **Trade-off:** Zero friction changes sliding behaviour elsewhere, so fix the rotation instead.
- **Sources:** [1](https://gitmemories.com/idanarye/bevy-tnua/issues/93)
- **Linked challenges:** `pairs_with` `ch_character_slope_slide_hysteresis`: Wall climbing symptoms.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.7.

### Wave 3 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Swept melee hits: sweep the hitbox from its previous pose to its current pose and take knockback direction from the contact point. A fast Godot hitbox detected late was already behind the enemy, reversing knockback.
- Include the end of the damage window: Darktide's sweep treats the step where the window just ended as a final frame and forces window t to 1.
- Hit registration: one connect per activation per target; when several hitboxes of one move overlap, the lowest hitbox id wins (Project M). Project M clanks ground attacks within 9% damage.
- Hitstop scope: freeze only participants, measure in 60 Hz frames, cap the freeze (Mytheria: sword 4, heavy 5, cap 12). In Godot, pause AnimationPlayer rather than setting speed 0, which refires method-track keys. Keep reading input during the freeze.
- Input buffers: consume at the earliest valid moment; attacks tolerated 6-8 frames, dodges 3-4; tune keyboard and gamepad separately. Street Fighter 6 allows 5 input frames (1 exact + 4 buffered) for links and reversals.
- Parries: Sekiro deflect is 12 frames by default and shrinks to 4 or 0 with repeated guard releases; the penalty clears after 30 frames or a successful deflect.
- AI architecture: in a measured boss comparison, gaps came from rules such as commitment and replanning, not brain type; a gap under 4 points was seed luck.
- Behavior tree semantics: NPBehave condition handover starts 91% of bites one tick late; memoryless sequencers restart sequences.
- RVO/ORCA: weights 0.1 settle slowly, 0.9 oscillate, and weights summing below 1.0 fail to resolve collisions; substep and ramp weights toward 0.5.
- Perception: typed stimuli with separate decay; shared decay made enemies forget a seen player in about 3 seconds. Do not register scenery as sight stimuli (700 sources, 30 AIs, 30k out-of-range queries).
- Telegraphs: distinct shapes per attack family; 450-700 ms minimum lethal windup for mobile; cut damage when the visual ends.
- Spring arm clipping: keep the arm origin inside the capsule and use Socket Offset for shoulder offsets; rotate the camera in the physics step.
- Camera interpolation: follow get_global_transform_interpolated(); do not interpolate a rig that already smooths every render frame.
- 2D camera: separate axes; move vertically only when grounded, with panic lines; dead zone about a third of the view.
- Moving platforms: check update order and gravity handling; Jolt jitter on descending platforms, Rapier dipping into vertical platforms, Roblox network-owner dependence.
- Ragdolls: disable collision between interpenetrating constrained bodies, avoid angular limits below about 5-15 degrees, enable projection, raise solver iterations to 10-20.

### Wave 5 challenge nodes (26)

Merged from the Wave 5 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Hitboxes turn on and off from animation events that can be skipped, so attacks sometimes deal no damage (`ch_hitbox_activation_frame_event_data`)
- **Symptom:** An attack sometimes swings through an enemy without damage, especially on slow devices, during animation blends or transitions, or when the clip is sped up.
- **Fix:** Store active windows as simulation-frame ranges on the move (start frame plus duration) and evaluate them every fixed simulation step; treat animation events and notifies as authoring hints only, and never gate damage on a callback that the animation system may skip.
- **Concrete settings & micro-insights:**
  - Anime Fighter Template (Unreal) actions last a fixed number of simulation frames at 60 per second; a frame event has a 0-based StartFrame and a Duration and is executed by the simulation on every frame of [StartFrame, StartFrame + Duration). Events are deterministic data inside the rollback simulation, so a re-simulated move gives the same result.
  - AFT example: Quinn's heavy punch is 28 frames long, its hitbox event covers frames 11 to 15 on the ruler (StartFrame 10, Duration 5), and the swing cue sits on frame 10, one frame before the hitbox.
  - AFT limits per frame, fixed for rollback: at most 8 hitboxes and 6 hurtboxes per entity, 8 hit definitions per action, 12 explicit cancel targets per window and 4 chained Go To events.
  - Unity practitioner report (Bugnet, secondary): animation events fire only from the clip with the highest blend weight in a Blend Tree, and can be skipped when the Animator jumps past the event frame during transitions or when a low frame rate advances more than one frame of animation in one update. The suggested replacement polls state normalizedTime and fires when it crosses a threshold.
  - Aseprite Hitbox Editor notes: active frames are usually only about 1-4 frames even when the whole move takes about 30 frames, so a single skipped activation callback can remove the entire hit window.
  - Unity fighting-game writeup (ivxn.dev): drive hitbox state from a frame counter in FixedUpdate (example startupFrames 4, activeFrames 3, recoveryFrames 8) rather than from whether the animation is playing, so '4 frames startup' means the same duration on every machine.
- **Trade-off:** Frame-range data is reproducible and rollback-safe but needs a timeline or table per move; animation events are convenient for artists but are presentation callbacks.
- **Sources:** [1](https://somndus-studio.com/docs/aft/fighters/actions-and-frame-events/) [2](https://bugnet.io/blog/fix-unity-animation-event-not-firing-in-blend-tree) [3](https://raw.githubusercontent.com/kaiiboraka/Aseprite_Hitbox_Editor/master/HowHitboxesWork.md) [4](https://ivxn.dev/en/blog/hitbox-hurtbox-fighting-games)
- **Linked challenges:** `pairs_with` `ch_attack_phase_frame_data`: Frame-indexed windows make frame data reproducible.; `pairs_with` `ch_hitbox_hurtbox_separation`: Active frames decide when the separated hitbox exists.; `pairs_with` `ch_rollback_determinism`: Frame events must re-simulate identically after rollback.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.62.

### Fighter hurtboxes, pushboxes and stun values are guessed per move instead of coming from stance defaults and attack levels (`ch_fighting_default_boxes_and_attack_levels`)
- **Symptom:** Every move carries its own hurtbox and stun numbers, crouching or airborne fighters keep standing hurtboxes, and light and heavy attacks feel interchangeable.
- **Fix:** Give each fighter default hurtbox and pushbox per stance, override them only with per-frame box events, and derive hitstun, blockstun, hitstop and reaction from an attack-level table unless a hit explicitly overrides it.
- **Concrete settings & micro-insights:**
  - AFT default boxes (center X / center Y / width / height, cm, origin at the feet): stand hurtbox 0/90/60/180 and pushbox 0/80/50/160; crouch hurtbox 0/55/70/110 and pushbox 0/50/55/100; air hurtbox 0/80/60/120 and pushbox 0/80/45/110.
  - AFT: when an action frame defines no hurtbox, the fighter default hurtbox of the current stance is used; a pushbox event can override or disable the body box for cross-ups or dashing through the opponent.
  - AFT attack levels 0-5 (Guilty Gear-like defaults), hitstun / crouch hitstun / blockstun / hitstop in frames: 0: 10/11/9/11; 1: 12/13/11/12; 2: 14/15/13/13; 3: 17/18/16/14; 4: 19/20/18/15; 5: 22/23/20/16. Crouch hitstun is one frame longer than stand hitstun at every level.
  - AFT hit defaults: Damage 300, ProrationPercent 90, MinimumDamagePercent 10, PushbackHit 9 and PushbackBlock 11 cm per frame (decaying), counter hit ExtraHitStun 4, ExtraHitStop 4, DamagePercent 110, MeterGainOnHit 30, MeterGainOnBlock 15.
  - AFT combo rules: each hit multiplies later damage by its ProrationPercent down to MinimumProrationPercent (20 by default); combo stun decay reduces hitstun as the combo lasts longer, as an anti-infinite.
  - AFT debug colors: hurtbox cyan (white when strike invulnerable), hitbox red, pushbox yellow, throw box magenta.
- **Trade-off:** Shared defaults keep a roster consistent and cheap to tune, but signature moves still need explicit overrides.
- **Sources:** [1](https://somndus-studio.com/docs/aft/fighters/hits-and-boxes/) [2](https://somndus-studio.com/docs/aft/fighters/actions-and-frame-events/)
- **Linked challenges:** `pairs_with` `ch_hitbox_hurtbox_separation`: Stance defaults size the hurtbox separately from the body.; `pairs_with` `ch_extended_hurtboxes_disjoint`: Per-frame hurtbox events extend hurtboxes with limbs.; `pairs_with` `ch_attack_phase_frame_data`: Attack levels set stun that decides frame advantage.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### A swept melee or projectile check misses a target the hitbox already overlaps at the start of the sweep (`ch_godot_shape_cast_initial_overlap_ignored`)
- **Symptom:** A swing or shot that starts inside or touching an enemy reports no hit, while the same attack hits when it starts just outside.
- **Fix:** Pair every motion cast with a static overlap query at the sweep start: Godot cast_motion ignores shapes the query shape already touches, so run collide_shape or intersect_shape at the previous pose and merge those results into the hit list.
- **Concrete settings & micro-insights:**
  - Godot PhysicsDirectSpaceState3D docs: cast_motion checks how far a Shape3D can move without colliding and returns safe and unsafe proportions; any shapes the query shape is already colliding with, for example inside of, are ignored, and collide_shape is the method to find them.
  - Godot collide_shape and intersect_shape notes say they do not take the query's motion property into account, so they only see the start pose.
  - Godot ShapeCast3D docs: an immediate overlap can be done with target_position set to Vector3(0, 0, 0) and force_shapecast_update in the same physics frame, which overcomes Area3D not having collision information immediately.
  - Godot ShapeCast3D margin: a larger margin helps detect collisions more consistently, at the cost of precision.
  - Godot ShapeCast3D returns separate safe and unsafe fractions because shape casting is calculated in discrete steps, so the precise contact can lie between two calculated positions.
- **Trade-off:** Adding the start overlap catches point-blank hits but can re-hit targets the swing began inside; the per-swing hit set still has to deduplicate them.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/PhysicsDirectSpaceState3D.xml) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/ShapeCast3D.xml)
- **Linked challenges:** `pairs_with` `ch_melee_swept_hit_detection`: Sweeps cover the motion; the start overlap covers targets already touched.; `pairs_with` `ch_multi_hit_registration_priority`: Merged start-overlap hits must still be deduplicated per swing.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.74.

### Weapon traces miss thin targets or leave gaps along the blade, or server-side traces cost too much (`ch_melee_trace_between_sockets_and_frames`)
- **Symptom:** A sword swing registers only near the sockets, misses enemies between the blade base and tip, or hit detection becomes expensive when run on the server.
- **Fix:** Trace from each socket's previous-frame position to its current position, add traces between neighbouring sockets along the blade when gaps appear, and keep expensive shapecast hitboxes on the attacking client with server validation.
- **Concrete settings & micro-insights:**
  - Unreal Melee Trace plugin (rlewicki, license file not found): sphere traces of a pre-defined radius run between the previous-frame and current-frame skeletal mesh socket locations; the mesh can be the character mesh or an attached weapon mesh, and traces can be set up in animation assets.
  - Roblox ShapecastHitbox (x-up, license file not found) uses WorldRoot:Shapecast; its README says it was made for the author's game and does not recommend server-side use because it can be taxing. Example settings: ReturnType 'Model', Time 1, OnlyEntities true (needs a Workspace folder named Entities), HitOnce true.
  - ShapecastHitbox example sends the hit model to the server with a RemoteEvent from the client, so the server still has to validate reach, timing and target.
  - ClientCast (MIT) sweeps rays, spheres or shapes from each damage point's last-frame position to the current one and is designed to run on the swinging player's client.
- **Trade-off:** More traces along the blade close gaps but multiply query cost; client-side traces are cheap and responsive but need server checks.
- **Sources:** [1](https://raw.githubusercontent.com/rlewicki/MeleeTrace/master/README.md) [2](https://raw.githubusercontent.com/x-up/ShapecastHitbox/main/README.md) [3](https://raw.githubusercontent.com/Pyseph/ClientCast/main/README.md)
- **Linked challenges:** `pairs_with` `ch_melee_swept_hit_detection`: Socket-to-socket traces are one swept-hit implementation.; `pairs_with` `ch_client_reported_hit_validation`: Client traces need server validation.; `trades_off_against` `ch_roblox_melee_hit_server_validation`: Client traces trade authority for responsiveness.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.5.

### A multi-hit move connects too often or only once, or several hitboxes of one move each deal damage (`ch_multi_hit_moves_interval_and_shared_hit_index`)
- **Symptom:** A flurry hits every frame, a designed three-hit move lands only once, or two hitboxes on the same attack both damage one target.
- **Fix:** Give each attack a hit identity shared by all its boxes, record targets hit per identity, and for intentional multi-hits set a hit count and a minimum interval in simulation frames instead of relying on overlap events.
- **Concrete settings & micro-insights:**
  - AFT: several boxes that share a HitIndex share one hit definition and connect once per target, or HitCount times for a multi-hit.
  - AFT multi-hit fields: HitCount (connections on the same target during one action, default 1) and MultiHitInterval (frames between two connections, default 4 frames at the 60 Hz simulation, about 67 ms).
  - Makko hitbox guide: overlap events can fire again if a shape is disabled and re-enabled, or if the target leaves and re-enters the area; keep a small list of targets already hit per attack and clear it when the attack starts.
  - DevForum thread title 'The hitbox causes player to take damage multiple times' describes a Roblox hitbox damaging a player once for each limb touched (thread body not read; used only as a symptom report). Grouping hits by character model rather than part avoids per-limb repeats.
- **Trade-off:** A fixed interval makes multi-hits readable and tunable, but very short intervals approach per-frame damage and need the same dedupe care.
- **Sources:** [1](https://somndus-studio.com/docs/aft/fighters/hits-and-boxes/) [2](https://blog.makko.ai/hitbox-vs-hurtbox/)
- **Linked challenges:** `pairs_with` `ch_multi_hit_registration_priority`: Shared hit identity and per-swing hit sets are the base rule.; `pairs_with` `ch_hitbox_activation_frame_event_data`: Intervals are counted in the same simulation frames as active windows.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Knocked-down or recently thrown players are hit again immediately, or throws beat every knockdown (`ch_post_hit_protection_wakeup_throw`)
- **Symptom:** A downed fighter is hit again the moment they stand, a thrown player is grabbed again instantly, or knockdown pressure feels endless or toothless.
- **Fix:** Model protection as explicit states with frame counts: invulnerable hurtbox modes while down and on wakeup, throw protection after hit or block stun, and opt-in OTG hits for moves designed to hit grounded targets.
- **Concrete settings & micro-insights:**
  - AFT Invulnerable event flags: bStrike, bThrow, bProjectile, or ArmorHits > 0 for super armor that absorbs that many hits. Example: Quinn's backdash is strike and throw invulnerable on frames 1 to 7.
  - AFT knockdown: the fighter lies KnockdownFrames frames, then wakes up with WakeUpInvulnerableFrames of invulnerability; a State Flags Knockdown marks a fighter as only hittable by OTG hits (bHitsOTG, default off).
  - AFT throws: throws cannot connect during ThrowProtectionFrames after a hit or block stun; a throw breaks if both players throw within ThrowTechFrames; grabs generally cannot be used on an opponent in hitstun or blockstun.
  - Aseprite Hitbox Editor notes: hurtboxes have mode states Vulnerable (default), Blocking and Invincible; during a throw animation both characters are invincible to other hitboxes.
  - AFT debug view draws a strike-invulnerable hurtbox in white, which helps check that wakeup protection is actually active.
- **Trade-off:** Longer protection reduces vortex pressure but can make knockdowns too safe; OTG exceptions let designers keep pressure deliberately.
- **Sources:** [1](https://somndus-studio.com/docs/aft/fighters/hits-and-boxes/) [2](https://somndus-studio.com/docs/aft/fighters/actions-and-frame-events/) [3](https://raw.githubusercontent.com/kaiiboraka/Aseprite_Hitbox_Editor/master/HowHitboxesWork.md)
- **Linked challenges:** `pairs_with` `ch_parry_iframe_windows`: Invulnerable hurtbox modes also implement dodge and parry windows.; `pairs_with` `ch_multi_hit_registration_priority`: Protection windows complement per-swing hit lists.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.66.

### Roblox melee hits reported by the client are accepted without checking reach, timing, duplicates or line of sight (`ch_roblox_melee_hit_server_validation`)
- **Symptom:** Exploiters land hits from far away or too often, or laggy players have valid hits rejected because the server compares against stale positions.
- **Fix:** Resolve or re-check hits on the server: measure distance from server-side positions with latency tolerance, reject stale or future client timestamps, reject repeated attack ids and rapid repeat hits on the same target, check team and alive state, and optionally test line of sight against static occluders.
- **Concrete settings & micro-insights:**
  - Hitbox Plus (MIT, William North) default validators: maxLatencySeconds 0.2 (rejects requests whose serverTime - clientTime exceeds it), maxDistance math.huge unless set (README example uses 14 studs), duplicateWindowSeconds 0 and targetCooldownSeconds 0 (both off by default), lineOfSight off by default; snapshot history retentionSeconds 0.25 in the README example.
  - Hitbox Plus duplicate check stores seen attackId values and rejects a repeat inside duplicateWindowSeconds; the target cooldown key is attackerId::targetId, so it limits repeat hits per attacker-target pair.
  - Hitbox Plus line of sight tests snapshot.occluders as spheres against the attacker-to-target segment.
  - Hitbox Plus measures distance from request.attackerPosition. If that field is copied from the client, an exploiter controls it; the server should substitute its own attacker position or check the reported one against it.
  - Roblox security docs: the client should send shot origin and hit position, not who to damage; the server checks the origin is near its view of the character with extra tolerance for latency, and obstruction checks should test only static geometry to avoid rejecting valid hits because of latency.
  - Roblox security tactics: clients can fire RemoteEvents at any frequency with arbitrary arguments, and can trigger Touched events at any range, so cooldowns and reach must be enforced on the server.
- **Trade-off:** Tighter tolerances stop reach hacks but reject legitimate hits from high-ping or fast-moving players; snapshot rewind helps but costs memory.
- **Sources:** [1](https://raw.githubusercontent.com/nsawill1405/Hitbox-Plus/main/src/Server/Validators.luau) [2](https://raw.githubusercontent.com/nsawill1405/Hitbox-Plus/main/README.md) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/client-server-boundary.md) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/security-tactics.md)
- **Linked challenges:** `pairs_with` `ch_client_reported_hit_validation`: Adds concrete validator defaults and duplicate/cooldown checks.; `pairs_with` `ch_lag_compensation_rewind`: Snapshot history lets the server judge hits at the client's time.; `pairs_with` `ch_server_authoritative_validation`: Server is the source of truth for hits.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.58.

### Items duplicate when a trader leaves, hops servers or the save fails around a trade (`ch_trade_leave_before_save_duplication`)
- **Symptom:** After a trade, one player rejoins with the item they gave away while the other keeps it, or items duplicate across server hops.
- **Fix:** Validate all data before any trade write, commit both sides as one transaction that either fully applies or fully reverts, use session locking so one server owns each profile, and handle a leaving player by cancelling or completing the trade deterministically.
- **Concrete settings & micro-insights:**
  - Roblox security docs trading exploit example: a player initiates a trade, sends their item to another player, then immediately leaves; if the trade completes but their DataStore save fails due to invalid data, they rejoin with their original items while the other player keeps the traded items.
  - Roblox prevention listed there: validate all data before any trade operations, use transaction-like patterns where all players' data is validated before committing any changes, and revert all changes if any part fails.
  - DevForum thread 2688896 (archived copy): use session locking so only one server loads a player's data at a time; a remaining failure is giving the item succeeding while removing it fails, so both adjustments must succeed; save transactions and their data so that when a player joins the record can fix their data, and kick the player if that fails because they hold an invalid item.
  - DevForum thread 3174956 (archived copy): most dupes rely on rejoining before the trade saves; suggestions were a suspend state for items in a trade, cancelling and returning items if a player disconnects, and locking the inventory during the trade so no other trade, item use or leave-triggered action interferes. One reply worried a global UUID-to-owner key would hit the DataStore size limit.
  - Roblox DataStore limits: 4,194,304 bytes per key, so a single global index of every item UUID is a scaling risk; per-item rows or sharded indexes avoid one giant key.
- **Trade-off:** Transactional commits and locks add latency and storage writes to every trade, but partial trades are the main dupe source.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/client-server-boundary.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/error-codes-and-limits.md)
- **Linked challenges:** `pairs_with` `ch_roblox_session_lock_shutdown`: Session-lock races across hops are the same duplication family.; `pairs_with` `ch_roblox_cross_server_trade_transaction`: Durable multi-profile transactions close the partial-commit gap.; `pairs_with` `ch_server_authoritative_validation`: Trade state must be server-owned.; `pairs_with` `ch_trade_disconnect_partial_transaction`: Same mid-trade disconnect duplication, written from the QA test-route side (D14).
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Cancelling a trade restores an old inventory copy and wipes or duplicates changes made during the trade (`ch_trade_snapshot_restore_and_parallel_actions`)
- **Symptom:** A player opens a trade, changes their inventory through another feature (packing items, using, dropping, NPC shop), then cancels, and ends up with both the old and the new items.
- **Fix:** Do not implement trade cancel as restoring a saved inventory snapshot; reserve offered items in place, block other inventory mutations while a trade or NPC transaction is open with a per-player state machine, and move items only at commit.
- **Concrete settings & micro-insights:**
  - OpenMU author postmortem on MU Online dupes: cancelling a trade reset the whole inventory to its previous state; hackers opened a trade, sent a packet to pack jewels at the Lahap NPC, then cancelled, keeping both packed and unpacked jewels. Fixes: allow NPC functions only while that NPC is open, prevent NPC dialogs and trades at the same time, and implement the cancel reset correctly.
  - Diablo 2 exploit walkthrough (Luffles gist): trades act on a duplicate of the inventory so cancelling returns it exactly as it began; overlapping an NPC transaction with a player trade and closing one abnormally left the duplicate trade buffer behind, which could then be dropped.
  - OpenMU stores items in their own table with a GUID primary key so one item id can belong to only one account, and uses a thread-safe per-player state machine that only allows opening an NPC dialog when no trade is open and the player is in the world.
  - Trade System Guide (GeekChamp): lock item instances or mark them reserved for trade when added to the offer, verify lock ownership during commit, release locks on cancel, expire or rollback, and reject ITEM_ALREADY_RESERVED.
- **Trade-off:** Snapshot restore makes cancel trivial to code but creates a second copy of state; reservations need lock cleanup on every exit path.
- **Sources:** [1](https://munique.net/item-duplication-exploits/) [2](https://gist.github.com/Luffles/0918e5fb975d1d4fa6394761cc664c64) [3](https://geekchamp.com/trade-system-guide-2/)
- **Linked challenges:** `pairs_with` `ch_trade_leave_before_save_duplication`: Both are trade-state duplication paths.; `pairs_with` `ch_trade_offer_change_resets_confirmation`: Reserved offers also underpin confirmation rules.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.8.

### Logging in twice or holding an old server connection during a server change rolls an account back after items moved (`ch_double_login_and_server_transfer_rollback_dupe`)
- **Symptom:** Items traded away reappear on the sender after a reconnect, map change or server transfer, because an older copy of the account was saved last.
- **Fix:** Allow one live session per account with a thread-safe login check, save and release the old session before handing out a transfer token or loading elsewhere, and use optimistic or pessimistic version checks so an older session cannot overwrite a newer save.
- **Concrete settings & micro-insights:**
  - OpenMU postmortem: in a very early MU Online version an account could log in twice if done synchronously enough; the account could trade the same item to two characters, or trade to one and disconnect the trading session first.
  - OpenMU postmortem server-change dupe: the server saves after a connection closes; keeping the first connection open while the client connected to the next map server, trading, leaving, then closing the first connection let the old data overwrite the newer save, so traded items existed on both accounts.
  - Listed fixes: send the transfer token only after the first server saved, close the first connection right after sending the token, or use optimistic or pessimistic locks; OpenMU sets an account offline only after saving its data.
  - OpenMU notes periodic database scans for duplicate serials should not run while servers are live, because one side of a transfer may be saved before the other, causing false positives; dupers used the delay to wash items through NPC sales or packing, which assigns new ids.
- **Trade-off:** Strict single-session enforcement can kick legitimate reconnects during slow saves; version checks let the newer save win without kicking.
- **Sources:** [1](https://munique.net/item-duplication-exploits/)
- **Linked challenges:** `pairs_with` `ch_roblox_session_lock_shutdown`: Same stale-session overwrite race on Roblox server hops.; `pairs_with` `ch_trade_leave_before_save_duplication`: Rollback after a trade duplicates the traded item.; `pairs_with` `ch_reconnect_session_lock_stale_load`: Session locking and stale loads on fast reconnects or server transfers (D14).
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.72.

### Trade or offer amounts of NaN or infinity slip past type and range checks (`ch_roblox_trade_nan_and_invalid_arguments`)
- **Symptom:** An exploiter creates a trade offer or transfer with an amount they do not own, and the bad number spreads into other calculations or saves.
- **Fix:** Reject non-finite numbers with math.isfinite before any comparison, check types, integer-ness and ranges, and validate table keys and strings from clients before they reach trade or DataStore code.
- **Concrete settings & micro-insights:**
  - Roblox security docs: typeof(NaN) is 'number', and both (NaN < 0) and (NaN > 1000000) are false, so a range check does nothing; (NaN > player.Gold.Value) is also false, so the inventory check is bypassed and a fraudulent trade offer with NaN gold is created.
  - Roblox docs fix: if not math.isfinite(offeredGold) then return false.
  - Roblox docs DataStore notes: instance values cannot be serialized, table indices cannot be NaN or nil, strings must be valid UTF-8 (utf8.len returns nil on invalid input), and clients can add limitless arbitrary keys unless capped.
  - Accord transfer helper asserts amount > 0 and amount < math.huge and amount % 1 == 0, and that sender and recipient keys differ.
- **Trade-off:** Extra validation adds a few lines per remote but removes a whole class of silent bypasses.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/client-server-boundary.md) [2](https://raw.githubusercontent.com/frrazer/accord/main/docs/guides/trades.md)
- **Linked challenges:** `pairs_with` `ch_trade_leave_before_save_duplication`: Invalid data can also make the trade save fail.; `pairs_with` `ch_server_authoritative_validation`: Remote arguments are untrusted.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.55.

### A trade between players on different servers commits on one profile but not the other after a crash or lost reply (`ch_roblox_cross_server_trade_transaction`)
- **Symptom:** One player ends up with both items or neither after a server crash, or a retry after a timeout applies the transfer twice.
- **Fix:** Use a durable multi-profile transaction with a saved unique intent id: record the decision once, look the id up after any error instead of retrying blindly, and never treat an expired id as permission to issue a second transfer.
- **Concrete settings & micro-insights:**
  - Accord (MIT, beta) trades guide: assign a unique ID to the authorized intent and save it before submitting; reuse it only for that exact intent, because Accord cannot compare callbacks or detect a changed amount on replay.
  - Accord decision steps: read profiles and run the pure callback on copies; reserve each participant after checking expected version and session; record a durable commit or abort; apply to each profile, which can finish at different times.
  - Accord lost reply: a thrown error can follow a successful write; look up the original ID with StatusAsync. Committed means done; Aborted means nothing changed; Preparing means retry recovery with the same ID; nil means no decision found, so check expiry.
  - Accord callback rules: change only draft tables and return a boolean; do not yield, fire remotes, grant items outside the drafts or make another DataStore request inside the callback.
  - Accord profiles guide: a trade flushes pending local edits before proposing; if a trade changes a profile while a save waits, OnSave edits are discarded and re-run, so they must be safe to repeat; copying a whole inventory back after a Conflict can reverse a completed trade.
  - Accord measured two-server trade times (75 s runs, committed trades only): standard median 2.40 s, 95th percentile 2.80 s (30 commits); MemoryStore handoff 2.45 s / 3.15 s (26); parallel 1.90 s / 3.72 s (27). Crash tests preserved every balance and all 18 unique items exactly once.
- **Trade-off:** Durable transactions cost seconds per cross-server trade and need reconciliation records, but they remove partial commits.
- **Sources:** [1](https://raw.githubusercontent.com/frrazer/accord/main/docs/guides/trades.md) [2](https://raw.githubusercontent.com/frrazer/accord/main/docs/guides/profiles.md) [3](https://raw.githubusercontent.com/frrazer/accord/main/docs/operations/testing.md) [4](https://raw.githubusercontent.com/frrazer/accord/main/LICENSE)
- **Linked challenges:** `pairs_with` `ch_trade_leave_before_save_duplication`: Transactions make both sides of a trade atomic.; `pairs_with` `ch_roblox_session_lock_shutdown`: Session tokens stop stale owners from proposing trades.; `pairs_with` `ch_roblox_datastore_ordered_retries`: Lost replies must be resolved by lookup, not blind retry.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.78.

### A trade partner swaps or removes an offered item after the other player accepted (`ch_trade_offer_change_resets_confirmation`)
- **Symptom:** A player accepts a trade, the other side changes the offer at the last moment, and the trade completes with different items than the one accepted.
- **Fix:** Bind each confirmation to the exact offer snapshot or version on the server; any add, remove or quantity change clears confirmations, the final commit checks both confirmations refer to the current snapshot, and optionally add a short review countdown before executing.
- **Concrete settings & micro-insights:**
  - Trade System Guide (GeekChamp): if offered items change after confirming, auto-unconfirm the other player (or both); most games do this to avoid surprise swaps. Show a final preview generated from the server snapshot.
  - Same guide states: BothConfirmed means both players confirmed the current offer snapshot; commit only when both confirmed the current snapshot, locks are still valid, and items still exist with matching quantities.
  - Accord confirmation step: PrepareAsync reserves terms while players confirm; on Prepared display the exact reserved terms and check both confirmations against this offer; CommitAsync commits; any changed offer gets a fresh ID. The decision window starts at proposal creation and defaults to 20 seconds including service delays; a manual trade never authorizes itself.
  - Roblox support: deals made outside official features cannot be enforced, so in-game trades should keep every exchanged item visible in the final confirmation.
- **Trade-off:** Resetting confirmations adds clicks for honest traders but removes the last-second swap scam.
- **Sources:** [1](https://geekchamp.com/trade-system-guide-2/) [2](https://raw.githubusercontent.com/frrazer/accord/main/docs/guides/trades.md)
- **Linked challenges:** `pairs_with` `ch_trade_snapshot_restore_and_parallel_actions`: Offer snapshots and reservations work together.; `pairs_with` `ch_roblox_cross_server_trade_transaction`: Reserved terms give confirmations a durable reference.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.7.

### Simultaneous confirms, retried commit requests or a disconnect mid-trade commit twice or leave trades stuck (`ch_trade_commit_idempotency_and_disconnect`)
- **Symptom:** Both players confirm at nearly the same time and items move twice, a client retry repeats a commit, or a trade hangs after one player drops.
- **Fix:** Model the trade as a server state machine, commit once with a conditional update on committedAt or a unique constraint, require an idempotency key per confirm, re-validate ownership and locks at commit, and define disconnect behaviour (commit if both confirmed and locks valid, or expire after a grace period).
- **Concrete settings & micro-insights:**
  - Trade System Guide states: Created, Offered, BothConfirmed, Committing, Committed, Cancelled, Expired.
  - Same guide: the server must ensure only the first commit succeeds when both confirm nearly simultaneously, using a conditional update on committedAt or a unique constraint; use tradeId plus an action requestId so duplicate commit calls return the previously computed outcome.
  - Disconnect guidance there: if a client drops after confirming, the server can still commit if the other side is confirmed and locks remain valid; or switch confirmed states to a grace period and expire after N seconds, with 30-120 seconds given as a common choice.
  - If inventory changes outside the trade (item used, listed, crafted), re-validate at confirm or commit and cancel with an error such as OFFER_INVALIDATED; audit logs should persist trade attempts with before/after inventory deltas.
  - Roblox player data and purchasing docs: a player can disconnect from one server and connect to another before the first server finishes saving, which can load out-of-date data; this is a common source of item duplication exploits in games that allow trading, and session locking addresses it. If a player leaves before a trade finishes, detect this and revert or complete the trade.
- **Trade-off:** Committing after a disconnect avoids stuck trades but can surprise a player who dropped intending to cancel; a grace period is safer but slower.
- **Sources:** [1](https://geekchamp.com/trade-system-guide-2/) [2](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing)
- **Linked challenges:** `pairs_with` `ch_trade_offer_change_resets_confirmation`: Commit checks confirmations against the current snapshot.; `pairs_with` `ch_roblox_cross_server_trade_transaction`: Idempotent ids also protect durable cross-server commits.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.62.

### Godot NavigationAgent skips path points and leaves the mesh, or overshoots waypoints and backtracks or loops (`ch_godot_navagent_desired_distance_overshoot`)
- **Symptom:** An agent cuts across corners off the navmesh, walks back to a waypoint behind it, or stands trembling near a waypoint without advancing.
- **Fix:** Size path_desired_distance and target_desired_distance to the distance the agent moves per physics tick (speed divided by tick rate), keep them large enough that a fast agent cannot step over the acceptance radius, and small enough that waypoints are not skipped across corners.
- **Concrete settings & micro-insights:**
  - NavigationAgent3D class docs: path_desired_distance default 1.0 m; too high and the agent skips points on the path, which can lead to it leaving the navigation mesh; too low and it gets stuck in a repath loop because it constantly overshoots the distance to the next point on each physics frame update.
  - Same docs: target_desired_distance default 1.0 m; if too low, the agent is stuck in a repath loop because it constantly overshoots the distance to the target on each physics frame update.
  - Godot navigation agents tutorial: if an agent moves very fast it might overshoot the path_desired_distance check without ever advancing the path index, then backtrack to the path point behind it; increase the desired distances for the agent speed and update rate.
  - Vav Labs diagnosis (Godot 4.7.1, NavigationAgent2D): distance per physics frame is speed divided by tick rate and must stay under path_desired_distance; the repath-loop fingerprint is a frozen path index with path_changed firing repeatedly while the body stands in place. 2D default path_desired_distance is 20 px.
  - Godot source (master): a waypoint counts as reached when origin.distance_to(waypoint) < path_desired_distance, and the agent advances to the farthest possible waypoint in a loop, so a large radius can skip several close waypoints at once.
- **Trade-off:** Larger acceptance radii make fast agents reliable but round corners more loosely; smaller radii follow paths tightly but fail at speed.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/NavigationAgent3D.xml) [2](https://raw.githubusercontent.com/godotengine/godot/master/scene/3d/navigation/navigation_agent_3d.cpp) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/navigation/navigation_using_navigationagents.rst) [4](https://vav-labs.com/blog/why-navigationagent-gets-stuck-in-godot/)
- **Linked challenges:** `pairs_with` `ch_navmesh_chunk_maps_corner_cutting`: Corner cutting also comes from steering leaving the mesh.; `pairs_with` `ch_godot_navagent_corner_cutting_stuck`: Skipped waypoints are one cause of corner stuck agents.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.64.

### Godot agents stop and report finished without reaching the target, or gameplay waits forever for target_reached (`ch_godot_navagent_finished_vs_reached_unreachable`)
- **Symptom:** An enemy stops short of its goal, is_navigation_finished becomes true while is_target_reached stays false, or code waiting on target_reached never continues when the target is off the mesh.
- **Fix:** Treat navigation_finished and target_reached as different events: finished means the path ended, reached means the agent came within target_desired_distance of the target. Check is_target_reachable, and clamp unreachable targets to the map with map_get_closest_point or handle 'could not reach' in gameplay.
- **Concrete settings & micro-insights:**
  - NavigationAgent3D docs: is_navigation_finished is true when navigation has finished; if the target is reachable, navigation ends when the target is reached; if unreachable, navigation ends when the last waypoint of the path is reached.
  - Docs: target_reached is emitted only once per loaded path and just before navigation_finished when the target is reachable; it may not always be possible to reach the target but it should always be possible to reach the final position.
  - Godot source (master): after advancing waypoints, if last_waypoint_reached and the target is not reachable, the agent transitions to navigation_finished; target reached requires origin.distance_to(target_position) < target_desired_distance.
  - Vav Labs fingerprint: finished=true, target_reached=false, target_reachable=false means the target is unreachable and the agent correctly stopped at the closest reachable point.
  - Godot forum thread 75946 (4.2.2): a user observed is_target_reached using target_desired_distance and is_navigation_finished using path_desired_distance, then noted they had read the master branch rather than 4.2.2-stable, so behaviour differs between versions.
- **Trade-off:** Waiting on finished handles unreachable goals but can hide a target that was never reached; waiting on reached is precise but can hang.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/NavigationAgent3D.xml) [2](https://raw.githubusercontent.com/godotengine/godot/master/scene/3d/navigation/navigation_agent_3d.cpp) [3](https://vav-labs.com/blog/why-navigationagent-gets-stuck-in-godot/) [4](https://forum.godotengine.org/t/why-does-navigationagent3d-is-navigation-finished-and-is-target-reached-behave-differently/75946.json)
- **Linked challenges:** `pairs_with` `ch_godot_navagent_desired_distance_overshoot`: Target distance thresholds decide when reached fires.; `pairs_with` `ch_godot_navagent_height_offset_reachable`: Reachability depends on the final path position.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### Godot NavigationAgent3D with a path_height_offset never counts the target as reachable or finishes in the wrong place (`ch_godot_navagent_height_offset_reachable`)
- **Symptom:** An agent whose body origin sits above or below the navmesh surface stops early or never reports the target reached, even though it stands near the goal.
- **Fix:** Remember that path positions are offset by path_height_offset before distance checks; keep the offset consistent with where the agent parent origin is relative to the baked mesh, and compare reachability using the agent's own final position rather than raw mesh coordinates.
- **Concrete settings & micro-insights:**
  - NavigationAgent3D docs: path_height_offset (default 0.0) is subtracted from the y-axis value of any vector path position for this NavigationAgent and does not change the navigation mesh or pathfinding query result.
  - Godot source (master): _get_final_position returns the last path point minus (0, path_height_offset, 0), and _is_target_reachable returns target_desired_distance >= final position distance to target_position.
  - Godot source (master): waypoint distance subtracts path_height_offset from the waypoint before comparing with path_desired_distance, and the off-path check subtracts it from both segment ends before measuring distance against path_max_distance.
  - Search excerpts of Godot issue #108261 and PR #82561 describe agents finishing early or never reaching targets when path_height_offset interacted with is_target_reachable (thread bodies not read; the source above shows current master applies the offset to the final position).
- **Trade-off:** Offsetting path points lets agents whose origin is not on the floor follow paths, but a wrong offset shifts every distance check vertically.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/NavigationAgent3D.xml) [2](https://raw.githubusercontent.com/godotengine/godot/master/scene/3d/navigation/navigation_agent_3d.cpp)
- **Linked challenges:** `pairs_with` `ch_godot_navagent_finished_vs_reached_unreachable`: Reachability decides whether finishing at the last waypoint is correct.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### Godot NavigationAgent cuts corners off the navmesh and grinds against walls or falls off platforms (`ch_godot_navagent_corner_cutting_stuck`)
- **Symptom:** An agent walks outside the navigation mesh while turning around corners or avoiding others, then gets stuck on a static collider corner.
- **Fix:** Bake the navmesh with an agent_radius at least as large as the body's collision radius, keep path_desired_distance from skipping corner waypoints, and remember the agent's radius property only sizes avoidance, not path clearance.
- **Concrete settings & micro-insights:**
  - Godot issue #60354 (3.5 beta4, archived): the NavigationAgent takes shortcuts and travels outside the navigation mesh around corners and round objects, and when avoiding dynamic obstacles; reducing target_desired_distance mitigated it, but around 0.2 the agent got stuck and returned its current position as next_location. The enemy radius was 0.5 while the mesh was baked with 0.9.
  - Godot issue #88237 (4.2.1, archived): get_next_path_position allows agents to path outside the navigation mesh, getting stuck on corners of static colliders or falling off platforms, regardless of agent radius, desired distance and other parameters.
  - NavigationAgent3D docs: radius (default 0.5) is the body of the avoidance agent and does not affect normal pathfinding; to change pathfinding radius bake NavigationMesh resources with a different agent_radius and use different navigation maps for each actor size.
  - Vav Labs: a bake-radius mismatch shows as the debug path hugging a corner, the body stopped there, and velocity still nonzero as the agent keeps pushing.
  - Godot forum 'Enemy navigation issues' (4.1): enemies walked straight toward the player through water and stuck on walls; a reply suggested lowering the desired distances and adjusting agent size in the navmesh and rebaking; the asker reported it worked after changing the pathfinding distance.
- **Trade-off:** Larger baked radii keep clearance but close narrow passages; tighter desired distances follow corners but can cause overshoot loops.
- **Sources:** [1](https://web.archive.org/web/2024/https://github.com/godotengine/godot/issues/60354) [2](https://web.archive.org/web/2025/https://github.com/godotengine/godot/issues/88237) [3](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/NavigationAgent3D.xml) [4](https://vav-labs.com/blog/why-navigationagent-gets-stuck-in-godot/) [5](https://forum.godotengine.org/t/enemy-navigation-issues/110518.json)
- **Linked challenges:** `pairs_with` `ch_navmesh_bake_parameters`: Baked agent_radius sets path clearance.; `pairs_with` `ch_godot_navagent_desired_distance_overshoot`: Large desired distances skip corner waypoints.; `pairs_with` `ch_navmesh_chunk_maps_corner_cutting`: Corner cutting across chunked meshes.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.85, novelty 0.55.

### Godot avoidance pushes agents off the navmesh or into obstacles, then repeated repaths make them jitter (`ch_godot_navagent_avoidance_pushes_off_path`)
- **Symptom:** Agents dodging each other drift sideways off the route, push into walls or obstacles, and periodically snap back as the path recalculates.
- **Fix:** Treat avoidance as velocity steering that knows nothing about the navmesh: add NavigationObstacle shapes for walls that must constrain avoidance, tune path_max_distance so a shove triggers a repath before the agent strays far, give priority agents higher avoidance_priority, and use obstacles baked into the mesh (Godot 4.3+) when they should block paths.
- **Concrete settings & micro-insights:**
  - Godot agents tutorial: avoidance exists in its own space and has no information from navigation meshes or physics collision; avoidance does not affect pathfinding.
  - NavigationAgent3D docs: path_max_distance default 5.0 m is the maximum distance allowed away from the ideal path, which can happen due to trying to avoid collisions; when exceeded, the ideal path is recalculated.
  - Godot source (master): the off-path check compares the origin to the closest point on the current path segment and reloads the path when the distance is >= path_max_distance.
  - Godot forum thread 61812 (4.2.2), maintainer: a NavigationObstacle3D is avoidance only in 4.2.2 and could not be baked into a navigation mesh until 4.3 beta; if a path point lies under an obstacle the agent cannot reach, it might get stuck on it.
  - Vav Labs: in a doorway crowd the loop push, deviate, snap-repath, push again can hold two agents indefinitely; mitigations are higher avoidance_priority, proportionate path_max_distance, and simplify_path for steering wobble in open fields.
  - NavigationAgent3D defaults: neighbor_distance 50.0 m, max_neighbors 10, time_horizon_agents 1.0 s, time_horizon_obstacles 0.0 s, max_speed 10.0 m/s, avoidance_priority 1.0.
- **Trade-off:** Avoidance keeps crowds apart cheaply but can violate the navmesh; baking obstacles changes paths but costs rebakes.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/navigation/navigation_using_navigationagents.rst) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/NavigationAgent3D.xml) [3](https://raw.githubusercontent.com/godotengine/godot/master/scene/3d/navigation/navigation_agent_3d.cpp) [4](https://forum.godotengine.org/t/how-to-update-the-navigation-map/61812.json) [5](https://vav-labs.com/blog/why-navigationagent-gets-stuck-in-godot/)
- **Linked challenges:** `pairs_with` `ch_local_avoidance_rvo_orca_deadlocks`: Doorway deadlocks come from the same avoidance limits.; `pairs_with` `ch_crowd_avoidance_sampling_defaults`: Avoidance tuning defaults.; `pairs_with` `ch_godot_navagent_map_change_repath`: Obstacles that should change routes need rebakes.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.6.

### Godot agents keep following old paths after the navmesh is rebaked, a link is toggled or an obstacle moves (`ch_godot_navagent_map_change_repath`)
- **Symptom:** A door opens or an obstacle moves, but agents still walk the old route or into the moved obstacle; moving a NavigationObstacle does nothing to paths.
- **Fix:** Change routes by changing the navigation mesh: rebake the region or update its mesh resource. Agents reload their path when the server reports the agent map changed, so after a rebake let the map synchronize before judging paths, and do not expect avoidance obstacles to alter pathfinding.
- **Concrete settings & micro-insights:**
  - Godot source (master): _update_navigation reloads the path if NavigationServer3D agent_is_map_changed is true, or if the current path is empty, or if the agent is at least path_max_distance from its current path segment; a reload resets navigation_finished and emits path_changed.
  - NavigationAgent3D docs: path_changed is emitted when the agent had to update the loaded path because the path was previously empty, because the navigation map has changed, or because the agent was pushed further from the current path segment than path_max_distance.
  - Godot forum thread 61812, maintainer: pathfinding is based entirely on the navigation mesh surface, so to change anything about the path, change the navigation mesh by rebaking with NavigationRegion3D.bake_navigation_mesh or the NavigationServer3D parse and bake functions.
  - Same thread: avoidance never changes the path and does not know a path or navigation mesh exists.
  - Godot agents tutorial: a path queried before navigation map synchronization, for example in _ready, might return empty; get_next_path_position then returns the parent's position and the agent considers the path end reached. Fix with a deferred call or by waiting for the map changed signal; sample code returns early while map_get_iteration_id is 0.
- **Trade-off:** Automatic repath on map change keeps agents current but frequent rebakes cause repeated repaths and jitter.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/scene/3d/navigation/navigation_agent_3d.cpp) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/NavigationAgent3D.xml) [3](https://forum.godotengine.org/t/how-to-update-the-navigation-map/61812.json) [4](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/navigation/navigation_using_navigationagents.rst)
- **Linked challenges:** `pairs_with` `ch_navmesh_bake_parameters`: Runtime rebake cost and source geometry parsing.; `pairs_with` `ch_godot_navagent_avoidance_pushes_off_path`: Avoidance obstacles do not change paths.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Godot agents jitter in place, dance between two positions, or freeze after signal callbacks (`ch_godot_navagent_update_contract_jitter`)
- **Symptom:** A standing agent trembles, an agent oscillates between two nearby points, faces backwards for a frame, or the game hitches or overflows the stack when a waypoint signal sets a new target.
- **Fix:** Call get_next_path_position once per physics frame and stop once is_navigation_finished is true; avoid repathing every frame; do not call path-updating methods directly inside agent signal callbacks, use the physics step or call_deferred.
- **Concrete settings & micro-insights:**
  - NavigationAgent3D docs: after setting target_position, get_next_path_position must be used once every physics frame to update the internal path logic; while navigation is finished, prefer to stop calling it to avoid jittering the standing agent.
  - Docs warning: several methods, such as get_next_path_position, can trigger a new path calculation; calling them in a callback to an agent's signal, such as waypoint_reached, can cause infinite recursion; call them in the physics step or defer with call_deferred or CONNECT_DEFERRED.
  - Tutorial: an agent stuck dancing between two positions is usually caused by very frequent path updates every frame, deliberate or accidental (for example path_max_distance set too short), because the first path position can switch between in front of and behind the agent.
  - Tutorial: an agent looking backwards for a frame can happen when placed directly over a navmesh edge or edge connection; it is mostly visible if actors instantly rotate to face the current path position.
  - Docs: set_velocity_forced replaces the internal avoidance velocity and should be used in the same frame an agent is teleported; if called frequently it can get agents stuck. An avoidance-only agent still needs a target_position, otherwise safe_velocity is always zero.
- **Trade-off:** Strict update discipline avoids jitter but means gameplay code must route target changes through the physics step.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/NavigationAgent3D.xml) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/navigation/navigation_using_navigationagents.rst) [3](https://vav-labs.com/blog/why-navigationagent-gets-stuck-in-godot/)
- **Linked challenges:** `pairs_with` `ch_godot_navagent_map_change_repath`: Frequent repaths cause dancing.; `pairs_with` `ch_godot_navagent_desired_distance_overshoot`: Overshoot loops also tremble in place.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Agent-made or keyframed cutscene cameras start, stop or turn faster than any real camera support could (`ch_cinematic_camera_support_motion_limits`)
- **Symptom:** A cutscene or trailer camera moves like a machine: it jumps to speed, brakes instantly, corners too sharply, or a move looks wrong but nobody can say why from still frames.
- **Fix:** Judge camera moves against per-support limits for speed, acceleration, jolt and cornering, sampled at a fixed rate; report the time and the rule that failed and suggest more time between marks rather than raising limits. Sample the finished pose, including operator motion, separately from the planned path.
- **Concrete settings & micro-insights:**
  - BloodGrip (MIT) measures a take 60 times a second against what its support can do; for its own takes it tries a fix and names it only if it works. Example report: dolly travel.acceleration 22.80 m/s^2 against a limit of 4.50, suggesting 2.8 s between marks instead of 1.20 s.
  - BloodGrip dolly limits (travel speed m/s, acceleration m/s^2, jolt m/s^3): 2.6, 4.5, 40. Shoulder: 7.0, 9.0, 155. Gimbal: 5.5, 7.5, 95. Drone: 24.0, 12.0, 125. FPV: 40.0, 25.0, 320. Generic limits for cameras BloodGrip did not make: travel 6.0, 8.0, 95 and turn 120 deg/s, 500 deg/s^2, 4800 deg/s^3.
  - Head limits: normal head 95 deg/s, 360 deg/s^2, 3200 deg/s^3; whip budget 420 deg/s, 2300 deg/s^2, 26000 deg/s^3, applied only inside declared whip stretches.
  - Jolts are judged over one 24th of a second, so a finer reading never makes a move look worse; the kick check (speed jump between readings) only runs when the sampling stride is above 1 and adds noise room for single-precision cameras.
  - For takes with a body, carried supports use limits scaled up (travel speed and acceleration x2, travel jolt x3; turn acceleration x6, turn jolt x12), and other supports are eased by 1.5, so recorded shake is not flagged as a move fault.
  - README guidance: never raise a limit to hide a FAULT; shorten the distance, add time, or choose another support. Limits are rehearsal limits for believable moves, not manufacturer figures.
- **Trade-off:** Strict physical limits make moves believable but reject stylized or game-like camera moves that are meant to be impossible.
- **Sources:** [1](https://raw.githubusercontent.com/IchoTolotos/bloodgrip/main/README.md) [2](https://raw.githubusercontent.com/IchoTolotos/bloodgrip/main/src/check.blood) [3](https://raw.githubusercontent.com/IchoTolotos/bloodgrip/main/src/support.blood)
- **Linked challenges:** `pairs_with` `ch_camera_comfort_motion`: Abrupt camera acceleration also affects comfort.; `pairs_with` `ch_cinematic_whip_pan_and_pan_stutter`: Whips use a separate, higher turn budget.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.82.

### Handheld or follow cameras in cutscenes look weightless, or shake at the wrong pace for the movement (`ch_cinematic_operator_body_motion`)
- **Symptom:** A shoulder camera following a character floats without footsteps, keeps shaking after it stops, or a 'running' follow looks like slow motion with a shaky hand.
- **Fix:** Drive handheld motion from recorded steps, breath and tremor played by ground covered rather than by time, choose a support whose give matches the shot, and space marks so travel speed matches the intended pace.
- **Concrete settings & micro-insights:**
  - BloodGrip: steps follow the ground the camera covers, so when the camera stops, so do they; walking and running loops come from TUM-VIE handheld rig recordings (CC BY 4.0), stored at 40 readings a second.
  - Pace guidance: a walk is 1.2 to 1.5 m/s, a jog 2.5, a run 4 to 5; 4 s of running needs 16 to 18 m between marks. Recorded walks were 1.5 to 1.8 m/s and runs a mean of 4.0 to 4.5 m/s.
  - Stride length step_m is 0.70 m; operator shake, breath, steps, response and tremor each run 0 to 4 with 1 as tuned.
  - Manner .Rough (small camera in both hands, documentary or panic) is exactly as recorded; default .Carried is a film operator, about half as shaky. A phone preset: Shoulder, 26 mm lens, stop 0, kg 2.0, Rough.
  - Steadicam float: operator.breath 0.4 is nearly a gimbal, 1 a calm operator, 1.6 as much as a real five-minute take floats; a Steadicam floats two to three times as much as a gimbal.
  - Path recipe: space marks in time as they are spaced in distance, or the move speeds up and slows down; give a stretch where the camera starts or stops 1.5 times the time; a move that starts and stops inside the shot looks like a machine (report rule move.ends).
- **Trade-off:** Recorded body motion adds realism but CC BY recordings require attribution, and strong shake can hurt readability or comfort.
- **Sources:** [1](https://raw.githubusercontent.com/IchoTolotos/bloodgrip/main/README.md) [2](https://raw.githubusercontent.com/IchoTolotos/bloodgrip/main/docs/recordings.md)
- **Linked challenges:** `pairs_with` `ch_cinematic_camera_support_motion_limits`: Body motion is checked separately from the planned move.; `pairs_with` `ch_camera_comfort_motion`: Handheld shake interacts with comfort settings.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.8.

### Whip pans and slow pans in cutscenes feel mechanical, overshoot wrongly, or strobe at low frame rates (`ch_cinematic_whip_pan_and_pan_stutter`)
- **Symptom:** A turn from one character to another drags through empty space, a whip pan stops dead without settling, or a slow pan's background jumps from frame to frame.
- **Fix:** Use a dedicated pan or whip move between look targets instead of interpolating aim through the gap; let whips swing slightly past and settle; keep slow pans slow enough that the per-frame background step stays under the stutter threshold at the output frame rate.
- **Concrete settings & micro-insights:**
  - BloodGrip whip: it swings a hair past and settles for 0.5 s; allow about 0.55 s for 60 degrees, 0.85 s for 120 degrees and 1.1 s for 180 degrees; it turns the shorter way.
  - BloodGrip: two look keys between people would drag the aim through the empty space between them, or through the camera; pan turns from one person to another.
  - BloodGrip stutter check: the cinematographers' rule is seven seconds for a picture width to cross at 24 fps (168 steps), with a fifth more let through (threshold 1.2/168 of the width per frame); steps wider than 1/16 of the width read as blur like a whip; a stutter shorter than 0.4 s is ignored.
  - BloodGrip: from 48 pictures a second on, motion looks smooth at any pace, and the check is skipped at 47 fps and above; it only applies to pans with nobody followed.
  - Recordings notes: real basketball camera operator pans peak at 28 deg/s as a rule and 65 deg/s at most.
- **Trade-off:** Motion blur hides stutter but changes the look; higher frame rates remove it but cost performance on trailers rendered in-engine.
- **Sources:** [1](https://raw.githubusercontent.com/IchoTolotos/bloodgrip/main/README.md) [2](https://raw.githubusercontent.com/IchoTolotos/bloodgrip/main/src/stutter.blood) [3](https://raw.githubusercontent.com/IchoTolotos/bloodgrip/main/docs/recordings.md)
- **Linked challenges:** `pairs_with` `ch_cinematic_camera_support_motion_limits`: Whips are exempt from normal turn limits only inside declared stretches.; `pairs_with` `ch_cinematic_cut_continuity_rules`: Cutting on a whip is allowed but flagged.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.8.

### Cuts between cutscene shots flip left and right, jump, or reverse screen direction (`ch_cinematic_cut_continuity_rules`)
- **Symptom:** After a cut, characters swap sides, a character seems to jump because the framing barely changed, or someone moving right before the cut moves left after it.
- **Fix:** Check each cut against continuity rules: keep the camera on one side of the line between the two people in the scene, change angle by about 30 degrees or skip a shot size, avoid near-identical framings, keep eyelines opposed, and keep screen direction.
- **Concrete settings & micro-insights:**
  - BloodGrip cut checker rules, all reported as LOOK because they can be meant: cut.line (camera changes sides of the line between two people, so left and right swap), cut.jump (two pictures nearly the same), cut.step (same person twice but neither 30 degrees further round nor a size skipped), cut.eyeline (two people look at each other but the same way across the picture), cut.direction (someone goes right, then left after the cut).
  - cuts.blood constants: cuts are read at 24 fps, 6 frames either side of a cut say which way somebody goes; the angle threshold is 29.0 degrees and the size threshold 1.4 rungs, where one size on is 1 and one skipped is 2.
  - Strict mode asks for both the angle change and the skipped size; the line runs between whoever fills the picture and the one they look at, unless the scene names the pair.
  - README: the cut checker gives the same verdicts as the original film tool on 214 cuts, wherever both have the same rule.
  - Shot sizes by name: ExtremeCloseUp, CloseUp, MediumCloseUp, Medium, Cowboy (to mid-thigh), Full, Wide; default framing angle round_deg is 35.
- **Trade-off:** Continuity rules catch mistakes agents cannot see in stills, but deliberate jump cuts and axis crosses must be allowed as intentional.
- **Sources:** [1](https://raw.githubusercontent.com/IchoTolotos/bloodgrip/main/README.md) [2](https://raw.githubusercontent.com/IchoTolotos/bloodgrip/main/src/cuts.blood)
- **Linked challenges:** `pairs_with` `ch_cinematic_camera_support_motion_limits`: Move checks and cut checks together validate a sequence.; `pairs_with` `ch_lock_on_target_switching`: Screen-side consistency also matters for gameplay cameras.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.8.

### Cutscene framing puts characters at inconsistent sizes, clips faces at frame edges, or mixes lenses so shots feel unrelated (`ch_cinematic_shot_size_lens_framing`)
- **Symptom:** Dialogue shots vary in head size from cut to cut, a face leaves the frame at the end of a move, or wide lenses distort close-ups.
- **Fix:** Frame by named shot size and a small lens set: pick the lens first, then compute camera placement for the requested size; keep to a few focal lengths per sequence; check at the end of each move that faces stay inside a margin and in focus.
- **Concrete settings & micro-insights:**
  - BloodGrip default lens: 35 mm on 36 mm film at f/4; on that film 18 is very wide, 24 wide, 35 natural and good for following people, 50 neutral, 85 a close-up, 135 distant and compressed.
  - BloodGrip lens sets: Classic 18, 25, 32, 40, 50, 75, 100 (Super 35); a 32 on Classic frames like a 46 on full frame.
  - keeps(from, to, aspect, edge) finds when a face leaves the picture or goes soft; edge 1 is the frame edge, 0.9 leaves some air. touches finds walls the camera goes through or passes closer than 0.2 m.
  - LOOK rules frame.near and frame.size flag a lens too wide for the requested shot size; Person tall_m defaults to 1.75.
  - Focus stays on what the camera looks at until the first pull; pull focus a beat after the camera settles.
- **Trade-off:** Named sizes speed up consistent framing but assume human-like subjects; creatures need explicit head measurements.
- **Sources:** [1](https://raw.githubusercontent.com/IchoTolotos/bloodgrip/main/README.md)
- **Linked challenges:** `pairs_with` `ch_cinematic_cut_continuity_rules`: Shot size changes feed the cut step rule.; `pairs_with` `ch_2d_camera_deadzone_lookahead`: Framing margins also guide gameplay cameras.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.72.

### Wave 5 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Drive hitbox active windows from simulation-frame ranges, not animation events: Unity Blend Tree events fire only from the highest-weight clip and can be skipped at low frame rates.
- Godot cast_motion ignores shapes already overlapping the query shape; add a start-pose overlap query to swept melee checks.
- Multi-hit moves: share one hit identity across boxes; AFT defaults HitCount 1 and MultiHitInterval 4 frames at 60 Hz.
- Roblox hit validation: reject stale client timestamps (Hitbox Plus default 0.2 s), repeated attack ids and rapid repeat hits; measure distance from server positions.
- Trade duplication comes from stale or parallel copies of state: cancel snapshots, double logins, held old connections, leaving before save. Reserve items in place and commit both sides once.
- Reject NaN and inf with math.isfinite before trade comparisons.
- Cross-server trades need a saved intent id and status lookup after errors; Accord two-server trades took a median 2.40 s.
- Any offer change clears trade confirmations; bind confirmations to the offer snapshot.
- Godot NavigationAgent3D: desired distances default 1.0 m; keep them above distance moved per physics tick. finished means path ended; reached means within target_desired_distance.
- Godot agent radius only affects avoidance; path clearance comes from the baked navmesh agent_radius.
- Cinematic cameras: check speed, acceleration and jolt against support limits at a fixed sample rate; judge jolts over 1/24 s; whips settle about 0.5 s; slow pans stutter below 48 fps when faster than about seven seconds per picture width.

### Wave 7 challenge nodes (35)

Merged from the Wave 7 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### After a state change, the previous state's update loop keeps running alongside the new state (`fm_previous_state_loop_keeps_running_after_transition`)
- **Symptom:** The game moved to the next phase, but the old phase still keeps acting.
- **Failure class:** script_errors
- **Root cause:** A state transition changes the current state name but does not automatically cancel work the previous state scheduled. Leftover loops keep mutating the game.
- **Fix:** When leaving a state, stop every thread or connection that state started. Track those threads and cancel them on exit, and give the state a cleanup step for data it owns.
- **Signals:** Previous State's Heartbeat keeps running even after Next State Starts
- **Self-check (runtime):** Force a state change while the current state has a repeating update. Count updates from the previous state after the change. Pass when: The previous state produces no updates after the transition.
- **Concrete settings & micro-insights:**
  - A Roblox state-machine issue report: the previous state's Heartbeat kept running after the next state started, because each Heartbeat was spawned on a new thread and old threads were not stopped on swap.
  - Suggested fix in the issue: track active threads and kill the state's threads when swapping, with a cleanup method for abrupt stops.
- **Trade-off:** One shared update loop is easier to stop than many spawned threads, but each state must then check whether it is active.
- **Sources:** [1](https://gitmemories.com/prooheckcp/RobloxStateMachine/issues/23)
- **Linked challenges:** `same_root_cause` `fm_scene_restart_duplicates_long_lived_listeners`: Work started by an earlier lifetime is not cancelled when that lifetime ends.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.7.

### A sequence never continues because it awaits a tween that was killed (`fm_await_killed_tween_never_finishes_caller`)
- **Symptom:** The animation or turn stops and never moves on.
- **Failure class:** script_errors
- **Root cause:** An await resumes only when the awaited signal or function completes. Cancelling the source without emitting completion leaves the waiter suspended forever.
- **Fix:** Do not kill a tween that another coroutine is awaiting unless that wait has another way to resume. Prefer connecting to finished, or make the waiter handle cancellation. Do not assume a killed inner coroutine unblocks the coroutine that awaited it.
- **Signals:** await tween.finished; coroutine hangs
- **Versions:** Reported on Godot 4.5.1.
- **Self-check (runtime):** Start the sequence, kill the tween before it finishes, and wait longer than the tween duration. Check that the caller continues or times out through its own guard. Pass when: The sequence leaves the waiting state after the tween is killed.
- **Concrete settings & micro-insights:**
  - Godot forum, 4.5.1, accepted explanation: if a tween is killed while a function awaits tween.finished, that function never continues because the signal is not emitted.
  - A caller awaiting that function also never finishes, so its state stays allocated. Killing the tween does not resume the chain.
  - A direct await of tween.finished can be cleaned up when the tween is freed, but a parent coroutine waiting on the stuck function is not unblocked.
- **Trade-off:** Connecting to the signal avoids a suspended coroutine, but cancellation still needs an explicit path.
- **Sources:** [1](https://forum.godotengine.org/t/coroutines-hangs-on-tween-finished-if-tween-kill-is-called/131958.json)
- **Linked challenges:** `same_root_cause` `ch_godot_await_after_free`: An await whose completion never arrives, or arrives after the owner is gone.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.68.

### Disabling a script abandons a waiting thread, and enabling it again starts the script from the beginning (`fm_disabling_script_drops_yielded_thread`)
- **Symptom:** The timer stopped halfway, and turning the script back on restarted it instead of continuing.
- **Failure class:** script_errors
- **Root cause:** Disabling a script discards its yielded thread instead of suspending it. Re-enabling creates a new run rather than continuing the old one.
- **Fix:** Do not disable a script to pause a waiting sequence if it must resume. Keep the wait in a task that can be cancelled explicitly, and treat re-enabling as a restart.
- **Signals:** Enabled; fresh run of the script
- **Self-check (static):** Find scripts whose Enabled property is toggled at runtime. If the script yields, flag the toggle unless a restart is intended. Pass when: No runtime Enabled toggle is used as a pause for a yielding script.
- **Concrete settings & micro-insights:**
  - Roblox BaseScript.Enabled: setting it false while the script runs drops references to the script thread. A yielded thread, or one that yields later, is never resumed. A thread that is actively executing continues until it next yields or returns.
  - Changing Enabled from false to true starts a fresh run of the script.
- **Trade-off:** Disabling is a simple off switch, but it is not a pause.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/BaseScript.yaml)
- **Linked challenges:** `same_root_cause` `fm_lifecycle_skipped_while_inactive_or_disabled`: The enabled flag also decides whether the script runs at all.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.64.

### Items are not removed, or come back duplicated, after the player split them into several stacks (`fm_inventory_remove_misses_split_stacks`)
- **Symptom:** I used or dropped my items, but some of them are still there or came back.
- **Failure class:** persistence_data_loss
- **Root cause:** A removal that assumes one stack can satisfy the whole request leaves smaller split stacks untouched, so items survive operations that should consume them.
- **Fix:** When removing an amount across several stacks, loop over matching slots and subtract min(slot amount, remaining), clearing empty slots, until the remaining amount is zero. Refuse if the total owned is less than requested. After removal, assert the total count dropped by exactly the requested amount.
- **Signals:** items will not removed; RemoveItem without slot
- **Self-check (runtime):** Create 10 of an item, split into stacks of 3, 3 and 4, remove 10 by item without a slot, and count the item across all slots; repeat with removal amounts smaller and larger than each stack. Pass when: The total count decreases by exactly the removed amount in every split layout, and removal beyond the owned total is refused.
- **Concrete settings & micro-insights:**
  - Inventory library issue: splitting an item into several stacks and removing all of them in one removal call without a slot number did not remove the items; the code had no branch for a slot holding fewer items than the amount to remove.
  - Same issue: the proposed fix adds a branch for slot amount lower than the remaining amount, removing that slot and reducing the remaining amount; a pull request was opened, and the posted fix was marked untested.
  - Same issue: a separate report described moving items into a stash and quitting so items duplicated on rejoin; that is a save-timing duplication, not the split-stack removal bug.
- **Trade-off:** Removing across stacks needs careful ordering and logging, but prevents silent leftovers.
- **Sources:** [1](https://gitmemories.com/qbcore-framework/qb-inventory/issues/403)
- **Linked challenges:** `same_root_cause` `fm_inventory_stack_operations_break_conservation`: Both break the invariant that item totals change only by the intended amount.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.65.

### Splitting, merging or dragging stacks changes the total number of items, or stacks exceed their maximum (`fm_inventory_stack_operations_break_conservation`)
- **Symptom:** When I split or drag my stack, the numbers don't add up, or a stack shows more than it should hold.
- **Failure class:** persistence_data_loss
- **Root cause:** Stack operations are transfers of counts; any path that copies instead of moves, ignores capacity, or drops a remainder changes the total number of items.
- **Fix:** Route every stack change through transfer functions that compute the moved amount as the minimum of requested amount, source count and free space in the destination, leave overflow in the source, and swap only for different items. Split half rounded up, refuse splitting a stack of one, and refuse partial moves onto a different item. After each operation assert the total per item is unchanged and no slot exceeds its maximum.
- **Signals:** stack count exceeds max; items duplicated after split; items lost after drag
- **Versions:** Tutorial checks reported passing on Godot 4.3, 4.4 and 4.7.2.
  - Variant (godot): Use move_slot_between with empty/merge/swap cases and _transfer_partial for split and take-one; clamp loaded counts to max stack.
- **Self-check (runtime):** Generate random sequences of add, remove, move, merge, swap, split-half and take-one across slots and containers, including odd counts, full destinations and different items. After each operation compare per-item totals with the expected total and check every slot count is between 1 and max stack. Pass when: Totals change only by explicit add or remove amounts, and no slot exceeds its max stack or holds a non-positive count.
- **Concrete settings & micro-insights:**
  - Godot inventory tutorial: moving onto an empty slot moves the stack; onto the same item merges up to max_stack with overflow staying in the source; onto a different item swaps; a full destination returns false.
  - Same tutorial: split moves half rounded up, computed as (count + 1) / 2, refuses stacks smaller than 2, and merges into an occupied slot only if it holds the same item with room.
  - Same tutorial: partial transfers place min(amount, source count, max stack) and keep the leftover in the source.
  - Same tutorial: loading clamps counts to the max stack, skips unknown item IDs and non-positive counts.
  - Move-only stack design write-up: duplication root causes include two live references to one stack and the same drop happening twice; take, split, merge and join conserve totals, and merge returns both stacks if they do not fit.
  - Same write-up: silently dropping a stack is a deletion bug, the mirror of a dupe; a drop guard surfaced places that deleted items quietly.
- **Trade-off:** Central transfer functions take more design work than ad hoc slot edits, but make conservation testable.
- **Sources:** [1](https://dev.to/darrellbest/godot-4-inventory-tutorial-grid-inventory-and-hotbar-with-stack-splitting-drag-and-drop-and-json-em0) [2](https://tuff.bforward.me/blog/move-only-item-stacks/)
- **Linked challenges:** `same_root_cause` `fm_inventory_remove_misses_split_stacks`: Removal across split stacks.; `pairs_with` `ch_trade_snapshot_restore_and_parallel_actions`: Inventory copies restored during trades.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.6.

### Double-clicking buy, claim or move gives the item twice or charges twice (`fm_concurrent_item_actions_not_atomic`)
- **Symptom:** I clicked buy once but got two, or I was charged twice.
- **Failure class:** persistence_data_loss
- **Root cause:** A check followed later by a write leaves a window where concurrent or retried requests both pass the check, so the change must be atomic and idempotent.
- **Fix:** On the client, block repeat submissions while one is pending and release the block even on failure. On the server, give each logical operation a unique ID, store it with a uniqueness constraint, and return the first result for repeats. Apply cost and grant in one transaction with a condition such as balance at least price.
- **Signals:** duplicate order; double charge; item granted twice
  - Variant (web): Client busy flag cleared in finally; server unique index on order ID; conditional balance update in the same transaction.
- **Self-check (runtime):** With simulated slow network, fire the same buy or claim action several times in parallel and send the same operation ID twice at the same moment; count items and currency afterwards. Pass when: Exactly one grant and one charge occur per operation ID, and totals match a single action.
- **Concrete settings & micro-insights:**
  - Lead, single practitioner investigation, corroborated by the PlayFab idempotency docs: Practitioner investigation: two reports, getting two items for one purchase and being charged twice, shared one cause, a second click while the first request was still on its way.
  - Same investigation: release the busy flag in a finally block so one lost connection does not lock the shop until reload.
  - Same investigation: the server remembers the order ID with a unique index, returns the first result for a duplicate, and takes the gold in the same transaction with a condition such as balance at least price.
  - PlayFab docs: an IdempotencyId is stored for 14 days and a repeat returns the original result; the same ID with a different body causes a conflict.
- **Trade-off:** Locking the button alone does not stop client retries; server idempotency is still required.
- **Sources:** [1](https://bugnet.io/blog/one-purchase-two-items-shop-bug-investigation) [2](https://learn.microsoft.com/en-us/xbox/playfab/economy-monetization/economy-v2/tutorials/idempotent-transactions-and-retries)
- **Linked challenges:** `same_root_cause` `ch_remote_handler_yield_double_submit`: Yielding handler lets the next request start.; `same_root_cause` `ch_idempotency_key_retry_grants`: Idempotency keys for retries.; `pairs_with` `ch_trade_snapshot_restore_and_parallel_actions`: Serialize inventory mutations during an open transaction.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.4.

### Items moved to storage or another character reappear after quitting or disconnecting (`fm_save_timing_gap_duplicates_moved_items`)
- **Symptom:** I put items in storage, quit, and when I came back they were in my bag and in storage.
- **Failure class:** persistence_data_loss
- **Root cause:** If the two sides of an item transfer are persisted independently, a crash or quit between them restores a state where the item exists in both or neither.
- **Fix:** Treat a move between inventories as one transaction: record the transfer durably before applying it, or save both inventories together. On load, reconcile unfinished transfers. Give unique items serial IDs and scan for duplicates, remembering that a scan during play can see temporary duplicates while one side is saved and the other is not.
- **Signals:** items duplicated after rejoin; duplicate serial
- **Self-check (runtime):** Move items between the player inventory and a container, kill the server or client at several points around the move and the next save, restart, and count each item and unique ID across both inventories. Pass when: Every item and unique ID exists exactly once across both inventories after each interrupted move.
- **Concrete settings & micro-insights:**
  - Inventory library issue: a report described moving items into a stash, taking them back, quitting, and finding them duplicated on rejoin, including unique items; another tester could not reproduce it on one host but confirmed it on a vanilla install.
  - Server duplication write-up: every duplication trick known to the author depends on the timing of saving item data, together with missing lock strategies that detect an earlier save of the same account.
  - Same write-up: scanning for duplicate serials while servers run can show false positives, for example one player still saved with an item that moved to another player whose state is already saved.
  - Move-only stack design write-up: player data and chunks saved at different times, and chunk unload or save races, are listed duplication root causes, addressed by journaled saves.
- **Trade-off:** Journaling adds storage and recovery logic, but closes timing gaps that targeted patches leave open.
- **Sources:** [1](https://gitmemories.com/qbcore-framework/qb-inventory/issues/403) [2](https://munique.net/item-duplication-exploits/) [3](https://tuff.bforward.me/blog/move-only-item-stacks/)
- **Linked challenges:** `same_root_cause` `ch_trade_disconnect_partial_transaction`: Disconnect mid-transfer duplicates or loses items.; `same_root_cause` `ch_double_login_and_server_transfer_rollback_dupe`: Older saved copy restored after items moved.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.5.

### Two objects pass through each other or never report contact because their collision filters do not both allow the pair (`fm_collision_filter_pair_not_mutual`)
- **Symptom:** I walk straight through a wall, or I touch the enemy and nothing happens, and there is no error.
- **Failure class:** physics_collision
- **Root cause:** A collision pair is tested only if both objects' filters accept each other, so a one-sided filter mistake removes the interaction without any error.
- **Fix:** Put each object on the layer or group it belongs to, and make sure each side's mask, group rule or matrix cell includes the other side. Check the filter on both objects, not just one, and check it again at runtime because scripts can change groups.
- **Signals:** players pass through floor; Touched never fires; body_entered not emitted
  - Variant (godot): Set collision_layer to the object's own layer and collision_mask to include every layer it must detect; name layers in Project Settings > Layer Names.
  - Variant (unity): Open Edit > Project Settings > Physics and tick the matrix cell for the two layers; assign each GameObject its layer in the Inspector.
  - Variant (roblox): Register groups once with Workspace:RegisterCollisionGroup in a single script, set CollisionGroupSetCollidable, and keep characters collidable with Default unless intentionally excluded.
  - Variant (web): For Rapier-style group masks, make sure each collider's membership bits are in the other's filter bits (upper 16 membership, lower 16 filter).
- **Self-check (static):** Build the intended interaction table (player-floor, player-enemy, projectile-wall, pickup-player). For every pair that must interact, read both objects' layers/masks or groups and evaluate the engine's pair rule; for Roblox also call CollisionGroupsAreCollidable on the two groups at runtime. Pass when: Every pair that must collide or overlap is admitted by both sides, and every registered group used by a part was registered before use.
- **Concrete settings & micro-insights:**
  - Godot: collision_layer is where an object appears and collision_mask is what it scans; defaults are layer 1 and mask 1, and there are 32 layers. In code a mask is a bitmask where layer 1 is the last bit.
  - Unity: the Layer Collision Matrix in Project Settings > Physics decides which layers collide; a layer can be set to collide only with itself or not with itself.
  - Roblox: parts in groups that are set non-collidable pass through each other even when both have CanCollide true. Register all collision groups in one script, because scripts run in no guaranteed order and a group may not be registered yet when another script configures or assigns it.
  - Roblox characters: a script that stops players pushing each other puts characters in a Characters group, and one wrong matrix tick can make characters ignore Default too, so players fall through floors.
  - Rapier-style groups (Clay engine docs): membership sits in the upper 16 bits and accepted groups in the lower 16 bits, and each side must accept the other; solver groups can filter contact forces separately from detection.
- **Trade-off:** Wider masks make more pairs interact, which costs physics time and can create unwanted contacts.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/physics_introduction.rst) [2](https://docs.unity3d.com/Manual/LayerBasedCollision.html) [3](https://create.roblox.com/docs/workspace/collisions) [4](https://spawnstuff.com/guides/falling-through-parts) [5](https://docs.clayengine.com/gameplay/physics)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.55.

### A trigger, pickup or hit zone never reports anything entering it (`fm_overlap_event_missing_body_or_monitor`)
- **Symptom:** I walk into the pickup, checkpoint or damage zone and nothing happens.
- **Failure class:** physics_collision
- **Root cause:** Overlap reporting is opt-in per body and per pair; when a prerequisite flag or body component is missing the engine skips the pair without logging anything.
- **Fix:** Make sure the overlap detector is enabled and that the pair meets the engine's body requirement: add a Rigidbody to the moving object for Unity triggers, keep monitoring enabled for Godot areas, and turn on contact monitoring with a contact limit above zero for Godot rigid bodies.
- **Signals:** OnTriggerEnter not called; body_entered not emitted; get_colliding_bodies returns empty
  - Variant (unity): Add a Rigidbody to the trigger or to each object that passes through it; keep the trigger static in most cases.
  - Variant (godot): Keep Area3D monitoring true; for RigidBody3D contact queries set contact_monitor = true and max_contacts_reported > 0, and prefer body_entered signals.
- **Self-check (static):** List every trigger or area with an enter/overlap handler. Unity: confirm a Rigidbody exists on the trigger or on every object expected to enter it. Godot areas: confirm monitoring is true. Godot rigid bodies that poll contacts: confirm contact_monitor is true and max_contacts_reported > 0. Pass when: Every overlap handler's object satisfies its engine prerequisites.
- **Concrete settings & micro-insights:**
  - Unity: for a trigger to work, at least one GameObject in the pair must have a Rigidbody; if several objects pass through one trigger, each pair needs a Rigidbody on at least one side. Triggers are usually static colliders with the Rigidbody on the passer.
  - Godot Area3D: body_entered requires monitoring true; monitoring defaults to true, monitorable defaults to true and lets other monitoring areas detect this area.
  - Godot Area3D: Godot Physics does not report overlaps with SoftBody3D.
  - Godot RigidBody3D: contact_monitor defaults to false and max_contacts_reported defaults to 0, so get_colliding_bodies returns nothing until both are set; the contact list updates once per frame before the physics step, so it is not immediate after moving objects.
- **Trade-off:** Enabling contact monitoring on many bodies costs memory and CPU; signals are cheaper than polling contact lists.
- **Sources:** [1](https://docs.unity3d.com/Manual/CollidersOverview.html) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/Area3D.xml) [3](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/RigidBody3D.xml)
- **Linked challenges:** `same_root_cause` `fm_collision_filter_pair_not_mutual`: Both remove a pair from detection silently.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### A Roblox Touched handler never runs when a part is moved by script, or touch events are switched off (`fm_roblox_touch_requires_physics_motion_and_cantouch`)
- **Symptom:** The moving hazard passes right through me without hurting me, or the pickup does nothing when something is placed on it.
- **Failure class:** physics_collision
- **Root cause:** Contact events are produced by the physics step; teleporting a part by writing its transform skips that step's contact generation, and the CanTouch flag gates event delivery on both sides.
- **Fix:** For hazards or pickups moved by CFrame, PivotTo or tweens, detect overlap with a spatial query (GetPartsInPart or GetPartBoundsInBox) each step instead of waiting for Touched. Keep CanTouch true on both parts, and connect touch handlers only while CanTouch is true.
- **Signals:** Touched never fires; TouchTransmitter removed
  - Variant (roblox): Use overlap queries such as GetPartsInPart or a spatial query at the new position, or move the part with physics, when scripted movement must trigger contact.
- **Self-check (static):** Find Touched/TouchEnded connections. Flag any connected part whose CFrame, Position or PivotTo is written by script (or driven by TweenService) as the moving side, and flag parts with CanTouch false that have touch handlers. Pass when: No touch handler depends on a script-moved part for its contact, and every touch-handler part and its expected partners have CanTouch true.
- **Concrete settings & micro-insights:**
  - Roblox collisions docs: Touched and TouchEnded only fire as a result of physical movement, not from Position or CFrame changes that make parts intersect or stop intersecting.
  - CanTouch false on a part means neither Touched nor TouchEnded fires; both touching parts must have CanTouch true.
  - If CanTouch is false, touch events cannot be set up and attempting to do so throws an error; setting CanTouch false after connecting disconnects the event and removes the TouchTransmitter.
  - Touched can fire many times in quick succession as an object settles or when a multi-part model touches, so handlers need a debounce.
  - Kill-brick guidance: a part that moves into a standing player may not fire Touched, so rising hazards should check positions instead.
  - Touched can fire multiple times in quick succession as an object settles or when a multi-part model touches.
- **Trade-off:** Polling overlaps every step costs more than events, so use it only for script-moved hazards and detectors.
- **Sources:** [1](https://create.roblox.com/docs/workspace/collisions) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/BasePart.yaml)
- **Linked challenges:** `pairs_with` `ch_roblox_kill_brick_touch`: Kill bricks moved into players.; `same_root_cause` `fm_overlap_event_missing_body_or_monitor`: Overlap callbacks skipped by a silent prerequisite.; `pairs_with` `ch_roblox_queue_pad_touch_membership_drift`: TouchEnded also depends on physical simulation.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### A raycast, shapecast or overlap query misses an object that is really there (`fm_spatial_query_filter_or_length_misses`)
- **Symptom:** The gun shoots through the target, the ground check says there is no floor, or the game logs an error when checking collisions.
- **Failure class:** physics_collision
- **Root cause:** A query reports only what its length, filters and timing allow, so a unit-length direction, an excluding filter or a query outside the physics step returns a miss or an error even though the geometry exists.
- **Fix:** Give ray directions an explicit length that reaches the target, check the query's filter settings against the parts it must see, and run direct physics-space queries only from the physics callback.
- **Signals:** space state is locked; raycast returns nil
  - Variant (roblox): Multiply unit directions by the intended range (at most 15,000 studs); review CanQuery, RespectCanCollide and CollisionGroup on the query.
  - Variant (godot): Call direct space state queries from _physics_process; set collide_with_areas when areas must be hit.
  - Variant (godot): Enable collide_with_areas on ray queries that must hit Area nodes, and keep collide_with_bodies set when bodies should also be hit.
- **Self-check (static):** Scan raycast and shapecast calls: flag Roblox directions built from LookVector or Unit without a distance multiplier, rays whose length is under the needed range, and queries whose CollisionGroup or RespectCanCollide excludes intended targets. In Godot, flag direct_space_state queries outside _physics_process. Pass when: Every gameplay ray has a length that covers its intended range, filters include the intended targets, and Godot space queries run in the physics step.
- **Concrete settings & micro-insights:**
  - Roblox Raycast: the length of the direction vector matters, because objects or terrain farther away than its length are not tested; the maximum direction length is 15,000 studs. Using a CFrame LookVector gives a unit vector, so multiply it by the desired distance.
  - Roblox CanQuery false parts are never included by spatial queries; CanCollide must be disabled for CanQuery to take effect.
  - Roblox RaycastParams.RespectCanCollide true makes the query use CanCollide instead of CanQuery; BruteForceAllSlow ignores all part collision properties and checks every part.
  - Roblox raycast defaults consider all parts and do not ignore Terrain water.
  - Godot: physics may run on a separate thread, so accessing the space is only safe during _physics_process; outside it, access may error because the space is locked.
  - Godot raycasts against Area3D need collide_with_areas = true on the query.
  - To enable collisions with Area3D, the collide_with_areas parameter must be true.
- **Trade-off:** Brute-force queries see everything but are slow; longer rays test more candidates.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/WorldRoot.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/datatypes/RaycastParams.yaml) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/BasePart.yaml) [4](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/ray-casting.rst)
- **Linked challenges:** `same_root_cause` `fm_collision_filter_pair_not_mutual`: Filters silently exclude targets.; `pairs_with` `ch_godot_shape_cast_initial_overlap_ignored`: Query settings.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.64.

### Two Phaser Arcade Physics objects pass through each other (`fm_arcade_physics_pair_never_registered`)
- **Symptom:** My character falls through the platforms or enemies walk through walls in the browser game.
- **Failure class:** physics_collision
- **Root cause:** Arcade Physics has no global collision matrix; interactions exist only for pairs explicitly registered, so an unregistered pair is silently ignored.
- **Fix:** Register a collider (to separate) or an overlap (to detect only) between each pair of objects or groups that should interact, and remember Arcade and Matter bodies never collide with each other.
- **Signals:** falls through platform
- **Self-check (static):** List Arcade bodies that should interact (player-platforms, player-enemies, projectiles-enemies). Confirm each pair has a this.physics.add.collider or overlap call, and that no pair mixes Arcade and Matter bodies. Pass when: Every required pair has a registered collider or overlap.
- **Concrete settings & micro-insights:**
  - Phaser Arcade docs: two bodies only collide if you ask for it, with a Collider or with a test in your update method.
  - A collider separates the bodies; an overlap tests the same way but does not push apart.
  - Arcade Physics and Matter Physics are separate; a Game Object has a body from only one, and bodies of one never collide with bodies of the other.
  - Arcade rectangle bodies never rotate even if the Game Object rotates.
- **Trade-off:** Each registered collider adds pair checks every step.
- **Sources:** [1](https://phaser.io/oss/docs/phaser/concepts/physics/arcade)
- **Linked challenges:** `same_root_cause` `fm_collision_filter_pair_not_mutual`: Pair excluded from collision testing.; `pairs_with` `fm_collision_filter_pair_not_mutual`: Check both filter pairing and that the pair was registered with the physics system.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### A Roblox player falls through a floor that looks solid (`fm_roblox_floor_missing_for_client_or_streamed_out`)
- **Symptom:** I fall through the floor, sometimes only for one player, or right after teleporting.
- **Failure class:** physics_collision
- **Root cause:** Collision is evaluated where the character is simulated and only against parts present there, so a client-side change or missing streamed geometry removes the floor without any server-side sign.
- **Fix:** Check CanCollide, Anchored and CollisionGroup on the floor at runtime on the client that simulates the character; for streaming worlds request the destination area before moving the player and pause outside loaded areas.
- **Signals:** Nothing below you on this device; CanCollide is off; its collision group ignores yours; not anchored, so it can fall
- **Self-check (runtime):** In a client playtest, raycast down from HumanoidRootPart and log whether the hit part has CanCollide, is anchored and is collidable with the character's group; in server tests, teleport to each destination and check the floor exists before releasing the character. Pass when: The part below the character is collidable, anchored and group-compatible on the client, and destination floors are present before teleports complete.
- **Concrete settings & micro-insights:**
  - Checklist from a Roblox guide: CanCollide on, Anchored on, CollisionGroup Default; then check at runtime because a script may change the part, a mesh may use another collision shape, or the floor may not have loaded yet.
  - The character is normally simulated by the player's own device, so a floor solid on the server but changed by a LocalScript lets that player fall.
  - An unanchored floor falls when play starts and is removed when it falls far enough.
  - StreamingEnabled is on in new places; after a teleport the destination floor may not have arrived. Call Player:RequestStreamAroundAsync(position, 5) (waits up to 5 seconds) before PivotTo, and set Workspace StreamingIntegrityMode to PauseOutsideLoadedArea.
  - Mesh CollisionFidelity Box or Hull can differ from the visible shape.
- **Trade-off:** Streaming requests add a short wait before teleports; pausing outside loaded areas briefly freezes the player.
- **Sources:** [1](https://spawnstuff.com/guides/falling-through-parts) [2](https://create.roblox.com/docs/workspace/collisions)
- **Linked challenges:** `same_root_cause` `fm_collision_filter_pair_not_mutual`: Group mismatch is one cause.; `pairs_with` `ch_roblox_mesh_collision_invisible_wall`: Mesh collision fidelity.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.58.

### A fast projectile passes through a wall or floor without any hit (`fm_swept_motion_check_disabled_or_missing`)
- **Symptom:** My bullets sometimes go straight through walls or the ground and never explode.
- **Failure class:** physics_collision
- **Root cause:** Discrete or unswept motion samples positions only at step ends, so any obstacle thinner than the per-step travel can lie entirely between samples.
- **Fix:** Make the fast object's movement sweep along its path: enable swept collision on the movement component, or replace per-frame position steps with a ray or shape cast from the previous to the current position and handle the first hit.
- **Signals:** projectile goes through the ground without triggering; hit event not fired
  - Variant (unreal): Enable Use CCD on the simulating mesh component, and keep swept collision enabled on ProjectileMovement.
  - Variant (phaser): For projectiles above about 1500 px/s, test the segment from previous to current position against thin colliders, or use hitscan.
  - Variant (godot): Enable Continuous CD on the RigidBody, thicken thin static shapes, or raise physics ticks per second to a multiple of 60.
- **Self-check (runtime):** For each projectile or fast body, compute speed times step length and compare with the thinnest collidable wall or floor; if travel per step exceeds that thickness, require CCD, a sweep flag or a segment cast, and in an automated test fire the fastest projectile at the thinnest wall. Pass when: No fast body travels more than the thinnest obstacle per step without a sweep, and test shots always register a hit.
- **Concrete settings & micro-insights:**
  - Unreal practitioner write-up: a physics projectile with hit events enabled sometimes passed through the ground without the hit event; enabling Use CCD under the advanced Collision section of the mesh component fixed it, and the same applies to the ProjectileMovement component.
  - Lead from a search excerpt of the Unreal ProjectileMovementComponent reference (official page blocked): bSweepCollision true uses swept collision checks; when false, movement effectively teleports to the destination and never generates blocking collisions.
  - Phaser hitscan tutorial: physical projectiles faster than about 1500 px/s can skip thin colliders in one frame unless swept with a segment check; hitscan line tests never tunnel.
  - Godot troubleshooting: if Continuous CD does not help, thicken static shapes, extend the fast object's shape with speed, or raise physics ticks to 120, 180 or 240.
- **Trade-off:** Sweeps cost more than discrete steps; segment checks need the previous position stored.
- **Sources:** [1](https://snorristurluson.github.io/UnrealGotchas/) [2](https://phaser.io/tutorials/game-mechanics/hitscan-vs-projectile) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/troubleshooting_physics_issues.rst)
- **Linked challenges:** `same_root_cause` `ch_ccd_thin_wall_tunneling`: Same discrete-sampling mechanism; adds Unreal, Phaser and Godot guidance.; `same_root_cause` `ch_melee_swept_hit_detection`: Swept hit detection.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.5.

### A fast object bumps into an invisible wall or stops short near a corner (`fm_speculative_ccd_ghost_hits`)
- **Symptom:** My fast character or ball bounces off nothing near a wall corner.
- **Failure class:** physics_collision
- **Root cause:** Predictive contacts approximate the contact point before impact, and the plane approximation is wrong when bodies slide past edges quickly, producing contacts that never occur.
- **Fix:** Use speculative CCD for most bodies, but reduce the speculative margin or raise the physics rate when ghost hits appear; for critical fast or spinning bodies use swept CCD, accepting its cost and brief time loss.
- **Signals:** bumping into invisible walls; ghost collisions
- **Self-check (runtime):** In an automated run, drive fast bodies past wall corners and edges and log contacts whose reported point is not on either collider surface within tolerance, or velocity reversals with no geometry along the path. Pass when: No contact or bounce occurs without real geometry along the motion path.
- **Concrete settings & micro-insights:**
  - Avian 0.1: speculative collisions are enabled for all bodies by default while the default maximum speculative margin is above zero; the margin can be set globally in NarrowPhaseConfig or per entity with SpeculativeMargin.
  - Avian: ghost collisions happen when bodies move past each other at high speed because contact surfaces are treated like infinite planes; mitigate with a smaller SpeculativeMargin or a higher Time<Physics> timestep rate.
  - Avian: speculative collision can still miss contacts for thin objects spinning very fast; swept CCD is more reliable but costs more and causes time loss as bodies are brought back to the time of impact.
  - Avian sweep modes: SweepMode::Linear considers only translation; SweepMode::NonLinear (default) also considers rotation, and linear sweeps struggle with spinning bodies.
  - Avian: CCD does not stop bodies being pushed through others by contact softness.
- **Trade-off:** Smaller margins reduce ghost hits but allow more tunneling; swept CCD is reliable but more expensive.
- **Sources:** [1](https://joonaa.dev/blog/06/avian-0-1)
- **Linked challenges:** `fix_conflicts_with` `ch_ccd_thin_wall_tunneling`: A larger speculative margin prevents tunneling but increases ghost collisions; tune per body.; `pairs_with` `ch_mesh_internal_edge_ghosts`: Other ghost-collision sources.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.7.

### A resized object collides at the wrong size or behaves oddly (`fm_scaled_collision_shape_misbehaves`)
- **Symptom:** My bigger or smaller object doesn't collide where it looks like it should.
- **Failure class:** physics_collision
- **Root cause:** Collision shapes are defined by their own dimensions in physics space; node scale is not reliably applied to them, so scaled nodes produce mismatched or invalid collision geometry.
- **Fix:** Change the collision shape's extents instead of its scale, keep shape scale at (1, 1) or (1, 1, 1), scale only the visual child, and make shared shape resources unique before resizing.
- **Signals:** scaled physics bodies or collision shapes do not collide correctly
- **Self-check (static):** Scan CollisionShape2D/3D nodes and physics bodies for scale other than one, and check spheres, capsules, cones and cylinders for unsupported non-uniform scale. Pass when: All collision shapes and bodies have unit scale, and size changes are made through shape extents.
- **Concrete settings & micro-insights:**
  - Godot troubleshooting: Godot does not currently support scaling of physics bodies or collision shapes; change the shape's extents instead, and scale the Sprite2D or MeshInstance3D separately, keeping the shape out of the visual's children.
  - Godot: shape resources are shared by default; use Make Unique or duplicate() before changing size so other instances are not changed.
  - Godot physics introduction: never scale collision shapes in the editor; the Scale property should remain (1, 1).
  - Clay engine docs: spheres and capsules require uniform scale; cones and cylinders need equal X and Z scale.
- **Trade-off:** Separate visual and collision scaling needs extra bookkeeping when resizing at runtime.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/troubleshooting_physics_issues.rst) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/physics_introduction.rst) [3](https://docs.clayengine.com/gameplay/physics)
- **Linked challenges:** `same_root_cause` `fm_physics_scale_instability`: Scale outside solver expectations.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Objects or characters fly apart or launch into the air when they appear (`fm_spawn_overlap_depenetration_launch`)
- **Symptom:** When the enemies or props appear they shoot off across the map.
- **Failure class:** physics_collision
- **Root cause:** Penetration recovery converts overlap depth into separating velocity; the deeper the initial overlap, the larger the impulse, so overlapping spawns turn into launches.
- **Fix:** Spawn bodies without overlap: check the spawn volume before placing, offset spawns, or disable collisions between objects spawned together. Where overlap is unavoidable, limit depenetration speed so separation is gentle.
- **Signals:** initial penetrations over 5 mm; objects explode on spawn
  - Variant (unity): Lower Rigidbody.maxDepenetrationVelocity on bodies that may start overlapped, and spawn without overlap.
  - Variant (bevy): Avoid deep initial overlap; current Avian resolves overlap more gently than the old XPBD solver, but prevention is safest.
  - Variant (web): Watch for the initial penetration warning (over 5 mm) and fix spawn placement.
- **Self-check (runtime):** Before spawning a physics body, run an overlap query on its collider at the spawn pose; after spawning, log bodies whose speed jumps far above their intended spawn speed within the first few steps, and check logs for initial penetration warnings. Pass when: No spawn pose overlaps another collider beyond a small tolerance, and newly spawned bodies do not gain large unexpected speed.
- **Concrete settings & micro-insights:**
  - Avian 0.1 notes: solving deep overlap is very energetic and explosive; the reworked solver resolves overlap much more gently, and bodies spawned at the same spot with deep overlap no longer blast apart as the old solver did.
  - Clay engine docs: clay run warns about initial penetrations over 5 mm; for intentional overlaps call world.setInitialOverlapWarningsEnabled(false) before spawning.
  - Unity Rigidbody.maxDepenetrationVelocity is the maximum velocity of a rigidbody when moving out of a penetrating state, used to move out of overlap more smoothly than by default.
  - Box2D guidance: create bodies at their final position.
- **Trade-off:** Lower depenetration speed separates overlaps slowly, which can leave objects intersecting for a while.
- **Sources:** [1](https://joonaa.dev/blog/06/avian-0-1) [2](https://docs.clayengine.com/gameplay/physics) [3](https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-maxDepenetrationVelocity.html) [4](https://github.com/erincatto/box2d/blob/main/docs/best_practices.md)
- **Linked challenges:** `same_root_cause` `ch_ragdoll_explosion_jitter_guards`: Interpenetration causes large separation forces.; `pairs_with` `ch_raycast_vehicle_suspension_teleport_damper_kick`: Launches after respawn or teleport.; `same_root_cause` `fm_physics_scale_instability`: Interpenetration and scale drive explosive physics corrections.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### A Roblox character ignores a script that tries to change its movement state, or behaves differently on server and client (`fm_roblox_humanoid_state_change_ignored`)
- **Symptom:** My script tells the character to stop falling or to ragdoll, but nothing changes, or it works only in Studio.
- **Failure class:** physics_collision
- **Root cause:** Humanoid state is simulated by the character's network owner, so state commands from a non-owner are ignored, and state-enable flags are local to the peer that set them.
- **Fix:** Call ChangeState from the network owner (a LocalScript on the owning client, or the server for server-owned NPCs), apply SetStateEnabled on both server and client when both must agree, and check the resulting state with GetState.
- **Signals:** state quickly reverted; ChangeState has no effect
- **Self-check (runtime):** Find ChangeState and SetStateEnabled calls; check whether each runs on the owner of the target humanoid, and whether SetStateEnabled is mirrored on the other peer. In playtest, log GetState after each call. Pass when: Each state change runs on the owning peer and the observed state matches the requested state.
- **Concrete settings & micro-insights:**
  - Humanoid docs: to set state with ChangeState you must do so from a LocalScript and the client must have network ownership of the character; alternatively call it from a server Script when the server owns the character.
  - SetStateEnabled on the server does not replicate to the client, nor vice versa.
  - Setting Swimming when not in water is automatically changed to GettingUp; setting PlatformStanding, described as unused, is automatically changed to Running.
  - The Physics state applies no force and does not automatically transition to another state; it must be set and unset manually with ChangeState.
  - PlatformStand true puts the humanoid in a free-falling state where it cannot move, and jumping does not free it.
- **Trade-off:** Client-side state control is responsive but client-owned, so gameplay-critical state should be validated on the server.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Humanoid.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/enums/HumanoidStateType.yaml)
- **Linked challenges:** `pairs_with` `fm_roblox_anchor_resets_network_ownership`: Ownership decides who simulates the character.; `same_root_cause` `fm_roblox_anchor_resets_network_ownership`: Roblox physics behaviour depends on which peer owns the assembly.; `same_root_cause` `ch_roblox_server_owned_physics_jitter`: Roblox physics behaviour depends on which peer owns the assembly.; `same_root_cause` `ch_roblox_network_owner_visualization_check`: Roblox physics behaviour depends on which peer owns the assembly.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.7.

### A Roblox character floats above the ground or sinks into it (`fm_roblox_hipheight_rig_formula_mismatch`)
- **Symptom:** My character hovers above the floor or its legs sink into the ground.
- **Failure class:** physics_collision
- **Root cause:** The standing offset is derived differently per rig type, so a HipHeight that is right for one rig or scale leaves another rig floating or sunk.
- **Fix:** Compute the expected standing height from the rig type: R15 height = 0.5 * RootPart.Size.Y + HipHeight; R6 height = LeftLeg.Size.Y + 0.5 * RootPart.Size.Y + HipHeight. Adjust HipHeight so the feet meet the floor, and recheck after rescaling.
- **Signals:** character floats; legs sink into floor
- **Self-check (runtime):** In playtest, after each character spawns and stands still, raycast down from the feet and measure the gap or penetration to the floor. Pass when: Feet rest on the floor within a small tolerance for every rig type and scale.
- **Concrete settings & micro-insights:**
  - Humanoid docs: for R15 rigs a suitable hip height is preset and the height of the legs is not used; Height = (0.5 * RootPart.Size.Y) + HipHeight.
  - For R6 rigs HipHeight is a relative offset; Height = LeftLeg.Size.Y + (0.5 * RootPart.Size.Y) + HipHeight.
  - AutomaticScalingEnabled makes body size change when the humanoid's child scale values change, so rescale checks should run after scaling.
- **Trade-off:** Manual HipHeight tuning must be repeated when avatar scale changes.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Humanoid.yaml)
- **Linked challenges:** `pairs_with` `fm_roblox_hipheight_restore_sunk_character`: Check the rig baseline first, then whether a move failed to restore it.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.68.

### A Roblox character stops sensing floors or falls wrongly after custom movement changes (`fm_roblox_humanoid_disabled_state_machine_side_effects`)
- **Symptom:** My character floats when walking off a ledge, or stops reacting to the ground.
- **Failure class:** physics_collision
- **Root cause:** The humanoid's sensors and transitions are part of its state machine; disabling it or one of its states silently removes floor detection and falling behavior.
- **Fix:** Only disable the state machine when replacing it fully, and re-implement floor sensing and collision setup yourself; avoid disabling Freefall unless the replacement handles leaving ledges.
- **Signals:** humanoid floats off edge; EvaluateStateMachine false
- **Self-check (static):** Find writes to EvaluateStateMachine and SetStateEnabled(..., false). For each, confirm a replacement handles ground detection and falling, and in playtest walk the character off a ledge and check it falls. Pass when: Characters with modified state machines still detect floors and fall off ledges.
- **Concrete settings & micro-insights:**
  - Humanoid docs: with EvaluateStateMachine off the humanoid applies no forces, runs no spatial queries for floors, ladders or auto-jump, does not alter part collision (by default only torso and head have CanCollide enabled), and does not update or replicate state automatically.
  - State events still fire when states are set manually, so the Animate script still animates.
  - Lead from a search excerpt of a Roblox bug report (DevForum blocked): disabling the Freefall state caused humanoids to float when walking off an edge.
- **Trade-off:** Custom controllers gain freedom but must rebuild sensing the humanoid provided.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Humanoid.yaml)
- **Linked challenges:** `pairs_with` `fm_roblox_humanoid_state_change_ignored`: Humanoid state control.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### A reused bullet or enemy flies off in the wrong direction or spins (`fm_pooled_physics_body_keeps_velocity`)
- **Symptom:** Some bullets fly sideways or backwards after a while, but only later in the game.
- **Failure class:** physics_collision
- **Root cause:** Pooling recycles the object but not its physics state; stored velocities survive deactivation and are applied again on reactivation.
- **Fix:** On release or reuse, reset linear and angular velocity (and any accumulated forces), reposition before reactivating, and clear trails and particles.
- **Signals:** pooled projectile adds unwanted offset; projectile keeps old velocity
- **Self-check (static):** Find pool release and reuse callbacks for objects with Rigidbody or Rigidbody2D; check that linear and angular velocity are zeroed and position is set before activation. In playtest, reuse pooled projectiles repeatedly and compare their initial velocity direction with the intended one. Pass when: Every pooled physics object resets velocity on release or reuse, and reused projectiles start with the intended velocity.
- **Concrete settings & micro-insights:**
  - Unity manual pooling guidance: in the actionOnRelease callback, deactivate the returned object and reset relevant properties such as its velocity and animation state.
  - Unity Learn pooling example resets the Rigidbody velocity and angular velocity to zero before releasing the projectile back to the pool.
  - Practitioner pooling checklist: SetActive(false) removes the Rigidbody from the active simulation but linear and angular velocity remain, so a repositioned projectile inherits its previous motion unless zeroed.
  - Same checklist: set position before SetActive(true), and clear TrailRenderer and ParticleSystem buffers on reuse.
- **Trade-off:** Resetting more state on reuse costs a little time but prevents stale behavior.
- **Sources:** [1](https://docs.unity3d.com/7000.0/Documentation/Manual/performance-reusable-code.html) [2](https://unity.com/how-to/use-object-pooling-boost-performance-c-scripts-unity) [3](https://toanlb.dev/en/posts/object-from-pool-corrupted-state-what-to-check-first/)
- **Linked challenges:** `pairs_with` `ch_unity_gc_spikes_pooling`: Pool reset discipline.; `pairs_with` `ch_trail_connects_across_teleport`: Trail reset on reuse.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.55.

### A Roblox NPC stands still or errors when it should walk somewhere (`fm_roblox_path_compute_failure_unhandled`)
- **Symptom:** The enemy just stands there and never comes after me.
- **Failure class:** physics_collision
- **Root cause:** Path computation is bounded by distance, node budget, agent fit and vertical range, and reports failure through errors or a status value, so callers that assume success stall or error.
- **Fix:** Wrap ComputeAsync in pcall, check path.Status equals Success before reading waypoints, and handle failure with a fallback such as moving closer in steps, retrying later, or choosing another target. Match AgentRadius, AgentHeight, AgentCanJump and AgentCanClimb to the route.
- **Signals:** Path not computed!; Enum.PathStatus.NoPath; MaxDistance is too large
- **Self-check (static):** Find ComputeAsync and FindPathAsync calls; check each is inside pcall and checks Status == Enum.PathStatus.Success with a failure branch. Flag requests whose targets can be more than 3,000 studs away without splitting. Pass when: Every path request handles errors and NoPath, and long-distance requests are split or bounded.
- **Concrete settings & micro-insights:**
  - Roblox pathfinding docs: the direct line-of-sight distance from start to finish must not exceed 3,000 studs.
  - A computation may exceed 20,000 nodes well before the 3,000 stud cap, especially in vast open worlds or complex mazes.
  - Computation fails if creation parameters cannot resolve, for example the destination can only be reached by jumping but AgentCanJump is false, or AgentHeight is greater than the height of any traversable path.
  - Waypoints with a bottom global Y below -65,536 or above 65,536 studs are ignored.
  - The docs sample wraps ComputeAsync in pcall and treats failure or Status ~= Success as 'Path not computed'.
  - Defaults: AgentRadius 2, AgentHeight 5, AgentCanJump true, AgentCanClimb false, WaypointSpacing 4.
  - Path status is NoPath when obstacles block the route; FindPathAsync still returns a Path object with Status NoPath.
- **Trade-off:** Splitting long routes into shorter legs adds recomputation cost.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/characters/pathfinding.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Path.yaml) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/PathfindingService.yaml)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### A Roblox NPC stops halfway, or keeps walking into a newly placed obstacle (`fm_roblox_moveto_times_out_or_path_blocked`)
- **Symptom:** The guard walks toward me, stops halfway and never arrives, or walks into a door that closed.
- **Failure class:** physics_collision
- **Root cause:** Waypoint following relies on a timed MoveTo and a path computed earlier; the timer expires on long legs and the path can be invalidated by later changes, so followers must refresh both.
- **Fix:** For legs longer than 8 seconds, reissue MoveTo on an interval to reset the timeout, and check MoveToFinished to tell arrival from timeout. Connect Path.Blocked and recompute only when the blocked waypoint is ahead of the agent.
- **Signals:** MoveToFinished fired but NPC not at waypoint; NPC stops after 8 seconds
- **Self-check (runtime):** In an NPC playtest, log each MoveToFinished and whether the NPC is within about 1 stud of the waypoint; flag stops far from the waypoint after about 8 seconds, and check each path follower connects Path.Blocked. Pass when: NPCs reach each waypoint or reissue MoveTo before the timeout, and blocked paths ahead trigger recomputation.
- **Concrete settings & micro-insights:**
  - Humanoid docs: MoveTo times out after 8 seconds if the humanoid doesn't reach its goal, so humanoids do not get stuck waiting for MoveToFinished; call MoveTo repeatedly to keep resetting the timeout.
  - MoveTo ends when the character arrives within about a 1 stud threshold, when it gets stuck and the timer expires, when WalkToPoint or WalkToPart changes, when Move is called with a new direction, or when the root part CFrame changes.
  - Path.Blocked fires if the path becomes blocked at any time, including behind the agent; recompute only if blockedWaypointIndex >= nextWaypointIndex.
  - Streaming can block or unblock a path as a character moves, so blocked-path handling is recommended with streaming.
  - The docs sample waits for the humanoid to touch the ground before pathfinding, because a falling start makes the pathfinder choose a start position.
- **Trade-off:** Frequent reissues and recomputes cost pathfinding time.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Humanoid.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/characters/pathfinding.md) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Path.yaml)
- **Linked challenges:** `pairs_with` `fm_roblox_path_compute_failure_unhandled`: Path request and follow failures.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.68.

### A Roblox NPC takes a bad route, ignores a bridge or boat link, or fails to path on the client (`fm_roblox_path_costs_links_and_client_targets`)
- **Symptom:** The enemy walks through the swamp instead of around it, never uses the bridge, or stops chasing on my screen.
- **Failure class:** physics_collision
- **Root cause:** Route choice depends on labels and costs that must match exactly, and on targets being present where the path is computed, so mismatched labels or unstreamed targets silently produce worse or failed paths.
- **Fix:** Set Costs for materials, modifier labels and link labels, give link labels a lower cost than the terrain they replace, use PassThrough modifiers for doors the NPC may pass, and on clients path only to persistent or streamed-in targets.
- **Signals:** Enum.PathStatus.NoPath
- **Self-check (static):** List PathfindingModifier and PathfindingLink labels and compare them with Costs keys in CreatePath calls; flag client scripts that compute paths to Workspace objects without checking streaming or persistence. Pass when: Every modifier and link label used for routing has a matching Costs entry, and client path targets are available when computed.
- **Concrete settings & micro-insights:**
  - Roblox docs: ComputeAsync returns the shortest path, except that it tries to avoid jumps, so a path may cross swamp water because it is shorter.
  - All materials default to cost 1; math.huge makes a material or modifier non-traversable; a high finite cost like 100 or 1000 makes it a last option.
  - A PathfindingModifier region part should be anchored with CanCollide false; its Label must match a Costs key.
  - PathfindingLink uses Attachment0 and Attachment1 and a Label; include the label in Costs with a value lower than the alternative (example UseBoat 2, Water 20).
  - Client-side pathfinding to an object that is not streamed in may fail; use a part in a persistent model and wait for PersistentLoaded.
- **Trade-off:** Cost tuning changes routes globally for agents sharing the Costs table.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/characters/pathfinding.md)
- **Linked challenges:** `pairs_with` `fm_roblox_path_compute_failure_unhandled`: Path failures and routing.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.64.

### Game view shows nothing or the wrong view because no camera is active or a different camera is current (`fm_camera_not_active_or_wrong_camera_current`)
- **Symptom:** The screen is blank, or it shows the level from the wrong place.
- **Failure class:** rendering_animation
- **Root cause:** A viewport draws from exactly one active camera; if none is active, or an unintended one is, the output is empty or shows the wrong viewpoint without an error.
- **Fix:** Ensure exactly one camera per viewport is current at startup and after scene changes. Enable the intended Camera2D or call make_current on the intended Camera3D, and check which camera is current after switching.
- **Signals:** no current camera; blank screen
- **Versions:** Godot 4 class reference.
- **Self-check (runtime):** At startup and after each scene change, query the viewport's current camera (get_camera_3d or get_camera_2d) and confirm it is the intended camera and enabled. Pass when: Each viewport has the intended camera current.
- **Concrete settings & micro-insights:**
  - Godot Camera3D class reference: cameras register themselves in the nearest Viewport, and only one camera can be active per viewport.
  - Godot Camera2D class reference: if enabled, the Camera2D becomes the main camera when it enters the scene tree and there is no active camera currently; make_current requires enabled to be true.
  - When the active Camera2D is disabled, the next enabled Camera2D in the scene tree becomes active.
- **Trade-off:** Automatic activation is convenient but makes the active camera depend on tree order.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/Camera3D.xml) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/Camera2D.xml)
- **Linked challenges:** `pairs_with` `fm_camera_cull_mask_or_clear_flags_hide_scene`: First confirm the active camera, then its masks.; `pairs_with` `fm_camera_clip_planes_exclude_scene_scale`: Clip planes can hide the scene of an otherwise active camera.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Game view is black or shows only sky while the Scene view looks fine because the camera excludes the scene layers or clears wrongly (`fm_camera_cull_mask_or_clear_flags_hide_scene`)
- **Symptom:** When I press Play the screen is black or only shows the background, but the editor Scene view looks fine.
- **Failure class:** rendering_animation
- **Root cause:** A camera draws only the layers its mask admits, onto a background its clear flags define; a mask or clear mismatch yields an empty or black frame with no error.
- **Fix:** Check that the camera is enabled, its culling mask includes the layers of visible objects, and clear flags are Skybox or Solid Color for the base camera. For URP or HDRP, confirm the pipeline asset is assigned in Graphics settings and not overridden to none by a quality level.
- **Signals:** Culling Mask is Nothing; black screen
- **Versions:** Current Unity and Godot 4 camera settings.
  - Variant (godot): Check Camera3D cull_mask includes the visual layers of the scene's meshes.
- **Self-check (runtime):** At startup, list enabled cameras, their culling masks and clear flags, and the layers of visible renderers; render one frame and check that it is not a single flat colour. Pass when: The active camera's mask includes the layers of gameplay objects, base clear flags are Skybox or Solid Color, and the frame contains scene content.
- **Concrete settings & micro-insights:**
  - Bugnet guide (lead, checklist consistent with Unity camera settings): common causes are a culling mask that excludes object layers, wrong clear flags, near clip too far or far clip too close, and URP/HDRP without an assigned pipeline asset, which renders black in builds even if the editor looks fine.
  - The guide notes a camera with higher depth renders on top, and an overlay camera with wrong clear flags can overwrite the main camera output.
  - Godot Camera3D cull_mask: describes which visual layers are rendered by the camera; by default all 20 user-visible layers are rendered.
- **Trade-off:** Setting the mask to Everything is a quick diagnosis but can reveal objects meant to be hidden.
- **Sources:** [1](https://bugnet.io/blog/fix-unity-camera-not-rendering) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/Camera3D.xml)
- **Linked challenges:** `same_root_cause` `fm_camera_not_active_or_wrong_camera_current`: Both leave the view empty because of camera setup rather than scene content.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.58.

### Loaded model seems missing or appears as a black shape because the camera clip planes or scene scale put it outside the view (`fm_camera_clip_planes_exclude_scene_scale`)
- **Symptom:** The model loaded, but all I see is black or nothing.
- **Failure class:** rendering_animation
- **Root cause:** Clip planes define the depth range a camera draws; content outside that range is clipped, and imported assets with unexpected scale or offset often fall outside default planes.
- **Fix:** Log the loaded scene's bounding box. Fit the camera near and far planes to the scene bounds, or recentre and rescale the asset to real-world units (1 unit = 1 m).
- **Signals:** black cube; model not visible
- **Versions:** three.js editor and current three.js.
  - Variant (unity): Check that the near clip plane is not too far and the far clip plane is not too close for the scene size.
- **Self-check (runtime):** After loading each model, compute its world bounding box and compare it with the camera frustum defined by near, far and field of view. Pass when: Every loaded model's bounds intersect the camera frustum, and the rendered frame shows the model.
- **Concrete settings & micro-insights:**
  - three.js forum: a glb loaded as a completely black cube in the online editor; the accepted answer was that the scene had an offset and a larger scale, and changing the camera frustum to near 1 and far 30000 revealed it.
  - Follow-up advice: centre objects at the origin and use real-world scale (1 world unit = 1 m).
- **Trade-off:** A very large far plane reduces depth precision and can cause z-fighting.
- **Sources:** [1](https://discourse.threejs.org/t/glb-gltf-model-is-successfully-loaded-but-is-a-black-cube/46920.json)
- **Linked challenges:** `pairs_with` `ch_reversed_z_depth_precision`: Large far/near ratios reduce depth precision.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.6.

### Player jumps on top of a crawl-under obstacle and gets stuck there (`fm_low_obstacle_jump_on_top_trap`)
- **Symptom:** The player jumps onto the top of a low barrier meant to be crawled under, then cannot move forward.
- **Failure class:** physics_collision
- **Root cause:** The top of a low obstacle is within normal jump reach, so players land on it where the space is too tight to continue.
- **Fix:** Raise the obstacle top above normal jump reach while keeping the crawl gap open, or make the top sloped or non-collidable from above.
- **Self-check (runtime):** At every low obstacle, have a traversal bot jump from standing and from a running jump. Pass when: The character never ends standing on top unable to move forward.
- **Concrete settings & micro-insights:**
  - Raising the top above jump height keeps the intended crawl choice without trapping players.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://create.roblox.com/docs/workspace/collisions)
- **Linked challenges:** `pairs_with` `ch_character_stair_autostep`: Step and climb behavior.
- **Evidence prior:** single practitioner report, validity 0.6, novelty 0.55.

### A start gate does not open reliably and players have to jump over it (`fm_start_gate_collision_not_cleared`)
- **Symptom:** At the start of a round the gate sometimes stays solid, so the player bumps into it and jumps over.
- **Failure class:** physics_collision
- **Root cause:** The gate's visual open state and its collision are driven separately or reset inconsistently between rounds, so the gate can look open while it is still solid.
- **Fix:** Drive opening from one round-start event: play the open motion and set CanCollide false on every gate part together; reset the gate closed and solid at each countdown.
- **Self-check (runtime):** When the round starts, assert every start-gate part has CanCollide false and a character-sized sweep through the gate is clear; repeat across several rounds. Pass when: Every gate is non-colliding and passable at round start, in every round.
- **Concrete settings & micro-insights:**
  - Check the collision state, not just the visual state.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://create.roblox.com/docs/workspace/collisions)
- **Linked challenges:** `pairs_with` `fm_low_obstacle_jump_on_top_trap`: Players jump over blocked paths.
- **Evidence prior:** single practitioner report, validity 0.6, novelty 0.5.

### After a crouch, crawl or float, the character lands sunk into the floor (`fm_roblox_hipheight_restore_sunk_character`)
- **Symptom:** When the character lands or stands up after a special move, it is buried partway into the floor.
- **Failure class:** physics_collision
- **Root cause:** The move lowers Humanoid.HipHeight, and the saved standing height was captured after it was already lowered, or a per-frame update keeps forcing the low value.
- **Fix:** Record the standing HipHeight once at spawn, restore that value when the move ends, and restore it on a heartbeat whenever the character is not in the lowered move.
- **Self-check (runtime):** After each special move ends, compare Humanoid.HipHeight with the spawn value and check the feet are near the floor; repeat move sequences in different orders. Pass when: HipHeight returns to the spawn value and the character stands on the floor.
- **Concrete settings & micro-insights:**
  - Humanoid.HipHeight is the distance off the ground the RootPart should be when standing.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Humanoid.yaml)
- **Linked challenges:** `pairs_with` `fm_roblox_procedural_pose_ignored_on_animationconstraint_rigs`: Crawl pose implementation.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### NPCs appear at the exit of a path and walk through counters or podiums (`fm_npc_spawn_point_and_path_ignore_fixtures`)
- **Symptom:** NPCs keep appearing where the player is trying to join a line, and they walk straight through a counter.
- **Failure class:** physics_collision
- **Root cause:** NPC spawn points are placed at the end of the route, and paths are straight lines or unvalidated waypoints that ignore solid fixtures.
- **Fix:** Spawn NPCs at the route entry and move them along waypoints that route around fixtures; validate paths against collision geometry.
- **Self-check (runtime):** For each NPC route, check the spawn is at the entry, and sweep each path segment with the NPC radius against solid parts. Pass when: NPCs start at the entry and no path segment intersects a solid fixture.
- **Concrete settings & micro-insights:**
  - Straight-line NPC movement ignores fixtures unless paths are checked against collision.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://create.roblox.com/docs/workspace/collisions)
- **Linked challenges:** `pairs_with` `ch_godot_navagent_corner_cutting_stuck`: NPC pathing.
- **Evidence prior:** single practitioner report, validity 0.56, novelty 0.48.

### Character pushed by a moving wall cannot break away even when moving faster (`fm_godot_staticbody_moving_wall_blocks_escape`)
- **Symptom:** A moving wall pushes the player, and when the player tries to move away they stay stuck sliding along it.
- **Failure class:** physics_collision
- **Root cause:** A static body moved by changing its position teleports without physics velocity, so the character's slide does not treat it as a moving platform it can separate from.
- **Fix:** Use a CharacterBody or AnimatableBody for moving platforms and walls, and account for platform velocity; avoid large safe margins that cause jitter on static walls.
- **Self-check (runtime):** Push the character with a moving wall at several speeds while holding input away. Pass when: The character separates when its speed exceeds the wall's.
- **Concrete settings & micro-insights:**
  - Static bodies moved by code teleport rather than move physically.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://forum.godotengine.org/t/cant-break-away-from-a-moving-wall-when-using-move-and-slide/138137)
- **Linked challenges:** `pairs_with` `ch_godot_character_platform_velocity`: Platform velocity.; `pairs_with` `ch_character_moving_platform_carry`: Moving platform carry.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.55.

### Fast projectiles pass through trigger zones without setting them off (`fm_area_trigger_tunneling_fast_objects`)
- **Symptom:** A fast-moving object flies through a trigger or pickup without setting it off.
- **Failure class:** physics_collision
- **Root cause:** Overlap checks happen once per physics step, so a fast object can move farther than the combined thickness of the shapes in one step and never overlap.
- **Fix:** Cast a ray or shape from the previous position to the current position each step and treat a hit as the trigger, keeping the overlap signal as a fallback for slow motion.
- **Self-check (runtime):** Fire test objects through each trigger at the maximum gameplay speed and at low physics rates. Pass when: Every pass through a trigger is detected.
- **Concrete settings & micro-insights:**
  - A ray checks the whole line of travel for that step.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://forum.godotengine.org/t/area3d-not-detecting-anything-at-high-speeds/135933)
- **Linked challenges:** `same_root_cause` `ch_ccd_thin_wall_tunneling`: Discrete checks miss travel between steps.; `solves` `ch_melee_swept_hit_detection`: Swept detection.; `same_root_cause` `fm_swept_motion_check_disabled_or_missing`: Fast motion skips contacts; trigger zones need their own sweep.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.4.

### After switching Godot 3D physics to Jolt, trigger zones stop detecting floors and level geometry (`fm_godot_jolt_area_ignores_static_bodies`)
- **Symptom:** Water volumes, kill zones or placement checks that used to fire when touching the level stop firing after a physics engine change.
- **Failure class:** physics_collision
- **Root cause:** For performance, Jolt does not report overlaps between an Area3D and static bodies by default, unlike Godot Physics.
- **Fix:** Enable Areas Detect Static Bodies in the Jolt project settings, or replace those few checks with shape queries. Also check joint properties Jolt does not support.
- **Self-check (runtime):** After changing the 3D physics engine, run each area trigger that should detect level geometry and record whether it fires. Pass when: Every area that must detect static geometry reports the overlap.
- **Concrete settings & micro-insights:**
  - Jolt replaces only 3D physics; 2D is unaffected.
  - Enabling static-body detection costs some performance in large static scenes.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://bugnet.io/blog/fix-godot-physics-different-after-switching-to-jolt) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/using_jolt_physics.rst)
- **Linked challenges:** `pairs_with` `fm_jolt_samples_fixed_step_per_vsync_frame`: Other Jolt behavior differences.; `pairs_with` `fm_overlap_event_missing_body_or_monitor`: Overlap prerequisites; after switching to Jolt, areas also stop detecting static bodies by default.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.62.

### A character or object passes through something that looks solid (`fm_godot_collision_shape_indirect_child_ignored`)
- **Symptom:** The player walks through a prop or wall that is clearly visible.
- **Failure class:** physics_collision
- **Root cause:** Collision shapes are used only when they are direct children of the physics body; shapes nested under another child are ignored, so the body has no collision there.
- **Fix:** Make every CollisionShape a direct child of its physics body, and make sure each collision shape node has a shape resource assigned.
- **Self-check (static):** For every physics body, check that it has at least one direct CollisionShape child with a shape assigned, and flag collision shapes that are nested deeper. Pass when: Every body that should collide has a direct collision shape with a shape resource.
- **Concrete settings & micro-insights:**
  - Indirect child collision nodes are ignored and are not used as collision shapes.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/collision_shapes_3d.rst)
- **Linked challenges:** `pairs_with` `ch_godot_decorative_mesh_collision_proxy`: Collision proxies.; `pairs_with` `fm_collision_filter_pair_not_mutual`: Check that shapes are attached to a body before debugging filters.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.55.

### Wave 7 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Stack operations must conserve item totals; removal across split stacks must subtract from smaller stacks too.
- Collision filters must admit a pair on both sides; Unity triggers need a Rigidbody on one side; Godot contact_monitor defaults false and max_contacts_reported defaults 0.
- Roblox Touched fires only from physical movement, not CFrame changes; both parts need CanTouch.
- Roblox raycasts test only up to the direction vector length, max 15,000 studs.
- Unity CCD ladder: Discrete, Continuous Speculative, Continuous (static only), Continuous Dynamic (last resort).
- Godot max_physics_steps_per_frame default 8; slow motion below render FPS of ticks/8 (7.5 FPS at defaults).
- Roblox MoveTo times out after 8 seconds; path requests limited to 3,000 studs and 20,000 nodes.

### Wave 8 challenge nodes (10)

Merged from the Wave 8 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### After switching Godot 3D physics to Jolt, a kinematic frozen RigidBody stops reporting contacts with floors and walls (`fm_godot_jolt_kinematic_frozen_contacts_not_reported`)
- **Symptom:** After changing the physics engine, my moving platform or frozen object no longer notices the floor or walls it touches.
- **Failure class:** physics_collision
- **Root cause:** A physics backend may skip contact generation for pairs that cannot push each other (kinematic against static or kinematic); gameplay that reads those contacts breaks silently when the backend changes.
- **Fix:** If gameplay reads contacts from a kinematic frozen RigidBody3D, enable Generate All Kinematic Contacts in the Jolt simulation settings, or replace the contact read with a shape or ray query. Re-test every contact-driven feature after switching physics engines.
- **Signals:** get_contact_count() returns 0; kinematic frozen body reports no contacts; FREEZE_MODE_KINEMATIC
  - Variant (godot, Godot 4.4+ built-in Jolt): Enable Physics > Jolt Physics 3D > Simulation > Generate All Kinematic Contacts, or use intersect_shape/ray queries for the few bodies that need contacts.
- **Self-check (runtime):** Read physics/3d/physics_engine. If it is Jolt, find RigidBody3D nodes with freeze enabled and freeze_mode kinematic whose scripts read contacts (get_contact_count, get_colliding_bodies or body state contacts) and that touch static or kinematic bodies; check generate_all_kinematic_contacts. In a test scene, freeze such a body on the floor and assert the expected contact count. Pass when: Every kinematic frozen body whose contacts gameplay reads either has all kinematic contacts generated or uses a query instead, and the test scene reports the expected contacts.
- **Concrete settings & micro-insights:**
  - Godot Jolt docs: a RigidBody3D frozen with FREEZE_MODE_KINEMATIC will by default not report contacts from collisions with other static or kinematic bodies, for performance reasons, even when max_contacts_reported is non-zero.
  - The setting is opt-in because many or large kinematic bodies overlapping complex static geometry such as ConcavePolygonShape3D or HeightMapShape3D can waste CPU and memory.
  - Setting name: physics/jolt_physics_3d/simulation/generate_all_kinematic_contacts in built-in Jolt; the older Godot Jolt extension called it collisions/report_all_kinematic_contacts.
  - Bugnet lists kinematic contact reporting among the differences to check after switching to Jolt, next to Area3D ignoring static bodies.
- **Trade-off:** Generating all kinematic contacts costs CPU and memory when large kinematic bodies overlap complex static geometry.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/using_jolt_physics.rst) [2](https://bugnet.io/blog/fix-godot-physics-different-after-switching-to-jolt)
- **Linked challenges:** `same_root_cause` `fm_godot_jolt_area_ignores_static_bodies`: Both are Jolt defaults that skip reports for pairs involving static bodies.; `same_root_cause` `fm_overlap_event_missing_body_or_monitor`: Contact and overlap reporting is opt-in per body.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### After switching Godot 3D physics to Jolt, ray hits stop reporting which triangle or face was hit (`fm_godot_jolt_raycast_face_index_unavailable`)
- **Symptom:** After changing the physics engine, shooting or clicking the ground no longer tells the game which surface or tile was hit.
- **Failure class:** physics_collision
- **Root cause:** A physics backend can drop optional query metadata for performance; code that depends on that metadata receives a sentinel value instead of an error.
- **Fix:** If any code reads face_index from a ray result, enable Enable Ray Cast Face Index in the Jolt query settings, or look up the surface another way. Treat a face_index of -1 as missing data, not as face zero.
- **Signals:** face_index is -1; face_index always -1
  - Variant (godot, Godot 4.4+ built-in Jolt): Turn on Enable Ray Cast Face Index if face_index is used; otherwise derive the surface from the collider or a material lookup.
- **Self-check (static):** Read physics/3d/physics_engine. If it is Jolt, scan scripts for face_index reads from ray results; check physics/jolt_physics_3d/queries/enable_ray_cast_face_index. In a test scene, cast a ray at a known triangle of a concave mesh and assert face_index is not -1 when gameplay uses it. Pass when: Either no gameplay reads face_index under Jolt, or face indices are enabled and the test ray returns the expected face.
- **Concrete settings & micro-insights:**
  - Godot Jolt docs: face_index returned by intersect_ray() and RayCast3D is by default always -1 with Jolt; Physics > Jolt Physics 3D > Queries > Enable Ray Cast Face Index turns it on.
  - Enabling face indices increases the memory of ConcavePolygonShape3D by about 25%.
  - Code that indexes an array with face_index gets -1, which in GDScript reads the last element instead of failing, so the bug can show as a wrong surface rather than an error.
- **Trade-off:** Face indices cost about 25% more memory on concave polygon shapes.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/using_jolt_physics.rst)
- **Linked challenges:** `same_root_cause` `fm_spatial_query_filter_or_length_misses`: Query results depend on backend and filter settings.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.72.

### After switching Godot 3D physics to Jolt, a joint attached to the world swings or slides the wrong way (`fm_godot_jolt_single_body_joint_limits_inverted`)
- **Symptom:** After changing the physics engine, a door, rope or ragdoll joint that is fixed to the world bends or stops at the wrong angle.
- **Failure class:** physics_collision
- **Root cause:** When one side of a constraint is implicit (the world), backends can disagree about which side defines the constraint frame, so limits and axes flip when the backend changes.
- **Fix:** For joints with only one body assigned, check which node holds the body. Set the Jolt World Node project setting to match the behavior the project was built with, or assign both bodies explicitly, then re-test limit directions.
- **Signals:** inverted limits; joint limit shape wrong after switching to Jolt
  - Variant (godot): Use Physics > Jolt Physics 3D > Joints > World Node to choose whether the single body is treated as node_a (Godot Physics behavior) or node_b (Jolt behavior), or give the joint an explicit second body.
- **Self-check (runtime):** Read physics/3d/physics_engine. Find Joint3D nodes with only one of node_a or node_b set. If the engine is Jolt, record the joints/world_node setting and run a test that drives each such joint to its limits and compares the stop angles or positions with the values recorded under Godot Physics. Pass when: Every single-body joint reaches the same limit directions under the shipped physics engine as in the reference run.
- **Concrete settings & micro-insights:**
  - Godot Jolt docs: the node path the single body is assigned to (node_a vs node_b) is ignored. Godot Physics always behaves as if it were assigned to node_a, and node_a defines the frame of reference for the joint limits.
  - Jolt behaves as if the body were assigned to node_b, with node_a representing the world, which gives inverted limits and a potentially strange limit shape, especially when limits allow both linear and angular degrees of freedom.
  - The project setting Physics > Jolt Physics 3D > Joints > World Node toggles this behavior for compatibility with existing projects.
  - Separately, Jolt does not support some soft-limit and spring properties (for example PinJoint3D bias, damping, impulse_clamp) and warns when they are set to non-default values.
- **Trade-off:** Changing the World Node setting affects every single-body joint in the project.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/using_jolt_physics.rst) [2](https://bugnet.io/blog/fix-godot-physics-different-after-switching-to-jolt)
- **Linked challenges:** `same_root_cause` `fm_godot_jolt_area_ignores_static_bodies`: Same backend switch, different silent behavior change.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.72.

### Switching or upgrading the physics engine changes how tuned objects move, bounce or collide (`fm_physics_backend_change_alters_tuned_behavior`)
- **Symptom:** After an engine update or physics setting change, jumps, stacks, bounces or fast objects behave differently than before.
- **Failure class:** physics_collision
- **Root cause:** Different physics backends and versions make different solver and collision trade-offs, so identical game code and settings can produce different motion after a switch.
- **Fix:** Treat a physics backend or version change as a gameplay change: record reference runs before the change (jump height, stack stability, fast-object hits, trigger counts), switch on a branch, compare, and re-tune. Read the backend's migration notes for changed defaults.
- **Signals:** physics behaves differently after upgrade; behavior changed after switching physics engine
  - Variant (unity, Unity 6.3): In Unity 6.3 the Box2D v3 based LowLevelPhysics2D API is a separate system from Rigidbody2D and Collider2D. If you port gameplay onto it, treat that as a backend change and replay reference runs.
  - Variant (godot, Godot 4.4+): When switching 3D physics to Jolt, review margins, joint properties, area and kinematic contact defaults, and replay reference scenes.
  - Variant (bevy): After upgrading Avian to 0.6, do not rely on contact pair order or on shape-cast hit order; sort hits by distance if gameplay needs the nearest.
- **Self-check (runtime):** Record the physics backend and engine version in the project. Before any change, run scripted reference scenes (fixed jump, tall stack, fast projectile at a thin wall, trigger walk-through) and store positions and event counts. After the change, rerun and diff. Pass when: Reference runs after the backend change match the stored results within tolerance, or each difference is reviewed and re-tuned.
- **Concrete settings & micro-insights:**
  - Unity 6.3 LowLevelPhysics2D docs: the low-level 2D physics API is based on Box2D v3 and is separate from the built-in Rigidbody 2D and Collider 2D components, which it does not interact with or affect. Some unofficial guides wrongly describe this as a replacement of the classic Rigidbody2D backend.
  - Moving a Unity 2D project from Rigidbody2D components onto that low-level API is therefore a deliberate backend switch whose tuning and collision feel must be re-tested.
  - Box2D 3.0 release notes: the Soft Step solver is more stable in almost every way than 2.4 but falls slightly behind the older block solver for vertical stacks; pulley and gear joints were removed.
  - Godot Jolt docs: Jolt treats shape margins as a convex radius that shrinks the shape and then rounds edges without growing it, while Godot Physics does not use the margin property; margins can give odd collision normals in shape queries.
  - Godot made Jolt the default 3D physics engine for new projects, so a project copied between versions can run on a different backend.
  - Avian 0.6 migration guide: the new BVH broad phase can change contact pair creation order, which slightly changes behavior, though order stays deterministic across runs with the same inputs.
- **Trade-off:** Reference runs cost time, but they catch silent behavior changes that unit tests on gameplay code miss.
- **Sources:** [1](https://docs.unity3d.com/6000.3/Documentation/Manual/2d-physics-api/2d-physics-api-introduction.html) [2](https://box2d.org/posts/2024/08/releasing-box2d-3.0/) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/using_jolt_physics.rst) [4](https://raw.githubusercontent.com/avianphysics/avian/main/migration-guides/0.5-to-0.6.md)
- **Linked challenges:** `same_root_cause` `fm_godot_jolt_area_ignores_static_bodies`: Specific Jolt default change within the general backend-switch risk.; `same_root_cause` `fm_speculative_ccd_ghost_hits`: Speculative continuous collision can add ghost contacts.; `pairs_with` `fm_upgrade_converter_leaves_files_or_settings_unconverted`: Engine upgrades can change behaviour without code changes.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.66.

### Roblox physics behaves less stably or differently after the stepping method changes (`fm_roblox_adaptive_stepping_changes_simulation_stability`)
- **Symptom:** Vehicles, contraptions or breaking objects wobble, jitter or behave differently from what the builder tested.
- **Failure class:** physics_collision
- **Root cause:** A solver that lowers the step rate for some assemblies trades stability for performance; assemblies that are hard to solve or interact across rates can behave differently than under a fixed high rate.
- **Fix:** For games that need accurate, stable simulation, such as racing, destruction or complex mechanisms, set Workspace.PhysicsSteppingMethod to Fixed. Use the Studio timestep visualization to see which assemblies run at lower rates.
- **Signals:** worldStep - Adaptive; contraption wobbles; PhysicsSteppingMethod
  - Variant (roblox): Set Workspace.PhysicsSteppingMethod to Fixed for racing, destruction or mechanism-heavy games; otherwise keep Adaptive and check the timestep visualization.
- **Self-check (runtime):** Read Workspace.PhysicsSteppingMethod. If the game has vehicles, destruction or mechanisms and the setting is Default or Adaptive, flag it. In a test run, enable Are Timesteps Shown in Studio physics settings and log assemblies that run below 240 Hz while jitter or instability is measured. Pass when: Accuracy-sensitive games use Fixed, or the adaptive run shows no instability compared with a Fixed reference run.
- **Concrete settings & micro-insights:**
  - Roblox adaptive timestepping docs: by default Roblox simulates physics at 240 Hz, about 4 worldsteps per frame at 60 frames per second.
  - Adaptive assigns parts to solver islands at 240 Hz, 120 Hz or 60 Hz, with emphasis on 60 Hz for performance; assemblies with high velocity, high acceleration and complex mechanisms go to 240 Hz.
  - PhysicsSteppingMethod enum: Default currently resolves to Adaptive; Fixed advances all assemblies at 240 Hz; Adaptive chooses 240, 120 or 60 Hz per assembly.
  - Fixed is recommended for racing games, destruction simulations and complex mechanisms such as tanks, and when most parts already run at 240 Hz, because interactions convert lower-rate islands to 240 Hz and can cancel the performance gain.
  - Adaptive can improve physics performance by up to 2.5 times according to the docs.
- **Trade-off:** Fixed stepping is more stable but costs more physics time.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/physics/adaptive-timestepping.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/enums/PhysicsSteppingMethod.yaml)
- **Linked challenges:** `same_root_cause` `fm_physics_backend_change_alters_tuned_behavior`: Changing solver settings changes tuned behavior.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.68.

### A Godot character stops dead when it touches an obstacle at an angle (`fm_godot_move_and_collide_sticks_on_angled_contact`)
- **Symptom:** My character sticks to walls when I push into them diagonally instead of sliding along them.
- **Failure class:** physics_collision
- **Root cause:** A movement call that stops at contact without projecting the remaining motion onto the contact surface cancels the whole move, so angled contact turns into a full stop.
- **Fix:** Use move_and_slide for characters that should slide along obstacles, or write a slide response yourself if you keep move_and_collide. Remember move_and_collide takes a motion vector (velocity times delta), while move_and_slide uses the per-second velocity.
- **Signals:** obstacle acts like glue; character sticks to wall at an angle
  - Variant (godot): Replace move_and_collide with move_and_slide for sliding characters, or slide the remainder: remainder.slide(collision.get_normal()).
- **Self-check (static):** Find player or NPC scripts that move a CharacterBody with move_and_collide and do not compute a slide from the returned collision normal. In a test scene, drive the character diagonally into a flat wall and measure displacement along the wall. Pass when: A character pushed diagonally into a wall keeps moving along the wall.
- **Concrete settings & micro-insights:**
  - Godot character body 2D tutorial: with move_and_collide, moving into an obstacle at an angle makes the obstacle act like glue, because there is no collision response; move_and_collide stops the movement when a collision occurs.
  - The same tutorial: move_and_slide provides a default collision response of sliding the body along the collision object.
  - move_and_collide returns collision information that custom responses such as bouncing can use.
- **Trade-off:** move_and_collide gives full control of the response, which bouncing projectiles need, but every response must be written by hand.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/using_character_body_2d.rst)
- **Linked challenges:** `same_root_cause` `fm_character_velocity_scaled_by_delta_twice`: Both come from mixing up move_and_collide and move_and_slide semantics.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### A Unity NPC stops at a jump or drop link and waits there forever (`fm_unity_navmesh_agent_offmesh_link_never_completed`)
- **Symptom:** The enemy walks to the edge of a balcony or gap and just stands there.
- **Failure class:** physics_collision
- **Root cause:** A link that hands control to game code leaves the agent paused until that code reports completion; missing completion code turns the handoff into a permanent wait.
- **Fix:** Either leave automatic traversal on, or add code that detects isOnOffMeshLink, moves the agent across, and calls CompleteOffMeshLink at the end. Snap link endpoints onto the navmesh, and lower a link's cost override if agents walk the long way around.
- **Signals:** agent.isOnOffMeshLink returns true, velocity is zero; agent waits forever at link
  - Variant (unity): Set autoTraverseOffMeshLink = true, or run a traversal coroutine and call CompleteOffMeshLink() when it ends; snap link endpoints to the navmesh.
- **Self-check (runtime):** For each NavMeshAgent, read autoTraverseOffMeshLink and check that some script calls CompleteOffMeshLink. In a test, send each agent across every NavMeshLink and fail if isOnOffMeshLink stays true with zero velocity for more than a few seconds. Pass when: Every agent that enters a link leaves it, either automatically or through CompleteOffMeshLink.
- **Concrete settings & micro-insights:**
  - Bugnet: with Auto Traverse Off Mesh Link off and no manual traversal, the agent reaches the link and stops; agent.isOnOffMeshLink returns true, velocity is zero, and the agent never advances.
  - The same article says Auto Traverse is on by default in Unity 6 and teleports the agent across the link.
  - Manual traversal moves the transform along the link and calls agent.CompleteOffMeshLink() at the end to return to normal navigation.
  - If the link's Cost Override is -1, the agent uses the area cost; a high area cost can make agents avoid the link.
  - NavMeshLink endpoints must sit on the NavMesh; the article suggests the Auto-Update Positions option to snap them.
  - Unity navmesh skill: OffMeshLink is deprecated in AI Navigation 2.0 and replaced by NavMeshLink, which adds Transform endpoints and an activated flag.
- **Trade-off:** Automatic traversal teleports the agent, which looks abrupt for jumps; manual traversal needs animation code.
- **Sources:** [1](https://bugnet.io/blog/fix-unity-navmesh-agent-stuck-at-link-endpoint) [2](https://raw.githubusercontent.com/gamedev-skills/awesome-gamedev-agent-skills/v3.1.0/skills/unity/unity-navmesh/SKILL.md)
- **Linked challenges:** `same_root_cause` `fm_roblox_path_costs_links_and_client_targets`: Path links need correct endpoints and costs.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.7.

### A Unity NPC does not move, jitters, spins, or stops short of its target (`fm_unity_navmesh_agent_setup_prevents_movement`)
- **Symptom:** The enemy stands still, shakes, spins in place, walks through new obstacles, or stops before reaching me.
- **Failure class:** physics_collision
- **Root cause:** A navigation agent assumes it alone moves the object along a baked mesh; anything else that moves the transform, changes the world without updating the mesh, or puts targets off the mesh breaks that assumption.
- **Fix:** Snap spawns onto the mesh with NavMesh.SamplePosition and teleport with agent.Warp. Make a Rigidbody on the agent kinematic while the agent drives it, and do not keep a NavMeshObstacle enabled on the same object while the agent moves. Carve or rebake for runtime obstacles, match the agent type to the baked surface, and snap destinations onto the mesh.
- **Signals:** agent.isOnNavMesh; PathPartial; SetDestination
  - Variant (unity, AI Navigation 2.0+): Use NavMesh.SamplePosition for spawns and destinations, agent.Warp to teleport, kinematic Rigidbody while the agent drives, one of agent or obstacle enabled, carving or rebake for runtime props, and matching agent types.
- **Self-check (runtime):** For each NavMeshAgent log isOnNavMesh and pathStatus; flag a non-kinematic Rigidbody or an enabled NavMeshObstacle on the same object, and an agent type that differs from the surface. In a test, send each NPC to its targets and fail on PathPartial, isOnNavMesh false, or no progress for several seconds. Pass when: Every NPC is on the mesh, has a complete path to a reachable target, and reaches it without jitter or spinning.
- **Concrete settings & micro-insights:**
  - Unity navmesh skill: an agent that does not move or warps to the origin is not on the baked mesh, or no surface is baked or enabled; only enabled surfaces on active GameObjects load their data. Snap the spawn with NavMesh.SamplePosition and move it with agent.Warp, not the Transform.
  - Same skill: an NPC with a Rigidbody jitters or drifts because the agent and a non-kinematic Rigidbody both move the Transform; make the body kinematic while the agent is in control.
  - Same skill: an agent with a NavMeshObstacle on the same GameObject spins or slides because it avoids itself; enable only one at a time.
  - Same skill: agents ignore new geometry because the mesh is baked data; runtime props need a carving NavMeshObstacle or a BuildNavMesh call.
  - Same skill: an agent whose size does not match the baked agent type gets stuck in gaps or floats.
  - Same skill: PathPartial means the target is on another island; a partial path only reaches the near edge.
  - Same skill: since AI Navigation 2.0.16 a bake includes the trees painted on a terrain, so routes through a forest can vanish after a re-bake; keep a tree out with a NavMeshModifier set to Remove Object.
  - Bugnet: agents cannot reach positions within Agent Radius of a NavMesh edge; sample destinations with NavMesh.SamplePosition, and a bake Step Height smaller than world steps leaves gaps at staircases.
- **Trade-off:** Carving obstacles update the mesh with some latency, and frequent carving can make agents jitter.
- **Sources:** [1](https://raw.githubusercontent.com/gamedev-skills/awesome-gamedev-agent-skills/v3.1.0/skills/unity/unity-navmesh/SKILL.md) [2](https://bugnet.io/blog/fix-unity-navmesh-agent-stuck-on-edge)
- **Linked challenges:** `same_root_cause` `fm_roblox_moveto_times_out_or_path_blocked`: NPCs stop when the path or movement setup is incomplete.; `same_root_cause` `ch_navmesh_bake_parameters`: Bake radius and step height decide reachable areas.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.66.

### Two projectiles that hit the same enemy on the same frame deal damage only once (`fm_same_frame_hits_collapsed_to_one`)
- **Symptom:** My twin shots hit together, but the enemy only loses health for one bullet.
- **Failure class:** physics_collision
- **Root cause:** A condition evaluated once per event collapses several simultaneous collisions into one action run, unless the actions iterate over each colliding instance.
- **Fix:** Run the collision actions once per colliding instance, for example with a For each loop over the colliding objects, and destroy or mark each projectile inside that loop.
- **Signals:** two bullets hit on the exact same frame; damage applied once
  - Variant (core): GDevelop: wrap the collision event's actions in a For each object loop over the colliding projectiles.
- **Self-check (runtime):** In event sheets, find collision conditions whose actions change health or score and that are not inside a per-instance loop. In a test, fire two projectiles that reach one target on the same frame and compare the health loss with two hits on different frames. Pass when: Two projectiles hitting on the same frame remove the same health as two hits on separate frames.
- **Concrete settings & micro-insights:**
  - Solved GDevelop forum thread: a twin-shot weapon's two bullets hitting a zombie on the same frame lowered 5 hp to 4 instead of 3; the asker first worked around it by alternating shots so bullets landed on different frames.
  - The accepted fix adds a For each event so each colliding bullet applies its damage; the asker confirmed it worked.
  - This is the opposite symptom of repeated hits: here distinct projectiles are merged, while a per-activation hit set is meant to stop one swing from hitting the same target every frame.
- **Trade-off:** Per-instance handling must still skip projectiles that already dealt damage.
- **Sources:** [1](https://forum.gdevelop.io/t/solved-proper-damage-for-multiple-bullet-collisions-at-once/49862)
- **Linked challenges:** `fix_conflicts_with` `ch_multi_hit_registration_priority`: A per-target hit set that ignores later hits of the same attack would also drop a second distinct projectile; key the set by projectile instance when separate projectiles should each count.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.7.

### Touching an enemy starts the battle or cutscene many times (`fm_overlap_callback_repeats_while_touching`)
- **Symptom:** When I touch an enemy, the battle starts again and again.
- **Failure class:** physics_collision
- **Root cause:** Contact callbacks are level-triggered while overlap lasts, not edge-triggered on first contact; one-shot logic must remember that it already ran.
- **Fix:** Guard one-shot reactions with a flag set on the first call, disable the body, or remove the collider, and reset the guard when the scene restarts.
- **Signals:** battle scene is created multiple times; collision callback firing multiple times
  - Variant (phaser, Phaser 3 thread): Set a flag on the first callback and skip later calls, or disable the body or remove the collider; reset the flag on scene restart.
- **Self-check (static):** Find collider callbacks that start scenes, spawn objects, play sounds or change counters, and check for a guard flag, body disable or collider removal. In a test, hold the player against the trigger for one second and count how many times the reaction ran. Pass when: Each contact starts the reaction once.
- **Concrete settings & micro-insights:**
  - Solved Phaser forum thread: a collider callback that started a battle scene ran it 8-9 times because the bodies were still colliding; the asker fixed it with an isFighting flag checked inside the callback.
  - Replies suggested disabling the body or removing the collider, and warned that the flag must be reset when returning to the scene.
- **Trade-off:** A guard flag must be reset on scene restart, or the next encounter never starts.
- **Sources:** [1](https://phaser.discourse.group/t/collision-callback-firing-multiple-times/14817)
- **Linked challenges:** `same_root_cause` `ch_multi_hit_registration_priority`: Repeated contact reports need a once-per-contact guard.; `pairs_with` `fm_handler_registered_repeatedly`: Repeated actions need a once or guard flag.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.55.

### Wave 8 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Godot Jolt: kinematic frozen RigidBody3D reports no contacts with static or kinematic bodies unless Generate All Kinematic Contacts is on; ray face_index is -1 unless Enable Ray Cast Face Index is on (about 25% more ConcavePolygonShape3D memory).
- Godot Jolt: single-body joints treat the body as node_b with the world as node_a, inverting limits; Joints > World Node restores Godot Physics behavior.
- Roblox PhysicsSteppingMethod Default resolves to Adaptive (240/120/60 Hz islands); use Fixed (240 Hz) for racing, destruction and complex mechanisms.
- Unity NavMeshAgent: autoTraverseOffMeshLink off without CompleteOffMeshLink leaves the agent waiting on the link.

### Wave 10 challenge nodes (2)

Merged from the Wave 10 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A follow camera stops tracking after the level reloads or the player respawns because it still points at the old, freed target (`fm_follow_camera_holds_freed_target_after_reload`)
- **Symptom:** The camera follows my character fine until I die or restart the level; after that the view stays stuck and the character walks off screen.
- **Failure class:** rendering_animation
- **Root cause:** A camera that outlives its target keeps a reference captured once. When the target is freed and replaced, the camera still holds the old reference, and a freed object can be non-null yet invalid.
- **Fix:** Do not let a long-lived camera find its target only once. Have the target register itself with the camera when it enters the tree, so every respawn or reload hands the camera the new target, and clear or ignore the target when it leaves. Before reading the target each frame, check that it is still a valid instance rather than only checking for null, because a freed object is not null.
- **Signals:** Cannot access a disposed object; System.ObjectDisposedException; previously freed instance
- **Versions:** Reported on Godot 4.2.2 mono (C#).
  - Variant (godot): Have the player register itself with the persistent camera in _EnterTree, and guard camera updates with IsInstanceValid on the target.
- **Self-check (runtime):** Start the game, reload the current scene and respawn the player twice, and after each change compare the active follow camera's target with the current player instance and scan the log for disposed or freed object errors; move the player and check the camera position changes. Pass when: After every reload or respawn the follow camera targets the current player, follows its movement, and no disposed or freed object errors are logged.
- **Concrete settings & micro-insights:**
  - Godot forum (4.2.2 mono): an autoloaded Camera2D found the player in _Ready and copied its position every frame; after ReloadCurrentScene it failed with System.ObjectDisposedException: Cannot access a disposed object.
  - Reply: _Ready runs only once, and a reference that is not null can still be invalid, so check with IsInstanceValid rather than a null check.
  - Accepted fix: the player sets the camera's player reference in its own _EnterTree, so each newly spawned player re-registers; clearing the reference in _ExitTree caused a NullReferenceException unless the camera also checks validity.
  - Reply: keeping the camera inside the level or player scene, so it is recreated with the level, avoids the stale reference entirely.
- **Trade-off:** A persistent camera keeps smoothing and limits across reloads, but it must be told about every new target; a camera inside the level resets itself but loses that state.
- **Sources:** [1](https://forum.godotengine.org/t/camera-loses-tracking-when-reloading-scene-object-disposed-exception/77295)
- **Linked challenges:** `same_root_cause` `fm_restart_keeps_state_outside_restarted_scope`: Both are stale state that survives outside what a restart recreates; this node is the camera-target case.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.68.

### The view slides across the level to the player when the level starts or the player is placed, because camera position smoothing animates from the camera's old position (`fm_follow_camera_smoothing_glides_in_on_spawn`)
- **Symptom:** When the level starts, the camera swoops across the screen before it settles on my character.
- **Failure class:** rendering_animation
- **Root cause:** A smoothed follow camera interpolates from its current position toward the target, so any instant placement of the target or camera is shown as a glide unless the smoothing state is reset.
- **Fix:** After spawning or teleporting the followed target, reset the camera's smoothing so it jumps straight to the target instead of interpolating from where it was. Keep smoothing for normal movement.
- **Signals:** camera moves across screen to get to the player; reset_smoothing
- **Versions:** Reported on Godot 4.2.
  - Variant (godot): Call reset_smoothing() on the Camera2D in _ready() and after instant target moves.
- **Self-check (runtime):** Load each level with a smoothing follow camera and record the camera position for the first second; also teleport the player and record the camera for the next second. Pass when: On level start and after teleports the camera is at the target within the first frame or two, with no visible slide across the level.
- **Concrete settings & micro-insights:**
  - Godot forum (4.2): a player instantiated with a child Camera2D made the camera move across the screen to reach the player.
  - Accepted reply: call reset_smoothing() on the camera so it instantly reaches the player; the replier reproduced the glide after moving the sprite and confirmed reset_smoothing() moved camera and sprite instantly.
  - The reporter confirmed that calling reset_smoothing() in the camera's _ready() fixed it.
- **Trade-off:** Resetting smoothing removes the glide after teleports and spawns, but calling it every frame would disable smoothing.
- **Sources:** [1](https://forum.godotengine.org/t/instantiated-player-camera-odd-movement/77177)
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.6.

### Wave 10 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- A persistent follow camera should receive its target from the player when the player enters the tree, and check IsInstanceValid before using it.
- Call reset_smoothing() on a smoothed follow camera after spawn or teleport.

### Wave 11 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- After teleporting a Cinemachine target, call OnTargetObjectWarped or clear PreviousStateIsValid.

### Wave 12 challenge nodes (4)

Merged from the Wave 12 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Colliders placed as children of a rigid body in early Avian stay at the origin and ignore rotation and scale (`fm_avian_child_colliders_not_supported`)
- **Symptom:** The collision shapes on parts attached to my ship don't move with it; they sit at the center of the world.
- **Failure class:** physics_collision
- **Root cause:** A physics engine that reads collider transforms only from the collider entity itself ignores the parent hierarchy, so child colliders use their local transform as if it were global.
- **Fix:** In Avian versions that do not support child colliders, make each attached part its own rigid body and connect it to the main body with a fixed joint, so it moves and rotates with the parent. This does not carry scale. Check the Avian version in use, because child collider support was planned for a later release.
- **Signals:** child colliders; (0, 0, 0)
- **Versions:** Early Avian (pre-0.2 report).
- **Self-check (runtime):** Enable collider debug drawing and move and rotate the parent body. Pass when: Every collider attached to the body follows its position and rotation.
- **Concrete settings & micro-insights:**
  - Avian issue 54: child colliders of a ship rigid body stayed at (0, 0, 0) with no rotation or scale in the debug renderer.
  - Maintainer reply: multiple colliders or colliders as children were not implemented yet, possibly in 0.2; the workaround is to make each part a separate dynamic rigid body joined with fixed joints, which does not help with scale.
- **Trade-off:** Separate bodies joined by fixed joints add solver cost and can jitter if joints are soft.
- **Sources:** [1](https://github.com/avianphysics/avian/issues/54)
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.62.

### Avian panics in debug builds because syncing transforms back to physics produces a rotation that is not normalized (`fm_avian_transform_sync_denormalizes_rotation`)
- **Symptom:** My Bevy physics game sometimes crashes with an error saying a direction vector is not normalized.
- **Failure class:** physics_collision
- **Root cause:** Repeated transform math accumulates floating-point error, so a rotation that should stay unit length drifts. Code that assumes normalized input then fails its assertion.
- **Fix:** Update Avian to a version that includes the simplified transform_to_position sync (merged January 2025), which sets Position and Rotation directly from GlobalTransform. The panic comes from a debug assertion, so release builds do not crash, but the rotation drift can still affect behavior.
- **Signals:** Dir3::new_unchecked is not normalized; debug_assertions
- **Versions:** Avian for Bevy 0.15; fixed by merged PR 620 (January 2025).
- **Self-check (runtime):** Run the debug build through movement and collisions for several minutes and watch for normalization panics. Pass when: No normalization panic occurs, and rotations stay unit length.
- **Concrete settings & micro-insights:**
  - Avian issue 573 (Avian for Bevy 0.15, fixed by merged PR 620): panic "The vector given to Dir3::new_unchecked is not normalized", with a reported length of about 1.0145.
  - Merged PR: transform_to_position did complicated computations prone to rotation denormalization; the fix sets Position and Rotation to match GlobalTransform.
  - Maintainer reply: the check is a debug_assert, so it panics only with debug assertions enabled.
- **Trade-off:** Debug-only panics can hide in release builds, so test debug builds too.
- **Sources:** [1](https://github.com/avianphysics/avian/issues/573)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A Phaser camera following a tweened object jitters relative to it (`fm_phaser_camera_jitter_following_tweened_target`)
- **Symptom:** When the camera follows an object moved by a tween, the object seems to vibrate on screen.
- **Failure class:** rendering_animation
- **Root cause:** If a camera reads its target's position from a different update phase or time than the one that moved it, the camera lags or leads by a varying amount, which appears as jitter.
- **Fix:** Update Phaser to a build that includes the camera follow refactor (Phaser 2 dev branch after May 2016, later releases). The jitter came from the properties the camera used to decide its next position, and it also appeared with direct position changes. If upgrading is not possible, move the followed object in the same update phase the camera reads, and test.
- **Signals:** jittery; camera follow; tween
- **Versions:** Phaser 2.4.x; refactored on the dev branch in May 2016.
- **Self-check (runtime):** Follow a tweened object with the camera and record the object's screen position each frame. Pass when: The followed object stays at a steady screen position while the camera follows it.
- **Concrete settings & micro-insights:**
  - Phaser issue 2482 (Phaser 2.4.7): a camera following a tweened object jittered relative to it, in Firefox 45 and Chrome 50; the same code did not show it in 2.4.6 according to the reporter.
  - Collaborator reply: the example was jittery in every version back to 2.4.1, worse from 2.4.7, and likely tween timing rather than camera-specific.
  - Maintainer reply: the problem was the properties the camera used to determine where to move next; the refactored code ran smoothly with tweens and direct position changes.
- **Trade-off:** Upgrading can change camera behavior elsewhere, so retest other camera effects.
- **Sources:** [1](https://github.com/phaserjs/phaser/issues/2482)
- **Linked challenges:** `same_root_cause` `fm_unity_camera_reads_rigidbody_position_not_transform`: Both are follow-camera jitter from reading the target at the wrong time or source.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.62.

### A PlayCanvas game using Ammo crashes when a dynamic compound rigid body has its position set every frame (`fm_playcanvas_compound_setposition_every_frame_crash`)
- **Symptom:** My physics game crashes after I start moving a compound object by setting its position each frame.
- **Failure class:** physics_collision
- **Root cause:** Physics state that depends on transform updates must run after those transforms are resolved. A change in system update order can expose stale dirty flags and rebuild collision shapes repeatedly.
- **Fix:** Avoid setting the position of a dynamic compound body every frame on PlayCanvas 1.28.0 and nearby versions, where the compound collision update moved into the rigid body update and ran before the dirty world transform was cleared. Update to a later release with the fix, or move the body through physics velocities instead of direct position sets.
- **Signals:** stepSimulation; compound; setPosition
- **Versions:** Regression in PlayCanvas 1.28.0; not present in 1.27.4.
- **Self-check (runtime):** Move each dynamic compound body by setting its position every frame for a minute. Pass when: No crash or physics overflow occurs.
- **Concrete settings & micro-insights:**
  - PlayCanvas issue 2152: compound physics crash in Ammo when entity.setPosition is used every frame; did not occur in v1.27.4.
  - Issue analysis: setting the position dirties the world transform, which removes and adds shapes to the compound parent; calling getPosition appeared to fix it by clearing the dirty flag.
  - Maintainer follow-up: in 1.27.4 the compound collision update ran in the collision system before scripts, so the dirty flag was cleared; in 1.28.0 it ran between scripts and render, before the flag was cleared.
- **Trade-off:** Moving bodies through physics keeps the simulation consistent but changes how direct placement behaves.
- **Sources:** [1](https://github.com/playcanvas/engine/issues/2152)
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.62.

### Wave 13 challenge nodes (9)

Merged from the Wave 13 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A character controller misreads landing or floor contact because it checks is_on_floor() or calls apply_floor_snap() before move_and_slide() has updated collision state (`fm_godot_floor_state_read_before_move_and_slide`)
- **Symptom:** My character sometimes ends up in the wrong state when landing, as if it did not notice the floor correctly.
- **Failure class:** physics_collision
- **Root cause:** Floor and collision flags on a CharacterBody are results of the last move. Reading them before the move runs returns the previous update's state.
- **Fix:** move_and_slide() is what moves a CharacterBody and refreshes its collision information. Call it before reading collision results such as is_on_floor(), and before floor snapping that depends on the latest contact, so the state checks use this frame's collisions instead of stale ones.
- **Signals:** apply_floor_snap; is_on_floor; move_and_slide
- **Versions:** Reported on Godot 4.7.
- **Self-check (static):** In each CharacterBody controller, check the order of move_and_slide(), apply_floor_snap() and is_on_floor() calls within the physics step. Pass when: Collision state is read only after move_and_slide() in the same physics step, and landing transitions happen on the frame the body reaches the floor.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.7): a custom controller applied gravity, called apply_floor_snap() and then checked is_on_floor() to switch to idle, and the character ended up wrong while falling.
  - Accepted reply: move_and_slide() moves the body and updates all collision information, so it must be called before reading whether the body is on the floor when the latest information is needed.
  - The thread title notes that apply_floor_snap() seemed to ignore a SeparationRayShape3D.
- **Trade-off:** Ordering movement before checks is simple, but code that needs the state before moving must use last frame's result deliberately.
- **Sources:** [1](https://forum.godotengine.org/t/characterbody3d-apply-floor-snap-seems-to-ignore-separationrayshape3d/148866)
- **Linked challenges:** `pairs_with` `ch_godot_characterbody3d_corner_wedge`: Other CharacterBody3D collision-state problems.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A look-around camera tumbles or rolls even though pitch and yaw are clamped, because both rotations are applied to one node (`fm_camera_pitch_yaw_on_one_node_adds_roll`)
- **Symptom:** When I look around, the camera rolls or tumbles even though I limited how far it can turn.
- **Failure class:** rendering_animation
- **Root cause:** Euler rotations applied together on one node interact, so combining pitch and yaw there can introduce roll. Separating them onto a parent and child keeps each axis independent.
- **Fix:** Split look rotation across two nodes: rotate a parent pivot for yaw and the camera child for pitch, so the two rotations do not combine into roll on one node. If roll still appears, lock the roll axis (for example clamp the camera roll to zero) and keep pitch limits on the pitch node only.
- **Signals:** camera tumbles; rotation.z
- **Versions:** Reported on Godot 4.7.1.
- **Self-check (runtime):** Sweep mouse look through the full pitch and yaw range and log the camera roll each frame. Pass when: Camera roll stays at zero through the whole sweep.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.7.1): a basic camera rig tumbled through a full turn while looking around, although rotation was clamped on both the x and y axes.
  - Reply: rotate a Node3D on the X axis for pitch, and rotate the camera as its child on the Y axis for yaw.
  - The reporter fixed the tumble by clamping the camera roll (z rotation) to zero, and described that as a rough fix.
- **Trade-off:** A two-node rig is clearer and avoids roll; clamping roll hides the symptom but leaves the combined rotation.
- **Sources:** [1](https://forum.godotengine.org/t/playercamera-tumbles-when-looking-around/148576)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### An Armory3D object that is scaled down keeps its original collision size because the collider is a child that was not scaled (`fm_armory_scaled_object_keeps_old_collider_size`)
- **Symptom:** After an object splits or shrinks, it still bumps into things as if it were the old size.
- **Failure class:** physics_collision
- **Root cause:** The physics shape belongs to the collider object. If scaling is applied to a different object in the hierarchy, the collider keeps its own size.
- **Fix:** In Armory3D, scaling the visible object does not necessarily scale its collider when the collider is a child object. Apply the scale to the collider child as well, or make the collider the parent and the graphic the child so scaling the parent scales both.
- **Signals:** SetObjectScale
- **Versions:** Armory3D forum report.
- **Self-check (runtime):** Scale objects that have child colliders and draw physics debug shapes beside the visuals. Pass when: Collider debug shapes match the visible size after scaling.
- **Concrete settings & micro-insights:**
  - Armory forum thread: in an asteroids-style game, shot asteroids broke into smaller pieces, but the collision shape stayed the size of the large asteroid.
  - Accepted reply: call SetObjectScale on the child collider of the rock.
  - Another reply: a simpler setup makes the collider the parent and the graphic the child, shown at original size and after scaling by 0.5.
- **Trade-off:** Making the collider the parent simplifies scaling but changes the object hierarchy.
- **Sources:** [1](https://forums.armory3d.org/t/set-object-scale-when-modifying-the-scale-of-an-object-does-not-modify-the-collision-physics/5748)
- **Linked challenges:** `same_root_cause` `fm_scaled_collision_shape_misbehaves`: Both leave collision at the wrong size after scaling.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A Cinemachine 2D confiner keeps the camera inside the old bounds after the bounding shape or lens size changes, because its cached inner polygon is not rebuilt automatically (`fm_cinemachine_confiner_uses_stale_bounding_cache`)
- **Symptom:** After I change the level bounds or zoom the camera, the camera still stops at the old edges or shows outside the level.
- **Failure class:** rendering_animation
- **Root cause:** The confiner constrains the camera to a derived polygon cached for efficiency. When inputs to that derivation change without invalidation, the camera is constrained by outdated bounds.
- **Fix:** Cinemachine Confiner 2D computes a smaller inner polygon from the bounding shape, the camera view size and aspect ratio, and caches it. It does not rebuild that cache automatically when the input polygon points change or the polygon is scaled non-uniformly, and it does not adjust when the orthographic size or field of view changes. Call the cache invalidation method after editing the shape (InvalidateBoundingShapeCache in Cinemachine 3, InvalidateCache in Cinemachine 2) and the lens invalidation after changing the lens size. Uniform scaling, translation and rotation keep the cache valid. To switch between areas, blending between several cameras with different bounding shapes is more efficient than changing one confiner's shape.
- **Signals:** InvalidateBoundingShapeCache; InvalidateLensCache; InvalidateCache
- **Versions:** Cinemachine 2.10 and 3.1 manuals.
- **Self-check (runtime):** Change the bounding shape points, scale it non-uniformly, and change the orthographic size during play, then move the camera to each edge. Pass when: After each change, the screen edges stop at the current bounds and current view size.
- **Concrete settings & micro-insights:**
  - Cinemachine 3.1 manual: recomputing the secondary polygon is needed when the input polygon points change or the polygon is non-uniformly scaled; Cinemachine does not regenerate it automatically, and the game must call InvalidateBoundingShapeCache.
  - Same manual: when Orthographic Size or Field of View changes, Cinemachine does not automatically adjust the confiner; call InvalidateLensCache.
  - Cinemachine 2.10 manual: the same rules use InvalidateCache for both shape and lens changes.
  - Both manuals: using more cameras with different bounding shapes and blending between them is much more efficient than changing one Confiner 2D input shape, because the initial shape calculation is costly.
- **Trade-off:** Rebuilding the cache is expensive, so invalidate only when the shape or lens really changes.
- **Sources:** [1](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineConfiner2D.html) [2](https://docs.unity3d.com/Packages/com.unity.cinemachine@2.10/manual/CinemachineConfiner2D.html)
- **Linked challenges:** `pairs_with` `fm_follow_camera_smoothing_glides_in_on_spawn`: Other Cinemachine camera state that must be reset after a sudden change.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### A confined 2D camera jumps at corners of the bounding shape or hits the level edge abruptly (`fm_cinemachine_confiner_corner_jump_or_edge_overshoot`)
- **Symptom:** When the camera follows me along the edge of the level and reaches a corner, it jumps, or it stops suddenly at the edge.
- **Failure class:** rendering_animation
- **Root cause:** Confining clamps the camera position to a polygon, and clamping is discontinuous at corners and abrupt at edges unless the confiner blends the correction over time or distance.
- **Fix:** Use the Confiner 2D Damping to smooth the camera around corners of the bounding shape; higher values make the change more gradual. In Cinemachine 3, set Slowing Distance to the size of the slow-down zone at the edge, so the camera decelerates as it approaches the edge instead of stopping abruptly. Build the bounding shape from a Composite Collider 2D set as a trigger with polygon geometry, on a static Rigidbody 2D, with child colliders merged.
- **Signals:** Slowing Distance; Confiner 2D
- **Versions:** Cinemachine 2.10 and 3.1 manuals.
- **Self-check (runtime):** Move the followed target along each edge and around each corner of the confining shape while recording camera position per frame. Pass when: Camera motion stays continuous around corners and slows before reaching edges, and the screen never shows outside the shape.
- **Concrete settings & micro-insights:**
  - Cinemachine 2.10 and 3.1 manuals: Damping is applied around corners to avoid jumps; higher numbers are more gradual.
  - Cinemachine 3.1 manual: Slowing Distance is the size of the slow-down zone at the edge of the bounding shape; when the camera moves toward an edge and is within this distance, it slows down gradually until the edge is reached.
  - Cinemachine 3.1 manual recommended shape: a Composite Collider 2D with Is Trigger on and Geometry Type Polygons, its Rigidbody 2D set to Static, and child Collider2D components with Composite Operation set to Merge.
  - Padding can add a small area to zero-area polygons generated for large window sizes, so they do not become disconnected points.
- **Trade-off:** More damping and slowing make edge motion smoother but let the camera lag behind the target near edges.
- **Sources:** [1](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineConfiner2D.html) [2](https://docs.unity3d.com/Packages/com.unity.cinemachine@2.10/manual/CinemachineConfiner2D.html)
- **Linked challenges:** `pairs_with` `fm_cinemachine_confiner_uses_stale_bounding_cache`: Same Cinemachine confiner component.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Bodies connected by a physics joint, such as a wheel and its car, collide and push against each other (`fm_jointed_bodies_collide_with_each_other`)
- **Symptom:** The wheels of my vehicle keep bumping into the car body and shaking it.
- **Failure class:** physics_collision
- **Root cause:** Collision filtering by layer applies to whole categories of objects, while jointed pairs need an exception only between the two connected bodies.
- **Fix:** Bodies joined together often overlap and should not collide with each other, but collision layers are a poor fit because the vehicle may still need to collide with the wheels of other vehicles. Use a per-joint option that disables collisions between the two bodies connected by that joint, such as Avian JointCollisionDisabled, instead of global layer rules.
- **Signals:** JointCollisionDisabled
- **Versions:** Avian; fixed by PR 799, merged August 2025.
- **Self-check (runtime):** Simulate jointed assemblies such as vehicles and ragdolls and log contacts between bodies connected by a joint. Pass when: No contacts are reported between bodies connected by a joint that disables their collision, while contacts with other assemblies still occur.
- **Concrete settings & micro-insights:**
  - Avian issue 274: asked how to disable collisions between bodies connected with a joint.
  - Merged PR 799 (August 2025) added JointGraph and JointCollisionDisabled: collision layers are typically not suitable, because a car may still collide with the wheels of other cars, and custom hooks are inefficient and complicated for this common case.
- **Trade-off:** Disabling collision per joint is precise but must be set on each joint that needs it.
- **Sources:** [1](https://github.com/avianphysics/avian/issues/274)
- **Linked challenges:** `pairs_with` `fm_collision_filter_pair_not_mutual`: Layer-based collision filtering and its limits.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Collisions happen away from where sprites appear to touch because the physics body is offset from the sprite (`fm_phaser_physics_body_offset_from_sprite`)
- **Symptom:** Objects collide before they touch on screen, or miss when they look like they hit.
- **Failure class:** physics_collision
- **Root cause:** Collision uses the physics body, not the drawn sprite. If the body position, size or anchor differs from the sprite, contacts happen where the body is.
- **Fix:** Turn on physics debug drawing to see where the physics body really is compared with the sprite. If the body is offset, for example because the sprite rotates around a point away from its center, align the body with the visible sprite by adjusting the body offset or the sprite anchor.
- **Signals:** physics body is offset
- **Versions:** Phaser 2 with P2 physics.
- **Self-check (runtime):** Enable physics debug drawing and compare each body outline with its sprite during collisions. Pass when: Each physics body outline matches its visible sprite.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 109520 (Phaser pool game, accepted answer): collisions happened to the right of the displayed cue sprite because the physics body was offset from the sprite.
  - Accepted answer: enable debugging on the P2 body by passing true as the second argument when enabling the body, which shows the physics body.
- **Trade-off:** Debug drawing costs a little performance and should be off in release builds.
- **Sources:** [1](https://gamedev.stackexchange.com/q/109520)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A physics engine asserts that the world is locked when a contact callback teleports or destroys a body (`fm_physics_world_mutated_during_step_callback`)
- **Symptom:** The game crashes with an assertion that the world is locked when something is hit.
- **Failure class:** physics_collision
- **Root cause:** A physics step iterates internal structures. Changing those structures from a callback during the step would invalidate the iteration, so the engine rejects it.
- **Fix:** During a world step, including contact callbacks, the world is locked against direct structural changes. Do not destroy bodies or call a direct transform set from inside the callback. Record the request and apply it before or after the step. Impulses can be queued during the step because they are applied on the next step.
- **Signals:** IsLocked; world is locked
- **Versions:** Box2D and ports such as libGDX.
- **Self-check (runtime):** Trigger contacts that destroy or teleport bodies and run the game in a debug physics build. Pass when: No locked-world assertion occurs, and deferred destroys and teleports happen after the step.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 109585 (accepted answer): call SetTransform before or after the world step, not inside a callback, because callbacks run while the world is locked.
  - Same answer: ApplyLinearImpulse works while locked because it only registers an impulse for the next step.
  - Game Dev Stack Exchange question 27113 (accepted answer): bodies cannot be removed while the world is being simulated.
- **Trade-off:** Deferring changes delays them until the end of the step.
- **Sources:** [1](https://gamedev.stackexchange.com/q/109585) [2](https://gamedev.stackexchange.com/q/27113)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Physics objects look steppy at a high frame rate because rendering shows the latest fixed physics pose without interpolation (`fm_rigidbody_rendered_without_interpolation_stutters`)
- **Symptom:** Movement is not smooth even though the frame rate is high.
- **Failure class:** physics_collision
- **Root cause:** Rendering and physics run at different rates. Without interpolation, the renderer repeats the last physics state until the next physics step.
- **Fix:** The displayed frame rate is the update rate, but physics poses change only on fixed updates. If a rigidbody is not interpolated, rendering shows the last physics pose, so motion steps at the physics rate. Enable interpolation or extrapolation on rigidbodies that must look smooth, or raise the physics rate if the cost is acceptable.
- **Signals:** not smooth despite a high frame rate
- **Versions:** Unity Rigidbody interpolation.
- **Self-check (runtime):** Move a physics object at constant speed with interpolation off and on, and record rendered positions per frame. Pass when: With interpolation on, rendered motion advances smoothly between physics steps.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 205103 (accepted answer): the high FPS shown is Update, not FixedUpdate; enable Interpolate or Extrapolate on rigidbodies that should look smooth.
  - Same answer: interpolation uses positions from the previous two physics frames.
- **Trade-off:** Interpolation adds a small visual delay; extrapolation can overshoot.
- **Sources:** [1](https://gamedev.stackexchange.com/q/205103)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Wave 14 challenge nodes (9)

Merged from the Wave 14 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Changing maxStepHeight on the Babylon.js PhysicsCharacterController seems to do nothing because the slope limit treats the step face as too steep (`fm_babylon_character_step_height_limited_by_max_slope`)
- **Symptom:** My character cannot climb steps, and raising the maximum step height does not change anything.
- **Failure class:** physics_collision
- **Root cause:** Step climbing is gated by more than one controller setting: a surface check such as the slope limit can reject a step before the step-height allowance is applied.
- **Fix:** Check the slope limit together with the step height. In the reported Babylon.js character controller setup, maxStepHeight only took effect once maxSlopeCosine was small enough; with the slope limit too strict, the vertical face of a step is rejected as too steep before the step height is considered. Tune both values together and test on the actual stairs.
- **Signals:** maxStepHeight; maxSlopeCosine; PhysicsCharacterController; cannot walk up stairs
- **Versions:** Reported for the Babylon.js PhysicsCharacterController.
- **Self-check (runtime):** Walk the character into steps of the intended height while varying maxStepHeight and maxSlopeCosine, and record which combinations climb. Pass when: The character climbs steps up to the intended height and still cannot climb slopes meant to be too steep.
- **Concrete settings & micro-insights:**
  - Babylon.js forum thread: changing maxStepHeight on PhysicsCharacterController showed no visible difference in the playground.
  - Solution found by the reporter: maxSlopeCosine had to be small enough before maxStepHeight worked as expected.
  - An earlier reply noted that making the value extra small prevented climbing the stairs, so both extremes fail.
- **Trade-off:** Loosening the slope limit lets the character climb steps but can also let it walk up slopes that should be too steep.
- **Sources:** [1](https://forum.babylonjs.com/t/how-could-i-know-that-the-maxstepheight-in-physicscharactercontroller-works-as-expected/63939)
- **Linked challenges:** `pairs_with` `fm_babylon_character_crouch_shape_recenters_capsule`: Both tune the Babylon.js physics character controller.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Swapping the Babylon.js character controller to a shorter crouch capsule makes the character sink or hop because the shape stays centered on the character position (`fm_babylon_character_crouch_shape_recenters_capsule`)
- **Symptom:** When my character crouches, it sinks into the floor or jumps up instead of staying grounded.
- **Failure class:** physics_collision
- **Root cause:** A collision shape centered on the character position moves its bottom when its height changes, so resizing it without keeping the bottom fixed pushes the character into or off the ground.
- **Fix:** PhysicsCharacterController has no separate height setter; assign a new shape through its shape setter. The character shape is centered on the character position by default, so build the crouching capsule with the same bottom point as the standing capsule and only a lower top point, which keeps the character grounded while switching.
- **Signals:** PhysicsCharacterController; shape setter; crouch; capsule
- **Versions:** Reported for the Babylon.js PhysicsCharacterController.
- **Self-check (runtime):** Crouch and stand repeatedly on flat ground and on a slope, and log the character's feet height. Pass when: The feet stay on the ground through every crouch and stand transition.
- **Concrete settings & micro-insights:**
  - Babylon.js forum thread: asked whether the capsule height of PhysicsCharacterController could be changed, for example halved for crouching.
  - Solution: the controller exposes a setter for the shape, so any PhysicsShape can be assigned, switching between a standing shape and a crouching capsule.
  - Same reply: keep the bottom capsule point the same and lower only the top point so the character stays grounded during the transition.
- **Trade-off:** Keeping two shapes and swapping them is simple, but the swap must also check that there is room to stand up again.
- **Sources:** [1](https://forum.babylonjs.com/t/physicscharactercontroller-question/63912)
- **Linked challenges:** `pairs_with` `fm_babylon_character_step_height_limited_by_max_slope`: Both tune the Babylon.js physics character controller.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Switching a Babylon.js physics body between dynamic and animated motion to force a pose or play an effect fights the physics simulation (`fm_babylon_physics_motion_type_switching_breaks_control_or_animation`)
- **Symptom:** I try to place a physics object exactly or animate it after a hit, but it snaps back or the animation does not show.
- **Failure class:** physics_collision
- **Root cause:** A physics body has one motion mode at a time; flipping it between simulated and scripted control lets the simulation overwrite scripted changes, and a body still owned by physics can override an animation.
- **Fix:** Do not mix motion types on one body to alternate between physics and scripted control. Keep a body dynamic and steer it with forces or by setting linear and angular velocity, or keep it animated and move it by setting translation and rotation. For a hit effect, remove the projectile's physics body when the collision is detected and spawn a separate explosion effect at that place.
- **Signals:** setMotionType; PhysicsMotionType.ANIMATED; PhysicsMotionType.DYNAMIC
- **Versions:** Reported on Babylon.js 9.5.2 with Havok.
- **Self-check (runtime):** Trigger the scripted placement and the hit effect several times and watch for snapping back or missing animation. Pass when: Scripted moves hold and hit effects play fully.
- **Concrete settings & micro-insights:**
  - Babylon.js forum thread (Babylon.js 9.5.2, Havok, WebGPU): a spaceship was switched to animated motion to set its rotation exactly, then back to dynamic on the next frame.
  - Second issue: a projectile switched to animated motion and scaled up as an explosion did not show the scaling animation.
  - Solution: mixing motion types is not a good idea; use dynamic and control with forces or velocities, or animated and set translation or rotation.
  - Same solution: for the explosion, delete the projectile physics body on collision and spawn an explosion at that place.
- **Trade-off:** Dynamic control through forces is less exact than setting a pose directly; animated bodies ignore physics forces.
- **Sources:** [1](https://forum.babylonjs.com/t/some-questions-regarding-the-integration-of-physics-engines-and-custom-animation/63965)
- **Linked challenges:** `pairs_with` `fm_havok_body_count_off_by_one_releases_occupied_world`: Both concern Babylon.js Havok physics bodies.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Havok reports one fewer physics body than exist, so a physics world can be released while it still holds a body and crash (`fm_havok_body_count_off_by_one_releases_occupied_world`)
- **Symptom:** My physics scene crashes when areas are unloaded, and the body count looks one too low.
- **Failure class:** physics_collision
- **Root cause:** Cleanup logic that trusts an engine counter fails when the counter is off by one: it frees a resource that is still in use.
- **Fix:** If code decides when to release a Havok world or region from HP_World_GetNumBodies, do not trust that count on the affected Havok version: it returned one less than the real number, and an empty world reported -1. The bug was fixed upstream in the Havok repository; update to a Havok package that includes the fix, or track body counts yourself before releasing a world.
- **Signals:** HP_World_GetNumBodies; -1 bodies; released a world
- **Versions:** Reported while migrating to Babylon.js 9, before the Havok fix.
- **Self-check (runtime):** Add and remove bodies, unload regions, and compare the reported body count with the bodies actually created. Pass when: The reported count matches the real number of bodies, and unloading never releases a world that still holds bodies.
- **Concrete settings & micro-insights:**
  - Babylon.js forum thread: HP_World_GetNumBodies returned one less than the actual number of bodies.
  - The count was used to decide when physics regions are removed, so the miscount could release a world that still had one body inside, which crashes.
  - A reply reproduced it: an empty world reported -1 bodies.
  - Solution: the fix was merged in the Havok repository (pull request 35).
- **Trade-off:** Tracking bodies in game code duplicates engine bookkeeping but protects against engine counting bugs.
- **Sources:** [1](https://forum.babylonjs.com/t/havok-hp-world-getnumbodies-returns-n-1-instead-of-n/63855)
- **Linked challenges:** `pairs_with` `fm_babylon_physics_motion_type_switching_breaks_control_or_animation`: Both concern Babylon.js Havok physics bodies.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Phaser Matter physics runs too fast on 120 Hz or 144 Hz displays because its variable step clamps deltas below 16 ms (`fm_phaser_matter_runs_fast_on_high_refresh_displays`)
- **Symptom:** My physics game runs at normal speed on some computers but about twice as fast on high-refresh monitors.
- **Failure class:** physics_collision
- **Root cause:** A physics step sized from frame deltas and clamped to a minimum assumes a frame-rate range; outside that range the simulated time per real second changes with the display.
- **Fix:** On Phaser versions before 3.88, Matter used a variable step from the smallest delta of the last 60 frames, clamped to 16-33 ms, which suits 30-60 fps but runs ahead above 60 fps. Options: limit the Phaser loop to 60 fps with fps.forceSetTimeOut true and fps.target 60; make Matter use Phaser's delta with runner.isFixed true and a getDelta returning the loop delta; or turn off Matter autoUpdate and step it manually at a fixed rate. Do not enable runner.isFixed alone, because Matter then runs a fixed 60 Hz step regardless of Phaser's delta. From Phaser 3.88, Matter uses a fixed-step loop, so these workarounds are not needed. applyForce() and thrust() remain timestep dependent.
- **Signals:** Matter; 144 Hz; isFixed; forceSetTimeOut
- **Versions:** Affects Phaser 3.60 to 3.80; fixed-step Matter from Phaser 3.88.
- **Self-check (runtime):** Run the game on a 120 Hz or 144 Hz display and on a 60 Hz display, and compare how far objects move in one real second. Pass when: Physics moves at the same real-time speed on both displays.
- **Concrete settings & micro-insights:**
  - Phaser forum thread (Phaser 3.60 to 3.80): by default Matter made a variable-sized step using the minimum delta from the last 60 frames, clamped within 16-33 ms.
  - Same post: those values suit 30-60 fps, but above or below that Matter runs ahead or behind the game step rate.
  - A user reported Matter running twice as fast on some monitors; the reply explained this comes from clamping deltas below 16 ms to 16 ms.
  - Later reply: in Phaser 3.88 and after, Matter Physics uses a fixed-step update loop, so none of the workarounds should be used.
- **Trade-off:** Capping the frame rate to 60 fixes speed but gives up smoother high-refresh rendering; a fixed-step loop keeps rendering smooth but needs interpolation.
- **Sources:** [1](https://phaser.discourse.group/t/matter-physics-in-phaser-v3-60-to-v3-80/13398)
- **Linked challenges:** `same_root_cause` `fm_time_scale_speedup_stretches_physics_step`: Both change physics speed through the step size.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A dynamic Arcade Physics body resting on another dynamic body keeps making tiny jumps, and touching.down flickers (`fm_phaser_stacked_dynamic_bodies_micro_bounce`)
- **Symptom:** Boxes stacked on each other keep jittering, and the game keeps thinking the top box is landing and leaving the ground.
- **Failure class:** physics_collision
- **Root cause:** Default separation between two moving bodies can overshoot and re-separate every step, so resting contact flickers instead of settling.
- **Fix:** For stacked dynamic bodies, take over vertical separation: set body.customSeparateY = true on the upper body, and in the collider callback move the upper body so its bottom meets the lower body's top, then stop it with body.stop(). Keep the bodies dynamic if they must stay draggable.
- **Signals:** customSeparateY; touching.down; micro jumps
- **Versions:** Reported on Phaser 3.
- **Self-check (runtime):** Stack two dynamic boxes and log body.touching.down of the upper box for several seconds. Pass when: The upper box stays still and touching.down stays true while stacked.
- **Concrete settings & micro-insights:**
  - Phaser forum thread: with one static floor and two dynamic boxes, the upper box made micro jumps on the lower box, and box.body.touching.down alternated between true and false.
  - The boxes had to stay draggable by mouse, so they were dynamic bodies.
  - Solution: set customSeparateY on the upper box and, in the collider callback, reposition the upper body against the lower body's top and stop it.
- **Trade-off:** Custom separation gives stable stacks but replaces the default bounce and separation behaviour for that pair.
- **Sources:** [1](https://phaser.discourse.group/t/the-interaction-of-two-dynamic-bodies-in-arcade-physics/15264)
- **Linked challenges:** `pairs_with` `fm_phaser_physics_body_offset_from_sprite`: Both are Phaser Arcade Physics contact problems.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A player falls through PlayCanvas floor tiles that were duplicated and moved, because static bodies were moved with teleport or the player entity was rotated with lookAt (`fm_playcanvas_static_tiles_lose_collision_after_move_or_lookat`)
- **Symptom:** My character falls through floor tiles that were copied from a template and placed around the level.
- **Failure class:** physics_collision
- **Root cause:** A physics engine tracks body positions itself; moving or rotating entities through paths it does not follow leaves collision shapes where the visuals no longer are.
- **Fix:** When placing a copied tile, enable the tile, disable its collision and rigidbody, move it with entity.setPosition, then enable collision and rigidbody again. Do not use rigidbody.teleport on static rigidbodies, which caused problems in the report. Also check what rotates the player: applying lookAt to the whole player entity was the main cause of random tunnelling, and rotating the model instead fixed it. Make sure the tile creation is not triggered twice by duplicate listeners.
- **Signals:** rigidbody.teleport; lookAt; falling through the floor; static rigidbody
- **Versions:** Reported on PlayCanvas (April 2026).
- **Self-check (runtime):** Walk the player across every placed tile, including after frame-rate drops, and log falls below the floor. Pass when: The player never falls through a placed tile.
- **Concrete settings & micro-insights:**
  - PlayCanvas forum thread: floor templates with a static rigidbody and box collision were duplicated, enabled and moved, but the player kept falling through.
  - A reply warned that a newly instantiated template can sit at (0,0,0) during the first frame, and that moving an active rigidbody with setPosition can cause split and sync issues.
  - Solution by the reporter: two listeners triggered floor creation twice; tiles were placed by disabling collision and rigidbody, calling setPosition, and enabling them again, using setPosition instead of rigidbody.teleport on static bodies.
  - Same solution: the main culprit of random tunnelling was lookAt applied on the whole player entity; using the rotation of the model instead resolved it.
- **Trade-off:** Disabling and re-enabling physics components while moving costs a little setup code but keeps the physics world in sync.
- **Sources:** [1](https://forum.playcanvas.com/t/tiled-floor-collision-issue/42178)
- **Linked challenges:** `pairs_with` `fm_playcanvas_compound_setposition_every_frame_crash`: Both concern moving PlayCanvas physics bodies.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Moving a parent node by setting its position leaves a child RigidBody2D collision shape behind at the old place (`fm_godot_child_rigidbody_collision_left_behind_when_parent_moves`)
- **Symptom:** I drag an object with the mouse and it looks like it moves, but I can only click it again where it used to be.
- **Failure class:** physics_collision
- **Root cause:** Physics bodies own their transform in the physics world; moving an ancestor through the scene tree does not move the body, so visuals and collision separate.
- **Fix:** A RigidBody2D is moved by the physics engine, so setting the position of a parent node moves the visible children but leaves the rigid body and its collision where physics last placed it. Make the RigidBody2D the parent of the object, and move it by applying forces or impulses toward the target, or by setting its position through the physics body, instead of changing a parent position directly.
- **Signals:** rigid body left behind; click its last position; collision shape
- **Versions:** Reported on Godot 4.
- **Self-check (runtime):** Drag each physics object around and then click or collide with it at its new position and at its old position. Pass when: The object responds at its new position, and nothing responds at the old position.
- **Concrete settings & micro-insights:**
  - Godot forum thread: an object moved by the mouse contained a label and a rigid body with a collision shape; the visuals moved, but something not shown in the node list was left behind.
  - Follow-up: after moving the object, it could not be clicked again except at its last position.
  - Solution by the reporter: rebuilt the node with the rigid body as the parent and applied forces relative to the mouse position instead of changing the position directly.
- **Trade-off:** Moving rigid bodies with forces follows physics correctly but is less exact than setting a position.
- **Sources:** [1](https://forum.godotengine.org/t/when-i-move-my-objects-something-doesnt/148334)
- **Linked challenges:** `pairs_with` `fm_playcanvas_static_tiles_lose_collision_after_move_or_lookat`: Both leave collision behind when objects are moved outside the physics engine.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Pixel-perfect collision gives wrong results after rotation because the sprite position is treated as the top-left corner in one place and the centre in another (`fm_pixel_perfect_collision_origin_center_vs_top_left`)
- **Symptom:** My pixel collision works for unrotated sprites but hits the wrong pixels once sprites rotate.
- **Failure class:** physics_collision
- **Root cause:** A transform matrix maps pixels correctly only if drawing and collision agree on which point of the sprite its position describes.
- **Fix:** Decide whether a sprite's position means its centre or its top-left corner, and use that choice in both drawing and collision transforms. Tutorial transforms that translate by the origin assume the position is also the rotation origin, usually the centre. If the position is the top-left corner and the origin is only the rotation centre, the transform must translate to the origin, rotate, and translate back. Centre-based positions are usually simpler once rotation is involved, because the axis-aligned bounds of a rotated sprite no longer start at the top-left corner.
- **Signals:** pixel-perfect collision; origin; top-left
- **Versions:** Reported on MonoGame.
- **Self-check (runtime):** Rotate and scale sprites through many angles and compare pixel-perfect hits with the visible overlap. Pass when: Pixel-perfect collisions match the visible overlap at every rotation and scale.
- **Concrete settings & micro-insights:**
  - MonoGame community thread: pixel-perfect collision for rotated, scaled and moved sprites worked only with an extra translation by the positive origin, unlike the transform shown in tutorials.
  - Solution: in most systems the rotation origin is also the point the position is relative to; the reporter used the position as the top-left corner of the unrotated sprite and the origin only as the rotation centre.
  - Same reply: it is a choice between centre and top-left coordinates, and most people use centre coordinates for position when rotation is involved.
- **Trade-off:** Switching to centre coordinates changes drawing offsets across the project.
- **Sources:** [1](https://community.monogame.net/t/question-about-pixel-perfect-collision-detection-using-matrix-transforms/20206)
- **Linked challenges:** `pairs_with` `ch_godot_snap_vertices_rotated_pixel_art`: Both concern rotated sprite coordinates.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

## Subdomain Synopses & Meta-Thoughts

Category-level synthesis written by the subdomain leads and domain stewards over the Wave 3 worker findings. Each synopsis explains the recurring mechanism behind a group of challenges; each meta-thought records the design principle or process lesson that follows. Hypotheses are labelled and remain untested until a playtest or field report confirms them.

### Combat: hitboxes, frame data, sweeps, hit registration

**Nodes:** `ch_hitbox_hurtbox_separation`, `ch_attack_phase_frame_data`, `ch_melee_swept_hit_detection`, `ch_multi_hit_registration_priority`, `ch_extended_hurtboxes_disjoint`, `ch_client_reported_hit_validation`

Combat fairness bugs are mostly mismatches between what the player sees and what the simulation samples. The recurring root causes are (1) one collider doing movement, hurt and hit duty, (2) hitboxes sized or timed against the wrong visual (a wrist sphere lagging behind a claw trail; a dagger box twice the blade that stays active after the poke), and (3) sampling a moving shape only at the end of a physics step. The late sample is what reverses knockback in the Godot 4.5.1 thread: the hitbox is already behind the enemy when the overlap is reported, so direction must come from the sweep contact point, not the current transform. Shipped sweep code (Darktide action_sweep, Roblox ClientCast, Project M capsules) all sweep from the previous pose to the current one and force the end of the damage window to be included, and all keep a per-activation hit set so one swing does not damage the same target every frame.

**Meta-thought:** Treat hit detection as a swept volume over a frame-counted active window, with explicit rules for who has already been hit and which overlapping hitbox wins. Separate the three shapes (body, hurtbox, hitbox), author hurtbox changes per frame (extended on committed attacks, shrunk on evasive ones), and expose a frame-stepping debug view. When detection runs on the client for responsiveness, the server still checks origin, hit position, static line of sight, fire rate and action state. Hypothesis, untested here: the same 'sample the contact, not the current pose' rule should apply to projectile hit direction.

### Combat timing: hitstop, input buffering, cancels, parries

**Nodes:** `ch_hitstop_scope_and_duration`, `ch_combat_input_buffer_windows`, `ch_animation_cancel_windows`, `ch_parry_iframe_windows`, `ch_attack_phase_frame_data`

Timing systems fail when one clock is reused for things that must run on different clocks. Global time scale 0 freezes sparks, shake and other players; in Godot, setting AnimationPlayer speed to 0 refires a method-track key on the frozen frame, so an animation that calls hit code can freeze itself forever. Input frozen with the fighters eats the buffered follow-up of a 10-frame heavy hit. Buffers fail in the other direction: consuming at the last valid frame feels sluggish, a single window across actions makes dodges feel ignored (attacks tolerated 6-8 frames, dodges 3-4), and the same frame count feels different on keyboard and gamepad. Parry windows span from 5 frames (mashable unless there is a lockout) to 30 frames; Sekiro starts at 12 frames and shrinks toward 4 or 0 when the guard is released repeatedly, clearing after 30 frames or a successful deflect.

**Meta-thought:** Give each timing concern its own clock and its own restore rule: participant-only freezes measured in 60 Hz frames with a cap, an input buffer that keeps reading during freezes, per-action buffer windows consumed at the earliest valid moment, and authored cancel windows. Express durations in frames at a stated tick rate, and state the startup counting convention, because communities disagree on whether startup includes the first active frame.

### Game AI: decision architectures and library semantics

**Nodes:** `ch_ai_brain_architecture_choice`, `ch_behavior_tree_tick_and_abort_semantics`, `ch_utility_ai_oscillation_commitment`, `ch_goap_planning_cost_and_handover`

The measured comparison on one boss (vidar.games, 1,000 seeded fights per library) found that outcome gaps came from authored habits, not from the brain type: GOAP and HTN held on to old plans, utility skipped poor attacks and rarely rested, and a gap under 4 points was seed luck. Library semantics add hidden tick delays: NPBehave condition handover starts 91% of bites one tick late; a sequencer without memory restarts 'retreat, then rest' every tick (46% of rests cut short versus 15-23%); CrashKonijn GOAP coasts two ticks after every action; a planner that builds the whole action tree and copies sets costs about 889 microseconds and about 0.5 MB of garbage per tick. Utility selectors that switch only when the best beats the current by 0.1 never rest if scores are small (rest 1% of the fight versus about 4%).

**Meta-thought:** Choose the brain for authoring and debugging, then tune commitment, cooldowns, approach distance and replanning. Benchmark with many seeded fights before ranking architectures. Inspect each library's tick and abort semantics, because a one-tick handover delay or a memoryless sequence changes behaviour more than the architecture label. Decision latency matters too: an LLM choosing boss moves won 57% when answers were replayed instantly and 6% with its real delay of about a second.

### Game AI: local avoidance and crowds

**Nodes:** `ch_local_avoidance_rvo_orca_deadlocks`, `ch_crowd_avoidance_sampling_defaults`

Avoidance failures split into oscillation, corner deadlock and crowding. Original velocity obstacles oscillate because each agent dodges fully; RVO splits the dodge but reciprocation can fail with three agents. ORCA keeps passing sides and can deadlock at corners. Weights of 0.1 settle slowly but stably, 0.9 oscillate, and weights summing below 1.0 never fully resolve a collision and then veer sharply. Substepping avoidance between movement steps, starting weights low and ramping to 0.5, damps flicker. In practice, a manually controlled unit stuck in followers was fixed by setting rvoController.velocity so others treat it as manually controlled, and one developer replaced RVO with zero-friction physics so hundreds of agents could pass doors.

**Meta-thought:** Diagnose the failure class before tuning. Anticipatory avoidance is polite in open space but fragile in funnels and for player-controlled agents; physical sliding is robust in crowds but less polite. Stationary blockers belong in navmesh carving, moving ones in local avoidance, and local avoidance cannot escape traps.

### Game AI: perception, reaction, group pacing, telegraphs

**Nodes:** `ch_perception_stimulus_memory_decay`, `ch_perception_query_budget`, `ch_ai_reaction_time_fairness`, `ch_attack_ticket_group_pacing`, `ch_boss_telegraph_fairness`

Perception problems are structural or budgetary. Structurally, a shared blackboard of flags loses ownership, and one decay curve for sight and sound made enemies forget a seen player in about three seconds ('goldfish memory'); typed stimuli with per-type decay (audio fast, visual slow, confirmed position slowest) and a confidence float fixed perceived intelligence. Budget-wise, registering 700 actors as sight stimuli for 30 AIs with a 1 ms time slice produced 30k out-of-range sight queries and slow reactions; sight was designed for hostiles, not points of interest. Fairness is tuned in time: human simple reactions are about 0.2 s and go/no-go about 0.4 s; lethal boss windups need 450-700 ms for mobile, with an extra 100-150 ms for touch; group fights stay readable when enemies must claim attack tickets.

**Meta-thought:** Split perception into stimulus collection, awareness evaluation and alert state, keep stimuli typed, and register only what must be perceived. Then tune the time the player gets: reaction delay, telegraph length by input device, distinct warning shapes per attack family, damage that ends when the visual ends, and ticket limits so groups do not all strike at once.

### Camera: collision, occlusion and smoothing

**Nodes:** `ch_spring_arm_camera_wall_clipping`, `ch_spring_arm_collision_smoothing`, `ch_camera_jitter_misattributed_motion_blur`, `ch_roblox_poppercam_occlusion`, `ch_camera_follow_interpolated_target`

Camera clipping is usually a geometry mismatch: the collision probe follows the spring arm, but the camera sits off to the side (over-the-shoulder), or the frustum extends past the camera point. Fixes move the arm origin back inside the capsule and apply the shoulder offset as Socket Offset, thicken camera-only wall collision by about 0.01-0.1 m, or replace SpringArm3D with a sphere cast. Godot SpringArm3D margin did nothing until a shape was assigned, and assigning a shape changed behaviour. Corner pops come from instant shortening; smooth only when arm length drops abruptly. Some 'camera jitter' is motion blur. With physics interpolation, a camera that follows the tick position disagrees with the drawn pose, which is nearly invisible at 60 Hz and a tremble at 90-144 Hz or on phones; interpolating a rig that already smooths every frame adds lag.

**Meta-thought:** Separate three camera problems that look alike: collision geometry (probe versus actual camera volume), collision response (snap versus smooth), and sampling (which transform the camera follows). Diagnose rendering effects such as motion blur before rewriting camera code. Roblox Poppercam's hard versus soft limits are a useful reference design: near-plane intersection is corrected immediately, mere occlusion only under conditions.

### Camera: comfort, lock-on, 2D follow, shake

**Nodes:** `ch_camera_comfort_motion`, `ch_lock_on_target_switching`, `ch_2d_camera_deadzone_lookahead`, `ch_2d_camera_vertical_jump_stability`, `ch_screen_shake_trauma_curve`

Camera comfort and readability come from not moving the camera for motion the player did not ask to see. 2D cameras handle axes separately: Tiny Thor smooths X by dividing distance by 32 and Y by 16, and moves vertically only when grounded, with panic lines for jumps and falls; Rastan, Rayman and Sonic use vertical windows sized around jump height. Dead zones and look-ahead have concrete tested values (a 128 px view: dead zone +-22 px by +-18 px, look-ahead 32 px). Lock-on flicker came from cycling inside OnLook, which fires whenever the stick changes; discrete left/right actions, a cooldown, and the smallest signed angle on the requested side within 90 degrees fixed it. Shake driven by raw trauma and fresh random offsets jitters; trauma squared times smooth noise, applied as a visual offset, reads as impact.

**Meta-thought:** Make camera motion event-driven and axis-specific rather than a continuous lock to the player, and keep cosmetic motion (shake) as a removable offset. Offer comfort settings: wider FOV, motion blur and head bob off, reduced shake, horizontal camera speed higher than vertical for lock-on.

### Physics and character controllers: timestep, platforms, ragdolls

**Nodes:** `ch_fixed_timestep_spiral_guard`, `ch_godot_character_platform_velocity`, `ch_roblox_moving_platform_momentum`, `ch_character_on_descending_platform_jitter`, `ch_ragdoll_explosion_jitter_guards`, `ch_unity_character_controller_tuning`, `ch_floating_character_corner_climb`

Engine-specific character bugs cluster around moving platforms and update order. Jolt CharacterVirtual jitters sideways on a diagonally descending platform because PhysicsSystem::Update and CharacterVirtual::Update run at different times and gravity is added unconditionally to ground velocity; moving gravity to the airborne branch delays gravity one frame and can unsupport the character on rotating platforms. Rapier kinematic characters bounce and dip into vertically moving platforms and can fall through. Roblox Humanoids do not inherit platform velocity on jump, and AssemblyLinearVelocity omits platform velocity when the platform has a different network owner. Godot ignores platform velocity when the platform layer is not in platform_floor_layers, and forum advice is to use AnimatableBody3D platforms. A Bevy tnua 'corner climb' was caused by rotating the player body, which changed its up vector. Ragdoll explosions come from interpenetrating constrained bodies; jitter comes from not sleeping, small joint limits and missing projection.

**Meta-thought:** For character controllers, record the update order of platform motion, character update and gravity, and test moving platforms while standing still, walking, and jumping off. Check layer masks and body types before writing custom carry code. Guard the timestep against stalls (clamp delta, cap substeps, reset on tab return) and guard ragdolls against initial overlap, small limits and unbounded velocity. Several fixes trade one artifact for another, so keep the trade-off with the fix.

### D06.1 Combat, Weapons & Hit Detection

**Nodes:** `ch_hitbox_activation_frame_event_data`, `ch_fighting_default_boxes_and_attack_levels`, `ch_godot_shape_cast_initial_overlap_ignored`, `ch_melee_trace_between_sockets_and_frames`, `ch_multi_hit_moves_interval_and_shared_hit_index`, `ch_post_hit_protection_wakeup_throw`, `ch_roblox_melee_hit_server_validation`

Combat hit detection failures split into timing source, sweep geometry and hit bookkeeping. AFT (Unreal fighter template) stores moves as fixed 60 Hz simulation frames, and a hitbox event runs on every frame of [StartFrame, StartFrame + Duration); Quinn's heavy punch is 28 frames with its hitbox on frames 11 to 15. Unity animation events fire only from the highest-weight clip in a Blend Tree and can be skipped when a low frame rate or transition jumps past the event frame, so damage windows should come from frame data, not callbacks. Active windows are short: usually about 1-4 active frames in a move of about 30 frames. Sweeps have their own hole: Godot cast_motion ignores shapes the query shape already overlaps, so a swing starting inside a target needs a collide_shape or zero-length shapecast at the start pose. Socket traces run from previous-frame to current-frame socket positions; ShapecastHitbox advises against server-side use because it can be taxing. Multi-hit moves use a shared HitIndex with HitCount and MultiHitInterval (default 4 frames at 60 Hz). Protection is state: AFT backdash invulnerability on frames 1 to 7, wakeup invulnerability after KnockdownFrames, throw protection after hit or block stun. Roblox validation defaults in Hitbox Plus: max latency 0.2 s, duplicate and target cooldown windows off by default, example max distance 14 studs, history 0.25 s; distance measured from a client-supplied attacker position must be replaced by the server's own position.

**Meta-thought:** The recurring mistake is letting a presentation system own gameplay truth: animation events own hit windows, overlap callbacks own hit counts, and the client owns the attacker's position. Each one works until timing, blending or a hostile client changes the schedule. A combat steward should ask what clock owns the window, what query covers the start pose as well as the motion, and which side supplies every position used in a check.

### D06.2 Inventory, Crafting & Economy Logic (duplication and trading)

**Nodes:** `ch_trade_leave_before_save_duplication`, `ch_trade_snapshot_restore_and_parallel_actions`, `ch_double_login_and_server_transfer_rollback_dupe`, `ch_roblox_trade_nan_and_invalid_arguments`, `ch_roblox_cross_server_trade_transaction`, `ch_trade_offer_change_resets_confirmation`, `ch_trade_commit_idempotency_and_disconnect`

Duplication almost always comes from two copies of state or two saves racing. Roblox docs describe a trader who sends an item and leaves, whose save fails, and who rejoins with the original item while the receiver keeps it; the fix is validation before any trade write, transaction-like commits and reverting all changes if any part fails. MU Online dupes used trade cancel restoring an inventory snapshot after jewels were packed during the trade, double login, and a held old connection during a server change whose later close overwrote the newer save. Diablo 2 trades acted on a duplicate inventory so cancel could restore it, and abnormal closure left that copy behind. NaN bypasses type, range and inventory checks because every comparison with NaN is false; math.isfinite rejects it. Accord (MIT, beta) makes cross-server trades durable with a saved intent id, a recorded commit or abort, and status lookup after lost replies; its two-server trades had a standard median of 2.40 s and 95th percentile 2.80 s, and crash tests kept all 18 unique items exactly once. Scam resistance is snapshot-bound confirmation: changing an offer clears confirmations, and Accord's prepare step reserves exact terms with a default 20 s decision window. Commits must happen once, with idempotency keys and a defined disconnect policy (grace period commonly 30-120 s).

**Meta-thought:** Trade security is a state-ownership problem before it is a validation problem. Every dupe found here had a moment where an older or parallel copy of an inventory could become the saved truth: a cancel snapshot, a second login, a stale connection, a failed save after leaving. The durable pattern is reserve in place, decide once under a saved id, and make every exit path release or complete the reservation explicitly.

### D06.3 NPC AI, Behavior Trees, FSMs & Pathfinding (Godot navigation agents)

**Nodes:** `ch_godot_navagent_desired_distance_overshoot`, `ch_godot_navagent_finished_vs_reached_unreachable`, `ch_godot_navagent_height_offset_reachable`, `ch_godot_navagent_corner_cutting_stuck`, `ch_godot_navagent_avoidance_pushes_off_path`, `ch_godot_navagent_map_change_repath`, `ch_godot_navagent_update_contract_jitter`

Godot NavigationAgent problems are mostly threshold and contract problems. path_desired_distance and target_desired_distance default to 1.0 m in 3D; too high skips waypoints and can leave the mesh, too low makes a fast agent overshoot and loop. Distance per physics frame is speed divided by tick rate and must stay under the acceptance radius. navigation_finished means the path ended, while target_reached means the agent came within target_desired_distance; if the target is unreachable, navigation finishes at the last waypoint, so finished=true with target_reached=false and target_reachable=false is expected. path_height_offset is subtracted from path positions, including the final position used by is_target_reachable. Corner sticking comes from a navmesh baked for a thinner body: the agent radius (default 0.5) only sizes avoidance, and issue #60354 saw a 0.5 radius enemy on a mesh baked at 0.9 cut corners, while lowering target_desired_distance to around 0.2 made it stuck. Avoidance knows nothing about the navmesh; path_max_distance (default 5.0 m in 3D) triggers a repath when pushed off the path. Agents reload paths when the map changed, and a path queried before map synchronization can be empty. Calling get_next_path_position after finishing jitters a standing agent, and calling it from waypoint_reached can recurse infinitely.

**Meta-thought:** Most 'stuck agent' reports are really a mismatch between three radii: the baked clearance, the body's collision radius, and the acceptance distances scaled by speed per tick. Add the version-dependent meaning of finished versus reached, and the diagnosis becomes a short checklist instead of trial and error. Avoidance should be treated as a separate steering layer that can push agents off the very mesh the path assumes.

### D06.5 Cameras, Aim & Framing (agent-directed cinematic cameras)

**Nodes:** `ch_cinematic_camera_support_motion_limits`, `ch_cinematic_operator_body_motion`, `ch_cinematic_whip_pan_and_pan_stutter`, `ch_cinematic_cut_continuity_rules`, `ch_cinematic_shot_size_lens_framing`

BloodGrip (MIT, runs only inside a Bloodshot checkout) turns camera direction into checkable rules. It measures takes 60 times a second against support limits: dolly travel 2.6 m/s, 4.5 m/s^2, 40 m/s^3; shoulder 7.0, 9.0, 155; generic camera 6.0, 8.0, 95 with turn 120 deg/s, 500 deg/s^2, 4800 deg/s^3; whips get 420 deg/s, 2300 deg/s^2, 26000 deg/s^3 inside declared stretches. Jolts are judged over one 24th of a second so finer sampling does not make a move look worse. Handheld motion comes from recordings played by ground covered; a walk is 1.2 to 1.5 m/s and a run 4 to 5 m/s, and 4 s of running needs 16 to 18 m. Whips swing slightly past and settle for 0.5 s, needing about 0.55 s for 60 degrees, 0.85 s for 120 and 1.1 s for 180. Pan stutter uses the seven-seconds-per-picture-width rule at 24 fps (168 steps, 1.2x allowance), ignores stutters under 0.4 s, and is skipped from 47 fps. Cut checks flag crossing the line, near-identical frames, less than about 30 degrees or no skipped shot size (29.0 degrees, 1.4 rungs), mismatched eyelines and reversed direction; the checker matched the original tool on 214 cuts.

**Meta-thought:** The transferable idea is not the Blood language but the separation of planned move, body motion and edit, each with its own checks, plus sampling rules that make verdicts independent of frame rate. Those checks only need camera poses over time and actor positions, so an engine-agnostic validator could sample any engine's cutscene camera at 60 Hz and apply the same limits, provided limits are treated as believability guides rather than hard rules.

### Wave 7 Physics and collision failures (physics_collision)

**Nodes:** `fm_collision_filter_pair_not_mutual`, `fm_overlap_event_missing_body_or_monitor`, `fm_roblox_touch_requires_physics_motion_and_cantouch`, `fm_spatial_query_filter_or_length_misses`, `fm_arcade_physics_pair_never_registered`, `fm_roblox_floor_missing_for_client_or_streamed_out`, `fm_swept_motion_check_disabled_or_missing`, `fm_speculative_ccd_ghost_hits`, `fm_character_velocity_scaled_by_delta_twice`, `fm_acceleration_integrated_without_half_term`, `fm_physics_damping_depends_on_tick_rate`, `fm_arcade_fixed_step_stutters_on_high_refresh`, `fm_scaled_collision_shape_misbehaves`, `fm_spawn_overlap_depenetration_launch`, `fm_roblox_humanoid_state_change_ignored`, `fm_roblox_hipheight_rig_formula_mismatch`, `fm_roblox_humanoid_disabled_state_machine_side_effects`, `fm_pooled_physics_body_keeps_velocity`, `fm_roblox_path_compute_failure_unhandled`, `fm_roblox_moveto_times_out_or_path_blocked`, `fm_roblox_path_costs_links_and_client_targets`

Across engines, most physics glitches a creator would see are silent prerequisites rather than crashes. Collision and overlap only happen when both sides' filters admit the pair, when overlap reporting is enabled (Unity triggers need a Rigidbody on one side; Godot contact_monitor defaults to false and max_contacts_reported to 0), and when contact comes from simulation rather than a scripted CFrame move. Queries add their own limits: Roblox rays stop at the direction vector's length (max 15,000 studs) and skip CanQuery false non-collidable parts. Tunneling is the same discrete-sampling mechanism everywhere; engines differ in which pairs their continuous modes sweep (Unity Continuous sweeps only static or kinematic colliders). Frame-rate dependence comes from scaling by the wrong time base: Godot move_and_slide already applies delta, accelerated motion needs the half acceleration dt squared term, and Godot damping is multiplied per tick. Spawn launches come from deep initial overlap turned into separation velocity, and Godot ignores scaled collision shapes. Roblox Humanoid state changes only work on the network owner, SetStateEnabled does not replicate, and HipHeight means different things for R15 and R6. Pooled rigidbodies keep their velocity through deactivation. Roblox path requests fail past 3,000 studs or 20,000 nodes or on impossible agent parameters, and MoveTo gives up after 8 seconds.

**Meta-thought:** The checks that catch most of these: a static audit of filters, flags, velocity resets and delta usage, plus a two-frame-rate replay and a spawn-overlap query at runtime.

### Wave 8 Physics and collision failures (physics_collision)

**Nodes:** `fm_coyote_window_reopens_after_jump`, `fm_godot_jolt_kinematic_frozen_contacts_not_reported`, `fm_godot_jolt_raycast_face_index_unavailable`, `fm_godot_jolt_single_body_joint_limits_inverted`, `fm_godot_move_and_collide_sticks_on_angled_contact`, `fm_moving_platform_not_synchronized_with_physics`, `fm_overlap_callback_repeats_while_touching`, `fm_phaser_group_created_body_friction_defaults_zero`, `fm_phaser_tiles_placed_later_not_collidable`, `fm_physics_backend_change_alters_tuned_behavior`, `fm_roblox_adaptive_stepping_changes_simulation_stability`, `fm_same_frame_hits_collapsed_to_one`, `fm_unity_navmesh_agent_offmesh_link_never_completed`, `fm_unity_navmesh_agent_setup_prevents_movement`

Recurring principles: physics backends and versions change silent defaults (contact reporting, query metadata, joint frames, solver and step rate), so a switch is a gameplay change; container defaults differ from standalone defaults (Phaser group friction); setup calls that mark only existing objects leave later objects unconfigured (runtime tiles); callbacks are level-triggered or per-event, so one-shot and per-instance logic needs guards or loops; movement helpers differ in collision response (move_and_collide stops, move_and_slide slides); navigation agents stall when control is handed off without completion or when another component drives the same transform.

**Meta-thought:** Most of these are caught by three automated checks: replay recorded reference runs after any physics backend, version or stepping change; run scripted movement tests (diagonal wall push, moving-platform ride, ledge coyote, stairs) and measure drift or stops; and log NPC path status and link state over time to catch permanent waits.

### Wave 10 Rendering and animation failures (rendering_animation)

**Nodes:** `fm_roblox_slim_lod_offset_on_large_partial_model`, `fm_follow_camera_holds_freed_target_after_reload`, `fm_follow_camera_smoothing_glides_in_on_spawn`, `fm_unity_humanoid_avatar_invalid_or_not_tpose`, `fm_unity_mesh_compression_quantizes_skin_weights`

Rendering and animation failures here come from a stand-in, reference or stored value that no longer matches the real object. A large SLIM model that is partly streamed shows a level-of-detail stand-in that can sit away from the real parts. A persistent follow camera keeps a freed target after reload, and a smoothed camera interpolates from an old position after spawn. Unity humanoid animation depends on a valid Avatar mapping and a T-pose, and mesh compression can round skin weights to coarse steps.

**Meta-thought:** Validate references and representations at transitions: after reload or respawn check the camera target is valid and settled, check humanoid Avatars are valid and in T-pose, compare compressed skin weights with an uncompressed import, and check SLIM models are small enough to stream in whole.

### Wave 11 Rendering and animation failures (rendering_animation)

**Nodes:** 

Follow-camera failures after respawn or teleport split into two mechanisms already recorded for Godot: the camera keeps a destroyed target, and a damped camera glides from its old position. The Cinemachine captures match both, so they were folded in as Unity variants: reassign the Follow target or reuse the player, and notify cameras of a warp with OnTargetObjectWarped or PreviousStateIsValid = false.

**Meta-thought:** After every respawn, reload or teleport, compare the camera target with the live player and check that the camera is at the target within a frame or two.

### Wave 12 Physics and collision failures (physics_collision)

**Nodes:** `fm_avian_child_colliders_not_supported`, `fm_avian_transform_sync_denormalizes_rotation`, `fm_playcanvas_compound_setposition_every_frame_crash`

Physics integrations break when child colliders ignore hierarchy, transform sync drifts from normalized rotations, or system update order changes leave compound shapes dirty.

**Meta-thought:** Draw colliders while moving parents, run debug builds for normalization asserts, and move compound bodies by setting position.

### Wave 13 Physics and collision failures (physics_collision)

**Nodes:** `fm_godot_floor_state_read_before_move_and_slide`, `fm_armory_scaled_object_keeps_old_collider_size`

Movement and collision bugs come from reading state at the wrong time or scaling only the visible object: floor state read before the move, and a scaled object whose child collider keeps the old size.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 13 Physics and collision failures (physics_collision)

**Nodes:** `fm_jointed_bodies_collide_with_each_other`, `fm_phaser_physics_body_offset_from_sprite`

Jointed bodies collide with each other, and a Phaser body offset from its sprite makes contacts happen away from the visible overlap.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 13 Rendering and animation failures (rendering_animation)

**Nodes:** `fm_cinemachine_confiner_uses_stale_bounding_cache`, `fm_cinemachine_confiner_corner_jump_or_edge_overshoot`, `fm_procedural_tile_normals_missing_neighbour_border`, `fm_heightmap_quad_diagonal_split_shows_grid`

A Cinemachine confiner keeps an old cached inner polygon after the shape or lens changes, and corners jump unless damping is set.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 13 Physics and collision failures (physics_collision)

**Nodes:** `fm_physics_world_mutated_during_step_callback`, `fm_rigidbody_rendered_without_interpolation_stutters`

Physics worlds reject structural changes made during a step, and uninterpolated rigidbodies look steppy between fixed updates.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 14 Physics and collision failures (physics_collision)

**Nodes:** `fm_babylon_character_step_height_limited_by_max_slope`, `fm_babylon_character_crouch_shape_recenters_capsule`, `fm_babylon_physics_motion_type_switching_breaks_control_or_animation`, `fm_havok_body_count_off_by_one_releases_occupied_world`, `fm_phaser_matter_runs_fast_on_high_refresh_displays`, `fm_phaser_stacked_dynamic_bodies_micro_bounce`, `fm_playcanvas_static_tiles_lose_collision_after_move_or_lookat`

Character and body tuning depends on related settings and on who owns the transform: Babylon.js step height only works when the slope limit allows it, crouch shapes must keep the bottom point, mixed motion types fight the simulation, and Havok body counts can be off by one. Phaser Matter ran fast on high-refresh displays before fixed-step updates, stacked dynamic bodies jitter, and PlayCanvas static tiles lose collision when moved or rotated outside physics.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 14 Physics and collision failures (physics_collision)

**Nodes:** `fm_godot_child_rigidbody_collision_left_behind_when_parent_moves`, `fm_pixel_perfect_collision_origin_center_vs_top_left`

A child rigid body stays behind when its parent is moved by setting position.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 41 domain synopsis: D06

D06: Movement and collision fail when a convenience API is expected to do more than its documented job.

**Domain meta-thought (steward-D06):** Write boundary tests around each movement helper: who simulates it, when its result is ready, and what stops or blocks motion.

### Wave 41: Roblox constraints, ownership and NPC movement (syn_D06_6_w41)

*D06.6 Movement Feel, Vehicles & Traversal; synthesized for lead-D06-6 and steward-D06.*

Roblox features often apply only in a specific context. Connecting a mechanism to an anchored part changes where it is simulated, spring limits stop motion without bouncing, and automatic jumping enabled for player characters does not make non-player characters jump. Each fix uses an explicit mechanism: an unanchored assembly where possible, a second constraint for bouncing ends, and scripted jumps from path waypoints.

**Setup conditions:** roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_constraint_to_anchored_part_disables_local_simulation`, `ch_roblox_spring_constraint_limits_stop_without_bounce`, `ch_roblox_npc_autojump_does_not_work`.

**Backlog assignments:** `D06.6-005`, `D06.6-009`.

**Meta-thought:** Ask who or what a convenience feature applies to, such as player versus NPC or server versus client, before relying on it.

**Hypotheses:** Untested: testing NPC movement under simulated latency would reveal whether ownership problems are being mistaken for navigation problems.

### Wave 41: Collision responses, movement helpers and physics timing (syn_D06_4_w41)

*D06.4 Character Controllers, Collision & Physics Stability; synthesized for lead-D06-4 and steward-D06.*

Short helper calls do less than their names can suggest. A Phaser process callback must explicitly return true, moveTo sets a velocity without tracking or stopping, and pushable set to false does not make a body immovable. Final movement deltas are available only after the physics step finishes. Babylon.js teleportation blocks rays only with the meshes configured as blockers, so walls can otherwise be targeted through.

**Setup conditions:** babylon (9.40.0), phaser (4.3.0).

**Nodes:** `ch_phaser_collision_process_callback_missing_return`, `ch_phaser_moveto_does_not_track_or_stop`, `ch_phaser_final_physics_delta_read_too_early`, `ch_phaser_pushable_false_is_not_immovable`, `ch_babylon_vr_teleport_ray_passes_through_walls`.

**Backlog assignments:** `D06.4-022`.

**Meta-thought:** Read the return value and timing contract of a helper, not only its name. Add a boundary test: missing return, moving target, within-frame timing, and an obstacle between start and target.

**Hypotheses:** Untested: a shared obstacle-blocking test could cover both NPC line of sight and VR teleport targeting.

### Wave 41 cross-domain links

- `ch_roblox_constraint_to_anchored_part_disables_local_simulation` (D06) **pairs_with** `fm_roblox_anchor_resets_network_ownership` (D12): Anchoring changes which machine simulates the object.
- `ch_roblox_constraint_to_anchored_part_disables_local_simulation` (D06) **requires** `ch_roblox_network_simulator_repeatable_bad_connection_tests` (D14): Use repeatable network conditions to verify the responsiveness fix.
- `ch_roblox_spring_constraint_limits_stop_without_bounce` (D06) **pairs_with** `ch_spring_secondary_motion` (D09): Another use of springs where motion at the end of a range matters.
- `ch_roblox_spring_constraint_limits_stop_without_bounce` (D06) **pairs_with** `ch_raycast_vehicle_suspension_teleport_damper_kick` (D03): Related vehicle suspension behavior.
- `ch_roblox_npc_autojump_does_not_work` (D06) **pairs_with** `ch_roblox_pathfinding_computed_while_character_falling` (D07): Both concern NPC path following around vertical changes.
- `ch_phaser_moveto_does_not_track_or_stop` (D06) **pairs_with** `ch_pickup_magnet_radius` (D10): Both implement object movement toward a target with an arrival condition.
- `ch_phaser_final_physics_delta_read_too_early` (D06) **pairs_with** `fm_web_physics_step_once_per_animation_frame` (D05): Both depend on when the browser physics step runs relative to game updates.
- `ch_babylon_vr_teleport_ray_passes_through_walls` (D06) **pairs_with** `ch_vr_teleport_arc_targeting` (D18): General rules for valid teleport destinations.
- `ch_babylon_vr_teleport_ray_passes_through_walls` (D06) **pairs_with** `fm_babylon_snap_turn_breaks_after_teleport_with_empty_floormeshes` (D18): Check floor configuration when setting up teleport blockers.

### Wave 42 domain synopsis: D06

D06: Movement and collision fail when a convenience API is expected to do more than its documented job.

**Domain meta-thought (steward-D06):** Write boundary tests around each movement helper: who simulates it, when its result is ready, and what stops or blocks motion.

### Wave 42: Movement helpers that act only under documented conditions (syn_D06_6_w42)

*D06.6 Movement Feel, Vehicles & Traversal; synthesized for lead-D06-6 and steward-D06.*

Movement helpers fail quietly when a condition is missing. VehicleSeat drives only motors joined rigidly to the seat, ClimbController needs a climb sensor detecting a surface, Arcade drag applies only when acceleration is zero, a Roblox tween is cancelled by another tween on the same property, and Babylon.js parabolicCheckRadius is a forward offset rather than a maximum distance.

**Setup conditions:** babylon (9.40.0), phaser (4.3.0), roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_vehicleseat_ignores_hinge_connected_wheels`, `ch_roblox_climbcontroller_needs_climb_sensor`, `ch_phaser_arcade_drag_ignored_while_accelerating`, `ch_roblox_tween_same_property_cancels_earlier_tween`, `ch_babylon_teleport_parabolic_radius_is_forward_offset`.

**Backlog assignments:** `D06.6-001`.

**Meta-thought:** Write tests for the conditions each movement helper needs, not only for its settings.

**Hypotheses:** 

### Wave 42: Character state readings and bodies moved by tweens (syn_D06_4_w42)

*D06.4 Character Controllers, Collision & Physics Stability; synthesized for lead-D06-4 and steward-D06.*

ControllerManager.ActiveController does not guarantee the controller is active, Humanoid.FloorMaterial reads Air when not grounded and cannot detect swimming, and Phaser Arcade bodies moved by tweens collide only with directControl.

**Setup conditions:** phaser (4.3.0), roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_controllermanager_activecontroller_not_actually_active`, `ch_roblox_humanoid_floormaterial_air_and_swimming`, `ch_phaser_arcade_tweened_body_needs_direct_control`.

**Backlog assignments:** `D06.4-001`.

**Meta-thought:** Check what a state property really reports, and how a body is moved, before trusting collision or ground logic.

**Hypotheses:** 

### Wave 42 cross-domain links

- `ch_roblox_vehicleseat_ignores_hinge_connected_wheels` (D06) **pairs_with** `ch_roblox_vehicle_driver_ownership` (D12): Both concern Roblox vehicle control.
- `ch_roblox_tween_same_property_cancels_earlier_tween` (D06) **pairs_with** `ch_roblox_heartbeat_waypoint_distance_overshoot_and_tween_fight` (D13): Both concern tweens fighting other writes.
- `ch_roblox_tween_same_property_cancels_earlier_tween` (D06) **pairs_with** `ch_phaser_timeline_pause_leaves_started_tweens_running` (D02): Tween playback state differs from what callers expect.
- `ch_babylon_teleport_parabolic_radius_is_forward_offset` (D06) **pairs_with** `ch_vr_teleport_arc_targeting` (D18): Teleport arc tuning affects where the player lands.
- `ch_babylon_teleport_parabolic_radius_is_forward_offset` (D06) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.

### Wave 43 domain synopsis: D06

D06: Movement, collision and pivot behavior often differs from the visible object or is overridden by built-in systems.

**Domain meta-thought (steward-D06):** Compare physics bodies and pivots with the visible transform, and test movement helpers across frames, NPCs and disabled states.

### Wave 43: Character movement helpers overridden or ignored (syn_D06_6_w43)

*D06.6 Movement Feel, Vehicles & Traversal; synthesized for lead-D06-6 and steward-D06.*

Roblox movement helpers can be overridden by built-in behavior. Seats have a per-character cooldown, currently 3 seconds, before the same character can sit again, and the docs say not to rely on it. Humanoid:Move is overwritten on the next frame by the default control script. ClimbController.AccelerationTime currently has no runtime effect.

**Setup conditions:** roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_seat_resit_cooldown_blocks_quick_return`, `ch_roblox_humanoid_move_overwritten_by_default_control_script`, `ch_roblox_climbcontroller_accelerationtime_has_no_runtime_effect`.

**Backlog assignments:** `D06.6-010`.

**Meta-thought:** Test movement helpers over several frames and against default scripts, and do not depend on values the docs mark as changeable or unused.

**Hypotheses:** Consider but test: Seat:Sit() called right after exit may bypass the touch cooldown; test by calling it within one second of leaving.

### Wave 43: Explosion force that does not fall off with distance (syn_D06_1_w43)

*D06.1 Combat, Weapons & Hit Detection; synthesized for lead-D06-1 and steward-D06.*

Explosion.BlastPressure currently applies the same force to every unanchored part inside BlastRadius, regardless of distance. Joint breaking depends on DestroyJointRadiusPercent instead.

**Setup conditions:** roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_explosion_blastpressure_same_force_regardless_of_distance`.

**Backlog assignments:** `D06.1-013`.

**Meta-thought:** If knockback should fall off with distance, apply custom impulses and keep joint breaking separate.

**Hypotheses:** 

### Wave 43: NPC tools that cannot be unequipped the player way (syn_D06_3_w43)

*D06.3 NPC AI, Behavior Trees, FSMs & Pathfinding; synthesized for lead-D06-3 and steward-D06.*

Humanoid:UnequipTools only works for a Humanoid with a Player, because it parents the tool to the Backpack. NPC tools must be moved out of the character directly.

**Setup conditions:** roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_unequiptools_does_nothing_for_npc_humanoids`.

**Backlog assignments:** `D06.3-012`.

**Meta-thought:** Check whether a character API assumes a Player and Backpack before using it on NPCs.

**Hypotheses:** 

### Wave 43: Pivots and physics bodies that follow a different transform (syn_D06_4_w43)

*D06.4 Character Controllers, Collision & Physics Stability; synthesized for lead-D06-4 and steward-D06.*

A transform can be ignored by the system that uses it. Roblox Model.WorldPivot is ignored when PrimaryPart is set. A Phaser Arcade body's rotation turns the Game Object but not the axis-aligned body shape. A Matter body on a Container child ignores the Container and is offset when the Container is away from the origin.

**Setup conditions:** phaser (4.3.0), roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_model_worldpivot_ignored_when_primarypart_set`, `ch_phaser_arcade_body_rotation_does_not_rotate_body_shape`, `ch_phaser_matter_body_on_container_child_ignores_container`.

**Backlog assignments:** `D06.4-023`.

**Meta-thought:** Compare the physics or pivot transform with the visible transform after rotation, parenting or pivot changes.

**Hypotheses:** 

### Wave 43 cross-domain links

- `ch_roblox_model_worldpivot_ignored_when_primarypart_set` (D06) **pairs_with** `fm_rojo_build_model_pivot_wrong_without_primarypart` (D01): Model pivots depend on whether PrimaryPart is set.
- `ch_phaser_matter_body_on_container_child_ignores_container` (D06) **pairs_with** `ch_phaser_matterjs_negative_scale_collision_inversion` (D03): Matter bodies can disagree with the displayed transform.

### Wave 47 domain synopsis: D06

D06: Physics and navigation can report estimated impulses, ignore unsupported joint settings, move only one welded part, produce NaN positions, create the wrong sprite type, repeat key events, or drop navigation links when region filters are set.

**Domain meta-thought (steward-D06):** Use the API that moves the whole assembly, treat unsupported physics settings as having no effect, and test region filters and multi-key frames against the engine version.

### Wave 47: Physics joints, welds and contacts that do not move as expected (syn_D06_4_w47)

*D06.4 Character Controllers, Collision & Physics Stability; synthesized for lead-D06-4 and steward-D06.*

Physics APIs can report estimates, ignore unsupported settings, or move only part of an assembly. Jolt contact impulses are estimated and accurate only when the two bodies touch nothing else. Several Godot joint softness properties are unsupported under Jolt and warn if changed. Setting Position on a welded Roblox part moves only that part and recalculates the weld, while CFrame moves the connected parts. Phaser before 4.3.0 turned Matter gravity: false into NaN positions, and a StaticGroup made from GameObjects created plain Sprites so refreshBody threw.

**Setup conditions:** godot (4.8 docs), phaser (4.3.0 and master b53cd9c), roblox (creator-docs 5ed90bf).

**Nodes:** `ch_godot_jolt_contact_impulse_only_accurate_without_other_contacts`, `ch_godot_jolt_ignores_unsupported_joint_soft_limit_properties`, `ch_roblox_weldconstraint_position_moves_only_that_part`, `ch_phaser_matter_gravity_false_makes_body_positions_nan`, `ch_phaser_arcade_staticgroup_from_gameobjects_refreshbody_throws`.

**Backlog assignments:** `D06.4-024`.

**Meta-thought:** Use the property that moves the whole assembly, treat unsupported physics settings as having no effect, and check the engine version for physics config bugs.

**Hypotheses:** 

### Wave 47: Navigation links blocked by region filters (syn_D06_3_w47)

*D06.3 NPC AI, Behavior Trees, FSMs & Pathfinding; synthesized for lead-D06-3 and steward-D06.*

A Godot path can cross a navigation link until the query sets included_regions or excluded_regions. Current master source rejects a link under an active region filter unless the link owner has exactly two navigation polygons, and link iterations do not fill that list. The include check also tests excluded_regions for the link end. The GitHub issue was closed as not planned because it was judged AI-authored, so the source check is the evidence.

**Setup conditions:** godot (4.8 docs).

**Nodes:** `ch_godot_navigation_region_filters_make_links_unusable`.

**Backlog assignments:** `D06.3-013`.

**Meta-thought:** Do not trust a closed issue's status alone when the source still shows the bug, and test region filters on paths that cross links.

**Hypotheses:** Hypothesis: navigation layers can replace included_regions and excluded_regions for queries that must cross links. This is marked consider but test.

### Wave 47: Keyboard events repeated within one frame (syn_D06_6_w47)

*D06.6 Movement Feel, Vehicles & Traversal; synthesized for lead-D06-6 and steward-D06.*

Before Phaser 4.3.0, three or more key events in one frame made the Keyboard Plugin send earlier events again, so one press or release could be handled more than once. The plugin now processes only events that arrived since it last ran.

**Setup conditions:** phaser (4.3.0 and master b53cd9c).

**Nodes:** `ch_phaser_keyboard_repeats_earlier_events_when_three_arrive_in_one_frame`.

**Backlog assignments:** `D06.6-011`.

**Meta-thought:** Test input with several key events in one frame, and check the Phaser version before blaming gameplay code for repeated key actions.

**Hypotheses:** 

### Wave 47 cross-domain links

- `ch_roblox_weldconstraint_position_moves_only_that_part` (D06) **pairs_with** `fm_roblox_anchoring_second_part_splits_assembly` (D07): Both are Roblox welded assemblies that come apart after a part change.

### Wave 48 domain synopsis: D06

D06: Physics, input and change detection can differ by platform build, get stuck after cancelled input, produce NaN at boundary values, miss events because of stale change ticks, or leave a rejected networked parent change only partly reverted.

**Domain meta-thought (steward-D06):** Compare results across platform builds, test boundary values and interrupted input, and check engine versions for fixes.

### Wave 48: Physics and parenting results that differ by platform or are left half-reverted (syn_D06_4_w48)

*D06.4 Character Controllers, Collision & Physics Stability; synthesized for lead-D06-4 and steward-D06.*

Physics and transform results can differ between builds or be only partly undone. The libGDX GWT emulation of Box2D compared squared distances with an unsquared welding threshold, so HTML builds could weld polygon vertices differently and add an extra box shape. Some multicore devices report unstable clock values, which made libGDX delta time negative until the backends reset the previous time when the clock went backward. A rejected Unity Netcode for GameObjects parent change restored the parent but kept the moved local pose when the change used worldPositionStays disabled.

**Setup conditions:** libgdx (1.14.3 source 57ff8e8), unity_ngo (NGO 3.3.2 source 76330f0).

**Nodes:** `ch_libgdx_gwt_box2d_polygon_welding_threshold_not_squared`, `ch_libgdx_negative_delta_time_from_unstable_clock`, `ch_unity_ngo_rejected_parent_change_keeps_moved_position`.

**Backlog assignments:** `D06.4-025`.

**Meta-thought:** Compare physics results across platform builds, keep frame delta non-negative, and check that a rejected networked change restores the whole previous state.

**Hypotheses:** None recorded for this synopsis.

### Wave 48: Input and change detection that miss or repeat events (syn_D06_6_w48)

*D06.6 Movement Feel, Vehicles & Traversal; synthesized for lead-D06-6 and steward-D06.*

Input and change-detection state can get stuck, become invalid, or miss events at boundaries. A cancelled libGDX ClickListener kept its hover state until the next enter. A Bevy gamepad axis with a zero-width live zone produced NaN exactly on the deadzone boundary. Bevy spawn_batch stamped later entities with a stale change tick, so Added checks in an add observer missed them, and the change tick check skipped schedules that were running, so rarely run nested systems could lose change detection. Bevy PointerClick failed when press and release landed on different related entities.

**Setup conditions:** bevy (main 2ff3ec1 (0.20.0-dev)), libgdx (1.14.3 source 57ff8e8).

**Nodes:** `ch_libgdx_clicklistener_cancelled_press_leaves_stuck_over_state`, `ch_bevy_gamepad_axis_nan_with_zero_width_live_zone`, `ch_bevy_spawn_batch_added_misses_later_entities_in_add_observer`, `ch_bevy_change_tick_check_skips_running_schedules`, `ch_bevy_pointer_click_fails_on_small_mouse_nudge`.

**Backlog assignments:** `D06.6-012`.

**Meta-thought:** Test boundary values and interrupted input, and check engine versions for fixes to change detection and click dispatch.

**Hypotheses:** None recorded for this synopsis.

### Wave 48: GDevelop preview hot-reload that duplicates behaviors or crashes on libraries (syn_D06_3_w48)

*D06.3 NPC AI, Behavior Trees, FSMs & Pathfinding; synthesized for lead-D06-3 and steward-D06.*

A GDevelop preview hot-reload can change behavior state in ways a fresh preview does not. A behavior added to an object and overridden on an instance was added twice, so both copies ran every frame. Adding a behavior that uses a WebAssembly library for the first time could crash with RecastNav or Box2D not defined, because added scripts ran out of order or before asynchronous libraries finished loading.

**Setup conditions:** gdevelop (source 7cbb3b0).

**Nodes:** `ch_gdevelop_hot_reload_adds_behavior_twice_when_overridden_on_instance`, `ch_gdevelop_wasm_behavior_added_during_hot_reload_crashes_preview`.

**Backlog assignments:** `D06.3-014`.

**Meta-thought:** When a preview behaves differently after an update, restart it and compare, and check the GDevelop version for hot-reload fixes.

**Hypotheses:** None recorded for this synopsis.

### Wave 48 cross-domain links

- `ch_unity_ngo_rejected_parent_change_keeps_moved_position` (D06) **pairs_with** `ch_unity_ngo_multiple_reparent_teleport_local_space_corruption` (D17): Both are NGO reparenting cases that leave a wrong local transform.
- `ch_unity_ngo_rejected_parent_change_keeps_moved_position` (D06) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_bevy_pointer_click_fails_on_small_mouse_nudge` (D06) **pairs_with** `ch_bevy_ui_picking_hits_nodes_of_inactive_camera` (D13): Both are Bevy picking results that do not match what the player clicked.
- `ch_gdevelop_hot_reload_adds_behavior_twice_when_overridden_on_instance` (D06) **pairs_with** `ch_gdevelop_hot_reload_ignores_changes_undone_to_launch_state` (D01): Both are GDevelop hot-reload bugs that make the preview differ from a fresh launch.
- `ch_gdevelop_wasm_behavior_added_during_hot_reload_crashes_preview` (D06) **pairs_with** `ch_gdevelop_physics_library_reloaded_when_behavior_added_back_during_hot_reload` (D01): Both are GDevelop hot-reload problems with behavior libraries.

### Wave 50 domain synopsis: D06

D06: Contact callbacks, collision groups, masks, input maps and replication markers can disagree about what is touching or who receives input.

**Domain meta-thought (steward-D06):** Count begin and end contacts, hold sticks still while testing movement, and check replication markers and VR focus.

### Wave 50: Contacts, controllers, masks and replicated entities that disagree about collisions (syn_D06_4_w50)

*D06.4 Character Controllers, Collision & Physics Stability; synthesized for lead-D06-4 and steward-D06.*

Collision and replication bugs leave contacts, filters or related entities out of sync. Native Cocos Box2D could miss end contacts, and the web backend could report end or solve callbacks for contacts that never began. PhysX character controllers could ignore group and mask. Armory Bullet bodies only reported contact every step until enter and exit notifications were added. GameMaker manual ellipse or diamond masks deformed when a sprite had several sub-images. bevy_replicon could ignore a visibility filter added before ClientVisibility, and related entities spawned during deserialization could miss Remote. Roblox AlignOrientation turns only Attachment0 unless reaction torque is enabled.

**Setup conditions:** armory (armory_legacy de80adb), bevy_replicon (bevy_replicon 0.45.11 source 808a095), cocos (Cocos engine v3.8.9 branch 14bdffb, after release 3.8.8), gamemaker (GameMaker bug tracker and manual 1deab73), roblox (creator-docs 5ed90bf).

**Nodes:** `ch_cocos_box2d_native_end_contact_missing`, `ch_cocos_box2d_wasm_contact_callbacks_without_begin`, `ch_cocos_character_controller_group_mask_not_applied`, `ch_armory_bullet_contact_has_no_enter_or_exit_callback`, `ch_gamemaker_manual_ellipse_or_diamond_mask_deforms_with_subimages`, `ch_bevy_replicon_visibility_filter_added_before_client_visibility`, `ch_bevy_replicon_related_entities_miss_remote_marker`, `ch_roblox_align_orientation_turns_only_attachment0`.

**Backlog assignments:** `D06.4-026`.

**Meta-thought:** Count begin and end contacts, test collision groups and masks on animated sprites, and check replication markers on related entities.

**Hypotheses:** 

### Wave 50: Input maps, timers and VR focus that drop or misread player input (syn_D06_6_w50)

*D06.6 Movement Feel, Vehicles & Traversal; synthesized for lead-D06-6 and steward-D06.*

Input can read the wrong value or be unavailable even while the game is visible. Armory InputMap stick movement keys read the per-frame delta, so a held stick reported no movement. Changing an Armory Timer waitTime did not update the time left. An OpenXR session that is visible but not focused cannot receive XR input, and the app should keep rendering. Roblox VRService.GuiInputUserCFrame is not replicated, so a server script cannot read which VR device handles GUI input.

**Setup conditions:** armory (armory_legacy de80adb), roblox (creator-docs 5ed90bf), vr (OpenXR specification 1.1.67).

**Nodes:** `ch_armory_gamepad_stick_movement_reads_per_frame_delta`, `ch_armory_timer_wait_time_change_does_not_reset_time_left`, `ch_openxr_visible_session_has_no_input_until_focused`, `ch_roblox_vr_gui_input_user_cframe_not_replicated`.

**Backlog assignments:** `D06.6-013`.

**Meta-thought:** Hold sticks still while testing movement input, and treat loss of XR focus as inactive input rather than a stopped session.

**Hypotheses:** 

### Wave 50 cross-domain links

- `ch_openxr_visible_session_has_no_input_until_focused` (D06) **pairs_with** `ch_openxr_sync_actions_returns_not_focused_and_inactivates_actions` (D04): Both describe OpenXR input while the session is not focused.
- `ch_openxr_visible_session_has_no_input_until_focused` (D06) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_roblox_vr_gui_input_user_cframe_not_replicated` (D06) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.

### Cross-domain links

Typed edges that connect this domain to other domains after the Wave 3 merge. Hypothesis links are untested.

- `ch_2d_camera_deadzone_lookahead` (D06) **pairs_with** `ch_interpolation_damping` (D05): Frame-rate independent smoothing (D05).
- `ch_ai_brain_architecture_choice` (D06) **pairs_with** `ch_runtime_llm_npc_latency_safety` (D17): LLM-driven move selection adds decision latency that changes outcomes: measured boss win rate fell from 57% to 6% (D17).
- `ch_ai_reaction_time_fairness` (D06) **pairs_with** `ch_difficulty_assist` (D02): Reaction delay is a difficulty lever (D02).
- `ch_animation_cancel_windows` (D06) **pairs_with** `ch_root_motion_crossfade_drift` (D09): Hypothesis, untested: cancelling into a crossfade may inherit root-motion drift during blends (D09).
- `ch_attack_phase_frame_data` (D06) **pairs_with** `ch_deterministic_replay_bug_reports` (D14): Hypothesis, untested: frame-counted combat should make replay bug reports reproducible if inputs are recorded per tick (D14).
- `ch_attack_phase_frame_data` (D06) **requires** `ch_fixed_timestep_input` (D05): Frame counters need tick-aligned simulation and input.
- `ch_attack_ticket_group_pacing` (D06) **pairs_with** `ch_pacing_director` (D02): Encounter pacing (D02).
- `ch_boss_telegraph_fairness` (D06) **pairs_with** `ch_haptic_touch_feedback` (D11): Hypothesis, untested: touch haptics might shorten the extra 100-150 ms mobile telegraph allowance. Touch players need time and feedback (D11).
- `ch_boss_telegraph_fairness` (D06) **pairs_with** `ch_ui_contrast_color_cues` (D11): Warnings must not rely on color alone (D11).
- `ch_camera_comfort_motion` (D06) **pairs_with** `ch_vr_camera_rotation_comfort_axes` (D18): Camera comfort and VR rotation comfort axes share rotation-induced discomfort guidance (D18).
- `ch_camera_comfort_motion` (D06) **pairs_with** `ch_vr_optic_flow_comfort` (D18): Optic-flow comfort in VR (D18).
- `ch_camera_follow_interpolated_target` (D06) **pairs_with** `ch_interpolation_damping` (D05): Interpolation and frame-rate independent damping (D05).
- `ch_client_reported_hit_validation` (D06) **pairs_with** `ch_lag_compensation_rewind` (D12): Server rewind decides what the shooter saw (D12).
- `ch_client_reported_hit_validation` (D06) **pairs_with** `ch_roblox_remote_nan_payload` (D12): Remote payloads need type and NaN checks (D12).
- `ch_client_reported_hit_validation` (D06) **pairs_with** `ch_server_authoritative_validation` (D15): Combat-specific client hit reports overlap the general server-authority validation node (D15); kept as separate nodes and linked, with combat checks (origin, hit position, line of sight, fire rate, action state) on the combat node.
- `ch_combat_input_buffer_windows` (D06) **pairs_with** `ch_fixed_timestep_input` (D05): Presses must be latched across fixed ticks (D05).
- `ch_combat_input_buffer_windows` (D06) **pairs_with** `ch_platformer_forgiveness` (D03): Jump buffering and coyote time are the platformer form (D03).
- `ch_fixed_timestep_spiral_guard` (D06) **pairs_with** `ch_fixed_timestep_input` (D05): Fixed-step input latching (D05).
- `ch_fixed_timestep_spiral_guard` (D06) **pairs_with** `ch_interpolation_damping` (D05): Render interpolation (D05).
- `ch_fixed_timestep_spiral_guard` (D06) **pairs_with** `ch_pc_vsync_input_lag` (D13): Hypothesis, untested: interpolation delay from fixed steps adds to display latency (D13).
- `ch_fixed_timestep_spiral_guard` (D06) **pairs_with** `fm_fixed_timestep_input_loss` (D05): Fixed-step loops and input loss (D05).
- `ch_foot_ik_terrain_placement` (D09) **pairs_with** `ch_character_stair_autostep` (D06): Stair movement uses ramp colliders that foot traces must not rely on.
- `ch_goap_planning_cost_and_handover` (D06) **pairs_with** `ch_unity_gc_spikes_pooling` (D05): Planner allocations cause GC spikes (D05).
- `ch_hitstop_scope_and_duration` (D06) **pairs_with** `ch_godot_pause_timer_default` (D05): Timer pause behaviour decides whether the freeze timer itself stops.
- `ch_hitstop_scope_and_duration` (D06) **pairs_with** `ch_hit_impact` (D10): Feel-side hitstop, shake and flash tuning (D10).
- `ch_hitstop_scope_and_duration` (D06) **pairs_with** `ch_stacking_feel_effects` (D10): Stacked freezes and restore rules (D10).
- `ch_level_metrics_greybox_scale` (D07) **pairs_with** `ch_character_stair_autostep` (D06): Step height metrics must match the character controller's autostep limit.
- `ch_local_avoidance_rvo_orca_deadlocks` (D06) **pairs_with** `ch_navmesh_chunk_maps_corner_cutting` (D07): Hypothesis, untested: corner cutting in chunked navmeshes may interact with ORCA corner deadlocks (D07, staged by stream A).
- `ch_lock_on_target_switching` (D06) **pairs_with** `ch_controller_glyph_switching` (D11): Hypothesis, untested as a combined rule: lock-on switching is bound to stick flicks; prompt glyphs should match the device (D11).
- `ch_navmesh_bake_parameters` (D07) **pairs_with** `ch_character_stair_autostep` (D06): Navmesh climb should match the character's step capability.
- `ch_parry_iframe_windows` (D06) **pairs_with** `ch_input_accessibility_options` (D11): Tight windows can block some players (D11).
- `ch_screen_shake_trauma_curve` (D06) **pairs_with** `ch_hit_impact` (D10): Shake as part of hit feedback (D10).
- `ch_double_login_and_server_transfer_rollback_dupe` (D06) **pairs_with** `ch_reconnect_session_lock_stale_load` (D14): Session locking and stale loads on fast reconnects or server transfers (D14).
- `ch_double_login_and_server_transfer_rollback_dupe` (D06) **pairs_with** `ch_roblox_session_lock_shutdown` (D12): Same stale-session overwrite race on Roblox server hops.
- `ch_godot_characterbody3d_corner_wedge` (D14) **pairs_with** `ch_character_skin_and_predictive_contacts` (D06): Contact margins affect wedging.
- `ch_godot_characterbody3d_corner_wedge` (D14) **pairs_with** `ch_unity_character_controller_tuning` (D06): Similar controller tuning in Unity.
- `ch_godot_navagent_corner_cutting_stuck` (D06) **pairs_with** `ch_navmesh_bake_parameters` (D07): Baked agent_radius sets path clearance.
- `ch_godot_navagent_corner_cutting_stuck` (D06) **pairs_with** `ch_navmesh_chunk_maps_corner_cutting` (D07): Corner cutting across chunked meshes.
- `ch_godot_navagent_desired_distance_overshoot` (D06) **pairs_with** `ch_navmesh_chunk_maps_corner_cutting` (D07): Corner cutting also comes from steering leaving the mesh.
- `ch_godot_navagent_map_change_repath` (D06) **pairs_with** `ch_navmesh_bake_parameters` (D07): Runtime rebake cost and source geometry parsing.
- `ch_hitbox_activation_frame_event_data` (D06) **pairs_with** `ch_rollback_determinism` (D12): Frame events must re-simulate identically after rollback.
- `ch_roblox_cross_server_trade_transaction` (D06) **pairs_with** `ch_roblox_datastore_ordered_retries` (D12): Lost replies must be resolved by lookup, not blind retry.
- `ch_roblox_cross_server_trade_transaction` (D06) **pairs_with** `ch_roblox_session_lock_shutdown` (D12): Session tokens stop stale owners from proposing trades.
- `ch_roblox_melee_hit_server_validation` (D06) **pairs_with** `ch_lag_compensation_rewind` (D12): Snapshot history lets the server judge hits at the client's time.
- `ch_roblox_melee_hit_server_validation` (D06) **pairs_with** `ch_server_authoritative_validation` (D15): Server is the source of truth for hits.
- `ch_roblox_trade_nan_and_invalid_arguments` (D06) **pairs_with** `ch_server_authoritative_validation` (D15): Remote arguments are untrusted.
- `ch_tile_seam_ghost_collision_snag` (D14) **pairs_with** `ch_mesh_internal_edge_ghosts` (D06): Same internal-edge problem on 3D meshes.
- `ch_tile_seam_ghost_collision_snag` (D14) **pairs_with** `ch_rigid_body_stability` (D06): Contact stability affects snagging.
- `ch_trade_leave_before_save_duplication` (D06) **pairs_with** `ch_roblox_session_lock_shutdown` (D12): Session-lock races across hops are the same duplication family.
- `ch_trade_leave_before_save_duplication` (D06) **pairs_with** `ch_server_authoritative_validation` (D15): Trade state must be server-owned.
- `ch_trade_leave_before_save_duplication` (D06) **pairs_with** `ch_trade_disconnect_partial_transaction` (D14): Same mid-trade disconnect duplication, written from the QA test-route side (D14).
- `ch_vr_swing_fast_sweep_sampling` (D18) **pairs_with** `ch_melee_swept_hit_detection` (D06): Same swept-hit problem in non-VR melee.
- `fm_await_killed_tween_never_finishes_caller` (D06) **same_root_cause** `ch_godot_await_after_free` (D05): An await whose completion never arrives, or arrives after the owner is gone.
- `fm_camera_clip_planes_exclude_scene_scale` (D06) **pairs_with** `ch_reversed_z_depth_precision` (D08): Large far/near ratios reduce depth precision.
- `fm_concurrent_item_actions_not_atomic` (D06) **same_root_cause** `ch_idempotency_key_retry_grants` (D14): Idempotency keys for retries.
- `fm_concurrent_item_actions_not_atomic` (D06) **same_root_cause** `ch_remote_handler_yield_double_submit` (D14): Yielding handler lets the next request start.
- `fm_disabling_script_drops_yielded_thread` (D06) **same_root_cause** `fm_lifecycle_skipped_while_inactive_or_disabled` (D05): The enabled flag also decides whether the script runs at all.
- `fm_godot_collision_shape_indirect_child_ignored` (D06) **pairs_with** `ch_godot_decorative_mesh_collision_proxy` (D07): Collision proxies.
- `fm_godot_jolt_area_ignores_static_bodies` (D06) **pairs_with** `fm_jolt_samples_fixed_step_per_vsync_frame` (D05): Other Jolt behavior differences.
- `fm_pooled_physics_body_keeps_velocity` (D06) **pairs_with** `ch_trail_connects_across_teleport` (D10): Trail reset on reuse.
- `fm_pooled_physics_body_keeps_velocity` (D06) **pairs_with** `ch_unity_gc_spikes_pooling` (D05): Pool reset discipline.
- `fm_previous_state_loop_keeps_running_after_transition` (D06) **same_root_cause** `fm_scene_restart_duplicates_long_lived_listeners` (D05): Work started by an earlier lifetime is not cancelled when that lifetime ends.
- `fm_roblox_floor_missing_for_client_or_streamed_out` (D06) **pairs_with** `ch_roblox_mesh_collision_invisible_wall` (D07): Mesh collision fidelity.
- `fm_roblox_hipheight_restore_sunk_character` (D06) **pairs_with** `fm_roblox_procedural_pose_ignored_on_animationconstraint_rigs` (D09): Crawl pose implementation.
- `fm_roblox_humanoid_state_change_ignored` (D06) **same_root_cause** `ch_roblox_network_owner_visualization_check` (D12): Roblox physics behaviour depends on which peer owns the assembly.
- `fm_roblox_humanoid_state_change_ignored` (D06) **same_root_cause** `ch_roblox_server_owned_physics_jitter` (D12): Roblox physics behaviour depends on which peer owns the assembly.
- `fm_roblox_humanoid_state_change_ignored` (D06) **pairs_with** `fm_roblox_anchor_resets_network_ownership` (D12): Ownership decides who simulates the character.
- `fm_roblox_humanoid_state_change_ignored` (D06) **same_root_cause** `fm_roblox_anchor_resets_network_ownership` (D12): Roblox physics behaviour depends on which peer owns the assembly.
- `fm_roblox_streaming_large_parts_missing_near_spawn` (D13) **pairs_with** `fm_roblox_floor_missing_for_client_or_streamed_out` (D06): Streaming can remove both the visible ground and its collision.
- `fm_roblox_touch_requires_physics_motion_and_cantouch` (D06) **pairs_with** `ch_roblox_kill_brick_touch` (D03): Kill bricks moved into players.
- `fm_roblox_touch_requires_physics_motion_and_cantouch` (D06) **pairs_with** `ch_roblox_queue_pad_touch_membership_drift` (D03): TouchEnded also depends on physical simulation.
- `fm_save_timing_gap_duplicates_moved_items` (D06) **same_root_cause** `ch_trade_disconnect_partial_transaction` (D14): Disconnect mid-transfer duplicates or loses items.
- `fm_spawn_overlap_depenetration_launch` (D06) **pairs_with** `ch_raycast_vehicle_suspension_teleport_damper_kick` (D03): Launches after respawn or teleport.
- `fm_time_scale_speedup_stretches_physics_step` (D10) **same_root_cause** `ch_ccd_thin_wall_tunneling` (D06): Raising time scale lengthens each physics step, so swept or continuous detection matters more.
- `fm_unity_animation_event_only_highest_blend_weight` (D09) **pairs_with** `ch_hitbox_activation_frame_event_data` (D06): Event-driven hit windows.
- `fm_godot_move_and_collide_sticks_on_angled_contact` (D06) **same_root_cause** `fm_character_velocity_scaled_by_delta_twice` (D05): Both come from mixing up move_and_collide and move_and_slide semantics.
- `fm_low_frame_rate_only_failures_missed_by_single_speed_run` (D14) **pairs_with** `ch_ccd_thin_wall_tunneling` (D06): Low frame rates expose collision tunneling.
- `fm_low_frame_rate_only_failures_missed_by_single_speed_run` (D14) **same_root_cause** `fm_swept_motion_check_disabled_or_missing` (D06): The physics cause behind low-frame-rate fall-through.
- `fm_moving_platform_not_synchronized_with_physics` (D03) **same_root_cause** `ch_character_moving_platform_carry` (D06): Carry needs the platform's motion to be visible to the controller.
- `fm_moving_platform_not_synchronized_with_physics` (D03) **same_root_cause** `ch_character_on_descending_platform_jitter` (D06): Update order between platform and character.
- `fm_overlap_callback_repeats_while_touching` (D06) **pairs_with** `fm_handler_registered_repeatedly` (D11): Repeated actions need a once or guard flag.
- `fm_phaser_group_created_body_friction_defaults_zero` (D03) **same_root_cause** `ch_character_moving_platform_carry` (D06): Carry depends on platform motion being transferred to the rider.
- `fm_phaser_tiles_placed_later_not_collidable` (D07) **same_root_cause** `fm_arcade_physics_pair_never_registered` (D06): Both leave a pair without the collision setup it needs.
- `fm_physics_backend_change_alters_tuned_behavior` (D06) **pairs_with** `fm_upgrade_converter_leaves_files_or_settings_unconverted` (D01): Engine upgrades can change behaviour without code changes.
- `fm_roblox_client_physics_stops_outside_streamed_areas` (D13) **pairs_with** `fm_roblox_adaptive_stepping_changes_simulation_stability` (D06): Workspace settings change how Roblox physics behaves.
- `fm_unity_navmesh_agent_setup_prevents_movement` (D06) **same_root_cause** `ch_navmesh_bake_parameters` (D07): Bake radius and step height decide reachable areas.
- `fm_upgrade_stops_automatic_environment_lighting_bake` (D04) **same_root_cause** `fm_physics_backend_change_alters_tuned_behavior` (D06): The same Unity 6 upgrade guide changes lighting defaults and physics torque behaviour.
- `fm_follow_camera_holds_freed_target_after_reload` (D06) **same_root_cause** `fm_restart_keeps_state_outside_restarted_scope` (D05): Both are stale state that survives outside what a restart recreates; this node is the camera-target case.
- `fm_phaser_camera_jitter_following_tweened_target` (D06) **same_root_cause** `fm_unity_camera_reads_rigidbody_position_not_transform` (D05): Both are follow-camera jitter from reading the target at the wrong time or source.
- `fm_godot_floor_state_read_before_move_and_slide` (D06) **pairs_with** `ch_godot_characterbody3d_corner_wedge` (D14): Other CharacterBody3D collision-state problems.
- `fm_phaser_matter_runs_fast_on_high_refresh_displays` (D06) **same_root_cause** `fm_time_scale_speedup_stretches_physics_step` (D10): Both change physics speed through the step size.
- `fm_pixel_perfect_collision_origin_center_vs_top_left` (D06) **pairs_with** `ch_godot_snap_vertices_rotated_pixel_art` (D08): Both concern rotated sprite coordinates.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_genre_stack`, `qr_save_data` (Triggers A & B).
- **Detailed References:** [GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md)
- **Challenge Nodes:** `ch_motion_jitter_filter`, `ch_interpolation_damping`, `ch_rigid_body_stability`, `ch_character_slope_slide_hysteresis`, `ch_character_stair_autostep`, `ch_character_snap_to_ground`, `ch_character_moving_platform_carry`, `ch_character_skin_and_predictive_contacts`, `fm_character_cannot_push_dynamics`, `ch_ccd_thin_wall_tunneling`, `ch_mesh_internal_edge_ghosts`, `ch_box2d_character_mover_planes`, `ch_hitbox_hurtbox_separation`, `ch_attack_phase_frame_data`, `ch_melee_swept_hit_detection`, `ch_multi_hit_registration_priority`, `ch_hitstop_scope_and_duration`, `ch_combat_input_buffer_windows`, `ch_animation_cancel_windows`, `ch_parry_iframe_windows`, `ch_extended_hurtboxes_disjoint`, `ch_client_reported_hit_validation`, `ch_ai_brain_architecture_choice`, `ch_behavior_tree_tick_and_abort_semantics`, `ch_utility_ai_oscillation_commitment`, `ch_goap_planning_cost_and_handover`, `ch_local_avoidance_rvo_orca_deadlocks`, `ch_crowd_avoidance_sampling_defaults`, `ch_perception_stimulus_memory_decay`, `ch_perception_query_budget`, `ch_ai_reaction_time_fairness`, `ch_attack_ticket_group_pacing`, `ch_boss_telegraph_fairness`, `ch_spring_arm_camera_wall_clipping`, `ch_spring_arm_collision_smoothing`, `ch_camera_jitter_misattributed_motion_blur`, `ch_roblox_poppercam_occlusion`, `ch_camera_follow_interpolated_target`, `ch_camera_comfort_motion`, `ch_lock_on_target_switching`, `ch_2d_camera_deadzone_lookahead`, `ch_2d_camera_vertical_jump_stability`, `ch_screen_shake_trauma_curve`, `ch_fixed_timestep_spiral_guard`, `ch_godot_character_platform_velocity`, `ch_roblox_moving_platform_momentum`, `ch_character_on_descending_platform_jitter`, `ch_ragdoll_explosion_jitter_guards`, `ch_unity_character_controller_tuning`, `ch_floating_character_corner_climb` (look up with `scripts/qr.py --id` or `--neighbors`).

### Wave 15 challenge nodes (8)

Merged from the Wave 15 research streams (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Babylon.js WebGPU scene shows intermittent ghosting or stutter that disappears when a ShadowGenerator is created** (`fm_babylon_lockstep_visual_updates_in_physics_observable_stutter`; engine babylon; platforms web; code type js_ts; game types any)
  - Symptom: Moving objects or the camera stutter or leave ghost trails now and then on WebGPU, and creating a ShadowGenerator makes it stop.
  - Fix: With deterministicLockstep enabled, the physics step runs on a fixed timestep through an accumulator, so onBeforePhysicsObservable does not fire exactly once per rendered frame: it can fire 0 times in one frame and 2 times in the next. If camera or player-visual movement is applied there, the per-frame movement alternates between zero and double steps, which looks like stutter. Move anything that drives visual state (camera position, meshes parented to physics-driven nodes) into onBeforeRenderObservable and use the engine frame delta time. Keep physics inputs and forces in the physics callback. An extra render pass, such as a ShadowGenerator, can lengthen frames enough to hide the drift, so do not treat its effect as evidence about shadows or WebGPU.
  - Root cause: A fixed-timestep loop decouples physics callbacks from rendered frames, so visual state written in a physics callback advances in uneven steps whenever the accumulator drifts.
  - Self-check (measure): Record the per-frame change of the camera or player visual position over several thousand frames with deterministic lockstep on. Pass when: The per-frame visual step is uniform; no frame shows a zero step followed by a double step.
  - Sources: https://forum.babylonjs.com/t/enabling-shadow-generator-shadowgenerator-unexpectedly-fixes-intermittent-ghosting-flickering-on-webgpu/63219
- **A GDevelop check for the player fully covering a tile sometimes never triggers** (`fm_gdevelop_exact_overlap_check_missed_by_fast_movement`; engine gdevelop; platforms web, pc, mobile; code type visual_scripting, js_ts; game types any)
  - Symptom: I want to detect when my character fully overlaps a special tile, but the check sometimes does not fire.
  - Fix: Test full containment with ranges instead of exact positions: with top-left origins, the player is fully inside horizontally when its X is at least the tile X and at most the tile right edge minus the player width, and likewise for Y. For equal-sized player and tiles, full overlap means the positions are equal, but events run once per frame, so a fast player can jump past the exact position between frames (for example from X 620 to 650 to 680, skipping 674). Use range checks, limit speed, or check swept movement. For many tiles, put them in a group and use for-each or pick-nearest.
  - Root cause: Event conditions are evaluated at discrete frames, so an exact-position test can be skipped when movement per frame exceeds the tested tolerance.
  - Self-check (runtime): Move the player across the tile at the maximum game speed and at low speed, and record whether the full-overlap condition fires. Pass when: The condition fires at both speeds whenever the player fully covers the tile.
  - Sources: https://forum.gdevelop.io/t/question-about-collisions/78492
- **A Godot sprint or double jump never works, because a just-pressed check runs every physics frame and resets the value** (`fm_godot_just_pressed_checked_every_physics_frame_resets_speed`; engine godot; platforms web, pc, mobile; code type gdscript; game types any)
  - Symptom: Holding Shift should make me sprint and pressing jump in the air should double jump, but neither happens.
  - Fix: is_action_just_pressed is true only on the frame the action is pressed, and _physics_process runs every physics frame, so code that sets speed to the sprint value only while just_pressed is true and otherwise sets the normal speed resets the speed on the next frame. Set the sprint speed while the action is held (is_action_pressed), or latch a sprint state on press and release. For a double jump, gate the second jump on being airborne and on a jump counter, otherwise the second-jump branch runs right after the first jump.
  - Root cause: An edge-triggered input is true for one frame only, so using it as a continuous condition makes the effect last a single frame.
  - Self-check (runtime): Hold the sprint action for one second and record the movement speed each frame. Pass when: The speed stays at the sprint value for as long as the action is held.
  - Sources: https://forum.godotengine.org/t/godot-script-not-updating-player-controls/147729
- **A Godot character never moves faster than 1 unit per second when accelerating with move_toward** (`fm_godot_move_toward_normalized_direction_caps_speed_at_one`; engine godot; platforms web, pc, mobile; code type gdscript; game types any)
  - Symptom: My character has a max speed I never set; it tops out at about 1 m/s.
  - Fix: velocity.move_toward(direction, ...) moves the velocity toward the direction vector, and a normalized direction has length 1, so the target speed is 1. Multiply the direction by the desired speed: velocity = velocity.move_toward(max_speed * direction, acceleration * delta), for example max_speed 5. Measure the result with velocity.length().
  - Root cause: A normalized vector encodes direction only; using it as a velocity target silently sets the target speed to 1.
  - Self-check (measure): Hold the move input until speed stops increasing and print velocity.length(). Pass when: The top speed equals the intended maximum speed.
  - Sources: https://forum.godotengine.org/t/having-a-max-speed-for-a-characterbody3d-that-i-didnt-set/147541
- **A Godot enemy damages the player only once on entering its area, not while the player stays inside** (`ch_godot_contact_damage_repeats_while_inside_area_timer`; engine godot; platforms web, pc, mobile; code type gdscript; game types any)
  - Symptom: The enemy hurts me when I touch it, but if I stay in contact I take no more damage.
  - Fix: body_entered fires once when the body enters. To damage repeatedly, start a repeating Timer on the first hit, apply damage each time the Timer times out while the player is still inside, and stop the Timer when body_exited fires. Track which bodies are inside if several can overlap.
  - Root cause: Enter and exit signals are edge events, so continuous contact needs state plus a timed repeat.
  - Self-check (runtime): Keep the player inside the enemy area for several seconds and count damage events. Pass when: Damage repeats at the timer interval while contact lasts and stops after exit.
  - Sources: https://forum.godotengine.org/t/help-how-to-make-ennemies-still-damage-you-when-you-are-in-collision-zone/147531
- **A Godot player falls through platforms, or a kill zone never kills** (`fm_godot_platform_root_not_physics_body_no_collision`; engine godot; platforms web, pc, mobile; code type gdscript; game types any)
  - Symptom: My player does not collide with the platforms, and the kill zone does nothing.
  - Fix: A platform whose root is not a physics body does not collide; change its root type to a physics body such as AnimatableBody2D or StaticBody2D and give it a collision shape. For a kill zone Area2D, make sure it has a collision shape, its collision mask includes the player layer (layer 2 in the report), and body_entered and the timer timeout are connected to their handlers.
  - Root cause: Collision needs a physics body with a shape on matching layers, and area effects need their signals connected; a missing piece fails silently.
  - Self-check (runtime): Drop the player onto each platform and into each kill zone. Pass when: The player lands on every platform, and each kill zone triggers.
  - Sources: https://forum.godotengine.org/t/player-not-colliding-with-platforms/147574
- **A Godot projectile keeps the player horizontal position instead of flying straight** (`fm_godot_projectile_parented_to_player_follows_player`; engine godot; platforms web, pc, mobile; code type gdscript; game types any)
  - Symptom: My bullets move sideways with the player after being fired.
  - Fix: A bullet added as a child of the player moves with the player. Add it to the level or another parent that does not move, then set its global_position after add_child. Use is_action_just_pressed to fire once per press; is_action_pressed spawns about 60 bullets per second while held. Free bullets that leave the screen with VisibleOnScreenNotifier2D screen_exited.
  - Root cause: A child node inherits its parent transform, so a projectile parented to a moving shooter follows it.
  - Self-check (runtime): Fire a projectile and move the player sideways while it travels. Pass when: The projectile path does not change when the player moves.
  - Sources: https://forum.godotengine.org/t/vertical-shootemup-projectile-retains-x-position-of-the-player/147753
- **MonoGame collision for a rotated sprite is wrong when tested with axis-aligned rectangles or slow pixel checks** (`fm_monogame_rotated_sprite_collision_by_axis_aligned_bounds`; engine monogame; platforms pc, mobile, console; code type csharp; game types any)
  - Symptom: My rotated icon collides at the wrong places, and pixel counting on a back buffer is slow.
  - Fix: Replace back-buffer pixel counting with geometry: test rotated rectangles as oriented boxes, for example with separating axes, or transform the other object into the sprite local space and test against its unrotated rectangle. Use the same rotation origin for drawing and collision; in the report the rotation was around the front of the icon rather than its centre, which shifted the collision shape.
  - Root cause: Axis-aligned bounds and drawing origins do not follow rotation, so a rotated sprite needs a collision test and origin that match its drawn rotation.
  - Self-check (runtime): Rotate the sprite through several angles and test collisions at its corners and edges. Pass when: Collisions match the drawn rotated sprite at every angle.
  - Sources: https://community.monogame.net/t/2d-collision-detection-drawing-on-a-backscreen/18980

### Wave 16 challenge nodes (5)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Phaser Matter collisions stop working after several level restarts because nextCategory() runs out of bits** (`fm_phaser_matter_nextcategory_exhausts_bits_after_restarts`; engine phaser; platforms web; code type js_ts; game types any)
  - Symptom: After restarting a level a few times, collisions stop and bodies fall through the floor.
  - Fix: Assign fixed power-of-two collision categories (1, 2, 4, 8, ...) instead of calling this.matter.world.nextCategory() on every scene create. Calling this.matter.world.resetCollisionIDs() was also suggested.
  - Root cause: A category allocator that keeps advancing across scene restarts eventually shifts past the width of the bit mask, so later categories no longer match.
  - Self-check (runtime): Restart the scene more times than the number of categories per scene allows and check that a test body still collides with the floor. Pass when: Collisions still register after many restarts.
  - Sources: https://phaser.discourse.group/t/unintuitive-matter-physics-nextcategory-behavior/14962
- **Box2D bodies collide but do not rotate** (`fm_box2d_fixture_without_density_does_not_rotate`; engine core; platforms mobile; code type cpp; game types any)
  - Symptom: Box2D bodies detect and resolve collisions but refuse to rotate.
  - Fix: Set fixtureDef.density before calling CreateFixture.
  - Root cause: A fixture created with zero density gives the body no mass or rotational inertia.
  - Self-check (runtime): After creating each dynamic body, assert its mass and inertia are above zero. Pass when: Every dynamic body has positive mass and inertia.
  - Sources: https://gamedev.stackexchange.com/q/15973
- **Interpolated physics motion is jumpy because the previous state resets every frame** (`fm_interpolation_previous_state_reset_every_render_frame`; engine android; platforms mobile; code type cpp; game types any)
  - Symptom: Motion interpolated between fixed physics steps looks jumpy.
  - Fix: Update the previous-position state only inside the loop that runs physics steps, not on every render frame.
  - Root cause: Interpolation needs the state from the last physics step; overwriting it each render frame collapses the interpolation.
  - Self-check (log): Log previous and current positions across frames between physics steps. Pass when: The previous position changes only when a physics step runs.
  - Sources: https://gamedev.stackexchange.com/q/18724
- **Object spawned outside the play bounds seems to lag before appearing** (`fm_spawn_outside_play_bounds_stalls_object`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: A launched object appears late, which looks like a collision-detection slowdown.
  - Fix: Move the spawn point inside the playable bounds.
  - Root cause: An object spawned outside the simulated area is pushed around by boundary handling before it enters play.
  - Self-check (runtime): Assert every spawn position lies inside the play bounds. Pass when: All spawns are inside the bounds.
  - Sources: https://gamedev.stackexchange.com/q/48345
- **Phaser Arcade bodies still overlap even with a collider between them** (`fm_phaser_arcade_dynamic_bodies_overlap_despite_collider`; engine phaser; platforms web; code type js_ts; game types any)
  - Symptom: Two dynamic Arcade bodies with a registered collider sometimes overlap visibly.
  - Fix: Raise fps above 60 or overlapBias above 4 in the Arcade Physics config, or add a duplicate collider for the same bodies.
  - Root cause: Arcade Physics separates bodies in a limited number of passes per step, so some overlap can remain.
  - Self-check (runtime): Push one body into another and measure the overlap depth. Pass when: Overlap stays within the accepted tolerance.
  - Sources: https://phaser.discourse.group/t/two-arcade-bodies-overlap-in-v-3-80-1/14252

### Wave 17 challenge nodes (7)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **SpriteKit contact handling needs to know which two categories touched** (`ch_spritekit_contact_pair_from_combined_category_mask`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: Contact callbacks become long if-else chains that sort bodyA and bodyB, and get confusing when several bodies overlap.
  - Fix: Combine the two bodies' category bit masks with bitwise OR into one contact mask and switch on it, with a case for each category pair such as RedBallCategory | GreenBarCategory; pick the specific node by comparing one body's mask.
  - Root cause: not stated
  - Self-check (runtime): Trigger each category pair, including while bodies overlap. Pass when: Each pair runs only its own case.
  - Sources: https://gamedev.stackexchange.com/q/118670
- **Ball bounces the wrong way when it clips the corner of an obstacle** (`fm_ball_corner_hit_reflects_on_wrong_axis`; engine ios; platforms mobile; code type swift_objc; game types arcade)
  - Symptom: A ball that hits the flat side of an obstacle bounces correctly by inverting one speed component, but a glancing hit on a corner deflects wrongly.
  - Fix: Reflect the velocity over a surface normal: use axis normals on flat sides, and on corners use the normalized vector from the corner to the ball center, then apply a reflect function for that normal.
  - Root cause: Inverting x or y speed only handles axis-aligned sides; a corner needs a diagonal normal.
  - Self-check (runtime): Fire the ball at each corner at several angles. Pass when: The outgoing direction matches reflection about the corner-to-center normal.
  - Sources: https://gamedev.stackexchange.com/q/183742
- **Android game timed events run from a TimerTask outside the game loop** (`fm_android_timertask_ignores_pause_and_frame_timing`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Timed game events such as spawning are driven by a TimerTask, so they do not follow game pauses or frame-rate changes.
  - Fix: Remove the TimerTask and update the game each frame in the main loop using deltaTime from the system clock, accumulating it to trigger timed events.
  - Root cause: A TimerTask runs on its own thread, independent of the game loop, so it cannot account for pausing or slow frames.
  - Self-check (runtime): Pause the game during a timed countdown and resume. Pass when: The countdown does not advance while paused.
  - Sources: https://gamedev.stackexchange.com/q/35261
- **libGDX Box2D bodies move wrongly when velocity is multiplied by delta time** (`fm_libgdx_box2d_velocity_scaled_by_delta_before_step`; engine libgdx; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Box2D bodies move at the wrong speed or inconsistently when the code scales their velocity by delta time as it does for non-physics objects.
  - Fix: Do not scale Box2D velocities by delta time; pass the delta time straight to World.step with the velocity and position iteration counts, and Box2D moves the bodies.
  - Root cause: Box2D already integrates velocity over the time step it is given.
  - Self-check (runtime): Run the same scene at different frame rates and compare body positions after a fixed time. Pass when: Bodies end in the same place.
  - Sources: https://gamedev.stackexchange.com/q/133757
- **AndEngine shape rotates visually but its physics collisions do not** (`fm_andengine_rotating_shape_does_not_rotate_physics_body`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: A physics shape rotated with a rotation modifier turns on screen, but other bodies still collide with it as if it had not rotated.
  - Fix: Rotate the Box2D physics body instead of the shape; in AndEngine the shapes follow their physics bodies, not the other way round.
  - Root cause: Only the visual Shape was rotated, while collisions use the physics body.
  - Self-check (runtime): Rotate the body and drop a test object onto it. Pass when: The collision matches the visible rotation.
  - Sources: https://gamedev.stackexchange.com/q/33933
- **libGDX sprite drawn offset from its Box2D body** (`fm_libgdx_sprite_origin_set_after_position_offsets_body`; engine libgdx; platforms mobile; code type java_kotlin; game types any)
  - Symptom: A sprite linked to a Box2D body appears shifted, as if the body sat at the sprite's lower left corner.
  - Fix: Set the sprite origin to its center, width/2 and height/2, before setting its position.
  - Root cause: The origin was set after the position, so the placement used the old origin.
  - Self-check (runtime): Sync the sprite to its body and compare centers. Pass when: The sprite center matches the body position.
  - Sources: https://gamedev.stackexchange.com/q/26193
- **Pixel-perfect collision between rotated bitmap sprites** (`ch_pixel_perfect_collision_rotated_sprites_common_space`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Pixel-perfect collision works for unrotated bitmaps but not when sprites are rotated by arbitrary angles.
  - Fix: First reject with a bounding box test; then transform each candidate pixel of one sprite into the other sprite's local space with translation, scale and rotation matrices, and compare pixels there.
  - Root cause: Pixels of rotated sprites live in different local spaces, so they must be compared in one common space.
  - Self-check (runtime): Rotate two sprites through many angles with known overlaps. Pass when: Collisions are reported only when opaque pixels overlap.
  - Sources: https://gamedev.stackexchange.com/q/23603

### Wave 18 challenge nodes (3)

Added by Wave 18 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **GameMaker physics player never lands because the block has no collision event** (`fm_gamemaker_physics_collision_event_missing_on_other_object`; engine gamemaker; platforms pc, mobile; code type none; game types platformer)
  - Symptom: In a room set as a physics world with gravity, the physics-enabled player falls through or never registers landing on a block, and the collision event on the player never fires.
  - Fix: Add a collision event for the block with the player as well as the player's collision event with the block, even if the block's event only holds a comment. Both objects also need physics enabled.
  - Root cause: In the reported setup the physics collision was only handled on one side, so the collision event never ran.
  - Self-check (runtime): Drop the physics player onto each platform type. Pass when: The player lands and the collision event fires.
  - Sources: https://gamedev.stackexchange.com/q/40043
- **GameMaker platformer character stops falling a little above the ground** (`fm_gamemaker_airborne_check_looks_ahead_by_fall_speed`; engine gamemaker; platforms pc, mobile; code type none; game types platformer)
  - Symptom: A falling character stops a little before landing on the ground.
  - Fix: Do not test airborne state with place_free(x, y + speedAir). Check place_free(x, y) at the current position, and when the character overlaps the ground, measure the overlap from its position relative to the ground and move it out by that amount so it stops exactly on the surface.
  - Root cause: Checking place_free one fall-speed ahead fails as soon as the projected position touches the floor, so the character is treated as grounded while still above it.
  - Self-check (runtime): Drop the character from several heights and at several fall speeds. Pass when: The character stops exactly on the ground surface every time.
  - Sources: https://gamedev.stackexchange.com/q/98685
- **GDevelop external tilemap collision masks are offset from Tiled props** (`fm_gdevelop_external_tilemap_image_collection_collision_placed_from_top`; engine gdevelop; platforms pc, mobile, web; code type visual_scripting; game types any)
  - Symptom: With an External Tilemap collision mask object linked to a Tiled TMJ file, the debug collision masks are shifted away from the visual tiles, and about half of the collisions do not register.
  - Fix: Update to a GDevelop version that includes the fix for collision shapes of tiles from image collection tilesets.
  - Root cause: Collision shapes of tiles from image collection tilesets, such as props, houses and trees bigger than the grid, were placed from the top of their cell instead of the bottom, and shapes going outside their cell were ignored by collision conditions.
  - Self-check (runtime): Enable debug mode on the external tilemap collision mask and walk into each prop. Pass when: Collision shapes line up with the props and collisions register.
  - Sources: https://github.com/4ian/GDevelop/issues/9217

### Wave 19 challenge nodes (14)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Cocos character controller with a rigid body rotates and loses stability** (`fm_cocos_character_controller_rigidbody_rotates_from_angular_forces`; engine cocos; platforms pc, mobile, web; code type js_ts; game types any)
  - Symptom: A third-person character that combines a CharacterController with a rigid body in the native physics world does not behave correctly in collisions.
  - Fix: Set the angular forces on the rigid body to 0, and follow the CapsuleCharacterController setup shown in the example project linked in the thread.
  - Root cause: Angular forces on the rigid body make the character rotate.
  - Self-check (runtime): Push the character into obstacles with angular forces set to 0. Pass when: The character stays upright and does not spin.
  - Sources: https://forum.cocosengine.org/t/how-to-properly-use-charactercontroller-in-a-3d-physics-world/59935
- **Cocos3D Bullet physics body does not line up with its mesh node** (`fm_cocos3d_bullet_body_created_at_zero_translation`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: A physics body, including one with a hole, ends up away from the visible mesh node position.
  - Fix: Copy the mesh node to a new instance, set its location, and initialize the btDefaultMotionState transform with the node's location for both the rotation and the translation.
  - Root cause: The physics body was initialized with a transform whose translation was zero, so it did not match the node position.
  - Self-check (runtime): Create the body and compare its position with the mesh node. Pass when: The physics body and the mesh overlap.
  - Sources: https://gamedev.stackexchange.com/q/58797
- **AndEngine Box2D structure of connected bodies should rotate around its center on impact** (`ch_box2d_rotate_group_of_bodies_welded_to_circle_with_revolute_joint`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: A hexagon structure of ball bodies should rotate as a whole around its center when another ball hits it.
  - Fix: Weld the ball bodies to a large circle body with weld joints, then attach that circle body to the center with a revolute joint.
  - Root cause: not stated
  - Self-check (runtime): Hit the structure with a ball. Pass when: The whole structure rotates around the center.
  - Sources: https://gamedev.stackexchange.com/q/92148
- **Board game match search is too slow on Android browsers** (`ch_match_board_linear_scan_for_straight_line_runs`; engine web; platforms mobile, web; code type js_ts; game types match3, puzzle)
  - Symptom: An HTML5 board game on Android places tiles and must find 4 or more tiles of the same color or shape.
  - Fix: Scan the board once per direction, keeping runs of consecutive cells with the same shape or color, and mark a run when it reaches the required length. This is O(n) per direction and only finds straight-line matches, not groups of touching tiles.
  - Root cause: not stated
  - Self-check (runtime): Place tiles that form straight runs and bent groups. Pass when: Straight runs of the required length are marked, and the scan stays linear.
  - Sources: https://gamedev.stackexchange.com/q/51837
- **Platformer character collides from the wrong side** (`fm_platformer_side_collision_without_minimum_penetration_axis`; engine android; platforms mobile; code type cpp; game types platformer)
  - Symptom: In a 2D platformer, the player is pushed out of platforms on the wrong side.
  - Fix: Use a collision check that compares overlap on each side and resolves along the side with the smallest penetration, moving the player out on the left, right, top or bottom as appropriate.
  - Root cause: Simple intersection checks did not determine which side was hit, so the position correction went the wrong way.
  - Self-check (runtime): Hit platforms from each side. Pass when: The player is pushed out on the side it came from.
  - Sources: https://gamedev.stackexchange.com/q/109812
- **Detecting whether a sprite has left the camera view in LibGDX** (`ch_libgdx_detect_sprite_left_camera_with_frustum`; engine libgdx; platforms pc, mobile, web; code type java_kotlin; game types any)
  - Symptom: The game needs to know when a sprite is outside the camera view.
  - Fix: Use camera.frustum.pointInFrustum on the sprite's position, or test its corners, to see whether it is inside the view.
  - Root cause: not stated
  - Self-check (runtime): Move a sprite out of view. Pass when: The check reports it outside once it leaves.
  - Sources: https://gamedev.stackexchange.com/q/23544
- **AndEngine enemies from off-screen spawn zones only come from one side** (`fm_andengine_enemies_all_move_left_hardcoded_vector`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Enemies spawn off screen on four sides and should move toward a sprite in the center, but only the ones on the right appear.
  - Fix: Change the mover method to take target coordinates and step toward the target on each axis, then call it with the center sprite's position.
  - Root cause: The update loop moved every enemy by a hardcoded (-10, 0), so all enemies moved left.
  - Self-check (runtime): Spawn enemies on all four sides. Pass when: Enemies from every side move toward the center.
  - Sources: https://gamedev.stackexchange.com/q/110273
- **LibGDX jump does not reach a consistent height** (`fm_libgdx_gravity_treated_as_distance_not_acceleration`; engine libgdx; platforms mobile; code type java_kotlin; game types platformer)
  - Symptom: A platformer character does not reach the intended jump height at a set point in time.
  - Fix: Treat gravity as acceleration: apply it to velocity over delta time and velocity to position over delta time, keeping units consistent.
  - Root cause: The gravity value was used as a distance and applied directly, without accounting for time.
  - Self-check (measure): Jump at different frame rates and record the peak height. Pass when: The peak height is consistent.
  - Sources: https://gamedev.stackexchange.com/q/20791
- **AndEngine Box2D body bounciness cannot be changed during play** (`ch_box2d_change_restitution_on_body_fixtures_at_runtime`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: The character's elasticity is set in its fixture definition, and the game needs to change it while running.
  - Fix: Walk the body's fixture list with getFixtureList and call setRestitution on each fixture.
  - Root cause: Restitution is a property of each fixture, and there is no setElasticity on the body.
  - Self-check (runtime): Change restitution during play and drop the body. Pass when: The bounce changes.
  - Sources: https://gamedev.stackexchange.com/q/57047
- **LibGDX collision checks between randomly generated actors** (`ch_libgdx_collision_between_random_actors_by_bounds`; engine libgdx; platforms pc, mobile, web; code type java_kotlin; game types any)
  - Symptom: Bullets and enemies are generated at random, and the game needs to detect overlaps and remove them.
  - Fix: Give each actor a Rectangle bounds updated with its position, keep enemies and bullets in lists, and use nested loops to test overlaps and remove the actors that hit.
  - Root cause: Actors did not expose bounds and there was no loop over pairs.
  - Self-check (runtime): Fire bullets at enemies. Pass when: Overlapping bullets and enemies are detected and removed.
  - Sources: https://gamedev.stackexchange.com/q/87889
- **Restricting object rotation to some axes with quaternions goes wrong** (`fm_webgl_incremental_quaternion_axis_rotation_adds_unwanted_rotation`; engine webgl; platforms web, mobile; code type js_ts; game types any)
  - Symptom: Rotating an object only around chosen axes with quaternions produces unwanted rotation.
  - Fix: Keep yaw and pitch as Euler angles, update them separately, and convert them to a quaternion with a yaw-pitch-roll conversion before building the matrix.
  - Root cause: Combining incremental axis rotations as quaternions introduced rotation on the unwanted axis.
  - Self-check (runtime): Rotate repeatedly around the allowed axes. Pass when: No rotation appears on the excluded axis.
  - Sources: https://gamedev.stackexchange.com/q/72950
- **Character jump should follow a parabolic arc** (`ch_android_parabolic_jump_with_gravity_on_vertical_velocity`; engine android; platforms mobile; code type java_kotlin; game types platformer)
  - Symptom: The main character should move in a parabola when jumping.
  - Fix: No physics engine is needed: give the jump an upward vertical velocity and add gravity to that velocity each frame, updating position from velocity.
  - Root cause: not stated
  - Self-check (runtime): Make the character jump. Pass when: The path is a smooth arc.
  - Sources: https://gamedev.stackexchange.com/q/30682
- **Setting the mass of a dynamic Box2D body in AndEngine** (`ch_box2d_set_dynamic_body_mass_with_massdata`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: A dynamic body's mass needs to be set directly.
  - Fix: Get the body's MassData, change its mass value, and apply it back with setMassData.
  - Root cause: not stated
  - Self-check (runtime): Set the mass and read it back. Pass when: The body reports the new mass.
  - Sources: https://gamedev.stackexchange.com/q/35225
- **Bullets fired from a ship orbiting a sphere should fly off along the tangent** (`ch_unity_bullet_orbits_then_flies_off_tangent`; engine unity; platforms pc, mobile; code type csharp; game types shooter)
  - Symptom: A ship orbits a sphere, and its bullets should leave along the tangent instead of continuing to orbit.
  - Fix: Keep a timer for each bullet, count it down in FixedUpdate, and when it reaches zero switch from RotateAround to moving straight along the tangent direction, such as transform.forward, times speed.
  - Root cause: not stated
  - Self-check (runtime): Fire bullets while orbiting. Pass when: Bullets leave along the tangent after the timer.
  - Sources: https://gamedev.stackexchange.com/q/50115

### Wave 32 challenge nodes (1)

Added by Wave 32 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **GDevelop Physics 3D world gravity set on Y changes X, and Z gravity 0 becomes the default gravity** (`fm_gdevelop_physics3d_world_gravity_y_changes_x_and_zero_z_becomes_default`; engine gdevelop; platforms web, pc, mobile; code type js_ts; game types any)
  - Symptom: Changing the Physics 3D world gravity on the Y axis also changes the X gravity. Setting the Z gravity to 0 does not remove gravity; it falls back to the default.
  - Fix: Update to a GDevelop release that fixes the gravity setters. Until then, set all three gravity components explicitly after changing one, and use a tiny nonzero value such as 0.00000001 to imitate no gravity.
  - Root cause: The gravity setters mixed up internal axis values, and a Z gravity of exactly 0 was treated as unset, so the default gravity was used.
  - Self-check (runtime): Set the Physics 3D world gravity Y to a new value and read X, then set Z to 0 and check whether objects still fall. Pass when: Changing Y leaves X unchanged, and Z set to 0 produces no gravity.
  - Sources: https://github.com/4ian/GDevelop/issues/8605

## Wave 37: Challenge Playbook & Micro-Insights

### PlayCanvas trigger leave and collision end events stop firing after reloading the same scene (`ch_playcanvas_scene_reload_stale_collision_cache`)
- **Platforms / Engine / Language:** web | `playcanvas` | js_ts
- **Symptom:** After a scene is reloaded, objects enter triggers normally but triggerleave and collisionend events no longer fire.
- **Root cause:** The rigid body's collision cache was keyed by entity GUID and retained destroyed entities; reloading recreated entities with the same GUIDs before a physics step, and cleanup then inspected the destroyed entity.
- **Fix:** Upgrade to a PlayCanvas version that clears cached collisions when a collision component is removed.
- **Self-check (runtime):** Load a scene, overlap a trigger, reload the same scene immediately, move the new entity into and out of the trigger, and count leave events. Pass when: Each exit produces one triggerleave or collisionend event after every reload.
- **Micro-insights:** The upstream fix listens to the collision component's beforeremove event, covering both triggers and rigid bodies.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/pull/8898)

### Unreal pawn's overlap handler triggers on the pawn's own components (`ch_unreal_pawn_overlap_detects_own_components`)
- **Platforms / Engine / Language:** unknown | `unreal` | cpp
- **Symptom:** A pawn that collects items through begin-overlap events fires its handler for itself, or fires as soon as it spawns.
- **Root cause:** Different components of the same actor overlap each other, and component-level overlap events report those internal overlaps.
- **Fix:** Ignore overlaps where OtherActor is the pawn itself or is null, use AActor::NotifyActorBeginOverlap to detect other actors, or configure collision profiles so the pawn's own components do not overlap.
- **Self-check (runtime):** Spawn the pawn in an empty test level and assert no collection event fires, then move it into a collectible and assert exactly one event. Pass when: Self-overlaps are ignored and overlaps with other actors are still detected.
- **Micro-insights:** Logging the other component identifies which pair of the pawn's own components caused the event.
- **Playbooks:** [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://stackoverflow.com/q/62290837), [2](https://stackoverflow.com/a/64531720)
- **Attribution:** Stack Overflow question 62290837 by 13173633; answer 64531720 by 196964; licensed CC BY-SA 4.0; https://stackoverflow.com/q/62290837; content paraphrased

### Unreal pawn twists uncontrollably when its physics root collides with its own child actors (`ch_unreal_child_actor_collision_unstable_physics`)
- **Platforms / Engine / Language:** unknown | `unreal` | cpp, blueprint
- **Symptom:** A physics-simulated pawn built from a root static mesh and several child actor components twists and rolls out of control.
- **Root cause:** Overlapping root and child collision shapes push against each other within the same simulated assembly, making the physics unstable.
- **Fix:** Create a custom collision preset for the root mesh that collides with the world but ignores the pawn's own child actors. Keep the root able to collide with the world.
- **Self-check (runtime):** Spawn the pawn above a flat floor, simulate it, and measure its angular velocity and resting height. Pass when: The pawn settles on the floor without uncontrolled rotation and does not fall through the world.
- **Micro-insights:** Disabling all collisions on the root is also a poor choice if the pawn should land on the world; the custom preset preserves world collisions.
- **Playbooks:** [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://stackoverflow.com/q/43443222), [2](https://stackoverflow.com/a/43449352)
- **Attribution:** Stack Overflow question 43443222 by 1068397; answer 43449352 by 7834504; licensed CC BY-SA 3.0; https://stackoverflow.com/q/43443222; content paraphrased

### Bevy Replicon does not send empty replicated entities created before a client connects (`ch_bevy_replicon_empty_entities_missing_for_late_clients`)
- **Platforms / Engine / Language:** unknown | `bevy_replicon` | rust
- **Symptom:** A client that joins an existing session is missing replicated entities that have no components, while entities with components appear.
- **Root cause:** Empty entities were sent only when their marker was added during the current tick, so entities created before the connection were skipped.
- **Fix:** Upgrade bevy_replicon to a version containing the fix for empty entities created before connection, which checks the mutation tick for those entities.
- **Self-check (runtime):** Spawn an empty replicated entity and a replicated entity with a component on the server, then connect a client and compare the client's entities with the server's. Pass when: The late client receives both entities.
- **Micro-insights:** Entities with components were unaffected because their replication already checked the last mutation tick.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://github.com/simgine/bevy_replicon/pull/584)

### Babylon.js WebXR anchor gets a wrong orientation when its rotation quaternion is null (`ch_babylon_webxr_anchor_null_rotation_quaternion`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** An object placed as a WebXR anchor faces the wrong way, and applying more rotation makes the orientation worse.
- **Root cause:** Babylon.js uses the Euler rotation property by default and leaves rotationQuaternion null, so copying rotationQuaternion directly passes no orientation.
- **Fix:** Convert the source Euler rotation with rotation.toQuaternion(), or make sure rotationQuaternion is populated, before passing the orientation to addAnchorAtPositionAndRotationAsync.
- **Self-check (runtime):** Place an anchor from an object that has an Euler rotation and a null rotationQuaternion, and compare the anchor's orientation with the source object's orientation. Pass when: The anchor orientation matches the source object.
- **Micro-insights:** The reporter confirmed that converting the Euler rotation fixed the anchor.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-37-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/camera-attached-object-get-orientation-flipped-when-attached-to-webxr-anchor-playground-included/43395)

### Bevy Replicon mixes up client and server events when a bidirectional event uses one internal type (`ch_bevy_replicon_bidirectional_remote_events_wrong_side`)
- **Platforms / Engine / Language:** unknown | `bevy_replicon` | rust
- **Symptom:** An event triggered by a client is handled by the system meant to handle events coming from the server.
- **Root cause:** Using the same internal event type for both directions let the server-to-client handling system consume triggers that originated on the client.
- **Fix:** Keep client-originated and server-originated events in distinct types internally, or upgrade bevy_replicon to a version containing the bidirectional event fix.
- **Self-check (runtime):** Register a bidirectional event, send it once from the client and once from the server, and count how many times each direction's handler runs. Pass when: Each message reaches only the handler for its direction, exactly once.
- **Micro-insights:** Test both directions separately, because a one-direction test would not reveal the mix-up.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://github.com/simgine/bevy_replicon/pull/496)

## Wave 38: Challenge Playbook & Micro-Insights

### A Phaser Arcade player gets stuck in a wall of stacked blocks when jumping while moving (`ch_phaser_arcade_stuck_between_stacked_blocks_interior_edges`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** The player collides correctly with blocks or tiles, but when jumping and moving left or right into a stack of blocks, the player catches or sticks partway up the wall.
- **Root cause:** Each block has its own body, and the edges where two blocks meet act as collision edges. A jumping body that overlaps those interior edges can be caught by them.
- **Fix:** Build the wall so the touching faces between stacked blocks are not treated as collision edges, for example by adjusting the tile or block checkCollision faces to remove interior edges. If the player still slides into the wall, the reporter also stopped horizontal velocity and let the player fall naturally after hitting the wall.
- **Self-check (runtime):** Run a bot that jumps while moving into each stacked wall and record whether the body stops mid-wall or passes along it. Pass when: The player slides along or falls from the wall without getting stuck.
- **Micro-insights:** The original reporter said removing interior edges solved part of the problem and added the velocity change for the rest.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://phaser.discourse.group/t/arcade-physics-stuck-in-wall-if-jumping-while-moving/7406)

### A Phaser Arcade body pops to the top of a jump-through platform or teleports back at a tile corner (`ch_phaser_arcade_tile_bias_pops_or_teleports_body`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** With one-way platforms, a body that overlaps the top of a tile is pushed up to the top of the tile. In another case, a body pushed diagonally into a tilemap wall corner is teleported back.
- **Root cause:** TILE_BIAS controls how far a body may overlap a tile before Arcade decides which side to separate it from. A bias that is too large lets overlaps resolve to the wrong side.
- **Fix:** Tune this.physics.world.TILE_BIAS for the tile size and speeds in the game. Reported values include 12 for jump-through platforms and the tile size (8) for the corner teleport. Lowering the body's maximum downward velocity can also help with fast falls.
- **Self-check (runtime):** Drop the body from several heights onto one-way platforms and push it diagonally into corners, recording positions each frame. Pass when: The body passes through one-way platforms from below and never jumps to an unexpected position at corners.
- **Micro-insights:** Setting TILE_BIAS very low (8 or less in one report) let the player fall through platforms after long drops, so there is a trade-off.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://phaser.discourse.group/t/arcade-physics-jump-through-platforms-glitch/7284), [2](https://phaser.discourse.group/t/arcade-body-teleports-back-when-pushing-against-a-corner/2184)

### Changing a Phaser sprite's origin does not move its static physics body (`ch_phaser_arcade_static_body_not_updated_after_origin_change`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** After setOrigin changes a sprite's origin, the static physics body stays where it was, so collisions happen at the wrong place.
- **Root cause:** Static bodies do not update themselves when their sprite changes, unlike dynamic bodies.
- **Fix:** After changing the origin, size or position of a sprite with a static body, call refreshBody() on it so the static body is recalculated.
- **Self-check (runtime):** Enable Arcade debug drawing, change the origin, and compare the debug body outline with the sprite bounds. Pass when: The static body outline matches the sprite after the change.
- **Micro-insights:** Dynamic bodies update automatically, so this mainly affects static bodies.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://phaser.discourse.group/t/setorigin-doesnt-affect-on-physics-center/1804)

### Phaser Arcade body.touching.down stays false on a tilemap even when the player stands on it (`ch_phaser_arcade_body_touching_down_false_on_tilemap`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** The player stands on tilemap ground and the collision callback runs, but body.touching.down is false, so jump code thinks the player is airborne.
- **Root cause:** The touching flags describe contact during separation, while blocked flags record that the body was stopped by something in that direction. On tilemaps the touching flag may not stay set.
- **Fix:** Check body.blocked.down instead of body.touching.down when testing whether the player is standing on tilemap ground.
- **Self-check (runtime):** Stand the player on tilemap ground and log body.touching.down and body.blocked.down each frame. Pass when: The grounded check used by jump code is true whenever the player stands on the ground.
- **Micro-insights:** Spawned objects can also report unreliable flags right after creation, so check grounded state after the first physics step.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://phaser.discourse.group/t/arcade-physics-body-touching-down-not-true-when-using-tilemaps-and-colliders/12022)

### A Babylon.js Havok mesh grows, but its physics shape stays the same size (`ch_babylon_physics_shape_does_not_follow_mesh_scaling`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** A mesh is scaled up by animation or code, but collisions still happen at the original size.
- **Root cause:** A physics shape is created with fixed dimensions and does not automatically follow later changes to the mesh's scaling.
- **Fix:** When the mesh scale changes, recreate the physics shape from the mesh's current scaling and assign it to the body, for example a sphere whose radius is the initial radius times the scaling.
- **Self-check (runtime):** Scale the mesh through its growth range and drop a test object onto it at several scales, recording contact distance. Pass when: Contacts happen at the visible surface at every tested scale.
- **Micro-insights:** Recreating shapes often can cost performance; update only when the scale changes noticeably.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/synchronizing-the-scaling-of-physicsshapes-with-a-mesh/53520)

### A fast Babylon.js bullet moved as a kinematic body passes through a static wall (`ch_babylon_kinematic_bullet_passes_through_static_wall`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** A bullet is moved along a path as a kinematic physics body. At high speed it passes through a static wall piece without a collision.
- **Root cause:** Kinematic and static bodies are not moved by the solver, so collisions between them are not reliably resolved. A fast body can also cross a thin wall within one step, and a kinematic bullet can hit objects behind the wall before it is disposed.
- **Fix:** Detect fast projectile hits with a raycast (or shape cast) from the previous position to the new position each frame, instead of relying on kinematic-versus-static collisions.
- **Self-check (runtime):** Fire projectiles at a thin wall across a range of speeds and record whether each shot registers a hit on the wall. Pass when: Every shot that crosses the wall registers a hit on the wall and not on objects behind it.
- **Micro-insights:** A commenter noted that kinematic bodies should not collide with static ones at all, suggesting the partial workaround relied on unintended behavior.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/animated-mesh-wont-collide-with-static-mesh-if-speed-too-high/45434)

### A Rapier kinematic character controller is not pushed by moving bodies while it stands still (`ch_rapier_character_controller_not_pushed_when_idle`)
- **Platforms / Engine / Language:** web, pc | `web` | rust
- **Symptom:** A moving platform or kinematic cube pushes into a character that is not trying to move. The character is not pushed and the moving body passes into or through it.
- **Root cause:** The controller skipped work when the desired translation was zero, an early exit meant to save time. Maintainers agreed the resulting behavior was not what users expect and treated it as a bug.
- **Fix:** Update to Rapier 0.35.0 or later, which includes the fix from pull request 979. On older versions, give the controller a tiny desired movement or handle pushing separately, and test the result.
- **Self-check (runtime):** Stand the character still in the path of a moving kinematic body and record overlaps each step. Pass when: The character is pushed or blocked without overlapping the moving body.
- **Micro-insights:** Fixed in pull request 979, merged 2026-08-07, and included in v0.35.0 and later tags.
- **Currency:** current. Pull request 979 lists Fix #485, merged 2026-08-07, and is contained in tag v0.35.0.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://github.com/dimforge/rapier/issues/485), [2](https://github.com/dimforge/rapier/pull/979)

### A character in an AI-built browser 3D game walks through walls even though a physics library is included (`ch_ai_built_web_3d_character_clips_through_walls_seams`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** A coding agent adds a physics library such as Rapier, reports the collision fixed, but in play the character still passes through walls.
- **Root cause:** Replies under a reuse-first component list say wall clipping often comes from integration mistakes rather than a missing library: mismatched units or origins, missing colliders, direct position writes that skip collision resolution, and mixed library versions that lead agents to invent APIs.
- **Fix:** Consider, but test: check the seams between systems. Make sure the render mesh and collider use the same units, origin and scale; give the character a collider such as a capsule; move it through the character controller with velocities instead of writing positions; pin library versions in package.json; and add one component at a time in a small scene with a collision check.
- **Self-check (runtime):** Run a bot along paths that press into every wall and doorway, and record any frame where the character capsule overlaps wall colliders or ends up on the far side. Pass when: The character never overlaps or passes through walls on the tested paths.
- **Micro-insights:** Evidence status: consider_but_test, low confidence. Test: reproduce each suspected cause in a minimal scene, fix only that cause, and rerun the overlap audit. Pinning versions also relates to the existing node on agent instructions that do not pin engine versions.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://x.com/Jackmudr/status/2138771683096080665)

### Grabbing a group of objects with a three.js WebXR controller moves it to the wrong place (`ch_threejs_webxr_group_grab_needs_attach_not_add`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** Following the WebXR dragging example, code parents a group to the controller with add when grabbed. The group jumps or appears at the wrong position.
- **Root cause:** add keeps the local transform, so the object is reinterpreted in the new parent's space. attach converts the local transform so the world position and rotation stay the same.
- **Fix:** Reparent with attach instead of add, for example controller.attach(group) when grabbing and scene.attach(group) when releasing, so the group's world transform is preserved.
- **Self-check (runtime):** Grab and release the group several times at different controller positions and record its world position before and after each reparent. Pass when: The group's world position and rotation do not jump when it is grabbed or released.
- **Micro-insights:** The reporter found the fix after noticing the wrong method was used.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://discourse.threejs.org/t/moving-a-group-of-objects-with-three-webglrenderer-webxr/72185)

### A Babylon.js effect that depends on camera position looks wrong in WebXR stereo (`ch_babylon_webxr_stereo_uses_rig_camera_instead_of_current_eye`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** Code that renders a view-dependent texture, such as a transmissive cube texture, uses camera.position. It works on desktop, but in WebXR the result looks as if it were seen from the wrong viewpoint.
- **Root cause:** In stereo rendering the scene is drawn once per eye from separate eye cameras, so the main or rig camera position is not the viewpoint of the current draw.
- **Fix:** Use the camera currently being rendered. Store it from scene.onBeforeCameraRenderObservable, which fires for each eye camera, and use that camera for view-dependent rendering. The rig cameras array of the WebXR camera is another way to reach both eyes.
- **Self-check (runtime):** In an XR emulator, capture both eyes and compare the view-dependent effect with the expected viewpoint for each eye. Pass when: Each eye shows the effect from its own viewpoint, without a visible offset between eyes.
- **Micro-insights:** A related node covers Babylon lens flares computed from the rig camera.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/webxr-stereo-camera-current-origin/44229)

## Wave 39: Challenge Playbook & Micro-Insights

### Damage numbers pile up and hide the fight, or combat hitches when many numbers spawn (`ch_damage_numbers_clutter_and_allocation_hitches`)
- **Platforms / Engine / Language:** roblox, web, pc, mobile | `core` | none
- **Symptom:** During busy combat, floating damage numbers overlap into an unreadable stack, critical hits do not stand out, and frame time spikes when many hits happen at once.
- **Root cause:** Each hit can create a new text object, and many simultaneous hits create many objects and layout work in one frame. Without a cap or pooling, feedback becomes clutter and allocation or layout cost causes hitches.
- **Fix:** Consider, but test: make each number pop, scale and fade quickly, draw critical hits larger, cap how many numbers stay on screen, and reuse number objects from a pool instead of creating and destroying them. Tune the cap and lifetime per platform, and offer a setting to turn numbers off.
- **Self-check (measure):** Run a scripted fight that lands many hits per second, count active damage number objects each frame, and record frame time and garbage collection pauses. Pass when: Active numbers never exceed the cap, frame time stays within budget during the burst, and testers can still read the most recent hits.
- **Micro-insights:** Evidence status: consider_but_test, low confidence. Hypothesis: a cap plus pooling keeps damage numbers readable and avoids hitches. Fair test: compare capped pooled numbers with uncapped created numbers in the same scripted fight, measuring readability ratings and frame time. Combat-feel card: damage numbers pop, scale and fade quickly; crits are larger; cap how many stay on screen and pool the objects.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://x.com/leolee_log/status/2138710512137597047)

### Every enemy flies back the same distance when hit, so hits feel fake and bodies pass into walls (`ch_knockback_ignores_target_mass_and_walls`)
- **Platforms / Engine / Language:** roblox, web, pc, mobile | `core` | none
- **Symptom:** Light and heavy enemies receive the same knockback, heavy enemies slide as far as small ones, and knocked-back bodies pass through walls or stop without any feedback.
- **Root cause:** Uniform knockback ignores the physical expectation that heavier bodies move less for the same impulse. Without wall handling, knockback can push bodies into or through geometry.
- **Fix:** Consider, but test: scale knockback by target mass, so light enemies fly farther on a small arc and heavy ones barely move, and stop bodies at walls with visible or audible feedback. Keep knockback deterministic for networked games by computing it from the same mass and hit data on the authority.
- **Self-check (measure):** Hit a light and a heavy enemy with the same attack in a test scene, record displacement, and repeat with a wall behind each enemy. Pass when: The light enemy moves farther than the heavy one, neither passes through the wall, and wall contact gives feedback.
- **Micro-insights:** Evidence status: consider_but_test, low confidence. Hypothesis: mass-scaled knockback with wall stops reads as more believable. Fair test: A/B uniform versus mass-scaled knockback with playtesters rating believability, and measure displacements. Combat-feel card: knockback scaled by mass; light enemies fly farther on a small arc, heavy ones barely move, and walls stop bodies with feedback.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://x.com/leolee_log/status/2138710512137597047)

### Hit feedback that shakes the camera makes VR players uncomfortable or breaks stereo comfort (`ch_vr_hit_feedback_camera_shake_comfort`)
- **Platforms / Engine / Language:** vr | `core` | none
- **Symptom:** Combat feedback copied from a flat-screen game shakes or jolts the camera on hits. In VR the view is the player's head, so shaking it moves the world against the player's real head motion.
- **Root cause:** In VR the camera follows the player's head. Moving the camera independently of the head creates a mismatch between seen and felt motion, which is a common cause of discomfort.
- **Fix:** Consider, but test: keep hit feedback off the VR camera. Use hit stop on the attacker and target only, controller haptics, hit flashes on the target, directional particles and layered sounds. If any camera motion is used, keep it very small, let players turn it off, and test comfort. The card's advice to freeze attacker and target but not the camera fits VR especially well.
- **Self-check (measure):** In a VR comfort test, trigger several hits with camera shake on and off, and record tester comfort ratings and whether any tester stops early. Pass when: Hit feedback is readable without moving the VR camera, comfort ratings are no worse than the no-shake version, and a setting disables any camera motion.
- **Micro-insights:** Evidence status: consider_but_test, low confidence. Hypothesis: non-camera hit feedback keeps impact readable in VR without discomfort. Fair test: compare camera-shake hits with haptics, flash and sound hits in VR and record comfort and impact ratings. Combat-feel card: hit stop briefly freezes the attacker and the target on impact, not the camera, scaled with damage, roughly 30-90 ms. Combat-feel card: screen shake should be small, fast and directional, decaying in about 150 ms, with a cap to avoid motion sickness.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://x.com/leolee_log/status/2138710512137597047)

### Slow motion on kills interrupts play too often, or leaves timers, particles or audio out of sync (`ch_kill_confirm_slow_motion_overuse_and_scaled_timers`)
- **Platforms / Engine / Language:** roblox, web, pc | `core` | none
- **Symptom:** A finishing blow triggers brief slow motion. If it triggers on every kill in a crowd fight, play keeps slowing down. Timers driven by scaled time can also stretch cooldowns, and audio can change pitch.
- **Root cause:** Slow motion changes the flow of time for whatever reads scaled time. Overusing it interrupts play, and systems that read scaled time slow down along with the effect.
- **Fix:** Consider, but test: use a short slow motion, about 200 ms, only on important final blows, with audio ducking, and do not slow every kill. Drive gameplay timers that must stay real-time from unscaled time, and check how the engine treats audio during time scaling.
- **Self-check (measure):** Script a fight with several kills in a row and log each slow-motion trigger, its real duration, and cooldown timers during the effect. Pass when: Slow motion triggers only on the chosen final blows, lasts about the intended real time, and real-time cooldowns are unchanged.
- **Micro-insights:** Evidence status: consider_but_test, low confidence. Hypothesis: rare, short slow motion punctuates final blows without interrupting play. Fair test: compare every-kill slow motion with final-blow-only slow motion and measure completion time and tester ratings. Combat-feel card: kill confirm uses brief slow motion, about 200 ms, on a final blow, with audio ducking; do not slow every kill.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://x.com/leolee_log/status/2138710512137597047)

### First-person weapon bob looks floaty or mechanical while walking (`ch_fps_weapon_bob_symmetric_sine_feels_floaty`)
- **Platforms / Engine / Language:** web, pc, roblox | `core` | none
- **Symptom:** A first-person weapon bobs with a plain sine wave while the player walks. The motion looks floaty and even, without the sense of a footstep landing.
- **Root cause:** A symmetric sine wave spends equal time falling and rising, while a real step drops quickly and rises more slowly. The even motion can read as floating rather than stepping.
- **Fix:** Consider, but test: break the symmetry of the sine wave so the downward part of each step is shorter than the upward part, about 30 percent down and 70 percent up, and add a small figure-eight sway. Keep the bob subtle, and offer a setting to reduce or disable it for players sensitive to motion. In VR, do not apply weapon bob to the camera.
- **Self-check (measure):** Record the weapon's vertical position over several steps for the plain sine and the asymmetric version, and ask testers which feels more like walking. Pass when: The asymmetric curve shows a shorter downward phase, testers rate it at least as good as the sine, and the reduce-bob setting works.
- **Micro-insights:** Evidence status: consider_but_test, low confidence. Hypothesis: an asymmetric step curve feels more grounded than a plain sine. Fair test: A/B the two curves with the same walk speed and collect tester ratings. Public post tip: for FPS weapon bob, break the sine wave, with about 30 percent of the step slamming down and 70 percent pushing up, plus figure-eight sway.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://x.com/lulucatlol/status/2138588059394605168)

### A Babylon.js PhysicsCharacterController still reports SUPPORTED on the frame after a jump starts (`ch_babylon_character_supported_state_lags_one_frame_after_jump`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** A character controller jumps, but on the next frame checkSupport still returns supportedState SUPPORTED. Jump logic that reads the support state right after jumping thinks the character is still grounded.
- **Root cause:** The character controller reuses contacts from the previous integrate for performance, because generating contacts needs geometry processing. The support state therefore describes where the character was before the last move, not after it.
- **Fix:** Treat the one-frame delay as expected behavior of the controller, and track jump state in game logic. The controller is decoupled from the physics step. Each update calls checkSupport(deltaTime, direction), then game logic computes a desired velocity, then integrate(deltaTime, surfaceInfo, gravity) updates the position. checkSupport sees the contacts calculated at the start of the previous frame's integrate, before the position changed, so support clears one frame later. Do not start a second jump or reset grounded state from the support value on that frame; use the jump state until the controller reports UNSUPPORTED.
- **Self-check (runtime):** Log the frame number, supportedState and the game jump state for several frames after a jump in an automated test. Pass when: Game logic does not treat the character as grounded during the jump, even though supportedState stays SUPPORTED for one frame after the jump starts.
- **Micro-insights:** Babylon.js forum 'Havoc PhysicsCharacterController supportedState - supported for next frame after jump?': a Babylon.js team member explained that the character is completely decoupled from the physics step, and that checkSupport sees the set of contacts calculated at the start of the previous frame's integrate, before the character's position was updated. Same reply: updating contacts at the beginning of checkSupport would be possible but was not chosen for performance reasons, because generating those contacts requires geometry processing. Babylon.js 9.40 types: PhysicsCharacterController.checkSupport(deltaTime, direction) returns CharacterSurfaceInfo with supportedState; integrate(deltaTime, surfaceInfo, gravity).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/havoc-physicscharactercontroller-supportedstate-supported-for-next-frame-after-jump/56683)

### Babylon.js Havok dynamic objects fall through the ground (`ch_babylon_physics_body_without_shape_falls_through`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** Dynamic objects drop straight through a floor that should stop them. The bodies were created directly, and no collision shape was attached.
- **Root cause:** A physics body stores motion state, but collisions are computed from the shape attached to it. A body with no shape cannot collide with anything, so gravity pulls it through floors.
- **Fix:** Give every body that should collide a shape, or create the body and shape together with a PhysicsAggregate. A body without a shape has no collision. To link two bodies, use a constraint rather than expecting the bodies alone to interact.
- **Self-check (runtime):** In a test scene, drop each dynamic object onto the floor and check that every PhysicsBody has a shape; log bodies whose shape is missing. Pass when: No dynamic object passes through the floor, and every colliding body has a shape.
- **Micro-insights:** Babylon.js forum 'Dynamic objects falling through the ground': the solution says the bodies are just bodies, without a shape, and no shape means no collision; create and attach a shape or use an aggregate, and use a constraint for linking two bodies.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/dynamic-objects-falling-through-the-ground/49107)

### Babylon.js Havok physics instances or thin instances end up in the wrong place when the source mesh has a transform (`ch_babylon_havok_instanced_source_mesh_not_at_origin`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** A mesh used for instances is physicalized, but the physics bodies of the instances do not match where the instances are drawn, especially when disablePreStep is involved or the source mesh is parented or offset.
- **Root cause:** Physics instances derive their transforms from instance data and assume the source mesh has no transform of its own. A source mesh offset, rotation or scale shifts or skews the physics instances relative to the rendered ones.
- **Fix:** Set the source mesh that is used for instances and will be physicalized at the origin, with default position, rotation and scale. The rigid body docs say transformations at the mesh level are not supported for instanced meshes. If instances must be offset by a parent, use individual physics bodies, or account for the parent transform, which can cost performance on the CPU.
- **Self-check (runtime):** Create instanced physics bodies, step the simulation, and compare each body's position with the world position of its rendered instance. Pass when: Every physics instance matches its rendered instance position within tolerance.
- **Micro-insights:** Babylon.js forum 'Havok disablePreStep issue with instances': a reply says a mesh that is used for instances and that will be physicalized must be set at origin, to simplify transformation and increase performance, because otherwise each body would need an extra transformation done on the CPU. Same thread quotes the rigid bodies docs: it is not supported to have transformations at the mesh level, so the instanced mesh's position, rotation and scale values have to be the default.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/havok-disableprestep-issue-with-instances/51641), [2](https://doc.babylonjs.com/features/featuresDeepDive/physics/rigidBodies)

### Babylon.js physics behaves differently on machines with different frame rates (`ch_babylon_physics_result_changes_with_frame_rate`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** The same physics scene sends boxes flying on one computer but leaves them circling on another with a lower frame rate, for example on battery power or a high-resolution monitor. A multiplayer game cannot rely on the same outcome.
- **Root cause:** If the physics step size follows the time between rendered frames, machines with different frame rates advance the simulation differently, so forces and collisions produce different results.
- **Fix:** Decouple the physics step size from the variable render frame rate. In Babylon.js V2 with HavokPlugin, useDeltaForWorldStep defaults to true, so executeStep uses frame delta instead of the fixed time step; pass false as the first argument to new HavokPlugin(false, havokInstance) and set a fixed step with scene.getPhysicsEngine()?.setTimeStep(1 / 60) after scene.enablePhysics (calling setTimeStep on the plugin before enablePhysics is overwritten when PhysicsEngineV2 initializes to 1 / 60). Because a fixed step per render frame still runs more steps per second on a 120 Hz display than a 60 Hz display, pair fixed stepping with deterministic lockstep (Engine deterministicLockstep option) or a fixed-rate accumulator for frame-rate-independent or multiplayer simulations. Do not set setTimeStep(1 / engine.getFps()) expecting fixed-step determinism—that tracks the variable frame rate.
- **Self-check (runtime):** Run the same scripted physics scene with the frame rate capped at 30, 60 and 120, and compare final body positions. Pass when: Final positions match within tolerance across frame rates.
- **Micro-insights:** Babylon.js HavokPlugin source: constructor defaults _useDeltaForWorldStep = true, so executeStep uses frame delta unless new HavokPlugin(false, havokInstance) is passed. Babylon.js PhysicsEngineV2 source: constructor calls this.setTimeStep() (default 1 / 60), which overwrites any setTimeStep call made on the plugin before scene.enablePhysics(). Babylon.js forum 'Inconsistent physics behavior in Babylon JS on different FPS': asker andreisoroka tried setTimeStep(1 / 20) and retracted it in the next post, later tried setTimeStep(1 / engine.getFps()) (a variable step), while jelster suggested deterministic lockstep for consistent timing and physics.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/inconsistent-physics-behavior-in-babylon-js-on-different-fps/46475), [2](https://github.com/BabylonJS/Babylon.js/blob/master/packages/dev/core/src/Physics/v2/Plugins/havokPlugin.ts), [3](https://github.com/BabylonJS/Babylon.js/blob/master/packages/dev/core/src/Physics/v2/physicsEngine.ts)

### A Babylon.js physics simulation gives different results when the camera looks away from some bodies (`ch_babylon_physics_changes_when_camera_excludes_meshes`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** A simulation is repeatable while all simulated meshes are in view, but moving the camera so only some of them are visible changes the result, even though nothing else changed.
- **Root cause:** Babylon.js skips rendering meshes outside the camera frustum. If physics updates are tied to a mesh being rendered or active, bodies outside the view can update differently, so the camera changes the simulation.
- **Fix:** If simulated meshes must keep updating while off screen, mark them always active, for example mesh.alwaysSelectAsActiveMesh = true, or make sure the simulation does not depend on rendering. The report involved a custom physics plugin using the older physics interface, so confirm the behavior on the project's physics version.
- **Self-check (runtime):** Run the simulation twice from the same start, once with all bodies in view and once with the camera turned away, and compare body positions each step. Pass when: Both runs match within tolerance regardless of camera position.
- **Micro-insights:** Babylon.js forum 'Result of physics simulation changes depending on camera position': the reply says Babylon doesn't render meshes out of the camera's frustum and suggests setting meshes to be active; the asker confirmed deterministic results regardless of camera view after setting the meshes to be always active. The asker used Babylon.js 6.9.0 with a custom PhysX plugin on the version 1 physics interface. Babylon.js 9.40 types: AbstractMesh.alwaysSelectAsActiveMesh.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/result-of-physics-simulation-changes-depending-on-camera-position/43325)

### Babylon.js Havok physics runs twice as fast, or much slower, after adding another engine or render loop (`ch_babylon_scene_rendered_twice_doubles_physics_speed`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** After copying code that creates a new Engine and starts its own render loop, physics runs at double speed. In another case, creating an engine without a render loop made physics much slower.
- **Root cause:** Physics advances inside scene rendering. Extra render calls step physics extra times, and an engine without a render loop reports a near-zero delta that gets clamped, so the step timing changes.
- **Fix:** Render each scene once per frame from one render loop. In the cited thread, a Babylon.js team member explained that the physics tick update is done in the render method, so two scene.render calls on the same scene make physics twice as fast. With no render loop, the engine's delta time is 0 and is clamped to 1 ms, which slows updates. Remove duplicate runRenderLoop calls and do not replace the engine variable with a second engine that also renders.
- **Self-check (runtime):** Count scene.render calls per animation frame with a wrapper, and measure how long a dropped body takes to fall a fixed distance. Pass when: Each scene renders once per frame, and fall times match the single-loop baseline.
- **Micro-insights:** Babylon.js forum 'Havok physics speed goes x2 if a second engine exists': the solution says physics tick update is done in the render method, two scene.render calls on the same scene means twice as fast, and no render loop on an engine means an update with a delta time of 1 ms. The asker observed single engine speed x1, a second engine and second render loop speed x2, and a second engine with no render loop much slower.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/havok-physics-speed-goes-x2-if-a-second-engine-exists/56031)

### A Babylon.js Havok moving platform or conveyor does not carry objects resting on it (`ch_babylon_animated_body_position_set_has_no_friction`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** An animated physics body moves, and objects dropped on it should move along with it, but friction settings have no effect and the objects stay in place or slip.
- **Root cause:** Friction transfers motion through relative velocity at contacts. A teleport changes position without velocity, so objects resting on the body are not dragged along, no matter the friction values.
- **Fix:** Move the animated body with body.setTargetTransform(position, rotation) instead of setting its position directly. Setting the position teleports the body, so the physics engine does not see a velocity that friction can transfer to objects on top. setTargetTransform makes the body move with a velocity toward the target.
- **Self-check (runtime):** Drop a box on the moving platform, run the platform along its path, and measure how far the box travels with it. Pass when: The box moves with the platform instead of staying in place.
- **Micro-insights:** Babylon.js forum 'PhysicsBody with Animated motion type does not have any friction': the solution says setting position teleports the body, and to translate it, use setTargetTransform. Babylon.js 9.40 types: PhysicsBody.setTargetTransform(position, rotation, instanceIndex?) sets the body's velocity to reach that target.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/physicsbody-with-animated-motion-type-does-not-have-any-friction/51554)

### A Babylon.js Havok wall moved by keyframed animation passes through a ball unless it moves slowly (`ch_babylon_keyframed_body_passes_through_dynamic_body`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** A ball should be pushed by an animated wall, but the ball clips through the wall unless the wall moves very slowly.
- **Root cause:** A keyframed body that is repositioned without the right prestep mode does not transfer momentum to dynamic bodies during the step, so fast motion passes through them.
- **Fix:** Set the animated body's prestep type to ACTION with body.setPrestepType(PhysicsPrestepType.ACTION), so the animation drives the body in a way that pushes dynamic bodies. PhysicsPrestepType has DISABLED, TELEPORT and ACTION.
- **Self-check (runtime):** Move the animated wall at slow and fast speeds into the ball and record whether the ball is pushed or passed through. Pass when: The ball is pushed by the wall at both speeds and does not pass through it.
- **Micro-insights:** Babylon.js forum 'Havok physics with animation clipping': the solution points to setting physicsAggregate.body.setPrestepType(BABYLON.PhysicsPrestepType.ACTION). Babylon.js 9.40 types: PhysicsBody.setPrestepType(prestepType); PhysicsPrestepType DISABLED = 0, TELEPORT = 1, ACTION = 2.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/havok-physics-with-animation-clipping/52882)

### A Babylon.js PhysicsCharacterController sometimes cannot push a box, or launches it, after a glTF model is loaded (`ch_babylon_character_controller_push_depends_on_loaded_model`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** The character pushes a box normally, but after importing a glTF model the push becomes weak or the box is launched across the scene. The behavior depends on which models were loaded.
- **Root cause:** A scratch matrix reused across the engine must be fully overwritten. Writing several values to the same row leaves other rows with old data, so results depend on unrelated earlier calculations.
- **Fix:** Upgrade @babylonjs/core to 9.19.1 or later, which includes the fix from pull request #18756 merged on 2026-08-03. The bug wrote all three inverse-inertia components to row 0 of a shared scratch matrix, so rows 1 and 2 kept stale values from earlier matrix math, and the impulse applied to dynamic bodies depended on what ran before.
- **Self-check (runtime):** Push the same box before and after loading a skinned glTF model and compare the box velocity after contact. Pass when: The push is similar before and after loading the model, and the Babylon.js version is 9.19.1 or later.
- **Micro-insights:** Babylon.js issue #18736 'PhysicsCharacterController writes all inverse-inertia rows to row 0, causing model-dependent push impulses': maintainer CedricGuillemet replied that it looks like a bad copy/paste bug. Pull request #18756 explains that all three inertia components were written to row 0 of the shared scratch matrix TmpVectors.Matrix[1], so rows 1 and 2 retained stale values, and fixes it by writing each component to its correct row. npm registry: @babylonjs/core 9.19.1 published 2026-08-04; latest 9.40.0.
- **Currency:** current. Use the babylonjs core package version 9.19.1 or later.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/issues/18736), [2](https://github.com/BabylonJS/Babylon.js/pull/18756)

### A Babylon.js PhysicsCharacterController collides with trigger zones or bodies it should ignore (`ch_babylon_character_controller_collision_filtering_shape_masks`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** The character should pass through trigger zones or non-solid bodies, but it collides with them, and it is unclear how to apply collision filtering to the controller.
- **Root cause:** The character controller collides through its collision shape. Filtering is a property of shapes, so filtering must be set on the controller's shape rather than on the controller itself.
- **Fix:** Create a PhysicsShape for the controller and pass it through the controller's shape option, or read the controller's shape property, then set the shape's filterMembershipMask and filterCollideMask. Two shapes collide when shapeA.filterMembershipMask and shapeB.filterCollideMask share bits, so put ignored bodies in masks that do not overlap the controller's masks.
- **Self-check (runtime):** Move the character through a trigger zone and into a solid wall, and log collisions. Pass when: The character passes through the trigger zone without being blocked and still collides with the wall.
- **Micro-insights:** Babylon.js forum 'Does PhysicsCharacterController support collision filtering?': a reply says the controller takes an optional shape parameter; the solution says to get the character controller shape and set its filter mask. Babylon.js 9.40 types: PhysicsCharacterController options include shape?: PhysicsShape, and the controller has a shape getter; PhysicsShape has filterMembershipMask and filterCollideMask, with collision when shapeA.filterMembershipMask & shapeB.filterCollideMask.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/does-physicscharactercontroller-support-collision-filtering/61106)

### A Roblox AlignPosition moves the wrong part, or the moved part also spins (`ch_roblox_alignposition_moves_only_attachment0`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An AlignPosition is meant to pull one part toward another, but the part that should move stays still and the other part moves. Or the moved part turns while it is pulled.
- **Root cause:** AlignPosition is directional: by default only Attachment0's parent receives the force, and force applied away from the center of mass also creates torque.
- **Fix:** Put the part that should move on Attachment0, because by default AlignPosition applies force only to Attachment0 while Attachment1 stays unaffected. To apply equal and opposite force to both attachments, enable ReactionForceEnabled. If the moved part spins, the force is applied at Attachment0's location away from the center of mass; enable ApplyAtCenterOfMass to apply force at the center of mass.
- **Self-check (runtime):** In a test place, enable the constraint and log the positions and orientations of both parts over time. Pass when: The intended part moves toward the goal, the other part behaves as intended, and the moved part does not spin unless that is wanted.
- **Micro-insights:** Roblox AlignPosition docs: by default, the constraint only applies force to Attachment0, although this behavior can be controlled through the constraint's reactionary force. Roblox AlignPosition docs: force can be applied to both attachments in equal and opposite directions by enabling ReactionForceEnabled. Roblox AlignPosition docs: if the parent's center of mass is not aligned with the direction of the force, torque will be applied as well; force can be applied at the center of mass by toggling on ApplyAtCenterOfMass.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-39-troubleshooting)
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/physics/constraints/align-position.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### After pressing Escape to leave pointer lock, clicking to resume mouse look does nothing for about a second (`ch_web_pointer_lock_rejected_after_escape_cooldown`)
- **Platforms / Engine / Language:** web, pc | `core` | none
- **Symptom:** A browser first-person game locks the pointer for mouse look. When the player presses Escape to open the pause menu and clicks to resume soon after, the pointer is not locked again.
- **Root cause:** Browsers delay re-locking after a user-initiated Escape so pages cannot trap the pointer. A resume click inside that delay is rejected.
- **Fix:** Expect the browser cooldown and design around it. Chromium refuses to grant pointer lock again for 1.25 seconds after the user presses Escape to exit it. Listen for pointerlockchange and check document.pointerLockElement to know whether the lock succeeded; if a resume click fails, keep the pause menu open and ask the player to click again, or retry on the next click after the cooldown. A release started by the page with document.exitPointerLock() does not start this cooldown. Do not try to bypass the browser's Escape handling.
- **Self-check (runtime):** In an automated browser, lock the pointer, exit with Escape, click to relock after 0.5 s and after 1.5 s, and log document.pointerLockElement. Pass when: The game handles a rejected relock without getting stuck, and the pointer locks after the cooldown.
- **Micro-insights:** Chromium design: pointer lock requests within a delay after the user hits Esc are ignored to suppress abusive uses; a Chromium change reduced the delay from 2 seconds to 1.25 seconds. Analysis of Chromium pointer_lock_controller.cc: the cooldown is 1.25 s after the user escapes; a page-initiated release with document.exitPointerLock() does not arm the timer. MDN Pointer Lock API: pointerlockchange fires when the pointer lock state changes, including when the user presses the ESC key; document.pointerLockElement gives the locked element.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://www.chromium.org/developers/design-documents/mouse-lock/), [2](https://github.com/brave/chromium/commit/dcd3ff02c2c4e7120c851eb6fec476e839bd156c), [3](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_Lock_API)

### Requesting raw mouse input for pointer lock fails on some platforms, and mouse look stops working (`ch_web_pointer_lock_unadjusted_movement_not_supported`)
- **Platforms / Engine / Language:** web, pc | `core` | none
- **Symptom:** A browser game asks for pointer lock with unadjustedMovement: true to disable OS mouse acceleration. On platforms that do not support raw mouse input, the request fails and the pointer is never locked.
- **Root cause:** Raw, unadjusted mouse movement is platform dependent. A request that requires it fails where it is unavailable, so mouse look needs a fallback to normal pointer lock.
- **Fix:** Request raw input only as an option, and fall back. Call canvas.requestPointerLock({ unadjustedMovement: true }) and catch the rejection; if the error name is NotSupportedError, call requestPointerLock() again without the option. The promise-returning form of requestPointerLock is not implemented by all browsers, so also handle pointerlockerror.
- **Self-check (runtime):** Run the game in browsers on platforms with and without raw input support, click to lock, and log whether the pointer locks. Pass when: The pointer locks on every tested platform, using raw input where available and normal lock otherwise.
- **Micro-insights:** MDN Element.requestPointerLock: unadjustedMovement disables OS-level adjustment for mouse acceleration and accesses raw mouse input instead; default false. MDN Pointer Lock API example: if the promise rejects with NotSupportedError, some platforms may not support unadjusted movement, and a regular pointer lock can be requested again. MDN notes the promise-returning version is not yet a standard and is not implemented by all browsers; pointerlockerror fires when requestPointerLock or exitPointerLock fails.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://developer.mozilla.org/en-US/docs/Web/API/Element/requestPointerLock), [2](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_Lock_API)

### A Roblox camera or movement driven by InputAction.StateChanged stops updating while the stick is held steady (`ch_roblox_inputaction_analog_statechanged_fires_once`)
- **Platforms / Engine / Language:** roblox, console, mobile | `roblox` | luau
- **Symptom:** Camera rotation or movement uses the Input Action System. When the thumbstick moves, the action responds, but while the stick is held at a fixed angle the view stops turning.
- **Root cause:** StateChanged is a change event. A held analog input keeps the same state, so no event fires while the value stays constant.
- **Fix:** For continuous analog input, poll InputAction:GetState() every frame instead of relying on StateChanged, and multiply by delta time for frame-rate-independent motion. StateChanged fires whenever the state changes, except when the state attempts to transition to the same state, so a stick held still does not fire it again.
- **Self-check (runtime):** Hold a virtual thumbstick at a fixed angle for two seconds and measure camera rotation during the hold. Pass when: The camera keeps turning while the stick is held, at the same rate across frame rates.
- **Micro-insights:** Roblox input action system docs: for continuous analog inputs like camera rotation, StateChanged fires once when the state changes and does not signal until the next change, so a thumbstick held at a fixed angle only fires the event once; poll GetState() each frame and multiply by delta time. Roblox API reference: InputAction.StateChanged fires for all InputActionType types whenever the state changes, except if the state attempts to transition to the same state.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-39-troubleshooting)
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/input/input-action-system.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

## Wave 40: Challenge Playbook & Micro-Insights

### Roblox parts in non-colliding collision groups still fire Touched (`ch_roblox_collision_groups_do_not_block_touch_by_default`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Two parts are put in collision groups set not to collide, so they pass through each other, but a Touched handler still runs, for example a pickup or damage trigger fires through a wall of the other group.
- **Root cause:** Collision filtering and touch filtering are separate unless a workspace setting links them. Non-colliding parts can still generate touch events.
- **Fix:** Workspace.TouchesUseCollisionGroups defaults to false and is NotScriptable (configure it in Studio's Properties window; scripts cannot toggle it at runtime). When it is enabled, parts in different groups set to not collide also ignore touch events, similar to how CanCollide is ignored. If collision groups should also suppress Touched, enable TouchesUseCollisionGroups in Studio, and retest existing touch triggers because their behavior can change.
- **Self-check (runtime):** Place parts from two non-colliding groups in overlap and count Touched events in two Studio test runs, with Workspace.TouchesUseCollisionGroups toggled off and on in Studio's Properties window (it is NotScriptable). Assert the counts match the intended trigger behavior. Pass when: Touch events fire only where the design wants them, in both collision-group settings.
- **Micro-insights:** Workspace.TouchesUseCollisionGroups reference: determines whether parts in different groups set to not collide will ignore collisions and touch events; default false, NotScriptable (Studio Properties only); when enabled, such parts also ignore CanTouch. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Workspace#TouchesUseCollisionGroups)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox model moved with Model:MoveTo ends up higher than intended or loses its rotation (`ch_roblox_model_moveto_lifts_over_obstacles_and_drops_rotation`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script places a model with Model:MoveTo. The model appears above the target spot when something is in the way, or it turns to a different rotation than before the move.
- **Root cause:** MoveTo is a placement helper that avoids overlaps and resets orientation. It is not an exact transform setter.
- **Fix:** Model:MoveTo moves the model to the position, but if obstructions such as Terrain or other parts are there, the model is moved vertically upward until nothing is in the way, and rotation is not preserved. Use PVInstance:PivotTo to place the model exactly, including inside obstructions, or TranslateBy or PivotTo when rotation must be kept. If PrimaryPart is not set, MoveTo uses a root part that is not deterministic, so set PrimaryPart.
- **Self-check (runtime):** Move a rotated model with MoveTo onto a spot containing another part and onto an empty spot. Compare the resulting position and rotation with the requested ones. Pass when: The model ends at the requested position and keeps its rotation, or the test records that MoveTo lifted it and PivotTo is used instead.
- **Micro-insights:** Model:MoveTo reference: if there are obstructions where the model is to be moved, the model is moved vertically upward until nothing is in the way; if not desired, use PivotTo. Rotation is not preserved; use TranslateBy or PivotTo to preserve it. Same reference: if a primary part has not been specified, the root part is used, but it is not deterministic; always set a primary part when using MoveTo. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Model#MoveTo), [2](https://create.roblox.com/docs/reference/engine/classes/Model#PrimaryPart)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox NPC does not move after a script sets Humanoid.WalkToPoint (`ch_roblox_walk_to_point_set_without_moveto`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script sets Humanoid.WalkToPoint to a target position, expecting the NPC to walk there, but the NPC stays still.
- **Root cause:** A goal property can store the destination without starting the action. Movement begins only through the method that starts it.
- **Fix:** The Humanoid.WalkToPoint reference says setting WalkToPoint is not sufficient to make a humanoid start moving toward a point; call Humanoid:MoveTo() to initiate movement. MoveTo sets WalkToPoint and WalkToPart and starts the walk. Remember that a MoveTo walk times out after 8 seconds if the goal is not reached.
- **Self-check (runtime):** Set WalkToPoint alone and record the NPC position after two seconds; then call MoveTo with the same point and record again. Pass when: The NPC moves toward the target after MoveTo, and the test shows setting WalkToPoint alone did not start movement.
- **Micro-insights:** Humanoid.WalkToPoint reference: describes the position a humanoid is trying to reach after being prompted by MoveTo; simply setting WalkToPoint is not sufficient to make a humanoid start moving; call MoveTo. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Humanoid#WalkToPoint), [2](https://create.roblox.com/docs/reference/engine/classes/Humanoid#MoveTo)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A slowly moving Roblox part or mechanism stops before it reaches its target (`ch_roblox_slow_assembly_falls_asleep_and_stops`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A platform, door or prop driven to move very slowly stops partway, or a part that should keep creeping comes to rest, even though nothing blocks it.
- **Root cause:** Physics engines stop simulating resting assemblies to save work. Motion below the sleep thresholds looks like rest, so slow motion can be stopped.
- **Fix:** The sleep system stops simulating an assembly that is not moving or accelerating. An assembly counts as non-moving when its linear velocity is below 0.33 studs/s and its rotational velocity is below 0.42 studs/s, and it is accelerating only above the linear and rotational acceleration thresholds of 0.24 studs/s squared. If an assembly falls asleep when it should stay awake, the documentation says it is commonly because it is moving too slowly. Assemblies connected to actuated joints, such as a HingeConstraint motor or a non-rigid AlignPosition, use a stricter sleep velocity threshold so slow controlled motion can continue. Wake a sleeping assembly by changing a physics property, applying a non-zero impulse, or colliding with an assembly moving faster than 1 stud/s. Use the Awake parts visualization in Studio: awake parts are outlined red, sleep-checking parts orange, and sleeping parts are not outlined.
- **Self-check (runtime):** Drive the slow mechanism and enable the Awake parts visualization. Log the assembly velocity when it stops. Assert it reaches its target, and record whether it was outlined as sleeping when it stopped. Pass when: The slow mechanism reaches its target, and no assembly sleeps while it should still be moving.
- **Micro-insights:** Sleep system guide threshold reference: linear velocity 0.33 studs/s, rotational velocity 0.42 studs/s, linear acceleration 0.24 studs/s squared, rotational acceleration 0.24 studs/s squared for awake to sleeping. Same guide: assemblies connected to actuated joints use a stricter sleep velocity threshold, delaying sleep for slow controlled motion. Same guide: an assembly wakes when it collides with another assembly moving faster than 1 stud/s, when physics-related properties change, or when a non-zero impulse is applied. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/physics/sleep-system)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox server script reads a camera position that never changes (`ch_roblox_server_script_reads_stationary_workspace_camera`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A server Script reads workspace.CurrentCamera.CFrame to know where a player is looking or where the camera is, but the value stays the same while the player moves.
- **Root cause:** Client-only state such as the local camera is not copied to the server automatically. Reading it on the server returns the server's unused instance.
- **Fix:** The camera a player sees is controlled on that player's client. A server Script reads the server's Workspace camera, which nothing drives, so it stays stationary. Read the camera in a LocalScript, or send the needed camera data from the client to the server with a RemoteEvent, and validate it on the server if it affects gameplay. In Studio, the Current: Client / Server toggle shows which view is being inspected.
- **Self-check (runtime):** Print the camera position from a server Script and from a LocalScript while the player moves. Assert the client value changes and the server value does not. Pass when: Camera-dependent logic uses client camera data, and any value sent to the server is checked before use.
- **Micro-insights:** Stack Overflow question 74773951 answer: the Script runs on the server, so it checks the server's version of the camera, which is stationary; in a LocalScript the player's camera position updates as expected. Camera data from a client is client-controlled, so gameplay decisions based on it need server checks.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-40-troubleshooting)
- **Sources:** [1](https://stackoverflow.com/q/74773951)
- **Attribution:** Stack Overflow question 74773951 and its answer, licensed CC BY-SA; content paraphrased

### A Roblox marker placed over a 3D object is offset vertically from it (`ch_roblox_world_to_viewport_point_ignores_gui_inset`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A label or marker is positioned from Camera:WorldToViewportPoint, and it appears shifted relative to the object, usually by the height of the top bar.
- **Root cause:** Screen and viewport coordinates differ by the GUI inset. A position from one coordinate system is offset when used in the other.
- **Fix:** Camera:WorldToViewportPoint returns a position measured from the top-left corner of the viewport and does not account for the GUI inset. Camera:WorldToScreenPoint accounts for the GUI inset and returns a position in the same terms as GUI positions. Use WorldToScreenPoint to place GUI elements, unless the ScreenGui uses IgnoreGuiInset. Both methods return an onScreen boolean that is true when the point is within the screen bounds even if parts or terrain hide it, because neither performs raycasting. For cameras inside a ViewportFrame, WorldToViewportPoint returns X and Y in the range 0 to 1 rather than pixels.
- **Self-check (runtime):** Project a known world point with both methods and compare the marker position with the rendered object on screen, with the top bar visible. Pass when: Markers line up with their objects, and hidden objects are handled by a separate visibility check if needed.
- **Micro-insights:** Camera:WorldToViewportPoint reference: does not take into account the GUI inset; unless using ScreenGui.IgnoreGuiInset, the position is not appropriate for placing GUI elements. Camera:WorldToScreenPoint reference: takes into account the GUI inset and can be used to place GUI elements. Both references: no raycasting; the onScreen boolean is true regardless of whether the point is obscured by parts or terrain. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Camera#WorldToViewportPoint), [2](https://create.roblox.com/docs/reference/engine/classes/Camera#WorldToScreenPoint)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox click ray misses the object under the cursor, or a raycast from it stops after one stud (`ch_roblox_screen_point_to_ray_inset_and_unit_length`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A click or tap is converted to a ray with Camera:ScreenPointToRay or ViewportPointToRay. The ray hits slightly off from the cursor, or a raycast using the returned ray never reaches objects farther than about one stud.
- **Root cause:** Ray helpers differ in coordinate origin, and a unit ray has length one. Using the wrong origin shifts the ray, and using the unit direction as the full ray limits its length.
- **Fix:** Camera:ScreenPointToRay accounts for the GUI inset, so its input starts at the top-left below the top bar. ViewportPointToRay uses device safe viewport coordinates and does not account for the CoreUISafeInsets inset. Match the method to the coordinate system of the input position. Both return a unit ray only one stud long; for a longer ray, build Ray.new(unitRay.Origin, unitRay.Direction * length), and for Workspace:Raycast pass Direction multiplied by the desired length. Both methods only work correctly for Workspace.CurrentCamera; cameras used in a ViewportFrame have an initial viewport size of (1, 1) and return an incorrect direction.
- **Self-check (runtime):** Click several objects near the top of the screen and far from the camera. Assert the hit object is the one under the cursor and that far objects can be hit. Pass when: Clicks hit the object under the pointer at all tested distances.
- **Micro-insights:** Camera:ScreenPointToRay reference: accounts for the GUI inset; the ray is a unit ray only one stud long; extend it by multiplying Direction by the length. Camera:ViewportPointToRay reference: input does not account for the CoreUISafeInsets inset but does account for DeviceSafeInsets; UI AbsolutePosition uses CoreUISafeInsets coordinates. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Camera#ScreenPointToRay), [2](https://create.roblox.com/docs/reference/engine/classes/Camera#ViewportPointToRay)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox tool's Equipped or Unequipped event never fires (`ch_roblox_tool_equipped_not_fired_without_handle`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A tool without a part named Handle is equipped, but scripts connected to Tool.Equipped or Tool.Unequipped never run, so the tool's setup or UI does not appear.
- **Root cause:** Tool events depend on the tool meeting its handle requirement. A tool that cannot function does not raise its equip events.
- **Fix:** The Tool.Equipped and Tool.Unequipped references say these events do not fire when RequiresHandle is enabled and no handle is present. Either add a part named Handle, or set RequiresHandle to false for tools that should work without one. Separately, Tool.Activated does not fire if Ctrl is pressed during the click.
- **Self-check (runtime):** Equip and unequip each tool in a playtest and count Equipped and Unequipped events. Assert each fires once per equip and unequip. Pass when: Every tool raises Equipped and Unequipped when the player equips and unequips it.
- **Micro-insights:** Tool.Equipped reference: does not fire when RequiresHandle is enabled and no handle is present. Tool.Unequipped reference: same condition. Tool.RequiresHandle reference: when true, the tool functions only with a handle; when false, it functions even without a handle. Tool.Activated reference: not fired if Ctrl is pressed during the click. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Tool#Equipped), [2](https://create.roblox.com/docs/reference/engine/classes/Tool#Unequipped), [3](https://create.roblox.com/docs/reference/engine/classes/Tool#RequiresHandle), [4](https://create.roblox.com/docs/reference/engine/classes/Tool#Activated)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox character forced to sit without a seat falls over (`ch_roblox_humanoid_sit_without_seat_trips_character`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script sets Humanoid.Sit to true to make a character sit, but the character is not on a seat and falls over, with no collision in its legs.
- **Root cause:** The sitting state expects a seat attachment. Without one, the character loses leg support and falls.
- **Fix:** The Humanoid.Sit reference says a humanoid forced into the sitting state that is not attached to a seat will trip over with no collision in its legs. A humanoid can leave the sitting state by jumping. Use a Seat or VehicleSeat if the character should stay seated, or use another state if the goal is only to stop movement. Humanoid.PlatformStand puts the humanoid in PlatformStanding, where it is free-falling and cannot move, and unlike sitting, jumping does not free it.
- **Self-check (runtime):** Set Sit true on a character away from any seat and observe whether it falls. Repeat on a Seat. Pass when: Characters sit only when attached to a seat, or the fall is intended.
- **Micro-insights:** Humanoid.Sit reference: if the humanoid isn't attached to a seat while sitting, it will trip over with no collision in its legs; it can escape sitting by jumping. Humanoid.PlatformStand reference: free-falling and cannot move; jumping does not free the humanoid from the state. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Humanoid#Sit), [2](https://create.roblox.com/docs/reference/engine/classes/Humanoid#PlatformStand)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

## Wave 41: Challenge Playbook & Micro-Insights

### A Roblox constrained object responds late when it is connected to an anchored part (`ch_roblox_constraint_to_anchored_part_disables_local_simulation`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A swinging door, spring platform or swinging rope that moves smoothly when tested on its own lags behind the player when it is attached to a fixed part of the level.
- **Root cause:** When a constraint connects a part to an anchored part, or to a part connected to an anchored one, the moving part is not simulated locally as a player interacts with it.
- **Fix:** For moving objects that players interact with closely, keep the assembly unanchored where the design allows, for example a vehicle suspension built entirely from unanchored parts. Where the object must stay anchored to the level, accept server simulation and test it with network latency. On the server, check the unanchored moving part's simulation owner with BasePart:GetNetworkOwner() (server-only; check BasePart:CanSetNetworkOwnership() first if a part may be anchored or welded to an anchored part).
- **Self-check (runtime):** Build two versions of the same constrained object, one attached to an anchored part and one unanchored, and log GetNetworkOwner() from a server script on the unanchored moving part while a client pushes each; repeat with the Studio network simulator. Pass when: Ownership matches the intended design, and interaction delay stays within the game's chosen tolerance.
- **Micro-insights:** Synopsis: Roblox constraints, ownership and NPC movement (syn_D06_6_w41). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_anchor_resets_network_ownership`: Anchoring changes which machine simulates the object.; `requires` `ch_roblox_network_simulator_repeatable_bad_connection_tests`: Use repeatable network conditions to verify the responsiveness fix.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/SpringConstraint), [2](https://create.roblox.com/docs/reference/engine/classes/HingeConstraint), [3](https://create.roblox.com/docs/reference/engine/classes/BasePart), [4](https://create.roblox.com/docs/studio/network-simulator)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox spring stops dead when it reaches its length limit (`ch_roblox_spring_constraint_limits_stop_without_bounce`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A spring-based vehicle suspension, trampoline or bungee moves elastically in the middle of its range but stops abruptly at either end.
- **Root cause:** SpringConstraint limits only restrict length. With SpringConstraint.LimitsEnabled, the attachments simply stop when they reach SpringConstraint.MinLength or SpringConstraint.MaxLength.
- **Fix:** If the ends should bounce, combine the SpringConstraint with another constraint that provides restitution at the end of the range, such as a PrismaticConstraint or RopeConstraint. Otherwise tune SpringConstraint.Stiffness and SpringConstraint.FreeLength so normal motion stays inside the limits.
- **Self-check (runtime):** Stretch and compress the spring past both limits in a Studio test, record SpringConstraint.CurrentLength and the attached part's velocity, and check the length never leaves the allowed range. Pass when: The spring stays within its limits and either stops or rebounds at the ends as the design specifies.
- **Micro-insights:** Synopsis: Roblox constraints, ownership and NPC movement (syn_D06_6_w41). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_spring_secondary_motion`: Another use of springs where motion at the end of a range matters.; `pairs_with` `ch_raycast_vehicle_suspension_teleport_damper_kick`: Related vehicle suspension behavior.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/SpringConstraint)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox enemy characters do not jump over obstacles when AutoJumpEnabled is on (`ch_roblox_npc_autojump_does_not_work`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A touch player automatically jumps over small steps, but an enemy NPC with Humanoid.AutoJumpEnabled set to true walks into the same steps and stops.
- **Root cause:** Humanoid.AutoJumpEnabled applies only to a player's own character, and only when that player uses touch controls.
- **Fix:** Drive NPC jumps explicitly. Use PathfindingService with AgentCanJump enabled and set Humanoid.Jump to true when the NPC reaches a waypoint whose PathWaypoint.Action is Enum.PathWaypointAction.Jump, or raycast ahead and trigger a jump for custom movement.
- **Self-check (runtime):** Send a touch-controlled player and an NPC toward the same low obstacle with AutoJumpEnabled on both, then repeat with the NPC path follower handling jump waypoints. Pass when: The NPC crosses the obstacle only with explicit jump handling, and it does not jump repeatedly on flat ground.
- **Micro-insights:** Synopsis: Roblox constraints, ownership and NPC movement (syn_D06_6_w41). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Failed attempt (context_mismatch):** Enabling Humanoid.AutoJumpEnabled on an NPC. The property is limited to player characters using touch controls, so the NPC still does not jump.
- **Linked challenges:** `pairs_with` `ch_roblox_pathfinding_computed_while_character_falling`: Both concern NPC path following around vertical changes.; `pairs_with` `ch_roblox_walk_to_point_set_without_moveto`: NPC movement must be triggered explicitly.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Humanoid), [2](https://create.roblox.com/docs/reference/engine/classes/PathfindingService), [3](https://create.roblox.com/docs/characters/pathfinding)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Phaser collisions or pickups stop working after adding a process callback (`ch_phaser_collision_process_callback_missing_return`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A game adds a process callback to an Arcade Physics collider or overlap to do extra work, and afterward objects pass through each other or pickups are no longer collected.
- **Root cause:** Phaser treats the process callback as a filter. If it does not return true, the collision or overlap is skipped.
- **Fix:** Return true from every path of the process callback that should allow the collision, and false only for cases to filter out. Put actions that should run after a successful contact in the collide or overlap callback instead.
- **Self-check (runtime):** Create a collider with a process callback that filters some objects; run contacts for allowed and filtered objects and count collision callbacks and separation results. Pass when: Allowed objects collide and filtered objects do not, with exactly one collision callback per expected contact.
- **Micro-insights:** Synopsis: Collision responses, movement helpers and physics timing (syn_D06_4_w41). API names were checked against Phaser 4.3.0.
- **Failed attempt (context_mismatch):** Performing extra work in processCallback without returning a value. A callback that returns nothing is treated as rejecting the collision.
- **Linked challenges:** `pairs_with` `fm_arcade_physics_pair_never_registered`: If collisions are still missing, check that the pair is registered.; `pairs_with` `fm_collision_filter_pair_not_mutual`: Both concern filtering which contacts occur.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/physics/arcade/ArcadePhysics.js), [2](https://github.com/phaserjs/phaser/blob/v4.3.0/src/physics/arcade/Collider.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### A Phaser enemy sent with moveTo misses a moving target and keeps going past it (`ch_phaser_moveto_does_not_track_or_stop`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** An enemy is told once to move toward the player or a patrol point. It heads to where the player used to be and continues past the destination.
- **Root cause:** ArcadePhysics.moveTo() and moveToObject() set a velocity once. They do not follow a moving target or stop the body on arrival.
- **Fix:** Recompute the velocity while chasing a moving target, and in update check the distance to the destination, calling body.stop() when the object is within a small arrival distance. Account for drag and acceleration, which can slow or prevent the motion.
- **Self-check (runtime):** Run one patrol toward a fixed point and one chase after a moving target at several frame rates; record final distance and velocity after the expected arrival time. Pass when: The patrolling object stops at its point and the chasing object reaches the moving target.
- **Micro-insights:** Synopsis: Collision responses, movement helpers and physics timing (syn_D06_4_w41). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_roblox_npc_autojump_does_not_work`: Enemy movement helpers in both engines need game code to finish or adjust the motion.; `pairs_with` `ch_pickup_magnet_radius`: Both implement object movement toward a target with an arrival condition.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/physics/arcade/ArcadePhysics.js), [2](https://github.com/phaserjs/phaser/blob/v4.3.0/src/physics/arcade/Body.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Platform-carry or speed logic in Phaser reads the previous frame's movement (`ch_phaser_final_physics_delta_read_too_early`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A game reads an Arcade Physics body's final movement during update to carry a passenger or animate speed, and the result lags by one frame.
- **Root cause:** Body.deltaXFinal() and deltaYFinal() are calculated during post-update. Reading them in update returns the previous frame's values.
- **Fix:** Read deltaXFinal() and deltaYFinal() in a listener for the scene's postupdate or render event, or use values intended for the current update when approximate movement is enough.
- **Self-check (runtime):** Move a body with a different velocity on each frame and record deltaXFinal() during update and during postupdate; compare both with the body's actual position change. Pass when: The postupdate reading matches the current frame's movement.
- **Micro-insights:** Synopsis: Collision responses, movement helpers and physics timing (syn_D06_4_w41). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `fm_web_physics_step_once_per_animation_frame`: Both depend on when the browser physics step runs relative to game updates.; `pairs_with` `ch_roblox_moving_platform_momentum`: Both concern carrying a character with a moving platform.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/physics/arcade/Body.js), [2](https://github.com/phaserjs/phaser/blob/v4.3.0/src/scene/events/POST_UPDATE_EVENT.js), [3](https://github.com/phaserjs/phaser/blob/v4.3.0/src/scene/events/RENDER_EVENT.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### A Phaser obstacle set to not pushable still shifts when hit (`ch_phaser_pushable_false_is_not_immovable`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A heavy crate or pillar is made non-pushable so the player cannot move it, but collisions still change its position.
- **Root cause:** In Arcade Physics, pushable controls how collision velocity is distributed. It is different from immovable, which prevents the body from being moved or separated by collisions.
- **Fix:** Call setImmovable(true) on the Arcade Physics body or game object for obstacles that must not move during collisions. Use setPushable(false) only when the intended behavior is to reflect velocity back to the other body.
- **Self-check (runtime):** Send a moving body into two identical obstacles, one with setPushable(false) and one with setImmovable(true), and record both obstacles' positions before and after. Pass when: The immovable obstacle stays at its original position.
- **Micro-insights:** Synopsis: Collision responses, movement helpers and physics timing (syn_D06_4_w41). API names were checked against Phaser 4.3.0.
- **Failed attempt (context_mismatch):** Setting pushable to false to anchor a dynamic obstacle. The Phaser documentation distinguishes pushable from immovable and directs users to setImmovable when a body must never move or separate.
- **Linked challenges:** `pairs_with` `ch_phaser_arcade_static_body_not_updated_after_origin_change`: Compare immovable dynamic bodies with static bodies.; `pairs_with` `ch_phaser_collision_process_callback_missing_return`: Both affect the result of Arcade Physics collisions.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/physics/arcade/Body.js), [2](https://github.com/phaserjs/phaser/blob/v4.3.0/src/physics/arcade/components/Immovable.js), [3](https://github.com/phaserjs/phaser/blob/v4.3.0/src/physics/arcade/components/Pushable.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Babylon.js VR teleportation lets players target floors behind walls (`ch_babylon_vr_teleport_ray_passes_through_walls`)
- **Platforms / Engine / Language:** vr, web | `babylon` | js_ts
- **Symptom:** A VR player aims over or through a wall and teleports into a locked room or outside the intended play area.
- **Root cause:** By default, Babylon.js teleportation does not block the teleport ray with every pickable mesh; blockAllPickableMeshes defaults to false.
- **Fix:** Add the level's walls to pickBlockerMeshes, or set blockAllPickableMeshes to true so pickable meshes block the ray, when creating the WebXR teleportation feature. Keep the allowed destinations in floorMeshes, or use snapPointsOnly with snapPositions for tightly controlled locations.
- **Self-check (runtime):** With an emulated controller, aim a teleport ray at an open floor, at a floor behind a wall, and over a registered blocker; attempt each teleport and record the resulting camera position. Pass when: Open-floor teleports succeed and teleports through blocking walls are rejected.
- **Micro-insights:** Synopsis: Collision responses, movement helpers and physics timing (syn_D06_4_w41). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `ch_vr_teleport_arc_targeting`: General rules for valid teleport destinations.; `pairs_with` `fm_babylon_snap_turn_breaks_after_teleport_with_empty_floormeshes`: Check floor configuration when setting up teleport blockers.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/XR/features/WebXRControllerTeleportation.pure.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

## Wave 42: Challenge Playbook & Micro-Insights

### Roblox VehicleSeat does not drive wheels connected through a hinge (`ch_roblox_vehicleseat_ignores_hinge_connected_wheels`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Sitting in a VehicleSeat does not move the vehicle, although the wheels have motors.
- **Root cause:** VehicleSeat movement control only detects motors connected directly to the vehicle seat, or through another rigid connection. A wheel connected to a part that is connected by a hinge to the rest of the car will not work.
- **Fix:** Connect driven wheels to the seat through rigid connections such as welds, or drive hinge-connected wheels with scripts that read the seat throttle and steer.
- **Self-check (runtime):** In a play test, sit in the seat, press throttle, and check wheel rotation; trace the joints between the seat and each motor. Pass when: Every driven motor is joined to the seat by rigid connections, or is driven by script, and the vehicle moves.
- **Micro-insights:** Synopsis: Movement helpers that act only under documented conditions (syn_D06_6_w42). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_vehicle_driver_ownership`: Both concern Roblox vehicle control.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-42-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/VehicleSeat)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox ControllerManager.ActiveController is set but the controller does not act (`ch_roblox_controllermanager_activecontroller_not_actually_active`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A physics-based character does not walk or stand even though ActiveController points to a GroundController.
- **Root cause:** ActiveController is the controller set to be activated, but it does not guarantee that the controller is active. If it cannot be activated, for example when no Part is found to use as the floor for a GroundController, it stays set and the manager tries again next frame.
- **Fix:** Check why the controller cannot activate: make sure the controller is inside the character's WorldRoot and that a floor Part can be detected under a GroundController.
- **Self-check (runtime):** In a play test, log ActiveController and observe whether the character responds; remove the floor under a GroundController and confirm the character stops being controlled. Pass when: The active controller responds whenever it is set, or the missing condition is detected and handled.
- **Micro-insights:** Synopsis: Character state readings and bodies moved by tweens (syn_D06_4_w42). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_climbcontroller_needs_climb_sensor`: ControllerManager controllers only act when their conditions are met.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-42-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/ControllerManager), [2](https://create.roblox.com/docs/reference/engine/classes/GroundController)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox ClimbController has no effect without a climb sensor detecting a surface (`ch_roblox_climbcontroller_needs_climb_sensor`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A character with ClimbController as the active controller does not climb.
- **Root cause:** ClimbController movement follows the surface reported by the manager's climb sensor, ControllerManager.ClimbSensor. If the manager has no climb sensor detecting a surface, the controller has no effect.
- **Fix:** Assign a ControllerPartSensor to ControllerManager.ClimbSensor, place it so it detects the climbable surface, and for ladders set its SensorMode to a ladder mode so ladder search settings apply.
- **Self-check (runtime):** In a play test, read ClimbSensor and its detected surface while the character tries to climb. Pass when: The climb sensor detects the surface and the character climbs.
- **Micro-insights:** Synopsis: Movement helpers that act only under documented conditions (syn_D06_6_w42). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-42-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/ClimbController), [2](https://create.roblox.com/docs/reference/engine/classes/ControllerManager), [3](https://create.roblox.com/docs/reference/engine/classes/ControllerPartSensor)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox Humanoid.FloorMaterial reads Air unexpectedly or cannot detect swimming (`ch_roblox_humanoid_floormaterial_air_and_swimming`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Footstep or surface logic sees Air while standing, or swimming is never detected from FloorMaterial.
- **Root cause:** Humanoid.FloorMaterial is Air when the humanoid is not standing on anything. The character model must be able to collide with the floor, or else it will not be detected. Swimming cannot be tested with this property.
- **Fix:** Make sure the character collides with the floor. Use Humanoid:GetState() to detect swimming, and treat Air as not grounded.
- **Self-check (runtime):** In a play test, log FloorMaterial while standing, while a character part has CanCollide false, and while swimming; compare with GetState(). Pass when: FloorMaterial reports the floor when grounded, and swimming is detected through GetState().
- **Micro-insights:** Synopsis: Character state readings and bodies moved by tweens (syn_D06_4_w42). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-42-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Humanoid)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Phaser Arcade drag does not slow a body while acceleration is applied (`ch_phaser_arcade_drag_ignored_while_accelerating`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A body with drag keeps speeding up or does not slow down while input acceleration is held.
- **Root cause:** Arcade Physics drag is applied only when acceleration is zero.
- **Fix:** Set acceleration to zero when input stops so drag can decelerate the body, or use damping deliberately and tune values for it.
- **Self-check (runtime):** In a browser test, hold acceleration and log velocity with drag set, then release and check that the body slows. Pass when: The body decelerates when acceleration is zero and the movement feel matches the design.
- **Micro-insights:** Synopsis: Movement helpers that act only under documented conditions (syn_D06_6_w42). API names were checked against Phaser 4.3.0.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-42-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/physics/arcade/Body.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Phaser Arcade body moved by a tween passes through other bodies (`ch_phaser_arcade_tweened_body_needs_direct_control`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A sprite moved by a tween or along a path does not collide with platforms or other bodies.
- **Root cause:** Changing a Game Object's position directly does not let its Arcade body collide. With directControl enabled, the body calculates velocity from its change in position each frame, so it can be tweened and still collide, but setting velocity has no impact while it is set.
- **Fix:** Call body.setDirectControl(true) for bodies moved by tweens or paths, and turn it off again when velocity control is needed.
- **Self-check (runtime):** In a browser test, tween a body into a wall with and without directControl and check for a collision. Pass when: Tweened or path-moved bodies collide as intended.
- **Micro-insights:** Synopsis: Character state readings and bodies moved by tweens (syn_D06_4_w42). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_phaser_arcade_drag_ignored_while_accelerating`: Arcade body motion depends on how velocity is produced.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-42-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/physics/arcade/Body.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Roblox tween stops early because another tween animates the same property (`ch_roblox_tween_same_property_cancels_earlier_tween`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A tween never reaches its goal because a second tween on the same property starts, or calling Play() again does nothing.
- **Root cause:** Multiple tweens can play on the same object, but they must not animate the same property. If two tweens attempt to modify the same property, the initial tween is cancelled and overwritten by the most recent tween. Calling Play() while playback has already started has no effect unless the tween finished or was stopped. Cancel() resets only the tween variables, not the properties being changed.
- **Fix:** Avoid overlapping tweens on the same property, or cancel the earlier tween deliberately. Pause or cancel before replaying, and reset properties explicitly if Cancel should restore them.
- **Self-check (runtime):** In a play test, log tween PlaybackState changes and flag tweens cancelled before reaching their goal while another tween targets the same property. Pass when: No tween is cancelled unintentionally by another tween on the same property.
- **Micro-insights:** Synopsis: Movement helpers that act only under documented conditions (syn_D06_6_w42). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_heartbeat_waypoint_distance_overshoot_and_tween_fight`: Both concern tweens fighting other writes.; `pairs_with` `ch_phaser_timeline_pause_leaves_started_tweens_running`: Tween playback state differs from what callers expect.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-42-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/TweenBase), [2](https://create.roblox.com/docs/reference/engine/classes/Tween)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Babylon.js VR teleport arc lands shorter or farther than parabolicCheckRadius suggests (`ch_babylon_teleport_parabolic_radius_is_forward_offset`)
- **Platforms / Engine / Language:** vr, web | `babylon` | js_ts
- **Symptom:** Tuning parabolicCheckRadius in Babylon.js WebXR teleportation does not set the maximum teleport distance the designer expects.
- **Root cause:** parabolicCheckRadius controls the forward offset, not a strict max ground distance. The effective radius scales with the horizontal component of the controller direction, so pointing more vertically gives shorter landing distances, and the landing distance also depends on controller height above the floor.
- **Fix:** Treat parabolicCheckRadius as a tuning offset for the arc, and test landing distance at several controller angles and heights instead of expecting a fixed maximum range.
- **Self-check (runtime):** In a WebXR session or emulator, point the controller at several pitches and heights and record the landing distance for each parabolicCheckRadius value. Pass when: Landing distances across tested angles and heights match the intended teleport range.
- **Micro-insights:** Synopsis: Movement helpers that act only under documented conditions (syn_D06_6_w42). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `ch_vr_teleport_arc_targeting`: Teleport arc tuning affects where the player lands.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-42-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-42-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/XR/features/WebXRControllerTeleportation.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

## Wave 43: Challenge Playbook & Micro-Insights

### A Roblox character cannot sit back on the same Seat right after getting out (`ch_roblox_seat_resit_cooldown_blocks_quick_return`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A player jumps out of a seat or vehicle seat and immediately tries to sit again, but the character does not sit for a short time.
- **Root cause:** Seats have a cooldown, currently 3 seconds, on a per-character per-seat basis: once a character has gotten out of a seat, it cannot sit back on the same seat for 3 seconds. The documentation says this cooldown behavior may change and should not be relied upon by developers.
- **Fix:** Design seat and vehicle exits so a short delay before sitting again is acceptable, and do not build gameplay timing that depends on the cooldown length.
- **Self-check (runtime):** Have a character leave a seat and touch it again after 0.5, 2 and 4 seconds, and record when sitting succeeds. Pass when: Gameplay does not depend on re-sitting immediately or on a specific cooldown length.
- **Micro-insights:** Synopsis: Character movement helpers overridden or ignored (syn_D06_6_w43). Consider but test: forcing the sit with Seat:Sit() right after exit may bypass the touch cooldown. Test: leave a seat, call Seat:Sit(humanoid) within one second, and check whether the SeatWeld is created. API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_humanoid_sit_without_seat_trips_character`: Sitting behavior depends on seat state and timing.; `pairs_with` `ch_roblox_vehicleseat_ignores_hinge_connected_wheels`: Seat behavior has documented limits that vehicle designs must respect.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-43-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Seat)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A single Roblox Humanoid:Move call is overwritten on the next frame by the default control script (`ch_roblox_humanoid_move_overwritten_by_default_control_script`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script calls Humanoid:Move once to push or steer a player's character, and the character stops or ignores it almost immediately.
- **Root cause:** When Humanoid:Move is called, the Humanoid moves until the method is called again, but the call is overwritten in the next frame by Roblox's default character control script.
- **Fix:** Call Humanoid:Move every frame, for example from RunService:BindToRenderStep, while the scripted movement should continue, or replace the default control scripts in StarterPlayerScripts. If calling Move on the server, do so only when the server has network ownership of the humanoid's assembly.
- **Self-check (runtime):** Call Move once and log the humanoid's movement direction over the next frames; then call it every frame and compare. Pass when: Scripted movement lasts as long as intended, because Move is repeated each frame or the default controls are replaced.
- **Micro-insights:** Synopsis: Character movement helpers overridden or ignored (syn_D06_6_w43). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Failed attempt (context_mismatch):** Calling Humanoid:Move once for scripted movement. The default character control script overwrites the Move call on the next frame, so movement stops unless Move is repeated or the controls are replaced.
- **Linked challenges:** `pairs_with` `ch_roblox_controllermanager_activecontroller_not_actually_active`: Default character control can override scripted movement.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-43-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Humanoid)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Changing Roblox ClimbController.AccelerationTime does not change climbing (`ch_roblox_climbcontroller_accelerationtime_has_no_runtime_effect`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A climbing setup tunes ClimbController.AccelerationTime to make climbing start faster or slower, but climbing speed behaves the same.
- **Root cause:** ClimbController.AccelerationTime currently has no runtime effect. ClimbController derives target speed from the requested move velocity and ControllerBase.MoveSpeedFactor and does not read AccelerationTime.
- **Fix:** Tune climbing speed with the requested move velocity and ControllerBase.MoveSpeedFactor instead of AccelerationTime.
- **Self-check (runtime):** Climb a ladder with different AccelerationTime values and record time to reach top speed; then change MoveSpeedFactor and compare. Pass when: Climbing speed is tuned through values the controller reads, and no design depends on AccelerationTime.
- **Micro-insights:** Synopsis: Character movement helpers overridden or ignored (syn_D06_6_w43). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_climbcontroller_needs_climb_sensor`: ClimbController behavior depends on which properties and sensors it reads.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-43-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/ClimbController)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox Explosion force does not fall off with distance inside the blast radius (`ch_roblox_explosion_blastpressure_same_force_regardless_of_distance`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Parts near the edge of an explosion are pushed as hard as parts at the center, so knockback feels wrong or objects fly too far.
- **Root cause:** Explosion.BlastPressure determines the force applied to BaseParts within Explosion.BlastRadius, but the force currently does not vary based on distance from Explosion.Position. Unanchored parts accelerate equally away from the origin regardless of distance, provided they are within the blast radius. DestroyJointRadiusPercent controls joint breaking, but only while BlastPressure is greater than 0; setting BlastPressure to 0 disables built-in joint breaking too.
- **Fix:** If knockback should fall off with distance, set BlastPressure to 0 and apply custom impulses (and any needed joint breaking) in the Explosion.Hit event based on distance. Use DestroyJointRadiusPercent only when BlastPressure is greater than 0.
- **Self-check (runtime):** Place unanchored parts at several distances inside the blast radius, trigger the explosion, and compare their velocity changes. Pass when: Knockback matches the intended distance falloff, either because equal force is acceptable or because custom impulses are applied.
- **Micro-insights:** Synopsis: Explosion force that does not fall off with distance (syn_D06_1_w43). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_knockback_ignores_target_mass_and_walls`: Knockback strength depends on how force is applied.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-43-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Explosion)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox Humanoid:UnequipTools does not unequip tools from NPCs (`ch_roblox_unequiptools_does_nothing_for_npc_humanoids`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script calls UnequipTools on an NPC humanoid to make it drop or put away its tool, but the tool stays equipped.
- **Root cause:** Tools can be equipped by NPCs, but Humanoid:UnequipTools only works on a Humanoid with a corresponding Player, because a Backpack object is required to parent the unequipped Tool to.
- **Fix:** For NPCs, move the equipped Tool out of the character directly, for example by parenting it to a storage container or destroying it, and clear any NPC grip state the game keeps.
- **Self-check (runtime):** Equip a tool on an NPC and on a player, call UnequipTools on both, and check whether each tool leaves the character. Pass when: NPC tools are removed by explicit reparenting, and player tools still unequip through UnequipTools.
- **Micro-insights:** Synopsis: NPC tools that cannot be unequipped the player way (syn_D06_3_w43). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_tool_equipped_not_fired_without_handle`: Tool APIs have requirements that silently prevent the expected result.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-43-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Humanoid)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Setting Roblox Model.WorldPivot has no effect when the model has a PrimaryPart (`ch_roblox_model_worldpivot_ignored_when_primarypart_set`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script sets Model.WorldPivot to move the pivot used by PivotTo, but the model still rotates or moves around a different point.
- **Root cause:** Model.WorldPivot determines the pivot of a Model that does not have a PrimaryPart. If the Model does have a PrimaryPart, the pivot equals the pivot of that primary part, and WorldPivot is ignored.
- **Fix:** Either clear Model.PrimaryPart and set WorldPivot, or set the PrimaryPart's pivot instead. Remember that models whose parts are joined by joints and moved by physics should keep a PrimaryPart so the pivot follows the parts.
- **Self-check (runtime):** Set WorldPivot on models with and without a PrimaryPart, call GetPivot, and compare the result with the requested pivot. Pass when: GetPivot returns the intended pivot for each model.
- **Micro-insights:** Synopsis: Pivots and physics bodies that follow a different transform (syn_D06_4_w43). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Failed attempt (context_mismatch):** Setting Model.WorldPivot on a model that has a PrimaryPart. When PrimaryPart is set, the model pivot equals the PrimaryPart pivot and WorldPivot is ignored.
- **Linked challenges:** `pairs_with` `fm_rojo_build_model_pivot_wrong_without_primarypart`: Model pivots depend on whether PrimaryPart is set.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-43-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Model)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Rotating a Phaser Arcade Physics body does not rotate its collision shape (`ch_phaser_arcade_body_rotation_does_not_rotate_body_shape`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A rotated sprite with an Arcade body collides as if it were still upright, so corners overlap or gaps appear.
- **Root cause:** An Arcade body's rotation controls the angle of its Game Object, but it does not rotate the body's own geometry, which is always an axis-aligned rectangle or a circle.
- **Fix:** Use circle bodies for rotating objects where possible, size rectangular bodies to be acceptable at any angle, or use Matter Physics when rotated collision shapes are required.
- **Self-check (runtime):** Rotate a sprite with a rectangular Arcade body next to a wall and record overlaps at several angles; compare with a circle body. Pass when: Collisions match the visible shape closely enough at every rotation the object can have.
- **Micro-insights:** Synopsis: Pivots and physics bodies that follow a different transform (syn_D06_4_w43). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_phaser_arcade_static_body_not_updated_after_origin_change`: Arcade body geometry can differ from the visible object transform.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-43-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/physics/arcade/Body.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### A Matter Physics body on a Phaser Container child is offset from the visible child (`ch_phaser_matter_body_on_container_child_ignores_container`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A child inside a moved Container looks right, but its Matter body collides somewhere else.
- **Root cause:** A Matter Physics body on a child does not factor in the Container at all, so it is offset if the Container, or any of its ancestors, is positioned anywhere other than 0 x 0. Arcade bodies on children work only while the Container and its ancestors are not rotated or scaled.
- **Fix:** Give the Matter body to the Container instead of the child, or keep physics objects out of moved Containers.
- **Self-check (runtime):** Put a Matter-enabled child in a Container placed away from the origin, and compare the body's position with the child's world position. Pass when: Physics bodies line up with the visible objects, including children of moved Containers.
- **Micro-insights:** Synopsis: Pivots and physics bodies that follow a different transform (syn_D06_4_w43). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_phaser_matterjs_negative_scale_collision_inversion`: Matter bodies can disagree with the displayed transform.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-43-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/gameobjects/container/Container.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

## Wave 47: Challenge Playbook & Micro-Insights

### Godot navigation links stop working when a path query sets included_regions or excluded_regions (`ch_godot_navigation_region_filters_make_links_unusable`)
- **Platforms / Engine / Language:** pc, mobile, web | `godot` | gdscript
- **Symptom:** An NPC can cross a NavigationLink2D or NavigationLink3D, but the path stops before the link as soon as the query sets a non-empty included_regions or excluded_regions list, even if both regions joined by the link are still allowed.
- **Root cause:** In current Godot master source, a path query with an active region filter rejects a navigation link unless the link owner's navigation polygon list has exactly two polygons. Link iterations do not fill that list, so a filtered query treats the link as unusable. The same include-region check also tests excluded_regions for the link end instead of included_regions. A report of this behavior on 4.7.1 was closed as not planned because it was judged AI-authored, but the source on master from 2026-12-27 still contains the check.
- **Fix:** Do not rely on included_regions or excluded_regions for queries that must cross navigation links until a release fixes the link filter. Consider but test: use navigation layers to include or exclude areas instead of the region RID lists, and confirm the link is still traversed.
- **Self-check (runtime):** Query a path across a navigation link with no region filter, then with excluded_regions containing an unrelated region, then with included_regions containing both linked regions, and compare whether the path crosses the link. Pass when: The path crosses the link in all three queries, or the project avoids region RID filters on queries that cross links.
- **Micro-insights:** Synopsis: Navigation links blocked by region filters (syn_D06_3_w47). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_godot_navagent_desired_distance_overshoot`: Both are Godot navigation path problems.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-47-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/blob/b729a56c899680fdc5093270d727c5c8f31479a9/modules/navigation_2d/2d/nav_mesh_queries_2d.cpp), [2](https://github.com/godotengine/godot/blob/b729a56c899680fdc5093270d727c5c8f31479a9/modules/navigation_3d/3d/nav_mesh_queries_3d.cpp), [3](https://github.com/godotengine/godot/blob/b729a56c899680fdc5093270d727c5c8f31479a9/modules/navigation_2d/nav_link_2d.h), [4](https://github.com/godotengine/godot/issues/124842)
- **Attribution:** Godot Engine source, licensed MIT; content paraphrased

### Godot Jolt contact impulses are only accurate when the two bodies touch nothing else (`ch_godot_jolt_contact_impulse_only_accurate_without_other_contacts`)
- **Platforms / Engine / Language:** pc, mobile | `godot` | gdscript
- **Symptom:** Damage, sound or break logic that reads PhysicsDirectBodyState3D.get_contact_impulse() reports impulses that do not match the collision after switching to Jolt, especially when a body touches several others.
- **Root cause:** Because of limitations internal to Jolt, the contact impulses from PhysicsDirectBodyState3D.get_contact_impulse() are estimated ahead of time from things such as the contact manifold and the velocities of the colliding bodies. The reported impulses are only accurate when the two bodies are not colliding with any other bodies.
- **Fix:** Use Jolt contact impulses only as an estimate, and do not require exact values when either body is also touching other bodies. If exact impulses are required, test whether another physics backend or a different measurement fits the case.
- **Self-check (runtime):** Collide two isolated bodies and record get_contact_impulse(), then repeat while one body also rests on other bodies, and compare the reported impulses with the expected impact. Pass when: The logic still behaves correctly when the reported impulse is only an estimate.
- **Micro-insights:** Synopsis: Physics joints, welds and contacts that do not move as expected (syn_D06_4_w47). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_godot_jolt_ignores_unsupported_joint_soft_limit_properties`: Both are Godot Jolt limits compared with the older physics backend.; `pairs_with` `fm_godot_jolt_area_ignores_static_bodies`: Both are Godot Jolt behavior differences.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-47-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/physics/using_jolt_physics.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### Godot Jolt ignores several joint softness, bias and damping properties (`ch_godot_jolt_ignores_unsupported_joint_soft_limit_properties`)
- **Platforms / Engine / Language:** pc, mobile | `godot` | gdscript
- **Symptom:** After switching 3D physics to Jolt, changing a joint's bias, softness, damping or similar limit setting does not change how the joint behaves, and a warning is printed.
- **Root cause:** The 3D joint node interfaces do not line up with Jolt's joints, so several properties are not supported, mainly ones for soft limits. Unsupported properties include PinJoint3D bias, damping and impulse_clamp; HingeJoint3D bias, softness and relaxation; SliderJoint3D angular properties and limit softness, restitution and damping; ConeTwistJoint3D bias, relaxation and softness; and Generic6DOFJoint3D limit softness, restitution, damping and erp. A warning is emitted if these are set to anything but their default values.
- **Fix:** Do not tune Jolt joints with the unsupported soft-limit properties. Use the joint settings Jolt supports, and treat the warning as a sign that the property has no effect.
- **Self-check (runtime):** Set one unsupported property, such as HingeJoint3D softness, away from its default under Jolt, and check the warning and whether the joint motion changes. Pass when: The warning appears and the project does not depend on the unsupported property.
- **Micro-insights:** Synopsis: Physics joints, welds and contacts that do not move as expected (syn_D06_4_w47). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `fm_godot_jolt_single_body_joint_limits_inverted`: Both are Godot Jolt joint differences.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-47-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/physics/using_jolt_physics.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### Setting Position on a welded Roblox part moves only that part and changes the weld offset (`ch_roblox_weldconstraint_position_moves_only_that_part`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script moves one part of a welded model by setting Position, and the other welded parts stay behind, so the model comes apart.
- **Root cause:** Moving a welded BasePart behaves differently depending on whether it is moved through Position or through CFrame. If a welded part's Position is updated, that part moves but none of the connected parts move with it, and the weld recalculates the offset from the other parts based on the new position. If the part's CFrame is updated, that part and all connected parts move, keeping the offset from when the weld was created.
- **Fix:** Move a welded assembly by setting CFrame, or by moving the assembly as a whole, instead of setting Position on one welded part.
- **Self-check (runtime):** Weld two parts, set Position on one, and record the other part's position; then restore them, set CFrame on one, and record both. Pass when: Both parts move together when CFrame is set, and the test shows that Position moves only the one part.
- **Micro-insights:** Synopsis: Physics joints, welds and contacts that do not move as expected (syn_D06_4_w47). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-02.
- **Linked challenges:** `pairs_with` `fm_roblox_anchoring_second_part_splits_assembly`: Both are Roblox welded assemblies that come apart after a part change.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/WeldConstraint.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Phaser Matter gravity: false makes every body position NaN before 4.3.0 (`ch_phaser_matter_gravity_false_makes_body_positions_nan`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A Phaser Matter world configured with gravity: false makes bodies disappear or stop moving, and their positions become NaN after the first step.
- **Root cause:** Before 4.3.0, Engine.create copied the false value over the engine's gravity object, so the world set gravity on false and each step added a NaN force to every body. setGravity and disableGravity could not repair it. In 4.3.0, gravity: false gives the engine a gravity of 0, and setGravity can turn gravity on again.
- **Fix:** Upgrade to Phaser 4.3.0 or later to use gravity: false. On older versions, disable gravity with a zero gravity setting or disableGravity instead of gravity: false.
- **Self-check (runtime):** Create a Matter world with gravity: false, step it, and check that body positions stay finite. Pass when: Body positions remain finite numbers after stepping with gravity: false on 4.3.0 or later.
- **Micro-insights:** Synopsis: Physics joints, welds and contacts that do not move as expected (syn_D06_4_w47). API names were checked against Phaser 4.3.0 and master b53cd9c.
- **Linked challenges:** `pairs_with` `ch_phaser_arcade_staticgroup_from_gameobjects_refreshbody_throws`: Both are Phaser physics setup bugs fixed in 4.3.0.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/b53cd9cd86a1d30d99249bd3f7d4b7025af08d91/src/physics/matter-js/World.js), [2](https://github.com/phaserjs/phaser/commit/efca5cc)
- **Attribution:** Phaser source and documentation comments, licensed MIT; content paraphrased

### A Phaser Arcade StaticGroup created from GameObjects makes plain Sprites, so refreshBody throws before 4.3.0 (`ch_phaser_arcade_staticgroup_from_gameobjects_refreshbody_throws`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** Calling refreshBody on an object created by a StaticGroup that was made from existing GameObjects throws, because the created object is a plain Sprite.
- **Root cause:** Before 4.3.0, the Arcade StaticGroup constructor set neither classType nor the create callback when its children were GameObjects, so create made a plain Sprite without Arcade Physics methods. In 4.3.0 a StaticGroup made from GameObjects creates Arcade Sprites and refreshes its bodies after createMultiple, as one made from a config does.
- **Fix:** Upgrade to Phaser 4.3.0 or later, or on older versions create the StaticGroup from a config, or set its class type so created members are Arcade Sprites before calling refreshBody.
- **Self-check (runtime):** Create a StaticGroup from existing GameObjects, create a member, call refreshBody, and check for an error. Pass when: refreshBody succeeds because the created member is an Arcade Sprite.
- **Micro-insights:** Synopsis: Physics joints, welds and contacts that do not move as expected (syn_D06_4_w47). API names were checked against Phaser 4.3.0 and master b53cd9c.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/b53cd9cd86a1d30d99249bd3f7d4b7025af08d91/src/physics/arcade/StaticPhysicsGroup.js), [2](https://github.com/phaserjs/phaser/commit/2361c0f)
- **Attribution:** Phaser source and documentation comments, licensed MIT; content paraphrased

### Phaser keyboard events fire more than once when three or more key events arrive in one frame, before 4.3.0 (`ch_phaser_keyboard_repeats_earlier_events_when_three_arrive_in_one_frame`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A key press or release is handled two or three times in one frame, so a jump, menu move or toggle happens more than once.
- **Root cause:** Before 4.3.0, when three or more key events arrived in one frame, the Keyboard Plugin sent the earlier ones again. The keyboard manager keeps the frame's key events in a queue, and each plugin went through the whole queue. Its duplicate check compared each event only with the one before, which hid the repeat for two events but not for three. In 4.3.0 the plugin only processes events that arrived since it last ran or since its scene started.
- **Fix:** Upgrade to Phaser 4.3.0 or later. On older versions, guard key handlers so the same key event is not acted on twice in one frame, and test with several keys in one frame.
- **Self-check (runtime):** Press and release one key and then press two other keys within one frame, and count the down and up events for the first key. Pass when: Each key event is delivered once.
- **Micro-insights:** Synopsis: Keyboard events repeated within one frame (syn_D06_6_w47). API names were checked against Phaser 4.3.0 and master b53cd9c.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/b53cd9cd86a1d30d99249bd3f7d4b7025af08d91/src/input/keyboard/KeyboardPlugin.js), [2](https://github.com/phaserjs/phaser/commit/e37a2f9)
- **Attribution:** Phaser source and documentation comments, licensed MIT; content paraphrased

## Wave 48: Challenge Playbook & Micro-Insights

### A libGDX Box2D polygon body gets an extra box shape in the HTML (GWT) build only (`ch_libgdx_gwt_box2d_polygon_welding_threshold_not_squared`)
- **Platforms / Engine / Language:** web | `libgdx` | java_kotlin
- **Symptom:** A polygon body built from vertices behaves differently in the libGDX HTML build than on desktop or Android; for example a 2x2 box shape appears inside a body made of chained polygons.
- **Root cause:** Box2D removes near-duplicate vertices when it builds a polygon, and the C++ code compares squared distances with the square of the welding threshold. A libGDX change updated the native code but not the GWT emulation of PolygonShape, so the HTML build compared the squared distance with the unsquared threshold and welded vertices differently.
- **Fix:** Update libGDX to a release that includes the GWT welding fix (PR #7854), or compare the HTML build's polygon shapes with the desktop build. If you cannot update, avoid relying on vertices that are very close together in polygons created at runtime.
- **Self-check (runtime):** Build the same polygon bodies for desktop and HTML, and compare the fixture shapes and collision outlines, especially for bodies made from chained or hand-built vertex lists. Pass when: The HTML build produces the same polygon shapes and collisions as the desktop build.
- **Micro-insights:** Synopsis: Physics and parenting results that differ by platform or are left half-reverted (syn_D06_4_w48). API names were checked against libGDX source at 57ff8e8 (1.14.3).
- **Linked challenges:** `pairs_with` `ch_libgdx_negative_delta_time_from_unstable_clock`: Both are libGDX physics or timing results that differ by device or platform build.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/blob/57ff8e8013177e3930955761fc7622784736274a/extensions/gdx-box2d/gdx-box2d-gwt/src/com/badlogic/gdx/physics/box2d/gwt/emu/org/jbox2d/collision/shapes/PolygonShape.java), [2](https://github.com/libgdx/libgdx/pull/7854)
- **Attribution:** libGDX source, licensed Apache-2.0; content paraphrased

### libGDX movement jumps backward or timers run backward when the frame delta time is negative (`ch_libgdx_negative_delta_time_from_unstable_clock`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** On some devices, movement, timers or physics occasionally jump backward for a frame, because Gdx.graphics.getDeltaTime() returns a negative value.
- **Root cause:** Some multicore devices have unstable clocks, so System.nanoTime() can return a smaller value than on the previous frame. currentTimeMillis can also change when the clock is synchronized. A negative difference then became a negative delta time.
- **Fix:** Update libGDX to 1.14.1 or later, which includes the negative delta fix (PR #7752). On older versions, clamp the delta time to zero or more before using it for movement or timers.
- **Self-check (runtime):** Run the game while logging Gdx.graphics.getDeltaTime() every frame, including on a multicore Android device, and check that no value is negative. Pass when: The delta time is never negative, and movement and timers never run backward.
- **Micro-insights:** Synopsis: Physics and parenting results that differ by platform or are left half-reverted (syn_D06_4_w48). API names were checked against libGDX source at 57ff8e8 (1.14.3).
- **Linked challenges:** `pairs_with` `fm_libgdx_box2d_velocity_scaled_by_delta_before_step`: Both are libGDX cases where delta time is used wrongly in movement or physics.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/blob/57ff8e8013177e3930955761fc7622784736274a/backends/gdx-backend-lwjgl3/src/com/badlogic/gdx/backends/lwjgl3/Lwjgl3Graphics.java), [2](https://github.com/libgdx/libgdx/blob/57ff8e8013177e3930955761fc7622784736274a/backends/gdx-backend-android/src/com/badlogic/gdx/backends/android/AndroidGraphics.java), [3](https://github.com/libgdx/libgdx/pull/7752)
- **Attribution:** libGDX source, licensed Apache-2.0; content paraphrased

### A libGDX Scene2D button stays in its hover (over) state after a press is cancelled (`ch_libgdx_clicklistener_cancelled_press_leaves_stuck_over_state`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** After a press or drag on a button is cancelled, the button keeps its hover style, or stops reacting to enter and exit, until the pointer enters it again.
- **Root cause:** When a ClickListener is cancelled during a press or drag, enter and exit events are ignored until touch up. Before the fix, the over flag kept its old value, usually true, until the next enter event.
- **Fix:** Update libGDX to a release with the ClickListener cancel fix (PR #7795). On older versions, reset the button's visual state when a touch is cancelled, or avoid relying on isOver() right after a cancelled press.
- **Self-check (runtime):** Press a button, drag off it or cancel the touch, release, and check the button's hover style and isOver() before the pointer enters it again. Pass when: The hover state matches whether the pointer is really over the button after a cancelled press.
- **Micro-insights:** Synopsis: Input and change detection that miss or repeat events (syn_D06_6_w48). API names were checked against libGDX source at 57ff8e8 (1.14.3).
- **Linked challenges:** `pairs_with` `ch_bevy_pointer_click_fails_on_small_mouse_nudge`: Both are pointer click states that end up wrong after an interrupted or slightly moved press.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/blob/57ff8e8013177e3930955761fc7622784736274a/gdx/src/com/badlogic/gdx/scenes/scene2d/utils/ClickListener.java), [2](https://github.com/libgdx/libgdx/pull/7795)
- **Attribution:** libGDX source, licensed Apache-2.0; content paraphrased

### A Bevy gamepad axis reports NaN when its live zone has zero width (`ch_bevy_gamepad_axis_nan_with_zero_width_live_zone`)
- **Platforms / Engine / Language:** pc, web, mobile | `bevy` | rust
- **Symptom:** GamepadAxisChangedEvent.value becomes NaN for an axis whose AxisSettings has a zero-width live zone, when the input falls exactly on the deadzone boundary. Triggers that report 0.0 to 1.0 often use such settings.
- **Root cause:** Axis values are scaled with linear_remapping, which divides by the width of the input range. When the live zone has zero width and the value sits exactly on the deadzone boundary, the earlier boundary check used strict comparisons, so the value reached the remapping and divided by zero.
- **Fix:** Update to a Bevy version with the fix (PR #26987), which treats values exactly on the deadzone boundary as inside the deadzone. On older versions, avoid zero-width live zones, or replace NaN axis values with 0 before using them.
- **Self-check (runtime):** Set a trigger axis so its live zone has zero width, feed the exact deadzone boundary value, and read the axis value. Pass when: The axis value is finite, and a value on the deadzone boundary reads as 0.
- **Micro-insights:** Synopsis: Input and change detection that miss or repeat events (syn_D06_6_w48). API names were checked against Bevy main source at 2ff3ec1 (0.20.0-dev).
- **Linked challenges:** `pairs_with` `ch_libgdx_negative_delta_time_from_unstable_clock`: Both are input or timing values that become invalid at a boundary.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_input/src/gamepad.rs), [2](https://github.com/bevyengine/bevy/pull/26987), [3](https://github.com/bevyengine/bevy/issues/26986)
- **Attribution:** Bevy source, licensed MIT OR Apache-2.0; content paraphrased

### Bevy Added<T> misses all but the first entity in an On<Add<T>> observer during World::spawn_batch (`ch_bevy_spawn_batch_added_misses_later_entities_in_add_observer`)
- **Platforms / Engine / Language:** pc, web, mobile | `bevy` | rust
- **Symptom:** An observer that runs when a component is added checks Added<T> and sees only the first entity of a spawn_batch call; later entities in the same batch look as if they were not just added.
- **Root cause:** BundleSpawner cached the world's change tick when it was created. During World::spawn_batch, observers triggered by archetype creation or earlier spawns can advance the change tick, so later entities in the batch were stamped with the stale tick and Added<T> and Ref::is_added() missed them.
- **Fix:** Update to a Bevy version with the fix (PR #27201), which reads the change tick on each spawn. On older versions, do not depend on Added<T> inside observers that run during spawn_batch, or spawn the entities one at a time.
- **Self-check (runtime):** Spawn several entities with spawn_batch while an On<Add<T>> observer checks Added<T>, and count how many spawned entities the observer sees as added. Pass when: Every entity spawned in the batch is seen as added by the observer.
- **Micro-insights:** Synopsis: Input and change detection that miss or repeat events (syn_D06_6_w48). API names were checked against Bevy main source at 2ff3ec1 (0.20.0-dev).
- **Linked challenges:** `pairs_with` `ch_bevy_change_tick_check_skips_running_schedules`: Both are Bevy change detection bugs caused by change ticks that do not match when systems run.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_ecs/src/bundle/spawner.rs), [2](https://github.com/bevyengine/bevy/pull/27201), [3](https://github.com/bevyengine/bevy/issues/27143)
- **Attribution:** Bevy source, licensed MIT OR Apache-2.0; content paraphrased

### Bevy change detection misses changes in systems that run rarely inside nested schedules (`ch_bevy_change_tick_check_skips_running_schedules`)
- **Platforms / Engine / Language:** pc, web, mobile | `bevy` | rust
- **Symptom:** A system that has not run for a long time, such as one in a rarely run nested schedule, stops seeing Added or Changed components, and no warning is logged.
- **Root cause:** World::check_change_ticks only reached schedules stored in the Schedules resource. A schedule is taken out of Schedules while it runs, so the running schedule and the schedules enclosing it were skipped. A system at the maximum change age that missed two checks in a row had its tick wrap, so its last run looked recent.
- **Fix:** Update to a Bevy version with the fix, which checks a schedule taken out by schedule_scope when the scope puts it back. On older versions, avoid systems that can go unchecked for very long periods inside nested schedules, and test change detection in rarely run schedules.
- **Self-check (runtime):** Run a nested schedule rarely enough that its systems pass two change tick checks without running, then check that Added and Changed queries in those systems still report new changes. Pass when: Rarely run systems in nested schedules still detect added and changed components.
- **Micro-insights:** Synopsis: Input and change detection that miss or repeat events (syn_D06_6_w48). API names were checked against Bevy main source at 2ff3ec1 (0.20.0-dev).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_ecs/src/world/mod.rs), [2](https://github.com/bevyengine/bevy/issues/27034)
- **Attribution:** Bevy source, licensed MIT OR Apache-2.0; content paraphrased

### A Bevy UI click does nothing when the pointer moves slightly between press and release (`ch_bevy_pointer_click_fails_on_small_mouse_nudge`)
- **Platforms / Engine / Language:** pc, web, mobile | `bevy` | rust
- **Symptom:** Clicking a Bevy UI button or list item sometimes does nothing when the mouse moves a little between pressing and releasing, because press and release land on different entities.
- **Root cause:** PointerClick was only sent when the press and release hit the same entity, so a small nudge onto a child or parent element dropped the click.
- **Fix:** Update to a Bevy version with lowest-common-ancestor click dispatch (PR #27144). Then PointerClick targets the capturing entity if the pointer is captured, the shared entity if press and release match, or the lowest common ancestor if they differ; if they share no ancestor, no click is sent. Check click handlers on parents, because they can now receive clicks that ended on a child.
- **Self-check (runtime):** Press on a button, move the pointer a few pixels onto a child icon or the button's parent before releasing, and check whether the click handler runs. Pass when: A click still registers when press and release land on related elements, and handlers do not fire twice.
- **Micro-insights:** Synopsis: Input and change detection that miss or repeat events (syn_D06_6_w48). API names were checked against Bevy main source at 2ff3ec1 (0.20.0-dev).
- **Linked challenges:** `pairs_with` `ch_bevy_ui_picking_hits_nodes_of_inactive_camera`: Both are Bevy picking results that do not match what the player clicked.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_picking/src/hover.rs), [2](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/_release-content/migration-guides/pointer_click_lca.md), [3](https://github.com/bevyengine/bevy/pull/27144), [4](https://github.com/bevyengine/bevy/issues/26921)
- **Attribution:** Bevy source, licensed MIT OR Apache-2.0; content paraphrased

### A GDevelop behavior runs twice after a preview hot-reload when an instance overrides one of its properties (`ch_gdevelop_hot_reload_adds_behavior_twice_when_overridden_on_instance`)
- **Platforms / Engine / Language:** web, pc, mobile | `gdevelop` | visual_scripting, js_ts
- **Symptom:** After updating a running preview, an object moves or acts at the wrong speed or twice as often, because a behavior added to the object and overridden on an instance was added twice.
- **Root cause:** The hot-reload of objects adds the new behavior to instances. The hot-reload of instances then looked for the behavior only in the old object data, did not find it, and added it again to apply the override, so both copies ran every frame.
- **Fix:** Update GDevelop to a version with the fix (PR #9566), which takes the behavior from the new object data when it is not in the old data. Until then, restart the preview instead of hot-reloading after adding a behavior that instances override.
- **Self-check (runtime):** Add a behavior such as Platformer to an object, override one of its properties on an instance, update the running preview, and count how many copies of the behavior the instance has. Pass when: The instance has one copy of the behavior, with the overridden value.
- **Micro-insights:** Synopsis: GDevelop preview hot-reload that duplicates behaviors or crashes on libraries (syn_D06_3_w48). API names were checked against GDevelop source at 7cbb3b0.
- **Linked challenges:** `pairs_with` `ch_gdevelop_wasm_behavior_added_during_hot_reload_crashes_preview`: Both are GDevelop preview hot-reload bugs when behaviors are added.; `pairs_with` `ch_gdevelop_hot_reload_ignores_changes_undone_to_launch_state`: Both are GDevelop hot-reload bugs that make the preview differ from a fresh launch.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/4ian/GDevelop/blob/7cbb3b054d91275f994d23f8804fefacb68a1193/GDJS/Runtime/debugger-client/hot-reloader.ts), [2](https://github.com/4ian/GDevelop/pull/9566)
- **Attribution:** GDevelop source, licensed MIT; content paraphrased

### A GDevelop preview crashes with 'RecastNav is not defined' or 'Box2D is not defined' when a behavior is added during a hot-reload (`ch_gdevelop_wasm_behavior_added_during_hot_reload_crashes_preview`)
- **Platforms / Engine / Language:** web, pc, mobile | `gdevelop` | visual_scripting, js_ts
- **Symptom:** Adding the navmesh pathfinding behavior or 2D physics to an object for the first time while a preview or the 2D/3D editor is running crashes with a missing library error.
- **Root cause:** Scripts added at hot-reload were inserted as async script elements, so they ran in whatever order they finished downloading, and a behavior script could run before its library. The hot-reload also went on without waiting for libraries that load asynchronously, so objects could be created before the library was ready.
- **Fix:** Update GDevelop to a version with the fix (PR #9574), which loads added scripts in insertion order and waits for asynchronously loaded libraries. Until then, restart the preview after adding a physics or navigation behavior for the first time.
- **Self-check (runtime):** In a running preview, add the navmesh pathfinding behavior or 2D physics to an object for the first time in the project, update the preview, and check the console. Pass when: The behavior works after the update, with no missing-library error.
- **Micro-insights:** Synopsis: GDevelop preview hot-reload that duplicates behaviors or crashes on libraries (syn_D06_3_w48). API names were checked against GDevelop source at 7cbb3b0.
- **Linked challenges:** `pairs_with` `ch_gdevelop_physics_library_reloaded_when_behavior_added_back_during_hot_reload`: Both are GDevelop hot-reload problems with behavior libraries.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/4ian/GDevelop/blob/7cbb3b054d91275f994d23f8804fefacb68a1193/GDJS/Runtime/debugger-client/hot-reloader.ts), [2](https://github.com/4ian/GDevelop/pull/9574)
- **Attribution:** GDevelop source, licensed MIT; content paraphrased

### A rejected Unity Netcode for GameObjects parent change restores the parent but leaves the object at its moved position (`ch_unity_ngo_rejected_parent_change_keeps_moved_position`)
- **Platforms / Engine / Language:** pc, mobile, vr | `unity_ngo` | csharp
- **Symptom:** When NGO rejects a parent change, for example from a client without parenting authority, the object goes back to its old parent but stays where the rejected change moved it, if the change was made with worldPositionStays disabled.
- **Root cause:** The revert assigned transform.parent, which keeps the world position. A change made with worldPositionStays disabled had already moved the object in local space, so restoring only the parent left the moved position, rotation and scale.
- **Fix:** Update to an NGO version with the fix (PR #4203, backported; also on develop-3.x.x in #4202), which saves the local transform before a parent change and restores it when the change is reverted. On older versions, re-apply the saved local position, rotation and scale after a rejected parent change.
- **Self-check (runtime):** On a client without parenting authority, reparent a NetworkObject with worldPositionStays false, and compare its local position, rotation and scale before and after the rejection. Pass when: After a rejected parent change, the object has its original parent and its original local position, rotation and scale.
- **Micro-insights:** Synopsis: Physics and parenting results that differ by platform or are left half-reverted (syn_D06_4_w48). API names were checked against Unity Netcode for GameObjects 3.3.2 source at 76330f0.
- **Linked challenges:** `pairs_with` `ch_unity_ngo_multiple_reparent_teleport_local_space_corruption`: Both are NGO reparenting cases that leave a wrong local transform.
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/76330f01e5cf442329043fd35a52f380af1b5d58/com.unity.netcode.gameobjects/Runtime/Core/NetworkObject.cs), [2](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/pull/4203)
- **Attribution:** Unity Netcode for GameObjects source, under the Unity Companion License (not CC0/MIT; source-available for use with Unity); content paraphrased

## Wave 50: Challenge Playbook & Micro-Insights

### Cocos Creator native Box2D can miss the end-contact callback (`ch_cocos_box2d_native_end_contact_missing`)
- **Platforms / Engine / Language:** mobile, pc | `cocos` | js_ts
- **Symptom:** On a native build using Box2D, a contact begins and the begin callback runs, but the end callback does not run when the colliders separate, or begin and end counts do not match.
- **Root cause:** The native Box2D binding stored the PhysicsContact on the Box2D contact's user data. If that user data was missing or replaced when the contact ended, the end, pre-solve or post-solve callback could not find the contact.
- **Fix:** Use the Cocos Creator engine v3.8.9 branch, which includes commit 31ef98a7 (2026-08-07). The binding now keeps contacts in a PhysicsContactManager map instead of the Box2D contact user data, and looks them up there for end, pre-solve and post-solve.
- **Self-check (runtime):** On a native build, make two colliders touch and separate many times, and count BEGIN_CONTACT and END_CONTACT events. Pass when: Every begin contact is followed by one end contact, and the counts match.
- **Micro-insights:** Synopsis: Contacts, controllers, masks and replicated entities that disagree about collisions (syn_D06_4_w50). API names were checked against Cocos Creator engine v3.8.9 branch source (14bdffb, after the 3.8.8 release).
- **Linked challenges:** `pairs_with` `ch_cocos_box2d_wasm_contact_callbacks_without_begin`: Same Box2D contact callback mismatch, on the web backend.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/physics-2d/box2d-jsb/physics-world.ts), [2](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/physics-2d/box2d-jsb/physics-contact-manager.ts), [3](https://github.com/cocos/cocos-engine/commit/31ef98a7e6c88ca56768465f0f2077f85bc25362)
- **Attribution:** Cocos Creator engine source, licensed MIT; content paraphrased

### Cocos Creator Box2D on web reports end or solve callbacks for contacts that never began (`ch_cocos_box2d_wasm_contact_callbacks_without_begin`)
- **Platforms / Engine / Language:** web, mobile | `cocos` | js_ts
- **Symptom:** On the web Box2D backend, END_CONTACT, pre-solve or post-solve can fire for a contact that did not get a begin callback, so contact counters or gameplay state go wrong.
- **Root cause:** The wasm contact listener forwarded every end, pre-solve and post-solve callback. It did not track which contacts had been reported as begun, unlike the native binding after its fix.
- **Fix:** Use the Cocos Creator engine v3.8.9 branch, which includes commit 0686c4af (2026-08-07). The wasm listener records fixtures that should report contacts, reports BeginContact only for those, and reports EndContact, PreSolve and PostSolve only for contacts that were reported as begun.
- **Self-check (runtime):** On a web build, run contacts that begin and end, including contacts between fixtures that do not listen for contacts, and count begin, end, pre-solve and post-solve callbacks. Pass when: End, pre-solve and post-solve callbacks occur only for contacts that had a begin callback.
- **Micro-insights:** Synopsis: Contacts, controllers, masks and replicated entities that disagree about collisions (syn_D06_4_w50). API names were checked against Cocos Creator engine v3.8.9 branch source (14bdffb, after the 3.8.8 release).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/physics-2d/box2d-wasm/platform/physics-contact-listener.ts), [2](https://github.com/cocos/cocos-engine/commit/0686c4af38cc72f828f82900366e6440e9d7b090)
- **Attribution:** Cocos Creator engine source, licensed MIT; content paraphrased

### A Cocos Creator PhysX character controller ignores its collision group and mask (`ch_cocos_character_controller_group_mask_not_applied`)
- **Platforms / Engine / Language:** pc, mobile, web | `cocos` | js_ts
- **Symptom:** A box or capsule character controller is given a collision group and mask, but it still collides with groups it should ignore, or ignores groups it should hit.
- **Root cause:** The controller wrote its group and mask into filter data before the PhysX controller implementation existed, and did not apply that filter data to the implementation after it was created.
- **Fix:** Use the Cocos Creator engine v3.8.9 branch, which includes commit ec9bcb6d (2026-08-07). Creating the box or capsule controller now stores the implementation through setImpl, which applies the filter data.
- **Self-check (runtime):** Set a character controller's group so it should pass through one collider and hit another, move it into both, and record collisions. Pass when: The controller ignores the excluded group and collides with the included group.
- **Micro-insights:** Synopsis: Contacts, controllers, masks and replicated entities that disagree about collisions (syn_D06_4_w50). API names were checked against Cocos Creator engine v3.8.9 branch source (14bdffb, after the 3.8.8 release).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/physics/physx/character-controllers/physx-character-controller.ts), [2](https://github.com/cocos/cocos-engine/commit/ec9bcb6ddf67ae5715541db671738455f4a2ae8e)
- **Attribution:** Cocos Creator engine source, licensed MIT; content paraphrased

### Armory InputMap stick movement reads the per-frame change, so a held stick reports no movement (`ch_armory_gamepad_stick_movement_reads_per_frame_delta`)
- **Platforms / Engine / Language:** pc, console | `armory` | haxe
- **Symptom:** An input map uses ls movement x/y or rs movement x/y. Holding the stick still in one direction reports 0 after the first frame, so the character stops or only moves while the stick is moving.
- **Root cause:** Those InputMap keys read leftStick.movementX and movementY, which are the change since the last frame, instead of the stick position leftStick.x and y.
- **Fix:** Update to Armory 26.12 or later. The ls and rs movement keys now read the stick position.
- **Self-check (runtime):** Hold a gamepad stick fully to one side for several frames and read the InputMap value for ls movement x each frame. Pass when: The value stays at the held stick position while the stick is held, and returns to 0 when the stick is released.
- **Micro-insights:** Synopsis: Input maps, timers and VR focus that drop or misread player input (syn_D06_6_w50). API names were checked against Armory 3D armory_legacy main source (de80adb).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/armory3d/armory_legacy/blob/de80adb52036cf42849579030e4b19100448a11e/armory/Sources/armory/system/InputMap.hx), [2](https://github.com/armory3d/armory_legacy/pull/3344), [3](https://github.com/armory3d/armory_legacy/commit/33e492ff1d9619e6121cb1d9317f0e2903ba4dcf)
- **Attribution:** Armory 3D source (armory_legacy), licensed zlib; content paraphrased

### Changing an Armory Timer waitTime does not change the time left (`ch_armory_timer_wait_time_change_does_not_reset_time_left`)
- **Platforms / Engine / Language:** pc, web | `armory` | haxe
- **Symptom:** Code changes a Timer's waitTime, expecting the timer to use the new duration, but the timer still finishes after the old duration.
- **Root cause:** waitTime was a plain field, so assigning it did not update timeLeft.
- **Fix:** Update to Armory 26.12 or later. waitTime is now a property whose setter also sets the remaining time, and timeLeft is read-only.
- **Self-check (runtime):** Create a timer, change waitTime before it finishes, and record when its callback runs. Pass when: The callback runs after the new waitTime, and timeLeft cannot be assigned directly.
- **Micro-insights:** Synopsis: Input maps, timers and VR focus that drop or misread player input (syn_D06_6_w50). API names were checked against Armory 3D armory_legacy main source (de80adb).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/armory3d/armory_legacy/blob/de80adb52036cf42849579030e4b19100448a11e/armory/Sources/armory/system/Timer.hx), [2](https://github.com/armory3d/armory_legacy/pull/3346), [3](https://github.com/armory3d/armory_legacy/commit/385132b03b352d74d49a97385dc9076893e85306)
- **Attribution:** Armory 3D source (armory_legacy), licensed zlib; content paraphrased

### An Armory Bullet rigid body reports contact every step, with no enter or exit event (`ch_armory_bullet_contact_has_no_enter_or_exit_callback`)
- **Platforms / Engine / Language:** pc, web | `armory` | haxe
- **Symptom:** Gameplay needs to know when two bodies start or stop touching, such as a landing or leaving a trigger. The Bullet RigidBody only offers onContact, which runs for every step while they touch, so code has to track the previous contacts itself.
- **Root cause:** Before the change, RigidBody had onContact but no enter or exit notifications.
- **Fix:** Use an Armory build that includes commit 8f98d5c (PR #3366, 2026-12-16, after 26.12). Register notifyOnEnter and notifyOnExit on the Bullet RigidBody. The body compares the current contacts with the previous ones and calls enter for new contacts and exit for contacts that ended. On older builds, keep the previous contact set and compare it each step.
- **Self-check (runtime):** Move one body into contact with another, keep them touching for several steps, then separate them. Count enter, contact and exit calls. Pass when: Enter runs once when contact starts, contact can run while they touch, and exit runs once when they separate.
- **Micro-insights:** Synopsis: Contacts, controllers, masks and replicated entities that disagree about collisions (syn_D06_4_w50). API names were checked against Armory 3D armory_legacy main source (de80adb).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/armory3d/armory_legacy/blob/de80adb52036cf42849579030e4b19100448a11e/armory/Sources/armory/trait/physics/bullet/RigidBody.hx), [2](https://github.com/armory3d/armory_legacy/pull/3366), [3](https://github.com/armory3d/armory_legacy/commit/8f98d5cc8c26ddfa016e7eeb8955cdf3207026f6)
- **Attribution:** Armory 3D source (armory_legacy), licensed zlib; content paraphrased

### A GameMaker manual ellipse or diamond collision mask deforms when the sprite has several sub-images (`ch_gamemaker_manual_ellipse_or_diamond_mask_deforms_with_subimages`)
- **Platforms / Engine / Language:** pc, web, mobile | `gamemaker` | none
- **Symptom:** A sprite uses a manual ellipse or diamond collision mask and has more than one sub-image. Collisions do not follow the ellipse or diamond, but a deformed shape.
- **Root cause:** The manual mask was scaled or indexed incorrectly when the sprite had multiple sub-images. A later comment said automatic precise masks with a single mask were also affected, while full-image precise masks worked.
- **Fix:** Update to GameMaker LTS 2026.1 or later, where YoYo staff marked the bug fixed. On older runtimes, use one sub-image for sprites that need a manual ellipse or diamond mask, or use a full-image precise mask, and test the collision shape.
- **Self-check (runtime):** Give a sprite several sub-images and a manual ellipse mask, then test collision_point across the sprite and compare the hit area with the ellipse. Repeat for a diamond mask. Pass when: The hit area matches the manual ellipse or diamond on every sub-image.
- **Micro-insights:** Synopsis: Contacts, controllers, masks and replicated entities that disagree about collisions (syn_D06_4_w50). API names were checked against GameMaker bug tracker staff replies and the GameMaker manual source (1deab73).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/15868)
- **Attribution:** GameMaker bug tracker reports and staff replies, and GameMaker manual (copyright YoYo Games); content paraphrased

### A bevy_replicon visibility filter added before ClientVisibility is ignored (`ch_bevy_replicon_visibility_filter_added_before_client_visibility`)
- **Platforms / Engine / Language:** pc, web | `bevy_replicon` | rust
- **Symptom:** A client entity receives visibility filter components before ClientVisibility is added. Later, interest management does not apply those filters, so the client sees entities it should not, or misses entities it should see.
- **Root cause:** The server handled a missing filter, but did not handle a filter that was already present before ClientVisibility was added.
- **Fix:** Update to bevy_replicon 0.44.2 or later. Visibility filters inserted on the client before ClientVisibility is added are handled once ClientVisibility is added.
- **Self-check (runtime):** Insert a visibility filter on a client entity, then add ClientVisibility, and compare which entities are replicated with the case where ClientVisibility is added first. Pass when: Both orders apply the same visibility filters.
- **Micro-insights:** Synopsis: Contacts, controllers, masks and replicated entities that disagree about collisions (syn_D06_4_w50). API names were checked against bevy_replicon 0.45.11 source (808a095).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/simgine/bevy_replicon/blob/808a09535dc39c33320484230c38d49a2bcb7b17/src/server/visibility.rs), [2](https://github.com/simgine/bevy_replicon/commit/167159cfbfe7691e34fbd0549a90c77b96240ce6)
- **Attribution:** bevy_replicon source, licensed MIT OR Apache-2.0; content paraphrased

### bevy_replicon entities spawned while another component is deserialized miss the Remote marker (`ch_bevy_replicon_related_entities_miss_remote_marker`)
- **Platforms / Engine / Language:** pc, web | `bevy_replicon` | rust
- **Symptom:** A replicated component spawns related entities during deserialization, for example a relationship. Those entities exist on the client but do not get the Remote marker, so later replication or queries that look for Remote miss them.
- **Root cause:** When applying changes, the client assumed an entity that already existed had already been marked Remote. An entity spawned during deserialization of another component already existed but had not been marked.
- **Fix:** Update to bevy_replicon 0.39.2 or later. If an existing client entity does not have Remote, the client inserts it when applying changes.
- **Self-check (runtime):** Replicate a component that spawns a related entity during deserialization, and check that the related entity has Remote on the client. Pass when: Every replicated entity on the client, including entities spawned during deserialization, has Remote.
- **Micro-insights:** Synopsis: Contacts, controllers, masks and replicated entities that disagree about collisions (syn_D06_4_w50). API names were checked against bevy_replicon 0.45.11 source (808a095).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/simgine/bevy_replicon/blob/808a09535dc39c33320484230c38d49a2bcb7b17/src/client.rs), [2](https://github.com/simgine/bevy_replicon/commit/932cf449b971be58ff669ff5cfe0f040fa34b752), [3](https://github.com/simgine/bevy_replicon/issues/672)
- **Attribution:** bevy_replicon source, licensed MIT OR Apache-2.0; content paraphrased

### A Roblox AlignOrientation turns only Attachment0, so the other part does not react (`ch_roblox_align_orientation_turns_only_attachment0`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An AlignOrientation is used to turn two parts toward each other, but only the part with Attachment0 rotates. The part with Attachment1 stays as it was.
- **Root cause:** By default, AlignOrientation applies torque only to Attachment0, and Attachment1 is not affected.
- **Fix:** If both parts should turn, enable AlignOrientation.ReactionTorqueEnabled. The constraint then applies equal and opposite torque to both attachments. If only one part should turn, leave it off and put that part on Attachment0.
- **Self-check (runtime):** Connect two unanchored parts with AlignOrientation, first with ReactionTorqueEnabled off and then on, and record the rotation of each part. Pass when: With the property off, only Attachment0 turns. With it on, both parts turn in opposite directions.
- **Micro-insights:** Synopsis: Contacts, controllers, masks and replicated entities that disagree about collisions (syn_D06_4_w50). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Linked challenges:** `pairs_with` `ch_roblox_alignposition_moves_only_attachment0`: AlignPosition has the same default of acting only on Attachment0.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/physics/constraints/align-orientation.md), [2](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/AlignOrientation.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### An OpenXR app reads controller input while the session is visible but not focused (`ch_openxr_visible_session_has_no_input_until_focused`)
- **Platforms / Engine / Language:** vr | `vr` | none
- **Symptom:** The headset shows the game, but a system menu or another overlay is on top. Controller actions do nothing, or the game keeps showing hands as if input were active.
- **Root cause:** In XR_SESSION_STATE_VISIBLE the session is visible but cannot receive XR input. Only XR_SESSION_STATE_FOCUSED can receive XR input. Runtimes should make input actions inactive while the app is unfocused.
- **Fix:** Keep rendering while the session is visible, so the user still sees the scene under a modal overlay. Treat inactive actions as no input, and hide hand or controller models for inactive actions until the session is focused again. Pause gameplay that needs input while the session is visible but not focused.
- **Self-check (runtime):** Start an OpenXR session, open a system overlay so the session becomes visible but not focused, and read action states and session state. Close the overlay and read them again. Pass when: While visible but not focused, the app keeps rendering, treats input actions as inactive, and hides input avatars. After focus returns, input works again.
- **Micro-insights:** Synopsis: Input maps, timers and VR focus that drop or misread player input (syn_D06_6_w50). API names were checked against Khronos OpenXR specification 1.1.67.
- **Linked challenges:** `pairs_with` `ch_openxr_sync_actions_returns_not_focused_and_inactivates_actions`: Both describe OpenXR input while the session is not focused.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/session.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### A Roblox server script cannot read which VR device is used for GUI input (`ch_roblox_vr_gui_input_user_cframe_not_replicated`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A server script reads VRService.GuiInputUserCFrame to decide how VR GUI input works, and the value is missing or wrong for other players.
- **Root cause:** GuiInputUserCFrame is marked NotReplicated. It describes which UserCFrame is responsible for VR input on the client, for example Head when the headset is responsible.
- **Fix:** Read VRService.GuiInputUserCFrame in a LocalScript. If the server needs the choice, send it from the client with a RemoteEvent, and check VRService.VREnabled to see whether Roblox detects a VR device.
- **Self-check (runtime):** In a VR client, print GuiInputUserCFrame from a LocalScript and from a server Script, and compare them. Pass when: The LocalScript reads the VR input device, and server logic uses only the value sent by the client.
- **Micro-insights:** Synopsis: Input maps, timers and VR focus that drop or misread player input (syn_D06_6_w50). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-50-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/VRService.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

## Wave 56: Challenge Playbook & Micro-Insights

Added by Wave 56 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### SpriteKit fast small bodies pass through walls without a collision (`ch_spritekit56_precise_collision_for_small_fast_bodies`)
- **Platforms / Engine / Language:** mobile | `ios` | swift_objc
- **Symptom:** A small, fast physics body such as a bullet passes through another body because no frame shows them touching.
- **Root cause:** SpriteKit checks collisions at body positions once per frame by default; usesPreciseCollisionDetection defaults to false, and if neither body uses it a body that passes completely through another in one frame is missed.
- **Fix:** Set usesPreciseCollisionDetection = true on the small fast body or the body it must hit. SpriteKit then evaluates multiple contact iterations when either body uses precise collisions.
- **Trade-off:** Precise detection is more expensive, so use it sparingly.
- **Self-check (runtime):** Fire a small fast body at a thin wall repeatedly at different speeds. Pass when: Every hit is detected and no body passes through the wall.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://developer.apple.com/documentation/spritekit/skphysicsbody/usesprecisecollisiondetection)
- **Attribution:** Apple developer documentation, (c) Apple Inc.; content paraphrased

### SpriteKit body with affectedByGravity false still falls toward a gravity field (`ch_spritekit56_affected_by_gravity_false_still_moved_by_gravity_fields`)
- **Platforms / Engine / Language:** mobile | `ios` | swift_objc
- **Symptom:** A body set not to be affected by gravity still accelerates because of an SKFieldNode.
- **Root cause:** affectedByGravity controls only the physics world's gravity; bodies with it false are still affected by gravity fields created by SKFieldNode, and the property is ignored on edge-based bodies.
- **Fix:** Disable or mask the field for that body, or adjust the field's category masks, when a body must ignore field gravity too.
- **Trade-off:** Changing field masks can affect other bodies that share categories.
- **Self-check (runtime):** Set affectedByGravity = false on a body inside a gravity field and step the simulation. Pass when: The body moves only as intended with respect to field forces.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://developer.apple.com/documentation/spritekit/skphysicsbody/affectedbygravity)
- **Attribution:** Apple developer documentation, (c) Apple Inc.; content paraphrased
