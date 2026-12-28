# D07 — Levels, Worlds & Procedural Generation

> **Scope:** Readable greybox spaces, terrain, skies, cohesive lighting moods, and world props placed with visual purpose.

## 1. Subdomains
- **Greybox Sightlines & Flow:** clear landmarks, spawn framing, leading lines, and collision margins tested before art pass.
- **Terrain, Sky & Atmosphere:** clipmap terrain, day/night sky cycles, atmospheric perspective for distance readability.
- **Reasoned Set Dressing:** foliage, props, and wear belong where physics/ecology puts them (reeds by water, moss in shade, wear on paths) — never uniform random scatter.
- **Procedural & Reconstructed Worlds:** seeded dungeon/track generators and real-world scale reconstruction.

## 2. Smart Defaults (Silent)
- Every asset source in a scene must share **one unified lighting mood** (palette, sun angle, fog, exposure) — never mix five clashing lighting setups.
- Test edge-case routes (diagonal wall-walks, corner wedges, jump gaps, locked-goal retries) during greybox.

## 3. Verified AI / Superintelligence Integrations
- **Godot World Pair:** `TokisanGames/Terrain3D` (MIT) + `TokisanGames/Sky3D` (MIT atmospheric day/night cycle).
- **Real-World Reconstruction:** `TiElixir/blender-anything` (MIT) for rebuilding filmed real-world spaces in Blender at scale (verify scale independently).
- **2D Tilemaps:** `LDtk` + `godot-ldtk-importer` / `YATI` (MIT).
- **Road and prop placement add-ons (§6.16):** optional MIT Godot tools: [Godot Road Generator](https://github.com/TheDuckCow/godot-road-generator) for editable 3D roads, intersections, and lane traffic (Godot 4.4+, not feature complete), and [ProtonScatter](https://github.com/HungryProton/scatter) (`main`, Godot 4) for procedural prop, grass, and tree placement. Use ProtonScatter's shapes, negative shapes, and masks so placement still follows Reasoned Set Dressing ([CROSS_ENGINE §6.16](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#616-godot-road-generator-protonscatter-gdevelop-a-frame-and-renpy-plus-webcam-steering-and-push--kill--leave-alone-notes-vetted-december-28-2026)).
- **Staged Blender World Building (§6.17):** optional [3DWorldBuilding.skill](https://github.com/Newzil-git/3DWorldBuilding.skill) (MIT; keep its attribution notice) builds one small representative sample first, then checks layout in Workbench, look in EEVEE, and final lighting in Cycles, with approval before scaling up. Offline environment art and pre-rendered backdrops only; decimate and bake before engine import ([CROSS_ENGINE §6.17](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#617-physika-offline-cloth-and-soft-body-bakes-and-the-3dworldbuilding-staged-blender-world-workflow-vetted-december-28-2026)).

## 4. Failure Modes & Trade-Offs
- **Lighting mismatch across asset sources (`fm_lighting_mismatch`):** combining free packs from different authors without a shared lighting/material pass makes the world look pasted together.
- **Scale & collision drift:** always verify player height vs. doorways and jump arcs in greybox.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_genre_stack`, `qr_visual_polish` (Triggers A & B).
- **Detailed References:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md) · [ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md)
