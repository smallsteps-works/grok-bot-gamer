# D13 — Performance & Platform Optimization

> **Scope:** Smooth frame rates on phones, tablets, and laptops by baking procedural materials, controlling draw calls, and budgeting expensive visual effects.

## 1. Subdomains
- **Frame Budgets:** 60 FPS desktop target; smooth 30–60 FPS on mid-tier mobile devices without thermal throttling.
- **Bake-and-Budget Pipeline:** author 3D assets with editable split parts and procedural wear layers, then **bake procedural materials into textures** and merge/atlas runtime parts to control material count and **draw calls**.
- **Alpha Overdraw & Expensive Effects:** budget planar reflections (double scene render), volumetric fog, and layered alpha particles (rain/smoke/telegraphs).
- **Crowd & Stress Profiling:** test with many simultaneous characters/instances on screen using frame inspection before calling a build done.

## 2. Smart Defaults (Silent)
- Run the **Integration Gate** on multi-repo builds: check frame budget on target device, recoil/hit-stop feel, and unified lighting mood together.
- Disable or downscale planar reflections and heavy DoF on mobile quality tiers.
- **Question Benchmarks (Protocol 16):** distrust FPS or load-time claims from other hardware, empty scenes, or dummy renderers; measure on the target device with a realistic crowd/stress scene.

## 3. Verified AI / Superintelligence Integrations
- **Automated Frame & Draw-Call Checks:** engine profiler captures + Playwright FPS smoke tests for WebGL.
- **Texture Baking, glTF Compression & LOD Automation:** Blender agent skills for baking procedural nodes to PBR maps before export + `donmccurdy/glTF-Transform` (MIT) for Draco/Meshopt/KTX2/WebP asset compression and pruning.
- **Hybrid Sparse Distance Fields (VR/URP Research Pattern):** baking dense repeated static geometry into shared sparse distance fields, ray-marching distant instances, and restoring near meshes (e.g., Reef Strata v0.7 cutting desktop test tris 5.5M → 300K for Quest 3 URP) — **always profile on the actual target mobile/VR GPU**, because lower vertex/mesh counts trade off against extra fragment/compute tracing cost.
- **Blender Scene-Health Metrics (§6.17):** before scaling a Blender world, record polygon count, shared mesh datablocks (instancing), orphan datablocks, largest texture, missing images, and uncached simulation modifiers, and keep measured numbers separate from estimates ([CROSS_ENGINE §6.17](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#617-physika-offline-cloth-and-soft-body-bakes-and-the-3dworldbuilding-staged-blender-world-workflow-vetted-december-28-2026)).

## 4. Failure Modes & Trade-Offs
- **Draw-call explosion (`fm_draw_call_explosion`):** importing unmerged multi-part assets with separate materials per part.
- **Alpha-overdraw frame drop (`fm_alpha_overdraw_drop`):** overlapping transparent VFX layers choking mobile fill-rate.
- **Mesh Reduction ↔ SDF Shader/Compute Cost (`fm_sdf_shader_cost_shift`):** distance-field ray-marching cuts triangle counts dramatically but adds GPU fragment/compute work; never ship without on-device GPU profiling.
- **Visual Fidelity ↔ Mobile Frame Budget:** every added post-process or reflection must justify its ms cost.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_performance`, `qr_playtest_ready` (Triggers B & C).
- **Detailed References:** [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [ROBLOX_LIFECYCLE_OUTLINE.md](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md) · [GENERAL_GAMING_LIFECYCLE.md](../../lifecycle/GENERAL_GAMING_LIFECYCLE.md)
