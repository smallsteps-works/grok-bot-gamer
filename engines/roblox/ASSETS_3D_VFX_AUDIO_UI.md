# Roblox Engine Pack — 3D Assets, Environments, Animation, VFX, Audio & UI

> **Engine Pack:** `engines/roblox/` (Phase 1)  
> **Applies to:** [Stages 5, 6, 7, 11](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md)  
> **Core Protocols Enforced:** [Protocol 3 (Asset Ledger), Protocol 5 (Playtest & Legibility Gate), Protocol 6 (Asset Upload-Status Check), Protocol 13 (CC0/MIT Licensing)](../../GAMING_BOT_OPERATING_MANUAL.md)

> **STABILITY-BEFORE-POLISH GATE:** Start no finesse or visual polish work until every glitch self-check passes (no script errors in the logs, no multiplayer desync, no save loss or corruption, input that works on every target device, and a frame-time and memory budget that is met). Only after that gate passes, apply the visual target: Roblox-compatible quality comparable to classic top-down action-adventure games, made with original art only and no third-party IP. Rerun the self-checks after each polish pass. Full rule: [Stability-Before-Polish Gate](../../GAMING_BOT_OPERATING_MANUAL.md#stability-before-polish-gate).

> **INDEPENDENT REVIEW (Protocol 27):** Keep the builder's self-checks. When a separate agent reviews or verifies the build, follow [Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md): blind it to the builder's reasoning and self-assessment, use a different verification route where possible, and base any fix on both views. Always apply before publishing, for compliance and for monetization; sample routine changes. For Roblox, compare a headless Lune test with a private Studio playtest, and compare server state with client state.

---

## 1. 3D Modeling, Rigging & Blender-to-Roblox Pipelines

### 1.1 Core Open-Source Modeling & Export Toolchain
| Tool / Repository | URL | License | Role in Roblox Pipeline |
|---|---|---|---|
| **Blender** (4.2+ / 5.x) | https://www.blender.org | GPL-2.0-or-later (output assets belong 100% to creator) | Primary free 3D modeling, UV unwrapping, PBR baking, rigging, and animation suite. |
| **Roblox Official Blender Plugin** | https://github.com/Roblox/roblox-blender-plugin | MIT | Official reference Blender add-on that uploads selected meshes/rigs directly from Blender to Roblox via Roblox Open Cloud API (no manual file-picker round-trips). Needs an Open Cloud API key — see [Creating a Roblox Open Cloud API Key (Verified Dec 2026 UI)](TOOLCHAIN_AND_MCP.md#54-creating-a-roblox-open-cloud-api-key-verified-dec-2026-ui). |
| **Angelo 3.0 / 3.2.1** (by `@juminoz`) | Surfaced via https://x.com/juminoz/status/2133797118527918484 | Open-source Blender fork | Community Blender 5.x fork bundling Substance-style 3D layer painting, GPU cloth/fracture/fluids, and a headless 3D server for automated asset pipelines. |
| **KINET Animator** (by `@Alosh3D`) | Surfaced via https://x.com/Alosh3D/status/2128490366840004829 | Free Roblox Studio plugin | Free animation plugin bringing live Blender EEVEE/Cycles rendering previews and 1-click `.blend` scene export directly inside Roblox Studio. |

### 1.2 Roblox 3D Technical Constraints (Verified from Roblox Creator Hub)
Every Grok Bot Gaming 3D prompt or Blender export script **must** enforce these hard platform rules (sources: [General Specifications](https://create.roblox.com/docs/art/modeling/specifications), [Texture Specifications](https://create.roblox.com/docs/art/modeling/texture-specifications), [Meshes](https://create.roblox.com/docs/parts/meshes), [CollisionFidelity](https://create.roblox.com/docs/en-us/reference/engine/enums/CollisionFidelity)):

- **Triangle Budget**: Individual `MeshPart` objects **cannot exceed 20,000 triangles** (avatar bodies, rigid accessories, and layered clothing have tighter UGC validation budgets). For beginners, aim for **500–5,000 tris** for props and **< 10,000 tris** for hero assets.
- **File Formats**: Export **glTF 2.0 (`.glb` / `.gltf`)** or **FBX (`.fbx`)** from Blender (glTF is preferred for modern PBR `SurfaceAppearance` auto-mapping and clean scale; OBJ works only for static unrigged meshes without vertex skinning).
- **Scale & Orientation**: Set Blender unit scale so **1 Roblox stud ≈ 0.28 meters** (or model at 1 Blender unit = 1 stud and set FBX/glTF export scale accordingly), apply all transforms (`Ctrl+A → All Transforms`), keep normals facing outward, and center the origin at the mesh base for easy placement.
- **Single Material per Mesh**: A single `MeshPart` supports **one material / one `SurfaceAppearance`**. Multi-material Blender objects should either be split by material on export (Roblox's 3D Importer imports them as a grouped `Model` of `MeshPart`s) or texture-baked into one UV atlas.
- **CollisionFidelity Rules** (`MeshPart.CollisionFidelity`):
  - `Box`: Bounding box — **default recommendation** for small props, foliage, coins, and decorative clutter (lowest physics cost).
  - `Hull`: Convex hull — good for solid convex props (rocks, vehicles, crates).
  - `Default`: Voxel-based convex-hull decomposition — fast but imprecise on doorways/cavities.
  - `PreciseConvexDecomposition`: Use **only** when players must walk inside/through a concave mesh (archways, tunnels, hollow rooms); never apply globally.
  - For purely visual meshes (leaves, trim, VFX meshes), set `CanCollide = false`, `CanTouch = false`, `CanQuery = false`.

### 1.3 Rigging, Character Animation & Procedural Movement
- **R15 vs. R6 vs. Custom Skinned Meshes**:
  - **R15** (15-part articulated rig) is the Roblox standard supporting layered clothing, facial animation, and the Animation Editor.
  - **R6** (6-part blocky rig) remains popular for classic obbies, retro games, and simpler combat hitboxes.
  - **Custom Rigs / Skinned Meshes**: Rig in Blender with an Armature using standard bone deformation weights, export as `.fbx` or `.glb`, and import via Studio's **3D Importer** (maps to `Bone` instances inside `MeshPart` for smooth mesh deformation).
- **Open-Source Procedural IK Movement**:
  - `@luaupawed` released a fully open-source **Procedural IK Movement System** for Roblox where character legs react dynamically to terrain without hand-keyed walk cycles (2,643 likes on X: https://x.com/luaupawed/status/2130161331781423120).
- **Rigged Character & Animation Packs, Official R15 Reference Rigs & Genre Kits**: Official Roblox R15 reference rigs, CC0 Quaternius Universal Animation Library and KayKit character packs, the Mixamo -> Blender -> R15 pipeline, and NPC pathfinding/behavior-tree modules are cataloged in [GENRE_KITS_AND_CHARACTERS.md](GENRE_KITS_AND_CHARACTERS.md).
- **Review Agent-Made Animations as a Frame Strip, Not Single Frames (technique, vetted December 28, 2026):** a studio's X Article on making 846 Roblox animations with an AI agent (52 likes, 107 bookmarks) reports that reviewing single still frames passed a sprint whose feet slid and whose limbs splayed when played. Switching the review to a **strip image showing all frames of the clip at once** let the agent find and fix those bugs itself. Prop errors still slipped through small strips (a backwards guitar, a ball passing through a leg, a bowstring on the far side, a spear that never left the hand), so each fix became a **script-checkable rule** (hand stays over the ball, blade leads the swing, arrow points forward on release, feet do not sink, loops line up, no pose jumps). Apply the same loop to any agent-authored R15/R6 or engine animation; see [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md §6.2](../CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#62-animation--character-checks). The article's free animation library is **not** added as a reusable asset: its download link and license were not verified.

### 1.4 Procedural Worldgen & Open-Source Studio Building Tools
| Tool / Repository | URL | License | What It Does |
|---|---|---|---|
| **Building Tools by F3X** | https://github.com/F3XTeam/RBX-Building-Tools | Open-source (GitHub) | Classic in-Studio and in-game precision building toolset (move, resize, rotate, surface, material, mesh, lighting). |
| **roblox-procedural-worlds** | https://github.com/Gzeu/roblox-procedural-worlds | Open-source (GitHub) | Collection of Luau procedural world generation systems for Roblox Studio — biomes, terrain, caves, and chunk-based generation using `math.noise()`. |
| **WorldLoader-Roblox-Plugin** | https://github.com/Klingaac/WorldLoader-Roblox-Plugin | Open-source (GitHub) | Studio plugin leveraging OpenStreetMap + elevation data to generate real-world terrain, buildings, roads, and railways in Roblox Studio. |
| **terrain-generator-roblox** | https://github.com/MrDragonYT/terrain-generator-roblox | Open-source (GitHub) | Open-source Roblox Studio Terrain Generator plugin source code. |
| **Roblox Built-in Terrain Generator** | https://create.roblox.com/docs/en-us/parts/terrain | Built-in | Native heightmap + colormap terrain import and procedural biome generation via `Terrain:FillBlock` / `WriteVoxels`. |
| **Local Reference-Image Overlay Plugin** (by `@ManuelCortesRBX`) | https://x.com/ManuelCortesRBX/status/2134588673848983889 | Free Studio plugin | Opens local PC reference images inside Studio (no asset upload needed) and projects them onto terrain to trace maps/layouts. |
| **Triangle Draw Plugin** (by `@Pharao13RBLX`) | https://x.com/Pharao13RBLX/status/2128242175011909789 | Studio plugin (launched free/paid) | Rapid low-poly triangle terrain and AutoFill creation inside Studio. |

---

## 2. Open-Source & CC0 3D, Texture, Skybox, Icon & Font Libraries

### 2.1 Verified Asset Libraries & Licenses

CC0 and MIT resources are the default suggestions. Offer resources with other license conditions through [Informed license choice](../../playbooks/informed-license-choice.md).
| Library | URL | Asset Types | License | Attribution Required? | Roblox Import Notes |
|---|---|---|---|---|---|
| **Kenney.nl** | https://kenney.nl/assets | 3D low-poly kits (`.glb`/`.fbx`), 2D UI sprites, icons, SFX | **CC0 1.0** | No | Gold standard for zero-experience beginners. Import `.glb` via Studio 3D Importer; low poly counts (< 2k tris) run great on mobile. |
| **Quaternius** | https://quaternius.com | Stylized 3D character, nature, dungeon, sci-fi, and city packs | **CC0 1.0** (82 of 84 packs); **QAL v1.0** for Bestiary – Dungeon Monsters Kit and Characters – Fantasy Races (commercial game use OK, but no reselling/redistributing the assets themselves) | No | Ready-to-use `.fbx`/`.glb` packs with clean color palettes; split multi-object packs in Blender before bulk upload. |
| **KayKit** | https://kaylousberg.itch.io | Stylized modular 3D packs (dungeons, characters, furniture, prototyping) | **CC0 1.0** | No | Modular grid-snapping pieces ideal for Roblox tycoons, RPGs, and simulators. |
| **Poly Pizza** | https://poly.pizza (API v1.1: https://poly.pizza/docs/api/v1.1) | Low-poly 3D models (`.glb`) | **Mixed: CC0 and CC-BY** | **CC0 by default** (or credit CC-BY authors in game description) | Offers a public API (`v1.1`) that a bot can query for CC0-only `.glb` props. |
| **Poly Haven** | https://polyhaven.com (License: https://polyhaven.com/license) | PBR textures, HDRIs/skyboxes, 3D models | **CC0 1.0** | No (do not scrape site; use their API/downloads) | Download 1K–2K PBR sets (Color, Normal, Roughness, Metalness) for `SurfaceAppearance`; convert HDRIs into 6-face cubemaps for Roblox `Sky`. |
| **ambientCG** | https://ambientcg.com | 2,000+ PBR material texture sets & HDRIs | **CC0 1.0** | No | Use OpenGL normal maps (`NormalGL`) for Roblox `SurfaceAppearance.NormalMap`; downscale to 512×512 or 1024×1024 before upload. |
| **OpenGameArt.org** | https://opengameart.org | 3D models, 2D sprites, textures, SFX, music | **Varies per asset** (CC0, CC-BY, GPL) | Depends on asset | Start with **CC0** for frictionless commercial Roblox use; GPL assets can be offered with informed choice, explaining their copyleft obligations. |
| **VSNHRY 33 Stylized 4K Skyboxes** | https://x.com/VSNHRY/status/2134294442706370660 | 33 stylized 4K Roblox skyboxes | **CC0** | No | Ready for Roblox `Lighting > Sky` (`SkyboxBk/Dn/Ft/Lf/Rt/Up`). |
| **moonspiid Pet & RNG UI Icons** | https://moonspiid.itch.io/roblox-pet-rng-icons-24-free-ui-icons-png-svg (via https://x.com/moonspiid/status/2132430905394466994) | 24 Roblox pet/RNG icons (coins, gems, eggs, chests, keys) in PNG 64/128/256 + SVG | **CC0** | No | Drop-in transparent PNGs for simulator/tycoon HUDs. |
| **SimReady GLB** (NVIDIA SimReady models, converted by `codepawl`) | https://huggingface.co/datasets/codepawl/simready-glb (viewer: https://huggingface.co/spaces/codepawl/simready-glb-viewer) | 2,595 realistic props (food, kitchenware, boxes, tools, engines, furniture) as `.glb` | **CC BY 4.0** | **Yes** — credit NVIDIA SimReady, link the source and license, note changes | Use the `engine/<asset>/<asset>.glb` variant (the default `glb/` requires meshopt + WebP). Median model ~28K triangles; decimate each `MeshPart` to **≤ 20,000 triangles** before upload. Best for realistic scenes; prefer low-poly CC0 kits for stylized/mobile games. See [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md §6.11](../CROSS_ENGINE_ASSETS_AND_PUBLISHING.md). |
| **OpenGame Game Character Database** | https://opengame.io/gcd | 2,375 rigged, animated characters (168 Mixamo animations), GLB and FBX | **Custom OpenGame GCD License** (not CC0) | No | Free inside games you sell, but do not redistribute the files or bundle them into packs or templates. Every character is 44,999–223,239 triangles (median ~189K), so all exceed the **20,000-triangle** `MeshPart` limit and need heavy decimation that can hurt rigging. Prefer CC0 Quaternius/KayKit characters for Roblox. See [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md §6.13](../CROSS_ENGINE_ASSETS_AND_PUBLISHING.md). |
| **Lucide Icons** | https://lucide.dev (License: https://lucide.dev/license) | 1,778+ clean 24×24 SVG icons | **ISC** | Keep license notice in repo/credits | Rasterize SVGs to white 128×128 or 256×256 PNGs so Roblox `ImageColor3` can tint them dynamically. |
| **Tabler Icons** | https://tabler.io/icons | 6,143+ crisp SVG icons | **MIT** | Keep license notice in repo/credits | Same white-PNG workflow for `ImageLabel` / `ImageButton`. |
| **Phosphor Icons** | https://phosphoricons.com | Flexible multi-weight icon family (Thin–Fill/Duotone) | **MIT** | Keep license notice in repo/credits | Great for stylized mobile-friendly game HUDs (use Bold/Fill weights for readability on small screens). |
| **Google Fonts & Roblox Fonts** | https://fonts.google.com / Roblox `Enum.Font` & Creator Store Fonts | UI typography | **SIL OFL / Apache-2.0** (Google Fonts) | No | Prefer Roblox's built-in `Font.fromEnum` / Creator Store font families (e.g., FredokaOne, Gotham/Montserrat, BuilderSans, LuckiestGuy, PressStart2P) to avoid uploading font sprite sheets. |
| **KayKit GitHub packs (Dungeon Remastered, City Builder Bits, Prototype Bits, Furniture Bits, Medieval Hexagon, Restaurant Bits)** | https://github.com/KayKit-Game-Assets/KayKit-Dungeon-Remastered-1.0 · https://github.com/KayKit-Game-Assets/KayKit-City-Builder-Bits-1.0 · https://github.com/KayKit-Game-Assets/KayKit-Prototype-Bits-1.0 · https://github.com/KayKit-Game-Assets/KayKit-Furniture-Bits-1.0 · https://github.com/KayKit-Game-Assets/KayKit-Medieval-Hexagon-Pack-1.0 · https://github.com/KayKit-Game-Assets/KayKit-Restaurant-Bits-1.0 | Stylized modular 3D props and buildings | **CC0** (each repo's `LICENSE.txt`) | No | Cloneable mirrors of the KayKit packs; Dungeon Remastered ships 203 `.glb` + 203 `.fbx` (+ `.obj`). README lists Roblox as a compatible engine. Import `.glb`/`.fbx` through the 3D Importer. |
| **Nieobie Game Icon Pack** | https://github.com/Nieobie/game-icon-pack | 800+ rounded-style SVG game icons (game, items, gear, nature, food, buildings, vehicles, UI, media, symbols) with `Icon_Catalog.json` (815 catalog entries) | **CC0-1.0** | No | Rasterize to white PNG (128/256 px) for tintable `ImageLabel` icons. |
| **game-icons.net** | https://github.com/game-icons/icons | 4,000+ SVG game icons by many artists | **CC BY 3.0** (some CC0) | **Yes** — credit the artist unless the icon is marked CC0 | Good fallback for weapons, spells, and status icons; keep an attribution list in game credits. |
| **free-for-creators (Meta-Directory)** | https://github.com/skyzhao1223/free-for-creators | 223 license-verified free resources (3D, SFX, music, icons, fonts) | Curated list with per-source license tags | Varies by source | Weekly CI link-checked directory useful as a bot reference index. |

### 2.2 Beginner-Proof Texture & Icon Import Rules
- **Texture Resolution Guidelines** (from [Roblox Texture Specifications](https://create.roblox.com/docs/art/modeling/texture-specifications)):
  - Roblox supports up to **4096×4096 (4K)** with automatic texture streaming, but resizing before upload saves memory on low-end mobile devices:
    - Small props (~5×5 studs): **256×256**
    - Medium props (~10×10 studs): **512×512**
    - Large hero objects (~20×20 studs): **1024×1024**
  - Supported upload formats: `.png`, `.jpg`, `.tga`, `.bmp`.
- **White-Alpha Icon Trick**: Always export UI icons as **pure white (`#FFFFFF`) on transparent PNG** so a single uploaded asset ID can be recolored to any theme via `ImageLabel.ImageColor3`.

---

## 3. VFX, Lighting, Shaders & "Game Juice"

### 3.1 Open-Source Roblox VFX, Motion & Game-Juice Libraries
| Module / Tool | URL | License | Key Capabilities |
|---|---|---|---|
| **Prisma** (3D Particle Library by `@spectralwiz`) | https://x.com/spectralwiz/status/2130110988250919295 | Open-source (Dec 2026) | High-performance 3D particle system handling thousands of particles @ 60 FPS; supports multiple instance types, `ViewportFrame`s, collisions, forces, spatial queries, and time-stepping. |
| **RbxCameraShaker** (by Stephen Leitnick) | https://github.com/Sleitnick/RbxCameraShaker | MIT | Port of Unity's EZ Camera Shake — adds instant impact/explosion/footstep camera shake presets (`Bump`, `Explosion`, `Earthquake`, `Handheld`) in 3 lines of Luau. |
| **BoatTween** (by `boatbomber`) | https://github.com/boatbeaker/BoatTween | MIT | Drop-in `TweenService` upgrade offering **32 easing styles** (vs. Roblox's built-in 11) with all 3 easing directions for snappy UI & VFX motion. |
| **RbxUtil** (by Stephen Leitnick) | https://github.com/Sleitnick/RbxUtil | MIT | Modular Wally packages including `Trove` (guaranteed cleanup of VFX/connections/instances), `Signal`, `Shake`, and `Timer`. |
| **NevermoreEngine** (by Quenty) | https://github.com/Quenty/NevermoreEngine | MIT | Production-grade Luau modules including physics-based `Spring` (smooth damped UI/camera/weapon sway) and `Maid`. |
| **FlipFX** (shared by `@LohanRBX`) | https://flipfx.app (X post + free `.rbxm` pack: https://x.com/LohanRBX/status/2128612595070357621) | Web tool + free Roblox VFX packs | Specialized VFX flipbook & particle texture generator built specifically for Roblox. |

### 3.2 Roblox Native VFX, PBR & Lighting Best Practices
- **PBR `SurfaceAppearance` (5 Maps Supported)**:
  - Per [Roblox PBR Textures Docs](https://create.roblox.com/docs/art/modeling/surface-appearance) and [SurfaceAppearance API](https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance), Roblox supports **5 PBR maps**: `ColorMap`, `NormalMap`, `RoughnessMap`, `MetalnessMap`, and **`EmissiveMaskContent`** (paired with `EmissiveStrength` and `EmissiveTint` for glowing sci-fi trims, lava cracks, and neon UI panels without spamming PointLights!).
  - **Pixel-Art Sharpness**: Set `ResampleMode = Enum.ResamplerMode.Pixelated` on `Decal`, `Texture`, or `SurfaceAppearance` to keep retro pixel art razor-sharp on 3D parts without manual upscaling (highlighted by `@Bond_Dev_`: https://x.com/Bond_Dev_/status/2127398492482191786).
- **ParticleEmitter Flipbooks**:
  - Per [Roblox Particle Emitters Docs](https://create.roblox.com/docs/effects/particle-emitters), `FlipbookLayout` supports `Grid2x2`, `Grid4x4`, `Grid8x8` (e.g., 1024×1024 image = 64 frames at 128×128 each), and `Custom`.
  - Pair with `FlipbookMode` (`Loop`, `OneShot`, `PingPong`, `Random`) and `LightEmission = 1` for additive fire/magic/energy bursts.
  - **Authoring option (vetted December 28, 2026):** [`HarukiExplorer/TsubuNova`](https://github.com/HarukiExplorer/TsubuNova) (MIT) exports fixed-view transparent PNG flipbook atlases with JSON frame timing; a 64-frame sheet maps to Roblox `Grid8x8`. Upload the PNG through the normal image path and keep it within mobile texture budgets. Details: [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md §6.12](../CROSS_ENGINE_ASSETS_AND_PUBLISHING.md).
- **Lighting & Atmosphere Presets**:
  - Set `Lighting.Technology = Enum.Technology.Future` (for realistic local light shadows and PBR specular highlights) or `ShadowMap` (for higher mobile FPS).
  - **Compatibility Lighting is sunset** (verified Dec 27, 2026 Studio modal: *"Migration from Compatibility to Voxel Lighting"*). Never leave `Lighting.Technology` unset or at `Compatibility`; Rojo/Lune-built `.rbxl` files must set `Voxel`, `ShadowMap`, or `Future` explicitly — see [Compatibility Lighting Is Sunset](TOOLCHAIN_AND_MCP.md#55-compatibility-lighting-is-sunset--set-lightingtechnology-in-rojolune-builds-verified-dec-2026).
  - Always add an `Atmosphere` child under `Lighting` (subtle `Density` 0.25–0.38, `Glare`, `Haze`) plus `BloomEffect` (low `Intensity` 0.2–0.5, high `Threshold` 1.2+) and `ColorCorrectionEffect` (slight `Saturation` +0.08 to +0.15, `Contrast` +0.05) — this single 3-instance stack instantly eliminates the "default Roblox gray look."
  - When a creator asks for a vague visual upgrade ("make it more realistic"), translate it into named techniques and apply them one at a time — see [Cross-Engine §6.9](../CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#69-name-the-technique-not-the-vibe-visual-polish-smart-defaults).
- **Community Open-Source VFX Releases on X (Dec 2026)**:
  - `@Zorgraxion` (417 likes): Free open-source Roblox VFX pack — https://x.com/Zorgraxion/status/2135241218057723956
  - `@aquifye_` (299 likes): Open-source VFX showcasing new Roblox beta particle properties — https://x.com/aquifye_/status/2130906832743145805
  - `@NiftyyD24` (82 likes): Free 21-effect starter pack (hits, slashes, explosions, coin/gem/egg bursts, portals, loot beams) — https://x.com/NiftyyD24/status/2136264630854963602

---

## 4. Audio, SFX & Music Pipelines

### 4.1 Open-Source & Royalty-Free Audio Sources
| Source / Tool | URL | License | Best For |
|---|---|---|---|
| **Kenney Game Audio** | https://kenney.nl/assets?q=audio | **CC0 1.0** | UI clicks, sci-fi blips, RPG impacts, footsteps, casino/coin jingles. |
| **Freesound.org** (CC0 filter) | https://freesound.org | Filter to **CC0** by default (site also hosts CC-BY/CC-BY-NC, which can be offered with informed choice) | Real-world foley, ambience, wind, crowds, doors, explosions. |
| **Sonniss GDC Game Audio Bundles** | https://sonniss.com/gameaudiogdc | **Royalty-free (Sonniss GDC License)** — commercial use allowed, no attribution required | Multi-gigabyte AAA-quality SFX bundles released free annually. |
| **OpenGameArt Audio** | https://opengameart.org/art-search-advanced?field_art_type_tid[]=12 | Varies (start with **CC0**; offer other licenses with informed choice) | Chiptune/orchestral looping BGM and retro SFX. |
| **jsfxr** (HTML5 port of sfxr) | https://github.com/grumdrig/jsfxr (and https://github.com/mneubrand/jsfxr) | **MIT / Unlicense** (generated WAVs are yours) | Instant procedural retro SFX (pickup/coin, laser, explosion, powerup, jump, hit/hurt, blip). |
| **jfxr** | https://github.com/ttencate/jfxr | **Apache-2.0** | Modern browser-based procedural game SFX synthesizer with clean WAV export. |
| **ChipTone** | https://sfbgames.itch.io/chiptone | Freeware (generated audio is royalty-free/CC0) | Visual sound-effect generator with multi-layer synthesis for stylized/cartoon SFX. |
| **Audacity** | https://www.audacityteam.org | **GPL-3.0** | Free open-source audio editor for trimming silence, fade-ins/outs, noise removal, and OGG/WAV export. |
| **LMMS** | https://lmms.io | **GPL-2.0** | Free open-source DAW for composing looping game soundtracks and chiptune/synth music. |
| **Soundza SoundKit** | https://github.com/soundza/soundkit (audio license: `LICENSE-AUDIO`; files hosted at https://soundza.com/soundkit) | **CC0 1.0** audio (repo code is MIT) | 225 non-AI CC0 sound effects + 25 CC0 music beds (whooshes, hits, risers, transitions, UI-style pops), each tagged with a hit point. Download the WAVs, then normalize with the FFmpeg command below before upload. |
| **FFmpeg CLI** | https://ffmpeg.org | **LGPL / GPL** | Automated batch pipeline for Grok Bot: trim leading silence, loudnorm to `-14 LUFS`, resample to `44.1/48 kHz`, convert to `.ogg` under 20 MB. |

Example automated `ffmpeg` normalization command for Roblox-ready SFX:
```bash
ffmpeg -i raw_sfx.wav -af "silenceremove=start_periods=1:start_threshold=-50dB,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -ac 1 -c:a libvorbis -q:a 5 sfx_roblox.ogg
```

### 4.2 Roblox Audio Upload Specs & Modern Audio API
Verified from [Roblox Audio Assets](https://create.roblox.com/docs/audio/assets) and [Audio Objects](https://create.roblox.com/docs/audio/objects):
- **Uploading via Open Cloud:** To upload audio through the Open Cloud Assets API (e.g. with Asphalt), create an API key with plain **`assets`** → **`asset`** `read` + `write`. Step-by-step: [Creating a Roblox Open Cloud API Key (Verified Dec 2026 UI)](TOOLCHAIN_AND_MCP.md#54-creating-a-roblox-open-cloud-api-key-verified-dec-2026-ui).
- **Upload Requirements**:
  - Single track/stream in **`.mp3`, `.ogg`, `.wav`, or `.flac`** format.
  - File size **< 20 MB**.
  - Duration **≤ 7 minutes**.
  - Sample rate **≤ 48 kHz**.
  - Channels: **Mono** (best for 3D spatialized SFX) or **Stereo 2.0 / 3.0 / 5.1 surround** (use Stereo for 2D UI & BGM).
- **Modern Audio API (Preferred for New Games) vs. Legacy `Sound`/`SoundGroup`**:
  - **Modern Graph**: `AudioPlayer` (loads asset ID) → `Wire` → `AudioEmitter` (3D virtual speaker on a `BasePart` or `Attachment`) → `AudioListener` → `AudioDeviceOutput`. Supports playing **one `AudioPlayer` out of multiple 3D `AudioEmitter` locations simultaneously**, plus real-time DSP nodes (`AudioFader`, `AudioEqualizer`, `AudioReverb`, `AudioPitchShifter`).
  - **Legacy `Sound` + `SoundGroup`**: Still widely used for simple beginner prototypes. Always route sounds into three `SoundGroup`s inside `SoundService` (`Music`, `SFX`, `UI`) so a single Settings slider controls volume cleanly.
  - **Game-Juice Audio Tip**: Randomize pitch slightly (`PlaybackSpeed = 0.92 + math.random() * 0.16`) on repeated SFX (footsteps, coin pickups, sword swings) so players never hear robotic repetition.

### 4.3 Built-In Studio Audio Debugging Tools (Announced Dec 11, 2026; resurfaced on X Dec 28, 2026)

Documented in the official creator docs [*Audio objects*](https://create.roblox.com/docs/audio/objects). Two built-in Studio plugins, Studio-only (nothing appears in the live game):

- **Audio Viewport Visualizations** — **Visualization Modes** menu (top right of the viewport) → **Audio** → **Show sources**; **Show inactive sources** also shows sources that are not playing. Works in edit and play mode. Each `Sound` and `AudioEmitter` gets a speaker icon colored by state: grey = not playing, green = playing, yellow = close to clipping, red = likely clipping. Overlapping icons cluster with a count; icons behind geometry fade. Selecting one source draws its rolloff range (`RollOffMinDistance`/`RollOffMaxDistance` for `Sound`, the distance-attenuation curve for `AudioEmitter`); **Zoom To (F)** frames a source even without a part.
- **Audio Activity Monitor** — **Window → Audio → Audio Activity Monitor**. A table of every playing audio instance with live volume bars and pause/lookback; Audio Wiring API outputs (`AudioEmitter`, `AudioDeviceOutput`) are listed first with sources (`AudioPlayer`, `AudioDeviceInput`) nested under them, including copies played via `Sound.PlayOnRemove` and `SoundService:PlayLocalSound()`.
- **Use in QA:** during a playtest, turn on Show sources to find misplaced, overlapping, or out-of-range 3D sounds, and check the monitor for yellow/red clipping or sounds that keep playing after they should stop.

---

## 5. UI/UX Component Libraries & Design-to-Roblox Tools

### 5.1 Open-Source Roblox UI Frameworks & Component Kits
| Library | URL | License | Paradigm & Best Use |
|---|---|---|---|
| **Fusion** | https://github.com/dphfox/Fusion (also reachable via `Elttob/Fusion`) | **MIT** | Reactive Luau state + declarative UI with built-in `Spring` and `Tween` animation primitives. Best balance of power and readability for indie/AI-assisted Roblox UI. |
| **OnyxUI** | https://github.com/loneka/onyx-ui | **MIT** | Dozens of typed, themeable, ready-to-use UI components (buttons, cards, modals, toggles, inputs) built on **Fusion**. Huge accelerator for beginners. |
| **Vide** | https://github.com/centau/vide | **MIT** | SolidJS-inspired reactive Luau UI library — fully Luau type-checked, lightweight, and fast. Actively praised by `#RobloxDev` devs on X (e.g., `@gooberl`: https://x.com/gooberl/status/2127174912963953076). |
| **React-Lua** | https://github.com/jsdotlua/react-lua | **MIT** | Roblox's official Luau port of React 17.x. Ideal for teams already familiar with React/TypeScript (especially paired with `roblox-ts`). |
| **Iris** | https://github.com/SirMallard/Iris | **MIT** | Immediate-mode GUI library modeled on Dear ImGui — unbeatable for **in-game debug menus, admin panels, economy tuners, and playtest visualizers**. |
| **Plasma** | https://github.com/matter-ecs/plasma | **MIT** | Declarative immediate-mode UI widget library (Wally: `matter-ecs/plasma`), great for ECS debuggers and quick developer tools. |
| **Stud UI Clean Roblox** | https://github.com/TemporaryLooker22/Stud-UI-Clean-Roblox | **MIT** | Agent skill + tested Luau kit (`StudUI.luau`, `StudMotion.luau`) for chunky 3D stud simulator UI: 3D buttons, reward windows, HUD tiles, product cards, bouncy open/close motion, design tokens, and 7 screen archetypes. Icon registry entries are `rbxassetid`s governed by Roblox Terms of Use. |
| **StudioComponents** | https://github.com/sircfenner/StudioComponents | **MIT** | React-Lua implementations of native Roblox Studio widgets (Checkboxes, Dropdowns, Buttons) for building custom **Studio plugins**. |

### 5.2 Design-to-Roblox & UI QA Tools (Surfaced on X)
- **Figma Importer Assistant (v2.1.0)** by `@iGottic` — Free Roblox Studio plugin with **Sync Mode** for one-click importing of Figma layouts and images directly into Roblox Studio (https://x.com/iGottic/status/2128962246529167391 and v1.2.0 Sync Mode announcement: https://x.com/iGottic/status/2130732484946272650).
- **UILint** by `@UILint` — Roblox UI scanner that flags bad scaling, overlapping elements, text overflow, invisible frames, and out-of-bounds buttons with one-click fixes (https://x.com/UILint/status/2134374315370086555).
- **Free 3D Animated Main Menu Template** by `@dXvinDEV` — Open/free main menu with 7 live gradient themes, 3D press buttons, SFX, and full Mobile/PC support (https://x.com/dXvinDEV/status/2131589015316857049).

### 5.3 Beginner-Proof Responsive UI Rules (PC + Mobile + Console)
Verified from [Roblox Size Modifiers & Constraints](https://create.roblox.com/docs/ui/size-modifiers), [AutomaticSize](https://create.roblox.com/docs/reference/engine/enums/AutomaticSize), and [UIFlexItem](https://create.roblox.com/docs/reference/engine/classes/UIFlexItem):
1. **Use Scale, Not Raw Offset, for Layout Positioning**: Use `UDim2.fromScale(x, y)` with `AnchorPoint` (`0.5, 0.5` for centered modals; `0, 1` for bottom-left HUDs) so elements stay anchored across 16:9 desktop, 19.5:9 mobile, and 4:3 tablets.
2. **Enforce Aspect Ratios**: Add a `UIAspectRatioConstraint` inside HUD cards, square inventory slots, and modals so buttons never stretch into pancakes on ultrawide or portrait screens.
3. **Auto-Size Text & Containers**: Use `AutomaticSize = Enum.AutomaticSize.XY` (or `X`/`Y`) + `UIPadding` on badges, tooltips, and localized buttons so translated text never clips.
4. **Flexbox-Style Layouts**: Use `UIListLayout` with `Wraps = true` and child `UIFlexItem` (`FlexMode = Enum.UIFlexMode.Fill`) for responsive bars, shop grids, and toolbars.
5. **Global Screen Scaling**: Attach a single `UIScale` on top-level `ScreenGui` containers driven by `ViewportSize` (or `UISizeConstraint` with `MinSize` / `MaxSize`) so mobile touch targets stay **≥ 44×44 px** and respect Roblox's topbar inset (`ScreenGui.SafeAreaCompatibility`).
6. **Console / Gamepad Ready**: Set `GuiObject.Selectable = true` on interactive buttons and ensure `GuiService.SelectedObject` focuses the primary button whenever a modal opens.

---

## 6. AI-Assisted & Procedural Asset Workflows on X

Roblox and indie developers on X are actively combining open-source MCP servers, Blender automation, and 3D generative models to go from concept image → game-ready Roblox asset in minutes:

| Workflow / Repository | URL | What It Enables for Grok Bot Gaming |
|---|---|---|
| **Blender MCP** (`ahujasid/mcp-for-blender`, formerly `ahujasid/blender-mcp`) | https://github.com/ahujasid/mcp-for-blender | Connects an AI agent directly to Blender over MCP to create, modify, decimate, UV-unwrap, apply PBR materials, and export `.glb`/`.fbx` meshes programmatically. **License:** **GPL-3.0 from v2.4.0** (MIT through v2.3.4). The desktop-tool license does not encumber exported `.glb`/`.fbx` meshes. |
| **Claude Roblox Blender Skill (Hunyuan3D)** | https://github.com/VynoxGames/claude-roblox-blender-skill-uiverse | Open-source agent skill specifically built for Roblox creators: takes a reference image → generates a 3D model via Hunyuan3D → cleans and **part-splits** it in Blender into a Roblox-ready model. |
| **Hunyuan3D Workbench (CLI / MCP)** | https://github.com/ABOOAI/hunyuan3d-workbench | Multi-view image upload, 3D model generation, task polling, auto-download, and Blender asset handoff via CLI/MCP. |
| **Tripo Official MCP** | https://github.com/Tripo-Developer/tripo-mcp | Official MCP server for Tripo3D text/image-to-3D generation; commonly paired with Blender MCP for automated retopology & export (see also community skill https://github.com/hiddentao/tripo3d-blender-skill). |
| **Scenario 3D OS Agent Skills** | https://github.com/scenario-labs/skills (surfaced by `@0xnicc0`: https://x.com/0xnicc0/status/2127409938540487091) | Open-source agent skills covering concept sketch → game-ready 3D asset, auto-rigging, and video-to-animation pipelines. |
| **Roqer (Roblox Studio Desktop Agent)** | Surfaced by `@cutetoxicguy`: https://x.com/cutetoxicguy/status/2129765340347245022 | Open-source desktop agent + Roblox Studio plugin that reads the currently selected object in Studio, edits the live place, and runs playtests automatically. |
| **awesome-gamedev-agent-skills** | Surfaced by `@cutetoxicguy`: https://x.com/cutetoxicguy/status/2125914974413345094 | Open-source router + 79 game-development skills across 12 engines for AI coding agents. |
| **roblox-animation (Code-Driven Skill)** | https://github.com/Clara-Vale-Studio/roblox-animation (surfaced by `@wendy7756`: https://x.com/wendy7756/status/2136139647495643295) | Open-source skill generating code-driven Roblox animations with voiceover, music, and captions. |

### Recommended "Zero-to-Asset" Quality Gate for AI-Generated 3D Models
Raw AI-generated meshes (Hunyuan3D / Tripo / Meshy) often fail Roblox performance or upload rules out of the box. Grok Bot Gaming should enforce a **4-step Blender cleanup pass** before Studio import:
1. **Decimate / Remesh** down to **< 5,000 tris** for props (strictly **< 20,000 tris** hard cap).
2. **Apply Transforms & Fix Pivot** (`Origin to Bottom Center`, `Scale = 1,1,1`).
3. **Bake / Resize PBR Textures** to **512×512** or **1024×1024** PNGs (`ColorMap`, `NormalMap`, `RoughnessMap`, `MetalnessMap`).
4. **Export `.glb`** and set `CollisionFidelity = Box` (or `Hull`) on import in Roblox Studio.

---

## 7. Notable X Threads, Creators & Open-Source Releases Found

All posts below were directly retrieved and verified from X during this sweep (December 2026):

| Creator | Date | Likes | Verified X Post URL | Concrete Takeaway |
|---|---|---|---|---|
| **`@luaupawed`** | 2026-12-08 | 2,643 | https://x.com/luaupawed/status/2130161331781423120 | Fully open-source **procedural IK leg movement** system for Roblox — instant AAA character grounding without hand-animating walk cycles. |
| **`@spectralwiz`** | 2026-12-08 | 1,901 | https://x.com/spectralwiz/status/2130110988250919295 | Open-source **Prisma 3D Particle Library** — thousands of 3D particles at 60 FPS with collisions, forces, spatial queries, and `ViewportFrame` support. |
| **`@Zorgraxion`** | 2026-12-22 | 417 | https://x.com/Zorgraxion/status/2135241218057723956 | Free open-source real-time Roblox VFX pack for study and reuse. |
| **`@Pharao13RBLX`** | 2026-12-02 | 365 | https://x.com/Pharao13RBLX/status/2128242175011909789 | **Triangle Draw** Studio plugin with AutoFill for fast low-poly custom terrain. |
| **`@aquifye_`** | 2026-12-10 | 299 | https://x.com/aquifye_/status/2130906832743145805 | Open-source Roblox VFX files demonstrating new beta `ParticleEmitter` properties. |
| **`@ManuelCortesRBX`** | 2026-12-20 | 288 | https://x.com/ManuelCortesRBX/status/2134588673848983889 | Studio plugin to open local PC reference images (no upload) and project them onto terrain for level-design tracing. |
| **`@juminoz`** | 2026-12-18 | 227 | https://x.com/juminoz/status/2133797118527918484 | **Angelo 3.0** open-source Blender fork with 3D layer painting, GPU cloth/fluids, and a headless 3D server. |
| **`@LohanRBX`** | 2026-12-03 | 186 | https://x.com/LohanRBX/status/2128612595070357621 | Free Roblox VFX `.rbxm` pack generated 100% with **FlipFX** (https://flipfx.app). |
| **`@NiftyyD24`** | 2026-12-25 | 82 | https://x.com/NiftyyD24/status/2136264630854963602 | Free 21-effect starter VFX pack (hits, slashes, coin/gem/egg bursts, portals, loot beams). |
| **`@iGottic`** | 2026-12-04 | 44 | https://x.com/iGottic/status/2128962246529167391 | **Figma Importer Assistant v2.1.0** (free plugin) + Sync Mode (https://x.com/iGottic/status/2130732484946272650) for one-click Figma-to-Studio UI & image imports. |
| **`@0xnicc0`** | 2026-11-30 | 45 | https://x.com/0xnicc0/status/2127409938540487091 | Highlights **Scenario 3D OS** open-source agent skills (`github.com/scenario-labs/skills`) for sketch-to-3D and auto-rigging. |
| **`@wendy7756`** | 2026-12-24 | 35 | https://x.com/wendy7756/status/2136139647495643295 | Open-source code-driven Roblox animation skill (`github.com/Clara-Vale-Studio/roblox-animation`). |
| **`@UILint`** | 2026-12-19 | 17 | https://x.com/UILint/status/2134374315370086555 | **UILint** — automated Roblox UI scanner for scaling, overlap, text overflow, and out-of-bounds bugs. |
| **`@Alosh3D`** | 2026-12-03 | 12 | https://x.com/Alosh3D/status/2128490366840004829 | **KINET Animator** — free Roblox Studio animation plugin with live Blender EEVEE/Cycles rendering & 1-click `.blend` export. |
| **`@dXvinDEV`** | 2026-12-12 | 12 | https://x.com/dXvinDEV/status/2131589015316857049 | Free 3D Animated Main Menu template with 7 gradient themes, SFX, and Mobile/PC support. |
| **`@VSNHRY`** | 2026-12-19 | 8 | https://x.com/VSNHRY/status/2134294442706370660 | 33 free **CC0** stylized 4K skyboxes built specifically for Roblox games. |
| **`@cutetoxicguy`** | 2026-12-07 | 7 | https://x.com/cutetoxicguy/status/2129765340347245022 | **Roqer** open-source Roblox Studio desktop agent + `awesome-gamedev-agent-skills` (https://x.com/cutetoxicguy/status/2125914974413345094). |
| **`@moonspiid`** | 2026-12-14 | 6 | https://x.com/moonspiid/status/2132430905394466994 | 24 free **CC0** Roblox pet & RNG UI icons (PNG 64/128/256 + SVG). |
| **`@Bond_Dev_`** | 2026-11-30 | 3 | https://x.com/Bond_Dev_/status/2127398492482191786 | Practical tip: `ResampleMode = Pixelated` on `Decal`, `Texture`, and `SurfaceAppearance` keeps pixel art crisp on 3D parts. |

---

## 8. Recommended "Starter Stack" for Grok Bot Gaming (Phase 1: Roblox)

For a brand-new creator with zero game-dev background, Grok Bot Gaming should default to this zero-cost, permissive-license asset & presentation stack:
- **3D Assets**: Kenney (CC0) + Quaternius (CC0) + KayKit (CC0) + Blender (GPL tool, CC0/owned output) + `Roblox/roblox-blender-plugin` (MIT).
- **Textures & Skyboxes**: Poly Haven (CC0) + ambientCG (CC0) + `SurfaceAppearance` (5 PBR maps including Emissive) + `@VSNHRY` CC0 4K skyboxes.
- **VFX & Juice**: `Sleitnick/RbxCameraShaker` (MIT) + `boatbeaker/BoatTween` (MIT) + `Sleitnick/RbxUtil` `Trove` (MIT) + Prisma 3D particles (`@spectralwiz`) + `Future` lighting + `Atmosphere`/`Bloom`/`ColorCorrection`.
- **Audio**: Kenney Audio (CC0) + Sonniss GDC bundles (Royalty-free) + `jsfxr`/`jfxr` for retro SFX + `ffmpeg` loudnorm CLI + Roblox `AudioPlayer`/`AudioEmitter` (or `SoundGroup`s for Music/SFX/UI).
- **UI/UX**: `dphfox/Fusion` (MIT) + `loneka/onyx-ui` (MIT) + `SirMallard/Iris` (MIT for debug panels) + Lucide (ISC) / Tabler (MIT) white-alpha PNG icons + Figma Importer Assistant (`@iGottic`) + responsive `UIScale`/`AutomaticSize`/`UIAspectRatioConstraint`/`UIFlexItem` rules.
- **AI & Procedural Acceleration**: `ahujasid/mcp-for-blender` (formerly `ahujasid/blender-mcp`; GPL-3.0 from v2.4.0, MIT through v2.3.4; exported meshes are not encumbered) + `VynoxGames/claude-roblox-blender-skill-uiverse` (with mandatory <5k–20k tri decimation gate) + `Gzeu/roblox-procedural-worlds` (`math.noise()`).

## Wave 37 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox skybox shows through terrain or distant terrain stays too sharp with a mismatched Atmosphere offset](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_atmosphere_offset_skybox_bleeds_through` ([D08 shard](../../ontology/shards/D08.jsonl)). Tune Atmosphere.Offset together with Atmosphere.Density: raise a too-low Offset when the skybox shows through, and lower a too-high Offset when distant scenery keeps too much detail. Self-check: Capture near, mid and far views of the same scene after changing Atmosphere.Offset or Density, and compare them with baseline images for sky-colored pixels inside solid terrain and for distant detail.
- **[Roblox texture import uses the wrong texture layout when a mesh has multiple or out-of-range UV sets](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_extra_uv_sets_or_tiled_uvs_lose_textures` ([D08 shard](../../ontology/shards/D08.jsonl)). Keep a single UV set per component and place all UVs within the 0:1 space before export; combine details into that atlas instead of relying on another UV set. Self-check: Inspect each exported mesh's UV data before import and assert that each component has exactly one UV set and that all U and V values are between 0 and 1.
- **[Roblox layered mesh deforms incorrectly when its cage UVs do not match the target](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_cage_layer_mismatched_uvs_deform_wrong` ([D08 shard](../../ontology/shards/D08.jsonl)). Give every layered mesh and its target the same cage UV layout. After setting up a cage, do not add or delete its vertices or change its UVs; if those changed, restore the original cage topology and UVs. Self-check: Compare cage vertex counts and UV layouts of the target and each layer before export, then import and assert that the layered mesh fits the target surface.

## Wave 38 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A Roblox blur or color effect meant for everyone shows only for one player, or a personal effect shows for everyone](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_camera_post_processing_shows_only_to_local_player` ([D08 shard](../../ontology/shards/D08.jsonl)). Choose the parent by who should see the effect. Parent effects that every player should see to the Lighting service, created on the server or on each client. Parent effects that only one player should see to that player's CurrentCamera from a LocalScript. Self-check: In a two-client Studio playtest, enable the effect and capture both clients' views. Check the effect's parent with a script that logs effect.Parent.
- **[A Roblox ParticleEmitter set to Sphere or Cylinder emits in the wrong shape when it sits on an Attachment](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_particle_sphere_cylinder_shape_wrong_on_attachment` ([D08 shard](../../ontology/shards/D08.jsonl)). Parent the Sphere or Cylinder emitter to a BasePart instead of an Attachment. If the effect must follow a point on the part, move the part or use an emitter shape that works on attachments. Self-check: Scan the place for ParticleEmitter instances whose Parent is an Attachment and whose Shape is Enum.ParticleEmitterShape.Sphere or Cylinder, and list their paths.
- **[Roblox flipbook particle effects disappear on older phones](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_flipbook_particles_deactivated_on_low_memory_clients` ([D08 shard](../../ontology/shards/D08.jsonl)). Reduce flipbook memory use: use fewer unique animated particle effects, reuse flipbook textures instead of unique ones, and choose smaller texture resolutions. Make sure gameplay does not depend on seeing a flipbook. Self-check: Count unique flipbook textures in the place and record their resolutions. Run the game in the Studio device emulator on a low-end phone preset and check that important effects still appear or have a fallback.

## Wave 39 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox flipbook particles show slivers or smears of neighboring frames, worse at a distance](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_flipbook_frames_bleed_without_spacing` ([D08 shard](../../ontology/shards/D08.jsonl)). Add transparent spacing between each frame of the flipbook texture. The Roblox particle emitter docs say to include spacing between particle frames, and that mip filtering might require even more spacing. Then set FlipbookLayout to the matching grid (Grid2x2, Grid4x4, Grid8x8, or Custom with FlipbookSizeX and FlipbookSizeY). Self-check: Play the effect in a test place, capture particles close to the camera and far away, and check frame edges for pixels from neighboring frames.
- **[Changing a Roblox SurfaceGui or BillboardGui Brightness does nothing](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_surfacegui_brightness_no_effect` ([D08 shard](../../ontology/shards/D08.jsonl)). Check the conditions that disable Brightness. Brightness scales the container's light when LightInfluence is 0. When either LightInfluence is 1 or AlwaysOnTop is true, Brightness has no effect and is inaccessible in Studio. Set LightInfluence to 0 and AlwaysOnTop to false so Brightness can be edited in Studio and applied at runtime, or adjust the look with the UI colors instead. Self-check: In a playtest, set Brightness to a high value and capture the GUI with LightInfluence 0 and AlwaysOnTop false, then with each disabling setting.
- **[A Roblox ViewportFrame preview shifts or breaks when a script moves the objects inside it to change the view](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_viewportframe_view_changed_by_moving_objects` ([D08 shard](../../ontology/shards/D08.jsonl)). Change the view by updating the camera assigned to ViewportFrame.CurrentCamera, not the objects inside the view. If the object should also stay in the world, parent a duplicate to the ViewportFrame. Self-check: Run the preview rotation in a playtest and compare captures; log the camera CFrame and the model pivot before and after.

## Wave 40 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Changing Lighting.OutdoorAmbient does not change the Roblox scene lighting](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_outdoorambient_ignored_when_globalshadows_off` ([D08 shard](../../ontology/shards/D08.jsonl)). When Lighting.GlobalShadows is false, shadows are not drawn and no distinction is made between indoor and outdoor areas; OutdoorAmbient is ignored and Ambient is applied everywhere. Enable GlobalShadows if OutdoorAmbient should apply. Also, the effective OutdoorAmbient is clamped to be at least Ambient in each channel, so if a channel of Ambient exceeds the same channel of OutdoorAmbient, Ambient begins to apply to outdoor areas. OutdoorAmbient defaults to [127, 127, 127]. Self-check: Toggle GlobalShadows and change OutdoorAmbient, capturing a screenshot each time. Assert outdoor areas change only when GlobalShadows is on.
- **[A Roblox Beam does not show all of its color or transparency keypoints](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_beam_segments_too_few_for_color_keypoints` ([D08 shard](../../ontology/shards/D08.jsonl)). A Beam is made of straight segments, with Segments defaulting to 10. Each segment can only show a transition between two colors or transparencies, so the beam needs at least n-1 segments to display correctly, where n is the number of keypoints in its Color and Transparency. Raise Segments when adding keypoints. Self-check: Count keypoints in the Beam's Color and Transparency sequences and compare with Segments. Assert Segments is at least n-1 for the larger count, and capture the beam to check the bands.
- **[Changing Roblox ParticleEmitter Rotation or RotSpeed does not turn particles already on screen](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_particle_rotation_change_affects_only_new_particles` ([D08 shard](../../ontology/shards/D08.jsonl)). ParticleEmitter.Rotation sets the rotation range in degrees for newly emitted particles, and RotSpeed sets a random angular speed chosen upon emission. Changes to either affect only new particles; existing particles keep the rotation they were emitted with. Plan rotation changes before emission, or clear and re-emit if existing particles must change. Particles with very high angular speeds can appear to rotate slower or not at all, because rotation is sampled at the render rate. Self-check: Emit particles, change Rotation and RotSpeed, and capture frames. Assert existing particles keep their rotation and new particles use the new values.
- **[Cleanup or follow-up code waiting on Roblox Sound.Ended never runs](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_sound_ended_not_fired_for_looped_or_stopped_sounds` ([D08 shard](../../ontology/shards/D08.jsonl)). Sound.Ended does not fire for sounds with Looped true, and does not fire when the sound is stopped before playback completes. Use Sound.Stopped for sounds stopped with Sound:Stop(). Destroying a sound while it is playing does not fire Stopped. For looped sounds, end them explicitly and use Stopped or your own state. Self-check: Play a looped sound, a sound stopped early, and a sound that finishes, and record which events fire.
- **[Roblox highlights stop appearing even though many Highlight instances are disabled](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_disabled_highlights_still_use_slots` ([D08 shard](../../ontology/shards/D08.jsonl)). The Highlight.Enabled reference says disabling a highlight does not affect performance, but disabled Highlight instances still take one of the 255 available slots, and a highlight that will stay disabled should be deleted rather than disabled. Count all Highlight instances, not only enabled ones, and destroy or reuse highlights that are no longer needed. This adds to the existing advice to pool highlights and toggle them instead of recreating them: a pool is fine while the total stays under the limit. Self-check: Count all Highlight instances in the client, enabled and disabled, during a session with many hints. Assert the total stays below 255.

## Wave 41 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox metal surfaces look flat because environment specular reflection is turned off](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_metalness_map_inert_without_environment_specular` ([D08 shard](../../ontology/shards/D08.jsonl)). Set Lighting.EnvironmentSpecularScale and Lighting.EnvironmentDiffuseScale to 1 for realistic reflections, leaving the original metalness map in place. Use mostly black or white metalness values, keeping in-between values for dirt or grime over metal. Self-check: In a Studio test, scan SurfaceAppearance instances whose MetalnessMapContent is non-empty (MetalnessMap requires PluginSecurity, whereas MetalnessMapContent is readable at runtime) and flag any when Lighting.EnvironmentSpecularScale is 0; render one metal and one non-metal test part side by side.
- **[Changing a Roblox Decal color does not give the chosen color](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_decal_color_tint_cannot_recolor_dark_image` ([D08 shard](../../ontology/shards/D08.jsonl)). Upload a white version of any decal art that must change color, preserving the shape in its transparency, and then set Decal.Color3 to the desired tint. For decals that should not change, author the final colors into the image. Self-check: Keep a manifest of decals whose Color3 changes at runtime; check that each base image's visible pixels are white, then apply two distinct tints and sample the rendered result.
- **[A Roblox script cannot swap a MeshPart's mesh by assigning its mesh property](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_meshpart_mesh_change_requires_applymesh` ([D08 shard](../../ontology/shards/D08.jsonl)). Prepare a second MeshPart with the target mesh, or create one with AssetService:CreateMeshPartAsync(), and call MeshPart:ApplyMesh() with that source part. ApplyMesh copies the mesh, texture, and render and collision fidelity together. Self-check: Swap an object's mesh at runtime, then assert that MeshContent matches the source and that a raycast or collision test hits the new shape and passes through areas the new shape no longer covers.
- **[Roblox brick or plank images stretch when a part is resized](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_resized_part_stretches_decal_use_texture` ([D08 shard](../../ontology/shards/D08.jsonl)). Use a Texture for repeating materials and set Texture.StudsPerTileU and Texture.StudsPerTileV to the desired tile size, keeping those values above zero. Keep Decal for single images such as logos. Self-check: Resize a test part to twice its length once with a Decal and once with a Texture, and compare the pixel spacing of the pattern in screenshots.

## Wave 42 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox SpecialMesh changes how a part looks but not how it collides](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_specialmesh_keeps_part_collision` ([D08 shard](../../ontology/shards/D08.jsonl)). Use a MeshPart when collision should follow the mesh, and set its CollisionFidelity in Studio (it cannot be read or set by scripts at runtime); or resize or reshape the underlying part, or add invisible collision parts, to match the SpecialMesh shape. Self-check: In a Studio test, find SpecialMesh children whose visual bounds differ from the parent part size, and walk a character over them.
- **[Roblox particles disappear sooner than the Lifetime value set](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_particle_lifetime_capped_at_20_seconds` ([D08 shard](../../ontology/shards/D08.jsonl)). Design long-lived effects within 20 seconds, or re-emit particles to keep an effect going; do not rely on Lifetime above 20. Self-check: Scan ParticleEmitter instances and flag any whose Lifetime maximum is above 20.

## Wave 44 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Changing Roblox Sky.StarCount does not show stars when celestial bodies are hidden](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_sky_stars_hidden_when_celestial_bodies_disabled` ([D08 shard](../../ontology/shards/D08.jsonl)). Set Sky.CelestialBodiesShown to true before adjusting Sky.StarCount. If the sun or moon must remain hidden, keep in mind that disabling celestial bodies also hides procedural stars; use skybox imagery for stars in that case. Self-check: In a night-time play test, render a Sky with CelestialBodiesShown false and then true, keeping StarCount above zero, and compare the captured frames.
- **[Roblox Lighting.LightingChanged does not notify scripts when shadows or fog change](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_lighting_changed_misses_shadow_and_fog_changes` ([D08 shard](../../ontology/shards/D08.jsonl)). Connect to Lighting:GetPropertyChangedSignal() for each of GlobalShadows, FogColor, FogStart and FogEnd, or use the general Changed signal, and read the current values in the handler. Self-check: Connect separate listeners to LightingChanged and to GetPropertyChangedSignal for each shadow and fog property, change each property once, and compare the event counts.
- **[Roblox union smoothing leaves hard edges between different materials or colors](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_union_smoothing_stops_at_material_or_color_boundary` ([D08 shard](../../ontology/shards/D08.jsonl)). Give adjacent parts of the union the same material and color where the surface should look continuous. The documentation says values between 30 and 70 degrees usually produce a good result. If the color boundary and a smooth surface are both required, use a mesh with authored normals. Self-check: Build three unions from the same curved parts: one with matching colors and materials, one with different colors, and one with different materials. Apply the same SmoothingAngle and inspect the shading across each boundary.
- **[A Roblox SurfaceAppearance created at runtime shows a checkerboard or keeps its original maps](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_created_surface_appearance_maps_fixed_and_editable_images_checkerboard` ([D08 shard](../../ontology/shards/D08.jsonl)). Create the SurfaceAppearance with all final maps. Prefer asset-based maps for lower memory use. If editable images are necessary, create the EditableImage-based SurfaceAppearance on the client, and update the same underlying EditableImage instead of swapping maps. Self-check: In a two-client play test, create a SurfaceAppearance with an EditableImage on the client and edit that image, and record what each client renders.

## Wave 45 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox Atmosphere.Glare and Decay show no effect when Haze is zero](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_atmosphere_glare_and_decay_need_haze` ([D08 shard](../../ontology/shards/D08.jsonl)). Set Atmosphere.Haze above 0 before tuning Glare, and set both Haze and Glare above 0 before tuning Decay. Self-check: Set Haze to 0 and change Glare, then set Haze above 0 and change Glare again; repeat for Decay with Glare at 0 and above 0.
- **[Roblox uses only one of several MaterialVariants with the same name and BaseMaterial](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox_duplicate_materialvariant_same_name_and_basematerial` ([D08 shard](../../ontology/shards/D08.jsonl)). Give each MaterialVariant a unique name for its BaseMaterial, and set base-material overrides from scripts with MaterialService:SetBaseMaterialOverride(). Self-check: Place two MaterialVariants with the same Name and BaseMaterial under MaterialService, assign that name to parts, and check which variant is shown; then rename one and check again.

## Wave 46 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox BillboardGui.CurrentDistance changed events never fire while DistanceStep is 0](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_roblox_billboardgui_currentdistance_changed_needs_distancestep` ([D11 shard](../../ontology/shards/D11.jsonl)). Set BillboardGui.DistanceStep above 0 before listening for CurrentDistance changes, or poll CurrentDistance if stepped updates are not wanted. Self-check: Listen to CurrentDistance changes with DistanceStep at 0, move the camera, then set DistanceStep above 0 and move again.
