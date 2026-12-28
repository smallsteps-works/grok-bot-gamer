# D08 — Art: 2D, 3D, Materials & Lighting

> **Scope:** Commercial-safe asset reuse first, editable multi-part 3D/2D pipelines, causal surface wear, and named-technique visual polish.

## 1. Subdomains
- **Reuse-First CC0 / MIT Libraries:** Kenney, KayKit, Quaternius, Poly Haven, Tabler Icons, Game-Icons, Nieobie SVG pack, plus **SimReady GLB** (2,595 realistic NVIDIA props as `.glb`, **CC BY 4.0 — credit NVIDIA**). Alternates (§6.20): the official **NVIDIA SimReady USD** source (3,285 assets, including 857 not in the GLB conversion; CC BY 4.0; convert in Blender) and **USDCraft-Daily-10K** (10,000 synthetic soft everyday objects such as clothing, textiles, and plush toys; Apache-2.0).
- **Download the Model, Don't Code the Shape (§6.11):** when a game needs a 3D object, fetch a license-checked model file and tell the AI *"use this model to build it"* instead of generating every shape from code; code-built props (§6.10) are the fallback for simple hard-surface shapes no library covers.
- **2D Sprites & Pixel Art:** palette-locked sprites, layered PSD rigs, clean tilemaps.
- **3D Modeling, Editable Parts & Retopo:** build assets as **separately editable named parts** (housing, joints, arms) for easy iteration, then merge/atlas and bake procedural materials for runtime.
- **Causal Surface Wear & PBR:** give wear a physical cause — separate masks for **edge wear, cavity grime, oxidation, scratches, and dust** (contact points wear, sheltered joints collect dust).
- **Named-Technique Visual Polish (§6.9):** translate vague asks (*"make it realistic / pop"*) into concrete techniques — volumetric lighting, PBR roughness/metallic/normal maps, planar reflections, atmospheric perspective, and cinematic DoF (cutscenes/menus only) — changed **one technique at a time** with A/B verification.

