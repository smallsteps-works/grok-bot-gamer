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
- **AI modeling drift and volume-first carving (§6.23):** if an AI-built 3D shape keeps drifting off its centerline or loses thickness and curvature, check whether it was built from flat outlines and assembled, then switch approach instead of retrying the same one. Volume-first subtractive carving (start from a solid block, carve, smooth) is one option for solid shells; building one half with a live mirror across a fixed zero axis helps true left/right mismatch; if both sides lean the same way, the whole object is tilted, so check its rotation first. Review clay renders from several fixed angles ([CROSS_ENGINE §6.23](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#623-ai-3d-modeling-flat-outline-drift-volume-first-carving-and-symmetry-fixes-compared-vetted-december-28-2026)).
- **Question Asset-Tool Demos (Protocol 16):** judge generated or code-built 3D by whether it loads in the target engine, stays editable as separate parts, survives a second revision request, and holds FPS on the target device — not by one flattering render.
- **Water look alternates (§6.21):** besides Clearwater and Tidewater, the MIT `dxu/wobble-fx` realistic-water lab shows a Three.js pond built from eleven switchable effects, and stylized-water drives nine looks (cel-shaded, ukiyo-e, pixel, synthwave, lava, ice, swamp, and more) from one shader by changing settings, which helps match water to the game's art direction ([CROSS_ENGINE §6.21](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#621-layered-realistic-snow-breakdown-symptom-to-layer-diagnosis-and-snow-and-water-alternates-compared-vetted-december-28-2026)).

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
- **Large Still Images and Upscaling (§6.25):** optional offline `jacksonjp0311-gif/photonic-apex` (MIT code, Caution on downloads) generates and enlarges key art, menu backdrops, and concept art locally with detail-focused refinement. Use only commercial-safe weight packs (Z-Image-Turbo and FLUX.2 [klein] 4B are Apache-2.0; RealESRGAN_x4plus is BSD-3-Clause); avoid `flux2_klein_9b_pro` (FLUX Non-Commercial) and 4x-UltraSharp (CC BY-NC-SA 4.0). Never neural-upscale pixel art; downscale big stills to the platform budget ([CROSS_ENGINE §6.25](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md)).

## 4. Failure Modes & Trade-Offs
- **Visual Polish ↔ Mobile FPS:** planar reflections and volumetrics cost frame time; scale down on phones.
- **Editable Split Parts ↔ Draw-Call Explosion (`fm_draw_call_explosion`):** split during authoring, merge/bake before shipping.
- **Invisible mesh after upload (`fm_invisible_mesh_upload`):** caught by Protocol 6 upload verification.

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` or `failure_mode` node in `ontology/shards/`.

### Texture import settings shift pixel-art colors or bloat memory and download size (`ch_godot_texture_import_pixel_art`)
- **Symptom:** Sprites look washed out or off-color in game, or the exported game is larger than expected.
- **Fix:** Leave 2D pixel art on Lossless. If GPU memory forces compression on mobile, use VRAM Compressed with High Quality (ASTC) and check outlines; on desktop prefer High Quality (BC7) over BC3.
- **Concrete settings & micro-insights:**
  - Measured on one 56-color 192x192 sheet in Godot 4.7.2: Lossless kept all 56 colors and wrote a 4,596-byte imported file.
  - Lossy (quality 0.7) produced 9,008 colors, changed nearly every opaque pixel, saved no GPU memory, and was 11,146 bytes, 2.4x the Lossless file.
  - VRAM Compressed (BC3) turned 56 colors into 260 with 30.5% of opaque pixels off by 16+ levels; High Quality (BC7) 15.5%; mobile ETC2 44.2%; mobile ASTC 4x4 3.9%, but 14 edge pixels changed alpha by up to 116 levels.
  - Every VRAM-compressed variant wrote a 36,916-byte file, about 8x the Lossless import; VRAM formats favor fast decode, not small downloads.
  - GPU data is 1 byte/pixel compressed vs 4 for RGBA8; a 2048x2048 sheet is 16 MiB as RGBA8 vs 4 MiB compressed.
  - Detect 3D can switch a texture also used by a Sprite3D to VRAM Compressed, changing its 2D colors; re-check the Import dock.
- **Trade-off:** Lossless preserves exact colors and small downloads but uses 4x the GPU memory of VRAM-compressed formats.
- **Sources:** [1](https://spritepilot.com/blog/godot-vram-compression-pixel-art)

### Shadow acne stripes or shadows detached from casters (`ch_shadow_acne_peter_panning`)
- **Symptom:** Lit surfaces show moire shadow stripes, or contact shadows separate from the object.
- **Fix:** Bias the shadow comparison by surface angle or offset the lookup along the normal, scale that bias in shadow-map texels, and avoid oversized PCF kernels without increasing bias carefully.
- **Concrete settings & micro-insights:**
  - LearnOpenGL constant bias example is 0.005. Slope-scaled bias: max(0.05 * (1 - dot(normal, lightDir)), 0.005), so faces perpendicular to the light stay near 0.005 and grazing faces approach 0.05.
  - Front-face culling while rendering the shadow map reduces peter panning for closed solids, but a single-sided floor disappears if its front faces are culled. Restore back-face culling afterward.
  - Outside the light frustum, clamp the shadow map to a border color of 1 and force shadow to 0 when projected z > 1, otherwise areas outside the map become black.
  - DigitalRune: increasing shadow-map resolution does not remove acne, and filtering can make it worse. Depth bias and normal offset are specified in shadow-map texels, for example depth bias = 3 means three texels toward the light, so the same setting scales with resolution and with spotlight distance.
  - Large PCF radii need larger depth bias and normal offset, which brings peter panning back. Keep both only as large as needed to remove acne.
  - PlayCanvas: constant shadow bias removes acne but introduces peter panning; normalOffsetBias moves the lookup along the geometric normal and reduces both.
- **Trade-off:** More bias removes acne and detaches shadows; normal offset reduces that trade but still fails if the offset is large relative to nearby casters.
- **Sources:** [1](https://learnopengl.com/Advanced-Lighting/Shadows/Shadow-Mapping) [2](https://digitalrune.github.io/DigitalRune-Documentation/html/3f4d959e-9c98-4a97-8d85-7a73c26145d7.htm) [3](https://developer.playcanvas.com/user-manual/graphics/lighting/shadows/)

### Distant z-fighting from depth buffer precision (`ch_reversed_z_depth_precision`)
- **Symptom:** Distant coplanar surfaces z-fight, and pulling the near plane closer makes it worse.
- **Fix:** Prefer reversed-Z with a floating-point depth buffer, and do not rely on an infinite far plane alone.
- **Concrete settings & micro-insights:**
  - Hardware depth is a linear remap of 1/z, so values bunch near the near plane. The near plane dominates precision; pushing the far plane to infinity barely changes the distribution.
  - Floating-point depth without reversal wastes extra values near the camera. Reversed Z maps near to 1 and far to 0 so float spacing cancels the 1/z curve.
  - Nathan Reed's test, near 0.1 and far 10K with 10K samples: standard projection had 45% indistinguishable and 18% swapped with a precomposed view-projection, and 77% indistinguishable when matrices were separate. Reversed-Z with float32 had 0% indistinguishable and 0% swapped. Reversed-Z with int24 was about 76% indistinguishable, similar to other integer setups.
  - Reversed-Z removes the precision difference between precomposed vs separate view/projection matrices and finite vs infinite far planes in that test.
  - OpenGL default clip depth is [-1, 1]. With floats, precision is wasted in the middle, and reversed Z does not help until clip control maps to [0, 1] (ARB_clip_control / glClipControl). GLES may lack that.
  - Three.js reversed-depth example notes that a floating-point depth buffer should be used with post-processing for best results.
- **Trade-off:** Reversed-Z needs API support, flipped depth compares, and matching clear values; it greatly improves distant precision but does not fix every extreme open-world range.
- **Sources:** [1](https://www.reedbeta.com/blog/depth-precision-visualized/) [2](https://threejs.org/examples/webgl_reversed_depth_buffer.html)

### Inverted-hull outlines split, thicken with distance, or leak inside meshes (`ch_inverted_hull_outline_breaks`)
- **Symptom:** Outlines break at hard edges, get thicker or thinner with camera distance, or show unwanted lines inside the silhouette.
- **Fix:** Expand a second hull along smoothed normals, compensate thickness for screen space, and stencil out interior outline pixels.
- **Concrete settings & micro-insights:**
  - Inverted hull renders the mesh again, inflated along normals, with front faces culled. It is cheap enough for mobile.
  - Hard-edged low-poly meshes split outlines because lighting normals are discontinuous. Smoothing import normals changes lighting. Store smoothed normals in UV2 or tangents instead.
  - For skinned meshes, tangents are a better channel because they are skinned too, but that conflicts with normal maps. Procedural tangents avoid the conflict if normal maps are required.
  - Fixed screen-space thickness counters perspective distortion of geometry-inflated outlines.
  - Stencil: the geometry writes a stencil bit, and the outline pass skips pixels that already have it, preventing interior outlines.
  - An extra depth bias can stop outlines leaking through geometry. Max distance 0 disables the distance limit; distance fade softens the cutoff.
  - Vertex colors can vary thickness or suppress outlines on part of a model.
  - Toon RP is early-stage and requires Linear color space; treat it as a technique reference, not a production dependency.
- **Trade-off:** A second hull doubles geometry cost for outlined meshes; smoothed outline normals need an extra vertex channel.
- **Sources:** [1](https://github.com/Delt06/toon-rp/wiki/Inverted-Hull-Outline)

### Soft gradients show color banding (`ch_gradient_banding_dither`)
- **Symptom:** A smooth gradient shows chunky bands, or dithering creates diagonal interference patterns.
- **Fix:** Add centered noise of about 1/255 before 8-bit quantization, preferably interleaved gradient noise, and avoid double dithering.
- **Concrete settings & micro-insights:**
  - 8-bit channels cannot show the in-between values of a shallow gradient, so the ramp becomes bands. WebGL output is 8-bit even on 10-bit or 12-bit panels.
  - Shader-tutorial example adds noise in [-0.5/255, +0.5/255], granularity 0.5/255.
  - FrostKiwi uses Jorge Jimenez interleaved gradient noise: fract(52.9829189 * fract(dot(uv, vec2(0.06711056, 0.00583715)))), then color += (1.0/255.0) * noise - (0.5/255.0).
  - Many laptop panels are 6-bit and dither in the panel LUT. That panel dither can interfere with shader IGN and make sawtooth ridges. Raising shader noise to 1/63 made diagonal stripes worse.
  - Banding is easier to miss in bright rooms or at low screen brightness, so check gradients on a calibrated display.
- **Trade-off:** Dither hides bands by adding fine grain; too much noise, or noise plus panel dither, becomes a visible pattern.
- **Sources:** [1](https://blog.frost.kiwi/GLSL-noise-and-radial-gradient) [2](https://shader-tutorial.dev/advanced/color-banding-dithering/)

### Cel-shading bands shimmer or stair-step (`ch_cel_band_aliasing`)
- **Symptom:** Toon light/shadow boundaries sparkle or look jagged as the camera or light moves.
- **Fix:** Replace a hard step on N·L with smoothstep over a width proportional to fwidth of that term.
- **Concrete settings & micro-insights:**
  - Two-tone cel shading can be diffuse = diffuse > 0 ? 1 : 0, which is a hard cutoff and aliases.
  - Daniel Ilett: delta = fwidth(diffuse) * _Antialiasing, then diffuseSmooth = smoothstep(0, delta, diffuse). The inspector default for Band Smoothing is 5.0 because fwidth alone is too small to see.
  - fwidth is the screen-space rate of change, so the transition stays about a pixel wide as the band moves.
  - More cutoffs create more bands; each cutoff needs the same derivative-width treatment.
- **Trade-off:** A little smoothing removes shimmer but softens the graphic cel edge if the multiplier is too high.
- **Sources:** [1](https://danielilett.com/2019-06-08-tut2-2-cel-shading/)

### Wave 3 challenge nodes (9)

Merged from the Wave 3 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Mobile textures are too large, blurry, blocky or banded after ASTC compression (`ch_mobile_texture_block_size_by_class`)
- **Symptom:** A mobile build uses too much texture memory, or compressed textures show block artifacts on normal maps, fuzzy UI text, or banding in gradients.
- **Fix:** Pick ASTC block size per texture class, keep normal maps on small blocks and marked as normal maps, avoid large blocks on crisp UI and gradients, and prefer compression over halving resolution when detail matters.
- **Concrete settings & micro-insights:**
  - ASTC uses 128-bit blocks. Bits per pixel: 4x4 = 8, 5x5 = 5.12, 6x6 = 3.56, 8x8 = 2.00, 12x12 = 0.89.
  - NVIDIA suggested blocks, higher/medium/lower quality: RGB 6x6 / 8x5 / 8x6; ARGB 4x4 / 5x5 / 8x5; normal maps 4x4 / 5x4 / 5x5; single channel 6x6 / 8x5 / 10x5.
  - ASTC encoding is slower than DXT (DXT 2-10x faster) but 4-20x faster than ETC2; compressing ASTC files with ZIP cut about 20 MB to 9 MB in NVIDIA's example.
  - Memory example: a 2048x2048 RGBA32 texture is 16 MB, about 21.33 MB with mipmaps; ASTC 6x6 with mipmaps is about 2.37 MB and ASTC 4x4 about 5.33 MB. Block counts round up with ceil.
  - Practitioner defaults: 6x6 for albedo; avoid 6x6 on crisp UI and fonts (use 4x4 or uncompressed), on gradients (4x4 plus dithering), and on normal maps (4x4 or 5x5, with Texture Type set to Normal Map).
  - 4x4 roughly doubles bandwidth versus 6x6; one report linked heavy 4x4 use to thermal throttling after 5-10 minutes of play.
  - Halving resolution quarters the data but loses detail; consider a larger block size before reducing resolution.
- **Trade-off:** Smaller blocks preserve detail but cost memory and bandwidth; larger blocks save memory but blur normals, UI and gradients.
- **Sources:** [1](https://developer.nvidia.com/astc-texture-compression-for-game-assets) [2](https://toanlb.dev/en/posts/why-choose-astc-6x6-texture-block-compression-mobile/)
- **Linked challenges:** `pairs_with` `ch_godot_texture_import_pixel_art`: Pixel art usually stays uncompressed.; `pairs_with` `ch_mobile_thermal_budget`: Texture bandwidth affects thermals.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.5.

### Web textures download slowly, use too much GPU memory, or show wrong normals and shimmer (`ch_web_ktx2_basis_codec_choice`)
- **Symptom:** Browser games load large PNG/JPEG textures, run out of GPU memory on phones, or show lighting errors and shimmering on compressed normal maps.
- **Fix:** Transcode KTX2 textures at load time to the device's supported GPU format, choose ETC1S or UASTC by texture role, and set color space and mipmaps correctly.
- **Concrete settings & micro-insights:**
  - ETC1S suits simple color textures; UASTC with Zstd supercompression suits normals and ORM (occlusion/roughness/metalness) maps where block artifacts are visible in lighting.
  - Normal maps must be sampled as linear data, not sRGB.
  - Use --normal_mode only when the shader reconstructs the blue channel; check whether the green channel needs flipping for the engine's normal convention.
  - Generate mipmaps for 3D textures to avoid shimmering at distance.
  - The Basis transcoder is about 200 KiB of extra code; KTX2 GPU memory is typically 4-8x smaller than decoded WebP/PNG.
  - KTX2 stays compressed in VRAM, unlike PNG/JPEG which decode to full RGBA.
- **Trade-off:** UASTC is higher quality but larger than ETC1S; both add a transcoder dependency.
- **Sources:** [1](https://niallarnfield.com/compress-textures-ktx2/)
- **Linked challenges:** `pairs_with` `ch_mobile_texture_block_size_by_class`: Same quality-per-bit trade across platforms.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.5.

### Texture atlas shows seams or color bleeding at a distance (`ch_texture_atlas_mip_bleeding`)
- **Symptom:** Sprites or mesh regions packed into an atlas show thin lines or neighboring colors along edges when viewed from far away.
- **Fix:** Add padding around each atlas region filled by extending the region's edge pixels, and sample with clamp-to-edge. If seams appear when zoomed in, check wrap mode.
- **Concrete settings & micro-insights:**
  - Mip generation averages adjacent texels, so at lower mip levels texels near a region border include colors from the neighboring region.
  - Inner padding filled with the edge color keeps the averaged samples the same color as the region when sampling clamps to the region.
  - If seams persist when zoomed in, the cause is wrap mode rather than mipmaps.
  - Padding costs atlas space; larger mip chains need more padding because each mip halves resolution.
- **Trade-off:** Padding prevents bleeding but reduces atlas packing efficiency.
- **Sources:** [1](https://kylehalladay.com/blog/tutorial/2016/11/04/Texture-Atlassing-With-Mips.html)
- **Linked challenges:** `pairs_with` `ch_lightmap_uv_seams_bleeding`: Lightmaps have the same padding problem.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.4.

### Baked lightmaps show seams, bleeding, dark spots or fireflies (`ch_lightmap_uv_seams_bleeding`)
- **Symptom:** Baked lighting shows bright or dark lines along UV seams, light bleeding between charts, black spots, speckled fireflies, or banding on mobile.
- **Fix:** Author non-overlapping lightmap UVs with consistent scale and margin, use pack margin calculation, check invalid texels, increase indirect samples and denoise, and enable seam stitching when needed.
- **Concrete settings & micro-insights:**
  - Lightmap UV requirements: no overlap, enough margin between charts, low distortion, reasonably uniform scale, and within 0-1; custom lightmap UVs use the second UV channel (UV1 in Unity naming).
  - Pack Margin (Calculate) prevents bleeding between charts; bleeding also occurs when bilinear filtering samples neighboring charts.
  - Invalid texels come from backfaces or open faces; use the Texel Validity view to find them.
  - Fireflies: use 4K or more indirect samples plus denoising; importance sampling helps high-frequency HDRIs but can add noise on low-frequency ones; avoid small baked emissive surfaces.
  - Lightmap compression can cause banding on Android; manual format overrides reset after a rebake.
  - Hard seam edges: Stitch Seams is off by default and costs bake time.
  - Probe ringing from spherical harmonics can be reduced with Remove Ringing, at the cost of contrast.
  - Light probes: if probes sit only near two street lamps, interpolation brightens the dark gap between them; place probes in the dark area and at lighting transitions.
  - Light Probe Sample Multiplier 1 is noisy; 32 is cleaner. After unloading scenes, call LightProbes.TetrahedralizeAsync (Light Probe Groups only, not Adaptive Probe Volumes).
- **Trade-off:** More samples, padding and stitching improve quality but increase bake time and lightmap size.
- **Sources:** [1](https://docs.unity3d.com/Manual/troubleshooting-lightmapping-artifacts.html) [2](https://docs.unity.cn/6000.6/Documentation/Manual/light-probes-troubleshooting.html)
- **Linked challenges:** `pairs_with` `ch_baked_light_leaks_thin_walls`: Leaks are a related bake artifact.; `fails_via` `fm_lighting_mismatch`: Seams and bleeding break lighting consistency.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.42.

### Baked light leaks through walls, corners or one-sided surfaces (`ch_baked_light_leaks_thin_walls`)
- **Symptom:** Sunlight or bright rooms show through interior walls, closed corners glow, or shadowed sides of thin geometry pick up light.
- **Fix:** Make walls thicker than a lightmap texel, increase lightmap resolution or per-object scale, increase padding, and separate probe lighting on each side of walls.
- **Concrete settings & micro-insights:**
  - Thin 0.05 m walls leak; thickening to 10-20 cm helps. Raise Scale In Lightmap on leaking objects and use padding of 4-6 px (default 2 is borderline).
  - Place light probes on both sides of walls and doorways so dynamic objects do not inherit light from the other side.
  - Godot LightmapGI: Lightmap Texel Size default 0.2; raise to 0.5 or more for large scenes or indirect-only lightmaps. Web editor cannot bake, only render prebaked lightmaps.
  - Godot: a reused mesh at wildly different scale (more than 2x or less than 0.5x) gives inefficient lightmaps; Lightmap Scale can only increase detail. Primitive meshes need Add UV2; increase UV2 Padding if bleeding. CSG needs Bake Mesh Instance before UV2 unwrap.
  - Godot issue #82526: edge artifacts came from dilating noisy lightmap data before denoising; PR #82533 moved dilation after denoising.
  - Godot issue #117468 (2026): leaks through closed corners; commenters tied them to filtering/padding and a half-texel offset that only masked the problem.
  - Godot issue #69126: environment lighting leaks through one-sided surfaces.
- **Trade-off:** Thicker walls and higher resolution reduce leaks but change level geometry or increase bake memory and time.
- **Sources:** [1](https://bugnet.io/blog/fix-unity-baked-light-leaks-through-walls) [2](https://excor.is/library/godot-using-lightmap-global-illumination) [3](https://github.com/godotengine/godot/issues/82526) [4](https://github.com/godotengine/godot/issues/117468) [5](https://github.com/godotengine/godot/issues/69126)
- **Linked challenges:** `fails_via` `fm_lighting_mismatch`: Leaks make interiors inconsistent.; `pairs_with` `ch_lightmap_uv_seams_bleeding`: Leaks and bleeding share padding causes.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### Shaders look fine on desktop but band, jitter or break on mobile GPUs (`ch_mobile_mediump_precision`)
- **Symptom:** A shader shows banding, swimming UVs, broken specular highlights or flickering only on phones.
- **Fix:** Declare highp where precision matters, test on real mobile hardware, and use packed half types efficiently when reducing precision deliberately.
- **Concrete settings & micro-insights:**
  - GLES minimum mediump float: 10-bit mantissa, range about +/-2^14; lowp: 8-bit, range about +/-2; highp: about 16-bit mantissa, range about +/-2^62.
  - Desktop drivers often promote mediump to highp, hiding precision bugs until the shader runs on mobile.
  - Phong point-light calculations usually need highp.
  - WebGL fragment highp is optional on some older phones.
  - Android reduced precision: half precision pairs two 16-bit values, so avoid scalar half and prefer vec2/vec4; conversions cost performance; FMA-heavy vector code benefits. Check shaderFloat16 via VK_KHR_shader_float16_int8; 16-bit storage support is optional per storage type.
- **Trade-off:** highp is safer but can be slower or less power efficient on mobile; half precision saves bandwidth but needs careful packing.
- **Sources:** [1](https://webglfundamentals.org/webgl/lessons/webgl-qna-when-to-choose-highp--mediump--lowp-in-shaders.html) [2](https://forum.defold.com/t/opengl-es-shader-precision-modifiers-lowp-mediump-highp/52368) [3](https://developer.android.com/games/optimize/vulkan-reduced-precision)
- **Linked challenges:** `pairs_with` `ch_gradient_banding_dither`: Low precision contributes to banding.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.45.

### Normal maps show flipped lighting, hard seams or mirrored-UV artifacts (`ch_normal_map_tangent_seams`)
- **Symptom:** Bumps look inverted, sharp lines appear along UV seams, or mirrored UV islands show a visible seam.
- **Fix:** Flip the green channel when converting between OpenGL and DirectX conventions, export or compute tangents, split seam vertices, and correct the neutral-normal decode bias on mirrored UVs.
- **Concrete settings & micro-insights:**
  - OpenGL normal maps use Y+ and DirectX use Y-; the difference is the green channel.
  - three.js: a missing TANGENT attribute can cause sharp seams; computing tangents helped.
  - UV seam vertices must be split so tangents are not averaged across the seam (three.js issue #1647).
  - Mirrored UVs: the neutral normal (128, 128, 255) decodes to about 0.00392 rather than 0; an Unreal user subtracted 0.003921 from the X channel and the seam disappeared.
  - Android vertex-data guidance: vertices along a mirror edge can need different tangent spaces on each side and must be split; copying tangents onto existing shared vertices does not produce correct results.
- **Trade-off:** Splitting seam vertices increases vertex count slightly; tangent generation must match the baker.
- **Sources:** [1](https://experienceleague.adobe.com/en/docs/substance-3d/bakers/common-questions/what-is-the-difference-between-the-opengl-and-directx-normal-format) [2](https://discourse.threejs.org/t/normalmap-appears-to-be-displayed-incorrect-with-sharp-seams/35178) [3](https://gitmemories.com/mrdoob/three.js/issues/1647) [4](https://forums.unrealengine.com/t/mirrored-uvs-show-seam-even-with-neutral-normal-map/2518316) [5](https://developer.android.com/games/optimize/vertex-data-management)
- **Linked challenges:** `pairs_with` `ch_web_ktx2_basis_codec_choice`: Normal maps need linear sampling and correct green channel.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.6.

### Simplified LODs distort UVs, break skinning, open borders or pop when switching (`ch_mesh_lod_simplification_seams`)
- **Symptom:** LOD meshes show stretched textures, collapsed seams, bad deformation, holes at material borders, or visible popping when switching.
- **Fix:** Use simplification options that preserve attributes and borders, share vertices across early LODs, generate LODs progressively, and smooth transitions.
- **Concrete settings & micro-insights:**
  - meshoptimizer simplify reuses vertices; simplifyWithUpdate moves vertices and must include UVs (weight around 1.0) to avoid distortion. Renormalize normals, and renormalize bone weights if they were updated.
  - Unique vertices per LOD can roughly double vertex memory, so share vertices for the first one or two LODs.
  - SimplifyLockBorder locks borders for subsets; SimplifyPrune removes isolated components; SimplifyRegularize helps skinning deformation; SimplifyPermissive collapses across attribute discontinuities except protected ones; SimplifyErrorClamped is recommended when attribute error drives LOD selection.
  - Multi-material meshes: split and lock borders, or duplicate boundary vertices with material IDs.
  - LOD chain: simplify from the previous LOD for smoother transitions and accumulate errors.
  - Face weighted normals: bevels plus normals perpendicular on large faces give clean shading, but bevels create long thin triangles that hurt performance.
  - Unity LOD cross-fade needs LOD Cross Fade in the URP asset and Fade Mode Cross Fade; Fade Transition Width is per LOD (for example 40% of the LOD0 range).
  - Unreal dithered LOD transition lasts about 0.25-0.5 s, works on opaque/masked only, and draws both LODs; LODHysteresis around 0.02 prevents flicker.
- **Trade-off:** Attribute-aware simplification preserves appearance but reduces reduction; transitions hide popping but cost extra draws.
- **Sources:** [1](https://raw.githubusercontent.com/zeux/meshoptimizer/master/README.md) [2](https://wiki.polycount.com/wiki/Face_weighted_normals) [3](https://docs.unity.com/en-us/engine/6000.7/manual/analysis/graphics-performance-profiling/lod/lod-group/lod-transitions-lod-group) [4](https://bugnet.io/blog/fix-unreal-skeletal-mesh-lod-popping-artifacts)
- **Linked challenges:** `pairs_with` `ch_skeletal_lod_animation_budget`: Skinned meshes also reduce bones per LOD.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.55.

### Mobile scenes lose lights, pop lighting, or run hot from too many dynamic lights (`ch_mobile_per_mesh_light_limits`)
- **Symptom:** Lights disappear or pop as the camera moves, or mobile performance drops with several dynamic lights.
- **Fix:** Bake static lighting, limit dynamic lights per object, choose cheaper light types, and use distance fade and blob shadows.
- **Concrete settings & micro-insights:**
  - Godot Mobile renderer: 8 omni + 8 spot lights per mesh, 256 + 256 per view, not changeable. Compatibility: 8 + 8 per mesh, adjustable via max lights per object at shader compile and performance cost. Forward+/clustered default 512 clustered elements.
  - Godot supports up to 8 directional lights; extra shadowed directional lights reduce shadow resolution. Exceeding limits pops lights; Distance Fade helps. Compatibility shadows are rendered in sRGB multipass, changing light appearance.
  - Unity mobile guidance: prefer URP; baked is cheapest, mixed expensive, realtime very expensive; avoid dynamic lights on mobile where possible.
  - Start Lightmap Resolution at 5-10 texels per unit; the Armies demo dropping 15 to 12 cut lightmaps from 7 to 4.
  - Lower Scale In Lightmap on unseen, flat-lit, small or thin objects. Use blob shadows instead of realtime shadows; light probes for dynamic objects; turn off unused Cast/Receive Shadows.
  - Directional light is the cheapest realtime light; spots are cheaper than points if the cone is tight. URP forward on GLES2 limits to 4 lights per object.
- **Trade-off:** Baked lighting is cheap but static; dynamic lights add flexibility at high mobile cost.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/3d/lights_and_shadows.rst) [2](https://developer.android.com/games/optimize/lighting-for-mobile-games-with-unity)
- **Linked challenges:** `pairs_with` `ch_lightmap_uv_seams_bleeding`: Baked lightmaps and probes replace dynamic lights on mobile.; `pairs_with` `ch_mobile_thermal_budget`: Lighting cost drives thermals.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.45.

### Wave 3 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- ASTC: choose block size by texture class; 6x6 for albedo, 4x4 or 5x5 for normals, avoid 6x6 on crisp UI and gradients.
- KTX2: ETC1S for simple color, UASTC + Zstd for normals/ORM; normal maps linear.
- Light leaks: thicken 0.05 m walls to 10-20 cm, raise Scale In Lightmap, padding 4-6 px.
- Godot lightmap edge artifacts: dilation before denoising (#82526), fixed by dilating after denoise (PR #82533).
- Normal maps: split vertices at UV and mirror seams; mirrored UVs may need a 0.003921 bias correction.
- Mobile lights: Godot Mobile 8 omni + 8 spot per mesh; prefer baked lighting.

## Subdomain Synopses & Meta-Thoughts

Category-level synthesis written by the subdomain leads and domain stewards over the Wave 3 worker findings. Each synopsis explains the recurring mechanism behind a group of challenges; each meta-thought records the design principle or process lesson that follows. Hypotheses are labelled and remain untested until a playtest or field report confirms them.

### mesh topology and LODs

*Yield: medium*

LOD and topology problems are attribute problems: simplification that ignores UVs distorts textures, unlocked borders open seams between material subsets, and skinning degrades without regularization. Build each LOD from the previous one, share vertices across early LODs to avoid doubling vertex memory, and hide switches with cross-fade or dithering plus hysteresis. Weighted normals improve hard-surface shading but bevels add thin triangles that cost performance.

**Practitioner threads:** meshoptimizer README flags; Polycount face weighted normals; Unity LOD cross-fade docs; Unreal dithered LOD popping

**Meta-thought (steward synthesis at merge):** LOD artifacts are attribute problems (UVs, borders, skin weights), not just triangle counts. Build LOD chains progressively, preserve borders and skinning, and hide switches with fades plus hysteresis.

### texture compression

*Yield: high*

Compression choices depend on texture role. ASTC block size sets bits per pixel (4x4 = 8 bpp, 6x6 = 3.56, 8x8 = 2); albedo tolerates 6x6, while normals, UI and gradients need smaller blocks. On the web, ETC1S suits simple color and UASTC suits normals and packed maps, which must stay linear. Atlas and mip pipelines bleed across region borders unless padding extends edge colors and sampling clamps. Principle: choose format and block size per channel semantics, and reduce resolution only after compression.

**Practitioner threads:** NVIDIA ASTC guide; toanlb ASTC 6x6 mobile notes; Niall Arnfield KTX2 guide; Kyle Halladay atlas mips

**Meta-thought (steward synthesis at merge):** Choose compression format and block size by what each channel means (albedo vs normals vs UI), not by a single global setting. Reduce resolution only after the right compression is chosen, and pad atlases so mips do not bleed.

### light baking

*Yield: high*

Bake artifacts cluster around sampling neighbourhoods: overlapping or tight UV charts, small padding, thin walls, and filtering that reaches across boundaries. Leaks through 0.05 m walls improve with 10-20 cm thickness, higher lightmap scale and 4-6 px padding. Godot issue threads show ordering bugs too: dilating noisy data before denoising caused edge artifacts, fixed by moving dilation after denoising (PR #82533); corner leaks were tied to filtering and padding. Probes interpolate blindly, so dark gaps need their own probes. Principle: give every baked sample enough separation and padding relative to texel size.

**Practitioner threads:** Unity lightmapping troubleshooting; Unity light probe troubleshooting; Godot #82526 / PR #82533; Godot #117468; Godot #69126

**Meta-thought (steward synthesis at merge):** Baked lighting artifacts come from samples that are too close, too thin or filtered across boundaries. Give charts, walls and padding enough separation relative to texel size, and check bake step ordering (denoise before dilation).

### shader and material tricks

*Yield: medium*

Many material bugs are representation bugs that only appear on some hardware or UV layouts. mediump is promoted to highp on desktop, so precision failures show only on mobile. Normal maps depend on green-channel convention, tangent availability, and split vertices at UV or mirror seams; mirrored UVs expose a decode bias where neutral 128 maps to about 0.00392 instead of 0, fixed by subtracting 0.003921. Principle: test on target GPUs and on mirrored or seamed UVs, not only on clean desktop previews.

**Practitioner threads:** WebGL fundamentals precision Q&A; Defold precision forum; three.js UV seam split #1647; Unreal mirrored UV seam thread

**Meta-thought (steward synthesis at merge):** Material bugs are often representation bugs that appear only on certain hardware or UV layouts. Test on target mobile GPUs and on mirrored or seamed UVs, and check normal-map conventions and decode bias.

### mobile lighting

*Yield: medium*

Mobile lighting is budgeted per mesh and per view: Godot Mobile allows 8 omni plus 8 spot lights per mesh and 256 plus 256 per view; exceeding limits pops lights unless distance fade is used. Baked lighting plus probes and blob shadows is the recommended baseline, and dynamic lights are discouraged on mobile. Lightmap resolution trades memory for quality (Armies demo: 15 to 12 texels cut lightmaps from 7 to 4).

**Practitioner threads:** Godot lights and shadows docs; Android lighting for mobile games with Unity

**Meta-thought (steward synthesis at merge):** Mobile lighting is capped per mesh and per view, so plan baked lighting, probes and blob shadows as the baseline and use distance fades to avoid popping when limits are exceeded.

### Cross-domain links

Typed edges that connect this domain to other domains after the Wave 3 merge. Hypothesis links are untested.

- `ch_baked_light_leaks_thin_walls` (D08) **fails_via** `fm_lighting_mismatch` (router): Leaks make interiors inconsistent.
- `ch_large_world_precision_jitter` (D07) **pairs_with** `ch_reversed_z_depth_precision` (D08): Distant depth precision is a separate but related large-world artifact.
- `ch_lightmap_uv_seams_bleeding` (D08) **fails_via** `fm_lighting_mismatch` (router): Seams and bleeding break lighting consistency.
- `ch_mesh_lod_simplification_seams` (D08) **pairs_with** `ch_skeletal_lod_animation_budget` (D09): Skinned meshes also reduce bones per LOD.
- `ch_mobile_per_mesh_light_limits` (D08) **pairs_with** `ch_mobile_thermal_budget` (D13): Lighting cost drives thermals.
- `ch_mobile_texture_block_size_by_class` (D08) **pairs_with** `ch_godot_texture_import_pixel_art` (D04): Pixel art usually stays uncompressed.
- `ch_mobile_texture_block_size_by_class` (D08) **pairs_with** `ch_mobile_thermal_budget` (D13): Texture bandwidth affects thermals.
- `ch_skeletal_lod_animation_budget` (D09) **pairs_with** `ch_mesh_lod_simplification_seams` (D08): Mesh LODs accompany skeleton LODs.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_reuse_asset`, `qr_visual_polish` (Triggers A, B, D).
- **Detailed References:** [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md)
- **Challenge Nodes:** `ch_godot_texture_import_pixel_art`, `ch_shadow_acne_peter_panning`, `ch_reversed_z_depth_precision`, `ch_inverted_hull_outline_breaks`, `ch_gradient_banding_dither`, `ch_cel_band_aliasing`, `ch_mobile_texture_block_size_by_class`, `ch_web_ktx2_basis_codec_choice`, `ch_texture_atlas_mip_bleeding`, `ch_lightmap_uv_seams_bleeding`, `ch_baked_light_leaks_thin_walls`, `ch_mobile_mediump_precision`, `ch_normal_map_tangent_seams`, `ch_mesh_lod_simplification_seams`, `ch_mobile_per_mesh_light_limits` (look up with `scripts/qr.py --id` or `--neighbors`).
