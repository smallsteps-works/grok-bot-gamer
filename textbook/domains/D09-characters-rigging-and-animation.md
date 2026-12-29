# D09 — Characters, Rigging & Animation

> **Scope:** Visually consistent characters across outfits and poses, clean skin weights, grounded locomotion without foot sliding, and verified hand/prop contact.

## 1. Subdomains
- **Character Reference Sheets:** create an original or CC0 **three-view turnaround** (front/side/back) + outfit breakdown + locked color palette before generating variants or modeling.
- **Identity Consistency Testing:** test stability by generating 10 variants / swapping outfits on one fixed face and zooming into hands, eyes, and accessories.
- **Rigging & Auto-Skinning:** clean bone hierarchy, deformation checks on extreme poses (squat, reach, twist).
- **Locomotion & Contact (7 Biomechanical Rules):** (1) ground locomotion in biomechanics before keyframing, (2) specify gait parameters (cadence, stride length, torso lean), (3) enforce anatomical joint limits (rotation, wrist deviation, elbow flexion), (4) pair **IK foot planting** with **hip-driven FK leg recovery**, (5) add pelvis–torso counter-rotation and head stabilization, (6) stagger follow-through timing (shoulders → elbows → wrists), and (7) run automated checks for foot sliding, joint snapping, and loop continuity.
- **Modular Procedural Hair (VHBM — Virtual Hairdressing-Based Modeling):** instead of sculpting brittle hair meshes from 2D reference art, start with a reusable 3D straight-hair base on the character head and let the agent cut, part, tie, and braid it procedurally in 3D for easy edits across characters.
- **Layered Cloth Simulation (Offline / Hero Only):** neural solvers like **NeDO** (Neural Deformable Optimizer, arXiv:2612.31513v1) interleave penetration truncation for multi-layer garments (base layer + denim + open outer shirt); use for offline/baked caches or hero desktop scenes, and bake or use bone-driven secondary motion for mobile/Roblox/WebGL.

