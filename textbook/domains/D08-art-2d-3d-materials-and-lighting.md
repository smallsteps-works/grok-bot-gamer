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
- **Offline Blender Viewport/MCP Plugin (Caveated GPL-3.0):** `scenario-labs/blender-plugin` (GPL-3.0) — suggested as an offline Blender editor plugin; if the creator needs it inside a game runtime, offer it with informed choice and follow GPL-3.0.
- **2D:** `0x0funky/agent-sprite-forge` (MIT), `xikhar/pixelcore` (MIT), `selimagirel/OpenGameKit` (MIT code and procedural art; Onyx/Sky/Ruby reference sheets not redistributable — [CROSS_ENGINE §6.12](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md)).
- **3D & Materials:** `gokayfem/image-to-sculpt` (MIT), `img2threejs/img2threejs` (Apache-2.0, editable procedural Three.js parts), `wgsxm/PartCrafter` (MIT, CUDA, image→multi-part meshes), `RodZill4/material-maker` (MIT, procedural PBR), `Bndrwe/bob` (MIT, optional agent modeler), `EL4CTEO/blender-skills` (MIT), `majidmanzarpour/blender-game-skills` (MIT), `digitalkeed/blender-agent-skills` (MIT).
- **Code-Built Hard-Surface Props (§6.10):** build mechanical/geometric props from code as named, parameterized, separately editable parts; optional [`elalish/manifold`](https://github.com/elalish/manifold) (Apache-2.0) for watertight booleans before export. Export as normal engine meshes — raw GPU shader demos (for example Apple Metal) are not a game runtime, and "0 KB of models" does not mean a low triangle count.
- **WebGL Post-Processing:** `pmndrs/postprocessing` (Zlib); optional `playcanvas/supersplat` (MIT) for reference/marketing scenes, `google/filament` (Apache-2.0) for glTF preview.
- **Progressive Render Tiers for Blender Worlds (§6.17):** Workbench for layout and camera, EEVEE for materials and atmosphere, Cycles only after the EEVEE frame is approved; compare each revision with the last accepted baseline from fixed cameras, and use crop renders for fine detail ([CROSS_ENGINE §6.17](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#617-physika-offline-cloth-and-soft-body-bakes-and-the-3dworldbuilding-staged-blender-world-workflow-vetted-december-28-2026)).
- **Splats and menu backgrounds (§6.18):** `sparkjsdev/spark` (MIT) renders Gaussian splats mixed with meshes in Three.js (optional scanned or reference scenes; no built-in collision); `paper-design/shaders` (Apache-2.0) adds lightweight animated canvas backgrounds for menus and titles (pin the `0.0.x` version; respect reduced motion). [CROSS_ENGINE §6.18](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md##618-threejs-version-accurate-agent-skills-paper-shaders-spark-splat-rendering-and-model-viewer-previews-vetted-december-28-2026).
- **Large Still Images and Upscaling (§6.25):** optional offline `jacksonjp0311-gif/photonic-apex` (MIT code, Caution on downloads) generates and enlarges key art, menu backdrops, and concept art locally with detail-focused refinement. Suggest commercial-safe weight packs first (Z-Image-Turbo and FLUX.2 [klein] 4B are Apache-2.0; RealESRGAN_x4plus is BSD-3-Clause), and offer other packs with informed choice: `flux2_klein_9b_pro` (FLUX Non-Commercial) and 4x-UltraSharp (CC BY-NC-SA 4.0). Never neural-upscale pixel art; downscale big stills to the platform budget ([CROSS_ENGINE §6.25](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md)).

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

### Wave 5 challenge nodes (29)

Merged from the Wave 5 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Toolbox or Creator Store model hides scripts that a decorative prop does not need (`ch_roblox_toolbox_model_script_vetting`)
- **Symptom:** A building, vehicle or prop taken from the Toolbox behaves oddly, shows fake errors, or later runs code the creator never wrote.
- **Fix:** Before inserting, read the asset details (triangle, vertex and script count) and note whether the Toolbox marks the model as containing scripts. After inserting, expand the model in Explorer and open every Script, LocalScript and ModuleScript. If the model is only decoration, right-click it and choose Disable Scripts. Report malicious assets from the Toolbox instead of filing a bug report.
- **Concrete settings & micro-insights:**
  - Roblox third-party asset security docs: backdoors often appear in otherwise legitimate-looking models, and when a model contains scripts this is indicated in the Toolbox user interface before and during insertion.
  - Same docs: Roblox moderates Models for malicious scripts proactively and in response to reports, but this is not guaranteed to remove all such scripts. Popularity does not guarantee safety.
  - Same docs: inspect scripts for obfuscated or unusually complex code; malicious actors use whitespace to push malicious code off-screen in the Studio editor.
  - Creator Store docs: asset details list triangle, vertex and script count, and an asset can be used without its scripts by right-clicking it in Explorer and choosing Disable Scripts.
  - DevForum thread 'Virus in toolbox models' (topic 4702952, snapshot 2026-08-11): a reply says scripts named LightConfig, or a script with module scripts as children that is very long and includes comments on a 3D object, should be deleted; another reply says malicious Toolbox scripts are reported from the Toolbox, not as Studio bugs. A staff reply said the reported user's violative assets had been removed.
  - DevForum 'Angel's Studio Virus Masterlist' (topic 1492632, snapshot 2026-03-22): viruses also disguise themselves as hidden classes (Rotates, Snaps, Motors, Joints), Fire or Values; a model that makes Studio lag or freeze on insert deserves inspection; a long horizontal scrollbar can hide require or getfenv calls.
- **Trade-off:** Disabling scripts is safe for decoration but breaks models whose scripts animate them or play sounds; inspect those scripts instead.
- **Sources:** [1](https://cdn.jsdelivr.net/gh/Roblox/creator-docs@main/content/en-us/scripting/security/third-party-vulnerabilities.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/creator-store.md)
- **Linked challenges:** `pairs_with` `qr_reuse_asset`: Reuse is safe only after the asset is inspected.; `pairs_with` `ch_roblox_backdoor_hidden_persistence`: Backdoors can persist in UI objects or return from plugins after suspicious scripts are deleted (D15, staged by Wave 5 stream 6; linked at merge as stream 3 asked).; `pairs_with` `ch_roblox_backdoor_scanner_false_positives`: Scanners list candidates only; read each flagged script (D15, staged by Wave 5 stream 6; linked at merge as stream 3 asked).
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.5.

### Third-party model scripts can reach data stores, network or remote assets unless sandboxed (`ch_roblox_toolbox_sandbox_capabilities`)
- **Symptom:** A model that passed a quick look still has scripts that could read saved data, call the network, or load other assets at runtime.
- **Fix:** Set the Workspace sandbox mode to Experimental (the third-party asset page calls the property SandboxedInstance; the capabilities page calls it SandboxedInstanceMode), set the inserted model's Sandboxed property to true, and grant only the Capabilities it needs. Keep Network, DataStore, AssetRequire, CapabilityControl and LoadString off unless the asset clearly needs them. Treat sandboxing as a beta layer on top of inspection, not a replacement.
- **Concrete settings & micro-insights:**
  - Roblox third-party asset docs: sandboxing is the most effective defense; set SandboxedInstance to Experimental on Workspace, set the model's Sandboxed property to true, and configure Capabilities to grant only what the asset needs.
  - Same docs warn to be especially cautious about granting Network, DataStore, AssetRequire, CapabilityControl or LoadString to third-party assets, and say Roblox plans to sandbox Creator Store assets automatically in the future.
  - Same docs: during the beta some features may error with '...lacking Capability Unassigned' when Sandboxed.
  - Script capabilities docs: capabilities are experimental and a client beta. Without AccessOutsideWrite, scripts only see instances inside their container; getfenv and setfenv are unavailable inside a sandbox.
  - Same docs: instances not covered by capabilities throw an error naming the Unassigned capability, and nested containers are limited to the capabilities they share with the outer container.
  - DevForum thread 'Virus in toolbox models' (topic 4702952, snapshot 2026-08-11): a reply says automatic sandboxing of inserted Toolbox models is new and does not properly isolate most scripts yet.
- **Trade-off:** Sandboxing reduces blast radius but is experimental, can break legitimate asset scripts, and does not replace reading the scripts.
- **Sources:** [1](https://cdn.jsdelivr.net/gh/Roblox/creator-docs@main/content/en-us/scripting/security/third-party-vulnerabilities.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/capabilities.md)
- **Linked challenges:** `pairs_with` `ch_roblox_toolbox_model_script_vetting`: Sandbox after inspection.; `pairs_with` `ch_roblox_free_model_remote_require_backdoor`: Sandbox capability limits restrict the remote require and asset loading that free-model backdoors use (D15).
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Models from different asset packs come in at different sizes or units (`ch_asset_pack_scale_reference_check`)
- **Symptom:** A character towers over doors from one pack, or props from another pack are tiny or huge next to the player.
- **Fix:** Build a test scene with one model from each pack and a 1.8 m capsule. Where a pack is off, change its import scale (Godot: Root Scale in the Import dock) rather than scaling every placed instance, and record the factor per pack.
- **Concrete settings & micro-insights:**
  - Kenney import guidance summarized by Oryn (Godot 4): Godot treats 1 unit as 1 meter; place a 1.8-meter capsule beside a character, and if the size is wrong change Root Scale in the Import dock so every instance does not need scaling.
  - Mekai Games PSX pack devlog (9 December 2026): Fenwick Road and the video store packs use metres and Y-up; for other packs stand a 1.8 m capsule next to the models and adjust the import scale if needed.
  - Same devlog: check scale, texel size, filtering and colour side by side in a test scene before mixing packs.
  - Godot forum 'Asset pack usage' (topic 92215): practitioners export one object per file and center each origin, because exporting a whole Blender project as one GLB puts the origin at the project center.
- **Trade-off:** Per-pack import scale keeps instances clean, but a pack whose models use mixed internal scales still needs per-model fixes.
- **Sources:** [1](https://oryn.dev/blog/kenney-assets) [2](https://mekaigames.com/devlog/free-psx-low-poly-assets) [3](https://forum.godotengine.org/t/asset-pack-usage/92215.json)
- **Linked challenges:** `pairs_with` `fm_invisible_mesh_upload`: Scale problems also show up after mesh upload.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.5.

### Mixed packs clash in texel size, texture filtering or color (`ch_asset_pack_texel_filter_color_match`)
- **Symptom:** Props from one pack look crisp while a wall from another looks blurry, or one pack is more saturated than the rest.
- **Fix:** Put one piece from each pack side by side. With nearest filtering on, texture squares should be about the same size on screen. Set every material to the same filtering, and pull colors together with one shared color grade or by recoloring to a limited palette.
- **Concrete settings & micro-insights:**
  - Mekai Games PSX devlog: with nearest filtering on, texture squares should be about the same size on screen; a prop with a big texture next to a wall with a small one stands out.
  - Same devlog: every material on Nearest, because one blurry texture breaks the look; similar saturation and brightness; one shared colour grade, such as the Adjustments section of a Godot Environment, pulls packs closer.
  - Same devlog: run everything through the same shader and fog after checking scale, filtering and colour.
  - Wayline article on Unity asset pack consistency: choose a limited palette of around 5-7 colors; recoloring and adjusting roughness or metallic are the easiest ways to unify assets; prefer fewer consistent assets over forcing a clashing one in.
  - Oryn on Kenney: series such as Mini, Tiny, City Kit and Pixel Platformer share a style, so staying within a series keeps mixed packs consistent.
- **Trade-off:** A shared grade unifies quickly but can flatten deliberate color accents; recoloring takes longer but keeps control.
- **Sources:** [1](https://mekaigames.com/devlog/free-psx-low-poly-assets) [2](https://www.wayline.io/blog/unity-asset-pack-visual-consistency) [3](https://oryn.dev/blog/kenney-assets)
- **Linked challenges:** `pairs_with` `ch_asset_pack_scale_reference_check`: Scale and texel checks happen in the same test scene.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.55.

### Low-poly palette textures lose colors or band after engine import (`ch_lowpoly_palette_texture_import_compression`)
- **Symptom:** Low-poly props turn brown, speckled or banded after import even though the material did not change.
- **Fix:** For GLB palettes in Godot set Embedded Image Handling to Embed as Uncompressed, or set extracted PNGs to Lossless, disable mipmaps and disable Detect 3D compression. In Unity disable compression or use High Quality and disable mipmaps for small palettes.
- **Concrete settings & micro-insights:**
  - Prop Foundry (Godot 4.3): Godot extracts embedded GLB textures and, when a scene first uses one, prints that the texture was detected as used in 3D and switches it to VRAM Compressed; 4 by 4 block compression ruins palettes where every pixel is a different color.
  - Same article: set glTF Embedded Image Handling to Embed as Uncompressed and reimport; project default is importer_defaults scene gltf/embedded_image_handling = 3. The bench palette is 2 by 1 pixels and the house palette 3 by 3.
  - Same article: the switch happens when the editor first draws the scene, so a command-line first import can look right; check colors after opening the scene in the editor.
  - Saved Pixel palette workflow: Unity set Max Size to the palette size and disable compression or use High Quality; disable mipmaps for small palettes or pad between strips. Godot choose Lossless and disable mipmaps.
  - Same workflow: one shared palette and material lets the engine batch the whole environment into one texture bind.
- **Trade-off:** Uncompressed palettes cost almost nothing because they are tiny, but the same rule does not apply to large photographic textures.
- **Sources:** [1](https://propfoundry.app/blog/low-poly-assets-godot/) [2](https://savedpixel.com/blog/texture-low-poly-game-assets-fast)
- **Linked challenges:** `pairs_with` `ch_godot_texture_import_pixel_art`: Same lossless-import rule for pixel art.; `pairs_with` `ch_asset_pack_texel_filter_color_match`: Palette colors must survive import before packs can be matched.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.45.

### An asset pack's license changes after download, or its pages disagree about the license (`ch_asset_license_drift_keep_downloaded_license`)
- **Symptom:** A pack page says CC0 but the author's license page shows a newer custom license, or a re-download brings different terms than the copy already in the project.
- **Fix:** Keep the license file shipped inside each download next to the asset. Record title, author, source page, license and version, and download date. When pages disagree, follow the license file from the copy you downloaded and re-check before redistributing assets as assets.
- **Concrete settings & micro-insights:**
  - Quaternius Asset License (QAL) v1.0, last updated 8/28/2026: free for personal, educational and commercial use with no credit, but no reselling or redistributing the assets themselves as assets, even modified.
  - QAL section 7: updated versions may apply to future releases; changes do not apply retroactively to assets already obtained under an earlier version.
  - Futigo license survey (read 15 November 2026): Quaternius license page shows QAL v1.0 while its FAQ and the three pack pages opened still say CC0; keep the license file inside the download you used.
  - Same survey: OpenGameArt and Sketchfab say an author may change a license later and the license received still applies; a dated record shows which one that was.
  - itch.io devlog (29 March 2025): one creator moved Micro Character Bases, 1-Bit Icons and Micro Tileset - Overworld & Dungeon to CC0 and updated descriptions; license changes can also loosen terms.
  - Oryn (Kenney pages read 3 November 2026): Kenney downloads include a license file; keep the ZIP with it.
- **Trade-off:** Keeping original downloads uses disk space but preserves proof of the terms that applied.
- **Sources:** [1](https://quaternius.com/license.html) [2](https://futigo.io/insights/free-game-asset-libraries-licences-2026) [3](https://itch.io/blog/914495/moving-some-asset-packs-into-the-public-domain) [4](https://oryn.dev/blog/kenney-assets)
- **Linked challenges:** `pairs_with` `ch_asset_license_cc_gpl_traps`: License traps also include share-alike and DRM terms.; `requires` `qr_reuse_asset`: Reuse needs a recorded license.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### itch.io asset license forbids AI training, generative asset services or redistribution (`ch_itch_asset_license_extra_restrictions`)
- **Symptom:** An agent plans to feed downloaded art into a generator, share source files with collaborators outside the project, or bundle assets into a pack, and the asset license forbids it.
- **Fix:** Read the creator's license text, not just 'free' or 'paid'. Allow normal use inside the game, but do not use assets for AI training, evaluation or datasets, or in systems that generate derivative assets for third parties, when the license forbids it. Do not redistribute source files. If it is the best fit, offer it with informed choice (playbooks/informed-license-choice.md): explain these conditions and a free alternative in plain words, let the creator decide, record the choice and obligations, and check them before release.
- **Concrete settings & micro-insights:**
  - Yutami 'General Paid Asset License' on itch.io (21 April 2025): commercial use in unlimited products is allowed; assets may not be resold, redistributed or shared as standalone files, even modified.
  - Same license: assets may not be used to train, fine-tune, evaluate or otherwise contribute to AI systems, machine learning models or datasets, including LLMs.
  - Same license: assets may not be incorporated into software, services or systems that automatically generate or distribute derivative assets, artwork or products for third parties; blockchain, NFT and Web3 use is also excluded.
  - Futigo survey: itch.io has no asset licence of its own; the real conditions are whatever the creator wrote on the page.
  - itch.io support thread (2022): buyers own the project and keep access to files uploaded later, and a creator can overwrite a file by uploading another with the same name, so a later download can differ from the original.
- **Trade-off:** Custom licenses vary widely; a strict license can still allow shipping the game while blocking reuse in tooling.
- **Sources:** [1](https://itch.io/blog/929708/general-paid-asset-license) [2](https://futigo.io/insights/free-game-asset-libraries-licences-2026) [3](https://itch.io/t/2276107/quick-question-about-updating-an-art-asset-pack)
- **Linked challenges:** `pairs_with` `ch_asset_license_drift_keep_downloaded_license`: Record the license text that applied at download.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.66.

### Pixel-art character or camera jitters by one pixel when the camera follows the player (`ch_godot_pixel_camera_float_jitter`)
- **Symptom:** With Snap 2D Transforms to Pixel on, the player or background hops back and forth by a pixel while moving straight.
- **Fix:** If the camera is a child of the player, set the camera position to the rounded player position after movement. Alternatively render to a slightly larger SubViewport and offset it by the fractional remainder for smooth motion. Use stretch mode Viewport with integer scale.
- **Concrete settings & micro-insights:**
  - Godot forum 'Pixel Art Jittering' (topic 75305, Godot 4.2.2 and 4.3): the camera attached to the character keeps the float position while the sprite renders at the rounded position; setting camera.global_position = global_position.round() after movement fixed straight movement.
  - Same thread: diagonal stepping is a separate problem caused by snapping float positions, and needs custom diagonal logic.
  - Same thread: practitioners recommend Snap 2D Transforms to Pixel alone, stretch mode Viewport, and no camera zoom for pixel-perfect games; set scale mode to integer.
  - Godot ProjectSettings: snap_2d_transforms_to_pixel rounds positions and can look less smooth with Camera2D smoothing; it is not recommended together with snap_2d_vertices_to_pixel.
  - Godot PR #87297 'Stabilize snapping 2D transforms to pixel' changed sprite and CanvasItem snapping from floor to round and stopped flooring the canvas (camera) transform separately.
  - Moonflower Games: a snapped camera jitters; render to a SubViewport 1 px larger on each side and offset the container by the fractional remainder.
- **Trade-off:** A rounded camera is crisp but steps; a smooth sub-pixel camera needs an oversized viewport and a shader.
- **Sources:** [1](https://forum.godotengine.org/t/pixel-art-jittering/75305.json) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/ProjectSettings.xml) [3](https://patch-diff.githubusercontent.com/raw/godotengine/godot/pull/87297.patch) [4](https://apples.moonflowergames.com/articles/pixel-art-smooth-camera-anti-aliasing/)
- **Linked challenges:** `pairs_with` `ch_pixel_perfect_subpixel_motion`: Movement remainders and camera snapping interact.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.5.

### Pixel-art movement alternates one-pixel and two-pixel steps because speed and tick rate disagree (`ch_pixel_speed_physics_tick_alignment`)
- **Symptom:** A character moving at a constant speed jitters: one frame it moves one pixel, the next two.
- **Fix:** Move in _physics_process, set the Camera2D update mode to Physics, and pick a speed in pixels per second that divides evenly by the physics ticks per second (for example 60 px/s at 60 ticks), or change the tick rate to match the speed. Avoid normalizing diagonal speed if it breaks that alignment.
- **Concrete settings & micro-insights:**
  - Godot issue #93048 via gitmemories (Godot 4.2.2, scaled SubViewport with pixel snapping): a reply explains the player moves at a speed that is not a multiple or divider of the 60 Hz physics step, so one frame moves one pixel and the next two.
  - Same reply: fix by moving in _physics_process, setting Camera2D update mode from Idle to Physics, and changing SPEED 70 to 60; or keep 70 and set Physics Ticks per Second to 70.
  - Same reply: normalized diagonal movement multiplies speed by about 0.707, which rarely aligns to the tick rate.
  - Same reply: enable physics interpolation when using tick rates that are not multiples of 60, because those cause visible jitter on 60 Hz displays.
  - Godot jitter and stutter docs: physics tick values that are multiples of the monitor refresh rate, such as 120, 180 and 240, work best when physics interpolation is disabled.
- **Trade-off:** Matching speed to ticks constrains design speeds; interpolation smooths other tick rates but adds latency.
- **Sources:** [1](https://gitmemories.com/godotengine/godot/issues/93048) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/rendering/jitter_stutter.rst)
- **Linked challenges:** `pairs_with` `ch_godot_pixel_camera_float_jitter`: Camera and movement timing must agree.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.62.

### Pixel art shows uneven pixel sizes or gaps after the window is resized (`ch_pixel_art_non_integer_window_scale`)
- **Symptom:** Pixels look different sizes, thin lines change width, or seams appear between tiles when the window size changes.
- **Fix:** Set stretch mode to viewport and stretch scale mode to integer so the scale rounds down to a whole number, with black bars if needed. Use a base such as 640x360, which scales evenly to 1280x720, 1920x1080, 2560x1440 and 3840x2160.
- **Concrete settings & micro-insights:**
  - Godot multiple resolutions docs: with a 640x360 base in a 1366x768 window, fractional scaling displays at about 2.133x and uneven pixel sizes; integer scaling displays 1280x720 at 2x with black bars.
  - Same docs: pixel art games mostly use viewport sizes between 256x224 and 640x480; 640x360 scales to 1280x720, 1920x1080, 2560x1440 and 3840x2160 without black bars under integer scaling.
  - Same docs: the 1-pixel height reduction in Fullscreen mode can change integer scaling.
  - Godot forum 'Fine tuning camera zoom in pixel art' (topic 122564, Godot 4.5): zooming the camera distorted pixels; 480x270 does not scale by a whole number to 720p; shimmering environment was fixed by changing stretch mode to viewport.
  - Godot forum 'How to prevent grid lines in tilemap after resizing window' (topic 72680, Godot 4.2.1): gaps appeared between isometric tiles after resizing with canvas_items stretch and fractional scale mode; enabling the snap settings did not fix it.
- **Trade-off:** Integer scaling keeps pixels even but adds black bars or crops on odd window sizes.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/rendering/multiple_resolutions.rst) [2](https://forum.godotengine.org/t/fine-tuning-camera-zoom-in-pixel-art/122564.json) [3](https://forum.godotengine.org/t/how-to-prevent-grid-lines-in-tilemap-after-resizing-window/72680.json)
- **Linked challenges:** `pairs_with` `ch_texture_atlas_mip_bleeding`: Tile seams and uneven scaling both show lines between tiles.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.4.

### Rotated or diagonal pixel art changes shape as the camera moves (`ch_godot_snap_vertices_rotated_pixel_art`)
- **Symptom:** Diagonal lines on rotated sprites shimmer or change shape whenever the camera moves, although they were steady before.
- **Fix:** Disable Snap 2D Vertices to Pixel and keep only Snap 2D Transforms to Pixel if snapping is needed. For 45-degree tilemaps consider isometric TileSet mode or pre-rotated art.
- **Concrete settings & micro-insights:**
  - Godot forum topic 50577 (Godot 4.3.dev4, 640x360 pixel art): rotated graphics became unstable after updating from dev3, and diagonal lines on a sunken ship changed as the camera moved.
  - Same thread: disabling Snap 2D Vertices to Pixel fixed it; a reply suggested isometric tileset mode for 45-degree tilemaps, or scaling such a tilemap by sqrt(2).
  - ProjectSettings: snap_2d_vertices_to_pixel snaps final vertex positions, not transforms, and should not be combined with transform snapping.
  - Godot forum topic 75305: one user reported using both snap settings with 2x scene scaling, but the original poster wanted 1x and did not adopt it.
- **Trade-off:** Vertex snapping can crisp axis-aligned art but destabilizes rotated art.
- **Sources:** [1](https://forum.godotengine.org/t/moved-from-4-3-dev3-to-4-3-dev4-rotated-pixel-art-recalculates-with-camera-move/50577.json) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/ProjectSettings.xml) [3](https://forum.godotengine.org/t/pixel-art-jittering/75305.json)
- **Linked challenges:** `pairs_with` `ch_godot_pixel_camera_float_jitter`: Choose one snapping strategy.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.58.

### Unity pixel-art sprites jitter or change width with the Pixel Perfect Camera (`ch_unity_pixel_perfect_camera_jitter`)
- **Symptom:** Sprites shake while moving, pixel widths change, or a follow camera makes the scene stutter even with Pixel Perfect Camera enabled.
- **Fix:** Keep the camera still and compare a fixed Game view at an integer scale. Match the sprite importer Pixels Per Unit to Assets Pixels Per Unit, use Point filtering and no compression. Choose Upscale Render Texture or Pixel Snapping, then restore movement, Rigidbody2D interpolation and camera follow one at a time.
- **Concrete settings & micro-insights:**
  - Unity URP Pixel Perfect Camera reference: Grid Snapping offers None, Pixel Snapping (aligns sprites to the pixel grid without changing Transform positions) and Upscale Render Texture (renders near the Reference Resolution, then upscales, giving unaliased and unrotated pixels).
  - Same reference: Crop Frame options include Windowbox and Stretch Fill; Reference Resolution sets the sprite pixels across the view, for example 320x180.
  - Unity troubleshooting article (updated 2026-11-23, URP 14 / Cinemachine 2.9): uneven pixels at rest point to import or scaling; jitter only during motion points to grid alignment or physics, rendering and camera update mismatch.
  - Same article: for PPU 16 one art pixel spans 1/16 world unit; do not quantize a physics body's position every rendered frame, because it can fight interpolation and a separately rounded camera.
  - Same article: a pivot that moves between animation frames can look like jitter with the camera stopped; verify in a Player build, not a scaled Game view.
  - Same article: with Cinemachine 2.9 use the Cinemachine Pixel Perfect extension; camera blends can temporarily lose pixel-perfect framing.
- **Trade-off:** Upscale Render Texture gives unrotated pixels but renders at low resolution; Pixel Snapping keeps resolution but can step.
- **Sources:** [1](https://docs.unity3d.com/Manual/urp/2d-pixelperfect-ref.html) [2](https://unity-trouble-atlas.7colorsgame.com/en/article/unity-2d-sprite-jitter-pixel-perfect/)
- **Linked challenges:** `pairs_with` `ch_godot_pixel_camera_float_jitter`: Same symptom in Godot.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### Cascaded shadows shimmer when the camera moves or turns despite texel snapping (`ch_godot_csm_radius_camera_invariant`)
- **Symptom:** Shadow edges crawl or shimmer as the camera moves or rotates, even though cascade positions are snapped to texels.
- **Fix:** On engines before the fix, reduce shimmer by lowering shadow Max Distance, raising shadow map size, and avoiding frequent FOV changes. Engine fix: compute cascade radius from view-space endpoints, then transform the center back to world space.
- **Concrete settings & micro-insights:**
  - Godot PR #126810 (22 Dec 2026): using world-space endpoints to compute a bounding sphere gives an unstable radius from floating-point precision, so moving or turning the camera shimmers shadows despite texel snapping.
  - Same PR: computing radius from the view-space camera matrix depends only on projection parameters that do not normally change; it mostly stabilizes shadows, though snapping still does not guarantee static shadows stay identical frame to frame.
  - Same PR: the center still uses a naive endpoint average; a tighter fit was estimated to gain about 5% more shadow resolution in the first cascade at the default FOV.
  - Godot lights and shadows docs: PSSM splits the view frustum into 2 or 4 areas; default directional shadow mode is 4 splits; an object large enough to appear in all four splits is rendered five times in total.
- **Trade-off:** View-space radius stabilizes cascades but does not fix all snapping edge cases.
- **Sources:** [1](https://patch-diff.githubusercontent.com/raw/godotengine/godot/pull/126810.patch) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/3d/lights_and_shadows.rst)
- **Linked challenges:** `pairs_with` `ch_shadow_acne_peter_panning`: Bias artifacts are separate from cascade shimmer.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.7.

### Two-split directional shadows jitter because the snap unit does not match the split layout (`ch_godot_two_split_shadow_stabilization`)
- **Symptom:** Shadow edges crawl as the camera moves when DirectionalLight3D uses 2 splits.
- **Fix:** Prefer an engine version that includes the 2-split stabilization fix. Stabilization trades some shadow resolution for edges that do not move.
- **Concrete settings & micro-insights:**
  - Godot PR #82974 'Directional 2 Split Shadow Stabilization Fix' (7 Oct 2023): the snap unit changed from (radius + soft_shadow_expand) * 2.0 / texture_size to * 4.0 / texture_size.
  - Same patch comment: snapping stabilizes the shadow so potential jaggies do not move, at the cost of some wasted resolution; the quality increase is considered well worth it.
  - Godot lights and shadows docs: split distances are relative to camera far or shadow Max Distance; tweaking the first split is common to give more detail to close objects.
- **Trade-off:** Snapping wastes some shadow map resolution to keep edges stable.
- **Sources:** [1](https://patch-diff.githubusercontent.com/raw/godotengine/godot/pull/82974.patch) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/3d/lights_and_shadows.rst)
- **Linked challenges:** `pairs_with` `ch_godot_csm_radius_camera_invariant`: Both are cascade stability fixes.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.6.

### Soft shadows show a dithered or noisy pattern (`ch_godot_shadow_dither_taa_filter`)
- **Symptom:** Shadows look grainy or dithered, especially with a large blur value.
- **Fix:** Increase Soft Shadow Filter Quality, or enable TAA or set Scaling 3D Mode to FSR2. Keep the camera near-far range shallow and shadow map resolution high. For orthographic views a single orthogonal shadow map is usually enough.
- **Concrete settings & micro-insights:**
  - Godot forum 'Why are my shadows dithered?' (topic 142905, Godot 4.7.1): dithering is caused by a low number of samples for a relatively large blur value; the same blur looks smaller with 4 cascades.
  - Same thread: keep camera near-far range as shallow as possible and shadow map resolution as high as possible to maximize shadow map area per scene pixel.
  - Same thread (Calinou): enable TAA or FSR2 so the shadow dithering pattern changes every frame and temporal antialiasing smooths it out.
  - Godot PR #61834 (26 May 2023) jitters the shadow map dithering pattern across frames when TAA is enabled, and also when FSR2 is enabled.
  - Same thread: with an orthogonal camera, cascades give no real benefit, so the orthogonal single map is sufficient.
- **Trade-off:** Higher filter quality costs GPU time; TAA smooths dither but can add ghosting on moving objects.
- **Sources:** [1](https://forum.godotengine.org/t/why-are-my-shadows-dithered/142905.json) [2](https://patch-diff.githubusercontent.com/raw/godotengine/godot/pull/61834.patch)
- **Linked challenges:** `pairs_with` `ch_shadow_acne_peter_panning`: Shadow quality tuning overlaps bias tuning.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.5.

### Directional shadows flicker in a VR headset but stay stable in the editor or simulator (`ch_godot_vr_directional_shadow_tracking_flicker`)
- **Symptom:** Shadows on static buildings flicker at the edges with the slightest head movement in VR, while the editor viewport and a headset simulator look stable.
- **Fix:** Test with the real headset, not only the editor or simulator. Try shorter shadow Max Distance, fewer cascades, baked lighting for static scenes, or blob shadows. Record engine version because cascade stability fixes land over time.
- **Concrete settings & micro-insights:**
  - Godot forum topic 137013 (Godot 4.6.2, Forward+, PCVR streaming): shadows from a DirectionalLight3D on static buildings flicker at edges with slight head movement, only during VR runtime.
  - Same post: Directional Shadow Size 8192, Soft Shadow Filter Quality Soft (Ultra), Blend Splits enabled and MSAA 3D 4x did not resolve it; Mobile and Compatibility renderers also showed it.
  - Same post: with MetaXRSimulator the shadows were stable; flicker appeared only with real 6DOF tracking, which the author links to CSM texel snapping reacting to micro-movements.
  - Godot PR #126810 (Dec 2026) addresses cascade radius instability from camera movement; whether it resolves VR tracking flicker is not established here.
- **Trade-off:** Baked or blob shadows are stable but lose dynamic shadowing.
- **Sources:** [1](https://forum.godotengine.org/t/godot-4-6-severe-directionallight3d-shadow-flickering-jittering-in-vr-forward/137013.json) [2](https://patch-diff.githubusercontent.com/raw/godotengine/godot/pull/126810.patch)
- **Linked challenges:** `pairs_with` `ch_godot_csm_radius_camera_invariant`: Cascade radius instability is one candidate cause.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.66.

### Unity shadows flicker far from the world origin (`ch_unity_shadow_flicker_camera_relative`)
- **Symptom:** Shadows flicker when the camera or scene is far from the world origin.
- **Fix:** Enable Project Settings > Graphics > Culling Settings > Camera-Relative Culling > Shadows so Unity uses the camera as the relative position for shadow calculations.
- **Concrete settings & micro-insights:**
  - Unity Manual 'Troubleshooting shadows' (6000.2): shadows might flicker far from the camera; if shadows are closer to the camera than the world space origin, enable camera-relative culling, which uses the camera as the relative position for shadow calculations and reduces flickering.
  - Unity shadow cascade implementation details (6000.7): perspective aliasing makes shadow map pixels near the camera look enlarged; cascades split the frustum so the near zone uses a separate shadow map at reduced size with the same resolution.
  - Same Unity troubleshooting page: for complex geometry, low LOD meshes or primitives can cast shadows, or blob shadows can replace real-time shadows.
- **Trade-off:** Camera-relative culling changes precision behavior; check other culling effects when enabling it.
- **Sources:** [1](https://docs.unity3d.com/6000.2/Documentation/Manual/ShadowPerformance.html) [2](https://docs.unity.com/en-us/engine/6000.7/manual/lighting-overview/shadows/shadow-realtime/shadow-cascades/implementation-details)
- **Linked challenges:** `pairs_with` `ch_reversed_z_depth_precision`: Precision limits also cause distant z-fighting.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### Directional shadows are blocky near the camera or cost too much with many cascades (`ch_directional_shadow_distance_split_budget`)
- **Symptom:** Nearby shadows look blocky, a line shows where cascades change, or shadow rendering costs too much.
- **Fix:** Set shadow Max Distance to what the scene needs. Adjust the first split for close objects. Turn on Blend Splits only if split transitions look bad, since it sacrifices detail and performance. Use orthogonal single-map shadows for shallow or orthographic views.
- **Concrete settings & micro-insights:**
  - Godot lights and shadows docs: a lower shadow Max Distance gives better-looking shadows and better performance because fewer objects are included.
  - Same docs: Blend Splits smooths split transitions but sacrifices detail and performance.
  - Same docs: default directional mode is PSSM 4 splits; an object in all four splits is rendered five times including the scene pass.
  - Same docs: if Max Distance fully covers the scene, Fade Start can be raised to 1.0; otherwise shadows get cut off suddenly.
  - Godot forum topic 142905: increasing directional shadow size helped dithered shadows; cascades near the camera cover less scene space and so give more resolution.
- **Trade-off:** More cascades improve near detail but add shadow render passes.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/3d/lights_and_shadows.rst) [2](https://forum.godotengine.org/t/why-are-my-shadows-dithered/142905.json)
- **Linked challenges:** `pairs_with` `ch_mobile_per_mesh_light_limits`: Shadow cost adds to mobile lighting limits.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.42.

### Asking an agent to 'push the realism' or 'make it AAA' gives weak or unpredictable polish (`ch_named_rendering_terms_polish_pass`)
- **Symptom:** A polish request makes little difference, or changes the scene in ways the creator did not ask for.
- **Fix:** Rewrite 'make it realistic' as specific techniques that fit the art style: volumetric lighting, PBR materials with roughness variation, planar reflections, atmospheric perspective, depth of field for non-gameplay shots. Change one at a time, keep gameplay and camera fixed, and compare before and after from the same angle.
- **Concrete settings & micro-insights:**
  - X post by @mikewty (27 Dec 2026): five terms with prompts: volumetric lighting (rays through canopy fading into mist), PBR with roughness, metallic and normal maps plus subtle imperfections, real-time planar reflections on water with ripple distortion, atmospheric perspective (lower contrast and saturation on distant buildings plus blue haze), and cinematic depth of field focused on the character's eyes.
  - Reply by @penpd2: 'push the realism' gives the model nothing to optimize, while 'volumetric lighting' names a technique with known parameters.
  - AAA prompt list reposted by @simplifyinAI (27 Dec 2026) and Copybook tip page: HDRI lighting, PBR materials, shadows and reflections, atmospheric depth, color grading and tone mapping, subtle bloom and motion blur, TAA; keep gameplay unchanged; compare screenshots from the same camera angle.
  - Copybook page notes the AAA tip conflicts with its pixel art rendering rules, which keep textures on Nearest, use whole-number scaling and avoid blur; the AAA list adds anti-aliasing and motion blur.
  - Copybook says the AAA prompt 'worked when we ran it' with Opus 5.6 on 24 Dec 2026; that is the author's claim, not an independent measurement.
- **Trade-off:** Named techniques are precise but must match the chosen art style and the target device budget.
- **Sources:** [1](https://x.com/mikewty/status/2137124212347212060) [2](https://x.com/simplifyinAI/status/2137196764759470184) [3](https://copybook.page/t/make-your-ai-built-game-look-aaa)
- **Linked challenges:** `pairs_with` `qr_visual_polish`: Quick reference for vague polish requests.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.35.

### Asking for reflections makes dry ground look wet or rain-soaked (`ch_reflection_request_wet_street_side_effect`)
- **Symptom:** After a request to add reflections, a dry street looks like it just rained.
- **Fix:** Name the surface and its material: reflective only on water, glass, polished floors or puddles. Keep dry ground at its original roughness. If wetness is wanted, drive it with a wetness mask so only puddles become mirror-like.
- **Concrete settings & micro-insights:**
  - X post by @simplifyinAI (27 Dec 2026) and Copybook tip: asked to add reflections, the model made the entire street look like it had just rained; same street and angle, about 9 minutes apart.
  - Three.js reflections guide (30 Nov 2026): wetness is mostly a material change; darken albedo by roughly 30-50% where wet; lower roughness to about 0.05-0.15 in puddles and 0.3-0.5 for damp asphalt, keeping the original value where dry.
  - Same guide: flatten the normal map inside puddles and add ripple normals only inside the puddle mask.
  - Same guide: the cheapest believable result is usually an environment map plus a good roughness map; use a Reflector or SSR only for the one surface the viewer looks at.
- **Trade-off:** Strong reflections add realism on wet or polished surfaces but mislead on dry ones.
- **Sources:** [1](https://x.com/simplifyinAI/status/2137196764759470184) [2](https://copybook.page/t/make-your-ai-built-game-look-aaa) [3](https://threejsresources.com/guides/reflections)
- **Linked challenges:** `pairs_with` `ch_named_rendering_terms_polish_pass`: Scope each named technique to the right surfaces.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.64.

### Planar reflections cost an extra scene render per mirror and can be tone mapped twice (`ch_planar_reflection_cost_resolution`)
- **Symptom:** Frame rate drops after adding reflective floors or many puddles, or reflections look washed out.
- **Fix:** Render reflection targets at half resolution or lower for floors and water. Put puddles in one plane under one reflector with a mask. On mobile skip SSR and use environment maps plus roughness. Check that tone mapping is applied only once.
- **Concrete settings & micro-insights:**
  - Three.js reflections guide: a Reflector renders the scene a second time from a mirrored camera; half resolution is plenty for floors and water, full resolution only for a wall mirror.
  - Same guide: one render per mirror, so ten puddles at different heights are ten renders; keep puddles in one plane under one Reflector with a mask texture.
  - Same guide: washed-out reflections mean tone mapping twice, for example a custom Reflector shader copy plus an OutputPass.
  - Same guide: WebGPU reflector resolutionScale 0.25-0.5 for floors; bounces false stops reflectors rendering each other; SSR resolutionScale 0.5 on laptops.
  - Same guide: SSRPass and ReflectorForSSRPass were removed in three.js r188; on mobile skip SSR, use environment map plus roughness, render bloom at half resolution and halve rain count.
  - drei MeshReflectorMaterial: keep resolution low (512, range 256-1024) and blur above 0; use it on one floor only.
- **Trade-off:** Lower reflection resolution saves time but blurs reflections; blur can hide the lower resolution.
- **Sources:** [1](https://threejsresources.com/guides/reflections)
- **Linked challenges:** `pairs_with` `res_pmndrs_postprocessing`: Post-processing stack shares tone mapping.; `pairs_with` `ch_reflection_request_wet_street_side_effect`: Reflection choice affects perceived wetness.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.52.

### Large Gaussian splat scenes overload memory or sort cost on web and mobile (`ch_gaussian_splat_lite_streaming_budgets`)
- **Symptom:** A splat environment loads slowly, uses too much memory, or stutters while splats are sorted.
- **Fix:** Convert large captures to streamed RAD or SOG with LOD. Use the matching stream scheduler and set splatBudget for the device. On WebGL2 call update with waitForSort false for real-time rendering. Test on the target laptop or phone.
- **Concrete settings & micro-insights:**
  - Gaussian Splat Lite README (Apache-2.0, npm 2.0.0, peer three >=0.188.0): default streaming budget is 1.5 million Splats on mobile and 2.5 million on desktop; splatBudget overrides it.
  - RadStreamScheduler docs: defaults maxResidentCpuBytes 512 MiB mobile / 2 GiB desktop, maxResidentGpuBytes 256 MiB mobile / 1 GiB desktop; lodBehindPenalty default 5 treats content behind the camera as farther away; splatBudgetTolerance default 0.1 allows up to 10% extra splats.
  - Same docs: during a fade old and new detail overlap, so visible count can briefly exceed the selection limit; set splatBudgetTolerance 0 and fadeDurationMs 0 to stay within budget.
  - GaussianSplatRenderer docs: on WebGL2 update waits for sorting by default; for real-time rendering use waitForSort false, and later frames use the last completed order while sorting continues.
  - GSL 1.0 forum post by the author: WebGPU uses compute projection and culling with a 32-bit GPU radix sort; WebGL2 paths use asynchronous Worker/WASM sorting.
  - X replies to the v2.0 post: one reply jokes about a laptop GPU sorting a million splats in a Chrome tab; another notes loading multiple scenes for transitions is a long-standing technique.
- **Trade-off:** Higher budgets show more detail but cost memory and sorting time, especially on mobile.
- **Sources:** [1](https://raw.githubusercontent.com/WilliamLiu-1997/Gaussian-Splat-Lite/HEAD/README.md) [2](https://raw.githubusercontent.com/WilliamLiu-1997/Gaussian-Splat-Lite/HEAD/docs/RadStreamScheduler.md) [3](https://raw.githubusercontent.com/WilliamLiu-1997/Gaussian-Splat-Lite/HEAD/docs/GaussianSplatRenderer.md) [4](https://discourse.threejs.org/t/gaussian-splat-lite-1-0-webgpu-streaming-lod-and-depth-rendering-for-three-js/94234.json) [5](https://x.com/oliviscusAI/status/2130869655363538947)
- **Linked challenges:** `pairs_with` `res_spark_splats`: Spark is the MIT alternative already indexed.; `pairs_with` `res_playcanvas_supersplat`: SuperSplat edits and publishes splat scenes.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Players walk through walls in a Gaussian splat environment because splats have no surfaces (`ch_gaussian_splat_collision_proxy`)
- **Symptom:** A character floats through walls or falls through floors in a scanned splat scene, and NPCs cannot path.
- **Fix:** Generate collision from the splat: voxelize, seal the shell (external fill for rooms, floor fill for outdoors), carve navigable space with a capsule from a seed point, and export a collision mesh. Attach it as an invisible static mesh collider, and build the navmesh from the same mesh.
- **Concrete settings & micro-insights:**
  - PlayCanvas blog 'Turning a Gaussian Splat Into a Videogame' (2026): a splat has no surfaces, so physics is blind to it; splat-transform --collision-mesh voxelizes the splat, seals the shell, flood-fills the navigable interior from a seed and writes a .collision.glb used as a static mesh collider.
  - Same post example uses --voxel-size 0.05, --voxel-opacity 0.1, --voxel-external-fill and --voxel-carve 1.6,0.2.
  - PlayCanvas collision guide: --voxel-size default 0.05 world units; --voxel-opacity default 0.1; --voxel-external-fill dilation default 1.6 for rooms; --voxel-floor-fill for outdoor scenes; --voxel-carve defaults h 1.6, r 0.2.
  - Same guide: --collision-mesh smooth (default) is a marching-cubes mesh with lower triangle count; faces is watertight and matches the voxel volume exactly but has more triangles.
  - Same guide troubleshooting: if carve produces nothing, the seed is inside solid geometry or the capsule does not fit; if fill leaks through walls, increase its size or lower voxel opacity.
  - PlayCanvas blog: the same collision GLB fed a Recast navmesh; streamed SOG lets phones pull a lighter subset of a scene with a few million Gaussians.
- **Trade-off:** Voxel-derived colliders are quick but approximate thin details; smaller voxels raise fidelity and file size.
- **Sources:** [1](https://blog.playcanvas.com/turning-a-gaussian-splat-into-a-videogame/) [2](https://developer.playcanvas.com/user-manual/splat-transform/collision/)
- **Linked challenges:** `pairs_with` `ch_gaussian_splat_lite_streaming_budgets`: Streaming controls rendering cost; collision is separate.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.68.

### Regular 3D characters and props look pasted onto a Gaussian splat environment (`ch_splat_scene_mesh_lighting_mismatch`)
- **Symptom:** The player character, NPCs or pickups look like cutouts under flat lighting inside a photoreal splat.
- **Fix:** Bake a grid of lightness probes by rendering the splat from each probe into a small cube map, average luminance, and at runtime sample the grid at each dynamic mesh position to set its exposure.
- **Concrete settings & micro-insights:**
  - PlayCanvas blog splat game write-up: splats carry their lighting baked into every Gaussian, so ordinary lit PBR meshes stand out unless they inherit the splat's lighting.
  - Same post: probes on a 1-metre grid 1 metre above the ground; each probe renders 6 cube faces into a 16x16 target and averages luminance with Rec. 601 weights 0.299 r + 0.587 g + 0.114 b.
  - Same post: runtime scripts bilinearly sample lightness.json at the mesh position, remap to an exposure range and set exposure per mesh instance.
  - Same post: the demo build is 68 MB with the splat environment streamed separately.
- **Trade-off:** A lightness grid matches brightness but not light direction or color.
- **Sources:** [1](https://blog.playcanvas.com/turning-a-gaussian-splat-into-a-videogame/)
- **Linked challenges:** `pairs_with` `ch_gaussian_splat_collision_proxy`: Both are needed to make a splat playable.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.7.

### Clicking or shooting at a splat hits a surface that edits or shader modifiers moved or hid (`ch_splat_picking_raycast_edit_mismatch`)
- **Symptom:** A click selects a part of a splat scene that was hidden or moved by an edit, or misses the visible surface.
- **Fix:** Use GPU picking (pick or pickPoints) after edits or shader modifiers; it estimates where accumulated opacity along the ray first reaches pickOpacity. Use plain raycasting only on unedited splats.
- **Concrete settings & micro-insights:**
  - Gaussian Splat Lite SplatMesh docs: Three.js raycasting ignores display fades, edits and shader modifiers; wait for mesh.initialized before raycasting; minRaycastOpacity default 0.1.
  - GaussianSplatRenderer docs: GPU picking accounts for edits and shader modifiers; pickOpacity default 0.3, greater than 0 and at most 1; returns null if opacity never reaches it.
  - README: SDF edits recolor or hide parts of a model without moving Splats; shader modifiers move, resize or recolor Splats as they are drawn.
  - README feature list does not mention portals or per-splat physics, which the promotional X post claimed; treat those claims as unverified marketing until shown in docs.
- **Trade-off:** GPU picking is asynchronous and costs a GPU pass; raycasting is simpler for static splats.
- **Sources:** [1](https://raw.githubusercontent.com/WilliamLiu-1997/Gaussian-Splat-Lite/HEAD/docs/SplatMesh.md) [2](https://raw.githubusercontent.com/WilliamLiu-1997/Gaussian-Splat-Lite/HEAD/docs/GaussianSplatRenderer.md) [3](https://raw.githubusercontent.com/WilliamLiu-1997/Gaussian-Splat-Lite/HEAD/README.md)
- **Linked challenges:** `pairs_with` `ch_gaussian_splat_collision_proxy`: Picking is not collision.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.64.

### A code-authored realistic human demo is hard to reuse as a game character (`ch_code_authored_realistic_human_reuse_cost`)
- **Symptom:** A creator wants a realistic character like a viral code-only human demo, but the code is a bespoke renderer that does not export a rigged game character.
- **Fix:** Treat such demos as rendering references. For game characters prefer rigged, license-checked models. If reusing code, check license, renderer requirements (WebGPU, discrete GPU), startup time and memory, and whether the asset can be exported to the target engine.
- **Concrete settings & micro-insights:**
  - nobody README (MIT, Ediz Ege Mercan): source is 17,679 lines of code in 394 files, shaders included; built file is a single HTML of about 3.3 MB (2.5 MB gzipped).
  - Same README: the head is one control mesh subdivided three times into about 165,000 points; the cheek uses 51,855 tetrahedra solved 480 times per second; 197,162 hairs.
  - Same README: the face was measured from portraits that Gemini generated; the portraits and the measuring scripts are not in the repository, so the measurement cannot be repeated. Measured tables are about a third of the source by size but only 84 lines.
  - Codrops page for nobody: needs WebGPU and a dedicated graphics card, Chrome 135 or newer; first visit takes about half a minute on an RTX 4060 Ti and uses about 4 GB of memory; high-end phones get a lighter version and run it slowly.
  - Replies to @ediz_mercan's post: one says 17,000 lines with zero re-usability is not a brag; another asks whether it is a pixel-streamed Unreal web demo of a rigged MetaHuman.
- **Trade-off:** Code-only characters give full procedural control but cost startup compute and are hard to retarget or reuse.
- **Sources:** [1](https://raw.githubusercontent.com/EddizEge/nobody/main/README.md) [2](https://raw.githubusercontent.com/EddizEge/nobody/main/LICENSE) [3](https://tympanus.net/codrops/discover/nobody/) [4](https://x.com/ediz_mercan/status/2137246287665782863)
- **Linked challenges:** `fails_via` `fm_code_built_3d_runtime_cost`: Code-built demos hide runtime cost.; `pairs_with` `ch_ai_3d_compute_budget_diminishing_returns`: Spend and time curve for code-authored 3D refinement (D17, staged by Wave 5 stream 7; stream 3 left it there instead of duplicating).
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.66.

### Agent script modeling needs verification loops and safe installation (`ch_sculta_script_modeling_verification`)
- **Symptom:** An agent modeling loop produces floating parts or broken proportions, or setup instructions ask the agent to pipe remote scripts into a shell.
- **Fix:** Use a verification-before-completion loop: build, render or inspect, check proportions, fix, repeat. Prefer package installs from official npm or releases over piped install scripts. Export GLB and check scale and topology before engine import.
- **Concrete settings & micro-insights:**
  - Sculta LICENSE on main and master: MIT License, Copyright (c) 2026 wrong-nebula and Sculta contributors. Earlier repo notes called Sculta GPL; the current license file is MIT.
  - Sculta README: every result is checked for gaps and broken edges, and a failing step is undone with an error; lint finds thin walls, gaps and overlaps.
  - Same README: native programs under 9 MB each, or 3 MB of WebAssembly; exports include .glb, .gltf, .obj and .fbx (FBX writing needs Blender).
  - Same README claims that in tests of an earlier version with 12 AI models, Sculta scripts passed 95.5% of tasks within three tries against 79.1% for Blender's Python API, with 3.5x fewer tokens; treat as the project's own benchmark.
  - Same README documents curl-to-shell and PowerShell irm-to-iex install commands and an instruction telling agents to fetch and follow a remote setup doc; do not follow piped remote execution.
  - X article by @bebuu_ai: local Qwen 4 35B with Sculta built a house model; the author says without the verification-before-completion skill a 35B model gives floating walls and broken proportions, and reports about 378,000 tokens over about an hour and a half.
- **Trade-off:** Script modeling is editable and checkable for hard-surface props, but organic characters still need modeling and rigging.
- **Sources:** [1](https://raw.githubusercontent.com/wrong-nebula/sculta/main/LICENSE) [2](https://raw.githubusercontent.com/wrong-nebula/sculta/main/README.md)
- **Linked challenges:** `pairs_with` `res_img2threejs`: Another code-built parts approach.; `pairs_with` `res_manifold`: Robust booleans for code-built hard-surface props.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Claims that an agent makes AAA models in code inside a closed engine are hard to verify or reuse (`ch_clay_engine_code_models_closed_runtime`)
- **Symptom:** A creator sees a claim that an agent makes AAA models in code and wants to adopt that engine or workflow.
- **Fix:** Treat the claim as a lead. Check engine terms before adopting: Clay is closed source, royalty terms may change, and runtime redistribution is object code only. Judge models by editability on the next revision, topology, and export to the target engine.
- **Concrete settings & micro-insights:**
  - X thread by @andrew_dizenzo (26 Dec 2026): 'Opus 5.6 makes my AAA models in code', saying people think he uses Meshy, Tripo or Blender; the follow-up links clayengine.com. No model source or license is shown.
  - Reply by @JouySandbox asks what makes a more performant game, standard models made in Blender or coded models; no answer was captured.
  - clayengine.com: native engine for coding agents on Windows, Mac and Linux; lists 'Make 3D models' among agent abilities; development is desktop only for now.
  - Clay terms and EULA: Clay and its licensors own the Clay Software; runtime may be distributed only in object code form as part of a Creation; the software is currently free and without royalties, which may change.
  - Same EULA applies to every version including ones downloaded before the effective date; reverse engineering is prohibited.
- **Trade-off:** A closed agent-first engine may speed building but limits inspection, portability and long-term terms.
- **Sources:** [1](https://x.com/andrew_dizenzo/status/2136654728155296006) [2](https://clayengine.com/) [3](https://clayengine.com/terms)
- **Linked challenges:** `pairs_with` `ch_code_authored_realistic_human_reuse_cost`: Both are code-authored 3D claims to judge for reuse.; `fails_via` `fm_code_built_3d_runtime_cost`: Runtime and portability must be checked.
- **Evidence prior:** early experimental, validity 0.5, novelty 0.6.

### Diagonal pixel-art movement steps unevenly even when straight movement is smooth (`ch_pixel_art_diagonal_stepping`)
- **Symptom:** After fixing straight-line jitter, a character moving diagonally still shows uneven pixel steps, like a staircase that changes rhythm.
- **Fix:** Treat diagonal stepping separately from camera jitter. Decide whether diagonal movement should snap positions or follow custom stepping logic, and test diagonal motion at fractional offsets such as 0, 0.25 and 0.5 of a pixel. Avoid speed normalization that breaks alignment with the physics tick.
- **Concrete settings & micro-insights:**
  - Godot forum 'Pixel Art Jittering' (topic 75305): diagonal stepping is the natural behavior of snapping pixels when the underlying positions are floats; it usually needs custom code that snaps positions when moving diagonally, or logic for how the game interprets intermediate positions.
  - Same reply: the look depends on the fractional offset. In the demonstration, the left box starts on a whole number, the middle is offset by 0.25 and the right by 0.5.
  - Same thread: after rounding the follow camera, straight movement was fixed, but diagonal stepping remained and was described as a different problem.
  - Godot issue #93048 via gitmemories: normalizing diagonal speed multiplies it by about 0.707, which rarely aligns to the physics tick rate, so diagonal movement can jitter for a timing reason as well.
- **Trade-off:** Custom diagonal stepping can look even but changes the exact path and speed of diagonal movement.
- **Sources:** [1](https://forum.godotengine.org/t/pixel-art-jittering/75305.json) [2](https://gitmemories.com/godotengine/godot/issues/93048)
- **Linked challenges:** `pairs_with` `ch_godot_pixel_camera_float_jitter`: Straight jitter and diagonal stepping have different fixes.; `pairs_with` `ch_pixel_speed_physics_tick_alignment`: Diagonal normalization can break tick alignment.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.55.

### Wave 5 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Roblox Toolbox models can hide backdoors in ordinary-looking props. The Toolbox marks models that contain scripts; asset details list script count; Disable Scripts lets decoration be used without its scripts. Sandbox third-party models and avoid granting Network, DataStore, AssetRequire, CapabilityControl or LoadString unless needed.
- Mix asset packs in a test scene: 1.8 m capsule for scale, nearest filtering so texel squares match on screen, one shared color grade. Godot can VRAM-compress embedded palette textures when the editor first draws the scene; use Embed as Uncompressed.
- Keep the license file from the downloaded copy. Quaternius license page is QAL v1.0 (8/28/2026) while some pages still say CC0; changes are not retroactive. Some itch.io licenses ban AI training and generative redistribution.
- Pixel art: integer scale mode; 640x360 base scales evenly to common 16:9 sizes. Round a follow camera that keeps the player's float position. Match movement speed to the physics tick. Do not combine Snap 2D Transforms and Snap 2D Vertices; vertex snapping can destabilize rotated art.
- Godot cascade radius computed from world-space endpoints shimmers when the camera moves; view-space radius mostly stabilizes it. Lower shadow Max Distance before adding cascades. Blend Splits trades detail and performance for smoother transitions.
- Name rendering techniques and the surfaces they apply to. Asking for reflections can make a dry street look wet. Planar reflections cost an extra scene render per mirror; half resolution is enough for floors and water.
- Gaussian Splat Lite default streaming budget is 1.5 million splats on mobile and 2.5 million on desktop. Splats have no colliders; generate a collision mesh. Raycasting ignores splat edits; GPU picking accounts for them.
- Judge code-authored 3D by export, reuse, startup cost and license. Sculta's current license is MIT. Do not pipe remote install scripts into a shell.

### Wave 7 challenge nodes (8)

Merged from the Wave 7 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Godot web export shows a black screen because the web rendering method is set to Mobile or Forward+ instead of Compatibility (`fm_web_export_renderer_not_supported_black_screen`)
- **Symptom:** The game works in the editor, but the browser version is just a black screen.
- **Failure class:** rendering_animation
- **Root cause:** A platform can support only one rendering backend; a project setting that selects another backend for that platform leaves nothing able to draw the frame.
- **Fix:** Set Project Settings > Rendering > Renderer > Rendering Method for web to gl_compatibility, and re-export. Treat renderer warnings in the browser console as a hint that the web renderer does not match the project settings.
- **Signals:** can only be enabled when using the Forward+ renderer
- **Versions:** Godot 4.x web exports; reported on 4.4 stable.
- **Self-check (static):** Read project.godot for renderer overrides such as renderer/rendering_method.web and rendering_method.mobile; then load the web export in a browser and sample the canvas pixels after the first frames. Pass when: The web renderer override is gl_compatibility or unset, and the exported canvas is not a single flat colour after startup.
- **Concrete settings & micro-insights:**
  - Godot forum (4.4 stable): black screen in HTML game with warnings 'Screen-space ambient occlusion (SSAO) can only be enabled when using the Forward+ renderer', the same for SSIL and SDFGI.
  - Accepted answer: Project Settings > Rendering > Renderer > Rendering Method.web was accidentally set to gl_mobile; setting gl_compatibility solved it.
  - Godot web export docs: Godot 4 can only target WebGL 2.0 using the Compatibility rendering method.
- **Trade-off:** Compatibility supports fewer effects, so desktop-only features must degrade gracefully on web.
- **Sources:** [1](https://forum.godotengine.org/t/black-screen-in-html-game/120078.json) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/export/exporting_for_web.rst)
- **Linked challenges:** `pairs_with` `ch_godot_gpu_particles_compatibility_limits`: Compatibility renderer feature limits on web.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.66.

### Browser console prints Context Lost and the 3D view goes blank when navigating between pages that each create their own canvas (`fm_canvas_recreated_on_route_change_context_lost`)
- **Symptom:** Moving to another page and back leaves the 3D view blank.
- **Failure class:** rendering_animation
- **Root cause:** Destroying and recreating the rendering surface throws away the graphics context and its resources; repeated recreation is slow and can hit the browser limit on live contexts.
- **Fix:** Keep one canvas mounted across routes and switch only the scene content inside it. If a canvas must be destroyed, dispose the renderer deliberately and do not treat the context-lost log from disposal as an error.
- **Signals:** THREE.WebGLRenderer: Context Lost.
- **Versions:** three.js with react-three-fiber and client-side routers.
- **Self-check (log):** Navigate back and forth between pages that show 3D content several times, capture console output, and count canvas elements and renderer creations. Pass when: One canvas persists across navigation, the 3D content renders after returning, and no repeated context-lost messages appear.
- **Concrete settings & micro-insights:**
  - three.js forum: routing to another page printed 'THREE.WebGLRenderer: Context Lost.' and the model on the routed page did not show.
  - Accepted answer: if the canvas is inside the route, everything is dropped on route change and a new canvas is mounted, so the message must print; otherwise it would mean a leak.
  - Recommendation: put routes inside the canvas so the canvas stays mounted and only its contents change.
- **Trade-off:** A persistent canvas keeps GPU resources alive between pages, which uses memory while other pages are shown.
- **Sources:** [1](https://discourse.threejs.org/t/context-lost-when-i-route-to-another-page-in-react-three-fiber/61736.json)
- **Linked challenges:** `pairs_with` `ch_threejs_dispose_gpu_memory`: Disposal is correct when a renderer is intentionally torn down.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.6.

### Web build shows a black rectangle because files were not delivered correctly or the canvas is hidden or zero-sized (`fm_web_black_screen_delivery_or_hidden_canvas`)
- **Symptom:** The game area stays black on the website, even though the build worked on the developer's computer.
- **Failure class:** rendering_animation
- **Root cause:** A black canvas is an observation, not a diagnosis: the frame may never have been produced because required files failed to load or decode, or it may be produced but hidden by the page.
- **Fix:** Separate host, delivery and runtime. Open the build directly and inside the site frame; check every required file's status, content type, content encoding and size; check canvas visibility, opacity and bounding rectangle; then inspect runtime errors and the first scene.
- **Signals:** LinkError; 404; incorrect response header
- **Versions:** Unity 6 web builds and Godot 4 web exports.
- **Self-check (build):** Serve the web build, fetch index.html and every build file, and record status, Content-Type and Content-Encoding; read the canvas bounding rectangle and computed visibility; capture console errors; then sample pixels. Pass when: All build files return 200 with correct type and encoding, the canvas has non-zero size and is visible, no load errors appear, and the frame is not blank.
- **Concrete settings & micro-insights:**
  - Unity WebGL black-screen guide: a template may return 200 for index.html while a .data, .wasm, framework script or Addressables bundle returns 404 or the wrong content encoding; a stale loader script paired with newer data files can fail without an obvious error.
  - A host overlay that remains opaque can cover a healthy game; a canvas with zero height may render off-screen.
  - The iframe load event means the document opened, not that the engine produced a playable frame.
  - Godot WASM write-up: a blank canvas with no error can come from missing cross-origin isolation headers; 'LinkError' during instantiation means a wrong MIME type, missing COOP/COEP headers or a truncated binary.
- **Trade-off:** Delivery checks need access to server headers; without it the bot can only report the limitation.
- **Sources:** [1](https://www.uniblex.com/blog/debugging-a-black-screen-in-unity-webgl) [2](https://allbyte.studio/devlog/wasm-gotchas-and-web-export/)
- **Linked challenges:** `pairs_with` `fm_web_export_renderer_not_supported_black_screen`: Next check once delivery and canvas visibility pass.; `pairs_with` `ch_godot_web_export_threads`: Missing cross-origin isolation headers can leave a Godot web export blank or hanging.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.6.

### Godot shaders stop applying on web after a few scene reloads because instance uniforms accumulate (`fm_godot_web_instance_uniforms_shaders_stop`)
- **Symptom:** The glowing or animated effect on sprites works at first, then disappears after a few levels.
- **Failure class:** rendering_animation
- **Root cause:** A renderer can have a shared pool for per-instance shader parameters; exceeding it can silently drop shader effects, and web backends may hit the limit sooner.
- **Fix:** Use as few instance uniforms as possible on web exports, test repeated scene reloads on Safari, and separate leak checks (orphan nodes) from shader failures.
- **Signals:** shader effects no longer applied; objects with shaders turn red
- **Versions:** Reported on Godot 4.4.1 web export.
- **Self-check (runtime):** In the web export, reload or change scenes at least five times on Safari and Chrome, capture screenshots of shader-driven sprites each time, and count instance uniform declarations per shader. Pass when: Shader effects still render after repeated scene loads, and shaders use at most one instance uniform on web.
- **Concrete settings & micro-insights:**
  - Godot forum (4.4.1): shaders stopped working after loading the scene a couple of times on iPad Safari or Chrome and desktop Safari; happened in Compatibility and Mobile rendering modes; no console errors.
  - An orphan-node leak was found and fixed (scene removed from the tree without queue_free), but the shader problem remained.
  - Accepted direction was to isolate shaders; the reporter concluded instance uniforms were over-used despite staying under the 16 per shader guideline, and that one shader using instance uniforms can affect the total for unrelated shaders.
  - Fix reported: simplify to a maximum of one instance uniform per shader.
- **Trade-off:** Fewer instance uniforms means more material duplicates or shader variants for per-instance variation.
- **Sources:** [1](https://forum.godotengine.org/t/shaders-stop-on-web-when-new-scene-is-loaded/114357.json)
- **Linked challenges:** `pairs_with` `ch_godot_orphan_node_leak`: The same thread first found an orphan leak that was not the shader cause.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.7.

### Character creases, pinches or collapses at elbows, knees, shoulders or mouth because the retopologised mesh lacks deformation loops or puts poles there (`fm_retopo_joint_loops_missing_or_poles_in_deformation_zones`)
- **Symptom:** When the character bends an arm or opens its mouth, the skin caves in or pinches.
- **Failure class:** rendering_animation
- **Root cause:** Deformation is interpolated across edges, so a joint needs enough edge loops across the bend, arranged along the direction of rotation, and irregular vertices in the bend concentrate distortion.
- **Fix:** Retopologise characters with mostly quads: lay down loops around eyes and mouth, neck, shoulders, elbows, wrists, knees and waist first, then fill between them. Give elbows and knees several loops across the joint, keep poles in flat areas that do not deform, snap vertices to the sculpt, and test-bend joints with a simple rig before UVs and baking. Use automatic retopology only for non-deforming props.
- **Signals:** pinching; collapses when it bends
- **Versions:** Blender 3.6+ retopology overlay and 4.0+ Face Project snapping mentioned by the guide.
  - Variant (core): For AI-generated characters, retopologise with quad joint loops and weld coincident UV-seam vertices before decimation.
- **Self-check (runtime):** In Blender, count edge loops crossing each elbow, knee, shoulder and mouth region, list poles inside those regions, then pose a simple test rig at the bend extremes and render; compare volume loss at the joint. Pass when: Each deforming joint has multiple loops across it, no poles sit in joint or mouth corners, and test bends keep volume without pinching.
- **Concrete settings & micro-insights:**
  - Retopology guide: characters bend at elbows, knees, shoulders and face, and a mesh deforms cleanly only if edge loops follow those joints and surrounding muscles; random sculpt topology creases, pinches and collapses when rigged.
  - Elbows and knees need a few loops across the joint so they hold volume when they bend; shoulders and hips need loops that follow the direction the limb rotates.
  - Keep poles in flat areas that do not deform much, not in the middle of an elbow or the corner of the mouth.
  - Automatic retopology such as QuadriFlow is advised for non-deforming, non-close-up assets; automatic tools do not know where an elbow bends or how a mouth opens.
  - Checklist advice: do a rough test bend at elbows and knees with a simple rig before committing to UVs and baking; use a Shrinkwrap modifier to pull the low poly back onto the sculpt.
- **Trade-off:** Manual retopology gives animation-ready loops but takes far longer than automatic remeshing.
- **Sources:** [1](https://cada-edu.com/guides/retopology-for-games-what-it-is-and-how-to-do-it-in-blender)
- **Linked challenges:** `pairs_with` `ch_autoweight_bone_heat_fails_on_mesh`: Clean topology also helps automatic weights.; `pairs_with` `ch_candy_wrapper_twist_export`: Twist deformation needs loops and weights spread along the limb.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.62.

### High-to-low normal map bake comes out black, missing detail, skewed or inverted (`fm_normal_bake_black_or_skewed_cage_rays_colorspace`)
- **Symptom:** The baked character texture is black, has missing patches, smeared details, or dents where bumps should be.
- **Failure class:** rendering_animation
- **Root cause:** A high-to-low bake records what rays from the low-poly surface hit on the high poly, and how the result is stored and interpreted; missed rays, skewed ray directions, wrong colour-space handling or a mismatched channel convention each corrupt the map in a recognisable way.
- **Fix:** Set the normal image to Non-Color. For Selected to Active, make sure the ray start encloses the high poly: raise Extrusion or Max Ray Distance, or use a cage object that is a pushed-out copy of the low poly with identical topology. Use a cage for hard-surface corners, bake with the same shading and triangulation the engine will use, set margin with Adjacent Faces, and flip the green channel for DirectX-convention engines.
- **Signals:** black normal map; bumps look like dents
- **Versions:** Blender Cycles baking in current Blender manual.
- **Self-check (build):** After baking, compute the average colour of the normal image and the share of near-black pixels, confirm the image colour space is Non-Color, check for black seams at UV borders, and compare the green-channel convention with the target engine. Pass when: The baked normal map averages near lavender-blue, has no large black regions or seam bleed, and uses the target engine's green-channel convention.
- **Concrete settings & micro-insights:**
  - Blender manual: for Selected to Active, rays are cast from the low-poly object inwards towards the high-poly object; if the high poly is not entirely enveloped, tweak the ray start with Max Ray Distance or Extrusion, or use a cage.
  - Without a cage, rays conform to the mesh normals, which produces glitches on the edges. A cage object must have the same topology (number of faces and face order) as the low poly.
  - Margin avoids discontinuities at UV seams from filtering and mipmapping; Adjacent Faces fills the margin from adjacent faces across UV seams.
  - Baking guide: a correct tangent-space normal map is mostly flat lavender-blue (RGB roughly 128, 128, 255); sRGB interpretation darkens and corrupts it.
  - Baking guide: start with Extrusion around 0.05-0.2 m scaled to the model; suggested margins are 8 px at 1K and 16 px at 2K.
  - Baking guide: Blender bakes OpenGL (Y+) green while DirectX-convention engines expect Y-, so bumps appear as dents until the green channel is flipped.
- **Trade-off:** A cage gives control but adds a mesh to maintain; larger extrusion catches deep detail but can hit the wrong surface.
- **Sources:** [1](https://docs.blender.org/manual/en/latest/render/cycles/baking.html) [2](https://www.strayspark.studio/blog/fix-blender-normal-map-baking-errors)
- **Linked challenges:** `pairs_with` `ch_normal_map_tangent_seams`: Tangent basis and mirrored UV issues after baking.; `pairs_with` `fm_retopo_joint_loops_missing_or_poles_in_deformation_zones`: Low poly must follow the high poly silhouette for a clean bake.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### Characters visibly snap between LOD levels as the camera moves (`fm_unreal_lod_popping_silhouette_snap`)
- **Symptom:** Walking backward, a character suddenly changes shape as if replaced by another model.
- **Failure class:** rendering_animation
- **Root cause:** LOD levels switch instantly by default, and their silhouettes differ enough for the change to be noticed.
- **Fix:** Enable dithered LOD transitions on opaque or masked materials, and tighten screen-size thresholds so switches happen when the mesh is small.
- **Self-check (measure):** Move a camera toward and away from characters while capturing frames, and compare silhouettes between consecutive frames. Pass when: No consecutive frames show a sudden silhouette jump above the threshold.
- **Concrete settings & micro-insights:**
  - Dithered transitions cross-fade over a short time; translucent materials cannot use them.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://bugnet.io/blog/fix-unreal-skeletal-mesh-lod-popping-artifacts)
- **Linked challenges:** `pairs_with` `ch_skeletal_lod_animation_budget`: LOD transitions for animated characters.; `pairs_with` `ch_mesh_lod_simplification_seams`: LOD seams.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.4.

### A character shows a strange bright spot on the side facing away from a light (`fm_unity_light_probe_ringing_backside_spot`)
- **Symptom:** A character walking through a lit area gets a light patch on its dark side.
- **Failure class:** rendering_animation
- **Root cause:** Light probes approximate lighting with a smooth function. A sharp difference between bright and dark sides can overshoot, lighting the back side.
- **Fix:** Enable Remove Ringing on the Light Probe Group and check the result, avoid baking direct light into probes by using mixed lighting for direct light, or keep players away from the spot.
- **Self-check (measure):** Capture characters at probe positions near strong light contrast and compare the unlit side with nearby surfaces. Pass when: The unlit side is not brighter than the surrounding unlit surfaces.
- **Concrete settings & micro-insights:**
  - Remove Ringing makes probes less accurate and reduces contrast, so check the visual result.
  - Direct light has sharp discontinuities such as shadow edges, which suits probes poorly.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://docs.unity.cn/6000.6/Documentation/Manual/light-probes-troubleshooting.html)
- **Linked challenges:** `pairs_with` `ch_baked_light_leaks_thin_walls`: Baked lighting artifacts.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### Wave 7 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Normal bake margins suggested at 8 px at 1K and 16 px at 2K with Adjacent Faces.
- A correct tangent-space normal map is mostly RGB 128, 128, 255.

### Wave 8 challenge nodes (10)

Merged from the Wave 8 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A photogrammetry or headset scan looks right but has no real size, so the prop is far too big or small in the engine (`fm_photogrammetry_scan_has_no_real_scale`)
- **Symptom:** A scanned object imports at an arbitrary size or tilted, and different scans disagree on scale.
- **Failure class:** rendering_animation
- **Root cause:** Multi-view photo reconstruction recovers shape only up to an unknown scale and orientation. Without a measured reference in the capture, the exported size is arbitrary.
- **Fix:** Capture a known-size reference (a ruler, a printed scale marker, or a depth/LiDAR sensor) and scale the scan to it before cleanup. Level the object, apply rotation and scale, then check the imported size against a 1.8 m reference capsule in the engine. Do not rely on automatic unit guesses except for unambiguous millimetre or centimetre exports.
- **Signals:** SCALE
- **Versions:** Engine-independent; Polycam guidance as of November 2026.
- **Self-check (measure):** Record the real height of the scanned object (or the reference marker size). After import, measure the model bounding-box height in engine units and compare; also check the up axis and that object scale is applied (1,1,1). Pass when: Imported height matches the real height within a few percent, the object stands upright, and its transform scale is 1.
- **Concrete settings & micro-insights:**
  - Strayspark scan-to-prop guide: photos alone cannot tell a reconstruction how big anything is; a ruler or a depth sensor gives a measurement to scale to. Two jobs are always yours: cut the object free of the ground, and set its real size and orientation; no automatic tool knows which way is up.
  - Same guide example: a 40 cm vase that is 4 units tall and tilted 12 degrees off vertical; apply all transforms, because unapplied transforms give the wrong engine size.
  - Same guide: its cleanup tool only corrects scale when unambiguous, treating over 5,000 units as millimetres and over 500 as centimetres, and reports anything else without changing it.
  - Polycam: photo scans have shape but no size; a printed AprilTag seen in at least eight photos scales the capture automatically, typically to better than 99 percent; print at 100 percent, keep it flat, use one tag only. Automatic tag scaling is limited to Business and Enterprise plans.
  - Vuforia Object Capture guidance: LiDAR depth helps with scale; validate scale after reconstruction.
- **Trade-off:** A scale reference adds a capture step but removes guesswork; LiDAR gives scale directly but only on devices that have it.
- **Sources:** [1](https://www.strayspark.studio/blog/photogrammetry-scan-to-game-ready-prop-blender-2026) [2](https://poly.cam/blog/how-to-get-true-scale-from-a-photo-scan) [3](https://developer.vuforia.com/library/vuforia-engine/images-and-objects/model-targets/using-3d-scans/model-targets-apples-object-capture/)
- **Linked challenges:** `pairs_with` `ch_asset_pack_scale_reference_check`: Same reference-capsule check after import.; `pairs_with` `fm_import_unit_or_up_axis_mismatch`: Unit and up-axis conversion at import is a separate cause of wrong size.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.85.

### Scans come back with holes, warped or missing parts because surfaces are shiny, transparent, textureless, thin, or hidden from the camera (`fm_photogrammetry_holes_reflective_thin_or_occluded`)
- **Symptom:** The reconstructed model has gaps under overhangs, on shiny patches or at the base, or thin parts such as wires and leaves are missing or blobby.
- **Failure class:** rendering_animation
- **Root cause:** Reconstruction needs the same surface point to look the same and be visible in several images. View-dependent highlights, missing texture, transparency, thin geometry and occlusion break that correspondence.
- **Fix:** Prevent at capture: use diffuse light, cross-polarisation or a temporary matte coating for shiny objects, but keep some texture in the coating because a uniform white coat can leave nothing to match. Raise the object so the underside is visible or plan to cap the base. Add angles that see recesses. In cleanup, fill small holes, use Grid Fill for large holes, and recapture when a whole side is missing, because no filler invents a surface the camera never saw. Avoid voxel remeshing sizes larger than thin parts you need.
- **Signals:** NOT_WATERTIGHT; holes; warping
- **Versions:** Engine-independent capture guidance.
- **Self-check (measure):** After reconstruction, count boundary edges (edges used by only one face) and separate loose shells; compare against the source photos for missing sides. Flag non-manifold edges before retopology. Pass when: The mesh has no boundary edges except planned caps, no unexpected loose parts, and thin features visible in the photos are present.
- **Concrete settings & micro-insights:**
  - Strayspark guide quoting KIRI Engine (July 2026): reflective, transparent or very uniform, low-texture surfaces produce holes, warping, or soft geometry; a temporary matte coating is the usual fix for small objects.
  - Same guide: an object on a table has no underside; raise it on something narrow or plan to cap the base. Grid Fill makes a quad grid that bakes better than one giant n-gon; a whole missing side is a recapture.
  - Same guide: voxel remeshing can lose parts thinner than a voxel; its cleanup tool fills holes up to 8 sides only.
  - 3DX shiny-object guide: cross-polarisation blocks specular glare; for glass, chrome and mirror-like or transparent surfaces a coating is treated as the dependable method; a uniform white coat can leave nothing to match.
  - Heritage troubleshooting guide: holes come from occlusion, poor overlap or featureless surfaces; most failures are prevented in the field, not corrected in software.
  - Phantom XR Object Capture guide: avoid thin, transparent, reflective and textureless objects; recommends overlap between adjacent photos and at least 30 photos.
  - Vuforia Object Capture guidance: overlap of 70 percent or more, a minimum of 100 images, same focal length, shutter, aperture and ISO throughout.
- **Trade-off:** Coatings and polarisers change or add equipment to the capture; filling holes is quick but flattens detail that was never captured.
- **Sources:** [1](https://www.strayspark.studio/blog/photogrammetry-scan-to-game-ready-prop-blender-2026) [2](https://3dx.info/photogrammetry-shiny-reflective-objects/) [3](https://evergreenorigins.in/resources/troubleshooting-heritage-photogrammetry) [4](https://docs.phantomsxr.com/experience-manual/dev-tools/object-capture) [5](https://developer.vuforia.com/library/vuforia-engine/images-and-objects/model-targets/using-3d-scans/model-targets-apples-object-capture/)
- **Linked challenges:** `pairs_with` `fm_photogrammetry_blur_low_overlap_or_doming`: Blur and overlap failures share the correspondence root cause.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.82.

### Headset or video capture aligns badly, or reconstructs a subtly bowed shape, because frames are blurred, overlap is low, or every view is square-on (`fm_photogrammetry_blur_low_overlap_or_doming`)
- **Symptom:** Some photos do not align, the model is incomplete, or a flat surface comes out gently curved.
- **Failure class:** rendering_animation
- **Root cause:** Structure from motion estimates camera poses from matched features. Blur and low overlap remove matches, and a capture with no angled views cannot separate lens distortion from surface shape.
- **Fix:** Prefer still photos; if using video, record at maximum resolution and 24 fps or lower, use a fast shutter of 1/1000 s or faster, and disable digital stabilisation. Keep overlap high between neighbouring views and move slowly. Add convergent oblique views at about 20-45 degrees across surfaces, and check alignment: most cameras aligned and low reprojection error. Detect doming with independent check measurements.
- **Signals:** alignment failure; reprojection error; doming
- **Versions:** Engine-independent; thresholds from a heritage photogrammetry troubleshooting guide.
- **Self-check (log):** Read the reconstruction report: share of aligned cameras and mean reprojection error; measure a known flat surface or distance across the model for bowing. Pass when: Aligned cameras are above 95 percent, reprojection error is below 1.0 px, and measured flat surfaces stay flat across the model.
- **Concrete settings & micro-insights:**
  - pix-pro video photogrammetry guide: video frames are lower quality than photos; use maximum resolution, no more than 24 fps, shutter 1/1000 s or faster to remove motion blur, and manual settings.
  - Heritage troubleshooting guide: alignment failure comes from blur, insufficient overlap or featureless images; check aligned cameras above 95 percent and reprojection error below 1.0 px.
  - Same guide: doming comes from nadir-only or square-on-only capture; add convergent oblique images at 20-45 degrees; doming passes every visual check and fails every measurement.
  - Vuforia Object Capture guidance: overlap of 70 percent or more and at least 100 images.
  - Phantom XR guide: overlap between adjacent photos recommended, at least 30 photos.
- **Trade-off:** Slower, deliberate capture gives better data; video is easier to record while walking but yields weaker frames.
- **Sources:** [1](https://www.pix-pro.com/blog/video-photogrammetry) [2](https://evergreenorigins.in/resources/troubleshooting-heritage-photogrammetry) [3](https://developer.vuforia.com/library/vuforia-engine/images-and-objects/model-targets/using-3d-scans/model-targets-apples-object-capture/) [4](https://docs.phantomsxr.com/experience-manual/dev-tools/object-capture)
- **Linked challenges:** `pairs_with` `fm_photogrammetry_holes_reflective_thin_or_occluded`: Capture-side causes of bad reconstruction.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.8.

### A cleaned scan is too heavy, not watertight, or has zero-thickness parts, so it fails engine import limits or performs badly (`fm_scan_mesh_too_dense_open_or_zero_thickness`)
- **Symptom:** The scanned prop lags the game, or the importer rejects it or renders holes and backfaces.
- **Failure class:** rendering_animation
- **Root cause:** Reconstruction optimises for measured detail, not runtime cost or engine validity. Triangle count, holes and thin shells must be fixed before import.
- **Fix:** Keep a hidden copy of the original as the bake source. Level, scale, cut the ground with Bisect using Clear and Fill, merge by distance, delete loose geometry and floaters, and close holes. Decimate a clean closed scan; voxel-remesh a messy one, accepting that parts thinner than a voxel can disappear. Rebuild to a budget, then bake detail back from the original.
- **Signals:** TRI_SOUP; OVER_BUDGET; NOT_WATERTIGHT; MULTI_PARTS
- **Versions:** Roblox creator docs general mesh specifications; Blender 5.2 manual guidance quoted by the cleanup guide.
  - Variant (roblox): Keep each MeshPart mesh at or under 20,000 triangles, watertight, with volume; split large scans into several meshes.
- **Self-check (build):** Count triangles, boundary edges, zero-area faces and loose parts of the exported mesh; compare triangles with the target engine budget (Roblox hard limit 20,000 per mesh). Pass when: Triangles are within the target budget, there are no boundary edges or backfaces, and every part has volume.
- **Concrete settings & micro-insights:**
  - Strayspark guide: a scan is a measurement, not an asset; order is level and scale, cut ground, merge, delete floaters, fill holes, rebuild topology, unwrap, bake Selected to Active.
  - Same guide: decimate a clean closed scan; voxel-remesh messy scans; QuadriFlow refuses non-manifold meshes; neither method makes animation-ready topology.
  - Same guide prop budgets: Unreal Engine 5 20,000 tris, Unity 6 15,000, Godot 4 10,000, web/glTF 6,000.
  - Roblox modeling specifications: individual meshes cannot exceed 20,000 triangles; geometry must be watertight without exposed holes or backfaces; meshes must have some volume, not zero thickness.
  - Godot export docs: glTF is right-handed Y-up with front +Z; triangulate before export.
- **Trade-off:** Voxel remeshing repairs messy scans but loses thin parts; decimation keeps shape but fails on messy topology.
- **Sources:** [1](https://www.strayspark.studio/blog/photogrammetry-scan-to-game-ready-prop-blender-2026) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/art/modeling/specifications.md)
- **Linked challenges:** `pairs_with` `ch_roblox_mesh_collision_invisible_wall`: Roblox mesh collision fidelity decides how scan shapes collide.; `pairs_with` `ch_godot_decorative_mesh_collision_proxy`: Use a simplified collision mesh instead of the scan surface.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.7.

### A scan's baked colour texture comes out black, double-darkened, or with real-world shadows painted in (`fm_scan_bake_black_metallic_or_baked_lighting`)
- **Symptom:** The cleaned scan's new texture is black or too dark, or shows shadows from the day it was photographed.
- **Failure class:** rendering_animation
- **Root cause:** Baking reads the source material inputs. Missing scan material data falls back to format defaults, and photographed lighting is already stored in the colour.
- **Fix:** Before baking, set Metallic to 0 (and check Roughness) on the scan material, or route colour through emission. Do not add full-strength AO on top of photographed shading. Capture in flat light; otherwise de-light the texture. Match normal-map convention: DirectX (green down) for Unreal, OpenGL (green up) for Unity and Godot.
- **Signals:** bakes black; metallic factor is 1.0
- **Versions:** Blender Cycles bake behaviour as described by the guide.
- **Self-check (measure):** Read the source material Metallic value before baking; after baking, compute mean luminance of the colour texture and compare with the source texture; inspect for directional shadow gradients. Pass when: Metallic is 0 for the bake, the baked texture is not near black, and its brightness is close to the source texture.
- **Concrete settings & micro-insights:**
  - Strayspark guide: a scan carries no material data, and the glTF default metallic factor is 1.0; whatever constant sits in that socket is what gets baked.
  - Same guide: its tool routes colour through emission so a metallic surface does not bake black, and uses a cage extrusion of 2 percent of the asset's largest dimension.
  - Same guide: a baked AO map on top of real-world occlusion darkens crevices a second time; hard shadows get baked into the texture and no mesh tool can remove them; Agisoft Texture De-Lighter removes shadows from textures.
  - Same guide: Unreal reads DirectX normals, Unity and Godot read OpenGL normals.
- **Trade-off:** Routing colour through emission avoids lighting in the bake but also drops any wanted shading.
- **Sources:** [1](https://www.strayspark.studio/blog/photogrammetry-scan-to-game-ready-prop-blender-2026)
- **Linked challenges:** `pairs_with` `fm_normal_bake_black_or_skewed_cage_rays_colorspace`: Other causes of black or wrong bakes: cage rays and colour space.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.8.

### A Gaussian splat from a headset or phone capture cannot be imported as a game mesh, and splat-to-mesh conversion gives a soft surface (`fm_splat_export_is_not_a_mesh`)
- **Symptom:** The captured splat opens as a point cloud, conversion fails or looks blobby, or the converted asset cannot be used commercially.
- **Failure class:** rendering_animation
- **Root cause:** Splats represent appearance as volumetric blobs, not surfaces. Turning them into meshes is approximate surface reconstruction, and the popular research converters restrict commercial use.
- **Fix:** Decide early whether the game needs a mesh. For mesh assets, reconstruct from the original photos with photogrammetry or a mesh pipeline. If converting a splat, compute normals first because stored splat normals are zeros and Poisson needs them; expect a soft result suitable as a collision proxy. Check licenses: SuGaR and 2D Gaussian Splatting use the Inria/MPII non-commercial research license, and NVIDIA BundleSDF is non-commercial research only. If it is the best fit, offer it with informed choice (playbooks/informed-license-choice.md): explain these conditions and a free alternative in plain words, let the creator decide, record the choice and obligations, and check them before release.
- **Signals:** no faces; cloud of dots
- **Versions:** 3DGS PLY layout as described by the guide.
- **Self-check (static):** Inspect the exported file: count faces; if it is a splat PLY with scale_, rot_ and opacity fields and no faces, route it to splat rendering or conversion. Check the license file of any converter before shipping its output in a commercial game. Pass when: The asset used as a mesh has faces, and every converter in the pipeline has a commercial-safe license.
- **Concrete settings & micro-insights:**
  - SplatDrop guide: a Gaussian splat is a cloud of blobs with position, colour, opacity, scale and rotation; there are no faces anywhere in the file.
  - Same guide: in a standard 3DGS PLY the nx, ny, nz values are zeros, so normal-based reconstruction such as Poisson must compute normals first.
  - Same guide: SuGaR, 2DGS and GOF re-train from the original multi-view photos and are non-commercial; converted meshes are soft and blobby, fit for a collision proxy rather than a crisp asset.
  - SuGaR LICENSE.md and 2DGS LICENSE.md: Gaussian-Splatting license for research or evaluation, non-commercial.
  - BundleSDF LICENSE.txt: use only non-commercially, for research or evaluation purposes; project page describes RGB-D input and a first-frame segmentation mask.
- **Trade-off:** Keeping the splat preserves looks but needs splat rendering and a separate collider; converting gives a mesh but loses detail.
- **Sources:** [1](https://splatdrop.com/guides/gaussian-splat-to-mesh.html) [2](https://raw.githubusercontent.com/Anttwo/SuGaR/main/LICENSE.md) [3](https://raw.githubusercontent.com/hbb1/2d-gaussian-splatting/main/LICENSE.md) [4](https://bundlesdf.github.io/)
- **Linked challenges:** `pairs_with` `ch_gaussian_splat_collision_proxy`: Collision for splats is generated as a separate proxy mesh.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.85.

### Wind makes leaves slide off branches, bends the trunk base, or rotated trees sway in the wrong direction (`fm_foliage_wind_pivot_weights_or_rotated_instances`)
- **Symptom:** Leaves separate from branches in the wind, the tree slides at its base, or neighbouring rotated trees sway in different directions.
- **Failure class:** rendering_animation
- **Root cause:** Wind displacement must be anchored at each part's attachment point and weighted by distance from it. Uniform or unmasked offsets, and offsets in local space, detach parts or follow instance rotation.
- **Fix:** Drive wind from masks and pivots: a height gradient keeps the trunk planted, a branch gradient runs from branch base to tip, and leaf flutter uses its own channel. Make leaves and connected branches inherit matching values at joints. Compute phase from world position so copies differ, and transform local wind motion by the model matrix so rotated trees sway with the world wind. For hierarchical motion, store per-branch pivot position, parent index, direction and extent (Pivot Painter style).
- **Signals:** leaves detach; sway in local direction
- **Versions:** Godot 4 spatial shaders.
  - Variant (web): In three.js, compute bend from height, add per-instance phase from world or instance position, and scale leaf flutter by a painted vertex colour.
  - Variant (unreal): Use Pivot Painter 2 textures (pivot, parent index, direction, extent via UV2) so motion cascades from trunk to branch to leaf.
- **Self-check (runtime):** Render the tree at maximum wind strength from a fixed camera; compare leaf-to-branch attachment positions between rest and bent frames; place the same tree rotated 90 degrees and compare sway direction in world space; check base vertices stay fixed. Pass when: Leaves stay attached to their branches, base vertices do not move, and rotated copies sway in the same world direction.
- **Concrete settings & micro-insights:**
  - Victor Karp Godot wind tutorial: a red vertex-colour height gradient keeps the trunk planted while branches move with the trunk; a green gradient runs from branch base to tip; world position seeds the phase.
  - Same tutorial: rotated trees sway in their local direction unless the motion is transformed with model_matrix, which makes all trees sway in the same direction.
  - Godot making trees shader docs: COLOR.r scales sway strength; world_vertex_coords keeps duplicated and moved trees consistent.
  - Pivot Painter 2 write-up: two textures addressed by UV2 store pivot position, parent index, branch direction and extent, enough to reconstruct the hierarchy and drive wind from root to branch to leaf.
  - GPU Gems 3 chapter 6: a tree is modelled as a shallow hierarchy two to three nodes deep, with branches rotating around their parent joints; distant trees keep trunk motion while branch detail matters up close.
  - three.js foliage guide: bend more with height, offset phase per instance so the forest does not move in lockstep, and add faster leaf flutter scaled by a vertex colour on leaf tips.
- **Trade-off:** Painted masks are simple and cheap; hierarchical pivot data gives better branch motion but needs an export pipeline.
- **Sources:** [1](https://victorkarp.com/godot-foliage-wind/) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/shaders/making_trees.rst) [3](https://tianc377.github.io/posts/TreeWindAnimationWithUnrealPivotPainter/) [4](https://developer.nvidia.com/gpugems/GPUGems3/gpugems3_ch06.html) [5](https://threejsresources.com/guides/foliage-trees)
- **Linked challenges:** `pairs_with` `fm_foliage_shadow_ignores_wind_displacement`: Shadow passes need the same wind displacement.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.85.

### Tree shadows stay still or do not match the swaying leaves because the shadow pass uses a different vertex shader (`fm_foliage_shadow_ignores_wind_displacement`)
- **Symptom:** Leaves sway but their shadows on the ground stay still, or the shadow shape does not match the tree.
- **Failure class:** rendering_animation
- **Root cause:** Shadow maps are drawn by a separate pass. Vertex animation applied only in the visible material is not applied to the caster.
- **Fix:** Give the mesh a custom depth material that repeats the wind displacement. In node-based materials, set the position node once so the shadow pass reuses it. In Godot, use an alpha depth prepass so leaves cast shadows.
- **Signals:** shadows stay still
- **Versions:** three.js WebGLRenderer customDepthMaterial; WebGPURenderer TSL positionNode.
  - Variant (godot): Use render_mode depth_prepass_alpha so alpha-cut leaves write depth and cast shadows.
- **Self-check (runtime):** Capture two frames a half wind cycle apart with shadows on; compare the shadow outline of the tree with the visible leaf outline. Pass when: The shadow moves in step with the visible foliage in both frames.
- **Concrete settings & micro-insights:**
  - three.js foliage guide: give the mesh a customDepthMaterial with the same displacement, or the shadows stay still.
  - Same guide: on WebGPURenderer with TSL, material.positionNode is reused for the shadow pass, so shadows follow automatically.
  - Godot making trees docs: render_mode depth_prepass_alpha lets leaves cast shadows.
- **Trade-off:** A duplicated depth shader can drift from the main shader; sharing one position expression avoids that.
- **Sources:** [1](https://threejsresources.com/guides/foliage-trees) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/shaders/making_trees.rst)
- **Linked challenges:** `pairs_with` `fm_foliage_wind_pivot_weights_or_rotated_instances`: Wind displacement setup.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.82.

### Distant trees go bald because mipmaps average leaf alpha below the alpha-test cutoff (`fm_foliage_distant_leaves_vanish_mipmap_alpha`)
- **Symptom:** Trees look full up close but lose leaves or turn into bare branches far away.
- **Failure class:** rendering_animation
- **Root cause:** A fixed alpha cutoff applied to mip-filtered alpha changes coverage as textures shrink, so distant foliage loses pixels.
- **Fix:** Use alpha to coverage with MSAA, or sharpen alpha in the shader using screen-space derivatives (fwidth) so coverage stays constant with distance. Keep alpha-tested leaves in the masked path rather than blending.
- **Signals:** trees go bald; mipmaps eat leaves
- **Versions:** three.js alphaToCoverage requires antialias true.
- **Self-check (runtime):** Capture the same tree near and far; compare the fraction of canopy pixels covered by leaves. Pass when: Distant canopy coverage stays close to the near view instead of thinning.
- **Concrete settings & micro-insights:**
  - three.js foliage guide: at a distance the averaged alpha drops below the cutoff and trees go bald; use alphaToCoverage with MSAA, or sharpen alpha with fwidth.
  - Same guide: alphaToCoverage needs the renderer created with antialias true, including on WebGPURenderer.
  - Cinevva overdraw article: distant mips make alpha-tested leaves vanish; hashed alpha and dithered LOD stay in the masked path; alpha to coverage needs MSAA.
- **Trade-off:** Alpha to coverage needs MSAA, which costs memory and bandwidth on mobile.
- **Sources:** [1](https://threejsresources.com/guides/foliage-trees) [2](https://app.cinevva.com/blog/2026-05-11-foliage-overdraw)
- **Linked challenges:** `pairs_with` `fm_foliage_alpha_overdraw_disables_early_z`: Same masked-material path.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.8.

### Trees pop when switching LOD or to billboards, and wind motion jumps when a cheaper LOD uses simpler wind (`fm_tree_lod_or_billboard_pop_and_wind_lod_jump`)
- **Symptom:** Trees visibly snap to a simpler shape or billboard, or their swaying changes abruptly at a distance.
- **Failure class:** rendering_animation
- **Root cause:** Discrete LOD swaps replace one representation with another in a single frame. Differences in silhouette, shading or wind model become visible pops unless the switch is blended or made consistent.
- **Fix:** Cross-fade LODs with dithering, add hysteresis so the camera at the edge does not flip back and forth, and generate impostors that match the model. Keep wind consistent across LODs: use smooth wind LOD transitions, and give billboards the global wind if the last mesh LOD has wind. Reduce wind complexity with distance (full, branch, global, none).
- **Signals:** LOD pop; billboard
- **Versions:** Unity 6 LOD Group; Godot 4 visibility ranges.
  - Variant (unity): Use LOD Group cross-fade (dithered) and Speed Tree fade mode for SpeedTree assets other than .st9.
  - Variant (godot): Set visibility range Begin Margin and End Margin for hysteresis between LOD meshes.
- **Self-check (runtime):** Move the camera slowly toward and away from a tree through each LOD distance, including hovering at the boundary; measure frame-to-frame image difference around switches and compare wind phase before and after. Pass when: No single-frame silhouette jump at LOD switches, no rapid flip-flop at boundaries, and wind motion stays continuous across LODs.
- **Concrete settings & micro-insights:**
  - SpeedTree billboard docs: billboards are impostors used far away; smooth LOD down to a billboard is required to keep the illusion; typical usage is 6-10 billboards per tree.
  - SpeedTree performance docs: wind LOD options are Full, Branch, Global and None; with smooth LOD enabled, shaders transition smoothly between wind effects with no noticeable pop; full wind can add several hundred instructions to a vertex shader, and wind can reach 400+ instruction vertex shaders.
  - SpeedTree runtime SDK wind docs: branch wind can be the most expensive wind component; wind independence 0.0 makes instances identical and 1.0 gives no synchronisation.
  - Unity LOD Group docs: cross-fading uses dithering or transparency; Speed Tree fade mode exists except for .st9 files.
  - Godot visibility ranges docs: Begin Margin and End Margin hysteresis prevents LODs popping back and forth when the camera moves at the edge of a transition.
  - three.js foliage guide: impostors past about 100-200 m.
- **Trade-off:** Cross-fades and smooth wind transitions cost extra shading during the transition but hide pops.
- **Sources:** [1](https://docs.speedtree.com/doku.php?id=compiler_billboards) [2](https://docs.speedtree.com/doku.php?id=performance) [3](https://docs.unity.com/en-us/speedtree-runtime-sdk/10/wind-shader-configuration) [4](https://docs.unity3d.com/6000.2/Documentation/Manual/lod/lod-transitions-lod-group.html) [5](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/3d/visibility_ranges.rst) [6](https://threejsresources.com/guides/foliage-trees)
- **Linked challenges:** `pairs_with` `fm_unreal_lod_popping_silhouette_snap`: Dithered LOD transitions for characters.; `pairs_with` `ch_foliage_density_lod_distance_modulation`: Density-based LOD distances for forests.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### Wave 8 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Photo scans have shape but no size; capture a scale reference.
- Roblox meshes: 20,000 triangles max, watertight, with volume.
- glTF default metallic factor 1.0 can make scan diffuse bakes black.
- Alpha-tested foliage: depth prepass plus depth-equal shades each pixel once; overdraw drops from 8-15x to 1-2x.
- SpeedTree wind LOD: Full, Branch, Global, None; full wind can add several hundred vertex instructions.

### Wave 9 challenge nodes (4)

Merged from the Wave 9 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Texture memory is about twice as high as expected because textures keep a CPU copy for script access (`fm_texture_read_write_keeps_cpu_copy`)
- **Symptom:** The game uses much more memory than the texture sizes suggest, and on phones it gets closed in the background.
- **Failure class:** performance_memory
- **Root cause:** Keeping script access to pixel data requires a second copy in CPU memory, so a readability flag left on doubles the memory of every affected texture.
- **Fix:** Turn off Read/Write on textures and sprite atlases unless scripts need pixel access. When pixels are needed occasionally, copy through a RenderTexture with matching colour space and read back, or use AsyncGPUReadback for uncompressed textures, instead of making every texture readable.
- **Signals:** is not readable, the texture memory can not be accessed from scripts; Read/Write Enabled
- **Versions:** Unity 6.0, 6.3 and 6.6.
  - Variant (unity): Disable Read/Write unless scripts need pixels; read unreadable textures via RenderTexture blit and ReadPixels with matching colour space, or AsyncGPUReadback for uncompressed textures.
- **Self-check (static):** Scan texture and sprite atlas import settings for Read/Write enabled, and cross-check scripts for GetPixels, SetPixels, GetPixel or EncodeToPNG calls on those assets; list readable textures that no script reads. Pass when: Every texture or atlas with Read/Write enabled is read or written by a script, and all others have it disabled.
- **Concrete settings & micro-insights:**
  - Unity Support (Unity 6.0, 6.3, 6.6): enabling Read/Write makes Unity keep an extra copy of the texture in CPU memory, so the texture uses about twice as much memory.
  - Same article: to read an unreadable texture, copy it to a RenderTexture and use ReadPixels, matching the texture colour space or colours come out too dark or too bright in Linear projects; older sample code always used Linear.
  - Same article: AsyncGPUReadback reads uncompressed textures without a readable copy, but fails (request.hasError) for compressed textures such as DXT1.
  - Unity blog on accessing texture data: for most texture types Unity stores a GPU copy and an optional CPU copy; a texture with the CPU copy is called readable, and RenderTextures exist only in GPU memory.
  - Sprite Atlas reference: the atlas Read/Write option creates a duplicate copy of the texture data and only has an effect if the atlas is uncompressed or uses DXT compression.
  - Unity Mesh.isReadable docs: meshes have the same trade-off, but runtime code that reads mesh data, calls StaticBatchingUtility.Combine, uses CanvasRenderer.SetMesh or bakes a NavMesh at runtime needs a readable mesh. Non-readable meshes throw when script reads their data at runtime, although access is allowed in the Unity Editor outside the game and rendering loop.
- **Trade-off:** Readback copies cost GPU and CPU time and may arrive a few frames later, so frequently edited textures may still need to be readable.
- **Sources:** [1](https://support.unity.com/hc/en-us/articles/206486626-How-can-I-get-pixels-from-unreadable-textures) [2](https://blog.unity.com/engine-platform/accessing-texture-data-efficiently) [3](https://docs.unity3d.com/Documentation/Components/sprite/atlas/sprite-atlas-reference.html) [4](https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh-isReadable.html)
- **Linked challenges:** `pairs_with` `fm_unity_allocator_retains_peak_memory`: Readable textures keep an extra CPU copy that raises the memory peak.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.66.

### Textures turn blurry or pop in because the mipmap streaming memory budget is used up by textures that do not stream (`fm_texture_streaming_budget_counts_non_streaming_textures`)
- **Symptom:** Textures look blurry on the phone and only slowly become sharp, even though they looked fine on my computer.
- **Failure class:** performance_memory
- **Root cause:** A shared texture memory budget is consumed first by textures that cannot drop mips, so streaming textures absorb the shortfall by rendering from lower mip levels.
- **Fix:** Estimate the budget with Texture.desiredTextureMemory in the busiest area and set Memory Budget slightly higher. Reduce the memory of non-streaming textures (size, compression) so streaming textures keep their share, and use Max Level Reduction to keep small mips resident. Check Streaming Controller components that disable streaming or add mipmap bias on a camera.
- **Signals:** Memory Budget; desiredTextureMemory; textures pop or load slowly
  - Variant (unity): Set Memory Budget slightly above Texture.desiredTextureMemory for the busiest area, cut non-streaming texture memory, and review Max Level Reduction and camera Streaming Controller settings.
- **Self-check (runtime):** In a development build on the target device, sample Texture.desiredTextureMemory and current texture memory in the busiest scene, compare with the Quality settings Memory Budget, and capture frames to compare sharpness against an Editor capture. Pass when: Desired texture memory stays within the Memory Budget in the busiest scene, and streamed textures reach their desired mip level without staying blurry.
- **Concrete settings & micro-insights:**
  - Unity mipmap streaming configuration docs: the Memory Budget is for both mipmap streaming and all the mipmap levels of textures that do not use mipmap streaming; with a 100 MB budget and 90 MB of non-streaming textures, only 10 MB remains for streaming.
  - Same page: to stay within budget Unity loads lower-resolution mip levels, which can cause textures to pop or load slowly, and removes unused mips.
  - Same page: mip levels above Max Level Reduction must stay in GPU memory, which might mean Unity exceeds the memory budget.
  - Same page: estimate the budget from Texture.desiredTextureMemory and set Memory Budget slightly higher; in the Editor that value might include textures used to render Editor windows.
  - Same page: a Streaming Controller component can disable mipmap streaming on one camera, or its Mipmap Bias forces smaller or larger mip levels.
- **Trade-off:** A larger budget avoids blur but raises memory use; keeping small mips resident with Max Level Reduction can exceed the budget.
- **Sources:** [1](https://docs.unity3d.com/Manual/TextureStreaming-configure.html) [2](https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-globalTextureMipmapLimit.html)
- **Linked challenges:** `same_root_cause` `ch_mobile_texture_block_size_by_class`: Both decide mobile texture sharpness through memory choices.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.72.

### Sprites are invisible in the build because their Sprite Atlas is not included and nothing supplies it (`fm_sprite_atlas_late_binding_not_supplied`)
- **Symptom:** My characters and items show up while I test, but in the downloaded game they are invisible.
- **Failure class:** rendering_animation
- **Root cause:** A late-bound atlas is deliberately left out of startup loading, so sprites that depend on it render nothing until a listener supplies the atlas.
- **Fix:** Either enable Include in Build on the atlas, or subscribe to SpriteAtlasManager.atlasRequested before the sprites load, load the atlas (for example from its AssetBundle) and pass it to the callback. Assign the atlas and its sprites to the same bundle to avoid duplicates.
- **Signals:** SpriteAtlasManager.atlasRequested wasn't listened to; sprites blank in build
- **Versions:** Sprite Atlas V2 is the default mode in Unity 2022.2 and later.
  - Variant (unity): Enable Include in Build, or handle SpriteAtlasManager.atlasRequested by loading the atlas from its AssetBundle and invoking the callback; subscribe in Awake or OnEnable before sprites request it.
- **Self-check (build):** Build the player, run it, and scan the log for "atlasRequested wasn't listened to"; capture frames of scenes with atlased sprites and compare against Editor captures for missing sprite pixels. Pass when: No atlasRequested warning appears and every atlased sprite visible in the Editor is visible in the build.
- **Concrete settings & micro-insights:**
  - Unity Support (updated November 2026): when Include in Build is disabled, sprites still reference their Sprite Atlas but Unity does not load it, and the sprites are blank (invisible) in the build until code supplies the atlas.
  - Same article: with Sprite Atlas V2 - Enabled (default) or V1 - Always Enabled the sprites are also blank in Play mode; with V2 - Enabled for Builds or V1 - Enabled For Builds the Editor uses the original textures, so sprites are only blank in the build.
  - Warning text when no script listens: "SpriteAtlasManager.atlasRequested wasn't listened to while <atlas name> requested."
  - Same article: Unity can call atlasRequested more than once for the same atlas, so load the bundle only once; the behaviour is the same for Atlas V1 and V2.
- **Trade-off:** Late binding lets atlases load later or vary by device, but adds loading code and a window where sprites can be blank.
- **Sources:** [1](https://support.unity.com/hc/en-us/articles/360000665546-Sprite-Atlas-with-late-binding-and-Asset-Bundles) [2](https://docs.unity3d.com/Documentation/Components/sprite/atlas/sprite-atlas-reference.html)
- **Linked challenges:** `pairs_with` `fm_remote_content_built_but_not_uploaded_to_host`: A late-bound Sprite Atlas that ships as remote content stays blank unless both the upload and the atlasRequested handler work.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.76.

### Sprites and cut-out textures show a dark or coloured fringe around their edges (`fm_transparent_texels_keep_background_color_dark_fringe`)
- **Symptom:** My sprites have a dark outline or halo around them, especially when they are scaled or seen from far away.
- **Failure class:** rendering_animation
- **Root cause:** Texture filtering averages colour regardless of alpha, so transparent texels that keep an unrelated background colour tint the visible edge pixels.
- **Fix:** Enable Alpha Is Transparency on textures whose alpha channel is transparency, and enable Alpha Dilation on sprite atlases. If the alpha channel is used as data instead, leave the option off.
- **Signals:** dark outline; halo around sprite; Alpha Is Transparency
  - Variant (unity): Enable Alpha Is Transparency on the texture importer, and Alpha Dilation plus adequate Padding on sprite atlases.
- **Self-check (static):** List textures with an alpha channel used for transparency (sprite, UI, cut-out materials) and check Alpha Is Transparency on their importers and Alpha Dilation on their sprite atlases; optionally render sprites scaled down and check edge pixels for dark fringes against the source art. Pass when: Every transparency texture has colour dilated into transparent texels, and scaled or minified sprites show no dark fringe.
- **Concrete settings & micro-insights:**
  - Unity TextureImporter.alphaIsTransparency: if the alpha channel represents transparency, enable this property to dilate the colour channels of visible texels into fully transparent areas, which adds padding around transparent areas that prevents filtering artifacts on their edges.
  - Sprite Atlas reference: Alpha Dilation expands the colours of the edge of the sprite into adjacent transparent pixels, to prevent visible edges; Padding sets pixels between sprites to prevent pixels from one sprite appearing in an adjacent sprite, default 4.
- **Trade-off:** Dilation changes colour values in transparent areas, which matters if alpha or hidden colour data is read for other purposes.
- **Sources:** [1](https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter-alphaIsTransparency.html) [2](https://docs.unity3d.com/Documentation/Components/sprite/atlas/sprite-atlas-reference.html)
- **Linked challenges:** `same_root_cause` `ch_texture_atlas_mip_bleeding`: Both come from filtering averaging texels across a boundary; one crosses alpha edges, the other crosses atlas regions.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.64.

### Wave 9 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Read/Write on textures keeps a CPU copy and roughly doubles their memory.
- A Sprite Atlas with Include in Build off needs an atlasRequested listener or its sprites are blank.

### Wave 11 challenge nodes (2)

Merged from the Wave 11 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A mesh whose material uses alpha transparency draws over or hides other transparent meshes because transparent objects are sorted by bounding-box center (`fm_godot_alpha_material_joins_transparent_pass_sorted_by_aabb`)
- **Symptom:** My laser beam disappears behind a wall piece in some spots, even though the wall is fully visible and the beam should be in front.
- **Failure class:** rendering_animation
- **Root cause:** Turning on alpha transparency moves a surface into a pass that is sorted per object by bounding-box center rather than per pixel by depth. When bounding boxes overlap, the sort order can put a farther surface in front of a nearer one.
- **Fix:** A material that uses alpha transparency is drawn in the transparent pass even when its alpha is 1, and transparent objects are ordered by the centers of their bounding boxes, so a large object can be drawn after a smaller one that is in front of part of it. Keep materials that do not need blending out of the transparent pass, use geometry instance transparency (GeometryInstance3D transparency) for fading objects that should keep casting shadows, or split large transparent meshes so their bounding boxes sort correctly.
- **Signals:** render_mode alpha; transparent objects are drawn after all opaque objects; AABB centers
- **Versions:** Reported on Godot 4.7.2.
  - Variant (godot): Do not enable alpha transparency on materials that stay opaque; fade with GeometryInstance3D transparency when shadows must remain; split large transparent meshes whose bounds overlap other transparent meshes.
- **Self-check (runtime):** List MeshInstance3D nodes whose material or shader writes ALPHA or uses a transparency mode while the object is fully opaque. In a test scene, place a small transparent mesh in front of each large fading mesh and orbit and zoom the camera, capturing frames to look for the small mesh disappearing. Pass when: No fully opaque mesh uses alpha transparency, and transparent meshes in front of fading meshes stay visible from every tested camera angle and zoom.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.7.2, December 2026): a cube that fades its ceiling used a shader writing ALPHA from an instance uniform; when another mesh used alpha transparency, the cube drew over that mesh in some places, and the overlap changed with camera zoom.
  - Accepted reply: transparent objects are drawn after all opaque objects, and among transparent objects the order is calculated from the AABB centers.
  - Reply: geometry instance transparency is a good way to keep cast shadows for transparent objects, which material alpha transparency loses.
  - The cube used a second identical mesh only to cast shadows, because the transparent material stopped casting them.
- **Trade-off:** Geometry instance transparency keeps shadows and avoids editing the material, but the object still enters transparency sorting; keeping opaque materials opaque avoids the transparent pass entirely.
- **Sources:** [1](https://forum.godotengine.org/t/3d-model-is-appering-over-a-mesh-but-not-every/149085)
- **Linked challenges:** `same_root_cause` `fm_transparent_particles_write_depth_and_occlude`: Both are transparent-pass ordering problems where a transparent surface hides something that should be visible.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.72.

### Babylon.js WebGPU sometimes fails on the first frame with a null shader context because initAsync resolved before the internal clear effect was ready (`fm_babylon_webgpu_init_resolves_before_internal_clear_ready`)
- **Symptom:** Sometimes when my browser 3D view starts, it crashes with an error about reading 'shaderProcessingContext' of null.
- **Failure class:** rendering_animation
- **Root cause:** An asynchronous initializer that resolves before its internal GPU resources finish loading leaves a window where the first draw can use an effect that has no pipeline yet. The failure depends on whether the first frame happens to need that effect.
- **Fix:** On affected Babylon.js versions, await the engine's initAsync and do not render until it resolves, and upgrade to a release that includes the fix that makes initAsync wait for the internal clear-quad effect and reject if its preparation fails. Until then, avoid drawing a scissored clear during startup, because only a scissored clear uses that internal quad.
- **Signals:** Cannot read properties of null (reading 'shaderProcessingContext'); initAsync; _lookupRenderPipeline
- **Versions:** Reported on @babylonjs/core 9.37.0; fixed by pull request 19249, merged November 30, 2026.
  - Variant (babylon): Upgrade to a Babylon.js release containing pull request 19249, which makes initAsync wait for the internal clear-quad effect.
- **Self-check (runtime):** Check the Babylon.js version against the release that includes the initAsync clear-effect fix. Load the WebGPU build repeatedly, including with pointer movement during loading if the game uses scissored rendering or GPU picking, and scan the console for null shaderProcessingContext errors. Pass when: Repeated WebGPU startups render the first frame without null shader context errors, and the engine version includes the initialization fix or avoids scissored clears during startup.
- **Concrete settings & micro-insights:**
  - Babylon.js forum thread (November 2026, @babylonjs/core 9.37.0, ES modules): startup sometimes threw "TypeError: Cannot read properties of null (reading 'shaderProcessingContext')" from the render pipeline lookup during a clear.
  - Maintainer reply marked as solution: initAsync could resolve while the WGSL shaders for the internal clear quad were still loading; a first frame that needed a scissored clear could hit the null pipeline context, while a regular full-buffer clear does not use that quad.
  - A follow-up reply: a GPU-picking system used a scissor rect, so the race was triggered only when the cursor moved during loading.
  - Fix pull request 19249 (merged November 30, 2026): loads the WGSL shader modules during initialization and waits for the clear effect with Effect.executeWhenCompiled after registering an error observer; rejects on shader loading or preparation errors; WebGPUEngine.CreateAsync propagates those errors; no work is added to the render loop.
- **Trade-off:** Waiting for internal effects during initialization slightly lengthens startup, but removes a timing-dependent first-frame crash.
- **Sources:** [1](https://forum.babylonjs.com/t/webgpu-should-initasync-wait-for-the-internal-clear-quad-effect-to-become-ready/65039) [2](https://github.com/BabylonJS/Babylon.js/pull/19249)
- **Linked challenges:** `same_root_cause` `ch_webkit_webgpu_async_pipeline_stalls_rendering`: Both involve WebGPU pipeline preparation that finishes later than the code that uses it expects.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.7.

### Wave 11 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Count context-loss reloads and stop after a few crashes in a row.

### Wave 12 challenge nodes (4)

Merged from the Wave 12 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### An object moved under a hidden parent with set_parent stays visible, or stays hidden after moving out, because inherited visibility is not refreshed (`fm_bevy_reparent_under_hidden_parent_keeps_old_visibility`)
- **Symptom:** I move an item into a hidden container and it still shows, or I move it out and it stays invisible.
- **Failure class:** rendering_animation
- **Root cause:** Inherited visibility is cached from the parent chain. If moving an entity to a new parent does not mark it changed, the cached value from the old parent stays.
- **Fix:** Update Bevy to a version that refreshes visibility propagation when an entity is reparented (merged December 2024). On older versions, re-insert the entity's Visibility after set_parent, for example Visibility::Inherited, to force propagation.
- **Signals:** set_parent; InheritedVisibility; Visibility::Hidden
- **Versions:** Bevy 0.15; fixed by merged PR 17025 (December 2024).
- **Self-check (runtime):** Hide a parent, reparent a visible child under it, then reparent it back out, and capture the screen after each step. Pass when: The child's visibility matches its current parent chain after every reparent.
- **Concrete settings & micro-insights:**
  - Bevy issue 17024 (Bevy 0.15, fixed by merged PR 17025): calling set_parent on an entity whose inherited visibility was false did not refresh inherited visibility.
  - Issue workaround: inserting Visibility::Inherited after set_parent fixed the display.
  - Merged PR 17025 fixes visibility propagation during reparenting.
- **Trade-off:** Re-inserting Visibility is a small workaround but easy to forget at each reparent site.
- **Sources:** [1](https://github.com/bevyengine/bevy/issues/17024)
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.62.

### An overlay camera, such as the transform gizmo overlay, clears the main scene so only the overlay remains (`fm_bevy_overlay_camera_without_clear_none_wipes_scene`)
- **Symptom:** After turning on an editor-style overlay, the scene disappears and only the overlay is drawn.
- **Failure class:** rendering_animation
- **Root cause:** Each camera clears its target by default before drawing. A later camera meant as an overlay erases what earlier cameras drew unless clearing is disabled.
- **Fix:** Set the overlay camera's clear color to ClearColorConfig::None so it draws on top of the existing image instead of clearing it. Update Bevy to a version that applies this to the transform gizmo overlay camera (merged December 2026).
- **Signals:** ClearColorConfig::None; overlay camera
- **Versions:** Fixed by merged PR 26920 (December 2026).
- **Self-check (runtime):** Enable each overlay camera and capture the frame. Pass when: The main scene stays visible under every overlay.
- **Concrete settings & micro-insights:**
  - Bevy issue 26919 (main branch, fixed by merged PR 26920): the transform gizmo overlay camera wiped the main scene render.
  - Merged PR: set clear_color to ClearColorConfig::None on the gizmo overlay camera, matching the existing multi-camera overlay pattern.
- **Trade-off:** Not clearing keeps earlier content, so overlays must draw with correct depth or order.
- **Sources:** [1](https://github.com/bevyengine/bevy/issues/26919)
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.62.

### A reflection node in a Babylon.js node material lights the scene differently when the environment is a .dds cube map instead of a .env file (`fm_babylon_node_material_dds_environment_colorspace`)
- **Symptom:** My reflective material looks too bright or washed out after I swap the environment texture from .env to .dds.
- **Failure class:** rendering_animation
- **Root cause:** Environment textures can be stored in different color spaces and prefiltering states. A shader block that assumes one format lights the scene incorrectly when given the other.
- **Fix:** Update Babylon.js to a version that adds gamma-space and prefiltered-cube options to the PBR reflection block (merged October 2020), and set them to match the file: prefiltered .env lighting and .dds cube maps are stored differently, so the block must know whether the texture is in gamma space and whether it is prefiltered.
- **Signals:** gammaSpace; prefiltered; .env; .dds
- **Versions:** Fixed by merged PR 9212 (October 2020).
- **Self-check (runtime):** Render the same material with the .env and the equivalent .dds environment and compare the images. Pass when: Both environment formats produce matching lighting.
- **Concrete settings & micro-insights:**
  - Babylon.js issue 9180 (fixed by merged PR 9212): a reflection node rendered an environment differently when loaded as .dds than as a .env generated from it.
  - Merged PR: added a switch to enable or disable gammaSpace for the PBR reflection block and the ability to load a prefiltered cube texture, because prefiltered textures use a specific load path.
- **Trade-off:** Manual color-space switches give control but must match each asset.
- **Sources:** [1](https://github.com/babylonjs/Babylon.js/issues/9180)
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### A WebGL texture appears black when the image size is not a power of two and the default repeat wrapping is left on (`fm_webgl_npot_texture_black_with_default_wrap`)
- **Symptom:** My texture shows fine from local files, but an image loaded from the web renders as black.
- **Failure class:** rendering_animation
- **Root cause:** WebGL 1 restricts non-power-of-two textures to clamp-to-edge wrapping and non-mipmap filters. A texture that breaks those rules is incomplete and samples as black.
- **Fix:** For textures whose width or height is not a power of two, set wrapping to clamp to edge on both axes and use a filter that does not need mipmaps, or resize the image to power-of-two dimensions. In WebGL 1, non-power-of-two textures cannot use repeat wrapping or mipmaps.
- **Signals:** TEXTURE_WRAP_S; CLAMP_TO_EDGE; Texture appears as black
- **Versions:** WebGL 1.
- **Self-check (runtime):** Load textures of several sizes, including non-power-of-two sizes, and capture the rendered output. Pass when: Every texture renders its image, with none black.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 38829 (WebGL, accepted answer): a texture rendered black when loaded from the web, while local files worked.
  - Accepted answer: non-power-of-two textures need their sampling parameters set; switching wrapping to clamp-to-edge fixed it.
- **Trade-off:** Clamping changes wrapping behavior for tiling textures; resizing changes the image.
- **Sources:** [1](https://gamedev.stackexchange.com/q/38829)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Wave 13 challenge nodes (11)

Merged from the Wave 13 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A Babylon.js WebGPU scene stops updating with "used in submit while destroyed" after thin-instance buffers are replaced on a mesh that uses a WGSL shader material (`fm_babylon_webgpu_thin_instance_buffer_stale_render_bundle`)
- **Symptom:** After I change the thin instances of an object, the browser canvas freezes and stops updating.
- **Failure class:** rendering_animation
- **Root cause:** A cached GPU command bundle records the buffers bound when it was built. If a buffer is replaced and destroyed without invalidating the bundle, the bundle keeps submitting a destroyed resource.
- **Fix:** Replacing a mesh geometry buffer destroys the old GPU buffer, but with WebGPU render bundles enabled (compatibility mode off) a cached render bundle can still point at the old buffer, so every later submit fails. Upgrade to a Babylon.js release that invalidates cached render bundles when vertex buffers are added, replaced or removed. On older versions, reset the mesh draw cache once after replacing the thin-instance buffers; it does not need to run every frame. Updating a buffer in place keeps its bundle valid.
- **Signals:** used in submit while destroyed; thinInstanceSetBuffer; compatibilityMode = false
- **Versions:** Babylon.js WebGPU non-compatibility mode; fix in BabylonJS/Babylon.js PR 19051.
- **Self-check (runtime):** In a WebGPU build with compatibility mode off, replace thin-instance buffers after the mesh has rendered, then watch the console and the canvas for several frames. Pass when: No "used in submit while destroyed" errors appear and the canvas keeps updating after the buffers are replaced.
- **Concrete settings & micro-insights:**
  - Babylon.js forum thread: with engine.compatibilityMode = false, replacing the thin-instance buffers of a mesh that uses a WGSL ShaderMaterial after it had been drawn left its cached render bundle pointing at the old, destroyed buffer, and every submit failed afterwards.
  - The Babylon.js team reproduced it and opened fix PR 19051, which invalidates cached render bundles when geometry vertex buffers are added, replaced or removed, without disposing draw contexts and without extra per-frame tracking.
  - Workaround until the fix is available: call resetDrawCache() once on the mesh after the thinInstanceSetBuffer() calls.
- **Trade-off:** Invalidating bundles after buffer changes costs a bundle rebuild on those frames; in-place buffer updates avoid the rebuild.
- **Sources:** [1](https://forum.babylonjs.com/t/webgpu-non-compatibility-mode-thininstancesetbuffer-on-a-wgsl-shadermaterial-mesh-leaves-a-stale-render-bundle-used-in-submit-while-destroyed/64385) [2](https://github.com/BabylonJS/Babylon.js/pull/19051)
- **Linked challenges:** `same_root_cause` `fm_babylon_webgpu_init_resolves_before_internal_clear_ready`: Both are Babylon.js WebGPU lifecycle failures around GPU resources.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### A model renders correctly in WebGL2 but some of its textures are black in WebGPU on Firefox (`fm_babylon_webgpu_firefox_paints_textures_black`)
- **Symptom:** My model looks right in most browsers, but parts of it turn black in Firefox.
- **Failure class:** rendering_animation
- **Root cause:** A browser WebGPU implementation bug can mishandle texture painting that the same engine performs correctly through WebGL2, so the failure follows the browser and backend, not the asset.
- **Fix:** When a model renders correctly with WebGL2 but textures come out black only with WebGPU in Firefox, suspect the browser rather than the material. Compare the same scene in another browser and in WebGL2, check the Firefox version, and update Firefox: the black-texture problem and a related playground-saving problem were fixed in Firefox 160. Keep a WebGL2 fallback for players on older Firefox versions.
- **Signals:** webGPU painting textures as black; Firefox
- **Versions:** Firefox before version 160.
- **Self-check (runtime):** Render the model with WebGL2 and with WebGPU in Firefox and in another browser, and record the Firefox version. Pass when: Textures look the same across backends, or the black result is limited to Firefox older than version 160 and a fallback is in place.
- **Concrete settings & micro-insights:**
  - Babylon.js forum thread: a model rendered perfectly in WebGL2, but its armor texture was black in WebGPU; building the textures through the node material editor gave the same result.
  - Replies found that both the black texture and a failure to save the playground were specific to Firefox.
  - Solution post: Firefox fixed it in upcoming version 160.
- **Trade-off:** Falling back to WebGL2 avoids the browser bug but gives up WebGPU features on that browser.
- **Sources:** [1](https://forum.babylonjs.com/t/webgpu-painting-textures-as-black-firefox/63991)
- **Linked challenges:** `pairs_with` `fm_babylon_webgpu_thin_instance_buffer_stale_render_bundle`: Other Babylon.js WebGPU rendering failures.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A screen-reading shader looks wrong across several sprites because each sprite runs it in its own local space (`fm_screen_shader_applied_per_node_misaligned`)
- **Symptom:** My shader effect looks fine on one sprite, but when it covers several sprites that are not aligned, it looks broken or shifted.
- **Failure class:** rendering_animation
- **Root cause:** A canvas item shader runs per item, with coordinates relative to that item. Grouping the items first gives the shader one shared image and coordinate space.
- **Fix:** When one effect should treat several nodes as one image, do not attach the shader to each node separately. Put the nodes under a CanvasGroup and apply the shader to the group, so the effect runs once over the combined rendering.
- **Signals:** CanvasGroup
- **Versions:** Reported on Godot 4.8.
- **Self-check (runtime):** Apply the effect to a group of offset sprites and capture the result. Pass when: The effect is continuous across all grouped sprites, with no per-sprite shift.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.8): a shader applied to several sprite nodes looked wrong when the sprites were not aligned; the asker considered a SubViewport but thought it excessive.
  - The asker found the answer and noted it: use a CanvasGroup.
- **Trade-off:** A CanvasGroup renders its children to an intermediate buffer, which costs some performance compared with drawing them directly.
- **Sources:** [1](https://forum.godotengine.org/t/how-to-make-a-shader-apply-to-several-nodes-uniformly/148891)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### An Armory3D material value cannot be animated or changed from script because its shader node is not marked as a Parameter (`fm_armory_shader_value_not_marked_parameter`)
- **Symptom:** I try to fade an object by changing a material value from script, but nothing changes.
- **Failure class:** rendering_animation
- **Root cause:** Only shader inputs marked for export become runtime uniforms; unmarked values are compiled as constants.
- **Fix:** In Armory, a shader value is exposed to scripts and logic nodes at runtime only if it is marked as a Parameter in the shader editor (Armory Material Node panel, Parameter tick). Mark the value node as a Parameter, then set it from script or with the set material value node.
- **Signals:** Parameter
- **Versions:** Armory3D forum report.
- **Self-check (runtime):** Change each script-driven material parameter at runtime and capture the frame. Pass when: Every parameter marked for script control visibly changes the material.
- **Concrete settings & micro-insights:**
  - Armory forum thread: animating an alpha fade by driving a value into the alpha connection did nothing.
  - Solution: the shader uniform was not exported from Blender; a Shader Data node works at runtime only if the value is marked as a Parameter, found in the shader editor right panel under Armory Material Node.
  - After ticking Parameter on the value nodes, the engine exposed those uniforms to Haxe and logic nodes.
- **Trade-off:** Exposing values as parameters adds a small amount of runtime control overhead.
- **Sources:** [1](https://forums.armory3d.org/t/how-to-animate-alpha-fade/5989)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Pixel art is blurred in SDL2 even though the scale-quality hint is set to nearest, because the hint was set after the textures were created (`fm_sdl_scale_quality_hint_set_after_texture_creation`)
- **Symptom:** My pixel art looks blurry even though I set the scaling hint to nearest.
- **Failure class:** rendering_animation
- **Root cause:** A creation-time texture property does not change when a global hint changes later.
- **Fix:** The interpolation mode is stored on each texture when it is created. Set the scale-quality hint before creating textures, or set the scale mode on the texture after creation.
- **Signals:** SDL_HINT_RENDER_SCALE_QUALITY
- **Versions:** SDL2.
- **Self-check (runtime):** Create textures after setting nearest filtering, scale the pixel art up, and inspect edges. Pass when: Scaled pixel art keeps sharp pixel edges.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 157578 (accepted answer): the hint must be set before texture creation, because interpolation mode is a property of created textures, not of the rendering pipeline.
- **Trade-off:** None.
- **Sources:** [1](https://gamedev.stackexchange.com/q/157578)
- **Linked challenges:** `pairs_with` `ch_pixel_art_non_integer_window_scale`: Other pixel-art scaling problems.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### An OpenGL texture renders as white or not at all because the default minification filter expects mipmaps that were never uploaded (`fm_opengl_texture_incomplete_without_mipmaps`)
- **Symptom:** My texture does not show unless I set texture parameters.
- **Failure class:** rendering_animation
- **Root cause:** Texture completeness depends on the filter requiring every mipmap level it samples. A default filter that samples mipmaps fails when those levels are missing.
- **Fix:** By default OpenGL assumes a texture has mipmaps. If none were uploaded, the texture is incomplete and is not sampled. Either set the minification filter to a mode that does not use mipmaps, such as nearest or linear, or generate mipmaps, or set the maximum mipmap level to 0.
- **Signals:** texture is incomplete; displaying just white
- **Versions:** OpenGL default texture parameters.
- **Self-check (runtime):** Draw a textured quad with default texture parameters and with the minification filter set to linear, and check for GL errors. Pass when: The texture appears, and no incomplete-texture sampling occurs.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 92320 (accepted answer): default minification expects mipmaps; without them the texture is incomplete. Set GL_TEXTURE_MIN_FILTER to GL_NEAREST or GL_LINEAR, or set GL_TEXTURE_MAX_LEVEL to 0.
- **Trade-off:** Disabling mipmaps can cause shimmering when the texture is minified.
- **Sources:** [1](https://gamedev.stackexchange.com/q/92320)
- **Linked challenges:** `pairs_with` `fm_webgl_npot_texture_black_with_default_wrap`: Other textures that fail because of default sampling parameters.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Only square textures load correctly because the pixel index multiplies x by width instead of y by width (`fm_texture_pixel_index_swaps_row_and_column`)
- **Symptom:** Square images load fine, but rectangular images look scrambled or fail.
- **Failure class:** rendering_animation
- **Root cause:** A linear index encodes row and column asymmetrically. Swapping them is invisible only when width equals height.
- **Fix:** In a row-major pixel array, the index is x plus y times width. Using x times width plus y swaps the roles of row and column, which happens to stay in range for square images and goes wrong for rectangular ones. Use x + y * width.
- **Signals:** Only Square Textures loading correctly
- **Versions:** Manual texture uploads.
- **Self-check (static):** Load a non-square test texture with known corner colors and compare sampled pixels. Pass when: Corner pixels match the source image for non-square textures.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 197778 (accepted answer): the pixel lookup multiplied x by width and added y, and should use x plus width times y.
- **Trade-off:** None.
- **Sources:** [1](https://gamedev.stackexchange.com/q/197778)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Instance colors set after the first render are ignored because the instanced material was compiled without the instance color attribute (`fm_threejs_instanced_color_set_after_first_render`)
- **Symptom:** Colors I assign to instances later never appear.
- **Failure class:** rendering_animation
- **Root cause:** Shader variants are chosen from the attributes present at compile time. Adding an attribute later does not change an already compiled program unless the material is marked for update.
- **Fix:** If instance colors are assigned only after the mesh has already rendered, the material may have been compiled without instance colors. Update three.js to a version that marks the instanced material for update when instanceColor is set or cleared, or set at least one instance color before the first render.
- **Signals:** instanceColor attribute is not defined
- **Versions:** three.js before PR 26430, merged July 2023.
- **Self-check (runtime):** Render an instanced mesh, then assign instance colors asynchronously and render again. Pass when: Late instance colors appear.
- **Concrete settings & micro-insights:**
  - three.js issue 21786: instanceColor was not defined when an InstancedMesh was populated asynchronously; setting a color right after creation avoided it.
  - Fixed by merged PR 26430 (July 2023): flags the instanced material for update whenever instanceColor is set or unset.
- **Trade-off:** A material update recompiles the shader once.
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/21786)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Two WebGPU materials that differ only in whether the color map and emissive map share a texture reuse one compiled shader and show the wrong color (`fm_threejs_webgpu_materials_merge_distinct_texture_slots`)
- **Symptom:** A material shows the emissive color of a different material.
- **Failure class:** rendering_animation
- **Root cause:** Shader caching keys must include every difference that changes sampling. If two texture slots being the same texture is optimized away, materials with different slot relationships collide in the cache.
- **Fix:** The renderer could merge texture nodes and reuse a compiled shader for materials whose texture-slot relationships differ. Update three.js to a version that keeps these texture nodes unmerged, so materials that use different textures for map and emissive map compile separately.
- **Signals:** reuse the same compiled shader
- **Versions:** three.js before PR 35553, merged November 2026.
- **Self-check (runtime):** Render both material variants, in both orders, and compare the unlit emissive result. Pass when: Each material shows its own emissive texture regardless of render order.
- **Concrete settings & micro-insights:**
  - three.js issue 35389: with WebGPURenderer, two materials that differed only in whether map and emissiveMap shared a texture reused one compiled shader; if the shared-texture material rendered first, the other rendered with the wrong emissive sample.
  - Fixed by merged PR 35553 (November 2026): texture nodes from references are no longer merged.
- **Trade-off:** Not merging texture nodes can compile more shader variants.
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/35389)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### A new WebGPU bind group uploads a texture node's old texture after that texture was disposed, because cloning the sampler kept the stale binding (`fm_threejs_cloned_sampler_keeps_disposed_texture`)
- **Symptom:** After replacing a texture, rendering still uses the old one, or a disposed texture is uploaded again.
- **Failure class:** rendering_animation
- **Root cause:** A clone that copies a binding snapshot instead of following the source node keeps a reference to a texture that has been replaced or disposed.
- **Fix:** Cloned sampler nodes must read the texture node's current value, the same way construction and update do. Update three.js to a version that fixes sampler cloning. Do not rely on manually updating the binding, because that can prevent a texture disposed while still in use from being uploaded again.
- **Signals:** old texture
- **Versions:** three.js before PR 35094, merged October 2026.
- **Self-check (runtime):** Replace and dispose a texture used by a node material, then render and inspect which texture is uploaded. Pass when: The current texture is uploaded, and disposed textures are not reused.
- **Concrete settings & micro-insights:**
  - three.js issue 34999: new bind groups uploaded a texture node's old texture even after it was disposed.
  - Fixed by merged PR 35094 (October 2026): clone in both node sampler classes makes the binding see the latest value from the texture node.
  - A collaborator noted that manually calling binding update fixes the stale reference but can stop a texture disposed while still in use from being uploaded again.
- **Trade-off:** None beyond upgrading.
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/34999)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### The Babylon.js display grid draws an extra border on the left and top, so the grid is unbalanced (`fm_babylon_display_grid_draws_extra_border`)
- **Symptom:** The editor grid looks uneven, with an extra line on two sides.
- **Failure class:** rendering_animation
- **Root cause:** An inclusive loop bound draws one extra line on the starting edges.
- **Fix:** The grid drawing started at an index that included the left and top borders. Start one step later so those borders are not drawn and the grid matches the bottom and right sides. Update Babylon.js to a version with that fix.
- **Signals:** display grid
- **Versions:** Babylon.js before PR 10956, merged August 2021.
- **Self-check (runtime):** Display the grid and compare the border lines on all four sides. Pass when: Opposite borders match, with no extra line on the left or top.
- **Concrete settings & micro-insights:**
  - Babylon.js issue 10952: the display grid had rendering issues.
  - Fixed by merged PR 10956 (August 2021): increased the starting index by 1 so the left and top borders are not drawn, balancing them with the bottom and right.
- **Trade-off:** None.
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/issues/10952)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Wave 14 challenge nodes (15)

Merged from the Wave 14 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A Babylon Lite custom WGSL shader fails to compile with "unresolved value" because custom uniforms live under shaderUniforms, not materialUniforms (`fm_babylon_lite_shader_material_custom_uniforms_named_shaderuniforms`)
- **Symptom:** My custom shader material fails to compile in the fragment stage, and the error says a uniform name I used cannot be resolved.
- **Failure class:** rendering_animation
- **Root cause:** A shader generator decides the names of the uniform variables it injects. Code written against a guessed or engine-specific name compiles nowhere, and the error names the missing identifier rather than the naming rule.
- **Fix:** In Babylon Lite shader materials, read custom uniforms through the generated variable shaderUniforms (for example shaderUniforms.uFrontFaceColor). System uniforms such as the camera position stay under shaderSystem (shaderSystem.cameraPosition). Names such as material or materialUniforms are not declared, so replace every custom uniform access with shaderUniforms.
- **Signals:** unresolved value; materialUniforms; shaderUniforms; CreateShaderModule
- **Versions:** Reported on Babylon Lite.
- **Self-check (build):** Compile every custom shader material and search the shader sources for materialUniforms or material. uniform accesses. Pass when: Every custom shader compiles, and custom uniforms are read through shaderUniforms.
- **Concrete settings & micro-insights:**
  - Babylon.js forum thread (Babylon Lite): a shader material with custom struct uniforms compiled its types into the shader but failed with "unresolved value materialUniforms" in the fragment stage, whichever of material, materialUniforms or the material name was tried.
  - Solution: the custom uniform block is bound in both shader stages, but its generated WGSL variable is named shaderUniforms; system uniforms remain under shaderSystem.
  - Same reply: worldViewProjection already includes the world matrix, so multiplying by world again in the vertex shader applies the world transform twice.
  - Follow-up in the thread: sampling a placeholder texture for a sampler that is not needed can multiply the colour unexpectedly.
- **Trade-off:** The generated names are specific to Babylon Lite, so shaders ported from full Babylon.js need their uniform names checked.
- **Sources:** [1](https://forum.babylonjs.com/t/babylon-lite-createshadermaterial-createshadermodule-fails-to-bind-the-custom-uniforms-struct-in-the-fragment-shader-scope-wgsl-parsing-error/63857)
- **Linked challenges:** `pairs_with` `ch_babylon_dual_shader_bundle`: Both concern how Babylon.js and Babylon Lite package and generate shader code.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A Babylon.js scene with clustered lighting renders on Chrome but shows a blank viewport on Firefox WebGPU, because its WGSL passes storage pointers as function parameters (`fm_babylon_clustered_lighting_wgsl_pointer_params_fail_firefox`)
- **Symptom:** My web game looks right in Chrome and Edge, but Firefox shows a blank screen or unlit scene when I use WebGPU.
- **Failure class:** rendering_animation
- **Root cause:** WebGPU shader validation depends on the browser's WGSL compiler and the optional language features it supports, so a shader that one browser accepts can be a hard validation error in another, and an invalid pipeline can blank the frame.
- **Fix:** Treat browser shader compilers as different validators. The clustered-lighting WGSL passed a storage-buffer pointer as a function parameter (ptr<storage, array<u32>>), which is legal only under the optional WGSL extension unrestricted_pointer_parameters. Chrome implements it, Firefox (naga) did not. Use an engine version that includes the upstream fix, or rewrite the clustered chunks so storage access happens from module scope. Test WebGPU builds in Firefox as well as Chromium browsers, because Chromium-only testing does not catch this.
- **Signals:** unrestricted_pointer_parameters; ptr<storage; blank viewport; Firefox WebGPU
- **Versions:** Reproduced on Babylon.js 9.17 to 9.19 with Firefox stable (August 2026).
- **Self-check (runtime):** Open the WebGPU build in Firefox and in a Chromium browser with the console open, and look for shader validation errors and blank frames. Pass when: Both browsers render the lit scene, and neither console reports pipeline validation failures.
- **Concrete settings & micro-insights:**
  - Babylon.js forum thread (Babylon 9.17 to 9.19, Firefox stable on Windows, August 2026): every material using ClusteredLightContainer had an invalid fragment pipeline on Firefox WebGPU (about 35 failures in the reported scene), and each invalid pipeline cleared the colour of the frame it touched.
  - Root cause given in the report: pointer parameters to storage buffers need unrestricted_pointer_parameters, which was absent from navigator.gpu.wgslLanguageFeatures on Firefox.
  - Suggested fix: specialize the clustered chunks per call site so storage access happens at module scope in core WGSL; the reporter shipped this as a client-side transform at createShaderModule, installed only where the extension is missing.
  - The thread was marked solved with a link to an upstream pull request.
- **Trade-off:** A client-side source transform fixes shipped builds quickly but must be removed once the engine fix lands; waiting for the engine fix is cleaner.
- **Sources:** [1](https://forum.babylonjs.com/t/clustered-lighting-wgsl-fails-validation-on-firefox-webgpu-ptr-storage-function-parameter-requires-unrestricted-pointer-parameters-which-naga-doesnt-implement/63887)
- **Linked challenges:** `same_root_cause` `fm_babylon_webgpu_firefox_paints_textures_black`: Both are Firefox WebGPU differences that Chromium testing misses.; `pairs_with` `fm_babylon_firefox_webgpu_depth_prepass_metal_fails`: Another Firefox WebGPU shader failure that works on other backends.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### On Firefox WebGPU with Apple Metal, a material with needDepthPrePass stops rendering with a Metal "redefinition of _tmp" shader error (`fm_babylon_firefox_webgpu_depth_prepass_metal_fails`)
- **Symptom:** My scene renders on WebGL2, but on Firefox with WebGPU on a Mac it stops rendering as soon as a material uses a depth pre-pass.
- **Failure class:** rendering_animation
- **Root cause:** A browser can mistranslate valid shader code for one graphics backend, so a material feature fails only on that browser and backend while the same scene works elsewhere.
- **Fix:** Recognize this as a browser compiler bug rather than a material setup error. On Babylon.js 9.14.0 with Firefox 152 on Apple Silicon, setting needDepthPrePass = true made Firefox translate the WGSL to Metal code that defined _tmp twice, and the fragment shader failed. The reporter confirmed the failure was fixed in Firefox Nightly. Until users have a fixed Firefox, avoid the depth pre-pass on that combination or fall back to WebGL2, and retest on current Firefox before changing materials.
- **Signals:** needDepthPrePass; redefinition of _tmp; Metal: program_source
- **Versions:** Reported on Babylon.js 9.14.0 with Firefox 152.0.3 on Apple Silicon.
- **Self-check (runtime):** Run the scene on Firefox with WebGPU on macOS with the depth pre-pass on and off, and read the console for Metal shader errors. Pass when: The scene renders with the depth pre-pass enabled, or the fallback path is used on affected Firefox versions.
- **Concrete settings & micro-insights:**
  - Babylon.js forum thread (Babylon.js 9.14.0, Firefox 152.0.3 on Apple M3, macOS): a minimal playground with needDepthPrePass = true and alpha 1.0 failed only on Firefox WebGPU with Metal; WebGL2 worked.
  - Console: "Internal error in ShaderStages(FRAGMENT) shader: Metal" followed by "error: redefinition of '_tmp'".
  - A reply suspected a bug in Firefox's shader compiler (naga); the solution post reports the bug was fixed in Firefox Nightly.
- **Trade-off:** Disabling the depth pre-pass avoids the crash but loses its depth-sorting benefit for transparent or overlapping geometry.
- **Sources:** [1](https://forum.babylonjs.com/t/firefox-webgpu-metal-crashes-fails-when-needdepthprepass-is-set-to-true/63723)
- **Linked challenges:** `same_root_cause` `fm_babylon_clustered_lighting_wgsl_pointer_params_fail_firefox`: Both are Firefox WebGPU shader failures tied to its shader compiler.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A Babylon Lite WGSL shader written for thin instances fails on regular meshes, and instance colours are a separate input from vertex colours (`fm_babylon_lite_thin_instance_shader_not_shared_with_regular_mesh`)
- **Symptom:** My custom shader works on instanced meshes but does not compile on normal meshes, or instanced colours do not show.
- **Failure class:** rendering_animation
- **Root cause:** Instanced and non-instanced draws expose different vertex inputs, so a shader that names instance-only inputs is tied to one pipeline variant unless a helper hides the difference.
- **Fix:** Do not reference thin-instance attributes such as world0 to world3 directly if the shader must also run on regular meshes. In Babylon Lite, enable the opt-in instance world helper (enableShaderMaterialInstanceWorld) and use getFinalWorld(input), which returns the mesh world matrix for regular meshes and the mesh world times the instance matrix for thin-instanced meshes. input.color is the ordinary per-vertex colour, while colours set with setThinInstanceColors() arrive as input.instanceColor only in a thin-instanced pipeline variant with an instance-colour buffer; a shared colour helper was proposed separately.
- **Signals:** getFinalWorld; enableShaderMaterialInstanceWorld; input.instanceColor; world0
- **Versions:** Babylon Lite, helper added by pull request 674.
- **Self-check (build):** Compile the custom shader on both a regular mesh and a thin-instanced mesh, and compare instance colours with the intended tint. Pass when: Both mesh kinds compile and render with the correct transforms and colours.
- **Concrete settings & micro-insights:**
  - Babylon.js forum thread (Babylon Lite): full Babylon.js uses includes that make finalWorld the world matrix or world times instance matrix, so one material serves both mesh kinds; Lite had no equivalent at first.
  - Reply: directly referencing world0 through world3 makes the WGSL specific to thin-instanced meshes; pull request 674 added the opt-in enableShaderMaterialInstanceWorld and getFinalWorld(input).
  - Same reply: the feature is opt-in, and bundle measurements showed a 0-byte delta for scenes that do not enable it.
  - Solution: input.color and input.instanceColor are different attributes; a shader that directly references input.instanceColor cannot also be used by a regular mesh.
- **Trade-off:** The helper keeps one shader source for both mesh kinds but must be enabled per material.
- **Sources:** [1](https://forum.babylonjs.com/t/lite-custom-wgsl-shaders-for-both-regular-and-thin-instanced-meshes/64050)
- **Linked challenges:** `pairs_with` `fm_babylon_webgpu_thin_instance_buffer_stale_render_bundle`: Both concern Babylon.js thin-instance rendering.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Babylon Lite setClipPlane stores the scene clip plane but built-in PBR, Standard and Shader materials are not clipped (`fm_babylon_lite_scene_clip_plane_ignored_by_builtin_materials`)
- **Symptom:** I set a clip plane for the scene, but my meshes are not cut by it.
- **Failure class:** rendering_animation
- **Root cause:** A scene-level setting only affects rendering if every material path reads it; a setting that is stored and uploaded but not consumed by some materials silently does nothing for them.
- **Fix:** On Babylon Lite 1.8.0, setClipPlane stored the plane and wrote scene.clipPlane into the scene uniform buffer, but meshes using the built-in PBR, Standard and Shader materials were not clipped. Update to a Babylon Lite version that includes the fix that makes built-in PBR and Standard materials honor the scene clip plane, and verify clipping on each material type used.
- **Signals:** setClipPlane; scene.clipPlane; not clipped
- **Versions:** Reported on Babylon Lite 1.8.0.
- **Self-check (runtime):** Enable the clip plane and view meshes with each material type used in the game. Pass when: Every material type is clipped by the plane.
- **Concrete settings & micro-insights:**
  - Babylon.js forum thread (Babylon Lite 1.8.0): SceneContext.clipPlane and setClipPlane(scene, plane) were publicly exposed and the plane reached the scene uniform buffer.
  - Same report: meshes with built-in PBR materials were not clipped, and the same gap existed in the built-in Standard and Shader material paths.
  - Solution: linked the fix pull request "honor scene clip plane in built-in PBR and Standard materials".
- **Trade-off:** Updating the library is the clean fix; a custom shader that clips manually duplicates engine work.
- **Sources:** [1](https://forum.babylonjs.com/t/lite-setclipplane-pbr-standard-and-shader-materials-are-not-clipped/63747)
- **Linked challenges:** `pairs_with` `fm_babylon_lite_pbr_self_shadow_missing_lights_uniform`: Both are Babylon Lite built-in material gaps fixed upstream.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Babylon Lite PBR materials fail to compile with "unresolved type lightsUniforms" when self-shadowing is used (`fm_babylon_lite_pbr_self_shadow_missing_lights_uniform`)
- **Symptom:** Turning on shadows breaks my PBR objects with a shader error, while standard materials still work.
- **Failure class:** rendering_animation
- **Root cause:** Engines compile shader variants for feature combinations; if a variant is selected before its declarations are loaded, only that combination fails to compile.
- **Fix:** This was a Babylon Lite PBR shader-generation bug, not a self-shadowing limitation. The shadow pass selected a single-light shader variant whose lightsUniforms declaration was not loaded, so WGSL compilation failed; StandardMaterial worked and disabling receiveShadows avoided the error. Update to a Babylon Lite version that includes the fix that preloads the self-shadow caster shader variant.
- **Signals:** unresolved type; lightsUniforms; receiveShadows; self shadowing
- **Versions:** Reported on Babylon Lite before the variant-preload fix.
- **Self-check (build):** Render PBR meshes that both cast and receive shadows and check the console for WGSL errors. Pass when: PBR meshes compile and show correct shadows, including self-shadowing.
- **Concrete settings & micro-insights:**
  - Babylon.js forum thread (Babylon Lite): self-shadowing with the PBR material produced "unresolved type 'lightsUniforms'" and broken shadows; the Standard material worked.
  - The error disappeared when receiveShadows was disabled on the mesh.
  - Maintainer reply: the shadow pass selects a single-light shader variant whose lightsUniforms declaration was not loaded.
  - Solution: linked the fix pull request "preload self-shadow caster shader variant".
- **Trade-off:** Disabling receiveShadows is a quick workaround but removes shadows on that mesh.
- **Sources:** [1](https://forum.babylonjs.com/t/lite-shader-error-because-of-self-shadowing/63966)
- **Linked challenges:** `pairs_with` `fm_babylon_lite_scene_clip_plane_ignored_by_builtin_materials`: Both are Babylon Lite built-in material gaps fixed upstream.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Creating a Babylon.js RawCubeTexture on WebGPU with invertY true throws "GPUTexture was provided instead of an InternalTexture" (`fm_babylon_webgpu_raw_cubetexture_inverty_throws`)
- **Symptom:** My cube texture loads on WebGL, but on WebGPU the game throws an invalid texture error when the texture is created flipped.
- **Failure class:** rendering_animation
- **Root cause:** Backends differ in when image flips happen; a code path that hands the backend's native texture object to a step that expects the engine's wrapper fails only when that step runs.
- **Fix:** This was an engine bug in the WebGPU raw cube texture upload path. WebGPU cannot flip Y at upload time, so Babylon.js runs a GPU post-process that needs its InternalTexture, but updateRawCubeTexture passed the raw GPUTexture. Set invertY to false as a workaround, or update to a Babylon.js version that passes the InternalTexture into the cube update path.
- **Signals:** RawCubeTexture; invertY; GPUTexture was provided instead of an InternalTexture
- **Versions:** Reported for the Babylon.js WebGPU engine.
- **Self-check (runtime):** Create raw cube textures on WebGPU with invertY on and off and watch for exceptions. Pass when: Both settings create the cube texture without errors.
- **Concrete settings & micro-insights:**
  - Babylon.js forum thread: creating a RawCubeTexture in WebGPU with invertY true threw "updateTexture: Can't process the texture data because a GPUTexture was provided instead of an InternalTexture!"; invertY false or WebGL did not fail.
  - Solution: on WebGPU the Y flip is a GPU post-process (invertYPreMultiplyAlpha) that needs an InternalTexture; the cube path passed the raw GPUTexture.
  - Same reply: the WebGPU 2D raw path already passed the InternalTexture; only the cube path was wrong, and the fix passes the InternalTexture.
- **Trade-off:** Turning off invertY avoids the crash but may show the cube texture upside down if the data needs flipping.
- **Sources:** [1](https://forum.babylonjs.com/t/setting-invert-y-when-creating-a-rawcubetexture-in-webgpu-crashes/63895)
- **Linked challenges:** `pairs_with` `fm_babylon_webgpu_water_material_pipeline_srgb_warning_spam`: Both are Babylon.js WebGPU backend bugs.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Babylon.js WebGPU logs thousands of invalid render pipeline warnings every frame when WaterMaterial and DefaultRenderingPipeline are used together (`fm_babylon_webgpu_water_material_pipeline_srgb_warning_spam`)
- **Symptom:** The browser console fills with the same shader error over and over when water and post-processing are both enabled.
- **Failure class:** rendering_animation
- **Root cause:** A shader helper written for one value type fails when a feature combination feeds it a vector, and a per-frame pipeline rebuild turns one error into console spam.
- **Fix:** On Babylon.js 9.16.1 with the WebGPU backend, using WaterMaterial together with DefaultRenderingPipeline produced a WGSL error every frame: toLinearSpace was called with a vec3 where an f32 was expected. The issue was fixed in 9.16.2, so update to 9.16.2 or later; until then, avoid combining the two on WebGPU or use WebGL.
- **Signals:** toLinearSpace; Invalid RenderPipeline; WaterMaterial
- **Versions:** Broken on Babylon.js 9.16.1 WebGPU; fixed in 9.16.2.
- **Self-check (runtime):** Run the WebGPU build with water and the default rendering pipeline enabled and watch the console for repeated shader errors. Pass when: No repeated pipeline or shader errors appear.
- **Concrete settings & micro-insights:**
  - Babylon.js forum thread (Babylon.js 9.16.1, WebGPU, Chrome): with WaterMaterial and DefaultRenderingPipeline together, the console flooded with thousands of warnings every frame.
  - Error: "type mismatch for argument 1 in call to 'toLinearSpace', expected 'f32', got 'vec3<f32\>'" while validating the pipeline.
  - Solution: fixed in 9.16.2.
- **Trade-off:** Updating the engine is the direct fix; disabling one of the two features changes the look.
- **Sources:** [1](https://forum.babylonjs.com/t/webgpu-watermaterial-defaultrenderingpipeline-together-spam-thousands-of-invalid-renderpipeline-warnings-every-frame/63769)
- **Linked challenges:** `pairs_with` `fm_babylon_webgpu_raw_cubetexture_inverty_throws`: Both are Babylon.js WebGPU backend bugs.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A blur added to a Phaser camera for an overlay scene stays after the overlay closes (`fm_phaser_camera_postfx_stays_after_overlay_scene_closes`)
- **Symptom:** The game stays blurred after I close the shop or pause menu.
- **Failure class:** rendering_animation
- **Root cause:** A camera effect is state owned by the camera, not by the scene that requested it, so closing that scene does not undo it.
- **Fix:** Camera post effects stay until removed. Keep the effect instance returned by camera.postFX.addBlur() and remove it with camera.postFX.remove(effect) when the overlay closes, or call camera.postFX.clear() if no other effects are on the camera. The game scene can also clear its effects in its RESUME event handler.
- **Signals:** postFX.addBlur; postFX.remove; postFX.clear
- **Versions:** Reported on Phaser 3.
- **Self-check (runtime):** Open and close the overlay scene several times and check the game scene after each close. Pass when: The blur is gone every time the overlay closes.
- **Concrete settings & micro-insights:**
  - Phaser forum thread: the game scene was paused and blurred with this.cameras.main.postFX.addBlur() while a shop scene launched in front; the blur remained after leaving the shop.
  - Solution: call remove on the camera's postFX with the effect instance, or clear to remove all effects without keeping a reference.
  - Reply: listen for Phaser.Scenes.Events.RESUME in the game scene and clear the post effects there.
- **Trade-off:** clear() is simpler but removes other camera effects too; remove() needs the stored effect reference.
- **Sources:** [1](https://phaser.discourse.group/t/removing-blur-effect-from-another-scene/15434)
- **Linked challenges:** `pairs_with` `fm_wake_or_resume_data_never_reaches_init`: Both concern state when a paused Phaser scene resumes.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A Godot instance uniform never changes because the script sets it on the material instead of on the node (`fm_godot_instance_uniform_set_on_material_has_no_effect`)
- **Symptom:** My shader parameter is declared as an instance uniform, and changing it from code does nothing.
- **Failure class:** rendering_animation
- **Root cause:** Instance uniforms are stored on each drawing node so that nodes sharing a material can have different values; writing them through the material targets storage the shader does not read.
- **Fix:** An instance uniform belongs to the node that draws, not to the shared material. Set it with set_instance_shader_parameter() on the CanvasItem or GeometryInstance3D node, for example the MeshInstance3D, and leave material parameters to set_shader_parameter(). In an import script, set instance parameters on the MeshInstance3D after the loop over mesh surfaces, because the parameter is part of the MeshInstance3D and not the Mesh.
- **Signals:** instance uniform; set_shader_parameter; set_instance_shader_parameter
- **Versions:** Reported on Godot 4.7.2.
- **Self-check (runtime):** Change each instance uniform at runtime and compare the rendered result with the requested value. Pass when: Every instance uniform change is visible on the node it was set on.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.7.2): a spatial shader declared instance uniform float alpha_wanted_value, and the script called set_shader_parameter on the surface override material; the rendered cube stayed fully visible.
  - Solution: to modify an instance uniform from GDScript, call set_instance_shader_parameter on the node, not the material.
  - Godot forum thread (Godot 4.7.2, import script): instance shader parameters were assigned to some imported nodes but not most of them.
  - Solution: the instance parameter is part of the MeshInstance3D and not the Mesh itself, so set it at the end, outside the surface loop.
- **Trade-off:** Instance uniforms let copies of one material differ without duplicating the material, but they must be set per node.
- **Sources:** [1](https://forum.godotengine.org/t/basic-shader-not-working/148368) [2](https://forum.godotengine.org/t/set-instance-shader-parameters-in-import-script/148195)
- **Linked challenges:** `pairs_with` `fm_godot_web_instance_uniforms_shaders_stop`: Both concern Godot instance uniforms.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A Godot 2D player is drawn behind rooms because nodes are drawn in tree order and the player comes first (`fm_godot_2d_node_drawn_behind_later_siblings`)
- **Symptom:** My character walks behind the scenery instead of in front of it.
- **Failure class:** rendering_animation
- **Root cause:** Without explicit depth, 2D draw order follows the scene tree, so spawning order and node order decide what appears in front.
- **Fix:** In Godot 2D, nodes are drawn in tree order unless z_index or y-sort changes it, so a node that comes earlier in the tree is drawn behind later siblings. Put spawned scenery in a container placed before the player in the tree, move the player after the scenery, or raise the player's z_index.
- **Signals:** drawn behind; tree order; comes first in the tree
- **Versions:** Reported on Godot 4.8 rc1.
- **Self-check (runtime):** Walk the player through every area, including areas with spawned scenery, and capture screenshots. Pass when: The player is drawn in front of scenery that should be behind it.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.8 rc1): the player walked behind the other rooms of a ship, which were spawned onto markers.
  - Solution: nodes are drawn in tree order, and the player was drawn before the rooms because it came first in the tree; add a Node2D container before the player to hold the rooms.
  - Same thread, second bug: a movement flag set to false when opening a UI was not set back to true after closing it, which left the player stuck.
- **Trade-off:** Tree order is simple but changes whenever nodes are reordered or spawned later.
- **Sources:** [1](https://forum.godotengine.org/t/not-sure-how-to-keep-the-spaceships-and-players-status-across-different-scenes/148449)
- **Linked challenges:** `pairs_with` `fm_screen_shader_applied_per_node_misaligned`: Both concern how Godot 2D draws groups of nodes.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A fullscreen post-processing ColorRect affects the world and menu but not the in-game UI, which is drawn on a higher canvas layer (`fm_godot_fullscreen_postprocess_misses_ui_on_higher_canvas_layer`)
- **Symptom:** My screen effect works on the main menu, but once the game starts the in-game UI is not affected.
- **Failure class:** rendering_animation
- **Root cause:** Screen effects read the frame as rendered so far, and canvas layers are drawn in layer order, so anything on a later layer is not part of the image the effect reads.
- **Fix:** A screen-reading shader only affects what was drawn before it. If the in-game UI is on a CanvasLayer above the post-processing rect, it is drawn afterwards and stays unaffected. Put the ColorRect under a CanvasLayer whose layer value is higher than the UI layers it should affect. Watch for side effects: a CanvasLayer that belongs to a scene is freed with that scene, and stacking several post-processing layers can change which layers are visible.
- **Signals:** post processing; CanvasLayer; UI is no longer affected
- **Versions:** Reported on Godot 4.7.
- **Self-check (runtime):** Enable the post-processing effect in the menu and in gameplay and compare the world and every UI layer. Pass when: Every layer that should be affected shows the effect, and layers meant to stay clean are unchanged.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.7): an autoloaded fullscreen ColorRect applied post-processing to the 3D world and the main menu UI, but not to the UI once the game was entered.
  - Solution: make a CanvasLayer the parent of the ColorRect and set its layer higher than the UI.
  - Follow-up: leaving the scene that held the CanvasLayer freed the ColorRect too, so it had to be kept before switching scenes; another post-processing shader drawn under it stopped working, and UI menus disappeared when set to render over that second shader.
- **Trade-off:** Raising the post-process layer covers the UI but also affects UI that should stay clean, and layer ownership must survive scene changes.
- **Sources:** [1](https://forum.godotengine.org/t/post-processing-ui-via-autoloaded-node/148060)
- **Linked challenges:** `pairs_with` `fm_godot_2d_node_drawn_behind_later_siblings`: Both depend on Godot draw order.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Per-sprite colour tints stop working in MonoGame after a custom effect is passed to SpriteBatch.Begin (`fm_monogame_spritebatch_effect_ignores_per_sprite_tint`)
- **Symptom:** After I add a screen shader, sprites no longer take the colour tint I pass when drawing them.
- **Failure class:** rendering_animation
- **Root cause:** Sprite tint is applied by the sprite shader; replacing that shader with a custom effect drops the tint unless the effect reads it.
- **Fix:** A custom effect supplied to SpriteBatch.Begin replaces the default sprite shader, so the per-sprite colour can be ignored unless the effect uses it. For a full-screen effect such as a CRT filter, draw the scene normally to a RenderTarget2D with the default sprite shader so tints apply, then draw that render target to the screen with the effect.
- **Signals:** color tint; SpriteBatch.Begin; effect
- **Versions:** Reported on MonoGame.
- **Self-check (runtime):** Draw tinted sprites with the screen effect enabled and compare their colours with the effect disabled. Pass when: Tinted sprites look the same with and without the screen effect.
- **Concrete settings & micro-insights:**
  - MonoGame community thread: after a CRT effect was passed to SpriteBatch.Begin, the colour tints passed to Draw() calls, used to grey out tiles outside the field of view, stopped being applied.
  - Solution by the reporter: drew everything to a RenderTarget and then applied the effect to that.
- **Trade-off:** Rendering to a target adds a full-screen pass and memory for the target.
- **Sources:** [1](https://community.monogame.net/t/color-tint-doesnt-work-after-shader-added-to-spritebatch/20530)
- **Linked challenges:** `pairs_with` `fm_godot_fullscreen_postprocess_misses_ui_on_higher_canvas_layer`: Both concern full-screen effects.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Bevy shadows stay visible after switching RenderLayers because shadows did not respect render layers (`fm_bevy_shadows_ignore_render_layers`)
- **Symptom:** I switch which layer the camera shows, but shadows of objects on the hidden layer are still drawn.
- **Failure class:** rendering_animation
- **Root cause:** Shadow passes render casters separately from the main view; if that pass does not apply the camera's layer filter, hidden objects still cast visible shadows.
- **Fix:** In Bevy 0.15.2, shadows of objects were still rendered when the camera rendered a different render layer. This was fixed upstream by pull request 20327. Update to a Bevy version that includes the fix, and test layer switching with shadow-casting lights.
- **Signals:** Shadows do not respect render layers; RenderLayers
- **Versions:** Reported on Bevy 0.15.2; fixed by PR 20327.
- **Self-check (runtime):** Switch the camera between render layers with shadow-casting objects on each layer and capture screenshots. Pass when: No shadows from objects on hidden layers are visible.
- **Concrete settings & micro-insights:**
  - Bevy issue (Bevy 0.15.2 and main): RenderLayers were used to switch between scenes by changing the camera's RenderLayers, but shadows of objects remained even though the camera rendered a different layer.
  - Maintainer comment: high impact bug, not a regression, moved out of the 0.16 milestone.
  - Solution: fixed by Bevy pull request 20327.
- **Trade-off:** Updating the engine brings the fix but may require other migration changes.
- **Sources:** [1](https://github.com/bevyengine/bevy/issues/18000) [2](https://github.com/bevyengine/bevy/pull/20327)
- **Linked challenges:** `pairs_with` `fm_bevy_overlay_camera_without_clear_none_wipes_scene`: Both concern Bevy cameras and layers.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### PixiJS graphics shapes do not render on some Android phones in Chrome when the browser uses its Vulkan backend (`fm_pixi_shapes_not_rendered_on_some_android_chrome_vulkan`)
- **Symptom:** Rectangles, circles and other drawn shapes are invisible on some phones, but sprites show.
- **Failure class:** rendering_animation
- **Root cause:** A browser graphics backend can fail to upload a canvas used as a texture, so content drawn into that canvas never appears, while ordinary image textures still render.
- **Fix:** On some Android devices, Chrome used a Vulkan backend that failed to upload the canvas texture PixiJS uses for filled shapes, so Graphics shapes did not render. A contributor found that drawing a single pixel after the fill when creating the white texture forced the upload and fixed the shapes. Update PixiJS to a version that includes that fix. As a diagnostic, disabling Vulkan in the browser flags restored rendering, which points to the browser backend rather than the game code.
- **Signals:** Shapes not Rendering; Vulkan; Graphics
- **Versions:** Reported on PixiJS v6 era, 2022.
- **Self-check (runtime):** Open the web build on Android Chrome devices and check that drawn shapes are visible. Pass when: Graphics shapes render on the tested Android devices.
- **Concrete settings & micro-insights:**
  - PixiJS issue: on several recent Samsung phones, PixiJS Graphics shapes such as rectangles, circles and polygons were not rendered at all.
  - Report workaround: disabling Vulkan in the Chrome flags restored rendering.
  - Contributor reply: drawing a single pixel after the fillRect when creating the white texture fixed the issue on the affected phone.
- **Trade-off:** Asking players to change browser flags is not acceptable for a shipped game; the library fix is the right path.
- **Sources:** [1](https://github.com/pixijs/pixijs/issues/8315)
- **Linked challenges:** `pairs_with` `fm_babylon_webgpu_firefox_paints_textures_black`: Both are browser-specific rendering failures on the web.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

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

### D08.1 CC0 and licensed asset libraries: toolbox vetting, pack mixing, license drift

**Nodes:** `ch_roblox_toolbox_model_script_vetting`, `ch_roblox_toolbox_sandbox_capabilities`, `ch_asset_pack_scale_reference_check`, `ch_asset_pack_texel_filter_color_match`, `ch_lowpoly_palette_texture_import_compression`, `ch_asset_license_drift_keep_downloaded_license`, `ch_itch_asset_license_extra_restrictions`

Free art is safe to reuse only after three checks: what scripts came with it, whether packs agree on scale and texels, and which license text applied when it was downloaded. Roblox third-party asset docs say backdoors often sit in legitimate-looking buildings or vehicles, the Toolbox marks models that contain scripts, and moderation is not guaranteed to remove all malicious scripts. Asset details list triangle, vertex and script count, and Disable Scripts lets a decorative model be used without running its scripts. Malicious scripts hide code with whitespace pushed off-screen, long scrollbars, names such as LightConfig, and disguised classes such as Rotates, Snaps, Motors, Joints, Fire or Values. Sandboxing is the documented strongest defense: set the Workspace sandbox mode to Experimental, set the model Sandboxed, and grant only needed Capabilities, keeping Network, DataStore, AssetRequire, CapabilityControl and LoadString off unless understood. Capabilities are an experimental client beta, and a June 2026 DevForum reply said automatic Toolbox sandboxing did not yet isolate most scripts. Mixing packs is a side-by-side test: Godot treats 1 unit as 1 meter, so a 1.8 m capsule checks scale and Root Scale fixes a pack once; with nearest filtering, texture squares should be about the same size on screen; one shared color grade pulls saturation together. Godot switches embedded GLB palettes to VRAM Compressed the first time the editor draws a 3D scene, and 4 by 4 block compression ruins palettes such as a 2 by 1 bench or 3 by 3 house; Embed as Uncompressed keeps them exact. License drift is real in both directions: Quaternius Asset License v1.0 (last updated 8/28/2026) allows commercial use without credit but bans redistributing assets as assets, while its FAQ and some pack pages still say CC0, and section 7 says changes are not retroactive. An itch.io paid asset license (21 April 2025) allows commercial game use but bans AI training, evaluation and datasets, and bans generative systems that distribute derivative assets to third parties.

**Meta-thought:** Asset reuse fails in three different places that beginners experience as one problem: hidden behavior inside a pretty model, visual disagreement between packs, and terms that changed after the download. Inspection, a reference capsule and a kept license file are cheap records. Sandboxing and popularity are extra layers, not substitutes for reading scripts and the license that shipped with the copy in the project.

### D08.2 2D sprites and pixel art: shimmer, uneven pixels, camera and snapping

**Nodes:** `ch_godot_pixel_camera_float_jitter`, `ch_pixel_speed_physics_tick_alignment`, `ch_pixel_art_non_integer_window_scale`, `ch_godot_snap_vertices_rotated_pixel_art`, `ch_unity_pixel_perfect_camera_jitter`, `ch_pixel_art_diagonal_stepping`

Pixel shimmer splits into scale problems, camera disagreement, timing disagreement and snapping mode. Godot docs: a 640x360 base in a 1366x768 window scales by about 2.133x and shows uneven pixels; integer scale shows 1280x720 at 2x with black bars. 640x360 scales to 1280x720, 1920x1080, 2560x1440 and 3840x2160. Fullscreen mode leaves a 1-pixel line that can change integer scaling, so Exclusive Fullscreen is preferred. A follow camera parented to the character keeps the float position while the sprite renders rounded; camera.global_position = global_position.round() fixed straight movement in Godot forum topic 75305, while diagonal stepping remained. Godot PR #87297 changed sprite and canvas snapping from floor to round. Issue #93048: speed that is not a multiple or divider of the 60 Hz physics step alternates one-pixel and two-pixel moves; fixes were SPEED 60 with movement in _physics_process and Camera2D update mode Physics, or Physics Ticks per Second 70, plus interpolation when ticks are not multiples of 60. Diagonal normalization multiplies speed by about 0.707. Snap 2D Vertices to Pixel made rotated 640x360 art recalculate as the camera moved in 4.3.dev4; disabling it fixed the case, and the docs say not to combine it with transform snapping. Unity Pixel Perfect Camera Grid Snapping offers Pixel Snapping, which does not change Transform positions, or Upscale Render Texture, which gives unaliased and unrotated pixels. Unity troubleshooting separates uneven pixels at rest from jitter only during motion, and warns not to quantize a Rigidbody2D every rendered frame.

**Meta-thought:** The same visible hop can come from a fractional window scale, a camera that keeps a fractional position, a speed that does not divide the tick rate, or vertex snapping on rotated art. Diagnose by stopping motion first: if pixels are uneven while still, fix scale and import; if only movement hops, check camera rounding, tick alignment and which snap setting is on. Diagonal stepping is its own case and is not fixed by the straight-line camera rounding.

### D08.3 3D modeling and code-authored models

**Nodes:** `ch_code_authored_realistic_human_reuse_cost`, `ch_sculta_script_modeling_verification`, `ch_clay_engine_code_models_closed_runtime`

Code-authored 3D is judged by reuse, runtime cost, verification and license, not by line count or a demo video. The nobody procedural human is MIT (Copyright (c) 2026 Ediz Ege Mercan). Its README counts 17,679 lines of code in 394 files, shaders included, built into one HTML file of about 3.3 MB (2.5 MB gzipped). There are no image files, scans, sound files or runtime libraries, but the face was measured from Gemini-generated portraits, and neither the portraits nor the measuring scripts are published. The head control mesh is subdivided three times to about 165,000 points; the cheek soft body has 51,855 tetrahedra solved 480 times per second; hair is 197,162 strands. Codrops says it needs WebGPU and a dedicated GPU, Chrome 135 or newer, runs smoothly on an RTX 4060 Ti, RTX 2060 and RX 580, and that high-end phones get a lighter version and run it slowly. First visit is about half a minute on an RTX 4060 Ti and opening uses about 4 GB of memory. A reply said 17,000 lines with zero reusability is not a brag. Sculta's LICENSE on main is MIT, Copyright (c) 2026 wrong-nebula and Sculta contributors, so an earlier GPL note is outdated. Its README claims an earlier test with 12 AI models passed 95.5% of tasks within three tries versus 79.1% for Blender's Python API, with 3.5x fewer tokens; that is the project's own benchmark. The README also offers curl-to-shell and irm-to-iex installers and warns that sculta.cc is not theirs. An X article by @bebuu_ai reports local Qwen 4 35B plus Sculta, a verification-before-completion skill, about 378,000 tokens and about an hour and a half, with floating walls and broken proportions if the 35B model is left unchecked. Clay Engine is a closed native engine for coding agents; its terms allow runtime distribution only in object code, forbid reverse engineering, and say fees or royalties may change. The post claiming AAA models in code shows no model source or topology evidence.

**Meta-thought:** A code-built character can be impressive and still be a renderer demo rather than a reusable game asset. Ask whether the result exports, whether topology stays stable across edits, what device it needs at startup, and whether the license allows the intended reuse. Agent modeling loops improve when a failed step is checked and undone, but install instructions that pipe remote scripts into a shell should not be followed.

### D08.5 lighting, shadows and named rendering vocabulary

**Nodes:** `ch_godot_csm_radius_camera_invariant`, `ch_godot_two_split_shadow_stabilization`, `ch_godot_shadow_dither_taa_filter`, `ch_godot_vr_directional_shadow_tracking_flicker`, `ch_unity_shadow_flicker_camera_relative`, `ch_directional_shadow_distance_split_budget`, `ch_named_rendering_terms_polish_pass`, `ch_reflection_request_wet_street_side_effect`, `ch_planar_reflection_cost_resolution`

Cascade shimmer and vague polish requests both come from unstable or underspecified inputs. Godot PR #126810 (22 Dec 2026) says world-space frustum endpoints make the cascade bounding radius unstable from floating-point precision, so moving or turning the camera shimmers shadows despite texel snapping; computing the radius from view-space endpoints mostly stabilizes it, though snapping still may not keep static shadows identical frame to frame. The same patch estimates a better center might gain about 5% more shadow resolution in the first cascade at the default FOV. Godot PR #82974 changed the 2-split snap unit from (radius + soft_shadow_expand) * 2.0 / texture_size to * 4.0 / texture_size, stabilizing jaggies at the cost of some wasted resolution. Directional shadows default to PSSM 4 splits; an object in all four splits is rendered five times including the scene pass. Blend Splits smooths split transitions but sacrifices detail and performance, and a lower shadow Max Distance looks better and costs less. Dithered soft shadows come from too few filter samples for a large blur; TAA or FSR2 changes the dither each frame, and PR #61834 jitters that pattern when TAA or FSR2 is enabled. A Godot 4.6.2 VR report had directional shadow edges flicker with slight headset movement, stable in the editor and MetaXRSimulator, and unchanged by shadow size 8192, Soft Ultra, Blend Splits or MSAA 4x; the cause is the author's hypothesis. Unity reduces distant shadow flicker with camera-relative culling, which uses the camera instead of the world origin. For agent polish, @mikewty listed volumetric lighting, PBR roughness/metallic/normal with imperfections, planar reflections on water, atmospheric perspective and cinematic depth of field instead of 'push the realism'. A reply said the vague phrase gives nothing to optimize. An AAA prompt that asked for reflections made a dry street look rain-soaked; wetness guidance darkens albedo by roughly 30-50% and lowers puddle roughness to about 0.05-0.15. Planar reflectors cost one extra scene render per mirror, half resolution is enough for floors and water, and a washed-out reflection can mean tone mapping twice. The AAA list adds anti-aliasing and motion blur, which conflicts with pixel-art rules that keep nearest filtering and no blur.

**Meta-thought:** Shadow stability is often a precision problem in how the cascade is fitted, not a lack of resolution: bigger maps and blend splits did not fix the VR tracking report, while a view-space radius targets the camera-motion shimmer. Polish prompts fail the same way when the request does not name the technique or the surface. Named techniques help only when they match the art style and are scoped so a reflection request does not wet the whole street.

### D08.7 web and mobile rendering: Gaussian splat environments

**Nodes:** `ch_gaussian_splat_lite_streaming_budgets`, `ch_gaussian_splat_collision_proxy`, `ch_splat_scene_mesh_lighting_mismatch`, `ch_splat_picking_raycast_edit_mismatch`

Gaussian splat environments can be streamed on the web, but they are not game levels until collision, lighting match and picking are added. Gaussian Splat Lite is Apache-2.0, npm latest 2.0.0, with no runtime dependencies and peer three >=0.188.0. It supports PLY, SPZ, SOG and RAD, with streaming LOD for RAD, SOG and LCC2, WebGPU and WebGL2 fallback. Default splat budget is 1.5 million on mobile and 2.5 million on desktop. RAD scheduler defaults: splatBudgetTolerance 0.1, lodBehindPenalty 5, CPU cache 512 MiB mobile / 2 GiB desktop, GPU cache 256 MiB mobile / 1 GiB desktop. During a fade, visible count can briefly exceed the selection limit; splatBudgetTolerance 0 and fadeDurationMs 0 keep transitions within budget. On WebGL2, update waits for sorting by default; real-time use sets waitForSort false so later frames use the last completed order. NOTICE lists derived SparkJS (MIT), SuperSplat (MIT), zrip (MIT), flate2 (MIT) and zlib-rs (zlib). The promotional post claimed portals and physics on every splat; the README feature list does not document either. PlayCanvas describes a splat as a cloud of blobs with no triangles, colliders, navmesh or lights. splat-transform --collision-mesh voxelizes, seals and carves a collision GLB; defaults include voxel size 0.05, voxel opacity 0.1, external-fill dilation 1.6 and carve capsule height 1.6 radius 0.2. External fill is for rooms and floor fill for outdoors. Carve produces nothing if the seed is inside solid geometry or the capsule does not fit. Inserted PBR meshes look pasted on because splat lighting is baked; a 1-metre probe grid 1 metre above the ground, 16x16 cube faces and Rec.601 luminance can drive per-mesh exposure. Three.js raycasting on a SplatMesh ignores display fades, edits and shader modifiers; GPU picking accounts for edits and modifiers, with pickOpacity default 0.3.

**Meta-thought:** A splat renderer solves display and streaming, not playability. Budget and sort settings decide whether a phone or laptop can show the scene; a voxel collision proxy, a lightness grid and edit-aware picking decide whether a player can walk, see a character that belongs there, and click what is visible. Marketing claims about portals or per-splat physics should be checked against the docs before they become a recommendation.

### Wave 8 Rendering and animation failures (rendering_animation)

**Nodes:** `fm_quest_passthrough_camera_permission_resolution_change`, `fm_xr_camera_fov_latency_black_frame`, `fm_photogrammetry_scan_has_no_real_scale`, `fm_photogrammetry_holes_reflective_thin_or_occluded`, `fm_photogrammetry_blur_low_overlap_or_doming`, `fm_scan_mesh_too_dense_open_or_zero_thickness`, `fm_scan_bake_black_metallic_or_baked_lighting`, `fm_splat_export_is_not_a_mesh`, `fm_foliage_wind_pivot_weights_or_rotated_instances`, `fm_foliage_shadow_ignores_wind_displacement`, `fm_foliage_distant_leaves_vanish_mipmap_alpha`, `fm_tree_lod_or_billboard_pop_and_wind_lod_jump`, `fm_character_built_outside_in_wrong_joint_placement`, `fm_outfit_deformed_by_own_rules_separates_from_body`

Capture and foliage failures mostly come from assumptions the data does not support. Headset camera capture assumes permission is granted and a fixed resolution, but Quest adds resolutions over OS versions (1280x960, then 1280x1280 in v83, 1728x1728 in v209) and Android XR camera field of view can differ from the display. Photo reconstruction recovers shape without size, so scans need a measured reference; shiny, textureless, thin or hidden surfaces break feature matching and leave holes; blur, low overlap and square-on-only views cause alignment failure or invisible doming. Scans arrive with millions of triangles and no material data, so Roblox's 20,000-triangle, watertight, volume rules and the glTF default metallic of 1.0 (black diffuse bakes) matter. Splats have no faces, and popular splat-to-mesh converters are non-commercial. Foliage wind needs masks and pivots anchored at attachment points and world-space direction; shadow passes need the same displacement; mipmaps thin distant alpha-tested leaves; LOD and wind LOD changes pop unless blended.

**Meta-thought:** Checks that catch most of these: static scan of camera permission and resolution selection; compare imported scan size with a real measurement; count boundary edges and loose parts; read alignment reports (aligned cameras above 95 percent, reprojection error below 1.0 px); count triangles against engine budgets; check Metallic before baking and license files of converters; render trees at maximum wind and across LOD boundaries and compare attachment, shadow and silhouette continuity.

### Wave 9 Rendering and animation failures (rendering_animation)

**Nodes:** `fm_sprite_atlas_late_binding_not_supplied`, `fm_transparent_texels_keep_background_color_dark_fringe`, `fm_runtime_instantiated_prefab_loses_baked_lighting`, `fm_unreal_packaged_game_starts_wrong_default_map`

Build-only visual failures come from content that the editor resolves but the player does not load or keep. A Sprite Atlas with Include in Build disabled leaves its sprites blank until code answers atlasRequested, and in some atlas modes only the build is affected. Runtime-instantiated prefabs do not carry scene lightmap assignments, and automatic lightmap-mode stripping can remove the variants they need in the build. A packaged Unreal game starts in the Game Default Map with only cooked levels, so a wrong default map or a level opened only by name gives a black screen. Transparent textures whose hidden texels keep a background colour show dark fringes after filtering.

**Meta-thought:** Build and run the exported player, capture startup and gameplay frames, and scan logs for atlas request warnings and failed map loads; compare runtime-placed objects against the same prefabs placed in the editor.

### Wave 12 Rendering and animation failures (rendering_animation)

**Nodes:** `fm_bevy_skinned_mesh_storage_buffer_corrupt_on_adreno`, `fm_bevy_2d_cameras_different_msaa_share_depth_texture`, `fm_bevy_reparent_under_hidden_parent_keeps_old_visibility`, `fm_bevy_overlay_camera_without_clear_none_wipes_scene`, `fm_phaser_tile_seams_flash_when_camera_scrolls`, `fm_phaser_camera_jitter_following_tweened_target`, `fm_babylon_overlay_leaks_texture_bindings_into_shared_material`, `fm_babylon_node_material_dds_environment_colorspace`

Thin-engine rendering bugs cluster around caches and driver limits: depth textures cached without sample count, material binding caches not invalidated by overlay passes, visibility cached across reparenting, and mobile drivers misreading storage-buffer matrices. Overlay cameras must also skip clearing.

**Meta-thought:** Test mixed camera settings, shared materials with outlines, reparenting under hidden parents, and skinned meshes on Adreno devices.

### Wave 13 Rendering and animation failures (rendering_animation)

**Nodes:** `fm_animation_restarted_every_frame_shows_first_frame`, `fm_babylon_webgpu_thin_instance_buffer_stale_render_bundle`, `fm_babylon_webgpu_firefox_paints_textures_black`, `fm_camera_pitch_yaw_on_one_node_adds_roll`, `fm_screen_shader_applied_per_node_misaligned`, `fm_armory_shader_value_not_marked_parameter`

Harvester rendering reports cluster around restarts and stale GPU state: an animation replayed every frame stays on its first frame, a WebGPU render bundle keeps a destroyed thin-instance buffer, and a screen shader applied per node does not line up.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 13 Rendering and animation failures (rendering_animation)

**Nodes:** `fm_perlin_opposite_corner_offset_uses_one_minus_x`, `fm_noise_bilinear_blend_uses_wrong_corner`, `fm_perlin_threshold_near_midpoint_shows_grid`, `fm_cross_platform_noise_differs_by_random_generator`, `fm_sdl_scale_quality_hint_set_after_texture_creation`, `fm_opengl_texture_incomplete_without_mipmaps`, `fm_texture_pixel_index_swaps_row_and_column`, `fm_threejs_instanced_mesh_missing_above_ubo_limit`, `fm_threejs_instanced_color_set_after_first_render`, `fm_threejs_webgpu_materials_merge_distinct_texture_slots`, `fm_threejs_cloned_sampler_keeps_disposed_texture`, `fm_babylon_display_grid_draws_extra_border`

Procedural and texture artifacts come from lattice math, thresholds near the noise midpoint, incomplete textures, and stale or merged GPU bindings.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 14 Rendering and animation failures (rendering_animation)

**Nodes:** `fm_babylon_lite_shader_material_custom_uniforms_named_shaderuniforms`, `fm_babylon_clustered_lighting_wgsl_pointer_params_fail_firefox`, `fm_babylon_firefox_webgpu_depth_prepass_metal_fails`, `fm_babylon_lite_thin_instance_shader_not_shared_with_regular_mesh`, `fm_babylon_lite_scene_clip_plane_ignored_by_builtin_materials`, `fm_babylon_lite_pbr_self_shadow_missing_lights_uniform`, `fm_babylon_webgpu_raw_cubetexture_inverty_throws`, `fm_babylon_webgpu_water_material_pipeline_srgb_warning_spam`, `fm_phaser_tilemap_offset_when_tileset_tile_size_differs`, `fm_phaser_tall_tiles_align_top_instead_of_bottom`, `fm_phaser_camera_postfx_stays_after_overlay_scene_closes`

Thin-engine rendering failures often come from generated names, browser shader compilers and backend paths: Babylon Lite custom uniforms live under shaderUniforms, Firefox WebGPU rejects pointer parameters or mistranslates a depth pre-pass, and WebGPU cube textures fail when flipped. Phaser tilemaps shift when tile sizes differ, tall tiles align to the top, and camera blur stays after an overlay closes.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 14 Rendering and animation failures (rendering_animation)

**Nodes:** `fm_godot_instance_uniform_set_on_material_has_no_effect`, `fm_godot_2d_node_drawn_behind_later_siblings`, `fm_godot_fullscreen_postprocess_misses_ui_on_higher_canvas_layer`, `fm_godot_animated_texture_does_not_support_atlas_frames`, `fm_monogame_spritebatch_effect_ignores_per_sprite_tint`, `fm_armory_object_constraint_animation_not_exported`, `fm_bevy_shadows_ignore_render_layers`

Draw order, shader parameter storage and animation sources decide what appears: Godot 2D draws in tree order, instance uniforms must be set on the node, post-processing misses UI on higher canvas layers, and deprecated AnimatedTexture ignores atlas frames. MonoGame custom sprite effects drop tints, Armory needs constraint animation baked, and Bevy shadows ignored render layers.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 41 domain synopsis: D08

D08: Visual failures often come from the scene or renderer surrounding an asset rather than the asset itself.

**Domain meta-thought (steward-D08):** Before re-exporting art, verify lighting, object type and renderer initialization against a minimal scene.

### Wave 41: Roblox surface appearance and image placement (syn_D08_4_w41)

*D08.4 Causal Surface Wear, PBR Materials & Texture Memory; synthesized for lead-D08-4 and steward-D08.*

A surface can look wrong even when the asset itself is fine: metal needs environment specular light to show reflections, a Decal tint multiplies the colors already in the image, and a Decal stretches to cover the whole face when the part is resized. Swapping a mesh at runtime also needs the dedicated MeshPart:ApplyMesh() call rather than assigning the mesh property. The fixes check the scene lighting and the kind of surface object before repainting or replacing art.

**Setup conditions:** roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_metalness_map_inert_without_environment_specular`, `ch_roblox_decal_color_tint_cannot_recolor_dark_image`, `ch_roblox_resized_part_stretches_decal_use_texture`, `ch_roblox_meshpart_mesh_change_requires_applymesh`.

**Backlog assignments:** `D08.4-002`, `D08.4-012`.

**Meta-thought:** When an artist sees a wrong-looking surface, compare a known-good asset in the same scene before editing the asset. This separates environment and object-type problems from authoring problems.

**Hypotheses:** Untested: a build-time asset lint that flags tinted dark decals and resized parts with non-square Decals would also catch similar mistakes in other engines.

### Wave 41: Web rendering features that need a separate initialization or matching setup (syn_D08_3_w41)

*D08.3 3D Modeling, Editable Parts, Retopo & LOD; synthesized for lead-D08-3 and steward-D08.*

In three.js r188, several rendering features fail quietly or partially unless a second condition is met. Rectangular area lights need their lookup tables initialized for the renderer in use. Per-material clipping needs the WebGL renderer flag, while WebGPU uses ClippingGroup. BatchedMesh needs matching geometry attributes and positive scales. VR framebuffer scale is captured when the session starts, so a later change does not affect the current session.

**Setup conditions:** threejs (r188).

**Nodes:** `ch_threejs_rectarealight_needs_uniform_init`, `ch_threejs_material_clipping_planes_need_renderer_flag`, `ch_threejs_batchedmesh_mirrored_instances_unsupported`, `ch_threejs_xr_framebuffer_scale_locked_during_session`.

**Backlog assignments:** `D08.3-018`.

**Disagreements and trade-offs:** The correct area-light and clipping setup differs between three.js WebGLRenderer and WebGPURenderer; each fix names the renderer it applies to.

**Meta-thought:** Check both the object setting and the renderer that consumes it, and record which renderer and session phase were used. Renderer differences between WebGL and WebGPU are best found in the pinned source.

**Hypotheses:** Untested: applying the same pre-session configuration checklist to frame timing in character controllers would reduce VR settings that appear to change without taking effect.

### Wave 41 cross-domain links

- `ch_roblox_resized_part_stretches_decal_use_texture` (D08) **pairs_with** `ch_decal_projection_angle_and_layer_bleed` (D10): Different engine causes of stretched decals.
- `ch_roblox_meshpart_mesh_change_requires_applymesh` (D08) **pairs_with** `ch_roblox_editable_mesh_fails_only_in_published_game` (D17): Both change Roblox meshes at runtime and need asset access checks.
- `ch_threejs_material_clipping_planes_need_renderer_flag` (D08) **pairs_with** `fm_threejs_xr_global_clipping_planes_use_parent_camera` (D18): Check VR clipping separately after enabling local clipping.

### Wave 42 domain synopsis: D08

D08: Visual failures often come from the scene or renderer surrounding an asset rather than the asset itself.

**Domain meta-thought (steward-D08):** Before re-exporting art, verify lighting, object type and renderer initialization against a minimal scene.

### Wave 42: Shadow settings that depend on shadow type or update flags (syn_D08_5_w42)

*D08.5 Lighting, Shadows, GI & Reflections; synthesized for lead-D08-5 and steward-D08.*

three.js shadows can be missing or banded even when shadow flags are set. LightShadow.radius has no effect with BasicShadowMap and bands at high values, Sprites never cast shadows, and turning off automatic shadow updates freezes shadows until needsUpdate is set.

**Setup conditions:** threejs (r188).

**Nodes:** `ch_threejs_shadow_radius_banding_or_no_effect`, `ch_threejs_sprite_castshadow_has_no_effect`, `ch_threejs_shadow_autoupdate_false_freezes_shadows`.

**Backlog assignments:** `D08.5-001`.

**Meta-thought:** Check shadow map type, object type and update flags before changing lights or art.

**Hypotheses:** 

### Wave 42: Geometry and texture updates that the renderer does not pick up automatically (syn_D08_3_w42)

*D08.3 3D Modeling, Editable Parts, Retopo & LOD; synthesized for lead-D08-3 and steward-D08.*

Changing visual data does not always change what is rendered or simulated. A three.js texture cannot change dimensions, format or type after first use, InstancedMesh updates need needsUpdate, and a Roblox SpecialMesh changes appearance without changing collision.

**Setup conditions:** roblox (creator docs, January 1, 2027), threejs (r188).

**Nodes:** `ch_threejs_texture_dimensions_locked_after_first_use`, `ch_threejs_instancedmesh_updates_need_needsupdate`, `ch_roblox_specialmesh_keeps_part_collision`.

**Backlog assignments:** `D08.3-001`, `D08.4-001`.

**Meta-thought:** After changing an asset at runtime, check whether the engine needs a new object, an update flag or a different object type.

**Hypotheses:** 

### Wave 42: Tone mapping applied only on screen output (syn_D08_6_w42)

*D08.6 Stylized Shaders, Outlines, Color & Post-Processing; synthesized for lead-D08-6 and steward-D08.*

In three.js WebGLRenderer, tone mapping and output color space are applied only when rendering to the screen or an XR render target, so custom render targets hold untonemapped output.

**Setup conditions:** threejs (r188).

**Nodes:** `ch_threejs_tone_mapping_skipped_on_render_target`.

**Backlog assignments:** `D08.6-001`.

**Meta-thought:** Compare offscreen passes with the final screen image before judging color.

**Hypotheses:** 

### Wave 42 cross-domain links

- `ch_roblox_specialmesh_keeps_part_collision` (D08) **pairs_with** `ch_roblox_bone_animation_does_not_change_collision_shape` (D09): Visual changes do not change the Roblox collision shape.
- `ch_threejs_tone_mapping_skipped_on_render_target` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.

### Wave 43 domain synopsis: D08

D08: Lighting, material and tile settings can be ignored because of material type, renderer backend, version or a missing refresh step.

**Domain meta-thought (steward-D08):** Before changing art, check whether the material, light, backend or layer actually uses the setting, and whether a refresh call is required.

### Wave 43: Lights and shadows that ignore a setting or no longer apply (syn_D08_5_w43)

*D08.5 Lighting, Shadows, GI & Reflections; synthesized for lead-D08-5 and steward-D08.*

Lighting that looks wrong is often a setting the renderer never reads. A three.js MeshMatcapMaterial can cast shadows but never receives them, because the matcap image already holds baked lighting. LightProbe is deprecated in r188 and is no longer evaluated by WebGLRenderer or WebGPURenderer. A DirectionalLight takes its direction from its position and target, so rotating it does nothing. In Babylon.js, enableSoftTransparentShadow only works when transparencyShadow is also true.

**Setup conditions:** babylon (9.40.0), threejs (r188).

**Nodes:** `ch_threejs_matcap_casts_but_does_not_receive_shadows`, `ch_threejs_lightprobe_no_longer_evaluated`, `ch_threejs_directional_light_rotation_has_no_effect`, `ch_babylon_soft_transparent_shadows_need_transparency_shadow`.

**Backlog assignments:** `D08.5-018`.

**Disagreements and trade-offs:** Matcap surfaces intentionally skip received shadows; switching to a lit material changes the stylized look.

**Meta-thought:** When lighting ignores a change, check whether the material, light type or renderer version uses that setting at all before adjusting art.

**Hypotheses:** Consider but test: a scene scan that warns when a DirectionalLight's rotation is changed by gameplay code could catch sun-direction bugs early.

### Wave 43: Material and texture options that need a matching mode or loader option (syn_D08_4_w43)

*D08.4 Causal Surface Wear, PBR Materials & Texture Memory; synthesized for lead-D08-4 and steward-D08.*

Three.js material and texture options can be silently ignored. With WebGLRenderer and the WebGL backend of WebGPURenderer, Texture.flipY and premultiplyAlpha have no effect on ImageBitmap images, so the options belong on ImageBitmapLoader.setOptions; the WebGPU backend does apply them. Custom blend factors need material.blending set to CustomBlending, and SubtractiveBlending and MultiplyBlending need premultipliedAlpha. Sheen stays invisible while sheenColor keeps its default black.

**Setup conditions:** threejs (r188).

**Nodes:** `ch_threejs_imagebitmap_ignores_texture_flipy_and_premultiply`, `ch_threejs_custom_blend_factors_need_customblending`, `ch_threejs_sheen_invisible_with_default_black_sheen_color`.

**Backlog assignments:** `D08.4-013`.

**Meta-thought:** Check the prerequisites of a material option, including which renderer backend is active, before concluding the option is broken.

**Hypotheses:** 

### Wave 43: Tile layers that do not refresh after edits (syn_D08_2_w43)

*D08.2 2D Sprites, Pixel Art & Tilemaps; synthesized for lead-D08-2 and steward-D08.*

A Phaser TilemapGPULayer draws from a GPU data texture and does not update when tiles change. generateLayerDataTexture is called automatically only by setTileset, so runtime tile edits need an explicit call.

**Setup conditions:** phaser (4.3.0).

**Nodes:** `ch_phaser_tilemap_gpu_layer_stale_after_tile_edit`.

**Backlog assignments:** `D08.2-010`.

**Meta-thought:** After editing GPU-backed tile data, regenerate the data the renderer reads and compare pixels.

**Hypotheses:** 

### Wave 43 cross-domain links

- `ch_threejs_lightprobe_no_longer_evaluated` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_threejs_directional_light_rotation_has_no_effect` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_babylon_soft_transparent_shadows_need_transparency_shadow` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_phaser_tilemap_gpu_layer_stale_after_tile_edit` (D08) **pairs_with** `fm_phaser_tilemap_offset_when_tileset_tile_size_differs` (D07): Tilemap rendering depends on regenerated or matching layer data.

### Wave 44 domain synopsis: D08

D08: Art and lighting can ignore a setting when another property controls it, when surface data was fixed earlier, or when an XR layer or depth buffer follows different rules.

**Domain meta-thought (steward-D08):** Check controlling properties, prepare surface data before creation, and verify XR-specific rendering separately.

### Wave 44: Sky, lighting notifications and shadow bias controlled by another setting (syn_D08_5_w44)

*D08.5 Lighting, Shadows, GI & Reflections; synthesized for lead-D08-5 and steward-D08.*

Lighting settings and notifications have exceptions. Roblox Sky.StarCount shows stars only when CelestialBodiesShown is enabled. Roblox Lighting.LightingChanged does not report changes to GlobalShadows or the fog properties, so those need property-specific listeners. In three.js WebGPURenderer, LightShadow.biasNode overrides the numeric shadow bias.

**Setup conditions:** roblox (creator docs, January 1, 2027), threejs (r188).

**Nodes:** `ch_roblox_sky_stars_hidden_when_celestial_bodies_disabled`, `ch_roblox_lighting_changed_misses_shadow_and_fog_changes`, `ch_threejs_shadow_bias_ignored_when_biasnode_defined`.

**Backlog assignments:** `D08.5-019`.

**Meta-thought:** When changing lighting, check both the controlling switch and whether the event being observed covers that particular property.

**Hypotheses:** Consider but test: A static scan for lighting properties whose controlling setting is disabled could catch missing stars or unchanged shadows before a play test. Test: run the scan on a scene with known disabled and enabled settings and compare its warnings.

### Wave 44: Surface data fixed at creation or interrupted by boundaries (syn_D08_4_w44)

*D08.4 Causal Surface Wear, PBR Materials & Texture Memory; synthesized for lead-D08-4 and steward-D08.*

Some surface properties must be prepared before the object is created. Roblox union smoothing stops at material or color boundaries. A Roblox SurfaceAppearance made with CreateSurfaceAppearanceAsync() keeps the maps it was created with, and EditableImages assigned on the server do not reach clients. three.js compressed textures need their mipmaps embedded before upload.

**Setup conditions:** roblox (creator docs, January 1, 2027), threejs (r188).

**Nodes:** `ch_roblox_union_smoothing_stops_at_material_or_color_boundary`, `ch_roblox_created_surface_appearance_maps_fixed_and_editable_images_checkerboard`, `ch_threejs_compressed_texture_mipmaps_must_be_embedded`.

**Backlog assignments:** `D08.4-014`.

**Meta-thought:** Prepare final surface data during asset creation or object construction, then test the result on the client that renders it.

**Hypotheses:** Consider but test: An asset-import validator that checks embedded mipmaps and uniform union materials could catch these surface problems earlier. Test: import assets with and without each defect and record which ones it flags.

### Wave 44: VR layers and depth values that need special handling (syn_D08_7_w44)

*D08.7 Web & Mobile Rendering Constraints for Art; synthesized for lead-D08-7 and steward-D08.*

Babylon.js WebXR cube layers copy only the rotation of their transform node. Custom code that reads raw WebXR depth must multiply by rawValueToMeters to obtain meters.

**Setup conditions:** babylon (9.40.0).

**Nodes:** `ch_babylon_webxr_cube_layer_ignores_translation`, `ch_babylon_webxr_raw_depth_requires_meter_scale`.

**Backlog assignments:** `D08.7-014`.

**Meta-thought:** For VR rendering, separate what the XR runtime supports from what a normal scene object would do.

**Hypotheses:** Consider but test: A browser test using an emulated WebXR runtime could reproduce incorrect cube-layer placement and depth scaling without a headset. Test: compare the emulated results with a real headset for the same two scenes.

### Wave 44 cross-domain links

- `ch_roblox_sky_stars_hidden_when_celestial_bodies_disabled` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_roblox_lighting_changed_misses_shadow_and_fog_changes` (D08) **pairs_with** `ch_roblox_localplayer_arrived_from_teleport_missed_by_late_connection` (D03): Both depend on which engine events a script actually receives.
- `ch_threejs_shadow_bias_ignored_when_biasnode_defined` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_roblox_created_surface_appearance_maps_fixed_and_editable_images_checkerboard` (D08) **pairs_with** `ch_threejs_texturesource_dataready_false_needs_another_update` (D13): Texture content must reach the rendering client at the right time.
- `ch_roblox_created_surface_appearance_maps_fixed_and_editable_images_checkerboard` (D08) **pairs_with** `ch_roblox_contentprovider_requestqueuesize_unreliable_loading_bar` (D13): Texture and asset loading affect what the client displays.
- `ch_roblox_created_surface_appearance_maps_fixed_and_editable_images_checkerboard` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_threejs_compressed_texture_mipmaps_must_be_embedded` (D08) **pairs_with** `ch_babylon_optimizeindices_does_not_remove_unused_vertices` (D13): Memory optimizations can require changes during asset export.
- `ch_threejs_compressed_texture_mipmaps_must_be_embedded` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_babylon_webxr_cube_layer_ignores_translation` (D08) **pairs_with** `fm_aframe_camera_moved_directly_is_overridden_in_vr` (D03): XR systems control transforms differently from ordinary objects.
- `ch_babylon_webxr_cube_layer_ignores_translation` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_babylon_webxr_raw_depth_requires_meter_scale` (D08) **pairs_with** `ch_babylon_ray_intersectsbox_ignores_ray_length` (D03): Both require an explicit distance calculation.
- `ch_babylon_webxr_raw_depth_requires_meter_scale` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.

### Wave 45 domain synopsis: D08

D08: Texture, lighting and material settings can be stale, replaced, or controlled by configuration or another property.

**Domain meta-thought (steward-D08):** Refresh texture data after drawing, protect saved texture keys, and check the setting that actually controls a lighting option.

### Wave 45: Texture reads, mipmaps, saved keys and material variants (syn_D08_4_w45)

*D08.4 Causal Surface Wear, PBR Materials & Texture Memory; synthesized for lead-D08-4 and steward-D08.*

Texture data can be stale, incomplete or replaced. Phaser CanvasTexture.getPixel() reads pixel data that is refreshed by update(). DynamicTexture mipmaps are regenerated only when mipmapRegeneration is enabled. RenderTexture.saveTexture() destroys an existing texture with the same key unless overwrite is false. Roblox can hold duplicate MaterialVariants with the same name and BaseMaterial, and the override name properties are not scriptable.

**Setup conditions:** phaser (4.3.0), roblox (creator docs, January 1, 2027).

**Nodes:** `ch_phaser_canvastexture_getpixel_stale_until_update`, `ch_phaser_dynamictexture_mipmaps_need_mipmapregeneration`, `ch_phaser_rendertexture_savetexture_destroys_existing_key`, `ch_roblox_duplicate_materialvariant_same_name_and_basematerial`.

**Backlog assignments:** `D08.4-015`.

**Meta-thought:** After drawing or saving textures, refresh or protect the data that later reads depend on, and look up material variants through the override methods.

**Hypotheses:** 

### Wave 45: Lighting and atmosphere settings controlled by configuration or another property (syn_D08_5_w45)

*D08.5 Lighting, Shadows, GI & Reflections; synthesized for lead-D08-5 and steward-D08.*

Lighting options depend on where or when they are set. Phaser reads the maximum light count from the renderer configuration. three.js applies scene.environmentRotation only when the scene environment is used and the material has no envMap. Babylon.js directional autoCalcShadowZBounds depends on autoUpdateExtends. Roblox Atmosphere Glare and Decay need Haze.

**Setup conditions:** babylon (9.40.0), phaser (4.3.0), roblox (creator docs, January 1, 2027), threejs (r188).

**Nodes:** `ch_phaser_lights_maxlights_only_from_game_config`, `ch_threejs_scene_environmentrotation_ignored_when_material_has_envmap`, `ch_babylon_directional_autocalcshadowzbounds_needs_autoupdateextends`, `ch_roblox_atmosphere_glare_and_decay_need_haze`.

**Backlog assignments:** `D08.5-020`.

**Meta-thought:** Check the configuration source and the controlling property before tuning a lighting value.

**Hypotheses:** 

### Wave 45 cross-domain links

- `ch_phaser_rendertexture_savetexture_destroys_existing_key` (D08) **pairs_with** `ch_phaser_parallel_scenes_load_same_texture_key` (D02): Both concern Phaser texture keys shared by name.
- `ch_roblox_duplicate_materialvariant_same_name_and_basematerial` (D08) **pairs_with** `fm_roblox_terrain_slot_loses_deleted_materialvariant` (D07): Both concern MaterialVariant references.
- `ch_phaser_lights_maxlights_only_from_game_config` (D08) **pairs_with** `ch_phaser_lights_stay_enabled_after_scene_shutdown` (D17): Both concern Phaser light manager state.
- `ch_threejs_scene_environmentrotation_ignored_when_material_has_envmap` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_babylon_directional_autocalcshadowzbounds_needs_autoupdateextends` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_roblox_atmosphere_glare_and_decay_need_haze` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.

### Wave 46 domain synopsis: D08

D08: Materials, decals, tiles, shadows and VR lighting can ignore authored data or need a second renderer condition, and screen-space effects can disagree between eyes.

**Domain meta-thought (steward-D08):** Enable the flag, texture or renderer mode that makes the art data or foveation apply, and prefer probes and baked lighting in VR when screen-space methods fail.

### Wave 46: Tile alternatives that do not copy base tile properties (syn_D08_2_w46)

*D08.2 2D Sprites, Pixel Art & Tilemaps; synthesized for lead-D08-2 and steward-D08.*

A Godot alternative tile does not inherit properties from its base tile. Collision, occlusion and custom data must be set again on the alternative if they should match.

**Setup conditions:** godot (4.8 docs).

**Nodes:** `ch_godot_alternative_tile_does_not_inherit_base_properties`.

**Backlog assignments:** `D08.2-011`.

**Meta-thought:** After creating alternative tiles, copy the gameplay properties the base tile had.

**Hypotheses:** 

### Wave 46: Materials, decals and terrain details that ignore unset textures or flags (syn_D08_4_w46)

*D08.4 Causal Surface Wear, PBR Materials & Texture Memory; synthesized for lead-D08-4 and steward-D08.*

Art data can be present and still unused. Godot uses vertex colors as albedo only when vertex_color_use_as_albedo is true. A Godot Decal is visible only if texture_albedo or texture_emission is set, including decals that only change normals or ORM. Unity terrain detail meshes and Paint Details textures need Read/Write enabled.

**Setup conditions:** godot (4.8 docs), unity (6000.7 manual).

**Nodes:** `ch_godot_imported_vertex_colors_ignored_without_flag`, `ch_godot_decal_invisible_without_albedo_or_emission_texture`, `ch_unity_terrain_detail_mesh_requires_read_write`.

**Backlog assignments:** `D08.4-016`.

**Meta-thought:** Enable the material flag, required texture, or Read/Write import option that makes the authored art data take effect.

**Hypotheses:** 

### Wave 46: VR foveation, stereo reflections and shadows (syn_D08_5_w46)

*D08.5 Lighting, Shadows, GI & Reflections; synthesized for lead-D08-5 and steward-D08.*

Lighting and foveation settings often need a second condition. Godot OpenXR foveation on Mobile and Forward+ needs Viewport.vrs_mode set to VRS_XR and is disabled by glow, bloom or depth of field. Unity ignores the runtime foveated rendering level unless the project setting is enabled, and does not support it on the Built-In Render Pipeline. Unreal screen space reflections can fail to match the reflected world in VR, and screen space global illumination can differ between eyes. Godot directional shadows missing on large unsubdivided meshes can be fixed with Pancake Size, but a high value can cause artifacts.

**Setup conditions:** godot (4.8 docs), unity (6000.7 manual), unreal (5.9 docs).

**Nodes:** `ch_godot_openxr_foveation_needs_vrs_xr_and_no_glow`, `ch_unity_foveated_rendering_setting_alone_has_no_effect`, `ch_unreal_vr_screen_space_reflections_misaligned`, `ch_unreal_vr_screen_space_gi_differs_between_eyes`, `ch_godot_directional_shadow_missing_on_large_unsubdivided_mesh`.

**Backlog assignments:** `D08.5-021`.

**Meta-thought:** Enable the renderer mode, project setting and pipeline that the feature requires, and prefer reflection probes and baked lighting in VR when screen-space methods disagree between eyes.

**Hypotheses:** 

### Wave 46: VR meshes with faces removed from unseen sides (syn_D08_3_w46)

*D08.3 3D Modeling, Editable Parts, Retopo & LOD; synthesized for lead-D08-3 and steward-D08.*

Faces removed because a desktop camera cannot see them can become visible in VR, where players look around more freely.

**Setup conditions:** unreal (5.9 docs).

**Nodes:** `ch_unreal_vr_missing_polygon_faces_become_visible`.

**Backlog assignments:** `D08.3-019`.

**Meta-thought:** Keep closed geometry on VR props that players can inspect from behind or inside.

**Hypotheses:** 

### Wave 46 cross-domain links

- `ch_godot_alternative_tile_does_not_inherit_base_properties` (D08) **pairs_with** `ch_godot_gridmap_meshlibrary_ignores_materials_set_on_node` (D07): Both are Godot tile or grid assets that do not pick up properties from the place the author expects.
- `ch_unity_terrain_detail_mesh_requires_read_write` (D08) **pairs_with** `ch_unity_terrain_created_only_at_runtime_missing_from_build` (D07): Both are Unity Terrain setup requirements.
- `ch_godot_openxr_foveation_needs_vrs_xr_and_no_glow` (D08) **pairs_with** `fm_ffr_bypassed` (D18): Both are cases where foveation is configured but does not apply.
- `ch_godot_openxr_foveation_needs_vrs_xr_and_no_glow` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_unity_foveated_rendering_setting_alone_has_no_effect` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_unreal_vr_screen_space_reflections_misaligned` (D08) **pairs_with** `fm_godot_xr_ssr_same_image_both_eyes` (D14): Both concern screen-space reflections behaving badly in VR.
- `ch_unreal_vr_screen_space_reflections_misaligned` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_unreal_vr_screen_space_gi_differs_between_eyes` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_unreal_vr_missing_polygon_faces_become_visible` (D08) **pairs_with** `ch_godot_xr_room_scale_characterbody_parent_checks_wrong_location` (D07): Both are VR world issues that appear because players can move and look more freely.
- `ch_unreal_vr_missing_polygon_faces_become_visible` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.

### Wave 47 domain synopsis: D08

D08: Web renderer groups and post-processing pipelines can ignore lights, keep stale clipping, remove the wrong camera, leak effects, or use the wrong normal space, and Godot lighting and XR overlays depend on the renderer, bake mode and headset view.

**Domain meta-thought (steward-D08):** Check the renderer and version, keep lights outside bundle groups, mark stale pipeline state dirty, and keep XR fullscreen effects per-pixel and centered.

### Wave 47: Web renderer groups, clipping and post-processing pipelines (syn_D08_6_w47)

*D08.6 Stylized Shaders, Outlines, Color & Post-Processing; synthesized for lead-D08-6 and steward-D08.*

Web rendering features stored in the scene graph or in a post-processing pipeline can keep stale state or drop the wrong object. three.js BundleGroup does not support lights inside the group. Nested ClippingGroup planes can stay stale on r188; the fix is newer than r188. On Babylon.js 9.40.0, removeCamera with a camera that is not in the pipeline removes the last camera, and disposing a default or TAA pipeline with no camera leaves post-processes behind. Switching the active camera does not mark the prepass dirty, so TAA reprojection can throw. SSR attenuateBackfaceReflection can remove front-face reflections when normals are stored in world space.

**Setup conditions:** babylon (9.40.0 and master 5ea8ffc), threejs (r188 and dev 631b2cb).

**Nodes:** `ch_threejs_bundlegroup_lights_are_not_supported`, `ch_threejs_nested_clippinggroup_keeps_stale_planes_r188`, `ch_babylon_pipeline_removecamera_unknown_camera_removes_last`, `ch_babylon_pipeline_dispose_without_camera_leaves_postprocesses`, `ch_babylon_switching_active_camera_leaves_prepass_disabled`, `ch_babylon_ssr_attenuate_backface_removes_front_reflections_with_world_normals`.

**Backlog assignments:** `D08.6-013`.

**Meta-thought:** Check whether the renderer or pipeline version still has the stale-state bug, and update or work around the specific camera, light or normal-space condition.

**Hypotheses:** 

### Wave 47: Godot lighting and XR fullscreen effects limited by renderer or view (syn_D08_5_w47)

*D08.5 Lighting, Shadows, GI & Reflections; synthesized for lead-D08-5 and steward-D08.*

Godot lighting and XR overlays depend on the renderer, the bake mode and the headset view. Volumetric fog, SDFGI and VoxelGI are Forward+ only. A mesh in Dynamic bake mode does not contribute indirect light to SDFGI. The web editor cannot bake lightmaps, though the web can render lightmaps baked elsewhere. An XR fullscreen effect that reads the screen texture disables XR rendering optimizations, and an effect meant to be centered can appear off-center unless the projection matrix offset is applied.

**Setup conditions:** godot (4.8 docs).

**Nodes:** `ch_godot_volumetric_fog_and_sdfgi_only_in_forward_plus`, `ch_godot_sdfgi_dynamic_bake_mode_does_not_contribute_indirect_light`, `ch_godot_lightmap_baking_not_supported_in_web_editor`, `ch_godot_xr_fullscreen_effect_reading_screen_texture_disables_optimizations`, `ch_godot_xr_fullscreen_effect_off_center_without_projection_matrix`.

**Backlog assignments:** `D08.5-022`.

**Meta-thought:** Choose lighting features that the target renderer supports, and keep XR fullscreen effects per-pixel and centered for the asymmetric headset view.

**Hypotheses:** 

### Wave 47 cross-domain links

- `ch_godot_lightmap_baking_not_supported_in_web_editor` (D08) **pairs_with** `ch_godot_web_no_webgpu_or_csharp` (D04): Both are Godot web platform limits.
- `ch_godot_xr_fullscreen_effect_reading_screen_texture_disables_optimizations` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_godot_xr_fullscreen_effect_off_center_without_projection_matrix` (D08) **pairs_with** `fm_godot_xr_comfort_vignette_reverse_z` (D18): Both are Godot XR vignette shader placement problems.
- `ch_godot_xr_fullscreen_effect_off_center_without_projection_matrix` (D08) **pairs_with** `ch_vr_comfort_vignette_tuning` (D18): Both concern how a VR vignette appears to the player.
- `ch_godot_xr_fullscreen_effect_off_center_without_projection_matrix` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.

### Wave 48 domain synopsis: D08

D08: Atlas packing options, tile ratios, lighting feature combinations, mesh UV channels, Blender glTF export rules and one-sided OpenXR layers can shift, drop or break rendered art.

**Domain meta-thought (steward-D08):** Reproduce rendering problems with the exact packing, feature and export settings, and inspect exported files and engine versions.

### Wave 48: libGDX atlas and tile rendering that depends on packing and tile ratio (syn_D08_2_w48)

*D08.2 2D Sprites, Pixel Art & Tilemaps; synthesized for lead-D08-2 and steward-D08.*

libGDX 2D rendering can shift, fringe or drop art because of atlas packing options or tile proportions. Whitespace stripping made sprite width and height report the original size, which offset particles and sprites. duplicatePadding with padding 1 duplicates nothing, leaving edge fringes, and current TexturePacker warns about it. NinePatches from a flipped atlas used the wrong region. Isometric culling assumed 2:1 tiles and skipped visible tiles for other ratios.

**Setup conditions:** libgdx (1.14.3 source 57ff8e8).

**Nodes:** `ch_libgdx_stripwhitespace_atlas_offsets_particles_and_sprites`, `ch_libgdx_texturepacker_duplicate_padding_inert_when_padding_is_one`, `ch_libgdx_flipped_texture_atlas_breaks_ninepatch`, `ch_libgdx_isometric_tile_culling_assumes_2_to_1_tiles`.

**Backlog assignments:** `D08.2-012`.

**Meta-thought:** Render the same art with each packing option and tile size, and compare positions, edges and visible tiles.

**Hypotheses:** None recorded for this synopsis.

### Wave 48: Bevy lighting, fog and fallback textures that break under specific render paths (syn_D08_5_w48)

*D08.5 Lighting, Shadows, GI & Reflections; synthesized for lead-D08-5 and steward-D08.*

Bevy rendering bugs often appear only with a particular feature combination. A missing irradiance volume image used a cubemap fallback where a 3D texture was expected, which failed validation. TAA produced black pixels at very bright edges through a division by zero. Zero-length vertex tangents produced NaN world tangents. Fog volumes were composited in spawn order. Forward decal depth fade did not scale premultiplied colors. Clearcoat normals and anisotropy were skipped when normals came from the normal prepass.

**Setup conditions:** bevy (main 2ff3ec1 (0.20.0-dev)).

**Nodes:** `ch_bevy_irradiance_volume_missing_image_uses_cubemap_fallback_and_quits`, `ch_bevy_taa_black_pixels_on_bright_light_edges`, `ch_bevy_zero_length_vertex_tangent_makes_nan_world_tangent`, `ch_bevy_volumetric_fog_volumes_composited_in_ecs_order`, `ch_bevy_forward_decal_depth_fade_wrong_for_premultiplied_modes`, `ch_bevy_clearcoat_normal_zero_when_loading_prepass_normals`.

**Backlog assignments:** `D08.5-023`.

**Meta-thought:** Reproduce lighting problems with the exact feature combination, such as prepass, MSAA, TAA or alpha mode, and check the Bevy version for the fix.

**Hypotheses:** None recorded for this synopsis.

### Wave 48: Mesh data and material inputs that export or compile incorrectly (syn_D08_4_w48)

*D08.4 Causal Surface Wear, PBR Materials & Texture Memory; synthesized for lead-D08-4 and steward-D08.*

Mesh attributes and material inputs can be misread by the renderer or exporter. A Bevy mesh with UV_1 but no UV_0 failed to compile StandardMaterial shaders. Visibility range crossfades punched holes when a depth-only prepass wrote depth without the dither. Blender exported a height map through a Bump node as a normal texture.

**Setup conditions:** bevy (main 2ff3ec1 (0.20.0-dev)), blender (glTF-Blender-IO 5.4.25 source 18ed65a).

**Nodes:** `ch_bevy_standard_material_fails_with_uv1_but_no_uv0`, `ch_bevy_visibility_range_crossfade_holes_with_depth_only_prepass`, `ch_blender_gltf_bump_height_map_exported_as_normal_texture`.

**Backlog assignments:** `D08.4-017`.

**Meta-thought:** Check which UV channels and material nodes a mesh or material really uses, and inspect exported glTF materials.

**Hypotheses:** None recorded for this synopsis.

### Wave 48: Blender glTF export of rigs, collections and bone visibility (syn_D08_3_w48)

*D08.3 3D Modeling, Editable Parts, Retopo & LOD; synthesized for lead-D08-3 and steward-D08.*

Blender glTF export can fail or drop content because of hierarchy and visibility rules. A skinned mesh with an ancestor bone-parented to its armature caused export recursion. The collection exporter filtered objects inside collection instances again. Bone visibility with solo and hidden bone collections was computed incorrectly.

**Setup conditions:** blender (glTF-Blender-IO 5.4.25 source 18ed65a).

**Nodes:** `ch_blender_gltf_export_recursion_when_ancestor_bone_parented_to_skin_armature`, `ch_blender_gltf_collection_exporter_drops_collection_instances`, `ch_blender_gltf_bone_visibility_wrong_with_solo_and_hidden_bone_collections`.

**Backlog assignments:** `D08.3-020`.

**Meta-thought:** Export and inspect rigs, collection instances and bone collections after changing the exporter version.

**Hypotheses:** None recorded for this synopsis.

### Wave 48: OpenXR quad layers visible only from the front (syn_D08_6_w48)

*D08.6 Stylized Shaders, Outlines, Color & Post-Processing; synthesized for lead-D08-6 and steward-D08.*

An OpenXR quad composition layer shows only its front face; the runtime must not draw the back face. A UI panel on a quad layer disappears when viewed from behind.

**Setup conditions:** agnostic (OpenXR spec 1.1.67).

**Nodes:** `ch_openxr_quad_layer_back_face_is_not_visible`.

**Backlog assignments:** `D08.6-014`.

**Meta-thought:** Orient one-sided layers toward the player, and test panels from both sides.

**Hypotheses:** None recorded for this synopsis.

### Wave 48 cross-domain links

- `ch_blender_gltf_collection_exporter_drops_collection_instances` (D08) **pairs_with** `fm_blender_gltf_collection_export_drops_weights_when_armature_elsewhere` (D09): Both are Blender glTF collection export cases that drop scene content.
- `ch_openxr_quad_layer_back_face_is_not_visible` (D08) **pairs_with** `ch_vr_unreal_openxr_stereo_layer_instanced_stereo` (D09): Both concern OpenXR composition layers and how they are shown.
- `ch_openxr_quad_layer_back_face_is_not_visible` (D08) **pairs_with** `ch_openxr_should_render_false_still_needs_frame_loop` (D13): Both are OpenXR frame and layer rules from the OpenXR specification.
- `ch_openxr_quad_layer_back_face_is_not_visible` (D08) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.

### Wave 51 domain synopsis: D08

**Roblox media and material setup (syn_D08_roblox_w51):** Roblox videos, meshes, and materials require the matching parent, workflow, and texture setup. Test prepared assets on every supported object type.

**Nodes:** `ch_roblox51_video_transparency_parent_and_concurrency`, `ch_roblox51_metallic_material_specular_workflow`, `ch_roblox51_emissive_mask_unsupported_avatar_parts`, `ch_roblox51_multiple_materials_on_one_mesh`

**VR rendering depends on layer and tracking configuration (syn_D08_vr_w51):** VR visual errors often come from composition-layer flags, color settings, or unsuitable tracking data. Test each setting on the intended headset output.

**Nodes:** `ch_openxr_virtual_hand_anchor_offset_between_controllers`, `ch_openxr_social_eye_tracking_used_for_aiming`, `ch_openxr_inverted_alpha_layer_transparency`, `ch_openxr_color_fade_alpha_untouched`, `ch_openxr_headset_color_gamut_mismatch`, `ch_openxr_equirect_panorama_invisible_or_rejected`, `ch_webxr51_xr_framebuffer_previous_content_cleared`

**Browser graphics capabilities and texture lifetimes (syn_D08_web_w51):** WebGL features and WebGPU canvas textures have separate capability and lifetime rules. Check each capability and recreate or obtain textures when required.

**Nodes:** `ch_web51_float_texture_linear_filter_incomplete`, `ch_web51_float_render_target_blending_invalid`, `ch_web51_webgpu_canvas_alpha_and_srgb_format`, `ch_web51_webgpu_destroyed_canvas_texture_reused`

**Wave 51 cross-domain links:**

- `ch_openxr_virtual_hand_anchor_offset_between_controllers` (D08) **pairs_with** `ch_openxr_hand_and_controller_simultaneous_tracking_paused` (D11): The visual hand must follow the device currently assigned to each hand.

### Wave 52 domain synopsis: D08

**Blender glTF export depends on attributes, paths and option combinations (syn_D08_blender_w52):** Point clouds, float attributes, leaf bones, light temperature and texture conversion fail under specific export options. Use a fixed exporter and reimport to compare.

**Nodes:** `ch_blender52_image_path_with_relative_segments_skips_texture`, `ch_blender52_float_attribute_mangles_loose_geometry`, `ch_blender52_point_cloud_rotated_and_missing_color`, `ch_blender52_prepare_unused_textures_uv_node_multiple_materials`, `ch_blender52_leaf_bones_fail_on_disconnected_non_deform_bones`, `ch_blender52_kelvin_light_color_unitless_lighting_fails`, `ch_blender52_webp_conversion_large_texture_crash`

**Invalid BBText colors should not crash a GDevelop scene (syn_D08_gdevelop_w52):** An invalid BBCode color crashed the scene. Update, and still correct the color so the text looks right.

**Nodes:** `ch_gdevelop52_invalid_bbtext_color_crashes_scene`

**MonoGame asset and draw setup can change orientation, text or render targets (syn_D08_monogame_w52):** FBX orientation, SpriteFont spaces, cube render targets and instancing depend on importer settings and backend fixes. Rebuild content and compare with a known-good image.

**Nodes:** `ch_monogame52_fbx_models_import_sideways`, `ch_monogame52_windowsdx_rendertargetcube_msaa_depth_fails`, `ch_monogame52_spritefont_space_missing_without_kerning`, `ch_monogame52_desktopvk_instancing_garbled`, `ch_monogame52_vulkan_missing_layout_transition_warning`

**OpenXR masks and depth maps must use the runtime's coordinate and depth ranges (syn_D08_vr_w52):** Visibility mask vertices are one meter in front of the view, and environment depth near and far planes are in meters. Transform or interpret them as the specification says.

**Nodes:** `ch_openxr52_visibility_mask_vertices_need_projection`, `ch_openxr52_environment_depth_near_far_and_hand_removal`, `ch_openxr52_content_outside_recommended_depth_range`

**WebGL extensions add draw and texture rules beyond the extension name (syn_D08_webgl2_w52):** Shader directives, per-buffer blend limits, typed arrays and color masks have extra requirements. Check the extension text and keep a fallback.

**Nodes:** `ch_webgl252_multi_draw_shader_directive_name`, `ch_webgl252_indexed_draw_buffer_blend_conflict`, `ch_webgl252_norm16_texture_upload_type`, `ch_webgl252_polygon_offset_clamp_limits_depth_offset`, `ch_webgl252_shared_exponent_color_mask_must_match`, `ch_webgl252_base_vertex_base_instance_shader_builtins_absent`

**Wave 52 cross-domain links:**

- `ch_blender52_image_path_with_relative_segments_skips_texture` (D08) **pairs_with** `ch_blender52_deleted_image_file_fails_export` (D17): Both fail when the exporter cannot use an image file it expected to find.

### Wave 54 domain synopsis: D08

**Stereo and WebGPU rendering fixes span Godot 4.8-stable and post-9.40.0 Babylon.js master (syn_D08_stereo_webgpu_w54):** Godot 4.8-stable fixes Forward+ stereo uniform-set texture checks (#120876); Babylon.js master (after 9.40.0) fixes per-eye stereo atmosphere (#19262), Adreno 5xx WebGPU vEyePosition UBO corruption (#19376), and TrailMesh doNotSyncBoundingInfo (#19573).

**Nodes:** `ch_godot54_stereo_rendering_wrong_texture_uniform_check`, `ch_babylon54_stereo_xr_atmosphere_uses_wrong_eye_view`, `ch_babylon54_webgpu_adreno_5xx_veyeposition_ubo_corrupt`, `ch_babylon54_trailmesh_ignores_donotsyncboundinginfo`

**PlayCanvas fixes first-frame post-effects in v2.25.0 and partial-viewport wide lines on main (syn_D08_playcanvas_w54):** CameraFrameEffectScript first-frame application (#10323) is in v2.25.0; WideLineRenderer partial-viewport width scaling (#10406) is merged on main after v2.25.0.

**Nodes:** `ch_playcanvas54_wide_line_width_wrong_in_partial_viewport`, `ch_playcanvas54_camera_frame_effect_skips_first_frame`

**Phaser v4.3.0 fixes multi-word font parsing, unsigned GetColor32 alpha, and WebGL polygon stroke dedup (syn_D08_phaser_art_w54):** TextStyle.setFont (#7439), unsigned GetColor32 (#7346), and StrokePathWebGL vertex deduplication (#7362) are all shipped in Phaser v4.3.0.

**Nodes:** `ch_phaser54_textstyle_setfont_drops_multiword_font_family`, `ch_phaser54_getcolor32_negative_int_breaks_alpha_check`, `ch_phaser54_polygon_stroke_dedup_mismatched_coord_space`

**PixiJS v8.24.0 eliminates per-pass filter listener churn and WebGPU pipeline key boxing (syn_D08_pixijs_art_w54):** Filter/blur bind-group listener churn (#12328) and two-key Smi WebGPU pipeline lookups (#12570) both ship in PixiJS v8.24.0.

**Nodes:** `ch_pixijs54_filter_blur_bindgroup_listener_churn_per_pass`, `ch_pixijs54_webgpu_pipeline_key_boxes_number_per_draw`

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
- `ch_asset_license_drift_keep_downloaded_license` (D08) **pairs_with** `ch_asset_license_cc_gpl_traps` (D15): License traps also include share-alike and DRM terms.
- `ch_code_authored_realistic_human_reuse_cost` (D08) **pairs_with** `ch_ai_3d_compute_budget_diminishing_returns` (D17): Spend and time curve for code-authored 3D refinement (D17, staged by Wave 5 stream 7; stream 3 left it there instead of duplicating).
- `ch_foliage_density_lod_distance_modulation` (D07) **pairs_with** `ch_mesh_lod_simplification_seams` (D08): LOD switching artifacts on meshes.
- `ch_gaussian_splat_lite_streaming_budgets` (D08) **pairs_with** `res_playcanvas_supersplat` (D16): SuperSplat edits and publishes splat scenes.
- `ch_godot_pixel_camera_float_jitter` (D08) **pairs_with** `ch_pixel_perfect_subpixel_motion` (D03): Movement remainders and camera snapping interact.
- `ch_lowpoly_palette_texture_import_compression` (D08) **pairs_with** `ch_godot_texture_import_pixel_art` (D04): Same lossless-import rule for pixel art.
- `ch_roblox_toolbox_model_script_vetting` (D08) **pairs_with** `ch_roblox_backdoor_hidden_persistence` (D15): Backdoors can persist in UI objects or return from plugins after suspicious scripts are deleted (D15, staged by Wave 5 stream 6; linked at merge as stream 3 asked).
- `ch_roblox_toolbox_model_script_vetting` (D08) **pairs_with** `ch_roblox_backdoor_scanner_false_positives` (D15): Scanners list candidates only; read each flagged script (D15, staged by Wave 5 stream 6; linked at merge as stream 3 asked).
- `ch_roblox_toolbox_sandbox_capabilities` (D08) **pairs_with** `ch_roblox_free_model_remote_require_backdoor` (D15): Sandbox capability limits restrict the remote require and asset loading that free-model backdoors use (D15).
- `fm_camera_clip_planes_exclude_scene_scale` (D06) **pairs_with** `ch_reversed_z_depth_precision` (D08): Large far/near ratios reduce depth precision.
- `fm_canvas_recreated_on_route_change_context_lost` (D08) **pairs_with** `ch_threejs_dispose_gpu_memory` (D05): Disposal is correct when a renderer is intentionally torn down.
- `fm_godot_portrait_landscape_stretch_scale_mismatch` (D11) **pairs_with** `ch_pixel_art_non_integer_window_scale` (D08): Stretch scaling.
- `fm_godot_web_instance_uniforms_shaders_stop` (D08) **pairs_with** `ch_godot_orphan_node_leak` (D14): The same thread first found an orphan leak that was not the shader cause.
- `fm_import_unit_or_up_axis_mismatch` (D04) **same_root_cause** `ch_asset_pack_scale_reference_check` (D08): Reference-size check for mixed asset packs.
- `fm_pointer_hit_area_offset_by_coordinate_space` (D11) **pairs_with** `ch_pixel_art_non_integer_window_scale` (D08): Displayed size differs from internal size.
- `fm_retopo_joint_loops_missing_or_poles_in_deformation_zones` (D08) **pairs_with** `ch_autoweight_bone_heat_fails_on_mesh` (D09): Clean topology also helps automatic weights.
- `fm_retopo_joint_loops_missing_or_poles_in_deformation_zones` (D08) **pairs_with** `ch_candy_wrapper_twist_export` (D09): Twist deformation needs loops and weights spread along the limb.
- `fm_template_sculpt_changes_vertex_count_breaks_skinning` (D09) **pairs_with** `fm_retopo_joint_loops_missing_or_poles_in_deformation_zones` (D08): Edge flow at deformation zones matters for both new and modified characters.
- `fm_third_party_asset_license_notice_lost` (D01) **pairs_with** `ch_asset_license_drift_keep_downloaded_license` (D08): Keeping downloaded license files.
- `fm_unreal_lod_popping_silhouette_snap` (D08) **pairs_with** `ch_skeletal_lod_animation_budget` (D09): LOD transitions for animated characters.
- `fm_web_black_screen_delivery_or_hidden_canvas` (D08) **pairs_with** `ch_godot_web_export_threads` (D04): Missing cross-origin isolation headers can leave a Godot web export blank or hanging.
- `fm_web_build_compression_or_mime_headers` (D04) **same_root_cause** `fm_web_black_screen_delivery_or_hidden_canvas` (D08): Host delivery headers decide whether a web build can start.
- `fm_web_export_renderer_not_supported_black_screen` (D08) **pairs_with** `ch_godot_gpu_particles_compatibility_limits` (D10): Compatibility renderer feature limits on web.
- `fm_foliage_alpha_overdraw_disables_early_z` (D13) **pairs_with** `fm_foliage_distant_leaves_vanish_mipmap_alpha` (D08): Alpha handling also affects distant leaves.
- `fm_foliage_distant_leaves_vanish_mipmap_alpha` (D08) **pairs_with** `fm_foliage_alpha_overdraw_disables_early_z` (D13): Same masked-material path.
- `fm_photogrammetry_scan_has_no_real_scale` (D08) **pairs_with** `fm_import_unit_or_up_axis_mismatch` (D04): Unit and up-axis conversion at import is a separate cause of wrong size.
- `fm_project_or_pack_scripts_execute_on_open` (D15) **pairs_with** `ch_roblox_toolbox_model_script_vetting` (D08): Third-party content can run hidden code when opened or inserted.
- `fm_scan_mesh_too_dense_open_or_zero_thickness` (D08) **pairs_with** `ch_godot_decorative_mesh_collision_proxy` (D07): Use a simplified collision mesh instead of the scan surface.
- `fm_scan_mesh_too_dense_open_or_zero_thickness` (D08) **pairs_with** `ch_roblox_mesh_collision_invisible_wall` (D07): Roblox mesh collision fidelity decides how scan shapes collide.
- `fm_tree_lod_or_billboard_pop_and_wind_lod_jump` (D08) **pairs_with** `ch_foliage_density_lod_distance_modulation` (D07): Density-based LOD distances for forests.
- `fm_sprite_atlas_late_binding_not_supplied` (D08) **pairs_with** `fm_remote_content_built_but_not_uploaded_to_host` (D16): A late-bound Sprite Atlas that ships as remote content stays blank unless both the upload and the atlasRequested handler work.
- `fm_texture_read_write_keeps_cpu_copy` (D08) **pairs_with** `fm_unity_allocator_retains_peak_memory` (D13): Readable textures keep an extra CPU copy that raises the memory peak.
- `fm_upgrade_runtime_textures_ignore_mipmap_limits` (D04) **pairs_with** `fm_texture_streaming_budget_counts_non_streaming_textures` (D08): Runtime textures that ignore mipmap limits take extra memory from the same texture budget.
- `fm_babylon_webgpu_init_resolves_before_internal_clear_ready` (D08) **same_root_cause** `ch_webkit_webgpu_async_pipeline_stalls_rendering` (D13): Both involve WebGPU pipeline preparation that finishes later than the code that uses it expects.
- `fm_godot_alpha_material_joins_transparent_pass_sorted_by_aabb` (D08) **same_root_cause** `fm_transparent_particles_write_depth_and_occlude` (D10): Both are transparent-pass ordering problems where a transparent surface hides something that should be visible.
- `fm_phaser_tile_seams_flash_when_camera_scrolls` (D07) **same_root_cause** `ch_texture_atlas_mip_bleeding` (D08): Both show seams at tile or atlas edges from sampling across boundaries.
- `fm_tile_linear_filter_bleeds_diagonal_seams` (D07) **same_root_cause** `ch_texture_atlas_mip_bleeding` (D08): Both bleed neighbouring texels across tile or atlas boundaries.
- `fm_vr_billboard_foliage_turns_with_headset` (D18) **same_root_cause** `fm_tree_lod_or_billboard_pop_and_wind_lod_jump` (D08): Both are billboard foliage artifacts; in VR the trigger is head motion rather than LOD switching.
- `ch_marketplace_asset_without_license_text_needs_author_confirmation` (D15) **pairs_with** `ch_asset_license_drift_keep_downloaded_license` (D08): Both rely on keeping each asset's license record.
- `fm_babylon_lite_shader_material_custom_uniforms_named_shaderuniforms` (D08) **pairs_with** `ch_babylon_dual_shader_bundle` (D04): Both concern how Babylon.js and Babylon Lite package and generate shader code.
- `fm_bevy_gltf_scene_loads_very_slowly_after_relations_change` (D04) **pairs_with** `fm_bevy_shadows_ignore_render_layers` (D08): Both are Bevy engine bugs fixed upstream.
- `fm_godot_animated_texture_does_not_support_atlas_frames` (D09) **pairs_with** `fm_sprite_atlas_late_binding_not_supplied` (D08): Both concern atlas textures.
- `fm_phaser_camera_postfx_stays_after_overlay_scene_closes` (D08) **pairs_with** `fm_wake_or_resume_data_never_reaches_init` (D05): Both concern state when a paused Phaser scene resumes.
- `fm_pixel_perfect_collision_origin_center_vs_top_left` (D06) **pairs_with** `ch_godot_snap_vertices_rotated_pixel_art` (D08): Both concern rotated sprite coordinates.
- `fm_saved_tilemap_loads_transposed_from_index_order` (D07) **pairs_with** `fm_texture_pixel_index_swaps_row_and_column` (D08): Both swap rows and columns through an index formula.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_reuse_asset`, `qr_visual_polish` (Triggers A, B, D).
- **Detailed References:** [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md)
- **Challenge Nodes:** `ch_godot_texture_import_pixel_art`, `ch_shadow_acne_peter_panning`, `ch_reversed_z_depth_precision`, `ch_inverted_hull_outline_breaks`, `ch_gradient_banding_dither`, `ch_cel_band_aliasing`, `ch_mobile_texture_block_size_by_class`, `ch_web_ktx2_basis_codec_choice`, `ch_texture_atlas_mip_bleeding`, `ch_lightmap_uv_seams_bleeding`, `ch_baked_light_leaks_thin_walls`, `ch_mobile_mediump_precision`, `ch_normal_map_tangent_seams`, `ch_mesh_lod_simplification_seams`, `ch_mobile_per_mesh_light_limits` (look up with `scripts/qr.py --id` or `--neighbors`).

### Wave 15 challenge nodes (9)

Merged from the Wave 15 research streams (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Babylon.js PBR materials created after an Atmosphere was constructed render invisible, with "irradianceSampler: undeclared identifier"** (`fm_babylon_atmosphere_plugin_leaks_onto_later_pbr_materials`; engine babylon; platforms web; code type js_ts; game types any)
  - Symptom: After I created an Atmosphere once, new PBR materials fail to compile and render invisible, even though the atmosphere is disabled.
  - Fix: Know that constructing an Atmosphere registers a global material-plugin factory, so every PBRMaterial created afterwards gets an AtmospherePBRMaterialPlugin. The plugin injects code that samples irradianceSampler, which core PBR declares only when USEIRRADIANCEMAP is set, so with a regular cube environmentTexture the shader fails with "irradianceSampler: undeclared identifier". Until the engine fix ships, call atmosphere.dispose() before swapping assets, because dispose unregisters the factory for future materials; materials already bound keep their plugin instance. The upstream fix gates the plugin's USE_CUSTOM_REFLECTION in prepareDefines on the parent material's USEIRRADIANCEMAP, so an attached plugin becomes a no-op on cube-environment materials. Note that setEnabled(false) only flips an internal flag: it neither unregisters the factory nor detaches plugins.
  - Root cause: A globally registered material-plugin factory keeps attaching plugins after the feature that registered it is disabled, and the plugin decides its shader defines once at construction instead of per material, so later materials compile code that references symbols their environment never declares.
  - Self-check (runtime): Create an Atmosphere, disable it, switch scene.environmentTexture to a cube map, then create a new PBRMaterial and inspect its plugin manager and the console. Pass when: No new material reports a shader compile error, and materials on a cube environment render normally.
  - Sources: https://forum.babylonjs.com/t/bug-atmospherepbrmaterialplugin-auto-attaches-to-pbrmaterials-created-after-new-atmosphere-and-breaks-their-shader-compile-when-env-is-a-cube/63276
- **A Babylon.js ReflectionProbe used as the reflection texture of meshes inside its own render list fails on WebGPU** (`ch_babylon_reflection_probe_includes_reflective_meshes_feedback`; engine babylon; platforms web, vr; code type js_ts; game types any)
  - Symptom: My room uses one reflection probe as the reflection texture of its walls and furniture, which works in WebGL2 but errors in WebGPU.
  - Fix: A probe cannot render meshes that sample the probe's own cube texture, because that means reading a texture while it is being written; this is a backend and driver limitation, not only a WebGPU one. Bake the probe with those meshes excluded, or give the reflective meshes a temporary environment map with similar lighting while the probe renders, then assign the result. Do not use the raw probe cube texture as the environment for PBR materials: it has no mipmaps, and PBR uses mip levels to fake roughness, so every surface looks like roughness 0. Convert it with EnvironmentTextureTools.CreateEnvTextureAsync before using it as an environment.
  - Root cause: A render target cannot be sampled while it is being rendered, so a reflection capture must not include surfaces that read that capture, and a raw cube capture lacks the mip chain PBR roughness needs.
  - Self-check (runtime): Run the scene on WebGPU and WebGL2 with the probe active, and inspect PBR roughness on surfaces using the probe output. Pass when: No backend reports a feedback or texture-usage error, and rough surfaces do not look mirror-like.
  - Sources: https://forum.babylonjs.com/t/in-webgpu-cannot-use-a-reflectionprobe-that-includes-itself-in-the-renderlist-as-a-reflectiontexture/63065
- **Babylon.js SelectionOutlineLayer stops rendering when a mesh with child instances is selected again on WebGPU without compatibility mode** (`fm_babylon_selection_outline_layer_reselect_uses_destroyed_buffer`; engine babylon; platforms web; code type js_ts; game types any)
  - Symptom: I select a mesh with child instances, clear the selection, and select it again; rendering then stops with a "used in submit while destroyed" buffer error.
  - Fix: This is an engine bug in SelectionOutlineLayer when WebGPU compatibilityMode is false. Until the fix is in your engine version, work around it by creating a new SelectionOutlineLayer for each selection instead of reusing one layer, or keep compatibility mode on. Upgrade to a Babylon.js version that includes the fix.
  - Root cause: A reused rendering layer can keep references to GPU buffers it destroyed when the selection was cleared, and a stricter backend rejects the next submit that uses them.
  - Self-check (runtime): On WebGPU with compatibilityMode false, select a mesh with child instances, clear the selection, and select it again several times. Pass when: Rendering continues and no "used in submit while destroyed" error appears.
  - Sources: https://forum.babylonjs.com/t/selectionoutlinelayer-error-when-webgpus-compatibilitymode-is-false/63067
- **Babylon.js loads the GLSL-to-WGSL compiler (glslang and twgsl) on WebGPU when a material library material such as GridMaterial is used** (`fm_babylon_material_library_webgpu_needs_glsl_to_wgsl_compiler`; engine babylon; platforms web; code type js_ts; game types any)
  - Symptom: My WebGPU build downloads and starts the WGSL compiler even though I only use a simple grid material.
  - Fix: Native WGSL shaders exist only for the main materials (standard, PBR, background and similar). Materials from the materials library, such as GridMaterial, are GLSL only and are converted to WGSL at run time, which loads glslang and twgsl. That adds network and memory overhead, and the conversion does not work inside a Web Worker without extra work. Prefer main materials on WebGPU, or use a Babylon.js version that ships native WGSL for the library material, and check the network log for the compiler files.
  - Root cause: A WebGPU backend needs WGSL, so any material that only has GLSL source pulls in a runtime shader translator, adding download size and startup cost.
  - Self-check (build): Load the WebGPU build with the network panel open and list requests for glslang or twgsl. Pass when: No shader-translator files are downloaded for the materials the game uses.
  - Sources: https://forum.babylonjs.com/t/why-does-the-wgsl-compiler-glslang-twgsl-load-when-using-gridmaterial-with-webgpu/63279
- **A Babylon.js ShaderMaterial surface never shows shadows** (`fm_babylon_shader_material_does_not_receive_shadows`; engine babylon; platforms web; code type js_ts; game types any)
  - Symptom: I put a custom ShaderMaterial on a plane, but shadows from other objects never appear on it.
  - Fix: ShaderMaterial is intentionally a blank slate: its source has no built-in handling for lights or shadows, and wiring shadow reception by hand means pulling in the engine shadow include chain. Keep StandardMaterial, which already handles lights, shadows, fog and alpha blending, and use a MaterialPlugin to inject only the custom sampling, for example at the CUSTOM_FRAGMENT_UPDATE_ALPHA point where baseColor and alpha are available. Then set receiveShadows = true on the mesh.
  - Root cause: A fully custom shader replaces the engine material pipeline, so engine features such as lighting and shadow reception are absent unless reimplemented.
  - Self-check (runtime): Place a shadow caster over the custom-shaded surface with a shadow-casting light. Pass when: The surface shows the cast shadow.
  - Sources: https://forum.babylonjs.com/t/shadows-on-plane-with-shadermaterial/63370
- **Setting a MonoGame effect parameter fails or has no effect because the compiler removed it** (`fm_monogame_shader_parameter_removed_when_unused`; engine monogame; platforms pc, mobile, console; code type csharp; game types any)
  - Symptom: I set a shader parameter from code, but it crashes or does nothing.
  - Fix: The effect compiler aggressively removes unused variables, including individual array elements, so a parameter that does not influence the output is not available from game code. Make sure the parameter is declared globally and actually used in the shader output path, and check Parameters by name before setting it.
  - Root cause: Shader compilers strip unused uniforms, so a parameter that does not affect the output cannot be set at run time.
  - Self-check (build): After compiling effects, list each effect Parameters collection and compare with the parameters the game sets. Pass when: Every parameter the game sets exists in the compiled effect.
  - Sources: https://community.monogame.net/t/sprite-shader-confusion-about-setting-parameters/19400
- **A MonoGame pixel shader cannot use SV_POSITION, or screen coordinates are flipped on OpenGL** (`fm_monogame_sv_position_pixel_shader_opengl_y_flip`; engine monogame; platforms pc, mobile; code type csharp; game types any)
  - Symptom: My pixel shader needs the screen position, but SV_POSITION is not usable, and on OpenGL the vertical coordinate is inverted.
  - Fix: Use shader model 4.0 or later (VS_SHADERMODEL vs_4_0 and PS_SHADERMODEL ps_4_0) so SV_POSITION is available in the pixel shader on DirectX. On OpenGL the Y origin is inverted, so pass the render target height as a uniform and flip: fragPos.y = RenderingSize.y - fragPos.y under OPENGL.
  - Root cause: Screen-space coordinates depend on shader model support and on the graphics API origin convention.
  - Self-check (runtime): Render a screen-space effect on DirectX and OpenGL and compare positions. Pass when: The effect appears at the same screen position on both backends.
  - Sources: https://community.monogame.net/t/sv-position-not-usable-in-pixel-shader/19590
- **A WebGL shader cannot declare a non-square matrix such as mat3x4 for bone transforms** (`fm_webgl_nonsquare_matrix_uniform_not_supported`; engine webgl; platforms web, mobile; code type js_ts, glsl_hlsl_wgsl; game types any)
  - Symptom: My shader fails to compile when I declare mat3x4 bone matrices in WebGL.
  - Fix: WebGL 1 uses GLSL ES 1.0, which has only square matrices. Pass each 3x4 matrix as a mat4 and fill the last column with 0, 0, 0, 1, which uses about 30 percent more uniform space but simplifies the multiply. Or send the matrices as an array of vec4 with three vec4 per matrix and rebuild each mat4 in the shader.
  - Root cause: Shader language versions differ in supported types, so data layouts from desktop GLSL may not compile in WebGL.
  - Self-check (build): Compile the shader in a WebGL context and check for type errors on matrix uniforms. Pass when: The shader compiles and skinned meshes render correctly.
  - Sources: https://gamedev.stackexchange.com/q/47096
- **A WebGL model is visible with the identity view matrix but disappears when a lookAt view is used** (`fm_webgl_lookat_target_wrong_model_not_visible_ortho`; engine webgl; platforms web; code type js_ts, glsl_hlsl_wgsl; game types any)
  - Symptom: With the identity view matrix I see my model, but after switching to lookAt it is not visible.
  - Fix: lookAt takes eye (camera position), target (where it looks) and up. The identity view equals eye at 0, 0, 0, target at 0, 0, -1 and up 0, 1, 0, so start with those values and then move the eye. If the target equals the eye or points away from the model, or the model lies outside the orthographic near and far range, the model is not visible.
  - Root cause: A view matrix is defined by camera position, target and up; a wrong target or range moves the scene outside the view volume.
  - Self-check (runtime): Render with the identity view and with lookAt set to the identity-equivalent parameters. Pass when: Both views show the model the same way.
  - Sources: https://gamedev.stackexchange.com/q/150173

### Wave 16 challenge nodes (6)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Phaser isometric tiles get clipped as the camera moves** (`fm_phaser_isometric_tiles_clipped_when_camera_moves`; engine phaser; platforms web; code type js_ts; game types any)
  - Symptom: An isometric tilemap looks correct at start, but tiles are clipped as the camera scrolls.
  - Fix: Call setCullPadding() to widen the culling area so tiles near the view edge are still drawn.
  - Root cause: Culling that uses a tile's grid bounds can drop tiles whose artwork extends outside those bounds.
  - Self-check (runtime): Scroll the camera across the isometric map and capture the view edges. Pass when: No tiles are missing or clipped at the edges.
  - Sources: https://phaser.discourse.group/t/odd-behavior-with-tile-maps-and-moving-the-camera/14999
- **Cocos Creator prefab appears blank for a moment after loading** (`fm_cocos_prefab_textures_blank_with_asyncloadassets`; engine cocos; platforms web, pc, mobile; code type js_ts; game types any)
  - Symptom: A prefab loaded from resources is placed in the scene, but its images stay blank briefly.
  - Fix: Wait for the load event on every SpriteFrame in the prefab, and call spriteFrame.ensureLoadTexture() to start loading textures early.
  - Root cause: When a prefab loads assets asynchronously, textures referenced by custom components are only fetched when first rendered.
  - Self-check (runtime): Instantiate the prefab and assert spriteFrame.textureLoaded() for each sprite before showing it. Pass when: All sprite textures are loaded before the prefab is shown.
  - Sources: https://forum.cocos.org/t/topic/155228
- **Sprites have dark fringes because premultiplied textures use straight-alpha blending** (`fm_premultiplied_alpha_texture_dark_fringe_with_straight_blend`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: Sprites are surrounded by thin dark lines.
  - Fix: For premultiplied-alpha textures, blend with glBlendFunc(GL_ONE, GL_ONE_MINUS_SRC_ALPHA) instead of GL_SRC_ALPHA.
  - Root cause: Blending a premultiplied texture as if it had straight alpha multiplies the color by alpha twice and darkens the edges.
  - Self-check (runtime): Render a sprite with soft edges over a light background and inspect the edges. Pass when: No dark fringe appears.
  - Sources: https://gamedev.stackexchange.com/q/21199
- **libGDX: flipping one texture region flips another** (`fm_libgdx_findregion_returns_shared_texture_region`; engine libgdx; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Flipping one texture region also flips another region taken from the same atlas entry.
  - Fix: Wrap the result of TextureAtlas.findRegion in a new TextureRegion before modifying it.
  - Root cause: A lookup that returns the shared atlas entry exposes one mutable object to every caller.
  - Self-check (runtime): Flip one copy and check the other copy's texture coordinates. Pass when: The other copy is unchanged.
  - Sources: https://gamedev.stackexchange.com/q/104062
- **WebGL point-light shadow cubemap appears mirrored** (`fm_webgl_cubemap_shadow_map_mirrored`; engine webgl; platforms web; code type js_ts, glsl_hlsl_wgsl; game types any)
  - Symptom: An omnidirectional shadow map rendered into a cubemap comes out mirrored or misaligned.
  - Fix: Scale the projection matrix used for the cubemap faces by (1, -1, 1) and sample the cubemap with the vector from the light to the world-space vertex.
  - Root cause: Cubemap face orientation differs from the usual render-target orientation, so an unmodified projection stores mirrored faces.
  - Self-check (runtime): Render a point light with one occluder and check the shadow falls away from the light. Pass when: The shadow is on the correct side and not mirrored.
  - Sources: https://gamedev.stackexchange.com/q/75854
- **Translucent overlay blends with the background when it should blend only with foreground objects** (`fm_webgl_stencil_blends_overlay_only_over_foreground`; engine webgl; platforms web; code type js_ts, glsl_hlsl_wgsl; game types any)
  - Symptom: A semi-transparent overlay also tints the background instead of only the objects beneath it.
  - Fix: Write the foreground objects into the stencil buffer, then draw the overlay twice: alpha-blended where the stencil is set and unblended where it is clear.
  - Root cause: One blend mode applies the same compositing to every pixel, so different behavior per region needs a mask and separate passes.
  - Self-check (runtime): Render the overlay across a foreground object and the background and sample both regions. Pass when: The overlay is blended over the object and opaque over the background.
  - Sources: https://gamedev.stackexchange.com/q/59098

### Wave 17 challenge nodes (8)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **SpriteKit additive particles change color over a light background** (`fm_spritekit_additive_particles_take_scene_background_color`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: Particles drawn with the additive blend mode look like fire on a dark background but take on the wrong colors over a lighter background.
  - Fix: Wrap the SKEmitterNode in an SKEffectNode and add the effect node to the scene. The emitter is rendered into the effect node's own framebuffer first, so the additive blend no longer includes the scene background.
  - Root cause: Particles blend straight into the main framebuffer, so the scene background color is added into the particle colors.
  - Self-check (runtime): Render the same additive emitter over a black background and over a light background. Pass when: The particle colors match on both backgrounds.
  - Sources: https://gamedev.stackexchange.com/q/79727
- **Phaser scene transition panning misses the target scene because only one camera scrolls** (`fm_phaser_scene_transition_pans_only_one_camera`; engine phaser; platforms web; code type js_ts; game types any)
  - Symptom: During a left or right scene transition that pans between scenes, the view does not line up with the target scene's content.
  - Fix: In the transition onUpdate, call setScroll on both the current camera and the target camera so both pan together, while each camera's viewport is resized with the eased progress.
  - Root cause: Only one of the two cameras was being scrolled during the transition.
  - Self-check (runtime): Run a panning transition in each direction and compare the camera scroll values at the end. Pass when: Both cameras show the target scene aligned with no jump.
  - Sources: https://phaser.discourse.group/t/scenetransitionconfig-moveleft-and-moveright/14772
- **Drawing a cartoon-style outline around a 3D object in OpenGL ES** (`ch_opengl_es_cartoon_outline_scaled_black_backfaces`; engine ios; platforms mobile; code type cpp; game types any)
  - Symptom: A 3D model needs a black outline like a cartoon stroke.
  - Fix: Scale the object up slightly, render it black using only its back faces, then render the normal model again on top.
  - Root cause: not stated
  - Self-check (runtime): Render the model with the outline pass and capture a frame. Pass when: A continuous outline is visible around the silhouette.
  - Sources: https://gamedev.stackexchange.com/q/70861
- **AndEngine sprites look jagged when rotated** (`fm_andengine_rotated_sprite_pixelated_without_bilinear_filter`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Sprites show rough, blocky edges while rotating.
  - Fix: Create the BitmapTextureAtlas with a filtering TextureOptions such as TextureOptions.BILINEAR, and compare the available options.
  - Root cause: The texture atlas filtering option controls how rotated pixels are sampled.
  - Self-check (runtime): Rotate a sprite and capture frames. Pass when: Edges look smooth without blocky steps.
  - Sources: https://gamedev.stackexchange.com/q/38272
- **Cocos Creator custom shader renders wrongly in the browser and editor** (`fm_cocos_creator_shader_wrong_with_npot_atlas_bilinear_clamp`; engine cocos; platforms web; code type js_ts; game types any)
  - Symptom: A custom gradient shader component does not display correctly in the browser or the editor.
  - Fix: In the atlas texture settings, change the filter from Bilinear to Nearest and the wrap mode to Wrap, and make the atlas texture power-of-two.
  - Root cause: The atlas texture was non-power-of-two with Bilinear filtering and Clamp wrap mode.
  - Self-check (runtime): Preview the shader in the editor and browser after changing atlas settings. Pass when: The gradient renders as intended.
  - Sources: https://forum.cocosengine.org/t/shader-doesnt-work-on-brower-or-run-it-in-the-editor/61278
- **Drawing fog of war that darkens areas outside unit vision in OpenGL ES 2.0** (`ch_opengl_es_fog_of_war_with_stencil_buffer`; engine android; platforms mobile; code type cpp; game types strategy)
  - Symptom: A tactics game needs to darken the map outside the vision range of the player's units.
  - Fix: Request a stencil buffer with setEGLConfigChooser, clear it, draw each unit's vision circle into the stencil with the color mask off, then draw the translucent fog quad only where the stencil is not set, and disable the stencil test.
  - Root cause: not stated
  - Self-check (runtime): Move units so their vision overlaps and capture a frame. Pass when: Only areas outside all vision circles are darkened.
  - Sources: https://gamedev.stackexchange.com/q/37164
- **WebGL Ward anisotropic specular highlight is too weak** (`fm_webgl_ward_specular_weak_from_tangent_basis_vector`; engine webgl; platforms web; code type glsl_hlsl_wgsl; game types any)
  - Symptom: An implementation of the Ward anisotropic shading model gives a specular component that is too weak.
  - Fix: Change the auxiliary vector used to build the tangent from (1, 0, 0) to (0, 0, -1), and clamp the returned color to 0..1.
  - Root cause: The auxiliary vector used for the tangent basis gave a poor tangent frame for the anisotropic term.
  - Self-check (runtime): Render a test sphere with the Ward model before and after. Pass when: The specular highlight has the expected strength and no values exceed 1.
  - Sources: https://gamedev.stackexchange.com/q/66854
- **Unity 2D sprites flicker on Android but look fine on PC** (`fm_unity_android_2d_sprites_flicker_with_mipmaps`; engine unity; platforms mobile; code type csharp; game types any)
  - Symptom: Sprites in a Unity 2D game start flickering on an Android phone while looking fine on PC.
  - Fix: Turn off Generate Mip Maps in the import settings of all sprites.
  - Root cause: Generated mip maps, which are meant for 3D textures seen at varying distances, cause the flicker on mobile.
  - Self-check (runtime): Build for Android and watch the sprites during play. Pass when: No sprite flicker.
  - Sources: https://gamedev.stackexchange.com/q/108747

### Wave 18 challenge nodes (11)

Added by Wave 18 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **GameMaker pixel art looks blurry when scaled up** (`fm_gamemaker_pixel_art_blurred_when_scaled_up`; engine gamemaker; platforms pc, mobile; code type none; game types any)
  - Symptom: Scaled-up pixel art textures render blurry in a GameMaker Studio game, while small textures look fine.
  - Fix: In Global Game Settings, open the target platform section, open Graphics, and turn off Interpolate colors between pixels.
  - Root cause: Linear interpolation between pixels smooths scaled textures, which blurs pixel art that should keep hard pixel edges.
  - Self-check (runtime): Scale the pixel art up in a running build on each target platform. Pass when: Scaled pixels stay sharp squares with no blur.
  - Sources: https://gamedev.stackexchange.com/q/66192
- **WebGL post-processing cannot read the color of the pixel it is writing** (`fm_webgl_post_process_cannot_read_the_target_it_writes`; engine webgl2; platforms web; code type glsl_hlsl_wgsl; game types any)
  - Symptom: A color post-processing effect needs the current pixel color, but a fragment shader cannot read the framebuffer it renders to.
  - Fix: Use ping-pong buffers: render the scene to one framebuffer, then read that texture while writing the processed result to a second framebuffer, which is finally shown on screen.
  - Root cause: GPUs run fragments in parallel, so a render target is write-only during a pass and the texture being sampled must be a different buffer; reading a target still being written would force serialization.
  - Self-check (runtime): Apply the post effect and inspect the output and the WebGL error state. Pass when: The effect reads the previous pass correctly and no framebuffer feedback loop is reported.
  - Sources: https://gamedev.stackexchange.com/q/202746
- **Hardware bilinear texture filtering shows stepping when a texture stores data** (`fm_webgl_hardware_bilinear_filtering_quantizes_blend_weights`; engine webgl; platforms web; code type glsl_hlsl_wgsl; game types any)
  - Symptom: Bilinear sampling looks lower quality than interpolating the four texels manually; the difference shows up in the derivative as spikes.
  - Fix: When a texture is used as a lookup table, heightfield or other data rather than as a color image, sample the four neighboring texels yourself and interpolate them in the shader instead of relying on hardware filtering.
  - Root cause: Hardware texture interpolation is built for color textures and uses limited fixed-point precision, described as 24.8, which allows at most 256 intermediate values between two adjacent texels.
  - Self-check (measure): Compare the derivative of hardware-filtered and manually interpolated samples of the data texture. Pass when: The manual interpolation shows no stepping in the derivative.
  - Sources: https://gamedev.stackexchange.com/q/101953
- **WebGL point sprites keep the same size regardless of distance** (`fm_webgl_point_sprites_do_not_shrink_with_distance`; engine webgl; platforms web; code type glsl_hlsl_wgsl; game types any)
  - Symptom: Point sprites drawn in perspective stay the same pixel size as they move away from the camera.
  - Fix: Set gl_PointSize in the vertex shader to (heightOfNearPlane * pointSize) / gl_Position.w, with heightOfNearPlane = viewport height / (2 * tan(0.5 * fovy)), passed as a uniform. On desktop GL the answer's comment notes glEnable(GL_VERTEX_PROGRAM_POINT_SIZE) is needed.
  - Root cause: Point size is given in pixels, so perspective foreshortening does not apply unless the shader divides by clip-space w.
  - Self-check (runtime): Move point sprites toward and away from the camera. Pass when: Point sprites shrink with distance in proportion to perspective.
  - Sources: https://gamedev.stackexchange.com/q/54391
- **Blender mesh mirrored by negative scale imports with broken normals** (`fm_blender_mirrored_mesh_negative_scale_flips_normals_on_export`; engine blender; platforms pc; code type none; game types any)
  - Symptom: A mesh mirrored in Blender shows wrong normals after import into the game engine.
  - Fix: Before exporting, select the object and apply its scale (Ctrl-A, Apply Scale) in Blender. Blender may warn on export that the object's transforms are bad and that applying scale fixes it.
  - Root cause: Mirroring by a negative scale reverses the transform, so the exported normals and winding no longer match the visible surface until the scale is applied.
  - Self-check (runtime): Import the mirrored mesh and view it with lighting from several angles. Pass when: Normals face outward and lighting matches the Blender viewport.
  - Sources: https://gamedev.stackexchange.com/q/44856
- **Blender cube models are lit as if they were rounded** (`fm_blender_hard_surface_exported_with_smooth_normals`; engine blender; platforms pc; code type none; game types any)
  - Symptom: Lighting on cube models is not continuous across faces and looks odd, as if the cubes were six-sided approximations of spheres.
  - Fix: Mark the cube edges as sharp or flat instead of smooth in Blender; the asker did this with the EdgeSplit modifier. Hard corners need separate normals per face.
  - Root cause: Smooth vertex normals average across faces that should meet at a sharp edge, so lighting bends around corners that should be crisp.
  - Self-check (runtime): Light the imported model and compare with the floor tiles that already looked right. Pass when: Cube faces are evenly lit with crisp edges.
  - Sources: https://gamedev.stackexchange.com/q/35730, https://gamedev.stackexchange.com/q/7502
- **Seams appear on textured models at lower mipmap levels** (`fm_blender_uv_island_borders_shift_in_lower_mip_levels`; engine blender; platforms pc; code type none; game types any)
  - Symptom: Objects show seams along texture borders when rendered small enough to use lower mipmap levels.
  - Fix: Do not map abrupt UV coordinate changes to abrupt texture changes: add padding around UV islands in the texture so downscaled mip levels blend into matching colors, rather than relying on disabling mipmaps.
  - Root cause: Each mip level halves the texture, so borders that fell on texel boundaries at full size can fall between texels when halved, and the downscale filter mixes neighboring colors across the border.
  - Self-check (runtime): Move the camera away until lower mip levels are used. Pass when: No seams appear along UV island borders at any distance.
  - Sources: https://gamedev.stackexchange.com/q/50023
- **PixiJS particle tint shows the wrong color when set as a number** (`fm_pixi_particle_numeric_tint_read_as_bgr`; engine pixijs; platforms web, mobile; code type js_ts; game types any)
  - Symptom: Setting particle.tint to the number 0xff0000 shows blue, while the string "#ff0000" shows red as expected.
  - Fix: Set Particle tint with a string color such as "#ff0000" as the interim workaround reported in the issue, or update to a PixiJS version that includes the fix.
  - Root cause: In PixiJS 8.5.x the numeric tint value on Particle was interpreted as BGR while string colors were read as RGB.
  - Self-check (runtime): Tint particles red with both a numeric and a string value. Pass when: Both forms show the same red color.
  - Sources: https://github.com/pixijs/pixijs/issues/11478
- **PixiJS mask shared by two objects masks only one correctly** (`fm_pixi_one_mask_object_reused_on_two_objects`; engine pixijs; platforms web, mobile; code type js_ts; game types any)
  - Symptom: Using the same mask object for two objects does not work properly.
  - Fix: Give each masked object its own mask, using mask.clone() to make a copy for the second object.
  - Root cause: Masks in PixiJS are one-to-one: mask state such as stencil pipe state, container flags and batcher element offsets is tracked per mask object, so a mask reused in the same batch gets its offsets overwritten and only the last object is masked correctly.
  - Self-check (runtime): Mask two objects with one mask and with a cloned mask. Pass when: Both objects are masked correctly when each has its own mask.
  - Sources: https://github.com/pixijs/pixijs/issues/11366
- **PixiJS objects with filters look blurry on high-DPI screens** (`fm_pixi_filters_render_low_resolution_on_high_dpi`; engine pixijs; platforms web, mobile; code type js_ts; game types any)
  - Symptom: When the renderer resolution is greater than 1, for example when using window.devicePixelRatio, objects with filters render at lower quality.
  - Fix: Before creating filters, set Filter.defaultOptions.resolution = "inherit" so filters use the renderer resolution, or set resolution on individual filters.
  - Root cause: Filters default to resolution 1, so on a renderer with higher resolution they render to relatively lower-resolution textures.
  - Self-check (runtime): Run on a high-DPI display with filters applied. Pass when: Filtered objects are as sharp as unfiltered ones.
  - Sources: https://github.com/pixijs/pixijs/issues/11467
- **PixiJS inverse mask hides a container with several children** (`fm_pixi_inverse_mask_fails_on_container_with_multiple_children`; engine pixijs; platforms web, mobile; code type js_ts; game types any)
  - Symptom: Enabling an inverse mask on a container with two graphics makes the container disappear instead of cutting a hole.
  - Fix: Update to PixiJS v8.10.0 or later, which fixes the issue. As a workaround, draw a mask covering the whole area with a transparent hole and use it as an alpha mask, where white stays visible and black becomes transparent.
  - Root cause: The inverse mask did not combine correctly across multiple children of a container in PixiJS 8.9.2.
  - Self-check (runtime): Apply the inverse mask to a container with several children. Pass when: A hole is cut through all children and the rest stays visible.
  - Sources: https://github.com/pixijs/pixijs/issues/11418

### Wave 19 challenge nodes (15)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Cocos Creator 3.8.7 crashes on iOS the second time a scene is entered** (`fm_cocos_creator_ios_crash_undefined_blendstate_second_scene_entry`; engine cocos; platforms mobile; code type js_ts; game types any)
  - Symptom: On an iOS device, Cocos Creator 3.8.7 crashes when the same scene is entered a second time, with a sampler binding error for cc_spriteTexture and 'Cannot read properties of undefined (reading blendState)'. The scene uses a render texture and a camera that renders shadows into it.
  - Fix: The reporter worked around it by patching the engine with an if-check that guards the undefined blendState access.
  - Root cause: not stated
  - Self-check (runtime): Enter and leave the scene several times on an iOS device with the patched engine. Pass when: No crash on the second or later entry.
  - Sources: https://forum.cocosengine.org/t/sampler-binding-cc-spritetexture-at-set-2-binding-12-is-not-bounded-crash-ios-cc-3-8-7/62240
- **SpriteKit background color change should spread out from the center** (`ch_spritekit_radial_color_spread_fragment_shader`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: A background of one color should change to a new color with an animated radial effect that starts at the center and spreads with a soft blend.
  - Fix: Use a fragment shader that reads UVs, world coordinates or gl_FragCoord, remaps them to (-1, -1) to (1, 1), computes the squared distance from the center, and animates the radius while mixing the old and new colors.
  - Root cause: not stated
  - Self-check (runtime): Run the effect from start to end. Pass when: The new color spreads from the center with a soft edge until it covers the background.
  - Sources: https://gamedev.stackexchange.com/q/83853
- **Pixelating a SceneKit scene rendered with Metal** (`ch_scenekit_metal_pixelate_with_scntechnique_two_passes`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: A SceneKit scene using Metal should be drawn with a pixelated look.
  - Fix: Use an SCNTechnique with two passes: DRAW_SCENE renders the scene into a small target such as 75x75, then DRAW_QUAD resamples that target to the screen with Metal shaders using nearest filtering.
  - Root cause: not stated
  - Self-check (runtime): Apply the technique and look at the output. Pass when: The scene appears pixelated with crisp block edges.
  - Sources: https://gamedev.stackexchange.com/q/125489
- **Flash PNG sequence export misses animation nested inside MovieClips** (`ch_flash_png_sequence_export_nested_movieclip_animation`; engine core; platforms mobile; code type unknown; game types any)
  - Symptom: Exporting a PNG sequence from Flash CS5 for an iOS game only captures part of the animation.
  - Fix: Put the animation on the active timeline, because the export only processes that timeline. For animation nested inside MovieClips, export to QuickTime with a lossless codec and alpha, then convert that to a PNG sequence. Double the asset size for retina displays.
  - Root cause: The export command only processes the active timeline, so nested MovieClip animations are not exported.
  - Self-check (static): Step through the exported PNG sequence. Pass when: Every frame of the nested animation is present with alpha.
  - Sources: https://gamedev.stackexchange.com/q/47883
- **Triangle mesh needs to be drawn as line segments** (`ch_opengl_es_draw_triangle_mesh_as_line_segments`; engine android; platforms mobile; code type cpp; game types any)
  - Symptom: A loaded triangle mesh should be shown as its edges.
  - Fix: Loop over the mesh faces, read the vertex indices of each face, look up the vertices, and draw lines between the vertices of each face with GL_LINES.
  - Root cause: not stated
  - Self-check (runtime): Render the mesh in line mode. Pass when: The triangle edges appear as lines.
  - Sources: https://gamedev.stackexchange.com/q/84656
- **Drawing a circle in WebGL** (`ch_webgl_draw_circle_from_points_on_circumference`; engine webgl; platforms web, mobile; code type js_ts; game types any)
  - Symptom: A circle needs to be drawn with WebGL points.
  - Fix: Compute points around the circumference from the center, radius and point count using sine and cosine, then render those points.
  - Root cause: not stated
  - Self-check (runtime): Render the generated points. Pass when: The points form a circle of the given radius.
  - Sources: https://gamedev.stackexchange.com/q/55615
- **Box2DLights light gradients show banding on Android** (`fm_libgdx_box2dlights_gradient_banding_on_android`; engine libgdx; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Light gradients from Box2DLights in a LibGDX game look poor and banded on Android.
  - Fix: Enable dithering with glEnable(GL_DITHER), or add texture to the background so the bands are less visible.
  - Root cause: Low bit depth or compression on Android render targets causes banding in smooth gradients.
  - Self-check (runtime): Render the lights on an Android device with dithering on and off. Pass when: Banding is reduced with dithering.
  - Sources: https://gamedev.stackexchange.com/q/118899
- **Loading PNG textures in OpenGL ES 1 on Android** (`ch_android_upload_bitmap_texture_with_glutils_teximage2d`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: PNG textures need to be loaded for OpenGL ES on Android.
  - Fix: Load the PNG into a Bitmap and upload it with GLUtils.texImage2D after binding the texture, then recycle the Bitmap.
  - Root cause: not stated
  - Self-check (runtime): Load a PNG and draw it. Pass when: The texture appears with correct colors.
  - Sources: https://gamedev.stackexchange.com/q/10829
- **Desaturating only part of a large background texture** (`ch_opengl_es_desaturate_part_of_texture_with_mask_shader`; engine android; platforms mobile; code type glsl_hlsl_wgsl; game types any)
  - Symptom: A filter should desaturate only the part of a large background defined by the alpha of a mask texture.
  - Fix: Use a shader that samples the main texture and the mask texture, compute a weighted grayscale of the main color, and mix it with the original color using the mask alpha.
  - Root cause: not stated
  - Self-check (runtime): Render with the mask. Pass when: Only the masked area is desaturated.
  - Sources: https://gamedev.stackexchange.com/q/82933
- **LibGDX sphere shows its texture mapped incorrectly** (`fm_libgdx_sphere_texture_wrong_from_g3dt_export`; engine libgdx; platforms pc, mobile, web; code type java_kotlin; game types any)
  - Symptom: A textured sphere exported from Blender with the G3DT exporter and converted to G3D binary shows wrong texture mapping in LibGDX.
  - Fix: Export the model from Blender as .obj instead and rebuild the model, which fixed the mapping.
  - Root cause: The Blender G3DT export produced incorrect mapping.
  - Self-check (runtime): Load the OBJ model and render it. Pass when: The texture maps correctly on the sphere.
  - Sources: https://gamedev.stackexchange.com/q/44817
- **Reveal a different background in a radius around the character** (`ch_canvas_reveal_area_around_character_with_clip_path`; engine web; platforms web, mobile; code type js_ts; game types any)
  - Symptom: A dark background should change to a bright one inside a growing radius around the character.
  - Fix: Call canvas save, set a circular clip path, draw the bright background, then restore. Other 2D renderers support similar clip regions.
  - Root cause: not stated
  - Self-check (runtime): Move the character and grow the radius. Pass when: The bright background shows only inside the circle.
  - Sources: https://gamedev.stackexchange.com/q/69561
- **WebGL texture coordinates outside [0,1] show seams when wrapped by hand** (`fm_webgl_manual_uv_wrapping_seams_filtering`; engine webgl; platforms web, mobile; code type js_ts; game types any)
  - Symptom: Texture coordinates outside [0,1] are wrapped manually, and seams appear.
  - Fix: Resize the texture to the nearest power-of-two size so the GPU can wrap it; UVs are relative to texture size, though v may need 1 - v for the origin.
  - Root cause: Wrapping texture coordinates by hand breaks filtering at the seam where the value jumps from 1 to 0.
  - Self-check (runtime): Tile the texture across a surface. Pass when: No seams at tile borders.
  - Sources: https://gamedev.stackexchange.com/q/71985
- **Tinting a white shape on a transparent bitmap with a color** (`ch_android_canvas_tint_bitmap_with_color_filter`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: A PNG with a white shape on transparency should be drawn in a chosen color on a Canvas.
  - Fix: Create a Paint, set a color filter such as a LightingColorFilter with the wanted color, and draw the bitmap with that Paint.
  - Root cause: Canvas draws the bitmap unchanged unless the Paint has a color filter.
  - Self-check (runtime): Draw the bitmap with the tinted Paint. Pass when: The shape appears in the chosen color.
  - Sources: https://gamedev.stackexchange.com/q/5393
- **Animated GIF does not play in LibGDX** (`ch_libgdx_play_animated_gif_with_gifdecoder`; engine libgdx; platforms pc, mobile, web; code type java_kotlin; game types any)
  - Symptom: An animated GIF used for animated buttons does not animate.
  - Fix: Use the GifDecoder class, which reads all frames into an array of TextureRegions as an Animation, and draw the frame for the elapsed time with SpriteBatch.
  - Root cause: LibGDX has no built-in animated GIF support.
  - Self-check (runtime): Load the GIF and draw it over time. Pass when: The frames play in order.
  - Sources: https://gamedev.stackexchange.com/q/136659
- **Changing sprite size dynamically while drawing in OpenGL ES** (`ch_opengl_es_scale_sprites_with_vertex_shader_matrix`; engine android; platforms mobile; code type glsl_hlsl_wgsl; game types any)
  - Symptom: A sprite sheet creature should change size or zoom while it is drawn.
  - Fix: Use a vertex shader with a transformation matrix uniform to scale the vertices on the GPU.
  - Root cause: not stated
  - Self-check (runtime): Change the matrix uniform and draw. Pass when: The sprite scales as expected.
  - Sources: https://gamedev.stackexchange.com/q/59295

### Wave 23 challenge nodes (12)

Added by Wave 23 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Browser water simulation shows nothing on devices without WebGPU** (`ch_waterworks_webgpu_only_simulation_needs_webgl2_fallback`; engine web; platforms web, mobile, pc; code type js_ts; game types any)
  - Symptom: A three.js water scene built on compute solvers fails to start where WebGPU is missing, disabled or compatibility-only.
  - Fix: Probe capabilities with detectWaterCapabilities, which returns webgpu, webgl2 or static. Use startOcean from three-waterworks/start, which tries WebGL 2 if WebGPU initialization fails. On WebGL 2 use the separate three-waterworks/webgl entry, a simplified ocean with analytic swell, sky, depth tint, shore foam and CPU surface queries. Setting forceWebGL: true on WebGPURenderer does not run the compute solvers. For device loss, assign renderer.onDeviceLost, stop the loop, dispose, and start the WebGL 2 path on a fresh canvas, keeping a still or message if that fails too. WebGPU needs HTTPS or localhost.
  - Root cause: The compute solvers need native WGSL, storage buffers and compute operations that the WebGL fallback cannot supply, so a separate simplified path is required.
  - Self-check (runtime): Open the scene in a browser with WebGPU disabled. Pass when: The simplified WebGL 2 ocean renders, or a still is shown.
  - Sources: https://github.com/voyager-so/three-waterworks/blob/main/docs/COMPATIBILITY.md

- **River or flood simulation runs differently at different frame rates or jumps after a stall** (`ch_waterworks_river_fixed_substeps_and_50ms_cap`; engine web; platforms web, mobile, pc; code type js_ts; game types any)
  - Symptom: A shallow-water river or flood looks different on 30 Hz and 144 Hz displays, or blows up after a long frame or tab switch.
  - Fix: Step the solver on a fixed tick: two 1/120 s passes per 1/60 s tick. Each step call accepts at most 50 ms of elapsed time, so clamp long frames. The GPU checks initial conditions but does not adapt the time step or track the current maximum speed, so keep a safety margin for acceleration, taps and converging flows, and account for the time step limit when closing a gate, when reflected flow can raise the wave speed. For repeatable playback, create the surface before stepping and replay the same inputs from the start.
  - Root cause: Explicit shallow-water steps are stable only below a wave-speed time limit, so the simulation must advance in fixed substeps independent of render rate.
  - Self-check (runtime): Run the same river inputs at 30, 60 and 144 fps and after a simulated stall. Pass when: The water state matches across frame rates and stays stable after the stall.
  - Sources: https://github.com/voyager-so/three-waterworks/blob/main/docs/RIVER.md

- **Gameplay that reads water height stalls or uses stale results** (`ch_waterworks_gpu_water_queries_arrive_late`; engine web; platforms web, mobile, pc; code type js_ts; game types any)
  - Symptom: Boats or floating objects need the water height under them, and reading it back from the GPU stalls the frame or returns results from several frames earlier.
  - Fix: Use asynchronous queries: the call records the state, copies the point coordinates and reads 32 bytes per point later, possibly several frames later. Keep the submission tick and discard stale results. Never wait for the GPU inside a fixed-step loop. Default capacity is 64 points, maximum 65,536.
  - Root cause: GPU readback is asynchronous, so blocking on it serializes the frame, and results describe an earlier tick.
  - Self-check (runtime): Query water heights every fixed step and log frame time and result tick. Pass when: No frame stalls on readback and stale results are discarded.
  - Sources: https://github.com/voyager-so/three-waterworks/blob/main/docs/RIVER.md

- **Water rendering is too expensive on weaker GPUs** (`ch_waterworks_quality_tiers_and_reflection_scale`; engine web; platforms web, mobile, pc; code type js_ts; game types any)
  - Symptom: A water scene that runs at high quality on a strong laptop misses the frame budget on weaker devices.
  - Fix: Start from a quality tier: presets default to high, and the docs suggest medium in water-only scenes or low while budgeting for the rest of the game. If reflected scenery dominates, lower reflectionScale; halving it cuts the mirror pixel count to a quarter. If geometry dominates, lower meshDensity. Measure median and 95th percentile frame times over the same camera path. On an Apple M5 Max at 1080p high, the 28 demo scenes measured GPU p50 from 2.39 ms (bath) to 11.70 ms (coast), with p95 up to 14.87 ms (surf).
  - Root cause: Water cost is split between simulation, geometry and reflection passes, so the expensive part must be measured before lowering quality.
  - Self-check (measure): Record GPU p50 and p95 on each target device at the intended drawing-buffer size. Pass when: p95 stays within the 16.7 ms frame budget at 60 Hz.
  - Sources: https://github.com/voyager-so/three-waterworks/blob/main/docs/PROFILE.md, https://github.com/voyager-so/three-waterworks/blob/main/docs/GETTING-STARTED.md

- **Specular artifacts on faces turned away from the sun** (`fm_armory_specular_artifacts_unclamped_dotnl`; engine armory; platforms pc, web; code type haxe; game types any)
  - Symptom: Faces whose normals point away from a sun lamp (dotNL < 0) show specular artifacts depending on roughness, visible around a roughness of about 0.8.
  - Fix: Clamp the dot products passed to specularBRDF to [0, 1]; max(0, nl) is sufficient. The maintainer confirmed the dot products should be clamped.
  - Root cause: The dot products were assumed to be clamped before specularBRDF, but were not, so negative values entered the BRDF approximation.
  - Self-check (runtime): Light a material with a roughness ramp from behind and inspect the shaded side. Pass when: No specular artifacts appear where dotNL < 0.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2792

- **Two-sided materials light their back faces wrongly** (`fm_armory_two_sided_normals_flipped_too_late`; engine armory; platforms pc, web; code type haxe; game types any)
  - Symptom: With two-sided enabled, back faces are lit as if they faced the same way as the front, and gl_FrontFacing behaved differently on Krom and in the browser.
  - Fix: Invert the normal before shading: write 'if (!gl_FrontFacing) n *= -1;' in the fragment shader. A later Kha update fixed the platform difference in gl_FrontFacing.
  - Root cause: The normal inversion happened after the shading calculations, so it never affected lighting.
  - Self-check (runtime): View both sides of a two-sided plane lit from one side, on Krom and in the browser. Pass when: Each side is lit according to its own facing on both targets.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2371

- **Skinned mesh with a normal map turns black when animated** (`fm_armory_skinned_mesh_normal_map_turns_black`; engine armory; platforms pc, web; code type haxe; game types any)
  - Symptom: Applying an action to a mesh with bones turns a material with a normal map black. Bump maps are not affected. It worked in Armory SDK 2011 and broke from 2012.
  - Fix: Update to the version with pull request 2101, which fixes the statement order in the generated skinning vertex shader.
  - Root cause: In the generated vertex shader, wnormal was used to build the TBN matrix before it was set, so it was still zero and the cross product produced NaN.
  - Self-check (runtime): Play a bone animation on a mesh with a normal map. Pass when: The material is lit normally.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2100

- **Spotlight stops rendering when scaled up with shadow map atlasing** (`fm_armory_shadow_atlas_spotlight_disappears_when_scaled`; engine armory; platforms pc, web; code type haxe; game types any)
  - Symptom: With Shadow Map Atlasing enabled, a spotlight scaled to about 1.3 on the z axis is no longer rendered, while 1.2 works. Point lights render fine. It happens on DirectX and WebGL.
  - Fix: Update to the version with pull request 2442, which adds full support for arbitrary spotlight scales, or keep spotlight scale at or below 1.2 until then.
  - Root cause: not stated
  - Self-check (runtime): Enable shadow map atlasing and scale a spotlight to 1.3 on z. Pass when: The spotlight still lights the scene.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2145, https://github.com/armory3d/armory_legacy/pull/2442

- **Skybox faces appear rotated or with a broken horizon** (`fm_gdevelop_skybox_faces_wrong_orientation`; engine gdevelop; platforms pc, web, mobile; code type visual_scripting; game types any)
  - Symptom: Standard skybox face layouts from conversion tools show faces in the wrong orientation in the GDevelop skybox, so the horizon does not line up.
  - Fix: Update to the version with pull request 9184. GDevelop is Z-up with forward X+, so use the Z-up layout of the conversion tool; the bottom layout of HDRI-to-CubeMap fits the Y-up order used by three.js.
  - Root cause: Cube map face order and orientation depend on which axis is up, so a Y-up layout is wrong in a Z-up engine.
  - Self-check (runtime): Apply a standard skybox and check that the horizon is level and continuous. Pass when: All faces meet without rotation errors.
  - Sources: https://github.com/4ian/GDevelop/issues/7929, https://github.com/4ian/GDevelop/pull/9184

- **glTF export loses vertex colors on meshes with several materials** (`fm_blender_gltf_vertex_colors_lost_on_extra_materials`; engine blender; platforms pc; code type python; game types any)
  - Symptom: In Blender 5.2.0, exporting a GLB or glTF with vertex colors on a mesh that has two or more materials loses the vertex color data on every material after the first, for example when imported into Godot.
  - Fix: Update to Blender 5.2.1 or later, which contains the fix.
  - Root cause: A regression in primitive extraction skipped vertex colors for additional material primitives.
  - Self-check (runtime): Export a multi-material mesh with vertex colors and re-import it. Pass when: Every material primitive keeps its vertex colors.
  - Sources: https://projects.blender.org/blender/blender/issues/161530

- **glTF export writes the wrong sun light strength** (`fm_blender_gltf_sun_light_strength_ignores_light_data`; engine blender; platforms pc; code type python; game types any)
  - Symptom: In Blender 5.1.2 a sun light has two Strength values, one in the light data and one in Nodes, and the real brightness is their product. The glTF exporter writes only the Nodes strength, so exported suns are too bright or too dim.
  - Fix: Update the exporter to the version with glTF-Blender-IO pull request 2721, or set the light-data strength so the product matches the intended brightness.
  - Root cause: The exporter read the intensity from the nodes only instead of combining the light data and the nodes.
  - Self-check (runtime): Export a sun with both strengths set and read the intensity in the glTF. Pass when: The exported intensity equals the product of both strengths.
  - Sources: https://projects.blender.org/blender/blender/issues/161081

- **Lightmap seams appear only in the standalone build** (`fm_unity_lightmap_bleeding_vertex_compression_uv1`; engine unity; platforms pc, vr; code type csharp; game types any)
  - Symptom: Black seam lines appear in lightmaps only in the standalone build, not in the editor, in a VR project.
  - Fix: In Build Settings, Vertex Compression, uncheck the UV1 channel, the second UV channel used for lightmap UVs.
  - Root cause: Compressing the lightmap UV channel moved lightmap coordinates enough to sample across chart borders.
  - Self-check (runtime): Build the scene with vertex compression set to everything, then with UV1 unchecked. Pass when: The build shows no lightmap seams.
  - Sources: https://gamedev.stackexchange.com/q/141121

### Wave 27 challenge nodes (30)

Added by Wave 27 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Renaming a Roblox custom material leaves parts on the old name** (`fm_roblox_renamed_materialvariant_not_followed_by_parts`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: After a custom material (MaterialVariant) is renamed, parts that used it stop showing it, even though the material still exists under the new name.
  - Fix: Re-apply the custom material to the affected parts after renaming it. The parts keep the old name on purpose so Adaptive Materials can work.
  - Root cause: Parts store the custom material by name, and a rename does not rewrite those stored names, so the link breaks until the material is applied again.
  - Self-check (static): After any MaterialVariant rename, list parts whose MaterialVariant equals the old name. Pass when: No part still references the old material name, or each such part has been intentionally left for adaptive behavior.
  - Sources: https://create.roblox.com/docs/parts/materials

- **Setting TextureID does not override a Roblox mesh's PBR textures** (`fm_roblox_textureid_cannot_override_mesh_pbr`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A MeshPart keeps its imported PBR look after a new TextureID is set, so the texture change appears to be ignored.
  - Fix: If the mesh has PBR textures, change them through a SurfaceAppearance instead of TextureID. Also note that when both a SurfaceAppearance child and a MaterialVariant are set, only the SurfaceAppearance texture maps are applied, while other MaterialVariant settings such as physical properties still apply.
  - Root cause: TextureID is a single-texture path; imported PBR maps take precedence over it, and SurfaceAppearance maps take precedence over MaterialVariant maps.
  - Self-check (static): For each MeshPart with a SurfaceAppearance or PBR maps, check whether a script or property change relies on TextureID or MaterialVariant maps to change its look. Pass when: Texture changes on PBR meshes go through SurfaceAppearance, and no mesh expects MaterialVariant maps to win over a SurfaceAppearance child.
  - Sources: https://create.roblox.com/docs/parts/meshes

- **Roblox solid modeling fails on meshes that are not watertight** (`fm_roblox_solid_modeling_fails_on_open_mesh`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Union, subtract or other solid modeling calls fail, or produce broken results, when an input mesh has holes or is only a shell.
  - Fix: Make input meshes watertight (manifold) before the operation. Each edge must be shared by exactly two triangles. Toggle DoubleSided to see if the mesh is a shell; if it is and exact size does not matter, thicken it, for example with a Solidify modifier.
  - Root cause: Solid modeling needs a closed volume. An edge used by only one triangle is a hole, and a shell has no inside, so repair tools cannot decide what is inside.
  - Self-check (runtime): Before a solid modeling call, check that every input mesh is closed, and log failures together with the mesh name. Pass when: Every solid modeling input is watertight, and operations complete without errors.
  - Sources: https://create.roblox.com/docs/parts/solid-modeling

- **Roblox Atmosphere StartDistance does not affect legacy Lighting fog** (`fm_roblox_atmosphere_startdistance_ignored_by_legacy_fog`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Changing Atmosphere.StartDistance does nothing visible when the place still uses the legacy FogStart and FogEnd fog on Lighting.
  - Fix: Use an Atmosphere object under Lighting for StartDistance, or set the legacy FogStart and FogEnd instead. StartDistance only applies to an Atmosphere under Lighting.
  - Root cause: Atmosphere and legacy fog are separate systems, so a property of one does not drive the other.
  - Self-check (static): Check whether the place uses Atmosphere or legacy fog, and confirm the property being changed belongs to the active system. Pass when: The fog start distance that changes is the one belonging to the fog system in use.
  - Sources: https://create.roblox.com/docs/environment/atmosphere

- **Rojo builds drop Sound RollOffMinDistance and RollOffMaxDistance** (`fm_rojo_sound_rolloff_distances_never_serialize`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Sound roll-off distances set in a Rojo model file are missing from the built place, so sounds are heard at the wrong distances.
  - Fix: Do not rely on RollOffMinDistance and RollOffMaxDistance surviving a Rojo build or an XML model save; these properties do not serialize or deserialize. Set them from a script at runtime, and use TimeOfDay instead of ClockTime where ClockTime is lost the same way.
  - Root cause: Some Roblox properties are not part of the serialized model format, so any file-based round trip silently drops them regardless of the tool version.
  - Self-check (runtime): Build the place, open it, and compare Sound roll-off distances with the values in the model files. Pass when: Every sound has the intended roll-off distances at runtime.
  - Sources: https://github.com/rojo-rbx/rojo/issues/742

- **A-Frame probe light adds no light when envMap references a cubemap of image elements** (`fm_aframe_probe_light_fails_with_cubemap_element_reference`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: A probe light silently fails to load its cubemap and contributes nothing to the scene, on A-Frame 1.6.0 and later.
  - Fix: Update to a version with the fix from pull request 5735. Until then, list the six face URLs directly in envMap instead of referencing an a-cubemap, or give the a-cubemap child elements that each have a src attribute.
  - Root cause: Since an earlier change, cubemap faces can be HTML image elements, and the probe light did not use the path that handles those elements.
  - Self-check (runtime): Load a scene with a probe light whose envMap references an a-cubemap and check the console and the lighting. Pass when: The probe light loads its cubemap and lights the scene.
  - Sources: https://github.com/aframevr/aframe/issues/5734

- **A-Frame shadows do not render when castShadow is set as a bare attribute** (`fm_aframe_light_castshadow_attribute_written_outside_light`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: A scene set up for shadows shows none, even though castShadow is set to true on the light.
  - Fix: Set the property inside the light component, as light="castShadow: true", and also enable shadows on the objects with shadow="cast: true" or receive, and on the renderer with shadowMap enabled.
  - Root cause: Component properties must be written inside their component attribute; a bare HTML attribute is not read by the light component.
  - Self-check (static): Render the scene and check that shadow-casting objects produce shadows on receivers. Pass when: Shadows appear when the light, the objects and the renderer all enable them.
  - Sources: https://github.com/aframevr/aframe/issues/5617

- **Changing an A-Frame sky or image src leaves parts of the old texture** (`fm_aframe_changing_sky_src_mixes_old_and_new_texture`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: After changing the src of an a-sky or a-image on A-Frame 1.6, the new image does not fully replace the old one, and parts of both show.
  - Fix: Upgrade past A-Frame 1.6, where texture disposal fixes including pull request 5529 resolved it. If upgrading is not possible, clear the src before setting the new value so the old texture is disposed immediately.
  - Root cause: The old texture was not disposed correctly when the source changed, and the console can report that the texture is immutable.
  - Self-check (runtime): Change the sky src several times and capture the result. Pass when: Each change shows only the new image.
  - Sources: https://github.com/aframevr/aframe/issues/5557

- **A-Frame shares one video texture across materials so offsets cannot differ** (`fm_aframe_shared_video_texture_couples_material_offsets`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: Several entities use the same video as their material map, and changing a texture offset on one changes or fails to change the others independently.
  - Fix: Update to the A-Frame version fixed by pull request 5455, where textures can share the same source, including video sources, while keeping their own texture settings.
  - Root cause: A-Frame cached textures rather than sources, so materials whose initial properties matched shared one texture object, and later property changes were coupled.
  - Self-check (runtime): Show the same video on two entities with different offsets and change one offset. Pass when: Each entity keeps its own offset.
  - Sources: https://github.com/aframevr/aframe/issues/5441

- **A-Frame animation cannot switch a material src, and changing an img asset src is unsupported** (`fm_aframe_animation_cannot_change_material_src`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: Setting animation__src to change a sky texture does nothing, while setting src directly works.
  - Fix: Change textures by setting the src attribute to a new URL or a new image element. Do not change the src of img elements declared in a-assets. The animation component uses anime.js, which is meant for numeric properties, so use a timeout or a small component for a delayed switch.
  - Root cause: Textures are cached by their image element, and changing that element's src on the fly is not supported; animation only interpolates numeric values.
  - Self-check (runtime): Trigger the texture change and check the displayed texture. Pass when: The texture changes to the intended image.
  - Sources: https://github.com/aframevr/aframe/issues/5850

- **three.js cascaded shadows light receivers beyond the last cascade with a zero normal** (`fm_threejs_csm_zero_normal_beyond_last_cascade`; engine threejs; platforms web, vr; code type js_ts; game types any)
  - Symptom: With WebGPURenderer and CSMShadowNode, a large ground plane shows a straight band at maxFar, and the ground past it is darker on WebGPU or lighter on WebGL2.
  - Fix: Update to a three.js dev build that includes the fix from pull request 34643, which assigns the world normal outside the cascade branches. On older versions, a custom shadow setup can assign the normal before the cascade loop.
  - Root cause: A shader variable is assigned where it is first used; if that first use is inside a per-cascade branch, receivers outside every cascade never get the assignment and read zero.
  - Self-check (runtime): Render a ground plane that extends past maxFar and compare lighting on both sides of the boundary. Pass when: Lighting is continuous across maxFar on both backends.
  - Sources: https://github.com/mrdoob/three.js/issues/35805

- **three.js WebGL backend ignores a color clear after a draw with color writes off** (`fm_threejs_webgl_clear_ignored_after_colorwrite_false`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: After a depth-only pass with colorWrite false, the next color clear does nothing, and blended content can accumulate frame after frame.
  - Fix: Re-enable the color write mask before clearing, as the clear already does for depth and stencil. The WebGPU backend is not affected because its clear ignores write masks.
  - Root cause: A GL clear honors the color write mask, so a mask left disabled by the previous material masks out the clear.
  - Self-check (runtime): Draw with color writes disabled, clear to a known color, and read a pixel. Pass when: The pixel equals the clear color.
  - Sources: https://github.com/mrdoob/three.js/issues/34728

- **three.js sets a viewport one pixel larger than the drawing buffer** (`fm_threejs_viewport_one_pixel_larger_than_drawing_buffer`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: After resizing, the whole image is squashed by one row or column until something resets the render target.
  - Fix: Use sizes where size times pixel ratio does not round differently, or reset the render target to the canvas after resizing. setSize floors the drawing buffer size, while setViewport rounds the viewport, so a fractional part of .5 or more makes the viewport one pixel larger.
  - Root cause: Two code paths convert the same CSS size to pixels with different rounding.
  - Self-check (runtime): Resize with pixel ratios such as 0.5 and compare the GL viewport with the drawing buffer size. Pass when: The viewport matches the drawing buffer.
  - Sources: https://github.com/mrdoob/three.js/issues/36071

- **three.js WebGL backend never draws again after the context is restored** (`fm_threejs_webgl_backend_never_recovers_after_context_restore`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: After a WebGL context is lost and restored, WebGPURenderer on its WebGL backend stays blank.
  - Fix: Recreate the renderer on a new canvas after context loss. The backend listens for context loss but not restore, so the lost flag stays set and render returns early. Calling init again does nothing, and disposing the renderer loses the context on the same canvas again.
  - Root cause: Recovery needs a restore handler that clears the lost state; without it, every later render exits early.
  - Self-check (runtime): Force a context loss and restore, then check that frames are drawn. Pass when: Rendering resumes after the context is restored, or the app recreates the renderer.
  - Sources: https://github.com/mrdoob/three.js/issues/34682

- **WebGL texImage2D fails because the pixel buffer is smaller than the texture** (`fm_webgl_teximage2d_buffer_smaller_than_texture`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: Allocating a texture with texImage2D reports that the array buffer view is not big enough, and the texture is not created.
  - Fix: Pass null as the pixel data to allocate a zero-filled texture of the requested size, or pass a buffer that holds every pixel. A few bytes cannot fill a large texture.
  - Root cause: When pixel data is provided, texImage2D requires enough bytes for the width, height, format and type; null means allocate and zero the storage.
  - Self-check (runtime): Call gl.getError after texture allocation and check that supplied buffers have width times height times bytes per pixel. Pass when: No INVALID_OPERATION is raised and the texture has the requested size.
  - Sources: https://stackoverflow.com/questions/54276566, https://stackoverflow.com/a/54276828, Attribution: Stack Overflow question 54276566 by user8826104; answer 54276828 by 978057; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/54276566; content paraphrased under CC BY-SA 4.0

- **A second WebGL data texture is uploaded with the first texture's width** (`fm_webgl_second_data_texture_reuses_first_width`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: Uploading a second texture that stores mesh data warns that the upload needs more data than is available, and nothing is drawn.
  - Fix: Compute the width of each data texture from its own array length. Reusing the first texture's length variable asks for more or fewer texels than the second array holds.
  - Root cause: The width passed to texImage2D must match the number of elements in that texture's data.
  - Self-check (runtime): For each data texture upload, compare the width argument with the array length divided by components per texel. Pass when: Each upload width matches its own data length.
  - Sources: https://stackoverflow.com/questions/54667929, https://stackoverflow.com/a/54668970, Attribution: Stack Overflow question 54667929 by 10466167; answer 54668970 by 10466167; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/54667929; content paraphrased under CC BY-SA 4.0

- **WebGL2 texelFetch on an R8 texture returns 0 to 1 instead of 0 to 255** (`fm_webgl2_r8_texelfetch_returns_normalized_values`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: Data stored in an R8 texture comes back as small fractions, so lookups used as table values are wrong.
  - Fix: Multiply the fetched value by 255 to recover the stored byte. R8, RGB8 and RGBA8 are unsigned normalized formats, so the shader sees 0.0 to 1.0.
  - Root cause: Normalized formats map the smallest stored value to 0.0 and the largest to 1.0 when sampled.
  - Self-check (runtime): Fetch known stored bytes and compare the shader result after scaling. Pass when: Recovered values equal the stored bytes.
  - Sources: https://stackoverflow.com/questions/55713667, https://stackoverflow.com/a/55713868, Attribution: Stack Overflow question 55713667 by 881481; answer 55713868 by 5577765; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/55713667; content paraphrased under CC BY-SA 4.0

- **WebGL geometry shows artifacts on Android because of mediump precision** (`fm_webgl_android_mediump_precision_artifacts`; engine webgl; platforms web, mobile; code type js_ts; game types any)
  - Symptom: The same WebGL scene renders correctly on desktop Chrome but shows artifacts on Chrome for Android.
  - Fix: Use highp float precision in the shader. Precision qualifiers only differ on OpenGL ES platforms, which mobile WebGL typically uses; on desktop they map to the same precision. For performance, query getShaderPrecisionFormat and use the lowest precision that is enough.
  - Root cause: mediump has less precision on many mobile GPUs, so calculations that are fine on desktop lose accuracy on phones.
  - Self-check (runtime): Render the scene on an Android device or emulator and compare with desktop. Pass when: The mobile render matches the desktop render.
  - Sources: https://stackoverflow.com/questions/57619576, https://stackoverflow.com/a/57642253, Attribution: Stack Overflow question 57619576 by 2839397; answer 57642253 by 2839397; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/57619576; content paraphrased under CC BY-SA 4.0

- **Creating a WebGL2 RG8UI texture fails when the format is RG** (`fm_webgl2_rg8ui_texture_needs_rg_integer_format`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: Creating a texture with internal format RG8UI fails, and Firefox warns about a mismatched internal format and format.
  - Fix: Use RG_INTEGER as the format for an integer internal format such as RG8UI, with UNSIGNED_BYTE. An integer internal format requires an integer format.
  - Root cause: The format argument describes the client data and must agree with whether the internal format is integer or normalized.
  - Self-check (runtime): Create the texture and check gl.getError. Pass when: Texture creation succeeds with no error.
  - Sources: https://stackoverflow.com/questions/61992173, https://stackoverflow.com/a/61992289, Attribution: Stack Overflow question 61992173 by 52239; answer 61992289 by 5577765; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/61992173; content paraphrased under CC BY-SA 4.0

- **A WebGL2 std140 uniform block with one float is rejected when the buffer is 4 bytes** (`fm_webgl2_std140_uniform_block_smaller_than_16_bytes`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: Adding a std140 uniform block makes drawing fail because the uniform buffer range is not large enough.
  - Fix: Allocate the uniform buffer as 16 bytes for a block that holds a single float, because std140 rounds the block size up. Also respect the uniform buffer offset alignment when binding a range.
  - Root cause: std140 layout pads members and blocks to alignment boundaries, so the GPU-side size is larger than the sum of the member sizes.
  - Self-check (runtime): Compare each bound uniform buffer range with the std140 size of its block. Pass when: Every bound range is at least the std140 block size, and draws raise no uniform buffer error.
  - Sources: https://stackoverflow.com/questions/64625090, https://stackoverflow.com/a/64628008, Attribution: Stack Overflow question 64625090 by 11914177; answer 64628008 by user128511; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/64625090; content paraphrased under CC BY-SA 4.0

- **Default premultiplied alpha changes 16-bit image data drawn to a WebGL canvas** (`fm_webgl2_premultiplied_alpha_corrupts_16bit_png_data`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: High-precision image data displayed through WebGL2 comes out altered because the canvas alpha is premultiplied by default.
  - Fix: Create the WebGL2 context with premultipliedAlpha set to false when the canvas stores data rather than display colors.
  - Root cause: A premultiplied canvas composites color with alpha, which changes stored values that use alpha as data.
  - Self-check (runtime): Write known 16-bit values and read the displayed canvas pixels back. Pass when: Displayed values match the written data.
  - Sources: https://stackoverflow.com/questions/63681886, https://stackoverflow.com/a/63685226, Attribution: Stack Overflow question 63681886 by 1469613; answer 63685226 by 978057; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/63681886; content paraphrased under CC BY-SA 4.0

- **iOS glReadPixels returns zeros when asked for BGRA** (`fm_ios_glreadpixels_bgra_returns_zeros`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: Reading pixels from an off-screen framebuffer on iOS always returns zeros when the format is BGRA.
  - Fix: Read with GL_RGBA instead of GL_BGRA_EXT. iOS does not support converting RGBA to BGRA in glReadPixels. Check glGetError after the read.
  - Root cause: The requested read format must be one the implementation supports; an unsupported conversion can leave the destination unchanged.
  - Self-check (runtime): Read a framebuffer with known colors using RGBA and check the values are not all zero. Pass when: Read pixels match the rendered colors.
  - Sources: https://stackoverflow.com/questions/6880487, https://stackoverflow.com/a/6886159, Attribution: Stack Overflow question 6880487 by 575423; answer 6886159 by 575423; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/6880487; content paraphrased under CC BY-SA 3.0

- **iOS camera frames upload skewed because rows are padded** (`fm_ios_camera_pixel_buffer_row_padding_skews_texture`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: Camera frames look wrong on one iPhone model but not another, because the pixel buffer has extra bytes at the end of each row.
  - Fix: Compare bytes per row with width times 4. If there is padding, allocate the texture with null data and upload each row with glTexSubImage2D, advancing the source pointer by the padded row stride. Desktop OpenGL can account for row padding, but OpenGL ES cannot.
  - Root cause: A single upload assumes tightly packed rows, so padding bytes shift every following row.
  - Self-check (runtime): Log bytes per row for each capture preset and compare with width times bytes per pixel. Pass when: Textures are uploaded with the correct row stride and show no skew.
  - Sources: https://stackoverflow.com/questions/6540710, https://stackoverflow.com/a/7953253, Attribution: Stack Overflow question 6540710 by 85271; answer 7953253 by 148390; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/6540710; content paraphrased under CC BY-SA 3.0

- **iPad vertex shader texture lookup returns zero unless the fragment shader references the texture** (`fm_ios_vertex_texture_lookup_returns_zero_without_fragment_reference`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: A vertex shader texture lookup works in the simulator but returns zero on the iPad.
  - Fix: Reference the same sampler in the fragment shader, even if the result is unused, so the device keeps the texture available to the vertex stage.
  - Root cause: On that device, a texture sampled only in the vertex shader was not bound for that stage unless the fragment shader also referenced it.
  - Self-check (runtime): Run the vertex texture lookup on the device and compare with the simulator. Pass when: The device lookup returns the texture values.
  - Sources: https://stackoverflow.com/questions/4187784, https://stackoverflow.com/a/6754705, Attribution: Stack Overflow question 4187784 by 348459; answer 6754705 by 722249; licensed CC BY-SA 2.5; https://stackoverflow.com/questions/4187784; content paraphrased under CC BY-SA 2.5

- **MonoGame spritesheet animation jitters on iOS** (`fm_monogame_ios_spritesheet_jitter_non_power_of_two`; engine monogame; platforms mobile; code type csharp; game types any)
  - Symptom: Spritesheet animation is steady on Windows and Android but shakes on iOS.
  - Fix: Use power-of-two texture sizes for the spritesheet. If sprites are not scaled, nearest-neighbor sampling can also reduce small jitter, but keep at least one transparent pixel of padding between sprites so edges do not sample a neighbor.
  - Root cause: Non-power-of-two textures can be sampled with less predictable precision, and iOS may not resize them the way other drivers do.
  - Self-check (runtime): Play the animation on iOS and compare sprite positions frame to frame with the desktop build. Pass when: The animation is steady on iOS.
  - Sources: https://github.com/MonoGame/MonoGame/issues/7516

- **MonoGame Color.ToHSV and ToHSL return the wrong hue for some colors** (`fm_monogame_color_tohsv_wrong_hue_for_mid_range`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: Converting a color to HSV or HSL and back gives a different hue for hues in the middle of the range.
  - Fix: Update to a MonoGame version that includes the fix from pull request 9638. On affected versions, hues from 181 to 235 came back 123 too high, and hues from 236 to 299 came back 236 too low.
  - Root cause: The hue conversion used the wrong sector offset for part of the hue range.
  - Self-check (runtime): Round-trip hues from 0 to 360 through FromHSV and ToHSV. Pass when: Each hue returns within about 1 degree.
  - Sources: https://github.com/MonoGame/MonoGame/issues/9633

- **MonoGame Vulkan reads normalized short vertex data as raw integers** (`fm_monogame_vulkan_normalized_short_read_as_integer`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: On DesktopVK, vertex colors packed as NormalizedShort2 or NormalizedShort4 arrive as raw values such as 32767 instead of 0 to 1, so the mesh renders white or black.
  - Fix: Update to a version that includes pull request 9464, which maps these formats to SNORM instead of SSCALED. Until then, divide by 32767 in the shader.
  - Root cause: SSCALED converts the integer to a float without normalizing it, while SNORM maps the integer range to -1 to 1 or 0 to 1.
  - Self-check (runtime): Draw a quad with known normalized short colors on Vulkan and compare with DesktopGL or DirectX. Pass when: The Vulkan result matches the other backends.
  - Sources: https://github.com/MonoGame/MonoGame/issues/9457

- **MonoGame WindowsDX 3.8.6 throws E_NOINTERFACE when loading a song** (`fm_monogame_windowsdx_386_song_load_enointerface`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: After updating WindowsDX to 3.8.6, Content.Load<Song> throws E_NOINTERFACE before playback.
  - Fix: Pin both MonoGame.Framework.WindowsDX and MonoGame.Content.Builder.Task to 3.8.5.1 until a fixed release is available. A floating 3.8.* reference can pick up 3.8.6.
  - Root cause: The 3.8.6 path queried the COM interface through the managed wrapper instead of the native pointer, so the media source interface was not found.
  - Self-check (runtime): Load each song in the WindowsDX build and check for exceptions. Pass when: Every song loads and plays.
  - Sources: https://github.com/MonoGame/MonoGame/issues/9577

- **A MonoGame lighting mask stretches into an ellipse because render targets differ in size** (`fm_monogame_light_mask_stretched_by_mismatched_render_targets`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: A circular lighting mask is stretched when combined with the scene in a pixel shader.
  - Fix: Make the scene render target and the light render target the same size. In the reported case the main target was twice as tall as the lights target, so the shader stretched the light texture.
  - Root cause: Sampling two targets with the same texture coordinates stretches the smaller one to the larger one's shape.
  - Self-check (runtime): Compare the width and height of every render target sampled together. Pass when: Render targets sampled together have matching sizes, and circles stay circular.
  - Sources: https://gamedev.stackexchange.com/q/136316, Attribution: Game Development Stack Exchange question 136316, answer 136477; licensed CC BY-SA; content paraphrased

- **PixiJS Graphics fills inherit a stale alpha after Color.setAlpha** (`fm_pixijs_color_setalpha_leaves_stale_alpha`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: A Graphics fill that should be opaque white is drawn with the wrong alpha.
  - Fix: Update to a PixiJS version that includes the fix from pull request 11924. setAlpha changed the alpha component without clearing the cached color value, so a later setValue with the same numeric color skipped normalization and kept the old alpha.
  - Root cause: A cache keyed on the numeric color does not notice an alpha change unless the alpha setter invalidates it.
  - Self-check (runtime): Render text or other code that changes shared color alpha, then fill a shape with an opaque color. Pass when: The fill uses the requested alpha.
  - Sources: https://github.com/pixijs/pixijs/issues/11918

### Wave 28 challenge nodes (24)

Added by Wave 28 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Solid modeling results that are MeshParts texture faces from the other parts at UV (0, 0)** (`fm_roblox_solid_modeling_meshpart_faces_use_uv_zero`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: After a solid modeling operation returns a MeshPart, faces that came from the other input parts show one unexpected texture color.
  - Fix: Make sure pixel (0, 0) of the texture is a reasonable color, because faces originating from the other parts are given UVs of (0, 0). PartOperation results are boxmapped instead.
  - Root cause: Roblox has no multi-material support for these results, so the main part's UVs are kept and the other parts' faces collapse to the single texel at (0, 0).
  - Self-check (runtime): Render solid-modeled MeshParts and compare the color of faces that came from secondary parts with the texture's (0, 0) pixel. Pass when: Secondary-part faces show the intended color, meaning the (0, 0) texel is acceptable.
  - Sources: https://create.roblox.com/docs/parts/solid-modeling

- **Roblox skybox orientation does not rotate mirror reflections, celestial bodies or clouds** (`fm_roblox_skybox_orientation_not_in_mirror_reflections_or_per_viewport`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: After rotating the skybox, the sky seen in a mirror reflection is not rotated, celestial bodies stay put, and a Sky in a ViewportFrame cannot have its own angle.
  - Fix: Treat these as intentional limits: reflected sky views are not rotated, only skybox surfaces rotate, celestial bodies and dynamic clouds are unaffected, and a ViewportFrame uses the global SkyboxOrientation. Use modulo on animated angles to avoid precision issues over long runs.
  - Root cause: Skybox orientation is a low-cost effect applied to the skybox surfaces only, not to reflections, celestial bodies, clouds or per-viewport copies.
  - Self-check (runtime): Rotate the skybox and capture the sky, a mirror reflection, the celestial bodies, clouds and a ViewportFrame sky. Pass when: Only the skybox surfaces rotate, and any mismatch is a documented limitation rather than a bug.
  - Sources: https://create.roblox.com/docs/environment/skybox

- **Roblox normal maps must be OpenGL tangent-space format** (`fm_roblox_normal_maps_must_be_opengl_tangent_space`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A normal map authored in DirectX convention lights bumps inverted, with dents looking raised or lighting coming from the wrong side.
  - Fix: Export normal maps as OpenGL format tangent space. Roblox only supports OpenGL format tangent space normal maps.
  - Root cause: DirectX and OpenGL tangent-space normal maps store the green channel in opposite directions, so a DirectX map flips the vertical normal component.
  - Self-check (runtime): Check each normal map's convention metadata or green channel against a known OpenGL reference, and inspect a lit test sphere. Pass when: Every normal map is OpenGL tangent space and bumps light in the expected direction.
  - Sources: https://create.roblox.com/docs/art/modeling/texture-specifications, https://create.roblox.com/docs/art/modeling/surface-appearance

- **Semi-transparent Roblox alpha blending needs MeshPart Transparency of at least 0.02** (`fm_roblox_semitransparent_alpha_needs_meshpart_transparency_002`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A SurfaceAppearance in Transparency alpha mode shows harsh or poor blending on semi-transparent surfaces such as dirty glass or soft-edged feathers.
  - Fix: When alpha adds detail to semi-transparent objects or smooth transparency gradients, set MeshPart.Transparency to at least 0.02. Keep it at 0 for hard-edged cutouts such as foliage, lace and netting, which then get depth-based occlusion.
  - Root cause: Transparency alpha mode behaves differently at Transparency 0 versus at least 0.02; small values such as 0.01 can still trigger the opaque behavior because of numerical precision.
  - Self-check (runtime): For each MeshPart using Transparency alpha mode, classify the alpha use and read MeshPart.Transparency. Pass when: Cutout meshes have Transparency 0, and semi-transparent blended meshes have Transparency of at least 0.02.
  - Sources: https://create.roblox.com/docs/art/modeling/surface-appearance

- **three.js UnrealBloomPass spreads a NaN into a large black rectangle** (`fm_threejs_bloom_spreads_nan_into_black_rectangles`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: A large hard-edged black region appears in the frame when bloom is enabled, and disappears when bloom is disabled.
  - Fix: Find and fix the shader, division by zero, normalize of zero, or uniform that produces the non-finite value. Bloom does not sanitize NaN: the high-pass passes it through, the blur chain spreads it, and the additive blend writes it back. Disabling the bloom pass restores the frame immediately because the corruption is per frame.
  - Root cause: Blur spreads each bad sample across its kernel, and several blur levels widen that into a rectangle whose size depends on the source position and resolution.
  - Self-check (runtime): Disable bloom and check whether the black region disappears; scan shader outputs for non-finite values. Pass when: No shader writes non-finite color, and the frame has no black bloom region.
  - Sources: https://github.com/mrdoob/three.js/issues/35923

- **three.js world-unit lines vanish when an endpoint crosses the camera plane** (`fm_threejs_world_units_line_vanishes_behind_camera`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: A Line2 or LineSegments2 segment with worldUnits disappears entirely when one endpoint goes behind the camera, instead of being clipped.
  - Fix: Avoid world-unit lines wider than the near distance in scenes with a very small near plane, or update when a fix lands. A proposed clamp was rejected because it changed visible line geometry.
  - Root cause: Expanding a line by its world width can push vertices behind the camera, where clipping behavior is driver-dependent and the segment can be dropped.
  - Self-check (runtime): Orbit so a line endpoint crosses the camera plane and check the segment stays visible up to the near plane. Pass when: The segment is clipped at the near plane rather than disappearing.
  - Sources: https://github.com/mrdoob/three.js/issues/35137

- **three.js WebGL backend reads 3D render target pixels as all zeros** (`fm_threejs_webgl_3d_texture_readback_returns_zeros`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: Reading pixels from a 3D render target returns all zeros on the WebGL backend, with no warning, while WebGPU returns the correct data.
  - Fix: Do not treat a zero readback as proof that the 3D slice was not rendered; sampling the slice in a shader is correct on WebGL. The readback binds 3D and array textures as 2D and ignores the slice index except for cube maps.
  - Root cause: The two backends interpret the face index differently: WebGPU uses it as the slice, while the WebGL readback only uses it for cube maps.
  - Self-check (runtime): Read back a 3D slice and compare it with a shader sample of the same slice. Pass when: Readback matches the shader sample.
  - Sources: https://github.com/mrdoob/three.js/issues/34118

- **three.js binds a Uint8Array integer attribute as float and the draw fails** (`fm_threejs_uint8_integer_attribute_bound_as_float`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: On the WebGL backend, a node material that reads a non-normalized Uint8Array attribute as an integer fails the draw with an invalid operation.
  - Fix: Match the attribute pointer to the shader input: an integer input needs an integer attribute pointer, and a signed integer input needs a signed type. Setting the attribute GPU type to an integer type makes three.js use an unsigned integer input with an integer pointer.
  - Root cause: The backend chose a float attribute pointer for byte data even though the generated shader declared an integer input.
  - Self-check (runtime): Draw with byte attributes read as integers and check for GL errors. Pass when: The draw succeeds and integer attributes have the expected values.
  - Sources: https://github.com/mrdoob/three.js/issues/35488

- **An iOS cubemap shows a red tint because bitmap bytes are in the wrong order** (`fm_ios_cubemap_red_tint_from_premultiplied_first`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: A cubemap loaded into an iOS OpenGL app appears with a red tone.
  - Fix: Create the bitmap context with premultiplied alpha last instead of premultiplied first, so the channel order matches what the texture upload expects.
  - Root cause: Premultiplied first stores alpha before the color channels, which shifts red, green and blue when the data is uploaded as if color came first.
  - Self-check (runtime): Load a cubemap with known colors and compare the rendered colors. Pass when: The cubemap shows its original colors.
  - Sources: https://stackoverflow.com/questions/7986153, https://stackoverflow.com/a/9380820, Attribution: Stack Overflow question 7986153 by 739912; answer 9380820 by 1223783; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/7986153; content paraphrased under CC BY-SA 3.0

- **WebGL2 integer textures stay incomplete unless the magnification filter is also NEAREST** (`fm_webgl2_integer_texture_incomplete_without_nearest_mag_filter`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: A WebGL2 texture with an integer internal format such as R8UI returns wrong values or fails to sample, while R8 works.
  - Fix: Set both the minification and magnification filters to NEAREST. Integer formats cannot be filtered, and the default magnification filter is linear, so setting only the minification filter leaves the texture incomplete.
  - Root cause: Integer texel values cannot be interpolated, so an integer texture is incomplete whenever either filter is not NEAREST.
  - Self-check (runtime): Create each integer texture and check TEXTURE_MAG_FILTER and TEXTURE_MIN_FILTER, then sample a known texel. Pass when: Both filters are NEAREST and the sampled value matches the stored integer.
  - Sources: https://stackoverflow.com/questions/73364592, https://stackoverflow.com/a/73377098, Attribution: Stack Overflow question 73364592 by 19770040; answer 73377098 by 5577765; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/73364592; content paraphrased

- **Switching a WebGL2 metaball framebuffer to float reveals negative alpha outside each circle** (`fm_webgl2_float_render_target_reveals_negative_metaball_alpha`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: Metaballs blended into an 8-bit framebuffer look fine, but after moving to a floating-point target, artifacts appear where circles overlap.
  - Fix: Discard fragments where the circle value is at or below 0, or clamp it so it never goes below 0. Use a float target such as RGBA32F with EXT_color_buffer_float, or RGBA16F with the half-float extensions on mobile, and check that the extensions exist.
  - Root cause: The circle calculation produces alpha below 0 outside the circle but inside its quad. An 8-bit target clipped that to 0, while a float target stores the negative values, which then subtract from other circles.
  - Self-check (runtime): Render overlapping metaballs into the float target and scan the stored values for negatives before the threshold pass. Pass when: No stored metaball value is negative, and overlaps blend smoothly.
  - Sources: https://stackoverflow.com/questions/65540250, https://stackoverflow.com/a/65542104, Attribution: Stack Overflow question 65540250 by 1777688; answer 65542104 by user128511; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/65540250; content paraphrased

- **A WebGL2 arrayed fragment output writes to multiple render targets, not channels** (`fm_webgl2_arrayed_fragment_output_writes_multiple_targets`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: A fragment shader declares an integer array output and renders into a two-channel integer texture, but the second array element is not written to the second channel.
  - Fix: Use a vector output such as ivec2 for one render target with two channels. An arrayed output such as out int[2] sends each element to a separate render target.
  - Root cause: Arrayed fragment outputs map to multiple render targets, one per element, so the second element goes to a second attachment rather than the second channel.
  - Self-check (runtime): Inspect fragment output declarations and compare them with the number of bound color attachments and channels read back. Pass when: Each multi-channel target is written by a vector output, and array outputs are used only with matching multiple render targets.
  - Sources: https://stackoverflow.com/questions/65659101, https://stackoverflow.com/a/65659263, Attribution: Stack Overflow question 65659101 by 52239; answer 65659263 by 736162; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/65659101; content paraphrased

- **Uploading a signed 16-bit WebGL2 texture fails unless the format is RED_INTEGER** (`fm_webgl2_signed_integer_texture_needs_red_integer_format`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: Creating an R16I texture with format RED and type SHORT raises a WebGL error.
  - Fix: For integer internal formats, pass the matching integer format, such as RED_INTEGER instead of RED, with type SHORT.
  - Root cause: Integer textures require the _INTEGER form of the format argument; the plain format describes normalized or float data.
  - Self-check (runtime): Static scan of texImage2D calls whose internal format is an integer format, checking the format argument ends in _INTEGER. Pass when: Every integer texture upload uses an integer format argument and raises no GL error.
  - Sources: https://stackoverflow.com/questions/70310013, https://stackoverflow.com/a/70310032, Attribution: Stack Overflow question 70310013 by 8190847; answer 70310032 by 5577765; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/70310013; content paraphrased

- **An iOS OpenGL ES layer stays opaque unless the layer and clear color allow transparency** (`fm_ios_opengl_layer_not_transparent_without_rgba8_and_clear_alpha`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: The background behind an OpenGL ES view cannot be seen, even when the scene is meant to be transparent.
  - Fix: Set the CAEAGLLayer opaque property to NO, use a color format that supports transparency such as kEAGLColorFormatRGBA8 rather than RGB565, and clear with a transparent color and alpha.
  - Root cause: The layer is opaque by default, and a format without alpha cannot store transparency, so the content behind it is hidden.
  - Self-check (runtime): Place a colored view behind the GL view and capture the screen. Pass when: The view behind shows through the transparent parts of the GL layer.
  - Sources: https://stackoverflow.com/questions/3193607, https://stackoverflow.com/a/4456862, Attribution: Stack Overflow question 3193607 by 371034; answer 4456862 by 338468; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/3193607; content paraphrased

- **iOS OpenGL ES color picking flashes the unique selection colors on screen** (`fm_ios_color_picking_shows_selection_colors_when_presented`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: Color picking draws objects in unique colors, and those colors appear on screen instead of the normal render.
  - Fix: Do not present the renderbuffer when rendering in selection mode. Draw the unique colors with dithering and lighting disabled, read the pixel, and present only the normal render.
  - Root cause: Presenting the selection renderbuffer displays the offscreen picking colors; skipping the present keeps them offscreen.
  - Self-check (runtime): Tap objects and capture frames during selection renders. Pass when: No frame shows the selection colors, and the picked object matches the tapped one.
  - Sources: https://stackoverflow.com/questions/3652692, https://stackoverflow.com/a/3657673, Attribution: Stack Overflow question 3652692 by 268669; answer 3657673 by 268669; licensed CC BY-SA 2.5; https://stackoverflow.com/questions/3652692; content paraphrased

- **SpriteKit loads atlases for every device size into memory** (`fm_ios_spritekit_loads_all_device_size_atlases`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: An animation atlas built for several screen resolutions uses far more memory than the current device needs.
  - Fix: Create separate atlases, one per screen resolution, and load only the atlas for the current device or screen resolution during initialization.
  - Root cause: A single atlas that contains every resolution variant loads all of those images even though only one variant is displayed.
  - Self-check (runtime): Measure texture memory on each device class and list loaded atlases. Pass when: Only the atlas matching the device resolution is loaded.
  - Sources: https://stackoverflow.com/questions/25206688, https://stackoverflow.com/a/38696492, Attribution: Stack Overflow question 25206688 by 271440; answer 38696492 by 6653924; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/25206688; content paraphrased

- **Compressed sprite sheet file size does not predict iOS texture memory** (`fm_ios_sprite_sheet_memory_depends_on_pixels_not_file_size`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: A sprite sheet PNG is small on disk, but loading it uses a large amount of memory and can trigger memory warnings.
  - Fix: Estimate memory from pixel dimensions, typically 32 bits per pixel, not from the compressed file size. Split sheets and load them just in time, and measure on a device with the texture cache dump rather than trusting the simulator.
  - Root cause: Textures are decompressed in memory, so every pixel costs its full pixel size regardless of PNG compression.
  - Self-check (runtime): For each loaded sheet, compute width times height times 4 bytes and compare with the device texture memory report. Pass when: Measured texture memory stays within budget on a device build.
  - Sources: https://stackoverflow.com/questions/20827610, https://stackoverflow.com/a/20827950, Attribution: Stack Overflow question 20827610 by 559301; answer 20827950 by 915467; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/20827610; content paraphrased

- **Mirroring a WebXR headset view to the page canvas fails when resolutions differ and antialiasing is on** (`fm_webxr_spectator_mirror_needs_antialias_false_for_different_resolutions`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: A spectator view of the immersive WebXR frame on the browser canvas is blank or fails when the canvas and headset views have different resolutions.
  - Fix: Attach the canvas to the page, create the context with xrCompatible and antialias false, render the immersive frame, then copy that view into a spectator framebuffer and draw it to the canvas before the XR frame ends.
  - Root cause: A multisampled default framebuffer cannot be copied directly to a canvas of a different resolution, so the spectator blit needs antialiasing disabled.
  - Self-check (runtime): Run an immersive session with a canvas size different from the headset view and capture the page canvas. Pass when: The page canvas shows the headset view without GL errors.
  - Sources: https://stackoverflow.com/questions/67487066, https://stackoverflow.com/a/67487067, Attribution: Stack Overflow question 67487066 by 1572632; answer 67487067 by 1572632; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/67487066; content paraphrased

- **three.js skinned meshes with large skeletons fail to link on the WebGL2 backend** (`fm_threejs_large_skeleton_exceeds_webgl2_uniform_block`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: A skinned model disappears on the WebGL2 backend of WebGPURenderer, with a program log saying the uniform block exceeds GL_MAX_UNIFORM_BLOCK_SIZE.
  - Fix: Keep skeletons within the uniform block limit on the WebGL2 backend, which is 256 bones at the 16 KB the spec guarantees, or use the WebGPU backend, which rendered the model. There is no bone texture fallback in the reported version.
  - Root cause: The WebGL2 backend stores bone matrices in a uniform block, so skeletons larger than the block size fail to link.
  - Self-check (runtime): Load each skinned model on the WebGL2 backend and compare its bone count with GL_MAX_UNIFORM_BLOCK_SIZE divided by 64. Pass when: Every skinned mesh links and renders on the WebGL2 backend.
  - Sources: https://github.com/mrdoob/three.js/issues/34196

- **A moving three.js SkinnedMesh reports twice its velocity in attached bind mode** (`fm_threejs_skinned_mesh_velocity_doubled_in_attached_bind_mode`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: Motion blur and temporal antialiasing smear a moving skinned character twice as far as it moved.
  - Fix: For an attached skinned mesh, use the current model world matrix for the previous position in the velocity calculation, because the previous bone matrices already include the mesh movement. Update to a version that includes the fix when available.
  - Root cause: The previous position is skinned with the previous bone matrices but the current inverse bind matrix, which in attached mode is the inverse of the current world matrix, and the previous model world matrix is then applied again, counting the movement twice.
  - Self-check (runtime): Move a plain Mesh and a one-bone SkinnedMesh at the same speed and compare velocity output with screen movement. Pass when: The skinned mesh velocity ratio is about 1.0, matching the plain mesh.
  - Sources: https://github.com/mrdoob/three.js/issues/35880

- **WebGL programs conflict when attribute arrays from another program stay enabled** (`fm_webgl_attribute_arrays_left_enabled_conflict_between_programs`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: Switching between shader programs that use different numbers of attributes draws incorrectly or fails.
  - Fix: Before each draw, enable only the attribute arrays used by the current program and disable the others. A wrapper can store the highest attribute used by each program and enable or disable arrays when the program changes.
  - Root cause: useProgram only selects the program for the next draw. Enabled vertex attribute arrays are global state, so arrays enabled for a previous program remain enabled.
  - Self-check (runtime): Draw with alternating programs that use different attribute counts and check GL errors and output. Pass when: Each draw has only the current program's attribute arrays enabled.
  - Sources: https://stackoverflow.com/questions/9705771, https://stackoverflow.com/a/9719296, Attribution: Stack Overflow question 9705771 by 72030; answer 9719296 by 1259033; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/9705771; content paraphrased

- **Setting a WebGL uniform fails when another program is active** (`fm_webgl_uniform_set_while_other_program_is_active`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: A uniform call reports INVALID_OPERATION because the location is not for the current program.
  - Fix: Call useProgram with the program that owns the uniform location before setting the uniform. Uniform values are stored per program, so they do not need to be set again every time the program is switched.
  - Root cause: Uniform locations belong to one program, and setting a uniform applies to the currently active program.
  - Self-check (runtime): Trace uniform calls and check the active program matches the program the location came from. Pass when: Every uniform set happens while its owning program is active.
  - Sources: https://stackoverflow.com/questions/14413713, https://stackoverflow.com/a/14416423, Attribution: Stack Overflow question 14413713 by 170448; answer 14416423 by 99692; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/14413713; content paraphrased

- **Fully transparent WebGL texels can still write depth and hide later geometry** (`fm_webgl_transparent_texels_still_write_depth`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: Transparent parts of a textured quad hide objects behind them.
  - Fix: Discard fragments whose texture alpha is below a threshold, such as 0.5, so those fragments do not write color or depth.
  - Root cause: A fragment with zero alpha is still a fragment, so it can update the depth buffer unless it is discarded.
  - Self-check (runtime): Render a transparent cutout in front of another object and check the object behind remains visible. Pass when: Transparent texels do not occlude geometry behind them.
  - Sources: https://stackoverflow.com/questions/12335284, https://stackoverflow.com/a/12335384, Attribution: Stack Overflow question 12335284 by 167531; answer 12335384 by 167531; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/12335284; content paraphrased

- **Interleaved WebGL byte colors render wrong because of stride or normalization** (`fm_webgl_interleaved_byte_colors_wrong_stride_or_not_normalized`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: Vertex colors stored as bytes in an interleaved buffer appear wrong.
  - Fix: Set the stride to the full vertex size in bytes, and pass normalized unsigned bytes so values from 0 to 255 are scaled to 0 to 1 in the shader. The four color bytes can be one vec4 attribute.
  - Root cause: The stride is the distance between consecutive vertices, and unnormalized byte attributes are not scaled into the 0 to 1 color range.
  - Self-check (runtime): Check each attribute pointer's stride against the interleaved layout and whether byte colors are normalized. Pass when: Colors match the source bytes and vertex positions are correct.
  - Sources: https://stackoverflow.com/questions/7201826, https://stackoverflow.com/a/7201981, Attribution: Stack Overflow question 7201826 by 913630; answer 7201981 by 734069; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/7201826; content paraphrased

### Wave 29 challenge nodes (36)

Added by Wave 29 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Roblox SurfaceAppearance properties generally cannot be changed by scripts during play** (`fm_roblox_surfaceappearance_properties_not_scriptable_at_runtime`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A script that tries to swap or edit SurfaceAppearance maps at runtime does not change the rendered material as expected.
  - Fix: Do not rely on changing SurfaceAppearance properties from scripts during a game. The engine pre-processes these graphics, so plan material variants ahead of time, for example by preparing separate meshes or appearances before play.
  - Root cause: SurfaceAppearance needs pre-processing before display, so its properties are generally not modifiable by scripts while the game runs.
  - Self-check (runtime): Static scan for scripts that assign SurfaceAppearance properties, and a play test that checks the intended material is visible without a runtime edit. Pass when: No gameplay path depends on a runtime SurfaceAppearance property change.
  - Sources: https://create.roblox.com/docs/art/modeling/surface-appearance

- **three.js copyFramebufferToTexture can copy into a texture on another unit** (`fm_threejs_copy_framebuffer_uses_wrong_texture_unit`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: A framebuffer copy writes into the wrong texture, and WebGL reports an invalid copy operation, depending on texture state left by earlier draws.
  - Fix: Activate texture unit 0 before the copy, because the copy targets the active unit directly. An isolated first-copy test can pass because no earlier draw changed the active unit.
  - Root cause: If the destination is already cached on unit zero, the renderer may skip activating that unit, while another unit is still active.
  - Self-check (runtime): Copy a framebuffer after drawing materials that leave a different texture unit active, and check the destination and other bound textures. Pass when: The copy lands in the intended texture and other textures are unchanged.
  - Sources: https://github.com/mrdoob/three.js/issues/35426

- **three.js WebGL framebuffer cache can skip a required read binding** (`fm_threejs_framebuffer_cache_skips_read_binding`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: A later read from a framebuffer reads the wrong framebuffer because the state cache thinks the read binding is already correct.
  - Fix: Update the state cache so a FRAMEBUFFER bind also records the read binding, and so a FRAMEBUFFER request is not skipped when the cached read binding differs. Binding FRAMEBUFFER changes both the read and draw bindings.
  - Root cause: A cache that tracks only the binding it was asked for misses side effects: binding the combined FRAMEBUFFER target changes the read binding too.
  - Self-check (runtime): Replay bind sequences that mix FRAMEBUFFER, READ_FRAMEBUFFER and DRAW_FRAMEBUFFER and compare cached bindings with actual GL bindings. Pass when: The actual read and draw bindings always match what was requested.
  - Sources: https://github.com/mrdoob/three.js/issues/35427

- **three.js WebGL backend attaches a single-layer array render target as a 2D texture** (`fm_threejs_single_layer_array_target_wrong_attachment`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: Rendering into layer 0 of a one-layer array render target fails on the WebGL backend of WebGPURenderer.
  - Fix: Classify array render targets by texture type, not by depth greater than 1, so a single-layer array uses a layered framebuffer attachment. As a workaround, allocate two layers, which wastes one layer.
  - Root cause: The texture is allocated as a 2D array even with one layer, but framebuffer setup treated depth of 1 as a regular 2D target.
  - Self-check (runtime): Render into layer 0 of a one-layer array target and sample it. Pass when: Layer 0 contains the rendered result.
  - Sources: https://github.com/mrdoob/three.js/issues/34509

- **three.js reports float32 filtering as unsupported on the WebGL backend** (`fm_threejs_float32_filterable_always_false_on_webgl`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: hasFeature for float32-filterable always returns false on the WebGL backend, even when the float linear filtering extension is available, so code takes a slower path.
  - Fix: Update to the version that includes the fix commit b4e73d46, which maps the feature to the extension. Until then, check the extension directly on the WebGL backend.
  - Root cause: The feature query only returns true for mapped features whose extension is present; a missing mapping always returns false.
  - Self-check (runtime): Compare hasFeature for float32-filterable with whether the float linear extension is available. Pass when: The feature query matches extension availability.
  - Sources: https://github.com/mrdoob/three.js/issues/35364

- **Recoloring a cross-origin image fails because reading its pixels taints the canvas** (`fm_web_cross_origin_image_recolor_with_canvas_blend_modes`; engine web; platforms web; code type js_ts; game types any)
  - Symptom: Code that reads image pixels to replace colors fails with a cross-origin error, and WebGL cannot sample the cross-origin image either.
  - Fix: Recolor with 2D canvas blend modes instead of reading pixels. For example, use difference with the source color to turn matching pixels black, then further blend operations to select and replace them.
  - Root cause: Drawing a cross-origin image is allowed, but reading its pixels is not; blend modes transform pixels without reading them back.
  - Self-check (runtime): Run the recolor on a cross-origin image and check that no security error is thrown and the output colors are correct. Pass when: The image is recolored without a cross-origin error.
  - Sources: https://stackoverflow.com/questions/51636849, https://stackoverflow.com/a/51638249, Attribution: Stack Overflow question 51636849 by 2460352; answer 51638249 by 1537403; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/51636849; content paraphrased under CC BY-SA 4.0

- **The second PixiJS alpha mask rendered to a texture is distorted** (`fm_pixijs_second_alpha_mask_distorted`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: When two alpha masks of different sizes use renderMaskToTexture, the second mask appears distorted.
  - Fix: Update the mask filter so its texture matrix is updated before it is applied. The reporter patched MaskFilter.apply to call the texture matrix update first, and noted that patch might not be a complete fix.
  - Root cause: The second mask reused the texture matrix computed for the first mask's size, so it sampled the wrong UV range.
  - Self-check (runtime): Render two differently sized alpha masks in one frame and compare each mask with its shape. Pass when: Both masks match their shapes.
  - Sources: https://github.com/pixijs/pixijs/issues/11995

- **Babylon.js reports a 1 by 1 size for uncompressed mipmapped KTX2 textures** (`fm_babylon_uncompressed_ktx2_reports_last_mip_size`; engine babylon; platforms web; code type js_ts; game types any)
  - Symptom: An uncompressed KTX2 texture with mipmaps renders correctly, but its width and height are the last mip level, usually 1 by 1.
  - Fix: Do not trust getSize or internal texture dimensions for uncompressed mipmapped KTX2 until the loader restores the level 0 size. The uncompressed upload path overwrote width and height with each mip level.
  - Root cause: Uploading mip levels one by one left the stored size equal to the last uploaded level.
  - Self-check (runtime): Load a mipmapped KTX2 as uncompressed and compare getSize with the source image size. Pass when: The reported size equals the level 0 size.
  - Sources: https://github.com/BabylonJS/Babylon.js/issues/19124

- **PlayCanvas SOG splats render as streaks on Safari and iOS with WebGPU** (`fm_playcanvas_safari_webgpu_premultiplies_sog_data_textures`; engine playcanvas; platforms web, mobile; code type js_ts; game types any)
  - Symptom: SOG scenes render as streaks, needles and smears on Safari and iOS when using WebGPU, but correctly with WebGL2 or on Chrome.
  - Fix: Update to the engine version that splits rotations out of the alpha channel, from pull request 10007, or use the WebGL2 device on those browsers.
  - Root cause: WebKit's createImageBitmap premultiplied the image even when asked not to, which changed alpha channels that stored rotation and opacity data.
  - Self-check (runtime): Render a SOG scene on Safari with WebGPU and compare with WebGL2. Pass when: The WebGPU render matches the WebGL2 render.
  - Sources: https://github.com/playcanvas/engine/issues/10002

- **Reading a WebGL2 integer renderbuffer with a byte type is not portable** (`fm_webgl2_integer_readpixels_byte_type_not_portable`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: readPixels from an integer renderbuffer returns zeros and warns about the format and type on some browsers.
  - Fix: Support the implementation-defined default read format and type for integer targets, RGBA_INTEGER with INT, as a fallback instead of assuming RGBA_INTEGER with BYTE works.
  - Root cause: The WebGL 2 spec does not guarantee that an integer renderbuffer such as RGBA8I can be read with a byte type; implementations may require the INT type.
  - Self-check (runtime): Read an integer renderbuffer with both the byte type and INT, and confirm the code path handles the INT result. Pass when: The readback succeeds on implementations that only accept INT.
  - Sources: https://stackoverflow.com/questions/71247789, https://stackoverflow.com/a/79510638, Attribution: Stack Overflow question 71247789 by 318666; answer 79510638 by 4794248; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/71247789; content paraphrased

- **Reading one attachment of a WebGL multiple render target framebuffer** (`fm_webgl2_readpixels_specific_mrt_attachment_needs_readbuffer`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: A framebuffer has several color attachments, and readPixels returns only the first attachment.
  - Fix: In WebGL2, select the attachment with readBuffer before readPixels. In WebGL1 or WebGL2, an alternative is one framebuffer per texture.
  - Root cause: readPixels reads from the framebuffer's current read buffer, which defaults to the first color attachment.
  - Self-check (runtime): Write distinct values to each attachment, read each one back after selecting it, and compare. Pass when: Each attachment readback returns that attachment's own values.
  - Sources: https://stackoverflow.com/questions/62478052, https://stackoverflow.com/a/62485031, Attribution: Stack Overflow question 62478052 by 4556597; answer 62485031 by user128511; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/62478052; content paraphrased

- **A-Frame mobile VR showed a white gap when the floor was many separate tile objects** (`fm_aframe_mobile_vr_white_gap_from_many_separate_floor_tiles`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: After upgrading A-Frame from 0.8 to 0.9, mobile VR mode showed an unrendered white space in the middle of both eyes.
  - Fix: Combine the many separate floor tile objects into one floor object. The reporters found the gap went away once all tiles were a single object.
  - Root cause: The scene modeled every floor tile as its own object, and that split geometry rendered incorrectly in mobile VR mode.
  - Self-check (runtime): Enter mobile VR and capture both eye views, counting separate objects that make up large surfaces. Pass when: Both eye views render fully with no white gap.
  - Sources: https://stackoverflow.com/questions/55140742, https://stackoverflow.com/a/55162801, Attribution: Stack Overflow question 55140742 by 10974553; answer 55162801 by 10974553; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/55140742; content paraphrased

- **three.js WebGPURenderer applies XR foveation before the XR layer exists, so the setting is lost** (`fm_threejs_webgpu_xr_foveation_applied_before_layer_creation`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: Setting XR foveation before starting a session has no effect in WebGPURenderer, and the default foveation is not applied either, so VR renders at full cost.
  - Fix: Update to a three.js version that applies foveation after the XR layer is created and before the animation loop starts, on both the WebGL and WebGPU paths.
  - Root cause: A regression made setSession call setFoveation before the XR layer existed on the WebGL paths and skip it on the WebGPU path, so the layer kept fixedFoveation 0.
  - Self-check (runtime): Call renderer.xr.setFoveation(0.5) before setSession and read layer.fixedFoveation after the session starts. Pass when: The layer reports the requested foveation, and the default of 1 reaches the layer without a second call.
  - Sources: https://github.com/mrdoob/three.js/issues/36113

- **Shadows render wrong in XR with the three.js WebGPURenderer because shadow passes get the XR camera** (`fm_threejs_webgpu_xr_shadow_pass_uses_xr_camera`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: Shadow maps in an XR session rendered with WebGPURenderer are wrong or missing.
  - Fix: Update to a three.js version that limits XR camera substitution to the output target, so offscreen shadow passes keep their own cameras, and that tolerates a missing postprocessing target during XR setup.
  - Root cause: The XR camera replaced the camera for every pass, including offscreen shadow passes that need their own light camera.
  - Self-check (runtime): Render a shadowed scene in XR with WebGPU and with the WebGL fallback and compare shadows with the non-XR view. Pass when: Shadows appear correctly in XR on both backends.
  - Sources: https://github.com/mrdoob/three.js/issues/34088

- **three.js WebGPURenderer shows a black view when the first render happens inside XR** (`fm_threejs_webgpu_black_when_first_render_is_in_xr`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: Starting a WebXR session before any normal frame has rendered gives a black view, while rendering a few frames before entering XR works.
  - Fix: Update to a three.js version that initializes the output camera correctly when rendering starts in XR.
  - Root cause: The output camera was only initialized by a normal render, so a first render inside XR had no valid output camera.
  - Self-check (runtime): Start the XR session before any frame renders and check the view is not black. Pass when: The XR view renders even when the session starts before any normal frame.
  - Sources: https://github.com/mrdoob/three.js/issues/35126

- **Babylon.js post-processes break in stereo or WebXR because both eyes share them** (`fm_babylon_stereo_post_processes_shared_between_eyes`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: In WebXR, a post-process pipeline attached before the session throws on the first XR frame, the right eye has no post-processes, or effects such as SSR, SSAO2 and TAA look wrong in one or both eyes.
  - Fix: Update to a Babylon.js version with the per-eye stereo fixes: post-processes also reach rig cameras created later, the prepass updates when the active camera changes, SSR uses the eye being rendered, SSAO2 unprojects view rays with the inverse projection, and each camera keeps its own TAA history.
  - Root cause: Without multiview the eyes render one after the other and share post-processes. Shared state such as one TAA history, the head camera matrices, or a symmetric field-of-view assumption does not fit two eyes with their own views and asymmetric projections.
  - Self-check (runtime): Attach the pipeline before entering XR, enter XR, and check both eyes run the full chain without GL errors and without blending the other eye. Pass when: Both eyes run every post-process with their own view and history.
  - Sources: https://github.com/BabylonJS/Babylon.js/issues/19263

- **Babylon.js WebXR multiview on Quest shows only the clear color when the scene uses render targets** (`fm_babylon_multiview_target_loses_depth_when_bound_again`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: On Quest with multiview, a scene with any shadow map or refraction background shows only the clear color, because no mesh passes the depth test.
  - Fix: Update to a Babylon.js version that keeps multiview attachments: binding a framebuffer leaves a multiview target attachments to the multiview binding, which reattaches the arrays only when they change.
  - Root cause: Each time the multiview target was bound again, the normal binding attached a placeholder depth texture with no WebGL texture and detached the depth, then the multiview binding attached the arrays again. Reattaching discarded the implicit multisample buffers, and depth was not loaded back.
  - Self-check (runtime): On a Quest with multiview layers, render a scene with cascaded shadows and a refraction background and capture both eyes. Pass when: The scene draws in both eyes with render targets in use and no GL errors.
  - Sources: https://github.com/BabylonJS/Babylon.js/issues/19247

- **Babylon.js WebXR playback stops or both eyes go black after a WebGL context loss** (`fm_babylon_webxr_black_after_context_loss_with_rebuilt_target`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: During two-pass WebXR playback, losing the WebGL context can stop XR callbacks or leave both eyes black after the context is restored.
  - Fix: Update to a Babylon.js version that keeps requesting frames, skips XR rendering only while the active WebGL layer has no drawing buffer, and rebinds when the rebuilt render target no longer points at the layer framebuffer.
  - Root cause: A zero-sized drawing buffer can come before the loss event, and on restore a rebuilt render target can point at its own framebuffer even though the layer and its size are unchanged.
  - Self-check (runtime): Force context loss twice during stereo WebXR playback and check playback continues and both eyes render after restore. Pass when: XR callbacks continue and both eyes render after each restore.
  - Sources: https://github.com/BabylonJS/Babylon.js/issues/19609

- **Babylon.js treats a single-view WebXR projection layer as multiview** (`fm_babylon_mono_webxr_layer_treated_as_multiview`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: A handheld or mono WebXR session renders wrong or fails when multiview was preferred at initialization, because the layer has only one array layer.
  - Fix: Update to a Babylon.js version that falls back to single-view when the projection layer has fewer than two array layers, the eye is none, or the frame has fewer than two views, and binds that array slice with framebufferTextureLayer.
  - Root cause: Mono sessions such as ARKit or ARCore can provide one-layer texture array subimages or single-view frames even when preferMultiviewOnInit is true.
  - Self-check (runtime): Run a mono session and a stereo session with preferMultiviewOnInit true, and switch between them. Pass when: Mono frames render as a single view and stereo frames as multiview, including after transitions.
  - Sources: https://github.com/BabylonJS/Babylon.js/issues/19391

- **A WebGL texture samples black because it is not mipmap complete** (`fm_webgl_texture_black_when_not_mipmap_complete`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: A texture shows black regardless of the data uploaded to it.
  - Fix: Either set the minification filter to a non-mipmap filter such as LINEAR or NEAREST, or generate mipmaps. In WebGL 1, mipmap generation requires power-of-two width and height.
  - Root cause: The default minification filter is NEAREST_MIPMAP_LINEAR, which needs a complete mipmap chain. When the texture is not mipmap complete, a texel fetch returns (0, 0, 0, 1), which appears black.
  - Self-check (runtime): For each texture, check the minification filter and whether mipmaps exist or the size is power of two, then sample a known texel. Pass when: Sampled colors match the uploaded data.
  - Sources: https://stackoverflow.com/questions/57743667, https://stackoverflow.com/a/57743700, Attribution: Stack Overflow question 57743667 by 11593347; answer 57743700 by 5577765; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/57743667; content paraphrased

- **three.js compileAsync destroys the canvas depth buffer when compiling a pass that reads viewport depth** (`fm_threejs_compile_async_destroys_canvas_depth_buffer`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: After compileAsync is used to warm pipelines, for example when post-processing settings change with soft particles on screen, the page draws blank and WebGPU logs that a destroyed depth texture was used in a submit. On the WebGL2 fallback it throws a TypeError about an invalid weak map key.
  - Fix: Update three.js to a version that fixes the compile path, or avoid calling compileAsync at the top call depth for a pass target that renders only inside a RenderPipeline when materials read viewport depth.
  - Root cause: compileAsync runs each node updateBefore, and viewport depth nodes copy the framebuffer. When the compile render context has never rendered, its render target is null, so the copy takes the canvas path and recreates the canvas depth buffer with the target sample count, destroying the buffer the cached canvas pass still holds.
  - Self-check (runtime): Draw a scene with a transparent material that reads viewportDepthTexture through a multisampled pass, call compileAsync with the pass render target set, render again, and check the canvas. Pass when: The canvas keeps drawing after compileAsync.
  - Sources: https://github.com/mrdoob/three.js/issues/35524

- **three.js WebGL backend canvas clears ignore the depth clear value, breaking reversed depth** (`fm_threejs_webgl_backend_canvas_clear_ignores_clear_depth`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: With WebGPURenderer forced to WebGL and reversed depth enabled, ordinary depth-tested geometry disappears when rendering directly to the canvas.
  - Fix: Update three.js to a version that applies the renderer depth clear value when clearing the default framebuffer, or render through an output render target.
  - Root cause: The canvas branch of WebGLBackend.clear set only the clear color. With reversed depth the effective clear depth is 0 and the depth function is GEQUAL, but the GL depth clear value stayed at 1, so fragments failed the depth test.
  - Self-check (runtime): Render a box directly to the canvas with forceWebGL and reversedDepthBuffer, and read the GL depth clear value. Pass when: The GL depth clear value matches the renderer clear depth and geometry is visible.
  - Sources: https://github.com/mrdoob/three.js/issues/34501

- **Post-processing and other effects show artifacts on Safari around version 15.4 because of antialiasing** (`fm_ios_safari_antialiasing_breaks_post_processing`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: On Safari 15.3 or 15.4 on iOS or macOS, post-processing effects and several other render paths show rendering artifacts.
  - Fix: Disable antialiasing in the engine rendering settings on affected Safari versions, or update to an engine version that works around the browser bug.
  - Root cause: A WebKit bug around Safari 15.4 interacted with antialiased rendering, and turning antialiasing off removed the artifacts in the affected examples.
  - Self-check (runtime): Open the game on Safari 15.3 and 15.4 on iOS and macOS with post-processing on, with antialiasing on and off. Pass when: Post-processed frames show no artifacts on those Safari versions.
  - Sources: https://github.com/playcanvas/engine/issues/4136

- **A Babylon.js iOS WebGL2 antialiasing workaround misses Chrome and other iOS browsers** (`fm_babylon_ios_webgl2_antialias_workaround_misses_chrome_user_agent`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: A fix for WebGL2 antialiasing problems on iOS Safari still fails in Chrome on iOS.
  - Fix: Detect iOS by the shared start of the user agent and check that the engine is AppleWebKit, instead of matching only the Safari version string.
  - Root cause: Every iOS browser uses WebKit, but Chrome on iOS reports CriOS in its user agent, so a Safari-only pattern does not match it.
  - Self-check (runtime): Open the scene in Safari and Chrome on iOS with WebGL2 and antialiasing, and check the workaround applies in both. Pass when: The workaround applies on every iOS browser.
  - Sources: https://github.com/BabylonJS/Babylon.js/issues/12507

- **Blender glTF export keeps only the last vertex color channel and turns earlier channels white** (`fm_blender_gltf_earlier_vertex_color_channels_export_white`; engine blender; platforms pc; code type python; game types any)
  - Symptom: A mesh with several vertex color channels exports to glTF with only the last channel intact; the others come through pure white.
  - Fix: Until the exporter is fixed, export one vertex color channel, for example by disabling export of all vertex colors, or check each exported color attribute after export.
  - Root cause: In Blender 5.2.2 the exporter wrote complete color data only for the last vertex color channel, regardless of export settings.
  - Self-check (runtime): Export a mesh with two or more vertex color channels and compare each COLOR attribute in the glTF with Blender. Pass when: Every exported vertex color channel matches its Blender data.
  - Sources: https://github.com/KhronosGroup/glTF-Blender-IO/issues/2758

- **Blender 5.1 and 5.2 glTF export drops material variant mappings when Apply Modifiers is on** (`fm_blender_gltf_material_variants_empty_with_apply_modifiers`; engine blender; platforms pc; code type python; game types any)
  - Symptom: Material variants are listed in the exported GLB, but selecting one changes no material on meshes that have modifiers. If every mesh has modifiers, the variant list can be missing.
  - Fix: Export with Apply Modifiers off, or update Blender to a version that includes the fix for this regression.
  - Root cause: A regression of an earlier bug returned in Blender 5.1.2 and 5.2.2: applying modifiers lost the variant material mappings for those meshes. Blender 4.5 LTS exported them correctly.
  - Self-check (runtime): Export a file with material variants and modifiers with Apply Modifiers on and off, and switch variants in a viewer that supports KHR_materials_variants. Pass when: Variant selections change materials in both exports.
  - Sources: https://github.com/KhronosGroup/glTF-Blender-IO/issues/2757

- **Blender 5.1 Curve to Tube curves export to glTF without texture coordinates** (`fm_blender_51_curve_to_tube_export_missing_texture_coordinates`; engine blender; platforms pc; code type python; game types any)
  - Symptom: Curve objects with the Curve to Tube modifier export without texture coordinates, so textures do not show and the validator reports too few texture coordinates.
  - Fix: Enter Edit Mode once before exporting, which made the UVs export in the report, or use a Blender version without the regression. The same file exported correctly from Blender 5.0.1.
  - Root cause: A Blender change between 5.0.1 and 5.1 left the generated tube UVs unavailable to the exporter until the mesh was evaluated through Edit Mode.
  - Self-check (runtime): Export a Curve to Tube object to GLB and run the glTF validator, checking for MESH_PRIMITIVE_TOO_FEW_TEXCOORDS. Pass when: The exported curve has texture coordinates and shows its texture.
  - Sources: https://github.com/KhronosGroup/glTF-Blender-IO/issues/2668

- **Changing Roblox ParticleEmitter Speed does not slow or speed up particles already on screen** (`fm_roblox_particleemitter_speed_change_does_not_affect_active_particles`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A script changes ParticleEmitter.Speed to change an effect, but particles already emitted keep moving as before.
  - Fix: Use Acceleration, Drag or VelocityInheritance to change the motion of active particles over their lifetime, and use Speed to set the velocity of newly emitted particles.
  - Root cause: Each particle picks its velocity from Speed when it is emitted, so later Speed changes apply only to new particles.
  - Self-check (runtime): Change Speed while particles are alive and observe existing and new particles. Pass when: Existing particles change motion only through Acceleration, Drag or VelocityInheritance, and new particles use the new Speed.
  - Sources: https://create.roblox.com/docs/effects/particle-emitters

- **Raising Roblox light Brightness does not light a larger area** (`fm_roblox_light_brightness_does_not_extend_range`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A light is made brighter to reach farther, but the lit region stays the same size.
  - Fix: Increase the light Range to light a larger region, and use Brightness to change intensity within that range.
  - Root cause: Brightness is limited to the light defined range, so a higher Brightness does not extend the lit region.
  - Self-check (runtime): Raise Brightness and then Range separately and compare the lit area. Pass when: The lit region grows only when Range increases.
  - Sources: https://create.roblox.com/docs/effects/light-sources

- **A WebGL2 sync object never becomes signaled while JavaScript keeps polling it** (`fm_webgl2_sync_stays_unsignaled_until_event_loop`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: gl.getSyncParameter reports UNSIGNALED forever when the status is checked in a loop right after fenceSync, even after flush or finish.
  - Fix: Return control to the browser between checks, for example by awaiting a timer or scheduling the next check, and then read SYNC_STATUS again.
  - Root cause: For consistent behavior, a WebGL sync object may become signaled only when the user agent event loop is not executing a task. Polling without returning to the event loop keeps returning the same status.
  - Self-check (runtime): Create a fence sync, poll SYNC_STATUS in a tight loop, then poll again after yielding to the event loop. Pass when: The sync becomes signaled only after control returns to the event loop.
  - Sources: https://stackoverflow.com/questions/53647031, https://stackoverflow.com/a/53647609, Attribution: Stack Overflow question 53647031 by 2946480; answer 53647609 by 1689088; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/53647031; content paraphrased

- **WebGL2 generateMipmap fails on an R16F half-float texture** (`fm_webgl2_half_float_generatemipmap_needs_color_buffer_float`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: A half-float texture renders with a LINEAR min filter, but generateMipmap fails with INVALID_OPERATION when a mipmap min filter is used.
  - Fix: Check for and enable EXT_color_buffer_float before generating mipmaps for half-float formats.
  - Root cause: generateMipmap requires the base level to be color-renderable and texture-filterable. R16F is texture-filterable but not color-renderable unless EXT_color_buffer_float is enabled.
  - Self-check (runtime): Upload an R16F texture, call generateMipmap with and without EXT_color_buffer_float, and read gl.getError. Pass when: Mipmap generation succeeds only when EXT_color_buffer_float is enabled.
  - Sources: https://stackoverflow.com/questions/56829454, https://stackoverflow.com/a/56829887, Attribution: Stack Overflow question 56829454 by 3333448; answer 56829887 by user128511; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/56829454; content paraphrased

- **WebGL stencil masking does nothing because the context was created without a stencil buffer** (`fm_webgl_stencil_mask_fails_without_stencil_context_attribute`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: Stencil operations look correct in code, but drawing is not clipped to the stencil area.
  - Fix: Request a stencil buffer when creating the context: getContext("webgl", {stencil: true}).
  - Root cause: The default WebGL context attributes do not include a stencil buffer. If stencil is false, no stencil buffer is available, so stencil tests have no effect.
  - Self-check (runtime): Draw a stencil mask with the default context and again with stencil:true, and compare the clipped result. Pass when: Masking clips the drawn objects only when the context was created with stencil:true.
  - Sources: https://stackoverflow.com/questions/46806063, https://stackoverflow.com/a/46806403, Attribution: Stack Overflow question 46806063 by 624184; answer 46806403 by 5577765; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/46806063; content paraphrased

- **An iOS OpenGL view looks pixelated because CAEAGLLayer defaults to one pixel per point** (`fm_ios_caeagllayer_default_scale_renders_below_native_resolution`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: OpenGL output looks more aliased than the same image drawn with Core Graphics, even when the texture itself is fine.
  - Fix: Set the view contentScaleFactor to UIScreen.nativeScale before creating renderbuffers. Prefer nativeScale over scale, because on Plus-size iPhones scale is the UI scale and can be higher than the device pixels.
  - Root cause: The default scale factor of a CAEAGLLayer is 1.0, so the renderbuffer has one pixel per point and is scaled up to the screen.
  - Self-check (runtime): Render a high-resolution texture on a Retina device before and after setting contentScaleFactor to nativeScale, and compare sharpness and renderbuffer size. Pass when: The renderbuffer matches native device pixels and the output is no longer upscaled from points.
  - Sources: https://stackoverflow.com/questions/34340780, https://stackoverflow.com/a/34442730, Attribution: Stack Overflow question 34340780 by 2976878; answer 34442730 by 957768; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/34340780; content paraphrased

- **An iOS OpenGL game draws in one quarter of a Retina screen because the viewport uses points** (`fm_ios_retina_viewport_set_in_points_draws_quarter_screen`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: A scene is fullscreen in the simulator but occupies about a quarter of the screen on a Retina device.
  - Fix: Set glViewport from the backing renderbuffer width and height in pixels, not from the view or layer size in points.
  - Root cause: UIKit sizes views in points, which matched pixels on older devices but are half the pixels on Retina displays. OpenGL ES measures in pixels, so a viewport set in points covers one quarter of the backing store.
  - Self-check (runtime): On a Retina device, log the view size in points and the backing width and height, and check the viewport uses the backing size. Pass when: The viewport equals the backing pixel size and the scene fills the screen.
  - Sources: https://stackoverflow.com/questions/6960458, https://stackoverflow.com/a/6960579, Attribution: Stack Overflow question 6960458 by 881020; answer 6960579 by 19679; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/6960458; content paraphrased

- **An iOS particle shader cannot do Photoshop overlay blending without reading the framebuffer** (`fm_ios_framebuffer_fetch_needed_for_overlay_blend_in_shader`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: glBlendFunc combinations cannot reproduce overlay blending, and the fragment shader has no access to the color already in the framebuffer.
  - Fix: On iOS 6 and later, enable GL_EXT_shader_framebuffer_fetch in the fragment shader and read the current pixel from gl_LastFragData[0], then compute the blend in the shader. Without framebuffer fetch, render to textures and blend them in a later pass.
  - Root cause: Fixed-function blending cannot express overlay. Programmable blending needs the destination color, which framebuffer fetch exposes in the fragment shader.
  - Self-check (runtime): Draw overlapping translucent particles with an overlay shader using framebuffer fetch, and compare with a multi-pass texture blend. Pass when: Overlapping particles use the overlay result, and the framebuffer-fetch path avoids the extra blend pass.
  - Sources: https://stackoverflow.com/questions/19459255, https://stackoverflow.com/a/19501303, Attribution: Stack Overflow question 19459255 by 246234; answer 19501303 by 957768; licensed CC BY-SA 3.0; https://stackoverflow.com/questions/19459255; content paraphrased

- **texelFetch returns values from 0 to 1 because the texture was uploaded as normalized bytes** (`fm_webgl2_texelfetch_normalized_bytes_return_zero_to_one`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: A lookup texture uploaded as unsigned bytes returns 1 for a stored 255, and removing the filter parameters stops the data from being read.
  - Fix: Upload integer lookup data with an integer format such as R8UI, RED_INTEGER and UNSIGNED_BYTE, and sample it with an integer sampler. Keep an explicit min filter that does not require mipmaps, because the default min filter is NEAREST_MIPMAP_LINEAR.
  - Root cause: RED with UNSIGNED_BYTE is a normalized format, so integer bytes are mapped to 0..1. The default minification filter expects mipmaps, so a texture without mipmaps is incomplete if that filter is left unchanged.
  - Self-check (runtime): Upload the same bytes as R8 and as R8UI, fetch both with texelFetch, and compare the returned values with the stored bytes. Pass when: The integer texture returns the stored byte values, and the texture is complete with a non-mipmap min filter.
  - Sources: https://stackoverflow.com/questions/57574065, https://stackoverflow.com/a/57574254, Attribution: Stack Overflow question 57574065 by 3994249; answer 57574254 by 5577765; licensed CC BY-SA 4.0; https://stackoverflow.com/questions/57574065; content paraphrased

### Wave 30 challenge nodes (22)

Added by Wave 30 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Roblox pixel art on parts looks blurry up close because surfaces blend neighboring pixels by default** (`fm_roblox_pixel_art_blurry_resamplemode_default`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Low-resolution pixel art placed on a part looks soft or smeared when the camera is close.
  - Fix: Set ResampleMode to Enum.ResamplerMode.Pixelated on the Texture, Decal or SurfaceAppearance. It does not apply to MeshPart.TextureID, terrain or MaterialVariant, so for a mesh add a SurfaceAppearance, Decal or Texture and set ResampleMode there.
  - Root cause: By default 3D surfaces blend neighboring pixels. Pixelated resampling draws each source pixel as a crisp square, but only on Texture, Decal and SurfaceAppearance.
  - Self-check (runtime): Place pixel art on a part, set ResampleMode to Pixelated, and view it up close and at a distance. Pass when: Up close each source pixel is a crisp square.
  - Sources: https://create.roblox.com/docs/parts/textures-decals

- **Roblox ParticleEmitter particles ignore the global wind** (`fm_roblox_particles_ignore_global_wind`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Grass and clouds move with Workspace.GlobalWind, but particles from a ParticleEmitter fall straight down or keep their own direction.
  - Fix: Enable WindAffectsDrag on the ParticleEmitter and set Drag greater than 0. Fire and Smoke follow the wind by default.
  - Root cause: A ParticleEmitter follows the global wind only when WindAffectsDrag is enabled and Drag is above 0.
  - Self-check (runtime): Set a nonzero GlobalWind, enable WindAffectsDrag, set Drag above 0, and compare particle paths with Drag at 0. Pass when: Particles drift in the wind direction only when WindAffectsDrag is on and Drag is greater than 0.
  - Sources: https://create.roblox.com/docs/environment/global-wind

- **Fusion color tweens between harsh colors do not produce the expected perceptual blend** (`fm_fusion_oklab_color_tween_blends_incorrectly`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Tweening a color from one strong color to another, such as red to green, passes through a muddy or unexpected gradient.
  - Fix: Update Fusion to a version with the Oklab blending fix. Until then, check color tweens between saturated colors and avoid relying on the intermediate colors.
  - Root cause: The reported cause was possibly an incorrect linear RGB transfer function in the Oklab conversion used for color tweens.
  - Self-check (runtime): Tween BackgroundColor3 from red to green and sample the midpoint color. Pass when: The midpoint follows a perceptually even blend rather than the broken gradient.
  - Sources: https://github.com/elttob/Fusion/issues/434

- **PlayCanvas screen-depth effects show banding on some mobile devices** (`fm_playcanvas_mobile_screen_depth_banding_lowp_sampler`; engine playcanvas; platforms web, mobile; code type js_ts; game types any)
  - Symptom: A shader that compares scene depth, such as water depth, shows visible bands on some phones and tablets, while desktop looks smooth.
  - Fix: On older engine versions, override the screenDepth fragment chunk and declare the depth map as a highp sampler: uniform highp sampler2D uDepthMap. Later engine versions include this fix. Setting GL2 or precision highp float on the user shader did not fix it.
  - Root cause: The depth texture sampler in the screen depth chunk could be sampled at low precision on mobile, which bands the depth values.
  - Self-check (runtime): Render the depth effect on a mobile device that showed banding, before and after the highp sampler declaration. Pass when: The depth gradient is smooth on the affected mobile device.
  - Sources: https://github.com/playcanvas/engine/issues/3197

- **A PlayCanvas skybox face renders darker on Safari or iOS because the image has an embedded color profile** (`fm_playcanvas_skybox_dark_face_embedded_color_profile`; engine playcanvas; platforms web; code type js_ts; game types any)
  - Symptom: One cubemap face looks darker than the others in Safari, and sometimes at random in Chrome on macOS, while Firefox looks correct.
  - Fix: Convert the skybox images to sRGB and remove the embedded color profile. JPEG and PNG both showed the problem when the profile was present.
  - Root cause: Browsers apply embedded color profiles differently when uploading images, so a profiled face can be decoded darker.
  - Self-check (runtime): Load the skybox in Safari and compare face brightness before and after converting the images to sRGB. Pass when: All skybox faces match in brightness across browsers.
  - Sources: https://github.com/playcanvas/engine/issues/5075

- **PlayCanvas clustered lighting fails to compile shaders when the shadow type is PCSS** (`fm_playcanvas_clustered_lighting_pcss_shadow_unsupported`; engine playcanvas; platforms web; code type js_ts; game types any)
  - Symptom: Lit materials fail to compile after setting the shadow type to SHADOW_PCSS_32F while clustered lighting is enabled.
  - Fix: Use a supported PCF shadow type, such as SHADOW_PCF3_32F, with clustered lighting. PCSS is not supported for clustered lights, and older versions accept the value without a warning.
  - Root cause: The clustered light shader calls a PCSS spot-shadow function that no chunk defines, and it has no PCSS branch for omni lights.
  - Self-check (runtime): Enable clustered lighting and shadows, set each shadow type, and check shader compile errors. Pass when: Lit shaders compile and shadows render with a supported shadow type.
  - Sources: https://github.com/playcanvas/engine/issues/10461

- **GDevelop panel sprite opacity looks more transparent than sprites set to the same opacity** (`fm_gdevelop_panel_sprite_opacity_applied_twice`; engine gdevelop; platforms pc, web, mobile; code type js_ts; game types any)
  - Symptom: A panel sprite set to 50 percent opacity looks fainter than a sprite or tiled sprite set to the same value.
  - Fix: Update to the GDevelop release that fixes panel sprite opacity. On the affected version, the opacity factor was applied twice for panel sprites.
  - Root cause: Panel sprite opacity was multiplied by the opacity factor a second time.
  - Self-check (runtime): Set a sprite, a tiled sprite and a panel sprite to the same opacity and compare them. Pass when: All three object types show the same opacity.
  - Sources: https://github.com/4ian/GDevelop/issues/8745

- **GDevelop pixel art deforms when the game window is resized** (`fm_gdevelop_pixel_art_deforms_when_window_resized`; engine gdevelop; platforms pc, web; code type js_ts; game types any)
  - Symptom: Pixel art looks fine in fullscreen but pixels stretch unevenly in a resized window.
  - Fix: Choose the pixel size by zooming the layers, and use linear scaling rather than nearest-neighbor scaling of the frame when the window size is not an integer multiple. One reporter fixed it by changing the game resolution to 720p and zooming the camera.
  - Root cause: A non-integer window scale samples pixel art unevenly, so some pixels become wider than others.
  - Self-check (runtime): Resize the window and compare pixel widths on the character. Pass when: Pixels stay uniform after resizing.
  - Sources: https://github.com/4ian/GDevelop/issues/6947

- **MonoGame DesktopGL draws a faded image when multisampling is enabled** (`fm_monogame_desktopgl_multisampling_fades_image`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: Colors look washed out on the Windows OpenGL build after enabling multisampling, while the DirectX build looks correct.
  - Fix: Turn PreferMultiSampling off on the affected DesktopGL build, or use the workaround linked from the issue, which a later reporter confirmed still worked at 8x to 16x multisampling.
  - Root cause: Multisampling on the OpenGL desktop backend lightened the rendered image.
  - Self-check (runtime): Run the same scene on DesktopGL with multisampling on and off and compare colors. Pass when: Colors match the intended image with the workaround or with multisampling off.
  - Sources: https://github.com/MonoGame/MonoGame#7914;MonoGame/MonoGame/issues/8965

- **MonoGame DesktopGL4 crashes when switching from a custom effect to SpriteBatch** (`fm_monogame_desktopgl4_links_stale_pixel_shader`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: After drawing with a custom effect whose pixel shader reads a varying that SpriteEffect does not write, the next SpriteBatch draw fails to link the program and the process exits.
  - Fix: Update to a MonoGame version that includes the WebGL2 pull request 9559 fix. That fix makes SetShader only record the shader stage, and the backend activates the complete program when it is needed.
  - Root cause: SetShader linked the new vertex shader with the previous pixel shader, so the program link failed.
  - Self-check (runtime): Draw with the custom effect, then draw with SpriteBatch, on DesktopGL4. Pass when: Both draws succeed and the program links with matching stages.
  - Sources: https://github.com/MonoGame/MonoGame/issues/9612

- **MonoGame DirectX 12 crashes when drawing a line list with DrawUserIndexedPrimitives** (`fm_monogame_dx12_linelist_draw_crash_fixed`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: Drawing a line between two vertices crashes on the DirectX 12 desktop backend.
  - Fix: Update to a MonoGame version that includes pull request 9405. A later test confirmed line rendering works on DirectX 12 after that update.
  - Root cause: The DirectX 12 path crashed while drawing PrimitiveType.LineList through DrawUserIndexedPrimitives.
  - Self-check (runtime): Draw a LineList with DrawUserIndexedPrimitives on DirectX 12. Pass when: The line is drawn and the game does not crash.
  - Sources: https://github.com/MonoGame/MonoGame/issues/9396

- **Armory instanced objects disappear when their material uses displacement** (`fm_armory_instanced_displacement_ignores_instance_position`; engine armory; platforms pc, web; code type haxe; game types any)
  - Symptom: A duplicated instanced object does not render if its material has displacement in world space or object space.
  - Fix: Avoid displacement on instanced objects on affected versions, or use an Armory build that applies instance position before displacement. The generated displacement code used positions that did not include the instance transform.
  - Root cause: Displacement code ran before instancing was applied, so displaced instance positions were wrong and the instances did not render.
  - Self-check (runtime): Instance an object with and without displacement and check that both render. Pass when: Instanced objects with displacement render at their instance positions.
  - Sources: https://github.com/armory3d/armory_legacy/issues/1630

- **An Armory emission material renders black when the overlay setting is enabled** (`fm_armory_overlay_emission_renders_black`; engine armory; platforms pc, web; code type haxe; game types any)
  - Symptom: An emission material marked as overlay shows black, while other overlay shaders show their base color but are not shaded.
  - Fix: Do not rely on emission or lighting for overlay materials. Overlay meshes are drawn at the end of the render path and are not shaded, and an emission material has no diffuse color to show.
  - Root cause: Overlay meshes skip shading, so an emission-only material has no color output.
  - Self-check (runtime): Enable overlay on an emission material and on a material with a base color. Pass when: Overlay materials show the color they are expected to show.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2694

- **Armory warns that material node MIX_RGB is not supported after a Blender upgrade** (`fm_armory_mix_rgb_node_unsupported_after_blender_mix_node`; engine armory; platforms pc; code type haxe; game types any)
  - Symptom: After upgrading Blender, materials that used Mix RGB log that MIX_RGB is not supported.
  - Fix: Replace Mix RGB with the generic Mix node. Blender 3.4 replaced Mix RGB with Mix and is supposed to convert old nodes on load; if a file still contains MIX_RGB, convert it manually.
  - Root cause: Armory supports the newer Mix node, and a material that still stores MIX_RGB is not recognized.
  - Self-check (runtime): Open the material in the Blender version used for export and check for MIX_RGB warnings. Pass when: Materials use the Mix node and render without the unsupported-node warning.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2901

- **An Armory browser build uses the wrong resolution in fullscreen** (`fm_armory_browser_fullscreen_resolution_wrong`; engine armory; platforms web; code type haxe; game types any)
  - Symptom: Windowed browser play has the correct resolution, but fullscreen renders at a wrong, smaller resolution. The native Krom build does not have the problem.
  - Fix: Update to an Armory version that includes pull request 3134, which fixes browser fullscreen resolution.
  - Root cause: The browser fullscreen path did not size the render resolution to the fullscreen window.
  - Self-check (runtime): Publish to the browser, switch to fullscreen, and compare the reported resolution with the window size. Pass when: Fullscreen resolution matches the window.
  - Sources: https://github.com/armory3d/armory_legacy/issues/3127

- **Armory texture mapping and atlases break in Blender 4.5** (`fm_armory_blender_45_texture_mapping_breaks_atlases`; engine armory; platforms pc; code type haxe; game types any)
  - Symptom: Texture mapping that works in Blender 4.2 is wrong in Blender 4.5, so texture atlases no longer line up.
  - Fix: Update to an Armory version that includes pull request 3250, or stay on Blender 4.2 until that fix is available.
  - Root cause: A later Armory update handled texture mapping incorrectly with Blender 4.5.
  - Self-check (runtime): Export the same atlas material from Blender 4.2 and 4.5 and compare UVs. Pass when: Atlas textures map the same way in the supported Blender version.
  - Sources: https://github.com/armory3d/armory_legacy/issues/3240

- **WebGL 2 cannot render to half-float textures on devices that expose only EXT_color_buffer_half_float** (`fm_webgl2_half_float_render_targets_need_half_float_extension_on_ios`; engine webgl2; platforms web, mobile; code type js_ts; game types any)
  - Symptom: A WebGL 2 framebuffer with a half-float color attachment is incomplete on iOS, even though the device supports half-float rendering.
  - Fix: Check which color-buffer extension the WebGL 2 context exposes. iOS can support half-float render targets without EXT_color_buffer_float, which is tied to 32-bit float render targets. Use a supported half-float path or fall back to an 8-bit render target.
  - Root cause: EXT_color_buffer_float is exposed only when 32-bit float render targets are supported, and the half-float extension was treated as subsumed by it in WebGL 2.
  - Self-check (runtime): Create a half-float framebuffer on an iOS WebGL 2 context and check completeness. Pass when: The half-float render target is complete, or the game falls back cleanly.
  - Sources: https://github.com/KhronosGroup/WebGL/issues/3093

- **Changing a WebGL canvas CSS size does not change the drawing buffer size** (`fm_webgl_canvas_css_size_does_not_change_drawing_buffer`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: The canvas looks scaled, and pixel coordinates such as a scissor rectangle do not match the displayed size.
  - Fix: Set canvas.width and canvas.height to the drawing buffer size you want. CSS width and height only change how the canvas is displayed. For a sharp display on high-DPI screens, set the drawing buffer from the CSS size times devicePixelRatio, then set the CSS size separately.
  - Root cause: The WebGL drawing buffer size comes from the canvas width and height attributes, not from CSS.
  - Self-check (runtime): Set CSS size and canvas attributes differently and read the drawing buffer size. Pass when: The drawing buffer matches the intended pixel size.
  - Sources: https://github.com/KhronosGroup/WebGL/issues/3537

- **WebGL 2 invalidateFramebuffer can leave depth at 0 instead of the usual clear depth of 1** (`fm_webgl2_invalidate_framebuffer_depth_becomes_zero`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: After invalidating the depth attachment, later depth tests behave as if the depth buffer was cleared to 0.
  - Fix: Do not assume invalidated depth is 1. Clear the depth buffer explicitly if the next pass needs a known depth. Uninitialized depth is specified to start at 1, but invalidated depth was specified as 0.
  - Root cause: The WebGL 2 text said invalidated depth becomes 0, which differs from the default clear depth of 1.
  - Self-check (runtime): Invalidate the depth attachment, then draw a pass that depends on the previous depth. Pass when: Depth is explicitly cleared when a known value is required.
  - Sources: https://github.com/KhronosGroup/WebGL/issues/3661

- **WebGL 2 rejects a narrow R8 texture upload because rows are not aligned to 4 bytes** (`fm_webgl2_unpack_alignment_rejects_narrow_r8_rows`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: Uploading a 2-pixel-wide R8 texture fails with INVALID_OPERATION, while a 4-pixel-wide texture of the same format succeeds.
  - Fix: Set UNPACK_ALIGNMENT to 1 before uploading pixel rows whose byte length is not a multiple of 4. The default alignment is 4.
  - Root cause: The default unpack alignment expects each pixel row to be a multiple of 4 bytes. An R8 row of width 2 is only 2 bytes.
  - Self-check (runtime): Upload an R8 texture of width 2 with the default alignment and with UNPACK_ALIGNMENT set to 1. Pass when: The narrow R8 upload succeeds when unpack alignment is 1.
  - Sources: https://stackoverflow.com/questions/47357141, https://stackoverflow.com/a/47362259, Attribution: Stack Overflow question 47357141 by 52239; answer 47362259 by user128511; licensed CC BY-SA 3.0; content paraphrased

- **Clearing a WebGL canvas removes drawings from earlier in the frame** (`fm_webgl_clear_erases_previously_drawn_primitives`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: A background grid drawn once disappears after gl.clear in the animation loop.
  - Fix: Redraw everything that should be visible every frame. WebGL does not keep primitives. For a static background, use a CSS background or a separate canvas behind the WebGL canvas.
  - Root cause: WebGL draws pixels and has no retained list of primitives, so clearing the color buffer removes earlier drawings.
  - Self-check (runtime): Draw a grid, clear the canvas, and check whether the grid remains unless it is redrawn. Pass when: Every visible element is redrawn each frame, or the static background is outside the WebGL canvas.
  - Sources: https://stackoverflow.com/questions/54451695, https://stackoverflow.com/a/54452521, Attribution: Stack Overflow question 54451695 by 7624223; answer 54452521 by user128511; licensed CC BY-SA 4.0; content paraphrased

- **Rendering into a WebGL 2 unsigned integer texture reads back as zeros when the shader output is not an integer vector** (`fm_webgl2_render_to_unsigned_integer_texture_needs_integer_output`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: A shader renders into an RGBA16UI texture, and a later pass samples only zeros.
  - Fix: Attach an RGBA16UI texture, write it from a fragment shader whose output is uvec4, and sample it later with a usampler2D.
  - Root cause: An unsigned integer color attachment must be written by an unsigned integer fragment output and read with an unsigned integer sampler.
  - Self-check (runtime): Render known unsigned values into an RGBA16UI texture and sample them in a second pass. Pass when: The second pass reads the values that were rendered.
  - Sources: https://stackoverflow.com/questions/51101023, https://stackoverflow.com/a/51106523, Attribution: Stack Overflow question 51101023 by 5053300; answer 51106523 by user128511; licensed CC BY-SA 4.0; content paraphrased

### Wave 31 challenge nodes (17)

Added by Wave 31 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **PixiJS BlurFilter shows stripes of an earlier filter at the right and bottom edges of a smaller filtered container** (`fm_pixijs_blurfilter_bleeds_texturepool_leftovers_without_input_clamp`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: Two containers with BlurFilter render in one frame. The smaller one shows a bright vertical stripe on its right edge and a horizontal stripe on its bottom edge, left over from the larger filtered container.
  - Fix: Clamp the blur samples to uInputClamp, as GlowFilter in pixi-filters does, or update to a PixiJS version that fixes the bleed. Increasing padding does not help, because the stripes move with the frame edge.
  - Root cause: Filter input textures come from TexturePool buckets rounded up to a power of two, so a 476 px frame and a 420 px frame share the 512 px bucket. The input is cleared only over its own frame, so a smaller filter can sample leftovers outside its frame.
  - Self-check (runtime): Render a large blurred container and then a smaller blurred container whose padded sizes fall in the same power-of-two bucket, on the WebGL renderer. Pass when: The smaller container shows only its own blurred content, with no stripes from the earlier filter.
  - Sources: https://github.com/pixijs/pixijs/issues/12171

- **PixiJS advanced blend modes such as overlay cover only part of a sprite when the renderer resolution is not 1** (`fm_pixijs_advanced_blend_modes_ignore_renderer_resolution`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: On a phone with a device pixel ratio such as 2.625, or when resolution is set manually, overlay or color-dodge applies to only a smaller part of the sprite, while add and multiply cover the whole sprite.
  - Fix: Update PixiJS to a version that fixes advanced blend modes. Until then, create the blend object, for example new OverlayBlend(), set its resolution to app.renderer.resolution, and add it to the sprite filters instead of setting blendMode. The docs also describe opting in with Filter.defaultOptions.resolution = "inherit".
  - Root cause: Advanced blend modes are filters whose resolution did not follow the renderer resolution, so their back buffer covered only part of the target when the resolution was not 1 or a power of two.
  - Self-check (runtime): Set the renderer resolution to 2.625 with useBackBuffer enabled, apply an overlay blend to a sprite, and compare it with the same sprite at resolution 1. Pass when: The advanced blend covers the whole sprite at every renderer resolution.
  - Sources: https://github.com/pixijs/pixijs/issues/11311

- **PixiJS Graphics edges look jagged on the page when the renderer resolution is higher than the display, even though an exported image is smooth** (`fm_pixijs_antialias_jagged_when_canvas_resolution_differs_from_display`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: With resolution 5 and antialias true, lines on the canvas look jagged, but saving the canvas as an image and opening it in an image editor shows smooth lines.
  - Fix: Set resolution to window.devicePixelRatio with autoDensity so each canvas pixel maps to one display pixel. To show a high-resolution drawing in a smaller canvas, render the Graphics to a RenderTexture with mipmaps enabled, then draw that RenderTexture to the canvas.
  - Root cause: Antialiasing is computed for the canvas pixel grid. If the browser then scales the canvas to the display, the smoothed edge pixels are resampled and the edges look jagged again.
  - Self-check (runtime): Draw a thin polygon with antialias enabled at resolution 5 and at resolution equal to devicePixelRatio, and compare the on-page canvas with an exported image. Pass when: The on-page canvas edges are as smooth as the exported image.
  - Sources: https://github.com/pixijs/pixijs/issues/9651

- **A PixiJS sprite mask made from a trimmed or rotated spritesheet frame renders stretched** (`fm_pixijs_sprite_mask_stretches_trimmed_or_rotated_atlas_texture`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: Using a trimmed texture, or a texture rotated in the spritesheet, as a sprite mask draws the mask at the wrong size or stretched.
  - Fix: Create a standalone copy of the mask texture with generateTexture and use that copy as the sprite mask, or update to a PixiJS version that calculates trimmed and rotated mask sizes correctly.
  - Root cause: The mask path used the atlas frame directly, so trim offsets and spritesheet rotation were not applied the way they are for a normal sprite.
  - Self-check (runtime): Use a trimmed frame and a frame rotated in the spritesheet as sprite masks, and compare the masked result with the same shapes drawn from standalone textures. Pass when: The mask matches the intended shape for trimmed and rotated atlas frames.
  - Sources: https://github.com/pixijs/pixijs/issues/11131

- **PixiJS children stay visible when their masked container is outside the view** (`fm_pixijs_masked_children_visible_when_container_out_of_bounds`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: A container with a mask moves completely out of bounds, but its children are still drawn as if no mask were applied.
  - Fix: Update to PixiJS 8.12.0 or later, which fixed this. On older versions, hide the container yourself when its mask bounds are outside the view.
  - Root cause: When the filter bounds were flagged as negative the filter was skipped, and the masked container was still rendered even though the mask should have hidden it.
  - Self-check (runtime): Apply a mask to a container, move the container fully outside the view, and render. Pass when: Nothing from the masked container is visible while it is outside the view.
  - Sources: https://github.com/pixijs/pixijs/issues/10919

- **PixiJS children render in the wrong place when two nested containers both have filters** (`fm_pixijs_nested_filtered_containers_misplace_children`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: A tree such as Container with a filter, containing another Container with a filter, containing a Sprite, draws the Sprite in unexpected places after the containers are moved or rotated.
  - Fix: Update past the PixiJS 8.10.1 regression that misplaced children under nested filters. If updating is not possible, avoid nesting filtered containers and apply the filters at one level.
  - Root cause: A regression in nested filter rendering applied the wrong transform when a filtered container was inside another filtered container.
  - Self-check (runtime): Build two nested containers that each have a filter, rotate the outer container, and compare child positions with the same tree without filters. Pass when: Children of nested filtered containers stay in the same place as they do without filters.
  - Sources: https://github.com/pixijs/pixijs/issues/11480

- **PixiJS text with a drop shadow shows a dark copy of the glyphs when the text resolution is below 1** (`fm_pixijs_text_dropshadow_leaks_hidden_copy_below_resolution_1`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: At text resolution 0.25 or 0.35, a dark copy of the glyphs appears on the text texture. With an italic font and a thick stroke, a short dash can appear above a comma at resolutions up to about 0.8.
  - Fix: Update to a PixiJS version that includes the drop-shadow fix, or keep text resolution at 1 or higher when a drop shadow is enabled.
  - Root cause: The drop-shadow pass draws a hidden copy of the text offset below the visible text. Below resolution 1 that offset is smaller than the text height, so the hidden copy overlaps the canvas, and ink below the measured box can show at the top of the texture.
  - Self-check (runtime): Render the same shadowed text at resolutions 0.25, 0.35 and 2. Pass when: All three look the same apart from sharpness, with no extra dark copy or stray dash.
  - Sources: https://github.com/pixijs/pixijs/issues/12300

- **PixiJS BitmapText draws a trailing glyph at x = 0 when the string contains a word-break character missing from the font** (`fm_pixijs_bitmaptext_missing_word_break_glyph_draws_at_x_zero`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: A BitmapText string that contains a character such as U+00A0, which the bitmap font has no glyph for, draws a later glyph at the left edge.
  - Fix: Update past the 8.17.0 regression, or remove non-breaking spaces and other word-break characters that the bitmap font does not contain. The proposed guards were to size a missing word-break character as a regular space, or to record its position only when the glyph exists.
  - Root cause: The layout pushed a character position of 0 for a word-break character even when that character had no glyph, so a following glyph was placed at x = 0.
  - Self-check (runtime): Render BitmapText with a font that lacks U+00A0, using a string that contains a non-breaking space. Pass when: No glyph is drawn at x = 0, and the missing character takes the width of a space or zero width.
  - Sources: https://github.com/pixijs/pixijs/issues/12031

- **PixiJS blendMode add writes a different alpha on WebGPU than on WebGL** (`fm_pixijs_add_blend_writes_different_alpha_on_webgpu`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: The same scene rendered into a transparent RenderTexture gives different alpha values for blendMode add on WebGPU and WebGL, so later compositing of the texture differs between renderers.
  - Fix: Update to a PixiJS version that includes the blend-mode fix. Until then, compare transparent render targets on both renderers and avoid depending on the alpha written by add.
  - Root cause: The WebGL and WebGPU blend-mode tables did not use the same alpha factors for add, so the destination alpha differed even when the colors matched.
  - Self-check (runtime): Draw a red rectangle at alpha 0.5, then a white rectangle at alpha 0.5 with blendMode add, into a RenderTexture with backgroundAlpha 0, on both renderers, and read the center pixel. Pass when: The premultiplied RGBA of the center pixel matches on WebGL and WebGPU.
  - Sources: https://github.com/pixijs/pixijs/issues/12289

- **Blender 5.2 glTF export writes white vertex colors on every material slot after the first** (`fm_blender_gltf_vertex_colors_white_after_first_material_slot`; engine blender; platforms pc; code type python; game types any)
  - Symptom: A mesh with several material slots and an active color attribute exports real COLOR_0 data only for the first material slot. Later slots export COLOR_0 as white (1, 1, 1, 1).
  - Fix: Update to a Blender glTF exporter that includes pull request 2729. Until then, check COLOR_0 on every material slot after export, especially if a pipeline stores data such as tangents in vertex colors.
  - Root cause: For later material slots, the exporter stored the color attribute name instead of the COLOR_n accessor name. The later lookup then referenced an attribute that did not exist and fell back to white.
  - Self-check (runtime): Export a mesh with at least two material slots and an active color attribute, with materials that do not reference the color attribute, and read COLOR_0 of each primitive. Pass when: Every material slot primitive contains the real vertex colors.
  - Sources: https://github.com/KhronosGroup/glTF-Blender-IO/issues/2735

- **three.js XRButton starts the session in local-floor, so content placed at the origin sits on the floor** (`fm_threejs_xrbutton_defaults_to_local_floor_so_origin_is_on_floor`; engine threejs; platforms vr; code type js_ts; game types vr_interaction)
  - Symptom: After switching from ARButton to XRButton, objects at 0, 0, 0 appear on the floor even when local was listed as a required feature.
  - Fix: Call renderer.xr.setReferenceSpaceType to choose the reference space. XRButton requests local-floor by default on purpose, and listing local in the button options does not override that default.
  - Root cause: XRButton requests local-floor, whose origin is on the floor. The local space origin is usually near the headset at session start, so the same coordinates land at different heights.
  - Self-check (runtime): Enter VR with XRButton, place an object at the origin, and compare local-floor with a session set to local. Pass when: The object appears at the height expected for the chosen reference space.
  - Sources: https://github.com/mrdoob/three.js/issues/27727

- **three.js WebXR culling uses one combined frustum, and objects can disappear in one view** (`fm_threejs_webxr_combined_frustum_culls_objects_visible_in_one_eye`; engine threejs; platforms vr; code type js_ts; game types vr_interaction)
  - Symptom: In a stereo XR session, some objects are missing even though they should be visible. On Android WebXR, a camera-controls setup can leave three.js treating the camera as still at the origin.
  - Fix: Opt in to per-camera culling with renderer.xr.getCamera().perCameraCulling = true where that option exists, or disable frustum culling on the affected objects. If objects vanish only on phone AR, check that the camera position is updated and that camera controls are not fighting WebXR.
  - Root cause: For two XR views, the XR manager builds one frustum from the union of the views. That combined frustum can disagree with per-eye visibility, and a camera left at the origin culls against the wrong position.
  - Self-check (runtime): In an XR session, move so an object is visible to one eye near the edge, and compare culling with the combined frustum and with per-camera culling. Pass when: Objects visible in either eye are drawn.
  - Sources: https://github.com/mrdoob/three.js/issues/31672

- **On Adreno 5xx and 6xx, a uint cast before an unsigned shift is ignored** (`fm_webgl_adreno_ignores_uint_cast_before_unsigned_shift`; engine webgl; platforms web, mobile; code type glsl_hlsl_wgsl; game types any)
  - Symptom: A shader that converts a signed integer to uint and shifts it right gives the signed-shift result on some Adreno GPUs, so packed bits decode incorrectly.
  - Fix: Cast to uint twice before the unsigned shift, for example int(uint(uint(d.x & 0xFE000000)) >> 25U).
  - Root cause: On the affected Adreno GPUs the first uint cast is ignored, so the shift stays signed. Casting twice makes the shift unsigned.
  - Self-check (runtime): Run the signed and unsigned shift forms on an Adreno 5xx or 6xx device and compare the decoded bits. Pass when: The unsigned shift result matches the value computed with a double uint cast.
  - Sources: https://github.com/KhronosGroup/WebGL/issues/2989

- **A transparent Roblox color map shows the MeshPart color instead of becoming see-through** (`fm_roblox_surfaceappearance_overlay_alpha_shows_meshpart_color`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Transparent areas of a SurfaceAppearance color map reveal the part color, for example on leaves or lace, instead of making the mesh see-through.
  - Fix: Set SurfaceAppearance.AlphaMode to Transparency to remove the visible mesh where the color map is transparent. Overlay is the default and draws the color map over the MeshPart color.
  - Root cause: Overlay treats color-map transparency as a window onto the underlying MeshPart color. Transparency uses the alpha to hide the mesh.
  - Self-check (runtime): Apply a color map with transparent areas, compare AlphaMode Overlay and Transparency, and look at the transparent areas. Pass when: Transparent areas are see-through in Transparency mode and show the part color only when Overlay is intended.
  - Sources: https://create.roblox.com/docs/art/modeling/surface-appearance

- **A WebGL 2 texture rendered into a mip level still samples level 0** (`fm_webgl2_sampling_rendered_mip_level_requires_mipmap_min_filter`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: A pass renders into a mipmap level, but later sampling shows only level 0.
  - Fix: Set TEXTURE_MIN_FILTER to a mipmap filter such as NEAREST_MIPMAP_NEAREST. NEAREST and LINEAR sample only level 0.
  - Root cause: The minification filter decides whether mip levels other than 0 can be sampled. Without a mipmap filter, the rendered level is ignored.
  - Self-check (runtime): Render a known color into mip level 1, sample the texture with NEAREST and with NEAREST_MIPMAP_NEAREST. Pass when: The mipmap min filter returns the color rendered into the requested level.
  - Sources: https://stackoverflow.com/questions/43961116, https://stackoverflow.com/a/43963990, Attribution: Stack Overflow question 43961116 by 3190758; answer 43963990 by user128511; licensed CC BY-SA 3.0; content paraphrased

- **WebGL 2 cannot interpolate integer varyings, so texel coordinates must be flat or converted in the fragment shader** (`fm_webgl2_integer_texel_coordinates_need_flat_or_texelfetch`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: Passing ivec2 texel coordinates from the vertex shader to the fragment shader fails, or the coordinates are interpolated when they should stay as texel indices.
  - Fix: Pass integer varyings as flat, or pass the texel coordinates as floats and convert them to ivec2 in the fragment shader. Sample with texelFetch, which reads one texel and does not filter.
  - Root cause: Integer varyings are allowed but are not interpolated, so they must be flat. texelFetch takes integer texel coordinates rather than normalized coordinates.
  - Self-check (runtime): Draw a textured triangle with integer texel coordinates, once as flat integers and once as floats converted in the fragment shader. Pass when: Each fragment reads the intended texel.
  - Sources: https://stackoverflow.com/questions/52263076, https://stackoverflow.com/a/52285922, Attribution: Stack Overflow question 52263076 by 5669031; answer 52285922 by user128511; licensed CC BY-SA 4.0; content paraphrased

- **A WebGL 2 R32F texture cannot be a color attachment until EXT_color_buffer_float is enabled** (`fm_webgl2_r32f_framebuffer_needs_ext_color_buffer_float`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: Binding an R32F texture to a framebuffer fails because that format is not color-renderable by default.
  - Fix: Call getExtension("EXT_color_buffer_float") before creating the float render target.
  - Root cause: R32F is not color-renderable by default in WebGL 2. Rendering to it requires the float color buffer extension.
  - Self-check (runtime): Create an R32F texture, attach it to a framebuffer before and after enabling EXT_color_buffer_float, and check framebuffer completeness. Pass when: The framebuffer is complete only after the extension is enabled.
  - Sources: https://stackoverflow.com/questions/47761831, https://stackoverflow.com/a/49586883, Attribution: Stack Overflow question 47761831 by 7725546; answer 49586883 by 7725546; licensed CC BY-SA 3.0; content paraphrased

### Wave 32 challenge nodes (21)

Added by Wave 32 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **PlayCanvas picking returns the farthest mesh when reverse Z is on with WebGPU** (`fm_playcanvas_picker_reverse_z_webgpu_returns_farthest_mesh`; engine playcanvas; platforms web; code type js_ts; game types any)
  - Symptom: With camera.reverseZ enabled on the WebGPU backend, Picker returns the mesh farthest from the camera instead of the nearest one. WebGL2 picking is unaffected.
  - Fix: Turn off reverse Z when using picking on WebGPU, or pick with a raycast against the scene instead. Update to an engine version that fixes reverse-Z picking.
  - Root cause: The picker's prepare step clears depth to 1, which is the far value for normal depth but the near value for reversed depth, and the depth test direction is not reversed, so the farthest fragment wins.
  - Self-check (runtime): On WebGPU, enable reverseZ, place two overlapping meshes, pick a pixel where both are visible, and check which mesh is returned. Pass when: The picker returns the nearest mesh, the same result as with reverse Z off.
  - Sources: https://github.com/playcanvas/engine/issues/10391

- **PlayCanvas directional light cascade splits can come from a different camera** (`fm_playcanvas_directional_cascade_splits_shared_between_cameras`; engine playcanvas; platforms web; code type js_ts; game types any)
  - Symptom: When two or more cameras render the same shadow-casting directional light and differ in near clip or in the shadow distance, shadows near cascade boundaries can be wrong, and shadows can end too early or too late.
  - Fix: Avoid rendering the same shadow-casting directional light from cameras with different near clips or shadow distances in the same frame, or update to an engine version that stores cascade split distances per camera.
  - Root cause: The cascade split distances are stored on the light and uploaded in the forward pass, so the last camera that was culled writes the distances used by another camera. The cascade matrices are written per camera during each shadow pass, so the splits and matrices can disagree.
  - Self-check (runtime): Render a directional light with 4 cascades and shadowDistance 40 from a main camera with near 0.1 and far 1000, and a second camera with near 1 or far 15 that renders after it. Compare the main camera's shadows with and without the second camera. Pass when: The main camera's shadows look the same whether or not the second camera renders.
  - Sources: https://github.com/playcanvas/engine/issues/9790

- **PlayCanvas Gaussian splat shadows stay white after context loss and restoration** (`fm_playcanvas_gsplat_shadows_stay_white_after_context_loss`; engine playcanvas; platforms web; code type js_ts; game types any)
  - Symptom: On engine 2.24.0, Gaussian splats render again after the WebGL2 or WebGPU context is restored, but their static shadow map stays white. Requesting another shadow update does not reliably recover it.
  - Fix: Update to an engine version that invalidates splat shadows after restoration. Until then, recreate the splat entity or force a shadow update after the sorter has restored its indices.
  - Root cause: On WebGL2, the shadow update is consumed before the CPU sorter restores the splat indices, and the shadow is not invalidated when sorting finishes. On WebGPU, the shadow interval buffer is recreated empty, but the uploaded version still matches, so the upload is skipped.
  - Self-check (runtime): Render splats with SHADOWUPDATE_THISFRAME, lose and restore the graphics context, and check whether the splat shadows return. Pass when: Splat shadows render again after restoration without recreating the entity.
  - Sources: https://github.com/playcanvas/engine/issues/10016

- **PlayCanvas environment reflections look wrong when rendering to a texture with flipY** (`fm_playcanvas_render_to_texture_flipy_breaks_environment_reflections`; engine playcanvas; platforms web; code type js_ts; game types any)
  - Symptom: When a camera renders to a texture with flipY, environment reflections and fresnel look mirrored or inverted compared with rendering to the screen.
  - Fix: Update to PlayCanvas 2.17.0 or later, where flipY and negative scale flip the front-face state so gl_FrontFacing stays correct. On older versions, avoid flipY for cameras that show environment reflections, or flip the result afterwards.
  - Root cause: Rendering to a texture with flipY mirrors the projection, which reverses triangle winding. Front-facing checks used for reflections then see the wrong face.
  - Self-check (runtime): Render a reflective object to a texture with flipY and compare its reflections with the same object rendered to the screen. Pass when: Reflections match between the render texture and the screen.
  - Sources: https://github.com/playcanvas/engine/issues/7183

- **GameMaker still renders a text asset whose export option is unchecked** (`fm_gamemaker_text_asset_rendered_when_export_unchecked`; engine gamemaker; platforms pc, mobile; code type unknown; game types any)
  - Symptom: A text asset that is unchecked for export is still drawn in the GMS2 runtime.
  - Fix: Update to a GameMaker nightly or release that includes the fix. Until then, do not rely on the export checkbox to hide a text asset, and hide it in code or remove it.
  - Root cause: The GMS2 runtime ignored the export setting for text assets. The GMRT runtime did not show the problem.
  - Self-check (runtime): Uncheck export on a text asset, run the game, and check whether the text is drawn. Pass when: The unchecked text asset is not rendered.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/16580

- **Blender glTF export writes texCoord -1 when the mesh has no render-active UV map** (`fm_blender_gltf_texcoord_minus_one_when_no_render_active_uv`; engine blender; platforms pc; code type python; game types any)
  - Symptom: A mesh exported to glTF has a texture coordinate index of -1, and the texture does not show in viewers or engines, when no UV map is marked as active for rendering.
  - Fix: Mark the UV map used by the material as active for rendering before export, or update to a Blender version that includes the export fix. The problem was still present in Blender 5.3.1 and fixed in 5.4 alpha.
  - Root cause: The exporter used the render-active UV map to choose the texture coordinate set. When no UV map was active for rendering, it wrote -1 instead of the UV map the material uses.
  - Self-check (runtime): Export a mesh whose material uses a UV map that is not marked active for rendering, and inspect the material's texCoord in the glTF. Pass when: texCoord is a valid UV set index, and the texture appears.
  - Sources: https://github.com/KhronosGroup/glTF-Blender-IO/issues/2816

- **Blender glTF export gives EXR normal maps the wrong color space** (`fm_blender_gltf_exr_normal_map_wrong_color_space`; engine blender; platforms pc; code type python; game types any)
  - Symptom: A normal map stored as EXR looks wrong after glTF export, with lighting that does not match Blender.
  - Fix: Use a Blender version with the fix, released in 3.3.1, or convert the EXR normal map to PNG before export.
  - Root cause: The exporter treated the EXR normal map with the wrong color space, so the normal values were transformed incorrectly.
  - Self-check (runtime): Export a model with an EXR normal map and compare the lit result in a glTF viewer with Blender. Pass when: The exported normal map lights the same way as in Blender.
  - Sources: https://github.com/KhronosGroup/glTF-Blender-IO/issues/1473

- **Roblox ShadowSoftness has no effect unless LightingStyle is Realistic** (`fm_roblox_shadow_softness_ignored_unless_lighting_realistic`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Changing Lighting.ShadowSoftness does not change how blurry shadows are.
  - Fix: Set Lighting.LightingStyle to Realistic before tuning ShadowSoftness, which ranges from 0 for hard edges to 1 for soft edges.
  - Root cause: ShadowSoftness is only valid when LightingStyle is set to Realistic.
  - Self-check (runtime): Set ShadowSoftness to 0 and then 1 with LightingStyle Realistic, and again with Soft, and compare the shadows. Pass when: Shadow edges change with ShadowSoftness when LightingStyle is Realistic.
  - Sources: https://create.roblox.com/docs/environment/lighting

- **Roblox dynamic clouds do not render when the Clouds object is not under Terrain** (`fm_roblox_clouds_do_not_render_unless_parented_to_terrain`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A Clouds object exists in the place, but no clouds appear in the sky.
  - Fix: Parent the Clouds object under Terrain. It can be placed anywhere for organization or replication, but it only renders under Terrain.
  - Root cause: Clouds only render if the Clouds object is parented under the Terrain class.
  - Self-check (runtime): Move the Clouds object out of Terrain and back, and check whether clouds render. Pass when: Clouds render when the Clouds object is under Terrain.
  - Sources: https://create.roblox.com/docs/environment/clouds

- **Roblox Texture Generator fails when the asset is edited while generation runs** (`fm_roblox_texture_generator_fails_if_asset_edited_during_generation`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Texture generation fails partway through when the asset being textured is modified.
  - Fix: Do not modify the asset in place while texture generation is running. Work on other parts of the experience instead, and back up assets before using the tool, because undoing can be complicated if other edits happened meanwhile.
  - Root cause: Editing the asset before generation completes can cause the process to fail.
  - Self-check (runtime): Start texture generation, edit the asset before it finishes, and check whether generation fails; then repeat without editing. Pass when: Generation completes when the asset is left unchanged.
  - Sources: https://create.roblox.com/docs/studio/texture-generator

- **A Metal compute kernel that reads neighbors and writes the same texture gives order-dependent results** (`fm_ios_metal_compute_reads_and_writes_same_texture`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: A compute kernel updates each pixel from nearby pixels, but reads and writes one texture. Results depend on which pixels the GPU happens to process first, and copying the texture with a blit encoder each pass is slow.
  - Fix: Use two textures, one old and one new. Read the old texture and write the new one, then swap their roles between passes. Do not try to do it with a single texture.
  - Root cause: The GPU runs the kernel in parallel on all pixels, so there is no guaranteed order between a read of a neighbor and that neighbor being written.
  - Self-check (runtime): Run the kernel for many passes with one texture and with ping-pong textures, and compare the results across runs. Pass when: Ping-pong results are stable across runs and match a reference computed from a separate read-only copy.
  - Sources: https://stackoverflow.com/q/38079201, https://stackoverflow.com/a/38689625, Attribution: Stack Overflow question 38079201 by 5666810; answer 38689625 by 6605742; licensed CC BY-SA 3.0; https://stackoverflow.com/q/38079201; content paraphrased

- **Custom per-vertex data passed to an SCNProgram from SCNVector3 values is read at the wrong offsets** (`fm_ios_scnprogram_scnvector3_buffer_layout_mismatch`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: A SceneKit custom program receives per-vertex data built from SCNVector3 values, and the shader reads wrong or shifted values.
  - Fix: Do not use SCNVector3 for data passed into a Metal shader. Use simd types such as float3 or float4. float3 occupies 16 bytes because of alignment padding; to pack exactly 3 floats per vertex, declare the buffer as packed_float3 and write 3 contiguous floats per vertex. Pass the data with material.setValue(_:forKey:) and index it by vertex_id.
  - Root cause: SCNVector3 components are CGFloat, whose size depends on the platform, and float3 is padded to 16 bytes, so the buffer layout does not match what the shader expects.
  - Self-check (runtime): Pass a known per-vertex buffer to the SCNProgram and read back or display the values the shader sees for several vertices. Pass when: Each vertex reads its own three floats.
  - Sources: https://stackoverflow.com/q/53601472, https://stackoverflow.com/a/53604858, Attribution: Stack Overflow question 53601472 by 2464355; answer 53604858 by 155187; licensed CC BY-SA 4.0; https://stackoverflow.com/q/53601472; content paraphrased

- **RealityKit text generated with MeshResource.generateText does not appear** (`fm_ios_realitykit_generate_text_default_font_too_large`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: A RealityKit scene starts, but generated text is not visible, while a box mesh in the same setup shows.
  - Fix: Scale the text entity down, for example to 0.01, 0.01, 0.1, or generate the mesh with a small font such as systemFont(ofSize: 0.1).
  - Root cause: By default, MeshResource.generateText uses a system font that is very large, so the text can be outside the view or too big to see.
  - Self-check (runtime): Generate text with the default font, then with a small font or a scaled entity, and check whether the text is visible. Pass when: The text is visible at the intended size.
  - Sources: https://stackoverflow.com/q/58196819, https://stackoverflow.com/a/58199447, Attribution: Stack Overflow question 58196819 by 12152312; answer 58199447 by 8870196; licensed CC BY-SA 4.0; https://stackoverflow.com/q/58196819; content paraphrased

- **A shader ported from GLSL to Metal is misaligned or flipped** (`fm_ios_glsl_mod_differs_from_metal_fmod_and_y_flips`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: A Shadertoy-style shader ported to Metal on iOS looks misaligned, especially for the first seconds, or appears flipped vertically.
  - Fix: Replace Metal fmod with a GLSL-style mod: x - y * floor(x / y). If the image is flipped, flip the texture coordinate from (u, v) to (u, 1 - v).
  - Root cause: GLSL mod uses floor, rounding toward negative infinity, while Metal fmod uses trunc, rounding toward zero, so negative inputs give different results. Texture coordinate origins can also differ.
  - Self-check (runtime): Evaluate both mod versions for negative inputs and compare the Metal output with the GLSL original. Pass when: The Metal shader matches the GLSL original, including for negative values.
  - Sources: https://stackoverflow.com/q/41169747, https://stackoverflow.com/a/41174230, Attribution: Stack Overflow question 41169747 by 5890118; answer 41174230 by 155187; licensed CC BY-SA 3.0; https://stackoverflow.com/q/41169747; content paraphrased

- **A camera frame used as a SceneKit background looks washed out** (`fm_ios_scenekit_background_camera_texture_washed_out`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: A camera frame converted to an MTLTexture looks correct when inspected, but appears too bright when set as scene.background.contents.
  - Fix: Create the texture with pixel format bgra8Unorm_srgb instead of bgra8Unorm.
  - Root cause: The texture was created with a non-sRGB pixel format, so the background was displayed without the expected sRGB decoding and looked washed out.
  - Self-check (runtime): Set the camera texture as the SceneKit background with both pixel formats and compare brightness with the camera preview. Pass when: The background brightness matches the camera image.
  - Sources: https://stackoverflow.com/q/48653778, https://stackoverflow.com/a/48676878, Attribution: Stack Overflow question 48653778 by 9259291; answer 48676878 by 9259291; licensed CC BY-SA 3.0; https://stackoverflow.com/q/48653778; content paraphrased

- **WebGL cannot read from a texture that is also attached to the framebuffer being written** (`fm_webgl_read_texture_attached_to_bound_framebuffer`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: A pass tries to read texture A and write texture B while both are attached to the same framebuffer, and the result is wrong or undefined.
  - Fix: Use separate framebuffers. Attach only the destination texture to the framebuffer being drawn to, and bind the source texture to a texture unit for sampling. If a pass must write both textures, attach both to a framebuffer used only for writing, and do not sample them in that pass.
  - Root cause: A texture cannot be sampled while it is attached to the currently bound framebuffer, because that is a feedback loop.
  - Self-check (runtime): Draw a pass that samples one texture while writing another, with both attached to one framebuffer and then with separate framebuffers. Pass when: The pass reads the source texture correctly and writes only the destination.
  - Sources: https://stackoverflow.com/q/62071931, https://stackoverflow.com/a/62098498, Attribution: Stack Overflow question 62071931 by 2099522; answer 62098498 by user128511; licensed CC BY-SA 4.0; https://stackoverflow.com/q/62071931; content paraphrased

- **MonoGame DesktopGL Clear leaves the scissor test enabled, so the next draw is clipped away** (`fm_monogame_desktopgl_clear_reenables_pending_disabled_scissor`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: After drawing with the scissor test on, the game disables the scissor test and calls GraphicsDevice.Clear before drawing again. On DesktopGL 3.8.6 the clear can leave the scissor test enabled, and the next draw is clipped by the old scissor rectangle and does not render.
  - Fix: Update to a MonoGame version that fixes the regression from the earlier scissor fix. Until then, apply the disabled rasterizer state with a draw before calling Clear, or avoid changing scissor state immediately before Clear.
  - Root cause: PlatformClear captured _lastRasterizeState.ScissorTestEnable before ApplyState(false). ApplyState could apply the pending disable, but PlatformClear then restored the cached true value and enabled the scissor test again.
  - Self-check (runtime): Render with ScissorTestEnable true, set an empty scissor rectangle, disable the scissor test without drawing, call Clear, then draw with the disabled state. Pass when: Clear clears the whole target, and the following draw is not clipped.
  - Sources: https://github.com/MonoGame/MonoGame/issues/9586

- **Disposed MonoGame DesktopGL render targets are never collected and the render target count keeps rising** (`fm_monogame_desktopgl_disposed_rendertarget_retained_by_framebuffer_cache`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: A profiler shows the RenderTarget2D count increasing and never going down after the render targets are disposed, even after a forced GC.Collect.
  - Fix: Update past MonoGame 3.8.5 to a version that removes disposed non-MSAA render targets from the OpenGL framebuffer cache. Until then, avoid repeatedly creating and disposing render targets on DesktopGL.
  - Root cause: A change for MSAA render targets made PlatformCreateRenderTarget always store the color value in GLColorBuffer, which is 0 for non-MSAA targets. PlatformDeleteRenderTarget only removed cache entries when that value was not 0, so the cache kept strong references to disposed non-MSAA render targets.
  - Self-check (runtime): Create several RenderTarget2D instances, draw to each for one frame, dispose them, force GC.Collect, and compare memory snapshots. Pass when: Disposed render targets are collected and the render target count returns to its baseline.
  - Sources: https://github.com/MonoGame/MonoGame/issues/9485

- **On MonoGame DesktopGL a single-output shader also writes into the other bound render targets** (`fm_monogame_desktopgl_single_output_shader_writes_extra_render_targets`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: With two RenderTarget2D instances bound through SetRenderTargets, drawing with SpriteBatch puts the sprite into both targets on DesktopGL. On WindowsDX, WindowsDX12, DesktopVK and XNA only the first target receives it.
  - Fix: On DesktopGL, do not rely on extra bound targets staying untouched when the shader writes one output. Clear or redraw the extra targets afterwards, or bind only the targets the shader writes. A fix proposed in the issue limits the draw buffers to the first target and sets GL_NONE for the rest.
  - Root cause: glDrawBuffers maps each active draw buffer to a color attachment, and GLSL leaves a fragment output undefined if it is not written. DesktopGL left the extra draw buffers active, so undefined values were written there, unlike the other backends.
  - Self-check (runtime): Bind two render targets, clear both to transparent, draw a sprite with SpriteBatch, then draw both targets to the backbuffer and compare them. Pass when: Only the first render target contains the sprite, matching the DirectX and Vulkan backends.
  - Sources: https://github.com/MonoGame/MonoGame/issues/9507

- **MonoGame DX12 draws nothing after GetBackBufferData is called mid-frame** (`fm_monogame_dx12_backbuffer_read_mid_frame_drops_bound_render_targets`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: A frame draws with DrawUserPrimitives, calls GraphicsDevice.GetBackBufferData, then draws again. On DX12 the second draw renders nothing.
  - Fix: Update to a MonoGame version that restores bound render targets after a mid-frame command buffer reset. Until then, avoid reading back buffer or texture data in the middle of a frame, or rebind the render target before drawing again.
  - Root cause: Reading the back buffer resets the command buffer mid-frame, which unbinds render targets, and they are not rebound before the next draw.
  - Self-check (runtime): On DX12, draw, call GetBackBufferData, then draw again in the same frame, and check that the second draw appears. Pass when: The second draw renders to the same render target or backbuffer as the first.
  - Sources: https://github.com/MonoGame/MonoGame/issues/9609

- **A MonoGame DesktopGL backbuffer set to ColorSRgb displays darker than it should** (`fm_monogame_desktopgl_colorsrgb_backbuffer_not_encoded`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: With PreferredBackBufferFormat set to SurfaceFormat.ColorSRgb on DesktopGL, rendered colors look noticeably darker than on WindowsDX.
  - Fix: Update to a MonoGame version that enables GL_FRAMEBUFFER_SRGB for sRGB targets on DesktopGL. Until then, use a non-sRGB backbuffer and do gamma conversion in a shader, or accept the difference.
  - Root cause: The framebuffer format was set correctly, so textures were decoded from sRGB when sampled, but GL_FRAMEBUFFER_SRGB was never enabled, so writes were not encoded to sRGB. The display then interprets the linear bytes as sRGB.
  - Self-check (runtime): On DesktopGL, set the backbuffer to ColorSRgb, clear to linear 0.5 gray, and read the displayed pixel. Pass when: The displayed pixel is about (187, 187, 187), not about (127, 127, 127).
  - Sources: https://github.com/MonoGame/MonoGame/issues/9337

### Wave 33 Thin-Coverage Challenge Playbook & Micro-Insights

#### Roblox modular AudioPlayer/AudioEmitter produces silence when AudioWire links or AudioListener are missing (`ch_roblox_audio_api_missing_wire_silent_emitter`)
- **Symptom:** `AudioPlayer:Play()` runs and `IsPlaying` is true, yet no sound is audible in Studio or live clients.
- **Fix:** Verify the full signal graph exists: `AudioPlayer` -> `Wire` -> `AudioEmitter` (spatial) -> `AudioListener` (on Camera or character) -> `Wire` -> `AudioDeviceOutput` (or `AudioPlayer` -> `Wire` -> `AudioDeviceOutput` for 2D UI audio), and check `Wire.Connected` is true.
- **Micro-insights:**
  - Legacy `Sound` auto-routes to the default output; modular `AudioPlayer` does not emit anything until wired.
  - Setting `SoundService.DefaultListenerLocation` controls where Roblox creates the default `AudioListener`.
- **Self-check (runtime):** On boot, traverse all `AudioPlayer` instances and assert each has an outgoing `Wire` with `Connected == true` reaching an `AudioDeviceOutput` or active `AudioEmitter`.
- **Sources:** [1](https://create.roblox.com/docs/audio/objects)

#### Roblox AudioEmitter spatial sound cuts off abruptly or stays too loud with misconfigured DistanceAttenuation (`ch_roblox_audio_emitter_distance_attenuation_dropoff`)
- **Symptom:** Spatialized Roblox audio either remains audible across the whole map or drops to silence abruptly a few studs away.
- **Fix:** Configure `AudioEmitter:SetDistanceAttenuation()` with an explicit distance-to-gain table ending at `0` at the intended max stud radius, and assign distinct `AudioInteractionGroup` tags so unrelated zones do not bleed.
- **Micro-insights:**
  - `SetDistanceAttenuation` maps distance in studs to linear gain `[0, 1]`; always terminate the curve at `0` so distant emitters stop consuming mix headroom.
  - Pair `AudioEmitter` with `AudioFader` on category buses for clean volume sliders.
- **Self-check (runtime):** Move the listener to `maxDistance + 5` studs from each `AudioEmitter` category and verify `GetDistanceAttenuation()` evaluates to 0.
- **Sources:** [1](https://create.roblox.com/docs/audio/objects)

#### MonoGame DX12 GetData on an active RenderTarget leaves resource state invalid and crashes Xbox (`ch_monogame_dx12_getdata_active_rendertarget_invalid_state`)
- **Symptom:** DX12 debug layer warns of invalid resource state on Windows and the game crashes on Xbox during screenshot or CPU texture readback.
- **Fix:** Unbind the render target (`GraphicsDevice.SetRenderTarget(null)`) before calling `GetData()`, or copy to a separate staging/non-active target prior to readback.
- **Micro-insights:**
  - DX12 requires explicit resource barrier transitions from `RENDER_TARGET` to `COPY_SOURCE`; reading while bound breaks the transition.
  - Run with the DX12 debug layer enabled on Windows to catch Xbox-fatal barrier bugs early.
- **Self-check (runtime):** Run with DX12 debug validation enabled and assert `GraphicsDevice.GetRenderTargets()` does not contain the target before any `GetData()` call.
- **Sources:** [1](https://github.com/MonoGame/MonoGame/issues/9368)

#### MonoGame DX12 mid-frame command buffer reset silently drops bound RenderTargets (`ch_monogame_dx12_midframe_command_buffer_reset_drops_rt`)
- **Symptom:** Post-processing or offscreen UI passes suddenly render blank or overwrite the backbuffer on DX12 after a mid-frame texture upload.
- **Fix:** Batch all dynamic texture uploads before starting render-target passes, and re-bind `GraphicsDevice.SetRenderTarget(...)` explicitly whenever a mid-frame flush or sync cannot be avoided.
- **Micro-insights:**
  - Tracked in MonoGame/MonoGame#9609; DX12 command list resets clear OMSetRenderTargets state.
  - Structuring frames as Upload Phase -> Offscreen Passes -> Backbuffer Composite avoids mid-pass flushes.
- **Self-check (runtime):** Trigger a dynamic `Texture2D.SetData` mid-frame while rendering to an offscreen target and verify the offscreen target receives all post-upload draw calls.
- **Sources:** [1](https://github.com/MonoGame/MonoGame/issues/9609)

#### MonoGame DesktopGL disposing RenderTarget2D from a worker thread causes exception or deadlock (`ch_monogame_desktopgl_dispose_rendertarget_worker_thread_deadlock`)
- **Symptom:** Rare hangs or OpenGL exceptions occur during scene transitions or garbage collection in MonoGame DesktopGL.
- **Fix:** Always call `Dispose()` on all GPU resources (`RenderTarget2D`, `Texture2D`, `Effect`) deterministically on the main graphics thread during unload/scene-switch, never from background threads or finalizers.
- **Micro-insights:**
  - OpenGL contexts are thread-affine; MonoGame's `Threading.BlockOnUIThread` inside off-thread `Dispose` can deadlock if the main thread is waiting on the worker.
  - Documented in MonoGame/MonoGame#7991.
- **Self-check (runtime):** Assert `Thread.CurrentThread.ManagedThreadId == mainThreadId` in a debug wrapper around every `RenderTarget2D.Dispose()` call during stress scene reloads.
- **Sources:** [1](https://github.com/MonoGame/MonoGame/issues/7991)

#### MonoGame DesktopGL OpenAL fails to follow OS audio output device changes (`ch_monogame_openal_audio_device_switch_silent`)
- **Symptom:** Players plug in a USB/Bluetooth headset mid-session and game audio stays on speakers or goes silent until restart.
- **Fix:** Use OpenAL Soft's `ALC_SOFT_system_events` / device-reopen extension (or upgrade to MonoGame's updated OpenAL Soft runtime / FAudio backend) and provide an in-game Audio Output Device refresh option.
- **Micro-insights:**
  - Legacy OpenAL has no built-in OS default-device-change notification; OpenAL Soft's `alcReopenDeviceSOFT` or FAudio is required.
  - Tracked in MonoGame/MonoGame#8695.
- **Self-check (runtime):** During QA on PC, switch the OS default playback device while BGM is playing and verify audio migrates to the new output within 2 seconds.
- **Sources:** [1](https://github.com/MonoGame/MonoGame/issues/8695)

#### libGDX macOS HDPIMode.Logical produces wrong glViewport size after window resize (`ch_libgdx_macos_hdpi_logical_viewport_resize_mismatch`)
- **Symptom:** After resizing a libGDX window on macOS Retina, the game renders in the bottom-left quadrant with black borders.
- **Fix:** Use `HdpiUtils.glViewport(x, y, width, height)` (or `Gdx.graphics.getBackBufferWidth()` / `getBackBufferHeight()`) inside `resize(int width, int height)` and ensure `Viewport.update(width, height, true)` uses consistent coordinate mode.
- **Micro-insights:**
  - On Retina macOS, logical window dimensions are half the physical framebuffer pixel dimensions.
  - Documented in libgdx/libgdx#6888.
- **Self-check (runtime):** Resize the game window on a 2x Retina display and assert rendered pixels fill 100% of the backbuffer bounds.
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/6888)

#### libGDX 1.13.0 GWT builds break Scene2D TextField rendering due to SpriteBatch vertex handling (`ch_libgdx_gwt_textfield_spritebatch_regression`)
- **Symptom:** TextField text or cursor fails to render or garbles in GWT HTML5 exports after upgrading to libGDX 1.13.0.
- **Fix:** Upgrade past the fixed libGDX 1.13.x patch release (or apply the GWT `SpriteBatch` patch) and run an automated HTML5 UI smoke test covering `TextField` input before promoting any libGDX version bump.
- **Micro-insights:**
  - GWT compiles Java to JS with different `Float32Array`/buffer semantics than JVM LWJGL3, so UI batch regressions can be web-only.
  - Tracked and resolved in libgdx/libgdx#7480.
- **Self-check (runtime):** Launch the GWT build in headless Chromium, type into a Scene2D `TextField`, and verify non-blank glyph pixels render inside the field bounds.
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/7480)

#### WebGL2 signed integer 3D textures return undefined values with sampler3D; use isampler3D (`ch_webgl2_integer_3d_texture_requires_isampler3d`)
- **Symptom:** A WebGL2 3D texture with `Int16Array` / `R16I` data uploads without GL errors, but shader lookups always return zeros or garbage.
- **Fix:** Declare the shader uniform as `highp isampler3D` (or `usampler3D` for unsigned integer formats), capture `texture()` into an `ivec4` (or `uvec4`), and use `NEAREST` filtering since integer textures are not linearly filterable.
- **Micro-insights:**
  - GLSL ES 3.00 Section 8.8 specifies strict sampler-to-internal-format matching: float -> `sampler3D`, signed int -> `isampler3D`, unsigned int -> `usampler3D`.
  - Integer textures in WebGL2 also require `GL_NEAREST` min/mag filters or the texture is considered incomplete.
  - Attribution: paraphrased from verified Stack Overflow Q&A 37586193 (CC BY-SA 4.0).
- **Self-check (runtime):** Upload a known constant `Int16Array` (e.g. 400) to an `R16I` `TEXTURE_3D`, sample via `isampler3D` into a test render target, and assert the decoded value equals 400.
- **Sources:** [1](https://stackoverflow.com/q/37586193)

#### Three.js GPU shader geometry analysis encodes positions in RGBA render target for readRenderTargetPixels (`ch_threejs_shader_readback_rgba_render_target_pixels`)
- **Symptom:** Per-vertex CPU geometry analysis stalls the browser main thread on large meshes.
- **Fix:** Render the mesh into a `WebGLRenderTarget`, pack `0.5 * (ndcPos + 1.0)` into `gl_FragColor.rgb` and the binary/scalar tag into `gl_FragColor.a`, then read back via `renderer.readRenderTargetPixels` on demand (not every frame).
- **Micro-insights:**
  - NDC positions in `[-1, 1]` must be remapped to `[0, 1]` (`0.5 * (pos + 1.0)`) before writing to an unsigned-byte render target.
  - Use a float/half-float render target (`THREE.HalfFloatType`) if 8-bit quantization precision is insufficient.
  - Attribution: paraphrased from verified Stack Overflow Q&A 44096746 (CC BY-SA 4.0).
- **Self-check (runtime):** Render a known unit cube to the analysis target, call `readRenderTargetPixels`, and verify decoded RGB positions match expected NDC bounds within tolerance.
- **Sources:** [1](https://stackoverflow.com/q/44096746)

#### PlayCanvas WebGL MRT render targets with MSAA allocate color renderbuffers twice (consider_but_test) (`ch_playcanvas_webgl_mrt_msaa_double_renderbuffer_alloc`)
- **Symptom:** WebGL2 context loss or mobile browser tab crashes occur when enabling MSAA on deferred/MRT render targets in PlayCanvas.
- **Fix:** Update to a PlayCanvas engine build with the MRT MSAA allocation fix (playcanvas/engine#10430), or disable MSAA on G-buffer MRTs and apply post-process FXAA/TAA instead.
- **Micro-insights:**
  - Deferred G-buffer MRTs with MSAA already multiply bandwidth and VRAM by sample count (4x); double allocation turns 4x into 8x.
  - Memory impact was not benchmarked in the issue; measure GPU memory on target mobile Safari/Chrome before enabling MSAA+MRT.
- **Self-check (measure):** Profile WebGL renderbuffer allocations via Spector.js and verify each MRT color attachment allocates exactly one multisampled storage buffer.
- **Sources:** [1](https://github.com/playcanvas/engine/issues/10430)

#### Unbinding GL_ELEMENT_ARRAY_BUFFER to 0 while VAO is bound stores null index buffer and crashes draw (`ch_gles_vao_unbind_element_array_buffer_null_crash`)
- **Symptom:** `glDrawElements` crashes with `EXC_BAD_ACCESS` / `memmove` or draws nothing after VAO initialization cleans up buffers.
- **Fix:** Unbind the VAO first (`glBindVertexArray(0)`) BEFORE unbinding `GL_ELEMENT_ARRAY_BUFFER` (or leave the element array buffer bound inside the VAO permanently).
- **Micro-insights:**
  - Unlike `GL_ARRAY_BUFFER` (which is latched per-attribute by `glVertexAttribPointer`), `GL_ELEMENT_ARRAY_BUFFER` binding is stored directly in the active VAO.
  - This exact rule applies identically to OpenGL ES 2.0/3.0 on iOS, desktop OpenGL, and WebGL2 `createVertexArray()`.
  - Attribution: paraphrased from verified Stack Overflow Q&A 10545479 (CC BY-SA 4.0).
- **Self-check (static):** Inspect VAO setup helpers and assert `glBindVertexArray(0)` always precedes any `glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, 0)` call.
- **Sources:** [1](https://stackoverflow.com/q/10545479)

### Wave 34 Thin-Coverage Challenge Playbook & Micro-Insights

#### Armory / ArmorPaint Lit mode still shows glossy HDRI reflections at 100% roughness (`ch_armory_hdri_reflections_at_full_roughness`)
- **Symptom:** Matte surfaces authored at 100% roughness render with visible environment-map reflections in the Lit viewport (reported on macOS Metal and Windows Direct3D12 builds).
- **Fix:** Update to the fixed Armory/ArmorPaint Lit-mode IBL shader or clamp specular IBL contribution using the full prefiltered mip chain and roughness-squared energy attenuation; validate roughness channel export in linear space.
- **Micro-insights:**
  - Roughness regression reappeared on D3D12 v1.1 builds even after an earlier Metal fix, so test matte calibration spheres (roughness = 1.0, metallic = 0.0) per backend.
  - Always inspect the exported roughness map directly in single-channel view to distinguish viewport IBL bugs from sRGB-encoded roughness textures.
- **Self-check (runtime):** Render a calibration sphere with metallic=0.0 and roughness=1.0 under a high-contrast HDRI and assert peak specular highlight variance stays below matte Lambertian bounds.
- **Sources:** [1](https://github.com/armory3d/armory/issues/1241)

#### Armory throws framebuffer pipeline bound to render target error on first 2D View open (`ch_armory_framebuffer_pipeline_bound_on_first_2d_view`)
- **Symptom:** An error popup appears the first time the 2D View is opened in a session, interrupting texture painting or corrupting the 2D preview pass.
- **Fix:** Apply Armory commit 395a4147 (or newer build) that matches the 2D View pipeline attachment descriptor to the active render target, and ensure offscreen 2D render targets are initialized before pipeline binding.
- **Micro-insights:**
  - Render-target format mismatches often surface only on the first lazy initialization of a secondary viewport panel.
  - Graphics validation layers catch pipeline-vs-framebuffer attachment mismatches immediately in CI smoke tests.
- **Self-check (runtime):** Launch headless/UI smoke test opening the 2D View panel on a fresh project with GPU validation enabled and assert zero framebuffer-pipeline errors.
- **Sources:** [1](https://github.com/armory3d/armory/issues/2232)

#### Armory UDIM tiles overlap in path-traced mode even when Lit mode displays cleanly (`ch_armory_udim_uv_overlap_pathtraced_mode`)
- **Symptom:** UDIM textures overlap across shells in path-traced mode and strokes fail to paint seamlessly across UDIM tile boundaries.
- **Fix:** Use an updated Armory build with UDIM tile-offset support in the path-tracer shader, or bake/verify per-tile UV bounds (`floor(u)`, `floor(v)`) before exporting multi-tile character assets.
- **Micro-insights:**
  - Raster Lit mode and hardware/software path-tracing often run separate UV-wrapping shaders; never assume Lit-mode UDIM parity guarantees path-traced parity.
  - Keep UV shells strictly inside their `[n, n+1)` tile with >= 4 px padding so bilinear filtering does not bleed across UDIM seams.
- **Self-check (runtime):** Load a 2-tile UDIM test mesh with distinct solid colors on tiles 1001 and 1002 and assert both Lit and path-traced renders display separate colors without overlap.
- **Sources:** [1](https://github.com/armory3d/armory/issues/1168)

#### Armory merge-layer-down with masks produces corrupt output before first stroke initializes buffer (`ch_armory_merge_layers_down_mask_first_stroke`)
- **Symptom:** Flattening masked paint layers yields corrupted alpha or unexpected color shifts compared to the live layer stack preview.
- **Fix:** Update to the patched Armory layer-merge pipeline and clear/initialize every new layer and mask render target explicitly before compositing; compare flattened export against live viewport render.
- **Micro-insights:**
  - Live layer-stack compositing and offline merge-down passes can diverge whenever blend-mode alpha premultiplication or uninitialized mask textures differ.
  - Export a flattened test texture and diff its RGBA histogram against the viewport preview in automated asset checks.
- **Self-check (runtime):** Create two masked mix-mode layers, merge down, and assert max per-channel pixel delta against the pre-merge live composite is within 2/255.
- **Sources:** [1](https://github.com/armory3d/armory/issues/2181)

#### libGDX ANGLE backend fails to render large non-square textures with mipmap filters (`ch_libgdx_angle_non_cubic_mipmap_texture_missing`)
- **Symptom:** Large non-square atlases or UI sheets vanish or render blank on ANGLE/GLEmulation when `TextureFilter.MipMapLinearLinear` (or other mipmap filter) is enabled.
- **Fix:** Verify full mipmap chain generation (`useMipMaps = true`) or pack atlases into square power-of-two pages (e.g., 2048x2048), or disable mipmap minification filters for 2D UI sheets on ANGLE.
- **Micro-insights:**
  - Square 2048x2048 pages pass while non-square 2048x1024 mipmapped textures fail on incomplete mipmap chain emulation.
  - For pixel-crisp 2D HUD atlases, `Linear`/`Nearest` without mipmaps avoids both the ANGLE bug and 33% mipmap VRAM overhead.
- **Self-check (runtime):** Render a non-square mipmapped test texture (2048x1024) on ANGLE/GLEmulation and assert non-black sampled center pixels and zero `GL_INVALID_OPERATION` errors.
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/6909)

#### libGDX IsometricTiledMapRenderer clips visible edge tiles due to screen-space culling bounds (`ch_libgdx_isometric_tiled_map_renderer_tile_clipping`)
- **Symptom:** Isometric tiles pop in and out abruptly along the top, bottom, or side screen edges instead of scrolling smoothly.
- **Fix:** Pad the camera view bounds passed to `setView(camera)` (or subclass `IsometricTiledMapRenderer` to expand `row1`/`row2`/`col1`/`col2` by at least 1–2 tiles plus max tall-tile height margin).
- **Micro-insights:**
  - Tall isometric props (walls, trees) extend above their base diamond footprint; padding culling bounds by `tileHeight * maxPropHeightInTiles` prevents pop-in.
  - Isometric diamond projection maps axis-aligned viewport corners to rotated grid extremes, so off-by-one integer truncation clips border diamonds.
- **Self-check (runtime):** Pan an orthographic camera across an isometric TMX map and assert zero blank background gaps along all four viewport borders.
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/5157)

#### SceneKit custom Metal depth integration breaks occlusion unless usesReverseZ and projection match (`ch_ios_scenekit_metal_depth_buffer_reverse_z`)
- **Symptom:** Custom Metal geometry draws completely behind or in front of SceneKit meshes despite sharing the depth attachment.
- **Fix:** Query SceneKit's active camera projection matrix and `usesReverseZ` flag, match the Metal depth stencil compare function (`greaterEqual` for reverse-Z, `lessEqual` for standard Z), and clear depth to `0.0` (reverse-Z) or `1.0` accordingly.
- **Micro-insights:**
  - SceneKit enables reverse-Z on modern Metal devices for far-plane precision, mapping near=1.0 and far=0.0.
  - Attribution: paraphrased from verified Stack Overflow Q&A 75356379 (CC BY-SA 4.0).
- **Self-check (runtime):** Render a Metal quad intersecting a SceneKit cube and verify correct front/back depth intersection with both `usesReverseZ = true` and `false`.
- **Sources:** [1](https://stackoverflow.com/q/75356379)

#### SceneKit dissolve VFX via fragment shader modifier using noise-threshold discard (`ch_ios_scenekit_dissolve_fragment_modifier_noise_threshold`)
- **Symptom:** Attempting to animate dissolve via material `transparency` fades the entire mesh uniformly or triggers alpha-sorting artifacts instead of crisp edge burn.
- **Fix:** Attach an `SCNShaderModifierEntryPoint.fragment` modifier that samples a grayscale noise texture at `_surface.diffuseTexcoord`, discards fragments where `noise < u_dissolve`, and adds an emissive edge band where `noise < u_dissolve + edgeWidth`.
- **Micro-insights:**
  - Keep the material opaque (`transparencyMode = .aOne`, no alpha blend) when using `discard_fragment()` so depth sorting stays rock solid.
  - Attribution: paraphrased from verified Stack Overflow Q&A 54562128 (CC BY-SA 4.0).
- **Self-check (runtime):** Sweep `u_dissolve` from 0.0 to 1.0 in a SceneKit test harness and verify full visibility at 0.0, glowing edge band at 0.5, and zero rendered pixels at 1.0.
- **Sources:** [1](https://stackoverflow.com/q/54562128)

#### OpenGL ES 2.0 NPOT textures render black unless min/mag linear and clamp-to-edge with no mipmaps (`ch_ios_gles2_npot_texture_requires_linear_clamp`)
- **Symptom:** NPOT images (e.g., 300x200 UI banners or camera frames) upload without GL errors yet draw completely black on iOS OpenGL ES 2.0.
- **Fix:** Set `GL_TEXTURE_MIN_FILTER` and `GL_TEXTURE_MAG_FILTER` to `GL_LINEAR` (or `GL_NEAREST`), set `GL_TEXTURE_WRAP_S` and `GL_TEXTURE_WRAP_T` to `GL_CLAMP_TO_EDGE`, and never call `glGenerateMipmap` on NPOT textures under ES 2.0.
- **Micro-insights:**
  - Default OpenGL ES texture state uses `GL_NEAREST_MIPMAP_LINEAR` and `GL_REPEAT`, which immediately invalidates any NPOT texture.
  - Attribution: paraphrased from verified Stack Overflow Q&A 11069441 (CC BY-SA 4.0).
- **Self-check (static):** Assert texture loader checks `(w & (w-1)) != 0 || (h & (h-1)) != 0` and forces `GL_CLAMP_TO_EDGE` + non-mipmap `GL_LINEAR`/`GL_NEAREST`.
- **Sources:** [1](https://stackoverflow.com/q/11069441)

#### GLSL GL_HALF_FLOAT flushes values below 2^-14 (~0.000061) to zero on Apple GPUs (`ch_ios_glsl_half_float_denormal_truncation_threshold`)
- **Symptom:** Small HDR weights, depth deltas, or physics/shader accumulation values like `0.000013` silently truncate to `0.0` on iPad Air and newer Apple GPUs while working on older hardware or desktop.
- **Fix:** Promote textures and shader variables storing values below `6.1e-5` (or above `65504`) to 32-bit `GL_FLOAT` / `highp`, or rescale stored values by a known constant factor before writing to half-float targets.
- **Micro-insights:**
  - Exact micro-threshold: `2^-14 = 0.00006103515625`; any positive half-float smaller than `6.1e-5` risks flush-to-zero on mobile tile GPUs.
  - Attribution: paraphrased from verified Stack Overflow Q&A 28763410 (CC BY-SA 4.0).
- **Self-check (static):** Audit shader targets and uniforms for `GL_HALF_FLOAT`/`mediump` storing sub-`1e-4` values and require `GL_FLOAT`/`highp` or explicit scaling.
- **Sources:** [1](https://stackoverflow.com/q/28763410)

#### Emscripten / WebGL2 rejects desktop `#version 300 core` shaders; must use `#version 300 es` (`ch_webgl2_emscripten_version_300_es_not_core`)
- **Symptom:** Shader compilation fails in browser consoles with GLSL version errors when running an Emscripten WebGL2 build that compiled cleanly on desktop OpenGL.
- **Fix:** Emit `#version 300 es` as the first line of every WebGL2 vertex and fragment shader (plus an explicit `precision highp float;` in fragment shaders) using build-time `#ifdef __EMSCRIPTEN__` or shader cross-compilation.
- **Micro-insights:**
  - `#version 300 es` must be on line 1 with zero leading whitespace or comments before it.
  - Attribution: paraphrased from verified Stack Overflow Q&A 45002119 (CC BY-SA 4.0).
- **Self-check (static):** Lint all WebGL2/Emscripten shader sources in CI to assert line 1 equals `#version 300 es` and reject `#version .* core`.
- **Sources:** [1](https://stackoverflow.com/q/45002119)

#### WebGL2 multiple Uniform Buffer Objects fail unless block indices are queried and bound explicitly (`ch_webgl2_multiple_ubo_requires_block_index_and_binding`)
- **Symptom:** A second UBO reads zeros or receives data from the first UBO in WebGL2 shaders.
- **Fix:** For every uniform block in a linked program, call `const idx = gl.getUniformBlockIndex(program, blockName)`, assign a distinct binding slot with `gl.uniformBlockBinding(program, idx, slot)`, and bind the GPU buffer with `gl.bindBufferBase(gl.UNIFORM_BUFFER, slot, buffer)`.
- **Micro-insights:**
  - GLSL ES 3.00 (WebGL2) does not support `layout(binding = N)` qualifiers inside shaders, so JS-side `gl.uniformBlockBinding` is mandatory.
  - Attribution: paraphrased from verified Stack Overflow Q&A 44629165 (CC BY-SA 4.0).
- **Self-check (runtime):** Assert `gl.getUniformBlockIndex(prog, name) !== gl.INVALID_INDEX` and verify distinct non-colliding binding slots for every UBO at shader link time.
- **Sources:** [1](https://stackoverflow.com/q/44629165)

### Wave 35 Thin-Coverage Challenge Playbook & Micro-Insights

#### PlayCanvas layers created after a camera render pass are not drawn (`fm_playcanvas_layers_added_after_renderpass_not_drawn`)
- **Symptom:** Enabling a render pass on a camera makes gizmos or other layers added later disappear.
- **Fix:** Update to an engine version that includes the render-pass fix, which passes the flipY value through to the internal SceneColor render target. If stuck on an older version, check whether the internal SceneColor target has the wrong flipY.
- **Core insight:** Layers added after a PlayCanvas render pass vanished because the internal SceneColor target had the wrong flipY.
- **Micro-insights:**
  - The cause was an internal render target called SceneColor; changing its flipY in devtools restored the drawing.
  - The fix passes flipY on to the render target inside RenderPassCameraFrame when a render target is passed.
- **Self-check (runtime):** Enable a camera render pass, add a layer afterwards, render, and assert pixels from that layer are present. Pass when: Layers added after the render pass are visible.
- **Sources:** [1](https://github.com/playcanvas/engine/issues/6949)

#### PlayCanvas unified Gaussian splatting loses quality with more than one splat entity (`fm_playcanvas_unified_gaussian_splats_lose_quality`)
- **Symptom:** With unified rendering enabled on more than one Gaussian splat entity, image quality degrades noticeably, while a single splat looks correct.
- **Fix:** Upgrade to PlayCanvas engine v2.13.5 or later, where the multi-entity unified splatting quality loss was fixed and confirmed.
- **Core insight:** Unified Gaussian splatting degraded with multiple entities until engine v2.13.5.
- **Micro-insights:**
  - A single splat rendered correctly without ordering; the loss appeared only with unified mode and multiple entities.
  - The reporter confirmed the fix in commit 81bb3b1, released as v2.13.5.
- **Self-check (runtime):** Render two splat entities with unified enabled and compare against separate rendering; assert no visible quality loss. Pass when: Unified multi-entity splats match the quality of separate rendering.
- **Sources:** [1](https://github.com/playcanvas/engine/issues/7993)

#### PixiJS creates too many WebGL contexts when views are destroyed and recreated (`fm_pixijs_too_many_webgl_contexts_on_navigation`)
- **Symptom:** Navigating between several PixiJS or three.js views eventually warns about too many active WebGL contexts.
- **Fix:** Keep one renderer and its canvas, detach the canvas from the DOM when leaving, and reattach the same canvas when returning, instead of destroying and recreating the renderer.
- **Core insight:** Reuse and reattach one PixiJS canvas instead of recreating renderers, or the browser runs out of WebGL contexts.
- **Micro-insights:**
  - Saving the PIXI.Application or renderer instance also saves its canvas (the view property).
  - Detaching and reappending the view instead of destroying it solved the reported case.
- **Self-check (runtime):** Navigate between views repeatedly and count created canvases/contexts; assert the count stays constant. Pass when: Repeated navigation reuses one context and never hits the context limit.
- **Sources:** [1](https://github.com/pixijs/pixijs/issues/2233)

#### Phaser runtime texture atlas is flipped vertically after WebGL context loss (`fm_phaser_runtime_atlas_flipped_after_context_loss`)
- **Symptom:** A texture atlas built at runtime from an offscreen canvas comes back flipped on the Y axis after context loss and recovery.
- **Fix:** Update Phaser past the fix in commit 9a5b51dd. To diagnose, list textures whose flipY is set; in the reported case the flipped texture was only 1x1 and did not need flipping, yet it left flip state behind.
- **Core insight:** A tiny texture that did not need flipping left flip state behind, so a runtime atlas came back upside down after context loss.
- **Micro-insights:**
  - The flipped texture was only 1x1 in size, so it doesn't even need flipping.
  - Runtime atlases created from a blob URL of an offscreen canvas were affected on context recovery.
- **Nearby-solution trace:** ch_webgl_context_lost_restore
- **Self-check (runtime):** Force a context loss and restore, then compare the runtime atlas orientation with the original. Pass when: Runtime atlases keep their orientation after context restore.
- **Sources:** [1](https://github.com/phaserjs/phaser/issues/6745)

#### GameMaker leaves a ghost of the sprite when the room background is not cleared (`fm_gamemaker_ghost_sprite_when_background_draw_disabled`)
- **Symptom:** A moving sprite leaves copies of itself behind, like a trail stuck in the background.
- **Fix:** Re-enable the room option that draws the background, or clear the screen yourself each frame.
- **Core insight:** Sprite ghosts are uncleared previous frames; draw or clear the background every frame.
- **Micro-insights:**
  - The ghost appeared after the background drawing checkbox in the room was disabled.
  - The trail is previous frames that were never cleared.
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Move the sprite and capture frames; assert pixels at previous positions match the background. Pass when: No ghost copies remain after the sprite moves.
- **Sources:** [1](https://stackoverflow.com/questions/44550737)

#### Blender glTF material with roughness 0 shows no reflection in three.js (`fm_blender_gltf_zero_roughness_needs_environment_map`)
- **Symptom:** A Principled BSDF material with roughness 0 looks reflective in Blender but dull in three.js.
- **Fix:** Add an HDR environment map: load it with RGBELoader, process it with PMREMGenerator, and assign it to Scene.environment. Use sRGB output and tone mapping like the official glTF example.
- **Core insight:** A roughness 0 glTF material needs an environment map to show reflections in three.js.
- **Micro-insights:**
  - A mirror-like surface reflects its surroundings; without an environment there is nothing to reflect.
  - Ensure to work in sRGB color space and use tone mapping.
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Render the model with and without Scene.environment and assert reflective materials show reflections. Pass when: Roughness 0 materials show reflections.
- **Sources:** [1](https://stackoverflow.com/questions/68051024)

#### Blender glTF export with spec/gloss materials renders partly black (`fm_blender_gltf_spec_gloss_material_renders_partly_black`)
- **Symptom:** Some materials on an exported character render partly black in three.js or react-three-fiber, and adding lights does not help.
- **Fix:** Convert the materials from specular/glossiness to metal/rough before export, because glTF core uses the metal/rough model.
- **Core insight:** Spec/gloss materials can render partly black after glTF export; convert them to metal/rough.
- **Micro-insights:**
  - Changing ambient, directional and environment lights did not fix it.
  - Converting from spec/gloss to metal/rough solved it.
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Load the exported model and assert no material renders black where Blender shows color. Pass when: All materials render with their intended colors.
- **Sources:** [1](https://stackoverflow.com/questions/76974496)

#### Armory instanced models pop or show broken materials when instancing is set up inconsistently (`fm_armory_instancing_setup_causes_material_popping`)
- **Symptom:** Meshes pop visually, or custom shaders break, when some objects meant to be instanced do not use instancing.
- **Fix:** Set up instancing the same way for every object that should share it, following Armory's instancing guide; objects without instancing have no instance position value.
- **Core insight:** Mixed instancing setup leaves some objects without instance data, causing popping.
- **Micro-insights:**
  - Some objects (grass 4) do not use instancing, so there simply is no value for ipos.
  - Adding a particle emitter was reported to break custom GLSL shaders.
- **Self-check (runtime):** Render the instanced scene and assert no popping and correct materials on all instances. Pass when: All instanced objects render consistently.
- **Sources:** [1](https://github.com/armory3d/armory_legacy/issues/2072)

#### Armory concave side of a half sphere looks convex because normals are inverted (`fm_armory_inverted_normals_make_concave_look_convex`)
- **Symptom:** The inside of a half sphere or cylinder renders as if seen from outside, so a panorama viewer cannot show the inside.
- **Fix:** Check normal direction: invert the normals so they face the camera inside the shape, and set culling to match.
- **Core insight:** A concave interior that looks convex usually has normals facing the wrong way.
- **Micro-insights:**
  - In the working file the normals are inverted compared to the original file.
  - The problem reproduced on both AMD and Nvidia cards.
- **Self-check (runtime):** View the inside of the shape and assert the concave surface is visible and lit correctly. Pass when: The concave interior renders correctly.
- **Sources:** [1](https://github.com/armory3d/armory_legacy/issues/2551)

#### WebGL mipmap seams appear where texture blending branches (`fm_webgl_mipmap_seams_from_derivatives_in_branching`)
- **Symptom:** Terrain texture blending shows seams at blend boundaries when mipmaps are on; disabling mipmaps removes seams but makes distance grainy.
- **Fix:** Sample every texture unconditionally, then blend the results, or supply explicit gradients with textureGrad, instead of sampling inside branches.
- **Core insight:** Texture samples inside branches get undefined mipmap derivatives; sample outside the branch.
- **Micro-insights:**
  - Automatically computed gradients use local differencing between neighboring pixels.
  - Derivatives are undefined when a function evaluates for one pixel but not for nearby pixels.
  - The working shader always samples the textures, no matter if their result is used or not.
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Render the blended terrain and compare seam pixels against a reference rendered with explicit gradients. Pass when: No mipmap seams appear at blend boundaries.
- **Sources:** [1](https://stackoverflow.com/questions/14765517)

#### WebGL repeated textures distort or shake when texture coordinates are large (`fm_webgl_large_texture_coordinates_exceed_interpolator_precision`)
- **Symptom:** A large surface covered with many texture repeats shows distorted or shaking textures when the camera rotates.
- **Fix:** Subdivide the geometry so each piece uses smaller texture coordinates, shifting coordinates by integer steps so they stay close to 0.
- **Core insight:** Large repeated texture coordinates exceed interpolator precision; subdivide and keep coordinates near zero.
- **Micro-insights:**
  - Texture interpolator units have considerably lower precision than floats, historically as low as 16 bits on older GeForce cards.
  - Large texture coordinates on large geometry exceed interpolator precision.
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Rotate the camera over the tiled surface and compare texels with a subdivided reference. Pass when: Repeated textures stay stable during camera rotation.
- **Sources:** [1](https://stackoverflow.com/questions/8787483)

#### WebGL shader looks different on some Intel GPUs because sin and cos get large arguments (`fm_webgl_intel_sin_cos_large_arguments_wrong`)
- **Symptom:** A procedural shader renders differently on some Intel integrated GPUs than on other devices.
- **Fix:** Reduce the angle with mod before calling sin or cos, for example mod(angle, 2*PI).
- **Core insight:** Wrap large sin/cos arguments with mod, because some Intel GPUs mishandle large angles.
- **Micro-insights:**
  - The argument seems to exceed the defined value range.
  - The allowed range of values depends on the vendor.
  - 4.0*acos(0.0) equals 2*PI.
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Render the shader on Intel integrated GPUs and compare with a reference image. Pass when: Shader output matches across GPU vendors.
- **Sources:** [1](https://stackoverflow.com/questions/73080302)

#### three.js mesh moved in the vertex shader disappears because frustum culling uses the original bounds (`fm_threejs_vertex_shader_displacement_frustum_culled`)
- **Symptom:** A plane positioned by a vertex shader to follow the camera suddenly disappears after moving far enough.
- **Fix:** Set mesh.frustumCulled = false, or better, parent the plane to the camera and remove the vertex displacement. Add the camera to the scene when using the parent approach.
- **Core insight:** Frustum culling ignores vertex shader movement, so shader-moved meshes can be culled while visible.
- **Micro-insights:**
  - The camera's frustum calculation knows nothing about the vertex displacements in the vertex shader.
  - The larger the plane, the farther the camera can move before the plane disappears.
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Move the camera across the full range and assert the shader-positioned mesh stays visible. Pass when: The mesh remains visible throughout camera movement.
- **Sources:** [1](https://stackoverflow.com/questions/21184061)

#### three.js large objects show broken intersections because of depth precision (`fm_threejs_large_scale_intersection_z_fighting_near_plane`)
- **Symptom:** Very large intersecting spheres look broken where they overlap, while smaller spheres render fine.
- **Fix:** Move the camera near plane farther away, for example from 0.1 to 1000 or more, to improve depth precision.
- **Core insight:** Raising the near plane restores depth precision for large scenes.
- **Micro-insights:**
  - Depth buffer precision is distributed non-linearly, with most precision near the near plane.
  - A very small near plane with a very large far plane leaves little precision far away.
- **Nearby-solution trace:** ch_reversed_z_depth_precision
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Render the large intersecting objects and assert no depth fighting at the intersection. Pass when: Intersections render cleanly.
- **Sources:** [1](https://stackoverflow.com/questions/21080619)

## Wave 36: Challenge Playbook & Micro-Insights

### Three.js RGB albedo/skybox textures look washed out when colorSpace defaults to linear instead of SRGBColorSpace (`ch_threejs_starfield_washed_out_srgb_colorspace`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** High-resolution RGB textures (such as an 8192x4096 starfield or planet albedo) appear pale, milky, and washed out compared to the source image.
- **Fix:** Explicitly set texture.colorSpace = THREE.SRGBColorSpace on every color/albedo/skybox texture (keep normal, roughness, and metalness maps in linear/NoColorSpace). Note: texture.encoding = THREE.sRGBEncoding was deprecated in Three.js r152.
- **Self-check (static):** Audit TextureLoader calls for color maps and assert each sets .colorSpace = THREE.SRGBColorSpace (and zero occurrences of legacy .encoding = THREE.sRGBEncoding). Pass when: All color textures specify THREE.SRGBColorSpace and dark skybox pixels match source luminance.
- **Micro-insights:** Only color-bearing maps (map, emissiveMap, background) should use THREE.SRGBColorSpace; data maps (normalMap, roughnessMap) must stay linear.
- **Sources:** https://discourse.threejs.org/t/starfield-texture-looks-atrocious-in-scene/52676

### Replacing a Three.js mesh material with raw ShaderMaterial strips built-in self-shadowing (`ch_threejs_custom_shadermaterial_breaks_self_shadows`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts, glsl_hlsl_wgsl
- **Symptom:** Applying a custom gradient ShaderMaterial to an imported GLB terrain or prop causes shadows from directional lights and self-shadows to disappear completely.
- **Fix:** Start from a built-in lit material (e.g., MeshStandardMaterial) and inject custom shader logic via material.onBeforeCompile so all built-in shadow map and lighting chunks remain active (or bake static sun shading in Blender when lights do not move).
- **Self-check (runtime):** Render the custom-shaded mesh under a shadow-casting DirectionalLight and verify both cast and self-received shadow pixels appear. Pass when: Custom visual effect renders while preserving crisp self-shadows.
- **Micro-insights:** For static sun angles, baking gradients and ambient occlusion in Blender eliminates per-frame shadow-map cost entirely.
- **Sources:** https://discourse.threejs.org/t/do-custom-shaders-break-overwrite-self-shadows-or-is-my-approach-to-shader-material-with-shadows-incorrect/53835

### THREE.ShaderMaterial ignores InstancedMesh transforms unless instancing shader chunks are added manually (`ch_threejs_shadermaterial_instancedmesh_missing_instancematrix`)
- **Platforms / Engine / Language:** web | `threejs` | glsl_hlsl_wgsl, js_ts
- **Symptom:** GLTF meshes placed via InstancedMesh with a custom ShaderMaterial all render stacked at (0,0,0) instead of their per-instance matrices.
- **Fix:** Include Three.js instancing vertex logic (#ifdef USE_INSTANCING ... instanceMatrix * vec4(transformed, 1.0)) in the custom vertex shader, or switch to a built-in material extended via onBeforeCompile.
- **Self-check (static):** When pairing ShaderMaterial with InstancedMesh, assert the vertex shader references instanceMatrix (or #include <begin_vertex>/<project_vertex>). Pass when: All instances render at their distinct world matrices rather than overlapping at origin.
- **Micro-insights:** Three.js automatically defines USE_INSTANCING and binds attribute mat4 instanceMatrix only if the shader references it.
- **Sources:** https://discourse.threejs.org/t/gltf-loader-does-not-place-correctly-instancedmesh/57680

### Three.js post-processing overwrites NoBlending occlusion holes between CSS3DRenderer and WebGLRenderer (`ch_threejs_css3d_webgl_noblending_postprocess_occlusion`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** CSS3D iframe or HTML UI embedded in a 3D scene vanishes behind the WebGL canvas as soon as bloom or another post-processing pass is enabled.
- **Fix:** Render the NoBlending occlusion cutout object in a separate pass after post-processing completes (accepting that post-processing will not affect the HTML layer), or rasterize constrained HTML to a canvas texture rendered directly in WebGL.
- **Self-check (runtime):** Enable post-processing with a CSS3D panel occluded by a 3D foreground mesh and verify the CSS3D element remains visible through the cutout and properly occluded by foreground geometry. Pass when: CSS3D panel is visible through the cutout while foreground WebGL meshes still occlude it.
- **Micro-insights:** NoBlending punches alpha=0 into the canvas; any subsequent full-screen post-processing quad with alpha=1 refills the hole.
- **Sources:** https://discourse.threejs.org/t/occlusion-between-css3d-renderer-and-webgl-renderer/55722

### WebGPU compressed DDS Texture2DArray upload fails when rowsPerImage uses pixel height instead of block rows (`ch_babylon_webgpu_compressed_texture2darray_rowsperimage`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** Console logs 'Required size for texture data layout (851968) exceeds the linear data size (262144) with offset (0)' and terrain Texture2DArray fails to render in WebGPU.
- **Fix:** Compute rowsPerImage in block rows as Math.ceil(height / blockInformation.height) (or upgrade to a Babylon.js release containing the webgpuTextureManager.ts fix).
- **Self-check (runtime):** Upload a multi-layer BCn/DDS Texture2DArray under WebGPUEngine and assert zero GPUValidationError layout-size messages. Pass when: All Texture2DArray layers render cleanly in WebGPU with zero validation errors.
- **Micro-insights:** For 4x4 BCn block compression, passing pixel height instead of block rows inflates the required linear layout size by ~4x (e.g., 851,968 vs 262,144 bytes).
- **Sources:** https://forum.babylonjs.com/t/compressed-textures-array-doesnt-work-with-webgpu/61410

### WGSL textureDimensions() returns vec2<u32>, breaking legacy compute shaders typed as vec2<i32> (`ch_babylon_wgsl_texturedimensions_returns_u32_not_i32`)
- **Platforms / Engine / Language:** web | `babylon` | glsl_hlsl_wgsl
- **Symptom:** WGSL shader compilation fails with: error: cannot initialize let of type 'vec2<i32>' with value of type 'vec2<u32>'.
- **Fix:** Declare dimensions as let dims : vec2<u32> = textureDimensions(inputTex, 0); (or cast explicitly via vec2<i32>(textureDimensions(...)) only where signed arithmetic is required).
- **Self-check (build):** Compile all WGSL compute shaders on a current WebGPU runtime and verify zero type-mismatch errors on textureDimensions(). Pass when: Compute pipeline compiles cleanly with zero WGSL validation errors.
- **Micro-insights:** WGSL forbids implicit signed-to-unsigned conversions; updating legacy 2021-2023 WebGPU compute snippets always requires checking textureDimensions and workgroup ID types.
- **Sources:** https://forum.babylonjs.com/t/the-specifications-of-the-compute-shader-used-in-image-blur-are-outdated/44594

### WebXR LightEstimation directional light overwrites intensity every frame and blows out PBR materials (`ch_babylon_webxr_light_estimation_burns_pbr_materials`)
- **Platforms / Engine / Language:** vr, web | `babylon` | js_ts
- **Symptom:** PBR meshes look blown out or washed white in AR/XR passthrough whenever WebXR LightEstimation updates the directional light.
- **Fix:** Configure the LightEstimation intensity scale factor (or clamp directionalLight.intensity in an observer after LightEstimation updates) so real-world lux estimates stay within your scene's PBR exposure range.
- **Self-check (runtime):** Test WebXR AR/passthrough under bright indoor lighting and assert directionalLight.intensity stays within the scene's configured maximum exposure bound. Pass when: PBR highlights retain surface detail without clipping to pure white.
- **Micro-insights:** Setting directionalLight.intensity once at startup does nothing because WebXR LightEstimation overwrites it on every estimation update.
- **Sources:** https://forum.babylonjs.com/t/webxr-lightestimation-createdirectionallightsource-burns-some-materials/47561

### Duplicate tileset names in Tiled JSON cause Phaser 3 tilemaps to render partially invisible with zero errors (`ch_phaser_tiled_duplicate_tileset_names_invisible_layer`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** Part of a Tiled map renders normally while other painted tiles vanish completely with zero console warnings or loader errors.
- **Fix:** Inspect the exported Tiled JSON tilesets[] array for duplicate 'name' entries; in Tiled, remove the redundant tileset, repaint any missing tiles from the single canonical tileset, and re-export.
- **Self-check (static):** Parse exported Tiled JSON files in CI and assert len(set(ts['name'] for ts in data['tilesets'])) == len(data['tilesets']). Pass when: Every tileset in every Tiled JSON map has a unique name.
- **Micro-insights:** Phaser looks up tilesets by string name in addTilesetImage(), so two tilesets with identical names collide silently.
- **Sources:** https://phaser.discourse.group/t/tiled-tilemap-partially-invisible-but-no-console-errors/4079

## Wave 37: Challenge Playbook & Micro-Insights

### Roblox skybox shows through terrain or distant terrain stays too sharp with a mismatched Atmosphere offset (`ch_roblox_atmosphere_offset_skybox_bleeds_through`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** The skybox appears through objects and terrain, or distant objects and terrain retain too much detail for the intended atmosphere.
- **Root cause:** The appearance of Roblox atmospheric haze depends on the balance between atmospheric offset and density, so changing one without checking the other produces visual artifacts.
- **Fix:** Tune Atmosphere.Offset together with Atmosphere.Density: raise a too-low Offset when the skybox shows through, and lower a too-high Offset when distant scenery keeps too much detail.
- **Self-check (runtime):** Capture near, mid and far views of the same scene after changing Atmosphere.Offset or Density, and compare them with baseline images for sky-colored pixels inside solid terrain and for distant detail. Pass when: No skybox shows through solid objects, and distant terrain is hazed as intended.
- **Micro-insights:** A low offset and a high offset cause opposite artifacts.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-37-troubleshooting)
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/environment/atmosphere.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox texture import uses the wrong texture layout when a mesh has multiple or out-of-range UV sets (`ch_roblox_extra_uv_sets_or_tiled_uvs_lose_textures`)
- **Platforms / Engine / Language:** roblox | `roblox` | none
- **Symptom:** A textured model imported into Roblox does not show the texture layout authored in the modeling tool, especially when it uses a second UV set or tiled UVs.
- **Root cause:** Roblox Studio does not allow multiple UV sets, and every UV coordinate must lie within 0:1.
- **Fix:** Keep a single UV set per component and place all UVs within the 0:1 space before export; combine details into that atlas instead of relying on another UV set.
- **Self-check (static):** Inspect each exported mesh's UV data before import and assert that each component has exactly one UV set and that all U and V values are between 0 and 1. Pass when: Every component has one UV set with all coordinates in 0:1.
- **Micro-insights:** Overlapping UVs are allowed; Roblox supports up to 4096x4096 (4K) general textures, while avatar and humanoid SurfaceAppearance texture budgets top out at 1024x1024.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-37-troubleshooting)
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/art/modeling/texture-specifications.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox layered mesh deforms incorrectly when its cage UVs do not match the target (`ch_roblox_cage_layer_mismatched_uvs_deform_wrong`)
- **Platforms / Engine / Language:** roblox | `roblox` | none
- **Symptom:** A layered mesh stretches or wraps incorrectly over its target, or importing a modified cage produces errors.
- **Root cause:** Roblox pairs each layer to its target through UV coordinates, and editing cage topology or UVs breaks the correspondence between vertices.
- **Fix:** Give every layered mesh and its target the same cage UV layout. After setting up a cage, do not add or delete its vertices or change its UVs; if those changed, restore the original cage topology and UVs.
- **Self-check (static):** Compare cage vertex counts and UV layouts of the target and each layer before export, then import and assert that the layered mesh fits the target surface. Pass when: Cage topology and UVs match, and the imported layers follow the target.
- **Micro-insights:** A target can have completely different geometry and still work if its cage uses the same UV map. Higher WrapLayer.Order values render on top.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-37-troubleshooting)
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/art/modeling/cage-meshes/apply-deformation.md), [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/art/modeling/cage-meshes/create-cages.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### MonoGame custom effect hides 2D primitives drawn in pixel coordinates (`ch_monogame_custom_effect_pixel_vertices_invisible`)
- **Platforms / Engine / Language:** unknown | `monogame` | csharp, glsl_hlsl_wgsl
- **Symptom:** Triangles drawn with DrawUserPrimitives and a custom effect are invisible when their vertices use screen pixel coordinates.
- **Root cause:** A vertex shader that outputs positions unchanged treats them as normalized device coordinates from -1 to 1, not as pixels.
- **Fix:** Pass the custom vertex shader a viewport projection transform that maps pixels to normalized device coordinates (such as Matrix.CreateOrthographicOffCenter(0, width, height, 0, 0, 1), which scales by (2/width, -2/height) and translates by (-1, +1)), or write vertices directly in normalized coordinates.
- **Self-check (runtime):** Draw a triangle covering a known pixel rectangle into an offscreen render target at two viewport sizes and read back pixels inside and outside that rectangle. Pass when: The triangle covers the intended pixel rectangle at both viewport sizes.
- **Micro-insights:** Screen y increases downward while normalized device y increases upward, which is why the y scale is negative.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://gamedev.stackexchange.com/q/146255)
- **Attribution:** Game Development Stack Exchange question 146255 and answer 146345, licensed CC BY-SA 3.0; content paraphrased

### MonoGame palette swap shader merges colors or produces colors missing from the palette (`ch_monogame_palette_swap_short_lut_compresses_colors`)
- **Platforms / Engine / Language:** unknown | `monogame` | glsl_hlsl_wgsl
- **Symptom:** A palette swap shader that uses the red channel as an index shows only a few colors, and some output pixels are not in the original palette.
- **Root cause:** With normalized texture coordinates, a shorter lookup texture spreads its entries across many input index values, and filtered sampling blends neighboring palette colors.
- **Fix:** Store the palette in a 256-pixel-wide texture, keeping each color at its original index, and set Filter = Point in the shader's sampler states.
- **Self-check (runtime):** Render a test texture containing every used palette index and read back the output, asserting that each pixel equals the palette entry for its index. Pass when: Every output pixel exactly matches its intended palette color.
- **Micro-insights:** The reporter confirmed that both changes together were needed: point filtering alone left some incorrect colors.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://community.monogame.net/t/palette-swap-shader-issues-using-r-channel-as-an-index/17424)

### MonoGame OpenGL outline effect fails to compile because shader model 3 lacks GetDimensions (`ch_monogame_opengl_effect_getdimensions_compile_error`)
- **Platforms / Engine / Language:** unknown | `monogame` | csharp, glsl_hlsl_wgsl
- **Symptom:** A sprite outline shader fails to compile on MonoGame's OpenGL backend when it queries texture size.
- **Root cause:** The OpenGL branch of the MonoGame effect header targets shader model 3, which does not support GetDimensions.
- **Fix:** Pass texture width and height to the effect as parameters from C# instead of calling GetDimensions, or switch the project to DirectX, where shader model 4 supports GetDimensions.
- **Self-check (build):** Build the same effect for the OpenGL and DirectX profiles and assert that both compile. Pass when: The effect compiles for both graphics profiles.
- **Micro-insights:** In the reported case, replacing GetDimensions with constant width and height made the shader compile.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://community.monogame.net/t/cant-sample-arbitrary-texture-coordinates-with-tex2d-in-effect-shader/17563)

### XNA texture created from a Bitmap has red and blue channels swapped (`ch_monogame_bitmap_lockbits_swaps_red_blue`)
- **Platforms / Engine / Language:** unknown | `monogame` | csharp
- **Symptom:** A texture uploaded from raw System.Drawing.Bitmap pixels appears with red and blue exchanged.
- **Root cause:** GDI+ PixelFormat.Format32bppArgb stores bytes in BGRA order in little-endian memory (0xAARRGGBB), whereas XNA and MonoGame Texture2D SurfaceFormat.Color expects RGBA byte order.
- **Fix:** Swap the red and blue bytes of each pixel before uploading the data with Texture2D.SetData. Premultiply alpha if the blend state expects premultiplied colors.
- **Self-check (runtime):** Create a texture from an image containing pure red, pure green, pure blue and a half-transparent pixel, read it back and compare all four pixels. Pass when: Each read-back pixel has the expected channels and alpha convention.
- **Micro-insights:** Premultiplied alpha matters for blending; it makes no difference for fully opaque images.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://gamedev.stackexchange.com/q/6440)
- **Attribution:** Game Development Stack Exchange question 6440 and answer 6442, licensed CC BY-SA 3.0; content paraphrased

### Babylon.js textures loaded through AssetManager are fully transparent on Android Chrome with WebGL2 (`ch_webgl2_assetmanager_transparent_android`)
- **Platforms / Engine / Language:** web, mobile | `webgl2` | js_ts
- **Symptom:** Textures render fully transparent on a specific Android phone with WebGL2, while WebGL1 and desktop browsers render them correctly.
- **Root cause:** The reported behavior was tied to a Chrome mobile issue with WebGL2, and updating Babylon corrected it; disabling uniform buffers was offered as a workaround.
- **Fix:** Update Babylon.js to a newer version. If an upgrade is not immediately possible, set engine.disableUniformBuffers = true right after creating the engine.
- **Self-check (runtime):** Load the same textures through AssetManager under WebGL2 on the affected mobile browser and read back rendered pixels to check that they are not transparent. Pass when: Textures render with their expected colors under WebGL2.
- **Micro-insights:** Falling back to WebGL1 fixed the textures but exposed a separate heightmap problem for the reporter.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/assetmanager-and-webgl2-cause-full-transparent-textures-on-android-chrome/46920)

### WebGL2 HDR framebuffer is incomplete when a packed float format is chosen without EXT_color_buffer_float (`ch_webgl2_rg11b10f_hdr_framebuffer_incomplete`)
- **Platforms / Engine / Language:** web | `webgl2` | js_ts
- **Symptom:** An HDR post-processing target fails or renders nothing on a WebGL2 device that lacks floating-point color rendering support.
- **Root cause:** WebGL2 does not by itself make R11F_G11F_B10F color-renderable; that requires EXT_color_buffer_float.
- **Fix:** Enable and check EXT_color_buffer_float before selecting R11F_G11F_B10F as a render target; otherwise select a fallback format and verify that the framebuffer is complete. In PlayCanvas, use a version containing the capability-check fix.
- **Self-check (static):** Use a mock WebGL2 context that exposes no float extensions, then one with EXT_color_buffer_float, and assert the selected HDR format; on real devices check checkFramebufferStatus. Pass when: The packed float format is selected only when EXT_color_buffer_float exists, and every selected framebuffer is complete.
- **Micro-insights:** The upstream PlayCanvas regression test added two mock-context cases, one of which failed before the fix.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/pull/10255)

### PlayCanvas CanvasFont text shows faint rectangles behind each character on dark backgrounds (`ch_playcanvas_canvasfont_faint_boxes_behind_glyphs`)
- **Platforms / Engine / Language:** web | `playcanvas` | js_ts
- **Symptom:** Text drawn with CanvasFont has a faint lighter rectangle behind every letter or emoji when placed over a dark background.
- **Root cause:** The font atlas was cleared to the font color at alpha 1/255 to avoid dark filtered glyph edges, and every glyph quad blended that small alpha over the background.
- **Fix:** Upgrade to a PlayCanvas version containing the CanvasFont atlas fix, which uploads raw pixel data with fully transparent background texels that still retain the glyph color.
- **Self-check (runtime):** Render dark-background text samples in white and a mixed color on WebGL2 and WebGPU, and read pixels inside a glyph cell but outside the glyph, plus pixels along the glyph edge. Pass when: Background pixels match the clear background, and glyph edges have no dark outline.
- **Micro-insights:** The old atlas raised brightness by about one level per cell on an RGBA8 backbuffer and up to four where cells overlapped; on an sRGB backbuffer it was three to four, and up to eleven with overlap. Canvas storage is premultiplied and loses color at alpha zero.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/pull/9568)

### PixiJS canvas freezes when an active mask texture is destroyed (`ch_pixijs_destroyed_active_mask_texture_freezes`)
- **Platforms / Engine / Language:** web | `pixijs` | js_ts
- **Symptom:** Destroying a texture that is still used by a sprite mask throws an error on the next render, or the canvas stops updating.
- **Root cause:** Sprite does not react to texture destruction, and pooled mask effects could retain bindings to masks they had finished using.
- **Fix:** Remove or replace the mask before destroying its texture. Upgrade to a PixiJS version containing both the pooled mask reset and the destroyed mask fallback.
- **Self-check (runtime):** Create a masked sprite, destroy the mask texture while it is still assigned, render another frame, and separately replace a mask before destroying the old texture. Pass when: Rendering continues without exceptions, and removing the mask first produces no destroyed-mask warning.
- **Micro-insights:** The fixed renderer substitutes Texture.EMPTY and warns that the mask should be removed before its texture is destroyed.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12148), [2](https://github.com/pixijs/pixijs/pull/12131)

### Babylon.js WebXR light estimation fails when enabled after the XR session starts (`ch_babylon_webxr_light_estimation_enabled_mid_session`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** Enabling WebXR light estimation while already in an XR session has no effect or fails.
- **Root cause:** Some XR features must be requested before the session starts, so enabling them after the session is running cannot make them available.
- **Fix:** Enable light estimation before starting the XR session, and test entering the session with the feature already configured.
- **Self-check (runtime):** Start an XR session on a device that supports light estimation with the feature enabled beforehand, and assert that light estimation initializes and updates the scene lighting. Pass when: Light estimation works from the start of the session without errors.
- **Micro-insights:** An upstream reply also noted that the older version gave no warning when the feature was enabled too late; a later pull request changed feature handling.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-37-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/webxrlightestimation-not-working-properly-if-it-was-created-on-babylon-webxrstate-in-xr/47464)

### Godot viewport keeps the XR render region after XR is disabled (`ch_godot_xr_viewport_region_remains_after_exit`)
- **Platforms / Engine / Language:** vr, pc | `godot` | gdscript
- **Symptom:** After switching Viewport.use_xr off, the viewport still uses the render region left over from the XR interface.
- **Root cause:** The viewport copied the active XR interface's render region every frame, and disabling XR did not clear that stored region.
- **Fix:** Upgrade to a Godot version containing the fix that clears the viewport's render region whenever use_xr is set to false.
- **Self-check (runtime):** Enable XR on a viewport, disable it, and assert that the viewport's render region returns to its normal non-XR value. Pass when: The full viewport is rendered after XR is disabled.
- **Micro-insights:** The issue became consistently visible after OpenXRInterface began always returning a render region.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-37-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/126025)

### Three.js WebGL2 reports undefined texture bindings for uninitialized array or 3D textures (`ch_webgl2_uninitialized_array_and_3d_texture_binding`)
- **Platforms / Engine / Language:** web | `webgl2` | js_ts
- **Symptom:** The browser reports bindTexture errors such as an undefined texture argument when a material uses a 2D array or 3D texture that has not been initialized.
- **Root cause:** The renderer state fell back to placeholder textures for some texture types but had no fallback for TEXTURE_2D_ARRAY and TEXTURE_3D.
- **Fix:** Upgrade Three.js to a version that creates fallback textures for array and 3D textures, or initialize each array and 3D texture with valid data before the first render.
- **Self-check (runtime):** Render a material with an initially empty 2D array texture and another with an initially empty 3D texture, then supply their data; assert that gl.getError() remains NO_ERROR throughout. Pass when: No texture-binding errors occur before or after the texture data arrives.
- **Micro-insights:** The upstream fix creates the corresponding empty textures during renderer initialization.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/pull/25758)

### WebGL scene renders dark after a second graphics device reuses the same canvas context (`ch_webgl2_reused_context_active_texture_unit_dark_scene`)
- **Platforms / Engine / Language:** web | `webgl2` | js_ts
- **Symptom:** After recreating a renderer on the same canvas, for example during hot reload, a scene with directional shadows renders too dark.
- **Root cause:** The new device assumed texture unit 0 without setting it, so a context left on another unit bound the directional shadow map to the wrong sampler.
- **Fix:** When initializing a device on an existing WebGL context, call gl.activeTexture(gl.TEXTURE0) as well as resetting any cached texture-unit value. In PlayCanvas, upgrade to a version containing this reset.
- **Self-check (runtime):** Create a WebGL device, leave a nonzero texture unit active, create a second device on the same canvas, and render a scene with directional shadows. Pass when: gl.getParameter(gl.ACTIVE_TEXTURE) is gl.TEXTURE0 immediately after initialization, and the second render matches the first.
- **Micro-insights:** A fresh context hides this bug because its active texture unit starts at the default.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/pull/8894)

### WebGL2 draws disappear after manually resolving MSAA on the currently bound render target (`ch_webgl2_manual_msaa_resolve_loses_later_draws`)
- **Platforms / Engine / Language:** web | `webgl2` | js_ts
- **Symptom:** Drawing that happens after a manual multisample resolve in the middle of a render pass is missing by the end of the pass.
- **Root cause:** The resolve blit changes the draw framebuffer, and a renderer that skips rebinding because its cache still names the original framebuffer sends later draws to the single-sample buffer, which the final resolve overwrites.
- **Fix:** After resolving or otherwise blitting multisampled framebuffers, explicitly rebind the framebuffer that was active before the blit and keep any cached framebuffer state in sync. In Babylon.js, upgrade to a version containing the resolveMSAATextures fix.
- **Self-check (runtime):** Bind an MSAA render target, draw one object, resolve it manually, draw a second object into the same target, end the pass and read back pixels from both objects. Pass when: Both objects are present in the final resolved image.
- **Micro-insights:** In the reported Babylon.js case, the automatic resolve at the end of the pass was not affected.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/pull/19222)

### Three.js VR view shows a sharp central rectangle with distorted edges (`ch_threejs_foveated_vr_edges_distorted`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** A Three.js scene looks correct in the browser window, but in immersive VR only a central rectangular area looks right and the surrounding view is distorted.
- **Root cause:** A suggested cause is fixed foveation; the captured thread proposed this change but does not record confirmation that it worked.
- **Fix:** Consider, but test first: set renderer.xr.setFoveation(0) when the XR session starts and compare the image with the previous setting.
- **Self-check (runtime):** On session start, render a full-view grid pattern with the default foveation and with foveation 0, compare the peripheral image and measure frame time. Pass when: The recorded foveation is the configured value, and the chosen setting keeps the image acceptable within the frame budget.
- **Micro-insights:** The reporter noted that foveation was set to 1. Setting it to 0 removes the performance savings of foveated rendering. Evidence status: consider_but_test, low confidence. Test: Render the same immersive scene with the current foveation and with foveation 0, and compare whether the peripheral distortion remains.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-37-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://discourse.threejs.org/t/webxr-distortion-around-the-edges-of-the-view/55337)

### Babylon.js VideoDome is black in VR while video plays in the normal browser view (`ch_babylon_videodome_black_only_in_vr`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** A stereoscopic video displays correctly on a VideoDome in the browser, but the same VideoDome is black during an immersive VR session on some headsets.
- **Root cause:** The reporter found that the scene worked on one headset and failed on another until that headset was updated; updating the affected headset restored playback on both.
- **Fix:** Test the same scene on another headset and check whether the affected headset's software is up to date before changing scene materials or lighting.
- **Self-check (runtime):** Load the same VideoDome scene in the desktop browser and in immersive VR on each target headset, recording the headset software version. Pass when: The video plays and is visible in every recorded VR session.
- **Micro-insights:** The report concerns one version difference between headsets; it does not establish that every black VideoDome is caused by outdated headset software.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-37-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-37-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/videodome-doesnt-render-video-in-vr-mode-webxr/45188)

## Wave 38: Challenge Playbook & Micro-Insights

### A Roblox blur or color effect meant for everyone shows only for one player, or a personal effect shows for everyone (`ch_roblox_camera_post_processing_shows_only_to_local_player`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A post-processing effect such as BlurEffect or ColorCorrectionEffect was added to change the look for all players, but only the player whose client created it sees it. The reverse also happens: an effect meant only for one player, such as a blur behind a menu, appears for everyone.
- **Root cause:** Post-processing effects parented to the Camera display only to that specific player, while effects under Lighting apply to the shared view. A client-created effect under Lighting is also local to that client because client changes do not replicate to the server.
- **Fix:** Choose the parent by who should see the effect. Parent effects that every player should see to the Lighting service, created on the server or on each client. Parent effects that only one player should see to that player's CurrentCamera from a LocalScript.
- **Self-check (runtime):** In a two-client Studio playtest, enable the effect and capture both clients' views. Check the effect's parent with a script that logs effect.Parent. Pass when: Effects meant for everyone are visible on both clients, and personal effects are visible only on the intended client.
- **Micro-insights:** The docs give blurring the 3D view while a UI menu is open as the example of a camera-parented effect. A server script cannot reach a player's CurrentCamera, so personal effects are created by LocalScripts.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-38-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/environment/post-processing-effects)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox ParticleEmitter set to Sphere or Cylinder emits in the wrong shape when it sits on an Attachment (`ch_roblox_particle_sphere_cylinder_shape_wrong_on_attachment`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A ParticleEmitter with Shape set to Sphere or Cylinder is parented to an Attachment on a part. The particles do not spread in the expected sphere or cylinder volume.
- **Root cause:** The creator docs warn that Sphere and Cylinder emitter shapes do not display correctly when the emitter is parented to an Attachment, and say these shapes should only be used when the emitter is parented to a BasePart.
- **Fix:** Parent the Sphere or Cylinder emitter to a BasePart instead of an Attachment. If the effect must follow a point on the part, move the part or use an emitter shape that works on attachments.
- **Self-check (static):** Scan the place for ParticleEmitter instances whose Parent is an Attachment and whose Shape is Enum.ParticleEmitterShape.Sphere or Cylinder, and list their paths. Pass when: No ParticleEmitter with a Sphere or Cylinder shape is parented to an Attachment.
- **Micro-insights:** Other emitter shapes are not named in this warning. An Attachment is still useful for placing effects; the warning is specific to these two shapes.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-38-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/effects/particle-emitters)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox flipbook particle effects disappear on older phones (`ch_roblox_flipbook_particles_deactivated_on_low_memory_clients`)
- **Platforms / Engine / Language:** roblox, mobile | `roblox` | luau
- **Symptom:** Animated flipbook particles look right in Studio and on strong devices, but on older mobile phones some or all flipbook effects stop showing.
- **Root cause:** Flipbooks and other custom-texture features cost memory to render. When a client is low on memory, which is likely on older mobile phones, the client automatically deactivates flipbooks.
- **Fix:** Reduce flipbook memory use: use fewer unique animated particle effects, reuse flipbook textures instead of unique ones, and choose smaller texture resolutions. Make sure gameplay does not depend on seeing a flipbook.
- **Self-check (static):** Count unique flipbook textures in the place and record their resolutions. Run the game in the Studio device emulator on a low-end phone preset and check that important effects still appear or have a fallback. Pass when: Unique flipbook textures stay within the budget chosen for low-end devices, and no gameplay cue depends only on a flipbook.
- **Micro-insights:** Reusing textures costs less memory than using unique textures. FlipbookLayout only matters after a valid flipbook texture is set.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-38-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/effects/particle-emitters)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### KTX2 compressed textures look darker than the originals in three.js (`ch_threejs_ktx2_texture_darker_when_not_power_of_two`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** A glTF model compressed with KTX2 (for example ETC1S through glTF Transform) loads, but its textures look much darker than the uncompressed version, and the darkness changes with distance or viewing angle.
- **Root cause:** The darkness was traced to mipmaps. Devices without WebGL 2 need power-of-two texture dimensions, and even on WebGL 2 devices resizing to powers of two fixed the darker result in the reported case. Mipmap choice changes with distance and angle, which is why the artifact shifts as the view moves.
- **Fix:** Resize textures to power-of-two dimensions when compressing, for example with the glTF Transform --power-of-two option, then compare the compressed and original models side by side.
- **Self-check (runtime):** Load the original and KTX2 versions of the same model in one scene, capture both at near and far distances, and compare average brightness of the textured area. Pass when: The compressed model matches the original brightness within a small tolerance at both distances.
- **Micro-insights:** A change with distance or viewing angle points to mipmaps rather than color space. The helper who answered said they did not fully understand the mechanism, so treat the cause as likely but not proven.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://discourse.threejs.org/t/ktx2-compressed-textures-come-out-darker-than-the-originals/51618)

### Light colors on an imported glTF model look brighter than authored in three.js (`ch_threejs_gltf_light_colors_brighter_from_srgb_emissive`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** Vivid colors such as pure red, green and blue display as expected, but lighter colors such as pink come out brighter than in the authoring tool.
- **Root cause:** In the reported file the emissive color was stored in sRGB although glTF expects linear values, and the metallic PBR material was not what the author intended. Lighting and tone mapping then shift light colors more visibly than saturated primaries.
- **Fix:** If the model is meant to show flat colors, export it as unlit, or convert it: read the emissive color, convert it from sRGB to linear, use it as the base color, and mark the material unlit (for example with the glTF Transform unlit function). Expect small differences from tone mapping.
- **Self-check (runtime):** Render the model and compare sampled pixel colors of light-colored areas with the authored hex colors. Pass when: Light colors match the authored colors within a small tolerance after the conversion or unlit export.
- **Micro-insights:** Saturated primaries can look correct even when light colors are wrong, so test pastel colors too. Tone mapping can still shift the result slightly.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://discourse.threejs.org/t/imported-gltf-color-looks-lighter/65308)

### Switching a three.js material between an image texture and a VideoTexture makes one of them too bright or too dark (`ch_threejs_videotexture_swap_needs_material_needs_update`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** After material.map is switched from an image texture to a VideoTexture, the video looks too bright. After setting material.needsUpdate to fix the video and switching back, the image looks too dark.
- **Root cause:** Color space conversion is implemented differently for video textures than for normal textures, so a shader compiled for one texture type applies the wrong conversion to the other until it is recompiled.
- **Fix:** Set material.needsUpdate = true whenever material.map switches between a normal texture and a VideoTexture that uses sRGB color space, so the shader recompiles for the new texture type.
- **Self-check (runtime):** Switch the map in both directions in a test scene and sample the brightness of a known color patch after each switch. Pass when: Both the image and the video show the expected brightness after every switch.
- **Micro-insights:** The maintainer noted that the docs did not mention this requirement at the time of the report.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/32532)

### A three.js WebGLRenderTarget used as a dynamic texture stops updating after switching to VR (`ch_threejs_webgl_render_target_stops_updating_in_vr`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** A scene draws dynamic content into a WebGLRenderTarget and uses it as a texture. It updates in the normal browser view, but after entering an immersive VR session the dynamic texture no longer updates.
- **Root cause:** While XR is enabled, the renderer directs rendering to the XR framebuffer and eye views, so an offscreen render target pass can be skipped or sent to the wrong target. Temporarily disabling XR lets the offscreen pass use the render target.
- **Fix:** Before rendering into the render target during an XR session, set renderer.xr.enabled to false, render into the target, then restore renderer.xr.enabled to true before the XR frame continues.
- **Self-check (runtime):** In an XR emulator and on a headset, draw a changing pattern into the render target and sample the displayed texture over several frames. Pass when: The sampled texture changes over time in both the desktop view and the VR session.
- **Micro-insights:** The reporter confirmed the workaround in an emulator and on a real device. A related A-Frame node uses the same idea of disabling XR during offscreen passes.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://discourse.threejs.org/t/dynamic-textures-webglrendertarget-stops-updating-when-switching-to-vr/79264)

### Changing scene.environment works the first time in WebXR but not afterwards in older three.js (`ch_threejs_scene_environment_not_updated_after_first_time_in_xr`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** In an immersive VR session, setting scene.environment to an HDR texture works the first time, but later changes to scene.environment do not appear. Outside VR the same code works.
- **Root cause:** Before r163, the environment map handling did not refresh correctly when the environment changed during an XR session.
- **Fix:** Upgrade three.js to r163 or later, which includes the environment map and XR fix. If upgrading is not possible, set the environment once before entering VR and avoid switching it during the session.
- **Self-check (runtime):** In VR, switch scene.environment between two clearly different HDR maps several times and capture each eye view. Pass when: Every switch changes the reflections and lighting to the new environment.
- **Micro-insights:** The maintainer linked the fix to a similar GitHub report and said it would ship with r163.
- **Currency:** outdated. Use three.js r163 or later; the environment map then updates during XR sessions.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://discourse.threejs.org/t/scene-environment-hdr-lost-during-web-xr/42157)

### WebGPU WebXR on desktop PCVR shows the world crawling or warping with head motion (`ch_threejs_webgpu_xr_world_crawl_before_chromium_154`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** With WebGPURenderer and an immersive VR session using the webgpu feature on desktop PCVR, stereo renders correctly, but the whole world crawls or warps in proportion to head velocity, with slight shimmer at rest. The same scene with the WebGL path is stable.
- **Root cause:** The artifact reproduced in plain WebXR samples and another engine's WebGPU fork, while a WebGL layer sample was clean on the same headset, so it sat below the engine. A Chromium fix merged on 2026-08-25 and first shipped in Chromium 154.
- **Fix:** Treat this as a browser issue, not a three.js bug. Use a Chromium-based browser at version 154 or later, or use the WebGL path (for example forceWebGL) on older browsers.
- **Self-check (runtime):** Record the browser version, run the same VR scene on the WebGPU and WebGL paths, and compare head-motion stability. Pass when: On Chromium 154 or later, or on the WebGL path, the view stays stable during head turns.
- **Micro-insights:** The issue was closed as not planned in three.js because the cause was in the browser. Until the fix reached stable Chrome, release Chrome with WebGPU XR enabled still showed the crawl.
- **Currency:** current. The issue thread reports the Chromium fix first shipped in Chromium 154.0.8025.0.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/34343)

### An indie 3D scene looks flat or hard to read even though the models are fine (`ch_indie_3d_shader_readability_polish_cards`)
- **Platforms / Engine / Language:** roblox, web, vr | `core` | none
- **Symptom:** Models and lighting are technically correct, but the scene looks flat, shadows look muddy, and characters or pickups do not stand out from the background.
- **Root cause:** Readability and depth come from value contrast, color separation and grounding cues, not only from model detail. A scene with similar values everywhere makes important objects blend in.
- **Fix:** Consider, but test: try one change at a time from the indie 3D cards, such as a cooler hue in shadows, a rim light on characters, a gradient that grounds objects, tinted outlines, value contrast between gameplay objects and background, and sparse ambient particles. Keep each change only if before and after captures look better.
- **Self-check (measure):** Capture the scene before and after each change, convert both captures to grayscale, and ask a tester to point out the player, enemies and pickups within two seconds. Pass when: Testers find the gameplay objects faster or equally fast after the change, and the grayscale capture shows clear value separation.
- **Micro-insights:** Evidence status: consider_but_test, low confidence. Test: apply one card at a time and compare grayscale captures and tester identification time. Keep the look consistent with the project's style guide.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://x.com/Kong_Hank/status/2138581990542868943)

## Wave 39: Challenge Playbook & Micro-Insights

### LYGIA shader functions are reused in a commercial web game under the belief that the library is MIT (`ch_lygia_shader_library_prosperity_license_not_mit`)
- **Platforms / Engine / Language:** web, pc | `core` | none
- **Symptom:** A browser game copies functions from the LYGIA shader library because a list of reusable components described it as open source. The repository license is not MIT: GitHub reports NOASSERTION, and the LICENSE file is the Prosperity Public License 3.0.0.
- **Root cause:** A library's popularity or an 'open source' label does not state its license. Source-available licenses such as the Prosperity Public License restrict commercial use even though the code can be read and copied.
- **Fix:** Offer LYGIA with informed choice if it is the best fit, and treat it as source-available, not MIT. The Prosperity license allows noncommercial use for free and limits commercial use to a thirty-day trial. Commercial use needs the Patron License, which the README grants to sponsors and contributors, or a permanent commercial license tied to one specific version. Show the creator these terms in plain words, the cost (unknown until checked) and the free alternative of recreating the needed functions from published papers or permissively licensed sources. Let them pick: use LYGIA under its license, use the free alternative, or decide later (playbooks/informed-license-choice.md). If they choose LYGIA, record the choice, the trial start date and the reminder to get a commercial license before a commercial release in LICENSE_CHOICES.json, and ship the license text with the contributor and source lines.
- **Self-check (static):** Before shipping, list every third-party shader include, open its repository LICENSE file, record the SPDX id or license name and whether commercial use is allowed, and run scripts/license_release_check.py on the project's LICENSE_CHOICES.json. Pass when: Every reused shader file has a recorded license that permits the game's commercial use, and no file under a noncommercial or trial-limited license ships without a recorded commercial license.
- **Micro-insights:** LYGIA LICENSE.md: the Prosperity Public License 3.0.0 lets you use and share the software for noncommercial purposes for free and try it for commercial purposes for thirty days. LYGIA README: dual-licensed under the Prosperity License and the Patron License for sponsors and contributors; a permanent commercial license is hooked to a single specific version. License and package metadata checked on 2027-01-01 through the GitHub API, the repository license file and the npm registry; recheck before reuse because licenses can change. LYGIA LICENSE.md: everyone who gets a copy, with or without changes, must also get the license text and the contributor and source code lines.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://github.com/patriciogonzalezvivo/lygia/blob/main/LICENSE.md), [2](https://github.com/patriciogonzalezvivo/lygia), [3](https://prosperitylicense.com/versions/3.0.0)

### Installing the procedural tree library with npm install ez-tree adds an unrelated package (`ch_npm_ez_tree_installs_unrelated_angular_package`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** A three.js project wants the EZ-Tree procedural tree generator and runs npm install ez-tree. The install succeeds, but the imported module is not the tree generator, or imports fail, because the unscoped npm name belongs to a different, old package.
- **Root cause:** npm package names are not owned by the best-known project with that name. An unscoped name can belong to an unrelated package, so installing by the project's common name can pull in the wrong code.
- **Fix:** Install the scoped package @dgreenheck/ez-tree, which is the npm release of the dgreenheck/ez-tree repository (MIT, peer dependency three >=0.167). The unscoped ez-tree package on npm is version 0.4.0 from 2018 and lists Angular peer dependencies. Check the package page's repository link before installing a library found by name.
- **Self-check (static):** After installing, run npm ls and compare the installed package's repository field and version with the intended GitHub repository; fail if they differ. Pass when: The installed package points to github.com/dgreenheck/ez-tree and the tree generator's exports are available.
- **Micro-insights:** npm registry on 2027-01-01: @dgreenheck/ez-tree 1.1.0, MIT, peer three >=0.167. npm registry on 2027-01-01: ez-tree 0.4.0, published 2018, peer dependencies @angular/core and @angular/common. License and package metadata checked on 2027-01-01 through the GitHub API, the repository license file and the npm registry; recheck before reuse because licenses can change.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://github.com/dgreenheck/ez-tree), [2](https://www.npmjs.com/package/@dgreenheck/ez-tree), [3](https://www.npmjs.com/package/ez-tree)

### Adding ProceduralTerrains to a project on the latest three.js gives a peer dependency warning or mismatched behavior (`ch_procedural_terrains_three_peer_range_excludes_latest`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** A web game uses the current three.js release and installs procedural-terrains for generated terrain. npm reports an unmet or invalid peer dependency because the terrain package declares a narrow three peer range.
- **Root cause:** A library can be maintained and MIT licensed yet still be tied to an older minor version of its peer engine. Semantic version ranges such as ~0.185.1 exclude later minor releases of a 0.x package.
- **Fix:** Check the peer range before adopting. procedural-terrains 2.1.0 (MIT, depends on fflate) declares peer three ~0.185.1, while the current three release is 0.188.0. Either pin three to a version inside the peer range, or install with the mismatch accepted only after running the terrain generation, material and chunk tests on the newer three. Record which choice was made.
- **Self-check (static):** Run npm ls three procedural-terrains in CI and fail on peer dependency warnings unless the mismatch is recorded as tested. Pass when: Either three satisfies the declared peer range, or a recorded test run shows terrain generating and rendering correctly on the newer three version.
- **Micro-insights:** npm registry on 2027-01-01: procedural-terrains 2.1.0, MIT, dependencies fflate, peer three ~0.185.1. npm registry on 2027-01-01: three latest 0.188.0. GitHub ZyFou/ProceduralTerrains: MIT license, latest release v2.1.0 on 2026-11-24. License and package metadata checked on 2027-01-01 through the GitHub API, the repository license file and the npm registry; recheck before reuse because licenses can change.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://github.com/ZyFou/ProceduralTerrains), [2](https://www.npmjs.com/package/procedural-terrains)

### Installing LittleJS from npm by its repository name fails or installs nothing usable (`ch_littlejs_npm_package_named_littlejsengine`)
- **Platforms / Engine / Language:** web, mobile | `core` | none
- **Symptom:** A small 2D browser game wants the LittleJS engine. Running npm install littlejs fails or does not provide the engine, because the npm package is published under a different name.
- **Root cause:** A project's repository name and its npm package name can differ, so a failed install by repository name does not mean the library is unavailable.
- **Fix:** Install the package littlejsengine (MIT). The README shows npm install littlejsengine, a script tag pointing at node_modules/littlejsengine/dist/littlejs.js for a page that runs from a file, and engineInit(gameInit, gameUpdate, gameUpdatePost, gameRender, gameRenderPost) to start the engine. With a bundler, import from 'littlejsengine'.
- **Self-check (runtime):** Check package.json for littlejsengine and run a smoke test that calls engineInit and renders one frame without console errors. Pass when: littlejsengine is installed, and the smoke test starts the engine and draws a frame.
- **Micro-insights:** LittleJS README: run npm install littlejsengine; script path node_modules/littlejsengine/dist/littlejs.js; engineInit(gameInit, gameUpdate, gameUpdatePost, gameRender, gameRenderPost). npm registry on 2027-01-01: littlejsengine 1.31.11, MIT, no dependencies. License and package metadata checked on 2027-01-01 through the GitHub API, the repository license file and the npm registry; recheck before reuse because licenses can change.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://github.com/KilledByAPixel/LittleJS), [2](https://www.npmjs.com/package/littlejsengine)

### Q1K3 is copied into a new browser game as if it were a reusable engine with fully MIT assets (`ch_q1k3_sample_game_assets_and_sonant_license`)
- **Platforms / Engine / Language:** web | `core` | none
- **Symptom:** A list of reusable browser components includes Q1K3. A project copies its code, maps, models, textures and music into a new game, assuming everything is MIT and that Q1K3 is a library.
- **Root cause:** A repository's top-level license covers the author's own work, but bundled third-party code and credited music can carry different licenses, and a finished game is not structured as a reusable component.
- **Fix:** Treat Q1K3 as a complete js13k sample game, not a library. Its README says it is MIT licensed, but it also says the project uses Sonant-X, heavily modified, which is published under the zlib license, and it credits the music to Andy Lösch (no-fate). Keep the MIT and zlib notices, and check the music credit's terms separately before reusing audio. The repository was last pushed in August 2024, so expect old build scripts. Offer Q1K3 and its Sonant-X-derived parts with informed choice if the creator wants them (playbooks/informed-license-choice.md). If the music or another bundled asset has missing or unclear terms, flag that in plain words and use it only after the terms are confirmed.
- **Self-check (static):** List every copied file from Q1K3 with its origin (own code, Sonant-X derivative, music, art) and its license, and fail if any file has no recorded license. Pass when: Every reused file has a recorded license, the MIT and zlib notices are kept, and music is reused only if its terms allow it.
- **Micro-insights:** Q1K3 README license section: MIT Licensed; the project makes use of Sonant-X (heavily modified), which is published under the zlib license. Q1K3 README credits: music from Andy Lösch, no-fate. GitHub phoboslab/q1k3: MIT, last push 2024-08-30; repository contains assets, build and source folders. License and package metadata checked on 2027-01-01 through the GitHub API, the repository license file and the npm registry; recheck before reuse because licenses can change.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://github.com/phoboslab/q1k3), [2](https://github.com/phoboslab/q1k3/blob/master/README.md)

### A touch joystick is written from scratch, or a copied joystick snippet has no license record (`ch_nipplejs_touch_joystick_license_and_setup`)
- **Platforms / Engine / Language:** web, mobile | `core` | none
- **Symptom:** A mobile browser game needs an on-screen joystick. The project either writes one from scratch or pastes code from an unknown source without recording its license.
- **Root cause:** Reusing a small, permissively licensed component is safer than pasting unlicensed snippets, but only if the license is checked and recorded and the component is tested on the target input devices.
- **Fix:** Consider nipplejs, which is MIT licensed with no dependencies (npm nipplejs 1.0.4, latest GitHub release v1.0.4 on 2026-05-26). The README creates a manager with nipplejs.create(options), with options such as zone and multitouch. Record the MIT license in the project's third-party notices, and test the joystick on real touch devices because mouse emulation does not reproduce multi-touch.
- **Self-check (runtime):** Check that the third-party notices list nipplejs with MIT, and run a touch test that moves the joystick and a second finger at the same time. Pass when: nipplejs is recorded as MIT, and simultaneous joystick movement and a second touch both register.
- **Micro-insights:** nipplejs README: var manager = nipplejs.create(options); documents options.zone and options.multitouch. npm registry on 2027-01-01: nipplejs 1.0.4, MIT, no dependencies. License and package metadata checked on 2027-01-01 through the GitHub API, the repository license file and the npm registry; recheck before reuse because licenses can change.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://github.com/yoannmoinet/nipplejs), [2](https://www.npmjs.com/package/nipplejs)

### ZzFX sound effects are added to a browser game without recording the package version or license (`ch_zzfx_npm_package_and_license_record`)
- **Platforms / Engine / Language:** web, mobile | `core` | none
- **Symptom:** A list of reusable browser components includes ZzFX for tiny generated sound effects. The project adds it from a downloaded file or an unpinned install, and the third-party notices do not record where it came from or its license.
- **Root cause:** A small utility copied from a list or a download can lose its origin and license. Recording the package, version and license keeps reuse auditable.
- **Fix:** Use the MIT-licensed ZzFX from KilledByAPixel/ZzFX, available on npm as zzfx (1.4.0 on 2026-10-01; repository release v1.3.0 on 2024-07-01). Pin the version, keep the MIT license text in the third-party notices, and review the small source before reuse. Browser audio unlock is a separate issue covered by the web audio autoplay nodes.
- **Self-check (static):** Check package.json or the vendored file for the zzfx version, and check that the third-party notices list ZzFX with the MIT license. Pass when: ZzFX is pinned to a known version and recorded as MIT in the third-party notices.
- **Micro-insights:** npm registry on 2027-01-01: zzfx 1.4.0, MIT; GitHub KilledByAPixel/ZzFX is MIT, release v1.3.0 on 2024-07-01. License and package metadata checked on 2027-01-01 through the GitHub API, the repository license file and the npm registry; recheck before reuse because licenses can change.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://github.com/KilledByAPixel/ZzFX), [2](https://www.npmjs.com/package/zzfx)

### A peer-to-peer browser game breaks after upgrading Trystero to 0.27 (`ch_trystero_027_callback_api_migration`)
- **Platforms / Engine / Language:** web | `core` | none
- **Symptom:** A multiplayer web game uses Trystero for peer-to-peer connections. After upgrading to 0.27, join callbacks never run, selfId is missing, or peer lists have an unexpected shape.
- **Root cause:** A minor version of a fast-moving library can replace property assignment callbacks with methods and change identity and peer-list shapes. Code written for the old API fails quietly when callbacks are assigned to properties that no longer exist.
- **Fix:** Follow the Trystero MIGRATION notes for 0.27.0. Assigning room.onPeerJoin = fn becomes calling room.onUserJoin(({userId}) => ...) or room.onPeerJoin(({peerId, userId}) => ...), and these methods return an unsubscribe function. Callbacks receive context objects. Replace import {selfId} with await room.getSelf(). Move the onJoinError joinRoom argument to room.onError(err => ...). Update getPeers() callers, because it now returns objects with userId, connection, direct, hops and roles, or switch to room.getUsers(). Trystero is MIT licensed (0.27.1 on 2026-12-30).
- **Self-check (runtime):** Pin the Trystero version in package.json, and run a two-tab test that joins a room, exchanges one message and leaves, logging peer join and error events. Pass when: Both tabs see the other join, the message arrives, errors are reported through room.onError, and no callback property assignment remains in the code.
- **Micro-insights:** Trystero MIGRATION.md: switch property assignments to on*() methods; room.onPeerJoin = fn becomes room.onUserJoin or room.onPeerJoin, returning unsubscribe(). Trystero MIGRATION.md: replace import {selfId} with await room.getSelf(); move onJoinError to room.onError(); getPeers() returns {userId, connection, direct, hops, roles}. Signaling uses public relays; strategies include Nostr, MQTT, BitTorrent, Supabase, Firebase and ws-relay. License and package metadata checked on 2027-01-01 through the GitHub API, the repository license file and the npm registry; recheck before reuse because licenses can change.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://github.com/dmotz/trystero), [2](https://github.com/dmotz/trystero/blob/main/MIGRATION.md), [3](https://www.npmjs.com/package/trystero)

### A single-file web build works on a server but fails when opened directly from disk (`ch_vite_singlefile_build_breaks_under_file_protocol`)
- **Platforms / Engine / Language:** web | `core` | none
- **Symptom:** A browser game is built into one HTML file with vite-plugin-singlefile so it can be shared as a file. Opened from a server it works, but opened with file:// some features fail, such as lazily loaded chunks, or the game uses features the plugin notes do not work under file://.
- **Root cause:** Inlining a build into one HTML file removes extra requests, but file:// pages have no HTTP origin features, and code splitting can still leave separate chunks that the browser refuses to load from disk.
- **Fix:** vite-plugin-singlefile is MIT licensed (npm 2.3.4, peer vite ^5.4.21 || ^6 || ^7 || ^8). Its README says it is not meant for normal hosting and makes one HTML file, so apps with multiple entry points will not work. Under file:// it lists SPA routing via the Web History API, cookies, WebXR Immersive Mode and Worklets as not working. If dynamic import() leaves non-inlined chunks that fail under file://, the README points to issue #121 and suggests a different plugin may fit better. Options include useRecommendedBuildConfig (default true), removeViteModuleLoader (default false) and inlinePattern. Test the built file both from a server and from disk if disk opening is a goal.
- **Self-check (runtime):** Build, then open dist/index.html through a local server and directly as a file in an automated browser, and collect console errors and failed requests. Pass when: The game starts and plays in every delivery mode it claims to support, with no failed chunk loads or console errors.
- **Micro-insights:** vite-plugin-singlefile README: single file plugin; will not work or will not be optimized for apps that require multiple entry points. vite-plugin-singlefile README: under file:/// it lists SPA routing via Web History API, cookies, WebXR Immersive Mode and Worklets as not working. vite-plugin-singlefile README: non-inlined chunks from dynamic import() that fail under file:// are discussed in issue #121. License and package metadata checked on 2027-01-01 through the GitHub API, the repository license file and the npm registry; recheck before reuse because licenses can change.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://github.com/richardtallent/vite-plugin-singlefile), [2](https://github.com/richardtallent/vite-plugin-singlefile/blob/main/README.md), [3](https://www.npmjs.com/package/vite-plugin-singlefile)

### After a three.js upgrade, a model's triangles become visible when output color space is set to sRGB (`ch_threejs_data_maps_tagged_srgb_show_facets`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** A three.js app upgraded from an old release sets renderer.outputColorSpace to SRGBColorSpace as recommended. The model then shows its triangles as visible facets instead of a smooth surface. Switching output to LinearSRGBColorSpace hides the facets but gives wrong colors.
- **Root cause:** Normal, metalness and roughness maps store numbers, not colors. Decoding them as sRGB bends those numbers, which distorts lighting and normals so the underlying triangles show. Changing the output color space hides the symptom but breaks the colors.
- **Fix:** Keep outputColorSpace at SRGBColorSpace and fix the texture color spaces instead. Color textures such as the color map use SRGBColorSpace. Data textures such as normalMap, metalnessMap and roughnessMap must use NoColorSpace, which is the three.js default for new textures. Assign each texture's colorSpace explicitly according to whether it stores color or data.
- **Self-check (runtime):** Load the model, log texture.colorSpace for map, normalMap, metalnessMap and roughnessMap, and capture a frame; compare with a capture where data maps use NoColorSpace. Pass when: Data maps report NoColorSpace, the color map reports SRGBColorSpace, output stays SRGBColorSpace, and the surface is smooth with correct colors.
- **Micro-insights:** three.js forum 'Issue with SRGBColorSpace output after upgrade (r164)': the asker found the problem was setting color space for normalMap, metalnessMap and roughnessMap to SRGBColorSpace; using NoColorSpace removed the issue, and the color map should remain SRGBColorSpace. A reply in the same thread: assign each texture a color space explicitly, thinking about whether it is color or data; if data, always use NoColorSpace. The same reply notes three.js defaults new textures to NoColorSpace while older React Three Fiber versions defaulted to SRGBColorSpace. three.js 0.188 source: NoColorSpace = '', SRGBColorSpace = 'srgb', LinearSRGBColorSpace = 'srgb-linear'; Texture defaults colorSpace to NoColorSpace.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://discourse.threejs.org/t/issue-with-srgbcolorspace-output-after-upgrade-r164/66217), [2](https://threejs.org/docs/#api/en/constants/Textures)

### Roblox flipbook particles show slivers or smears of neighboring frames, worse at a distance (`ch_roblox_flipbook_frames_bleed_without_spacing`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A ParticleEmitter uses a flipbook texture with FlipbookLayout set to a grid. During playback, edges of neighboring frames appear around each particle, and the artifacts grow when particles are far from the camera.
- **Root cause:** When frames touch, texture filtering and mipmaps sample across frame borders, so pixels from neighboring frames bleed into the current frame. Smaller mip levels used at distance blend more texels, so the bleed gets worse.
- **Fix:** Add transparent spacing between each frame of the flipbook texture. The Roblox particle emitter docs say to include spacing between particle frames, and that mip filtering might require even more spacing. Then set FlipbookLayout to the matching grid (Grid2x2, Grid4x4, Grid8x8, or Custom with FlipbookSizeX and FlipbookSizeY).
- **Self-check (runtime):** Play the effect in a test place, capture particles close to the camera and far away, and check frame edges for pixels from neighboring frames. Pass when: No neighboring-frame pixels appear at near or far distances, and the flipbook plays through all frames.
- **Micro-insights:** Roblox particle emitters docs: include spacing between each of the particle frames when creating a flipbook texture; in some cases mip filtering might require even more spacing. Roblox particle emitters docs: FlipbookLayout can be None, Grid2x2, Grid4x4, Grid8x8 or Custom, with Custom defined by FlipbookSizeX and FlipbookSizeY.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-39-troubleshooting)
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/effects/particle-emitters.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A technically correct scene looks flat, and large objects, metals or foliage do not read as intended (`ch_visual_reference_depth_and_material_cues_cards`)
- **Platforms / Engine / Language:** roblox, web, vr | `core` | none
- **Symptom:** Models load and lighting works, but the scene lacks depth, metal looks like plastic, foliage looks opaque, and giant objects do not feel large.
- **Root cause:** Depth, material identity and scale are read from cues such as atmospheric fading, reflections, translucency, reference objects and surface wear. Without those cues, correct geometry can still look flat or toy-like.
- **Fix:** Consider, but test, one cue at a time from the visual reference cards: fade distant layers into haze; let metal reflect its surroundings; let light pass through thin leaves; place a small human or house beside a giant for scale; add dirt, rust and wear; keep footprints on ground surfaces; contrast warm local light with cold ambient light. Keep a cue only if before and after captures and tester comments improve. Watch frame cost on phones and standalone headsets, and keep depth-of-field and motion blur optional for comfort.
- **Self-check (measure):** Capture the scene before and after adding one cue, measure frame time on the lowest target device, and ask testers which version looks more believable and whether they can judge size and material. Pass when: Testers judge depth, material or scale better or equally well after the change, and frame time stays within the device budget.
- **Micro-insights:** Evidence status: consider_but_test, low confidence. Hypothesis: each cue improves perceived depth, material or scale. Fair test: toggle one cue at a time in the same scene and compare captures, tester ratings and frame time. Cards list footprints, scale reference, reflective metal, wear, atmospheric haze, warm versus cold light, depth of field, light shafts, bloom, vignette, motion blur, leaf translucency and golden-hour rim light. Depth of field, motion blur and vignette can cause discomfort for some players, so offer settings to reduce them.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://x.com/leolee_log/status/2138494356038250517)

### Entering VR on a PICO headset fails after upgrading three.js to r172, with XR framebuffer errors (`ch_threejs_r172_pico_webxr_layers_framebuffer_error`)
- **Platforms / Engine / Language:** vr, web | `threejs` | js_ts
- **Symptom:** On a PICO 4 with an older PICO browser, entering VR turns the view black and returns to the browser, with WebGL errors saying it cannot render to an XRWebGLLayer framebuffer outside of an XRSession animation frame callback. Older three.js versions worked, and Quest headsets were not affected.
- **Root cause:** WebXR rendering paths differ between browsers that support XR layers and those that do not. A change that assumes layer behavior can draw to an XR framebuffer outside the session frame on browsers with incomplete layer support.
- **Fix:** Update the headset browser, or upgrade three.js to a release that includes the fix from pull request #30282. The regression came from the WebXR layers change in #30112. A PICO team member reported that PICO browser v4.0, based on Chromium M125, fixed earlier WebXR issues including WebXR Layers, and suggested that older browser versions may need to avoid WebXR Layers.
- **Self-check (runtime):** Test entering and exiting VR on each target headset and browser version, and collect console errors. Pass when: VR starts and renders on every target headset without XR framebuffer errors.
- **Micro-insights:** three.js issue #30263 'r172 breaks vr on Pico4': the reporter confirmed that reverting the #30112 changes to WebXRManager.js fixed the problem on PICO 4. In the same issue, dexteryy from the PICO team reported that the latest PICO browser v4.0 fixed earlier WebXR implementation issues including WebXR Layers, and suggested avoiding WebXR Layers on older versions. Collaborator Mugen87 wrote that it should be fixed via #30282.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/30263)

### A Babylon.js WebGPU page cannot enter XR on some devices even though support checks pass (`ch_babylon_webgpu_webxr_entry_fails_when_layers_not_granted`)
- **Platforms / Engine / Language:** vr, web | `babylon` | js_ts
- **Symptom:** WebXRSessionManager.IsSessionSupportedAsync, WebGPUEngine.IsSupportedAsync and WebXRSessionManager.IsWebGPUXRSupported all return true, but creating the XR session fails because the layers feature is not granted. With the default experience, the button shows an error and the app is not told why.
- **Root cause:** Support checks cannot tell in advance whether the browser will grant XR layers. WebGPU XR needs layers, so session creation can fail after all checks passed, and the failure must be caught to fall back.
- **Fix:** Handle XR entry failure. With the default enter/exit UI, set uiOptions.onError on the default experience options; it is called with the error from enterXRAsync when entering XR through the UI fails, and the application can show a message or rebuild with a WebGL engine. If the session manager is used directly, catch the error from initializeSessionAsync. Documentation pull request #18940 clarified this behavior.
- **Self-check (runtime):** On a device or emulator known to refuse layers, press Enter XR and log whether onError runs and whether the fallback path starts. Pass when: A failed XR entry reaches application code, and the user gets a message or a working WebGL fallback.
- **Micro-insights:** Babylon.js issue #18937: even if the support checks return true, creating a WebXR session will fail if layers is not granted, reported on Chrome on the Pixel 5 and the Immersive Web Emulator. Pull request #18940: uiOptions.onError receives XR entry failures from the default button, including rejected WebGPU session requests; applications can notify the user or rebuild with a WebGL engine and scene. Babylon.js 9.40 types: WebXREnterExitUIOptions.onError?: (error: any) => void, described as called with the error from enterXRAsync when entering XR through the UI fails.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/issues/18937), [2](https://github.com/BabylonJS/Babylon.js/pull/18940)

### Hiding a Babylon.js WebXR hand by setting visibility on the hand object or its root does nothing (`ch_babylon_webxr_hand_mesh_visibility_uses_handmesh`)
- **Platforms / Engine / Language:** vr, web | `babylon` | js_ts
- **Symptom:** A WebXR app tries to hide tracked hands with myWebXRHand._handMesh.isVisible = false, or hides a parent root, but the hand stays visible.
- **Root cause:** Visibility flags on a parent do not automatically apply to child meshes, and private properties are not a stable way to reach the hand mesh.
- **Fix:** Use the public handMesh property on the WebXR hand and set visibility on the mesh itself. Hiding a parent root does not hide its children; disabling the root propagates to children, depending on the use case. To show the controller laser only in some cases, change displayLaserPointer on the pointer selection feature each frame, and limit which meshes can be picked with raySelectionPredicate.
- **Self-check (runtime):** Toggle hand visibility during a WebXR session and capture the view. Pass when: Hands hide and show as requested, and the laser appears only when intended.
- **Micro-insights:** Babylon.js forum 'WebXR - Hiding the Interaction Ray': RaananW explained that setting the parent root invisible will not influence the children, that disabling propagates to children, and that the hand mesh is available through the publicly available handMesh property instead of the private _handMesh. Same reply: the displayLaserPointer flag on the pointer selection module controls whether the laser pointer is displayed and can be changed on each frame. Babylon.js 9.40 types: WebXRControllerPointerSelection.displayLaserPointer and raySelectionPredicate.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/webxr-hiding-the-interaction-ray/44341)

### The Babylon.js WebXR near-interaction pointer dot becomes tiny or invisible when world scaling is used (`ch_babylon_webxr_near_pointer_small_with_world_scaling`)
- **Platforms / Engine / Language:** vr, web | `babylon` | js_ts
- **Symptom:** When sessionManager.worldScalingFactor changes the world scale, the small pointer shown near touch buttons stays small and can become invisible.
- **Root cause:** Pointer visuals sized in world units do not follow changes to the XR world scale unless the engine scales them too, so a scaled world can shrink the pointer.
- **Fix:** Upgrade to a Babylon.js version that includes pull request #14756, which fixed world scale issues in XR. To use a custom pointer mesh for pointer selection, pass customSelectionMeshGenerator in the pointer selection options; it returns the mesh to use, and the mesh needs to be cloned.
- **Self-check (runtime):** Enter XR, change worldScalingFactor, and capture the near pointer next to a touch button. Pass when: The pointer stays visible and proportional at each world scale.
- **Micro-insights:** Babylon.js forum 'Custom pointer in touch buttons for WebXR': RaananW said this was a bug with world scaling factor to be fixed in the next PR, later linked as pull request #14756, and that a custom pointer uses options.customSelectionMeshGenerator, which must return a mesh and needs the mesh cloned. A later reply notes the dot near touch buttons is near interaction, where the material can be changed but not the mesh itself. Babylon.js 9.40 types: WebXRSessionManager.worldScalingFactor; customSelectionMeshGenerator?: () => Mesh.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/custom-pointer-in-touch-buttons-for-webxr/47668), [2](https://github.com/BabylonJS/Babylon.js/pull/14756)

### A Babylon.js WebXR controller keeps its old behavior after the game tries to reinitialize it for a new mode (`ch_babylon_webxr_controller_behavior_changes_need_state`)
- **Platforms / Engine / Language:** vr, web | `babylon` | js_ts
- **Symptom:** An AR game wants the controller to highlight meshes in one mode, select planes in another, and carry a plane in a third. Trying to dispose and recreate the controller, or initialize it again, does nothing.
- **Root cause:** WebXR input controllers are created and updated by the underlying XR system. App code can change how it responds to their events, but cannot recreate them to change behavior.
- **Fix:** Keep one controller and switch behavior with game state. Controllers are initialized by the WebXR environment and cannot be initialized again. Subscribe to the controller's observables once, and react differently to input depending on the current state, for example with an app state variable and ActionManager.
- **Self-check (runtime):** Switch between controller modes during a session and check that each input triggers only the action for the current mode. Pass when: Each mode responds correctly without recreating controllers.
- **Micro-insights:** Babylon.js forum 'How can I change the WebXR Controller Behavior + Looking with a Button Click': RaananW explained that controllers are initialized by the WebXR environment, so the same controller cannot be initialized three times, and suggested state control that reacts differently to user input according to the current state. The asker later reported solving it with an app state and the ActionManager.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-39-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-39-troubleshooting)
- **Sources:** [1](https://forum.babylonjs.com/t/how-can-i-change-the-webxr-controller-behavior-looking-with-a-button-click/51539)

### Changing a Roblox SurfaceGui or BillboardGui Brightness does nothing (`ch_roblox_surfacegui_brightness_no_effect`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A SurfaceGui or BillboardGui on a sign or screen should glow brighter, but changing Brightness has no visible effect, or the property is inaccessible in Studio.
- **Root cause:** Brightness only applies in one lighting mode of the container. When the container follows world lighting, or renders on top of 3D content, the brightness factor is ignored.
- **Fix:** Check the conditions that disable Brightness. Brightness scales the container's light when LightInfluence is 0. When either LightInfluence is 1 or AlwaysOnTop is true, Brightness has no effect and is inaccessible in Studio. Set LightInfluence to 0 and AlwaysOnTop to false so Brightness can be edited in Studio and applied at runtime, or adjust the look with the UI colors instead.
- **Self-check (runtime):** In a playtest, set Brightness to a high value and capture the GUI with LightInfluence 0 and AlwaysOnTop false, then with each disabling setting. Pass when: Brightness changes the GUI when LightInfluence is 0 and AlwaysOnTop is false, and the disabling conditions are documented in the GUI setup.
- **Micro-insights:** Roblox in-experience containers docs: SurfaceGui.Brightness is inaccessible in Studio and has no effect when either SurfaceGui.LightInfluence is 1 or SurfaceGui.AlwaysOnTop is true; the same note is given for BillboardGui.Brightness. Roblox SurfaceGui reference: Brightness determines the factor by which the container's light is scaled when LightInfluence is 0; default 1, range 0 to 1000. Roblox SurfaceGui reference: when AlwaysOnTop is true, LightInfluence is treated as though it's 0 and Brightness has no effect.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-39-troubleshooting)
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/ui/in-experience-containers.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox ViewportFrame preview shifts or breaks when a script moves the objects inside it to change the view (`ch_roblox_viewportframe_view_changed_by_moving_objects`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A ViewportFrame shows a 3D model preview, such as an item or avatar in a shop. A script moves or rotates the model to change the view, and the preview drifts, clips or behaves inconsistently.
- **Root cause:** The ViewportFrame renders its contents from its CurrentCamera. Moving the objects changes their placement relative to each other and to any scripts or attachments, while moving the camera changes only the viewpoint.
- **Fix:** Change the view by updating the camera assigned to ViewportFrame.CurrentCamera, not the objects inside the view. If the object should also stay in the world, parent a duplicate to the ViewportFrame.
- **Self-check (runtime):** Run the preview rotation in a playtest and compare captures; log the camera CFrame and the model pivot before and after. Pass when: The preview view changes as intended while the objects inside keep their relative positions.
- **Micro-insights:** Roblox ViewportFrame docs: when you want to update the view of your ViewportFrame, be sure to update the camera, not the objects within the view. Roblox ViewportFrame docs: assign the ViewportFrame.CurrentCamera property to the camera; if the object should still be seen in the game, duplicate it in Workspace and parent the duplicate to the ViewportFrame.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-39-troubleshooting)
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/ui/viewport-frames.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

## Wave 40: Challenge Playbook & Micro-Insights

### Changing Lighting.OutdoorAmbient does not change the Roblox scene lighting (`ch_roblox_outdoorambient_ignored_when_globalshadows_off`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An artist or script changes Lighting.OutdoorAmbient to tint outdoor areas, but the scene looks the same.
- **Root cause:** Outdoor ambient is used only when the lighting system separates sheltered and open areas. With that separation off, the single ambient color is used everywhere.
- **Fix:** When Lighting.GlobalShadows is false, shadows are not drawn and no distinction is made between indoor and outdoor areas; OutdoorAmbient is ignored and Ambient is applied everywhere. Enable GlobalShadows if OutdoorAmbient should apply. Also, the effective OutdoorAmbient is clamped to be at least Ambient in each channel, so if a channel of Ambient exceeds the same channel of OutdoorAmbient, Ambient begins to apply to outdoor areas. OutdoorAmbient defaults to [127, 127, 127].
- **Self-check (runtime):** Toggle GlobalShadows and change OutdoorAmbient, capturing a screenshot each time. Assert outdoor areas change only when GlobalShadows is on. Pass when: OutdoorAmbient changes are visible when intended, and GlobalShadows state is recorded with the lighting setup.
- **Micro-insights:** Lighting.OutdoorAmbient reference: when GlobalShadows is disabled there is no distinction between occluded and non-occluded areas; OutdoorAmbient is ignored and Ambient applies everywhere; default [127, 127, 127]. Lighting.GlobalShadows reference: when false, Ambient determines the lighting hue and OutdoorAmbient will do nothing. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Lighting#OutdoorAmbient), [2](https://create.roblox.com/docs/reference/engine/classes/Lighting#GlobalShadows)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox Beam does not show all of its color or transparency keypoints (`ch_roblox_beam_segments_too_few_for_color_keypoints`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A Beam with a multi-color ColorSequence or TransparencySequence shows fewer color bands than authored, or transitions look cut off.
- **Root cause:** A gradient along a segmented strip is sampled per segment. Too few segments cannot represent every keypoint transition.
- **Fix:** A Beam is made of straight segments, with Segments defaulting to 10. Each segment can only show a transition between two colors or transparencies, so the beam needs at least n-1 segments to display correctly, where n is the number of keypoints in its Color and Transparency. Raise Segments when adding keypoints.
- **Self-check (runtime):** Count keypoints in the Beam's Color and Transparency sequences and compare with Segments. Assert Segments is at least n-1 for the larger count, and capture the beam to check the bands. Pass when: All authored color and transparency transitions are visible.
- **Micro-insights:** Beam.Segments reference: default 10; a beam requires at least n-1 segments to display correctly, where n is the number of keypoints of its Color and Transparency. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Beam#Segments)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Changing Roblox ParticleEmitter Rotation or RotSpeed does not turn particles already on screen (`ch_roblox_particle_rotation_change_affects_only_new_particles`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script changes ParticleEmitter.Rotation or RotSpeed during an effect, but particles already emitted keep their previous rotation or spin.
- **Root cause:** Per-particle starting values are chosen at emission. Later property changes apply to particles emitted afterwards.
- **Fix:** ParticleEmitter.Rotation sets the rotation range in degrees for newly emitted particles, and RotSpeed sets a random angular speed chosen upon emission. Changes to either affect only new particles; existing particles keep the rotation they were emitted with. Plan rotation changes before emission, or clear and re-emit if existing particles must change. Particles with very high angular speeds can appear to rotate slower or not at all, because rotation is sampled at the render rate.
- **Self-check (runtime):** Emit particles, change Rotation and RotSpeed, and capture frames. Assert existing particles keep their rotation and new particles use the new values. Pass when: Rotation changes behave as designed, and effects that must change existing particles re-emit them.
- **Micro-insights:** ParticleEmitter.Rotation reference: changes to this value only affect new particles; existing particles maintain the rotation at which they were originally emitted. ParticleEmitter.RotSpeed reference: a random angular speed is chosen upon emission, so changing this property doesn't affect active particles; very high angular speeds can appear slower or still due to render-rate sampling. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#Rotation), [2](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#RotSpeed)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Cleanup or follow-up code waiting on Roblox Sound.Ended never runs (`ch_roblox_sound_ended_not_fired_for_looped_or_stopped_sounds`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script plays a sound and waits for Sound.Ended to destroy it or start the next step. For looped sounds, or sounds stopped early, the code never continues.
- **Root cause:** Ended means playback reached its natural end. Looped playback never reaches an end, and an early stop is a different event.
- **Fix:** Sound.Ended does not fire for sounds with Looped true, and does not fire when the sound is stopped before playback completes. Use Sound.Stopped for sounds stopped with Sound:Stop(). Destroying a sound while it is playing does not fire Stopped. For looped sounds, end them explicitly and use Stopped or your own state.
- **Self-check (runtime):** Play a looped sound, a sound stopped early, and a sound that finishes, and record which events fire. Pass when: Every sound path that should trigger cleanup or the next step does so.
- **Micro-insights:** Sound.Ended reference: will not fire for sounds with Looped true; will not fire when the sound is stopped before playback has completed; use Stopped for that. Sound.Stopped reference: fires when the sound is stopped through Stop(); destroying a sound while playing does not fire it. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Sound#Ended), [2](https://create.roblox.com/docs/reference/engine/classes/Sound#Stopped)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox highlights stop appearing even though many Highlight instances are disabled (`ch_roblox_disabled_highlights_still_use_slots`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Highlights for hints or targets stop showing after many Highlight instances exist, even though most of them have Enabled set to false.
- **Root cause:** A disabled effect can still occupy a limited slot. Counting only enabled instances undercounts usage.
- **Fix:** The Highlight.Enabled reference says disabling a highlight does not affect performance, but disabled Highlight instances still take one of the 255 available slots, and a highlight that will stay disabled should be deleted rather than disabled. Count all Highlight instances, not only enabled ones, and destroy or reuse highlights that are no longer needed. This adds to the existing advice to pool highlights and toggle them instead of recreating them: a pool is fine while the total stays under the limit.
- **Self-check (runtime):** Count all Highlight instances in the client, enabled and disabled, during a session with many hints. Assert the total stays below 255. Pass when: Highlights appear whenever expected, and the total number of Highlight instances stays under the limit.
- **Micro-insights:** Highlight.Enabled reference: disabled Highlight instances still take one of the 255 available slots; delete a highlight that will be permanently disabled rather than disabling it. Checked on 2027-01-01 against the Roblox creator-docs reference pages in the Roblox/creator-docs repository.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-40-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Highlight#Enabled)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

## Wave 41: Challenge Playbook & Micro-Insights

### Roblox metal surfaces look flat because environment specular reflection is turned off (`ch_roblox_metalness_map_inert_without_environment_specular`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A Roblox sword or armor piece has a metalness map on its SurfaceAppearance, but it does not look metallic.
- **Root cause:** Metalness depends on reflections from the environment lighting. When Lighting.EnvironmentSpecularScale is 0, the metalness map has no effect.
- **Fix:** Set Lighting.EnvironmentSpecularScale and Lighting.EnvironmentDiffuseScale to 1 for realistic reflections, leaving the original metalness map in place. Use mostly black or white metalness values, keeping in-between values for dirt or grime over metal.
- **Self-check (runtime):** In a Studio test, scan SurfaceAppearance instances whose MetalnessMapContent is non-empty (MetalnessMap requires PluginSecurity, whereas MetalnessMapContent is readable at runtime) and flag any when Lighting.EnvironmentSpecularScale is 0; render one metal and one non-metal test part side by side. Pass when: Metal test parts are visibly distinct from non-metal parts, and no metalness map is paired with zero environment specular scale unless intended.
- **Micro-insights:** Synopsis: Roblox surface appearance and image placement (syn_D08_4_w41). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Failed attempt (context_mismatch):** Replacing or repainting the metalness map while environment specular reflection stays at zero. Changing the map cannot reveal metalness when the lighting disables its effect; fix the Lighting setting first.
- **Linked challenges:** `pairs_with` `fm_scan_bake_black_metallic_or_baked_lighting`: Check environment lighting before rebaking a metallic texture.; `pairs_with` `ch_roblox_outdoorambient_ignored_when_globalshadows_off`: Both depend on a global Lighting setting.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance), [2](https://create.roblox.com/docs/reference/engine/classes/Lighting)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Changing a Roblox Decal color does not give the chosen color (`ch_roblox_decal_color_tint_cannot_recolor_dark_image`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script sets Decal.Color3 to change team colors or flash a sign, but the decal keeps its old colors or only becomes darker.
- **Root cause:** Decal.Color3 is a tint applied to the image rather than a replacement color. Only a white base image can be freely recolored with it.
- **Fix:** Upload a white version of any decal art that must change color, preserving the shape in its transparency, and then set Decal.Color3 to the desired tint. For decals that should not change, author the final colors into the image.
- **Self-check (runtime):** Keep a manifest of decals whose Color3 changes at runtime; check that each base image's visible pixels are white, then apply two distinct tints and sample the rendered result. Pass when: Each tinted decal renders in the requested colors.
- **Micro-insights:** Synopsis: Roblox surface appearance and image placement (syn_D08_4_w41). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_resized_part_stretches_decal_use_texture`: Both concern how Roblox Decals apply images to surfaces.; `pairs_with` `fm_roblox_textureid_cannot_override_mesh_pbr`: Another case where changing one appearance property does not recolor the surface as expected.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Decal)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox script cannot swap a MeshPart's mesh by assigning its mesh property (`ch_roblox_meshpart_mesh_change_requires_applymesh`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A breakable crate, upgraded weapon or growing plant should change shape during play, but assigning a new mesh to MeshPart.MeshContent from a script fails.
- **Root cause:** The visual mesh and collision geometry of a MeshPart must stay in sync, so MeshContent cannot be written directly by runtime scripts. Only the texture can be changed on its own.
- **Fix:** Prepare a second MeshPart with the target mesh, or create one with AssetService:CreateMeshPartAsync(), and call MeshPart:ApplyMesh() with that source part. ApplyMesh copies the mesh, texture, and render and collision fidelity together.
- **Self-check (runtime):** Swap an object's mesh at runtime, then assert that MeshContent matches the source and that a raycast or collision test hits the new shape and passes through areas the new shape no longer covers. Pass when: Both the visible mesh and the collision result match the replacement mesh.
- **Micro-insights:** Synopsis: Roblox surface appearance and image placement (syn_D08_4_w41). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_editable_mesh_fails_only_in_published_game`: Both change Roblox meshes at runtime and need asset access checks.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/MeshPart), [2](https://create.roblox.com/docs/reference/engine/classes/AssetService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox brick or plank images stretch when a part is resized (`ch_roblox_resized_part_stretches_decal_use_texture`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A wall or platform built with an image on one face looks correct at first, but lengthening the part stretches the bricks across it.
- **Root cause:** A Decal stretches a single image over the whole face. A Texture repeats the image, with the repeat size set in studs.
- **Fix:** Use a Texture for repeating materials and set Texture.StudsPerTileU and Texture.StudsPerTileV to the desired tile size, keeping those values above zero. Keep Decal for single images such as logos.
- **Self-check (runtime):** Resize a test part to twice its length once with a Decal and once with a Texture, and compare the pixel spacing of the pattern in screenshots. Pass when: The Texture pattern keeps the same spacing after resizing.
- **Micro-insights:** Synopsis: Roblox surface appearance and image placement (syn_D08_4_w41). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_decal_projection_angle_and_layer_bleed`: Different engine causes of stretched decals.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-41-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Texture), [2](https://create.roblox.com/docs/reference/engine/classes/Decal)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### three.js rectangular area lights have no visible effect until their helper library is initialized (`ch_threejs_rectarealight_needs_uniform_init`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** A game adds RectAreaLight objects for windows or neon panels, but nearby objects receive no light from them, or only some materials react.
- **Root cause:** RectAreaLight needs lookup data that must be initialized separately, and it illuminates only physically based materials.
- **Fix:** Call RectAreaLightUniformsLib.init() from three/addons/lights/RectAreaLightUniformsLib.js when using WebGLRenderer, or pass RectAreaLightTexturesLib.init() from three/addons/lights/RectAreaLightTexturesLib.js into THREE.RectAreaLightNode.setLTC(RectAreaLightTexturesLib.init()) when using WebGPURenderer. Use PBR materials such as MeshStandardMaterial, and add separate shadow-casting lights if shadows are needed, because RectAreaLight casts none.
- **Self-check (runtime):** Render a PBR plane facing a RectAreaLight and compare its brightness with the light enabled and disabled; flag any scene containing a RectAreaLight whose renderer setup does not initialize the matching library. Pass when: The PBR plane is brighter when the area light is enabled.
- **Micro-insights:** Synopsis: Web rendering features that need a separate initialization or matching setup (syn_D08_3_w41). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `ch_babylon_webxr_light_estimation_burns_pbr_materials`: Both concern lighting applied to physically based materials in WebGL scenes.; `same_root_cause` `fm_babylon_lite_pbr_self_shadow_missing_lights_uniform`: Lighting effect is missing because required uniform data was not set up.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/lights/RectAreaLight.js), [2](https://github.com/mrdoob/three.js/blob/r188/examples/jsm/lights/RectAreaLightUniformsLib.js), [3](https://github.com/mrdoob/three.js/blob/r188/examples/jsm/lights/RectAreaLightTexturesLib.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### three.js clipping planes do not cut away walls or ceilings (`ch_threejs_material_clipping_planes_need_renderer_flag`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** A top-down game puts clipping planes on a roof material to reveal the room below, but the roof still renders completely.
- **Root cause:** Material clipping only applies with WebGLRenderer, and only when WebGLRenderer.localClippingEnabled is true; that flag defaults to false.
- **Fix:** With WebGLRenderer, enable renderer.localClippingEnabled before rendering clipped materials. Set Material.clipShadows if the clipped material's shadow should also be clipped. With WebGPURenderer, put the objects in a ClippingGroup imported from three/webgpu instead.
- **Self-check (runtime):** Render a clipped mesh with each supported renderer and count visible pixels on the clipped side; also scan materials with clippingPlanes in WebGL projects. Pass when: No pixels appear on the clipped side, and every WebGL material using clipping planes has local clipping enabled.
- **Micro-insights:** Synopsis: Web rendering features that need a separate initialization or matching setup (syn_D08_3_w41). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `fm_threejs_xr_global_clipping_planes_use_parent_camera`: Check VR clipping separately after enabling local clipping.; `same_root_cause` `fm_babylon_lite_scene_clip_plane_ignored_by_builtin_materials`: A clipping plane exists but the rendering path does not apply it.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/materials/Material.js), [2](https://github.com/mrdoob/three.js/blob/r188/src/renderers/WebGLRenderer.js), [3](https://github.com/mrdoob/three.js/blob/r188/src/objects/ClippingGroup.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### Mirrored or mismatched meshes render incorrectly inside a three.js BatchedMesh (`ch_threejs_batchedmesh_mirrored_instances_unsupported`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** Combining left and right props into one BatchedMesh produces wrong-looking mirrored copies, or adding a mesh to the batch fails or loses one of its attributes.
- **Root cause:** BatchedMesh does not support negatively scaled instance matrices. The first geometry defines the layout, and every later geometry must use indexes the same way and provide the same attributes.
- **Fix:** Create a pre-mirrored geometry for left-handed variants and place every instance with positive scale. Before calling BatchedMesh.addGeometry(), normalize the index usage and attributes of all geometries to match the first one. Call computeBoundingSphere() after moving instances if picking or bounds depend on them.
- **Self-check (runtime):** Validate the batch before building it: assert every instance matrix has a positive determinant and every geometry has the same index and attribute layout; then check that no unexpected console errors occur during construction. Pass when: All instances pass validation and the batch contains every intended geometry.
- **Micro-insights:** Synopsis: Web rendering features that need a separate initialization or matching setup (syn_D08_3_w41). API names were checked against three.js r188.
- **Linked challenges:** `same_root_cause` `fm_blender_mirrored_mesh_negative_scale_flips_normals_on_export`: Negative scales change the orientation of rendered geometry.; `pairs_with` `ch_threejs_shadermaterial_instancedmesh_missing_instancematrix`: Related requirements for drawing many copies of a mesh.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/objects/BatchedMesh.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### Lowering three.js VR resolution during a session does not change the current image (`ch_threejs_xr_framebuffer_scale_locked_during_session`)
- **Platforms / Engine / Language:** vr, web | `threejs` | js_ts
- **Symptom:** A VR game tries to reduce headset resolution when frame rate drops, but the current session keeps rendering at the original resolution and logs a warning.
- **Root cause:** The XR framebuffer is created when the session starts. WebXRManager.setFramebufferScaleFactor() documents that it cannot be used during a session; a call while presenting only warns.
- **Fix:** Choose the resolution with renderer.xr.setFramebufferScaleFactor() before starting the session. If the new value is needed immediately, tell the player it will apply on the next VR session, or end and let the player restart VR. Use renderer.xr.setFoveation() and scene complexity for adjustments during play only after testing them on the target headset.
- **Self-check (runtime):** In an emulated WebXR session, set the scale before starting and read the base layer dimensions; change the scale during the session and again restart the session. Pass when: Each session's framebuffer dimensions correspond to the scale value set before that session started.
- **Micro-insights:** Synopsis: Web rendering features that need a separate initialization or matching setup (syn_D08_3_w41). API names were checked against three.js r188.
- **Failed attempt (context_mismatch):** Changing framebuffer scale in the middle of a presenting session. three.js logs Cannot change framebuffer scale while presenting; the session's layer was already created with the earlier value.
- **Linked challenges:** `trades_off_against` `ch_threejs_foveated_vr_edges_distorted`: Foveation and resolution both trade visual quality for VR performance.; `pairs_with` `fm_webxr_spectator_mirror_needs_antialias_false_for_different_resolutions`: Related VR resolution differences.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-41-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-41-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/renderers/webxr/WebXRManager.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

## Wave 42: Challenge Playbook & Micro-Insights

### three.js texture keeps its old size or format after its image is swapped (`ch_threejs_texture_dimensions_locked_after_first_use`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** After a texture has been used, replacing its image with one of a different size, format or type renders wrong or logs a WebGL error.
- **Root cause:** After the initial use of a texture, its dimensions, format and type cannot be changed. Changing sampling or upload parameters such as wrap modes, filters, anisotropy or flipY after initial use requires needsUpdate to be true.
- **Fix:** Call texture.dispose() and create a new texture when the dimensions, format or type change. For sampling changes only, set texture.needsUpdate = true.
- **Self-check (runtime):** In a browser test, record each texture's image size, format and type on first upload and flag any later change to the same texture object without dispose and recreation. Pass when: No used texture changes dimensions, format or type in place, and sampling changes are followed by needsUpdate.
- **Micro-insights:** Synopsis: Geometry and texture updates that the renderer does not pick up automatically (syn_D08_3_w42). API names were checked against three.js r188.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-42-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/textures/Texture.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### three.js shadow blur shows bands, or LightShadow.radius does nothing (`ch_threejs_shadow_radius_banding_or_no_effect`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** Soft shadows show striped bands, or raising LightShadow.radius does not soften the shadow at all.
- **Root cause:** LightShadow.radius values greater than 1 blur shadow edges, but high values cause banding, and a larger shadow map size allows a higher radius before banding shows. The property has no effect when the shadow map type is BasicShadowMap.
- **Fix:** Keep radius modest for the shadow map size, raise the map size if more blur is needed, and use a shadow map type other than BasicShadowMap when radius should apply.
- **Self-check (runtime):** Render a test scene with the chosen radius and map size and compare shadow edges; check renderer.shadowMap.type when radius is above 1. Pass when: Shadow edges are smooth without visible bands, and radius is not relied on with BasicShadowMap.
- **Micro-insights:** Synopsis: Shadow settings that depend on shadow type or update flags (syn_D08_5_w42). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `ch_threejs_shadow_autoupdate_false_freezes_shadows`: Both are three.js shadow settings that depend on another shadow setting.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-42-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/lights/LightShadow.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### three.js Sprite never casts a shadow even with castShadow true (`ch_threejs_sprite_castshadow_has_no_effect`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** A billboard Sprite set to cast shadows does not produce a shadow on the ground.
- **Root cause:** Sprites do not cast shadows, so setting castShadow to true on a Sprite has no effect.
- **Fix:** If a shadow is needed, use a mesh such as a plane with the sprite texture and alphaTest or transparency, and set castShadow on that mesh.
- **Self-check (runtime):** Scan the scene for Sprite objects with castShadow true and report them as shadows that will not appear. Pass when: No Sprite relies on castShadow, and objects that need shadows are shadow-casting meshes.
- **Micro-insights:** Synopsis: Shadow settings that depend on shadow type or update flags (syn_D08_5_w42). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `ch_threejs_shadow_autoupdate_false_freezes_shadows`: Both produce missing three.js shadows despite shadow flags.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-42-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/objects/Sprite.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### three.js render to a custom render target looks untonemapped or in the wrong color space (`ch_threejs_tone_mapping_skipped_on_render_target`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** An offscreen pass, minimap or post-processing input rendered to a WebGLRenderTarget looks too dark, too bright or differently colored compared with the screen.
- **Root cause:** In WebGLRenderer, tone mapping is only applied when rendering to the screen or into an XR render target, and the output color space is only applied in those cases too.
- **Fix:** Apply tone mapping and color space conversion in a later pass that renders to the screen, for example with OutputPass in the post-processing chain, or account for the linear output when reading the render target.
- **Self-check (runtime):** Render the same scene to the screen and to a custom render target, then compare brightness and color after the final screen pass. Pass when: The final image on screen has the intended tone mapping and color space, and intermediate targets are handled knowingly.
- **Micro-insights:** Synopsis: Tone mapping applied only on screen output (syn_D08_6_w42). API names were checked against three.js r188.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-42-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-42-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/renderers/WebGLRenderer.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### three.js InstancedMesh ignores moved or recolored instances, or draws the wrong count (`ch_threejs_instancedmesh_updates_need_needsupdate`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** Calling setMatrixAt or setColorAt on an InstancedMesh does not change what is drawn, or instances are culled or missing.
- **Root cause:** instanceMatrix must have needsUpdate set to true after modifying instanced data with setMatrixAt, and instanceColor likewise after setColorAt. The count can be lowered at runtime but must not exceed the instance count passed to the constructor. The bounding box and sphere are not computed automatically.
- **Fix:** After updating matrices set instanceMatrix.needsUpdate = true, and after updating colors set instanceColor.needsUpdate = true. Keep count at or below the constructor count, and call computeBoundingBox or computeBoundingSphere after moving instances when culling matters.
- **Self-check (runtime):** In a browser test, change one instance matrix and read back the rendered position or pixels; check count against the constructor count and recompute bounds after moves. Pass when: Instance changes appear on screen, count stays within the allocated size, and bounds match the moved instances.
- **Micro-insights:** Synopsis: Geometry and texture updates that the renderer does not pick up automatically (syn_D08_3_w42). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `fm_threejs_instanced_color_set_after_first_render`: Both concern instance data that does not appear until the right update flag or setup is used.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-42-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/objects/InstancedMesh.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### three.js shadows stop updating after shadowMap.autoUpdate is turned off (`ch_threejs_shadow_autoupdate_false_freezes_shadows`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** After disabling automatic shadow updates for performance, moving objects keep old shadows or new objects cast none.
- **Root cause:** Shadows can be frozen at two levels: renderer.shadowMap and each LightShadow have autoUpdate and needsUpdate. If a LightShadow has autoUpdate false, its needsUpdate must be set to true and a render call made to update that light shadow; if renderer.shadowMap.autoUpdate is false, shadowMap.needsUpdate must also be set for the next render.
- **Fix:** When a shadow should refresh, set renderer.shadowMap.needsUpdate = true (if renderer.shadowMap.autoUpdate is false) and light.shadow.needsUpdate = true (if light.shadow.autoUpdate is false) before the next render, or turn autoUpdate back on for scenes with frequent movement.
- **Self-check (runtime):** Move a shadow caster while automatic updates are off and compare the shadow before and after setting needsUpdate. Pass when: Shadows match current object positions after each intended refresh.
- **Micro-insights:** Synopsis: Shadow settings that depend on shadow type or update flags (syn_D08_5_w42). API names were checked against three.js r188.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-42-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/lights/LightShadow.js), [2](https://github.com/mrdoob/three.js/blob/r188/src/renderers/webgl/WebGLShadowMap.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### Roblox SpecialMesh changes how a part looks but not how it collides (`ch_roblox_specialmesh_keeps_part_collision`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A character cannot walk correctly over a mesh made with SpecialMesh, or bumps into invisible space around it.
- **Root cause:** A SpecialMesh only changes the appearance of a part. The collision model of the part remains the same, so the mesh geometry is not taken into account.
- **Fix:** Use a MeshPart when collision should follow the mesh, and set its CollisionFidelity in Studio (it cannot be read or set by scripts at runtime); or resize or reshape the underlying part, or add invisible collision parts, to match the SpecialMesh shape.
- **Self-check (runtime):** In a Studio test, find SpecialMesh children whose visual bounds differ from the parent part size, and walk a character over them. Pass when: Collision matches the visible shape for walkable meshes, or the mismatch is intentional.
- **Micro-insights:** Synopsis: Geometry and texture updates that the renderer does not pick up automatically (syn_D08_3_w42). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_bone_animation_does_not_change_collision_shape`: Visual changes do not change the Roblox collision shape.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-42-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/SpecialMesh), [2](https://create.roblox.com/docs/reference/engine/classes/MeshPart)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox particles disappear sooner than the Lifetime value set (`ch_roblox_particle_lifetime_capped_at_20_seconds`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A ParticleEmitter with Lifetime above 20 seconds loses particles earlier than expected.
- **Root cause:** Particles have a maximum lifetime of 20 seconds, and Lifetime values higher than this are internally capped at 20.
- **Fix:** Design long-lived effects within 20 seconds, or re-emit particles to keep an effect going; do not rely on Lifetime above 20.
- **Self-check (runtime):** Scan ParticleEmitter instances and flag any whose Lifetime maximum is above 20. Pass when: No emitter depends on a particle lifetime above 20 seconds.
- **Micro-insights:** Synopsis: Particle settings with hidden limits (syn_D10_1_w42). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_disabled_emitter_leaves_live_particles_or_never_stops`: That node notes the 20 second cap; this node makes the cap its own check.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-42-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/effects/particle-emitters), [2](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

## Wave 43: Challenge Playbook & Micro-Insights

### A three.js MeshMatcapMaterial casts shadows but never shows shadows falling on it (`ch_threejs_matcap_casts_but_does_not_receive_shadows`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** A matcap-shaded character or prop drops a shadow on the floor, but shadows from other objects never darken the matcap surface.
- **Root cause:** MeshMatcapMaterial does not respond to lights because the matcap image encodes baked lighting. It can cast a shadow onto an object that receives shadows, but it does not self-shadow or receive shadows.
- **Fix:** If a surface must show received shadows, use a lit material such as MeshStandardMaterial or MeshLambertMaterial. Keep MeshMatcapMaterial for stylized surfaces where baked shading is intended, and do not expect receiveShadow to add shadows to it.
- **Self-check (runtime):** Render a test scene with a shadow-casting light, a matcap mesh with receiveShadow true, and a caster above it; read back pixels on the matcap surface with and without the caster. Pass when: Either the matcap surface is intentionally unshadowed, or the surface that must receive shadows uses a lit material and darkens under the caster.
- **Micro-insights:** Synopsis: Lights and shadows that ignore a setting or no longer apply (syn_D08_5_w43). API names were checked against three.js r188.
- **Failed attempt (context_mismatch):** Setting receiveShadow true on a MeshMatcapMaterial. MeshMatcapMaterial does not respond to lights and does not receive shadows, so receiveShadow does not add shadows to it.
- **Linked challenges:** `same_root_cause` `fm_babylon_shader_material_does_not_receive_shadows`: Both leave a surface unshadowed because the material does not receive shadows.; `pairs_with` `ch_threejs_sprite_castshadow_has_no_effect`: Casting and receiving shadows fail for different object and material types.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-43-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/materials/MeshMatcapMaterial.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### Adding a three.js LightProbe to a scene has no effect (`ch_threejs_lightprobe_no_longer_evaluated`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** A LightProbe is added to light a scene or character indirectly, but the lighting does not change.
- **Root cause:** In three.js r188, LightProbe is deprecated and is no longer evaluated by WebGLRenderer or WebGPURenderer, so adding one to a scene has no effect.
- **Fix:** Use LightProbeGrid (from three/addons/lighting/LightProbeGrid.js with WebGPURenderer), LightProbeGridWebGL (from three/addons/lighting/LightProbeGridWebGL.js with WebGLRenderer), or Scene.environment for indirect lighting instead of LightProbe, and remove leftover LightProbe objects so they are not mistaken for active lights.
- **Self-check (runtime):** Render the scene with and without the LightProbe and compare the output; then replace it with Scene.environment, LightProbeGrid (WebGPURenderer), or LightProbeGridWebGL (WebGLRenderer) and compare again. Pass when: No code relies on LightProbe for lighting, and the intended indirect lighting comes from LightProbeGrid, LightProbeGridWebGL, or Scene.environment.
- **Micro-insights:** Synopsis: Lights and shadows that ignore a setting or no longer apply (syn_D08_5_w43). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `fm_unity_light_probe_ringing_backside_spot`: Probe lighting can be missing or wrong depending on engine support.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-43-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-43-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/lights/LightProbe.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### Rotating a three.js DirectionalLight does not change where it shines (`ch_threejs_directional_light_rotation_has_no_effect`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** A script rotates a DirectionalLight to move the sun or change shadow direction, but the lighting and shadows stay the same.
- **Root cause:** three.js DirectionalLight works like a target direct light: its direction is calculated from the light's position to its target position, so setting its rotation has no effect.
- **Fix:** Move the light's position, or move directionalLight.target (and add the target to the scene if it is not there) so the line from position to target points the intended way.
- **Self-check (runtime):** Rotate the DirectionalLight in a test and compare shadow direction before and after; then move its position or target and compare again. Pass when: Shadow and light direction follow the light position and target, and no gameplay code depends on DirectionalLight rotation.
- **Micro-insights:** Synopsis: Lights and shadows that ignore a setting or no longer apply (syn_D08_5_w43). API names were checked against three.js r188.
- **Failed attempt (context_mismatch):** Rotating a DirectionalLight to aim the sun or shadows. DirectionalLight direction comes from its position and target position, so changing rotation leaves lighting and shadows unchanged.
- **Linked challenges:** `pairs_with` `ch_threejs_shadow_autoupdate_false_freezes_shadows`: Directional light direction and shadow updates both depend on how the light and shadow map are driven.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-43-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-43-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/lights/DirectionalLight.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### three.js textures loaded as ImageBitmap ignore Texture.flipY and premultiplyAlpha on WebGL (`ch_threejs_imagebitmap_ignores_texture_flipy_and_premultiply`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** Textures loaded through ImageBitmapLoader appear upside down, or transparent edges look wrong, even though texture.flipY or texture.premultiplyAlpha was set.
- **Root cause:** With WebGLRenderer and the WebGL backend of WebGPURenderer, Texture.flipY and Texture.premultiplyAlpha have no effect when the texture image is an ImageBitmap. Those options must be set on the loader with ImageBitmapLoader.setOptions before loading. The WebGPU backend applies the texture properties to ImageBitmap as well.
- **Fix:** Call loader.setOptions with the needed imageOrientation and premultiplyAlpha before loading. To match the default Texture behavior, three.js documents { imageOrientation: 'flipY', premultiplyAlpha: 'none' }.
- **Self-check (runtime):** Load a test image with a visible top marker through ImageBitmapLoader on the WebGL path, once with texture.flipY set and once with loader.setOptions, and compare orientation and edge colors. Pass when: ImageBitmap textures have the intended orientation and alpha edges on each renderer path the game uses.
- **Micro-insights:** Synopsis: Material and texture options that need a matching mode or loader option (syn_D08_4_w43). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `fm_premultiplied_alpha_texture_dark_fringe_with_straight_blend`: Premultiply settings change texture edges and orientation handling.; `pairs_with` `ch_threejs_texture_dimensions_locked_after_first_use`: Texture upload options must be set before the texture is used.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-43-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/loaders/ImageBitmapLoader.js), [2](https://github.com/mrdoob/three.js/blob/r188/src/textures/Texture.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### three.js blendSrc, blendDst or blendEquation settings have no effect (`ch_threejs_custom_blend_factors_need_customblending`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** A material sets custom blend factors for a glow, multiply or special blend, but it renders with normal blending.
- **Root cause:** Material.blending must be set to CustomBlending before custom blending properties such as blendSrc, blendDst or blendEquation have any effect. Separately, SubtractiveBlending and MultiplyBlending require premultipliedAlpha to be true.
- **Fix:** Set material.blending = THREE.CustomBlending when using custom blend factors or equations. When using SubtractiveBlending or MultiplyBlending, also set material.premultipliedAlpha = true.
- **Self-check (runtime):** Render the material over a known background with the custom blend settings, once with the default blending and once with CustomBlending, and compare the blended pixels with the expected blend result. Pass when: Custom blend settings change the output only when blending is CustomBlending, and subtractive or multiply blending uses premultiplied alpha.
- **Micro-insights:** Synopsis: Material and texture options that need a matching mode or loader option (syn_D08_4_w43). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `fm_premultiplied_alpha_texture_dark_fringe_with_straight_blend`: Blend modes and premultiplied alpha must match.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-43-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/materials/Material.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### Raising sheen on a three.js MeshPhysicalMaterial shows no sheen (`ch_threejs_sheen_invisible_with_default_black_sheen_color`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** A fabric or velvet material sets sheen above zero, but no soft sheen highlight appears.
- **Root cause:** MeshPhysicalMaterial.sheenColor is multiplied by sheen (and sheenColorMap RGB is multiplied by sheenColor), and sheenColor defaults to black (0x000000), so sheenColor must be a non-black color for sheen or sheenColorMap to be visible.
- **Fix:** Set sheenColor to a non-black tint (for example 0xffffff when also using a sheenColorMap with the right colorSpace, since sheenColorMap is multiplied by sheenColor) in addition to setting sheen.
- **Self-check (runtime):** Render the material with sheen set and the default sheenColor, then with a non-black sheenColor, and compare the edge highlight. Pass when: Sheen is visible when intended, because sheenColor is not black wherever sheen is above zero (including when sheenColorMap is used).
- **Micro-insights:** Synopsis: Material and texture options that need a matching mode or loader option (syn_D08_4_w43). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `ch_threejs_custom_blend_factors_need_customblending`: A material feature can stay invisible until a related property is set.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-43-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/materials/MeshPhysicalMaterial.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### A Phaser TilemapGPULayer keeps showing old tiles after the tile data is edited (`ch_phaser_tilemap_gpu_layer_stale_after_tile_edit`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** Tiles are changed, removed or placed at runtime on a GPU tilemap layer, but the screen still shows the previous tiles.
- **Root cause:** A TilemapGPULayer renders from a GPU data texture. The layer can be edited, but it does not update automatically when tiles change; generateLayerDataTexture is called automatically only by setTileset.
- **Fix:** After editing tile data in a TilemapGPULayer, call layer.generateLayerDataTexture() so the GPU texture matches the new tiles.
- **Self-check (runtime):** Change a tile on a GPU layer in a test, render, and read the pixel at that tile before and after calling generateLayerDataTexture. Pass when: Every runtime tile edit on a GPU layer is followed by generateLayerDataTexture, and the rendered tiles match the layer data.
- **Micro-insights:** Synopsis: Tile layers that do not refresh after edits (syn_D08_2_w43). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `fm_phaser_tilemap_offset_when_tileset_tile_size_differs`: Tilemap rendering depends on regenerated or matching layer data.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-43-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/tilemaps/TilemapGPULayer.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Babylon.js enableSoftTransparentShadow has no effect while transparencyShadow is off (`ch_babylon_soft_transparent_shadows_need_transparency_shadow`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** Soft transparent shadows are enabled on a ShadowGenerator for glass or other semi-transparent casters, but those transparent meshes cast no shadow at all.
- **Root cause:** When ShadowGenerator.transparencyShadow is false, transparent submeshes are skipped during shadow map rendering, so semi-transparent casters produce no shadow and enableSoftTransparentShadow has no effect. By definition, ShadowGenerator.transparencyShadow must be set to true for enableSoftTransparentShadow to work.
- **Fix:** Set shadowGenerator.transparencyShadow = true before or together with enableSoftTransparentShadow, and check the alpha texture settings if the material uses an alpha texture.
- **Self-check (runtime):** Render a semi-transparent caster with enableSoftTransparentShadow true and transparencyShadow false, then true, and confirm whether a soft transparent shadow appears under the caster. Pass when: Soft transparent shadows appear only when transparencyShadow is also true.
- **Micro-insights:** Synopsis: Lights and shadows that ignore a setting or no longer apply (syn_D08_5_w43). API names were checked against Babylon.js 9.40.0.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-43-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-43-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/Lights/Shadows/shadowGenerator.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

## Wave 44: Challenge Playbook & Micro-Insights

### Changing Roblox Sky.StarCount does not show stars when celestial bodies are hidden (`ch_roblox_sky_stars_hidden_when_celestial_bodies_disabled`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A night scene still has no stars after StarCount is raised.
- **Root cause:** Sky.CelestialBodiesShown controls whether the sun, moon and stars are rendered. When it is false, all three are hidden regardless of the other Sky properties, so Sky.StarCount has no visible effect.
- **Fix:** Set Sky.CelestialBodiesShown to true before adjusting Sky.StarCount. If the sun or moon must remain hidden, keep in mind that disabling celestial bodies also hides procedural stars; use skybox imagery for stars in that case.
- **Self-check (runtime):** In a night-time play test, render a Sky with CelestialBodiesShown false and then true, keeping StarCount above zero, and compare the captured frames. Pass when: Every scene that expects procedural stars has CelestialBodiesShown true, and changing that property makes the stars appear.
- **Micro-insights:** Synopsis: Sky, lighting notifications and shadow bias controlled by another setting (syn_D08_5_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01. Consider but test (consider_but_test, low confidence): Skybox imagery painted with stars may provide a visually similar night sky while CelestialBodiesShown is false. Test: Compare a custom skybox containing painted stars, with CelestialBodiesShown false, against a scene with procedural stars, using the same camera.
- **Linked challenges:** `pairs_with` `ch_roblox_lighting_changed_misses_shadow_and_fog_changes`: Sky and lighting changes both depend on specific properties.; `pairs_with` `fm_roblox_skybox_orientation_not_in_mirror_reflections_or_per_viewport`: Both concern Roblox sky behavior.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-44-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Sky)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox Lighting.LightingChanged does not notify scripts when shadows or fog change (`ch_roblox_lighting_changed_misses_shadow_and_fog_changes`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script that mirrors lighting settings into a UI or another effect stays out of date after GlobalShadows or fog properties change.
- **Root cause:** Lighting.LightingChanged fires for many Lighting property changes and when a Sky is added or removed, but it never fires when Lighting.GlobalShadows, FogColor, FogStart or FogEnd changes.
- **Fix:** Connect to Lighting:GetPropertyChangedSignal() for each of GlobalShadows, FogColor, FogStart and FogEnd, or use the general Changed signal, and read the current values in the handler.
- **Self-check (runtime):** Connect separate listeners to LightingChanged and to GetPropertyChangedSignal for each shadow and fog property, change each property once, and compare the event counts. Pass when: Every shadow and fog change reaches the listener that updates dependent state.
- **Micro-insights:** Synopsis: Sky, lighting notifications and shadow bias controlled by another setting (syn_D08_5_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_atmosphere_startdistance_ignored_by_legacy_fog`: Fog properties have additional visibility rules.; `pairs_with` `ch_roblox_localplayer_arrived_from_teleport_missed_by_late_connection`: Both depend on which engine events a script actually receives.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Lighting), [2](https://create.roblox.com/docs/reference/engine/classes/Object)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox union smoothing leaves hard edges between different materials or colors (`ch_roblox_union_smoothing_stops_at_material_or_color_boundary`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Increasing SmoothingAngle smooths some parts of a curved union, but a visible crease remains where two parts of the union differ in color or material.
- **Root cause:** PartOperation.SmoothingAngle sets a threshold in degrees for smoothing normals, but smoothing does not affect the normals between different materials or different colors. Very large angles can also cause a shadowing effect on sharp edges.
- **Fix:** Give adjacent parts of the union the same material and color where the surface should look continuous. The documentation says values between 30 and 70 degrees usually produce a good result. If the color boundary and a smooth surface are both required, use a mesh with authored normals.
- **Self-check (runtime):** Build three unions from the same curved parts: one with matching colors and materials, one with different colors, and one with different materials. Apply the same SmoothingAngle and inspect the shading across each boundary. Pass when: Continuous shading appears at every intended boundary, and unions do not need angles of 90 degrees or more.
- **Micro-insights:** Synopsis: Surface data fixed at creation or interrupted by boundaries (syn_D08_4_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_created_surface_appearance_maps_fixed_and_editable_images_checkerboard`: Surface materials affect the final appearance in both cases.; `pairs_with` `fm_blender_hard_surface_exported_with_smooth_normals`: Both concern where surface normals should be smooth or sharp.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/PartOperation)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox SurfaceAppearance created at runtime shows a checkerboard or keeps its original maps (`ch_roblox_created_surface_appearance_maps_fixed_and_editable_images_checkerboard`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A dynamically painted mesh looks like a checkerboard to clients, or changing the map content after creating the SurfaceAppearance does not change the mesh.
- **Root cause:** AssetService:CreateSurfaceAppearanceAsync() cannot reassign or swap the content of its maps after the SurfaceAppearance is created. EditableImages do not replicate from server to client, so an EditableImage assigned to a SurfaceAppearance map on the server appears as a checkerboard to clients.
- **Fix:** Create the SurfaceAppearance with all final maps. Prefer asset-based maps for lower memory use. If editable images are necessary, create the EditableImage-based SurfaceAppearance on the client, and update the same underlying EditableImage instead of swapping maps.
- **Self-check (runtime):** In a two-client play test, create a SurfaceAppearance with an EditableImage on the client and edit that image, and record what each client renders. Pass when: No client renders a checkerboard, and every intended client shows the edited image.
- **Micro-insights:** Synopsis: Surface data fixed at creation or interrupted by boundaries (syn_D08_4_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_threejs_texturesource_dataready_false_needs_another_update`: Texture content must reach the rendering client at the right time.; `pairs_with` `ch_roblox_contentprovider_requestqueuesize_unreliable_loading_bar`: Texture and asset loading affect what the client displays.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-44-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AssetService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Setting generateMipmaps on a three.js CompressedTexture does not create missing mipmaps (`ch_threejs_compressed_texture_mipmaps_must_be_embedded`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** Distant ground or wall textures shimmer or look noisy after a game switches to compressed textures.
- **Root cause:** CompressedTexture sets generateMipmaps to false because mipmaps cannot be generated for compressed data. In WebGLRenderer, the compressed 2D upload sends only the levels present in the texture's mipmaps array.
- **Fix:** Export compressed textures with the full mipmap chain embedded and supply those levels in CompressedTexture.mipmaps. Include the mipmap check in the asset import step. This upload behavior was checked in WebGLRenderer.
- **Self-check (runtime):** Run an asset check over every CompressedTexture that uses a mipmapped minFilter and count the mipmap levels against the expected chain for its width and height. Pass when: Every texture expected to use mipmaps contains the complete chain, or is explicitly marked as not needing mipmaps.
- **Micro-insights:** Synopsis: Surface data fixed at creation or interrupted by boundaries (syn_D08_4_w44). API names were checked against three.js r188.
- **Failed attempt (context_mismatch):** Setting generateMipmaps to true on a CompressedTexture that contains only the base level. The CompressedTexture documentation says compressed data cannot generate mipmaps, and WebGLRenderer uploads only the compressed mip levels supplied by the texture.
- **Linked challenges:** `pairs_with` `fm_webgl_texture_black_when_not_mipmap_complete`: Both involve incomplete mipmap data.; `pairs_with` `ch_babylon_optimizeindices_does_not_remove_unused_vertices`: Memory optimizations can require changes during asset export.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/textures/CompressedTexture.js), [2](https://github.com/mrdoob/three.js/blob/r188/src/renderers/webgl/WebGLTextures.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### Changing a three.js LightShadow.bias does nothing while biasNode is defined (`ch_threejs_shadow_bias_ignored_when_biasnode_defined`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** Shadow acne or detached shadows remain after tuning light.shadow.bias in a scene that uses WebGPURenderer.
- **Root cause:** LightShadow.biasNode is a node version of bias and is supported only with WebGPURenderer. ShadowNode uses shadow.biasNode when it is defined and otherwise reads the numeric bias.
- **Fix:** Tune the node assigned to LightShadow.biasNode, or clear biasNode so the numeric bias applies. Do not rely on biasNode to change shadows in WebGLRenderer; use bias there.
- **Self-check (runtime):** Scan every shadow-casting light and record bias, biasNode and the renderer type, then render the same scene before and after changing the numeric bias. Pass when: Each light has one intended bias source, and no WebGLRenderer scene depends on biasNode.
- **Micro-insights:** Synopsis: Sky, lighting notifications and shadow bias controlled by another setting (syn_D08_5_w44). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `ch_threejs_shadow_radius_banding_or_no_effect`: Shadow settings depend on renderer or shadow-map mode.; `pairs_with` `fm_threejs_webgpu_xr_shadow_pass_uses_xr_camera`: Shadow behavior differs in WebGPU and XR rendering paths.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/lights/LightShadow.js), [2](https://github.com/mrdoob/three.js/blob/r188/src/nodes/lighting/ShadowNode.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### Moving the transform node of a Babylon.js WebXR cube layer does not move the layer (`ch_babylon_webxr_cube_layer_ignores_translation`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** A cube layer used as a sky or panorama rotates with its transform node but stays in the same place when the node moves.
- **Root cause:** WebXRLayers.createCubeLayer() documents that cube layers synchronize only rotation because the WebXR API does not support cube-layer translation. The composition layer writes only layer.orientation for XRCubeLayer, while other spatial layers receive both position and orientation.
- **Fix:** Use a cube layer only when rotation is enough, as with an environment panorama. For a surface that must move with the scene, put the image on a regular mesh or use a layer type that supports translation.
- **Self-check (runtime):** Create a cube layer and a quad layer, move and rotate both transform nodes, and compare the native layer transforms. Pass when: Every layer that gameplay must translate is a type that receives position updates.
- **Micro-insights:** Synopsis: VR layers and depth values that need special handling (syn_D08_7_w44). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `ch_babylon_webxr_raw_depth_requires_meter_scale`: Both concern XR runtime constraints on rendered content.; `pairs_with` `fm_aframe_camera_moved_directly_is_overridden_in_vr`: XR systems control transforms differently from ordinary objects.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/XR/features/WebXRLayers.pure.ts), [2](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/XR/features/Layers/WebXRCompositionLayer.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

### Babylon.js WebXR depth occlusion is wrong when raw depth values are treated as meters (`ch_babylon_webxr_raw_depth_requires_meter_scale`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** A custom depth-based occlusion or distance effect puts virtual objects in front of or behind real surfaces at the wrong distances.
- **Root cause:** WebXRDepthSensing.rawValueToMeters is the scale factor for converting raw depth values to meters. Babylon's own depth shader multiplies camera depth by this value. The public value starts as null until depth information arrives.
- **Fix:** Read rawValueToMeters from the current frame, skip custom depth calculations while it is null, and multiply custom raw depth samples by it. Babylon's built-in depth-sensing material already applies the conversion, so do not apply it a second time there.
- **Self-check (runtime):** Render a depth test with two different raw-to-meter scale values and compare the distance calculated by the custom shader with the expected distance in meters. Pass when: The calculated distance matches in both cases, and no custom calculation uses a null scale.
- **Micro-insights:** Synopsis: VR layers and depth values that need special handling (syn_D08_7_w44). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `fm_babylon_stereo_post_processes_shared_between_eyes`: Both concern depth or rendering across XR views.; `pairs_with` `ch_babylon_ray_intersectsbox_ignores_ray_length`: Both require an explicit distance calculation.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/XR/features/WebXRDepthSensing.pure.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

## Wave 45: Challenge Playbook & Micro-Insights

### Phaser CanvasTexture.getPixel() reads old colors until CanvasTexture.update() runs (`ch_phaser_canvastexture_getpixel_stale_until_update`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A game draws onto a CanvasTexture and then checks a pixel color, but gets the color from before the drawing, or hits a runtime error.
- **Root cause:** CanvasTexture.getPixel() and getPixels() read the texture's stored pixel array. Drawing on the canvas does not refresh that array; CanvasTexture.update() copies the canvas into it with getImageData(). The documentation warns that without update() the result may be out of date or throw a runtime error.
- **Fix:** Call canvasTexture.update() after drawing to the canvas and before reading pixels with getPixel() or getPixels().
- **Self-check (runtime):** Create a CanvasTexture, fill it with a new color through its context, read a pixel with getPixel() before and after calling update(). Pass when: The read before update() returns the old color or throws, and the read after update() returns the newly drawn color.
- **Micro-insights:** Synopsis: Texture reads, mipmaps, saved keys and material variants (syn_D08_4_w45). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_threejs_shader_readback_rgba_render_target_pixels`: Both concern reading pixels back from a texture.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/textures/CanvasTexture.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Phaser DynamicTextures and RenderTextures do not get mipmaps unless mipmapRegeneration is on (`ch_phaser_dynamictexture_mipmaps_need_mipmapregeneration`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A game enables mipmaps, but objects drawn onto a DynamicTexture or RenderTexture still shimmer or look aliased when scaled down.
- **Root cause:** Phaser does not automatically apply mipmaps to DynamicTextures, because regenerating them costs over 10 microseconds per frame. Mipmaps for framebuffers are used only when the render config option mipmapRegeneration is true; it defaults to false.
- **Fix:** If DynamicTextures or RenderTextures must render with mipmaps, set mipmapRegeneration to true in the render config, and weigh the regeneration cost.
- **Self-check (runtime):** Enable mipmaps, draw a detailed image to a DynamicTexture, display it scaled down, and compare with mipmapRegeneration false and true. Pass when: With mipmapRegeneration true the scaled-down DynamicTexture uses mipmaps, and with the default false it does not.
- **Micro-insights:** Synopsis: Texture reads, mipmaps, saved keys and material variants (syn_D08_4_w45). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `fm_webgl_texture_black_when_not_mipmap_complete`: Both concern mipmap data that is missing or stale.; `pairs_with` `ch_phaser_canvastexture_getpixel_stale_until_update`: Both need an explicit update after drawing to a Phaser texture.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/textures/DynamicTexture.js), [2](https://github.com/phaserjs/phaser/blob/v4.3.0/src/core/typedefs/RenderConfig.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Phaser RenderTexture.saveTexture() destroys another texture that already has the key (`ch_phaser_rendertexture_savetexture_destroys_existing_key`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A scene saves a RenderTexture under a key used before, and sprites that used the earlier texture stop rendering.
- **Root cause:** By default saveTexture() removes and destroys an existing texture with the same key, for example one saved the last time the scene ran, and the new texture takes the key. Any Game Object still using the destroyed texture can no longer render it. Passing false as the overwrite argument, added in 4.3.0, keeps the other texture and does not save this one.
- **Fix:** Use unique keys for saved RenderTextures, or pass false as overwrite when an existing texture with that key must be kept, and check the saved result.
- **Self-check (runtime):** Save a RenderTexture under a key, restart the scene, create a new RenderTexture and save it under the same key while a sprite still uses the first saved texture; repeat with overwrite false. Pass when: With the default, the earlier texture is destroyed and its sprite stops rendering; with overwrite false, the earlier texture stays and the new one is not saved.
- **Micro-insights:** Synopsis: Texture reads, mipmaps, saved keys and material variants (syn_D08_4_w45). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_phaser_parallel_scenes_load_same_texture_key`: Both concern Phaser texture keys shared by name.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/gameobjects/rendertexture/RenderTexture.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Phaser LightsManager.maxLights cannot be changed at runtime (`ch_phaser_lights_maxlights_only_from_game_config`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A scene tries to raise the number of lights by setting lights.maxLights, but extra lights are still culled.
- **Root cause:** LightsManager.maxLights is the fixed maximum number of lights a camera and the lights shader process. It is compiled into the light shader as LIGHT_COUNT from the renderer config, and the documentation says to change it through the maxLights property in the game config because it cannot be changed at runtime. When more lights exist than the maximum, the furthest lights from the camera are culled each frame.
- **Fix:** Set maxLights in the game config before the game starts, and keep the number of nearby active lights within that limit.
- **Self-check (runtime):** Start a game with the default maxLights, add more lights than the maximum near the camera, then set lights.maxLights higher at runtime and compare which lights affect the scene. Pass when: Changing maxLights at runtime does not change how many lights are applied; only a game started with a higher config value does.
- **Micro-insights:** Synopsis: Lighting and atmosphere settings controlled by configuration or another property (syn_D08_5_w45). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_phaser_lights_stay_enabled_after_scene_shutdown`: Both concern Phaser light manager state.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/gameobjects/lights/LightsManager.js), [2](https://github.com/phaserjs/phaser/blob/v4.3.0/src/renderer/webgl/renderNodes/BatchHandlerQuad.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### three.js Scene.environmentRotation does not rotate a material's own envMap (`ch_threejs_scene_environmentrotation_ignored_when_material_has_envmap`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** Rotating scene.environmentRotation turns the lighting on most objects, but a material with its own envMap keeps its old reflection direction.
- **Root cause:** Scene.environmentRotation influences only materials lit by Scene.environment. In WebGLRenderer, the environment rotation is used when the scene environment applies and material.envMap is null; otherwise the material's own envMapRotation is used.
- **Fix:** For a material with its own envMap, rotate material.envMapRotation. Use scene.environmentRotation for materials that use the scene environment.
- **Self-check (runtime):** Give one material its own envMap, change scene.environmentRotation, and compare its reflections with a material that uses scene.environment; then change the material's envMapRotation. Pass when: The material with its own envMap changes only when envMapRotation changes, while materials using scene.environment follow environmentRotation.
- **Micro-insights:** Synopsis: Lighting and atmosphere settings controlled by configuration or another property (syn_D08_5_w45). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `ch_threejs_scene_environment_not_updated_after_first_time_in_xr`: Both concern how three.js applies the scene environment.; `pairs_with` `fm_blender_gltf_zero_roughness_needs_environment_map`: Environment lighting depends on the environment map in use.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/scenes/Scene.js), [2](https://github.com/mrdoob/three.js/blob/r188/src/renderers/WebGLRenderer.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### Babylon.js DirectionalLight.autoCalcShadowZBounds does nothing unless autoUpdateExtends is true (`ch_babylon_directional_autocalcshadowzbounds_needs_autoupdateextends`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** A directional light's shadows are clipped in depth after autoCalcShadowZBounds is enabled.
- **Root cause:** In directionalLight.pure.ts, autoCalcShadowZBounds is evaluated inside the autoUpdateExtends check (autoUpdateExtends || _orthoLeft === Number.MAX_VALUE). After the initial extent calculation or when ortho extents are already set, autoCalcShadowZBounds does not recompute shadowMinZ and shadowMaxZ unless autoUpdateExtends is true.
- **Fix:** Enable autoUpdateExtends on the DirectionalLight before relying on autoCalcShadowZBounds, or set shadowMinZ and shadowMaxZ manually.
- **Self-check (runtime):** On a DirectionalLight with shadows, set autoUpdateExtends false and autoCalcShadowZBounds true, move casters in depth, and compare the shadow depth range; then set autoUpdateExtends true. Pass when: The depth bounds follow the casters only when autoUpdateExtends is true.
- **Micro-insights:** Synopsis: Lighting and atmosphere settings controlled by configuration or another property (syn_D08_5_w45). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `ch_shadow_acne_peter_panning`: Shadow depth range and bias both affect shadow quality.; `pairs_with` `ch_godot_vr_directional_shadow_tracking_flicker`: Directional shadow settings matter in VR too.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/Lights/directionalLight.pure.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

### Roblox Atmosphere.Glare and Decay show no effect when Haze is zero (`ch_roblox_atmosphere_glare_and_decay_need_haze`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A scene raises Atmosphere.Glare or changes Decay, but the sky and sunlight look unchanged.
- **Root cause:** Atmosphere.Glare must be used with an Atmosphere.Haze level higher than 0 to see any effect. Atmosphere.Decay, the hue away from the sun, must be used with both Haze and Glare higher than 0.
- **Fix:** Set Atmosphere.Haze above 0 before tuning Glare, and set both Haze and Glare above 0 before tuning Decay.
- **Self-check (runtime):** Set Haze to 0 and change Glare, then set Haze above 0 and change Glare again; repeat for Decay with Glare at 0 and above 0. Pass when: Glare changes the image only when Haze is above 0, and Decay changes it only when both Haze and Glare are above 0.
- **Micro-insights:** Synopsis: Lighting and atmosphere settings controlled by configuration or another property (syn_D08_5_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_atmosphere_startdistance_ignored_by_legacy_fog`: Both concern Roblox Atmosphere properties that depend on other settings.; `pairs_with` `ch_roblox_atmosphere_offset_skybox_bleeds_through`: Both concern Roblox atmosphere appearance.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-45-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Atmosphere)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox uses only one of several MaterialVariants with the same name and BaseMaterial (`ch_roblox_duplicate_materialvariant_same_name_and_basematerial`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Two custom materials share a name, and parts show the wrong variant or an old version of it.
- **Root cause:** MaterialService identifies a MaterialVariant by the combination of MaterialVariant.Name and MaterialVariant.BaseMaterial. If more than one MaterialVariant has the same name and BaseMaterial under MaterialService, only one of them can be used. MaterialVariant.BaseMaterial writes require PluginSecurity (Studio/plugins only), and base-material override properties such as MaterialService.GrassName are NotScriptable; scripts use GetBaseMaterialOverride() and SetBaseMaterialOverride().
- **Fix:** Give each MaterialVariant a unique name for its BaseMaterial, and set base-material overrides from scripts with MaterialService:SetBaseMaterialOverride().
- **Self-check (runtime):** Place two MaterialVariants with the same Name and BaseMaterial under MaterialService, assign that name to parts, and check which variant is shown; then rename one and check again. Pass when: No two MaterialVariants under MaterialService share both Name and BaseMaterial, and each part shows the intended variant.
- **Micro-insights:** Synopsis: Texture reads, mipmaps, saved keys and material variants (syn_D08_4_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_renamed_materialvariant_not_followed_by_parts`: Both concern how Roblox finds MaterialVariants by name.; `pairs_with` `fm_roblox_terrain_slot_loses_deleted_materialvariant`: Both concern MaterialVariant references.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/MaterialService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

## Wave 46: Challenge Playbook & Micro-Insights

### Godot OpenXR foveated rendering does nothing because VRS is not set to XR or post effects disable it (`ch_godot_openxr_foveation_needs_vrs_xr_and_no_glow`)
- **Platforms / Engine / Language:** vr, pc | `godot` | gdscript
- **Symptom:** A VR project sets the OpenXR foveation level, but the headset image and GPU time do not change.
- **Root cause:** On the Mobile and Forward+ renderers, Viewport.vrs_mode must be set to Viewport.VRS_XR for foveation to take effect. Foveation is disabled if post effects such as glow, bloom or depth of field are used. OpenXRInterface.foveation_level is accessible only after the interface is initialized.
- **Fix:** On Mobile or Forward+, set the XR viewport's vrs_mode to Viewport.VRS_XR. Turn off glow, bloom and depth of field if foveation must stay active, and set foveation_level only after the OpenXR interface is initialized.
- **Self-check (measure):** Run the VR scene on a foveation-capable headset with the foveation level set high, once with vrs_mode left default, once with VRS_XR, and once with glow enabled, and compare GPU frame time. Pass when: GPU time drops only when vrs_mode is VRS_XR and glow, bloom and depth of field are off.
- **Micro-insights:** Synopsis: VR foveation, stereo reflections and shadows (syn_D08_5_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_unity_foveated_rendering_setting_alone_has_no_effect`: Both require an extra renderer or project condition before foveation takes effect.; `pairs_with` `fm_ffr_bypassed`: Both are cases where foveation is configured but does not apply.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/xr/openxr_settings.rst), [2](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_openxrinterface.rst), [3](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_viewport.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### Unity XR foveated rendering is enabled in project settings but has no visible or performance effect (`ch_unity_foveated_rendering_setting_alone_has_no_effect`)
- **Platforms / Engine / Language:** vr, pc | `unity` | csharp
- **Symptom:** A Quest or PC VR project turns on foveated rendering in the XR plug-in settings, or sets foveatedRenderingLevel in a script, and the periphery stays full resolution.
- **Root cause:** Enabling the foveated rendering project setting on its own has no effect, and Unity ignores the runtime foveatedRenderingLevel if the project setting is not enabled. XRDisplaySubsystem can take up to three frames to initialize. Unity does not support foveated rendering with the Built-In Render Pipeline, and Windows standalone XR must use DirectX 12 or Vulkan.
- **Fix:** Enable foveated rendering in the XR provider plug-in settings, use URP, and on Windows standalone use DirectX 12 or Vulkan. Wait until the XRDisplaySubsystem is initialized, for example three frames, then set XRDisplaySubsystem.foveatedRenderingLevel between 0 and 1.
- **Self-check (measure):** Enable only the project setting and measure GPU time; then also set foveatedRenderingLevel after three frames and measure again. Record the render pipeline and graphics API. Pass when: The periphery is rendered at lower resolution only when the project setting is enabled, the runtime level is above zero, the pipeline is not Built-In, and the Windows graphics API is DirectX 12 or Vulkan.
- **Micro-insights:** Synopsis: VR foveation, stereo reflections and shadows (syn_D08_5_w46). API names were checked against Unity 6000.7 manual, current LTS docs on 2027-01-02.
- **Failed attempt (context_mismatch):** Enabling the foveated rendering project setting without setting the runtime level. The periphery stays at full resolution.
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://docs.unity.com/en-us/engine/6000.7/manual/xr/graphics/foveated-rendering/enable.md), [2](https://docs.unity.com/en-us/engine/6000.7/manual/xr/graphics/foveated-rendering/support.md)
- **Attribution:** Unity Manual 6000.7, copyright Unity Technologies; content paraphrased

### Unreal screen space reflections do not line up in VR (`ch_unreal_vr_screen_space_reflections_misaligned`)
- **Platforms / Engine / Language:** vr, pc | `unreal` | cpp, blueprint
- **Symptom:** Reflective floors or metal in a VR scene show reflections that do not match the objects they reflect, and the mismatch is obvious in the headset.
- **Root cause:** Screen space reflections still work in VR, but the reflections they produce can have issues matching what they reflect in the world. Reflection probes are cheaper and suffer less from reflection-alignment issues.
- **Fix:** Use reflection probes instead of screen space reflections for VR scenes where reflection alignment matters.
- **Self-check (runtime):** View a reflective surface in the headset with SSR enabled and then with reflection probes, and compare whether the reflection lines up with the reflected object. Pass when: Reflections line up with the reflected objects when reflection probes are used.
- **Micro-insights:** Synopsis: VR foveation, stereo reflections and shadows (syn_D08_5_w46). API names were checked against Unreal Engine 5.9 documentation.
- **Linked challenges:** `pairs_with` `ch_unreal_vr_screen_space_gi_differs_between_eyes`: Both are Unreal screen-space lighting limits in stereo VR.; `pairs_with` `fm_godot_xr_ssr_same_image_both_eyes`: Both concern screen-space reflections behaving badly in VR.
- **Playbooks:** [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://dev.epicgames.com/documentation/en-us/unreal-engine/xr-best-practices-in-unreal-engine)
- **Attribution:** Unreal Engine documentation, copyright Epic Games; content paraphrased

### Unreal screen space global illumination differs between the two VR eyes (`ch_unreal_vr_screen_space_gi_differs_between_eyes`)
- **Platforms / Engine / Language:** vr, pc | `unreal` | cpp, blueprint
- **Symptom:** Indirect lighting in a VR scene looks different in the left and right eye, which is uncomfortable.
- **Root cause:** Screen space techniques can generate differences between the displays for the two eyes in the HMD, and those differences can cause user discomfort.
- **Fix:** Avoid screen space global illumination in VR. Prefer static lights and lightmaps, and keep dynamic lights few and non-overlapping if dynamic lighting is required.
- **Self-check (runtime):** Capture the left and right eye views of the same frame with screen space global illumination on, then with baked lighting, and compare indirect lighting between the eyes. Pass when: The two eye views show matching indirect lighting.
- **Micro-insights:** Synopsis: VR foveation, stereo reflections and shadows (syn_D08_5_w46). API names were checked against Unreal Engine 5.9 documentation.
- **Playbooks:** [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://dev.epicgames.com/documentation/en-us/unreal-engine/xr-best-practices-in-unreal-engine)
- **Attribution:** Unreal Engine documentation, copyright Epic Games; content paraphrased

### Polygon faces removed from unseen sides of VR props become visible (`ch_unreal_vr_missing_polygon_faces_become_visible`)
- **Platforms / Engine / Language:** vr, pc | `unreal` | cpp, blueprint
- **Symptom:** A VR player looks behind or inside a prop and sees through missing faces into places they should not see.
- **Root cause:** In non-immersive experiences it is common to remove polygon faces that the player cannot see. In VR, players can look around more freely, so missing faces can let them see things they are not supposed to see.
- **Fix:** Keep faces on sides of VR props that a player can reach or look around, and check props from angles a desktop camera would not use.
- **Self-check (runtime):** Inspect VR props from behind, below and inside reachable spaces in the headset, and list any missing faces. Pass when: No reachable viewing angle shows a missing face or the inside of a prop that should be closed.
- **Micro-insights:** Synopsis: VR meshes with faces removed from unseen sides (syn_D08_3_w46). API names were checked against Unreal Engine 5.9 documentation.
- **Linked challenges:** `pairs_with` `ch_godot_xr_room_scale_characterbody_parent_checks_wrong_location`: Both are VR world issues that appear because players can move and look more freely.
- **Playbooks:** [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://dev.epicgames.com/documentation/en-us/unreal-engine/xr-best-practices-in-unreal-engine)
- **Attribution:** Unreal Engine documentation, copyright Epic Games; content paraphrased

### Godot ignores imported vertex colors unless the material uses them as albedo (`ch_godot_imported_vertex_colors_ignored_without_flag`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** A mesh painted with vertex colors imports into Godot and renders with a flat material color.
- **Root cause:** BaseMaterial3D.vertex_color_use_as_albedo defaults to false. The vertex color is used as the albedo color only when this flag is true.
- **Fix:** Enable vertex_color_use_as_albedo on the material that should show the mesh vertex colors.
- **Self-check (runtime):** Import a mesh with distinct vertex colors, render it with the default material flag, then enable vertex_color_use_as_albedo and compare. Pass when: The vertex colors appear only when vertex_color_use_as_albedo is true.
- **Micro-insights:** Synopsis: Materials, decals and terrain details that ignore unset textures or flags (syn_D08_4_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_godot_decal_invisible_without_albedo_or_emission_texture`: Both are Godot material setups where authored color data is ignored until a texture or flag is set.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_basematerial3d.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### Godot directional shadows are missing on large objects with unsubdivided meshes (`ch_godot_directional_shadow_missing_on_large_unsubdivided_mesh`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** A large floor or terrain mesh casts no directional shadow, or parts of its shadow are missing, even after bias tweaks.
- **Root cause:** DirectionalLight3D.directional_shadow_pancake_size can fix missing shadows when large objects use unsubdivided meshes. A high pancake size can cause artifacts in the shadows of large objects close to the edge of the frustum, and setting the size to 0 turns pancaking off.
- **Fix:** If shadows are missing on large unsubdivided meshes and the problem is not shadow bias, adjust Pancake Size. If a high value causes artifacts near the frustum edge, reduce it.
- **Self-check (runtime):** Place a large unsubdivided mesh under a directional light, record missing shadows, then change Pancake Size and compare the shadow and any edge artifacts. Pass when: The large mesh casts its shadow, and the pancake size is not high enough to create artifacts near the frustum edge.
- **Micro-insights:** Synopsis: VR foveation, stereo reflections and shadows (syn_D08_5_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_unreal_vr_screen_space_reflections_misaligned`: Both are lighting artifacts fixed by changing the lighting method or a shadow parameter.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_directionallight3d.rst), [2](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/3d/lights_and_shadows.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### A Godot Decal is invisible when it has neither an albedo nor an emission texture (`ch_godot_decal_invisible_without_albedo_or_emission_texture`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** A decal meant to change only normals or roughness never appears.
- **Root cause:** Either Decal.texture_albedo or Decal.texture_emission must be set for the Decal to be visible. A decal that only affects normal or ORM still needs an albedo texture, because the albedo alpha channel determines where the normal and ORM are overridden.
- **Fix:** Assign an albedo texture even for normal-only or ORM-only decals, and use its alpha as the mask. Set albedo_mix to 0.0 when the decal should not blend albedo.
- **Self-check (runtime):** Create a decal with only a normal texture, then add an albedo texture with alpha and set albedo_mix to 0, and compare visibility. Pass when: The decal is visible once texture_albedo or texture_emission is set.
- **Micro-insights:** Synopsis: Materials, decals and terrain details that ignore unset textures or flags (syn_D08_4_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_decal.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### Unity terrain detail meshes or grass textures do not paint because Read/Write is off (`ch_unity_terrain_detail_mesh_requires_read_write`)
- **Platforms / Engine / Language:** pc | `unity` | csharp
- **Symptom:** Adding a detail mesh or grass texture to Terrain Paint Details fails or the details do not appear.
- **Root cause:** A mesh must have its Read/Write property enabled to be used as a terrain detail mesh. Textures used in the Paint Details panel must also have Read/Write enabled.
- **Fix:** Enable Read/Write on detail meshes and on textures used for Paint Details, then add them to the terrain again.
- **Self-check (static):** Try to add a detail mesh and a grass texture with Read/Write disabled, then enable Read/Write and add them again. Pass when: The detail mesh and grass texture can be painted after Read/Write is enabled.
- **Micro-insights:** Synopsis: Materials, decals and terrain details that ignore unset textures or flags (syn_D08_4_w46). API names were checked against Unity 6000.7 manual, current LTS docs on 2027-01-02.
- **Linked challenges:** `pairs_with` `ch_unity_terrain_created_only_at_runtime_missing_from_build`: Both are Unity Terrain setup requirements.
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://docs.unity.com/en-us/engine/6000.7/manual/creating-environments/script-terrain/terrain-grass.md)
- **Attribution:** Unity Manual 6000.7, copyright Unity Technologies; content paraphrased

### A Godot alternative tile does not inherit properties from its base tile (`ch_godot_alternative_tile_does_not_inherit_base_properties`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** A flipped or rotated alternative tile loses collision, occlusion or custom data that the base tile has.
- **Root cause:** When an alternative tile is created, none of the properties from the base tile are inherited. Properties must be set again on the alternative tile if they should match the base tile.
- **Fix:** After creating an alternative tile, copy the needed collision, navigation, occlusion and custom data properties onto it.
- **Self-check (static):** Create an alternative tile from a base tile that has collision, and compare the alternative tile's collision and custom data with the base tile. Pass when: Each alternative tile has the properties the game expects, set explicitly.
- **Micro-insights:** Synopsis: Tile alternatives that do not copy base tile properties (syn_D08_2_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_godot_gridmap_meshlibrary_ignores_materials_set_on_node`: Both are Godot tile or grid assets that do not pick up properties from the place the author expects.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/2d/using_tilesets.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

## Wave 47: Challenge Playbook & Micro-Insights

### Lights placed inside a three.js BundleGroup do not light the bundled objects (`ch_threejs_bundlegroup_lights_are_not_supported`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** Objects inside a BundleGroup render unlit on WebGPURenderer, even though a light is a child of the same group.
- **Root cause:** BundleGroup documentation says only renderable 3D objects are allowed in a bundle group, and other types such as lights are not supported and must be added to the scene outside the group. A light inside the group is recorded with the bundle's own list and is not used when the bundled objects are drawn, so it contributes nothing. BundleGroup.static lets the renderer skip updating transforms and material properties until needsUpdate is set, and adding or removing objects always requires needsUpdate to be true.
- **Fix:** Keep lights outside the BundleGroup. If the bundle is static, set needsUpdate to true after changing transforms or materials, and always after adding or removing objects.
- **Self-check (runtime):** Render a lit mesh inside a BundleGroup with the light inside the group, then move the light outside the group, and compare lighting on WebGPURenderer. Pass when: The mesh is lit only when the light is outside the BundleGroup.
- **Micro-insights:** Synopsis: Web renderer groups, clipping and post-processing pipelines (syn_D08_6_w47). API names were checked against three.js r188 and dev 631b2cb.
- **Linked challenges:** `pairs_with` `ch_threejs_nested_clippinggroup_keeps_stale_planes_r188`: Both are three.js WebGPURenderer scene-graph groups with limits on what they contain or update.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/631b2cbac5456bc34d128fdb139f682f29c2da7b/docs/pages/BundleGroup.html.md), [2](https://github.com/mrdoob/three.js/issues/34304)
- **Attribution:** three.js source and documentation comments, licensed MIT; content paraphrased

### Nested three.js ClippingGroups keep old clipping planes on r188 (`ch_threejs_nested_clippinggroup_keeps_stale_planes_r188`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** A nested ClippingGroup ignores planes added later to its parent, keeps the previous parent's planes after being moved, stays clipped after its planes are cleared while clipIntersection changes, or two empty child groups reuse another parent's planes.
- **Root cause:** On three.js r188, ClippingContext.update() misses some changes, so nested clipping keeps old planes. The context version and cache key changed only when the group's own plane count changed, and the parent was compared by version only, so two parents with the same version looked identical. The fix was merged on 2026-12-30, after r188, and is on the development branch but not in r188. ClippingGroup can only be used with WebGPURenderer.
- **Fix:** On r188, avoid relying on nested ClippingGroup changes after creation, or use a development build that includes the fix. After upgrading, retest parent plane changes, reparenting, clearing planes while changing clipIntersection, and empty nested groups.
- **Self-check (runtime):** On r188 and on a build with the fix, nest ClippingGroups, add a plane to the parent, reparent a child group, and clear a group's planes while changing clipIntersection, then compare the clipped result. Pass when: On the fixed build, nested groups follow parent plane changes, reparenting and cleared planes; on r188 the test records the stale clipping.
- **Micro-insights:** Synopsis: Web renderer groups, clipping and post-processing pipelines (syn_D08_6_w47). API names were checked against three.js r188 and dev 631b2cb.
- **Linked challenges:** `pairs_with` `ch_threejs_material_clipping_planes_need_renderer_flag`: Both are three.js clipping setups that do not clip as expected.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/631b2cbac5456bc34d128fdb139f682f29c2da7b/docs/pages/ClippingGroup.html.md), [2](https://github.com/mrdoob/three.js/blob/631b2cbac5456bc34d128fdb139f682f29c2da7b/src/renderers/common/ClippingContext.js), [3](https://github.com/mrdoob/three.js/issues/36192), [4](https://github.com/mrdoob/three.js/pull/36207)
- **Attribution:** three.js source and documentation comments, licensed MIT; content paraphrased

### Babylon.js rendering pipeline removeCamera removes the wrong camera when the given camera is not in the pipeline (`ch_babylon_pipeline_removecamera_unknown_camera_removes_last`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** On Babylon.js 9.40.0, calling removeCamera on a DefaultRenderingPipeline, TAARenderingPipeline or SSRRenderingPipeline with a camera that is not attached removes a different camera, and post-processing disappears from it.
- **Root cause:** On 9.40.0, removeCamera takes the index of the camera in the pipeline's camera list and splices at that index without checking it. If the camera is not in the list, indexOf returns -1, and splice(-1, 1) removes the last camera. The fix merged on 2026-12-29 checks that the index is not -1 before splicing, and is on master but not in 9.40.0.
- **Fix:** On 9.40.0, only call removeCamera with a camera that is attached to that pipeline, or upgrade to a build that includes the fix.
- **Self-check (runtime):** Attach two cameras to a DefaultRenderingPipeline on 9.40.0, call removeCamera with a third camera that was never attached, and list the cameras that still have the pipeline. Pass when: Both attached cameras keep the pipeline after removeCamera is called with an unattached camera.
- **Micro-insights:** Synopsis: Web renderer groups, clipping and post-processing pipelines (syn_D08_6_w47). API names were checked against Babylon.js 9.40.0 and master 5ea8ffc.
- **Linked challenges:** `pairs_with` `ch_babylon_pipeline_dispose_without_camera_leaves_postprocesses`: Both are Babylon.js rendering pipeline camera-list bugs present in 9.40.0.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/5ea8ffcd4f4dedbffd2ddadb8a4717a171aba718/packages/dev/core/src/PostProcesses/RenderPipeline/Pipelines/defaultRenderingPipeline.pure.ts), [2](https://github.com/BabylonJS/Babylon.js/blob/5ea8ffcd4f4dedbffd2ddadb8a4717a171aba718/packages/dev/core/src/PostProcesses/RenderPipeline/Pipelines/taaRenderingPipeline.pure.ts), [3](https://github.com/BabylonJS/Babylon.js/blob/5ea8ffcd4f4dedbffd2ddadb8a4717a171aba718/packages/dev/core/src/PostProcesses/RenderPipeline/Pipelines/ssrRenderingPipeline.pure.ts), [4](https://github.com/BabylonJS/Babylon.js/issues/19552), [5](https://github.com/BabylonJS/Babylon.js/pull/19553)
- **Attribution:** Babylon.js source and documentation comments, licensed Apache-2.0; content paraphrased

### Disposing a Babylon.js DefaultRenderingPipeline or TAARenderingPipeline with no camera attached leaves its post-processes (`ch_babylon_pipeline_dispose_without_camera_leaves_postprocesses`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** On Babylon.js 9.40.0, a glow or other pipeline effect stays in the scene after the pipeline is disposed, if no camera is attached to it.
- **Root cause:** On 9.40.0, DefaultRenderingPipeline disposes its post-processes inside a loop over its attached cameras. If no camera is attached, the loop never runs, so post-processes such as the glow layer are not released. The fix merged on 2026-12-29 disposes each post-process once even if no camera is attached, and is on master but not in 9.40.0.
- **Fix:** On 9.40.0, dispose the pipeline while a camera is still attached, or upgrade to a build that includes the fix.
- **Self-check (runtime):** Create a DefaultRenderingPipeline with glow, remove all of its cameras, dispose the pipeline, and check whether the glow layer is still in the scene. Pass when: No pipeline post-process remains after dispose.
- **Micro-insights:** Synopsis: Web renderer groups, clipping and post-processing pipelines (syn_D08_6_w47). API names were checked against Babylon.js 9.40.0 and master 5ea8ffc.
- **Linked challenges:** `pairs_with` `ch_babylon_switching_active_camera_leaves_prepass_disabled`: Both are Babylon.js post-processing pipeline state problems.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/5ea8ffcd4f4dedbffd2ddadb8a4717a171aba718/packages/dev/core/src/PostProcesses/RenderPipeline/Pipelines/defaultRenderingPipeline.pure.ts), [2](https://github.com/BabylonJS/Babylon.js/issues/19617), [3](https://github.com/BabylonJS/Babylon.js/pull/19618)
- **Attribution:** Babylon.js source and documentation comments, licensed Apache-2.0; content paraphrased

### Switching Babylon.js scene.activeCamera leaves the prepass disabled, and TAA reprojection throws and stops rendering (`ch_babylon_switching_active_camera_leaves_prepass_disabled`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** After changing scene.activeCamera to a camera whose pipeline needs the prepass, effects that need the prepass do not work, and a TAARenderingPipeline with reprojectHistory enabled throws and the render loop stops.
- **Root cause:** PrePassRenderer decides whether the prepass is needed from the post-processes of the active camera, but it only updates while it is marked dirty. Changing scene.activeCamera or scene.activeCameras does not mark it dirty, so the prepass can stay disabled for the new camera. With TAA reprojection, the pass then reads a missing velocity texture and throws. A proposed engine fix was closed in favor of documenting an application-side workaround, and master still does not mark the prepass dirty on active camera changes.
- **Fix:** Right after changing scene.activeCamera or scene.activeCameras, call scene.prePassRenderer?.markAsDirty() so the prepass is rebuilt for the new camera.
- **Self-check (runtime):** Create a TAARenderingPipeline with reprojectHistory on a camera that is not active, switch scene.activeCamera to it, and check for the error, then repeat with markAsDirty() right after the switch. Pass when: After the switch with markAsDirty(), the prepass is enabled, no error is thrown, and rendering continues.
- **Micro-insights:** Synopsis: Web renderer groups, clipping and post-processing pipelines (syn_D08_6_w47). API names were checked against Babylon.js 9.40.0 and master 5ea8ffc.
- **Linked challenges:** `pairs_with` `ch_babylon_ssr_attenuate_backface_removes_front_reflections_with_world_normals`: Both are Babylon.js post-processing effects that depend on pipeline or prepass state.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/5ea8ffcd4f4dedbffd2ddadb8a4717a171aba718/packages/dev/core/src/Rendering/prePassRenderer.pure.ts), [2](https://github.com/BabylonJS/Babylon.js/issues/19028), [3](https://github.com/BabylonJS/Babylon.js/pull/19034)
- **Attribution:** Babylon.js source and documentation comments, licensed Apache-2.0; content paraphrased

### Babylon.js SSR attenuateBackfaceReflection removes good reflections when normals are stored in world space (`ch_babylon_ssr_attenuate_backface_removes_front_reflections_with_world_normals`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** On Babylon.js 9.40.0, turning on SSR attenuateBackfaceReflection removes reflections of front faces as well as back faces, for example after an IBL shadows pipeline is added.
- **Root cause:** The option compares the reflected ray, which is in view space, with the normal at the hit point as it is stored. World-space normals, which IBL shadows turn on, and unsigned normals were converted only for the reflecting surface, not for the normal at the hit. The fix merged on 2026-12-29 converts the hit normal the same way, and is on master but not in 9.40.0. A separate issue remains: SSRRenderingPipeline checks the normal space only when it is built.
- **Fix:** On 9.40.0, avoid attenuateBackfaceReflection when the scene stores normals in world space, such as with IBL shadows, or upgrade to a build that includes the fix. If the normal storage changes after SSR is built, rebuild the SSR pipeline.
- **Self-check (runtime):** Render an SSR scene with attenuateBackfaceReflection on, with and without IBL shadows, and compare the reflected pixels. Pass when: Front-face reflections stay when IBL shadows are added and attenuateBackfaceReflection is on.
- **Micro-insights:** Synopsis: Web renderer groups, clipping and post-processing pipelines (syn_D08_6_w47). API names were checked against Babylon.js 9.40.0 and master 5ea8ffc.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/5ea8ffcd4f4dedbffd2ddadb8a4717a171aba718/packages/dev/core/src/PostProcesses/thinSSRPostProcess.ts), [2](https://github.com/BabylonJS/Babylon.js/blob/5ea8ffcd4f4dedbffd2ddadb8a4717a171aba718/packages/dev/core/src/PostProcesses/RenderPipeline/Pipelines/ssrRenderingPipeline.pure.ts), [3](https://github.com/BabylonJS/Babylon.js/issues/19621), [4](https://github.com/BabylonJS/Babylon.js/pull/19622)
- **Attribution:** Babylon.js source and documentation comments, licensed Apache-2.0; content paraphrased

### Godot volumetric fog, SDFGI and VoxelGI do not appear on the Mobile or Compatibility renderer (`ch_godot_volumetric_fog_and_sdfgi_only_in_forward_plus`)
- **Platforms / Engine / Language:** web, mobile, pc | `godot` | gdscript
- **Symptom:** A Godot scene shows volumetric fog or real-time global illumination in the editor on Forward+, but the fog or indirect light is missing in a web, mobile or Compatibility export.
- **Root cause:** Volumetric fog is only supported in the Forward+ renderer, not the Mobile or Compatibility renderers. SDFGI and VoxelGI are also only supported with the Forward+ renderer. Web exports use the Compatibility renderer.
- **Fix:** Use Forward+ when the scene depends on volumetric fog, SDFGI or VoxelGI. For Mobile, Compatibility or web targets, replace them with supported alternatives such as fog volumes made from other techniques, baked lighting, or simpler fog.
- **Self-check (runtime):** Export or run the scene once with Forward+ and once with Compatibility, and compare whether volumetric fog and SDFGI or VoxelGI are visible. Pass when: The effect is visible on Forward+ and the project does not depend on it on renderers where it is unsupported.
- **Micro-insights:** Synopsis: Godot lighting and XR fullscreen effects limited by renderer or view (syn_D08_5_w47). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_godot_sdfgi_dynamic_bake_mode_does_not_contribute_indirect_light`: Both are Godot global illumination limits.; `pairs_with` `fm_web_export_renderer_not_supported_black_screen`: Both depend on the Godot renderer used by a web export.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-47-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/3d/volumetric_fog.rst), [2](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/3d/global_illumination/using_sdfgi.rst), [3](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/3d/global_illumination/using_voxel_gi.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### A Godot mesh set to Dynamic bake mode does not contribute indirect light to SDFGI (`ch_godot_sdfgi_dynamic_bake_mode_does_not_contribute_indirect_light`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** A moving or Dynamic mesh is lit by SDFGI but does not bounce light onto nearby surfaces, so the indirect lighting looks wrong.
- **Root cause:** SDFGI supports dynamic lights, but not dynamic occluders or dynamic emissive surfaces. A mesh in Dynamic bake mode is not taken into account in SDFGI generation. It receives indirect lighting from the scene, but it does not contribute indirect lighting, and this acts the same as Disabled bake mode when using SDFGI.
- **Fix:** For meshes that should contribute to SDFGI, use a bake mode that SDFGI includes, such as Static, instead of Dynamic.
- **Self-check (runtime):** Place a bright mesh near a wall, set its global illumination mode to Dynamic and then to Static, bake or update SDFGI, and compare the indirect light on the wall. Pass when: The wall receives indirect light from the mesh when the mesh uses a bake mode that SDFGI includes.
- **Micro-insights:** Synopsis: Godot lighting and XR fullscreen effects limited by renderer or view (syn_D08_5_w47). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_godot_lightmap_baking_not_supported_in_web_editor`: Both concern which Godot baked or real-time lighting setup contributes light.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-47-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/3d/global_illumination/using_sdfgi.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### Godot cannot bake lightmaps in the web editor (`ch_godot_lightmap_baking_not_supported_in_web_editor`)
- **Platforms / Engine / Language:** web, pc | `godot` | gdscript
- **Symptom:** A project opened in the Godot web editor cannot bake LightmapGI, so baked lighting cannot be created there.
- **Root cause:** Baking lightmaps in the web editors is not supported because of graphics API limitations. On the web platform, only rendering lightmaps that were baked on a different platform is supported.
- **Fix:** Bake LightmapGI in a desktop editor, then open or export the project for the web so the web build only renders the already baked lightmaps.
- **Self-check (runtime):** Bake the lightmap in a desktop editor, export for web, and check that the baked lighting appears in the browser. Pass when: The web build shows the lightmaps baked on desktop.
- **Micro-insights:** Synopsis: Godot lighting and XR fullscreen effects limited by renderer or view (syn_D08_5_w47). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_godot_web_no_webgpu_or_csharp`: Both are Godot web platform limits.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-47-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/3d/global_illumination/using_lightmap_gi.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### A Godot XR fullscreen effect that reads the screen texture disables XR rendering optimizations (`ch_godot_xr_fullscreen_effect_reading_screen_texture_disables_optimizations`)
- **Platforms / Engine / Language:** vr | `godot` | gdscript
- **Symptom:** Adding a fullscreen XR effect such as a blur or distortion makes the headset frame much more expensive.
- **Root cause:** Godot's XR fullscreen effect method uses a quad child of XRCamera3D. It has no performance concerns for per-pixel effects such as a vignette, but reading from the screen texture is not recommended. Fullscreen effects that read the screen texture effectively disable all rendering performance optimizations in XR, because Godot then makes a full copy of the render buffer.
- **Fix:** Keep XR fullscreen effects per-pixel and do not read the screen texture. If a screen-reading effect is required, measure the GPU cost on the target headset before keeping it.
- **Self-check (runtime):** Run the XR scene with a per-pixel fullscreen effect, then with an effect that samples the screen texture, and compare GPU frame time. Pass when: The per-pixel effect does not cause the large GPU cost of the screen-texture copy.
- **Micro-insights:** Synopsis: Godot lighting and XR fullscreen effects limited by renderer or view (syn_D08_5_w47). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_godot_xr_fullscreen_effect_off_center_without_projection_matrix`: Both are Godot XR fullscreen quad effects.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-47-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/xr/xr_full_screen_effects.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### A Godot XR fullscreen effect meant to be centered in front of the player appears off-center in the headset (`ch_godot_xr_fullscreen_effect_off_center_without_projection_matrix`)
- **Platforms / Engine / Language:** vr | `godot` | gdscript
- **Symptom:** A vignette or similar fullscreen effect drawn on a quad in front of the XR camera looks centered in the render target but is off-center in the headset view.
- **Root cause:** An effect centered straight ahead in the user's view can look incorrect in XR because the headset field of view is asymmetric. To center the effect, the fullscreen quad's POSITION needs to take that asymmetry into account. The quad is subdivided, and the projection matrix offset is applied to the inner vertices so the quad still covers the whole render target.
- **Fix:** Subdivide the fullscreen quad and apply the projection matrix offset to its inner vertices in the vertex shader, as shown in Godot's XR fullscreen effects guide.
- **Self-check (runtime):** Show the fullscreen effect in a headset or XR preview, and compare its center with the center of the user's view before and after applying the projection matrix offset. Pass when: The effect is centered in the headset view after the projection matrix offset is applied.
- **Micro-insights:** Synopsis: Godot lighting and XR fullscreen effects limited by renderer or view (syn_D08_5_w47). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `fm_godot_xr_comfort_vignette_reverse_z`: Both are Godot XR vignette shader placement problems.; `pairs_with` `ch_vr_comfort_vignette_tuning`: Both concern how a VR vignette appears to the player.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-47-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/xr/xr_full_screen_effects.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

## Wave 48: Challenge Playbook & Micro-Insights

### libGDX particles or sprites from a texture atlas packed with whitespace stripping are drawn offset (`ch_libgdx_stripwhitespace_atlas_offsets_particles_and_sprites`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** Particles or sprites taken from a TextureAtlas packed with stripWhitespace look shifted or scaled differently from the same images packed without stripping.
- **Root cause:** For an atlas sprite with stripped whitespace, AtlasSprite.getWidth() and getHeight() return the original image size, not the packed region size. Several Sprite and ParticleEmitter calculations used those methods where the packed size was needed, which shifted positions.
- **Fix:** Update libGDX to a release with the fix (PR #7774), which adds Sprite.getPackedWidth() and getPackedHeight() and uses them in ParticleEmitter. On older versions, pack the atlas without whitespace stripping, or use the packed region size when positioning.
- **Self-check (runtime):** Render the same particles and centered sprites from an atlas packed with stripWhitespace on and off, and compare their positions and sizes. Pass when: The stripped and unstripped atlases render the particles and sprites in the same places at the same sizes.
- **Micro-insights:** Synopsis: libGDX atlas and tile rendering that depends on packing and tile ratio (syn_D08_2_w48). API names were checked against libGDX source at 57ff8e8 (1.14.3).
- **Linked challenges:** `pairs_with` `ch_libgdx_texturepacker_duplicate_padding_inert_when_padding_is_one`: Both are libGDX TexturePacker options that change sprite size or edges.; `pairs_with` `ch_libgdx_flipped_texture_atlas_breaks_ninepatch`: Both are libGDX atlas packing results that change how regions are drawn.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/blob/57ff8e8013177e3930955761fc7622784736274a/gdx/src/com/badlogic/gdx/graphics/g2d/Sprite.java), [2](https://github.com/libgdx/libgdx/blob/57ff8e8013177e3930955761fc7622784736274a/gdx/src/com/badlogic/gdx/graphics/g2d/ParticleEmitter.java), [3](https://github.com/libgdx/libgdx/pull/7774)
- **Attribution:** libGDX source, licensed Apache-2.0; content paraphrased

### libGDX TexturePacker duplicatePadding does nothing when padding is 1, leaving fringes on sprite edges (`ch_libgdx_texturepacker_duplicate_padding_inert_when_padding_is_one`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** Sprites from an atlas show a faint fringe or seam along their edges when scaled or filtered, even though duplicatePadding was turned on.
- **Root cause:** Padding is the whole gap between two neighboring images, and each image duplicates padding / 2 texels outward. With padding 1, padding / 2 is 0, so nothing is duplicated and the gap stays empty. Bilinear filtering then reads transparent texels just outside each region. Older versions gave no warning.
- **Fix:** Use padding of at least 2 when duplicatePadding is on. Current libGDX (1.14.3) prints a warning when duplicatePadding is true and paddingX or paddingY is less than 2, but still packs, so treat the warning as a failure in automated builds.
- **Self-check (build):** Pack with duplicatePadding on and padding 1, check the packer output for the warning, then inspect the texels just outside a region in the atlas. Pass when: The padding is at least 2, no duplicatePadding warning is printed, and edge texels are duplicated into the gap.
- **Micro-insights:** Synopsis: libGDX atlas and tile rendering that depends on packing and tile ratio (syn_D08_2_w48). API names were checked against libGDX source at 57ff8e8 (1.14.3).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/blob/57ff8e8013177e3930955761fc7622784736274a/extensions/gdx-tools/src/com/badlogic/gdx/tools/texturepacker/TexturePacker.java), [2](https://github.com/libgdx/libgdx/blob/57ff8e8013177e3930955761fc7622784736274a/CHANGES), [3](https://github.com/libgdx/libgdx/pull/7843)
- **Attribution:** libGDX source, licensed Apache-2.0; content paraphrased

### libGDX NinePatch draws the wrong part of the image when it comes from a flipped TextureAtlas (`ch_libgdx_flipped_texture_atlas_breaks_ninepatch`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** When a TextureAtlas is loaded with flip set to true, regular regions look right but NinePatches drawn from it show the wrong area of the atlas.
- **Root cause:** A flipped atlas region stores its vertical coordinates the other way. NinePatch split the region into its nine parts without accounting for the flip, so it used the region directly below the NinePatch region.
- **Fix:** Update libGDX to a release with the fix (PR #7736, December 2025), which inverts y and height when building the nine regions from a flipped atlas region. On older versions, flip the images before packing instead of using the atlas flip option.
- **Self-check (runtime):** Load the same atlas with flip false and true, draw each NinePatch, and compare the drawn borders and centers. Pass when: NinePatches from the flipped atlas show the same artwork as from the unflipped atlas, only flipped.
- **Micro-insights:** Synopsis: libGDX atlas and tile rendering that depends on packing and tile ratio (syn_D08_2_w48). API names were checked against libGDX source at 57ff8e8 (1.14.3).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/blob/57ff8e8013177e3930955761fc7622784736274a/gdx/src/com/badlogic/gdx/graphics/g2d/NinePatch.java), [2](https://github.com/libgdx/libgdx/pull/7736), [3](https://github.com/libgdx/libgdx/issues/7731)
- **Attribution:** libGDX source, licensed Apache-2.0; content paraphrased

### libGDX IsometricTiledMapRenderer skips visible tiles on layers whose tiles are not 2:1 (`ch_libgdx_isometric_tile_culling_assumes_2_to_1_tiles`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** On an isometric Tiled layer with tiles such as 256x192, tiles that should be visible are not drawn, and the missing area drifts as the camera moves away from the origin.
- **Root cause:** The renderer places tiles using both half-width and half-height, but its inverse transform for culling assumed a 2:1 tile ratio. For other ratios the culling window drifted away from the visible cells.
- **Fix:** Update libGDX to a release with the fix (PR #7911), which inverts the placement equations directly in layer-local coordinates. On older versions, use 2:1 tiles, or draw with a larger view margin and check the edges.
- **Self-check (runtime):** Render an isometric layer with non-2:1 tiles, move the camera away from the origin, and compare the drawn tiles with the tiles inside the view. Pass when: Every tile inside the view is drawn for 2:1 and non-2:1 tile sizes.
- **Micro-insights:** Synopsis: libGDX atlas and tile rendering that depends on packing and tile ratio (syn_D08_2_w48). API names were checked against libGDX source at 57ff8e8 (1.14.3).
- **Linked challenges:** `pairs_with` `ch_libgdx_isometric_tiled_map_renderer_tile_clipping`: Both are libGDX isometric tile culling cases that drop visible tiles.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/blob/57ff8e8013177e3930955761fc7622784736274a/gdx/src/com/badlogic/gdx/maps/tiled/renderers/IsometricTiledMapRenderer.java), [2](https://github.com/libgdx/libgdx/pull/7911), [3](https://github.com/libgdx/libgdx/issues/5157)
- **Attribution:** libGDX source, licensed Apache-2.0; content paraphrased

### A Bevy app quits with a texture dimension validation error when an irradiance volume image is missing for a frame (`ch_bevy_irradiance_volume_missing_image_uses_cubemap_fallback_and_quits`)
- **Platforms / Engine / Language:** pc, web | `bevy` | rust
- **Symptom:** When an irradiance volume's image is replaced, the app can exit with a wgpu validation error saying a binding expects a 3D texture but got a cube view.
- **Root cause:** The image can be available during light probe extraction but missing when the view bind group is created, for example when the old image is removed and uploading the replacement is deferred by the frame upload budget. On devices with texture binding arrays, the missing slot was filled with a cubemap fallback, while the shader expects a 3D texture.
- **Fix:** Update to a Bevy version with the fix (PR #27269), which uses the 3D fallback image for irradiance volumes. The fallback is white, so a brief flash can still appear while the replacement uploads.
- **Self-check (runtime):** Replace irradiance volume images while limiting RenderAssetBytesPerFrame so uploads are deferred, on a device that supports texture binding arrays, and watch for validation errors. Pass when: The app keeps running while an irradiance volume image is missing, with no texture dimension validation error.
- **Micro-insights:** Synopsis: Bevy lighting, fog and fallback textures that break under specific render paths (syn_D08_5_w48). API names were checked against Bevy main source at 2ff3ec1 (0.20.0-dev).
- **Linked challenges:** `pairs_with` `ch_bevy_standard_material_fails_with_uv1_but_no_uv0`: Both are Bevy rendering failures caused by missing or mismatched asset data.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_pbr/src/light_probe/irradiance_volume.rs), [2](https://github.com/bevyengine/bevy/pull/27269), [3](https://github.com/bevyengine/bevy/issues/27262)
- **Attribution:** Bevy source, licensed MIT OR Apache-2.0; content paraphrased

### Bevy TAA draws black pixels on the edges of very bright lights (`ch_bevy_taa_black_pixels_on_bright_light_edges`)
- **Platforms / Engine / Language:** pc, web | `bevy` | rust
- **Symptom:** With temporal anti-aliasing on, bright lights or emissive edges show black pixels along their borders.
- **Root cause:** TAA compresses very bright values below 1 before blending. Those values can round to exactly 1, so the divisor in the reverse tonemap became zero and the result went to infinity.
- **Fix:** Update to a Bevy version with the fix (PR #27183), which limits the divisor so the result stays finite. The result can still be brighter than ground truth.
- **Self-check (runtime):** Render a very bright light with TAA on and inspect the pixels along its edges. Pass when: No black pixels appear along the edges of very bright lights with TAA on.
- **Micro-insights:** Synopsis: Bevy lighting, fog and fallback textures that break under specific render paths (syn_D08_5_w48). API names were checked against Bevy main source at 2ff3ec1 (0.20.0-dev).
- **Linked challenges:** `pairs_with` `ch_bevy_zero_length_vertex_tangent_makes_nan_world_tangent`: Both are Bevy rendering artifacts caused by invalid math results such as division by zero or NaN.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_anti_alias/src/taa/taa.wesl), [2](https://github.com/bevyengine/bevy/pull/27183)
- **Attribution:** Bevy source, licensed MIT OR Apache-2.0; content paraphrased

### Bevy lighting breaks on meshes whose vertices have zero-length tangents (`ch_bevy_zero_length_vertex_tangent_makes_nan_world_tangent`)
- **Platforms / Engine / Language:** pc, web, mobile | `bevy` | rust
- **Symptom:** Some meshes show broken lighting or shading artifacts, caused by NaN world tangents.
- **Root cause:** The vertex shader normalizes the world tangent. Some vertices have a zero-length tangent xyz but a non-zero w, which mikktspace can generate, and normalizing a zero vector produced NaN. The shader now skips normalization when the tangent xyz is zero.
- **Fix:** Update to a Bevy version with the fix (PR #27127). On older versions, regenerate tangents for the affected mesh, or check the mesh for zero-length tangents before export.
- **Self-check (runtime):** Render the affected mesh and check for broken lighting; inspect vertex tangents for zero-length xyz values. Pass when: The mesh is lit correctly and no NaN tangents appear.
- **Micro-insights:** Synopsis: Bevy lighting, fog and fallback textures that break under specific render paths (syn_D08_5_w48). API names were checked against Bevy main source at 2ff3ec1 (0.20.0-dev).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_pbr/src/render/mesh_functions.wesl), [2](https://github.com/bevyengine/bevy/pull/27127)
- **Attribution:** Bevy source, licensed MIT OR Apache-2.0; content paraphrased

### Overlapping Bevy fog volumes draw in the wrong order, so a far FogVolume covers a nearer one (`ch_bevy_volumetric_fog_volumes_composited_in_ecs_order`)
- **Platforms / Engine / Language:** pc | `bevy` | rust
- **Symptom:** With two overlapping FogVolumes, which one appears in front depends on the order they were spawned, not on their distance from the camera.
- **Root cause:** Volumetric fog volumes were composited in ECS order instead of back to front.
- **Fix:** Update to a Bevy version with the fix (PR #27073), which sorts fog volumes by distance. On older versions, avoid overlapping fog volumes, or check the result for each spawn order.
- **Self-check (runtime):** Spawn two overlapping fog volumes of different colors, once near-first and once far-first, and compare the images. Pass when: The nearer fog volume appears in front regardless of spawn order.
- **Micro-insights:** Synopsis: Bevy lighting, fog and fallback textures that break under specific render paths (syn_D08_5_w48). API names were checked against Bevy main source at 2ff3ec1 (0.20.0-dev).
- **Linked challenges:** `pairs_with` `ch_bevy_forward_decal_depth_fade_wrong_for_premultiplied_modes`: Both are Bevy blending results that depend on draw order or alpha mode.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_pbr/src/volumetric_fog/render.rs), [2](https://github.com/bevyengine/bevy/pull/27073), [3](https://github.com/bevyengine/bevy/issues/26949)
- **Attribution:** Bevy source, licensed MIT OR Apache-2.0; content paraphrased

### Bevy forward decals with Multiply, Add or Premultiplied alpha do not fade with depth and can brighten the surface (`ch_bevy_forward_decal_depth_fade_wrong_for_premultiplied_modes`)
- **Platforms / Engine / Language:** pc, web | `bevy` | rust
- **Symptom:** A ForwardDecal using AlphaMode::Multiply, Add or Premultiplied does not fade out where it is farther from the surface than depth_fade_factor; Add decals stay visible and Multiply or Premultiplied decals brighten the surface.
- **Root cause:** The depth fade only changed the alpha channel, after the color had already been premultiplied for those alpha modes, so the RGB channels were not faded.
- **Fix:** Update to a Bevy version with the fix (PR #26874), which scales all four channels for premultiplied modes and multiplies alpha for Blend. On older versions, use Blend decals or fade them yourself.
- **Self-check (runtime):** Place decals of each alpha mode across a tilted surface so part of each decal is beyond depth_fade_factor, and check that the far part disappears. Pass when: Each decal fades out completely where it is farther from the surface than depth_fade_factor.
- **Micro-insights:** Synopsis: Bevy lighting, fog and fallback textures that break under specific render paths (syn_D08_5_w48). API names were checked against Bevy main source at 2ff3ec1 (0.20.0-dev).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_pbr/src/render/pbr.wesl), [2](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_pbr/src/decal/forward.wesl), [3](https://github.com/bevyengine/bevy/pull/26874), [4](https://github.com/bevyengine/bevy/issues/26857)
- **Attribution:** Bevy source, licensed MIT OR Apache-2.0; content paraphrased

### A Bevy StandardMaterial shader fails to compile for a mesh that has UV_1 but no UV_0 (`ch_bevy_standard_material_fails_with_uv1_but_no_uv0`)
- **Platforms / Engine / Language:** pc, web, mobile | `bevy` | rust
- **Symptom:** A mesh with ATTRIBUTE_UV_1 but no ATTRIBUTE_UV_0 fails to render with a shader error such as cannot find declaration of uv.
- **Root cause:** StandardMaterial shaders read uv (UV_0) whenever VERTEX_UVS is set, and VERTEX_UVS was also set for meshes that only have UV_1.
- **Fix:** Update to a Bevy version with the fix (PR #26863), which falls back to UV_1 when there is no UV_0. On older versions, add a UV_0 attribute to the mesh.
- **Self-check (runtime):** Render a mesh that has only UV_1 with StandardMaterial, including with a prepass, and check for shader compile errors. Pass when: The mesh renders with no shader compile error.
- **Micro-insights:** Synopsis: Mesh data and material inputs that export or compile incorrectly (syn_D08_4_w48). API names were checked against Bevy main source at 2ff3ec1 (0.20.0-dev).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_pbr/src/render/mesh.rs), [2](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_pbr/src/render/pbr_prepass.wesl), [3](https://github.com/bevyengine/bevy/pull/26863), [4](https://github.com/bevyengine/bevy/issues/26855)
- **Attribution:** Bevy source, licensed MIT OR Apache-2.0; content paraphrased

### Bevy clearcoat looks like a mirror and anisotropic materials blow out to white with a normal prepass and no MSAA (`ch_bevy_clearcoat_normal_zero_when_loading_prepass_normals`)
- **Platforms / Engine / Language:** pc, web | `bevy` | rust
- **Symptom:** With SSAO or another effect that adds a normal prepass, and MSAA off, clearcoat materials reflect the environment like a mirror and anisotropic materials turn white.
- **Root cause:** When the main pass loaded normals from the normal prepass, it skipped the clearcoat normal and anisotropy along with the main normal, so the clearcoat normal stayed zero.
- **Fix:** Update to a Bevy version with the fix (PR #26861), which skips only the main normal. On older versions, compare the material with MSAA on or without the normal prepass.
- **Self-check (runtime):** Render clearcoat and anisotropic materials with NormalPrepass and Msaa::Off, and compare with the same scene without the normal prepass. Pass when: Clearcoat and anisotropic materials look the same with and without the normal prepass.
- **Micro-insights:** Synopsis: Bevy lighting, fog and fallback textures that break under specific render paths (syn_D08_5_w48). API names were checked against Bevy main source at 2ff3ec1 (0.20.0-dev).
- **Linked challenges:** `pairs_with` `ch_bevy_visibility_range_crossfade_holes_with_depth_only_prepass`: Both are Bevy rendering bugs that appear when a prepass is enabled.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_pbr/src/render/pbr_fragment.wesl), [2](https://github.com/bevyengine/bevy/pull/26861), [3](https://github.com/bevyengine/bevy/issues/26840)
- **Attribution:** Bevy source, licensed MIT OR Apache-2.0; content paraphrased

### Bevy visibility range crossfades punch holes to the clear color with a depth-only prepass (`ch_bevy_visibility_range_crossfade_holes_with_depth_only_prepass`)
- **Platforms / Engine / Language:** pc, web | `bevy` | rust
- **Symptom:** Meshes inside a VisibilityRange crossfade margin show holes through to the clear color when rendered with a depth-only prepass, and custom materials using the default prepass shader show holes under any prepass.
- **Root cause:** Those prepass paths wrote depth without running visibility_range_dither, so fragments that the main pass discarded still blocked the geometry behind them.
- **Fix:** Update to a Bevy version with the fix (PR #26875), which applies the visibility range dither in depth-only and default prepasses.
- **Self-check (runtime):** Render crossfading meshes with a depth-only prepass, and with a custom material using the default prepass shader, and look for holes to the clear color. Pass when: Crossfading meshes show the geometry behind them instead of holes to the clear color.
- **Micro-insights:** Synopsis: Mesh data and material inputs that export or compile incorrectly (syn_D08_4_w48). API names were checked against Bevy main source at 2ff3ec1 (0.20.0-dev).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_pbr/src/render/pbr_prepass.wesl), [2](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_pbr/src/prepass/prepass.wesl), [3](https://github.com/bevyengine/bevy/pull/26875), [4](https://github.com/bevyengine/bevy/issues/26799)
- **Attribution:** Bevy source, licensed MIT OR Apache-2.0; content paraphrased

### Blender glTF export writes a height map plugged through a Bump node as a normal texture (`ch_blender_gltf_bump_height_map_exported_as_normal_texture`)
- **Platforms / Engine / Language:** pc | `blender` | python
- **Symptom:** A material that uses a grayscale height image through a Bump node looks wrong in glTF viewers, which treat the height image as a tangent-space normal map; on re-import it becomes a Normal Map node.
- **Root cause:** The normal texture lookup walked upstream to any image texture and did not check for a Normal Map node on the path. A Normal Map chained into Bump.Normal with a height image on Bump.Height could export the height image. Clearcoat normals used the same code.
- **Fix:** Update the Blender glTF exporter to a version with the fix (PR #2793), which exports a normal texture only when it is plugged through a Normal Map node and logs a warning otherwise. On older versions, bake the bump into a normal map before export.
- **Self-check (build):** Export a material with a height image through a Bump node, inspect the glTF material for normalTexture or clearcoatNormalTexture, and check the export log for the warning. Pass when: No height image is exported as a normal texture, and real normal maps plugged through a Normal Map node are still exported.
- **Micro-insights:** Synopsis: Mesh data and material inputs that export or compile incorrectly (syn_D08_4_w48). API names were checked against Blender glTF I/O add-on 5.4.25 source at 18ed65a.
- **Linked challenges:** `pairs_with` `ch_blender_gltf_collection_exporter_drops_collection_instances`: Both are Blender glTF export cases where the exported file differs from the Blender scene.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF-Blender-IO/blob/18ed65a97898dd0d45f31ffca26513cf3460c2a6/addons/io_scene_gltf2/blender/exp/material/texture_info.py), [2](https://github.com/KhronosGroup/glTF-Blender-IO/pull/2793)
- **Attribution:** Khronos glTF Blender I/O add-on source, licensed Apache-2.0; content paraphrased

### Blender glTF export fails with RecursionError when a skinned mesh has an ancestor bone-parented to its armature (`ch_blender_gltf_export_recursion_when_ancestor_bone_parented_to_skin_armature`)
- **Platforms / Engine / Language:** pc | `blender` | python
- **Symptom:** Exporting a scene where a skinned mesh has an ancestor, such as an empty, that is bone-parented to the same armature fails with RecursionError: maximum recursion depth exceeded, and no file is written.
- **Root cause:** The exporter already dropped the skin when the mesh itself was bone-parented to its skinning armature, because that makes the skin's joint an ancestor of the mesh and forms a cycle. The check only looked at the direct parent, so a bone-parented ancestor still created the cycle.
- **Fix:** Update the Blender glTF exporter to a version with the fix (PR #2712), which walks the whole ancestor chain. On older versions, avoid bone-parenting an ancestor of a skinned mesh to the same armature, or parent it to the armature object instead.
- **Self-check (build):** Export the repro setup: an armature, an empty bone-parented to a bone, and a skinned cube object-parented to the empty. Check that the export finishes, and that a normally skinned mesh still exports with its skin. Pass when: The export finishes without RecursionError, and normal skinning still exports a skin.
- **Micro-insights:** Synopsis: Blender glTF export of rigs, collections and bone visibility (syn_D08_3_w48). API names were checked against Blender glTF I/O add-on 5.4.25 source at 18ed65a.
- **Linked challenges:** `pairs_with` `ch_blender_gltf_bone_visibility_wrong_with_solo_and_hidden_bone_collections`: Both are Blender glTF export problems with rigs and bones.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF-Blender-IO/blob/18ed65a97898dd0d45f31ffca26513cf3460c2a6/addons/io_scene_gltf2/blender/exp/nodes.py), [2](https://github.com/KhronosGroup/glTF-Blender-IO/pull/2712), [3](https://github.com/KhronosGroup/glTF-Blender-IO/issues/2592)
- **Attribution:** Khronos glTF Blender I/O add-on source, licensed Apache-2.0; content paraphrased

### Blender glTF collection export leaves out objects inside collection instances (`ch_blender_gltf_collection_exporter_drops_collection_instances`)
- **Platforms / Engine / Language:** pc | `blender` | python
- **Symptom:** When exporting with the collection exporter, objects that appear through a collection instance are missing or filtered out of the exported glTF.
- **Root cause:** While tagging nodes for export, the collection filter was applied again to objects inside a collection instance, even though the instance had already been filtered, so instance contents could be marked as filtered.
- **Fix:** Update the Blender glTF exporter to a version with the fix (PR #2797), which keeps the filtered status from the upper instance and skips the collection check inside an instance. On older versions, make collection instances real before a collection export, and check the exported file.
- **Self-check (build):** Export a collection that contains a collection instance with the collection exporter, and check that the instanced objects are in the glTF. Pass when: Objects inside collection instances are present in the collection export.
- **Micro-insights:** Synopsis: Blender glTF export of rigs, collections and bone visibility (syn_D08_3_w48). API names were checked against Blender glTF I/O add-on 5.4.25 source at 18ed65a.
- **Linked challenges:** `pairs_with` `fm_blender_gltf_collection_export_drops_weights_when_armature_elsewhere`: Both are Blender glTF collection export cases that drop scene content.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF-Blender-IO/blob/18ed65a97898dd0d45f31ffca26513cf3460c2a6/addons/io_scene_gltf2/blender/exp/tree.py), [2](https://github.com/KhronosGroup/glTF-Blender-IO/pull/2797)
- **Attribution:** Khronos glTF Blender I/O add-on source, licensed Apache-2.0; content paraphrased

### Blender glTF export treats bones as visible or hidden incorrectly when a bone collection is solo (`ch_blender_gltf_bone_visibility_wrong_with_solo_and_hidden_bone_collections`)
- **Platforms / Engine / Language:** pc | `blender` | python
- **Symptom:** With bone collections, exported armatures include or drop bones that differ from what the solo and hide settings show in Blender.
- **Root cause:** The bone visibility check did not combine solo and hidden bone collection state correctly.
- **Fix:** Update the Blender glTF exporter to a version with the fix (PR #2806). When any bone collection is solo, only solo collections count as visible. On older versions, unhide and unsolo bone collections before export and check the exported bones.
- **Self-check (build):** Set one bone collection to solo, hide another, export the armature, and compare the exported bones with the bones visible in Blender. Pass when: The exported bones match the bones visible with the solo and hide settings.
- **Micro-insights:** Synopsis: Blender glTF export of rigs, collections and bone visibility (syn_D08_3_w48). API names were checked against Blender glTF I/O add-on 5.4.25 source at 18ed65a.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF-Blender-IO/blob/18ed65a97898dd0d45f31ffca26513cf3460c2a6/addons/io_scene_gltf2/blender/exp/tree.py), [2](https://github.com/KhronosGroup/glTF-Blender-IO/pull/2806)
- **Attribution:** Khronos glTF Blender I/O add-on source, licensed Apache-2.0; content paraphrased

### An OpenXR quad composition layer used for a UI panel disappears when seen from behind (`ch_openxr_quad_layer_back_face_is_not_visible`)
- **Platforms / Engine / Language:** vr | `agnostic` | none
- **Symptom:** A UI panel drawn as an OpenXR quad layer is visible from the front but invisible when the player looks at it from behind.
- **Root cause:** For XrCompositionLayerQuad, only the front face of the quad surface is visible; the back face is not visible and must not be drawn by the runtime.
- **Fix:** Orient quad layers so their front faces point toward the player, or use a different layer or geometry if the panel must be seen from both sides.
- **Self-check (runtime):** Look at the quad layer panel from the front and from behind in the headset. Pass when: The panel is visible from every side the design needs, or it is intentionally one-sided and faces the player.
- **Micro-insights:** Synopsis: OpenXR quad layers visible only from the front (syn_D08_6_w48). API names were checked against the OpenXR 1.1 specification source (OpenXR-Docs ef3d049).
- **Linked challenges:** `pairs_with` `ch_vr_unreal_openxr_stereo_layer_instanced_stereo`: Both concern OpenXR composition layers and how they are shown.; `pairs_with` `ch_openxr_should_render_false_still_needs_frame_loop`: Both are OpenXR frame and layer rules from the OpenXR specification.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/rendering.adoc)
- **Attribution:** Khronos OpenXR specification, licensed CC BY 4.0; content paraphrased

## Wave 51: Challenge Playbook & Micro-Insights

### VR avatar hands shift when switching between controllers or bare hands (`ch_openxr_virtual_hand_anchor_offset_between_controllers`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** The visual hand lines up with one controller model but appears offset or flipped on another input device.
- **Root cause:** Different controller types and tracked hands need a common reference tied to the user's physical palm to place visual hand content.
- **Fix:** Anchor visual hands to /input/grip_surface/pose on OpenXR 1.1, or to the identical /input/palm_ext/pose from XR_EXT_palm_pose on older instances. Account for the mirrored left and right +X axis when building the hand transform.
- **Self-check (runtime):** Render the virtual hand with each supported controller and with direct hand tracking, switching devices during the same session. Pass when: The visual palm stays at the user's palm in every case, and both left and right hands face the correct direction.
- **Micro-insights:** Synopsis: VR rendering depends on layer and tracking configuration (syn_D08_vr_w51). The +X axis points away from the palm on the left hand and into the palm on the right hand; -Z follows the straightened index finger. API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Linked challenges:** `pairs_with` `ch_openxr_hand_and_controller_simultaneous_tracking_paused`: The visual hand must follow the device currently assigned to each hand.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/ext/ext_palm_pose.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### VR eye aiming lags or eyes of a remote avatar freeze (`ch_openxr_social_eye_tracking_used_for_aiming`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** An aiming reticle driven by avatar eye data is imprecise, or an avatar's eyes keep looking at an old position after eye data becomes invalid.
- **Root cause:** XR_FB_eye_tracking_social is intended for avatar eye animation, and runtimes may filter its poses in ways that hurt other uses. Each XrEyeGazeFB has an isValid field.
- **Fix:** Use XR_EXT_eye_gaze_interaction for interaction and reserve XR_FB_eye_tracking_social for rendering avatar eyes. Check supportsEyeTracking before xrCreateEyeTrackerFB. Apply or replicate social eye poses only when isValid is true; otherwise animate a neutral gaze, and get user consent before sending eye data.
- **Self-check (runtime):** Drive the avatar and reticle separately with valid and invalid eye samples. Pass when: Invalid samples never overwrite the avatar's eyes with stale or invalid data, and the aiming reticle reads only from the interaction gaze action.
- **Micro-insights:** Synopsis: VR rendering depends on layer and tracking configuration (syn_D08_vr_w51). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/fb/fb_eye_tracking_social.adoc), [2](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/ext/ext_eye_gaze_interaction.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### VR overlay is transparent where it should be solid (`ch_openxr_inverted_alpha_layer_transparency`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** An overlay composed over the VR scene shows the background through solid areas, or an overlay disappears.
- **Root cause:** The compositor normally interprets alpha 1.0 as opaque. XR_COMPOSITION_LAYER_INVERTED_ALPHA_BIT_EXT reverses that meaning, and without a source alpha it changes the initial layer alpha from one to zero.
- **Fix:** Convert the overlay to standard alpha, or enable XR_EXT_composition_layer_inverted_alpha and set XR_COMPOSITION_LAYER_INVERTED_ALPHA_BIT_EXT together with XR_COMPOSITION_LAYER_BLEND_TEXTURE_SOURCE_ALPHA_BIT on that layer only if its images use inverted alpha.
- **Self-check (runtime):** Submit a test layer with opaque, half-transparent, and fully transparent regions over a contrasting background. Pass when: The three regions show full coverage, partial coverage, and the background respectively.
- **Micro-insights:** Synopsis: VR rendering depends on layer and tracking configuration (syn_D08_vr_w51). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Linked challenges:** `pairs_with` `ch_web51_webgpu_canvas_alpha_and_srgb_format`: Both concern how the renderer and compositor interpret transparency.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/ext/ext_composition_layer_inverted_alpha.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### VR fade or tint leaves overlays visible or changes transparency unexpectedly (`ch_openxr_color_fade_alpha_untouched`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** A fade applied to VR composition layers darkens colors but leaves a layer visible, or a color adjustment also makes the layer transparent.
- **Root cause:** XrCompositionLayerColorScaleBiasKHR applies colorScale and colorBias to all four channels, including alpha, and negative colorScale components are clamped to zero.
- **Fix:** To tint or darken RGB without changing opacity, set colorScale.a to 1 and colorBias.a to 0. To fade a layer out, scale alpha as well. Apply the XrCompositionLayerColorScaleBiasKHR structure to every layer that should participate in the fade.
- **Self-check (runtime):** Submit opaque and partially transparent test layers with a tint and with a fade, and compare the composed pixels. Pass when: Tinting preserves alpha, and a full fade removes every intended layer.
- **Micro-insights:** Synopsis: VR rendering depends on layer and tracking configuration (syn_D08_vr_w51). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/khr/khr_composition_layer_color_scale_bias.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### VR colors look oversaturated or washed out compared with the desktop monitor (`ch_openxr_headset_color_gamut_mismatch`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** Art approved on a monitor looks different inside a VR headset, or changing the headset color space fails to correct brightness.
- **Root cause:** XR headsets can use a different color space from development monitors. XR_FB_color_space changes only the output gamut, not gamma correction, luminance, or tone mapping.
- **Fix:** If XR_FB_color_space is available, call xrEnumerateColorSpacesFB and pass a supported space matching the authored content, such as XR_COLOR_SPACE_REC709_FB, to xrSetColorSpaceFB. Avoid XR_COLOR_SPACE_UNMANAGED_FB in production. Fix gamma problems through the swapchain texture format instead.
- **Self-check (runtime):** Show the same color reference image in the headset and on a calibrated monitor, and request an unsupported color space in a negative test. Pass when: Colors match as closely as the displays allow, and the unsupported request returns XR_ERROR_COLOR_SPACE_UNSUPPORTED_FB without crashing.
- **Micro-insights:** Synopsis: VR rendering depends on layer and tracking configuration (syn_D08_vr_w51). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/fb/fb_color_space.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### VR 360-degree panorama is invisible or rejected (`ch_openxr_equirect_panorama_invisible_or_rejected`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** A panoramic background submitted as an OpenXR layer does not appear, appears only partly, or causes a frame submission error.
- **Root cause:** An equirect layer is visible only from inside its sphere, and its swapchain and angle parameters must follow the layer's limits.
- **Fix:** Place the viewer inside the sphere, or set radius to zero or positive infinity. Use a swapchain with faceCount 1. Specify centralHorizontalAngle within 0 to 2*pi and upperVerticalAngle and lowerVerticalAngle within -pi/2 to pi/2, in radians, on XrCompositionLayerEquirect2KHR.
- **Self-check (runtime):** Submit a full panorama and a partial band from the center of the sphere, and validate the parameter ranges in both eyes. Pass when: Both eyes see the intended panorama coverage without submission errors.
- **Micro-insights:** Synopsis: VR rendering depends on layer and tracking configuration (syn_D08_vr_w51). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/khr/khr_composition_layer_equirect2.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### Roblox video does not play or shows a solid background (`ch_roblox51_video_transparency_parent_and_concurrency`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A Roblox VideoFrame stays blank, a third video will not start, or a transparent video displays with a solid background.
- **Root cause:** A VideoFrame must be parented to a ScreenGui, SurfaceGui, or BillboardGui. Roblox plays at most two videos simultaneously, and uploaded videos ignore alpha channels.
- **Fix:** Parent each VideoFrame to a ScreenGui, SurfaceGui, or BillboardGui. Schedule playback so no more than two videos play at once. For transparent animated visuals, use original artwork or sprites instead of a video with an alpha channel.
- **Self-check (runtime):** Play videos in each supported container, try to start three videos, and test the replacement for any transparent effect. Pass when: Each correctly parented video plays, the scheduler never exceeds two simultaneous videos, and transparent effects show the scene behind them.
- **Micro-insights:** Synopsis: Roblox media and material setup (syn_D08_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/ui/video-frames.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox imported metal material looks dull or incorrectly colored (`ch_roblox51_metallic_material_specular_workflow`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A model exported from another 3D application has metals that look like plastic, or nonmetal surfaces that look metallic, in Roblox.
- **Root cause:** Roblox Studio uses the metalness workflow. Assets authored with a different physically based workflow need conversion before export.
- **Fix:** Export PBR textures with a metalness workflow for Roblox. Use a grayscale metalness map, normally 0 for nonmetals and 100 percent for metals, with partial values only where intended, and assign the maps through SurfaceAppearance.
- **Self-check (runtime):** Import a test model containing a metal area and a nonmetal area and compare both under Roblox lighting. Pass when: The metal area reflects like metal and the nonmetal area retains its intended appearance.
- **Micro-insights:** Synopsis: Roblox media and material setup (syn_D08_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/art/modeling/surface-appearance.md), [2](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/art/modeling/texture-specifications.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox avatar emissive texture does not glow on some clothing (`ch_roblox51_emissive_mask_unsupported_avatar_parts`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An emissive texture glows on some parts of a Roblox avatar but not on 2D clothing or makeup.
- **Root cause:** SurfaceAppearance emissive masks support avatar character bodies and 3D accessories and layered clothing, but 2D clothing does not support emissive qualities and makeup support is documented as future work.
- **Fix:** Apply glowing details to supported character bodies, 3D accessories, or layered clothing through SurfaceAppearance.EmissiveMaskContent, EmissiveTint, and EmissiveStrength. Create a grayscale mask and check the whole body before publishing, because one emissive body part classifies the whole avatar body as an emissive item.
- **Self-check (runtime):** Apply the emissive asset to each intended avatar part and to a non-emissive control asset. Pass when: Supported parts glow only where the mask indicates, and the published item is classified as intended.
- **Micro-insights:** Synopsis: Roblox media and material setup (syn_D08_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/art/modeling/surface-appearance.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox mesh loses materials or shows one texture across differently colored parts (`ch_roblox51_multiple_materials_on_one_mesh`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A model with several materials imports into Roblox with the wrong appearance on some faces.
- **Root cause:** Roblox mesh objects can have only one material assigned.
- **Fix:** Before export, combine the materials into one texture atlas with nonoverlapping UVs, or split the model into separate mesh objects, each with one material. Verify that each resulting mesh uses one texture set.
- **Self-check (runtime):** Import the revised model and compare each distinct surface with the original. Pass when: Every surface shows its intended material, and each MeshPart uses a single material.
- **Micro-insights:** Synopsis: Roblox media and material setup (syn_D08_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/art/modeling/texture-specifications.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### WebXR incremental drawing loses the previous frame (`ch_webxr51_xr_framebuffer_previous_content_cleared`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** A browser VR drawing or accumulation effect that keeps earlier pixels by setting preserveDrawingBuffer loses everything at the next headset frame.
- **Root cause:** WebXR opaque framebuffers are cleared for each frame regardless of the WebGL context's preserveDrawingBuffer attribute.
- **Fix:** Store persistent drawing or simulation results in a separate WebGL texture and framebuffer, then draw that stored content into the XRWebGLLayer every frame.
- **Self-check (runtime):** Draw one mark, render several XR frames without adding marks, and inspect both eyes. Pass when: The stored mark remains visible in both eyes on every later frame.
- **Micro-insights:** Synopsis: VR rendering depends on layer and tracking configuration (syn_D08_vr_w51). API names were checked against the specification sources named in this node.
- **Linked challenges:** `pairs_with` `ch_openxr_color_fade_alpha_untouched`: Both concern how XR layer contents are composed from frame to frame.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-51-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/immersive-web/webxr/blob/0662ded8f98c60b8fb518e9650d9220ad2a3bfaf/index.bs)
- **Attribution:** immersive-web/webxr specification, licensed under the W3C Software and Document License; content paraphrased

### WebGL 2 floating-point texture renders black when smoothed (`ch_web51_float_texture_linear_filter_incomplete`)
- **Platforms / Engine / Language:** web | `webgl2` | js_ts, glsl_hlsl_wgsl
- **Symptom:** A 32-bit floating-point texture works with nearest filtering in WebGL 2 but becomes black or unusable after switching to linear filtering.
- **Root cause:** WebGL 2 includes floating-point textures, but linear filtering of 32-bit float textures still depends on the OES_texture_float_linear extension.
- **Fix:** Request gl.getExtension("OES_texture_float_linear"). If it is available, use linear filtering; otherwise use NEAREST filtering and perform manual interpolation in the shader, or test a half-float format with its own fallback.
- **Self-check (runtime):** Create a 32-bit float texture, sample between two texels with linear filtering requested, and repeat with the extension unavailable. Pass when: Both cases display the expected values, with smooth interpolation either from the hardware or from the fallback shader.
- **Micro-insights:** Synopsis: Browser graphics capabilities and texture lifetimes (syn_D08_web_w51). API names were checked against Khronos WebGL extension registry (2b9666b).
- **Linked challenges:** `pairs_with` `ch_web51_float_render_target_blending_invalid`: Floating-point sampling, rendering, and blending are separate WebGL capabilities.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/WebGL/blob/2b9666b8a8d14939e0f3133b6b1e74f0e41b8d4b/extensions/OES_texture_float_linear/extension.xml), [2](https://github.com/KhronosGroup/WebGL/blob/2b9666b8a8d14939e0f3133b6b1e74f0e41b8d4b/specs/latest/2.0/index.html)
- **Attribution:** Khronos WebGL specification registry; content paraphrased Khronos WebGL specification; content paraphrased

### WebGL blended particles fail on a 32-bit float render target (`ch_web51_float_render_target_blending_invalid`)
- **Platforms / Engine / Language:** web | `webgl2` | js_ts, glsl_hlsl_wgsl
- **Symptom:** Opaque objects render into a floating-point HDR target, but enabling blending for transparent particles causes an INVALID_OPERATION error.
- **Root cause:** Rendering to a 32-bit float draw buffer and blending into it are separate capabilities. Blending requires EXT_float_blend.
- **Fix:** Enable EXT_color_buffer_float or WEBGL_color_buffer_float, then explicitly request EXT_float_blend before drawing blended objects to a 32-bit float target. If blending is unsupported, render those objects to an 8-bit target or render them without blending.
- **Self-check (runtime):** Draw blended transparent geometry into the float render target with and without EXT_float_blend, checking gl.getError. Pass when: The supported path blends correctly, and the fallback path draws without INVALID_OPERATION.
- **Micro-insights:** Synopsis: Browser graphics capabilities and texture lifetimes (syn_D08_web_w51). On supported systems the extension may be enabled implicitly by enabling certain float extensions, but an explicit check determines whether blending is actually supported. API names were checked against Khronos WebGL extension registry (2b9666b).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/WebGL/blob/2b9666b8a8d14939e0f3133b6b1e74f0e41b8d4b/extensions/EXT_float_blend/extension.xml), [2](https://github.com/KhronosGroup/WebGL/blob/2b9666b8a8d14939e0f3133b6b1e74f0e41b8d4b/extensions/EXT_color_buffer_float/extension.xml)
- **Attribution:** Khronos WebGL specification registry; content paraphrased

### WebGPU canvas is opaque or fails to configure with an sRGB format (`ch_web51_webgpu_canvas_alpha_and_srgb_format`)
- **Platforms / Engine / Language:** web | `web` | js_ts
- **Symptom:** A WebGPU game canvas that should show the page behind it is opaque, or configuring the canvas with an sRGB format fails.
- **Root cause:** GPUCanvasConfiguration.alphaMode defaults to opaque. Canvas configuration requires a non-sRGB format; the sRGB equivalent is selected through viewFormats and a texture view.
- **Fix:** Configure the canvas with navigator.gpu.getPreferredCanvasFormat(). For transparency, set alphaMode to "premultiplied" and output premultiplied colors. For sRGB rendering, add the corresponding sRGB format to viewFormats and create the view with that format.
- **Self-check (runtime):** Place the canvas over a colored page, render a transparent region and a known color, and check for WebGPU validation errors. Pass when: The page shows through the transparent region, colors are correct, and configuration produces no validation error.
- **Micro-insights:** Synopsis: Browser graphics capabilities and texture lifetimes (syn_D08_web_w51). API names were checked against the specification sources named in this node.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/gpuweb/gpuweb/blob/375fd01398683db48c8b2fadab482d0abce0a9d9/spec/index.bs)
- **Attribution:** gpuweb/gpuweb specification, licensed under the W3C Software and Document License; content paraphrased

### WebGPU canvas stays blank after destroying its current texture (`ch_web51_webgpu_destroyed_canvas_texture_reused`)
- **Platforms / Engine / Language:** web | `web` | js_ts
- **Symptom:** A WebGPU game destroys the texture returned by getCurrentTexture and then tries to render into the canvas again in the same frame, but nothing new appears.
- **Root cause:** Destroying the current canvas texture ends write access early. During the same frame, GPUCanvasContext.getCurrentTexture continues to return that same destroyed texture.
- **Fix:** Do not destroy the current canvas texture before finishing the frame. Obtain the current texture when rendering each frame, and if the canvas is resized or reconfigured, obtain a new current texture afterward.
- **Self-check (runtime):** Render several frames, resize the canvas between frames, and render again. Pass when: Every frame presents the latest rendering without using a destroyed or expired texture.
- **Micro-insights:** Synopsis: Browser graphics capabilities and texture lifetimes (syn_D08_web_w51). API names were checked against the specification sources named in this node.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/gpuweb/gpuweb/blob/375fd01398683db48c8b2fadab482d0abce0a9d9/spec/index.bs)
- **Attribution:** gpuweb/gpuweb specification, licensed under the W3C Software and Document License; content paraphrased

## Wave 52: Challenge Playbook & Micro-Insights

### MonoGame imports some FBX models rotated onto their side (`ch_monogame52_fbx_models_import_sideways`)
- **Platforms / Engine / Language:** pc | `monogame` | csharp
- **Symptom:** After updating the MonoGame content builder past 3.8.2, some FBX models appear rotated, for example by 180 degrees on the X axis, although the files and rendering code did not change.
- **Root cause:** The FBX importer did not enable Assimp's setting to preserve FBX pivot points, and an earlier change ignored the FBX up direction. Some models, but not all, were then imported with the wrong orientation.
- **Fix:** Use MonoGame 3.8.6.1 or later, which contains pull request #9452 (merged 2026-09-21). It exposes IgnoreFbxUpDirection and PreservePivots on FbxImporter and OpenAssetImporter, and both default to true. Rebuild the content, and if a specific model still imports rotated, adjust those importer properties or the processor rotation for that asset.
- **Self-check (build):** Build every model asset, render each one from a fixed camera, and compare its orientation with a reference image from the last known-good build. Pass when: Every model has the same orientation as the reference images.
- **Micro-insights:** Synopsis: MonoGame asset and draw setup can change orientation, text or render targets (syn_D08_monogame_w52). Converting the FBX files to OBJ was reported not to help: the OBJ loaded empty through the FBX importer and at a different scale. API names were checked against MonoGame develop source 7ab2d32 (latest stable release 3.8.6.1, latest preview 3.8.7-preview.1).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/MonoGame/MonoGame/issues/8770), [2](https://github.com/MonoGame/MonoGame/blob/7ab2d32f8fa14d929f6a8395ca2bb05e6067b02e/MonoGame.Framework.Content.Pipeline/FbxImporter.cs)
- **Attribution:** MonoGame source (Microsoft Public License, Ms-PL) and MonoGame issue reports; content paraphrased

### MonoGame WindowsDX fails to create a multisampled RenderTargetCube with a depth buffer (`ch_monogame52_windowsdx_rendertargetcube_msaa_depth_fails`)
- **Platforms / Engine / Language:** pc | `monogame` | csharp
- **Symptom:** Creating a RenderTargetCube on WindowsDX with multisampling enabled and a depth format other than DepthFormat.None throws a SharpDX exception with E_INVALIDARG.
- **Root cause:** The depth stencil view for the multisampled cube render target was created with a description that Direct3D 11 rejected.
- **Fix:** Use MonoGame 3.8.6.1 or later, which contains the fix from pull request #9490 (merged 2026-08-10). If the game must stay on an older version, create the cube render target without multisampling or without a depth buffer, and test that the fallback renders correctly.
- **Self-check (runtime):** Create a RenderTargetCube with each supported multisample count and each depth format on WindowsDX, render one face, and read it back. Pass when: Every combination constructs without an exception and renders the expected image.
- **Micro-insights:** Synopsis: MonoGame asset and draw setup can change orientation, text or render targets (syn_D08_monogame_w52). API names were checked against MonoGame develop source 7ab2d32 (latest stable release 3.8.6.1, latest preview 3.8.7-preview.1).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/MonoGame/MonoGame/issues/9489)
- **Attribution:** MonoGame source (Microsoft Public License, Ms-PL) and MonoGame issue reports; content paraphrased

### MonoGame SpriteFont text loses its spaces when kerning is disabled (`ch_monogame52_spritefont_space_missing_without_kerning`)
- **Platforms / Engine / Language:** pc | `monogame` | csharp
- **Symptom:** Text drawn with a SpriteFont built with UseKerning set to false shows words run together, because space characters have no advance.
- **Root cause:** When kerning was disabled, the content builder did not record the advance width of the space character, which has no glyph image.
- **Fix:** Rebuild the fonts with MonoGame 3.8.6.1 or later, which contains the fix from pull request #9492 (merged 2026-08-13). If the fonts cannot be rebuilt, measure the space width from the font and add it manually when drawing, and test the result.
- **Self-check (build):** Build a SpriteFont with UseKerning false, measure 'A A' and 'AA' with SpriteFont.MeasureString, and compare the difference with the expected space width. Pass when: The string with a space is wider than the string without it by the font's space width.
- **Micro-insights:** Synopsis: MonoGame asset and draw setup can change orientation, text or render targets (syn_D08_monogame_w52). API names were checked against MonoGame develop source 7ab2d32 (latest stable release 3.8.6.1, latest preview 3.8.7-preview.1).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/MonoGame/MonoGame/issues/4027)
- **Attribution:** MonoGame source (Microsoft Public License, Ms-PL) and MonoGame issue reports; content paraphrased

### MonoGame DesktopVK draws garbled geometry with GPU instancing (`ch_monogame52_desktopvk_instancing_garbled`)
- **Platforms / Engine / Language:** pc | `monogame` | csharp
- **Symptom:** On DesktopVK on macOS or Linux, instanced draws produce a garbled image, while the same scene drawn without instancing looks correct.
- **Root cause:** The Vulkan backend set up instanced vertex input incorrectly, so per-instance data was not read as intended.
- **Fix:** Use MonoGame 3.8.6.1 or later, which contains the fix from pull request #9344 (merged 2026-05-27). Compare an instanced draw with the same objects drawn one by one.
- **Self-check (runtime):** Render a set of objects once with instancing and once with individual draws on DesktopVK, and compare the two images. Pass when: The instanced image matches the non-instanced image within the comparison tolerance.
- **Micro-insights:** Synopsis: MonoGame asset and draw setup can change orientation, text or render targets (syn_D08_monogame_w52). API names were checked against MonoGame develop source 7ab2d32 (latest stable release 3.8.6.1, latest preview 3.8.7-preview.1).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/MonoGame/MonoGame/issues/9299)
- **Attribution:** MonoGame source (Microsoft Public License, Ms-PL) and MonoGame issue reports; content paraphrased

### MonoGame Vulkan logs an unhandled image layout transition warning (`ch_monogame52_vulkan_missing_layout_transition_warning`)
- **Platforms / Engine / Language:** pc | `monogame` | csharp
- **Symptom:** Running a game on the native Vulkan backend logs 'Potentially unhandled layout transition from 0 to 5'.
- **Root cause:** The Vulkan backend had no mapping for the transition from VK_IMAGE_LAYOUT_UNDEFINED to VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL, so it logged a warning for that transition.
- **Fix:** Use MonoGame 3.8.6.1 or later, which contains the missing layout transition added by pull request #9342 (merged 2026-05-26). Then run the game on DesktopVK and confirm the warning is gone.
- **Self-check (runtime):** Run the game on the native Vulkan backend and capture the log from startup through several scene changes. Pass when: The log contains no 'Potentially unhandled layout transition' warning.
- **Micro-insights:** Synopsis: MonoGame asset and draw setup can change orientation, text or render targets (syn_D08_monogame_w52). API names were checked against MonoGame develop source 7ab2d32 (latest stable release 3.8.6.1, latest preview 3.8.7-preview.1).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/MonoGame/MonoGame/issues/9341)
- **Attribution:** MonoGame source (Microsoft Public License, Ms-PL) and MonoGame issue reports; content paraphrased

### Blender glTF export leaves out textures when the resolved image path still has relative segments (`ch_blender52_image_path_with_relative_segments_skips_texture`)
- **Platforms / Engine / Language:** pc | `blender` | python
- **Symptom:** Some textures are missing from the exported glTF even though the image files exist.
- **Root cause:** bpy.path.abspath can return an absolute path that still contains relative segments, especially for long paths. The exporter then checked that path with os.path.exists, which returned false, and skipped the image.
- **Fix:** Use a Blender glTF exporter that contains pull request #2710 (merged 2026-09-10), which normalizes the image path before the existence check. If textures are still missing, check the export log and confirm each image file is present on disk.
- **Self-check (build):** Export a scene whose image paths are long or contain relative segments, and list the images embedded or referenced by the exported file. Pass when: Every image used by the scene is present in the exported glTF or GLB.
- **Micro-insights:** Synopsis: Blender glTF export depends on attributes, paths and option combinations (syn_D08_blender_w52). API names were checked against Blender glTF I/O source 18ed65a (add-on version 5.4.25).
- **Linked challenges:** `pairs_with` `ch_blender52_deleted_image_file_fails_export`: Both fail when the exporter cannot use an image file it expected to find.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF-Blender-IO/issues/2492)
- **Attribution:** Khronos glTF Blender I/O source, licensed Apache-2.0; content paraphrased

### Blender glTF export mangles geometry that has a custom float attribute (`ch_blender52_float_attribute_mangles_loose_geometry`)
- **Platforms / Engine / Language:** pc | `blender` | python
- **Symptom:** A mesh looks correct in Blender, but exporting it to glTF with a custom float attribute, with attributes and loose geometry included, produces mangled geometry. Storing the same data in a vector attribute exports correctly.
- **Root cause:** When loose edges were exported, the index mapping was not kept in sync with the deduplication of loose edge points, so attribute data was matched to the wrong points.
- **Fix:** Use a Blender glTF exporter that contains pull request #2724 (merged 2026-09-10), which keeps the index mapping in sync with that deduplication. Until then, storing the value in a vector attribute was reported to export correctly; test that workaround on the affected mesh.
- **Self-check (build):** Export the mesh with the custom float attribute and loose geometry included, reimport the result, and compare vertex positions with the Blender mesh. Pass when: The reimported geometry matches the Blender mesh.
- **Micro-insights:** Synopsis: Blender glTF export depends on attributes, paths and option combinations (syn_D08_blender_w52). API names were checked against Blender glTF I/O source 18ed65a (add-on version 5.4.25).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF-Blender-IO/issues/2579)
- **Attribution:** Khronos glTF Blender I/O source, licensed Apache-2.0; content paraphrased

### Exported Blender point clouds are rotated 90 degrees and lose their color (`ch_blender52_point_cloud_rotated_and_missing_color`)
- **Platforms / Engine / Language:** pc | `blender` | python
- **Symptom:** A point cloud exported to GLB appears rotated by 90 degrees on the X axis and has no color attribute when viewed in three.js.
- **Root cause:** Point cloud positions were not converted from Blender's Z-up axes to glTF's Y-up axes, and the point color attribute was not exported.
- **Fix:** Use a Blender glTF exporter that contains the point cloud fixes merged in September 2026, including 'Fix point Yup conversion for point clouds' (2026-09-01) and pull request #2752. The current exporter converts point positions with the same Z-up to Y-up conversion used for other primitives and exports the color attribute. The reporter's earlier workaround was to convert the point cloud to a mesh before exporting.
- **Self-check (build):** Export a point cloud with a recognizable shape and a color attribute, load it in a glTF viewer, and compare its orientation and colors with Blender. Pass when: The point cloud has the same orientation and colors as in Blender.
- **Micro-insights:** Synopsis: Blender glTF export depends on attributes, paths and option combinations (syn_D08_blender_w52). API names were checked against Blender glTF I/O source 18ed65a (add-on version 5.4.25).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF-Blender-IO/issues/2744)
- **Attribution:** Khronos glTF Blender I/O source, licensed Apache-2.0; content paraphrased

### Blender GLB export fails with Prepare Unused Textures when a UV node is linked in several materials (`ch_blender52_prepare_unused_textures_uv_node_multiple_materials`)
- **Platforms / Engine / Language:** pc | `blender` | python
- **Symptom:** GLB export errors out when Prepare Unused Textures is used and an object with several materials has unused-texture nodes with UV Map nodes linked. It works when the object has one material or the UV nodes are not linked in multiple materials.
- **Root cause:** Preparing additional textures did not handle a UV node linked in more than one material.
- **Fix:** Use a Blender glTF exporter that contains the fix for issue #2660 (commit 400658f2, merged through pull request #2677). The related export options are labeled Unused Images and Prepare Unused Textures.
- **Self-check (build):** Export a multi-material object that links the same UV Map node setup in several materials, with Prepare Unused Textures enabled. Pass when: The export finishes without an error, and the unused textures are present in the GLB.
- **Micro-insights:** Synopsis: Blender glTF export depends on attributes, paths and option combinations (syn_D08_blender_w52). API names were checked against Blender glTF I/O source 18ed65a (add-on version 5.4.25).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF-Blender-IO/issues/2660)
- **Attribution:** Khronos glTF Blender I/O source, licensed Apache-2.0; content paraphrased

### Blender glTF export fails when adding leaf bones to a rig with disconnected non-deformation bones (`ch_blender52_leaf_bones_fail_on_disconnected_non_deform_bones`)
- **Platforms / Engine / Language:** pc | `blender` | python
- **Symptom:** glTF export raises AttributeError about matrix_world_tail when the armature has disconnected bones that do not deform, such as IK drivers, and both Add Leaf Bones and Export Deformation Bones Only are checked.
- **Root cause:** Leaf bone generation did not handle disconnected non-deformation bones.
- **Fix:** Use a Blender glTF exporter that contains pull request #2629 (merged 2026-01-14), which fixes leaf bone generation. If updating is not possible, uncheck Add Leaf Bones or Export Deformation Bones Only and check that the exported rig is still usable.
- **Self-check (build):** Export an armature that has a disconnected bone with Deform unchecked, with Add Leaf Bones and Export Deformation Bones Only both checked. Pass when: The export finishes without an AttributeError, and the deformation bones are present in the file.
- **Micro-insights:** Synopsis: Blender glTF export depends on attributes, paths and option combinations (syn_D08_blender_w52). API names were checked against Blender glTF I/O source 18ed65a (add-on version 5.4.25).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF-Blender-IO/issues/2618)
- **Attribution:** Khronos glTF Blender I/O source, licensed Apache-2.0; content paraphrased

### Blender glTF export fails when a light uses a Kelvin color and Lighting Mode is Unitless (`ch_blender52_kelvin_light_color_unitless_lighting_fails`)
- **Platforms / Engine / Language:** pc | `blender` | python
- **Symptom:** Exporting a scene that has a light with a Kelvin temperature, with Lighting Mode set to Unitless, fails with a Python error.
- **Root cause:** The unitless lighting export did not convert light colors expressed as a temperature.
- **Fix:** Use a Blender glTF exporter that contains pull request #2609 (merged 2025-11-20), which fixes the lamp temperature conversion. The Lighting Mode choice Unitless is the COMPAT value.
- **Self-check (build):** Export a scene with a light whose color is set by temperature, once with Lighting Mode Unitless and once with the other lighting mode. Pass when: Both exports finish without an error, and the light is present in the file.
- **Micro-insights:** Synopsis: Blender glTF export depends on attributes, paths and option combinations (syn_D08_blender_w52). API names were checked against Blender glTF I/O source 18ed65a (add-on version 5.4.25).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF-Blender-IO/issues/2607)
- **Attribution:** Khronos glTF Blender I/O source, licensed Apache-2.0; content paraphrased

### Blender glTF WebP conversion fails or crashes for very large textures (`ch_blender52_webp_conversion_large_texture_crash`)
- **Platforms / Engine / Language:** pc | `blender` | python
- **Symptom:** Exporting with WebP conversion fails when textures are very large, or when textures do not all use the same image format.
- **Root cause:** WebP allows a maximum width and height of 16383 pixels, so larger textures cannot be converted. A later exporter change avoids crashing when a large WebP conversion fails.
- **Fix:** Keep textures at or below 16383 pixels on each side if they must be converted to WebP. Use an exporter that contains pull request #2545 (merged 2025-06-17), which avoids a crash for big WebP images. If conversion still fails, export those textures in another format and check the result in the target viewer.
- **Self-check (build):** Export a scene that includes a texture larger than 16383 pixels with WebP conversion enabled, and check that the export finishes and reports the problem instead of crashing. Pass when: The export does not crash, and textures within the WebP size limit are converted.
- **Micro-insights:** Synopsis: Blender glTF export depends on attributes, paths and option combinations (syn_D08_blender_w52). API names were checked against Blender glTF I/O source 18ed65a (add-on version 5.4.25).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF-Blender-IO/issues/2077)
- **Attribution:** Khronos glTF Blender I/O source, licensed Apache-2.0; content paraphrased

### An invalid color in GDevelop BBText crashes the scene (`ch_gdevelop52_invalid_bbtext_color_crashes_scene`)
- **Platforms / Engine / Language:** pc, web | `gdevelop` | visual_scripting
- **Symptom:** A scene crashes when BBText uses an invalid color value in its BBCode.
- **Root cause:** Invalid BBCode color values were not handled and caused a crash.
- **Fix:** Use GDevelop 5.6.262 or later, which contains pull request #8386. The maintainer said the scene would no longer crash. Still correct invalid color values so the text looks as intended.
- **Self-check (runtime):** Put an invalid color value in BBText, start the scene, and watch for a crash. Pass when: The scene keeps running.
- **Micro-insights:** Synopsis: Invalid BBText colors should not crash a GDevelop scene (syn_D08_gdevelop_w52). API names were checked against GDevelop source 7cbb3b0 (release 5.7.290).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/4ian/GDevelop/issues/8385)
- **Attribution:** GDevelop source, licensed MIT; content paraphrased

### An OpenXR visibility mask is drawn in the wrong place (`ch_openxr52_visibility_mask_vertices_need_projection`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** A VR app uses the visibility mask to skip hidden pixels, but the mask does not line up with the hidden corners of the view.
- **Root cause:** xrGetVisibilityMaskKHR returns vertices on the z = -1 plane of the view, one meter in front of the view, not in clip space or normalized screen coordinates. The mask can change, and the runtime sends XrEventDataVisibilityMaskChangedKHR.
- **Fix:** Enable XR_KHR_visibility_mask, query the required vertex and index counts first, then transform the vertices by the projection matrix of the matching projection view. Refresh the mask when the visibility mask changed event arrives. Hidden triangle mesh, visible triangle mesh and line loop are separate mask types.
- **Self-check (runtime):** Render the mask for each eye with the eye's projection matrix, and compare the covered area with a debug view of the hidden corners. Pass when: The mask covers the areas the runtime marks hidden, and it updates after a mask change event.
- **Micro-insights:** Synopsis: OpenXR masks and depth maps must use the runtime's coordinate and depth ranges (syn_D08_vr_w52). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/khr/khr_visibility_mask.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### OpenXR environment depth is interpreted with the wrong near and far planes (`ch_openxr52_environment_depth_near_far_and_hand_removal`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** Passthrough occlusion or environment depth looks inverted or scaled wrong, or the player's hands occlude content incorrectly.
- **Root cause:** XR_META_environment_depth gives nearZ and farZ in meters. When farZ is less than nearZ, an infinite projection is used. Hand removal is optional and is supported only when supportsHandRemoval is true.
- **Fix:** Read nearZ and farZ from the acquired environment depth image and use those values when converting depth. Check supportsEnvironmentDepth before creating a provider, and check supportsHandRemoval before calling xrSetEnvironmentDepthHandRemovalMETA.
- **Self-check (runtime):** Acquire environment depth, convert a known surface using the returned nearZ and farZ, and compare it with the rendered scene depth. Toggle hand removal only on a runtime that supports it. Pass when: Environment depth lines up with scene depth, and unsupported hand removal is not requested.
- **Micro-insights:** Synopsis: OpenXR masks and depth maps must use the runtime's coordinate and depth ranges (syn_D08_vr_w52). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Linked challenges:** `pairs_with` `ch_openxr52_content_outside_recommended_depth_range`: Both depend on depth distances reported by the OpenXR runtime.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/meta/meta_environment_depth.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### OpenXR content is placed closer or farther than the recommended depth range (`ch_openxr52_content_outside_recommended_depth_range`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** VR content causes discomfort or visual artifacts when it is very close to the viewer or extremely far away.
- **Root cause:** XR_EXT_view_configuration_depth_range reports recommended and absolute near and far distances in meters for each view. Content outside the recommended range can cause artifacts, discomfort or fatigue.
- **Fix:** Chain XrViewConfigurationDepthRangeEXT when calling xrEnumerateViewConfigurationViews, and keep rendered content between recommendedNearZ and recommendedFarZ when possible, and inside minNearZ and maxFarZ.
- **Self-check (runtime):** Read the depth range for each view, place test objects inside and outside the recommended range, and check comfort and clipping on the headset. Pass when: Gameplay content stays within the recommended depth range, or outside content is intentional and tested.
- **Micro-insights:** Synopsis: OpenXR masks and depth maps must use the runtime's coordinate and depth ranges (syn_D08_vr_w52). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/ext/ext_view_configuration_depth_range.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### A WebGL multi-draw shader fails because it enables the wrong extension name (`ch_webgl252_multi_draw_shader_directive_name`)
- **Platforms / Engine / Language:** web | `webgl2` | js_ts, glsl_hlsl_wgsl
- **Symptom:** A WebGL app enables WEBGL_multi_draw, but a shader that uses gl_DrawID fails to compile.
- **Root cause:** The JavaScript extension is named WEBGL_multi_draw, but the shader must enable it with #extension GL_ANGLE_multi_draw. The preprocessor defines GL_ANGLE_multi_draw to 1 when it is supported.
- **Fix:** Call getExtension("WEBGL_multi_draw") and use multiDrawArraysWEBGL, multiDrawElementsWEBGL, multiDrawArraysInstancedWEBGL or multiDrawElementsInstancedWEBGL. In the shader, write #extension GL_ANGLE_multi_draw : require before using gl_DrawID. Keep a fallback that issues separate draws when the extension is missing.
- **Self-check (runtime):** Compile a shader that uses gl_DrawID with the GL_ANGLE_multi_draw directive, and draw several ranges with one multi-draw call. Repeat without the extension. Pass when: The shader compiles, the multi-draw result matches separate draws, and the fallback works when the extension is unavailable.
- **Micro-insights:** Synopsis: WebGL extensions add draw and texture rules beyond the extension name (syn_D08_webgl2_w52). API names were checked against Khronos WebGL extension registry (2b9666b).
- **Linked challenges:** `pairs_with` `ch_webgl252_base_vertex_base_instance_shader_builtins_absent`: Both WebGL extensions add draw entry points whose shader-side names or built-ins differ from the extension name.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/WebGL/blob/2b9666b8a8d14939e0f3133b6b1e74f0e41b8d4b/extensions/WEBGL_multi_draw/extension.xml)
- **Attribution:** Khronos WebGL specification registry; content paraphrased

### WebGL draws fail after setting different constant blend factors on different draw buffers (`ch_webgl252_indexed_draw_buffer_blend_conflict`)
- **Platforms / Engine / Language:** web | `webgl2` | js_ts, glsl_hlsl_wgsl
- **Symptom:** A WebGL 2 app sets per-buffer blend state, then a draw call generates INVALID_OPERATION.
- **Root cause:** OES_draw_buffers_indexed allows blend state per color output, but the core WebGL blend-factor limit still applies. If one active draw buffer uses CONSTANT_COLOR or ONE_MINUS_CONSTANT_COLOR and another uses CONSTANT_ALPHA or ONE_MINUS_CONSTANT_ALPHA, any draw call generates INVALID_OPERATION. The extension does not expose isEnablediOES.
- **Fix:** Enable OES_draw_buffers_indexed and set blend equations, blend functions and color masks per buffer with blendEquationiOES, blendFunciOES, blendFuncSeparateiOES and colorMaskiOES. Do not mix constant-color factors on one active buffer with constant-alpha factors on another.
- **Self-check (runtime):** Draw to multiple color attachments with per-buffer blend settings, including the conflicting constant factors, and call getError after each draw. Pass when: Valid per-buffer settings draw without INVALID_OPERATION, and the conflicting combination is detected before shipping.
- **Micro-insights:** Synopsis: WebGL extensions add draw and texture rules beyond the extension name (syn_D08_webgl2_w52). API names were checked against Khronos WebGL extension registry (2b9666b).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/WebGL/blob/2b9666b8a8d14939e0f3133b6b1e74f0e41b8d4b/extensions/OES_draw_buffers_indexed/extension.xml)
- **Attribution:** Khronos WebGL specification registry; content paraphrased

### A WebGL 2 16-bit normalized texture is uploaded with the wrong array type (`ch_webgl252_norm16_texture_upload_type`)
- **Platforms / Engine / Language:** web | `webgl2` | js_ts, glsl_hlsl_wgsl
- **Symptom:** Uploading a 16-bit normalized texture fails or produces wrong values.
- **Root cause:** EXT_texture_norm16 adds 16-bit signed and unsigned normalized formats for WebGL 2. texImage and texSubImage calls that take an ArrayBufferView accept Uint16Array with UNSIGNED_SHORT and Int16Array with SHORT.
- **Fix:** Enable EXT_texture_norm16, choose R16_EXT, RG16_EXT, RGB16_EXT or RGBA16_EXT, or the SNORM variants, and upload with the matching typed array and pixel type. Check support before using the formats, because they are not part of core WebGL 2.
- **Self-check (runtime):** Upload a known 16-bit pattern as UNSIGNED_SHORT from a Uint16Array and as SHORT from an Int16Array, render or read it back, and compare with the expected normalized values. Pass when: The uploaded values match the expected normalized values, and unsupported browsers use a fallback format.
- **Micro-insights:** Synopsis: WebGL extensions add draw and texture rules beyond the extension name (syn_D08_webgl2_w52). API names were checked against Khronos WebGL extension registry (2b9666b).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/WebGL/blob/2b9666b8a8d14939e0f3133b6b1e74f0e41b8d4b/extensions/EXT_texture_norm16/extension.xml)
- **Attribution:** Khronos WebGL specification registry; content paraphrased

### WebGL polygon offset pushes coplanar surfaces too far (`ch_webgl252_polygon_offset_clamp_limits_depth_offset`)
- **Platforms / Engine / Language:** web | `webgl2` | js_ts, glsl_hlsl_wgsl
- **Symptom:** A decal or shadow offset removes z-fighting in some views but pulls the surface away or causes new artifacts in others.
- **Root cause:** A large polygon offset can move fragments farther than needed. EXT_polygon_offset_clamp adds polygonOffsetClampEXT, which clamps the calculated offset to a minimum or maximum value.
- **Fix:** If EXT_polygon_offset_clamp is available, call polygonOffsetClampEXT(factor, units, clamp) and choose a clamp that limits the offset. If it is not available, tune polygonOffset and test the camera angles that show artifacts.
- **Self-check (runtime):** Render coplanar decals from near and grazing camera angles with and without the clamp, and compare artifacts. Pass when: Z-fighting is reduced without the offset becoming excessive at grazing angles.
- **Micro-insights:** Synopsis: WebGL extensions add draw and texture rules beyond the extension name (syn_D08_webgl2_w52). API names were checked against Khronos WebGL extension registry (2b9666b).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/WebGL/blob/2b9666b8a8d14939e0f3133b6b1e74f0e41b8d4b/extensions/EXT_polygon_offset_clamp/extension.xml)
- **Attribution:** Khronos WebGL specification registry; content paraphrased

### Rendering to an RGB9_E5 WebGL buffer fails when color mask channels differ (`ch_webgl252_shared_exponent_color_mask_must_match`)
- **Platforms / Engine / Language:** web | `webgl2` | js_ts, glsl_hlsl_wgsl
- **Symptom:** Clearing or drawing to a shared-exponent color buffer generates INVALID_OPERATION.
- **Root cause:** WEBGL_render_shared_exponent makes RGB9_E5 color-renderable, but clearing or drawing to it generates INVALID_OPERATION if the color write mask has different values for the red, green, blue and alpha channels.
- **Fix:** Enable WEBGL_render_shared_exponent before rendering to RGB9_E5, and set the color mask so all channels are enabled or all are disabled.
- **Self-check (runtime):** Attach an RGB9_E5 texture, clear and draw with matching color masks, then repeat with one channel masked differently and check getError. Pass when: Matching masks render without INVALID_OPERATION, and mismatched masks are avoided.
- **Micro-insights:** Synopsis: WebGL extensions add draw and texture rules beyond the extension name (syn_D08_webgl2_w52). API names were checked against Khronos WebGL extension registry (2b9666b).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/WebGL/blob/2b9666b8a8d14939e0f3133b6b1e74f0e41b8d4b/extensions/WEBGL_render_shared_exponent/extension.xml)
- **Attribution:** Khronos WebGL specification registry; content paraphrased

### A WebGL base-vertex draw is expected to expose gl_BaseVertex in the shader (`ch_webgl252_base_vertex_base_instance_shader_builtins_absent`)
- **Platforms / Engine / Language:** web | `webgl2` | js_ts, glsl_hlsl_wgsl
- **Symptom:** A ported renderer calls base-vertex or base-instance draws, but the shader cannot use gl_BaseVertex or gl_BaseInstance.
- **Root cause:** WEBGL_draw_instanced_base_vertex_base_instance adds drawArraysInstancedBaseInstanceWEBGL and drawElementsInstancedBaseVertexBaseInstanceWEBGL. It does not add the shader extension GL_ANGLE_base_vertex_base_instance, and it does not add gl_BaseVertex or gl_BaseInstance.
- **Fix:** Use the draw entry points to start at a base vertex or base instance, and pass any needed base values to the shader through uniforms or attributes instead of those built-ins.
- **Self-check (runtime):** Draw a batched mesh with a nonzero base vertex and a nonzero base instance, and compare the result with separate draws that apply the same offsets on the CPU. Pass when: The base-vertex and base-instance draws match the reference draws, and the shader does not depend on gl_BaseVertex or gl_BaseInstance.
- **Micro-insights:** Synopsis: WebGL extensions add draw and texture rules beyond the extension name (syn_D08_webgl2_w52). API names were checked against Khronos WebGL extension registry (2b9666b).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/WebGL/blob/2b9666b8a8d14939e0f3133b6b1e74f0e41b8d4b/extensions/WEBGL_draw_instanced_base_vertex_base_instance/extension.xml)
- **Attribution:** Khronos WebGL specification registry; content paraphrased

## Wave 54: Challenge Playbook & Micro-Insights

### Godot Forward+ stereo rendering fails uniform-set texture validation (`ch_godot54_stereo_rendering_wrong_texture_uniform_check`)
- **Platforms / Engine / Language:** vr, pc | `godot` | cpp, gdscript
- **Symptom:** Enabling stereo/VR rendering in Godot Forward+ triggers uniform-set texture validation errors or broken shader bindings.
- **Root cause:** Uniform-set validation in render_forward_clustered.cpp checked against the non-stereo texture type instead of the stereo texture array when stereo rendering was enabled.
- **Fix:** Update to Godot 4.8-stable or later, which includes pull request #120876 fixing texture validation checks for stereo rendering.
- **Trade-off:** None; restores clean Forward+ stereo shader validation.
- **Self-check (runtime):** Run a Forward+ stereo/OpenXR scene with Vulkan/RD validation enabled and inspect engine error output. Pass when: Zero uniform-set texture type mismatch errors occur.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/120876), [2](https://github.com/godotengine/godot/commit/eadffb18)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Babylon.js stereo or XR atmosphere shaders render both eyes from one eye's view (`ch_babylon54_stereo_xr_atmosphere_uses_wrong_eye_view`)
- **Platforms / Engine / Language:** vr, web | `babylon` | js_ts
- **Symptom:** In VR or stereo cameras (multiview or per-eye), atmospheric sky/scattering renders with mismatched eye depth or identical view direction across both eyes.
- **Root cause:** Atmosphere UBO and fragment declarations did not resolve each eye's own view matrix across multiview and per-eye stereo paths.
- **Fix:** Pull request #19262 (merged 2026-12-18 on master, after 9.40.0, unreleased) renders each eye of a stereo or XR camera from its own view. On Babylon.js 9.40.0 and earlier, use a static baked skybox in VR instead of dynamic atmosphere shaders.
- **Trade-off:** Baked skyboxes are also significantly cheaper on standalone mobile VR GPUs.
- **Self-check (runtime):** Render a Babylon.js atmosphere addon scene in WebXR multiview and compare left-eye and right-eye sky/horizon alignment. Pass when: Each eye renders atmospheric scattering from its own view transform.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/pull/19262), [2](https://github.com/BabylonJS/Babylon.js/commit/d57bce43)
- **Attribution:** Babylon.js source and pull requests, licensed Apache-2.0; content paraphrased

### Babylon.js WebGPU specular/view lighting breaks on Adreno 5xx Vulkan 1.1 GPUs (Quest 1) (`ch_babylon54_webgpu_adreno_5xx_veyeposition_ubo_corrupt`)
- **Platforms / Engine / Language:** vr, web, mobile | `babylon` | js_ts
- **Symptom:** On Qualcomm Adreno 5xx GPUs running WebGPU over Vulkan 1.1 (such as Adreno 540 / Meta Quest 1), PBR reflections, Fresnel, and specular highlights look corrupted or shift incorrectly.
- **Root cause:** Adreno 5xx Vulkan drivers miscompile fragment-stage reads of vEyePosition directly from a uniform buffer (scene.vEyePosition / uniforms.vEyePosition).
- **Fix:** On Babylon.js 9.40.0 and earlier, fall back to WebGL2 on Adreno 5xx WebGPU devices. Pull request #19376 (merged 2026-12-16 on master, after 9.40.0, unreleased) forwards vEyePosition via a flat varying on Adreno 5xx GPUs.
- **Trade-off:** Consumes one flat varying slot on affected Adreno 5xx drivers to work around the driver bug.
- **Self-check (runtime):** Render a glossy PBR sphere with WebGPU on an Adreno 5xx device and rotate the camera around it. Pass when: Specular highlights and Fresnel rim lighting track the camera smoothly without driver artifacts.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/pull/19376), [2](https://github.com/BabylonJS/Babylon.js/commit/75c484a8)
- **Attribution:** Babylon.js source and pull requests, licensed Apache-2.0; content paraphrased

### Babylon.js TrailMesh ignores doNotSyncBoundingInfo and re-uploads unchanged instanced buffers (`ch_babylon54_trailmesh_ignores_donotsyncboundinginfo`)
- **Platforms / Engine / Language:** web, vr, mobile | `babylon` | js_ts
- **Symptom:** Scenes with many TrailMeshes or static instanced meshes spend excessive CPU/GPU time recomputing bounding info and re-uploading unchanged instance buffers every frame.
- **Root cause:** TrailMesh ignored the doNotSyncBoundingInfo flag, and instanced mesh draws uploaded instance buffers even when transform data had not changed.
- **Fix:** Pull request #19573 (merged 2026-12-29 on master, after 9.40.0, unreleased) honors TrailMesh.doNotSyncBoundingInfo, packs MaterialDefines draw flags, and elides unchanged instanced uploads. On 9.40.0 and earlier, freeze world matrices and keep TrailMesh segment counts lean.
- **Trade-off:** Skipping bounding-info sync on TrailMesh requires setting a conservative bounding sphere or alwaysSelectAsActive = true so trails are not frustum-culled prematurely.
- **Self-check (runtime):** Set doNotSyncBoundingInfo = true on a TrailMesh and profile per-frame bounding-info recomputation and instance buffer uploads. Pass when: TrailMesh skips redundant bounding-info syncs and unchanged instanced buffers are not re-uploaded.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/pull/19573), [2](https://github.com/BabylonJS/Babylon.js/commit/9573010f)
- **Attribution:** Babylon.js source and pull requests, licensed Apache-2.0; content paraphrased

### PlayCanvas wide lines render at the wrong thickness inside split-screen or partial viewports (`ch_playcanvas54_wide_line_width_wrong_in_partial_viewport`)
- **Platforms / Engine / Language:** web | `playcanvas` | js_ts
- **Symptom:** Debug lines, laser beams, or UI vector strokes drawn with PlayCanvas WideLineRenderer look overly thick or distorted in split-screen, picture-in-picture, or partial viewports.
- **Root cause:** GLSL and WGSL wide-line shaders did not use the renderer's viewport_size uniform consistently for screen coordinates, clip-space offsets, and world-space-to-pixel width conversion.
- **Fix:** Pull request #10406 (merged 2026-12-21 on main, after v2.25.0, unreleased) fixes wide-line widths in partial viewports using viewport_size across GLSL and WGSL. On v2.25.0 and earlier, render wide lines into a full-rect render target or scale line width by viewport-to-canvas ratio.
- **Trade-off:** Workaround scaling requires updating line widths whenever the split-screen viewport rect changes.
- **Self-check (runtime):** Render a 4 px wide line in a half-width split-screen viewport and measure its rendered pixel thickness. Pass when: Line thickness matches the requested 4 px regardless of partial viewport dimensions.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/pull/10406), [2](https://github.com/playcanvas/engine/commit/caeb2f75)
- **Attribution:** PlayCanvas Engine source and pull requests, licensed MIT; content paraphrased

### PlayCanvas CameraFrameEffectScript misses the first rendered frame when listed after cameraFrame (`ch_playcanvas54_camera_frame_effect_skips_first_frame`)
- **Platforms / Engine / Language:** web | `playcanvas` | js_ts
- **Symptom:** A post-processing effect attached via CameraFrameEffectScript flashes un-styled on frame 1 (breaking first-frame screenshots or scene fades) when the effect script is ordered after cameraFrame.
- **Root cause:** CameraFrameEffectScript registered its effect and copied attributes in postUpdate, while cameraFrame also applied effects in its own postUpdate, so script order caused the first frame to render before registration.
- **Fix:** Update to PlayCanvas v2.25.0 or later, which includes pull request #10323 applying camera frame effect scripts from the very first frame.
- **Trade-off:** None; removes script-ordering fragility for camera post-effects.
- **Self-check (runtime):** Attach a visible CameraFrameEffectScript after cameraFrame on a Camera entity and capture frame 1. Pass when: The post-processing effect is visible on frame 1 with no un-styled flash.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/pull/10323), [2](https://github.com/playcanvas/engine/commit/1bf126ec)
- **Attribution:** PlayCanvas Engine source and pull requests, licensed MIT; content paraphrased

### Phaser TextStyle.setFont() truncates multi-word or quoted font family names (`ch_phaser54_textstyle_setfont_drops_multiword_font_family`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** Calling TextStyle.setFont('bold 24px "Press Start 2P"') or using a multi-word font name falls back to the browser's default serif/sans-serif font.
- **Root cause:** TextStyle.setFont split the CSS font string on single spaces and kept at most three tokens (style, size, family), chopping off every word after the first space in the font family.
- **Fix:** Update to Phaser v4.3.0 or later, which includes pull request #7439 preserving multi-word and quoted font families. On older Phaser versions, set fontFamily, fontSize, and fontStyle as separate style fields instead of calling setFont().
- **Trade-off:** Setting separate style fields works on all Phaser versions and avoids CSS shorthand parsing ambiguities.
- **Self-check (runtime):** Call text.setFont('bold 24px "Press Start 2P"') and inspect text.style.fontFamily and rendered glyphs. Pass when: text.style.fontFamily retains the full multi-word font name and renders with the loaded font.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/pull/7439), [2](https://github.com/phaserjs/phaser/commit/b5e3e6be)
- **Attribution:** Phaser source and pull requests, licensed MIT; content paraphrased

### Phaser GetColor32() returns a negative integer for alpha >= 128 and drops alpha in IntegerToRGB (`ch_phaser54_getcolor32_negative_int_breaks_alpha_check`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** Passing a color created by Phaser.Display.Color.GetColor32(r, g, b, a) with alpha >= 128 into IntegerToRGB() or ColorToRGBA() loses the alpha channel.
- **Root cause:** GetColor32 packed ARGB with signed 32-bit bitwise shifts, making alpha >= 128 set the sign bit (negative integer); IntegerToRGB and ColorToRGBA gated alpha extraction on 'color > 16777215', which is false for negative numbers.
- **Fix:** Update to Phaser v4.3.0 or later, which includes pull request #7346 returning an unsigned 32-bit integer (>>> 0) from GetColor32. On older builds, apply '>>> 0' to the result of GetColor32().
- **Trade-off:** Applying '>>> 0' is zero-cost and ensures unsigned 32-bit ARGB across all JS engines.
- **Self-check (runtime):** Call IntegerToRGB(GetColor32(10, 20, 30, 255)) and assert the returned alpha is 255 and GetColor32(...) > 0. Pass when: GetColor32 returns a positive unsigned 32-bit integer and IntegerToRGB preserves alpha == 255.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/pull/7346), [2](https://github.com/phaserjs/phaser/commit/a3761bdc)
- **Attribution:** Phaser source and pull requests, licensed MIT; content paraphrased

### Phaser WebGL polygon strokes fail to deduplicate vertices because of mismatched coordinate spaces (`ch_phaser54_polygon_stroke_dedup_mismatched_coord_space`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** Stroked Polygon shapes in Phaser WebGL produce degenerate joins, spikes, or missing segments when consecutive points repeat or close the loop.
- **Root cause:** StrokePathWebGL.js compared the current origin-adjusted vertex against the previous unadjusted vertex, so identical consecutive vertices did not match and were not deduplicated.
- **Fix:** Update to Phaser v4.3.0 or later, which includes pull request #7362 comparing consecutive stroke vertices in the same coordinate space.
- **Trade-off:** None; fixes WebGL polygon stroke miter/join artifacts cleanly.
- **Self-check (runtime):** Render a closed stroked Phaser Polygon with a non-zero origin and duplicate adjacent points in WebGL. Pass when: Stroke joins render cleanly without zero-length segment spikes or NaN miters.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/pull/7362), [2](https://github.com/phaserjs/phaser/commit/9558bf5c)
- **Attribution:** Phaser source and pull requests, licensed MIT; content paraphrased

### PixiJS filter and multi-pass blur systems churn change listeners on every render pass (`ch_pixijs54_filter_blur_bindgroup_listener_churn_per_pass`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** Scenes using PixiJS filters or multi-pass BlurFilter on WebGPU/WebGL show steady per-frame CPU overhead and event-listener churn.
- **Root cause:** FilterSystem and multi-pass blur re-pointed shared bind-group resource slots with setResource() on every pass, which attached and detached 'change' listeners repeatedly every frame.
- **Fix:** Update to PixiJS v8.24.0 or later, which includes pull request #12328 eliminating per-pass listener churn in filter and blur bind groups.
- **Trade-off:** None; reduces per-pass CPU overhead with identical visual output.
- **Self-check (runtime):** Render a multi-pass BlurFilter over 600 frames in PixiJS v8.24.0 and profile bind-group listener add/remove counts. Pass when: Zero per-pass listener attach/detach churn occurs during steady-state rendering.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12328), [2](https://github.com/pixijs/pixijs/commit/bfa6c76b)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS WebGPU PipelineSystem.getPipeline() allocates a boxed heap number on every draw call (`ch_pixijs54_webgpu_pipeline_key_boxes_number_per_draw`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** High draw-count WebGPU scenes in PixiJS show elevated GC pressure and slower draw dispatch compared to expected WebGPU throughput.
- **Root cause:** PipelineSystem.getPipeline() combined geometry layout (at 2^45), shader (at 2^29), overrides, state, blend mode, and topology into a single JS number exceeding V8's 31-bit Smi range, boxing a heap double on every draw.
- **Fix:** Update to PixiJS v8.24.0 or later, which includes pull request #12570 looking up WebGPU pipelines by two Smi-sized keys without boxing.
- **Trade-off:** Two-level lookup adds one tiny nested map check in exchange for zero per-draw heap-number allocations.
- **Self-check (runtime):** Profile 1,000 WebGPU draws per frame in Chrome DevTools Allocation Profiler on PixiJS v8.24.0. Pass when: PipelineSystem.getPipeline() produces zero HeapNumber allocations per draw.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12570), [2](https://github.com/pixijs/pixijs/commit/e2e81e34)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

## Wave 56: Challenge Playbook & Micro-Insights

Added by Wave 56 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### libGDX Texture.setAnisotropicFilter does nothing in the HTML (GWT) build (`fm_libgdx56_gwt_anisotropic_filter_extension_not_detected`)
- **Platforms / Engine / Language:** web | `libgdx` | java_kotlin
- **Symptom:** A mipmapped libGDX texture seen at a sharp angle stays blurry in the HTML/GWT build after setAnisotropicFilter(16f), while desktop and mobile builds sharpen it.
- **Root cause:** On GWT, GLTexture.getMaxAnisotropicFilterLevel did not detect the WebGL EXT_texture_filter_anisotropic extension, so the requested level was clamped away and never applied (libgdx/libgdx issue #7846).
- **Fix:** Use a libGDX build that includes pull request #7872 (merged on master after libGDX 1.14.2 (released 2026-06-05), so it is not in any release yet). On 1.14.2 and earlier, the reporter's workaround binds the texture and calls glTexParameterf with GL_TEXTURE_MAX_ANISOTROPY_EXT when supportsExtension reports EXT_texture_filter_anisotropic.
- **Trade-off:** Anisotropic filtering costs some texture sampling bandwidth on the GPU.
- **Self-check (runtime):** Build the HTML target, view a mipmapped ground texture at a grazing angle with setAnisotropicFilter(16f), and compare with the desktop build. Pass when: The GWT build shows the same sharpened grazing-angle texture as the desktop build, or the extension is reported unsupported by the browser.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/7846), [2](https://github.com/libgdx/libgdx/pull/7872)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### libGDX BitmapFontCache.setColors with a start and end range works only the first time (`fm_libgdx56_bitmapfontcache_clear_keeps_glyph_count`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** Coloring part of a BitmapFontCache works once; after setText() is called again, ranged setColors(Color, int, int) leaves the base color.
- **Root cause:** BitmapFontCache.clear() did not reset glyphCount, so pageGlyphIndices grew on every reuse and broke ranged color handling (libgdx/libgdx issue #7793).
- **Fix:** Update to libGDX 1.14.2 or later, which includes pull request #7803 that resets glyphCount in clear().
- **Trade-off:** None.
- **Self-check (runtime):** Call setText and ranged setColors, then setText again with new text and ranged setColors, and read back the vertex colors. Pass when: The requested character range has the requested color after every setText call.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/7793), [2](https://github.com/libgdx/libgdx/pull/7803)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### libGDX pixel art or bitmap fonts look unevenly scaled on Wayland with fractional scaling (`ch_libgdx56_lwjgl3_scale_framebuffer_wayland_fractional_scaling`)
- **Platforms / Engine / Language:** pc | `libgdx` | java_kotlin
- **Symptom:** On Linux Wayland at fractional scale such as 150%, a fixed-resolution libGDX game is drawn into a scaled framebuffer and then upscaled, blurring or unevenly sizing pixels.
- **Root cause:** GLFW's default GLFW_SCALE_FRAMEBUFFER creates a framebuffer scaled by the content scale (libgdx/libgdx pull request #7879).
- **Fix:** Use a libGDX build that includes pull request #7879 (merged on master after libGDX 1.14.2 (released 2026-06-05), so it is not in any release yet) and call config.setScaleFramebuffer(false) before creating the application to keep the framebuffer at logical size. The hint only affects Wayland and macOS; on macOS false means 1x on Retina displays.
- **Trade-off:** Disabling scaling lowers resolution on high-DPI macOS displays.
- **Self-check (runtime):** Run the desktop build on Wayland at 150% scale with setScaleFramebuffer(false) and inspect pixel-art edges. Pass when: Pixels are scaled evenly and the framebuffer matches the logical window size.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/pull/7879)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### A-Frame crashes when an image in a-assets finishes loading asynchronously (`fm_aframe56_assets_image_onload_loop_variable_crash`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** A scene throws TypeError: Cannot read properties of undefined (reading 'getAttribute') from a-assets.js when an img inside a-assets loads.
- **Root cause:** After THREE.Cache.add moved into the img onload handler, the callback closed over the shared var loop variable, which had advanced past the image list by the time loading finished (aframevr/aframe pull request #5809).
- **Fix:** Update to A-Frame v1.8.0 or later, which includes pull request #5809.
- **Trade-off:** None.
- **Self-check (runtime):** Load a scene with several img elements in a-assets over a slow network and watch the console. Pass when: All images load without the getAttribute TypeError.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-56-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/aframevr/aframe/pull/5809)
- **Attribution:** A-Frame source, issues and pull requests, licensed MIT; content paraphrased

### A-Frame subtractive blending logs 'SubtractiveBlending requires material.premultipliedAlpha = true' repeatedly (`fm_aframe56_subtractive_blending_requires_premultiplied_alpha`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** A material using subtractive blending floods the console with the three.js WebGLState warning.
- **Root cause:** three.js requires premultipliedAlpha = true for both SubtractiveBlending and MultiplyBlending; an earlier A-Frame fix handled only multiply (aframevr/aframe pull request #5828).
- **Fix:** Update to A-Frame v1.8.0 or later, which includes pull request #5828 and forces premultipliedAlpha for subtractive blending too.
- **Trade-off:** Premultiplied alpha changes how partially transparent edges blend.
- **Self-check (log):** Open a scene with a subtractive-blending material and watch the console for several seconds. Pass when: The premultipliedAlpha warning does not appear.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-56-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/aframevr/aframe/pull/5828)
- **Attribution:** A-Frame source, issues and pull requests, licensed MIT; content paraphrased

### model-viewer fails to load UASTC HDR KTX2 textures with its default transcoder (`fm_model_viewer56_default_ktx2_transcoder_fails_uastc_hdr`)
- **Platforms / Engine / Language:** web | `web` | js_ts
- **Symptom:** A model with UASTC HDR textures fails on devices without native ASTC HDR, with an error such as Cannot read properties of undefined (reading 'faces').
- **Root cause:** The default ktx2TranscoderLocation pointed at a 2021-04-15 Basis Universal build that predates UASTC HDR, while three's KTX2Loader expects the newer transcoder (google/model-viewer issue #5214).
- **Fix:** Use a model-viewer build that includes pull request #5215 (merged on master after model-viewer v4.4.0 (released 2026-10-09), so it is not in a release yet), which points the default at three's own Basis transcoder. On v4.4.0, set ModelViewerElement.ktx2TranscoderLocation to the matching three.js basis transcoder directory.
- **Trade-off:** The transcoder is loaded from a CDN unless self-hosted.
- **Self-check (runtime):** Load a GLB with UASTC HDR KTX2 textures in model-viewer on a desktop browser without ASTC HDR support. Pass when: The textures load and display without a transcoder error.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/google/model-viewer/issues/5214), [2](https://github.com/google/model-viewer/pull/5215)
- **Attribution:** model-viewer source, issues and pull requests, licensed Apache-2.0; content paraphrased

### model-viewer shows inverted normal maps after switching KHR_materials_variants (`fm_model_viewer56_variant_switch_negates_normal_scale_twice`)
- **Platforms / Engine / Language:** web | `web` | js_ts
- **Symptom:** On a primitive without tangents, switching material variants and back makes the normal map's green channel appear inverted.
- **Root cause:** The normal scale was negated twice when switching variants, flipping normalScale.y from -1 to 1 (google/model-viewer issue #5218).
- **Fix:** Use a model-viewer build that includes pull request #5223 (merged on master after model-viewer v4.4.0 (released 2026-10-09), so it is not in a release yet), which stops negating the normal scale twice.
- **Trade-off:** None.
- **Self-check (runtime):** Switch variants on the model from issue #5218 and read normalScale.y after returning to the original material. Pass when: normalScale.y stays -1 and the lighting matches the initial view.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/google/model-viewer/issues/5218), [2](https://github.com/google/model-viewer/pull/5223)
- **Attribution:** model-viewer source, issues and pull requests, licensed Apache-2.0; content paraphrased

### model-viewer material.specularColorTexture returns the sheen color texture slot (`fm_model_viewer56_specular_color_texture_returns_sheen_slot`)
- **Platforms / Engine / Language:** web | `web` | js_ts
- **Symptom:** Setting a specular color texture through the scene-graph API writes the sheen color map, and the KHR_materials_specular color map cannot be set.
- **Root cause:** The specularColorTexture getter returned the same TextureInfo as sheenColorTexture (google/model-viewer issue #5233).
- **Fix:** Use a model-viewer build that includes pull request #5234 (merged on master after model-viewer v4.4.0 (released 2026-10-09), so it is not in a release yet), which returns the specular color slot.
- **Trade-off:** None.
- **Self-check (runtime):** Read material.specularColorTexture and material.sheenColorTexture and set a texture through specularColorTexture. Pass when: The two getters return different slots and the specular color map changes.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/google/model-viewer/issues/5233), [2](https://github.com/google/model-viewer/pull/5234)
- **Attribution:** model-viewer source, issues and pull requests, licensed Apache-2.0; content paraphrased

### model-viewer samples data textures as sRGB when set through the scene-graph API (`fm_model_viewer56_scene_graph_data_textures_sampled_as_srgb`)
- **Platforms / Engine / Language:** web | `web` | js_ts
- **Symptom:** A normal, clearcoat, transmission or similar non-color texture set with TextureInfo.setTexture renders differently from the same image referenced by the glTF.
- **Root cause:** createTexture() returns an sRGB texture, and setTexture() switched to linear only for the metallic-roughness, normal and occlusion slots, leaving other data slots as sRGB (google/model-viewer pull request #5230).
- **Fix:** Use a model-viewer build that includes pull request #5230 (merged on master after model-viewer v4.4.0 (released 2026-10-09), so it is not in a release yet), which keeps data textures linear when set through the scene-graph API.
- **Trade-off:** None.
- **Self-check (runtime):** Set a normal map on clearcoatNormalTexture through the scene-graph API and compare with the same map loaded from the glTF. Pass when: Both render the same, and the texture's color space is linear.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/google/model-viewer/pull/5230)
- **Attribution:** model-viewer source, issues and pull requests, licensed Apache-2.0; content paraphrased

### glTF-Transform writes KHR_accessor_float64 data without the required 8-byte alignment (`fm_gltf_transform56_float64_accessor_alignment`)
- **Platforms / Engine / Language:** web, pc | `web` | js_ts
- **Symptom:** A GLB using 64-bit float accessors is written with offsets that are only 4-byte aligned, which violates the extension's alignment rules.
- **Root cause:** KHR_accessor_float64 requires the GLB chunk and 64-bit accessors to be aligned to 8-byte boundaries (donmccurdy/glTF-Transform issue #1869).
- **Fix:** Use a glTF-Transform build that includes pull request #1890, merged after v4.5.1 and not in that release. It pads the JSON chunk so the BIN chunk starts on an 8-byte boundary and aligns float64 buffer views and accessor offsets to 8 bytes.
- **Trade-off:** Files without float64 data change only by JSON padding.
- **Self-check (build):** Write a GLB containing a FLOAT64 accessor and check the BIN chunk offset and accessor byte offsets. Pass when: The BIN chunk and every FLOAT64 accessor start on 8-byte boundaries.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/donmccurdy/glTF-Transform/issues/1869), [2](https://github.com/donmccurdy/glTF-Transform/pull/1890)
- **Attribution:** glTF-Transform source, issues and pull requests, licensed MIT; content paraphrased

### glTF-Transform pruning removes TANGENT from primitives with anisotropic materials (`fm_gltf_transform56_prune_removes_tangent_needed_by_anisotropy`)
- **Platforms / Engine / Language:** web, pc | `web` | js_ts
- **Symptom:** After pruning attributes, a material with anisotropy shades incorrectly because the tangent attribute is gone.
- **Root cause:** Attribute pruning did not treat anisotropic materials as users of TANGENT (donmccurdy/glTF-Transform pull request #1885, partial fix for #1876).
- **Fix:** Use a glTF-Transform build that includes pull request #1885, merged after v4.5.1 and not in that release, which keeps TANGENT on primitives with anisotropic materials.
- **Trade-off:** Keeping tangents slightly increases file size.
- **Self-check (build):** Run prune on a model with an anisotropic material and inspect the primitive attributes. Pass when: The TANGENT attribute is still present.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/donmccurdy/glTF-Transform/pull/1885)
- **Attribution:** glTF-Transform source, issues and pull requests, licensed MIT; content paraphrased

### glTF-Transform palette() deletes the second UV map from every mesh (`fm_gltf_transform56_palette_strips_second_uv_from_all_meshes`)
- **Platforms / Engine / Language:** web, pc | `web` | js_ts
- **Symptom:** Running palette() removes TEXCOORD_1 from meshes that were not eligible for palette optimization, breaking lightmaps or other second-UV uses.
- **Root cause:** palette() stripped the second UV map from all meshes it ran on, including those without palette-eligible materials (donmccurdy/glTF-Transform issue #1846).
- **Fix:** Update to glTF-Transform v4.5.1 or later, which includes pull request #1847 so palette() preserves existing UVs.
- **Trade-off:** None.
- **Self-check (build):** Run palette() on a GLB that mixes palette-eligible materials with meshes that have a second UV map, then list attributes. Pass when: Meshes keep TEXCOORD_1.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/donmccurdy/glTF-Transform/issues/1846), [2](https://github.com/donmccurdy/glTF-Transform/pull/1847)
- **Attribution:** glTF-Transform source, issues and pull requests, licensed MIT; content paraphrased

### SpriteKit sprites at the same z position flicker or swap order between frames (`ch_spritekit56_ignores_sibling_order_makes_draw_order_arbitrary`)
- **Platforms / Engine / Language:** mobile | `ios` | swift_objc
- **Symptom:** With ignoresSiblingOrder turned on for performance, overlapping nodes at the same zPosition draw in an arbitrary order that can change every frame.
- **Root cause:** By default SpriteKit draws parents before children and siblings in array order at the same z position; ignoresSiblingOrder lets it ignore tree order for optimization, making same-z order arbitrary.
- **Fix:** When ignoresSiblingOrder is true, give nodes that must draw in a fixed order distinct zPosition values.
- **Trade-off:** Extra zPosition values reduce the batching benefit of ignoring sibling order.
- **Self-check (runtime):** Enable ignoresSiblingOrder, place overlapping sprites at the same zPosition, and capture several frames. Pass when: The draw order of those sprites stays the same across frames.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://developer.apple.com/documentation/spritekit/skview/ignoressiblingorder)
- **Attribution:** Apple developer documentation, (c) Apple Inc.; content paraphrased

### SpriteKit SKEffectNode keeps showing an old effect after filter properties change (`ch_spritekit56_rasterized_effect_ignores_filter_property_changes`)
- **Platforms / Engine / Language:** mobile | `ios` | swift_objc
- **Symptom:** With shouldRasterize enabled, changing the filter's properties does not change the displayed effect.
- **Root cause:** A rasterized effect node caches its filtered image; changes to its children update the cache next frame, but changing the filter's properties does not.
- **Fix:** After changing filter properties on a rasterized SKEffectNode, refresh the cache, for example by toggling shouldRasterize off and on, or leave shouldRasterize false while the filter animates.
- **Trade-off:** Rasterizing uses more memory and can take more time to render, but helps when descendants rarely change.
- **Self-check (runtime):** Rasterize an effect node, change a filter property, and capture the next frames. Pass when: The displayed effect reflects the new filter properties.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://developer.apple.com/documentation/spritekit/skeffectnode/shouldrasterize)
- **Attribution:** Apple developer documentation, (c) Apple Inc.; content paraphrased

### SpriteKit scene looks stretched on screens with a different aspect ratio (`ch_spritekit56_default_scale_mode_fill_stretches_scene`)
- **Platforms / Engine / Language:** mobile | `ios` | swift_objc
- **Symptom:** Circles become ovals and sprites stretch when the scene size differs from the view size.
- **Root cause:** SKScene.scaleMode defaults to fill, which scales each axis independently so each scene axis exactly maps to the view axis.
- **Fix:** Set scaleMode to aspectFit to keep the whole scene visible with possible letterboxing, or aspectFill to fill the view with possible cropping; resizeFill resizes the scene to the view.
- **Trade-off:** aspectFit can show bars, and aspectFill can crop edges, so keep important content away from edges.
- **Self-check (runtime):** Present the scene on devices with different aspect ratios and compare a circular sprite. Pass when: Circles stay circular on every aspect ratio.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://developer.apple.com/documentation/spritekit/skscene/scalemode), [2](https://developer.apple.com/documentation/spritekit/skscenescalemode)
- **Attribution:** Apple developer documentation, (c) Apple Inc.; content paraphrased

### SpriteKit SKShapeNode outlines show rendering artifacts when thick (`ch_spritekit56_shape_line_width_above_two_artifacts`)
- **Platforms / Engine / Language:** mobile | `ios` | swift_objc
- **Symptom:** A stroked shape drawn with a large line width shows artifacts in the rendered image.
- **Root cause:** Apple documents that an SKShapeNode lineWidth larger than 2.0 may cause rendering artifacts; the default is 1.0.
- **Fix:** Keep lineWidth at or below 2.0 where possible, or draw thick outlines as filled shapes.
- **Trade-off:** Thin lines may be less visible on high-resolution screens.
- **Self-check (runtime):** Render the shape with the intended line width and inspect the stroke. Pass when: The stroke has no visible artifacts.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://developer.apple.com/documentation/spritekit/skshapenode/linewidth)
- **Attribution:** Apple developer documentation, (c) Apple Inc.; content paraphrased

### SUPRA-Tex single-image 3D output has wrong hidden sides, extra geometry or stretched texture (`ch_supra_tex56_single_image_glb_needs_multiview_checks`)
- **Platforms / Engine / Language:** pc, web, mobile, roblox | `agnostic` | python
- **Symptom:** A GLB generated from one image looks right from the front but has invented backs, leftover extra pieces, or texture that does not match the image.
- **Root cause:** Single-view completion invents unseen sides; geometry can be misaligned or carry extra pieces; floater removal keeps pieces hidden behind the object or attached to it; a silhouette IoU below 0.9 means mismatched regions take texture from completion (SUPRA-Tex README).
- **Fix:** Check the printed silhouette IoU and treat values below 0.9 as a warning, try --geometry-scale-search or another --seed, clean extra geometry and retexture with texturing.py, and render the GLB from front, back and sides, checking lettering for mirroring, before delivery. Prefer an RGBA input with a clean alpha.
- **Trade-off:** Manual inspection and cleanup take extra time.
- **Self-check (runtime):** Render the generated GLB from at least four sides and read the silhouette IoU from the run log. Pass when: Silhouette IoU is at least 0.9, no extra geometry remains, and text reads correctly from every side where it appears.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-56-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/Supra-3D/SUPRA-Tex)
- **Attribution:** SUPRA-Tex README; content paraphrased

## Wave 57: Challenge Playbook & Micro-Insights

Added by Wave 57 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### Roblox glTF export omits animations or blocks assets without export permission (`ch_roblox57_gltf_export_animation_and_permissions`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A character exported from Studio as .glTF has no animation, or an export reports permission conflicts.
- **Root cause:** Studio glTF export does not support animation data, and Studio checks export permission per asset. Avatar Marketplace assets, acquired Creator Store assets, and public assets not explicitly shared cannot be exported.
- **Fix:** Export and retain animation separately from the original 3D authoring file. Export only assets uploaded by the user or group, or meshes and images explicitly shared with them.
- **Trade-off:** Retaining original authoring files and tracking sharing adds pipeline work.
- **Self-check (runtime):** Before an export, classify every asset in the model by ownership and sharing, and inspect the exported file for missing animation data. Pass when: Every asset is eligible for export, and any required animation exists in a separate source file.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-57-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/art/modeling/gltf-export)
- **Attribution:** Roblox Creator Docs prose, licensed CC BY 4.0; content paraphrased

### WebXR decals and objects do not align with walls or sloped surfaces (`ch_webxr57_hit_surface_normal_y_axis`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** An object placed by a WebXR hit test stands upright instead of lying flat on the detected surface.
- **Root cause:** The native coordinate system of an XRHitTestResult uses its Y axis as the surface normal. A model whose attachment axis is different will be misoriented if it copies the pose directly.
- **Fix:** Author placed objects or an adapter parent so that the model up direction matches local +Y, then apply the full hit pose transform, including orientation.
- **Trade-off:** Models authored with another up axis need a fixed corrective transform.
- **Self-check (runtime):** Place the same model on horizontal, vertical, and sloped emulated surfaces and compare its transformed +Y axis with each surface normal. Pass when: The transformed attachment axis matches the surface normal on every test surface.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://immersive-web.github.io/hit-test/)
- **Attribution:** immersive-web/hit-test specification, licensed under the W3C Software and Document License; content paraphrased

### WebXR secondary views stay blank unless the game renders them (`ch_webxr57_secondary_views_content_render`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** An auxiliary WebXR view is blank or stale while the primary headset views are rendered.
- **Root cause:** Secondary views are surfaced only when the secondary-views feature is enabled, and the browser must not reconstruct them by reprojection; the content decides what to render.
- **Fix:** Request secondary-views optionally, iterate over every XRView in the viewer pose, and render each view with its own viewport and projection matrix.
- **Trade-off:** Each additional view increases rendering work.
- **Self-check (runtime):** Run an emulated session containing two primary views and one secondary view, and record draw calls per view. Pass when: Every view, including the secondary view, is drawn with its own transforms.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://immersive-web.github.io/webxr/)
- **Attribution:** immersive-web/webxr specification, licensed under the W3C Software and Document License; content paraphrased

### Custom glTF loader loses morph-target changes stored in sparse accessors (`ch_gltf57_sparse_accessor_decode_order`)
- **Platforms / Engine / Language:** web, vr, pc | `agnostic` | js_ts, cpp
- **Symptom:** A facial expression or other sparse morph target is missing or distorts the wrong vertices.
- **Root cause:** Sparse accessor values replace selected elements only after the base accessor data is resolved. Reading only the base buffer view skips those replacements.
- **Fix:** Decode the base elements first, then replace elements using the sparse indices and values. Require sparse indices to be strictly increasing and smaller than the accessor count.
- **Trade-off:** Sparse decoding requires an extra expansion step.
- **Self-check (runtime):** Decode a fixture with both base data and sparse replacements, and compare every output element with an equivalent dense accessor; include invalid duplicate and out-of-range indices in negative tests. Pass when: Sparse and dense results are identical, and invalid sparse indices are rejected.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc)
- **Attribution:** Khronos glTF 2.0 specification, licensed CC BY 4.0; content paraphrased

### glTF foliage remains solid or disappears because alpha mode and cutoff disagree (`ch_gltf57_alpha_cutoff_modes`)
- **Platforms / Engine / Language:** web, vr, pc | `agnostic` | js_ts, cpp
- **Symptom:** Transparent parts of a leaf texture render as opaque, or the entire cutout material disappears.
- **Root cause:** OPAQUE ignores alpha. alphaCutoff applies only to MASK; values greater than or equal to the cutoff are opaque, and a cutoff greater than 1 makes the material fully transparent.
- **Fix:** Set alphaMode to MASK for hard cutouts and choose an alphaCutoff appropriate to the normalized base-color alpha. Use BLEND for soft transparency, and discard cutout fragments when writing depth.
- **Trade-off:** MASK gives hard edges, while BLEND generally requires sorting.
- **Self-check (runtime):** Render test texels with base alpha below, equal to, and above the cutoff in OPAQUE, MASK, and BLEND modes. Pass when: OPAQUE is solid, MASK keeps texels at and above the cutoff, and BLEND combines foreground and background.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc)
- **Attribution:** Khronos glTF 2.0 specification, licensed CC BY 4.0; content paraphrased

### Editing only exported glTF models loses original modeling and scene information (`ch_gltf57_keep_authoring_source`)
- **Platforms / Engine / Language:** web, vr, pc | `agnostic` | js_ts, cpp
- **Symptom:** An agent or artist reopens a runtime glTF asset and cannot recover the original editable construction of the model.
- **Root cause:** glTF is a runtime delivery format and deliberately omits 3D authoring information to remain efficient.
- **Fix:** Keep the original editable authoring files as the source of truth, regenerate glTF exports from them, and store every revision alongside the export settings.
- **Trade-off:** Storing authoring files requires additional storage and version control.
- **Self-check (runtime):** For each shipped glTF or GLB, verify that the asset manifest points to an existing authoring source and that regenerating the export produces the expected meshes, materials, and animations. Pass when: Every runtime model is traceable to its editable source, and a regenerated export passes the same asset checks.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc)
- **Attribution:** Khronos glTF 2.0 specification, licensed CC BY 4.0; content paraphrased

### Roblox union colors ignore the combined part color or look different than expected (`ch_roblox57_union_face_colors`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Changing the Color of a Roblox PartOperation does not uniformly recolor it, or a boolean result loses the appearance of secondary input parts.
- **Root cause:** PartOperations retain individual face colors by default, while the combined part inherits its part properties from the main part.
- **Fix:** Choose the input with the desired overall properties as the main part. Leave PartOperation.UsePartColor disabled to retain individual face colors, or enable it to make the entire result use the part color.
- **Trade-off:** Uniform coloring removes the visual distinction between the original components.
- **Self-check (runtime):** Union parts with different colors and materials, reversing the choice of main part, and compare captures with UsePartColor on and off. Pass when: Face-color mode preserves the original face colors, and uniform mode displays only the resulting part color.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-57-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/parts/solid-modeling)
- **Attribution:** Roblox Creator Docs prose, licensed CC BY 4.0; content paraphrased

### Bevy child mesh is invisible because a parent has no visibility component (`ch_bevy57_b0004_parent_missing_visibility`)
- **Platforms / Engine / Language:** pc, web | `bevy` | rust
- **Symptom:** A Bevy scene or mesh does not appear, and the runtime logs warning B0004.
- **Root cause:** Visibility is propagated through the hierarchy. A child with ChildOf cannot receive inherited visibility when an ancestor lacks the required hierarchy-inherited component.
- **Fix:** Add Visibility::default() to every ancestor that parents visible entities; inserting Visibility automatically adds the related visibility components. For other missing components named by B0004, add that component to all ancestors.
- **Trade-off:** Purely organizational parent entities also need visibility components when they contain visible children.
- **Self-check (runtime):** Run a test scene that attaches a mesh under each generated level parent, and capture B0004 warnings and the child InheritedVisibility state. Pass when: No B0004 warning occurs and the child mesh inherits visibility from its parent.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/blob/main/errors/B0004.md)
- **Attribution:** Bevy documentation and source, licensed Apache-2.0; content paraphrased

### Roblox texture atlas increases texture streaming memory for unrelated objects (`ch_roblox57_texture_streaming_atlas_cost`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** When one object comes close to the camera, texture memory rises much more than expected.
- **Root cause:** Roblox texture streaming loads an entire atlas when one part of it needs high resolution. Uneven texel density also makes it harder for the engine to choose an appropriate texture resolution.
- **Fix:** Prefer individual textures unless the atlas is applied to batchable parts. Maintain nearly uniform texel density across UV-mapped meshes, and manually budget textures for instance types that texture streaming does not support.
- **Trade-off:** Individual textures can require more draw calls when objects would otherwise be batched.
- **Self-check (runtime):** Compare texture memory and load volume for an atlas build and an individual-texture build while bringing one object close to the camera; calculate texel density per UV island. Pass when: The chosen layout uses the better memory and draw-call tradeoff, and texel density stays within the project tolerance.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-57-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/parts/textures-decals)
- **Attribution:** Roblox Creator Docs prose, licensed CC BY 4.0; content paraphrased

### Three.js cannot load dropped glTF files whose textures are resolved through a custom manager (`ch_threejs57_gltf_dragdrop_loading_manager`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** A glTF model with separate binary and image files fails when dropped into a browser-based editor.
- **Root cause:** GLTFLoader resolves dependent resources through the LoadingManager supplied to its constructor. The three.js r159 editor regression omitted that manager; pull request 27336 restored it.
- **Fix:** Construct GLTFLoader with the same custom LoadingManager used to map dropped filenames to local blob URLs, and use a three.js version containing pull request 27336.
- **Trade-off:** The application still needs to revoke temporary blob URLs after they are no longer needed.
- **Self-check (runtime):** Drop a glTF file together with its binary buffer and textures into the editor while disconnecting access to the original asset server. Pass when: The model and all textures load from the dropped files without requesting unrelated URLs.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/pull/27336), [2](https://discourse.threejs.org/t/r159-opening-of-gltf-format-is-broken-in-editor-and-lib-itself/58974)
- **Attribution:** Three.js source and pull request, licensed MIT; content paraphrased

## Wave 58: Challenge Playbook & Micro-Insights

Added by Wave 58 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### A Roblox CanvasGroup clips children even when clipping is turned off (`ch_roblox58_canvasgroup_always_clips_descendants`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** UI that sticks out of a group, such as a badge or tooltip, is cut off after the group is placed in a CanvasGroup.
- **Root cause:** CanvasGroup always has ClipsDescendants set to true, and all descendants are clipped outside the group's bounds.
- **Fix:** Keep overflowing decorations outside the CanvasGroup, or enlarge the CanvasGroup so descendants fit inside its bounds.
- **Trade-off:** A larger group uses more texture memory.
- **Self-check (runtime):** Place a child that extends past the CanvasGroup bounds and record whether it is clipped. Pass when: Overflowing UI is either inside the group bounds or parented outside the CanvasGroup.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/CanvasGroup)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### A Roblox CanvasGroup does not fade or tint as a group (`ch_roblox58_canvasgroup_flattening_needs_sibling_zindex`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** GroupTransparency or GroupColor3 does not apply to the group as one flattened image.
- **Root cause:** Descendants of a CanvasGroup are rendered as a flattened texture only when the ancestor LayerCollector has ZIndexBehavior set to Sibling.
- **Fix:** Set the ScreenGui or other LayerCollector ZIndexBehavior to Sibling when using CanvasGroup group transparency or color.
- **Trade-off:** Changing ZIndexBehavior can change stacking of other UI in the same collector.
- **Self-check (runtime):** Compare CanvasGroup group transparency under Global and Sibling ZIndexBehavior. Pass when: The group renders as a flattened texture under Sibling ZIndexBehavior.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/CanvasGroup)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### A Roblox CanvasGroup renders blank when its texture memory cap is exceeded (`ch_roblox58_canvasgroup_blank_when_memory_cap_exceeded`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A grouped UI panel disappears or turns blank on lower-quality clients.
- **Root cause:** CanvasGroup consumes extra texture memory. Texture quality and total memory usage are limited by the client's QualityLevel. When the memory cap is exceeded, CanvasGroup renders as a blank texture. Resizing a CanvasGroup can require a new texture, so static sizes are recommended.
- **Fix:** Use CanvasGroup sparingly, keep its size static, and check the UI on low quality levels. If the group goes blank, reduce size or stop using CanvasGroup for that panel.
- **Trade-off:** Avoiding CanvasGroup means losing group-wide transparency and tint.
- **Self-check (runtime):** Show a large CanvasGroup at low quality and record whether it renders blank. Pass when: The group remains visible at the lowest supported quality level.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/CanvasGroup)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### A Roblox UIGradient does not color child UI objects (`ch_roblox58_uigradient_does_not_apply_to_descendants`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A gradient placed on a frame does not appear on the labels or images inside it.
- **Root cause:** UIGradient applies a color and transparency gradient to its parent GuiObject and does not apply to child or descendant GuiObjects.
- **Fix:** Add a UIGradient to each object that should show the gradient, or place the gradient under a CanvasGroup if the whole group should be affected.
- **Trade-off:** Multiple gradients must be kept in sync.
- **Self-check (runtime):** Parent a UIGradient to a frame with child labels and record which objects show the gradient. Pass when: Each intended object has its own gradient or is covered by a CanvasGroup.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/UIGradient)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### A Roblox UIGradient does not apply to a ScrollingFrame or TextBox (`ch_roblox58_uigradient_unsupported_on_scrollingframe`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A gradient added to a scrolling list or text box does not appear.
- **Root cause:** UIGradient can be applied to Frame, TextLabel, TextButton, ImageLabel, ImageButton, Path2D and ViewportFrame. ScrollingFrame and TextBox are not currently supported.
- **Fix:** Put the gradient on a supported child or background Frame behind the ScrollingFrame or TextBox, instead of parenting UIGradient directly to the unsupported object.
- **Trade-off:** A background frame must be kept aligned with the unsupported object.
- **Self-check (runtime):** Parent UIGradient to a ScrollingFrame and to a Frame, and record whether the gradient appears. Pass when: Gradients appear on supported objects or on a supported background.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/UIGradient)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### A Roblox UICorner does not round a ScrollingFrame (`ch_roblox58_uicorner_not_applied_to_scrollingframe`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Rounded corners added to a scrolling list stay square.
- **Root cause:** UICorner cannot be applied to a ScrollingFrame.
- **Fix:** Place the ScrollingFrame inside a rounded Frame, or use a 9-slice image for rounded decorative borders.
- **Trade-off:** A wrapper frame adds one UI object.
- **Self-check (runtime):** Parent UICorner to a ScrollingFrame and to a wrapper Frame, and record whether corners are rounded. Pass when: The scrolling list appears rounded through a supported wrapper or slice image.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/UICorner)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Roblox TextSize changes do nothing while TextScaled is enabled (`ch_roblox58_textscaled_ignores_textsize`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Setting TextSize does not change the displayed text size.
- **Root cause:** When TextLabel.TextScaled is enabled, TextSize is ignored and TextWrapped is automatically enabled.
- **Fix:** Turn TextScaled off before setting TextSize, or control scaled text with a UITextSizeConstraint. Prefer AutomaticSize when the UI should grow to fit the text.
- **Trade-off:** Scaled text can become too small unless constrained.
- **Self-check (runtime):** Enable TextScaled, change TextSize, and record the displayed size. Pass when: Text size changes only when TextScaled is off or a size constraint changes the result.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/TextLabel)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### A Roblox typewriter effect does not reflow as characters appear (`ch_roblox58_maxvisiblegraphemes_keeps_full_layout`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Revealing text with MaxVisibleGraphemes leaves the layout sized for the full string, so centered or wrapped text does not shift as expected.
- **Root cause:** Changing TextLabel.MaxVisibleGraphemes does not change the position or size of the visible graphemes; the layout is calculated as if all graphemes are visible. Setting it to -1 disables the limit and shows the entire text.
- **Fix:** Use MaxVisibleGraphemes for typewriter reveals that should keep the final layout, and set it to -1 to show all text. If the layout must grow with revealed text, change the Text itself instead.
- **Trade-off:** Keeping the full layout can leave empty space while text is revealed.
- **Self-check (runtime):** Reveal centered text with MaxVisibleGraphemes and compare positions with the fully visible text. Pass when: Visible graphemes stay in the positions they occupy when all text is visible.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/TextLabel)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Changing Roblox Trail.MinLength does not change segments already drawn (`ch_roblox58_trail_minlength_affects_only_new_segments`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A trail keeps its old segment spacing after MinLength is changed.
- **Root cause:** Trail.MinLength is the minimum length in studs before a new segment is created. Changing it affects only new segments; old segments keep their current length.
- **Fix:** Set MinLength before the trail is drawn, or clear the trail before expecting the new spacing to apply to the whole trail.
- **Trade-off:** Clearing a trail removes the existing visual.
- **Self-check (runtime):** Draw a trail, change MinLength, and compare old and new segments. Pass when: Only segments created after the change use the new MinLength, unless the trail is cleared.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Trail)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Roblox Lighting fog settings seem missing when an Atmosphere is present (`ch_roblox58_legacy_fog_hidden_by_atmosphere`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** FogStart, FogEnd or FogColor cannot be found or do not behave as legacy fog.
- **Root cause:** Lighting fog properties are hidden when Lighting contains an Atmosphere object.
- **Fix:** Adjust Atmosphere properties for atmospheric fog, or remove the Atmosphere if legacy Lighting fog properties are required.
- **Trade-off:** Removing Atmosphere changes the sky and haze look.
- **Self-check (runtime):** Add an Atmosphere and check whether legacy fog properties are available, then remove it and check again. Pass when: Fog is tuned through Atmosphere while it is present, or through legacy fog properties when Atmosphere is absent.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-58-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Lighting), [2](https://create.roblox.com/docs/reference/engine/classes/Atmosphere)
- **Attribution:** Roblox Creator Docs, licensed CC BY 4.0; content paraphrased

### Resizing a web canvas resets drawing state such as smoothing and styles (`ch_web58_canvas_resize_resets_context_state`)
- **Platforms / Engine / Language:** web | `web` | js_ts
- **Symptom:** After the canvas is resized, pixel art becomes blurry or colors, transforms and line styles return to defaults.
- **Root cause:** When the canvas bitmap dimensions are set, the rendering context is reset to its default state and then the output bitmap is resized. imageSmoothingEnabled defaults to true.
- **Fix:** After changing canvas width or height, restore context state, including imageSmoothingEnabled = false for pixel art, transforms, and fill or stroke styles.
- **Trade-off:** Restoring state on every resize adds setup code.
- **Self-check (runtime):** Disable image smoothing, resize the canvas, and record imageSmoothingEnabled and drawn pixel sharpness. Pass when: Required context state is restored after every bitmap resize.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://html.spec.whatwg.org/multipage/canvas.html#reset-the-rendering-context-to-its-default-state)
- **Attribution:** WHATWG HTML Standard, licensed CC BY 4.0; content paraphrased

### A WebXR light probe request fails for an unsupported reflection format (`ch_webxr58_light_probe_reflection_format_rejected`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** Requesting a light probe with an HDR reflection format rejects with NotSupportedError.
- **Root cause:** The default reflectionFormat is srgba8. A requested format is accepted if it is srgba8 or matches the session's preferredReflectionFormat; otherwise requestLightProbe rejects with NotSupportedError. requestLightProbe also rejects with NotSupportedError if light estimation is not enabled.
- **Fix:** Enable the light-estimation feature, request srgba8 unless the session preferredReflectionFormat is the HDR format rgba16f, and fall back to srgba8 if the preferred format request fails.
- **Trade-off:** srgba8 has less range than rgba16f.
- **Self-check (runtime):** Request a light probe with srgba8 and with rgba16f, and record acceptance and preferredReflectionFormat. Pass when: The probe is created with an accepted format, and unsupported formats fall back to srgba8.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-58-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-58-troubleshooting)
- **Sources:** [1](https://www.w3.org/TR/webxr-lighting-estimation-1/)
- **Attribution:** W3C specification, W3C Document License; content paraphrased
