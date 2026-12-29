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

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_genre_stack`, `qr_save_data` (Triggers A & B).
- **Detailed References:** [GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md)
- **Challenge Nodes:** `ch_motion_jitter_filter`, `ch_interpolation_damping`, `ch_rigid_body_stability`, `ch_character_slope_slide_hysteresis`, `ch_character_stair_autostep`, `ch_character_snap_to_ground`, `ch_character_moving_platform_carry`, `ch_character_skin_and_predictive_contacts`, `fm_character_cannot_push_dynamics`, `ch_ccd_thin_wall_tunneling`, `ch_mesh_internal_edge_ghosts`, `ch_box2d_character_mover_planes` (look up with `scripts/qr.py --id` or `--neighbors`).