## 2. Smart Defaults (Silent)
- Inspect 3D assets from multiple angles + clay render before approving.
- Never apply realism techniques blindly to stylized/blocky/cartoon games; match the chosen art style.
- Bake procedural shaders into textures before importing into game engines; verify material/draw-call counts.
- **SimReady GLB import (§6.11):** use the `engine/` `.glb` variant for Roblox/Godot/Unity/Unreal (the default `glb/` requires meshopt + WebP), decimate to the platform triangle budget (median SimReady model is ~28K triangles; Roblox `MeshPart` limit is 20,000), and record the CC BY 4.0 credit in `ASSET_LEDGER.md`.
- **Official SimReady USD and USDCraft alternates (§6.20):** if a realistic prop is missing from SimReady GLB, check the official `nvidia/simready-assets` USD folders and download only that folder; if the game needs soft items (clothes, bedding, bags, plush toys, cables), check USDCraft-Daily-10K. Convert USD to `.glb` in Blender, remove helper geometry, check scale and textures, decimate, and log licenses (CC BY 4.0 credit for SimReady; Apache-2.0 for USDCraft).
- **Quaternius license check (§6.11):** most packs are CC0, but the Bestiary – Dungeon Monsters and Characters – Fantasy Races kits use QAL v1.0 (commercial game use OK, no reselling the assets themselves); 14 packs offer only a free portion plus a paid Source version — use the free download and never buy without creator approval.
- **OpenGame GCD characters (§6.13):** a large library of rigged, animated characters that is free in commercial games but not redistributable; meshes are very heavy (median ~189K triangles), so decimate for tight budgets and prefer low-poly CC0 characters on Roblox.
- **Cell polish gate and new reuse sources (§6.15):** before copying the first area into later areas, run one polish pass that adds nothing new and fixes floating or intersecting objects, sliding feet, jitter, holes, seams, flickering, stuck spots, and slowdowns. New optional sources: Polygonal Mind CC0 GLB models via Open Source 3D Assets (991 stylized models), MakeHuman (exported bodies CC0; app AGPL-3.0), and MIT water references Clearwater (WebGL2 shallow water) and Tidewater (WebGPU ocean, heavy) ([CROSS_ENGINE §6.15](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#615-polish-one-complete-cell-then-multiply-it-waves-plain-words-feedback-and-parallel-copies-vetted-december-28-2026)).
- **Question Asset-Tool Demos (Protocol 16):** judge generated or code-built 3D by whether it loads in the target engine, stays editable as separate parts, survives a second revision request, and holds FPS on the target device — not by one flattering render.

## 3. Verified AI / Superintelligence Integrations
- **glTF 2.0 Asset Optimization:** `donmccurdy/glTF-Transform` (MIT) — Draco/Meshopt compression, WebP/KTX2 textures, deduplication, and pruning for browser/cross-engine budgets.
- **Offline Procedural Worlds (Heavy Compute):** `princeton-vl/infinigen` (BSD-3-Clause) — Blender photorealistic procedural environment/prop generator; **offline asset-prep only** (must decimate & bake before runtime).
- **Offline Blender Viewport/MCP Plugin (Caveated GPL-3.0):** `scenario-labs/blender-plugin` (GPL-3.0) — offline Blender editor plugin only; never bundle into game runtime or proprietary code.
- **2D:** `0x0funky/agent-sprite-forge` (MIT), `xikhar/pixelcore` (MIT), `selimagirel/OpenGameKit` (MIT code and procedural art; Onyx/Sky/Ruby reference sheets not redistributable — [CROSS_ENGINE §6.12](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md)).
- **3D & Materials:** `gokayfem/image-to-sculpt` (MIT), `img2threejs/img2threejs` (Apache-2.0, editable procedural Three.js parts), `wgsxm/PartCrafter` (MIT, CUDA, image→multi-part meshes), `RodZill4/material-maker` (MIT, procedural PBR), `Bndrwe/bob` (MIT, optional agent modeler), `EL4CTEO/blender-skills` (MIT), `majidmanzarpour/blender-game-skills` (MIT), `digitalkeed/blender-agent-skills` (MIT).
- **Code-Built Hard-Surface Props (§6.10):** build mechanical/geometric props from code as named, parameterized, separately editable parts; optional [`elalish/manifold`](https://github.com/elalish/manifold) (Apache-2.0) for watertight booleans before export. Export as normal engine meshes — raw GPU shader demos (for example Apple Metal) are not a game runtime, and "0 KB of models" does not mean a low triangle count.
- **WebGL Post-Processing:** `pmndrs/postprocessing` (Zlib); optional `playcanvas/supersplat` (MIT) for reference/marketing scenes, `google/filament` (Apache-2.0) for glTF preview.
- **Progressive Render Tiers for Blender Worlds (§6.17):** Workbench for layout and camera, EEVEE for materials and atmosphere, Cycles only after the EEVEE frame is approved; compare each revision with the last accepted baseline from fixed cameras, and use crop renders for fine detail ([CROSS_ENGINE §6.17](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#617-physika-offline-cloth-and-soft-body-bakes-and-the-3dworldbuilding-staged-blender-world-workflow-vetted-december-28-2026)).
- **Splats and menu backgrounds (§6.18):** `sparkjsdev/spark` (MIT) renders Gaussian splats mixed with meshes in Three.js (optional scanned or reference scenes; no built-in collision); `paper-design/shaders` (Apache-2.0) adds lightweight animated canvas backgrounds for menus and titles (pin the `0.0.x` version; respect reduced motion). [CROSS_ENGINE §6.18](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md##618-threejs-version-accurate-agent-skills-paper-shaders-spark-splat-rendering-and-model-viewer-previews-vetted-december-28-2026).

## 4. Failure Modes & Trade-Offs
- **Visual Polish ↔ Mobile FPS:** planar reflections and volumetrics cost frame time; scale down on phones.
- **Editable Split Parts ↔ Draw-Call Explosion (`fm_draw_call_explosion`):** split during authoring, merge/bake before shipping.
- **Invisible mesh after upload (`fm_invisible_mesh_upload`):** caught by Protocol 6 upload verification.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_reuse_asset`, `qr_visual_polish` (Triggers A, B, D).
- **Detailed References:** [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md)
