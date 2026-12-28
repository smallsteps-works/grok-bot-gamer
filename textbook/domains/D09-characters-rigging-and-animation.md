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

## 3. Verified AI / Superintelligence Integrations
- **3D Auto-Rigging:** `VAST-AI-Research/UniRig` (MIT, CUDA GPU required; always run deformation check).
- **2D Skeletal Animation:** `jaisurya-dev-art/rigby2d` (MIT/Apache-2.0, auto-rigs layered PSDs).
- **Hand Animation:** `kevintngo/handcraft` (MIT, 64 60-fps hand animations to retarget).
- **Deterministic Locomotion & Ground-Contact Verifier:** `na-bey/gait-motion` (MIT, zero-dependency Python 3.10+) — generates 27-joint `walk`/`run`/`mix` Blender BVH files plus knee-angle and ground-contact (`lowest_cm`) CSV verification tables.
- **Rejected for Code Reuse (No License):** `gokayfem/conceptual-smooth-rigging` has no license (`NONE`) — do not copy code; keep only the general practice of extreme-pose deformation and planted-hand parkour checks. `patch.gg/blendi/motion-lab` uses dual `MIT / LicenseRef-Patch` terms — verify `LicenseRef-Patch` before commercial asset reuse.
- **Offline Cloth and Soft-Body Bakes with Physika (§6.17):** [Physika](https://github.com/voyager-so/physika) (engine MIT or Apache-2.0; Blender add-on GPL-3.0-or-later, offline editor use only) bakes cloth, soft bodies, and destruction ahead of time. Export rigid bakes as GLB, deforming cloth as vertex animation textures, or short cloth clips as morph-target GLBs. Not realtime; needs a supported NVIDIA or Apple-chip GPU ([CROSS_ENGINE §6.17](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#617-physika-offline-cloth-and-soft-body-bakes-and-the-3dworldbuilding-staged-blender-world-workflow-vetted-december-28-2026)).

## 4. Failure Modes & Trade-Offs
- **Identity drift across character variants (`fm_character_identity_drift`):** solved by turnaround reference sheet + consistency check.
- **Foot sliding (`fm_foot_sliding`):** locomotion speed and animation stride length out of sync.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_character_consistency`, `qr_rig_animation_check` (Triggers A, B, C).
- **Detailed References:** [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md)
