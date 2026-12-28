# D08 — Art: 2D, 3D, Materials & Lighting

> **Scope:** Commercial-safe asset reuse first, editable multi-part 3D/2D pipelines, causal surface wear, and named-technique visual polish.

## 1. Subdomains
- **Reuse-First CC0 / MIT Libraries:** Kenney, KayKit, Quaternius, Poly Haven, Tabler Icons, Game-Icons, Nieobie SVG pack.
- **2D Sprites & Pixel Art:** palette-locked sprites, layered PSD rigs, clean tilemaps.
- **3D Modeling, Editable Parts & Retopo:** build assets as **separately editable named parts** (housing, joints, arms) for easy iteration, then merge/atlas and bake procedural materials for runtime.
- **Causal Surface Wear & PBR:** give wear a physical cause — separate masks for **edge wear, cavity grime, oxidation, scratches, and dust** (contact points wear, sheltered joints collect dust).
- **Named-Technique Visual Polish (§6.9):** translate vague asks (*"make it realistic / pop"*) into concrete techniques — volumetric lighting, PBR roughness/metallic/normal maps, planar reflections, atmospheric perspective, and cinematic DoF (cutscenes/menus only) — changed **one technique at a time** with A/B verification.

## 2. Smart Defaults (Silent)
- Inspect 3D assets from multiple angles + clay render before approving.
- Never apply realism techniques blindly to stylized/blocky/cartoon games; match the chosen art style.
- Bake procedural shaders into textures before importing into game engines; verify material/draw-call counts.
- **Question Asset-Tool Demos (Protocol 16):** judge generated or code-built 3D by whether it loads in the target engine, stays editable as separate parts, survives a second revision request, and holds FPS on the target device — not by one flattering render.

## 3. Verified AI / Superintelligence Integrations
- **glTF 2.0 Asset Optimization:** `donmccurdy/glTF-Transform` (MIT) — Draco/Meshopt compression, WebP/KTX2 textures, deduplication, and pruning for browser/cross-engine budgets.
- **Offline Procedural Worlds (Heavy Compute):** `princeton-vl/infinigen` (BSD-3-Clause) — Blender photorealistic procedural environment/prop generator; **offline asset-prep only** (must decimate & bake before runtime).
- **Offline Blender Viewport/MCP Plugin (Caveated GPL-3.0):** `scenario-labs/blender-plugin` (GPL-3.0) — offline Blender editor plugin only; never bundle into game runtime or proprietary code.
- **2D:** `0x0funky/agent-sprite-forge` (MIT), `xikhar/pixelcore` (MIT).
- **3D & Materials:** `gokayfem/image-to-sculpt` (MIT), `img2threejs/img2threejs` (Apache-2.0, editable procedural Three.js parts), `wgsxm/PartCrafter` (MIT, CUDA, image→multi-part meshes), `RodZill4/material-maker` (MIT, procedural PBR), `Bndrwe/bob` (MIT, optional agent modeler), `EL4CTEO/blender-skills` (MIT), `majidmanzarpour/blender-game-skills` (MIT), `digitalkeed/blender-agent-skills` (MIT).
- **Code-Built Hard-Surface Props (§6.10):** build mechanical/geometric props from code as named, parameterized, separately editable parts; optional [`elalish/manifold`](https://github.com/elalish/manifold) (Apache-2.0) for watertight booleans before export. Export as normal engine meshes — raw GPU shader demos (for example Apple Metal) are not a game runtime, and "0 KB of models" does not mean a low triangle count.
- **WebGL Post-Processing:** `pmndrs/postprocessing` (Zlib); optional `playcanvas/supersplat` (MIT) for reference/marketing scenes, `google/filament` (Apache-2.0) for glTF preview.

## 4. Failure Modes & Trade-Offs
- **Visual Polish ↔ Mobile FPS:** planar reflections and volumetrics cost frame time; scale down on phones.
- **Editable Split Parts ↔ Draw-Call Explosion (`fm_draw_call_explosion`):** split during authoring, merge/bake before shipping.
- **Invisible mesh after upload (`fm_invisible_mesh_upload`):** caught by Protocol 6 upload verification.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_reuse_asset`, `qr_visual_polish` (Triggers A, B, D).
- **Detailed References:** [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md)