## 2. Smart Defaults (Silent)
- Reject any third-party character gallery with unclear image rights or adult content (e.g., `anhao/ai-pose-gallery-zh` is explicitly rejected for kid-safety and non-MIT third-party images).
- Always run extreme-pose deformation and foot-slide checks before shipping a new rig or walk cycle.
- **Review the whole motion:** judge agent-made or imported clips from an all-frames strip plus real-time playback, never single stills; convert repeated prop/contact mistakes into script checks ([CROSS_ENGINE §6.2](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#62-animation--character-checks)).
- **Rigged character reuse (Quaternius, §6.11):** prefer free rigged, retargetable Quaternius characters, monsters, and the Universal Animation Library (CC0). The Bestiary – Dungeon Monsters Kit and Characters – Fantasy Races kit are **QAL v1.0**, not CC0: fine inside a commercial game with no credit, but never redistribute those files as an asset pack or template. Their free Standard download is only a portion of each kit; the full Source version is paid — never buy it without the creator's approval.
- **OpenGame Game Character Database (§6.13):** 2,375 rigged characters with 168 Mixamo animations, Mixamo bone names, GLB or FBX, searchable by style, genre, role, and body through a no-key remote MCP or open API. Custom license: free inside games you sell, no credit, but never redistribute the files or bundle them into packs or templates. Median ~189K triangles and none ≤ 20K, so not a Roblox default; 42 characters do not have the usual 52 bones, so check retargeting.
- **Video-driven facial performance (§6.14):** when a face must follow a reference video, script Blender headless with `bpy`, start from the MediaPipe canonical face mesh (468 vertices) with separate eyes, teeth, tongue, mouth interior, brows, and hair, track every frame with MediaPipe Face Landmarker (Apache-2.0; 478 landmarks including irises, 52 blendshape scores), and smooth lightly. Before the full render, compare 8 paired test frames (neutral, blink, "oh", widest mouth, both head-turn extremes, smile, last frame) against the matching video frames, fix, and repeat; deliver a short list of what still does not match. Offline rendered performances only; use only video the creator owns or may use.
- **MakeHuman realistic bodies (§6.15):** optional offline generator for realistic human bodies. Exported models are CC0; the application source is AGPL-3.0, so never bundle it into a game; third-party community assets have their own licenses. Decimate for tight budgets and run the deformation test ([CROSS_ENGINE §6.15](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#615-polish-one-complete-cell-then-multiply-it-waves-plain-words-feedback-and-parallel-copies-vetted-december-28-2026)).
- **Google GNM Head realistic heads (§6.19):** optional offline parametric head base (skin, eyeballs, teeth, tongue; identity and expression controls). Code and weights are Apache-2.0. No hair, clothing, or textures; export OBJ and finish in Blender. Compare with MakeHuman (full CC0 body exports), the MediaPipe face mesh (video-driven performance), and ready rigged characters. For hair, compare hair cards or strand meshes, VHBM procedural hair, and offline Physika previews case by case ([CROSS_ENGINE §6.19](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#619-google-gnm-parametric-heads-as-a-realistic-head-base-and-hair-approaches-compared-vetted-december-28-2026)).
- **Photohuman photo-to-person generator (§6.24):** optional MIT browser app that turns one face photo into a whole realistic 3D person (hair, clothes, expressions, on-device voice) and saves a GLB with a 24-joint Mixamo-style skeleton and the 52 ARKit face shapes. The photo stays on the device. Export limits: arms down (not a T-pose), no finger joints, no animations, no skin under clothes, up to about 420,000 triangles with long hair, so treat it as a hero or cutscene character and decimate for crowds or mobile. Use only the creator's photo or an adult who agreed. Compare case by case with GNM Head, MakeHuman, the indexed `charbaby` pipeline, and ready rigged characters ([CROSS_ENGINE §6.24](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#624-browser-photo-to-3d-person-generator-photohuman-realistic-human-approaches-compared-and-export-limits-for-games-vetted-december-28-2026)).

## 3. Verified AI / Superintelligence Integrations
- **3D Auto-Rigging:** `VAST-AI-Research/UniRig` (MIT, CUDA GPU required; always run deformation check).
- **2D Skeletal Animation:** `jaisurya-dev-art/rigby2d` (MIT/Apache-2.0, auto-rigs layered PSDs).
- **Hand Animation:** `kevintngo/handcraft` (MIT, 64 60-fps hand animations to retarget).
- **Deterministic Locomotion & Ground-Contact Verifier:** `na-bey/gait-motion` (MIT, zero-dependency Python 3.10+) — generates 27-joint `walk`/`run`/`mix` Blender BVH files plus knee-angle and ground-contact (`lowest_cm`) CSV verification tables.
- **Rejected for Code Reuse (No License):** `gokayfem/conceptual-smooth-rigging` has no license (`NONE`) — do not copy code; keep only the general practice of extreme-pose deformation and planted-hand parkour checks. `patch.gg/blendi/motion-lab` uses dual `MIT / LicenseRef-Patch` terms — verify `LicenseRef-Patch` before commercial asset reuse.
- **Offline Cloth and Soft-Body Bakes with Physika (§6.17):** [Physika](https://github.com/voyager-so/physika) (engine MIT or Apache-2.0; Blender add-on GPL-3.0-or-later, offline editor use only) bakes cloth, soft bodies, and destruction ahead of time. Export rigid bakes as GLB, deforming cloth as vertex animation textures, or short cloth clips as morph-target GLBs. Not realtime; needs a supported NVIDIA or Apple-chip GPU ([CROSS_ENGINE §6.17](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#617-physika-offline-cloth-and-soft-body-bakes-and-the-3dworldbuilding-staged-blender-world-workflow-vetted-december-28-2026)).
- **Bow-legged browser walk repair (§6.26):** if a procedural walk splays the knees, measure the standing knee offset in millimetres, solve two-bone IK to the boot-sole contact rather than the ankle, keep the knee in a forward bend plane, and lock the planted foot during stance. Compare that runtime fix with Blender-authored glTF clips, library walks, Neko Animator pins, and `gait-motion` checks. Optional MIT reference: Tailfin's two-link contact solver; the walk demo itself is not in the public repo ([CROSS_ENGINE §6.26](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#626-browser-walk-cycle-repair-measured-knee-offset-sole-target-two-bone-ik-foot-lock-and-rigging-approaches-compared-vetted-december-28-2026)).
- **AI-Drivable 3D Animation Editor with Foot and Hand Pins (§6.22):** [Neko Animator](https://github.com/neko-legends/neko-animator) (MIT, including its bundled rigged ninja, sword, and seven animations) lets an agent pose and animate rigged GLB, VRM, or FBX characters over MCP or single commands, pin feet or hands so they stay planted while the body moves, retarget imported clips, and self-review with rendered frame sheets and checks for sliding or sinking feet, pins out of reach, jumps, and loop gaps. Optional; very new and Linux-focused for the desktop shell. Compare with reusing library clips, Blender (scripted or via Blender MCP), and procedural `gait-motion` ([CROSS_ENGINE §6.22](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#622-ai-drivable-3d-animation-editor-with-foot-and-hand-pins-neko-animator-animation-authoring-approaches-compared-and-impact-pause-caution-vetted-december-28-2026)).

## 4. Failure Modes & Trade-Offs
- **Identity drift across character variants (`fm_character_identity_drift`):** solved by turnaround reference sheet + consistency check.
- **Foot sliding (`fm_foot_sliding`):** locomotion speed and animation stride length out of sync.

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` or `failure_mode` node in `ontology/shards/`.

### Wave 3 challenge nodes (11)

Merged from the Wave 3 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Retargeted mocap comes out wide-legged, arms inverted, or one arm flips up (`ch_retarget_rest_pose_silhouette`)
- **Symptom:** A retargeted walk has legs splayed wide, arms rotated the wrong way, or the rest pose looks perfect while every animated pose throws a limb up.
- **Fix:** Diagnose the rest pose and facing before touching the clip. Enable Fix Silhouette on the mocap source only, confirm which way the rig faces and which side is left using placed markers, and validate in an animated pose inside the engine.
- **Concrete settings & micro-insights:**
  - Godot 4 SkeletonProfileHumanoid measures motion relative to the rest pose. The CMU mocap skeleton rests in a wide straddle with ankles 0.818 m apart, while the actor's stance inside the take is 0.268 m, so the target inherited the inward leg motion and came out wide.
  - Fix: set retarget/rest_fixer/fix_silhouette/enable = true on the mocap source import. It straightened the source rest and left the clip's world pose alone (ankle gap stayed 0.268 m). The same option on the target moved the target rest 32 cm away from its bind pose, so do not enable it there.
  - If your own export script also straightens the legs, turn one of the two off; with both on, the stance came out wrong again.
  - overwrite_axis forces the profile bone axes onto the target. On a rig built facing -Z (left on -X) while the profile faces +Z (left on +X), the arm bones, the only ones pointing along X, got inverted rotations and hands ended above the hips. Turning the character to face +Z removed it.
  - Verify facing and left/right with markers (a sphere at +X, one at +Z, a box on LeftHand) instead of guessing from a render; two of three render-only guesses were wrong in that report.
  - Blender: applying rotation to the mesh object and the armature object separately (bpy.ops.object.transform_apply) rotated only the armature; the skin bind matrices absorbed the difference, so the GLB looked right at rest and broke in animation. Rotate the data instead (body.data.transform(mat), rig.data.transform(mat)).
  - Headless Godot checks: Skeleton3D.get_bone_global_pose() returned the rest pose on every frame even after force_update_all_bone_transforms(); compose the chain by hand from get_bone_pose(), and measure rotation as the delta from get_bone_rest().
  - Judge retargeted clips from frames captured in the engine; six hand-authored versions were rejected while Blender workbench renders looked passable, although bone world positions agreed to the millimetre.
  - Three.js SkeletonUtils.retargetClip historically ignored glTF bind matrices; the 2024 fix retargets in global space using bind matrices as the T-pose offsets. VRM retargeting scales hip translation by target hips height / source hips height, and VRM 0.x models face backwards so x and z are negated.
- **Trade-off:** Automatic silhouette fixing saves manual rest-pose edits but is source-only; applying it to the target or doubling it with a custom export fix reintroduces the error.
- **Sources:** [1](https://dev.to/nefayran/godot-4-animation-retargeting-with-free-mocap-five-traps-that-look-like-bad-animation-5bob) [2](https://discourse.threejs.org/t/fixing-skeletonutils-retarget-and-retargetclip-functions/65149)
- **Linked challenges:** `pairs_with` `ch_retarget_proportion_foot_contact`: Rest pose first, then proportion and contact.; `fails_via` `fm_single_frame_animation_review`: Rest renders hide animated-pose failures.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.78.

### Feet slide or bob after retargeting to a character with different proportions (`ch_retarget_proportion_foot_contact`)
- **Symptom:** The source clip has planted feet, but on the target character the feet skate, float, or bob up and down.
- **Fix:** Play the same clip at the same rate on a flat floor at three stages: source skeleton, retarget preview, gameplay. Fix the first stage that shows the slide. For proportion gaps, scale hip motion by hip height and pin feet during low foot-speed frames.
- **Concrete settings & micro-insights:**
  - Three-stage test: if the source is clean but the retarget preview slides, inspect rig chains, pelvis assignment and retarget pose; if both previews are clean but the game slides, inspect controller speed, blends and root-motion settings.
  - Match source and target reference poses; a mismatched A-pose/T-pose changes limb results. Change scale, offsets and pose one at a time and re-test.
  - Unreal IK Retargeter Speed Planting: generate a translation-speed curve per foot on the source with Animation Data Modifiers, add foot IK goals on the target rig (Epic's example uses Full Body IK), enable Speed Planting on the leg chain, and tune Speed Threshold to the curve's stationary range; re-check for knee pops and toe drift.
  - Epic forum diagnosis: if sliding disappears when every bone is set to 'animation scaled' instead of 'skeleton', the cause is the retarget setup; matching retarget-pose rotations exactly between source and target preserves the motion.
  - Roblox Adaptive Animation (GA, April 2026) maps custom rigs through a HumanoidRigDescription and hands through a DigitsRigDescription (up to 15 joints per hand). A known issue made characters hover in low-torso emotes on non-standard R15 hip heights because legacy R15-to-R15 scaling did not trigger; fixed from client version 717.
  - Roblox beta users reported console floods of false rig errors on correctly built custom armatures, so treat those warnings as suspect until reproduced visually.
  - Acceptance test: source, retarget preview, exported sequence, flat level at slow and normal speed, then starts, stops, turns and loop boundaries.
- **Trade-off:** Foot planting hides proportion-driven drift but can lock feet that should move; scaling and pose fixes keep the authored motion but need per-rig setup.
- **Sources:** [1](https://www.animationshopee.com/post/fix-foot-sliding-after-retargeting-unreal-engine) [2](https://forums.unrealengine.com/t/foot-sliding-after-retargeting-animation-to-metahuman-skeleton/632375) [3](https://devforum.roblox.com/t/full-release-adaptive-animation-use-one-animation-across-any-rig/4605672)
- **Linked challenges:** `pairs_with` `ch_locomotion_speed_vs_stride`: Separate retarget errors from speed mismatch.; `fails_via` `fm_foot_sliding`: Proportion mismatch shows as skating.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.55.

### Feet float, sink or hover on slopes, stairs and rocks (`ch_foot_ik_terrain_placement`)
- **Symptom:** On hills one foot floats and the other sinks; on stairs both feet hover between steps; knees flip or feet pop when IK switches on.
- **Fix:** Cast a short ray under each foot, target the hit plus ankle height, lower the pelvis by the largest downward offset of supporting feet, rotate the foot to the ground normal within a limit, and blend IK weight by foot height with smoothing.
- **Concrete settings & micro-insights:**
  - Pelvis rule: lower the pelvis by the largest downward offset among the feet, then let IK lift the other foot; without it legs stretch straight or feet float on steep slopes.
  - Kickback (Godot 4.7 active-ragdoll addon, MIT) defaults: ankle height 0.065 m (Mixamo Y-Bot; larger characters need more), max pelvis drop 0.35 m, max per-foot adjustment 0.5 m.
  - Kickback swing detection uses foot height relative to the character root, not the ground, to avoid false swings on slopes: fully planted below 0.17 m, fully swinging above 0.25 m, ramped between. Blend speeds: foot weight 10, pelvis 8 (exponential lerp 1 - exp(-speed * dt)).
  - Kickback rays start 0.3 m above hip height and run 2.5 m down; a foot whose ground is deeper than max pelvis drop is treated as a drop-off and does not drag the pelvis down.
  - Kickback measures leg segment lengths per side from the rest pose, because retargeted or asymmetric rigs can differ left to right; out-of-reach targets are clamped onto the reach band instead of skipping the solve, which used to snap the foot back to the animation pose.
  - Near-straight legs make the knee bend plane unstable; Kickback blends toward the character forward axis continuously (COLINEAR_HINT_SIN) so the knee cannot flip between frames.
  - Kickback computes foot IK with direct law-of-cosines math in _physics_process because its PhysicsRigSync contaminates SkeletonModifier3D pose reads; the controller runs at process_physics_priority -1 so the spring resolver consumes the solve in the same tick (fixed in 0.4.1).
  - Godot 4.6 restored IK as SkeletonModifier3D children: TwoBoneIK3D and SplineIK3D are always deterministic; IterateIK3D (FABRIK3D, CCDIK3D, JacobianIK3D) is deterministic only by option. Deterministic mode ignores the previous frame, so few iterations may never reach the goal, and it can produce large angular jumps that LimitAngularVelocityModifier3D smooths.
  - Stairs often use a ramp collider for movement, so foot traces must hit the visual steps or a separate step collider.
  - Stylized short-legged characters have little IK range: keep pelvis drops small, allow slightly more foot rotation, and accept some floating rather than breaking the silhouette.
  - Turn foot IK down or off during jumps, falls, ragdoll, climbing, swimming and strong root-motion attacks, fading rather than switching; reduce trace rate or disable IK for distant crowds.
- **Trade-off:** Foot IK grounds locomotion cheaply but adds traces and bone work per character and can fight large speed mismatches, stretching legs or snapping feet.
- **Sources:** [1](https://nhancestudio.com/articles/foot-ik-on-uneven-ground) [2](https://raw.githubusercontent.com/blugart-dev/kickback/main/docs/FOOT_IK.md) [3](https://raw.githubusercontent.com/blugart-dev/kickback/main/addons/kickback/foot_ik_solver.gd) [4](https://godotengine.org/article/inverse-kinematics-returns-to-godot-4-6/)
- **Linked challenges:** `solves` `fm_foot_sliding`: Plants feet on uneven ground.; `pairs_with` `ch_character_stair_autostep`: Stair movement uses ramp colliders that foot traces must not rely on.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### In-place locomotion skates because movement speed and stride disagree (`ch_locomotion_speed_vs_stride`)
- **Symptom:** Feet slide during walks or runs even though the clip looks clean in the animation preview.
- **Fix:** Measure the clip's implied speed, set gameplay speed or a modest play-rate change to match, and isolate which stage introduces the mismatch before adding IK.
- **Concrete settings & micro-insights:**
  - Implied speed = distance covered by the original root-motion version / cycle duration. A walk covering 150 cm in 1 s played while the controller moves at 300 cm/s travels twice as far as the feet imply.
  - Isolate the stage: raw sequence preview, target mesh after retargeting, animation graph at fixed play rate, gameplay at fixed speed, then acceleration, braking and turns.
  - In-place conversion: remove only the displacement gameplay provides; keep intentional vertical motion and decide explicitly whether root rotation stays.
  - Large play-rate changes match speed numerically but change weight, cadence and impact timing; prefer speed samples or stride warping for big ranges.
  - Turn-in-place: if code rotates the capsule uniformly while the performance turns in bursts around planted feet, the mesh skates; preserve authored root rotation or drive rotation from an animation curve.
  - Acceleration and braking: use dedicated start/stop clips, speed-linked play rate, multi-speed blend samples, or stride warping.
  - Fixes that make it worse: pinning both feet at full strength, over-raising play rate, zeroing every root axis, and long blends that mix incompatible contact phases longer.
  - Foot IK should correct small residual errors only; if the capsule outruns a pinned foot, the leg stretches, the pelvis jerks, or the foot snaps on release.
- **Trade-off:** Matching speed to stride keeps contacts clean but constrains movement tuning; warping widens the speed range at extra setup and deformation cost.
- **Sources:** [1](https://nikoff.cc/resources/fix-foot-sliding-in-place-animations) [2](https://marcospereira.me/2023/12/02/unity-foot-sliding/)
- **Linked challenges:** `pairs_with` `ch_blend_tree_phase_sync`: Blends add their own sliding.; `solves` `fm_foot_sliding`: Speed mismatch is a primary cause.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.77, novelty 0.45.

### Root-motion character drifts diagonally or snaps back during crossfades and seeks (`ch_root_motion_crossfade_drift`)
- **Symptom:** A 90-degree walk start crossfading into a walk drifts diagonally; seeking a move clip to mid-cycle on a state transition snaps the character back for one frame.
- **Fix:** Use a Godot version that includes the local-space root motion fix (PR #99394), or compute root-motion deltas in the root bone's local space before blending. Avoid making a seek the first action in a BlendTree right after a transition, or lead in with a oneshot.
- **Concrete settings & micro-insights:**
  - Godot issue #95688 (reproducible in any 4.x at the time): a 90-degree start ends with the root accumulator facing -X while the walk starts facing +Z; blending world-space deltas (-0.1, 0, 0) and (0, 0, 0.1) against the blended accumulator moves the character diagonally. Setting fade to 0 removed the drift.
  - Crossfades also shorten totals: a 90-degree turn ends short of 90 degrees and a 1 m root move ends short of 1 m while fading.
  - Maintainer analysis: Node3D transforms apply rotation after position, while CharacterBody velocity applies position after rotation, so local position must be recovered carefully; the fix in PR #99394 was tested by the reporter as working.
  - Godot issue #97836: seeking to 0.5 to match the opposite starting foot snapped root position back every time, a regression from Godot 3; the reporter's workaround was a oneshot that leads into the seeked node after the transition.
  - Root motion track selection cancels the root bone's visual transform so the clip plays in place; get_root_motion_position/rotation return per-frame deltas, while the *_accumulator variants return the blended accumulated value.
  - Godot docs: blended rotation tracks take the shortest path from Bone Rest and cannot exceed 180 degrees from it, so import humanoids in a T-pose; use root motion if the skeleton itself must rotate more than 180 degrees.
- **Trade-off:** Root motion gives authored contact and precise turns but couples movement to blend and seek behaviour; in-place locomotion is simpler but needs speed matching.
- **Sources:** [1](http://www.gitmemories.com/godotengine/godot/issues/95688) [2](http://www.gitmemories.com/godotengine/godot/issues/97836) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/animation/animation_tree.rst)
- **Linked challenges:** `pairs_with` `ch_locomotion_speed_vs_stride`: Root motion vs in-place choice.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.8.

### Locomotion blend trees shuffle, slow down near idle, or slide because clips are out of phase (`ch_blend_tree_phase_sync`)
- **Symptom:** A character blending between walk and run does a strange shuffle every few steps, barely moves at low blend values near idle, or slides diagonally when blending forward and strafe.
- **Fix:** Keep locomotion cycles phase-synchronized, exclude idle from synchronization, and for speed-driven characters prefer switching between clips whose playback speed is scaled to the actual velocity.
- **Concrete settings & micro-insights:**
  - Animancer: without synchronization a walk with the left foot down can blend with a run with the right foot down, producing a shuffle when the speed slider is about 75% across.
  - Animancer: synchronizing idle with walk makes the walk play far slower than it should because idle is much longer; the character barely moves until the blend passes 50%. Disable sync for idle.
  - Unity Blend Trees always synchronize children and use Foot Phase Synchronization for Humanoid clips, splitting cycles into foot phases so irregular gaits and clips with different cycle counts still align.
  - Godot BlendSpace sync modes: None (default; inactive animations frozen), Independent (inactive advance at weight 0), Cyclic Mutable (shared cycle length from active weights), Cyclic Constant (all cycles take cyclic_length seconds). Cyclic modes need AnimationNodeAnimation points with finite fixed length, and a TimeSeek on the output breaks them; normalize lengths with use_custom_timeline instead.
  - Unity observation (Marcos Pereira): root motion is not blended linearly in blend trees, partly because of foot phase synchronization; blending forward with sideways can give a diagonal slower than either clip.
  - Workaround: use 8 directional clips in a 2D directional blend tree without idle, normalize each clip's speed to 1 m/s, drive direction from input, and set the blend tree speed parameter to player speed so one clip dominates; keep idle outside because the tree speed is modified.
- **Trade-off:** Phase sync keeps feet aligned across gaits but distorts timing when clips have no phase correspondence, such as idle.
- **Sources:** [1](https://kybernetik.com.au/animancer/docs/manual/blending/mixers/synchronization/) [2](https://marcospereira.me/2023/12/02/unity-foot-sliding/) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/animation/animation_tree.rst)
- **Linked challenges:** `fails_via` `fm_foot_sliding`: Out-of-phase blends slide.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Mixing retargeted animation libraries leaves the skeleton leaning or twisted afterwards (`ch_retargeted_library_missing_bone_tracks`)
- **Symptom:** After playing an added melee or emote clip from another library, the earlier idle and walk clips play with a slight lean or forward tilt until bone poses are reset.
- **Fix:** Ensure clips animate the same bone set, or set AnimationPlayer.deterministic = true and blend out of the emote before it ends; alternatively unmap bones that only the added clip uses.
- **Concrete settings & micro-insights:**
  - Godot 4.5.1 report: adding one KevDev melee clip to Quaternius Universal Animation Library (both with SkeletonProfileHumanoid BoneMaps) made all Quaternius clips lean left and tilt forward after the melee clip was selected; Skeleton3D > Reset all bone poses restored them until the melee clip played again.
  - Cause reported by another user: idle affected every bone except Spine while the melee clip affected Spine too, so Spine kept the melee pose.
  - AnimationPlayer.deterministic = true resets bones between animations and fixes the permanent offset, but can stutter on transitions; workaround: for a 2.0 s emote, start idle at 1.5 s with a 0.5 s custom blend.
  - Lighter fix: in the added library's Advanced Import Settings > Skeleton3D > Retarget > Bone Map, unmap the bone only the added clip uses, unless that clip depends heavily on it.
  - Godot blend determinism: if one clip lacks a track that another has, the missing track blends as Bone Rest for skeleton bones, or 0 unless the RESET animation defines the first key.
  - Quaternius clips may use curve modifiers with few keys, which can leave unkeyed bones holding the previous pose in Blender too.
- **Trade-off:** Deterministic reset is robust but can pop; unmapping is simple but drops motion on that bone.
- **Sources:** [1](https://forum.godotengine.org/t/bone-poses-getting-messed-up-when-going-from-one-retargeted-animation-to-another/130611)
- **Linked challenges:** `pairs_with` `ch_retarget_rest_pose_silhouette`: Both appear after retargeting imports.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.7.

### Facial blendshapes fight each other, break shading, or lip sync looks late (`ch_facial_blendshape_conflicts`)
- **Symptom:** Eyes close twice and lids pierce cheeks when blinking during a sad or happy expression, mouths open too far while talking and smiling, faces show shading artifacts on blendshapes, or speech looks out of sync.
- **Fix:** Set expression overrides so emotions block or attenuate blink, mouth and gaze; export morph target normals correctly; and author lip sync by sound with contacts and a slight lead.
- **Concrete settings & micro-insights:**
  - VRM 1.0 procedural expressions: lip sync aa, ih, ou, ee, oh; blink, blinkLeft, blinkRight; gaze lookUp/Down/Left/Right. Each non-procedural expression can set overrideBlink, overrideMouth, overrideLookAt to none, block (force target weight to 0) or blend (attenuate by 1 - saturate(sum of overriding weights)).
  - VRM isBinary: values above 0.5 become 1, otherwise 0. A binary overriding expression affects others only when its binary output is on; a binary expression that is overridden is fully suppressed once the effect is above 0.
  - glTF stores morph target normals as deltas. Blender exporter issue #100: deltas were computed from vertex normals instead of custom split normals, so faces with custom normals showed surface artifacts once shape keys moved; fixed by exporting split normals (PR #1129).
  - Lip sync: animate sounds, not letters ('knight' starts with an N sound). Shared visemes: M/B/P lips closed, F/V lower lip under top teeth, O/OO/W rounded, EE wide, AH jaw open.
  - Workflow order: jaw on stressed syllables first, then mouth width, then contacts (every M/B/P fully closes), then tongue; mouth shapes usually look in sync a frame or two before the sound.
  - Avoid the chattering mouth: do not fully open and close on every syllable; drop small sounds and keep the mouth partly open through fast phrases.
  - Blinks on a fixed timer (for example every two seconds) look robotic; place blinks on thought changes or head turns, and let lids follow the eyeball.
  - Distant characters can drop tongue shapes and use simpler facial rigs at lower LODs.
- **Trade-off:** Blocking procedural expressions prevents broken combinations but removes blinking or lip sync during strong emotions; blending keeps some life at the cost of tuning.
- **Sources:** [1](https://raw.githubusercontent.com/vrm-c/vrm-specification/master/specification/VRMC_vrm-1.0/expressions.md) [2](https://github.com/KhronosGroup/glTF-Blender-IO/issues/100) [3](https://cada-edu.com/guides/facial-animation-for-games-expressions-lip-sync-and-visemes)
- **Linked challenges:** `pairs_with` `ch_skeletal_lod_animation_budget`: Facial rigs simplify at lower LODs.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.58.

### Hair, cloth bones or follow-through jitter, explode at low frame rates, or shake too much while walking (`ch_spring_secondary_motion`)
- **Symptom:** Secondary bones lag differently at 30 vs 144 FPS, oscillate or explode when the frame hitch is large, or hair whips violently when the character runs or turns.
- **Fix:** Use the closed-form (exact) damper or spring damper with a half-life parameter, and for spring bones compute inertia in the space of a center node such as the hips or head.
- **Concrete settings & micro-insights:**
  - lerp(x, g, dt * damping) changes behaviour with frame rate and gives a velocity discontinuity because velocity is always proportional to the remaining distance.
  - Semi-implicit Euler springs become unstable for large dt and certain stiffness/damping settings; the exact spring damper evaluates the analytic solution and stays stable.
  - Half-life mapping used by Daniel Holden: damping = 4 * ln(2) / halflife, with ln(2) = 0.69314718056; stiffness = (2 * pi * frequency)^2. The names are approximate because velocity continuity means the value is not exactly halfway at one half-life.
  - Damping ratio r = d / (2 * sqrt(s)): 1 critical (fastest approach without oscillation), below 1 under-damped, above 1 over-damped.
  - Quaternion springs convert the rotation difference to a scaled angle-axis vector so it can combine with velocity terms.
  - VRM spring bone: nextTail = currentTail + (currentTail - prevTail) * (1 - dragForce) + dt * stiffness term + dt * gravity; dragForce is in [0, 1]; default example values stiffness 0.5, dragForce 0.5, gravityPower 1.0, hitRadius 0.1 m.
  - VRM center space: setting a spring chain's center node evaluates inertia relative to that node, which reduces shaking when the model walks or runs, or limits hair motion to head movement; gravity stays in world space.
  - Pixel-art analogue: secondary parts swing past and settle over later frames, and easing frame durations (for example 100 ms then 70 ms) reads less mechanically than even timing.
- **Trade-off:** Exact springs are stable and frame-rate independent but slightly more math; center space calms locomotion shake but reduces world-inertia feel.
- **Sources:** [1](https://theorangeduck.com/page/spring-roll-call) [2](https://raw.githubusercontent.com/vrm-c/vrm-specification/master/specification/VRMC_springBone-1.0/README.md) [3](https://pixelart.school/learn/pixel-art-anticipation)
- **Linked challenges:** `pairs_with` `ch_interpolation_damping`: Frame-rate-independent smoothing.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.55.

### Crowds of animated characters cost too much, pop between LODs, or hitch on spawn (`ch_skeletal_lod_animation_budget`)
- **Symptom:** Frame time grows with the number of animated characters, distant characters pop when LOD changes, or spawning characters causes hitches.
- **Fix:** Give distant LODs fewer bones, lower animation sample rates and disabled IK/correctives; use visibility-based ticking and a budget allocator; and cross-fade or dither LOD transitions.
- **Concrete settings & micro-insights:**
  - O3DE actor LODs: up to six LODs; each successive LOD typically has about 50% fewer vertices. Skeleton LODs may only remove leaf bones, working inward from the outermost leaves (for example fingers), and must keep the same bone names and hierarchy otherwise.
  - O3DE can also lower animation sample rate per actor LOD (Enable LOD anim graph sampling).
  - Unreal: a generated skeletal LOD at 25% of the polygons also removed cosmetic, facial, finger and scarf bones; compressed animations are unaffected by reduced bone counts.
  - Unreal skeletal control nodes (Control Rig, IK, foot placement) have a LOD Threshold; Epic's example runs Foot Placement only at LOD 0 and 1. The post-process anim graph got a LOD threshold in 5.5.
  - Unreal Visibility Based Anim Tick: Fortnite uses Only Tick Montages When Not Rendered so gameplay notifies from montages still fire, including on servers where meshes count as not rendered.
  - Unreal spawn hitch: the initial animation update runs on the game thread by default; disabling Tick Animation On Skeletal Mesh Init avoids it, but the mesh spawns in ref pose, so Fortnite hides it on the spawn frame and shows it on the second frame.
  - Unreal Root Motion From Everything forces animation updates onto the game thread; AttributeBasedRootMotionComponent applies last frame's root motion, preferably in velocity mode to avoid jitter from the one-frame delay.
  - MetaHuman faces: LOD switches caused ~60 ms spikes traced to the 'Head Movement IK' Control Rig node in Face_PostProcess_AnimBP; removing that node and reconnecting its neighbours removed the spikes for multiple users (UE 5.2/5.3).
  - Unreal LOD popping: enable Dithered LOD Transition on opaque or masked materials (both LODs drawn briefly, about 0.25-0.5 s blend); example screen-size thresholds 1.0, 0.4, 0.15, 0.05; LODHysteresis around 0.02 prevents flicker at a threshold; r.SkeletalMeshLODBias pushes low-end platforms to cheaper LODs.
  - Unity LOD Group cross-fade needs LOD Cross Fade enabled in the URP asset; a per-LOD Fade Transition Width (for example 40% of the LOD range) or one animated transition time; SpeedTree .st9 models cannot vertex-interpolate.
  - Bone vertex animation textures: each mesh LOD has different vertices, so each LOD needs its own bone-weight texture and material instance, while bone position and rotation textures are shared; example crowd LOD targets 32000, 8000, 2000, 500 triangles with screen sizes 1.0, 0.5, 0.2, 0.08, 0.03.
  - Unity Skinned Mesh Renderer visibility: bounds are computed from the animations at import; additive animations, runtime bone movement, vertex shaders or ragdolls can move vertices outside those bounds and cull the mesh. Enlarge the bounds manually (better performance) or enable Update When Offscreen.
- **Trade-off:** Aggressive animation LOD saves CPU/GPU but removes fingers, facial motion and IK, and dithered transitions briefly double draw cost.
- **Sources:** [1](https://www.o3de.org/docs/user-guide/visualization/animation/using-actor-lods-optimize-game-performance/) [2](https://dev.epicgames.com/community/learning/knowledge-base/xBZp/unreal-engine-performance-tips-tricks-animation) [3](https://forums.unrealengine.com/t/riglogic-causes-spikes-when-switching-lods-metahuman-face/1330157) [4](https://bugnet.io/blog/fix-unreal-skeletal-mesh-lod-popping-artifacts) [5](https://docs.unity.com/en-us/engine/6000.7/manual/analysis/graphics-performance-profiling/lod/lod-group/lod-transitions-lod-group) [6](https://www.unrealcode.net/AnimationTexturesLOD/) [7](https://docs.unity3d.com/7000.0/Documentation/Manual/troubleshooting-skinned-mesh-renderer-visibility.html)
- **Linked challenges:** `pairs_with` `ch_mesh_lod_simplification_seams`: Mesh LODs accompany skeleton LODs.; `pairs_with` `ch_mobile_thermal_budget`: Crowd animation cost feeds thermal load.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Compressed skeletal animation makes planted feet swim (`ch_animation_compression_foot_slide`)
- **Symptom:** After compressing animation data, a foot or hand that should stay planted drifts or swims.
- **Fix:** Use smallest-three quaternion quantization, fit curves with per-joint error margins that shrink toward the root, and pin contact joints by solving local transforms that cancel ancestor error.
- **Concrete settings & micro-insights:**
  - Riot (League of Legends): smallest-three quaternion quantization stores 3 components at 15 bits each plus 2 bits naming the dropped largest component, 48 bits vs 128, ratio 0.375, guaranteed precision 0.000043; no animator detected quality loss, and conversion can run at load time.
  - Catmull-Rom curve fitting iteratively inserts keys at the midpoint of the worst segment; one example went from 661 frames to 90 keys. Further compression ranged 25% to 70% of the quantized size.
  - Align quaternion signs (q vs -q) before spline interpolation, otherwise interpolation may take the long way (270 degrees instead of 90).
  - Overall: quantization halved champion animation memory; curve fitting aimed at about 25% of the original.
  - Most noticeable compression artifact was foot sliding on stationary end effectors, because error accumulates down the bone hierarchy.
  - Adaptive error margins: end effectors use the given margin, parents halve it, grandparents divide by three, and so on.
  - Joint pinning (Game Programming Gems 7, reducing cumulative errors): recompute a pinned joint's local transform so it offsets compression error from its ancestors.
  - Cache layout: store all keys in one contiguous block with 16-bit normalized key time, and order keys by the time they are needed (for splines, the future control points) rather than by key time, so playback scans linearly.
- **Trade-off:** Tighter thresholds and pinning preserve contacts but reduce compression; curve fitting needs offline preprocessing.
- **Sources:** [1](https://technology.riotgames.com/news/compressing-skeletal-animation-data)
- **Linked challenges:** `fails_via` `fm_foot_sliding`: Compression error accumulates at feet.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.88, novelty 0.66.

### Wave 3 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Retargeting: compare source, retarget preview and gameplay at the same speed on flat ground; fix the first stage that slides. Godot Fix Silhouette belongs on the mocap source only; verify rig facing (+Z vs -Z) with markers.
- Godot root motion: crossfade drift (#95688) was fixed by computing root-motion deltas in root-bone local space (PR #99394); seeking a root-motion clip on transition can snap back one frame (#97836).
- Blend trees: synchronize locomotion cycles but not idle; Unity blend-tree events fire only from the highest-weight clip.
- Foot IK: drop pelvis toward lowest supported foot, ignore drop-offs, detect swing relative to root, measure leg lengths per side.
- Animation compression: smallest-three quaternion quantization (48 bits) and adaptive error margins that tighten toward the root reduce compressed foot sliding.
- 2D: hold the hit frame about twice as long, shorten the frame before it, and fire damage on the hit frame.

## Subdomain Synopses & Meta-Thoughts

Category-level synthesis written by the subdomain leads and domain stewards over the Wave 3 worker findings. Each synopsis explains the recurring mechanism behind a group of challenges; each meta-thought records the design principle or process lesson that follows. Hypotheses are labelled and remain untested until a playtest or field report confirms them.

### retargeting

*Yield: high*

Retargeting bugs usually look like bad animation but come from mismatched reference frames: rest pose vs bind pose, stance vs rest (CMU rest ankles 0.818 m apart vs 0.268 m stance), facing direction (-Z vs +Z rigs), glTF bind matrices, or VRM 0.x backward facing. Recurring principle: compare source, retarget preview and gameplay at the same rate on flat ground and fix the first stage that breaks; change one variable (scale, offset, pose) at a time; apply rest-pose fixes only where they belong (Godot Fix Silhouette on the source, not the target). Proportion differences then show up as foot sliding, handled by hip-height scaling and speed-based foot planting. Engine import pipelines also leak state: bones not keyed by the new clip keep the previous pose unless playback is deterministic or bone maps are aligned.

**Practitioner threads:** dev.to Godot mocap retargeting traps (Rodion Kazennov); three.js SkeletonUtils retargetClip bind-matrix fix; Epic forum MetaHuman retarget sliding; Godot forum mixed retargeted libraries; Roblox Adaptive Animation GA hover issue fixed in client 717

**Meta-thought (steward synthesis at merge):** Animation bugs that look like bad motion are often reference-frame mismatches. Compare each pipeline stage at the same speed on flat ground, change one variable at a time, and apply pose fixes only on the side of the pipeline where they belong.

### foot IK and root motion

*Yield: high*

Foot sliding has several distinct root causes that need isolating: stride vs speed mismatch (implied speed = travel distance / cycle duration), retarget proportions, terrain, compression error, and blend behaviour. Foot IK is a residual correction, not a cure: trace ground per foot, drop the pelvis toward the lowest supported foot, ignore drop-offs so the body is not dragged down, detect swing by foot height relative to the root, measure leg lengths per side, and fade IK out during airborne or ragdoll states. Root motion adds engine-specific blend math traps: Godot blended world-space root-motion deltas against a blended rotation accumulator and drifted diagonally until PR #99394 moved deltas into root-bone local space; seeking on transition snapped back one frame (#97836). Design principle: keep contact logic in one space and one timeline, and test transitions, not just loops.

**Practitioner threads:** Godot #95688 and PR #99394; Godot #97836 seek snap; Kickback foot IK source and docs; nikoff in-place sliding diagnosis; N-hance foot IK guide

**Meta-thought (steward synthesis at merge):** Foot sliding is a symptom with several independent causes; isolate the cause before adding IK, which only corrects residuals. Keep contact logic in one coordinate space and one timeline, and test transitions and seeks, not just loops, because blend math bugs appear there.

### blend trees

*Yield: medium*

Blending is not linear in practice. Foot-phase synchronization keeps gait cycles aligned but distorts timing when a clip has no phase, such as idle, which slows the walk until the blend passes about 50%. Root motion blended across directions can be slower than either clip. Events attached to clips inside blend trees fire only from the dominant clip and can be skipped by hitches. Principle: synchronize only clips that share a phase, keep idle outside speed-driven trees, and drive gameplay timing from state normalized time with loop-style checks that survive skipped frames.

**Practitioner threads:** Animancer synchronization docs; Marcos Pereira Unity foot sliding; Godot BlendSpace sync modes; Unity blend-tree animation events

**Meta-thought (steward synthesis at merge):** Blend trees are not linear: phase sync, root-motion blending and clip events each behave differently for clips without a shared phase. Synchronize only compatible clips, keep idle out of speed-driven trees, and drive gameplay timing from normalized state time that survives skipped frames.

### facial and hand animation

*Yield: medium-low*

Facial systems stack authored expressions with procedural blink, lip sync and gaze, so conflicts are the main failure: happy plus aa over-opens the mouth, sad plus blink closes eyes twice. VRM formalizes this with override modes none/block/blend and binary expressions. Export pipelines matter too: morph normal deltas must come from custom split normals or shading artifacts appear. Lip sync reads best when mouth shapes lead the sound by a frame or two and contacts (M/B/P) fully close. Hand animation stayed thin: Roblox DigitsRigDescription supports up to 15 joints per hand, and handcraft is already indexed.

**Practitioner threads:** VRM 1.0 expressions spec; glTF-Blender-IO #100 morph normals fixed by PR #1129; CADA facial animation guide

**Meta-thought (steward synthesis at merge):** Layered facial systems fail by conflict, so define explicit override or blend rules between authored and procedural layers. Export details (split normals for morph deltas) and timing (mouth shapes leading audio, full lip closure) decide whether the result reads correctly.

### procedural animation

*Yield: medium*

Procedural motion fails through time-step dependence and unstable bend planes. Lerp damping changes with frame rate; semi-implicit springs blow up at large dt; exact dampers parameterized by half-life stay stable. Secondary bones should measure inertia relative to a center node so locomotion does not shake hair. Multi-leg creatures keep feet planted in world space and decide steps by phase, distance, sector, reach and occlusion, with caps on simultaneous swings and neighbour rules (Cruse) to avoid instability. Principle: express smoothing in time units, and make discrete decisions (steps, swings) hysteretic.

**Practitioner threads:** Daniel Holden Spring-Roll-Call; VRM springBone spec center space; threejs-procedural-spider source

**Meta-thought (steward synthesis at merge):** Procedural motion should be expressed in time units, not per-frame factors, and discrete decisions such as steps should use hysteresis. Measure secondary motion relative to a stable center so locomotion does not shake it.

### skeletal LOD and animation cost

*Yield: high*

Animation cost is dominated by per-character updates, IK/corrective nodes and spawn-time evaluation. Skeleton LODs remove leaf bones inward (fingers, facial, cosmetic bones) and can lower sample rates; IK and foot placement nodes carry LOD thresholds (for example foot placement only at LOD 0-1). Offscreen characters can skip updates, but montage notifies may still be needed (Fortnite: Only Tick Montages When Not Rendered). Specific regressions hide in post-process rigs: MetaHuman LOD switches spiked about 60 ms because of the Head Movement IK Control Rig node. Compression saves memory (smallest-three quaternions at 48 bits) but accumulates error toward feet, so parent error margins tighten with descendant chain length. Principle: budget animation by visibility and LOD, and keep gameplay events independent of skipped visual updates.

**Practitioner threads:** Epic animation performance tips; MetaHuman RigLogic LOD spike forum thread; O3DE actor LODs; Riot animation compression; Unreal VAT LOD article

**Meta-thought (steward synthesis at merge):** Budget animation by visibility and LOD, but keep gameplay events independent of skipped visual updates. Watch post-process rigs and IK nodes for LOD-switch spikes, and tighten compression error margins along long bone chains.

### 2D sprite animation timing

*Yield: medium*

2D impact comes from uneven frame durations, not more frames: shorten the anticipation frame, hold the contact frame about twice as long, and lengthen the tail. Damage and sound must fire on the contact frame, otherwise they land early (about 0.18 s in one splash). Automatic hit-frame detection by drawn area fails when the largest frame is not the impact. This overlaps D10 hit-impact guidance, so it was kept as synopsis and textbook material rather than a new node.

**Practitioner threads:** liamle12 Godot hit-frame hold; suitablyflip pixel impact frames; pixelart.school anticipation timing

**Meta-thought (steward synthesis at merge):** In 2D, impact comes from uneven frame timing rather than more frames: hold the contact frame and fire damage and sound on it. Do not infer the hit frame automatically from drawn area.

### Open hypotheses (not wired as edges)

- Hypothesis: hitstop and sprite hold timing should be tuned together; not staged as a node to avoid duplicating D10. Linked concept: `ch_hit_impact` (D10).

### Cross-domain links

Typed edges that connect this domain to other domains after the Wave 3 merge. Hypothesis links are untested.

- `ch_animation_cancel_windows` (D06) **pairs_with** `ch_root_motion_crossfade_drift` (D09): Hypothesis, untested: cancelling into a crossfade may inherit root-motion drift during blends (D09).
- `ch_animation_compression_foot_slide` (D09) **fails_via** `fm_foot_sliding` (router): Compression error accumulates at feet.
- `ch_blend_tree_phase_sync` (D09) **fails_via** `fm_foot_sliding` (router): Out-of-phase blends slide.
- `ch_foot_ik_terrain_placement` (D09) **pairs_with** `ch_character_stair_autostep` (D06): Stair movement uses ramp colliders that foot traces must not rely on.
- `ch_foot_ik_terrain_placement` (D09) **solves** `fm_foot_sliding` (router): Plants feet on uneven ground.
- `ch_locomotion_speed_vs_stride` (D09) **solves** `fm_foot_sliding` (router): Speed mismatch is a primary cause.
- `ch_mesh_lod_simplification_seams` (D08) **pairs_with** `ch_skeletal_lod_animation_budget` (D09): Skinned meshes also reduce bones per LOD.
- `ch_retarget_proportion_foot_contact` (D09) **fails_via** `fm_foot_sliding` (router): Proportion mismatch shows as skating.
- `ch_retarget_rest_pose_silhouette` (D09) **fails_via** `fm_single_frame_animation_review` (router): Rest renders hide animated-pose failures.
- `ch_skeletal_lod_animation_budget` (D09) **pairs_with** `ch_mesh_lod_simplification_seams` (D08): Mesh LODs accompany skeleton LODs.
- `ch_skeletal_lod_animation_budget` (D09) **pairs_with** `ch_mobile_thermal_budget` (D13): Crowd animation cost feeds thermal load.
- `ch_spring_secondary_motion` (D09) **pairs_with** `ch_interpolation_damping` (D05): Frame-rate-independent smoothing.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_character_consistency`, `qr_rig_animation_check` (Triggers A, B, C).
- **Detailed References:** [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md)
