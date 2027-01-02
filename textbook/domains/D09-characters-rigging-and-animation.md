# D09 — Characters, Rigging & Animation

> **Scope:** Visually consistent characters across outfits and poses, clean skin weights, grounded locomotion without foot sliding, and verified hand/prop contact.

## 1. Subdomains
- **Character Reference Sheets:** create an original or CC0 **three-view turnaround** (front/side/back) + outfit breakdown + locked color palette before generating variants or modeling.
- **Identity Consistency Testing:** test stability by generating 10 variants / swapping outfits on one fixed face and zooming into hands, eyes, and accessories.
- **Rigging & Auto-Skinning:** clean bone hierarchy, deformation checks on extreme poses (squat, reach, twist).
- **Locomotion & Contact (7 Biomechanical Rules):** (1) ground locomotion in biomechanics before keyframing, (2) specify gait parameters (cadence, stride length, torso lean), (3) enforce anatomical joint limits (rotation, wrist deviation, elbow flexion), (4) pair **IK foot planting** with **hip-driven FK leg recovery**, (5) add pelvis–torso counter-rotation and head stabilization, (6) stagger follow-through timing (shoulders → elbows → wrists), and (7) run automated checks for foot sliding, joint snapping, and loop continuity.
- **Modular Procedural Hair (VHBM — Virtual Hairdressing-Based Modeling):** instead of sculpting brittle hair meshes from 2D reference art, start with a reusable 3D straight-hair base on the character head and let the agent cut, part, tie, and braid it procedurally in 3D for easy edits across characters.
- **Layered Cloth Simulation (Offline / Hero Only):** neural solvers like **NeDO** (Neural Deformable Optimizer, arXiv:2612.31513v1) interleave penetration truncation for multi-layer garments (base layer + denim + open outer shirt); use for offline/baked caches or hero desktop scenes, and bake or use bone-driven secondary motion for mobile/Roblox/WebGL.

- **Cutscenes & Cinematics (D09.7):** in-engine camera sequencers/timelines (Godot `AnimationPlayer`, Unity Timeline, Unreal Sequencer, Roblox `Camera` scripts) with deterministic skip-safe state cleanup (never leave input locked, HUD hidden, or quest flags skipped), pre-rendered video playback/codec fallbacks across web/mobile/desktop, and optional two-stage proxy motion-transfer workflows (`consider_but_test`, see `ch_cutscene_mannequin_motion_transfer`).

## 2. Smart Defaults (Silent)
- Reject any third-party character gallery with unclear image rights or adult content (e.g., `anhao/ai-pose-gallery-zh` is explicitly rejected for kid-safety and non-MIT third-party images).
- Always run extreme-pose deformation and foot-slide checks before shipping a new rig or walk cycle.
- **Review the whole motion:** judge agent-made or imported clips from an all-frames strip plus real-time playback, never single stills; convert repeated prop/contact mistakes into script checks ([CROSS_ENGINE §6.2](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#62-animation--character-checks)).
- **Rigged character reuse (Quaternius, §6.11):** prefer free rigged, retargetable Quaternius characters, monsters, and the Universal Animation Library (CC0). The Bestiary – Dungeon Monsters Kit and Characters – Fantasy Races kit are **QAL v1.0**, not CC0: fine inside a commercial game with no credit, but never redistribute those files as an asset pack or template. Their free Standard download is only a portion of each kit; the full Source version is paid — never buy it without the creator's approval.
- **OpenGame Game Character Database (§6.13):** 2,375 rigged characters with 168 Mixamo animations, Mixamo bone names, GLB or FBX, searchable by style, genre, role, and body through a no-key remote MCP or open API. Custom license: free inside games you sell, no credit, but never redistribute the files or bundle them into packs or templates. Median ~189K triangles and none ≤ 20K, so not a Roblox default; 42 characters do not have the usual 52 bones, so check retargeting.
- **Video-driven facial performance (§6.14):** when a face must follow a reference video, script Blender headless with `bpy`, start from the MediaPipe canonical face mesh (468 vertices) with separate eyes, teeth, tongue, mouth interior, brows, and hair, track every frame with MediaPipe Face Landmarker (Apache-2.0; 478 landmarks including irises, 52 blendshape scores), and smooth lightly. Before the full render, compare 8 paired test frames (neutral, blink, "oh", widest mouth, both head-turn extremes, smile, last frame) against the matching video frames, fix, and repeat; deliver a short list of what still does not match. Offline rendered performances only; use only video the creator owns or may use.
- **MakeHuman realistic bodies (§6.15):** optional offline generator for realistic human bodies. Exported models are CC0; the application source is AGPL-3.0, so bundling it into a game requires following AGPL-3.0 and is offered with informed choice; third-party community assets have their own licenses. Decimate for tight budgets and run the deformation test ([CROSS_ENGINE §6.15](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#615-polish-one-complete-cell-then-multiply-it-waves-plain-words-feedback-and-parallel-copies-vetted-december-28-2026)).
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
- **Sources:** [1](https://www.animationshopee.com/post/fix-foot-sliding-after-retargeting-unreal-engine) [2](https://forums.unrealengine.com/t/foot-sliding-after-retargeting-animation-to-metahuman-skeleton/632375) [3](https://create.roblox.com/docs/characters/adaptive-animation)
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

### Wave 5 challenge nodes (31)

Merged from the Wave 5 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### AI turnaround drifts because no approved master image or fixed-trait list anchors it (`ch_ai_turnaround_reference_anchor`)
- **Symptom:** The side or back view of an AI character sheet shows a different face, hair length, jacket or body build than the front view.
- **Fix:** Make one approved master image, list the traits that must stay fixed, generate the sheet from that master, and review each panel against the master. Never promote a drifted output to be the new reference.
- **Concrete settings & micro-insights:**
  - SeedRouter's character-sheet guide: use one approved image as the identity reference, preferably with a clear face and visible clothing; if only a description exists, establish a single character image and review it before asking for several angles.
  - Write a short list of fixed traits (face shape, hairstyle, build, garment colors, footwear, distinctive accessories) and separate confirmed details from anything the input does not show.
  - CharaFold's consistency guide: replacing the reference with a drifting output can carry the unwanted change forward; correct one drifting feature at a time and compare against the original reference before replacing anything.
  - Review checklist from the same guides: identity (jaw, nose, eye spacing, hairline, skin tone), outfit (collar, closures, sleeve length, colors, footwear), proportions (head size, shoulder width, height, limb length), accessories (shape, placement, character's left or right side), view (a true side or back view rather than another three-quarter pose), and usability (complete hands and feet).
  - A larger canvas does not automatically fix identity drift; if a face becomes too small after cropping, request that view separately instead of packing more panels into the sheet.
  - These are prompt-guide workflows, not measured success rates; none of the guides reports a pass rate.
- **Trade-off:** A locked master and trait list cost one review step but stop drift from compounding across views.
- **Sources:** [1](https://seedrouter.ai/blog/ai-character-reference-sheet-prompts) [2](https://charafold.com/guides/consistent-ai-characters/)
- **Linked challenges:** `solves` `fm_character_identity_drift`: ; `pairs_with` `qr_character_consistency`: 
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.55.

### Back view or lower body invents details the reference never showed (`ch_ai_turnaround_unseen_details_invented`)
- **Symptom:** The back view adds a hood, logo, bag or different hair length, or the legs and shoes differ from what the creator imagined.
- **Fix:** Specify unseen sides explicitly (for example 'the back of the jacket is plain, with no logo or hood'), or supply a full-body or rear reference; treat unspecified hidden details as undecided rather than as errors or as canon.
- **Concrete settings & micro-insights:**
  - SeedRouter template line: 'The back of the jacket is plain rust fabric, with no logo or hood.' A front-facing portrait cannot establish the back of a jacket; specify that design or accept an interpretation.
  - CVY.AI turnaround tutorial: its reference photo showed only the upper body, so the model chose the jeans and shoes itself; use a full-body reference or describe the lower half in the prompt.
  - CharaFold: look for a bag, seams, logos, hair length or accessories that the original never showed; clarify the missing design in words or add a rear reference if the editor supports it.
  - AI-generated body views can disagree on perspective or measurements, so an artist should reconcile the geometry before 3D modeling or animation production.
- **Trade-off:** Describing hidden sides removes invention but fixes design choices early; leaving them open invites variation between generations.
- **Sources:** [1](https://seedrouter.ai/blog/ai-character-reference-sheet-prompts) [2](https://cvy.ai/blog/character-reference-sheet-ai) [3](https://charafold.com/guides/consistent-ai-characters/)
- **Linked challenges:** `pairs_with` `ch_ai_turnaround_reference_anchor`: ; `fails_via` `fm_character_identity_drift`: 
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.6.

### Requested side view comes back as a three-quarter view (`ch_ai_turnaround_side_view_three_quarter`)
- **Symptom:** The side panel of a turnaround is not a true profile: the far eye, both arms or part of the face still show, so the sheet cannot guide side-view modeling.
- **Fix:** Give each view its own sentence that states what is visible from that angle, for example only one arm, one eye and one ear for the side, and no face for the back.
- **Concrete settings & micro-insights:**
  - CVY.AI lesson: with only '90-degree profile', the head often turns most of the way and the far eye still shows; adding 'only one eye visible, the far eye and cheek not visible' helps a lot (practitioner observation, no measured rate).
  - CVY.AI per-view wording: SIDE is 'a true 90-degree left profile of the whole body... only one arm, one eye and one ear visible'; BACK is 'facing directly away from the viewer... no face visible'.
  - SeedRouter review list includes 'View: a true side or back view rather than another three-quarter pose'.
  - Use four views (front, left, right, back) when the character is not the same on both sides, for example a scar on one cheek or a bag on one shoulder.
- **Trade-off:** Per-view visibility sentences make prompts longer but catch angle errors that identity checks miss.
- **Sources:** [1](https://cvy.ai/blog/character-reference-sheet-ai) [2](https://seedrouter.ai/blog/ai-character-reference-sheet-prompts)
- **Linked challenges:** `pairs_with` `ch_ai_turnaround_reference_anchor`: 
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.62.

### Style, outfit or pose references leak their own face, or a reused seed is expected to keep the face (`ch_ai_reference_roles_and_seed_limits`)
- **Symptom:** The character picks up the style reference's face or hair, two characters in one scene swap features, or reusing a seed still produces a different face.
- **Fix:** For every reference image, state what to take and what to ignore; use faceless bodies, mannequins or grey pose figures so only one face is present; use reference images plus a relationship instruction for identity, not a fixed seed.
- **Concrete settings & micro-insights:**
  - CVY.AI: 'For every image, say what to take and what to ignore. The style image has a person in it too. Without "ignore its face, hair, clothing and pose", his looks can leak into your character.'
  - CVY.AI biker example: the body reference wears a full-face helmet and the riding suit sits on a headless grey mannequin, so only one face exists among the references; a grey 3D pose figure with no facial features supplies the pose.
  - AIUnpacker, citing Midjourney seed docs: the same seed with an identical prompt and settings gives similar results, and any wording change reshuffles the outcome; a seed locks composition and style, not a face in a different scene.
  - Google's prompting formula quoted by AIUnpacker: [Reference images] + [Relationship instruction] + [New scenario].
  - Midjourney's Edit Model docs, as quoted by AIUnpacker, suggest combining characters into a single reference image when features start blending between characters; Midjourney caps references at four.
  - Reference counts reported by AIUnpacker (secondary guide): Nano Banana Pro up to 14 reference images, FLUX.2 up to 10, Midjourney Edit Model up to 4.
- **Trade-off:** Role instructions and faceless helper images add setup but prevent identity leakage; LoRAs hold identity longer but need curated images.
- **Sources:** [1](https://cvy.ai/blog/character-reference-sheet-ai) [2](https://aiunpacker.com/guides/keeping-the-same-face-across-ai-images-methods-that-actually-help)
- **Linked challenges:** `pairs_with` `ch_ai_turnaround_reference_anchor`: ; `fails_via` `fm_character_identity_drift`: 
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Generated character resembles a real person or a copyrighted character (`ch_ai_character_likeness_and_ip_screening`)
- **Symptom:** A generated hero, NPC portrait or store image looks like a celebrity, a player, a friend, or a known game or film character.
- **Fix:** Use original descriptions or photos you own or have permission to use; reject outputs recognizable as a real person or a known character; keep the master, references and prompts; check store disclosure rules for AI-generated content that ships.
- **Concrete settings & micro-insights:**
  - OpenAI usage policies prohibit use of someone's likeness, including their photorealistic image or voice, without their consent in ways that could confuse authenticity.
  - A law-firm explainer (general information, not legal advice) says a lookalike claim generally needs the character to be recognizable as that person, a covered use such as advertising, merchandise or trade, and no consent; it notes New York's highest court rejected two GTA V lookalike claims in 2018 because neither woman was recognizable in the images.
  - The same explainer notes Vidal v. Elster (June 13, 2024) upheld the Lanham Act bar on registering a trademark that identifies a living individual without written consent; that concerns registration, not whether a name may appear inside a game.
  - Game Developer (January 16, 2026): Valve's updated Steam disclosure does not require disclosure of AI-powered workflow tools, but does require listing AI used to generate content for the game, including marketing assets or the store page, and checking a box when AI content is generated during gameplay.
  - CVY.AI: use only your own photo, or one you have permission to use. The router already records a consent rule for photo-to-person tools such as Photohuman.
  - US Copyright Office AI reports: Part 1 (July 31, 2024) covers digital replicas and Part 2 (January 29, 2025) covers copyrightability of generative AI outputs; the report texts were not read in this pass.
- **Trade-off:** Screening and consent records add review time but reduce takedown, publicity and store-review risk.
- **Sources:** [1](https://openai.com/policies/usage-policies/) [2](https://kohenavocats.com/en/gta-6-likeness-lawsuit-can-a-real-person-sue-over-a-lookalike-game-character/) [3](https://www.gamedeveloper.com/business/valve-tweaks-and-clarifies-ai-disclosure-rules-for-steam) [4](https://www.copyright.gov/ai/) [5](https://cvy.ai/blog/character-reference-sheet-ai)
- **Linked challenges:** `pairs_with` `ch_reference_game_ip_boundaries`: ; `pairs_with` `ch_asset_license_cc_gpl_traps`: ; `pairs_with` `res_photohuman`: 
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.7.

### Automatic weights fail or leave gaps because the mesh is dirty, split or unscaled (`ch_autoweight_bone_heat_fails_on_mesh`)
- **Symptom:** Parenting with automatic weights errors out, or the rig binds but gaps and hard seams open where the legs meet the pelvis or at the armpits.
- **Fix:** Clean the mesh before binding: merge by distance, dissolve degenerates, delete loose geometry, fix non-manifold edges and interior faces, apply scale on mesh and armature, rig one connected body, then attach clothes. If it still fails, use a volumetric binder.
- **Concrete settings & micro-insights:**
  - Blender Artists armpit/pelvis thread: the mesh was not joined in those areas, leaving a space with hard weight between areas; Merge by Distance joined 600+ vertices, and re-parenting with automatic weights fixed it. The same reply notes Bone Relation was set to Tail and needed to be Head.
  - Same thread: run automatic weights only on single, manifold meshes; they work badly on separated meshes and meshes with holes. If the rips are needed, copy weights from a merged version to the ripped version.
  - Cinevva guide: fix with Mesh > Clean Up > Merge by Distance, Degenerate Dissolve, Delete Loose, then Select > Select All by Trait > Non Manifold; Rigify assumes 1 unit is 1 meter, so a human is about 2 units tall.
  - Blender Tutoring: delete existing vertex groups before retrying, because leftover weight data from a previous attempt can confuse the result; check that Deform is ticked on bones that should move the mesh.
  - Jessy Leite skinning benchmark (vendor-run, June 2026 pre-release of the author's own binder): Blender Automatic Weights bound 58 of 102 Mixamo characters and 85 of 100 RigNet characters; failures were dense, multi-part and non-manifold meshes. Voxel Heat Diffuse, Surface Heat Diffuse and Adaptive Auto Skinning bound all 202.
  - Same benchmark, Mixamo dominant-bone match: Adaptive Auto Skinning 80.9%, Voxel Heat Diffuse (res 128) 75.2%, Surface Heat Diffuse 75.0%, Automatic Weights 38.8% including failures. Raising Voxel Heat Diffuse from 128 to 368 added little quality (75.2% to 76.0%) for a bind time from 1.87 s to 139.75 s.
- **Trade-off:** Volumetric binders handle multi-shell meshes but can be slower and, per the Voxel Heat Diffuse listing, weaker on fine details such as fingers.
- **Sources:** [1](https://blenderartists.org/t/automatic-weight-paints-creating-gaps-in-pelvis-and-armpit-areas/1536794) [2](https://app.cinevva.com/guides/blender-weight-painting-problems) [3](https://www.blendertutoring.com/blog/blender-rig-deforms-badly) [4](https://jessyleite.dev/posts/automatic-skinning-benchmark-comparison/)
- **Linked challenges:** `pairs_with` `res_unirig`: ; `pairs_with` `ch_autoskin_weight_bleed_shoulders_armpits`: 
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.7.

### Auto-rigged shoulders, armpits or hips drag the torso or the wrong limb (`ch_autoskin_weight_bleed_shoulders_armpits`)
- **Symptom:** When the arm is raised, the underside of the shoulder bulges or the chest and ribs follow the arm; the thigh bend folds the crotch; a hand drags a patch of hip.
- **Fix:** Find which bone owns the stray vertices, rerun automatic weights only on the faces that should belong to that limb, or subtract stray weights, then smooth and clean. Pose into the worst positions and paint while posed.
- **Concrete settings & micro-insights:**
  - Blender Artists Auto-Rig Pro shoulder thread: the shoulder bone influenced points in the chest and torso that it should not; responders said much of the upper-arm bone is likely half weighted to the chest, and that no automatic weighting works 100% without some cleanup.
  - Same thread: the asker tried a slimmer model, manually tweaked weights under the shoulder joint and saw major improvement; another tester replaced the rig with Rigify automatic weights plus quick shoulder cleanup. The asker felt Rigify's auto-weights handled shoulders slightly better than Auto-Rig Pro's default, but kept Auto-Rig Pro for finger alignment.
  - Same thread: a nasty stretch in the under-arm when the upper arm rotates can come from the bone-to-clavicle position being wrong for the bend, not only from weights.
  - Cinevva: bleeding fix is face selection masking, select the faces that belong to the limb, then Weights > Assign Automatic from Bones; for smaller bleeds subtract with low strength, then Weights > Smooth (Factor 0.5, two or three iterations) and Weights > Clean.
  - Cinevva prevention: pose limbs apart (T-pose or A-pose with a gap between hand and hip) and do not rig a mesh whose arms touch its sides; a hand resting near the hip in the bind pose can grab the hip.
  - Blender Tutoring workflow: automatic weights first, pose the rig into worst positions (arm fully up, elbow fully bent, head turned hard), fix in that pose, use Smooth before the brush, and re-pose, because fixing an elbow often moves the problem to the forearm.
  - AccuRIG-specific weight threads were not opened in this pass; treat AccuRIG cleanup as the same general checklist until a source is read.
- **Trade-off:** Manual cleanup gives the best shoulders but costs time; volumetric binders reduce failures but still need extreme-pose checks.
- **Sources:** [1](https://blenderartists.org/t/how-to-fix-shoulder-weights-after-rigging-with-auto-rig-pro/1597317) [2](https://app.cinevva.com/guides/blender-weight-painting-problems) [3](https://www.blendertutoring.com/blog/blender-rig-deforms-badly)
- **Linked challenges:** `pairs_with` `ch_autoweight_bone_heat_fails_on_mesh`: ; `pairs_with` `qr_rig_animation_check`: ; `pairs_with` `ch_skin_weights_asymmetric_or_unnormalized`: 
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.68.

### One side of the rig bends cleanly and the other does not, or weights look right in Blender but wrong after export (`ch_skin_weights_asymmetric_or_unnormalized`)
- **Symptom:** The left arm deforms well and the right arm collapses, or the mesh deforms correctly in Blender and differently in Unity, Unreal, glTF or a web viewer.
- **Fix:** Mirror vertex groups with Mirror Weights and Flip Group Names, run Normalize All with Lock Active off, limit total influences to the target's count, clean tiny weights, and normalize again before export.
- **Concrete settings & micro-insights:**
  - Cinevva export order: fix bleeding and asymmetry first; Limit Total 4 for glTF, three.js, Babylon.js, Unity at default settings and most mobile targets; Normalize All with Lock Active off; Clean with Limit 0.001 and Keep Single on; Normalize All again because Clean can leave a vertex at 0.999.
  - glTF 2.0 stores skinning in JOINTS_0 and WEIGHTS_0 with at most 4 joints per vertex per set; extra influences go to JOINTS_1/WEIGHTS_1, which many runtimes ignore. glTF commonly stores weights as normalized bytes, so weights under about 1/255 (0.004) round to nothing.
  - Blender Tutoring: four influences is a long-standing convention, not a universal hard limit; Unity exposes Skin Weights as a setting and Unreal has historically supported up to eight, so check the target.
  - Mirroring needs a symmetric rest pose across X and paired bone names such as hand.L/hand.R or Mixamo LeftHand/RightHand; names like handL without a separator or Bone_012 cannot be paired. Topology Mirror handles meshes that are only nearly symmetric.
  - Un-normalized weights: painting 0.5 of forearm onto a vertex whose upper arm already holds 1.0 gives 1.5 of total influence, and nothing in the viewport explains the odd movement.
- **Trade-off:** Limiting to four influences is portable but can soften deformation on rigs authored for eight.
- **Sources:** [1](https://app.cinevva.com/guides/blender-weight-painting-problems) [2](https://www.blendertutoring.com/blog/blender-rig-deforms-badly)
- **Linked challenges:** `pairs_with` `ch_autoskin_weight_bleed_shoulders_armpits`: 
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.6.

### Forearm or shoulder pinches like a twisted candy wrapper, and the Blender fix disappears in the engine (`ch_candy_wrapper_twist_export`)
- **Symptom:** Twisting the wrist or forearm about 90 degrees narrows it to a pinched waist; turning Preserve Volume on fixes it in Blender, but the pinch returns after export.
- **Fix:** For engine targets, add twist bones that split the roll into smaller steps, spread weights over more edge loops so no vertex sits at the 50/50 point, or use corrective shapes. Keep Preserve Volume for renders inside Blender only.
- **Concrete settings & micro-insights:**
  - Blender manual as quoted by Cinevva: without Preserve Volume, rotations at joints tend to scale down neighboring geometry, up to nearly zero at 180 degrees from rest; with it, geometry is not scaled down, but there is a gap, a discontinuity, at 180 degrees from rest.
  - Preserve Volume is a modifier setting, not mesh data; glTF and FBX do not carry it, and engines skin linearly unless switched, so the pinch comes back on import.
  - Blender Tutoring twist-bone fix: add a twist bone between forearm and hand, give it a Copy Rotation constraint reading the hand's roll, and weight the forearm so twist is shared along its length; corrective shape keys are the other common approach. Both survive export.
  - Blender Artists shoulder thread: disabling Preserve Volume reduced the shoulder bulge, but twisting the arm introduced new distortions; a weight-painted Corrective Smooth modifier was suggested as often having a bigger impact.
  - Joint topology matters: a joint with one edge loop cannot bend well; two or three loops through each major joint help more than hours of painting.
  - ozz-animation lists a skinning technique that removes linear blend collapsing artifacts, an engine-side alternative to twist bones.
- **Trade-off:** Dual quaternion skinning preserves volume but bulges and breaks near 180 degrees; twist bones survive export but add bones and weight work.
- **Sources:** [1](https://app.cinevva.com/guides/blender-weight-painting-problems) [2](https://www.blendertutoring.com/blog/blender-rig-deforms-badly) [3](https://blenderartists.org/t/how-to-fix-shoulder-weights-after-rigging-with-auto-rig-pro/1597317) [4](https://guillaumeblanc.github.io/ozz-animation/documentation/features/)
- **Linked challenges:** `pairs_with` `ch_skin_weights_asymmetric_or_unnormalized`: ; `pairs_with` `ch_autoskin_weight_bleed_shoulders_armpits`: 
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.66.

### Clothing or armor pokes through or stays behind because it got its own automatic weights (`ch_clothing_shell_weights_disagree_with_body`)
- **Symptom:** The body moves well, but a jacket, trousers or armor clips through the body or does not follow it.
- **Fix:** Add a Data Transfer modifier on the clothing with the body as source, Vertex Groups, Nearest Face Interpolated, Layer Mapping By Name, click Generate Data Layers, add an Armature modifier for the same armature, and apply the transfer before export.
- **Concrete settings & micro-insights:**
  - Cinevva: give clothing the body's weights, not its own; Data Transfer with Nearest Face Interpolated suits a shell a few millimetres off the skin.
  - The Generate Data Layers button matters: the modifier does not create missing layers automatically.
  - Weights > Transfer Weights requires the objects to be at the same location; placed side-by-side, the transfer will not work.
  - For thick shells such as heavy coats or armor, transferred weights still beat automatic ones because they cannot disagree with the body underneath.
  - Rig the body alone first and attach clothes afterwards; characters assembled from body, hair, eyes, teeth, boots and belt as separate islands are a classic trigger for bone-heat failure.
- **Trade-off:** Transferred weights keep clothing aligned but follow the body's deformation, so loose cloth still needs bones, simulation or shapes.
- **Sources:** [1](https://app.cinevva.com/guides/blender-weight-painting-problems)
- **Linked challenges:** `pairs_with` `ch_autoweight_bone_heat_fails_on_mesh`: ; `pairs_with` `ch_threadfit_cloth_layer_order_and_contact`: 
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.62.

### Old SkeletonIK3D setups need migrating to Godot 4.6 IK modifiers, and behavior differs (`ch_godot_skeletonik3d_migration_to_modifiers`)
- **Symptom:** A project upgraded to Godot 4.6 shows deprecation warnings for SkeletonIK3D, or a migrated IK no longer rotates the hand or foot the way the old node did.
- **Fix:** Replace SkeletonIK3D with the matching 4.6 modifier: TwoBoneIK3D for arms and legs, FABRIK3D/CCDIK3D/SplineIK3D for longer chains. Rebuild tip orientation with a BoneConstraint3D such as CopyTransformModifier3D, and order modifiers in the tree because they run in tree order.
- **Concrete settings & micro-insights:**
  - SkeletonIK3D class docs mark the class deprecated ('This class may be changed or removed in future versions'). It solves with FABRIK and applies results through Skeleton3D bone global pose overrides; an influence at or below 0.01 removes the overrides, and stop() clears overrides on all bones.
  - Godot blog (December 16, 2025): IK was staged across versions: 4.4 added SkeletonModifier3D, LookAtModifier3D and RetargetModifier3D; 4.5 added SpringBoneSimulator3D and BoneConstraint3D; 4.6 added IKModifier3D and its children TwoBoneIK3D, ChainIK3D, SplineIK3D, IterateIK3D, FABRIK3D, CCDIK3D and JacobianIK3D.
  - Same blog: TwoBoneIK3D and SplineIK3D are always deterministic; IterateIK3D is deterministic only by option. Deterministic mode ignores the previous frame, so few iterations may never reach the goal, and it can cause large angular jumps that LimitAngularVelocityModifier3D smooths.
  - PR #110120: the IK modifiers were kept to minimal solvers; extras such as applying the target's rotation to the tip were left to BoneConstraint3D, which in 4.6 can reference Node3D objects, not only bones.
  - PR #110120: a pole (magnet) for iterative chain IK was tried and dropped because it conflicted strongly with joint limitations and was hard to stabilize even with FABRIK; the author suggests TwoBoneIK or SplineIK when direction must be controlled deterministically, or a LookAtModifier before IterateIK to orient the chain root.
  - SkeletonIK3D magnet only works if the bone chain has more than 2 bones; the old node's override_tip_basis copies the target rotation onto the tip bone.
- **Trade-off:** The new modifiers compose cleanly and are deterministic where needed, but projects relying on SkeletonIK3D tip override or magnets need extra nodes.
- **Sources:** [1](https://cdn.jsdelivr.net/gh/godotengine/godot@master/doc/classes/SkeletonIK3D.xml) [2](https://godotengine.org/article/inverse-kinematics-returns-to-godot-4-6/) [3](https://web.archive.org/web/2026/https://github.com/godotengine/godot/pull/110120)
- **Linked challenges:** `pairs_with` `ch_foot_ik_terrain_placement`: ; `pairs_with` `ch_godot_twoboneik3d_pole_setup`: ; `pairs_with` `ch_godot_twoboneik3d_end_bone_rotation`: 
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.7.

### TwoBoneIK3D turns the joint but the knee or elbow does not bend, or bends the wrong way (`ch_godot_twoboneik3d_pole_setup`)
- **Symptom:** The limb rotates toward the target but the middle joint stays straight or flips sideways; in a 4.6 development build the console floods with 'Vectors must not be zero'.
- **Fix:** Give TwoBoneIK3D a pole node separate from the target, placed where the knee or elbow should point, and set the pole direction so it is not colinear with the forward vector. Update to a build that includes the mutable_bone_axis fix if errors spam.
- **Concrete settings & micro-insights:**
  - TwoBoneIK3D class docs: 'This IKModifier3D requires a pole target.' It gives deterministic results by constructing a plane from each joint and pole target and finding the intersection of two circles; twist can be set through the pole direction.
  - Same docs: the pole direction and the forward vector shouldn't be colinear to avoid unintended rotation. If bones lie between the set bones, their rotations are ignored and straight lines between joints act as virtual bones.
  - Godot Forum thread (February 8, 2026, Godot 4.6, spider legs): the joints did not bend; the answer was to set a different pole node, because if target and pole are the same node nothing happens. The asker then reported a separate pole Marker3D still did nothing; that follow-up was not resolved in the visible replies.
  - Issue #113047 (opened November 22, 2025, milestone 4.6, labelled regression): TwoBoneIK3D emitted infinite 'Vectors must not be zero' errors from mutable_bone_axis in a 4.6 development build while the IK itself still worked; it was closed by PR #113055.
  - TwoBoneIK3D docs: the end bone must be a child of the middle bone, and the middle bone a child of the root bone.
- **Trade-off:** A pole gives stable bend direction but needs a placed node per limb; without it the solver cannot infer the intended knee or elbow direction.
- **Sources:** [1](https://cdn.jsdelivr.net/gh/godotengine/godot@master/doc/classes/TwoBoneIK3D.xml) [2](https://forum.godotengine.org/t/i-want-to-know-why-the-joints-dont-work-with-twoboneik3d/132879.json) [3](https://web.archive.org/web/2026/https://github.com/godotengine/godot/issues/113047)
- **Linked challenges:** `pairs_with` `ch_godot_skeletonik3d_migration_to_modifiers`: ; `pairs_with` `ch_foot_ik_terrain_placement`: 
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.68.

### Hand or foot no longer matches the target's rotation after moving from SkeletonIK3D to TwoBoneIK3D (`ch_godot_twoboneik3d_end_bone_rotation`)
- **Symptom:** After migrating, rotating the IK target moves the hand to the target but the hand or foot keeps its animated orientation instead of matching the target.
- **Fix:** Add a CopyTransformModifier3D (BoneConstraint3D) after the IK to copy the target node's rotation onto the end bone, or extend the end bone and use its tail settings where that fits.
- **Concrete settings & micro-insights:**
  - A Godot proposal, seen only as a search excerpt because the thread page was not cached, reports that rotating the target node does not rotate the end bone, unlike the deprecated SkeletonIK3D. This is a reported behavior, consistent with the PR design below, not a confirmed class-doc statement.
  - PR #110120: applying the target's rotation to the tip was omitted on purpose; the intended approach is to let users specify a node in BoneConstraint3D (CopyTransformModifier3D) rather than hard-coding it into the IK.
  - SkeletonIK3D docs: if override_tip_basis is true, the tip bone is rotated like the target (or target_node).
  - TwoBoneIK3D can extend the end bone to have a tail, or treat the end bone as a virtual bone extended from the middle bone.
- **Trade-off:** Separating tip orientation keeps the IK solver small, but migration needs one extra modifier per limb that used tip override.
- **Sources:** [1](https://web.archive.org/web/2026/https://github.com/godotengine/godot/pull/110120) [2](https://cdn.jsdelivr.net/gh/godotengine/godot@master/doc/classes/SkeletonIK3D.xml) [3](https://cdn.jsdelivr.net/gh/godotengine/godot@master/doc/classes/TwoBoneIK3D.xml)
- **Linked challenges:** `pairs_with` `ch_godot_skeletonik3d_migration_to_modifiers`: 
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.72.

### FABRIK3D chains zig-zag near the root, or LookAtModifier3D heads snap when the target passes behind or close (`ch_godot_fabrik_zigzag_and_lookat_limits`)
- **Symptom:** A tail, spine or tentacle folds into a zig-zag when the target comes near its root; a head or eyes snap or spin when the target passes behind the character or very close to the head.
- **Fix:** Use FABRIK3D for simple chains without limitations and keep targets away from the root, or pick a solver with limits. For look-at, set angle limits and damping thresholds, and keep origin_safe_margin so close targets are interpolated instead of whipping.
- **Concrete settings & micro-insights:**
  - FABRIK3D class docs: position-based IK, ideal for simple chains without limitations; the resulting twist around the forward vector is always kept from the previous pose; when the target is close to the root, it tends to produce zig-zag patterns.
  - LookAtModifier3D docs: time-based interpolation is triggered when the target node changes and when an axis flips due to angle limitation; flipping happens when the target is outside the angle limitation and crosses the plane of the forward axis and primary rotation axis.
  - LookAtModifier3D origin_safe_margin default 0.1: if the target passes closer to the origin than this value, time-based interpolation is used even within the angular limitations, to prevent angular velocity from becoming too high.
  - LookAtModifier3D damping thresholds start non-linear (B-spline) damping near the limit so rotation feels more resistant toward the edge, useful for human motion limits.
  - When applying multiple LookAtModifier3Ds, the modifier on the parent bone must be above the one on the child bone in the list; origin_offset helps multiple bones such as eyes always face the same direction.
- **Trade-off:** FABRIK tracks precisely but zig-zags near the root; look-at limits and margins prevent snaps but reduce how far the head follows.
- **Sources:** [1](https://cdn.jsdelivr.net/gh/godotengine/godot@master/doc/classes/FABRIK3D.xml) [2](https://cdn.jsdelivr.net/gh/godotengine/godot@master/doc/classes/LookAtModifier3D.xml)
- **Linked challenges:** `pairs_with` `ch_godot_skeletonik3d_migration_to_modifiers`: 
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.66.

### Procedural run looks natural at a glance but boot soles sink into the floor (`ch_procedural_locomotion_sole_contact_acceptance`)
- **Symptom:** A procedural run cycle looks fine in a loop, but during a sprint-then-reverse the boots sink into the floor.
- **Fix:** Add an acceptance test that sprints, reverses, and records the lowest point of each boot sole relative to the floor on every frame. Check the bottom of the boot, not only the ankle.
- **Concrete settings & micro-insights:**
  - @marginsystems post (December 28, 2026): sprint then reverse; boot soles sank up to 22.6 mm on the left versus 0.18 mm on the right, same characters, same route, 100% procedural animation. These are the author's reported measurements for that comparison, not a universal threshold.
  - Check 1 from the same post: check the bottom of the boot; the ankle can be in the right place while the heel is underground.
  - A reply notes the sprint-then-reverse is a better test than watching the run loop, and that the gap shows the failure is in contact with the floor, not in how natural the motion looks.
  - Related measured repair in the router (Tailfin walk): standing knee offset fell from 45 mm to 2 mm after aiming two-bone IK at the boot-sole contact and removing the ankle-to-sole offset; that is the author's result, not a threshold.
  - Suggested pass rule for a QA script: record max sole penetration in millimetres per foot over the sprint-reverse route and compare against the project's own tolerance; no independent threshold was found in practitioner threads.
- **Trade-off:** Sole-level measurement catches errors ankle checks miss but needs sole markers or mesh bounds per boot.
- **Sources:** [1](https://x.com/marginsystems/status/2137500411548287470)
- **Linked challenges:** `pairs_with` `ref_sole_contact_two_bone_walk`: ; `pairs_with` `ch_foot_ik_terrain_placement`: ; `fails_via` `fm_single_frame_animation_review`: 
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.74.

### Planted foot skates because contact is not locked in world space, or locks and releases at the wrong time (`ch_procedural_foot_lock_contact_detection`)
- **Symptom:** The planted foot slides along the ground during stance, or pops when it locks or unlocks.
- **Fix:** Lock the ground-contact point in world space for the stance, unlock when the animation leaves contact or the foot is pulled too far, and blend lock and unlock with inertialization. Label contacts from toe velocity, with height as a sanity check.
- **Concrete settings & micro-insights:**
  - @marginsystems check 2: lock the point touching the ground in world space so the foot can't skate.
  - Daniel Holden foot-locking recipe: lock when the input says contact and the output is within lockDistance of the input; unlock when the input says no contact or the distance exceeds unlockDistance; transitions use cubic inertialization over a blend time.
  - Automatic contact labels: in most high quality data a velocity threshold between 0.5 m/s and 0.1 m/s is reasonable, with about 0.1 m as a height threshold depending on toe placement; toe height alone is hard to threshold because feet lift little and height moves during contact.
  - Post-process labels with a majority-vote (median) filter; a width of 5 frames at 60 Hz is mentioned. At 30 Hz, run contacts can be only 1 or 2 frames, so 60 Hz data helps; cubic interpolation gives velocities easier to threshold when upsampling from 30 Hz.
  - About 90% of the time in locomotion data the toe part of the foot is in contact; do not lock the heel, because heel-only contact is rarely stable and the heel lifts and pivots.
  - Pulling the hips down to avoid hyper-extension during foot locking creates a 't-rex' crouch; real legs are often close to hyper-extension.
- **Trade-off:** World-space locks remove skating but fight large speed mismatches; unlock distances prevent over-stretching but can release early.
- **Sources:** [1](https://x.com/marginsystems/status/2137500411548287470) [2](https://theorangeduck.com/page/inverse-kinematics-foot-locking)
- **Linked challenges:** `solves` `fm_foot_sliding`: ; `pairs_with` `ch_locomotion_speed_vs_stride`: ; `pairs_with` `ch_procedural_locomotion_sole_contact_acceptance`: 
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.62.

### Feet stay flat through push-off, skid into sharp turns, or twist sideways while planted (`ch_procedural_heel_lift_turn_and_pivot_checks`)
- **Symptom:** The foot stays flat as the body passes over it, the character takes a long last step into a sharp turn and slides, or a planted foot pivots sideways without lifting.
- **Fix:** Check per step: the heel lifts and the foot pivots on the ball before toe-off; the last step before a sharp turn is shorter; the foot lifts before the ankle twists sideways.
- **Concrete settings & micro-insights:**
  - @marginsystems check 3: let the heel lift; pivot on the ball of the foot. Check 4: shorten the last step before a sharp turn. Check 5: lift the foot before the ankle twists sideways.
  - Daniel Holden: having the toe in contact without the heel is very common, including pivoting around the toe contact and lifting and dropping the heel; give the heel freedom to move.
  - Turn-in-place note from the existing locomotion node: if code rotates the capsule uniformly while the performance turns in bursts around planted feet, the mesh skates.
  - Measurable form: during late stance, heel height should rise while the ball or toe stays near its locked position; before a heading change above a chosen angle, the preceding step length should drop; during stance, ankle yaw change should stay small unless the foot is airborne. Exact angle and length thresholds are project choices; none were published with the checklist.
- **Trade-off:** Roll and turn checks make procedural gaits look grounded but need per-foot markers for heel, ball and toe.
- **Sources:** [1](https://x.com/marginsystems/status/2137500411548287470) [2](https://theorangeduck.com/page/inverse-kinematics-foot-locking)
- **Linked challenges:** `pairs_with` `ch_procedural_foot_lock_contact_detection`: ; `pairs_with` `ch_locomotion_speed_vs_stride`: 
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.7.

### Knee straightens for a single frame mid-bend, or acceleration lacks forward lean (`ch_procedural_knee_pop_and_acceleration_pose`)
- **Symptom:** During a bend the knee snaps straight for one frame; starts and accelerations look upright and stiff.
- **Fix:** Log knee bend angle every frame and flag a one-frame straightening between bent frames. On acceleration, check that the chest leans forward and the elbows drive back.
- **Concrete settings & micro-insights:**
  - @marginsystems check 7: track knee bend frame by frame; flag it if the knee straightens for just one frame mid-bend. Check 6: lean the chest forward and drive the elbows back as you accelerate.
  - Existing foot IK node: near-straight legs make the knee bend plane unstable; the Kickback addon blends toward the character forward axis continuously so the knee cannot flip between frames.
  - Dead blending notes that offset-based inertial blending can show knee pops, which a cross-fade between extrapolated and destination poses helps avoid.
  - Router reference '3D Dope Sheet Motion Review': plot joint paths and joint angles over time so an agent can spot glitches; the all-frames strip review exposed foot sliding that single frames missed.
- **Trade-off:** Frame-by-frame angle checks catch pops stills miss but need joint-angle logging in the test harness.
- **Sources:** [1](https://x.com/marginsystems/status/2137500411548287470) [2](https://theorangeduck.com/page/dead-blending)
- **Linked challenges:** `fails_via` `fm_single_frame_animation_review`: ; `pairs_with` `ref_3d_dope_sheet_review`: ; `pairs_with` `ch_foot_ik_terrain_placement`: 
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Character keeps running in place when blocked by a wall (`ch_locomotion_animation_driven_by_input_not_motion`)
- **Symptom:** The character runs into a wall and keeps running in place while the input is held.
- **Fix:** Choose idle, walk and run and set play rate from the character's actual velocity after collision resolution, not from the input vector.
- **Concrete settings & micro-insights:**
  - @marginsystems reply (December 28, 2026): run into a wall; if your character keeps running in place, drive the animation from actual movement instead of keyboard input.
  - Use horizontal speed after the move step, so sliding along a wall still animates at the sliding speed while a full stop returns to idle.
  - Pairs with speed-versus-stride matching: once animation follows actual speed, the stride must still match that speed to avoid skating.
- **Trade-off:** Velocity-driven animation handles walls and knockback correctly but needs smoothing so brief collisions do not flicker between states.
- **Sources:** [1](https://x.com/marginsystems/status/2137586306452754667)
- **Linked challenges:** `pairs_with` `ch_locomotion_speed_vs_stride`: ; `solves` `fm_foot_sliding`: 
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.58.

### Layered garments clip through the body or through each other (`ch_threadfit_cloth_layer_order_and_contact`)
- **Symptom:** A skirt passes through trousers, a top intersects a skirt, or cloth sinks into the body on some frames.
- **Fix:** Assign garments to an explicit layer order and resolve contact in that order. Validate with a deliberate intersecting positive control and a separated negative control, and inspect clipping per layer and worst frames.
- **Concrete settings & micro-insights:**
  - CONTACT.md layer order: body/shoes, then fitted mid layer, then skirt/trousers, then overlapping top, then outer, then ribbons; reverse the order where a shirt is tucked into a skirt.
  - The reference distance field has no inside/outside sign, so it cannot by itself say whether cloth is inside the body.
  - Final display correction example values in CONTACT.md: gap 0.002, search 0.025, slope 0.085 (metres, given the library's metre units).
  - Discrete-frame intersection statistics are not signed distance and not continuous collision detection.
  - Keep a deliberate intersecting positive control and a separated negative control when checking contact.
  - AGENTS.md: report clipping by layer and worst frames; a passing sample does not verify a different character.
  - Author post on X (December 22, 2026) claims more precise cloth-body collisions; treat as an author claim.
- **Trade-off:** Layered contact reduces clipping but depends on a correct layer order per outfit.
- **Sources:** [1](https://raw.githubusercontent.com/ycwdjb599-hub/ThreadFit/HEAD/ThreadFit/docs/CONTACT.md) [2](https://raw.githubusercontent.com/ycwdjb599-hub/ThreadFit/HEAD/ThreadFit/AGENTS.md) [3](https://x.com/dycwjb5992363/status/2135279589052084452)
- **Linked challenges:** `pairs_with` `ch_spring_secondary_motion`: ; `pairs_with` `ch_threadfit_license_split_code_and_samples`: 
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.72.

### Cloth jitters or explodes when stepped from a variable frame update, or jumps after a teleport (`ch_threadfit_unity_fixed_step_and_teleport`)
- **Symptom:** Cloth behaves differently at different frame rates, or snaps violently when the character teleports or the animation jumps.
- **Fix:** Step the cloth at a fixed 1/60 s rather than unconditionally each variable Update. Do not call Teleport on continuous stops. Call discontinuity() on teleport and reset() on a pose jump.
- **Concrete settings & micro-insights:**
  - UNITY.md: tested on Windows x64 AVX2 with Unity 6000.3.21f1; thin C# wrapper; Unity metres, Y up; the wrapper swaps Y/Z.
  - UNITY.md: fixed step 1/60 s; do not step unconditionally in a variable Update.
  - UNITY.md: continuous stops must not call Teleport.
  - UNITY.md: two independently stepped garments do not collide with each other automatically; default is single-instance serial.
  - PORT.md: native units metres, seconds, right-handed Z up; pin 0 fixed, 1 free; up to 64 body capsules; up to 4 wind streams, each at most 18 m/s; inertia defaults 0.45 and 0.40; fixed 1/60 s.
  - PORT.md: point checks cannot exclude triangle-triangle or between-frame penetration.
- **Trade-off:** Fixed stepping is stable but needs an accumulator; explicit discontinuity calls avoid explosions but must be wired to game events.
- **Sources:** [1](https://raw.githubusercontent.com/ycwdjb599-hub/ThreadFit/HEAD/ThreadFit/docs/UNITY.md) [2](https://raw.githubusercontent.com/ycwdjb599-hub/ThreadFit/HEAD/ThreadFit/docs/PORT.md)
- **Linked challenges:** `pairs_with` `ch_threadfit_cloth_layer_order_and_contact`: 
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.64.

### Cloth keeps solving while still, and performance claims are hard to compare (`ch_threadfit_local_sleep_and_cost_reporting`)
- **Symptom:** Cloth simulation costs time even when the garment is at rest, or a reported millisecond figure is mistaken for a frame-rate budget.
- **Fix:** Enable local sleep for garments that come to rest, and report cost as median, P95, P99 and peaks of the solve, separate from GPU and character animation.
- **Concrete settings & micro-insights:**
  - LOCAL_SLEEP.en.md: Cloth.local_sleep(8); quiet_steps from 2 to 36000 enables, 0 disables; snapshots are 36 bytes per control point.
  - Rest requires zero measured speed and byte-identical displacement history plus stable inputs; a three-tick guard applies; do not freeze free corners by speed thresholds alone.
  - GPU stretch ignores rest edges shorter than 0.024 mm; default 5 passes; the first pass is dense, then one-ring neighbours.
  - PERFORMANCE.md: report median, P95, P99 and peaks; do not treat inverse milliseconds as game FPS. One example reduced 423 physics points to 147 while keeping the display meshes.
  - The benchmark excludes GPU, character animation and game frame rate.
  - Author post on X claims median per step in Unity of 0.31 ms CPU and 2.36 ms GPU for an outfit of 90,000 render vertices; these are author claims, not reproduced here.
- **Trade-off:** Sleep saves cost on still cloth but must not freeze moving free corners.
- **Sources:** [1](https://raw.githubusercontent.com/ycwdjb599-hub/ThreadFit/HEAD/ThreadFit/docs/LOCAL_SLEEP.en.md) [2](https://raw.githubusercontent.com/ycwdjb599-hub/ThreadFit/HEAD/ThreadFit/docs/PERFORMANCE.md) [3](https://x.com/dycwjb5992363/status/2135279589052084452)
- **Linked challenges:** `pairs_with` `ch_skeletal_lod_animation_budget`: 
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### ThreadFit code is MIT but bundled sample garments are not redistributable (`ch_threadfit_license_split_code_and_samples`)
- **Symptom:** A project ships ThreadFit sample outfits because the repository is labelled MIT.
- **Fix:** Use the MIT code. Do not redistribute or commercially use the AC03 sample assets without separate permission; offer the AC03 sample assets with informed choice (playbooks/informed-license-choice.md), letting the creator ask for separate permission, use them only within their terms, or replace them with assets they have rights to.
- **Concrete settings & micro-insights:**
  - LICENSE: MIT, Copyright (c) 2026 ThreadFit contributors.
  - SAMPLE.md: AC03 garments, textures, body, motion, collision data and renderings are separate sample assets for local study or the rights holder's public demo; redistribution, commercial use and sublicensing need separate permission.
  - A reply on X described a local copy of 0.4.0-rc.6 with Godot 4 and Unreal components and a Linux native build, MIT notice kept, AC03 sample assets left out, and asked whether to push a fork. No public fork was found; treat Godot and Unreal support as not publicly available.
  - Native build notes are Windows x64 focused (Visual Studio 2022, Python 3.12).
- **Trade-off:** The solver is commercially usable, but sample content and non-Windows integrations are limited.
- **Sources:** [1](https://raw.githubusercontent.com/ycwdjb599-hub/ThreadFit/HEAD/LICENSE) [2](https://raw.githubusercontent.com/ycwdjb599-hub/ThreadFit/HEAD/examples/ac03/sample/SAMPLE.md)
- **Linked challenges:** `pairs_with` `ch_asset_license_cc_gpl_traps`: 
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### Loose flowing cloth behaves well, but tight clothing compression is not demonstrated (`ch_threadfit_loose_vs_tight_clothing`)
- **Symptom:** A tight shirt or leggings needs compression and stretch behaviour, or a loose sleeve passes through the arm during a fast bend.
- **Fix:** Evaluate ThreadFit on the actual garment type. For tight clothing, do not assume compression is handled; test fast bends for sleeve penetration.
- **Concrete settings & micro-insights:**
  - Author reply on X: they mostly work with loose flowing garments and have done little on compression of tight clothing; another developer's tight-clothing compression research was described as unpublished.
  - Reply question: whether loose sleeves stay outside the arm on a fast elbow bend without extra simulation steps. No author answer was found in the captured replies.
  - PORT.md: point checks cannot exclude triangle-triangle or between-frame penetration, which matters for fast bends.
- **Trade-off:** Loose garments are the demonstrated case; tight clothing and fast sleeve bends remain open checks.
- **Sources:** [1](https://x.com/dycwjb5992363/status/2135279589052084452) [2](https://raw.githubusercontent.com/ycwdjb599-hub/ThreadFit/HEAD/ThreadFit/docs/PORT.md)
- **Linked challenges:** `pairs_with` `ch_threadfit_cloth_layer_order_and_contact`: 
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.62.

### Crossfades look floaty or pop, and inertialization drifts away from the destination (`ch_crossfade_vs_inertialization_transition`)
- **Symptom:** Switching animations pops, feels floaty, or the blended pose drifts from the target animation.
- **Fix:** Choose crossfade when both poses must be evaluated and the result should stay between them; choose inertialization for cheap transitions that decay the recorded offset. Tune blend time or half-life.
- **Concrete settings & micro-insights:**
  - Daniel Holden, inertialization transition cost (June 2, 2022): transition cost can be measured as the displacement of the inertialized transition; a half-life example of 0.15 is used; the feature combines position and velocity terms.
  - Daniel Holden, dead blending (February 25, 2023): offset inertialization needs the source and destination evaluated with velocities on the transition frame.
  - Existing node on root motion crossfade drift covers root displacement during blends.
- **Trade-off:** Crossfades cost two evaluations; inertialization is cheaper after the transition but follows only the destination.
- **Sources:** [1](https://theorangeduck.com/page/inertialization-transition-cost) [2](https://theorangeduck.com/page/dead-blending)
- **Linked challenges:** `pairs_with` `ch_root_motion_crossfade_drift`: ; `pairs_with` `ch_dead_blending_transition`: 
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.55.

### Inertialized transitions pop on knees or need velocities from both animations (`ch_dead_blending_transition`)
- **Symptom:** A transition shows knee pops, or inertialization needs source and destination velocities that are not available.
- **Fix:** Extrapolate the source pose and velocity, then crossfade into the destination. Keep the extrapolation short or use a learned extrapolator if linear extrapolation jitters.
- **Concrete settings & micro-insights:**
  - Dead blending needs the current pose and velocity; offset inertialization needs source and destination evaluated with velocities on the transition frame.
  - A blend can switch shortest-rotation sides (for example +175 degrees to -175 degrees), causing pops; slerp_via keeps the blend direction.
  - The crossfade result stays between the extrapolated source and the destination, which helps knee pops and floaty motion, but damps destination detail and can slide feet.
  - Linear extrapolation over 0.2 s can jitter; the neural extrapolation is reported at about 30 microseconds per frame with a network of about 300 KB.
- **Trade-off:** Dead blending avoids some inertialization pops but can damp detail and slide feet.
- **Sources:** [1](https://theorangeduck.com/page/dead-blending)
- **Linked challenges:** `pairs_with` `ch_crossfade_vs_inertialization_transition`: 
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.7.

### An interrupted Unity transition blends from a frozen pose or cannot be interrupted (`ch_unity_transition_interruption_static_pose`)
- **Symptom:** Changing state mid-transition either does nothing, or the character blends from a frozen snapshot and looks stiff.
- **Fix:** Set Interruption Source deliberately. Expect an interrupted blend to start from a recorded static pose. Check whether Fixed Duration is on: checked means seconds, unchecked means a fraction of the source normalized time.
- **Concrete settings & micro-insights:**
  - Unity manual: Fixed Duration checked means the transition duration is in seconds; unchecked means a fraction of the source normalized time. Interruption Source is None by default.
  - Unity blog (July 13, 2016): transitions cannot be interrupted by default; on interruption the system records the pose and blends from that static pose to the new destination, for performance.
  - Ordered Interruption is checked by default, so only higher-priority transitions on the current state interrupt.
- **Trade-off:** Static-pose interruption is cheap but can look stiff compared with blending from a moving pose.
- **Sources:** [1](https://docs.unity3d.com/6000.2/Documentation/Manual/class-Transition.html) [2](https://unity.com/blog/engine-platform/state-machine-transition-interruptions)
- **Linked challenges:** `pairs_with` `ch_crossfade_vs_inertialization_transition`: 
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### Godot state changes immediately at crossfade start, or travel() teleports when no path exists (`ch_godot_transition_state_and_travel_teleport`)
- **Symptom:** Game logic reads the new state before the blend finishes, or a state change pops because no transition path connects the states.
- **Fix:** Do not treat the reported current state as blend completion. Ensure state machine transitions connect the states you travel between, and choose Immediate, Sync or At End deliberately.
- **Concrete settings & micro-insights:**
  - AnimationNodeTransition: current_state and current_index change immediately when the crossfade begins; xfade_time is in seconds; an xfade curve is optional.
  - AnimationNodeStateMachineTransition switch modes: Immediate, Sync (seek the new state to the old playback position), At End. xfade_time is in seconds.
  - Advance Condition only checks true, not false; Advance Expression was added in Godot 4.
  - If travel() finds no path, the graph teleports to the destination state, which causes a pop.
- **Trade-off:** Immediate state reporting is convenient for logic but misleading during blends; teleporting avoids getting stuck but pops.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/AnimationNodeTransition.xml) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/AnimationNodeStateMachineTransition.xml) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/animation/animation_tree.rst)
- **Linked challenges:** `pairs_with` `ch_crossfade_vs_inertialization_transition`: 
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.64.

### Runtime animation data is large, or seeking far in a compressed clip is slow (`ch_ozz_runtime_compression_and_seek`)
- **Symptom:** Animation memory is high, or jumping to a distant time in a clip costs a long decode.
- **Fix:** Use ozz's compressed runtime format and I-frames. Seek from an I-frame when the time delta is larger than half the I-frame interval.
- **Concrete settings & micro-insights:**
  - Runtime is structure-of-arrays and read-only. Translations and scales are 3 half floats; rotations are quantized to 3x16-bit, restoring the largest component, premultiplied by sqrt(2), extending the range by over 41%.
  - Keys are sorted by time then track.
  - I-frames since version 0.15, default interval 10 s; seek to an I-frame if the delta time is bigger than half the interval.
  - TrackTriggeringJob detects threshold crossings between samples for frame-rate independent events.
  - Optimizer defaults: tolerance 1e-3 (1 mm), distance 1e-1 (10 cm); hierarchical error; per-joint overrides; defaults favour quality over memory.
  - LICENSE.md: MIT, Copyright (c) 2020 Guillaume Blanc. Runtime depends only on C++17 and the standard library; tested on WebAssembly, Linux, macOS, Windows, x86/x64/ARM.
  - Features include two-bone IK, aim IK, root motion tracks, retargeting, hierarchical keyframe optimization, and skinning that removes linear blend collapsing artifacts.
- **Trade-off:** Compression and I-frames save memory and seek time but add quantization error controlled by optimizer tolerances.
- **Sources:** [1](https://raw.githubusercontent.com/guillaumeblanc/ozz-animation/HEAD/LICENSE.md) [2](https://guillaumeblanc.github.io/ozz-animation/documentation/animation_runtime/)
- **Linked challenges:** `pairs_with` `ch_animation_compression_foot_slide`: 
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.68.

### A layered animation jerks when blended rotations oppose the base (`ch_ozz_partial_blend_inverse_mask`)
- **Symptom:** An upper-body wave layered on a walk jerks, and raising the layered weight does not fix it when rotations are opposite.
- **Fix:** Apply an automatic inverse mask on unmasked base layers, with weight = min(weight, 1 - partialWeight), or ramp the layered weight in over time.
- **Concrete settings & micro-insights:**
  - BlendingJob: negative weights are treated as 0; weights are normalized; threshold default 0.1 falls back to the rest pose when accumulated weight is below the threshold. Partial blending uses optional joint_weights; unspecified joint weights are 1.
  - Partial blend sample: upper and lower body masks; the lower coefficient is 1 minus the upper when automatic.
  - Issue #119: a layered wave on a walk jerks when shortest-path NLerp flips because blended rotations oppose; giving the layered animation weight of 10 or more drowns the base only if the rotations are not opposite. Suggested fix: automatic inverse mask on unmasked base layers, weight = min(weight, 1 - partialWeight); ezEngine ramped the layered weight over, for example, 300 ms.
  - Blend sample: synchronize walk, jog and run durations by playback speed so footsteps stay synced.
- **Trade-off:** Inverse masks keep layered motion stable but reduce the base contribution on masked joints.
- **Sources:** [1](https://raw.githubusercontent.com/guillaumeblanc/ozz-animation/master/include/ozz/animation/runtime/blending_job.h) [2](https://gitmemories.com/guillaumeblanc/ozz-animation/issues/119)
- **Linked challenges:** `pairs_with` `ch_blend_tree_phase_sync`: 
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### Additive animation collapses the skeleton or differs from Unity (`ch_ozz_additive_operand_order`)
- **Symptom:** An additive clip played on the rest pose does not reproduce the source animation, or the skeleton collapses.
- **Fix:** Use the fixed additive operand order. Test by playing only the additive animation on the rest pose and comparing with the non-additive animation.
- **Concrete settings & micro-insights:**
  - Issue #152: additive rotation operand order was swapped versus Unity; the issue notes the additive animation builder already used the right operand order, so only the blending job was swapped.
  - Test: playing only an additive animation on the rest pose should match the non-additive animation; without the fix the skeleton collapses.
- **Trade-off:** Matching Unity's operand order helps ported content but changes results for content authored against the old order.
- **Sources:** [1](https://gitmemories.com/guillaumeblanc/ozz-animation/issues/152)
- **Linked challenges:** `pairs_with` `ch_ozz_partial_blend_inverse_mask`: 
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.66.

### Wave 5 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Godot 4.6 deprecates SkeletonIK3D. TwoBoneIK3D requires a pole target; if the pole and target are the same node, the joint does not bend. Tip rotation is applied with CopyTransformModifier3D rather than inside the IK.
- Procedural run QA: measure the bottom of the boot. One sprint-then-reverse comparison reported sole sink up to 22.6 mm on the left versus 0.18 mm on the right.
- Foot locking: about 90% of locomotion contact is the toe area, so lock the toe contact, not the heel. Contact velocity thresholds between 0.5 m/s and 0.1 m/s, with a height check around 0.1 m.
- Drive locomotion animation from actual movement speed, not keyboard input, or a blocked character runs in place.
- Unity transitions cannot be interrupted by default. On interruption the system blends from a recorded static pose to the new destination.
- Godot AnimationNodeTransition changes current_state as soon as the crossfade begins. If travel() finds no path, the state machine teleports to the destination.
- ThreadFit code is MIT, but AC03 sample garments and motion data need separate permission to redistribute or use commercially. Step cloth at a fixed 1/60 s.
- ozz additive check: playing only an additive animation on the rest pose should match the non-additive animation; with the swapped operand order the skeleton mostly collapses.

### Wave 7 challenge nodes (12)

Merged from the Wave 7 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Animated character vanishes at some camera angles because its bounds no longer contain the deformed mesh (`fm_skinned_mesh_disappears_stale_bounds`)
- **Symptom:** The character flickers away or disappears when it ragdolls or plays certain animations, then comes back.
- **Failure class:** rendering_animation
- **Root cause:** Visibility culling trusts a bounding volume computed ahead of time; if runtime deformation leaves that volume, the object is culled while still visible.
- **Fix:** Enlarge the Skinned Mesh Renderer's bounds to the maximum possible deformed volume, or enable Update When Offscreen so bounds are recalculated every frame.
- **Signals:** character disappears; skinned mesh culled
- **Versions:** Unity 6 (7000.0) documentation.
  - Variant (web): In three.js, a mesh whose geometry bounds are stale after moving or deforming can be culled wrongly; recompute bounds or set frustumCulled = false for that object.
  - Variant (unity): Enlarge the Skinned Mesh Renderer bounds to the maximum the mesh can reach, or enable Update When Offscreen when the bounds cannot be predicted, such as ragdolls.
- **Self-check (runtime):** Play each animation, trigger ragdolls and scripted bone moves while orbiting the camera, and record whether each SkinnedMeshRenderer.isVisible toggles while the renderer is inside the camera frustum. Pass when: Every skinned character stays visible whenever its deformed mesh is inside the camera view.
- **Concrete settings & micro-insights:**
  - Unity troubleshooting docs: Unity uses mesh bounds to decide whether to render; for skinned meshes it accounts for all animations present at import when computing the maximum bounding volume.
  - Situations after import that can exceed those bounds: additive animations, changing bone positions from script at runtime, vertex shaders that change vertex positions, and ragdolls.
  - Fix options: modify the bounds to match the maximum potential bounding volume (better for performance), or enable Update When Offscreen (use when the volume cannot be predicted, such as ragdolls).
  - Unity recommends adjusting bounds when possible because it is better for performance than updating bounds every frame.
- **Trade-off:** Update When Offscreen costs CPU every frame; fixed larger bounds are cheaper but must cover every pose.
- **Sources:** [1](https://docs.unity3d.com/7000.0/Documentation/Manual/troubleshooting-skinned-mesh-renderer-visibility.html)
- **Linked challenges:** `pairs_with` `ch_skeletal_lod_animation_budget`: Skinned mesh visibility and LOD.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.64.

### Godot animation plays on the first copy of a scene but not on later copies, or tracks turn invalid after renaming or moving nodes (`fm_animation_track_path_breaks_when_root_or_names_change`)
- **Symptom:** The first enemy plays its animation, but the second one just stands still.
- **Failure class:** rendering_animation
- **Root cause:** Animation tracks address targets by path from a chosen root. Anything that changes those names or the root, including automatic renaming of duplicate instances, breaks the binding without stopping playback.
- **Fix:** Set the AnimationPlayer root node to the scene root it animates and make track paths relative to it, removing parent names. Keep imported skeleton and node names stable, or use a BoneMap with a fixed skeleton name so shared libraries resolve.
- **Signals:** couldn't find; AnimationPlayer root node; Control@
- **Versions:** Reported on Godot 4.4.
- **Self-check (runtime):** Instantiate two or more copies of every animated scene at the same time, play each animation, and check that every track path resolves from the AnimationPlayer root (Godot reports tracks whose node cannot be found) and that animated properties change on every copy. Pass when: Every track resolves on every instance, and animated properties change on the second and later copies as they do on the first.
- **Concrete settings & micro-insights:**
  - Godot forum (4.4): the first instance played, the second was renamed from 'Control' to 'Control@88' and the AnimationPlayer could not find the paths; the tracks used absolute paths.
  - Accepted fix: the AnimationPlayer Root Node had an unexpected '../..' value; setting the parent as root and removing the parent node name from each track path fixed playback with many instances.
  - Godot animation docs: each track stores a path to the node and property it animates, and a track path can be edited.
  - Bugnet guide (lead): tracks turn red and nothing moves after renaming or moving nodes, changing the root node, or playing a library on a model whose skeleton has a different name or path.
- **Trade-off:** Relative paths make scenes reusable, but moving the AnimationPlayer later still requires updating the root.
- **Sources:** [1](https://forum.godotengine.org/t/my-animationplayer-cant-find-the-animations-if-multiple-instances-of-a-scene-are-added-to-the-tree/106570.json) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/animation/introduction.rst) [3](https://bugnet.io/blog/fix-godot-animation-library-import-loses-track-paths)
- **Linked challenges:** `same_root_cause` `ch_retargeted_library_missing_bone_tracks`: Shared libraries also depend on matching track targets.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.68.

### Loaded character stands still, or a copied character does not animate, because the animation is bound to the wrong root object (`fm_animation_clip_bound_to_wrong_root_or_clone`)
- **Symptom:** The character loads but never moves, or copies of the character stay frozen or collapse.
- **Failure class:** rendering_animation
- **Root cause:** An animation clip addresses its targets relative to the root it is played on; if that root or a clone does not contain the same named hierarchy and bone links, the tracks drive nothing and no error is raised.
- **Fix:** Bind the mixer to the root that contains every animated node, usually the loaded glTF scene, and clone rigged models with SkeletonUtils.clone so bones and skinned meshes stay connected.
- **Signals:** animation doesn't start; no error logs
- **Versions:** Current three.js releases.
- **Self-check (runtime):** For each animated model and each spawned copy, play a clip, step the mixer, and compare bone or node transforms before and after; fail if nothing moves. Pass when: Every animated model and every clone changes pose while its clip plays.
- **Concrete settings & micro-insights:**
  - three.js forum: model loaded and clips found but the animation never started and there were no errors; the accepted fix was to play animations with the correct root object, the entire glTF scene rather than the skinned mesh itself.
  - three.js forum on cloning: use SkeletonUtils.clone when cloning any object or group containing a SkinnedMesh to maintain relationships between the skinned mesh and the bones.
  - three.js manual: an AnimationClip is composed of tracks, and playback is controlled by the AnimationMixer through AnimationActions.
- **Trade-off:** SkeletonUtils.clone copies skeletons correctly but costs more than a plain clone.
- **Sources:** [1](https://discourse.threejs.org/t/mixer-update-doest-not-start-update-animation/9327.json) [2](https://discourse.threejs.org/t/cloning-skinned-mesh-results-in-problems/86820.json) [3](https://threejs.org/manual/pages/animation-system.html)
- **Linked challenges:** `same_root_cause` `fm_animation_track_path_breaks_when_root_or_names_change`: Both are animation bindings that fail silently when the target hierarchy does not match.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.66.

### An action animation never shows because movement or idle logic plays another animation right after it (`fm_animation_overwritten_by_state_logic_same_frame`)
- **Symptom:** I press the button and the character keeps playing idle instead of the hit animation.
- **Failure class:** rendering_animation
- **Root cause:** When several pieces of code can choose the animation each frame, the last writer wins; a one-shot started earlier is replaced before it is ever displayed.
- **Fix:** Give one-shot animations priority: put them in the same state decision, or block other animation changes while the one-shot plays (check is_playing for a non-looping clip, or use a timer), then return to locomotion.
- **Signals:** animation plays for only one frame; idle animation plays
- **Versions:** Reported on Godot 4.5.1; the pattern applies to any engine with per-frame animation selection.
- **Self-check (runtime):** Trigger each one-shot action while idle and while moving, and record the current animation name each frame for the clip's duration. Pass when: Each one-shot animation stays current for most of its length instead of being replaced within one or two frames.
- **Concrete settings & micro-insights:**
  - Godot forum (4.5.1): the hit animation never showed because an if-elif-else chain at the end always played attack, idle or walking and immediately overwrote it.
  - Accepted fix: integrate the hit animation into the same conditional chain, and for damage-triggered animations add logic that prevents other animations for a time, such as checking whether the hit animation is still playing or using a timer.
- **Trade-off:** Locking animation during one-shots looks correct but delays reactions if the lock is too long.
- **Sources:** [1](https://forum.godotengine.org/t/animation-not-playing-while-others-can/128746.json)
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.6.

### Retargeted animation leaves the character in a T-pose or with arms pulled in because the source and target rest poses differ (`fm_retarget_rest_pose_family_mismatch`)
- **Symptom:** After adding new animations, the character stands in a T-pose or holds its arms strangely.
- **Failure class:** rendering_animation
- **Root cause:** Retargeting transfers motion relative to each rig's rest pose; if the source and target rest poses are different pose families, the difference is baked into every frame.
- **Fix:** Check the rest pose of both the model and the animation source in the Advanced Import window or in Blender. Use sources with a T-pose rest, enable Fix Silhouette on both the target model and the animation file when poses differ, or re-export the model in the pose the animations expect.
- **Signals:** reference pose is replaced with T-pose; arms too closed
- **Versions:** Godot 4 retargeting; reported on 4.4 and 4.7 dev.
- **Self-check (runtime):** Import the model and animation sources, record each rest pose (T-pose or A-pose) from the skeleton, play the idle clip, and compare upper-arm directions against the source clip. Pass when: The retargeted idle matches the source idle pose, with arm angles within a small tolerance and no T-pose fallback.
- **Concrete settings & micro-insights:**
  - Godot forum (4.7 dev): after retargeting, the idle or reference pose was replaced with a T-pose.
  - Accepted explanation: one animation pack is based on the first frame pose (possibly A-pose) while another is based on T-pose; SkeletonProfileHumanoid requires T-pose, and show_rest_only cannot distinguish A from T rest poses.
  - Follow-up: enabling Fix Silhouette in both the target model and the animation file advanced import approximates the solution.
  - Godot retargeting docs: Overwrite Axis unifies Bone Rests to the reference pose and is the most important option for sharing animations in Godot 4; Fix Silhouette tries to match the reference silhouette such as T-pose and should be enabled for A-pose models.
  - Godot forum (4.4): retargeted arms became too closed because the model's static pose did not match the animation skeleton's pose, for example T-pose animations on an A-pose model.
- **Trade-off:** Fix Silhouette helps A-pose sources but can give poor foot results depending on heel height, and Overwrite Axis can damage models whose original bone rest matters.
- **Sources:** [1](https://forum.godotengine.org/t/after-animation-retargeting-idle-pose-reference-pose-is-replaced-with-t-pose/137340.json) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/assets_pipeline/retargeting_3d_skeletons.rst) [3](https://forum.godotengine.org/t/animation-retargetting-problem/104679.json)
- **Linked challenges:** `same_root_cause` `ch_retarget_rest_pose_silhouette`: Existing node covers rest pose and facing diagnosis; this adds the A-pose versus T-pose source family and Fix Silhouette on both files.; `fix_conflicts_with` `ch_retarget_rest_pose_silhouette`: The older node enables Fix Silhouette on the mocap source only; this node enables it on both files for A-pose or first-frame rest poses. Choose by which rest pose is wrong and check the animated pose.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.55.

### Roblox animation does not play or is not seen by others because the Animator is missing, not in Workspace, or was created on the client (`fm_roblox_animation_load_or_replication_context`)
- **Symptom:** The character does not animate, or I see the animation but other players do not.
- **Failure class:** rendering_animation
- **Root cause:** Animation playback depends on a playback object that exists in the right place and on the right side of the network; if it is missing, outside the world, or created locally, loading fails or the result never reaches other players.
- **Fix:** Make sure the rig has a Humanoid with an Animator, or an AnimationController with an Animator, created on the server and placed in Workspace before loading. Load player-character animations on that player's client; load animations for NPCs and other rigs on the server. Reuse tracks with GetTrackByAnimationId instead of calling LoadAnimation repeatedly.
- **Signals:** AnimationClipProvider; LoadAnimation
- **Versions:** Current Roblox Animator reference.
- **Self-check (runtime):** In a two-client playtest, for every rig check that an Animator exists under a Humanoid or AnimationController, is a descendant of Workspace, and was created by the server; play each animation and compare the playing tracks on server and both clients. Pass when: Every rig has a server-created Animator in Workspace, and animations that should be visible to others appear in GetPlayingAnimationTracks on all clients.
- **Concrete settings & micro-insights:**
  - Roblox Animator reference: the Animator must be in Workspace before LoadAnimation, or it cannot retrieve the AnimationClipProvider service and throws an error.
  - LoadAnimation always creates a new AnimationTrack, which may impact performance if overused; use GetTrackByAnimationId to look up an existing track.
  - For a player's character, animations started on that player's client replicate to the server and other clients; if the Animator is not under a player character, animations must be loaded and started on the server to replicate.
  - The Animator must be initially created on the server and replicated to clients for animation replication to work at all; tracks loaded on a locally created Animator do not replicate.
  - Roblox animation docs: rigs without a Humanoid need an AnimationController with a child Animator.
- **Trade-off:** Client-played character animations respond instantly but must follow the ownership rules; server-played animations replicate reliably but can lag for the local player.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Animator.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/animation/using.md)
- **Linked challenges:** `pairs_with` `fm_roblox_procedural_pose_ignored_on_animationconstraint_rigs`: Roblox animation setup and procedural pose rules.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### Bevy glTF animation does not start or switches wrongly because the player is set up before the scene is ready or bypasses transitions (`fm_bevy_animation_player_binding_and_transition_control`)
- **Symptom:** The character model appears but stays in its rest pose, or animation changes do not blend.
- **Failure class:** rendering_animation
- **Root cause:** An animation player created by asset loading is not available until the scene is spawned, and a transition controller assumes it is the only code that starts clips.
- **Fix:** Wait for the scene instance to be ready (observe the ready event), find the AnimationPlayer that glTF loading added, insert the animation graph handle, and start and switch clips through AnimationTransitions.
- **Signals:** no AnimationPlayer; animation not playing
- **Versions:** Bevy main branch example using BlendGraph and WorldInstanceReady.
- **Self-check (runtime):** Spawn the animated glTF, wait for readiness, and check that an AnimationPlayer exists and has a playing animation after the start call; switch clips and confirm the new clip becomes active. Pass when: The player exists after scene readiness, a clip is playing, and clip switches take effect.
- **Concrete settings & micro-insights:**
  - Bevy example source: an AnimationPlayer is automatically added to the scene when loading the glTF file, so it already exists when the scene-ready event fires.
  - The example starts playback through AnimationTransitions and notes that AnimationTransitions wants to manage all the animations and will get confused if animations are started directly via the AnimationPlayer.
  - The graph is built from clips and stored in a resource until the scene loads, then inserted as the graph handle on the player entity.
- **Trade-off:** Transitions add a component but give consistent crossfades.
- **Sources:** [1](https://raw.githubusercontent.com/bevyengine/bevy/main/examples/animation/animated_mesh_control.rs) [2](https://bevyengine.org/examples/animation/animated-mesh/)
- **Linked challenges:** `same_root_cause` `fm_animation_clip_bound_to_wrong_root_or_clone`: Playback depends on binding to the player on the correct loaded hierarchy.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Imported character shows bones moving but the mesh stays still (`fm_imported_rig_bones_move_mesh_static`)
- **Symptom:** The skeleton moves, but the character's body stays frozen.
- **Failure class:** rendering_animation
- **Root cause:** Skinning binds vertices to the skeleton's rest state; exporting while the rig is posed, or without a working skin binding, leaves the mesh detached from bone motion.
- **Fix:** In Blender, set the armature to Rest Position before export, confirm the mesh is parented to the armature with an Armature modifier, and re-export; then check the skin in the engine.
- **Signals:** only bones are moving
- **Versions:** Reported on Godot 4.6.
- **Self-check (runtime):** Play each imported animation and compare the change in bone poses with the change in skinned mesh vertex positions or the mesh bounds. Pass when: When bones move, the skinned mesh deforms with them.
- **Concrete settings & micro-insights:**
  - Godot forum (4.6 mono): in the imported scene only the bones moved when the animation played.
  - Accepted answer: if exported from Blender, check whether the skeleton is in rest position rather than pose position; the mesh was assumed to be parented to the skeleton.
  - Reporter confirmed it was a Blender-side issue.
- **Trade-off:** Rest-position export is simple but requires remembering the armature state before every export.
- **Sources:** [1](https://forum.godotengine.org/t/only-bones-are-moving-when-playing-animation/139977.json)
- **Linked challenges:** `pairs_with` `fm_blender_fbx_leaf_bones_bone_axes_root`: Other Blender export settings that break rigs.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.64.

### Character face or body deforms wrongly after sculpting because vertices were added or removed, or edge flow around eyes and mouth was changed (`fm_template_sculpt_changes_vertex_count_breaks_skinning`)
- **Symptom:** After reshaping the character, blinking, talking or bending looks broken.
- **Failure class:** rendering_animation
- **Root cause:** Skin weights and shape data are stored per vertex, so changing vertex count or identity invalidates them, and large moves that distort deformation loops break how the surface folds.
- **Fix:** When modifying a rigged template, sculpt by moving existing vertices only, keep changes proportional, start from a template close to the target, and mask areas that should not change such as eyes and mouth. Keep space between eyelids and eyebrows and preserve mouth loops.
- **Signals:** skinning data; facial animation data
- **Versions:** Roblox avatar character templates in Blender.
- **Self-check (build):** Before and after sculpting a rigged template, compare vertex and face counts and vertex order per mesh, then play blink, jaw-open and joint bends and render. Pass when: Vertex and face counts are unchanged, and test deformations show no tearing or intersecting eyelids and brows.
- **Concrete settings & micro-insights:**
  - Roblox character modeling docs: when editing templates, do not delete or add vertices to the character body, so skinning and facial animation data remain unaltered.
  - Non-destructive modeling means using sculpt tools to change only the position of existing vertices.
  - Extreme geometric changes, even without deleting vertices, can adversely affect rigging and skinning; choose a starting template close to the final design.
  - If eyelids and eyebrows are improperly modeled they can clash into each other during a facial pose; topology conflicts during animation are described as crashing.
- **Trade-off:** Restricting edits to vertex positions preserves rigs but limits how far the shape can change.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/art/characters/creating/modeling-best-practices.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/art/characters/creating/sculpting.md)
- **Linked challenges:** `pairs_with` `fm_retopo_joint_loops_missing_or_poles_in_deformation_zones`: Edge flow at deformation zones matters for both new and modified characters.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.64.

### A procedural pose does nothing on some avatars (`fm_roblox_procedural_pose_ignored_on_animationconstraint_rigs`)
- **Symptom:** A custom pose such as crawling does not change the body posture on some avatars.
- **Failure class:** rendering_animation
- **Root cause:** The pose is written to Motor6D.C0, but rigs using AnimationConstraint joints have no C0, so the pose never applies.
- **Fix:** Detect the joint type. For Motor6D, offset C0 or write Transform; for AnimationConstraint, write Transform during PreSimulation so it layers after the Animator.
- **Self-check (runtime):** Spawn test rigs of both joint types, trigger the pose, and check the torso orientation changed on each. Pass when: The pose changes the body on both Motor6D and AnimationConstraint rigs.
- **Concrete settings & micro-insights:**
  - AnimationConstraint.Transform works like Motor6D.Transform and the Animator writes it each frame; layer procedural animation by multiplying into Transform during PreSimulation.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/AnimationConstraint.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Motor6D.yaml)
- **Linked challenges:** `pairs_with` `ch_retarget_rest_pose_silhouette`: Rig differences.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.68.

### Unity animation events stop firing or fire inconsistently inside a Blend Tree (`fm_unity_animation_event_only_highest_blend_weight`)
- **Symptom:** Footstep sounds or hit events work in a single animation state but stop or fire at the wrong time when animations blend.
- **Failure class:** rendering_animation
- **Root cause:** In a Blend Tree, animation events are evaluated only from the clip with the highest blend weight, so events on other clips are suppressed.
- **Fix:** Drive must-fire gameplay events from state machine behaviour callbacks or time checks in code, or put the event on every clip with matching timing and guard against duplicates.
- **Self-check (runtime):** Sweep the blend parameter across its range while playing and count events per cycle. Pass when: Every cycle fires the expected number of events, with no missing or duplicate events.
- **Concrete settings & micro-insights:**
  - The switch between clips is based on which clip has the highest weight.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://bugnet.io/blog/fix-unity-animation-event-not-firing-in-blend-tree)
- **Linked challenges:** `pairs_with` `ch_hitbox_activation_frame_event_data`: Event-driven hit windows.; `pairs_with` `ch_blend_tree_phase_sync`: Blend tree behavior.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.55.

### An enemy stops animating, or its animation-driven actions stop, while it is off screen (`fm_unity_animator_culled_stops_offscreen_logic`)
- **Symptom:** When the camera looks away and back, a character is frozen mid-pose, or attacks and footsteps driven by animation did not happen while it was out of view.
- **Failure class:** rendering_animation
- **Root cause:** Culling modes disable animation updates when renderers are not visible: Cull Completely disables animation entirely, and Cull Update Transforms disables retargeting, IK and transform writes.
- **Fix:** Set the Animator culling mode to Always Animate for characters whose animation drives gameplay, and use culling only for purely visual animation.
- **Self-check (runtime):** Move a gameplay character off screen, let its animation-driven events run, then bring it back and compare its pose and event counts with an on-screen run. Pass when: Animation-driven gameplay events and poses match whether or not the character was visible.
- **Concrete settings & micro-insights:**
  - Always Animate keeps animating even when offscreen.
  - Cull Update Transforms disables retarget, IK and writes of transforms when renderers are not visible.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://docs.unity3d.com/6000.4/Documentation/ScriptReference/AnimatorCullingMode.html)
- **Linked challenges:** `trades_off_against` `ch_unity_low_level_animation_crowd`: Culling saves crowd cost but can stop gameplay animation.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.58.

### Wave 8 challenge nodes (2)

Merged from the Wave 8 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A character built from clothing or suit inward looks dislocated at the shoulders and has wrong proportions (`fm_character_built_outside_in_wrong_joint_placement`)
- **Symptom:** A posed character looks dislocated or oddly proportioned at shoulders, hips or limbs.
- **Failure class:** rendering_animation
- **Root cause:** Outer shapes inherit the position of the joints and masses beneath them. If the outer layer is modelled first, joint locations are guessed and break when posed.
- **Fix:** Build from the inside out: place the skeleton from anatomy references first, then muscle and fat masses, then skin and clothing. Review joint placement such as the shoulder blade over several rounds before adding outer layers. Treat this as one practitioner's method for a rendered character, not a proven rigging rule.
- **Signals:** shoulder looked dislocated
- **Versions:** Anecdotal build breakdown posted on X.
- **Self-check (runtime):** Pose the arms raised and bent; compare shoulder and elbow silhouettes with anatomy references and check joint centres sit inside the limb volume. Pass when: Raised and bent poses show no dislocated-looking joints and proportions match the reference.
- **Concrete settings & micro-insights:**
  - Aurora build slides by sam_builds: started as a suit with little inside; lifting an arm made the shoulder look dislocated; restarted from bones outward.
  - Same slides: skeleton based on a male anatomy atlas plus CT-derived female pelvis and legs; shoulder blade placement took five review rounds.
  - Same slides: 268 muscle pieces; shoulder muscles added onto the existing body looked stuck on.
  - Same slides: suit pressed the seat flat so there was nothing to fill; ankle ledge came from tendons standing off the bone.
  - Same slides: hands from survey averages were lengthened; three rule-built fists looked wrong, so a filmed real fist was copied.
  - Anatomy sources credited as CC BY 4.0. The result is shown as a film/render character; rig-ready deformation for games is not shown.
- **Trade-off:** Anatomy-first takes longer up front but avoids rebuilding outer layers; it is anecdotal evidence from one build.
- **Sources:** [1](https://x.com/sam_builds/status/2137692576748580957)
- **Linked challenges:** `pairs_with` `ch_clothing_shell_weights_disagree_with_body`: Clothing deformation relative to the body.
- **Evidence prior:** single practitioner report, validity 0.58, novelty 0.7.

### An outfit bent by its own deformation rules drifts away from the body at shoulders and elbows (`fm_outfit_deformed_by_own_rules_separates_from_body`)
- **Symptom:** Clothing separates from or sinks into the body when the character bends.
- **Failure class:** rendering_animation
- **Root cause:** Two independently deformed layers drift apart because their deformation rules differ. Deriving the outer layer from the inner surface keeps them together.
- **Fix:** Deform the body first and drive the outfit from the body surface rather than deforming the outfit independently. Add an automatic distance check between outfit and skin at joints for each pose.
- **Signals:** stood up to 20 mm off
- **Versions:** Anecdotal build breakdown posted on X.
- **Self-check (measure):** For each test pose, measure the gap between outfit and skin vertices near shoulders and elbows. Pass when: The gap stays within the intended clothing offset in every test pose.
- **Concrete settings & micro-insights:**
  - Aurora build slides by sam_builds: the suit bent by its own rules stood up to 20 mm off at shoulders and elbows.
  - Same slides: fix was to move the body first, let the suit ride on the skin, plus an automatic check per slip.
- **Trade-off:** Driving clothing from the body keeps contact but needs the body deformation to be correct first.
- **Sources:** [1](https://x.com/sam_builds/status/2137692576748580957)
- **Linked challenges:** `same_root_cause` `ch_clothing_shell_weights_disagree_with_body`: Clothing that does not follow the body deformation.
- **Evidence prior:** single practitioner report, validity 0.56, novelty 0.65.

### Wave 8 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Aurora build: anatomy-first order and suit driven by the body (up to 20 mm drift when deformed by its own rules).

### Wave 10 challenge nodes (2)

Merged from the Wave 10 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A Unity humanoid character does not animate correctly because its Avatar could not map the required bones or the model is not in a T-pose (`fm_unity_humanoid_avatar_invalid_or_not_tpose`)
- **Symptom:** My character stands in a strange pose or moves wrongly when I play a humanoid animation, even though the animation works on other characters.
- **Failure class:** rendering_animation
- **Root cause:** Humanoid retargeting goes through a standard skeleton defined by the Avatar and assumes a T-pose reference. If required bones are unmapped or the reference pose is not a T-pose, clips are applied from the wrong mapping or base pose.
- **Fix:** On the model's Rig tab set Animation Type to Humanoid and check that the Avatar is valid. If mapping fails, open Configure, clear the mapping, sample the bind pose, automap, and enforce the T-pose; assign any missing bones by hand, using clear bone names such as LeftArm. If the message says the character is not in a T-pose, enforce the T-pose or rotate the remaining bones into it. For separate animation files that share the mesh's bone structure, copy the Avatar from the mesh model.
- **Signals:** Character not in T-Pose; Unity failed to create a valid Avatar
- **Versions:** Unity 6.2 manual; Avatar.isValid reference for Unity 6.4.
  - Variant (unity): Configure the Avatar: clear mapping, Sample Bind-pose, Automap, Enforce T-Pose, then assign missing bones manually.
- **Self-check (static):** For every model imported as Humanoid, load its Avatar sub-asset and check Avatar.isValid and Avatar.isHuman; list humanoid models with no Avatar sub-asset, and check import logs or the Avatar configuration for unmapped required bones and the not-in-T-pose message. Pass when: Every humanoid model has a valid human Avatar, all required bones are mapped, and no model reports that the character is not in a T-pose.
- **Concrete settings & micro-insights:**
  - Unity manual (6.2), importing humanoid animations: a humanoid model needs at least 15 bones organized loosely like a human skeleton, mapped to a Humanoid Avatar.
  - Same page: if Unity cannot create the Avatar, a cross appears next to Configure and no Avatar sub-asset appears; a successful match only means all required bones matched, and optional bones and a proper T-pose still need checking.
  - Same page: if mapping fails, clear the mapping, choose Sample Bind-pose, choose Mapping Automap, then Pose Enforce T-Pose; bones Unity thinks fit appear green, others red.
  - Same page: if bone assignment is correct but the pose is not, the message "Character not in T-Pose" appears; Enforce T-Pose or manual rotation fixes it.
  - Same page: naming bones after body parts, such as LeftArm and RightForearm, improves automatic matching; animation files with the same bone structure can use Copy From Other Avatar.
  - Avatar.isValid scripting reference: returns true if the avatar is a valid Mecanim avatar, generic or human.
- **Trade-off:** Humanoid Avatars enable retargeting between characters, but they require a valid bone mapping and T-pose that generic rigs do not.
- **Sources:** [1](https://docs.unity3d.com/6000.2/Documentation/Manual/ConfiguringtheAvatar.html) [2](https://docs.unity3d.com/6000.4/Documentation/ScriptReference/Avatar-isValid.html) [3](https://docs.unity3d.com/Manual/Retargeting.html)
- **Linked challenges:** `same_root_cause` `fm_retarget_rest_pose_family_mismatch`: Both come from a retargeting reference pose that does not match the expected T-pose.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.62.

### A carefully weighted Unity character deforms unevenly after import because mesh compression rounds skin weights to coarse steps (`fm_unity_mesh_compression_quantizes_skin_weights`)
- **Symptom:** My character's skin bends unevenly or jerks in places that looked smooth in the modeling program, even though the weights were carefully painted.
- **Failure class:** rendering_animation
- **Root cause:** Import compression can quantize skin weights to a few bits. Rounding changes the balance between bones on a vertex, and pushing the rounding remainder onto one bone distorts smoothly weighted areas.
- **Fix:** Check whether Mesh Compression is enabled on imported skinned models whose weights matter, especially faces. If compressed weights are being rounded, turn Mesh Compression off for those models, or separate the sensitive mesh and set its Max Bones/Vertex above four, which in the measured test kept weights uncompressed. Compare imported weights with the source before accepting compression.
- **Signals:** Mesh Compression; skin weights quantized
- **Versions:** Measured on Unity 6000.7.0f1.
  - Variant (unity): Turn Mesh Compression off for weight-sensitive skinned models, or split out the sensitive mesh and set Max Bones/Vertex above 4 so its weights stay uncompressed.
- **Self-check (static):** List skinned model importers with Mesh Compression not Off, read each skinned mesh's bone weights, and check whether the weights fall on coarse steps such as multiples of 1/31; compare with the same model imported with compression Off. Pass when: Skin weights on compressed skinned meshes match the uncompressed import within a small tolerance, or compression is intentionally off for weight-sensitive meshes.
- **Concrete settings & micro-insights:**
  - Qiita measurement (Unity 6000.7.0f1): with Max Bones/Vertex at 4 or fewer, Mesh Compression Low, Medium and High all store skinning at 5 bit, about 3.23 percent steps, while Off keeps Float32.
  - Same article, author's estimated algorithm: each weight is multiplied by 31 and rounded down, and the remainder is added to the last bone, which can shift by up to about 3/31; weights under about 3.23 percent can become zero except for the smallest influence.
  - Same article: with Max Bones/Vertex set to 8, a face mesh that had one vertex with five influences kept Float32 weights and unchanged positions, normals, tangents and UVs, while a body mesh in the same FBX with four influences per vertex was still quantized.
  - Same article: turning Mesh Compression off avoids the rounding but increases size, roughly tripling it as a rough guide.
  - Skinned Mesh Renderer reference: Unity can skin each vertex with one to 32 bones on import, and the Quality setting caps bones per vertex at runtime.
- **Trade-off:** Mesh compression saves size, but for meshes with up to four bones per vertex it rounds skin weights coarsely; raising the bone limit avoids that only for the renderer that exceeds four.
- **Sources:** [1](https://qiita.com/yamahigashi@github/items/a79d65d531dead110e6c) [2](https://docs.unity3d.com/Manual/class-SkinnedMeshRenderer.html)
- **Linked challenges:** `same_root_cause` `ch_skin_weights_asymmetric_or_unnormalized`: Both change authored weights between the modeling tool and the engine; that node covers mirroring, normalization and influence limits.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.78.

### Wave 10 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Check humanoid models for a valid Avatar and the 'Character not in T-Pose' message.
- Unity animation curves bind by name path and fail silently after a rename; the Animation window shows (Missing!).
- Unity Mesh Compression can round skin weights to coarse steps on meshes with up to four bones per vertex.

### Wave 11 challenge nodes (3)

Merged from the Wave 11 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A Blender animation that scales a parent bone makes child bones grow in Godot because Blender bones default to not inheriting scale (`fm_godot_child_bones_inherit_blender_non_inherited_scale`)
- **Symptom:** My character's breathing animation looks right in Blender, but after importing it into Godot the arms and head balloon whenever the chest scales.
- **Failure class:** rendering_animation
- **Root cause:** Bone scale inheritance is a per-bone rig setting in the authoring tool, but the runtime skeleton applies one inheritance rule. An animation authored with non-inherited scale therefore changes size down the bone chain after import.
- **Fix:** Blender bones default to Inherit Scale set so children do not inherit the parent's scale, while Godot and most game engines fully inherit parent bone scale. Before export, set the scaled bones' children to inherit scale fully and check the animation in Blender, or avoid bone scaling and animate the motion with bone positions. If the rig must keep Blender's non-inherited scale, add a skeleton modifier that cancels the inherited scale on child bones, or flatten the bone hierarchy, which makes IK and other hierarchy-based tools unusable.
- **Signals:** Inherit Scale; scale full inherited; scaling issue
- **Versions:** Reported on Godot 4.8.
  - Variant (godot): Set child bones to inherit scale fully in Blender before export, animate with bone positions instead of scale, or compensate inherited scale with a SkeletonModifier3D.
- **Self-check (runtime):** Find animations that key bone scale on bones with children. Play each imported animation in the engine and compare child bone global scale and mesh bounds with the same frame in Blender. Pass when: Child bones and the skinned mesh keep the same size in the engine as in Blender at every frame of each scale-keyed animation.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.8, December 2026): a character holding a weapon with a breathing animation scaled correctly in Blender, but the imported animation in Godot scaled child bones.
  - Reply: the cause is Blender's default Inherit Scale setting. In Blender the scale is not inherited by child bones, while Godot, like other game engines, fully inherits it, so scaling the spine also scales all child bones in Godot.
  - Reply's workarounds: do not use scale and move bones instead, which works best when bones are not connected; or flatten the bone hierarchy, which allows scaling but makes IK and other bone tools that need the hierarchy unusable.
  - Poster's solution: set Inherit Scale to None to match Blender and use a SkeletonModifier3D script that compensates inherited scale on child bones.
  - Later reply: for breathing, moving the chest is preferable to scaling bones, and scaling bones makes it harder to add clothes without clipping.
- **Trade-off:** A compensating modifier keeps the Blender look but adds per-frame work and another dependency; changing the rig or animation is more portable.
- **Sources:** [1](https://forum.godotengine.org/t/scaling-issue-in-skeleton3d-node/149181)
- **Linked challenges:** `same_root_cause` `fm_blender_fbx_armature_scale_100`: Both are Blender-to-engine rig scale mismatches; here the mismatch is per-bone scale inheritance rather than armature scale.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.74.

### Facial animation imports with reduced motion because facial bones were left out of the export or animation optimization removed small movements (`fm_imported_facial_animation_loses_small_bone_motion`)
- **Symptom:** In Blender my character closes its eyes and smiles fully, but in the game the eyelids stop halfway and the smile is weak.
- **Failure class:** rendering_animation
- **Root cause:** Small bone movements are easy to lose in the export pipeline: an exporter can omit bones it treats as optional, and keyframe optimization removes tracks or keys whose change is small. Both leave the animation playable but with reduced amplitude.
- **Fix:** When an imported animation loses small movements, check that every bone the animation uses is included in the export, including facial bones that an exporter add-on may leave out by default, and turn off animation optimization or keyframe reduction for animations with small movements, because optimizers drop keys whose change is below a tolerance.
- **Signals:** All Facial Bones; Optimizer; eyes do not close fully
- **Versions:** Reported on Godot 4.8 stable.
  - Variant (godot): Enable all facial bones in the rig export and disable animation optimization for small-motion animations.
- **Self-check (runtime):** For each imported facial or other small-motion animation, compare the extreme pose in the engine with the same frame in the source file, measuring eyelid closure and mouth corner movement. Pass when: Extreme poses of imported small-motion animations match the source file within a small tolerance.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.8 stable, December 2026): facial animation exported from Blender with a rig add-on's glTF export looked normal in Blender, but in Godot and in the import preview the eyes did not close fully and the mouth did not smile all the way; another character exported the same way imported correctly.
  - Poster's solution: the export option to include all facial bones was not enabled, which is why the eyes did not move correctly.
  - Poster: disabling the optimizer also helped, because even after enabling facial bones the eyes would not fully close.
  - Reply: for animations with small movement, such as facial animation, it is better to turn the optimizer off.
- **Trade-off:** Keeping all keys and facial bones makes animation files larger, but preserves subtle motion.
- **Sources:** [1](https://forum.godotengine.org/t/blender-to-godot-animation-errors/148954)
- **Linked challenges:** `same_root_cause` `fm_godot_child_bones_inherit_blender_non_inherited_scale`: Both are Blender-to-Godot animation imports that play but look different from Blender.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.66.

### Starting a ragdoll snaps the body back to an earlier pose because the physical bone simulator does not start from the pose left by skeleton modifiers (`fm_godot_ragdoll_starts_from_pose_before_skeleton_modifiers`)
- **Symptom:** When an enemy dies, its head and chest were turned toward me, but the ragdoll suddenly snaps to the default pose.
- **Failure class:** rendering_animation
- **Root cause:** Procedural bone modifiers are applied as a later pass over the animated pose. A physics simulation that starts from the stored bone pose, not the modified pose, discards those edits at the moment it takes over.
- **Fix:** SkeletonModifier3D nodes such as look-at modifiers change bone poses in tree order, and the physical bone simulator starts simulation from the skeleton pose without those modifier edits, so the body snaps. The reported workaround is to place the look-at modifiers after the simulator in the tree and keep them active, because the simulator overrides them anyway, and to tween the simulator influence so the switch to ragdoll blends instead of snapping. There is no reported way to snapshot modifier results into the simulation start.
- **Signals:** PhysicalBonesStartSimulation; LookAtModifier3D; snapping into the default rotation
- **Versions:** Reported on Godot 4.8 stable mono.
  - Variant (godot): Place look-at modifiers after the PhysicalBoneSimulator3D, keep them active, and tween the simulator influence.
- **Self-check (runtime):** For each character that starts a ragdoll while look-at or other skeleton modifiers are active, record bone rotations on the frame before and the frame after PhysicalBonesStartSimulation. Pass when: Bone rotations change smoothly when the ragdoll starts, with no snap back to the unmodified pose.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.8 stable mono, December 2026): PhysicalBoneSimulator3D did not take LookAtModifier3D edits to bone orientations into account when beginning simulation, so a torso that looked toward the player snapped to the default rotation.
  - Poster's solution: the modifier states could not be snapshotted before starting simulation; placing the look-at modifiers below the simulator in the node tree and keeping them active worked because the simulator overrides them anyway, and turning them off on the next frame or after await did not work.
  - Poster: tween the simulator influence for a smoother result.
  - Reply: SkeletonModifier3D nodes run in tree order from top to bottom, so their order matters; if the look-at modifier is after the physical bone simulator it may not work correctly.
- **Trade-off:** Keeping modifiers active under the simulator avoids the snap but leaves modifier and simulation order as a project convention that must be checked.
- **Sources:** [1](https://forum.godotengine.org/t/lookatmodifier3d-and-physicalbonesstartsimulation/149282)
- **Linked challenges:** `same_root_cause` `ch_godot_skeletonik3d_migration_to_modifiers`: Both depend on the order and handoff of Godot skeleton modifiers.
- **Evidence prior:** single practitioner report, validity 0.6, novelty 0.72.

### Wave 11 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Check Blender Inherit Scale before exporting bone-scale animations.
- Turn off animation optimization for facial animation.

### Wave 12 challenge nodes (10)

Merged from the Wave 12 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Skinned characters render as stretched fragments on Android Adreno GPUs when Bevy skins with storage buffers (`fm_bevy_skinned_mesh_storage_buffer_corrupt_on_adreno`)
- **Symptom:** On some Android phones my animated characters look like stretched shards or collapse to a few pixels, while the same build looks fine on desktop.
- **Failure class:** rendering_animation
- **Root cause:** Some mobile GPU drivers misread matrix elements from a bare runtime-sized storage array. Shader layouts that wrap such arrays in a struct change the access pattern and avoid the driver bug.
- **Fix:** Update Bevy to a release that includes the fix that wraps the skinning joint-matrix storage array in a struct (merged December 2026). On affected Adreno Vulkan drivers, reading a matrix straight from a bare storage array of matrices returns the first column correctly and garbage for the other columns. Wrapping the array in a struct avoids the driver bug while keeping storage-buffer skinning. Switching only skinning to uniform buffers is not enough if morph targets still use storage buffers.
- **Signals:** var<storage>; array<mat4x4<f32>>; stretched fragments; Adreno
- **Versions:** Bevy 0.19.0 and 0.20-dev; fixed by merged PR 26831 (December 2026).
- **Self-check (runtime):** Run the Android build on an Adreno device, or a device farm, and capture skinned characters in motion; compare with desktop. Pass when: Skinned meshes keep their shape on Adreno devices and match the desktop render.
- **Concrete settings & micro-insights:**
  - Bevy issue 24926 (Bevy 0.19.0 and 0.20 dev, fixed by merged PR 26831): skinned GLB models rendered as stretched fragments, or a few pixels at the bottom of the screen, on Android Vulkan Adreno devices using the storage-buffer skinning path; the same app worked on desktop.
  - Issue analysis: on Adreno Vulkan drivers 506, 540, 650 and 730, reading a matrix directly from a bare storage array of mat4x4 gives column 0 correctly and garbage for columns 1 to 3.
  - Second confirmation on Adreno 650 (Motorola device, Android 13): falling back to uniform buffers in skin.rs broke when morph targets still used storage buffers; wrapping the runtime-sized array in a Joints struct avoided the driver bug without losing storage-buffer skinning or batching.
- **Trade-off:** The struct wrapper keeps batching and storage buffers; a uniform-buffer fallback is simpler but has size limits and interacts with morph targets.
- **Sources:** [1](https://github.com/bevyengine/bevy/issues/24926)
- **Linked challenges:** `same_root_cause` `fm_imported_rig_bones_move_mesh_static`: Both leave skinned characters deformed or unmoved because the skinning data is not read as intended.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.62.

### Drawing an outline on a GPU-skinned Babylon.js mesh corrupts the look of other meshes that share its material (`fm_babylon_overlay_leaks_texture_bindings_into_shared_material`)
- **Symptom:** When I highlight one animated character with an outline, other characters using the same material suddenly look wrong.
- **Failure class:** rendering_animation
- **Root cause:** A renderer that caches bound material state skips rebinding when it thinks the material is unchanged. An intermediate pass that binds other textures without clearing that cache leaves the wrong textures bound for the next draw.
- **Fix:** Update Babylon.js to a version that resets the cached material state before enabling the outline effect (merged August 2026). Outline rendering binds auxiliary textures such as the bone matrix texture without invalidating the cached material, so the next mesh sharing the material skipped rebinding and sampled the bone texture as its BRDF lookup texture.
- **Signals:** renderOverlay; environmentBrdfSampler; bone texture
- **Versions:** Fixed by merged PR 18828 (August 2026).
- **Self-check (runtime):** Enable outlines on one of several skinned meshes sharing a material and capture the frame; inspect texture bindings with a frame debugger. Pass when: Meshes sharing the material keep their correct textures while an outline is drawn.
- **Concrete settings & micro-insights:**
  - Babylon.js issue 18805 (fixed by merged PR 18828): renderOverlay on a GPU-skinned mesh using the bone-texture path corrupted the material pass of sibling meshes sharing the same material.
  - Merged PR: outline rendering changes the active effect and binds auxiliary textures, but did not invalidate the scene's cached material state; the next mesh could sample the bone texture through environmentBrdfSampler.
  - Merged PR: the fix resets the cached material before enabling the outline effect, and Spector.js confirmed later PBR draws restore the BRDF lookup texture on unit 0.
- **Trade-off:** Resetting the material cache costs a few extra bindings per overlay draw.
- **Sources:** [1](https://github.com/babylonjs/Babylon.js/issues/18805)
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.62.

### A Unity character keeps playing its current animation, such as idle, before switching, because the transition has Has Exit Time enabled (`fm_unity_animator_transition_waits_for_exit_time`)
- **Symptom:** When I press walk, my character finishes its idle animation first and only then starts walking.
- **Failure class:** rendering_animation
- **Root cause:** An exit time makes a transition wait until a point in the current clip, regardless of when its conditions become true. Input-driven transitions then lag by the remaining clip time.
- **Fix:** For transitions that should react immediately to input, uncheck Has Exit Time on the transition, or lower the exit time, and check the transition duration. With Has Exit Time on, the condition is only checked once the exit time in the current animation is reached. Animator.Play can also jump to a state without a transition.
- **Signals:** Has Exit Time; Exit Time
- **Versions:** Unity Mecanim; reported on Unity 5 and 2018.3.
- **Self-check (runtime):** Trigger each input-driven animation change at several points in the current animation and measure the delay before the new state starts. Pass when: Input-driven transitions begin within one or two frames, unless a delay is intended.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 108034 (Unity, 2.5D platformer, accepted answer): the walk animation took long to begin; a parameter condition is not checked until the transition's exit time is reached.
  - Accepted answer: reduce the exit time or uncheck Has Exit Time; a long transition duration can also delay the change, and anim.Play skips the transition.
  - Game Dev Stack Exchange question 103782 (Unity 5, accepted answer): idle only changed to walking after the whole idle animation; unchecking Has Exit Time fixed it.
  - Game Dev Stack Exchange question 175000 (Unity 2018.3): even an exit time of 0 does not transition on the first update, because the state's normalized time advances before transition logic runs.
- **Trade-off:** Immediate transitions can cut animations abruptly; use a short transition duration to blend.
- **Sources:** [1](https://gamedev.stackexchange.com/q/108034) [2](https://gamedev.stackexchange.com/q/103782) [3](https://gamedev.stackexchange.com/q/175000)
- **Linked challenges:** `same_root_cause` `ch_unity_transition_interruption_static_pose`: Both are Unity Animator transition settings that delay or distort animation changes.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.62.

### An upper-body animation layer in Unity bends the whole torso because the avatar mask includes the abdomen or spine (`fm_unity_avatar_mask_includes_spine_bends_torso`)
- **Symptom:** When my character shoots, its whole upper body twists into a strange pose instead of only moving its arms.
- **Failure class:** rendering_animation
- **Root cause:** An override layer replaces the pose of every bone in its mask. Including spine bones makes the layer override torso orientation from a different animation, which can conflict with the base pose.
- **Fix:** Edit the avatar mask of the upper-body layer so it includes only the bones that should follow that animation. If the torso bends wrongly, exclude the abdomen or lower spine from the mask and keep the arms, and optionally the upper chest.
- **Signals:** Avatar Mask; abdomen
- **Versions:** Unity Animator layers.
- **Self-check (runtime):** Play the upper-body animation over each base locomotion animation and capture the torso and arms. Pass when: Only the intended bones follow the upper-body layer, and the torso keeps the base pose.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 184573 (Unity, accepted answer): an upper-body pistol shooting layer with an avatar mask produced a strange pose over the idle base layer.
  - Accepted answer: excluding the abdomen from the mask made the result look as expected.
- **Trade-off:** Masking out the spine keeps the base pose stable but removes torso motion from the upper-body animation.
- **Sources:** [1](https://gamedev.stackexchange.com/q/184573)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Duplicated objects with a vertex-animation shader, such as waving flags, become wildly distorted when Unity batches them (`fm_unity_dynamic_batching_breaks_local_space_vertex_animation`)
- **Symptom:** One flag waves nicely, but when I add more copies they all twist and stretch when the game starts.
- **Failure class:** rendering_animation
- **Root cause:** Batching transforms vertices into a common space before the vertex shader runs. Shaders that use local vertex positions as animation inputs then receive batched coordinates.
- **Fix:** Stop batching for materials whose vertex shader depends on the model's local coordinates. In Unity, add the DisableBatching tag to the shader so each object keeps its own local space, or turn off dynamic batching. Batching bakes each object's transform into its vertices in a shared space, which breaks shaders that displace vertices based on local position.
- **Signals:** DisableBatching; dynamic batching
- **Versions:** Unity dynamic batching.
- **Self-check (runtime):** Place several copies of each vertex-animated object and compare their animation with a single copy. Pass when: Every copy animates the same way as a single instance.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 143205 (Unity, vertex shader flag, accepted answer): a single flag animated correctly, but duplicates became wildly distorted in play mode.
  - Accepted answer: automatic batching combines small models with the same material into one mesh and bakes their transforms into vertex positions in a shared coordinate system.
  - Accepted answer: this breaks vertex shaders that assume local-space layout, such as vertex animations; the quick fix is the DisableBatching shader tag.
- **Trade-off:** Disabling batching increases draw calls.
- **Sources:** [1](https://gamedev.stackexchange.com/q/143205)
- **Linked challenges:** `same_root_cause` `fm_static_batch_split_by_material_lightmap_scale_or_limit`: Both concern Unity batching changing how objects are rendered.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A loaded rig is missing bones because the importer keeps only bones that have vertex weights (`fm_importer_drops_bones_without_vertex_weights`)
- **Symptom:** My character model loads with fewer bones than it has in the modeling tool, so some controls or attachments are missing.
- **Failure class:** rendering_animation
- **Root cause:** Skin data lists bones by their vertex influences. Bones used only for hierarchy or attachment have no influences and can be omitted by importers that build the bone list from skin data.
- **Fix:** Expect loaders such as Assimp to drop bones that influence no vertices. Give structural bones, such as root or helper bones, a tiny weight on at least one vertex, or read the node hierarchy separately from the skin bone list when those bones are needed.
- **Signals:** aiBone; vertex weights
- **Versions:** Assimp COLLADA import.
- **Self-check (static):** Compare the bone count and names in the source file with the bones loaded by the engine. Pass when: Every bone needed by gameplay or animation is present after import.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 153458 (Assimp, COLLADA from Blender, accepted answer): the loader reported the wrong number of bones for a simple figure.
  - Accepted answer: the bone structure stores vertex weights, and bones that affect no vertices were not loaded.
- **Trade-off:** Adding tiny weights changes skin data slightly; reading the node hierarchy needs extra code.
- **Sources:** [1](https://gamedev.stackexchange.com/q/153458)
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.66.

### An Unreal root motion animation from Mixamo moves the character oddly and snaps back, because the rig has no root bone above the hips (`fm_unreal_root_motion_without_root_bone_snaps_back`)
- **Symptom:** My stop animation moves the character strangely, and at the end it jumps back to where it started.
- **Failure class:** rendering_animation
- **Root cause:** Root motion reads movement from a dedicated root bone. If the top bone is the hips, the motion is taken from a bone that also animates the body, so the movement and the pose conflict.
- **Fix:** Add a root bone at the origin as the parent of all bones, for example in Blender, before exporting animations for Unreal root motion. Mixamo rigs use the hips as the top bone, so the hips carry the movement that Unreal expects on a root bone.
- **Signals:** root motion; Root bone; Mixamo
- **Versions:** Unreal Engine 4 with Mixamo animations.
- **Self-check (runtime):** Play each root motion clip and compare the character position at the end with the root bone trajectory. Pass when: The character ends where the root motion moves it, with no snap back.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 141170 (Unreal Engine 4, Mixamo animation, accepted answer): a run-to-stop animation behaved oddly with root motion, and without root motion the character snapped back.
  - Accepted answer: Mixamo uses the hip bone as the root, so a root bone was added as the parent of all bones in Blender, which fixed it.
- **Trade-off:** Adding a root bone requires re-exporting animations.
- **Sources:** [1](https://gamedev.stackexchange.com/q/141170)
- **Linked challenges:** `same_root_cause` `fm_blender_fbx_leaf_bones_bone_axes_root`: Both are rig export problems caused by the root or bone hierarchy not matching what the engine expects.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Cloth on a character swings in the same direction as the character moves, because the cloth was merged into the character mesh (`fm_cloth_merged_with_character_moves_with_it`)
- **Symptom:** My character's cape or flag moves the same way the character moves, instead of trailing behind.
- **Failure class:** rendering_animation
- **Root cause:** Cloth simulation moves cloth relative to the object it is attached to. Merging cloth into the moving mesh makes it part of that motion, so the relative drag is lost.
- **Fix:** Keep simulated cloth as a separate object and attach it to the character, instead of combining it into the character mesh. When merged, the cloth follows the character's movement directly.
- **Signals:** cloth simulation; combined the cloth
- **Versions:** UDK cloth.
- **Self-check (runtime):** Move the character in each direction and observe the cloth. Pass when: Cloth trails behind the direction of movement.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 113238 (UDK cloth, accepted answer): cloth moved in the same direction as the pawn instead of dragging behind.
  - Accepted answer: the cloth had been combined with the pawn; separating it as another object and attaching it to the pawn fixed the motion.
- **Trade-off:** A separate attached cloth object needs its own attachment setup.
- **Sources:** [1](https://gamedev.stackexchange.com/q/113238)
- **Linked challenges:** `same_root_cause` `ch_clothing_shell_weights_disagree_with_body`: Both are clothing setup problems that make cloth move wrongly relative to the body.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.66.

### A Godot 4.7 animation that animates position, rotation and scale together applies the scale in the wrong space (`fm_godot_animation_scale_tracks_combined_in_parent_space`)
- **Symptom:** After updating Godot, some animated objects scale or stretch wrongly when their animation also moves and rotates them.
- **Failure class:** rendering_animation
- **Root cause:** Scale can be applied in local or parent space, and the two differ when the object is rotated. Combining animation tracks through the parent-space operation changes the result for rotated objects.
- **Fix:** Update Godot to a version that applies combined scale tracks locally (merged August 2026), or use 4.6.3. In 4.7, when position, rotation and scale tracks were combined into one transform, the scale was applied in parent space instead of local space.
- **Signals:** Basis::scaled; AnimationMixer
- **Versions:** Regression in Godot 4.7; fixed by merged PR 122879 (August 2026).
- **Self-check (runtime):** Play animations that animate position, rotation and scale together on rotated nodes, and compare with the previous engine version. Pass when: Animated scale matches the intended local scale and the previous version.
- **Concrete settings & micro-insights:**
  - Godot issue 121158 (Godot 4.7-stable, not reproducible in 4.6.3, fixed by merged PR 122879): AnimationMixer applied Node3D scale animation tracks in parent space when combining position, rotation and scale.
  - Merged PR: the combined path used Basis::scaled(), which scales in parent space; the fix uses Basis::scaled_local().
  - Maintainer comment: bisected to PR 117277.
- **Trade-off:** Pinning to 4.6.3 avoids the bug but misses later fixes.
- **Sources:** [1](https://github.com/godotengine/godot/issues/121158)
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.62.

### Importing a skeletal mesh crashes the engine because deleted helper meshes left connections in the rig (`fm_skeletal_import_crash_from_leftover_blend_shape_inputs`)
- **Symptom:** My character crashes the engine when I import it, after I deleted some extra objects from the rig.
- **Failure class:** build_publish_toolchain
- **Root cause:** Exported skin data must list influences for every vertex. Hidden connections from deleted objects can change that data so the counts no longer match, and the importer asserts.
- **Fix:** Before exporting a skeletal mesh, remove leftover inputs and connections on the mesh, such as blend shapes linked to deleted objects, so only the skin cluster remains. Deleting helper objects alone can leave connections that corrupt the exported skin data.
- **Signals:** Wedges.Num() == WedgeInfluenceIndices.Num(); appError
- **Versions:** UDK with ActorX export from Maya.
- **Self-check (build):** Import each skeletal mesh into the engine and check the import log. Pass when: Every skeletal mesh imports without assertion failures or crashes.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 12188 (Maya to UDK via ActorX, accepted answer): deleting objects that had been skinned to the character caused UDK to crash on import.
  - Accepted answer: a blend shape on the character still had a connection with those objects; deleting all inputs except the skin cluster fixed the export.
  - Error text: "Assertion failed: Wedges.Num() == WedgeInfluenceIndices.Num()".
- **Trade-off:** Cleaning history removes blend shapes that may need to be recreated.
- **Sources:** [1](https://gamedev.stackexchange.com/q/12188)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Wave 12 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- On Adreno Vulkan, wrap storage-buffer matrix arrays in a struct for skinning.

### Wave 13 challenge nodes (1)

Merged from the Wave 13 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### An animation only ever shows its first frame, or a one-shot animation keeps restarting, because play() is called again every frame while the state lasts (`fm_animation_restarted_every_frame_shows_first_frame`)
- **Symptom:** My character animation only shows its first frame, or an animation that should play once keeps starting over.
- **Failure class:** rendering_animation
- **Root cause:** play() starts a clip from its beginning. When gameplay code calls it every frame for the current state, the clip is reset every frame and never advances past its first frame.
- **Fix:** Call play() only when the animation should change, not on every frame while a state is active. Keep the previous state and call play() only when the state changes, or play the animation from a state-switch function or an animation state machine. For a one-shot animation, turn looping off and do not call play() again until it has finished; the finished signal can set a flag that blocks restarts.
- **Signals:** animation only playing the first frame; animation_finished; AnimatedSprite2D.play
- **Versions:** Reported on Godot 4.7 and 4.7.2.
- **Self-check (static):** Search per-frame callbacks (_process, _physics_process) for play() calls that run while a state is unchanged, and log the animation position each frame during a state. Pass when: Each animation advances past its first frame, and one-shot animations finish once instead of restarting.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.7.2): kick and walk animations showed only the first frame, while other animations played fully; a reply said a clip stuck on its first frame usually means play() is being called over and over instead of once.
  - Same thread: the reporter fixed it by moving to an animation state machine (AnimationTree) that plays animations according to the player state.
  - Godot forum thread (Godot 4.7, 2D platformer with a States enum driving AnimatedSprite2D): turning looping off did not help, because the per-frame handler kept calling play() while the state was active.
  - Accepted reply: with looping off, catch animation_finished, set a flag, and skip play() while the flag is set; or call play() only inside a state-switching function. Another reply keeps a last_state field and calls play() only when the state changed.
- **Trade-off:** Calling play() only on state changes needs a remembered previous state; an animation state machine removes that bookkeeping but adds setup.
- **Sources:** [1](https://forum.godotengine.org/t/animation-onyl-playing-the-first-frame/148398) [2](https://forum.godotengine.org/t/animations-with-enum-states/148668)
- **Linked challenges:** `same_root_cause` `fm_sound_restarted_every_frame_inaudible`: Same mechanism: restarting playback every frame keeps it at the start.; `same_root_cause` `fm_animation_overwritten_by_state_logic_same_frame`: Both come from per-frame state logic deciding which animation plays.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Wave 14 challenge nodes (2)

Merged from the Wave 14 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A Godot AnimatedTexture shows no animation when its frames are AtlasTextures cut from a sprite sheet (`fm_godot_animated_texture_does_not_support_atlas_frames`)
- **Symptom:** My sprite sheet animation does not move when I use atlas frames.
- **Failure class:** rendering_animation
- **Root cause:** A deprecated animation resource that only accepts full textures silently shows nothing useful when given atlas sub-regions.
- **Fix:** AnimatedTexture is deprecated and does not support AtlasTexture frames; each frame must be a separate Texture2D. To animate a sprite sheet, give the node its own AtlasTexture and change AtlasTexture.region over time with an AnimationPlayer or from code. When using an AnimationPlayer, set the track update mode to Discrete so the region jumps between frames instead of blending.
- **Signals:** AnimatedTexture; AtlasTexture; nothing moves
- **Versions:** Reported on Godot 4.6.
- **Self-check (runtime):** Play each sprite-sheet animation and check that the displayed region changes over time. Pass when: Every sprite-sheet animation advances through its frames.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.6): a TextureButton used AnimatedTexture with AtlasTexture frames from sprite sheets, and nothing moved; splitting the sheet into separate images worked.
  - Solution: AnimatedTexture is deprecated and does not support AtlasTextures; use an AtlasTexture unique to the node and change its region with an AnimationPlayer or code, with the track update mode set to Discrete.
- **Trade-off:** Animating the atlas region keeps one sheet texture, but each animated node needs its own AtlasTexture.
- **Sources:** [1](https://forum.godotengine.org/t/animated-texture-resourece-wont-work-with-a-sprite-sheet/148421)
- **Linked challenges:** `pairs_with` `fm_sprite_atlas_late_binding_not_supplied`: Both concern atlas textures.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### An Armory animation never starts because it is driven by an object constraint, which Armory does not support (`fm_armory_object_constraint_animation_not_exported`)
- **Symptom:** My animation plays in the editor setup but never starts in the game.
- **Failure class:** rendering_animation
- **Root cause:** A runtime that does not evaluate editor constraints plays only stored keyframes, so constraint-driven motion is missing unless it is baked into keyframes.
- **Fix:** Armory does not support object constraints, so animation driven by constraints must be baked first. Bake the action onto the object or the bones (Pose > Animation > Bake Action in Pose mode, or Object > Animation > Bake Action in Object mode), and bake only the intended object. Animate bones in Pose mode rather than animating the Armature object itself. After baking, remove the constraint so only the baked animation remains.
- **Signals:** object constraints are not supported; bake; animation never changes
- **Versions:** Reported on Armory 3D.
- **Self-check (build):** Export the scene and play every animation, checking that objects and bones actually move. Pass when: Every animation moves its target in the exported game.
- **Concrete settings & micro-insights:**
  - Armory forum thread: an animation did not start; a reply said object constraints are not supported, so animations must be baked and then used.
  - Solution: the animation was not baked properly, and the object transform stayed constant through the animation.
  - Same reply: animating the Armature object itself does not work well in Armory; animate the bones, or animate only the object.
  - Same reply: remove the curve constraint after baking, and take care that baking can also bake other object animations.
- **Trade-off:** Baking turns constraints into keyframes, which increases animation data and must be redone when the constraint setup changes.
- **Sources:** [1](https://forums.armory3d.org/t/solved-why-wont-my-animation-start/5180)
- **Linked challenges:** `pairs_with` `fm_animation_clip_bound_to_wrong_root_or_clone`: Both are animation export and binding problems.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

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

### D09.1 Character reference sheets, AI turnaround consistency and likeness risk

**Nodes:** `ch_ai_turnaround_reference_anchor`, `ch_ai_turnaround_unseen_details_invented`, `ch_ai_turnaround_side_view_three_quarter`, `ch_ai_reference_roles_and_seed_limits`, `ch_ai_character_likeness_and_ip_screening`

AI turnaround consistency is mostly a reference-management problem. Guides converge on approving one master image, writing a short fixed-trait list, and comparing every view with that master instead of the previous output, because promoting a drifted output carries the change forward. Side views often come back as three-quarter views, and details the reference never shows (back of outfit, hidden accessories) get invented. Seeds help reproducibility but do not lock identity by themselves. Likeness risk is separate: platform policies restrict generating real people's likeness, lookalike characters can raise right-of-publicity questions, and storefronts ask for AI-content disclosure. The Copyright Office AI page was readable as an index, but its report PDFs were not read as text.

**Meta-thought:** Treat the approved master as the only identity source and log which traits are confirmed versus invented. Consistency advice here comes from prompt guides, not measured pass rates, so a later wave should look for practitioner threads with counted failures on hands, accessories and true profile views.

### D09.2 Auto-rigging and skin weights; D09.5 ThreadFit cloth

**Nodes:** `ch_autoweight_bone_heat_fails_on_mesh`, `ch_autoskin_weight_bleed_shoulders_armpits`, `ch_skin_weights_asymmetric_or_unnormalized`, `ch_candy_wrapper_twist_export`, `ch_clothing_shell_weights_disagree_with_body`, `ch_threadfit_cloth_layer_order_and_contact`, `ch_threadfit_unity_fixed_step_and_teleport`, `ch_threadfit_local_sleep_and_cost_reporting`, `ch_threadfit_license_split_code_and_samples`, `ch_threadfit_loose_vs_tight_clothing`

Auto-skinning fails in predictable places. Bone-heat automatic weights fail on meshes with holes, loose parts or non-manifold geometry, and weights bleed across shoulders, armpits and the pelvis so the wrong side moves. Weights can be asymmetric or not normalized, twist bones can collapse into a candy-wrapper pinch, and clothing shells can carry weights that disagree with the body underneath. A vendor benchmark reports Automatic Weights matching dominant weights on 58 of 102 Mixamo characters and 85 of 100 RigNet characters, while VHD 128 reached 75.2% dominant-weight match on Mixamo; that benchmark is vendor-run. ThreadFit is MIT code for layered cloth. Its contact notes order layers from body and shoes through fitted mid layers, skirts or trousers, overlapping tops, outer layers and ribbons, reversed where a shirt is tucked into a skirt. The reference distance field has no inside/outside sign. Unity integration expects a fixed 1/60 s step, and two independently stepped garments do not collide automatically. Local sleep needs zero measured speed plus byte-identical displacement history. The AC03 sample assets are not covered by the MIT code license.

**Meta-thought:** Skinning and cloth share one failure: the visible surface is not the surface the solver checked. Check final displayed meshes after skinning, cuffs and later corrections. ThreadFit timings posted on X (0.31 ms CPU, 2.36 ms GPU median per step, 90,000 render vertices) are author claims and were not reproduced.

### D09.4 Godot IK and procedural locomotion checks; D09.6 transitions and ozz-animation

**Nodes:** `ch_godot_skeletonik3d_migration_to_modifiers`, `ch_godot_twoboneik3d_pole_setup`, `ch_godot_twoboneik3d_end_bone_rotation`, `ch_godot_fabrik_zigzag_and_lookat_limits`, `ch_procedural_locomotion_sole_contact_acceptance`, `ch_procedural_foot_lock_contact_detection`, `ch_procedural_heel_lift_turn_and_pivot_checks`, `ch_procedural_knee_pop_and_acceleration_pose`, `ch_locomotion_animation_driven_by_input_not_motion`, `ch_crossfade_vs_inertialization_transition`, `ch_dead_blending_transition`, `ch_unity_transition_interruption_static_pose`, `ch_godot_transition_state_and_travel_teleport`, `ch_ozz_runtime_compression_and_seek`, `ch_ozz_partial_blend_inverse_mask`, `ch_ozz_additive_operand_order`

Godot 4.6 replaces deprecated SkeletonIK3D with IKModifier3D children. TwoBoneIK3D needs a pole target that is not the same node as the target, and the pole direction should not be colinear with the forward vector. Tip rotation that SkeletonIK3D could copy from the target is intentionally left to CopyTransformModifier3D. FABRIK3D zig-zags when the target is close to the root. Procedural locomotion QA should measure the boot sole, not the ankle: one sprint-then-reverse comparison reported up to 22.6 mm sole sink on the left versus 0.18 mm on the right. Lock the ground contact in world space, let the heel lift and pivot on the ball, shorten the last step before a sharp turn, lift the foot before a sideways ankle twist, and flag a knee that straightens for one frame. Drive locomotion animation from actual movement, not input, or the character runs in place against a wall. Transitions: Unity records a static pose when a transition is interrupted; Godot reports the new state as soon as a crossfade begins, and travel() teleports if no path exists. Dead blending crossfades an extrapolated source into the destination. ozz stores translations and scales as half floats and quantized rotations, seeks via I-frames (default interval 10 s), and has documented layered-blend jerks and an additive operand-order bug.

**Meta-thought:** Separate solver setup failures (pole, tip rotation, state reporting) from motion-quality failures (sole contact, lock timing, one-frame pops). The procedural checklist is a single practitioner post; the 22.6 mm and 0.18 mm figures are that comparison, not pass thresholds. Contact-label thresholds from Daniel Holden (velocity between 0.5 m/s and 0.1 m/s, height about 0.1 m) are the stronger measured source for foot locking.

### Wave 7 Rendering and animation failures (rendering_animation)

**Nodes:** `fm_web_export_renderer_not_supported_black_screen`, `fm_canvas_recreated_on_route_change_context_lost`, `fm_web_black_screen_delivery_or_hidden_canvas`, `fm_godot_web_instance_uniforms_shaders_stop`, `fm_skinned_mesh_disappears_stale_bounds`, `fm_animation_track_path_breaks_when_root_or_names_change`, `fm_animation_clip_bound_to_wrong_root_or_clone`, `fm_animation_overwritten_by_state_logic_same_frame`, `fm_retarget_rest_pose_family_mismatch`, `fm_roblox_animation_load_or_replication_context`, `fm_bevy_animation_player_binding_and_transition_control`, `fm_imported_rig_bones_move_mesh_static`, `fm_camera_not_active_or_wrong_camera_current`, `fm_camera_cull_mask_or_clear_flags_hide_scene`, `fm_camera_clip_planes_exclude_scene_scale`, `fm_retopo_joint_loops_missing_or_poles_in_deformation_zones`, `fm_normal_bake_black_or_skewed_cage_rays_colorspace`, `fm_template_sculpt_changes_vertex_count_breaks_skinning`

Most rendering and animation failures here are silent binding or selection mismatches. Animation tracks address targets by path from a root, so a renamed duplicate instance (suffix such as @88), a mixer bound to the skinned mesh instead of the glTF scene, or a plain clone of a rigged model leaves the clip driving nothing. Per-frame state logic can overwrite a one-shot animation in the same frame. Retargeting transfers motion relative to rest poses, so an A-pose source on a T-pose profile yields a T-pose idle. Roblox needs a server-created Animator in Workspace. Black screens on web often come from a renderer the platform cannot use (Godot web set to Mobile), delivery or hidden-canvas problems, or instance uniforms accumulating on web. Cameras show nothing when none is current, the cull mask excludes the scene, or clip planes exclude a large or offset model; skinned meshes vanish when deformation exceeds stale bounds. In Blender, deformation needs edge loops across joints and poles away from bends; bakes fail from colour space, ray enclosure, cage and green-channel convention.

**Meta-thought:** Checks that catch most: play every clip on two instances and compare pose changes, sample the first rendered frame for flat colour, verify the current camera and masks, and compare vertex counts and bake averages.

### Wave 11 Rendering and animation failures (rendering_animation)

**Nodes:** `fm_godot_child_bones_inherit_blender_non_inherited_scale`, `fm_imported_facial_animation_loses_small_bone_motion`, `fm_godot_ragdoll_starts_from_pose_before_skeleton_modifiers`

Import and rig failures from the harvester share one pattern: the engine plays the asset, but a rule differs from the authoring tool or an earlier pose pass is skipped. Blender bones default to not inheriting scale, exporters can drop facial bones, optimizers drop small keys, and a ragdoll starts from the pose before skeleton modifiers.

**Meta-thought:** Compare extreme poses and bone scales in the engine against the source file frame by frame, and record ragdoll bone rotations just before and after simulation starts.

### Wave 12 Rendering and animation failures (rendering_animation)

**Nodes:** `fm_chunk_border_gaps_from_combined_view_model_matrix`, `fm_noise_lattice_index_truncated_toward_zero`, `fm_procedural_mesh_black_missing_normals`, `fm_diamond_square_patches_do_not_share_edges`, `fm_tile_linear_filter_bleeds_diagonal_seams`, `fm_unity_animator_transition_waits_for_exit_time`, `fm_unity_avatar_mask_includes_spine_bends_torso`, `fm_unity_dynamic_batching_breaks_local_space_vertex_animation`, `fm_importer_drops_bones_without_vertex_weights`, `fm_unreal_root_motion_without_root_bone_snaps_back`, `fm_cloth_merged_with_character_moves_with_it`, `fm_godot_animation_scale_tracks_combined_in_parent_space`, `fm_webgl_npot_texture_black_with_default_wrap`

Procedural worlds and animation share a theme: small numeric or setup choices change results. Truncation toward zero breaks negative grid coordinates and noise near zero, matrix combination order opens chunk seams, missing normals make generated meshes black, and independent patch borders leave seams. Animation delays and distortions come from exit times, avatar masks, batching, missing root bones and merged cloth.

**Meta-thought:** Generate across negative coordinates and chunk borders, check generated mesh normals, and trigger animation transitions at several points in a clip.

### Wave 41 domain synopsis: D09

D09: Character problems split into structural rig contracts and the time at which animation settings are captured.

**Domain meta-thought (steward-D09):** Validate hierarchy and names first, then test animation settings before, during and after playback.

### Wave 41: Rig attachment, skinning and controller alignment (syn_D09_4_w41)

*D09.4 IK, Procedural Motion & Secondary Motion; synthesized for lead-D09-4 and steward-D09.*

Characters and held objects depend on exact hierarchy and naming contracts. Roblox IKControl must sit under a controller with an Animator and point to a valid chain; accessories and layered clothing depend on matching attachments and skinning choices. In VR, Babylon.js custom hands need a WebXR rig mapping, and three.js separates the grip pose used for held items from the target-ray pose used for pointing. One practitioner report says cloning a deformed GLB with SkeletonUtils fixed it; the cause is unknown, so that node remains consider but test.

**Setup conditions:** babylon (9.40.0), roblox (creator docs, January 1, 2027), threejs (r188).

**Nodes:** `ch_roblox_ikcontrol_requires_parent_animator_and_targets`, `ch_roblox_layered_clothing_autoskin_disabled_or_overriding`, `ch_roblox_accessory_attachment_name_mismatch`, `ch_babylon_custom_vr_hands_need_webxr_rig_mapping`, `ch_threejs_xr_handheld_object_on_target_ray_misaligned`, `ch_threejs_crushed_glb_fixed_by_skeletonutils_clone_trial`.

**Backlog assignments:** `D09.4-008`, `D09.4-010`, `D09.4-013`.

**Disagreements and trade-offs:** Roblox IKControl.Priority documentation appears to give conflicting advice about whether a more important control should have a higher or lower priority; the node keeps this as a caveat.

**Meta-thought:** Run a structural check on the rig before tuning animation values: parent, names, skeleton and attachment point. Most silent rig failures are structural.

**Hypotheses:** Untested: a shared rig-inspection step could validate both Roblox avatar attachments and WebXR hand bones before gameplay tests.

### Wave 41: Animation playback configuration and cached animation state (syn_D09_6_w41)

*D09.6 Animation Graphs, Blending, Retargeting & Compression; synthesized for lead-D09-6 and steward-D09.*

Animation systems capture or cache configuration, so changing a stored value later may not change what is playing. Phaser copies playback settings when an animation starts, refuses to replace an existing animation key, and cannot advance a chain while the current animation repeats forever. In three.js, grouped characters share animation bindings and must be managed through AnimationObjectGroup.

**Setup conditions:** phaser (4.3.0), threejs (r188).

**Nodes:** `ch_threejs_animation_object_group_cache_and_conflicts`, `ch_phaser_animation_state_changes_during_playback_ignored`, `ch_phaser_infinite_animation_never_starts_chained_animation`, `ch_phaser_recreating_animation_key_keeps_old_animation`.

**Backlog assignments:** `D09.6-015`.

**Meta-thought:** Decide whether a setting applies at creation, at playback start, or continuously during playback. Tests should change the setting both before and during an animation.

**Hypotheses:** Untested: the same timing distinction may explain why some physics settings take effect only after the next physics step.

### Wave 41 cross-domain links

- `ch_babylon_custom_vr_hands_need_webxr_rig_mapping` (D09) **pairs_with** `fm_babylon_webxr_hand_joint_axes_differ_from_oculus` (D18): After mapping bones, check hand joint axes.
- `ch_babylon_custom_vr_hands_need_webxr_rig_mapping` (D09) **pairs_with** `ch_babylon_webxr_hand_mesh_visibility_uses_handmesh` (D08): Control visibility through the correct hand mesh after installing a custom hand.
- `ch_threejs_xr_handheld_object_on_target_ray_misaligned` (D09) **pairs_with** `ch_threejs_webxr_group_grab_needs_attach_not_add` (D06): Use the grip and attach objects without losing their world transform.
- `ch_threejs_xr_handheld_object_on_target_ray_misaligned` (D09) **same_root_cause** `fm_threejs_positional_audio_crackles_when_xr_container_moves` (D18): XR objects must share the hierarchy of the moving rig.
- `ch_phaser_infinite_animation_never_starts_chained_animation` (D09) **pairs_with** `ch_phaser_timeline_pause_leaves_started_tweens_running` (D02): Both affect scripted sequences of animations and tweens.
- `ch_phaser_recreating_animation_key_keeps_old_animation` (D09) **pairs_with** `ch_phaser_parallel_scenes_load_same_texture_key` (D02): Both concern reusing a key that already identifies cached content.

### Wave 42 domain synopsis: D09

D09: Character problems split into structural rig contracts and the time at which animation settings are captured.

**Domain meta-thought (steward-D09):** Validate hierarchy and names first, then test animation settings before, during and after playback.

### Wave 42: Animation settings that depend on playback state or start method (syn_D09_6_w42)

*D09.6 Animation Graphs, Blending, Retargeting & Compression; synthesized for lead-D09-6 and steward-D09.*

Animation controls often work only in a certain playback state. Babylon.js goToFrame does nothing before the group starts, Phaser setRepeat only works while running and mixes apply only through Sprite.play, Roblox TimePosition can be set only while playing, and three.js repetitions do nothing in LoopOnce. Locally registered Roblox animation IDs work only in Studio.

**Setup conditions:** babylon (9.40.0), phaser (4.3.0), roblox (creator docs, January 1, 2027), threejs (r188).

**Nodes:** `ch_babylon_animationgroup_gotoframe_ignored_before_start`, `ch_phaser_animation_setrepeat_overwritten_when_not_running`, `ch_phaser_animation_mix_skipped_by_playafter`, `ch_roblox_animationtrack_timeposition_requires_playing`, `ch_threejs_animationaction_repetitions_ignored_for_looponce`, `ch_roblox_registered_animation_clip_id_studio_only`.

**Backlog assignments:** `D09.6-001`.

**Disagreements and trade-offs:** Phaser setRepeat works only while running, while other AnimationState values are snapshots taken when an animation loads; the play configuration avoids both traps.

**Meta-thought:** Test animation settings before, during and after playback, and in the published game rather than only in Studio.

**Hypotheses:** 

### Wave 42: Rig names and joint types (syn_D09_2_w42)

*D09.2 2D/3D Rigging, Skinning & Deformation Checks; synthesized for lead-D09-2 and steward-D09.*

Roblox animations match pose channels by the joint child part name, so rig part names must match animation names. Upgraded AnimationConstraint rigs expose C0, C1, Part0 and Part1 as read-only aliases, and Motor6D-only lookups miss them.

**Setup conditions:** roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_rig_part_names_must_match_animation_poses`, `ch_roblox_animationconstraint_c0_readonly_and_joint_lookup`.

**Backlog assignments:** `D09.2-001`.

**Meta-thought:** Validate rig structure and names before debugging animation playback.

**Hypotheses:** 

### Wave 42 cross-domain links


### Wave 43 domain synopsis: D09

D09: Animation and rig changes fail when loop flags, security, graph input lists, dependent scales, constraint modes or freeze flags do not match.

**Domain meta-thought (steward-D09):** Check playback flags, caller security, graph inputs, dependent scales, assembly state and update freezes before rewriting animation assets.

### Wave 43: Animation playback, graph inputs and morph updates that do not take effect (syn_D09_6_w43)

*D09.6 Animation Graphs, Blending, Retargeting & Compression; synthesized for lead-D09-6 and steward-D09.*

Animation systems skip work when a playback flag, security level, input list or freeze flag is set differently than expected. Roblox AnimationPlayer.Ended fires only when Loop is false, and Loop defaults to true. Animator:StepAnimations needs Plugin-level security. An animation graph connection whose pin is missing from the node's ordered input list never plays on AddNode or SubtractNode. three.js does not support InterpolateSmooth on quaternion tracks. Babylon.js morph target changes are not applied while areUpdatesFrozen is true.

**Setup conditions:** babylon (9.40.0), roblox (creator docs, January 1, 2027), threejs (r188).

**Nodes:** `ch_roblox_animationplayer_ended_not_fired_while_looping`, `ch_roblox_animator_stepanimations_plugin_security_only`, `ch_roblox_animation_graph_connection_pin_missing_from_list`, `ch_threejs_quaternion_keyframe_track_interpolatesmooth_unsupported`, `ch_babylon_morph_target_updates_frozen_not_applied`.

**Backlog assignments:** `D09.6-017`.

**Meta-thought:** When an animation does not finish, fire or update, check loop flags, caller security, graph input lists and freeze state before rewriting the animation.

**Hypotheses:** 

### Wave 43: Rig proportions controlled by another scale (syn_D09_2_w43)

*D09.2 2D/3D Rigging, Skinning & Deformation Checks; synthesized for lead-D09-2 and steward-D09.*

HumanoidDescription.ProportionScale has no effect while BodyTypeScale is 0, so proportion changes on a classic body type are invisible.

**Setup conditions:** roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_proportionscale_ignored_when_bodytypescale_zero`.

**Backlog assignments:** `D09.2-012`.

**Meta-thought:** Check dependent scale values before tuning a rig proportion.

**Hypotheses:** 

### Wave 43: Physics-driven joints that oscillate or skip velocities (syn_D09_4_w43)

*D09.4 IK, Procedural Motion & Secondary Motion; synthesized for lead-D09-4 and steward-D09.*

AnimationConstraint damping only applies when IsKinematic is false, and a root joint of a multi-body chain can still oscillate at critical damping because it does not see the downstream mass. Animator:ApplyJointVelocities skips joints whose parts are still in the same assembly and does not remove the joints itself.

**Setup conditions:** roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_animationconstraint_root_low_frequency_oscillation`, `ch_roblox_applyjointvelocities_skipped_while_joints_connected`.

**Backlog assignments:** `D09.4-014`.

**Meta-thought:** For physics-driven animation, confirm the constraint mode and assembly state before tuning gains.

**Hypotheses:** 

### Wave 43 cross-domain links

- `ch_roblox_animationplayer_ended_not_fired_while_looping` (D09) **same_root_cause** `ch_roblox_sound_ended_not_fired_for_looped_or_stopped_sounds` (D08): Looped playback never reaches the ended state on its own.
- `ch_threejs_quaternion_keyframe_track_interpolatesmooth_unsupported` (D09) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_roblox_applyjointvelocities_skipped_while_joints_connected` (D09) **pairs_with** `ch_ragdoll_explosion_jitter_guards` (D06): Ragdoll transitions depend on joint state and velocities.

### Wave 44 domain synopsis: D09

D09: Character appearance and animation changes fail when rules apply only at spawn, when deformation data is cached, or when animation edits receive the wrong frames or options.

**Domain meta-thought (steward-D09):** Test character changes at spawn and during play, and compare sampled animation results with the intended poses.

### Wave 44: Avatar rig and description rules (syn_D09_2_w44)

*D09.2 2D/3D Rigging, Skinning & Deformation Checks; synthesized for lead-D09-2 and steward-D09.*

Roblox chooses the rig type when a character spawns, so changing between R6 and R15 requires a new character. UseAvatarSettings determines which avatar rules apply and behaves differently depending on the loading method. GraphicTShirt requires a T-Shirt asset.

**Setup conditions:** roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_apply_avatar_rules_cannot_change_existing_rig_type`, `ch_roblox_humanoiddescription_useavatarsettings_changes_which_rules_apply`, `ch_roblox_graphictshirt_requires_tshirt_asset`.

**Backlog assignments:** `D09.2-013`.

**Meta-thought:** Test avatar changes through each loading or spawning method the game actually uses.

**Hypotheses:** Consider but test: Applying the same avatar description through every loading method in an automated test could prevent appearance regressions. Test: introduce a deliberately incorrect UseAvatarSettings value and see whether the comparison fails.

### Wave 44: IK and deformation data that differ from stored or counted values (syn_D09_4_w44)

*D09.4 IK, Procedural Motion & Secondary Motion; synthesized for lead-D09-4 and steward-D09.*

Roblox IKControl:GetChainCount() counts segments, which is one fewer than the number of nodes. three.js WebGLRenderer caches morph attribute data after rendering, so later edits to that data need a new geometry.

**Setup conditions:** roblox (creator docs, January 1, 2027), threejs (r188).

**Nodes:** `ch_roblox_ikcontrol_getchaincount_off_by_one`, `ch_threejs_morph_attribute_data_stale_after_first_render`.

**Backlog assignments:** `D09.4-015`.

**Meta-thought:** Compare the value stored by the program with the data the solver or renderer actually uses.

**Hypotheses:** Consider but test: A debug overlay showing every IK node and the time morph geometry was last replaced could make these errors easier to diagnose. Test: enable it for a valid character and for intentionally broken characters.

### Wave 44: Animation edits and playback options with implicit timing rules (syn_D09_6_w44)

*D09.6 Animation Graphs, Blending, Retargeting & Compression; synthesized for lead-D09-6 and steward-D09.*

three.js KeyframeTrack.trim() keeps only existing keys inside the range and preserves their original times. Phaser stopOnFrame() requires the exact AnimationFrame object. Babylon.js ignores directionSnapAngle when extracting lateral root motion.

**Setup conditions:** babylon (9.40.0), phaser (4.3.0), threejs (r188).

**Nodes:** `ch_threejs_keyframetrack_trim_drops_boundary_keys_and_keeps_times`, `ch_phaser_stoponframe_requires_exact_animation_frame_object`, `ch_babylon_rootmotion_direction_snap_ignored_with_lateral_extraction`.

**Backlog assignments:** `D09.6-018`.

**Meta-thought:** Verify animation edits against sampled poses and exact frame objects, and check which extraction options disable other options.

**Hypotheses:** Consider but test: Sampling extracted animation clips at their boundaries during export could detect lost poses. Test: export clips with cuts both on and between keyframes and compare boundary samples.

### Wave 44 cross-domain links

- `ch_roblox_apply_avatar_rules_cannot_change_existing_rig_type` (D09) **pairs_with** `ch_roblox_starterplayer_defaults_apply_only_to_future_spawns` (D02): Some character settings apply only when spawning.
- `ch_roblox_apply_avatar_rules_cannot_change_existing_rig_type` (D09) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_roblox_graphictshirt_requires_tshirt_asset` (D09) **pairs_with** `ch_roblox_playerownsasset_inventory_visibility_and_wrong_item_types` (D16): Roblox asset types are not interchangeable.
- `ch_roblox_ikcontrol_getchaincount_off_by_one` (D09) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_threejs_morph_attribute_data_stale_after_first_render` (D09) **pairs_with** `ch_threejs_bufferattribute_usage_fixed_after_first_upload` (D13): Both involve geometry data fixed at first upload.
- `ch_threejs_morph_attribute_data_stale_after_first_render` (D09) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_threejs_keyframetrack_trim_drops_boundary_keys_and_keeps_times` (D09) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_phaser_stoponframe_requires_exact_animation_frame_object` (D09) **pairs_with** `ch_phaser_arcade_image_cannot_play_sprite_animations` (D03): Both concern Phaser frame animation behavior.
- `ch_babylon_rootmotion_direction_snap_ignored_with_lateral_extraction` (D09) **pairs_with** `ch_babylon_ray_intersectsbox_ignores_ray_length` (D03): Movement direction and attack range both affect gameplay positioning.

### Wave 45 domain synopsis: D09

D09: Animation and deformation results can omit rotation, skip nodes, share source data, or stay on one client.

**Domain meta-thought (steward-D09):** Compare the resulting pose or rig with the input, and check where animation data is stored and who receives it.

### Wave 45: Deformation and skeleton construction that skip part of the input (syn_D09_2_w45)

*D09.2 2D/3D Rigging, Skinning & Deformation Checks; synthesized for lead-D09-2 and steward-D09.*

Roblox WrapDeformer:GetDeformedCFrameAsync() changes the position of the input CFrame but keeps its rotation. Babylon.js skeleton creation from a TransformNode hierarchy skips nodes without a rotation quaternion or nodes that are not TransformNodes.

**Setup conditions:** babylon (9.40.0), roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_wrapdeformer_deformed_cframe_changes_position_only`, `ch_babylon_skeleton_from_transformnode_hierarchy_skips_nodes`.

**Backlog assignments:** `D09.2-014`.

**Meta-thought:** Compare the constructed rig or deformed result with the input, including rotation and skipped nodes.

**Hypotheses:** 

### Wave 45: Root motion clips that share source animations (syn_D09_3_w45)

*D09.3 Locomotion, Root Motion & Foot-Slide; synthesized for lead-D09-3 and steward-D09.*

A Babylon.js RootMotionClip clones the source AnimationGroup without cloning animations, so animations the extraction does not rewrite are shared with the source unless cloneAnimations is true.

**Setup conditions:** babylon (9.40.0).

**Nodes:** `ch_babylon_rootmotionclip_inplace_group_shares_source_animations`.

**Backlog assignments:** `D09.3-011`.

**Meta-thought:** Treat derived animation groups as possibly sharing data with their source before editing them.

**Hypotheses:** 

### Wave 45: Procedural joint transforms that stay local (syn_D09_4_w45)

*D09.4 IK, Procedural Motion & Secondary Motion; synthesized for lead-D09-4 and steward-D09.*

Roblox procedural animation written to joint Transform does not replicate; Motor6D.Transform and Bone.Transform are marked NotReplicated.

**Setup conditions:** roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_procedural_transform_does_not_replicate`.

**Backlog assignments:** `D09.4-016`.

**Meta-thought:** Run procedural pose code on every client that must see it, or replicate the inputs instead of the resulting transforms.

**Hypotheses:** 

### Wave 45: Animation playback, retargeting and track queries (syn_D09_6_w45)

*D09.6 Animation Graphs, Blending, Retargeting & Compression; synthesized for lead-D09-6 and steward-D09.*

Animation helpers have conditions on their inputs and timing. Babylon.js AnimatorAvatar retargeting requires a source that animates TransformNodes. three.js clampWhenFinished holds the last frame only when the action finishes naturally, not when it is interrupted. A Phaser animation delay shows the previous frame unless showBeforeDelay is set. Roblox AnimationController:GetPlayingAnimationTracks() omits loaded tracks that are not playing.

**Setup conditions:** babylon (9.40.0), phaser (4.3.0), roblox (creator docs, January 1, 2027), threejs (r188).

**Nodes:** `ch_babylon_animatoravatar_retarget_requires_transformnode_source`, `ch_threejs_clampwhenfinished_no_effect_when_action_interrupted`, `ch_phaser_animation_delay_shows_previous_frame_unless_showbeforedelay`, `ch_roblox_animationcontroller_playing_tracks_omits_loaded_tracks`.

**Backlog assignments:** `D09.6-019`.

**Meta-thought:** Check the source type, the way playback ended, and whether a query returns loaded or playing tracks.

**Hypotheses:** 

### Wave 45 cross-domain links

- `ch_roblox_procedural_transform_does_not_replicate` (D09) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_threejs_clampwhenfinished_no_effect_when_action_interrupted` (D09) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.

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
- `ch_ai_character_likeness_and_ip_screening` (D09) **pairs_with** `ch_asset_license_cc_gpl_traps` (D15): 
- `ch_ai_character_likeness_and_ip_screening` (D09) **pairs_with** `ch_reference_game_ip_boundaries` (D01): 
- `ch_threadfit_license_split_code_and_samples` (D09) **pairs_with** `ch_asset_license_cc_gpl_traps` (D15): 
- `fm_imported_rig_bones_move_mesh_static` (D09) **pairs_with** `fm_blender_fbx_leaf_bones_bone_axes_root` (D04): Other Blender export settings that break rigs.
- `fm_particle_visibility_bounds_cull_effect` (D10) **pairs_with** `fm_skinned_mesh_disappears_stale_bounds` (D09): Bounds that are smaller than the visible content cull it.
- `fm_retopo_joint_loops_missing_or_poles_in_deformation_zones` (D08) **pairs_with** `ch_autoweight_bone_heat_fails_on_mesh` (D09): Clean topology also helps automatic weights.
- `fm_retopo_joint_loops_missing_or_poles_in_deformation_zones` (D08) **pairs_with** `ch_candy_wrapper_twist_export` (D09): Twist deformation needs loops and weights spread along the limb.
- `fm_roblox_hipheight_restore_sunk_character` (D06) **pairs_with** `fm_roblox_procedural_pose_ignored_on_animationconstraint_rigs` (D09): Crawl pose implementation.
- `fm_template_sculpt_changes_vertex_count_breaks_skinning` (D09) **pairs_with** `fm_retopo_joint_loops_missing_or_poles_in_deformation_zones` (D08): Edge flow at deformation zones matters for both new and modified characters.
- `fm_unity_animation_event_only_highest_blend_weight` (D09) **pairs_with** `ch_hitbox_activation_frame_event_data` (D06): Event-driven hit windows.
- `fm_unity_animator_culled_stops_offscreen_logic` (D09) **trades_off_against** `ch_unity_low_level_animation_crowd` (D13): Culling saves crowd cost but can stop gameplay animation.
- `fm_unreal_lod_popping_silhouette_snap` (D08) **pairs_with** `ch_skeletal_lod_animation_budget` (D09): LOD transitions for animated characters.
- `fm_godot_child_bones_inherit_blender_non_inherited_scale` (D09) **same_root_cause** `fm_blender_fbx_armature_scale_100` (D04): Both are Blender-to-engine rig scale mismatches; here the mismatch is per-bone scale inheritance rather than armature scale.
- `fm_unity_dynamic_batching_breaks_local_space_vertex_animation` (D09) **same_root_cause** `fm_static_batch_split_by_material_lightmap_scale_or_limit` (D13): Both concern Unity batching changing how objects are rendered.
- `fm_unreal_root_motion_without_root_bone_snaps_back` (D09) **same_root_cause** `fm_blender_fbx_leaf_bones_bone_axes_root` (D04): Both are rig export problems caused by the root or bone hierarchy not matching what the engine expects.
- `fm_animation_restarted_every_frame_shows_first_frame` (D09) **same_root_cause** `fm_sound_restarted_every_frame_inaudible` (D10): Same mechanism: restarting playback every frame keeps it at the start.
- `fm_godot_animated_texture_does_not_support_atlas_frames` (D09) **pairs_with** `fm_sprite_atlas_late_binding_not_supplied` (D08): Both concern atlas textures.
- `fm_godot_else_after_separate_ifs_runs_for_earlier_branch` (D05) **same_root_cause** `fm_animation_overwritten_by_state_logic_same_frame` (D09): Both end with the wrong animation because of how movement logic chooses animations.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_character_consistency`, `qr_rig_animation_check` (Triggers A, B, C).
- **Detailed References:** [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md)

### Wave 15 challenge nodes (9)

Merged from the Wave 15 research streams (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **A glTF exported from Blender arrives in Godot with an old texture file name** (`fm_godot_gltf_export_uses_old_baked_texture_name`; engine godot; platforms web, pc, mobile; code type gdscript; game types any)
  - Symptom: I renamed and rebaked a texture, but the exported glTF still references the old texture name.
  - Fix: The new bake was not saved under the new name, so the old baked image was still the one linked to the material and exported. Save the new bake with the new file name, reassign it in the material, and check the image name in the material before export.
  - Root cause: An export follows the image the material actually references, not the name the artist intended, so an unsaved or unassigned bake leaves the old reference.
  - Self-check (build): List image references in the exported glTF and compare them with the intended texture files. Pass when: Every referenced image is the intended, newly saved texture.
  - Sources: https://forum.godotengine.org/t/incorrect-asset-file-name-is-being-exported-with-gltf-from-blender-to-godot/147190
- **GPU skinning works on one mobile platform but deforms characters wrongly on some Android devices** (`fm_android_gpu_skinning_nonconstant_uniform_index`; engine core; platforms mobile; code type unknown; game types any)
  - Symptom: Skinned characters look right on iOS, but on some Android devices they collapse or use the wrong bones.
  - Fix: Some Android GPUs, notably a 2013 tablet GPU in the report, do not support indexing uniform arrays with non-constant indices in the vertex shader, and bones[index] is evaluated as bones[0]; the shader still compiles. Store bone matrices as an array of vec4, four vec4 per matrix, and build each matrix from four consecutive vec4 entries selected by the bone index, or use a supported indexing path for the target devices. Test skinning on real low-end Android devices.
  - Root cause: Older mobile shader hardware can restrict dynamic indexing of uniform arrays, and a shader that compiles can still read the wrong element.
  - Self-check (runtime): Render a skinned character on low-end Android devices and compare bone deformation with a reference device. Pass when: The character deforms the same way on every tested device.
  - Sources: https://gamedev.stackexchange.com/q/77854
- **A sprite jumps sideways when an animation switches to wider frames** (`ch_variable_width_spritesheet_per_frame_pivot`; engine core; platforms web, pc, mobile, console; code type unknown; game types platformer)
  - Symptom: My character slides or jumps when the attack animation uses wider frames than the idle pose.
  - Fix: For frames of different sizes, give each frame its own pivot, the point inside the frame that is placed at the draw position. For a platformer, a good pivot is at the bottom between the feet. Example: idle frames 32x64 and attack frames 64x64 can share pivot 16:64 for right-facing frames, while left-facing attack frames need a pivot that draws the wider frame further left.
  - Root cause: Drawing frames by a fixed corner makes the visible character shift when frame size changes; a per-frame pivot anchors the character.
  - Self-check (runtime): Play each animation and track the feet position of the character across frame changes. Pass when: The feet stay at the same position when frame size changes.
  - Sources: https://gamedev.stackexchange.com/q/197769
- **Programmatic animation retargeting produces wrong rotations even though the formula looks right** (`fm_retarget_rotation_matrices_not_orthonormal`; engine core; platforms web, pc, mobile, console; code type unknown; game types any)
  - Symptom: My retargeting code multiplies source rotations by the inverse target rest rotation, but the result is distorted.
  - Fix: Check numerical stability before changing the formula. In the reported case the approach was correct, but the rotation matrices had drifted from orthonormal; after orthonormalizing them before retargeting, source * inverse(target) worked. Retargeting still needs more than this step, such as bone mapping and proportions.
  - Root cause: Repeated matrix operations accumulate floating-point error, so rotations stop being pure rotations and inverse-based retargeting distorts.
  - Self-check (measure): Check that each rotation matrix used in retargeting is orthonormal within a small tolerance. Pass when: Every rotation matrix is orthonormal within tolerance, and retargeted poses match the source.
  - Sources: https://gamedev.stackexchange.com/q/27058
- **Sound effects play out of sync with sprite animation frames** (`ch_sync_sound_effects_to_animation_events`; engine core; platforms web, pc, mobile, console; code type unknown; game types any)
  - Symptom: The hit or footstep sound plays too early or too late compared with the animation.
  - Fix: Drive sounds from events instead of guessed delays. Gameplay events such as a spell starting or a hit landing trigger their sounds; a projectile impact sound plays when the projectile reaches the target. When a sound must follow a specific animation frame regardless of real-time frame rate, schedule a callback for that animation tick or frame.
  - Root cause: Timers measured in real time drift from animation frames when frame rate or playback speed changes, while frame events stay tied to the animation.
  - Self-check (measure): Record animation frame and sound start times across different frame rates. Pass when: Each sound starts on its intended animation frame at every tested frame rate.
  - Sources: https://gamedev.stackexchange.com/q/66602
- **A projectile appears before or after the firing animation shows the release** (`ch_animation_event_releases_projectile_on_frame`; engine core; platforms web, pc, mobile, console; code type unknown; game types any)
  - Symptom: The bullet leaves the gun at the wrong moment in the firing animation.
  - Fix: Store animation metadata with the frames: frame count, loop flag, playback rate, and named events with a frame and optional parameters. Define an event such as bulletLeavesGun on the release frame, and spawn the projectile when playback reaches that event instead of using a hard-coded duration.
  - Root cause: A hard-coded delay assumes a fixed animation speed, while an event tied to a frame follows the animation.
  - Self-check (runtime): Play the firing animation at different speeds and record the frame on which the projectile spawns. Pass when: The projectile spawns on the release frame at every speed.
  - Sources: https://gamedev.stackexchange.com/q/18113
- **Roblox footsteps or other effects are not timed to the animation** (`ch_roblox_animation_event_markers_for_timed_effects`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: I want a sound or effect to happen at a specific point in a Roblox animation.
  - Fix: Add event markers on the animation timeline in the Animation Editor (enable Show Animation Events in the timeline settings, then add a named event and optional parameter). At run time, load the animation on the Animator and connect to AnimationTrack:GetMarkerReachedSignal with the marker name, then play the sound or effect in that handler.
  - Root cause: Effects timed by delays drift from animation playback, while markers stored in the animation fire at the authored frame.
  - Self-check (runtime): Play the animation and record when each marker signal fires relative to the animation frame. Pass when: Each effect fires at its marker frame.
  - Sources: https://create.roblox.com/docs/animation/events
- **In the three.js editor, clicking near a skinned model always selects it** (`fm_threejs_editor_picker_occludes_skinned_mesh_selection`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: Models with bones and animation get selected even when I click somewhere else nearby.
  - Fix: The editor used a picker object for skeletons, and for a skinned mesh that picker covered too large an area. Skinned meshes and skeleton helpers can be raycast directly, so the picker is not needed for them. Use a three.js version that includes the editor fix, or raycast the skinned mesh directly in custom editors.
  - Root cause: A picking proxy that does not follow the deformed mesh can cover a larger area than the visible model.
  - Self-check (runtime): Click near skinned models in the editor and check which object is selected. Pass when: Only the object under the pointer is selected.
  - Sources: https://github.com/mrdoob/three.js/issues/25859
- **Godot BoneMap retargeting rotates meshes attached to a skeleton that are not skinned** (`fm_godot_bonemap_retarget_rotates_unskinned_attached_mesh`; engine godot; platforms web, pc, mobile; code type gdscript; game types any)
  - Symptom: After retargeting with a BoneMap, rigid meshes attached to bones face the wrong way.
  - Fix: Retargeting adjusted skinned meshes but not meshes attached through BoneAttachment3D on a skeleton that is not skinned. Use a Godot version that adjusts BoneAttachment3D children during the rest fixer, or correct the attached node transforms after import.
  - Root cause: Retargeting changes bone rest orientations, and attached nodes that are not skinned must be adjusted to match or they keep the old orientation.
  - Self-check (runtime): Import a model with rigid meshes attached to bones and apply retargeting. Pass when: Attached meshes keep the expected orientation.
  - Sources: https://github.com/godotengine/godot/issues/76891

### Wave 16 challenge nodes (2)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Cocos Creator Spine crashes on Android when this._skeleton.data is accessed directly** (`fm_cocos_spine_skeleton_data_access_crashes_jsb`; engine cocos; platforms mobile; code type js_ts; game types any)
  - Symptom: An Android build with many Spine animations crashes after running for a while.
  - Fix: Use this.skeletonData.getRuntimeData() in TypeScript instead of reading this._skeleton.data directly.
  - Root cause: Reaching into a native binding object converts a raw pointer that may already be freed.
  - Self-check (static): Search project scripts for direct _skeleton.data access. Pass when: No direct access remains.
  - Sources: https://forum.cocos.org/t/topic/171562
- **Sprite animation skips its first frames when triggered** (`fm_animation_frame_index_from_wall_clock_skips_frames`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: A triggered sprite animation starts partway through and skips frames.
  - Fix: Store a timestamp when the animation starts and compute the frame index from the time elapsed since that timestamp.
  - Root cause: Indexing an animation by absolute wall-clock time starts it at an arbitrary frame.
  - Self-check (runtime): Trigger the animation at random times and record the first frame shown. Pass when: The first frame is always frame 0.
  - Sources: https://gamedev.stackexchange.com/q/37709

### Wave 17 challenge nodes (1)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Cocos2d animation crashes with unrecognized selector rect sent to a string** (`fm_cocos2d_animation_frames_are_strings_unrecognized_selector`; engine cocos; platforms mobile; code type swift_objc; game types any)
  - Symptom: Creating a CCAnimation crashes with an unrecognized selector message naming rect and a string object.
  - Fix: Fill the frames array with CCSpriteFrame objects, for example loaded through CCSpriteFrameCache from a sprite sheet, instead of file name strings, before calling animationWithFrames.
  - Root cause: The array passed to CCAnimation animationWithFrames held NSString file names instead of CCSpriteFrame objects.
  - Self-check (runtime): Start the animation and watch the console. Pass when: The animation plays with no unrecognized selector error.
  - Sources: https://gamedev.stackexchange.com/q/23245

### Wave 19 challenge nodes (1)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **WebGL GPU skinning distorts the mesh** (`fm_webgl_gpu_skinning_distorted_unapplied_blender_transforms`; engine webgl; platforms web, mobile; code type js_ts, glsl_hlsl_wgsl; game types any)
  - Symptom: Matrix palette skinning on the GPU deforms the mesh incorrectly although the algorithm looks right.
  - Fix: In Blender, apply rotation, location and scale to the mesh and the armature before export so both are in the same scale.
  - Root cause: Unapplied object transforms made the mesh twice as large as the armature expected.
  - Self-check (runtime): Draw the bone wireframe over the mesh, then animate. Pass when: Bones match the mesh size and deformation looks correct.
  - Sources: https://gamedev.stackexchange.com/q/74415

### Wave 21 challenge nodes (12)

Added by Wave 21 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Roblox Studio drops bone influences beyond four per vertex** (`fm_roblox_skinning_more_than_four_bone_influences_per_vertex`; engine roblox; platforms roblox; code type none; game types any)
  - Symptom: A rigged character deforms wrongly in Roblox Studio because some vertices were weighted to more than four bones.
  - Fix: Studio supports at most 4 bones influencing any single vertex. Limit weights to four per vertex before export, and keep Auto Normalize on if weights are edited by hand.
  - Root cause: The Studio skinning limit is four influences per vertex, so extra influences are not kept.
  - Self-check (build): Check the maximum number of bone influences per vertex in the exported rig. Pass when: No vertex has more than 4 influences.
  - Sources: https://create.roblox.com/docs/art/modeling/skin-a-humanoid-model
- **Roblox drops skin weights on Root or HumanoidRootNode when importing** (`fm_roblox_weights_on_root_or_humanoidrootnode_dropped_on_import`; engine roblox; platforms roblox; code type none; game types any)
  - Symptom: Parts of a humanoid mesh lose their weighting after import into Studio.
  - Fix: Do not apply influences on the Root or HumanoidRootNode parent bones in a humanoid rig. Any influences added there are dropped when importing into Studio. Weight those vertices to deforming bones instead.
  - Root cause: Studio ignores skin influences on the Root and HumanoidRootNode bones during import.
  - Self-check (build): Import the rig and compare vertex weights with the source file. Pass when: No vertex depends on Root or HumanoidRootNode weights.
  - Sources: https://create.roblox.com/docs/art/modeling/skin-a-humanoid-model
- **Roblox procedural animation offsets stack on throttled frames or rebuild the rig** (`fm_roblox_procedural_animation_offset_stacks_on_throttled_frames`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A procedural offset added to a character's joints drifts over time, or the rig rebuilds every frame.
  - Fix: These techniques need Workspace.UseFixedSimulation enabled, because BindToSimulation is only available then. Write offsets only to AnimationConstraint.Transform, or Motor6D.Transform on legacy rigs, and never change Attachment.CFrame every frame, because attachments define the skeleton used for retargeting and moving them forces a rig rebuild. Apply the offset inside BindToSimulation, after the Animator writes the pose. Skip applying it when Animator.EvaluationThrottled is true, because the Animator does not rewrite Transform on those frames and the offset would stack. Multiply the offset onto the pose, and keep the offset in a script variable rather than reading it back from Transform.
  - Root cause: On throttled frames Transform keeps the previous offset, so adding another offset accumulates it.
  - Self-check (runtime): Run the procedural animation while the character is far away so evaluation is throttled. Pass when: The pose does not drift over time.
  - Sources: https://create.roblox.com/docs/animation/procedural-animation
- **Roblox animation saved in ServerStorage is not available to clients** (`fm_roblox_animation_saved_in_serverstorage_not_visible_to_clients`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A locally saved animation works on the server but clients cannot load it.
  - Fix: Animation Editor saves store the KeyframeSequence locally in ServerStorage, which does not replicate. Normally the game should reference a published animation. If local data is needed, read it through the ObjectValue in the rig's AnimSaves folder, and if clients need it, move the KeyframeSequence or CurveAnimation and its descendants to ReplicatedStorage.
  - Root cause: ServerStorage is server-only, so local animation saves are not sent to clients.
  - Self-check (runtime): Try to load the saved animation from a client. Pass when: The client can load the animation.
  - Sources: https://create.roblox.com/docs/animation/editor
- **Armory loses all animations after hiding a collection or using local view in Blender** (`fm_armory_hiding_collections_or_local_view_loses_animations`; engine armory; platforms pc; code type haxe; game types any)
  - Symptom: Hiding a collection, or isolating an object with Toggle Local View, and then playing the Armory game makes animations disappear, and they do not return after visibility is restored.
  - Fix: Update Armory to a version that includes pull request 2750. Until then, make all animated objects and collections visible before playing.
  - Root cause: Export skipped hidden objects, and the exported animation data was overwritten without them.
  - Self-check (runtime): Hide a collection, play, unhide it, and play again. Pass when: Animations play after visibility is restored.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2659, https://github.com/armory3d/armory_legacy/pull/2750
- **Armory HTML5 bone animations crash when a canvas trait changes the canvas in notifyOnInit** (`fm_armory_html5_bone_animation_crash_canvas_trait_in_notifyoninit`; engine armory; platforms web; code type haxe; game types any)
  - Symptom: HTML5 projects with bone animations crash with a JavaScript error and all animations stop.
  - Fix: The reporter fixed it by moving the canvas manipulation code from notifyOnInit to canvas notifyOnReady. A change in trait initialization order made the problem visible. Turning off Armory Exporter minify gives a more readable error.
  - Root cause: The canvas trait changed the canvas before it was ready, which broke later bone animation setup.
  - Self-check (runtime): Run the HTML5 build with bone animations and the canvas trait. Pass when: Animations play without errors.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2554
- **Unity Netcode NetworkAnimator trigger on a non-base layer skips transition duration on remote clients** (`fm_unity_ngo_networkanimator_trigger_on_other_layer_ignores_transition`; engine unity_ngo; platforms pc, mobile, console, vr; code type csharp; game types multiplayer)
  - Symptom: With an owner-authoritative NetworkAnimator, a trigger animation on a second Animator layer plays instantly on remote clients, ignoring the transition duration, such as 0.1 seconds.
  - Fix: Unity support found two problems in the project: it used the server-authoritative NetworkAnimator while the game used owner authority, and it called Animator.SetTrigger instead of NetworkAnimator.SetTrigger. Use the NetworkAnimator version that matches the authority model, and trigger through NetworkAnimator.
  - Root cause: The trigger was not sent through the NetworkAnimator, so remote clients did not replay the transition.
  - Self-check (runtime): Trigger the animation on the owner and watch a remote client. Pass when: Remote clients show the same transition duration.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3492
- **Unity Netcode NetworkAnimator resets Float parameters** (`fm_unity_ngo_networkanimator_overwrites_float_parameters`; engine unity_ngo; platforms pc, mobile, console, vr; code type csharp; game types multiplayer)
  - Symptom: NetworkAnimator changes Float parameter values in the Animator, so a value set to 0 does not stay 0.
  - Fix: Update Netcode to a version that includes pull request 3586. A reporter's workaround was to set the value again on the next frame, which kept it.
  - Root cause: NetworkAnimator reapplied stored parameter values over the current ones.
  - Self-check (runtime): Set a Float parameter and watch it over several frames on all peers. Pass when: The value stays as set.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3530, https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/pull/3586
- **Unity Netcode NetworkTransform Teleport can fail because the teleport flag is reset** (`fm_unity_ngo_networktransform_teleport_cancelled_next_frame`; engine unity_ngo; platforms pc, mobile, console, vr; code type csharp; game types multiplayer)
  - Symptom: Calling Teleport on an owner-authoritative NetworkTransform in local space, or re-parenting right after spawn, leaves the object at the wrong world position on other peers.
  - Fix: Update Netcode to a version that includes pull request 3664, which fixed this and the related re-parent issues 3645 and 3653.
  - Root cause: On the spawn frame, a local-space state check set IsTeleportingNextFrame back to false, so a Teleport on the same frame was sent as normal interpolated movement.
  - Self-check (runtime): Spawn an owner-authoritative object and teleport it on the same frame, then compare positions on other peers. Pass when: Other peers show the teleported position without sliding.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3646, https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/pull/3664
- **glTF file with accessor bufferView of -1 fails to import** (`fm_gltf_accessor_bufferview_minus_one_fails_import`; engine blender; platforms pc; code type none; game types any)
  - Symptom: Importing a glTF file exported from a Unity glTF exporter fails.
  - Fix: Accessors 9 to 12 had bufferView set to -1. The glTF 2.0 specification requires bufferView to be a non-negative number or left out. As a temporary fix, delete those -1 properties, or remove any negative bufferView from accessors with a script. The same model also had a submesh with 0 vertices, which caused an error when dragged into the scene; that was fixed in Cocos Creator 1.2.
  - Root cause: An exporter wrote -1 instead of leaving out bufferView, which breaks the glTF specification.
  - Self-check (build): Validate the glTF file and import it. Pass when: The validator reports no negative bufferView and the import succeeds.
  - Sources: https://forum.cocos.org/t/gltf/95628
- **Root motion from a Blender FBX loops in place or moves the wrong way in Unity** (`ch_blender_fbx_root_motion_based_upon_original`; engine blender; platforms pc; code type none; game types any)
  - Symptom: An animation exported from Blender as FBX loops in place or moves opposite to the root bone when root motion is used in Unity.
  - Fix: In the FBX import settings, open the Rig tab and choose the root bone as Root node. Then on the Animations tab, for each clip, check Loop Time, uncheck Loop Pose, uncheck all Bake options, and set every Root Transform Based Upon dropdown to Original. Some were set to Root Node Rotation, which caused the problem.
  - Root cause: A Root Transform setting based on the root node rotation changed how the root movement was applied.
  - Self-check (runtime): Play the clip with root motion enabled. Pass when: The object moves in the root bone's direction and keeps its new position.
  - Sources: https://gamedev.stackexchange.com/q/96412
- **Three.js skinned mesh bone data read before rendering lags one frame** (`fm_threejs_skinned_mesh_bone_texture_read_before_render_lags_one_frame`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: Particles driven by a render target of skinned vertex positions follow the skinned mesh one frame late.
  - Fix: The bone texture is updated when the scene renders, not when the animation mixer updates. Upload the skinning attributes to the custom shader inside the source skinned mesh's onBeforeRender callback instead of right after animationMixer.update.
  - Root cause: Bone matrices are refreshed during rendering, so reading them earlier gives the previous frame.
  - Self-check (runtime): Compare particle positions with the skinned vertices each frame. Pass when: Particles stay on the vertices with no frame delay.
  - Sources: https://discourse.threejs.org/t/skinned-mesh-related-bone-bind-matrices-update-timing/34

### Wave 23 challenge nodes (12)

Added by Wave 23 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **VR arm pops or locks straight when the hand reaches far** (`ch_xr_arm_ik_shoulder_follows_reach_before_full_extension`; engine godot; platforms vr, pc; code type gdscript; game types vr_interaction)
  - Symptom: In a VR arm IK rig the elbow pops or the arm snaps straight as the hand approaches full reach, because the shoulder stays fixed until the hand is past the arm's length.
  - Fix: Let the shoulder (the clavicle, if the model has one) start following the reach before full extension. In the measured fix the shoulder started following at 0.84 of the arm length instead of 1.01, and lifted 0.051 m with the hand overhead. Exposed amounts were shoulder_raise 0.04 m and shoulder_reach 0.03 m. Add reach softness (reach_softness 0.05): from 1 - softness of full reach the solved distance approaches full extension exponentially and the bones stretch by what is missing, so the elbow never snaps straight. The additions are vector math with no allocations; arm-only cost for two arms was 288 us versus 307 us before, within noise.
  - Root cause: A two-bone chain with a fixed shoulder has no freedom left at full extension, so small hand moves near the limit swing the elbow or force a snap.
  - Self-check (runtime): Move the hands along reach paths and record elbow sideways motion per 5 mm of reach near full extension. Pass when: Elbow sideways motion per 5 mm near full extension stays near 0.0074 m instead of 0.018 m.
  - Sources: https://github.com/lone101/godot-xr-development-kit-advance/issues/76

- **Forearm flips suddenly when the VR hand rolls** (`fm_xr_arm_ik_forearm_twist_jumps_when_hand_rolls`; engine godot; platforms vr, pc; code type gdscript; game types vr_interaction)
  - Symptom: When the tracked hand rolls through a wide range, the forearm mesh suddenly jumps to a different twist.
  - Fix: Limit forearm twist (forearm_twist_limit 110 degrees) and follow the forearm twist from the previous frame instead of recomputing it from scratch. In the measured test, rolling the hand from -210 to +210 degrees in 2 degree steps, the forearm jumped 144.8 degrees in one step at -192 degrees before; afterwards it moved at most 1.5 degrees per step, staying between -125 and 107 degrees.
  - Root cause: Twist computed independently each frame can wrap to the opposite side when the hand roll crosses a boundary, so the twist must be continuous with the previous frame and clamped.
  - Self-check (runtime): Roll the hand from -210 to +210 degrees in 2 degree steps and record the forearm twist each step. Pass when: No step changes the forearm twist by more than about 1.5 degrees.
  - Sources: https://github.com/lone101/godot-xr-development-kit-advance/issues/76

- **Elbow flips or swings into the torso as the VR hand moves** (`ch_xr_arm_ik_elbow_direction_field_avoids_flips`; engine godot; platforms vr, pc; code type gdscript; game types vr_interaction)
  - Symptom: The elbow flips or passes inside the torso when the hand moves across the chest or behind the back.
  - Fix: Choose the elbow direction from a field around the shoulder whose only undefined direction is straight behind the shoulder, where an arm does not reach, plus a hand-tuned bend. Any continuous elbow direction across the shoulder-to-hand line has to vanish somewhere, so put that point where the hand cannot be. Measured results: elbow inside the torso went from 0.031 m to 0 with the hand across, and from 0.081 m to 0.007 m along an arc in front of the chest; elbow swivel per 1 cm of hand fell from 6.9 to 2.5 degrees circling the hanging pose, and from 15.1 to 3.9 degrees going behind the back.
  - Root cause: An elbow pole defined relative to the hand flips when the hand crosses the line where that definition is undefined.
  - Self-check (runtime): Move the hand across the chest and behind the back and measure elbow depth inside the torso and swivel per 1 cm. Pass when: The elbow stays out of the torso and swivel stays smooth.
  - Sources: https://github.com/lone101/godot-xr-development-kit-advance/issues/76

- **VR full-body avatar feet float or slide while walking** (`ch_xr_full_body_hips_drop_keeps_feet_planted`; engine godot; platforms vr, pc; code type gdscript; game types vr_interaction)
  - Symptom: A full-body VR avatar driven by the headset walks with both feet in the air, slides planted feet, or pushes feet through the floor when crouching.
  - Fix: Lower the hips up to max_hip_drop (0.06 m, eased at hip_drop_speed 0.6 m/s) so planted feet stay within leg_reach (0.97) of the legs' length, with leg_softness 0.04. Point the knee over its own foot, turn the foot along its step, and land a step step_lead (0.3 s) of the body's velocity ahead. Measured on a walk at 0.8 m/s: both feet in the air for 178 frames with no step landing became 12 steps; sideways planted-foot slide fell from 0.028 m/frame to 0.0001 m/frame; crouch feet went from 0.016 m under the floor to 0.001 m.
  - Root cause: If the legs are too short for feet placed away from under the hips, the feet cannot reach the floor, so the hips must drop to bring the feet within reach.
  - Self-check (runtime): Walk the camera forward, sideways, turn, crouch and lean, and record foot slide and airborne frames. Pass when: Planted feet do not slide and steps land.
  - Sources: https://github.com/lone101/godot-xr-development-kit-advance/issues/76

- **VR avatar arms are shorter than the player's real arms** (`ch_vr_ik_rig_calibrate_arm_length_to_player`; engine unity; platforms vr; code type csharp; game types vr_interaction)
  - Symptom: The IK hands follow the controllers until the player stretches out fully, then the model's arms are visibly shorter than the player's real arms.
  - Fix: Calibrate per player, implicitly if possible: early in a session, use a task that makes the player fully extend the arms, and measure the controller offsets. Form a ratio: designed reach divided by measured player reach. Either scale the character rig by the reciprocal of the ratio so its maximum reach matches the player, or scale the controller offsets from the headset by the ratio before feeding the IK targets. Before calibration the ratio is 1.0.
  - Root cause: Human proportions vary widely, so a fixed-size rig cannot match every player's reach without a per-user scale.
  - Self-check (runtime): Have players of different sizes fully extend their arms and compare model hand and controller positions. Pass when: The model hand stays on the controller at full extension.
  - Sources: https://gamedev.stackexchange.com/q/200605

- **Rigged character looks right in Blender but deforms in the Armory game** (`fm_armory_rig_deformed_in_game_unapplied_scale`; engine armory; platforms pc, web; code type haxe; game types any)
  - Symptom: A rigged, animated model looks correct in the editor but is deformed or messed up when the game runs.
  - Fix: Check bone weights first. If the rig was made in Blender, apply the scale of both the mesh and the rig before parenting the mesh to the rig. The reporter confirmed that applying the scale made it much better. If the rig was imported from other software, check the import and export settings.
  - Root cause: Unapplied object scale on the mesh or armature changes the bind relationship, so the exported skin deforms differently from the editor view.
  - Self-check (runtime): Run the game and compare the animated rig with the editor pose. Pass when: The rig deforms the same way in game as in the editor.
  - Sources: https://github.com/armory3d/armory_legacy/issues/1634

- **Bone with a targetless IK constraint cannot be moved** (`fm_blender_targetless_ik_constraint_does_not_transform`; engine blender; platforms pc; code type python; game types any)
  - Symptom: In Blender 5.3.0 Alpha, transforming a bone that has an IK constraint without a target does nothing. It worked in 5.2.1.
  - Fix: Update to a build that includes pull request 163611.
  - Root cause: A regression (caused by commit af9ba6af76) broke the transform of targetless IK constraints.
  - Self-check (runtime): Add an IK constraint with no target to a bone and try to move the bone. Pass when: The bone moves.
  - Sources: https://projects.blender.org/blender/blender/issues/163609

- **Auto IK moves the whole chain up to the root** (`fm_blender_auto_ik_moves_bones_up_to_root`; engine blender; platforms pc; code type python; game types any)
  - Symptom: In Blender 5.2, the Auto IK tool affects all bones up to the root of the armature, while in 5.1 it only affected connected parent bones, making it hard to pose arms.
  - Fix: While using Auto IK, scroll the mouse wheel to limit how far up the chain the IK reaches.
  - Root cause: The reach of Auto IK is adjustable interactively, but the control is easy to miss.
  - Self-check (runtime): Pose an arm with Auto IK and scroll to limit the reach. Pass when: Only the intended bones move.
  - Sources: https://projects.blender.org/blender/blender/issues/161197

- **Clearing rotation on a child bone inserts wrong keys with visual keying** (`fm_blender_visual_keying_clear_rotation_keys_wrong_on_child_bone`; engine blender; platforms pc; code type python; game types any)
  - Symptom: With Visual Keying and Auto Keying both on, a bone that has a parent does not receive correct zero keys from clearing rotation or resetting to defaults.
  - Fix: Update to a build with pull request 166523, or turn off Visual Keying when clearing transforms on child bones.
  - Root cause: When visual key values were read, the bone's Euler rotation was up to date but its pose matrix was not, because the pose was recalculated only after keyframing.
  - Self-check (runtime): With visual and auto keying on, clear the rotation of a child bone and inspect the inserted keys. Pass when: The inserted rotation keys are zero.
  - Sources: https://projects.blender.org/blender/blender/issues/166503

- **Imported glb character renders but stays in T-pose** (`fm_gamemaker_glb_character_stuck_in_t_pose`; engine gamemaker; platforms pc; code type unknown; game types any)
  - Symptom: A character imported as glb renders in the GameMaker 3D samples but stays in T-pose, although the glb contains its animation.
  - Fix: Update to GMRT 0.23.88 or later (IDE v2026.100.0.1162), where the fix was verified.
  - Root cause: not stated
  - Self-check (runtime): Load the glb character with its idle animation and run. Pass when: The animation plays.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/15813

- **Automatic weights are influenced by bones that were not selected** (`fm_blender_automatic_weights_include_unselected_bones`; engine blender; platforms pc; code type python; game types any)
  - Symptom: In Weight Paint, selecting only some bones and using Assign Automatic From Bones still lets unselected bones affect the weights.
  - Fix: This is expected. Select the bones that should not deform the mesh and uncheck Deform in the bone tab, then assign automatic weights again.
  - Root cause: Automatic weights consider every bone marked as deforming, not only the selected bones.
  - Self-check (runtime): Uncheck Deform on helper bones and assign automatic weights. Pass when: Only deform bones receive weights.
  - Sources: https://projects.blender.org/blender/blender/issues/162068

- **Symmetrize does not mirror custom shape transforms when a bone has no shape** (`fm_blender_symmetrize_skips_shape_transforms_without_shape`; engine blender; platforms pc; code type python; game types any)
  - Symptom: In Blender 5.2, Armature Symmetrize mirrors custom shape transform properties only when the bone has a shape object, so rig generators that copy shape transforms from a reference bone without a shape get asymmetric shapes later.
  - Fix: Update to a build with pull request 163896, or assign the shape objects before symmetrizing and symmetrize again.
  - Root cause: Symmetrize skipped mirroring shape transforms when there was no shape object, as an optimization.
  - Self-check (runtime): Set custom shape transforms on Bone.L, symmetrize, then assign shapes to both bones. Pass when: The shapes are symmetrical.
  - Sources: https://projects.blender.org/blender/blender/issues/163803

### Wave 25 challenge nodes (12)

Added by Wave 25 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Roblox Curve Editor converts quaternion rotations to Euler by default** (`fm_roblox_curve_editor_converts_quaternions_to_euler`; engine roblox; platforms roblox; code type none; game types any)
  - Symptom: Opening the Curve Editor with the default Euler rotation type converts pre-existing quaternion rotations to Euler angles, and the animation can look slightly different between keyframes, especially near gimbal lock. The conversion cannot be undone.
  - Fix: Check the rotation type before switching to the Curve Editor. Set it to quaternion to preserve the original rotations.
  - Root cause: KeyframeSequences store rotations as quaternions, while curve animations use Euler angles by default, so opening the editor converts them.
  - Self-check (static): Before editing curves, confirm the rotation type, and compare poses between keyframes with the original animation. Pass when: The rotation type is quaternion when the original rotations must be preserved, and poses match.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/animation/curve-editor.md

- **Roblox IKControl hinge bends wrong when constraint attachments are misoriented** (`fm_roblox_ikcontrol_hinge_attachments_misoriented`; engine roblox; platforms roblox; code type none; game types any)
  - Symptom: An IKControl elbow or knee bends unnaturally, and the constraint visualization shows a red arrow.
  - Fix: Put the constraint attachments on the same parts as the Motor6D Part0 and Part1, match their relative positions to the Motor6D C0 and C1, and give Attachment1 the same orientation as Attachment0, for example copy LeftElbowConstraintAttachment0.CFrameOrientation to Attachment1.
  - Root cause: A red arrow means the attachment orientations violate the hinge constraint, so the joint is not limited to its hinge axis.
  - Self-check (runtime): Drag the IK target and watch the elbow, and check the constraint visualization for a red arrow. Pass when: The elbow rotates only about its hinge axis and no red arrow appears.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/animation/inverse-kinematics.md

- **Scripts using R6 joint paths break after converting to R15** (`fm_roblox_r6_joint_paths_break_after_r15_conversion`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: After converting an experience from R6 to R15, scripts that read Torso.Neck, Torso["Right Shoulder"] or HumanoidRootPart.RootJoint break.
  - Fix: Update joint lookups: Neck moves from Torso to Head; Right Shoulder, Left Shoulder, Right Hip and Left Hip move from Torso to the upper arm and leg parts and lose the space in their names; RootJoint on HumanoidRootPart becomes Root on LowerTorso. Head and HumanoidRootPart keep their names.
  - Root cause: R15 splits the torso and limbs and parents joints to different parts, so R6 paths no longer find them.
  - Self-check (static): Search scripts for R6 joint paths such as Torso.Neck, Right Shoulder and RootJoint. Pass when: No script depends on an R6 joint path on an R15 rig.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/characters/r6-only-to-r15-only.md

- **Hit detection that follows avatar meshes changes with avatar proportions** (`ch_roblox_hit_detection_follows_avatar_mesh_after_rig_change`; engine roblox; platforms roblox; code type none; game types any)
  - Symptom: When avatars have different proportions, hit detection based on the visible mesh gives different reach and collision, which matters for competitive movement and cover.
  - Fix: Use gameplay colliders designed for the mechanic so hit detection does not follow the visible mesh. The Consistent Gameplay preset in Avatar Settings sets every avatar to the same height and the same box collider. Do not assume R15 dimensions match R6.
  - Root cause: Visible avatar meshes vary by body and accessories, so gameplay results tied to them vary between players.
  - Self-check (runtime): Run the same hit or overlap test with small and large avatars. Pass when: Reach and collision results are the same across avatar sizes.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/characters/r6-only-to-r15-only.md

- **Fusion Spring scales velocity when its speed changes** (`fm_fusion_spring_scales_velocity_across_speed_changes`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A Fusion Spring changes its velocity incorrectly when its speed is changed mid-motion, so the motion is not physically correct.
  - Fix: Update Fusion to a version with the reformulated springCoefficients.
  - Root cause: The spring coefficient calculation scaled velocity across speed changes.
  - Self-check (runtime): Animate a Spring, change its speed mid-motion, and compare the velocity before and after the change. Pass when: Velocity continues smoothly and matches physically correct behavior.
  - Sources: https://github.com/elttob/Fusion/issues/339

- **Fusion Hydrate inside a click event binds a new Spring every click** (`fm_fusion_hydrate_inside_event_rebinds_spring_each_click`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A button whose Spring animation is set up with Hydrate inside MouseButton1Down flickers or ends instantly.
  - Fix: Hydrate an instance only once, outside the event handler, and let the event only change the state value.
  - Root cause: Calling Hydrate on every click binds a new Spring object to the button each time.
  - Self-check (runtime): Click the button several times and watch the size animation. Pass when: The animation plays smoothly on every click.
  - Sources: https://github.com/elttob/Fusion/issues/281

- **PlayCanvas animation exit time ignores node speed above 1** (`fm_playcanvas_anim_exit_time_ignores_node_speed`; engine playcanvas; platforms web; code type js_ts; game types any)
  - Symptom: When an animation state graph node plays at a speed above 1, a transition with exit time 1 does not wait for the animation to finish; a double-speed sword swing is cut off halfway.
  - Fix: Account for the node speed when setting exit time, and test the transition at the intended speed. In the report, setting the exit time to match the speed scale made the animations play once.
  - Root cause: The exit time condition did not factor in the node's speed scale.
  - Self-check (runtime): Play a node at speed 2 with exit time 1 and check whether the clip completes before transitioning. Pass when: The transition happens at the intended point in the clip.
  - Sources: https://github.com/playcanvas/engine/issues/5939

- **Armory tilesheet animation speed changes with lights and shadows** (`fm_armory_tilesheet_speed_depends_on_lights_and_shadows`; engine armory; platforms web, pc; code type haxe; game types any)
  - Symptom: A looping 4x4 tilesheet set to a framerate of 16.7 plays at different speeds depending on lighting: one cycle takes 367 ms with a light in the scene and shadows on, and 500 ms with no lights or shadows off, while the game frame time stays at 16.7 ms.
  - Fix: Update Armory to a version that includes iron PR #163, which fixes the tilesheet timing.
  - Root cause: The tilesheet-only timing problem made animation advance depend on the lighting and shadow setup instead of elapsed time.
  - Self-check (measure): Play a looping tilesheet with lights and shadows on, then off, and measure the time for one full cycle. Pass when: One cycle takes the same time in both setups and matches the configured framerate.
  - Sources: https://github.com/armory3d/armory_legacy/issues/1437

- **three.js AnimationMixer.setTime keeps the previous loop count** (`fm_threejs_mixer_settime_keeps_previous_loop_count`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: AnimationMixer.setTime() keeps the loop count from earlier playback, so a restarted action can finish early and LoopPingPong can restart from the wrong end.
  - Fix: Reset the action's loop count the way reset() does before relying on setTime, or update to a three.js release that resets it in setTime. Check smooth interpolation tracks, because the one-line reset had side effects on InterpolateSmooth.
  - Root cause: When setTime() was added, it did not reset the loop counter, but the global time depends on time plus loop.
  - Self-check (runtime): Play an action past its first loop, call setTime to an earlier time, and compare the pose with a fresh action at that time. Pass when: The pose matches a fresh action at the requested time.
  - Sources: https://github.com/mrdoob/three.js/issues/35855

- **three.js BezierInterpolant silently falls back to linear interpolation** (`fm_threejs_bezier_interpolant_falls_back_to_linear`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: Animation tracks using InterpolateBezier play with linear interpolation, with no error.
  - Fix: Update to a three.js release that preserves tangent settings, or re-apply the tangent settings after creating the action until then.
  - Root cause: The AnimationAction constructor overwrites interpolant.settings with a shared ending-behavior object, wiping out inTangents and outTangents.
  - Self-check (runtime): Sample a Bezier track between keyframes and compare with the expected eased value and with linear interpolation. Pass when: Sampled values follow the Bezier tangents, not a straight line.
  - Sources: https://github.com/mrdoob/three.js/issues/33032

- **three.js SkeletonUtils retargetClip output is one frame short** (`fm_threejs_retargetclip_drops_last_frame_from_fps`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: AnimationClips produced by SkeletonUtils retargetClip have a shorter duration and are missing exactly one frame.
  - Fix: Compute fps as the track's key count divided by duration, options.fps = result.clip.tracks[0].times.length / result.clip.duration, instead of 1 / times[1], and use a three.js release with the retarget fix.
  - Root cause: Estimating fps from the gap between the first two key times gave 120.000047 instead of 120.20309, and the small difference dropped the last frame.
  - Self-check (runtime): Retarget a clip and compare the output duration and frame count with the source. Pass when: The retargeted clip keeps the source duration and final frame.
  - Sources: https://github.com/mrdoob/three.js/issues/25288

- **Babylon.js glTF morph animation stutters when an influence crosses zero** (`fm_babylon_gltf_morph_animation_stutters_crossing_zero`; engine babylon; platforms web; code type js_ts; game types any)
  - Symptom: A glTF morph-target animation visibly stutters, for example a mouth snapping closed for a frame, every time an animated influence passes through exactly 0.
  - Fix: Pin the morph influencer count as the FBX loader does, by setting optimizeInfluencers to false and numMaxInfluencers to the number of targets, so the shader is compiled once.
  - Root cause: The glTF loader creates the MorphTargetManager with numMaxInfluencers 0 and optimizeInfluencers true, so when an influence reaches 0 the NUM_MORPH_INFLUENCERS define changes and the shader recompiles; while isReady() is false the submesh is skipped for that frame.
  - Self-check (runtime): Play a glTF morph animation whose weights cross zero and watch for dropped frames. Pass when: The morph animation plays without one-frame stutters.
  - Sources: https://github.com/BabylonJS/Babylon.js/issues/18594

### Wave 27 challenge nodes (13)

Added by Wave 27 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Fusion springs do not scale with speed in the underdamped case** (`fm_fusion_underdamped_spring_ignores_speed`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A Fusion spring with high speed and low damping behaves as if damping were close to 1, so it does not oscillate as expected.
  - Fix: Update Fusion to a version that includes the fix for the underdamped spring coefficients. The bug only affected the underdamped case; the overdamped path did not need the same change.
  - Root cause: Spring coefficients must scale with speed; missing the speed factor in the underdamped formula changes the effective damping.
  - Self-check (runtime): Run a spring at speed 1 and at a much higher speed with low damping and compare the oscillation. Pass when: Higher speed makes the spring faster without changing its damping character.
  - Sources: https://github.com/elttob/Fusion/issues/158

- **Roblox animation graphs that exceed hard limits fail to load** (`fm_roblox_animation_graph_hard_limits_prevent_loading`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: An animation graph does not load, or loads but some features work poorly, after the graph grows.
  - Fix: Stay within the hard limits: 256 nodes per graph, nested evaluation depth 16, 32 inputs per Blend 2D node, parameter names and string parameter values of 50 characters, 64 states per state machine, and 8 outgoing transitions per state. Keep parameters per graph at or below the soft limit of 16.
  - Root cause: The graph editor enforces hard limits that prevent loading, and a soft parameter limit that can raise misprediction or exceed the server authority budget.
  - Self-check (runtime): Count nodes, nesting depth, Blend 2D inputs, states, outgoing transitions, parameter counts and name lengths for each graph. Pass when: No hard limit is exceeded, and parameter count is at most 16 or the excess is accepted knowingly.
  - Sources: https://create.roblox.com/docs/animation/graph-editor

- **Roblox automatic skinning transfer joints must be weighted fully and use EnabledOverride** (`fm_roblox_layered_accessory_transfer_joints_need_full_weight`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Eyelashes or eyebrows deform badly, or an accessory using the special transfer joints fails validation.
  - Fix: Skin each vertex assigned to RBX_Leader or RBX_Follower with a weight of 1.0, set the accessory to WrapLayerAutoSkin EnabledOverride when those joints are present, and do not put those joints on body part meshes. Eyebrow and eyelash accessories are required to have the special joints and EnabledOverride.
  - Root cause: Transfer joints are a special case of automatic skinning transfer: partial weights are not allowed, and the override mode is required for the joints to take effect.
  - Self-check (runtime): Inspect accessory skin weights on RBX_Leader and RBX_Follower and the AutoSkin setting before upload. Pass when: Transfer-joint vertices have weight 1.0, the accessory uses EnabledOverride, and body meshes contain no transfer joints.
  - Sources: https://create.roblox.com/docs/avatar/automatic-skinning-transfer

- **Reversing three.js animation time scale during the first loop jumps the animation** (`fm_threejs_animation_timescale_reversal_jumps_on_first_loop`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: Reversing the mixer time scale while a looped animation is still in its first run makes the animation jump, especially in ping-pong mode.
  - Fix: Update three.js to a release that includes the AnimationAction time scale reversal fix. The bug was that the loop count stayed at -1 until the first wrap-around.
  - Root cause: The just-started block set a local loop count from -1 to 0, but the non-wrapping branch never stored it, so later frames treated the action as just started again and ping-pong reversal used the wrong direction.
  - Self-check (runtime): Play a looped or ping-pong action, reverse the time scale before the first loop ends, and compare the pose with continuous playback. Pass when: Reversing during the first run continues from the current pose without a jump.
  - Sources: https://github.com/mrdoob/three.js/pull/33035

- **Babylon.js FBX animation refinement grows across bones and can run out of memory** (`fm_babylon_fbx_animation_refinement_compounds_across_bones`; engine babylon; platforms web; code type js_ts; game types any)
  - Symptom: Importing an animated FBX, such as a Mixamo animation, runs out of memory or creates huge numbers of animation keys.
  - Fix: Update the FBX loader to the version that refines each bone from the same original sample intervals and merges them into one shared sampling grid. Also normalize quaternions before comparing angular error.
  - Root cause: Each bone's refined sample times were fed into the next bone's refinement, so the two-level subdivision limit restarted per bone and compounded across the rig.
  - Self-check (runtime): Import a multi-bone animated FBX and count keys per rotation track and peak sample times. Pass when: Key counts stay bounded independently of bone count, and the clip keeps its authored times.
  - Sources: https://github.com/BabylonJS/Babylon.js/pull/19050

- **Babylon.js animation retargeting resets the avatar, which snaps to rest when the current animation stops** (`fm_babylon_retarget_animation_group_resets_avatar_to_rest_pose`; engine babylon; platforms web; code type js_ts; game types any)
  - Symptom: After retargeting an animation onto an avatar, stopping the animation that was playing makes the avatar snap to its rest pose.
  - Fix: Update to the version that captures the avatar bone state at the start of retargetAnimationGroup and restores it before returning.
  - Root cause: Retargeting returned every avatar skeleton to its rest pose internally. A playing animation overwrote that every frame, so the reset only became visible after that animation stopped.
  - Self-check (runtime): Play an animation, retarget another animation group onto the same avatar, stop the playing animation, and compare the pose. Pass when: The avatar holds its current pose instead of snapping to rest.
  - Sources: https://github.com/BabylonJS/Babylon.js/pull/18450

- **A-Frame hand-controls restart gesture animations and flicker when reversing** (`fm_aframe_hand_controls_crossfade_and_reverse_flicker`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: Changing hand gestures replays the full animation from the start instead of cross-fading, and returning to no gesture shows a flicker frame.
  - Fix: Update to the A-Frame version that includes the hand-controls fix: reverse by flipping the time scale and unpausing the action, and do not stop all actions when moving from one gesture to another.
  - Root cause: Stopping all actions reset the previous action, so the cross-fade had nothing to blend from, and reversing always restarted from the end pose even if the animation had not finished.
  - Self-check (runtime): Switch between gestures and back to no gesture, recording frames around each transition. Pass when: Gesture changes blend from the current pose, and reversing shows no flicker frame.
  - Sources: https://github.com/aframevr/aframe/pull/5300

- **A-Frame hand-controls gesture animations broke on three.js r154** (`fm_aframe_hand_gesture_animations_broken_on_three_r154`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: Hand gesture animations stop working and the hand model disappears or flickers.
  - Fix: Use three.js r155 or later. The r154 animation change was reverted in r155, and A-Frame master was bumped to r155.
  - Root cause: A three.js r154 change broke most glTF-based animations, including the hand-controls gesture animations.
  - Self-check (runtime): Check the three.js revision bundled with A-Frame and play each hand gesture. Pass when: The bundled three.js is not r154, and gesture animations play.
  - Sources: https://github.com/aframevr/aframe/issues/5346

- **Removing an A-Frame entity during tick processing skips animation ticks** (`fm_aframe_removing_entity_during_tick_skips_animation_tick`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: Animations hiccup or jump to a mismatched position whenever an entity is removed from the DOM, more noticeably on mobile VR headsets.
  - Fix: Avoid removing entities in the middle of tick processing. A crude workaround is to delay the removal with setTimeout of 0 so it happens outside the tick loop. Prefer reusing entities instead of destroying them. Update to a version that includes the tick-list fix.
  - Root cause: Removal during tick processing also removes the element's tick handlers, so the scene can skip later tick handlers and an animation does not advance for that frame.
  - Self-check (runtime): Remove entities while animations run and measure animation progress per frame. Pass when: Animations advance every frame, with no skipped tick when an entity is removed.
  - Sources: https://github.com/aframevr/aframe/issues/5400

- **A-Frame 1.6.0 camera rotation animations are overwritten by look-controls** (`fm_aframe_camera_animation_overwritten_by_look_controls_since_160`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: A camera animation that moved smoothly in A-Frame 1.5.0 jumps instantly to the target in 1.6.0.
  - Fix: Do not let animation and look-controls both set the camera rotation. Disable look-controls for the duration of the animation, or animate a camera rig, or use a custom controls component that does not conflict with the animation.
  - Root cause: Since 1.6.0 component update order is fixed and animation runs before look-controls, so look-controls writes the rotation afterward. In 1.5.0 an animation added on click ran last.
  - Self-check (runtime): Play a camera rotation animation in 1.6.0 or later and sample the camera rotation each frame. Pass when: The camera rotation changes gradually over the animation duration.
  - Sources: https://github.com/aframevr/aframe/issues/5558

- **Resetting a sprite animation timer to zero makes the animation slower** (`fm_sprite_animation_timer_reset_to_zero_loses_overflow_time`; engine agnostic; platforms pc, web; code type none; game types any)
  - Symptom: A sprite animation runs noticeably slower than its intended frame time.
  - Fix: When advancing a frame, subtract the frame duration from the elapsed timer instead of setting the timer to zero, so leftover time carries into the next frame.
  - Root cause: Updates rarely land exactly on the frame duration. Zeroing the timer discards the overflow, and the discarded time accumulates into slower playback.
  - Self-check (runtime): Run the animation for a fixed time and count frames advanced against the expected count. Pass when: The number of advanced frames matches elapsed time divided by frame duration, within one frame.
  - Sources: https://gamedev.stackexchange.com/questions/22368, https://gamedev.stackexchange.com/a/22372, Attribution: Game Development Stack Exchange question 22368, answer 22372; licensed CC BY-SA 3.0; content paraphrased

- **A SpriteKit atlas animation does not appear until its textures are preloaded** (`fm_spritekit_atlas_animation_missing_until_textures_preloaded`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: An animation loaded from a texture atlas does not show on screen.
  - Fix: Preload the animation textures before playing them.
  - Root cause: The textures were not ready when the animation started, so nothing was drawn.
  - Self-check (runtime): Start the animation immediately after loading the atlas, with and without preloading, and capture frames. Pass when: The animation is visible from its first play after preloading.
  - Sources: https://stackoverflow.com/questions/19159537, https://stackoverflow.com/a/19249264, Attribution: Stack Overflow question 19159537 by 928870; answer 19249264 by 928870; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/19159537; content paraphrased

- **A SpriteKit animation authored in an SKS scene does not play when the level loads** (`fm_spritekit_scene_animation_paused_when_loaded_from_sks`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: An animation works in the SKS editor preview but does not run in the app.
  - Fix: Unpause the loaded level node, for example by setting its paused property to false in the level loading method.
  - Root cause: The loaded level node was paused, so its actions and animations did not advance even though the editor preview played them.
  - Self-check (runtime): Load the level in the app and check the paused state of the level node and its animated children. Pass when: The level node is not paused and the animation plays.
  - Sources: https://stackoverflow.com/questions/57131065, https://stackoverflow.com/a/57159032, Attribution: Stack Overflow question 57131065 by 10973989; answer 57159032 by 10973989; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/57131065; content paraphrased

### Wave 28 challenge nodes (13)

Added by Wave 28 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Fusion springs do not scale with speed in the underdamped case** (`fm_fusion_underdamped_spring_ignores_speed`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A Fusion spring with high speed and low damping behaves as if damping were close to 1, so it does not oscillate as expected.
  - Fix: Update Fusion to a version that includes the fix for the underdamped spring coefficients. The bug only affected the underdamped case; the overdamped path did not need the same change.
  - Root cause: Spring coefficients must scale with speed; missing the speed factor in the underdamped formula changes the effective damping.
  - Self-check (runtime): Run a spring at speed 1 and at a much higher speed with low damping and compare the oscillation. Pass when: Higher speed makes the spring faster without changing its damping character.
  - Sources: https://github.com/elttob/Fusion/issues/158

- **Roblox animation graphs that exceed hard limits fail to load** (`fm_roblox_animation_graph_hard_limits_prevent_loading`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: An animation graph does not load, or loads but some features work poorly, after the graph grows.
  - Fix: Stay within the hard limits: 256 nodes per graph, nested evaluation depth 16, 32 inputs per Blend 2D node, parameter names and string parameter values of 50 characters, 64 states per state machine, and 8 outgoing transitions per state. Keep parameters per graph at or below the soft limit of 16.
  - Root cause: The graph editor enforces hard limits that prevent loading, and a soft parameter limit that can raise misprediction or exceed the server authority budget.
  - Self-check (runtime): Count nodes, nesting depth, Blend 2D inputs, states, outgoing transitions, parameter counts and name lengths for each graph. Pass when: No hard limit is exceeded, and parameter count is at most 16 or the excess is accepted knowingly.
  - Sources: https://create.roblox.com/docs/animation/graph-editor

- **Roblox automatic skinning transfer joints must be weighted fully and use EnabledOverride** (`fm_roblox_layered_accessory_transfer_joints_need_full_weight`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Eyelashes or eyebrows deform badly, or an accessory using the special transfer joints fails validation.
  - Fix: Skin each vertex assigned to RBX_Leader or RBX_Follower with a weight of 1.0, set the accessory to WrapLayerAutoSkin EnabledOverride when those joints are present, and do not put those joints on body part meshes. Eyebrow and eyelash accessories are required to have the special joints and EnabledOverride.
  - Root cause: Transfer joints are a special case of automatic skinning transfer: partial weights are not allowed, and the override mode is required for the joints to take effect.
  - Self-check (runtime): Inspect accessory skin weights on RBX_Leader and RBX_Follower and the AutoSkin setting before upload. Pass when: Transfer-joint vertices have weight 1.0, the accessory uses EnabledOverride, and body meshes contain no transfer joints.
  - Sources: https://create.roblox.com/docs/avatar/automatic-skinning-transfer

- **Reversing three.js animation time scale during the first loop jumps the animation** (`fm_threejs_animation_timescale_reversal_jumps_on_first_loop`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: Reversing the mixer time scale while a looped animation is still in its first run makes the animation jump, especially in ping-pong mode.
  - Fix: Update three.js to a release that includes the AnimationAction time scale reversal fix. The bug was that the loop count stayed at -1 until the first wrap-around.
  - Root cause: The just-started block set a local loop count from -1 to 0, but the non-wrapping branch never stored it, so later frames treated the action as just started again and ping-pong reversal used the wrong direction.
  - Self-check (runtime): Play a looped or ping-pong action, reverse the time scale before the first loop ends, and compare the pose with continuous playback. Pass when: Reversing during the first run continues from the current pose without a jump.
  - Sources: https://github.com/mrdoob/three.js/pull/33035

- **Babylon.js FBX animation refinement grows across bones and can run out of memory** (`fm_babylon_fbx_animation_refinement_compounds_across_bones`; engine babylon; platforms web; code type js_ts; game types any)
  - Symptom: Importing an animated FBX, such as a Mixamo animation, runs out of memory or creates huge numbers of animation keys.
  - Fix: Update the FBX loader to the version that refines each bone from the same original sample intervals and merges them into one shared sampling grid. Also normalize quaternions before comparing angular error.
  - Root cause: Each bone's refined sample times were fed into the next bone's refinement, so the two-level subdivision limit restarted per bone and compounded across the rig.
  - Self-check (runtime): Import a multi-bone animated FBX and count keys per rotation track and peak sample times. Pass when: Key counts stay bounded independently of bone count, and the clip keeps its authored times.
  - Sources: https://github.com/BabylonJS/Babylon.js/pull/19050

- **Babylon.js animation retargeting resets the avatar, which snaps to rest when the current animation stops** (`fm_babylon_retarget_animation_group_resets_avatar_to_rest_pose`; engine babylon; platforms web; code type js_ts; game types any)
  - Symptom: After retargeting an animation onto an avatar, stopping the animation that was playing makes the avatar snap to its rest pose.
  - Fix: Update to the version that captures the avatar bone state at the start of retargetAnimationGroup and restores it before returning.
  - Root cause: Retargeting returned every avatar skeleton to its rest pose internally. A playing animation overwrote that every frame, so the reset only became visible after that animation stopped.
  - Self-check (runtime): Play an animation, retarget another animation group onto the same avatar, stop the playing animation, and compare the pose. Pass when: The avatar holds its current pose instead of snapping to rest.
  - Sources: https://github.com/BabylonJS/Babylon.js/pull/18450

- **A-Frame hand-controls restart gesture animations and flicker when reversing** (`fm_aframe_hand_controls_crossfade_and_reverse_flicker`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: Changing hand gestures replays the full animation from the start instead of cross-fading, and returning to no gesture shows a flicker frame.
  - Fix: Update to the A-Frame version that includes the hand-controls fix: reverse by flipping the time scale and unpausing the action, and do not stop all actions when moving from one gesture to another.
  - Root cause: Stopping all actions reset the previous action, so the cross-fade had nothing to blend from, and reversing always restarted from the end pose even if the animation had not finished.
  - Self-check (runtime): Switch between gestures and back to no gesture, recording frames around each transition. Pass when: Gesture changes blend from the current pose, and reversing shows no flicker frame.
  - Sources: https://github.com/aframevr/aframe/pull/5300

- **A-Frame hand-controls gesture animations broke on three.js r154** (`fm_aframe_hand_gesture_animations_broken_on_three_r154`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: Hand gesture animations stop working and the hand model disappears or flickers.
  - Fix: Use three.js r155 or later. The r154 animation change was reverted in r155, and A-Frame master was bumped to r155.
  - Root cause: A three.js r154 change broke most glTF-based animations, including the hand-controls gesture animations.
  - Self-check (runtime): Check the three.js revision bundled with A-Frame and play each hand gesture. Pass when: The bundled three.js is not r154, and gesture animations play.
  - Sources: https://github.com/aframevr/aframe/issues/5346

- **Removing an A-Frame entity during tick processing skips animation ticks** (`fm_aframe_removing_entity_during_tick_skips_animation_tick`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: Animations hiccup or jump to a mismatched position whenever an entity is removed from the DOM, more noticeably on mobile VR headsets.
  - Fix: Avoid removing entities in the middle of tick processing. A crude workaround is to delay the removal with setTimeout of 0 so it happens outside the tick loop. Prefer reusing entities instead of destroying them. Update to a version that includes the tick-list fix.
  - Root cause: Removal during tick processing also removes the element's tick handlers, so the scene can skip later tick handlers and an animation does not advance for that frame.
  - Self-check (runtime): Remove entities while animations run and measure animation progress per frame. Pass when: Animations advance every frame, with no skipped tick when an entity is removed.
  - Sources: https://github.com/aframevr/aframe/issues/5400

- **A-Frame 1.6.0 camera rotation animations are overwritten by look-controls** (`fm_aframe_camera_animation_overwritten_by_look_controls_since_160`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: A camera animation that moved smoothly in A-Frame 1.5.0 jumps instantly to the target in 1.6.0.
  - Fix: Do not let animation and look-controls both set the camera rotation. Disable look-controls for the duration of the animation, or animate a camera rig, or use a custom controls component that does not conflict with the animation.
  - Root cause: Since 1.6.0 component update order is fixed and animation runs before look-controls, so look-controls writes the rotation afterward. In 1.5.0 an animation added on click ran last.
  - Self-check (runtime): Play a camera rotation animation in 1.6.0 or later and sample the camera rotation each frame. Pass when: The camera rotation changes gradually over the animation duration.
  - Sources: https://github.com/aframevr/aframe/issues/5558

- **Resetting a sprite animation timer to zero makes the animation slower** (`fm_sprite_animation_timer_reset_to_zero_loses_overflow_time`; engine agnostic; platforms pc, web; code type none; game types any)
  - Symptom: A sprite animation runs noticeably slower than its intended frame time.
  - Fix: When advancing a frame, subtract the frame duration from the elapsed timer instead of setting the timer to zero, so leftover time carries into the next frame.
  - Root cause: Updates rarely land exactly on the frame duration. Zeroing the timer discards the overflow, and the discarded time accumulates into slower playback.
  - Self-check (runtime): Run the animation for a fixed time and count frames advanced against the expected count. Pass when: The number of advanced frames matches elapsed time divided by frame duration, within one frame.
  - Sources: https://gamedev.stackexchange.com/questions/22368, https://gamedev.stackexchange.com/a/22372, Attribution: Game Development Stack Exchange question 22368, answer 22372; licensed CC BY-SA 3.0; content paraphrased

- **A SpriteKit atlas animation does not appear until its textures are preloaded** (`fm_spritekit_atlas_animation_missing_until_textures_preloaded`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: An animation loaded from a texture atlas does not show on screen.
  - Fix: Preload the animation textures before playing them.
  - Root cause: The textures were not ready when the animation started, so nothing was drawn.
  - Self-check (runtime): Start the animation immediately after loading the atlas, with and without preloading, and capture frames. Pass when: The animation is visible from its first play after preloading.
  - Sources: https://stackoverflow.com/questions/19159537, https://stackoverflow.com/a/19249264, Attribution: Stack Overflow question 19159537 by 928870; answer 19249264 by 928870; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/19159537; content paraphrased

- **A SpriteKit animation authored in an SKS scene does not play when the level loads** (`fm_spritekit_scene_animation_paused_when_loaded_from_sks`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: An animation works in the SKS editor preview but does not run in the app.
  - Fix: Unpause the loaded level node, for example by setting its paused property to false in the level loading method.
  - Root cause: The loaded level node was paused, so its actions and animations did not advance even though the editor preview played them.
  - Self-check (runtime): Load the level in the app and check the paused state of the level node and its animated children. Pass when: The level node is not paused and the animation plays.
  - Sources: https://stackoverflow.com/questions/57131065, https://stackoverflow.com/a/57159032, Attribution: Stack Overflow question 57131065 by 10973989; answer 57159032 by 10973989; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/57131065; content paraphrased

### Wave 29 challenge nodes (13)

Added by Wave 29 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Vertex shader noise looks flat when grid vertices land on integer noise coordinates** (`fm_webgl_vertex_noise_flat_when_samples_land_on_integer_lattice`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: A Perlin noise displacement works in the fragment shader but leaves a vertex-displaced plane flat.
  - Fix: Change the noise input scale so vertex positions are not all integer coordinates. The reported fix divided the coordinates by 100 instead of 10.
  - Root cause: Perlin noise repeats with period 1, so sampling only at integer coordinates returns the same value at every vertex.
  - Self-check (runtime): Evaluate the noise input at each displaced vertex and check that the fractional parts are not all zero. Pass when: Vertex noise inputs include non-integer coordinates and the surface shows varying heights.
  - Sources: https://stackoverflow.com/questions/59508288, https://stackoverflow.com/a/59510064, Attribution: Stack Overflow question 59508288 by 3508956; answer 59510064 by 5577765; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/59508288; content paraphrased

- **Calling a Roblox animation load method with a dot passes the wrong argument** (`fm_roblox_loadanimation_called_with_dot_passes_wrong_argument`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Loading an animation fails with a confusing error even though the character and humanoid are loaded.
  - Fix: Call methods on instances with a colon, such as humanoid:LoadAnimation(animation). A dot call does not pass the object as the first argument.
  - Root cause: Colon syntax passes the instance as the first argument. Dot syntax does not, so the method receives the animation where it expected the humanoid.
  - Self-check (runtime): Static scan for instance method calls written with a dot where the method expects self. Pass when: Animation load calls use colon syntax and succeed.
  - Sources: https://stackoverflow.com/questions/59994230, https://stackoverflow.com/a/60012136, Attribution: Stack Overflow question 59994230 by 5684416; answer 60012136 by 2860267; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/59994230; content paraphrased

- **A-Frame hand or controller models disappear when switching between hands and controllers** (`fm_aframe_controller_models_disappear_when_switching_hands_and_controllers`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: When the player puts down or picks up controllers, the hand or controller models often vanish, while the laser and tracking still work. Opening and closing the Quest menu can bring them back.
  - Fix: Update to the A-Frame release that includes the visibility fix from pull request 5777. The earlier visibility toggle always hid the controller object before checking whether a controller was present, so a timing race left the model hidden.
  - Root cause: A change to how model visibility is toggled always set the controller object invisible and then relied on a presence check; when events arrived in the wrong order, the model stayed hidden even though tracking continued.
  - Self-check (runtime): On a headset, switch repeatedly between hand tracking and controllers and check that the matching model is visible each time. Pass when: The hand or controller model is visible whenever that input is active.
  - Sources: https://github.com/aframevr/aframe/issues/5757

- **Controllers do not appear at the start when A-Frame controller and hand-tracking components are combined** (`fm_aframe_controller_missing_at_start_with_hand_tracking_combo`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: With oculus-touch-controls and hand-tracking-controls on the same entity in A-Frame 1.6, the controller is missing at the start and only appears after switching between hands and controllers.
  - Fix: Update to an A-Frame build that improves controller switching and reads tracked sources as well as input sources. Until then, A-Frame 1.5 showed the controller correctly in the reported setup.
  - Root cause: A-Frame 1.6 looked only at the session input sources and hid the whole entity until hands were detected. Secondary inputs moved to tracked sources, so a controller that was not an active input source was not shown.
  - Self-check (runtime): Start a session holding controllers with both controller and hand-tracking components on the entity, and check the controller model is visible without switching. Pass when: The controller model is visible at session start and after switching between hands and controllers.
  - Sources: https://github.com/aframevr/aframe/issues/5584

- **A model loaded on a child of an A-Frame controller is treated as the controller model** (`fm_aframe_child_model_loaded_event_reconfigures_controller_model`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: Loading a model on a child entity of a controller, such as a brush tip in A-Painter, makes the controller controls reconfigure themselves as if the controller model had loaded.
  - Fix: Update A-Frame to a version that includes the guard in the controls model-loaded handler, which ignores model-loaded events that come from child elements.
  - Root cause: The controller components listened for model-loaded without checking which entity fired it, and the event bubbles up from child entities.
  - Self-check (runtime): Load a model on a child of a controller entity and check the controller model setup is unchanged. Pass when: Child model loads do not trigger the controller model setup.
  - Sources: https://github.com/aframevr/aframe/issues/5415

- **Skinned meshes that share a material get velocity from the wrong skeleton in three.js WebGPURenderer** (`fm_threejs_skinned_meshes_sharing_material_wrong_previous_pose`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: A skinned mesh that does not move reports motion, causing smearing or ghosting with TAA, motion blur or temporal upscaling.
  - Fix: Update three.js to a version that binds previous bone matrices per rendered object, or give each skinned mesh its own material.
  - Root cause: Since a skinning change, previous-frame bone matrices were bound from the skeleton of the mesh that built the node. Meshes sharing a material share the node, so all of them used the first mesh previous pose.
  - Self-check (runtime): Create two skinned meshes with separate skeletons and one shared material, animate only the first, and display the velocity output. Pass when: The static mesh shows zero velocity.
  - Sources: https://github.com/mrdoob/three.js/issues/34974

- **Blender glTF collection export drops skin weights when the armature is in another collection** (`fm_blender_gltf_collection_export_drops_weights_when_armature_elsewhere`; engine blender; platforms pc; code type python; game types any)
  - Symptom: When a mesh and its armature are in different collections that each have a collection exporter, the exported mesh has no joint or weight attributes.
  - Fix: Link the armature into the mesh collection as well, so the collection exporter sees both, or export the mesh and armature together.
  - Root cause: A collection exporter exports only what is inside its collection, so an armature outside it is not considered for the mesh skin.
  - Self-check (runtime): Export all collections for a skinned mesh whose armature is in another collection, and check the glTF primitive has JOINTS_0 and WEIGHTS_0. Pass when: The exported mesh includes joint and weight attributes.
  - Sources: https://github.com/KhronosGroup/glTF-Blender-IO/issues/2738

- **Blender glTF export applies the Y-up rotation correction to animated cameras and lights even when Y Up is off** (`fm_blender_gltf_camera_light_rotation_animation_ignores_y_up_off`; engine blender; platforms pc; code type python; game types any)
  - Symptom: With Y Up disabled, a camera or light without rotation keyframes exports with the right orientation, but adding rotation keyframes changes its orientation.
  - Fix: Update Blender to a version that includes the fix, which applies the rotation correction only when Y Up is enabled, or avoid rotation animation on cameras and lights when exporting with Y Up off.
  - Root cause: The keyframe converters decided on rotation correction only from whether the object was a camera or light, and ignored the Y Up export setting.
  - Self-check (runtime): Export a camera with Y Up disabled, once without and once with rotation keyframes that do not change its rotation, and compare orientations. Pass when: The animated and static camera orientations match when Y Up is disabled.
  - Sources: https://github.com/KhronosGroup/glTF-Blender-IO/issues/2770, https://github.com/KhronosGroup/glTF-Blender-IO/pull/2801

- **Renaming an Armory armature at runtime stops Play Action from finding its actions** (`fm_armory_renaming_armature_breaks_play_action`; engine armory; platforms pc; code type haxe; game types any)
  - Symptom: After the Set Name node renames an armature, animation nodes such as Play Action From stop working.
  - Fix: Update Armory to a version where Set Name also updates the animation armature action references, or avoid renaming armatures at runtime.
  - Root cause: Animation actions were stored under the armature name, and renaming the armature left the actions referenced by the old name.
  - Self-check (runtime): Rename an armature with Set Name, then play an action on it. Pass when: The action plays after the rename.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2977

- **Armory crashes when playing a delta transform animation because export did not mark it as delta** (`fm_armory_delta_transform_animation_missing_has_delta_crashes`; engine armory; platforms pc; code type haxe; game types any)
  - Symptom: Playing an animation that uses delta transforms throws a runtime error while setting a transform component on null.
  - Fix: Update Armory to a version that sets has_delta during export for delta transform animations.
  - Root cause: The runtime expects the exported animation to carry has_delta so it initializes transform attributes, but the exporter did not set it.
  - Self-check (runtime): Export and play a delta transform animation and check for runtime errors. Pass when: Delta transform animations play without errors.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2822

- **A looping Roblox animation snaps at the loop point because it does not blend back to the start** (`fm_roblox_looping_animation_snaps_without_repeated_first_keyframe`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A looping animation jumps or pops when it returns from its last keyframe to its first.
  - Fix: Duplicate the first keyframes and use them as the final keyframes, so the end pose matches the start pose.
  - Root cause: A looping animation does not interpolate between its final keyframes and its first keyframes, so any difference between the end pose and the start pose appears as a snap.
  - Self-check (runtime): Play the looping animation and compare the pose on the last frame with the pose on the first frame. Pass when: The loop restarts without a visible jump.
  - Sources: https://create.roblox.com/docs/animation/editor

- **A custom Roblox rig animates around the wrong stationary part** (`fm_roblox_custom_rig_wrong_assembly_root_moves_wrong_part`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: In a custom rig with Motor6D joints, the part that should stay still moves, or the rig animates around an unexpected part.
  - Fix: Check that AssemblyRootPart is the part meant to stay stationary when the joints animate, and change assembly root selection if another part was chosen. Setting PrimaryPart does not set the assembly root.
  - Root cause: The assembly root is the stationary reference for the assembly, and PrimaryPart is a separate setting that does not control it.
  - Self-check (runtime): Play an animation on the custom rig and check which part stays stationary. Pass when: The intended root part stays stationary while the joints animate.
  - Sources: https://create.roblox.com/docs/animation/editor

- **A Roblox layered accessory with identical inner and outer cages deforms wrongly** (`fm_roblox_layered_accessory_identical_inner_outer_cage`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A layered accessory does not deform, or deforms unexpectedly, when equipped.
  - Fix: Make the outer cage enclose the accessory and differ from the inner cage: duplicate the inner cage and edit the areas where the accessory sits, offsetting vertices along their normals.
  - Root cause: The layered accessory system uses the difference between the inner and outer cages to determine the accessory. If the cages are exactly the same, it cannot determine the accessory properly.
  - Self-check (runtime): Compare the inner and outer cage meshes of each layered accessory and equip it on several body shapes. Pass when: The accessory deforms and layers as intended on the tested bodies.
  - Sources: https://create.roblox.com/docs/avatar/layered-accessories/caging-best-practices

### Wave 30 challenge nodes (8)

Added by Wave 30 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Disabling the Roblox emotes menu still lets players perform emotes with chat commands** (`fm_roblox_emotes_menu_disabled_chat_command_still_plays`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: The emotes menu is hidden, but players can still play emotes by typing commands such as /e dance.
  - Fix: Disabling the menu with StarterGui:SetCoreGuiEnabled does not block chat-command emotes. To stop user-owned emotes from loading, set StarterPlayer.UserEmotesEnabled to false in Studio; scripts cannot set that property.
  - Root cause: The emotes menu and chat-command emotes are separate paths, and loading of user-owned emotes is controlled by a Studio-only property.
  - Self-check (runtime): Disable the emotes menu, try a chat emote command, then set UserEmotesEnabled to false in Studio and check whether user-owned emotes load. Pass when: Emotes behave as intended for both the menu and chat commands.
  - Sources: https://create.roblox.com/docs/characters/emotes

- **Roblox layered clothing does not follow a target that is not R15 or has no Humanoid** (`fm_roblox_layered_clothing_missing_weld_on_non_r15_target`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A layered MeshPart stays in place or falls away when applied to a custom model that is not an R15 character.
  - Fix: If the target model is not R15, or has no Humanoid, add a Weld to the layering MeshPart and set Part0 and Part1 to link it to the model part hierarchy. On an R15 model with a Humanoid, the weld is created automatically.
  - Root cause: Automatic welding of layered clothing happens only for R15 models that include a Humanoid.
  - Self-check (runtime): Apply layered clothing to a non-R15 model with and without the Weld, and move the model. Pass when: The layered MeshPart follows the model when the Weld is set.
  - Sources: https://create.roblox.com/docs/characters/appearance

- **A procedural offset added to a Roblox joint driven by IKControl has no effect** (`fm_roblox_procedural_offset_on_ik_driven_joint_ignored`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A script multiplies a joint AnimationConstraint.Transform by a procedural offset, but a joint controlled by IKControl does not show the offset.
  - Fix: Use IKControl for looking at or reaching a target instead of computing joint angles, and do not add procedural offsets to joints that an IKControl drives. If joint limits stop IK from reaching its goal, set LimitsEnabled to false on the joint BallSocketConstraint.
  - Root cause: There is no way to apply an offset after the IK solve, so offsets on IK-driven joints are lost.
  - Self-check (runtime): Drive a joint with IKControl, apply a procedural offset to its Transform, and compare the pose with the same offset on a joint without IK. Pass when: Procedural offsets are applied only to joints that IKControl does not drive, and IK reaches its goal.
  - Sources: https://create.roblox.com/docs/animation/procedural-animation

- **Converting a Roblox game from R6 to R15 breaks tool grips or makes hit detection follow avatar proportions** (`fm_roblox_r6_to_r15_grip_attachment_and_hit_colliders`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: After switching player avatars to R15, tools attach in the wrong place, or melee reach changes with avatar size.
  - Fix: Move GripAttachment to the dedicated hand part, which does not exist on R6. Use gameplay colliders designed for the mechanic so hit detection does not follow the visible mesh; the Consistent Gameplay preset in Avatar Settings sets every avatar to the same height and box collider. Branch on Humanoid.RigType if both rigs must be supported.
  - Root cause: R15 has a separate hand part for GripAttachment, and visible avatar meshes vary in proportion, so hit detection tied to the mesh changes with the avatar.
  - Self-check (runtime): Equip tools and run hit tests with small and large avatars after conversion. Pass when: Tools attach to the hand, and hit reach stays the same across avatar proportions.
  - Sources: https://create.roblox.com/docs/characters/r6-only-to-r15-only

- **Child colliders of a PlayCanvas compound collider do not follow an animation** (`fm_playcanvas_compound_child_colliders_not_updated_by_animation`; engine playcanvas; platforms web; code type js_ts; game types any)
  - Symptom: An animated object with a compound collider collides as if its child colliders stayed in their old positions.
  - Fix: Disable and then enable the compound collider and all of its child collision components so the physics shapes are rebuilt at the animated positions.
  - Root cause: Animating the entity moves the child entities, but the compound collider does not update the child collider positions.
  - Self-check (runtime): Animate a child collider, then test collisions before and after toggling the colliders off and on. Pass when: Collisions match the animated child positions after the toggle.
  - Sources: https://github.com/playcanvas/engine/issues/4623

- **A PlayCanvas animated entity in a batch group loses its animations after a scene graph edit** (`fm_playcanvas_batched_animated_entity_loses_animation_after_scene_edit`; engine playcanvas; platforms web; code type js_ts; game types any)
  - Symptom: The entity animates until something is added, removed or disabled in the scene graph, then it becomes a static mesh.
  - Fix: Remove the animated entity from the batch group. Entities with animations should not be batched this way.
  - Root cause: Batching an animated entity can drop its animation state when the batch is rebuilt after a scene graph change.
  - Self-check (runtime): Batch an animated entity, edit the scene graph, and check whether animation continues. Pass when: The entity keeps animating after scene graph edits when it is not in a batch group.
  - Sources: https://github.com/playcanvas/engine/issues/8474

- **GDevelop 3D model animations disappear after an editor update** (`fm_gdevelop_3d_model_animations_missing_after_update`; engine gdevelop; platforms pc, web, mobile; code type js_ts; game types any)
  - Symptom: 3D models no longer show their animations. Objects added before the update hide the animation list, though an animation can still be chosen by number.
  - Fix: Update to the GDevelop version that includes the fix from pull request 6080.
  - Root cause: An editor update broke how 3D model animations were listed and played.
  - Self-check (runtime): Open a 3D model added before and after the update and play an animation. Pass when: 3D animations are listed and play.
  - Sources: https://github.com/4ian/GDevelop/issues/6081

- **Armory Set Object Rotation rotates every rigid body that has Animated enabled** (`fm_armory_set_object_rotation_rotates_all_animated_rigidbodies`; engine armory; platforms pc; code type haxe; game types any)
  - Symptom: Clicking one object rotates every clicked object that has a rigid body with Animated enabled. Rotate Object affects only one object.
  - Fix: Use Rotate Object, or update to an Armory version that includes pull request 2414, which fixes Set Object Rotation for animated rigid bodies.
  - Root cause: Set Object Rotation applied the rotation to all animated rigid bodies instead of the target object.
  - Self-check (runtime): Enable Animated on several rigid bodies, call Set Object Rotation on one, and check the others. Pass when: Only the targeted object rotates.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2413

### Wave 31 challenge nodes (9)

Added by Wave 31 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Blender 4.4 glTF export in NLA Tracks mode skips the first NLA action and repeats the last one** (`fm_blender_gltf_nla_tracks_skip_first_action_and_duplicate_last`; engine blender; platforms pc; code type python; game types any)
  - Symptom: A file with two NLA tracks, arms up and arms down, exports a glTF in which both animations have arms down. FBX export of the same file is correct.
  - Fix: Update Blender past the 4.4 NLA export bug. Until then, export with Actions mode and use the actions filter to leave out actions that should not be exported.
  - Root cause: In Blender 4.4.0 the NLA Tracks export indexed tracks incorrectly, skipping the first track action and writing the last animation data twice. Blender 4.3 did not have the problem, and the report linked it to the 4.4 NLA slot change.
  - Self-check (runtime): Export a rig with two distinct NLA tracks using Animation Mode NLA Tracks, then import the glTF and play each animation. Pass when: Each exported animation matches its own NLA track.
  - Sources: https://github.com/KhronosGroup/glTF-Blender-IO/issues/2519

- **Starting with Blender 4.4, exported glTF animation names come from the Action instead of the NLA track** (`fm_blender_44_gltf_animation_names_come_from_actions_not_nla`; engine blender; platforms pc; code type python; game types any)
  - Symptom: A pipeline that finds animations by the NLA track name, such as an MSFS export, breaks after upgrading from Blender 4.2 because the glTF animation name is now the Action name.
  - Fix: Name the Actions to the names the pipeline expects, or choose the earlier naming behavior at export with the merge animation mode. Starting in Blender 4.4 the NLA Tracks animation mode names each animation from the Action.
  - Root cause: Blender 4.4 changed the source of the exported animation name from the NLA track to the Action. The exporter maintainers confirmed this as intended behavior.
  - Self-check (runtime): Export the same file from Blender 4.2 and from Blender 4.4 or later, and compare the animation names in the glTF with the NLA track names and the Action names. Pass when: The exported animation names are the names the game or pipeline looks up.
  - Sources: https://github.com/KhronosGroup/glTF-Blender-IO/issues/2586

- **Switching Blender actions leaves bones that are not keyed in the new action at the previous action pose** (`fm_blender_switching_actions_keeps_unkeyed_bone_offsets`; engine blender; platforms pc; code type python; game types any)
  - Symptom: After exporting with Reset pose bones unchecked, some animation clips in the .blend file look wrong, for example the hands are no longer on the bar.
  - Fix: Leave Reset pose bones after each action enabled when exporting glTF. The change is Blender action switching, not the exporter: a bone that is not keyed in the new action keeps the value from the previous action.
  - Root cause: When Blender switches actions, bones that have no keys in the new action keep the pose left by the previous action. The export option resets pose bones between actions to avoid that.
  - Self-check (runtime): With two actions where one does not key every bone, switch from the first action to the second and back, and compare the unkeyed bones with the original clip. Pass when: Unkeyed bones return to their intended pose when actions change.
  - Sources: https://github.com/KhronosGroup/glTF-Blender-IO/issues/2461

- **A Rigify animation exports to glTF with wrong bone transforms in part of the rig** (`fm_blender_rigify_gltf_animation_wrong_from_non_uniform_scale`; engine blender; platforms pc; code type python; game types any)
  - Symptom: Part of an exported animation, such as a dress chain made with skin.basic_chain, does not match the animation in Blender.
  - Fix: Enable export_hierarchy_flatten_bones when non-uniform scaling produces matrices that glTF cannot store. Also keep bone influences within the target engine limit; the report said Godot supports at most 8.
  - Root cause: Some non-uniform scaling produces matrices that cannot be decomposed into the translation, rotation and scale that glTF stores. Flattening the bone hierarchy avoids that case.
  - Self-check (runtime): Export the Rigify animation with and without flattened bone hierarchy, reimport both, and compare the affected bones with the Blender animation. Pass when: The reimported animation matches Blender on the affected bones.
  - Sources: https://github.com/KhronosGroup/glTF-Blender-IO/issues/2223

- **A Blender alpha fade does not export to glTF, or exports with alpha mode mask** (`fm_blender_gltf_alpha_fade_needs_animation_pointer_and_blend_mode`; engine blender; platforms pc; code type python; game types any)
  - Symptom: Animating alpha from 1 to 0 does not export the animation, and a fade that starts at 0 exports with alpha mode mask, so the object does not blend.
  - Fix: Enable KHR_animation_pointer at export, available from Blender 4.2 beta in Scene and NLA Track animation modes, and update past the known bug where a fade that starts or ends at alpha 1 or 0 is dropped or exported as mask.
  - Root cause: Material alpha animation is exported through KHR_animation_pointer. A known exporter bug mishandled alpha moving between 0 and 1, including animations that start at alpha 1.
  - Self-check (runtime): Export NLA tracks that fade alpha from 1 to 0 and from 0 to 1, both directly and through a texture factor, and play them in a glTF viewer. Pass when: Each fade plays, and partial alpha uses blend rather than mask.
  - Sources: https://github.com/KhronosGroup/glTF-Blender-IO#2565;KhronosGroup/glTF-Blender-IO/issues/2268

- **PlayCanvas XR teleport lands short of the pointed spot because the head offset is not removed** (`fm_webxr_teleport_lands_short_by_camera_local_offset`; engine agnostic; platforms vr; code type none; game types vr_interaction)
  - Symptom: In VR, pointing at a spot on the ground and teleporting leaves the camera offset from that spot.
  - Fix: Subtract the camera local X and Z offset from the hit point before setting the navigation entity position, so the camera ends up above the target.
  - Root cause: In WebXR the camera local position is the physical head position in the play space. Moving the navigation entity to the hit point puts the camera at the hit point plus that local offset.
  - Self-check (runtime): Stand away from the center of the play space, teleport to a marked spot, and compare the head position with the spot. Pass when: The head ends directly above the pointed spot.
  - Sources: https://github.com/playcanvas/engine/issues/8408

- **Two Roblox animations at the same priority blend instead of one overriding the other** (`fm_roblox_same_animation_priority_blends_by_track_weight`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A custom animation plays together with another animation, such as idle or walk, and the limbs show a mix of both.
  - Fix: Give the animation that should win a higher priority. Priority runs from Action4 down through Action3, Action2, Action, Movement, Idle and Core. If two tracks share a priority, they blend by weight, and the weights are normalized if they sum to more than 1.
  - Root cause: A higher priority overrides a lower one per joint. Once the higher-priority weight on a joint exceeds 1, lower-priority tracks are not evaluated for that joint. Equal priorities blend in proportion to track weight.
  - Self-check (runtime): Play two animations on the same joints at the same priority, then raise the priority of one, and watch the joints. Pass when: The higher-priority animation controls the shared joints, and equal priorities blend only when that is intended.
  - Sources: https://create.roblox.com/docs/reference/engine/enums/AnimationPriority, https://create.roblox.com/docs/reference/engine/classes/AnimationTrack

- **A Roblox animation state machine picks randomly when two transitions are true with the same priority** (`fm_roblox_state_machine_equal_transition_priority_picks_at_random`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: When two transition expressions are both true, the state machine sometimes takes one transition and sometimes the other.
  - Fix: Give competing transitions different Priority values. The state machine evaluates the true transition with the highest Priority first, and chooses at random only when priorities are equal.
  - Root cause: Equal transition priorities do not define an order, so the chosen transition is random.
  - Self-check (runtime): Make two transitions from the same state true at once, first with equal priority and then with different priorities. Pass when: The higher-priority transition is always chosen when priorities differ.
  - Sources: https://create.roblox.com/docs/animation/graph-editor-state-machine

- **Roblox animation graph expressions do not support every math function or nested if** (`fm_roblox_animation_graph_expression_missing_math_and_nested_if`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A graph expression that calls math.frexp, math.noise or math.randomseed fails, math.modf returns only the integer part, and a nested if inside an if body is rejected.
  - Fix: Avoid those math functions in graph expressions. Use only the integer part of math.modf, or compute the rest elsewhere. Inside an if or else body, use only return or a standalone expression.
  - Root cause: Graph expressions support a subset of Luau. Some math library functions are not available, and multi-line if bodies do not allow nested if statements or local declarations.
  - Self-check (runtime): Evaluate expressions that use the unsupported math functions, math.modf, and a nested if. Pass when: Expressions use only supported functions and statement forms.
  - Sources: https://create.roblox.com/docs/animation/expressions

### Wave 32 challenge nodes (1)

Added by Wave 32 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **A Roblox character model without an outer cage cannot properly equip layered accessories** (`fm_roblox_character_without_outer_cage_cannot_equip_layered_accessories`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Layered accessories do not fit or deform correctly on a custom character.
  - Fix: Include an outer cage in the character model. Name the inner and outer cages after the primary mesh with _InnerCage and _OuterCage appended.
  - Root cause: Character models must include an outer cage in order to properly equip layered accessories. The cages are non-rendered meshes that define the inner and outer surfaces for WrapLayer or WrapTarget.
  - Self-check (runtime): Equip a layered accessory on the character and check that it follows the body without clipping. Pass when: Layered accessories fit the character.
  - Sources: https://create.roblox.com/docs/art/modeling/specifications

### Wave 33 Thin-Coverage Challenge Playbook & Micro-Insights

#### Roblox CameraType.Scriptable cutscene leaves camera stuck or snapping on exit if CameraSubject and mode are not restored (`ch_roblox_cutscene_scriptable_camera_restore`)
- **Symptom:** After a Roblox cutscene finishes or is skipped, the player cannot orbit the camera, the view stays stuck on the cutscene anchor, or the camera teleports abruptly.
- **Fix:** Disconnect the cutscene `RenderStepped` connection first, blend the camera CFrame toward the player's live character camera over 0.25–0.4 s, then restore `CameraSubject = humanoid`, `FieldOfView = savedFov`, and `CameraType = Enum.CameraType.Custom` inside a `finally`-style cleanup function invoked on both normal end and skip.
- **Micro-insights:**
  - Default PlayerScripts immediately override `CurrentCamera.CFrame` unless `CameraType == Enum.CameraType.Scriptable`, so set `Scriptable` before tweening and restore `Custom` only after disconnecting the cutscene driver.
  - Always re-fetch the player's current `Humanoid` on restore in case the character respawned mid-cutscene.
- **Self-check (runtime):** Run the cutscene to completion AND skip it at 10%, 50%, and 90% progress; assert `CurrentCamera.CameraType == Enum.CameraType.Custom` and mouse/touch orbit works within 0.5 s.
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/enums/CameraType)

#### Unity Timeline PlayableDirector Hold WrapMode or Post-Extrapolate locks player transform and camera after cutscene (`ch_unity_timeline_cutscene_extrapolation_lock`)
- **Symptom:** When a Unity Timeline cutscene reaches its end, the player character cannot move or the camera stays pinned to the final cutscene keyframe.
- **Fix:** Set `PlayableDirector.extrapolationMode = DirectorWrapMode.None`, call `director.Stop()` explicitly on completion or skip, disable cutscene-only virtual cameras so Cinemachine blends back to the gameplay camera, and re-enable player input only after `Stop()`.
- **Micro-insights:**
  - Timeline `Hold` mode keeps the playable graph active indefinitely, overriding physics/character-controller writes every LateUpdate.
  - For gap extrapolation between clips on the same track, set explicit `None` post-extrapolation on the final clip.
- **Self-check (runtime):** Play and skip a Timeline cutscene in Play Mode, then assert `director.state != PlayState.Playing` and player WASD input moves the character within 1 frame.
- **Sources:** [1](https://docs.unity3d.com/ScriptReference/Playables.PlayableDirector.html) [2](https://docs.unity3d.com/Packages/com.unity.timeline%401.6/manual/clp_gap_extrap.html)

#### Unreal Sequencer Keep State vs Restore State leaves camera cuts or actor transforms broken after cutscene (`ch_unreal_sequencer_restore_state_camera_cut`)
- **Symptom:** Exiting an Unreal Sequencer cutscene either traps the player inside the CineCamera or snaps a newly opened door/NPC back to its pre-cutscene pose.
- **Fix:** Set Camera Cut tracks to `Restore State` (with `bUnlockIfCameraCuts` enabled) so control returns cleanly to the PlayerController camera, and apply permanent gameplay changes (doors opened, teleports, quest flags) via deterministic gameplay events rather than `Keep State`.
- **Micro-insights:**
  - Mixing `Keep State` on gameplay actors with `Restore State` on cameras causes inconsistent results when players skip a sequence via `Stop()` vs `GoToEndAndStop()`.
  - Always bind `OnFinished` AND `OnStop` on `UMovieSceneSequencePlayer` to the same cleanup handler.
- **Self-check (runtime):** Run an Unreal PIE test that plays a Level Sequence to end and another that calls `Stop()` at 30%; assert both return ViewTarget to the PlayerPawn and leave doors/quest flags identical.
- **Sources:** [1](https://dev.epicgames.com/documentation/en-us/unreal-engine/sequencer-editor-reference) [2](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/MovieScene/UMovieSceneSequencePlayer)

#### Godot 4.3+ Web export AnimationPlayer audio clip track leaks across scenes and ignores player volume (`ch_godot_web_cutscene_animationplayer_audio_leak`)
- **Symptom:** Skipping a cutscene or changing scenes in a Godot HTML5 build leaves cutscene dialogue/SFX playing over the next level, or plays it at full volume regardless of `volume_db`.
- **Fix:** Explicitly call `animation_player.stop()` and `audio_player.stop()` before scene changes or cutscene skips, and control cutscene audio volume via the `AudioServer` bus (e.g. a dedicated `Cutscene` bus) instead of per-node `volume_db` on Web exports.
- **Micro-insights:**
  - Tracked in godotengine/godot#101653 (duplicate of #100816) and godotengine/godot#95811.
  - Master/Bus volume in `AudioServer` still attenuates web sample audio even when `AudioStreamPlayer.volume_db` is ignored.
- **Self-check (runtime):** In a Godot Web export, trigger a cutscene AnimationPlayer audio track, skip/change scenes mid-line, and assert zero active cutscene voices remain and bus volume sliders attenuate playback.
- **Sources:** [1](https://github.com/godotengine/godot/issues/101653) [2](https://github.com/godotengine/godot/issues/95811)

#### Skipping an in-engine cutscene skips quest flags, teleports, or leaves HUD/audio stuck without an idempotent ApplyEndState (`ch_cutscene_skip_idempotent_end_state`)
- **Symptom:** Players who skip a cutscene arrive in the wrong room, miss a required quest flag, lose their HUD, or hear overlapping dialogue during gameplay.
- **Fix:** Represent every cutscene's gameplay side effects as a single idempotent `ApplyCutsceneEndState()` function (set quest flags, place actors at final transforms, stop cutscene audio, restore HUD/camera/input) that runs unconditionally on BOTH natural completion and skip.
- **Micro-insights:**
  - Never put progression-critical state mutations exclusively inside mid-clip animation callbacks.
  - Making `ApplyCutsceneEndState()` idempotent guarantees double-triggers (e.g. pressing Skip on the final frame) never spawn duplicate bosses or double-grant items.
- **Self-check (runtime):** Run an automated skip-matrix test that skips each cutscene at 0%, 25%, 50%, 99%, and 100%, asserting identical quest flags, player position, HUD visibility, active audio count, and unlocked input.
- **Sources:** [1](https://docs.unity3d.com/ScriptReference/Playables.PlayableDirector.html) [2](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/MovieScene/UMovieSceneSequencePlayer) [3](https://create.roblox.com/docs/reference/engine/enums/CameraType)

#### Pre-rendered video cutscenes fail silently on WebGL and iOS Safari due to codec, autoplay, and inline restrictions (`ch_webgl_ios_video_cutscene_codec_autoplay`)
- **Symptom:** Video cutscenes play fine on desktop Chrome but show a black box, freeze, or hijack fullscreen on iOS Safari and WebGL builds.
- **Fix:** Encode H.264 (MP4, Baseline/Main profile, AAC audio, `faststart` moov atom) as the universal baseline (with optional WebM fallback), set `playsinline` on the `<video>` element, trigger playback directly from a user-gesture callback (or start muted with a clear Unmute tap), and always provide a Skip button and static fallback frame.
- **Micro-insights:**
  - Unity WebGL `VideoPlayer` requires URL source mode (`VideoSource.Url` from `StreamingAssets`) rather than embedded `VideoClip` assets.
  - Move the MP4 `moov` atom to the start of the file (`ffmpeg -movflags +faststart`) so streaming starts immediately without downloading the full video.
- **Self-check (runtime):** Test video cutscene playback on iOS Safari, Android Chrome, and Desktop Firefox/Chrome; verify playback starts within 1.5 s after tap, stays inline, preserves aspect ratio via letterbox/pillarbox, and skips cleanly.
- **Sources:** [1](https://docs.unity3d.com/2023.1/Documentation/Manual/class-VideoPlayer.html) [2](https://docs.unity3d.com/2023.2/Documentation/ScriptReference/Video.VideoPlayer.html)

#### GameMaker Sequences delay audio on HTML5 and produce spatial audio clicks on pre-draw updates (`ch_gamemaker_sequence_html5_audio_delay_artifacts`)
- **Symptom:** Cutscene sound effects inside a GameMaker Sequence fire late or silently on HTML5, or pop/click when spatialized.
- **Fix:** Upgrade to GameMaker Runtime >= 2024.1300.0.727 (which fixes both HTML5 Sequence audio head calculation and pre-draw spatial track restarts), unlock WebAudio on the first pointer/key gesture, and verify Sequence audio timing on HTML5 exports.
- **Micro-insights:**
  - HTML5 Sequence sound delay was fixed in IDE v2024.600.0.557 / Runtime v2024.600.0.572 (YoYoGames/GameMaker-Bugs#4966).
  - Spatial audio artifacts inside Sequences were fixed in IDE v2024.1300.0.714 / Runtime v2024.1300.0.727 (YoYoGames/GameMaker-Bugs#2362).
- **Self-check (runtime):** Export an HTML5 build containing a 2-second Sequence with a frame-0 audio cue and spatial emitter; verify audible sync on first playthrough with zero click artifacts.
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/4966) [2](https://github.com/YoYoGames/GameMaker-Bugs/issues/2362)

#### GDevelop video cutscenes stutter on Android exports; keep resolution/bitrate conservative or use in-engine scenes (`ch_gdevelop_android_video_cutscene_stutter`)
- **Symptom:** A video cutscene runs smoothly in desktop preview but drops frames and stutters heavily on Android devices.
- **Fix:** Prefer lightweight in-engine tween/camera cutscenes on mobile; when pre-rendered video is required, downscale to <= 720p H.264 at 24–30 FPS and <= 2 Mbps bitrate, and test on a mid-range Android phone.
- **Micro-insights:**
  - Tracked in 4ian/GDevelop#7193; WebGL video-to-texture uploads every frame bottleneck mobile WebView GPUs.
  - Preloading the video before entering the cutscene scene avoids initial decode stalls.
- **Self-check (measure):** Profile the exported Android APK during the video cutscene and verify frame time stays under 33 ms with zero audio-video desync.
- **Sources:** [1](https://github.com/4ian/GDevelop/issues/7193)

#### Roblox AnimationTrack fails to play or blends weakly when AnimationPriority ties with default locomotion (`ch_roblox_animation_priority_weight_blending`)
- **Symptom:** A custom swing or interaction animation barely moves the character's arms while walking, or gets overridden by idle/run.
- **Fix:** Assign explicit `Enum.AnimationPriority` tiers (`Idle` < `Movement` < `Action` < `Action2`–`Action4`), call `track:Play(fadeTime, weight, speed)` with explicit weight, and stop conflicting same-priority tracks before playing a new one.
- **Micro-insights:**
  - Roblox evaluates higher-priority `AnimationTrack`s strictly above lower-priority ones; equal-priority tracks blend proportionally by weight.
  - Load tracks on the `Animator` child of `Humanoid` (`Humanoid:WaitForChild("Animator")`), not the deprecated `Humanoid:LoadAnimation`.
- **Self-check (runtime):** Trigger each action animation while running at full walk speed and assert `track.Priority.Value >= Enum.AnimationPriority.Action.Value` and expected upper-body pose.
- **Sources:** [1](https://create.roblox.com/docs/animation/using)

#### Roblox Humanoid:ApplyDescription yields and can fail or reset accessories if called client-side or without pcall (`ch_roblox_humanoid_applydescription_rig_reset_stall`)
- **Symptom:** Character customization fails silently, throws an HTTP/asset-load error, or leaves a player with missing limbs/accessories.
- **Fix:** Invoke `Humanoid:ApplyDescription` (or `ApplyDescriptionReset`) strictly on the server inside `pcall`, serialize concurrent requests per player with a per-user lock, and re-bind any custom character attachments/welds after `ApplyDescription` completes.
- **Micro-insights:**
  - `ApplyDescription` yields while fetching catalog assets and rebuilds joints/accessories, which can break cached Weld/Motor6D references.
  - Use `Players:GetHumanoidDescriptionFromUserId` inside `pcall` with a fallback default description when Roblox web APIs are transiently unavailable.
- **Self-check (runtime):** Trigger two rapid outfit swaps on a live character in Studio server test and verify final limbs, accessories, and custom tool welds are intact with zero errors.
- **Sources:** [1](https://create.roblox.com/docs/animation/using)

#### Blender glTF export produces faceted normals when Apply Modifiers is left unchecked (`ch_blender_gltf_export_unapplied_modifiers_normals`)
- **Symptom:** A character or hard-surface mesh looks smooth in Blender's viewport but imports with faceted/flat shading in the game engine.
- **Fix:** Enable `Apply Modifiers` in the Blender glTF exporter preset (and disable/exclude Armature modifier during bake if skinned, or keep Armature last so skinning stays intact), and verify exported custom normals in a glTF viewer before importing.
- **Micro-insights:**
  - Confirmed in KhronosGroup/glTF-Blender-IO#2498: unapplied normal-affecting modifiers are the most common cause of 'broken normals' on glTF export.
  - Save a team-shared Blender glTF export preset JSON so every artist exports with identical flags.
- **Self-check (build):** Inspect exported `.glb` files in CI using a glTF validator/script and check vertex normal smoothness & triangle budget against target thresholds.
- **Sources:** [1](https://github.com/KhronosGroup/glTF-Blender-IO/issues/2498)

#### WebXR controllers stay visible and frozen when headset enters system UI (visible-blurred) or unmounts (`ch_vr_webxr_system_ui_frozen_controllers`)
- **Symptom:** When a VR player opens the headset system overlay or takes off the headset, in-game hands/controllers freeze in space and gameplay/audio continues.
- **Fix:** Listen to `XRSession`'s `visibilitychange` event: hide controller/hand meshes and suspend gameplay input on `visible-blurred`, and pause gameplay, audio, and video immediately on `hidden`.
- **Micro-insights:**
  - Tracked in mrdoob/three.js#20729 and immersive-web/webxr#1396.
  - Do not assume `visible-blurred` stops `requestAnimationFrame`—the scene still renders behind the OS dialog, so hide frozen controller models explicitly.
- **Self-check (runtime):** In a VR headset, press the system menu button mid-scene and verify in-game controller meshes hide and gameplay/timers pause until `visible` returns.
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/20729) [2](https://github.com/immersive-web/webxr/issues/1396)

#### Godot OpenXR exiting VR mode into 2D/flat camera produces black 3D render image with UI still visible (`ch_vr_godot_openxr_exit_black_render_region`)
- **Symptom:** Switching out of OpenXR into a regular camera view turns the 3D viewport completely black while HUD elements remain visible.
- **Fix:** Reset the viewport size/render region and re-activate the flat camera on the next frame after setting `use_xr = false` (or upgrade to the fixed Godot 4.8 build resolving #125983), and test hybrid XR-to-flat transitions on both Vulkan and D3D12.
- **Micro-insights:**
  - Exact engine error logged in godotengine/godot#125983: `draw_list_begin: When supplying a custom region, it must be contained within the framebuffer`.
  - Always verify hybrid VR/flat camera switches on real OpenXR hardware, not just desktop stubs.
- **Self-check (runtime):** Enter OpenXR, exit back to a flat camera, and assert zero `draw_list_begin` errors and non-black 3D pixels in the center of the viewport.
- **Sources:** [1](https://github.com/godotengine/godot/issues/125983)

#### BabylonJS WebXR lens flares compute from rig camera instead of per-eye XR camera causing stereo desync (consider_but_test) (`ch_vr_babylon_xr_lens_flare_rig_camera_desync`)
- **Symptom:** Lens flares or screen-space glows appear offset between left and right eyes in VR, causing immediate eye strain.
- **Fix:** Avoid 2D screen-space lens flare systems in stereo VR; replace them with world-space billboarded glow meshes or per-eye stereo-aware bloom shaders, and verify comfort in-headset.
- **Micro-insights:**
  - BabylonJS/Babylon.js#9826 was closed for inactivity after confirming rig-camera flare attachment differs from stereo eye projection; kept as consider_but_test.
  - Any 2D screen-space post effect that projects from a single center camera breaks stereo disparity in VR.
- **Self-check (runtime):** Inspect bright light sources in a VR headset with left and right eyes alternately closed; assert glow positions align with the 3D light source in both eyes.
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/issues/9826)

#### Unreal OpenXR HUD text looks blurry or clips into world geometry without Stereo Layers (`ch_vr_unreal_openxr_stereo_layer_instanced_stereo`)
- **Symptom:** VR HUD text is hard to read due to distortion blur or gets occluded by props when the player stands near a wall.
- **Fix:** Use Unreal's `UStereoLayerComponent` (Face-Locked or World-Locked Quad/Cylinder) for critical readable UI/subtitles, keep active stereo layer count within the headset compositor limit (typically <= 4–8 layers on standalone Quest), and enable `bLiveTexture` only on layers that actually update every frame.
- **Micro-insights:**
  - OpenXR compositor stereo layers bypass the eye-buffer double-resampling step, dramatically improving small-text legibility.
  - Exceeding the standalone headset's max compositor layer count silently drops extra layers.
- **Self-check (runtime):** Verify critical VR menu text renders via `UStereoLayerComponent`, stays legible at 1.5 m virtual distance, and total active stereo layers never exceed 4.
- **Sources:** [1](https://dev.epicgames.com/documentation/en-us/unreal-engine/openxr-stereo-layers-quick-start-in-unreal-engine)

### Wave 34 Thin-Coverage Challenge Playbook & Micro-Insights

#### Roblox Dynamic Heads fail facial animation or accessory deformation if any of the 4 rig layers is missing (`ch_roblox_dynamic_head_four_layer_rig_validation`)
- **Symptom:** Imported custom heads either fail Marketplace/Studio validation, ignore facial emotes, or detach facial accessories during speech/expressions.
- **Fix:** Author and validate all four layers (Head mesh + PBR textures, FACS `FaceControls` rig poses, inner/outer cage meshes for deforming facial accessories, and named attachment points for hair/hats) before exporting from Blender/Maya to Studio.
- **Micro-insights:**
  - Cage meshes specifically drive facial-accessory deformation (such as beards moving with jaw open), separate from rigid hat/hair `Attachment` points.
  - Validate `FaceControls` directly in Roblox Studio's Avatar Setup / Animation Editor before publishing.
- **Self-check (static):** Run a Studio script check on imported head models asserting `FaceControls`, inner/outer `WrapTarget` cage meshes, and required `Attachment` instances all exist.
- **Sources:** [1](https://create.roblox.com/docs/art/characters/facial-animation)

#### Roblox AnimationTrack layers fight or vanish unless explicit Enum.AnimationPriority tiers and weights are set (`ch_roblox_animation_track_priority_weight_override`)
- **Symptom:** Character attack, jump, or cutscene animations partially blend with walk/idle cycles or fail to show on limbs.
- **Fix:** Assign explicit `Enum.AnimationPriority` tiers per animation category (`Idle`, `Movement`, `Action`, `Action2`–`Action4` for layered overrides), and control transitions with `track:Play(fadeTime, weight, speed)` and `track:AdjustWeight()`.
- **Micro-insights:**
  - Roblox provides `Action`, `Action2`, `Action3`, and `Action4` specifically so layered upper-body or cutscene tracks can override base actions without fighting at equal priority.
  - Always stop or fade out old looping tracks on state exit so stale equal-priority weights do not dilute new animations.
- **Self-check (runtime):** In a Roblox playtest, print `Animator:GetPlayingAnimationTracks()` during combat/movement transitions and assert no two conflicting full-body tracks share the same priority.
- **Sources:** [1](https://create.roblox.com/docs/animation/using)

#### Roblox animations fail to replicate when loaded on deprecated Humanoid or client-created Animator (`ch_roblox_animator_server_vs_client_replication_split`)
- **Symptom:** Player or NPC animations play locally on one screen but appear frozen in T-pose or idle to other connected clients.
- **Fix:** Ensure the `Animator` instance is created on the server inside `Humanoid` (or `AnimationController` for non-humanoid rigs). Load and play player-character tracks on the owning client's `Animator` (which replicates automatically) and NPC tracks on the server `Animator`.
- **Micro-insights:**
  - Client-created `Animator` instances never replicate played tracks to the server or other clients.
  - Do not mix server-played and client-played tracks on the same character `Animator` without explicit ownership handoff.
- **Self-check (static):** Grep Luau scripts for `:LoadAnimation(` on `Humanoid` or `Instance.new("Animator")` inside LocalScripts and fail CI if found.
- **Sources:** [1](https://create.roblox.com/docs/animation/using)

#### Phaser 3 Spine 3.8 plugin leaks GPU memory when combined with preFX in the same scene (`ch_phaser_spine_prefx_scene_memory_leak`)
- **Symptom:** Browser GPU memory climbs steadily every second in scenes containing both `preFX` effects and Spine 3.8 characters.
- **Fix:** Migrate to the official Esoteric Software `spine-phaser-v4` runtime (Phaser 4 / maintained Spine runtime) or remove `preFX` from scenes using legacy Phaser 3 Spine 3.8 objects (using `postFX` or separate render layers instead).
- **Micro-insights:**
  - Legacy Phaser 3 Spine plugin is unmaintained; Esoteric Software maintains the official `spine-phaser-v4` runtime.
  - Monitor `renderer.pipelines` and browser Task Manager GPU memory across a 5-minute idle scene test to catch FBO leaks early.
- **Self-check (measure):** Run a 3-minute headless Chromium scene test with Spine characters and FX enabled and assert WebGL texture/FBO count stays flat after warmup.
- **Sources:** [1](https://github.com/phaserjs/phaser/issues/6856)

#### Phaser Canvas Spine objects inside scaled Containers ignore camera zoom (`ch_phaser_spine_canvas_scaled_container_camera_zoom`)
- **Symptom:** Spine characters render at the wrong size or drift off their container position whenever camera zoom changes in Canvas mode.
- **Fix:** Use the WebGL renderer (`Phaser.WEBGL`) or migrate to the official `spine-phaser-v4` runtime; if Canvas mode is mandatory, keep Spine objects outside scaled Containers and apply scale directly on the Spine GameObject.
- **Micro-insights:**
  - Canvas 2D context transform stacks in legacy Spine plugins overwrite rather than concatenate parent Container + Camera zoom matrices.
  - Test every cutscene camera zoom in both WebGL and Canvas fallback modes if supporting low-end WebViews.
- **Self-check (runtime):** Zoom camera to 1.5x on a Spine character inside a 0.5x Container and assert rendered bounding box matches world-to-screen projection within 2 px.
- **Sources:** [1](https://github.com/phaserjs/phaser/issues/5596)

#### Phaser 3.60+ WebGL video playback drops frames in Android WebView cutscenes (`ch_phaser_android_webview_video_frame_drops_webgl`)
- **Symptom:** Cutscene or background videos stutter heavily in Android WebView apps under Phaser 3.60+ while playing smoothly on desktop browsers.
- **Fix:** Render cutscene videos through an overlaid Phaser DOM Element (`<video>`) so Android hardware video composition bypasses per-frame WebGL `texImage2D` uploads, or use `type: Phaser.CANVAS` for video-heavy WebView builds.
- **Micro-insights:**
  - Android WebView WebGL video-to-texture copies often fall back to slow CPU readbacks on mid-tier mobile GPUs.
  - DOM `<video>` overlays leverage native hardware media decoders directly with zero WebGL texture upload stalls.
- **Self-check (measure):** Measure `video.getVideoPlaybackQuality().droppedVideoFrames` over a 15-second cutscene inside Android WebView and assert dropped frames stay under 2%.
- **Sources:** [1](https://github.com/phaserjs/phaser/issues/7075)

#### GDevelop Video objects fail to resize cleanly until metadata loads (`ch_gdevelop_video_object_resize_aspect_lock`)
- **Symptom:** Cutscene or tutorial Video objects render at their raw intrinsic pixel size or refuse to resize to fit the scene layout.
- **Fix:** Use a current GDevelop build with Video object width/height resize support and apply target dimensions (preserving aspect ratio) after the video is loaded/playing, verifying across 16:9 and ultrawide viewports.
- **Micro-insights:**
  - HTML5 `<video>` reports `videoWidth === 0` until `loadedmetadata` fires; sizing calculations run at scene start before metadata can lock to fallback dimensions.
  - Letterbox cutscene video layers explicitly so different aspect ratios never stretch character art.
- **Self-check (runtime):** Resize viewport to 1280x720 and 1920x1080 during cutscene playback and assert Video object bounding box matches target aspect-locked rect.
- **Sources:** [1](https://github.com/4ian/GDevelop/issues/6027)

#### GDevelop Piskel sprite edits duplicate image files and bloat project JSON manifests (`ch_gdevelop_piskel_sprite_edit_file_duplication_bloat`)
- **Symptom:** Project folder accumulates dozens of unused `-1.png`/`-2.png` sprite copies and `game.json` grows unexpectedly large after animation polish passes.
- **Fix:** Run GDevelop's Resource Manager 'Remove unused resources' cleanup (and remove orphaned image files from the project folder) before every release export, or edit source PNGs in-place with an external sprite editor.
- **Micro-insights:**
  - Orphaned sprite frames still referenced in `game.json` get bundled into HTML5/mobile exports and slow down initial preload.
  - Add a CI check comparing files in the asset directory against actively referenced resource names in `game.json`.
- **Self-check (static):** Parse `game.json` resources and fail CI if unreferenced PNGs exist in the project directory or duplicate sprite hashes exceed threshold.
- **Sources:** [1](https://github.com/4ian/GDevelop/issues/2887)

#### SceneKit character outline via cloned front-culled mesh pushed along vertex normals (`ch_ios_scenekit_outline_cloned_backface_normal_push`)
- **Symptom:** Attempting to scale a cloned outline mesh uniformly fails on concave characters (limbs/ears detach from the silhouette).
- **Fix:** Clone the `SCNNode`, copy its geometry, assign a constant-lighting outline material with `cullMode = .front`, and attach a `.geometry` shader modifier that offsets `_geometry.position.xyz += normalize(_geometry.normal) * outlineWidth`.
- **Micro-insights:**
  - Hard-edged cubes with split normals will gap at corners unless smoothed/averaged normals are baked or stored in a vertex color channel.
  - Attribution: paraphrased from verified Stack Overflow Q&A 53394751 (CC BY-SA 4.0).
- **Self-check (runtime):** Render an outlined character mesh from 4 orbit angles and verify continuous silhouette border with no interior face z-fighting.
- **Sources:** [1](https://stackoverflow.com/q/53394751)

#### SceneKit geometry shader modifiers require Metal-compatible syntax when running on Apple Metal backend (`ch_ios_scenekit_geometry_shader_modifier_metal_fallback`)
- **Symptom:** A SceneKit `.geometry` shader modifier works on OpenGL/Simulator or compiles silently with console warnings while rendering broken or un-deformed geometry on Metal devices.
- **Fix:** Use SceneKit's documented Metal-compatible `#pragma arguments` and `_geometry` / `scn_node` semantics (or explicit Metal Shading Language with `SCNProgram` when complex vertex deformation is needed), and test on physical Metal hardware.
- **Micro-insights:**
  - Always inspect Xcode console for `SceneKit: error, C3DProgramHashCodeStore` shader translation failures, which SceneKit logs without throwing a Swift exception.
  - Attribution: paraphrased from verified Stack Overflow Q&A 37762535 (CC BY-SA 4.0).
- **Self-check (runtime):** Boot the SceneKit test scene on Metal and assert zero `SceneKit: error` shader-compilation log lines.
- **Sources:** [1](https://stackoverflow.com/q/37762535)

#### Godot visionOS immersive XR freezes when any material reads depth or screen texture (`ch_vr_godot_visionos_depth_screen_texture_freeze`)
- **Symptom:** Immersive XR headset rendering freezes as soon as an object with a refraction, soft-particle, or depth-fade shader enters the camera frustum on visionOS.
- **Fix:** Disable or swap out `hint_depth_texture` and `hint_screen_texture` materials on visionOS/mobile XR targets (using alpha-faded or precomputed vertex/rim shaders instead) until the patched Forward Mobile multiview resolve lands.
- **Micro-insights:**
  - Even a single off-hero particle or glass prop reading `hint_screen_texture` triggers a full-frame resolve stall in Forward Mobile XR.
  - Audit every `.gdshader` in CI for `hint_depth_texture` and `hint_screen_texture` on mobile/standalone XR builds.
- **Self-check (static):** Grep all `.gdshader` files bundled for XR builds for `hint_depth_texture` or `hint_screen_texture` and fail unless explicitly gated off for visionOS.
- **Sources:** [1](https://github.com/godotengine/godot/issues/125166)

#### Godot VoxelGI spams uniform_set_create errors in stereo XR rendering (`ch_vr_godot_voxelgi_uniform_set_create_error_spam`)
- **Symptom:** Console floods with `uniform_set_create` errors every frame in VR mode, degrading frame pacing and hiding real errors.
- **Fix:** Disable `VoxelGI` for XR viewports and use baked `LightmapGI` plus `ReflectionProbe` (which also meet standalone VR frame budgets far more reliably).
- **Micro-insights:**
  - Dynamic VoxelGI is already too heavy for 72–90 Hz standalone VR budgets; baked `LightmapGI` eliminates both the uniform-set error spam and GPU spikes.
  - Fail VR smoke tests on any per-frame renderer error log repetition.
- **Self-check (runtime):** Run a 10-second OpenXR scene test and assert zero `uniform_set_create` errors in engine stderr.
- **Sources:** [1](https://github.com/godotengine/godot/issues/124803)

### Wave 35 Thin-Coverage Challenge Playbook & Micro-Insights

#### Roblox character controller simulation callbacks break the frame when they yield (`fm_roblox_character_controller_callback_yields_break_frame`)
- **Symptom:** Custom character abilities misbehave or stall because a simulation callback yields.
- **Fix:** Never yield inside character controller callbacks; do not call task.wait() or WaitForChild() there. Set an attribute in the callback and respond from a regular script for lifecycle work such as Destroy().
- **Core insight:** Character controller callbacks run synchronously, so they must never yield; defer lifecycle work through attributes.
- **Micro-insights:**
  - Callbacks run inside the engine's synchronous step, so yielding breaks the frame.
  - Simulation callbacks restrict some DataModel operations, including Destroy().
  - Attributes and physics updates are allowed inside a callback.
- **Self-check (static):** Scan functions bound as character controller callbacks for yielding calls (task.wait, wait, WaitForChild) and restricted calls such as Destroy. Pass when: No simulation callback contains a yielding or restricted call.
- **Sources:** [1](https://create.roblox.com/docs/characters/character-controller-library/index)

#### Roblox audio exported as MP3 gains a few milliseconds of silence at the start (`fm_roblox_mp3_export_adds_leading_silence`)
- **Symptom:** Looped or tightly timed sounds exported as MP3 start slightly late or leave a gap at the loop point.
- **Fix:** Do not use the .mp3 output format for timing-critical audio; export a format that does not add leading silence.
- **Core insight:** MP3 export adds a few milliseconds of silence at the start, which breaks tight loops and timing.
- **Micro-insights:**
  - Roblox's Reaper audio guide warns that MP3 output adds a few milliseconds of silence to the beginning of the audio.
  - The gap is most noticeable on loops and rhythm cues.
- **Self-check (static):** For looping or beat-synced sounds, assert the asset is not MP3, or measure leading silence and assert it is near zero. Pass when: Timing-critical sounds have no leading silence.
- **Sources:** [1](https://create.roblox.com/docs/art/reaper)

#### PixiJS spritesheet animations wobble on iOS in WebGL mode (`fm_pixijs_ios_spritesheet_animation_wobbles`)
- **Symptom:** Spritesheet animations shimmer or wobble only on iOS devices using WebGL.
- **Fix:** Set the fragment precision to highp on the affected iOS devices only, for example PIXI.settings.PRECISION_FRAGMENT = 'highp' in older PixiJS, because some devices do not support highp.
- **Core insight:** iOS WebGL spritesheet wobble comes from low fragment precision; raise it to highp only on affected devices.
- **Micro-insights:**
  - The wobble was seen only on iOS devices in WebGL mode, not in other browsers.
  - Some devices do not support highp, so enable it only where the wobble happens.
- **Self-check (runtime):** Play the spritesheet on an iOS WebGL device and compare frame positions across frames; assert no sub-pixel wobble. Pass when: Spritesheet frames stay stable on iOS.
- **Sources:** [1](https://github.com/pixijs/pixijs/issues/3742)

#### GameMaker skeletal sprite vanishes because skeleton_get_minmax bounds are in a different space (`fm_gamemaker_skeleton_bounds_wrong_space_in_isometric_view`)
- **Symptom:** In an isometric game, a skeletal character disappears when moved, because the game treats it as outside the camera view; skeleton_get_minmax returns changed coordinates although the character's x and y did not change.
- **Fix:** Keep bounds and positions in the same space. Transform the character coordinates into the space used for drawing, but do not transform the skeleton bounds the same way if they are already in that space.
- **Core insight:** Compare skeletal bounds and view in the same coordinate space, or isometric characters get culled while on screen.
- **Micro-insights:**
  - Positions were transformed into iso space for drawing but the sprite is then drawn back in room space.
  - The reporter concluded: translate the character coordinates but not the bbox.
- **Self-check (runtime):** Move the skeletal character across the isometric view and assert it stays visible while its bounds overlap the camera. Pass when: The character remains visible whenever its true bounds overlap the view.
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/8442)

#### Netcode for GameObjects NetworkRigidbody forces non-kinematic on ownership change (`fm_unity_ngo_networkrigidbody_forces_non_kinematic_on_ownership_change`)
- **Symptom:** A rigidbody deliberately made kinematic for gameplay becomes non-kinematic when ownership changes.
- **Fix:** Expect NetworkRigidbody to manage the kinematic state on ownership changes, and re-apply the intended kinematic state after ownership changes, or avoid NetworkRigidbody on objects whose kinematic state is controlled by gameplay or XR interaction systems.
- **Core insight:** NetworkRigidbody can reset a kinematic rigidbody to non-kinematic when ownership changes.
- **Micro-insights:**
  - The reporter spent hours debugging before finding ownership changes reset kinematic.
  - Commenters noted conflicts with VR packages such as TiliaVR and XR Interaction Toolkit, which manage kinematic state of grabbed objects.
- **Self-check (runtime):** Make a networked rigidbody kinematic, change ownership, and assert it is still kinematic. Pass when: Kinematic state set by gameplay survives ownership changes.
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/2494)

#### Blender glTF export distorts animations that were not selected at export (`fm_blender_gltf_unselected_animations_distorted_hidden_override`)
- **Symptom:** Exported glTF animations produce warped poses, but only for actions that were not selected in the Action Editor at export; the selected action exports correctly.
- **Fix:** Update the Blender glTF exporter past fix 69746b2. If stuck on an older exporter, make sure the armature is visible and evaluated, and compare each exported action against Blender playback.
- **Core insight:** Older Blender glTF exporters distorted actions that were not selected at export.
- **Micro-insights:**
  - Whichever action is currently selected exports correctly, but actions which are not selected are incorrect.
  - The bug was fixed by commit 69746b2b31eeee080d5dfd3c74f1e02742795ed2.
- **Self-check (runtime):** Export all actions, play each in a glTF viewer, and compare bone poses with Blender at matching frames. Pass when: Every exported action matches its Blender playback.
- **Sources:** [1](https://github.com/KhronosGroup/glTF-Blender-IO/issues/1539)

#### Blender rigged animation is distorted in glTF because of IK bones and Apply Modifiers (`fm_blender_gltf_ik_and_apply_modifiers_distort_rigged_animation`)
- **Symptom:** A rigged animation plays correctly in Blender but exports to glTF with disconnected or strangely moving limbs.
- **Fix:** Bake IK into the animation before export. If a mirror modifier must be applied, apply it manually in Blender and export without the Apply Modifiers option, because that option also applies the Armature modifier and distorts the mesh.
- **Core insight:** Bake IK and apply mirror modifiers manually, because glTF export does not keep IK and Apply Modifiers also applies the armature.
- **Micro-insights:**
  - IK bones that partially drive the animation won't translate correctly and must be baked.
  - Apply Modifiers also applies the Armature modifier, which distorts the mesh.
  - Applying location/rotation/scale or deleting the Armature modifier did not fix it.
- **Nearby-solution trace:** fm_blender_auto_ik_moves_bones_up_to_root
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Export the rig and compare limb positions in a glTF viewer with Blender playback. Pass when: Exported animation matches Blender playback.
- **Sources:** [1](https://stackoverflow.com/questions/51491653)

#### Unreal spring arm collision test pulls the camera to the player's feet (`fm_unreal_spring_arm_collision_pulls_camera_to_feet`)
- **Symptom:** The third-person camera sits at the player's feet instead of behind the character.
- **Fix:** Check spring arm collision: if the probe hits nearby geometry or the character, the arm shortens. Adjust collision settings or disable the collision test (bDoCollisionTest = false) when it is not wanted.
- **Core insight:** A spring arm collision probe that hits something pulls the camera in, sometimes to the feet.
- **Micro-insights:**
  - Disabling the spring arm collision test fixed the reported case.
  - The camera details panel not showing can be a separate editor selection issue.
- **Nearby-solution trace:** ch_spring_arm_camera_wall_clipping
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Stand in the spawn area and assert the camera stays near the end of the spring arm. Pass when: The camera remains at the intended distance behind the character.
- **Sources:** [1](https://stackoverflow.com/questions/77184756)

#### Armory copy-location constraint lags one step behind physics (`fm_armory_copy_location_runs_before_physics_update`)
- **Symptom:** An object copying the location of a physics-driven object trails it by a frame.
- **Fix:** Update Armory so lateUpdate is guaranteed to run after the physics update. As a workaround, register the late update after initialization so the physics update is queued first.
- **Core insight:** Copy-location lagged because it ran before physics; late updates must run after physics.
- **Micro-insights:**
  - lateUpdate is guaranteed to be called after physics update now.
  - Moving notifyOnLateUpdate from new() into the init callback let physics be queued first.
- **Self-check (runtime):** Move the physics source and compare the follower position each frame; assert no one-frame lag. Pass when: The follower matches the source in the same frame.
- **Sources:** [1](https://github.com/armory3d/armory_legacy/issues/872)

## Wave 37: Challenge Playbook & Micro-Insights

### Roblox layered clothing shows artifacts or fails to stretch when the clothing mesh leaves its cage volume (`ch_roblox_layered_clothing_outside_cage_volume`)
- **Platforms / Engine / Language:** roblox | `roblox` | none
- **Symptom:** Layered clothing shows holes or artifacts over other clothing, or parts of the clothing stay unmoved while the rest deforms.
- **Root cause:** Roblox deforms layered clothing using the inner and outer cages: clothing inside the inner cage causes artifacts over other layers, and clothing outside the outer cage is not deformed.
- **Fix:** Move the clothing mesh so it lies entirely between the inner and outer cages, keep the outer cage close to the clothing, and make sure the outer cage encloses the inner cage.
- **Self-check (static):** In the modeling tool, check clothing vertices against the inner and outer cages, then equip the item over another layered item in Studio and capture several poses. Pass when: All clothing vertices that should deform lie between the cages, and stacked layers fit without artifacts.
- **Micro-insights:** Leaving a protrusion outside the outer cage can be intentional. An oversized gap between the clothing and the outer cage can itself cause severe deformation with additional layers.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-37-troubleshooting)
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/avatar/layered-accessories/caging-best-practices.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox dynamic head validation cannot project facial landmarks or detect their animation (`ch_roblox_dynamic_head_landmark_projection_fails`)
- **Platforms / Engine / Language:** roblox | `roblox` | none
- **Symptom:** Dynamic head validation fails with errors that landmarks cannot be projected or that animations do not displace the landmarks.
- **Root cause:** Landmark projection needs an uninterrupted head surface beneath a cage that is positioned over it; landmarks on separate eyeballs or on areas that do not move cannot show the expected facial motion.
- **Fix:** Place cage landmark vertices directly over the matching facial areas, keep the cage outside and close to the head, close holes or gaps under the landmarks, and project landmarks onto the head mesh rather than separate eyeball or mouthbag meshes, widening the projection area slightly if needed.
- **Self-check (runtime):** Run head validation for every required expression and check that every landmark projects onto the head mesh and moves during that expression. Pass when: All landmarks project and each facial expression displaces its landmarks.
- **Micro-insights:** A cage that extends too far beyond the head can also fail projection. If the head's separate eyes and mouth are distinct meshes, the landmarks still belong on the head mesh.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-37-troubleshooting)
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/avatar/dynamic-heads/validate.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox facial-animation head import fails on corrective poses or duplicate joint names (`ch_roblox_dynamic_head_corrective_import_errors`)
- **Platforms / Engine / Language:** roblox | `roblox` | none
- **Symptom:** Importing a head with facial animation fails because a corrective is invalid, a FACS control name is unknown, or more than one joint has the same name.
- **Root cause:** The importer resolves facial poses and joints by name and supports only a limited corrective format.
- **Fix:** Give every joint a unique name, rename unknown controls to standard FACS poses, and fix correctives so each uses at most three controls, excludes Neutral, lists no control twice, and has each of its base poses defined. Delete a corrective that needs more than three control names.
- **Self-check (static):** Before export, scan the rig and facial metadata for duplicate joint names, unknown FACS names and invalid corrective definitions, and fail the export on any mismatch. Pass when: The pre-export scan reports no errors and Studio imports the head without facial-animation errors.
- **Micro-insights:** Correctives support at most 3 control names. Extra attributes that store frame numbers must be named Frame0, Frame1 and so on.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-37-troubleshooting)
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/avatar/dynamic-heads/test.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox character appearance does not match its description after direct asset changes (`ch_roblox_appearance_mixed_direct_asset_changes`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** After a script adds or removes clothing or other assets directly and then applies a HumanoidDescription, the character's look is stale or undefined.
- **Root cause:** Optimized description application assumes that no other code changes the character between calls, so direct asset changes can leave the character out of sync.
- **Fix:** Make each appearance change through one path: read the character's current description with Humanoid:GetAppliedDescription(), change that description, and apply it with Humanoid:ApplyDescriptionAsync(), without also changing the character's assets directly.
- **Self-check (runtime):** Apply two successive appearance changes to the same character and compare every resulting asset with the description requested after each change. Pass when: The character's assets exactly match the last applied description after every change.
- **Micro-insights:** The creator guide still shows ApplyDescription; the engine reference marks ApplyDescription deprecated and says new work should use ApplyDescriptionAsync.
- **Currency:** outdated detail. Read Humanoid:GetAppliedDescription(), edit that description, and apply it with Humanoid:ApplyDescriptionAsync().
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-37-troubleshooting)
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/characters/appearance.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### PlayCanvas cloned skinned character still follows the original character's root bone (`ch_playcanvas_cloned_skin_keeps_original_rootbone`)
- **Platforms / Engine / Language:** web | `playcanvas` | js_ts
- **Symptom:** A cloned animated or skinned entity references the root bone of the original entity instead of its own skeleton.
- **Root cause:** Cloning copied the rootBone reference of anim and render components without remapping it to the corresponding entity in the new hierarchy.
- **Fix:** Upgrade to a PlayCanvas version containing the cloned anim and render component fix, or after cloning set each cloned anim and render component's rootBone to the matching entity in the cloned hierarchy.
- **Self-check (runtime):** Clone a skinned character, animate the clone and the original differently, and assert that every rootBone of the clone belongs to the clone's hierarchy. Pass when: The clone's root bones are descendants of the clone, and the two characters animate independently.
- **Micro-insights:** The upstream fix added resolveDuplicatedEntityReferenceProperties to both the anim and render components.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/pull/3463)

### PlayCanvas animation does not reverse when AnimComponent speed is negative (`ch_playcanvas_negative_anim_speed_reverse_playback`)
- **Platforms / Engine / Language:** web | `playcanvas` | js_ts
- **Symptom:** Setting an animation component's speed to -1 does not play the clip backwards, or a finished non-looping animation stays at its end.
- **Root cause:** With the fixed controller, the component's direction applies to all clips and realigns event cursors; a finished non-looping clip previously remained paused and needed to be resumed when direction changed.
- **Fix:** Upgrade to a PlayCanvas version containing the negative component speed fix, then set AnimComponent.speed to -1 to reverse clips and their animation events.
- **Self-check (runtime):** Play a non-looping door animation to the end, set speed to -1, and record the animation time and event order until the clip reaches the beginning. Pass when: The clip returns to its start and fires its events in reverse order.
- **Micro-insights:** A negative component speed combined with a negative state speed plays forwards. Transitions and layer weight blends advance using the absolute component speed.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/pull/10022)

### PixiJS AnimatedSprite fires an extra frame-change event when a non-looping animation ends (`ch_pixijs_animatedsprite_extra_frame_event_at_end`)
- **Platforms / Engine / Language:** web | `pixijs` | js_ts
- **Symptom:** A non-looping animated sprite emits an additional onFrameChange event when it finishes naturally.
- **Root cause:** Resetting the sprite to its last frame when playback ended naturally also triggered the frame-change callback.
- **Fix:** Upgrade to a PixiJS version containing the AnimatedSprite end-of-animation fix, which resets to the last frame without triggering another onFrameChange.
- **Self-check (runtime):** Attach an onFrameChange listener to a non-looping AnimatedSprite, advance until it stops naturally, and record the emitted frame numbers. Pass when: Each normal frame transition emits one event, and ending on the last frame emits no duplicate event.
- **Micro-insights:** The fix applies when the sprite stops naturally.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/6274)

### Unreal packaged game cannot find an Animation Blueprint class loaded by a C++ constructor (`ch_unreal_packaged_game_missing_anim_blueprint_class`)
- **Platforms / Engine / Language:** unknown | `unreal` | cpp
- **Symptom:** An animation class loads in the editor but packaging or the packaged game fails to find it.
- **Root cause:** An Animation Blueprint asset and the class generated from that Blueprint have different object paths; the generated class name ends in _C.
- **Fix:** Load the generated Blueprint class as a UClass and append _C to the asset path of the Animation Blueprint, then verify the path in a packaged build.
- **Self-check (static):** Scan C++ loaders that request animation classes from Blueprint paths and assert that their asset paths end in _C; run a packaged-build smoke test to confirm the animation class is assigned. Pass when: The packaged game finds the animation class and the character uses it.
- **Micro-insights:** The reporter found that the _C path worked in both the editor and the packaged game.
- **Playbooks:** [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://stackoverflow.com/q/62175144), [2](https://stackoverflow.com/a/62176086)
- **Attribution:** Stack Overflow question 62175144 by 13672909; answer 62176086 by 11613622; licensed CC BY-SA 4.0; https://stackoverflow.com/q/62175144; content paraphrased

### Unreal short animation montage does not show correctly because its blend-in is too long (`ch_unreal_short_montage_finishes_during_blend_in`)
- **Platforms / Engine / Language:** unknown | `unreal` | blueprint, cpp
- **Symptom:** An animation montage plays incorrectly or is barely visible when combined with other blended animation.
- **Root cause:** If the montage ends before its blend-in completes, it never reaches its full weight.
- **Fix:** Open the montage and reduce its Blend In time in the asset's blend options, using a very short blend or zero if the montage itself is very short.
- **Self-check (runtime):** Scan montage assets and warn when Blend In plus Blend Out time exceeds the montage length, then play each short montage and record its blend weight. Pass when: Each montage reaches full weight while it is playing.
- **Micro-insights:** The reporter solved the problem by setting the blend time to 0.0.
- **Playbooks:** [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://stackoverflow.com/q/67671747), [2](https://stackoverflow.com/a/67702389)
- **Attribution:** Stack Overflow question 67671747 by 5399781; answer 67702389 by 5399781; licensed CC BY-SA 4.0; https://stackoverflow.com/q/67671747; content paraphrased

### PixiJS AnimatedSprite occasionally displays a texture that does not match its current frame (`ch_pixijs_animatedsprite_texture_differs_from_frame`)
- **Platforms / Engine / Language:** web | `pixijs` | js_ts
- **Symptom:** An AnimatedSprite intermittently shows the texture of a different frame from the one reported by currentFrame.
- **Root cause:** The old update compared current frame values that were computed dynamically, so the decision to change the displayed texture could disagree with the frame actually shown.
- **Fix:** Upgrade to a PixiJS version that stores the texture index from the previous texture update, or keep sprite texture updates based on the last displayed index rather than recomputing both values dynamically.
- **Self-check (runtime):** Repeatedly initialize and advance an AnimatedSprite with distinct textures, including direct jumps between frames, and assert after every update that the sprite texture equals the texture for the current frame. Pass when: The displayed texture matches currentFrame on every update.
- **Micro-insights:** The reporter noted that the bug had a low probability of appearing and could require many page refreshes, so a single run is not enough to rule it out.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/6487)

## Wave 38: Challenge Playbook & Micro-Insights

### A bone animation loaded from a separate GLB plays, but bones that should hold a different static pose stay in the base pose (`ch_threejs_animation_from_separate_file_skips_static_bone_poses`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** A base model is in a standard pose. An animation from another file includes bones that are not animated but are posed differently. When the animation is applied, those static bones keep the base model's pose.
- **Root cause:** Animation clips only carry tracks for properties that change. Bones that hold a different pose but never move have no tracks, so playing the clip never sets their pose.
- **Fix:** Load the animation file's scene, find its bones or nodes, and for each one find the matching node by name in the target model. Copy the source transform (matrix, decomposed into position, quaternion and scale) onto the target node before or while playing the clip.
- **Self-check (runtime):** Apply the separate animation and compare each bone's local transform with the same bone in the animation file at the first frame. Pass when: Every bone, including unanimated ones, matches the pose stored in the animation file.
- **Micro-insights:** In the report the model file did not expose bones in its scene, so the matching was done over nodes by name.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://discourse.threejs.org/t/initial-positions-of-joints-not-applied-when-glb-bone-animation-is-played-on-model-from-separate-file/58725)

### A three.js model with skeletal animation can no longer be picked by raycast after the animation plays (`ch_threejs_skinned_mesh_picking_fails_after_animation_stale_bounds`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** Clicking or raycasting a skinned character works in its rest pose, but after the animation moves the character, picks miss it or hit where it used to be.
- **Root cause:** Raycasting first tests the object's bounding volume. A skinned mesh deforms with its bones, so bounds computed from the rest pose no longer contain the animated shape, and the ray is rejected before triangle tests.
- **Fix:** Recompute the bounding volumes on the SkinnedMesh itself, for example by calling its computeBoundingBox and computeBoundingSphere in the render loop or after pose changes. Recomputing the bounds on the geometry has no effect for skinned meshes.
- **Self-check (runtime):** Play the animation, raycast at the character's current visible position from several angles, and record hits. Pass when: Rays aimed at the visible animated character hit it.
- **Micro-insights:** SkinnedMesh has its own computeBoundingBox and computeBoundingSphere methods.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/30805)

### Resetting bones with Skeleton.pose() has no visible effect while a three.js AnimationMixer is active (`ch_threejs_mixer_ignores_external_bone_reset_while_active`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** Code calls Skeleton.pose() or otherwise changes bones while an animation is playing or paused, but the next AnimationMixer.update does not apply the reset. Tracks that did not change since the last update keep their previous values.
- **Root cause:** The mixer compares newly accumulated values with its own cached values and skips writing tracks that did not change. It does not notice outside changes, and the maintainers chose not to bypass the cache for performance reasons.
- **Fix:** Do not change properties that an active mixer owns. Stop or uncache the action or mixer before resetting the skeleton, or drive the reset through the animation system, for example by playing a pose clip.
- **Self-check (runtime):** While a clip is active, reset the skeleton and step the mixer once, then compare bone transforms with the rest pose. Pass when: After using the chosen approach, the bones match the intended reset pose.
- **Micro-insights:** The maintainers stated it is not allowed to externally mutate properties an active mixer owns. The issue was closed as not planned, so this is a known limitation.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/25518)

### Rotating a Babylon.js bone in Space.WORLD gives an abnormal result (`ch_babylon_bone_space_world_needs_absolute_matrices`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** Code sets a bone's rotation in world space, for example for look-at or IK adjustments, and the bone turns to the wrong orientation.
- **Root cause:** World-space bone transforms are derived from the skeleton's absolute matrices. If those matrices are stale, the conversion between local and world space uses old values.
- **Fix:** Call skeleton.computeAbsoluteMatrices() before reading or setting bone transforms in Space.WORLD, because world-space bone operations rely on the absolute matrices being up to date.
- **Self-check (runtime):** Set a bone to a known world rotation after the skeleton updates, then read it back in world space. Pass when: The bone's world rotation matches the requested rotation.
- **Micro-insights:** A maintainer gave this answer on the issue.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/issues/14619)

### A Roblox layered accessory lets the body clip through it or float inside it (`ch_roblox_wraplayer_target_shaping_lets_body_clip_or_float`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A layered clothing item or accessory uses fitting maps, and on some body shapes the body pokes through the accessory or appears to float inside it.
- **Root cause:** TargetShaping ranges from 0 to 1 and affects only layers that use fitting maps. At 0 the inner cage is held firmly to the body or the layer underneath; above 0 that hold loosens, so the inner cage can move independently while the body still uses the standard fit.
- **Fix:** Keep WrapLayer.TargetShaping at 0 unless the looser fit is intended, and check the accessory on several body shapes. If a value above 0 is needed for style, test each supported body shape for clipping.
- **Self-check (static):** Find WrapLayer instances with TargetShaping above 0, then capture each accessory on the smallest and largest supported body shapes from several angles. Pass when: No body part pokes through the accessory and no visible gap shows the body floating inside it on the tested shapes.
- **Micro-insights:** Values between 0 and 1 blend the firm hold and the original shape.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-38-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/avatar/layered-accessories/fitting-maps)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A custom Roblox animation that replaces a default animation such as running does not loop or end correctly (`ch_roblox_default_animation_replacement_needs_end_keyframe`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An animation exported to replace a default character animation such as run or jump plays, but it does not transition or loop as the default animation did.
- **Root cause:** The default animation system looks for a final keyframe named End to know where the replacement animation ends, so a differently named last keyframe breaks the replacement behavior.
- **Fix:** Before exporting an animation that will replace a default character animation, rename its final keyframe to End. The name is case-sensitive. In the Animation Editor, right-click the final keyframe marker, choose Rename Keyframe, type End and save.
- **Self-check (static):** Load the exported animation's keyframe sequence and check that its last keyframe is named exactly End. Pass when: The last keyframe of every default-replacement animation is named End.
- **Micro-insights:** Animations saved locally go to ServerStorage, which does not replicate; clients need them in ReplicatedStorage.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-38-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/animation/editor)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Characters, menus and icons look like they came from different games (`ch_style_bible_consistency_against_generated_look`)
- **Platforms / Engine / Language:** roblox, web, vr | `core` | none
- **Symptom:** Art made at different times or by different tools mixes outline weights, palettes, shading and proportions, so the game looks assembled rather than designed.
- **Root cause:** Visual consistency comes from shared rules applied to every asset. Without written rules, each asset follows its own source's defaults.
- **Fix:** Consider, but test: write a short style bible before producing art, covering palette, outline weight, shading style, proportions and lighting direction, and check every new asset against it. Keep one style across menus, characters and icons.
- **Self-check (static):** Put screenshots of menus, characters and icons side by side and score each asset against the style bible checklist. Pass when: Every asset passes the checklist, or deviations are listed and fixed.
- **Micro-insights:** Evidence status: consider_but_test, low confidence. Test: compare tester ratings of screenshots before and after aligning assets to the style bible. Use original art only.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://x.com/leolee_log/status/2138579163963633759)

### Characters and props look pasted onto the scene instead of standing in it (`ch_contact_shadows_ground_actors_in_scene`)
- **Platforms / Engine / Language:** roblox, web, vr | `core` | none
- **Symptom:** Actors seem to float or look cut out, especially in top-down or stylized views where real-time shadows are weak or disabled.
- **Root cause:** Viewers judge contact with the ground from the darkening right under an object. Without it, the brain reads the object as separate from the surface.
- **Fix:** Consider, but test: put a soft contact shadow under each actor, make it widen and fade as the actor rises, and keep one consistent light direction across the scene.
- **Self-check (measure):** Capture actors standing, jumping and landing, and compare with and without contact shadows. Pass when: In captures, actors read as touching the ground, and the shadow grows and fades as they rise.
- **Micro-insights:** Evidence status: consider_but_test, low confidence. Test: before and after captures plus a short playtest asking which version looks grounded. Cheap blob shadows cost less than real-time shadows on low-end devices.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://x.com/leolee_log/status/2138579163963633759)

## Wave 39: Challenge Playbook & Micro-Insights

### three.js WebXR hand models stay at the origin after a custom ShaderMaterial is applied (`ch_threejs_xr_hand_shadermaterial_breaks_tracking`)
- **Platforms / Engine / Language:** vr, web | `threejs` | js_ts
- **Symptom:** On a Quest headset, changing the WebXR hand material to a built-in material works, but a custom ShaderMaterial makes the hands appear at (0, 0, 0) and stop following the tracked hands.
- **Root cause:** Skinned meshes deform vertices with bone matrices in the vertex shader. A custom shader without the skinning chunks ignores the bones, so the hand mesh does not follow the tracked joints.
- **Fix:** Make the custom material support skeletal animation, because the hand model is a SkinnedMesh. In the vertex shader include the skinning chunks: skinbase_vertex, begin_vertex, skinning_vertex and project_vertex. The reporter confirmed tracking worked after adding these chunks.
- **Self-check (runtime):** Enter a WebXR session with hand tracking in an automated or headset test, move the hands, and compare each hand mesh world position with the tracked wrist joint. Pass when: Hand meshes follow the tracked hands and are not stuck at the origin.
- **Micro-insights:** three.js issue #28538 'ShaderMaterial for Hand breaks their motion tracking in WebXR': collaborator Mugen87 asked whether the custom shader material fully supports skeletal animation and said the material must be compatible with SkinnedMesh. The reporter nosy-b confirmed it worked after adding the shader chunks skinbase_vertex, begin_vertex, skinning_vertex and project_vertex. three.js 0.188 source includes the shader chunks skinbase_vertex, begin_vertex, skinning_vertex and project_vertex.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/28538)

### A three.js animation moves the wrong object, or only one of two objects, when child names repeat (`ch_threejs_animation_target_names_not_unique`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** A scene has two children with the same name under different parents, and animation tracks target them by path. Only one object animates, or the wrong mesh animates. Loaded glTF files can also contain duplicate names.
- **Root cause:** Animation tracks find their target by searching for a node name or UUID, and the search returns the first match. Duplicate names make several tracks bind to the same object.
- **Fix:** Give every object that animation tracks target by name a unique name, or target objects by UUID. A three.js collaborator described this as a known limitation: Object3D.name must be unique if used as a key for animation targeting. GLTFLoader tries to make names unique with createUniqueName, but issue #30090, about meshes with multiple primitives and multiple instances having non-unique names, is still open, so check names after loading.
- **Self-check (runtime):** After loading or building the scene, collect names of all objects and fail if any name used by an animation track appears more than once; play the clip and check that each targeted object moves. Pass when: Every animation target name is unique, and each animated object moves as authored.
- **Micro-insights:** three.js issue #31371 'Animation doesn't play correctly if child name if not unique': collaborator Mugen87 wrote that it is a known limitation of the animation system and that Object3D.name must be unique if used as a key for animation targeting, and suggested using the UUID instead. three.js issue #27051: donmccurdy confirmed that GLTFLoader fails to create unique names for each object in the sample file; the issue was merged into #30090. three.js issue #30090 'GLTFLoader: meshes with multiple primitives and multiple instances have non-unique name' is open as of 2027-01-01. three.js 0.188 GLTFLoader createUniqueName appends a counter suffix when a sanitized name was already used.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/31371), [2](https://github.com/mrdoob/three.js/issues/27051), [3](https://github.com/mrdoob/three.js/issues/30090)

### Scrubbing a three.js animation to its end shows the first frame instead of the last (`ch_threejs_looping_action_settime_at_duration_wraps_to_start`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** A paused animation is set to its clip duration with mixer.setTime or action.time to show the final pose, for example full morph target deformation, but the object jumps back to the start pose.
- **Root cause:** A looping action maps time onto the clip with a modulo, and time >= duration counts as the next loop, so the exact end time becomes time zero.
- **Fix:** For a looping action, time equal to the duration wraps to the start. To hold the final pose, use LoopOnce with clampWhenFinished, or set the time slightly before the duration. The modulo wrapping is intended for looping playback, where the end of one loop is the start of the next.
- **Self-check (runtime):** Pause the action, set its time to the clip duration, update the mixer with delta 0, and read the animated property. Pass when: The final pose is shown when the animation is set to its end.
- **Micro-insights:** three.js issue #24609 'AnimationAction wrapping on time === duration': a participant, cjones1313, described setting time to the duration showing the start state, and later resolved it by wrapping setTime with a small subtraction. Another participant, AlaricBaraou, explained that for a loop the first and last frames happen at the same time, which is why setting time to duration loops around. three.js 0.188 AnimationAction source: for repeating or ping-pong loops, if time >= duration or time < 0, time wraps around with Math.floor(time / duration).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/24609)

### A Phaser sprite created with new Phaser.GameObjects.Sprite is visible but its animation does not play (`ch_phaser_sprite_created_with_new_not_updated`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** Two sprites are placed in a container. The one created with scene.add.sprite plays its animation, but the one created with new Phaser.GameObjects.Sprite and then added to the container stays on its first frame.
- **Root cause:** Display and update are separate lists in Phaser. A container renders its children, but animations advance in preUpdate, which runs only for objects on the scene update list.
- **Fix:** Add the directly constructed sprite to the scene with scene.add.existing(sprite). Without it, the sprite is not on the scene's update list, so its animation is not advanced, even though a container can still display it.
- **Self-check (runtime):** Play the animation, wait several frames, and check that the sprite's current animation frame changes. Pass when: The sprite's animation advances through its frames.
- **Micro-insights:** Phaser forum 'Difference: scene.add.sprite() and new Sprite() - Animation not playing': the solution says to add the existing game object with add.existing(), which adds it to the scene's update list; a reply says without scene.add the sprite is not on the scene's update list. Phaser 4.3 GameObject docs: preUpdate is called by the scene's Update List on every game frame if the Game Object is on that list.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://phaser.discourse.group/t/difference-scene-add-sprite-and-new-sprite-animation-not-playing/3978)

## Wave 40: Challenge Playbook & Micro-Insights

### AdjustWeight or a second Stop on a Roblox AnimationTrack does nothing while it fades out (`ch_roblox_animationtrack_adjustweight_ignored_after_stop`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script stops an animation with a fade, then tries to change its weight with AdjustWeight, or calls Stop again with a different fadeTime, for example to cancel the fade or blend back in. The track keeps fading as before.
- **Root cause:** Stopping a track puts it into a fading-out state where some later control calls are ignored. Control calls assume the track is playing.
- **Fix:** The AnimationTrack:Stop reference says that after Stop(), later calls to Stop() and AdjustWeight() do not work as expected, and that to adjust a track that is fading out you must first call Play() to reset IsPlaying to true. If the animation should come back or change weight during the fade, call Play() first, then AdjustWeight().
- **Self-check (runtime):** Play a track, call Stop with a fadeTime of 1, then call AdjustWeight with a higher weight during the fade and record WeightTarget and WeightCurrent over the next frames. Repeat with Play() called before AdjustWeight. Pass when: After Play() during the fade, the weight moves toward the new target; the test records that AdjustWeight alone after Stop did not change it.
- **Micro-insights:** AnimationTrack:Stop reference: after calling Stop(), subsequent calls to Stop() and AdjustWeight() will not work as expected; to adjust a track that is fading out, first call Play() to reset IsPlaying to true. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#Stop), [2](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#AdjustWeight)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Stopping a Roblox animation with fadeTime 0 leaves the rig frozen in the animation pose (`ch_roblox_stop_fadetime_zero_freezes_motor6d_joints`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script calls AnimationTrack:Stop(0) to end an animation immediately, but the character stays stuck in the last animated pose instead of returning to the default pose.
- **Root cause:** An immediate stop relies on joints being able to snap back. A joint whose maximum velocity is zero cannot snap, so the last pose remains.
- **Fix:** The Stop reference says it is not recommended to use a fadeTime of 0 to end the animation immediately for Motor6D joints whose Motor.MaxVelocity is zero, because this causes the joints to freeze in place. If the animation must end immediately, make sure the Motor.MaxVelocity of the rig's Motor6Ds is high enough for them to snap properly, or use a short non-zero fade. This warning is conditional on Motor6D joints with MaxVelocity 0; rigs using other joint types may behave differently, so test the rig in use.
- **Self-check (runtime):** On the target rig, play an animation, call Stop(0), and after a few frames compare joint transforms with the default pose. Log Motor.MaxVelocity for each Motor6D. Pass when: After Stop(0), the rig returns to its default pose, or the test records which joints have MaxVelocity 0 and the chosen fade.
- **Micro-insights:** AnimationTrack:Stop reference: not recommended to use a fadeTime of 0 to end the animation immediately for Motor6Ds that have their MaxVelocity set to zero, as this causes the joints to freeze in place; if it must end immediately, ensure MaxVelocity is high enough for them to snap properly. Stop fadeTime defaults to 0.1 when omitted. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#Stop)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox AnimationTrack.KeyframeReached never fires for keyframes left with the default name (`ch_roblox_keyframereached_skips_default_named_keyframes`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script connects KeyframeReached to trigger effects at animation keyframes, but the handler never runs, or runs only for some keyframes.
- **Root cause:** An event filtered by a default label ignores every item that still has that label. Unnamed keyframes are treated as not meant to trigger code.
- **Fix:** KeyframeReached fires only when playback reaches a Keyframe whose name is not the default name Keyframe. Rename the keyframes that should trigger code in the Animation Editor; keyframe names cannot be set by a script on an existing animation before playing it. For named event markers, AnimationTrack:GetMarkerReachedSignal(name) fires only for the specified KeyframeMarker.
- **Self-check (runtime):** Play the animation and count KeyframeReached events. Compare with the number of keyframes whose name is not Keyframe, read from the animation asset or editor. Pass when: KeyframeReached fires once for each keyframe with a non-default name, and the expected effects run.
- **Micro-insights:** AnimationTrack.KeyframeReached reference: fires every time playback reaches a Keyframe that does not have the default name of Keyframe; names can be set in the Animation Editor but cannot be set by a script on an existing animation prior to playing it. AnimationTrack:GetMarkerReachedSignal reference: similar to KeyframeReached, except it only fires when a specified KeyframeMarker has been hit. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#KeyframeReached), [2](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#GetMarkerReachedSignal)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox animation timing code reads Length 0 or GetTimeOfKeyframe errors right after loading a track (`ch_roblox_animation_length_zero_until_loaded`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Right after Animator:LoadAnimation, a script uses AnimationTrack.Length to schedule the end of an animation, or calls GetTimeOfKeyframe, and gets 0 or an error, so timing is wrong on the first play.
- **Root cause:** Animation assets load asynchronously. Properties that depend on the loaded clip report placeholder values or errors until loading finishes.
- **Fix:** AnimationTrack.Length returns 0 until the animation has fully loaded. GetTimeOfKeyframe returns an error if the keyframe name is invalid or the underlying animation has not yet loaded; the reference says to make sure the names are correct and that the animation has loaded, and to check loading by verifying that Length is greater than zero. Wait until Length > 0 before reading timing, and handle unknown keyframe names.
- **Self-check (runtime):** Load a track and immediately read Length, then poll until Length > 0 and call GetTimeOfKeyframe for a known name. Assert no timing logic runs while Length is 0. Pass when: Timing values are read only after Length is greater than zero, and GetTimeOfKeyframe returns the expected time.
- **Micro-insights:** AnimationTrack.Length reference: returns 0 until the animation has fully loaded and thus may not be immediately available. AnimationTrack:GetTimeOfKeyframe reference: returns the time of the first keyframe of the given name; errors for an invalid keyframe name or if the animation has not yet loaded; check Length greater than zero. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#Length), [2](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#GetTimeOfKeyframe)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox script waiting for an animation blend to finish never sees WeightCurrent equal WeightTarget (`ch_roblox_weightcurrent_compared_with_equality`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Code waits until AnimationTrack.WeightCurrent == AnimationTrack.WeightTarget before starting the next animation or enabling input. The condition sometimes never becomes true.
- **Root cause:** Floating-point values that approach a target may not land exactly on it. Exact equality is an unreliable completion test.
- **Fix:** The WeightCurrent reference says these values should not be checked for equality with the == operator because both are floats, and recommends checking that the distance between them is sufficiently small. Compare math.abs(WeightCurrent - WeightTarget) against a small tolerance.
- **Self-check (runtime):** Fade a track's weight and poll both values each frame for longer than the fadeTime. Assert the tolerance check becomes true, and record whether exact equality ever became true. Pass when: The blend completion check passes within a short time after the fade ends on every run.
- **Micro-insights:** AnimationTrack.WeightCurrent reference: can be checked against WeightTarget to see if the desired weight has been reached; do not check equality with ==, as both values are floats; check that the distance between them is sufficiently small. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#WeightCurrent)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Code chained to a Roblox animation runs while the character is still fading out of the pose (`ch_roblox_animation_stopped_vs_ended_timing`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A sequence waits for AnimationTrack.Stopped before playing the next animation or moving the character, but the next step starts while the previous pose is still fading out, so the two overlap.
- **Root cause:** Playback finishing and the fade-out finishing are different moments. An event tied to one of them cannot stand in for the other.
- **Fix:** AnimationTrack.Stopped fires when the track finishes playing. AnimationTrack.Ended fires when the track is completely done moving anything, meaning the animation has finished playing and the fade out is finished, and the subject is in a neutral pose. Use Ended when the next step must wait until the fade out is complete, and Stopped when it only needs to know playback finished. DidLoop fires when a looped track completes a loop, on the next update; the reference says it may also fire at the exact end of a non-looped track but that this should not be relied upon.
- **Self-check (runtime):** Play a non-looped animation with a noticeable fade out, and log the time of Stopped and Ended and the pose at each. Assert the follow-up action starts only after the pose is neutral when that is required. Pass when: Follow-up actions start at the intended moment, after fade out when they use Ended.
- **Micro-insights:** AnimationTrack.Stopped reference: fires whenever the track finishes playing. AnimationTrack.Ended reference: fires when the track is completely done moving anything, meaning the animation finished playing, the fade out finished, and the subject is in a neutral pose. AnimationTrack.DidLoop reference: fires whenever a looped track completes a loop, on the next update; may also fire at the exact end of a non-looped track but this should not be relied upon. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#Stopped), [2](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#Ended), [3](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#DidLoop)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Other players' or distant NPCs' Roblox animations look choppy (`ch_roblox_remote_character_animation_lod_throttling`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Characters far from the camera, or other players' characters, animate at a lower rate and look steppy, while the local character animates smoothly.
- **Root cause:** Animation evaluation can be budgeted by distance and visibility. A lower evaluation rate saves performance but shows as choppy motion on characters the budget treats as less important.
- **Fix:** Animator.PreferLodEnabled is true by default, and the engine may reduce animation evaluation frequency for remotely simulated characters based on distance, screen coverage and frame budget. Set PreferLodEnabled to false on an Animator that must always animate smoothly, such as an important NPC. Disabling LOD for many animators at once can hurt performance. This property controls only per-animator LOD throttling; Workspace.ClientAnimatorThrottling (using Enum.ClientAnimatorThrottlingMode) can independently disable or enable throttling for all animators. Animator.EvaluationThrottled reports whether evaluation was skipped on this frame.
- **Self-check (runtime):** Watch a remote character at several distances and log Animator.EvaluationThrottled each frame. Compare with PreferLodEnabled false on that Animator. Pass when: Characters that must animate smoothly show no throttled frames at the tested distances, and the number of animators with LOD disabled stays within the performance budget.
- **Micro-insights:** Animator.PreferLodEnabled reference: when true (the default), the engine may reduce animation evaluation frequency for remotely-simulated characters based on distance, screen coverage, and frame budget; false disables LOD-based throttling for this Animator; disabling LOD for many animators simultaneously can impact performance. Animator.EvaluationThrottled reference: true when the Animator reused the pose from the previous frame instead of evaluating fresh animation data. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Animator#PreferLodEnabled), [2](https://create.roblox.com/docs/reference/engine/classes/Animator#EvaluationThrottled)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox skinned mesh bends visually, but players still collide with its original shape (`ch_roblox_bone_animation_does_not_change_collision_shape`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A skinned mesh such as a bending tree, tentacle or creature is animated with Bones. The visible mesh moves, but characters bump into or pass through where the mesh used to be, because collision does not follow the bend.
- **Root cause:** Skinning deforms the rendered mesh only. The physics shape stays the one computed for the undeformed part.
- **Fix:** The rigging documentation says that when Bone objects are used in animation, they affect the appearance of the parts but do not change the physical shape in cases such as collision detection. If collision must follow the animated shape, move separate collision parts with the animation, or keep gameplay collision on simple parts that match the poses that matter. Also note that while Bone instances themselves are saved and replicated as part of the rig, their animated transform properties (Bone.Transform, TransformedCFrame, and TransformedWorldCFrame) are not replicated or serialized, so do not rely on reading animated Bone transforms on another machine.
- **Self-check (runtime):** Animate the skinned mesh through its extreme poses and cast rays or move a character against the visible surface. Record where collision differs from the visible mesh. Pass when: Collision matches the visible shape where gameplay needs it, or the mismatch is accepted and documented for poses that do not matter.
- **Micro-insights:** Roblox rigging documentation: when Bone objects are used in animation, they affect the appearance of the parts but don't change the physical shape in cases such as collision detection. Bone API & reference: Bone instances are part of the rig, but animated transform properties (Bone.Transform, TransformedCFrame, TransformedWorldCFrame) are tagged NotReplicated and are not replicated or serialized. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/art/modeling/rigging), [2](https://create.roblox.com/docs/reference/engine/classes/Bone)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A custom Roblox character does not play standard R15 animations correctly under Adaptive Animation (`ch_roblox_adaptive_animation_requires_fifteen_mapped_joints`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A custom rig imported as a Custom Humanoid plays R15 animations with missing or wrong limb motion, because some of the standard joints were not mapped.
- **Root cause:** Retargeting maps motion through a standard joint set. If required standard joints are unmapped, motion for those body parts has no target.
- **Fix:** The Adaptive Animation documentation says the system requires at least 15 of the character's joints to map to Roblox's standardized 15-joint skeleton. The automated import tries to assign them, but joints can be checked and reassigned by selecting the HumanoidRigDescription or DigitsRigDescription and using the joint assignment tool. Unassigned required joints show as gray indicators. Set up the standard T-pose baseline with the T-pose tooling, including Enforce T-pose, so animations retarget from the expected pose.
- **Self-check (runtime):** Select the HumanoidRigDescription and count assigned required joints in the visual picker. Play several R15 animations, including walk, jump and an emote, and look for limbs that do not move. Pass when: All 15 required joints are assigned, the T-pose baseline is set, and standard animations move every mapped limb.
- **Micro-insights:** Adaptive Animation documentation: requires at least 15 of the character's joints to map to the standardized 15 joints skeleton; the 15 standard assignments are required, additional joints are optional and can improve quality. Same documentation: set up a standard T-pose configuration as a baseline reference; Enforce T-pose positions the character automatically. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/characters/adaptive-animation)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A three.js one-shot animation plays once and then ignores later play() calls (`ch_threejs_looponce_action_does_not_replay_without_reset`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** An attack or hit animation uses LoopOnce. The first play works, but calling action.play() again later does nothing: when clampWhenFinished is true the object stays paused at the final pose, and when clampWhenFinished is false (default) the action becomes disabled and stops influencing the object.
- **Root cause:** Finishing a one-shot action disables it. Starting playback does not undo that disabled state unless the action is reset.
- **Fix:** In three.js 0.188.0, when a LoopOnce action finishes, it sets enabled = false when clampWhenFinished is false (default) or paused = true when clampWhenFinished is true. Calling play() alone only activates the action on the mixer and does not clear paused, re-enable enabled, or rewind time to 0. Call action.reset().play() so reset() clears paused, re-enables enabled, and sets time back to 0, and play() ensures the action is active. A runtime check on 0.188.0 showed play() again left time at the end and the animated value unchanged, while reset() then play() restarted from the beginning.
- **Self-check (runtime):** Play a LoopOnce action, wait until it finishes, call play() again and record whether time advances. Then call reset() and play() and record whether it starts from the beginning. Pass when: Each requested replay starts from the beginning and reaches the end.
- **Micro-insights:** three.js 0.188.0 AnimationAction.js: LoopOnce sets paused = true if clampWhenFinished is true, else enabled = false; play() only activates the action without resetting paused, enabled, or time; reset().play() restarts from time 0. AnimationAction.reset() sets paused = false, enabled = true, time = 0, _loopCount = -1, _startTime = null, and stops fading/warping, but does not activate the action on the mixer (call play() after reset() to ensure playback starts).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-40-troubleshooting)
- **Sources:** [1](https://threejs.org/docs/#api/en/animation/AnimationAction), [2](https://github.com/mrdoob/three.js/blob/dev/src/animation/AnimationAction.js)

### Calling AnimationGroup.start() again does not restart a Babylon.js animation that is still playing (`ch_babylon_animationgroup_start_ignored_while_already_started`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** A game calls animationGroup.start() when an action happens, expecting the animation to play from the beginning each time. If the group is still playing, the call does nothing and the animation continues from where it was.
- **Root cause:** A start call that treats an already running animation as started does not rewind it. Restarting requires an explicit stop or reset.
- **Fix:** In Babylon.js 9.40.0, AnimationGroup.start returns immediately if the group is already started or has no targeted animations. A runtime check showed start() during playback continued forward, while stop() followed by start() began again near the start, and reset() returned the group to its start. To replay from the beginning while playing, call stop() then start(), or reset(). After a non-looping group finishes, isStarted becomes false, so start() works again.
- **Self-check (runtime):** Start a non-looping group, call start() again halfway, and record the animated value over the next frames. Repeat with stop() then start(). Pass when: Each requested replay begins at the first frame.
- **Micro-insights:** Babylon.js 9.40.0 source, animationGroup: _start returns if _isStarted or there are no targeted animations; when all animatables end, _isStarted is set to false. Runtime check on 9.40.0 with NullEngine: start() mid-play continued; stop()+start() restarted near the beginning; reset() returned near the start.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-40-troubleshooting)
- **Sources:** [1](https://doc.babylonjs.com/typedoc/classes/BABYLON.AnimationGroup), [2](https://github.com/BabylonJS/Babylon.js/blob/master/packages/dev/core/src/Animations/animationGroup.ts)

### Setting mesh.rotation on a Babylon.js node has no visible effect (`ch_babylon_rotation_ignored_when_rotation_quaternion_set`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** A script sets node.rotation or node.rotation.y to turn an object, often an imported model or a WebXR-controlled object, but the object does not turn.
- **Root cause:** A node can store orientation in either Euler angles or a quaternion. When the quaternion is present, it takes priority and Euler writes are not applied.
- **Fix:** The TransformNode reference says that if rotationQuaternion is set, only the rotationQuaternion is used to compute the node rotation and node.rotation is ignored. When rotationQuaternion is not null, rotate by writing the quaternion, for example with Quaternion.FromEulerAnglesToRef, or set rotationQuaternion to null if Euler rotation should be used. A Babylon.js forum answer about rotating an imported glTF object with a joystick gave the same advice: use the rotation quaternion, because imported objects can have one automatically.
- **Self-check (runtime):** For each node the game rotates, check whether rotationQuaternion is null before writing rotation. In a test, write rotation and compare the node's world orientation before and after. Pass when: Every rotation the game applies changes the node's orientation.
- **Micro-insights:** TransformNode source 9.40.0: rotationQuaternion is undefined by default but can be null; if set, only the rotationQuaternion is used to compute the node rotation (node.rotation will be ignored). Babylon.js forum, 'WebXR rotate glb object with Joystick', solution: rotation is in radians; use the rotation quaternion for imported objects and Quaternion.FromEulerAnglesToRef.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-40-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-40-troubleshooting)
- **Sources:** [1](https://doc.babylonjs.com/typedoc/classes/BABYLON.TransformNode), [2](https://forum.babylonjs.com/t/webxr-rotate-glb-object-with-joystick/44941)

### A Phaser sprite animation stays on its first frame because play is called every update (`ch_phaser_anims_play_in_update_restarts_animation`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A sprite calls this.anims.play('idle') inside update(). The animation never advances past the first frame.
- **Root cause:** Calling play restarts the animation by default. Calling it every frame keeps resetting playback to the start.
- **Fix:** In Phaser 4.3.0, AnimationState.play has ignoreIfPlaying, which defaults to false. When it is false, calling play again for the animation restarts it. Pass true as the second argument, sprite.anims.play(key, true), or play only when the animation changes. With true, the call is ignored if that animation is already playing.
- **Self-check (runtime):** Run the scene and record the sprite's animation frame index over one second. Assert it advances through the frames. Pass when: The animation advances through its frames instead of staying on the first frame.
- **Micro-insights:** Phaser 4.3.0 source, AnimationState.play(key, ignoreIfPlaying = false): if ignoreIfPlaying and the same animation is playing, the call returns without restarting. Stack Overflow question 78746317 answer: pass true as the second parameter so Phaser ignores the call while the animation is still playing.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-40-troubleshooting)
- **Sources:** [1](https://stackoverflow.com/q/78746317), [2](https://github.com/phaserjs/phaser/blob/master/src/animations/AnimationState.js)
- **Attribution:** Stack Overflow question 78746317 and its answer, licensed CC BY-SA; content paraphrased

## Wave 41: Challenge Playbook & Micro-Insights

### A Roblox IKControl does nothing because it is in the wrong place or missing a setting (`ch_roblox_ikcontrol_requires_parent_animator_and_targets`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A character's hand should reach for a ledge or its feet should follow the ground, but the newly added IKControl leaves the animation unchanged.
- **Root cause:** IKControl works only as a child of a Humanoid or of an AnimationController that has an Animator, and only after its required properties are set.
- **Fix:** Parent the IKControl to the Humanoid or AnimationController with an Animator. Set IKControl.Type, IKControl.EndEffector, IKControl.Target and IKControl.ChainRoot, making ChainRoot an ancestor of EndEffector, and use IKControl.Weight to blend with the underlying animation.
- **Self-check (runtime):** Scan every IKControl in each character and assert its parent, the presence of an Animator, non-nil required properties and the ancestor relationship; then run the rig and measure the distance from EndEffector to a reachable target. Pass when: Every IKControl passes the setup checks and the hand or foot reaches the reachable target.
- **Micro-insights:** Synopsis: Rig attachment, skinning and controller alignment (syn_D09_4_w41). The IKControl.Priority reference first says higher values are resolved later and may override earlier results, then appears to advise a lower priority for the more important control. Verify priority order with a two-control test before relying on either reading. API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_ikcontrol_hinge_attachments_misoriented`: Once the IKControl runs, check the orientation of hinge attachments.; `requires` `fm_roblox_animation_load_or_replication_context`: IKControl needs a working Animator, whose placement also affects animation.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/IKControl)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox layered clothing ignores its fitted skinning or does not deform with the body (`ch_roblox_layered_clothing_autoskin_disabled_or_overriding`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A shirt or jacket on a Roblox avatar floats away from the body, or clothing that was carefully weighted by hand deforms differently in game.
- **Root cause:** Automatic skin transfer depends on StarterPlayer.LoadCharacterLayeredClothing, and WrapLayer.AutoSkin decides whether existing skinning data is kept or replaced.
- **Fix:** Keep StarterPlayer.LoadCharacterLayeredClothing set to Enum.LoadCharacterLayeredClothing.Enabled (or Default) in Studio (it is NotScriptable at runtime). Set WrapLayer.AutoSkin to Enum.WrapLayerAutoSkin.EnabledPreserve when hand-authored skinning should remain, or to Enum.WrapLayerAutoSkin.EnabledOverride when the body should supply new skinning for every such garment.
- **Self-check (runtime):** Load a character wearing one pre-skinned garment and one unskinned garment, pose several joints, and record the clothing vertices or bounding boxes; compare the pre-skinned garment against its expected deformation. Pass when: Both garments follow the body, and the pre-skinned garment keeps its authored deformation.
- **Micro-insights:** Synopsis: Rig attachment, skinning and controller alignment (syn_D09_4_w41). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_clothing_shell_weights_disagree_with_body`: Clothing skin weights must agree with the body.; `pairs_with` `fm_roblox_layered_accessory_transfer_joints_need_full_weight`: Related automatic skinning settings for layered accessories.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/WrapLayer), [2](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer), [3](https://create.roblox.com/docs/avatar/automatic-skinning-transfer)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox accessory ends up on the head or in the wrong place (`ch_roblox_accessory_attachment_name_mismatch`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A backpack, shoulder pad or wrist item added as an Accessory does not attach to the intended body part.
- **Root cause:** Roblox connects an accessory automatically when an Attachment inside its Handle has the same name as an Attachment on a character limb. Without a matching name, the accessory behaves like a legacy hat.
- **Fix:** Put an Attachment under the Accessory's Handle and give it exactly the same name as the target character Attachment, such as BodyBackAttachment for a backpack. Look for the resulting Weld under the Handle when writing code that inspects the connection.
- **Self-check (static):** For every rigid accessory, assert that Handle contains an Attachment whose name matches one of the character's attachments; equip each accessory in a test and measure the distance between the two attachments. Pass when: Each accessory attaches to its intended body part with the expected offset.
- **Micro-insights:** Synopsis: Rig attachment, skinning and controller alignment (syn_D09_4_w41). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_layered_clothing_autoskin_disabled_or_overriding`: Both are setup checks when dressing a Roblox character.; `pairs_with` `ch_roblox_humanoid_applydescription_rig_reset_stall`: Changing a character description can rebuild accessories.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Accessory)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### three.js enemies sharing one animation group keep animating or fight over a property (`ch_threejs_animation_object_group_cache_and_conflicts`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** Many identical characters share an AnimationObjectGroup, but removing one character does not behave as expected, or a character animated separately as well shows conflicting motion.
- **Root cause:** The mixer treats the whole AnimationObjectGroup as one root. A property can be controlled through the group or directly, but not both.
- **Fix:** Perform cache control on the AnimationObjectGroup itself rather than on individual members, use its add(), remove() and uncache() methods, and give all members compatible animated properties. Use a separate AnimationClip track or a separate property for any per-character animation.
- **Self-check (runtime):** Create a group of characters, remove one, replace or uncache the group, and record which characters still change pose; flag any property that is animated both through the group and through a direct action. Pass when: Removed characters stop following the group, remaining characters animate together, and no property has two controllers.
- **Micro-insights:** Synopsis: Animation playback configuration and cached animation state (syn_D09_6_w41). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `ch_threejs_mixer_ignores_external_bone_reset_while_active`: Both concern animation bindings that remain active in a mixer.; `pairs_with` `ch_phaser_recreating_animation_key_keeps_old_animation`: Both involve cached animation state.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/animation/AnimationObjectGroup.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### Changing a running Phaser animation's frame rate or repeat count does nothing (`ch_phaser_animation_state_changes_during_playback_ignored`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A game speeds up a walking animation or makes an attack repeat by assigning sprite.anims.frameRate or sprite.anims.repeat after playback starts, but the sprite animates as before.
- **Root cause:** Those AnimationState values are snapshots taken when an animation loads, and changing them after playback starts does not alter the current animation.
- **Fix:** Pass frameRate, repeat, delay or timeScale in the play configuration, for example sprite.anims.play({ key: 'walk', frameRate: 12 }). To change speed while an animation is already running, set sprite.anims.timeScale, which Phaser documents as adjustable at run time.
- **Self-check (runtime):** Start an animation, then in one test assign the AnimationState fields directly and in another replay with a configuration object; count frames shown during a fixed interval. Pass when: The animation played with the configuration object shows the requested speed and number of repeats.
- **Micro-insights:** Synopsis: Animation playback configuration and cached animation state (syn_D09_6_w41). API names were checked against Phaser 4.3.0.
- **Failed attempt (context_mismatch):** Assigning AnimationState.frameRate or AnimationState.repeat after playback started. Phaser treats these AnimationState fields as read-only during playback.
- **Linked challenges:** `pairs_with` `ch_phaser_anims_play_in_update_restarts_animation`: Check how play is called before changing other animation settings.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/animations/AnimationState.js), [2](https://github.com/phaserjs/phaser/blob/v4.3.0/src/animations/typedefs/PlayAnimationConfig.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### A Phaser chained animation never plays after an endlessly repeating animation (`ch_phaser_infinite_animation_never_starts_chained_animation`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** An idle animation loops forever, and a later chained animation is supposed to follow it, but the chained animation never starts.
- **Root cause:** AnimationState.chain() waits until the current animation completes all repeats or is stopped. An animation with repeat set to -1 does not complete by itself.
- **Fix:** Give the first animation a finite repeat count when another animation must follow it, or stop it before starting the next animation. Use AnimationManager.addMix() only for animations started with play, because playAfterRepeat and playAfterDelay take priority over mixing.
- **Self-check (runtime):** Play a finite animation followed by a chain and an infinite animation followed by a chain; record animation events and assert which animation is active after a fixed time. Pass when: The finite animation transitions to its chained animation, and no authored animation sequence chains after an infinite one unless it is stopped explicitly.
- **Micro-insights:** Synopsis: Animation playback configuration and cached animation state (syn_D09_6_w41). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_phaser_animation_state_changes_during_playback_ignored`: The repeat count is set when playback starts and determines whether a chained animation begins.; `pairs_with` `ch_phaser_timeline_pause_leaves_started_tweens_running`: Both affect scripted sequences of animations and tweens.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/animations/AnimationState.js), [2](https://github.com/phaserjs/phaser/blob/v4.3.0/src/animations/AnimationManager.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Recreating a Phaser animation under the same key keeps playing the old frames (`ch_phaser_recreating_animation_key_keeps_old_animation`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** After a character changes equipment or loads new art, the game creates its animations again, but the sprites still show the previous frames.
- **Root cause:** AnimationManager.create() returns the existing animation when the key is already in use and does not replace it.
- **Fix:** Call AnimationManager.remove(key) before creating the replacement, or give each variant its own animation key. Do the replacement when no sprite depends on the old animation, and restart affected sprites afterward.
- **Self-check (runtime):** Create an animation, replace it with different frames using the same key, and assert that the manager returns the new frame list and that a sprite playing that key displays the new frames. Pass when: The sprite plays the replacement frames.
- **Micro-insights:** Synopsis: Animation playback configuration and cached animation state (syn_D09_6_w41). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_phaser_parallel_scenes_load_same_texture_key`: Both concern reusing a key that already identifies cached content.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/animations/AnimationManager.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Custom Babylon.js VR hand models do not follow tracked fingers (`ch_babylon_custom_vr_hands_need_webxr_rig_mapping`)
- **Platforms / Engine / Language:** vr, web | `babylon` | js_ts
- **Symptom:** A VR game replaces the default hand meshes with its own hand or avatar model, but the custom fingers stay still or move incorrectly.
- **Root cause:** Babylon.js assumes the custom hand's bones are named directly after WebXR bone names unless a rig mapping is provided, and the default hand meshes use right-handed coordinates.
- **Fix:** Rename the custom hand bones to the WebXR names, or pass an XRHandMeshRigMapping to WebXRHand.setHandMesh() or through handMeshes.customRigMappings. Set handMeshes.meshesUseLeftHandedCoordinates when the custom mesh was prepared for a left-handed system, and compare the model with Babylon's reference hand meshes.
- **Self-check (runtime):** For each custom left and right hand, check that every mapped bone name exists in the model; then load the hand with emulated hand tracking and compare joint rotations before and after closing the hand. Pass when: Every mapped bone exists, and both hands open and close in the correct direction without mirroring.
- **Micro-insights:** Synopsis: Rig attachment, skinning and controller alignment (syn_D09_4_w41). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `fm_babylon_webxr_hand_joint_axes_differ_from_oculus`: After mapping bones, check hand joint axes.; `pairs_with` `ch_babylon_webxr_hand_mesh_visibility_uses_handmesh`: Control visibility through the correct hand mesh after installing a custom hand.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/adding-webxr-hand-tracking-to-ready-player-me-avatars/42760), [2](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/XR/features/WebXRHandTracking.pure.ts)
- **Attribution:** Babylon.js forum discussion; content paraphrased Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

### A three.js VR item held in the hand points along the aiming ray instead of sitting in the hand (`ch_threejs_xr_handheld_object_on_target_ray_misaligned`)
- **Platforms / Engine / Language:** vr, web | `threejs` | js_ts
- **Symptom:** A sword or flashlight attached to a VR controller floats at an odd angle, or a pointing laser attached where the hand holds things does not point where the user aims.
- **Root cause:** WebXR provides separate spaces for aiming and for gripping. The target ray space and the grip space have different orientations.
- **Fix:** Attach handheld objects to the group returned by renderer.xr.getControllerGrip(index), and attach pointing rays to the group returned by renderer.xr.getController(index). Add both groups to the same moving rig so they share locomotion.
- **Self-check (runtime):** In an emulated or headset session, attach markers to both groups and record their world transforms while the controller rotates and the rig moves. Pass when: The held object keeps a fixed offset from the grip, and the ray keeps a fixed offset from the target ray.
- **Micro-insights:** Synopsis: Rig attachment, skinning and controller alignment (syn_D09_4_w41). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `ch_threejs_webxr_group_grab_needs_attach_not_add`: Use the grip and attach objects without losing their world transform.; `same_root_cause` `fm_threejs_positional_audio_crackles_when_xr_container_moves`: XR objects must share the hierarchy of the moving rig.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/renderers/webxr/WebXRManager.js), [2](https://github.com/mrdoob/three.js/blob/r188/src/renderers/webxr/WebXRController.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### A three.js GLB character looks crushed although its skeleton animates (`ch_threejs_crushed_glb_fixed_by_skeletonutils_clone_trial`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** A character exported from Blender loads in three.js and its skeleton helper moves correctly, but the visible mesh is crushed together.
- **Root cause:** A practitioner reported that the mesh became correct after cloning the loaded model with SkeletonUtils.clone(), but did not establish why the original model was deformed.
- **Fix:** Consider but test: display a copy made with SkeletonUtils.clone() from three/addons/utils/SkeletonUtils.js, passing the whole loaded scene so the bones are descendants, and attach animations to that copy. If this does not help, compare the exported bind pose and re-export the model.
- **Self-check (runtime):** Load the same GLB twice, once as the original and once through SkeletonUtils.clone(), play the same animation frames, and compare sampled skinned vertex positions and bounding boxes for both. Pass when: The copied mesh keeps plausible proportions throughout the animation; if both versions remain crushed, discard this workaround for that model.
- **Micro-insights:** Synopsis: Rig attachment, skinning and controller alignment (syn_D09_4_w41). The forum author described the successful clone as accidental and could not explain the root cause; another reply noted that SkeletonUtils.clone() exists to clone skeletons correctly. API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `fm_animation_clip_bound_to_wrong_root_or_clone`: Related binding problems with copied skinned models.; `pairs_with` `fm_skinned_mesh_disappears_stale_bounds`: Another symptom of incorrect skinned mesh state.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://discourse.threejs.org/t/glb-model-appears-deformed-crushed-in-three-js-but-animations-and-skeleton-load-correctly/84940), [2](https://github.com/mrdoob/three.js/blob/r188/examples/jsm/utils/SkeletonUtils.js)
- **Attribution:** three.js forum discussion; content paraphrased three.js r188 source and documentation comments, licensed MIT; content paraphrased three.js discourse practitioner discussion, paraphrased; only a summary and link are included

## Wave 42: Challenge Playbook & Micro-Insights

### Babylon.js AnimationGroup.goToFrame does nothing before the group starts (`ch_babylon_animationgroup_gotoframe_ignored_before_start`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** Jumping an animation group to a frame before calling start() leaves the model in its previous pose, and a mask change has no effect.
- **Root cause:** AnimationGroup.goToFrame returns immediately if the group has not been started. syncWithMask also has no effect if the animation group has not been started yet.
- **Fix:** Call AnimationGroup.start() first, then goToFrame() and pause() if a static pose is wanted; apply masks after the group has started.
- **Self-check (runtime):** In a browser test, call goToFrame before start and read the target pose; repeat after start. Pass when: Pose jumps and mask changes happen only after the group has started, and the model shows the requested frame.
- **Micro-insights:** Synopsis: Animation settings that depend on playback state or start method (syn_D09_6_w42). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `ch_babylon_animationgroup_start_ignored_while_already_started`: AnimationGroup calls depend on whether the group has started.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-42-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/Animations/animationGroup.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

### Phaser AnimationState.setRepeat is overwritten when no animation is running (`ch_phaser_animation_setrepeat_overwritten_when_not_running`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** Setting the repeat count before playing an animation has no effect, and the animation uses its own repeat value.
- **Root cause:** setRepeat only works if the animation is already running. Otherwise the value is overwritten when the next animation loads in.
- **Fix:** Pass repeat in the PlayAnimationConfig given to play(), or call setRepeat after the animation has started.
- **Self-check (runtime):** In a browser test, call setRepeat before play and count loops; compare with repeat in the play config. Pass when: Animations repeat the intended number of times.
- **Micro-insights:** Synopsis: Animation settings that depend on playback state or start method (syn_D09_6_w42). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_phaser_animation_state_changes_during_playback_ignored`: Both depend on when Phaser animation settings are applied relative to playback.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-42-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/animations/AnimationState.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Phaser animation mixes are skipped when playAfterRepeat or playAfterDelay starts the next animation (`ch_phaser_animation_mix_skipped_by_playafter`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A mix delay set between two animations is not applied when the second animation is queued with playAfterRepeat or playAfterDelay.
- **Root cause:** Animation mixing is only applied when the Sprite.play method is used. playAfterRepeat and playAfterDelay take priority and the mix is not used.
- **Fix:** Start the next animation with play() while the first animation is still playing when the mix should apply (not from ANIMATION_COMPLETE, where isPlaying is already false), or accept the queued delay instead of the mix.
- **Self-check (runtime):** In a browser test, measure the gap between two animations when the second is started by playAfterRepeat versus play(). Pass when: Animation transitions use the intended mix delay.
- **Micro-insights:** Synopsis: Animation settings that depend on playback state or start method (syn_D09_6_w42). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_phaser_infinite_animation_never_starts_chained_animation`: Both concern chained Phaser animations.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-42-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/animations/AnimationManager.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Roblox AnimationTrack.TimePosition cannot be set while the track is stopped (`ch_roblox_animationtrack_timeposition_requires_playing`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Scrubbing an animation to a specific moment before it plays does not move the pose.
- **Root cause:** AnimationTrack.TimePosition can be set to jump to a specific moment, but the AnimationTrack must be playing to do so.
- **Fix:** Call AnimationTrack:Play() first, then set TimePosition; pause or adjust speed afterwards if the pose should hold.
- **Self-check (runtime):** In a play test, set TimePosition on a stopped track and read it back, then repeat while playing. Pass when: TimePosition changes are made while the track is playing and the pose reaches the requested moment.
- **Micro-insights:** Synopsis: Animation settings that depend on playback state or start method (syn_D09_6_w42). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_animationtrack_adjustweight_ignored_after_stop`: AnimationTrack control calls depend on the track playing.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-42-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox animation does not move a rig part whose name differs from the animation pose (`ch_roblox_rig_part_names_must_match_animation_poses`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An imported animation plays but one or more rig parts stay still.
- **Root cause:** The animation system uses the joint's child name, mirrored by Motor6D.ChildName (NotScriptable; read Motor6D.Part1.Name in scripts) from the name of Part1, to match the joint against the corresponding pose channel in an animation, so a rig's part names must line up with the names authored in its animations.
- **Fix:** Rename rig parts to match the pose names in the animation, or re-author the animation with the rig's names.
- **Self-check (runtime):** Compare the set of Motor6D.Part1.Name values in the rig with the pose names in the KeyframeSequence and list unmatched names. Pass when: Every animated pose name matches a rig part, and all intended parts move.
- **Micro-insights:** Synopsis: Rig names and joint types (syn_D09_2_w42). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-42-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Motor6D)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox code fails or finds no joints on upgraded AnimationConstraint rigs (`ch_roblox_animationconstraint_c0_readonly_and_joint_lookup`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script that writes Motor6D.C0 errors on newer avatar rigs, or a joint lookup with FindFirstChildOfClass("Motor6D") returns nil.
- **Root cause:** On AnimationConstraint, C0, C1, Part0 and Part1 exist as read-only aliases for backwards compatibility, mapping to Attachment0.CFrame, Attachment1.CFrame, Attachment0.Parent and Attachment1.Parent. Joints on upgraded rigs are AnimationConstraints, so FindFirstChildOfClass("Motor6D") misses them.
- **Fix:** Do not write to the C0, C1, Part0 or Part1 aliases on AnimationConstraint. Find joints with FindFirstChildWhichIsA("AnimationConstraint") first, then fall back to Motor6D for older rigs.
- **Self-check (runtime):** Load both an older Motor6D rig and an upgraded AnimationConstraint rig, run the joint code, and check the Output for errors and for missing joints. Pass when: Joint code works on both rig types without writing read-only aliases.
- **Micro-insights:** Synopsis: Rig names and joint types (syn_D09_2_w42). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_procedural_pose_ignored_on_animationconstraint_rigs`: Both concern code written for Motor6D rigs on upgraded AnimationConstraint rigs.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-42-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AnimationConstraint), [2](https://create.roblox.com/docs/reference/engine/classes/Motor6D)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### three.js AnimationAction repetitions have no effect when the loop mode is LoopOnce (`ch_threejs_animationaction_repetitions_ignored_for_looponce`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** Setting repetitions on an action does not make the clip repeat.
- **Root cause:** AnimationAction.repetitions has no effect if loop is set to LoopOnce. Setting enabled to false does not reset the action, so it continues from its current time when re-enabled.
- **Fix:** Set the loop mode with setLoop(LoopRepeat, repetitions) or LoopPingPong, and call reset() when the action should start again from the beginning.
- **Self-check (runtime):** In a browser test, play the action with the chosen loop mode and count clip completions; disable and re-enable it and check the start time. Pass when: The action repeats as intended, and restarts begin at the start when required.
- **Micro-insights:** Synopsis: Animation settings that depend on playback state or start method (syn_D09_6_w42). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `ch_threejs_looponce_action_does_not_replay_without_reset`: Both concern LoopOnce action behavior.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-42-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/animation/AnimationAction.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### Roblox animation registered locally plays in Studio but not in the published game (`ch_roblox_registered_animation_clip_id_studio_only`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An animation previewed with a temporary ID works in Studio, but fails to load for players online.
- **Root cause:** The asset ID generated by AnimationClipProvider:RegisterAnimationClip or RegisterActiveAnimationClip is temporary and cannot be used outside of Studio.
- **Fix:** Upload the AnimationClip to Roblox and use the uploaded asset ID in Animation.AnimationId for published games; keep registered IDs for local testing only.
- **Self-check (runtime):** Scan Animation instances in the place for temporary registered IDs, and run a published or team test to confirm each animation loads. Pass when: Every published animation uses an uploaded asset ID.
- **Micro-insights:** Synopsis: Animation settings that depend on playback state or start method (syn_D09_6_w42). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_rig_part_names_must_match_animation_poses`: Animation playback depends on asset IDs and matching rig names.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-42-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AnimationClipProvider)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

## Wave 43: Challenge Playbook & Micro-Insights

### Roblox AnimationPlayer.Ended never fires while the animated image loops (`ch_roblox_animationplayer_ended_not_fired_while_looping`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script waits for AnimationPlayer.Ended to start the next step after a 2D animated image finishes, but the event never arrives.
- **Root cause:** AnimationPlayer.Ended fires when the animation finishes playing, but only when AnimationPlayer.Loop is false. A looping animation never reaches that state on its own, and Loop defaults to true.
- **Fix:** Set AnimationPlayer.Loop to false when code must react to the end of playback, or use AnimationPlayer.Stopped, which fires when playback is stopped, for looped animations that are stopped by code.
- **Self-check (runtime):** Play an animated image with the default Loop and listen for Ended for longer than the clip length; then set Loop to false and repeat. Pass when: Ended fires after a non-looping playback finishes, and no game logic waits on Ended for an AnimationPlayer whose Loop is true.
- **Micro-insights:** Synopsis: Animation playback, graph inputs and morph updates that do not take effect (syn_D09_6_w43). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `same_root_cause` `ch_roblox_sound_ended_not_fired_for_looped_or_stopped_sounds`: Looped playback never reaches the ended state on its own.; `pairs_with` `ch_roblox_animation_stopped_vs_ended_timing`: Ended and Stopped fire under different playback conditions.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-43-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AnimationPlayer)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Calling Roblox Animator:StepAnimations from a game script fails (`ch_roblox_animator_stepanimations_plugin_security_only`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A game or preview script calls Animator:StepAnimations to advance animations manually, and the call errors instead of stepping.
- **Root cause:** Animator:StepAnimations requires Plugin-level security. It can only be called from the Studio command bar or from a Plugin; regular Script and LocalScript instances cannot call it.
- **Fix:** Use StepAnimations only in plugin or command bar tooling. In a running game, control playback with AnimationTrack methods such as Play, AdjustSpeed and TimePosition instead of stepping the Animator manually.
- **Self-check (runtime):** Call StepAnimations from a Script during a play test and from a plugin, and record which calls succeed. Pass when: No runtime Script or LocalScript calls Animator:StepAnimations, and plugin tooling that steps animations still works.
- **Micro-insights:** Synopsis: Animation playback, graph inputs and morph updates that do not take effect (syn_D09_6_w43). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-43-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Animator)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox HumanoidDescription.ProportionScale has no effect when BodyTypeScale is 0 (`ch_roblox_proportionscale_ignored_when_bodytypescale_zero`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script changes ProportionScale to make an avatar wider or narrower, but the avatar's proportions stay the same.
- **Root cause:** ProportionScale determines how wide (0) or narrow (1) a Humanoid rig is, but when HumanoidDescription.BodyTypeScale is 0, ProportionScale has no effect.
- **Fix:** Set BodyTypeScale above 0 when ProportionScale should apply, then apply the description with Humanoid:ApplyDescriptionAsync. If the classic body type must stay, use HeightScale, WidthScale or DepthScale for size changes instead.
- **Self-check (runtime):** Apply descriptions with BodyTypeScale 0 and with BodyTypeScale above 0 while changing ProportionScale, and compare the resulting rig width. Pass when: ProportionScale changes are visible only when BodyTypeScale is not 0, or the design uses the scale properties that do apply.
- **Micro-insights:** Synopsis: Rig proportions controlled by another scale (syn_D09_2_w43). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_humanoid_applydescription_rig_reset_stall`: HumanoidDescription scale values interact when applied.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-43-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/HumanoidDescription)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox animation graph connection never plays because its pin is missing from the node's input list (`ch_roblox_animation_graph_connection_pin_missing_from_list`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An animation graph built or edited by script ignores one input pose, so a blend, add or overlay never uses it.
- **Root cause:** Every pose connection's pin name must also appear in the node's ordered input pin list. A connection whose pin is missing from the list never plays on nodes that look up their inputs by name, such as AnimationNodeType.AddNode and AnimationNodeType.SubtractNode. Other nodes still play it, but evaluate it after all listed inputs, and Studio's animation graph editor does not display it as an input of the node.
- **Fix:** Make sure each connection ObjectValue is named after an input pin and that the pin is in the node's ordered input list. For node types with a variable number of inputs, such as Blend1DNode, Blend2DNode, SelectNode and SequenceNode, call AnimationNodeDefinition:AddInputPin or SetOrderedInputPinNames for each connection.
- **Self-check (runtime):** In a play test, for each AnimationNodeDefinition, compare the names of its connection ObjectValues with its ordered input pin list and flag connections whose pin is not listed. Pass when: Every pose connection names a pin that is in its node's ordered input pin list.
- **Micro-insights:** Synopsis: Animation playback, graph inputs and morph updates that do not take effect (syn_D09_6_w43). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_animation_graph_hard_limits_prevent_loading`: Animation graph inputs and limits both decide whether graph content plays.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-43-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AnimationNodeDefinition)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox AnimationConstraint at the root of a multi-body chain oscillates even at critical damping (`ch_roblox_animationconstraint_root_low_frequency_oscillation`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A physically driven joint at the base of a chain of parts slowly wobbles around its target, although AngularDamping is set to 1.
- **Root cause:** Even with AngularDamping set to 1 (critical damping), an AnimationConstraint at the root of a multi-body mechanism may still show low-frequency oscillation because it does not see the full effective mass of the downstream chain. AngularDamping is only used when AnimationConstraint.IsKinematic is false.
- **Fix:** Increase both AnimationConstraint.AngularStrength and AngularDamping beyond their defaults for root joints of multi-body chains, and confirm IsKinematic is false if damping is expected to apply.
- **Self-check (runtime):** Drive the root joint of the chain to a target orientation and record the angle over time; repeat after raising AngularStrength and AngularDamping. Pass when: The root joint settles without visible low-frequency oscillation.
- **Micro-insights:** Synopsis: Physics-driven joints that oscillate or skip velocities (syn_D09_4_w43). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_animationconstraint_c0_readonly_and_joint_lookup`: AnimationConstraint settings and joint setup affect driven motion.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-43-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AnimationConstraint)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox Animator:ApplyJointVelocities does nothing while the rig's joints are still connected (`ch_roblox_applyjointvelocities_skipped_while_joints_connected`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A ragdoll or physics handoff calls ApplyJointVelocities so limbs keep their animated motion, but the parts do not get those velocities.
- **Root cause:** Animator:ApplyJointVelocities does not apply velocities for a joint if both of the joint's parts are currently part of the same assembly, for example if they are still connected directly or indirectly by motors or welds. It also does not disable or remove the joints.
- **Fix:** Disable or remove the rigid joints from the assembly before calling Animator:ApplyJointVelocities with the Motor6D list, so the parts are no longer in the same assembly.
- **Self-check (runtime):** Call ApplyJointVelocities while joints are connected and after removing them, and compare the resulting part velocities with the animated motion. Pass when: Joint velocities are applied after the rigid joints are removed, and the ragdoll keeps the motion of the animation.
- **Micro-insights:** Synopsis: Physics-driven joints that oscillate or skip velocities (syn_D09_4_w43). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_ragdoll_explosion_jitter_guards`: Ragdoll transitions depend on joint state and velocities.; `pairs_with` `fm_roblox_procedural_pose_ignored_on_animationconstraint_rigs`: AnimationConstraint rigs change how joint motion is applied.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-43-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Animator)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### InterpolateSmooth is not supported on three.js QuaternionKeyframeTrack (`ch_threejs_quaternion_keyframe_track_interpolatesmooth_unsupported`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** A rotation animation asks for smooth interpolation on a quaternion track, expecting eased rotation between keyframes.
- **Root cause:** The QuaternionKeyframeTrack constructor accepts an interpolation type, but InterpolateSmooth is not supported for quaternions; the documented choices are InterpolateLinear and InterpolateDiscrete.
- **Fix:** Use InterpolateLinear (spherical linear interpolation) or InterpolateDiscrete for quaternion tracks, and add more keyframes or shape the timing of the clip if smoother easing is needed.
- **Self-check (runtime):** Create quaternion tracks with each interpolation option and check the console and the resulting rotations for unsupported interpolation. Pass when: Quaternion tracks use only InterpolateLinear or InterpolateDiscrete.
- **Micro-insights:** Synopsis: Animation playback, graph inputs and morph updates that do not take effect (syn_D09_6_w43). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `fm_roblox_curve_editor_converts_quaternions_to_euler`: Quaternion interpolation choices affect rotation animation.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-43-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-43-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/animation/tracks/QuaternionKeyframeTrack.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### Babylon.js morph target changes are not applied while areUpdatesFrozen is true (`ch_babylon_morph_target_updates_frozen_not_applied`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** A facial or shape animation changes morph target influences or data, but the mesh does not change.
- **Root cause:** MorphTargetManager.areUpdatesFrozen indicates that adding a new target or updating an existing target will not update the underlying data buffers.
- **Fix:** Set morphTargetManager.areUpdatesFrozen to false when morph targets are added or changed and the mesh should update, and freeze updates only while batching changes that will be applied afterward.
- **Self-check (runtime):** Change a morph target influence while areUpdatesFrozen is true and then false, and compare the rendered mesh. Pass when: Morph target changes appear on the mesh whenever they are meant to, because updates are not left frozen.
- **Micro-insights:** Synopsis: Animation playback, graph inputs and morph updates that do not take effect (syn_D09_6_w43). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `fm_babylon_gltf_morph_animation_stutters_crossing_zero`: Morph target updates depend on manager state.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-43-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/Morph/morphTargetManager.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

## Wave 44: Challenge Playbook & Micro-Insights

### Applying Roblox avatar rules to an existing character does not switch it between R6 and R15 (`ch_roblox_apply_avatar_rules_cannot_change_existing_rig_type`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A character keeps its old rig after the game applies avatar rules with a different AvatarType, and the engine logs a warning.
- **Root cause:** AvatarBodyRules.AvatarType chooses the rig of a newly spawned character. Humanoid:ApplyAvatarRulesAsync() cannot change an existing character's rig type; if the requested type differs, that property is ignored with a warning.
- **Fix:** To change a player's rig, respawn the character from the server with Player:LoadCharacterWithAvatarRulesAsync() and the desired AvatarBodyRules.AvatarType, or set the experience's Avatar Settings before characters spawn.
- **Self-check (runtime):** Spawn an R15 character, apply R6 rules to the existing character, then respawn it with the R6 rules, and compare Humanoid.RigType after each step. Pass when: Every character that needs the new rig type has that rig type, with no ignored-rig warning left unhandled during normal play.
- **Micro-insights:** Synopsis: Avatar rig and description rules (syn_D09_2_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Failed attempt (context_mismatch):** Calling Humanoid:ApplyAvatarRulesAsync() to convert a spawned R15 character to R6. The existing rig stays unchanged and the engine logs a warning because the rule only controls newly spawned characters.
- **Linked challenges:** `pairs_with` `ch_roblox_humanoiddescription_useavatarsettings_changes_which_rules_apply`: Both concern how avatar rules are applied.; `pairs_with` `ch_roblox_starterplayer_defaults_apply_only_to_future_spawns`: Some character settings apply only when spawning.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-44-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AvatarBodyRules), [2](https://create.roblox.com/docs/reference/engine/classes/Humanoid), [3](https://create.roblox.com/docs/reference/engine/classes/Player)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox character ignores the AvatarRules child of its HumanoidDescription (`ch_roblox_humanoiddescription_useavatarsettings_changes_which_rules_apply`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A character looks different from the appearance or rules stored in its HumanoidDescription, depending on which method applied the description.
- **Root cause:** HumanoidDescription.UseAvatarSettings controls the AvatarRules child. Humanoid:ApplyDescriptionAsync(), Humanoid:ApplyDescriptionResetAsync() and Players:CreateHumanoidModelFromDescriptionAsync() apply no avatar rules when it is false. Player:LoadCharacterWithHumanoidDescriptionAsync() always applies rules: the description's AvatarRules child when true and present, otherwise the experience's Avatar Settings.
- **Fix:** Set HumanoidDescription.UseAvatarSettings to true when the description's AvatarRules child should apply. Keep at most one valid AvatarRules child, because an invalid tree or a second child makes these methods raise an error when the flag is true. Use ApplyDescriptionAsync() with the flag false when the character must match the description exactly.
- **Self-check (runtime):** Create descriptions with a distinct AvatarRules child, toggle UseAvatarSettings, and run both ApplyDescriptionAsync() and LoadCharacterWithHumanoidDescriptionAsync(); record the resulting appearance. Pass when: Each loading path produces the appearance expected for that flag value.
- **Micro-insights:** Synopsis: Avatar rig and description rules (syn_D09_2_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_graphictshirt_requires_tshirt_asset`: HumanoidDescription controls the resulting character appearance.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/HumanoidDescription), [2](https://create.roblox.com/docs/reference/engine/classes/Humanoid), [3](https://create.roblox.com/docs/reference/engine/classes/Players), [4](https://create.roblox.com/docs/reference/engine/classes/Player)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox HumanoidDescription graphic shirt fails or stays blank with a Decal or Image asset (`ch_roblox_graphictshirt_requires_tshirt_asset`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A custom logo does not appear on a character's torso after its image or decal ID is assigned to HumanoidDescription.GraphicTShirt.
- **Root cause:** HumanoidDescription.GraphicTShirt supplies the Graphic of a ShirtGraphic when Humanoid:ApplyDescriptionAsync() is called. The asset ID must refer to a T-Shirt asset, not a Decal or an Image.
- **Fix:** Publish the artwork as a T-Shirt asset and assign that asset's ID to GraphicTShirt. If the artwork must cover the whole torso and arms, consider HumanoidDescription.Shirt instead.
- **Self-check (runtime):** Before applying a description, check the asset type of every nonzero GraphicTShirt ID in a content validation step, then apply the description to a test character. Pass when: Every GraphicTShirt ID refers to a T-Shirt asset and the test character shows the graphic.
- **Micro-insights:** Synopsis: Avatar rig and description rules (syn_D09_2_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_playerownsasset_inventory_visibility_and_wrong_item_types`: Roblox asset types are not interchangeable.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/HumanoidDescription), [2](https://create.roblox.com/docs/reference/engine/classes/Humanoid)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox IKControl:GetChainCount() counts segments, so a debug loop misses the end effector (`ch_roblox_ikcontrol_getchaincount_off_by_one`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A loop that reads IK chain nodes never reads the hand or foot at the end of the chain, or it reads an identity CFrame for an invalid chain.
- **Root cause:** IKControl:GetChainCount() returns the number of parent-child links between ChainRoot and EndEffector. A chain of three parts has a count of 2, and valid node indices run from 1 to GetChainCount() plus 1. It returns 0 when the chain is invalid. IKControl:GetNodeWorldCFrame() returns the identity CFrame for an invalid index or chain.
- **Fix:** First check that GetChainCount() is greater than zero. Then iterate from 1 through GetChainCount() + 1 when reading all nodes with GetNodeWorldCFrame() or GetNodeLocalCFrame().
- **Self-check (runtime):** Create an IKControl with known parts and an unset IKControl; collect every node position from both and compare the last position with the end effector. Pass when: The valid chain's collected nodes include both ChainRoot and EndEffector, and the invalid chain is reported instead of treating its identity CFrame as a real pose.
- **Micro-insights:** Synopsis: IK and deformation data that differ from stored or counted values (syn_D09_4_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_ikcontrol_requires_parent_animator_and_targets`: Both depend on a valid IKControl chain.; `pairs_with` `ch_babylon_rootmotion_direction_snap_ignored_with_lateral_extraction`: IK and root motion both affect where limbs and characters end up.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-44-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/IKControl)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Editing three.js morph attribute data after the first render does not change the character (`ch_threejs_morph_attribute_data_stale_after_first_render`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** A facial expression or blend shape changes in the geometry's arrays, but the rendered mesh keeps the old shape.
- **Root cause:** WebGLRenderer copies a geometry's morphAttributes into a morph texture the first time it renders that geometry. It rebuilds that texture only when the number of morph targets changes or the geometry is disposed, so editing the existing morph data leaves the cached texture unchanged.
- **Fix:** Finish editing morph attribute data before the first render. To change already-rendered morph data, dispose() the old geometry and create a new geometry with the new morph attributes, then assign it to the mesh. To animate existing shapes, change morphTargetInfluences.
- **Self-check (runtime):** Render a morphing mesh, change one morph attribute value while keeping the same target count, render again, and compare pixels; repeat with a new geometry. Pass when: No runtime code edits morph attribute data on a rendered geometry without replacing that geometry, and the replacement shows the edited shape.
- **Micro-insights:** Synopsis: IK and deformation data that differ from stored or counted values (syn_D09_4_w44). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `ch_threejs_bufferattribute_usage_fixed_after_first_upload`: Both involve geometry data fixed at first upload.; `pairs_with` `ch_babylon_morph_target_updates_frozen_not_applied`: Morph changes can fail to reach the rendered mesh.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/core/BufferGeometry.js), [2](https://github.com/mrdoob/three.js/blob/r188/src/renderers/webgl/WebGLMorphtargets.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### A trimmed three.js animation track starts late or changes values near its new boundaries (`ch_threejs_keyframetrack_trim_drops_boundary_keys_and_keeps_times`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** Extracting the middle of an animation by calling KeyframeTrack.trim() produces a clip that waits before moving or loses the pose at the cut points.
- **Root cause:** KeyframeTrack.trim() keeps only keyframes whose times lie within the requested range. It neither adds interpolated keys at the boundaries nor shifts the remaining keys toward time zero. An empty result would be invalid, so it keeps at least one keyframe.
- **Fix:** Sample the original track at the desired start and end times and insert boundary keys before trimming when those poses matter. After trimming, call KeyframeTrack.shift() with a negative offset to move the segment to the start, shifting every track of the clip by the same amount, and update the AnimationClip duration.
- **Self-check (runtime):** Trim a linear track with keys at several times, using a range whose endpoints fall between keys, and compare sampled values at the endpoints and after shifting. Pass when: The extracted clip starts at the intended time and its sampled values match the original within the expected tolerance.
- **Micro-insights:** Synopsis: Animation edits and playback options with implicit timing rules (syn_D09_6_w44). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `ch_phaser_stoponframe_requires_exact_animation_frame_object`: Both depend on the keyframes or frames present in an animation.; `pairs_with` `fm_threejs_retargetclip_drops_last_frame_from_fps`: Both can lose animation poses at clip boundaries.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/animation/KeyframeTrack.js), [2](https://github.com/mrdoob/three.js/blob/r188/src/animation/AnimationClip.js), [3](https://github.com/mrdoob/three.js/blob/r188/src/animation/AnimationUtils.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### Phaser stopOnFrame never stops an animation when given a frame number (`ch_phaser_stoponframe_requires_exact_animation_frame_object`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** An attack or jump animation continues past the frame where the game asked it to stop.
- **Root cause:** Phaser AnimationState.stopOnFrame() stores the supplied value. Each time the animation sets a frame, the state stops only if the stored value is strictly equal to that AnimationFrame object. A numeric index or a frame from another animation does not match.
- **Fix:** Pass the AnimationFrame object from the current animation, for example currentAnim.frames at the desired index. Verify the stop with the same skipMissedFrames setting the game uses, because the check runs when the animation state sets a frame.
- **Self-check (runtime):** Play the same animation twice, once calling stopOnFrame with a numeric index and once with the matching AnimationFrame object, using settings that do not skip frames. Pass when: The animation stops when it sets the intended AnimationFrame object.
- **Micro-insights:** Synopsis: Animation edits and playback options with implicit timing rules (syn_D09_6_w44). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_phaser_arcade_image_cannot_play_sprite_animations`: Both concern Phaser frame animation behavior.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/animations/AnimationState.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Babylon.js RootMotionClip directionSnapAngle has no effect when lateral motion is extracted (`ch_babylon_rootmotion_direction_snap_ignored_with_lateral_extraction`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** A walking character still veers slightly even though directionSnapAngle was set to straighten its root motion.
- **Root cause:** In RootMotionClip, directionSnapAngle is ignored when extractLateralMotion is enabled or when yaw is involved. The implementation calls its direction-snapping step only when lateral extraction is off and there is no yaw.
- **Fix:** Disable extractLateralMotion in the RootMotionClip options if the clip's straight travel should snap to a character axis, and set directionSnapAngle in radians. If lateral motion must be extracted, author or correct the clip's direction instead.
- **Self-check (runtime):** Build RootMotionClip twice from the same slightly off-axis clip, with extractLateralMotion false and true, using the same nonzero directionSnapAngle, and compare the extracted travel directions. Pass when: The clip uses the extraction settings that produce the intended movement direction.
- **Micro-insights:** Synopsis: Animation edits and playback options with implicit timing rules (syn_D09_6_w44). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `ch_root_motion_crossfade_drift`: Both affect character travel produced by animation.; `pairs_with` `ch_babylon_ray_intersectsbox_ignores_ray_length`: Movement direction and attack range both affect gameplay positioning.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/Animations/rootMotion.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

## Wave 45: Challenge Playbook & Micro-Insights

### Roblox procedural joint Transform offsets are not seen by other players (`ch_roblox_procedural_transform_does_not_replicate`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A character's scripted aim or lean offset shows on the player's own screen, but other players see the character without it.
- **Root cause:** The procedural animation guide says Transform doesn't replicate, and recommends replicating the small input that produces the pose, such as an aim angle or look target, so each client builds the pose itself. Motor6D.Transform and Bone.Transform are tagged NotReplicated in the API reference.
- **Fix:** Send the input that drives the offset, for example through an UnreliableRemoteEvent that the server validates and stores as an attribute on the character, and have every client apply the offset locally from that attribute. The local player reads its own input directly.
- **Self-check (runtime):** In a two-client play test, apply a procedural Transform offset on one client and capture the other client's view of that character, then repeat with the input replicated as an attribute. Pass when: Other clients show the offset only when the input is replicated and each client applies it locally.
- **Micro-insights:** Synopsis: Procedural joint transforms that stay local (syn_D09_4_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_procedural_pose_ignored_on_animationconstraint_rigs`: Both concern procedural joint transforms in Roblox.; `pairs_with` `ch_roblox_animator_server_vs_client_replication_split`: Both concern which side sees Roblox animation changes.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-45-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/animation/procedural-animation), [2](https://create.roblox.com/docs/reference/engine/classes/Motor6D), [3](https://create.roblox.com/docs/reference/engine/classes/Bone)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox WrapDeformer:GetDeformedCFrameAsync() deforms position but not rotation (`ch_roblox_wrapdeformer_deformed_cframe_changes_position_only`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An accessory placed with GetDeformedCFrameAsync() moves to the deformed body but keeps its original rotation, so it sits at the wrong angle.
- **Root cause:** WrapDeformer:GetDeformedCFrameAsync() returns a CFrame deformed by the same deformation field as the parent MeshPart's geometry. The input and output are in the parent MeshPart's space, and only position, not rotation, is deformed.
- **Fix:** Use the returned CFrame for position, and compute or author the accessory rotation separately when the deformation bends the surface.
- **Self-check (runtime):** Deform a body with a WrapDeformer, call GetDeformedCFrameAsync() with a rotated input CFrame on a bent area, and compare the output rotation with the input rotation. Pass when: The output position follows the deformation, and the output rotation equals the input rotation unless rotation is handled separately.
- **Micro-insights:** Synopsis: Deformation and skeleton construction that skip part of the input (syn_D09_2_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_layered_accessory_identical_inner_outer_cage`: Both concern Roblox layered clothing deformation.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/WrapDeformer)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Babylon.js AnimatorAvatar.retargetAnimationGroup() supports sources that animate transform nodes, not bones (`ch_babylon_animatoravatar_retarget_requires_transformnode_source`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** Retargeting an animation group onto an avatar leaves some bones unanimated or removes targeted animations.
- **Root cause:** AnimatorAvatar.retargetAnimationGroup() retargets by matching source target names to avatar bone names, and for now supports only a source animation group that animates transform nodes, not bones, as glTF animations do. If no bone matches a targeted animation's target name, that targeted animation is removed from the animation group.
- **Fix:** Retarget from a source group whose animations target transform nodes, such as a glTF import, and map differing names with the mapNodeNames option so matching animations are not removed.
- **Self-check (runtime):** Retarget a glTF animation group and a bone-targeted animation group onto the same avatar, and compare the targeted animations in each result with the source. Pass when: The transform-node source retargets onto matching bones, and any source animation without a matching bone name is reported as removed.
- **Micro-insights:** Synopsis: Animation playback, retargeting and track queries (syn_D09_6_w45). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `fm_babylon_retarget_animation_group_resets_avatar_to_rest_pose`: Both concern Babylon.js avatar retargeting.; `pairs_with` `ch_retarget_rest_pose_silhouette`: Retargeting depends on the source rig.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/Animations/animatorAvatar.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

### Babylon.js CreateSkeletonFromTransformNodeHierarchy() skips nodes without a rotation quaternion (`ch_babylon_skeleton_from_transformnode_hierarchy_skips_nodes`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** A skeleton built from a node hierarchy is missing bones, or child bones lose their parent.
- **Root cause:** CreateSkeletonFromTransformNodeHierarchy() converts only nodes that have a rotationQuaternion and whose class name is TransformNode. Other nodes are skipped, and a bone's parent is looked up from its parent node's name, so a skipped parent leaves the child bone without that parent.
- **Fix:** Give every node that should become a bone a rotationQuaternion before building the skeleton, and keep the bone chain made of TransformNode instances rather than meshes.
- **Self-check (runtime):** Build a skeleton from a hierarchy where one middle node has no rotationQuaternion, and compare the bone count and parent links with the hierarchy. Pass when: Every intended bone exists, and each bone's parent matches the hierarchy.
- **Micro-insights:** Synopsis: Deformation and skeleton construction that skip part of the input (syn_D09_2_w45). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `ch_babylon_animatoravatar_retarget_requires_transformnode_source`: Both build animation data from TransformNode hierarchies.; `pairs_with` `ch_retargeted_library_missing_bone_tracks`: Missing bones or nodes break later animation.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/Bones/skeleton.functions.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

### three.js AnimationAction.clampWhenFinished does not hold the pose when the action is interrupted (`ch_threejs_clampwhenfinished_no_effect_when_action_interrupted`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** A one-shot animation set to hold its last frame snaps away when another action stops or crossfades it early.
- **Root cause:** AnimationAction.clampWhenFinished pauses the action on its last frame when true, but it has no impact if the action is interrupted; it only has an effect if the last loop really finished.
- **Fix:** Do not rely on clampWhenFinished to hold a pose when the action can be stopped early. If an interrupted action must hold its current pose, pause it or keep its weight explicitly.
- **Self-check (runtime):** Play a LoopOnce action with clampWhenFinished true, stop it halfway through a crossfade to another action, and compare the pose with the same action allowed to finish. Pass when: The finished action holds its last frame, and any interrupted action is handled by explicit pose holding rather than clampWhenFinished.
- **Micro-insights:** Synopsis: Animation playback, retargeting and track queries (syn_D09_6_w45). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `ch_threejs_looponce_action_does_not_replay_without_reset`: Both concern three.js actions that play once.; `pairs_with` `ch_threejs_animationaction_repetitions_ignored_for_looponce`: Both concern LoopOnce action settings.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/animation/AnimationAction.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### A delayed Phaser animation keeps showing the previous frame unless showBeforeDelay is set (`ch_phaser_animation_delay_shows_previous_frame_unless_showbeforedelay`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A sprite starts an animation with a delay, and during the delay it still shows the last frame of the previous animation.
- **Root cause:** When an animation starts with a delay, Phaser sets the first frame immediately only if showBeforeDelay is true. Otherwise the frame is set when the delay expires and playback starts. showBeforeDelay defaults to false.
- **Fix:** Set showBeforeDelay to true on the animation or in the play config when the first frame should appear during the delay.
- **Self-check (runtime):** Play an animation with a delay after another animation, with showBeforeDelay false and then true, and capture the sprite during the delay. Pass when: With showBeforeDelay true the first frame of the new animation is visible during the delay.
- **Micro-insights:** Synopsis: Animation playback, retargeting and track queries (syn_D09_6_w45). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_phaser_animation_mix_skipped_by_playafter`: Both concern Phaser animation playback options.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/animations/AnimationState.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Roblox AnimationController:GetPlayingAnimationTracks() omits tracks that are loaded but not playing (`ch_roblox_animationcontroller_playing_tracks_omits_loaded_tracks`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A cleanup script stops tracks returned by GetPlayingAnimationTracks(), but later finds loaded tracks it never recorded.
- **Root cause:** AnimationController:GetPlayingAnimationTracks() returns the tracks currently being played by the AnimationController, and does not return tracks that have loaded but are not playing. The method is deprecated.
- **Fix:** Keep references to tracks when loading them if loaded-but-stopped tracks must be tracked, and use Animator methods for new code.
- **Self-check (runtime):** Load two animations on an AnimationController, play one, and compare GetPlayingAnimationTracks() with the tracks that were loaded. Pass when: Every loaded track is accounted for by stored references, including tracks that are not playing.
- **Micro-insights:** Synopsis: Animation playback, retargeting and track queries (syn_D09_6_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_animation_load_or_replication_context`: Both concern Roblox animation tracks and their Animator.
- **Playbooks:** [roblox/GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AnimationController)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Babylon.js RootMotionClip in-place group shares animations with the source group by default (`ch_babylon_rootmotionclip_inplace_group_shares_source_animations`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** A tool edits keys on the in-place animation group of a RootMotionClip, and the original walk or run animation changes too.
- **Root cause:** RootMotionClip builds its in-place group by cloning the source AnimationGroup without cloning animations, so animations the extraction does not rewrite are shared with the source. Only the rewritten root channels are separate. Creating the clip with cloneAnimations set to true clones every animation instead.
- **Fix:** If the in-place group will be edited, create the RootMotionClip with cloneAnimations: true so the source keeps its own animations. Otherwise treat the shared animations as read-only.
- **Self-check (runtime):** Create a RootMotionClip from a group with several animated bones, change a key on a non-root animation of clip.animationGroup, and read the same key on the source group; repeat with cloneAnimations: true. Pass when: With the default options the source key changes, and with cloneAnimations: true the source key stays unchanged.
- **Micro-insights:** Synopsis: Root motion clips that share source animations (syn_D09_3_w45). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `ch_babylon_rootmotion_direction_snap_ignored_with_lateral_extraction`: Both concern Babylon.js RootMotionClip options.; `pairs_with` `ch_root_motion_crossfade_drift`: Both concern root motion playback.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/Animations/rootMotion.ts), [2](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/Animations/animationGroup.pure.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

## Wave 56: Challenge Playbook & Micro-Insights

Added by Wave 56 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### glTF-Transform Meshopt compression distorts boolean or byte-aligned animation data (`fm_gltf_transform56_meshopt_distorts_unaligned_animation_data`)
- **Platforms / Engine / Language:** web, pc | `web` | js_ts
- **Symptom:** After Meshopt compression, animation data stored as 1-byte values plays back distorted.
- **Root cause:** Meshopt encoding assumed a 4-byte stride, but boolean animation data is 1-byte aligned and animation accessors never use byte stride (donmccurdy/glTF-Transform pull request #1887).
- **Fix:** Use a glTF-Transform build that includes pull request #1887, merged after v4.5.1 and not in that release. It skips Meshopt compression for animation data and accessors that are not 4-byte aligned.
- **Trade-off:** Skipped accessors stay uncompressed, so the file is slightly larger.
- **Self-check (build):** Compress a GLB with boolean animation output using Meshopt, decompress it, and compare animation samples with the original. Pass when: Animation samples match the original exactly.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/donmccurdy/glTF-Transform/pull/1887)
- **Attribution:** glTF-Transform source, issues and pull requests, licensed MIT; content paraphrased
