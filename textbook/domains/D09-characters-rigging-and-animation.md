# D09 — Characters, Rigging & Animation

> **Scope:** Visually consistent characters across outfits and poses, clean skin weights, grounded locomotion without foot sliding, and verified hand/prop contact.

## 1. Subdomains
- **Character Reference Sheets:** create an original or CC0 **three-view turnaround** (front/side/back) + outfit breakdown + locked color palette before generating variants or modeling.
- **Identity Consistency Testing:** test stability by generating 10 variants / swapping outfits on one fixed face and zooming into hands, eyes, and accessories.
- **Rigging & Auto-Skinning:** clean bone hierarchy, deformation checks on extreme poses (squat, reach, twist).
- **Locomotion & Contact:** world-space foot-sliding check (planted foot stays pinned to ground) and hand-to-prop contact check.

## 2. Smart Defaults (Silent)
- Reject any third-party character gallery with unclear image rights or adult content (e.g., `anhao/ai-pose-gallery-zh` is explicitly rejected for kid-safety and non-MIT third-party images).
- Always run extreme-pose deformation and foot-slide checks before shipping a new rig or walk cycle.

## 3. Verified AI / Superintelligence Integrations
- **3D Auto-Rigging:** `VAST-AI-Research/UniRig` (MIT, CUDA GPU required; always run deformation check).
- **2D Skeletal Animation:** `jaisurya-dev-art/rigby2d` (MIT/Apache-2.0, auto-rigs layered PSDs).
- **Hand Animation:** `kevintngo/handcraft` (MIT, 64 60-fps hand animations to retarget).

## 4. Failure Modes & Trade-Offs
- **Identity drift across character variants (`fm_character_identity_drift`):** solved by turnaround reference sheet + consistency check.
- **Foot sliding (`fm_foot_sliding`):** locomotion speed and animation stride length out of sync.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_character_consistency`, `qr_rig_animation_check` (Triggers A, B, C).
- **Detailed References:** [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md)
