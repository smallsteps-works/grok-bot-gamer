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
- **Trade-off:** Scripted momentum fixes jumps but can add wall bounce and must be reconciled with server authority.
- **Sources:** [1](https://web.archive.org/web/2025/https://devforum.roblox.com/t/characters-do-not-inherit-velocity-from-moving-platforms-they-are-standing-on/1484232) [2](https://web.archive.org/web/2025/https://devforum.roblox.com/t/assemblylinearvelocity-property-of-humanoid-assembly-does-not-inherit-velocity-of-humanoid-platform/1839144)
- **Linked challenges:** `pairs_with` `ch_character_moving_platform_carry`: General platform carry rules.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.68.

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

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_genre_stack`, `qr_save_data` (Triggers A & B).
- **Detailed References:** [GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md)
- **Challenge Nodes:** `ch_motion_jitter_filter`, `ch_interpolation_damping`, `ch_rigid_body_stability`, `ch_character_slope_slide_hysteresis`, `ch_character_stair_autostep`, `ch_character_snap_to_ground`, `ch_character_moving_platform_carry`, `ch_character_skin_and_predictive_contacts`, `fm_character_cannot_push_dynamics`, `ch_ccd_thin_wall_tunneling`, `ch_mesh_internal_edge_ghosts`, `ch_box2d_character_mover_planes`, `ch_hitbox_hurtbox_separation`, `ch_attack_phase_frame_data`, `ch_melee_swept_hit_detection`, `ch_multi_hit_registration_priority`, `ch_hitstop_scope_and_duration`, `ch_combat_input_buffer_windows`, `ch_animation_cancel_windows`, `ch_parry_iframe_windows`, `ch_extended_hurtboxes_disjoint`, `ch_client_reported_hit_validation`, `ch_ai_brain_architecture_choice`, `ch_behavior_tree_tick_and_abort_semantics`, `ch_utility_ai_oscillation_commitment`, `ch_goap_planning_cost_and_handover`, `ch_local_avoidance_rvo_orca_deadlocks`, `ch_crowd_avoidance_sampling_defaults`, `ch_perception_stimulus_memory_decay`, `ch_perception_query_budget`, `ch_ai_reaction_time_fairness`, `ch_attack_ticket_group_pacing`, `ch_boss_telegraph_fairness`, `ch_spring_arm_camera_wall_clipping`, `ch_spring_arm_collision_smoothing`, `ch_camera_jitter_misattributed_motion_blur`, `ch_roblox_poppercam_occlusion`, `ch_camera_follow_interpolated_target`, `ch_camera_comfort_motion`, `ch_lock_on_target_switching`, `ch_2d_camera_deadzone_lookahead`, `ch_2d_camera_vertical_jump_stability`, `ch_screen_shake_trauma_curve`, `ch_fixed_timestep_spiral_guard`, `ch_godot_character_platform_velocity`, `ch_roblox_moving_platform_momentum`, `ch_character_on_descending_platform_jitter`, `ch_ragdoll_explosion_jitter_guards`, `ch_unity_character_controller_tuning`, `ch_floating_character_corner_climb` (look up with `scripts/qr.py --id` or `--neighbors`).
