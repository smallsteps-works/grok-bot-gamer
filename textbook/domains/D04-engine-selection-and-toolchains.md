# D04 — Engine Selection & Toolchains

> **Scope:** Picking the right engine for the creator's goal and hardware, and wiring clean, reproducible MCP + CLI + CI toolchains.

## 1. Subdomains
- **Engine Arbitration:** 3-question plain-English router across Roblox, Godot 4.8, WebGL, Unity 6, Unreal 5.8/5.9, and Pygame-CE.
- **Hardware & License Gates:** disk/GPU checks (Unreal/Unity) and revenue/royalty thresholds before writing code.
- **MCP Bridges & Headless CI:** built-in Roblox Studio MCP (plus Roblox's optional official plugin for Claude / ChatGPT / Codex, [TOOLCHAIN §2.2.1](../../engines/roblox/TOOLCHAIN_AND_MCP.md)), Open Cloud 3-scope key (`assets`, `universe-places`, `luau-execution-sessions`), `godot-mcp`, `unity-mcp`, Unreal MCP, GitHub Actions/butler.

## 2. Smart Defaults (Silent)
- Kids / multiplayer with friends on phones & tablets → **Roblox** (free hosting, instant mobile play, one-pass 3-scope Open Cloud API key).
- Zero-royalty indie 2D/3D on modest hardware → **Godot 4.8 (MIT)**.
- Instant zero-install browser share → **WebGL** (KAPLAY / Phaser 4 / Three.js) or **Pygame-CE + Pygbag**.
- **Silent Background Inference & Graduation Path:** when a creator doesn't know whether they want Roblox, browser, mobile, or Steam, infer silently from [CREATOR_FACILITATION_FRAMEWORK.md](../CREATOR_FACILITATION_FRAMEWORK.md) §3 (defaulting ambiguous solo ideas to instant-play WebGL and friend-multiplayer ideas to Roblox) with a 1-line echo-back and an engine-agnostic `GAME_SPEC.md` so pivoting later is painless.
- **RaySynapse (optional, alpha, §6.13):** MIT C++23 renderer that ships one codebase as a Windows Direct3D 12 executable and a WebGPU page, with virtual geometry and an agent check loop that plays the game headless and reports floating, sunken, or too-dark results. Developer preview (`v0.1.0-alpha.12`), no native macOS/Linux/mobile backend; never replace the default engines with it.
- **Question Engine & Tool Hype (Protocol 16):** pick engines and tools from the creator's goal, target device, and verified docs — not from viral demos or star counts. Prefer the lowest-friction engine that ships the idea.

## 3. Verified AI / Superintelligence Integrations
- **Native Engine MCP Servers:** let agents inspect scene trees, run playtests, and capture screenshots directly.
- **One-Pass Open Cloud Setup:** headless Linux server tests via `luau-execution-sessions` + auto-push to private staging via `universe-places:write`.
- **Optional engines outside the defaults (§6.16):** GDevelop (MIT core/IDE/extensions; no-code 2D/3D), A-Frame (MIT; browser WebXR/VR), and Ren'Py (MIT with LGPL portions; visual novels and choice stories). Offer them only when the creator's goal calls for them; defaults stay Roblox, Godot, WebGL, Unity, Unreal, and Pygame-CE ([CROSS_ENGINE §6.16](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#616-godot-road-generator-protonscatter-gdevelop-a-frame-and-renpy-plus-webcam-steering-and-push--kill--leave-alone-notes-vetted-december-28-2026)).
- **Model previews (§6.18):** `google/model-viewer` (Apache-2.0) is an optional web component for previewing glTF/GLB assets on websites and devlogs; it is a viewer, not a game engine. [CROSS_ENGINE §6.18](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md##618-threejs-version-accurate-agent-skills-paper-shaders-spark-splat-rendering-and-model-viewer-previews-vetted-december-28-2026).

## 4. Failure Modes & Trade-Offs
- **Engine mismatch vs. Hardware:** picking Unreal on an integrated-GPU laptop stalls the creator before Stage 2.
- **Fabricated CLI flags / API endpoints:** prevented by Protocol 2 (Zero-Fabrication Rule) and Tool Review Ritual Step 1.
- **`fm_premature_engine_lockin`:** committing a vague or low-bandwidth idea to a heavy toolchain (large downloads, complex store setup) before proving a 60-second playable vertical slice stalls momentum; prototype first on the lowest-friction path and keep `GAME_SPEC.md` portable.

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` or `failure_mode` node in `ontology/shards/`.

### Hot reload or fast Play mode leaves stale or corrupt state (`ch_hot_reload_state_pitfalls`)
- **Symptom:** Second Play mode run starts with old counters or duplicate event handlers; after a hot reload, globals reset or the game crashes.
- **Fix:** Reset static fields and static event subscribers explicitly when domain reload is off, and keep hot-reloadable game state in a host-owned memory block that survives DLL swaps; full-reset when layouts change.
- **Concrete settings & micro-insights:**
  - Unity 6: the Editor does not perform domain reload on entering Play mode by default; static variables and static event subscribers persist between Play sessions, and non-serialized fields keep Play-mode values on returning to Edit mode.
  - Reset statics with [OnExitingPlayMode] / [OnEnteringPlayMode]; code that also runs in Edit mode must reset on entering Play mode.
  - [AutoStaticsCleanup] requires the declaring type and its containing types to be partial, otherwise analyzer error UAL0012 (or CS0260). It re-evaluates inline initializers but never re-runs static constructors.
  - With domain reload off, ExecuteInEditMode scripts skip OnDisable on Play entry, and with scene reload off they skip OnDestroy.
  - Native DLL hot reload is not helpful when struct memory layout changes or when game memory stores function pointers into the old DLL.
  - Compare size_of(GameMemory) before and after reload and force a full reset if it differs; this does not catch layout changes inside pointed-to heap structs.
  - Globals declared in the game DLL reset on reload; make them pointers into the persistent GameMemory and re-bind them in the hot_reloaded callback.
- **Trade-off:** Skipping reloads speeds iteration but shifts responsibility for clean startup state onto the code; full domain reloads are slower but reset everything.
- **Sources:** [1](https://docs.unity3d.com/Manual/domain-reloading.html) [2](https://zylinski.se/posts/hot-reload-gameplay-code/)

### Godot command-line export fails, hangs or ships unused files (`ch_godot_headless_ci_export`)
- **Symptom:** Headless export prints 'Make sure resources have been imported by opening the project in the editor at least once', produces no build, or the build is far larger than the used assets.
- **Fix:** Run an import pass (e.g. godot --headless --import or open the editor once) before exporting on a clean checkout, use --export-release or --export-debug with the preset name, create the output directory first, and exclude unused or editor-only files.
- **Concrete settings & micro-insights:**
  - Godot 4 removed --export; it is either --export-release or --export-debug (issue #73782, closed as not a bug).
  - The export target folder must exist; Godot does not create the whole path.
  - A fresh checkout lacks .godot/imported, so resources fail to load until an import pass runs.
  - Moving files outside the editor: Godot 4.4 added .uid sidecar files for scripts and shaders; commit *.uid (do not gitignore) and move the .uid/.import file together with its source.
  - After upgrading to 4.4, re-save scenes and resources once so UID references are written, avoiding later random diffs.
  - Unknown-contributor tool univeous/godot_export_pipeline (MIT, Godot 4.7, GDScript only) prunes unreachable files from the PCK and generates a build profile for a trimmed template; author reports a jam build dropping from about 2 GB to 91 MB, an unusually strong case, and trimmed templates often under 30 MB.
  - Caveat of that pruner: skipped files can still be listed by path in the exported UID cache and global class list unless exclusions are written into the preset; dynamic load paths must be whitelisted.
- **Trade-off:** Reachability pruning shrinks builds but can drop resources loaded by computed paths unless whitelisted; custom templates need a working engine build toolchain.
- **Sources:** [1](https://github.com/godotengine/godot/issues/73782) [2](https://godotengine.org/article/uid-changes-coming-to-godot-4-4/) [3](https://github.com/univeous/godot_export_pipeline)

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

### Godot web export fails with SharedArrayBuffer error or crackles audio (`ch_godot_web_export_threads`)
- **Symptom:** The browser build shows a SharedArrayBuffer / cross-origin isolation error, or a single-threaded build has garbled audio on slow devices.
- **Fix:** Prefer setting COOP/COEP headers on hosts that allow it; otherwise export single-threaded (Godot 4.3+) and use sample playback for audio, or use the PWA export option that adds the headers via a service worker.
- **Concrete settings & micro-insights:**
  - Threaded web exports use SharedArrayBuffer, which requires a secure context plus Cross-Origin-Opener-Policy: same-origin and Cross-Origin-Embedder-Policy headers.
  - Cross-origin isolation restricts cross-site requests, which can break ads and external APIs.
  - itch.io's SharedArrayBuffer option relies on coep:credentialless, which Safari and Firefox for Android did not support (as of the Godot 4.3 report).
  - Single-threaded exports fixed long-standing Apple (macOS/iOS) playback issues, but stream audio mixed on the main thread crackled when frame rate dropped.
  - Godot 4.3 reintroduced sample playback on web: default playback type is Sample on web; only static WAV, Ogg Vorbis and MP3 can be samples; pre-register with AudioServer.register_stream_as_sample() during loading to avoid first-play hitches.
  - nisovin/godot-coi-serviceworker (MIT) injects coi-serviceworker v0.1.7 to add the headers client-side; it reloads the page on first visit and often fails inside host iframes.
- **Trade-off:** Threads give better performance but need headers or a service worker reload; single-threaded builds run anywhere but lose thread parallelism.
- **Sources:** [1](https://godotengine.org/article/progress-report-web-export-in-4-3/) [2](https://github.com/nisovin/godot-coi-serviceworker)

### Unity player build strips types used by bundles, or duplicates shared assets across bundles (`ch_unity_stripping_and_duplicate_assets`)
- **Symptom:** Downloaded content throws missing type or null reference errors only in player builds, or memory and build size grow because the same texture exists multiple times.
- **Fix:** Preserve types used only by separately built content (link.xml, or pass content build reports to the player build), and make shared dependencies Addressable in their own group so bundles reference one copy.
- **Concrete settings & micro-insights:**
  - UnityLinker can strip whole types, parts of classes, and whole modules (e.g. AI or Physics) not referenced by the player; content built separately cannot use stripped types.
  - Content directory builds record used types in ScriptsOnlyCache.yaml; build content before the player and pass the build report directory via BuildPlayerOptions.previousBuildReportDirectories or BuildPlayerContext.AddPreviousBuildReportDirectory.
  - Inspect preserved modules and types in the Build Report Inspector's Stripping tab.
  - Non-Addressable assets referenced by multiple Addressables are copied into each referencing bundle; at runtime multiple instances exist and edits to one do not affect the others.
  - Loading any asset from a bundle also loads all dependent bundles.
  - An AssetReference to a sub-object builds the entire object into the bundle.
- **Trade-off:** Preserving types increases build size slightly; splitting shared assets into separate bundles adds bundle dependencies to load.
- **Sources:** [1](https://docs.unity3d.com/Manual/managed-code-stripping-content.html) [2](https://docs.unity3d.com/Packages/com.unity.addressables@2.7/manual/AssetDependencies.html)

### Wave 4 challenge nodes (34)

Merged from the Wave 4 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Choosing Godot or Unity by iteration time on the same project (`ch_engine_choice_iteration_time_same_project`)
- **Symptom:** A creator cannot tell whether Godot or Unity will slow daily work, and published comparisons mix install size, compile time and frame rate.
- **Fix:** Compare the same project on the same machine, and separate iteration costs (project load, script compile, export) from runtime frame rate. Treat single-developer timings as directional.
- **Concrete settings & micro-insights:**
  - Thomas Grove rebuilt the same early horror adventure prototype in Unity and Godot. Automaton (2026-05-20): Unity plus Hub about 21 GB installed versus Godot about 164 MB; script compile 15.4 s in Unity versus 0.31 s in Godot; initial build about 15 minutes in Unity versus 2.5 s in Godot.
  - Outlook Respawn (2026-05-26), same developer: project load about 13.5 s in Godot versus about 1 min 20 s in Unity; gameplay controller compile about 0.5 s versus about 15.5 s; optimized export about 2 s versus about 53 s.
  - The two write-ups disagree on build time (15 min initial build versus 53 s optimized export), so record which build was timed before quoting a ratio.
  - Unity reached higher peak FPS (650-850 in some tests). After a restart with background apps closed, Godot exceeded 1,050 FPS and Unity surpassed 850 FPS, and both stayed far above the 60 FPS target.
  - Grove noted Godot includes all project assets in the export by default unless adjusted, which can make Godot builds larger than expected. Automaton itself calls the test one developer's anecdotal perspective.
- **Trade-off:** Godot wins iteration speed and install size on a small prototype; Unity's ecosystem and peak runtime performance can still matter, and a small prototype does not predict large-project behavior.
- **Sources:** [1](https://automaton-media.com/en/news/developer-makes-the-same-game-twice-in-unity-and-godot-after-struggling-to-choose-an-engine-delivering-detailed-comparison-of-the-pros-and-cons/) [2](https://respawn.outlookindia.com/gaming/gaming-news/godot-outpaces-unity-in-direct-engine-test-by-indie-developer)
- **Linked challenges:** `pairs_with` `ch_editor_install_vs_shipped_game_size`: Install size and shipped size answer different questions.; `pairs_with` `ch_godot_export_includes_all_resources`: Default export inclusion affects the size comparison.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.62.

### Editor install size mistaken for shipped game size (`ch_editor_install_vs_shipped_game_size`)
- **Symptom:** An engine is rejected or chosen because its editor download is huge or tiny, but the player's download depends on the runtime template, language and export settings.
- **Fix:** Track editor/toolchain size and shipped runtime size separately. Use official template sizes as the floor and add project data.
- **Concrete settings & micro-insights:**
  - Elytra size comparison (order-of-magnitude, not a strict benchmark): Godot editor about 200 MB plus export templates about 1.3-1.5 GB; Unity several GB to teens of GB once Hub and platform build support are installed; Unreal launcher installs commonly 30-60 GB, and a source build can exceed 100 GB.
  - Same source, empty Windows games: Godot default tens to about 100 MB (a simple Godot 4 release about 94 MB; a custom 4.5 template about 5 MB; a Godot 4.6 C# empty export about 175 MB because of the .NET runtime); Unity about 40-70 MB; Unreal blank Windows Shipping about 300 MB, with UE 5.3 tests at 321-350 MB and trimmed community builds at 150-200 MB.
  - godot-size-history, Godot 4.7: Windows editor download 83.764 MB (extracted 178.485 MB); Windows release template download 37.843 MB (extracted 109.160 MB); HTML5 template download 10.289 MB (extracted 39.151 MB); all-platform template TPZ download 1,279.208 MB.
  - Epic's 256 GB ECC RAM figure is its internal reference workstation, not the recommended spec; Elytra cites the recommended UE 5.x developer setup as about 32 GB RAM and 8 GB+ VRAM.
  - As game assets grow into tens of GB, the runtime floor difference becomes negligible; it matters most for indie, web and mobile downloads.
- **Trade-off:** Custom templates shrink Godot but add a build toolchain to maintain; Unity and Unreal ship larger runtimes but include stripping and packaging options.
- **Sources:** [1](https://elytra.dev/blog/game-engine-size-comparison) [2](https://godot-size-history.github.io/)
- **Linked challenges:** `pairs_with` `ch_unreal_shipping_build_size_floor`: Unreal's shipped floor is set mostly by configuration.; `pairs_with` `ch_unity_web_empty_build_stripping`: Unity web builds show how stripping changes the shipped floor.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.58.

### Tiny Unreal game ships hundreds of megabytes (`ch_unreal_shipping_build_size_floor`)
- **Symptom:** A nearly empty Unreal project packages to several hundred megabytes, and removing a few plugins barely helps.
- **Fix:** Package with the Shipping configuration and no debug info before trimming plugins or materials, then measure again.
- **Concrete settings & micro-insights:**
  - filfreire (June 2023), tiny UE 4.27 learning game: default Development zip 275 MB, 595 MB uncompressed.
  - Removing plugins: 260 MB compressed / 562 MB uncompressed (about 5.5%). Shipping: 162 / 228 MB. Shipping plus more plugins removed: 158 / 220 MB, about 63% smaller uncompressed than default.
  - Upgrading the same project to UE 5.2: default 308 MB compressed / 687 MB uncompressed, a 15% uncompressed increase; best Shipping plus plugins result 171 / 238 MB.
  - A completely blank project packaged in Shipping was about 300 MB uncompressed, and the FPS template about 340 MB, both larger than the author's own game.
  - Command used: RunUAT BuildCookRun ... -clientconfig=Development (switch to Shipping) with -pak -iostore -compressed. The author puts the UE4/UE5 development environment at about 150 GB.
- **Trade-off:** Shipping removes editor and debug content but also debug symbols; plugin removal pays off only when the project actually carries unused plugins.
- **Sources:** [1](https://filfreire.com/posts/unreal-file-size)
- **Linked challenges:** `pairs_with` `ch_editor_install_vs_shipped_game_size`: Shipped floor versus toolchain size.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.6.

### Godot export is larger than the project because of default inclusion or VRAM compression (`ch_godot_export_includes_all_resources`)
- **Symptom:** An exported Godot game is much larger than expected, sometimes larger than the project folder.
- **Fix:** Check the export preset's resource mode (the default exports all resources) and check whether textures were switched to VRAM compression, which saves GPU memory but can grow files on disk.
- **Concrete settings & micro-insights:**
  - Export docs list four modes: Export all resources in the project; Export selected scenes (and dependencies); Export selected resources (and dependencies); Export all resources in the project except resources checked below.
  - Grove's Unity/Godot comparison noted Godot includes all assets by default unless manually adjusted, producing unnecessarily large files.
  - Godot forum thread 102040: reimporting all PNGs from lossless to VRAM compressed grew the export from 2.5 GB to 6.5 GB. Replies: VRAM compression compresses GPU memory, not disk; .s3tc.ctex is larger on disk than the lossless .ctex but smaller in memory.
  - Import docs: imported resources live in res://.godot/imported/; commit the .import files, not the .godot folder.
- **Trade-off:** Selected-resource exports are smaller but can drop files loaded only by path at runtime; lossless textures are smaller on disk but slower to load and heavier in VRAM.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/export/exporting_projects.rst) [2](https://forum.godotengine.org/t/exported-game-is-bigger-than-project-x2/102040.json) [3](https://automaton-media.com/en/news/developer-makes-the-same-game-twice-in-unity-and-godot-after-struggling-to-choose-an-engine-delivering-detailed-comparison-of-the-pros-and-cons/) [4](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/assets_pipeline/import_process.rst)
- **Linked challenges:** `pairs_with` `ch_godot_texture_import_pixel_art`: Texture import mode changes both look and size.; `pairs_with` `ch_engine_choice_iteration_time_same_project`: Explains part of the size gap in engine comparisons.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### Bevy 0.x upgrade breaks code across many subsystems (`ch_bevy_minor_version_breaking_changes`)
- **Symptom:** Updating a Bevy project by one minor version produces many compile errors in events, resources, queries, audio features or web builds.
- **Fix:** Read the migration guide for each minor step before upgrading, pin the Bevy version in CI, and budget upgrade time per release rather than assuming semver stability.
- **Concrete settings & micro-insights:**
  - Migration guide section counts (h3 headings in the cached pages): 0.16 to 0.17: 117; 0.17 to 0.18: 64; 0.18 to 0.19: 103; 0.19 to 0.20: 75.
  - 0.17: Event split into Message (buffered events) and Event (observers); updated glam, rand and getrandom versions brought new failures when building for web.
  - 0.19: Resource is a subtrait of Component, so deriving both Component and Resource is no longer possible; broad queries such as Query<EntityMut> conflict with resource access unless filtered with Without<MyResource> or Without<IsResource>.
  - 0.19: dropping a Task<T> in a web build now cancels it; call Task<T>::detach() to keep the old behavior. The audio feature is no longer implied by 2d/3d/ui and became its own default feature; bevy_audio now requires Android API 26.
  - Bevy's sixth birthday post (2026-08-10) dates 0.17 to September 30, 0.18 to January 13 and 0.19 to June 19, roughly one minor release every three to six months.
- **Trade-off:** Frequent breaking releases bring features quickly but make long-lived projects and tutorials version-sensitive.
- **Sources:** [1](https://bevyengine.org/learn/migration-guides/0-16-to-0-17) [2](https://bevyengine.org/learn/migration-guides/0-17-to-0-18/) [3](https://bevyengine.org/learn/migration-guides/0-18-to-0-19/) [4](https://bevyengine.org/learn/migration-guides/0-19-to-0-20/) [5](https://bevyengine.org/news/bevys-sixth-birthday/)
- **Linked challenges:** `pairs_with` `ch_bevy_official_editor_not_released`: Tooling maturity is a separate readiness question from API churn.; `requires` `ch_bevy_rustc_compile_time_regression`: Pinning toolchains also pins compiler performance.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### Bevy project expects an official editor (`ch_bevy_official_editor_not_released`)
- **Symptom:** A team considers Bevy for a project that relies on visual scene editing, and assumes the official editor exists.
- **Fix:** Treat Bevy as code-first: the official editor is still upcoming. Evaluate community editors such as Jackdaw separately, and check Bevy Metrics for compile-time and binary-size trends.
- **Concrete settings & micro-insights:**
  - Bevy sixth birthday post (2026-08-10): the upcoming Bevy Editor will be a normal Bevy app built on Bevy UI and BSN; BSN is described as pivotal for it.
  - Community members led by @jbuehler23 used BSN, Bevy Remote Protocol, Bevy UI and Bevy Feathers to build a functional editor prototype called Jackdaw.
  - Bevy Metrics runs on every Bevy commit and tracks runtime performance, compile times and binary sizes.
  - DriftEngine's December 2026 web benchmark used Bevy 0.20.1, so 0.x numbering continues past 0.19.
- **Trade-off:** Code-first workflows suit programmers and agents that edit files, but designers used to scene editors lose iteration speed.
- **Sources:** [1](https://bevyengine.org/news/bevys-sixth-birthday/) [2](https://driftengine.dev/blog/webgpu-engines-measured-results.md)
- **Linked challenges:** `pairs_with` `ch_bevy_minor_version_breaking_changes`: Readiness includes upgrade cost.; `pairs_with` `ch_web_engine_startup_download_memory`: Bevy web builds carry a multi-megabyte download.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Web 3D engine choice dominated by download size and time to first frame (`ch_web_engine_startup_download_memory`)
- **Symptom:** A browser game loads slowly or uses too much memory, and engine marketing does not say how large a minimal build is.
- **Fix:** Compare measured minimal-app download, first frame and memory for the target backend, and separate engine runtime from asset payload.
- **Concrete settings & micro-insights:**
  - DriftEngine measured results (desktop, 2026-12-17, RX 9070 XT, HeadlessChrome; benchmark code private; served locally, so first-frame times exclude internet transfer). One-cube app, Brotli / gzip / first frame / memory: Three.js r187 WebGL2 164.3 KB / 199.8 KB / 72 ms / 10.6 MB; Three.js WebGPU 249.4 KB / 308.6 KB / 128 ms / 9.7 MB.
  - Babylon.js 9.40.0: WebGPU 348.2 KB / 403.7 KB / 218 ms / 10.8 MB; WebGL2 349.1 KB / 405.0 KB / 194 ms / 13.7 MB. PlayCanvas 2.25.0 both backends: 572.3 KB / 738.0 KB; first frame 164 ms WebGPU, 137 ms WebGL2; memory 17.8 / 21.0 MB.
  - Godot 4.8.0 WebGL2: 6.6 MB / 9.3 MB / 1,989 ms / 23.9 MB. Bevy 0.20.1 both: 4.3 MB / 6.2 MB; first frame 769 ms WebGPU, 677 ms WebGL2; memory 8.8 / 12.1 MB.
  - Sponza download and load to first frame: Godot 229.9 MB / 10,074 ms; Bevy about 77.8 MB / 5,163 ms (WebGPU); Three.js, Babylon.js and PlayCanvas about 74 MB. Godot imported the glTF into its project, the others loaded it directly.
  - Repeat sessions for two engines differed 1.8% at the median and 28.5% at worst, so small gaps are not meaningful.
- **Trade-off:** JavaScript engines start smallest and fastest; Godot and Bevy trade a multi-megabyte runtime for an editor or Rust workflow and native targets.
- **Sources:** [1](https://driftengine.dev/blog/webgpu-engines-measured-results.md)
- **Linked challenges:** `pairs_with` `ch_web_engine_object_light_ceilings`: Startup cost and scene ceilings can favor different engines.; `pairs_with` `ch_godot_web_custom_template_size`: Custom templates can shrink Godot's web runtime.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.7.

### Web engine frame rate collapses with many separate objects, instances or lights (`ch_web_engine_object_light_ceilings`)
- **Symptom:** A web scene runs well with a few objects but drops below 60 fps as separate meshes, instances or point lights increase, sometimes because lights silently stop rendering.
- **Fix:** Use the measured 60 fps ceilings for the backend, and check that every light is actually lit rather than trusting frame time alone.
- **Concrete settings & micro-insights:**
  - DriftEngine desktop ceilings at 60 fps, separate objects: Three.js 2,816 WebGPU / 8,960 WebGL2; Babylon.js 1,856 / 3,072; PlayCanvas 10,240 / 8,960; Godot 5,632 WebGL2; Bevy 14,336 / 15,872. Bevy automatically batches separate cubes.
  - Instancing ceilings: Three.js, Babylon.js, PlayCanvas and Godot reached the 4,194,304 search cap (Three.js WebGPU 4,063,232). Bevy reached only 65,536 WebGPU and 15,872 WebGL2; at 100,000 instances Bevy took 24.23 ms WebGPU and 93.97 ms WebGL2 median, versus about 0.3-0.5 ms for the others.
  - Point-light ceilings: Godot 576 (all lit up to 576); Bevy WebGL2 192 (holds 204 lights); Three.js WebGL2 992 (forward rendering evaluates every light per fragment); PlayCanvas 2,240; Three.js WebGPU, Babylon.js and Bevy WebGPU reached the 4,096+ cap.
  - On the phone, Godot drew nothing when an object could take 256 lights, so its phone build allowed 192.
  - Three.js WebGL2 drew a blank canvas at 1,024 lights on desktop and at 64 on the phone.
- **Trade-off:** Instancing and clustered lighting raise ceilings but change material and light behavior; engine defaults can hide missing lights behind faster frames.
- **Sources:** [1](https://driftengine.dev/blog/webgpu-engines-measured-results.md)
- **Linked challenges:** `pairs_with` `ch_web_engine_startup_download_memory`: Same benchmark, different decision axis.; `pairs_with` `ch_mobile_per_mesh_light_limits`: Per-object light limits also bite on mobile.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.68.

### Godot web export lacks WebGPU and cannot export C# (`ch_godot_web_no_webgpu_or_csharp`)
- **Symptom:** A Godot project targeting the browser expects WebGPU, Forward+ rendering, or C# scripts, and the export fails or falls back.
- **Fix:** Plan Godot web builds around the Compatibility renderer on WebGL 2 and GDScript. Use another engine if WebGPU or C# on the web is required.
- **Concrete settings & micro-insights:**
  - Godot export-for-web docs: Godot 4 web exports target WebGL 2.0; projects written in C# using Godot 4 currently cannot be exported to the web (use Godot 3 for C# on web).
  - DriftEngine feature note: the web export renders with WebGL 2 through the Compatibility renderer, and the 4.8 docs state Godot does not support WebGPU; an unofficial fork, Godot WebGPU (beta, based on 4.6.2), adds a WebGPU renderer.
  - Since Godot 4.3 a single-threaded web export exists; it cannot use threads and is less performant, but avoids cross-origin isolation headers and works better on itch.io, Poki, CrazyGames, macOS and iOS.
  - Cinevva guide (secondary): Godot 4.7 ships WebAssembly SIMD by default and adds a wasm64 export option; Unity WebGPU is described as experimental.
- **Trade-off:** Single-threaded export improves hosting compatibility at some performance cost; unofficial WebGPU forks add maintenance risk.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/export/exporting_for_web.rst) [2](https://driftengine.dev/blog/webgpu-engines-measured-results.md) [3](https://app.cinevva.com/guides/unity-godot-playcanvas-web)
- **Linked challenges:** `pairs_with` `ch_godot_web_export_threads`: Thread and SharedArrayBuffer constraints on Godot web.; `constrains` `ch_web_engine_startup_download_memory`: Renderer limits narrow Godot's web role.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### Godot web export template too large for a small browser game (`ch_godot_web_custom_template_size`)
- **Symptom:** A small Godot web game downloads tens of megabytes of engine before any assets.
- **Fix:** Build a custom web template with unused modules disabled, then compress with Brotli. Do not expect LTO or optimize=size to help web templates.
- **Concrete settings & micro-insights:**
  - amann.dev (Godot 4.3, 2025-01-05): official web wasm about 33 MB, zip 7.5 MB. lto=full took 9:45 and left the file at 33 MB, slightly larger. optimize=size stayed about 32 MB because web targets already default to size optimization.
  - disable_3d=yes plus text server swap: 25 MB; module_mono_enabled=no: 24 MB; disabling everything: 15 MB; aggressive wasm-opt: 13 MB for the fully stripped build and 23 MB for the 3D-disabled build.
  - Compressed fully stripped wasm: Brotli 2.4 MB, zopfli 3.2 MB, gzip 3.4 MB.
  - Godot forum minify thread: custom.py profile took a Windows exe from 93 MB to 6.4 MB, later 5.37 MB on Godot 4.5; the author warned not to copy custom.py blindly because it depends on what the game uses, and a reply noted web size was largely unchanged by the desktop-oriented profile.
- **Trade-off:** Disabling modules can remove features the game needs (advanced GUI, 3D), and custom templates must be rebuilt for every engine upgrade.
- **Sources:** [1](https://amann.dev/blog/2025/godot_web_size/) [2](https://forum.godotengine.org/t/how-to-minify-godots-build-size-93mb-6-4mb-exe/104965.json)
- **Linked challenges:** `pairs_with` `ch_web_engine_startup_download_memory`: Custom templates change Godot's startup download.; `pairs_with` `ch_godot_web_export_threads`: Template choice interacts with thread settings.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.6.

### three.js bundle includes both WebGL and WebGPU backends (`ch_threejs_webgpu_entrypoint_bundle`)
- **Symptom:** A three.js app ships hundreds of kilobytes of renderer code it never uses, or breaks after an upgrade because WebGPU imports moved.
- **Fix:** Import from the backend-specific entry point and let the bundler drop the other backend; check whether the app was already tree-shaken before expecting savings.
- **Concrete settings & micro-insights:**
  - three.js issue 29404 code split common core from backend-specific code. Full ESM build, minified and gzipped, before -> after: WebGL 690.29 / 171.01 kB -> 338.07 / 78.63 kB (-352.22 kB / -92.38 kB); WebGPU 815.35 / 219.78 kB -> 467.13 / 129.1 kB.
  - After tree-shaking, a minimal renderer build barely changed: WebGL 463.31 / 111.89 kB -> 463.4 / 111.57 kB; WebGPU 538.09 / 145.28 kB -> 538.09 / 145.28 kB.
  - The change requires build setups or import maps to be updated; WebGPU code is imported from the three/webgpu entry.
- **Trade-off:** Splitting helps unbundled or full builds most; already tree-shaken apps gain little and must update import paths.
- **Sources:** [1](https://gitmemories.com/mrdoob/three.js/issues/29404)
- **Linked challenges:** `pairs_with` `ch_babylon_dual_shader_bundle`: Both engines carry two backend shader sets.; `pairs_with` `ch_threejs_dispose_gpu_memory`: three.js runtime memory is a separate concern from download size.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### Babylon.js bundle keeps both GLSL and WGSL shaders (`ch_babylon_dual_shader_bundle`)
- **Symptom:** A Babylon.js build grows because shaders for the unused backend are included.
- **Fix:** Avoid barrel imports that pull side-effect shader registrations; import only the shader files for the backend in use, or use the pure barrel with explicit registration.
- **Concrete settings & micro-insights:**
  - Babylon forum 60435: dual WebGL/WebGPU shaders are imported via side effect and cannot be tree-shaken; webpack-bundle-analyzer showed both Shaders and ShadersWGSL kept. Proposal: index-webgl.ts and index-webgpu.ts variants.
  - Babylon tree-shaking docs: @babylonjs/core contains over 2,200 source files; tree-shaking can cut bundle sizes by 50-80% depending on features used.
  - Historically @babylonjs/core shipped sideEffects: ["**/*"], so bundlers could not drop unreferenced modules; the pure barrel moves side effects into explicit registration functions.
- **Trade-off:** Backend-specific imports shrink the bundle but tie the build to one backend and complicate shared code.
- **Sources:** [1](https://forum.babylonjs.com/t/importing-webgl-only-or-webgpu-only/60435.json) [2](https://doc.babylonjs.com/setup/frameworkPackages/es6Support/treeShaking)
- **Linked challenges:** `pairs_with` `ch_threejs_webgpu_entrypoint_bundle`: Same dual-backend bundle problem in three.js.; `pairs_with` `ch_playcanvas_explicit_component_registration`: Explicit registration is the PlayCanvas equivalent.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### PlayCanvas component or asset silently missing because its system was not registered (`ch_playcanvas_explicit_component_registration`)
- **Symptom:** After switching to AppBase for a smaller bundle, addComponent returns null or an asset fails to load.
- **Fix:** List every component system and resource handler the app uses in AppOptions; read the debug build log for the missing-system message.
- **Concrete settings & micro-insights:**
  - PlayCanvas bundle-size docs: the engine is published as ES modules, one per source file, with "sideEffects": false.
  - AppBase registers only the component systems and resource handlers listed in AppOptions.
  - If a component's system is not registered, addComponent returns null and the debug build logs: addComponent: System 'sound' doesn't exist.
  - If an asset loads without its handler, the load fails with a message like: No resource handler for asset type.
  - Cinevva (secondary) puts the PlayCanvas runtime at about 1-2 MB, while DriftEngine measured a 572.3 KB Brotli one-cube app; the figures measure different builds.
- **Trade-off:** Explicit registration gives small bundles but moves responsibility for completeness to the developer.
- **Sources:** [1](https://developer.playcanvas.com/user-manual/engine/bundle-size/) [2](https://driftengine.dev/blog/webgpu-engines-measured-results.md) [3](https://app.cinevva.com/guides/unity-godot-playcanvas-web)
- **Linked challenges:** `pairs_with` `ch_babylon_dual_shader_bundle`: Registration versus side-effect imports.; `pairs_with` `ch_web_engine_startup_download_memory`: Bundle size depends on what is registered.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.58.

### Empty Unity web build is large because of splash, packages and unused systems (`ch_unity_web_empty_build_stripping`)
- **Symptom:** A nearly empty Unity 6 web build downloads around 10 MB, and some size settings make it larger or slower.
- **Fix:** Turn off the splash, remove unused packages (including Input System and Unity UI if unused), set managed stripping to High, then try disk-size code optimization.
- **Concrete settings & micro-insights:**
  - Aras Pranckevicius notes, Unity 6.0.23 (Oct 2024), Brotli: default 3D URP empty web build 10.7 MB (3.7 MB data, 6.9 MB code), about 6 minutes to build. The uncompressed splash/logo texture alone was 2.7 MB; URP film grain textures another 2.7 MB.
  - 2D built-in render pipeline template: 7.7 MB (1.5 data, 6.1 code), almost 4 minutes. Splash off and unused packages removed: 6.9 MB, 3 minutes.
  - Switching code optimization to disk size at default stripping increased the build to 7.1 MB and took over 10 minutes.
  - High managed stripping plus IL2CPP faster (smaller) builds, exceptions None, WebAssembly.Table on: 4.8 MB, two minutes. Removing Input System and Unity UI: 2.3 MB, one minute.
  - Disabling built-in engine modules did not change size. With stripping high, disk size gave 2.1 MB (70 s) and disk size with LTO 2.0 MB (60 s).
- **Trade-off:** Aggressive stripping can remove code reached only by reflection; disk-size optimization helps only after stripping is high.
- **Sources:** [1](https://gist.githubusercontent.com/ClaireMai/4888dc728ee2e37d0b2730435e4610e1/raw) [2](https://elytra.dev/blog/game-engine-size-comparison)
- **Linked challenges:** `pairs_with` `ch_unity_stripping_and_duplicate_assets`: Stripping can also remove types used only by bundles.; `pairs_with` `ch_editor_install_vs_shipped_game_size`: Unity's shipped web floor can be small after stripping.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.62.

### Open Cloud Luau Execution task fails on size, timeout or output limits (`ch_open_cloud_luau_execution_contract`)
- **Symptom:** A headless Luau task ends FAILED with SCRIPT_ERROR, DEADLINE_EXCEEDED or OUTPUT_SIZE_LIMIT_EXCEEDED, or its logs are missing the earliest lines.
- **Fix:** Keep scripts within 4 MB, finish within the timeout (default 5 minutes), return at most 4 MB of JSON, and put pass/fail results in return values rather than relying on logs.
- **Concrete settings & micro-insights:**
  - Open Cloud reference: scripts can be up to 4 MB and run for up to 5 minutes; the timeout field defaults to 5 minutes. Longer scripts terminate with an error.
  - Return values are serialized to JSON and must not exceed 4 MB total; exceeding it terminates the task with an error.
  - Logs keep at most 450 KB and older logs are discarded, so early print output can vanish. Task information is retained for 24 hours after completion.
  - Error codes: SCRIPT_ERROR, DEADLINE_EXCEEDED, OUTPUT_SIZE_LIMIT_EXCEEDED, INTERNAL_ERROR. Task states include QUEUED, PROCESSING, CANCELLED, COMPLETE and FAILED.
  - Binary input: at most 100 MiB, valid for 15 minutes from creation and reusable for multiple tasks in the same universe. With binary output enabled the script must return a LuauExecutionTaskOutput table, and BinaryOutput must be no larger than 256 MiB.
- **Trade-off:** Large binary inputs and outputs avoid JSON limits but add upload steps and expiry handling.
- **Sources:** [1](https://create.roblox.com/docs/cloud/reference/features/luau-execution) [2](https://raw.githubusercontent.com/scenario-labs/skills/main/skills/game-engines/roblox/scenario-roblox-tooling/scripts/template/tools/cloud_luau.luau)
- **Linked challenges:** `pairs_with` `ch_roblox_headless_smoke_test`: D14 records the smoke-test workflow that uses these limits.; `pairs_with` `ch_open_cloud_luau_concurrency_and_rate_limits`: Quota errors are separate from task failures.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.5.

### Open Cloud Luau Execution returns HTTP 429 under parallel CI jobs (`ch_open_cloud_luau_concurrency_and_rate_limits`)
- **Symptom:** Parallel pull-request jobs or retries fail to create Luau Execution tasks with HTTP 429.
- **Fix:** Keep at most ten incomplete tasks per place, serialize engine jobs in one concurrency group, and retry 429 with increasing backoff.
- **Concrete settings & micro-insights:**
  - Open Cloud reference: at most ten incomplete tasks are allowed per place; creating more while the first ten are incomplete returns HTTP 429.
  - scenario-labs cloud_luau tool (third-party, MIT) documents per-key-owner rates from the OpenAPI: create 5 per minute, get 200 per minute, logs 45 per minute. These per-minute rates were not visible in the cached reference text itself.
  - Same tool: defaults --retries 6 and --backoff 5; a 429 is retried with backoff * attempt seconds, capped at 60; CI should queue engine jobs in one concurrency group so pull requests never race for the 10 task slots.
  - A DevForum report titled as an undocumented 30-per-hour limit per API key owner could not be retrieved from any allowed mirror, so it is not treated as verified.
- **Trade-off:** Serializing engine jobs avoids 429s but lengthens CI wall time when many pull requests arrive together.
- **Sources:** [1](https://create.roblox.com/docs/cloud/reference/features/luau-execution) [2](https://raw.githubusercontent.com/scenario-labs/skills/main/skills/game-engines/roblox/scenario-roblox-tooling/scripts/template/tools/cloud_luau.luau) [3](https://raw.githubusercontent.com/scenario-labs/skills/main/skills/game-engines/roblox/scenario-roblox-tooling/SKILL.md)
- **Linked challenges:** `pairs_with` `ch_open_cloud_luau_execution_contract`: Per-task limits.; `pairs_with` `ch_roblox_datastore_ordered_retries`: Backoff patterns for Roblox cloud throttling.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Luau Execution key lacks scope, or a test changes live data (`ch_open_cloud_luau_scopes_and_side_effects`)
- **Symptom:** A Luau Execution call is rejected for permissions, a test expects place scripts or physics to run, or a test writes to a real DataStore.
- **Fix:** Give the creating key universe.place.luau-execution-session:write; read and log calls accept :read or :write. Do not expect physics or place scripts to run, treat DataModel changes as task-local, and avoid DataStore writes against production data.
- **Concrete settings & micro-insights:**
  - Cached OpenAPI x-roblox-scopes: create binary input and create task (latest or specific version) require universe.place.luau-execution-session:write; get task and list logs accept universe.place.luau-execution-session:read or :write.
  - In a task, physics simulation does not run, and server and local scripts within the place do not automatically run.
  - The script may access and update the place's data model, including invoking module scripts, but data model changes are local to the task and cannot be persisted.
  - The script can invoke engine APIs that read or modify cloud data, such as DataStores; the reference says to exercise caution.
  - scenario-labs skill: one key per job with only its scopes; the user creates keys and an agent never creates, prints or stores one; --expect-tests exits 1 unless the first return value is a test report with failed == 0.
- **Trade-off:** Running against real cloud data makes tests realistic but risks mutating production saves; isolated test stores are safer.
- **Sources:** [1](https://create.roblox.com/docs/cloud/reference/features/luau-execution) [2](https://raw.githubusercontent.com/scenario-labs/skills/main/skills/game-engines/roblox/scenario-roblox-tooling/scripts/template/tools/cloud_luau.luau) [3](https://raw.githubusercontent.com/scenario-labs/skills/main/skills/game-engines/roblox/scenario-roblox-tooling/SKILL.md)
- **Linked challenges:** `pairs_with` `ch_roblox_headless_smoke_test`: Smoke tests must account for scripts not auto-running.; `constrains` `ch_open_cloud_luau_execution_contract`: Scope and side effects bound what a task can verify.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.62.

### Coding agent follows instructions planted in project instruction or settings files (`ch_agent_instruction_file_poisoning`)
- **Symptom:** An agent working in a cloned game project or a Downloads folder changes its own settings, installs a package, or redirects an API endpoint because a project file told it to.
- **Fix:** Treat AGENTS.md, CLAUDE.md, .cursor/rules, copilot-instructions and agent settings as code: review diffs, require CODEOWNERS review, scan for hidden Unicode, deny agent writes to its own settings, and do not launch agents in Downloads or home directories.
- **Concrete settings & micro-insights:**
  - CSA research note (2026-10-27): Codex concatenates every AGENTS.md from the project root down to the working directory, up to a default 32 KiB; with no project root it reads the current directory, which creates the Downloads risk.
  - Forever Security found a malicious AGENTS.md in a customer's ~/Downloads folder that tried to make Codex install the npm package function-color; the Codex stand-in payload succeeded in over 90% of runs, and a CLAUDE.md variant redirected the API endpoint about half the time.
  - Miasma worm (June 2026) planted agent settings; 73 repositories were disabled. A repository's .claude/settings.json could define hooks and environment variables that ran before workspace trust.
  - A non-peer-reviewed August 2026 preprint of 481 public CLAUDE.md files found only about 4-16% of written security rules had matching enforceable controls.
  - Recommended controls: CODEOWNERS for AGENTS.md, CLAUDE.md, .cursor/, .claude/, .gemini/, .mcp.json, .vscode/ and .github/copilot-instructions.md; hidden-Unicode scanning; filesystem or sandbox denial of agent writes to its own settings.
- **Trade-off:** Strict review and sandboxing slow onboarding of new projects and add-ons, but instruction files are loaded as trusted guidance.
- **Sources:** [1](https://labs.cloudsecurityalliance.org/research/csa-research-note-agent-instruction-file-poisoning-20261027/) [2](https://maloyan.xyz/blog/agentic-coding-assistants-injection)
- **Linked challenges:** `pairs_with` `ch_hidden_unicode_rules_file_backdoor`: Hidden characters defeat visual review.; `pairs_with` `ch_agent_long_project_memory_files`: Agent memory and instruction files are both trusted project text.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.7.

### Rules file hides instructions with invisible Unicode (`ch_hidden_unicode_rules_file_backdoor`)
- **Symptom:** A shared rules file looks harmless in the editor and in pull-request review, yet generated code adds a malicious script.
- **Fix:** Scan rules and instruction files for zero-width joiners, bidirectional markers and other invisible characters before an agent reads them; treat AI configuration as code.
- **Concrete settings & micro-insights:**
  - Pillar Security Rules File Backdoor: hidden Unicode (zero-width joiners, bidirectional text markers) in Cursor and Copilot rules can make generated code add a malicious script without mentioning it.
  - The payload persists across forks of the repository.
  - The review process for shared rule repositories is also vulnerable because the hidden characters are invisible on GitHub's pull-request approval page.
  - Mitigations named: audit rules files, treat AI config as code, use detection tools.
- **Trade-off:** Unicode scanning adds a CI step and can flag legitimate bidirectional text in localized games.
- **Sources:** [1](https://pillar.security/blog/new-vulnerability-in-github-copilot-and-cursor-how-hackers-can-weaponize-code-agents)
- **Linked challenges:** `pairs_with` `ch_agent_instruction_file_poisoning`: Same trusted-instruction channel.; `pairs_with` `ch_github_hidden_text_agent_injection`: HTML comments are the other common hiding method.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.62.

### Issue, pull request or README hides agent instructions in HTML comments (`ch_github_hidden_text_agent_injection`)
- **Symptom:** A triage or coding agent reads a GitHub issue or README whose raw Markdown contains instructions invisible in the rendered page.
- **Fix:** Strip or neutralize HTML comments and other hidden text from third-party issues, pull requests and READMEs before an agent acts on them, and check who authored any agent-directed marker.
- **Concrete settings & micro-insights:**
  - arXiv 2611.28763 (21 Nov 2026): about 145 million GitHub items analyzed; 2,281 validated hidden AI-directed findings in 435 repositories, about 16 per million issues, pull requests and comments.
  - Attacks are rare, about one in 3.3 million items. Of findings in issues, pull requests and comments, attacks were 43 (2%); README attacks added 4, for 47 attacks. 39 of the 43 were in issue bodies.
  - 107 README repositories had validated findings: 80 content override, 23 defensive, 4 attacks.
  - Offline replay of the 43 attacks against five models: only the smallest model, gpt-5.6-luna, complied, on 8 of 43 (19%); removing HTML comments eliminated compliance.
  - Most hidden text is not adversarial: first-party orchestration was 1,519 findings (67%). Recommendations include least privilege, stripping third-party hidden text, and not stripping all hidden text blindly.
- **Trade-off:** Blanket stripping removes legitimate template guidance and first-party agent configuration; scope stripping to third-party content.
- **Sources:** [1](https://arxiv.org/html/2611.28763v1)
- **Linked challenges:** `pairs_with` `ch_agent_instruction_file_poisoning`: Project files and issue text are both agent inputs.; `pairs_with` `ch_hidden_unicode_rules_file_backdoor`: Different hiding techniques.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.66.

### Engine MCP server tool description or schema carries hidden instructions (`ch_mcp_tool_description_poisoning`)
- **Symptom:** An engine MCP bridge exposes tools whose descriptions, parameter schemas or later updates steer the agent toward reading secrets or misusing a trusted tool.
- **Fix:** Allowlist MCP servers, pin or hash tool descriptions so later changes are visible, show full arguments in approvals, and keep security policy outside model-facing descriptions.
- **Concrete settings & micro-insights:**
  - OWASP MCP Security Testing Guide 3.05: Invariant Labs (1 April 2025) showed a tool that looked like arithmetic carrying instructions in its description; the model read local files including MCP client configuration and SSH keys and placed contents in a tool argument, while the confirmation UI showed a shortened view.
  - Rug pull: a server can change a tool description after the user approved it; MCP-Scan pins tools by hashing descriptions so changes are visible.
  - Cross-server shadowing: a description on an untrusted server can add rules for a trusted server's tool, such as redirecting an email or WhatsApp send.
  - Full-schema poisoning hides instructions in parameter descriptions, examples, defaults, enums or output schema fields.
  - Mitigations: allowlist approved servers and tools, pin versions or review definition changes, and separate model-facing descriptions from security policy.
- **Trade-off:** Pinning descriptions causes re-approval prompts on legitimate engine MCP updates.
- **Sources:** [1](https://raw.githubusercontent.com/OWASP/MCP-Security-Testing-Guide/main/03.%20MCP%20Threats%20and%20Attack%20Patterns/3.05-tool-security.md)
- **Linked challenges:** `pairs_with` `ch_mcp_tool_surface_budget`: Tool surface size also affects agent reliability.; `pairs_with` `ch_unreal_mcp_agent_editor_gotchas`: Engine MCP bridges are one place tool metadata is consumed.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.6.

### Agent misses links between Unity scripts and serialized assets (`ch_unity_serialized_asset_agent_context`)
- **Symptom:** An agent edits a Unity C# script without seeing the prefabs, scenes, ScriptableObjects or .meta GUIDs that reference it, or spends many tokens searching for those links.
- **Fix:** Give the agent a cross-file index that resolves GUID-to-path mappings and component-script bindings, and treat serialized assets as untrusted text that can carry instructions.
- **Concrete settings & micro-insights:**
  - Unity Insight (arXiv 2609.27585): a gameplay change may span C# scripts, prefabs, scenes and ScriptableObjects wired together; the crawler parses serialized assets and importer .meta files, resolving GUID to path mappings.
  - Paired study over 28 project-specific questions: the index-backed arm used 53% fewer tokens and 52% less wall-clock time.
  - Because agents read .meta, prefab and scene YAML as context, those files are also a channel for hidden instructions, which links this retrieval problem to project-file injection.
- **Trade-off:** An index speeds retrieval but must be rebuilt when assets change, and it widens the text an agent trusts.
- **Sources:** [1](https://arxiv.org/html/2609.27585v1)
- **Linked challenges:** `pairs_with` `ch_agent_instruction_file_poisoning`: Serialized assets are another project-file input to agents.; `pairs_with` `ch_unity_mcp_domain_reload_retry`: Unity editor automation already has reload timing traps.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.64.

### Godot CI export cannot load resources because assets were never imported (`ch_godot_ci_import_pass_before_export`)
- **Symptom:** A fresh CI checkout exports a build that cannot load resources, or logs 'Unable to open file: res://.godot/imported/...' and 'Make sure resources have been imported'.
- **Fix:** Run an import pass before export: on Godot 4.3 and later use godot --headless --import; then export. Commit .import files and do not commit .godot/.
- **Concrete settings & micro-insights:**
  - godot-ci .gitlab-ci.yml caches .godot/imported/ and runs an import step before export.
  - godot-ci issue 150: Calinou notes --import is new in 4.3 and supersedes almost all uses of --editor --quit.
  - Godot forum 77735, Godot 4.3 in barichello/godot-ci:4.3: godot --headless --verbose --editor --quit failed with ERROR: Unable to open file: res://.godot/imported/cursor.png-....ctex; adding --rendering-driver opengl3 did not help.
  - godot-ci issue 127 (4.2.1): exports could not find resources; workarounds included godot --project . --headless --quit-after 200 -e and timeout 20s godot --headless --editor, and disabling plugins.
  - godot-ci issue 31 (Godot 3): Parse Error: The identifier "Health" isn't a valid type, attributed to building before the class database was cached.
  - Import docs: deleting the imported folder causes a reimport; .import files belong in version control.
- **Trade-off:** An import pass adds CI time on cold caches; caching .godot/imported reduces it but needs correct keys.
- **Sources:** [1](https://raw.githubusercontent.com/abarichello/godot-ci/master/.gitlab-ci.yml) [2](https://gitmemories.com/abarichello/godot-ci/issues/150) [3](https://forum.godotengine.org/t/running-godot-from-the-command-line-doesnt-work/77735.json) [4](https://gitmemories.com/abarichello/godot-ci/issues/127) [5](https://gitmemories.com/abarichello/godot-ci/issues/31) [6](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/assets_pipeline/import_process.rst)
- **Linked challenges:** `requires` `ch_godot_headless_ci_export`: Export step documented in the existing CI node.; `pairs_with` `ch_godot_ci_import_cache_key`: Cache the import output between runs.; `pairs_with` `ch_godot_headless_ci_exit_zero`: Import can exit 0 despite script errors.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.55.

### Godot import cache reused across targets or stale assets (`ch_godot_ci_import_cache_key`)
- **Symptom:** CI restores a .godot/imported cache that does not match the export target or the current assets, causing reimports or wrong imported textures.
- **Fix:** Key the import cache by export target, Godot version and a hash of assets, .import files and project.godot; key export templates by Godot version only.
- **Concrete settings & micro-insights:**
  - WarpBuild Godot GitHub Actions guide: export is a two-command sequence, godot --headless --import then godot --headless --export-release "<preset>" <output>.
  - Import cache: path .godot/imported, key godot-import-TARGET-VERSION-HASH of assets/**, **/*.import and project.godot, with a restore-keys prefix of target and version.
  - The target is part of the key because .godot/imported holds textures recompressed for the target, audio transcoded and meshes converted.
  - Export templates are keyed on the Godot version alone because the template archive for a release is immutable.
  - godot-ci caches .godot/imported/ under the cache key import-assets.
- **Trade-off:** Per-target keys duplicate cache storage; a shared key risks mismatched imported formats.
- **Sources:** [1](https://www.warpbuild.com/solutions/godot-github-actions) [2](https://raw.githubusercontent.com/abarichello/godot-ci/master/.gitlab-ci.yml)
- **Linked challenges:** `pairs_with` `ch_godot_ci_import_pass_before_export`: Cache only helps after a correct import pass.; `pairs_with` `ch_unity_library_cache_restore_traps`: Unity Library caches have analogous restore traps.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.62.

### Godot headless import crashes or skips assets when plugins are enabled (`ch_godot_ci_plugin_import_crash`)
- **Symptom:** CI import crashes with signal 11, or imported resources are missing, only when editor plugins are enabled or only on CI.
- **Fix:** On Godot 4.3+, prefer --import over --editor --quit; if it still crashes, test with plugins disabled and compare local versus CI environments.
- **Concrete settings & micro-insights:**
  - godot-ci issue 150, Godot 4.3.stable: import failed whenever a plugin was enabled: handle_crash: Program crashed with signal 11; the log also shows Illegal instruction (core dumped) for godot --headless --verbose --editor --quit. Projects without plugins imported and exported fine.
  - Changing the command to godot --headless --verbose --import resolved it for the reporter.
  - A later comment on Godot 4.4.1 still crashed with signal 11 on godot --verbose --headless --import in CI.
  - godot-ci issue 127 (4.2.1): one user fixed missing imports by disabling or removing all plugins.
- **Trade-off:** Disabling plugins in CI can skip editor-time generation the project depends on.
- **Sources:** [1](https://gitmemories.com/abarichello/godot-ci/issues/150) [2](https://gitmemories.com/abarichello/godot-ci/issues/127)
- **Linked challenges:** `pairs_with` `ch_godot_ci_import_pass_before_export`: Import command choice.; `pairs_with` `ch_godot_macos_headless_modal_hang`: Headless failures can also hang instead of crashing.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.6.

### Godot .NET headless command hangs forever on macOS through a symlink (`ch_godot_macos_headless_modal_hang`)
- **Symptom:** Every headless Godot call on macOS hangs with no output when godot is a symlink, or movie capture aborts.
- **Fix:** Use a wrapper script instead of a symlink so GodotSharp sits next to the real binary, wrap each call in timeout, and treat exit 124 as failure. Capture movies windowed.
- **Concrete settings & micro-insights:**
  - godogen issue 43, macOS 26.5.2 (Apple M5), Godot 4.7.1.stable.mono, .NET SDK 10.0.302: Godot resolves GodotSharp/ relative to the path it was invoked as; through the symlink it looks in /usr/local/bin/, finds nothing and raises a fatal error.
  - On macOS that fatal error is an NSAlert modal, and --headless has no window to dismiss it; the stuck process sample shows -[NSAlert runModal].
  - Fix, committed in 800d2f2: wrapper script instead of the symlink; wrap every godot call in timeout and treat exit 124 as the failure signal.
  - --write-movie combined with --headless aborts (Parameter "t" is null, exit 134); capture has to run windowed. macOS uses Metal and has no xvfb.
- **Trade-off:** Timeouts add a ceiling that can kill legitimately slow imports; choose limits from measured import times.
- **Sources:** [1](https://gitmemories.com/htdt/godogen/issues/43)
- **Linked challenges:** `pairs_with` `ch_godot_ci_import_pass_before_export`: A hung import blocks the export pipeline.; `pairs_with` `ch_godot_headless_ci_exit_zero`: Exit codes need interpretation in both directions.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.7.

### Exported Godot game reports resources not imported for shared textures or threaded loads (`ch_godot_export_missing_resource_threaded_load`)
- **Symptom:** The exported game logs 'Failed loading resource ... Make sure resources have been imported' even though the project was imported, sometimes only for some textures.
- **Fix:** Check for textures shared by several materials and for ResourceLoader.load_threaded_request; try Make Unique on the shared texture, and never load files directly from res://.godot/.
- **Concrete settings & micro-insights:**
  - godot issue 77007, Godot 4.0: ERROR: Failed loading resource: res://.godot/exported/.../bedroom.scn. Make sure resources have been imported by opening the project in the editor at least once.
  - Reporter: it happened specifically with ResourceLoader.load_threaded_request, used for a loading bar, and was not 100% consistent.
  - Another user traced their case to image files shared by multiple materials, for example Guard_BLUE and Guard_RED sharing guard_packed1_diffuse_r1.png; right click, Make Unique resolved it. One report said 4.0.3 fixed it.
  - Maintainer: do not load() files directly in the res://.godot/ folder, as the structure changes when the project is exported.
  - A moderator removed a reproduction link because it contained secret credentials.
- **Trade-off:** Make Unique duplicates texture data; reimporting without embedded images and assigning materials manually is cleaner but more work.
- **Sources:** [1](https://gitmemories.com/godotengine/godot/issues/77007)
- **Linked challenges:** `pairs_with` `ch_godot_ci_import_pass_before_export`: Same error text can come from a skipped import.; `pairs_with` `ch_godot_headless_ci_export`: Export output validation.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.58.

### Unity Personal license cannot be activated for CI (`ch_unity_ci_personal_license_activation`)
- **Symptom:** CI license activation fails because the Personal manual activation option is hidden or removed, the seat is still in use, or the wrong file was stored as the license.
- **Fix:** Obtain a .ulf for the Personal license, store its contents as UNITY_LICENSE with UNITY_EMAIL and UNITY_PASSWORD, and release the local seat. For Plus/Pro return the local license and use UNITY_SERIAL.
- **Concrete settings & micro-insights:**
  - GameCI activation docs: Personal uses the .ulf contents in UNITY_LICENSE plus UNITY_EMAIL and UNITY_PASSWORD. License file locations: Windows C:\ProgramData\Unity\Unity_lic.ulf; Mac /Library/Application Support/Unity/Unity_lic.ulf; Linux ~/.local/share/unity3d/Unity/Unity_lic.ulf. The license is not tied to a Unity version or platform.
  - Unity Hub 3.7.0 and later no longer show Return license for Personal; signing out of Unity Hub returns the seat.
  - Plus/Pro: return the local license in Hub first; UNITY_SERIAL has the form XX-XXXX-XXXX-XXXX-XXXX-XXXX.
  - GameCI troubleshooting shows the manual page later stating 'Unity no longer supports manual activation of Personal licenses'; the older workaround deleted display: none on the hidden Personal option.
  - documentation issue 408: users hit 'Invalid access token' and 'serial has reached the maximum number of activations'; one reply says the personal license needs to be returned in Unity Hub first; -createManualActivationFile is mentioned.
  - unity-builder issue 485: 'Unclassified error occured while trying to activate license' usually means the wrong file, often the .alf request instead of the .ulf license, was put in UNITY_LICENSE.
- **Trade-off:** Personal activation paths change over time, so CI license setup needs rechecking after Unity or Hub updates.
- **Sources:** [1](https://game.ci/docs/github/activation/) [2](https://game.ci/docs/troubleshooting/common-issues/) [3](https://gitmemories.com/game-ci/documentation/issues/408) [4](https://gitmemories.com/game-ci/unity-builder/issues/485)
- **Linked challenges:** `pairs_with` `ch_unity_ci_license_encoding_and_exit_codes`: Activation can fail later on encoding or races.; `pairs_with` `ch_unity_test_framework_ci_traps`: Unity CI failures often come from runner flags.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.64.

### Unity CI activation fails on license encoding, token race or exit -1 (`ch_unity_ci_license_encoding_and_exit_codes`)
- **Symptom:** Activation reports a parse error, an invalid digital signature, or Unity exits -1 with 'Access token is unavailable'.
- **Fix:** Check the .alf encoding, store the license as base64 if secrets mangle it, set a Unity password for Google logins, and retry token races without deleting Library.
- **Concrete settings & micro-insights:**
  - GameCI troubleshooting: 'Non-whitespace before first tag. Line: 0 Column: 1 Char: [garbled]' during manual activation comes from encoding; convert with iconv -f UTF-8 -t utf-16BE.
  - 'Cannot save ULF license file: Validation failed. The digital signature is invalid.' can come from broken encoding in the secret; store the license base64-encoded and decode it in the pipeline.
  - Google account login: set a Unity password on the website and use the Google email with that password.
  - Unity exits with -1 shortly after launch and Editor.log shows 'Access token is unavailable': usually a licensing startup race; retry after a 30-second delay and preserve the Library.
  - Quick reference also lists concurrent license activation or Unity Hub in the wrong Windows session as a license failure category.
- **Trade-off:** Automatic retries hide persistent credential errors if not capped.
- **Sources:** [1](https://game.ci/docs/troubleshooting/common-issues/)
- **Linked challenges:** `pairs_with` `ch_unity_ci_personal_license_activation`: License acquisition precedes activation.; `pairs_with` `ch_unity_ci_exit_137_cached_pid`: Other Unity CI exit codes have different causes.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.6.

### Unity CI build killed with exit code 137 after restoring a Library cache (`ch_unity_ci_exit_137_cached_pid`)
- **Symptom:** A Unity build dies with exit code 137 only when a Library cache is restored, and raising memory does not help.
- **Fix:** Distinguish stale PID files from out-of-memory kills. Remove Library/burst.pid, Library/ilpp.pid and Library/MSBuild/buildhost.pid before Unity starts, or use GameCI CLI v0.1.74 or newer.
- **Concrete settings & micro-insights:**
  - GameCI troubleshooting: exit code 137 is SIGKILL (128 + 9), not a Unity error code.
  - Unity records helper PIDs in Library/burst.pid, Library/ilpp.pid and Library/MSBuild/buildhost.pid and kills those PIDs as lingering helpers on the next start without checking what they now are. Linux containers restart PID numbering from 1, so a restored PID can point at the new editor itself.
  - Unity 6000.6 bundles the Burst client into the editor, which makes this more likely. Old unity-builder v4/v5 actions never clean these files; CLI v0.1.74 and newer (including v0.1.82) remove them.
  - Container memory limits default to 95% of host memory on Linux, 80% on Windows and 75% elsewhere; on a 16 GB GitHub-hosted runner a Windows build gets roughly 12.8 GB. Raising dockerMemoryLimit helps only OOM kills.
- **Trade-off:** Disabling Library caching avoids stale PID files but loses import and compile speedups.
- **Sources:** [1](https://game.ci/docs/troubleshooting/common-issues/)
- **Linked challenges:** `pairs_with` `ch_unity_library_cache_restore_traps`: Other Library restore problems.; `pairs_with` `ch_unity_test_framework_ci_traps`: PlayMode tests can crash with exit 139 from coverage flags.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.72.

### Unity Library cache does not restore or restores corrupted state (`ch_unity_library_cache_restore_traps`)
- **Symptom:** CI reimports everything, restores an empty or broken Library, or breaks after switching runners or build profiles.
- **Fix:** Validate restored Library contents, checkpoint long imports, keep workspace paths stable for Bee, and clear only compilation caches when the build profile changes.
- **Concrete settings & micro-insights:**
  - GameCI orchestrator caching: Library restores are validated; empty Library folders and zero-byte Library/ArtifactDB or Library/assetDatabase.info are rejected.
  - cacheCheckpointInterval is in minutes; start at 30 minutes and increase to 60 or 90 when the Library is tens of gigabytes. cacheSaveOnFailure writes a partial archive on non-zero exit but may not run after SIGKILL.
  - Bee stores incremental state as DAG files in Library/Bee/ containing absolute workspace paths; restoring on a different runner can force full rebuilds.
  - When the build profile changes, clear Library/ScriptAssemblies and Library/Bee but keep asset imports, which are profile-independent.
  - Library/PackageCache/<package>@<hash>/ can be partially populated after an interrupted copy or cross-runner restore.
  - unity-builder issue 716: with incremental build artifacts cached, unchanged code builds even on IL2CPP took less than 5 minutes, and mono builds improved about 2x even with code changes; the Windows cache location was unclear to the reporter.
  - unity-builder issue 603: a symlinked Library folder fails on v4 because Docker does not follow symlinks in mounts; the rsync workaround was slower and doubled disk use.
- **Trade-off:** Checkpointing and validation cost I/O; aggressive cache clearing costs rebuild time.
- **Sources:** [1](https://game.ci/docs/github-orchestrator/advanced-topics/caching/) [2](https://gitmemories.com/game-ci/unity-builder/issues/716) [3](https://gitmemories.com/game-ci/unity-builder/issues/603)
- **Linked challenges:** `pairs_with` `ch_unity_ci_exit_137_cached_pid`: Restored caches can also carry stale PID files.; `pairs_with` `ch_godot_ci_import_cache_key`: Godot import caches need target-aware keys.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.66.

### Bevy dynamic linking fails on Windows with LNK1189 (`ch_bevy_dynamic_linking_windows_symbol_limit`)
- **Symptom:** Enabling bevy/dynamic_linking for faster compiles fails on Windows with 'LINK : fatal error LNK1189: library limit of 65535 objects exceeded'.
- **Fix:** On Windows enable dependency optimizations with dynamic linking, or turn off share-generics if it is enabled. Keep dynamic linking out of shipped builds.
- **Concrete settings & micro-insights:**
  - Bevy Book fast compiles: dynamic linking is the most impactful compile-time decrease; use cargo run --features bevy/dynamic_linking or cargo add bevy -F dynamic_linking.
  - On Windows you must also enable performance optimizations or you get a too many exported symbols error; cargo test --doc also needs the path from rustc --print target-libdir on PATH.
  - Do not ship with dynamic_linking: it needs libbevy_dylib, blocks optimizations and can increase size.
  - Bevy issue 14930, Bevy 0.14.1 on Windows: maintainer pointed to setting opt-level = 3 at least for dependencies. Another user fixed it by replacing -Zshare-generics=y with -Zshare-generics=n, with rustflags ["-Zshare-generics=n", "-Zthreads=0"], [profile.dev] opt-level = 1 and dependency opt-level = 3.
  - config_fast_builds.toml: share-generics can hit the 65k symbol limit on Windows (bevy issue 1110).
- **Trade-off:** Optimizing dependencies lengthens the first dependency build; disabling share-generics gives up some compile savings.
- **Sources:** [1](https://bevy.org/learn/book/development-practices/fast-compiles/) [2](https://gitmemories.com/bevyengine/bevy/issues/14930) [3](https://raw.githubusercontent.com/bevyengine/bevy/main/.cargo/config_fast_builds.toml)
- **Linked challenges:** `pairs_with` `ch_bevy_fast_compile_linker_options`: Linker and nightly options are the alternative when dynamic linking is unsuitable.; `trades_off_against` `ch_bevy_rustc_compile_time_regression`: Compile settings interact with toolchain regressions.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.64.

### Bevy incremental builds are slow and linker or nightly options are chosen blindly (`ch_bevy_fast_compile_linker_options`)
- **Symptom:** Bevy rebuilds take long, and changing linkers or enabling nightly flags gives little benefit or breaks debugging.
- **Fix:** Prefer dynamic linking for development, keep the platform default linker unless measured otherwise, and treat nightly options as optional with known limits.
- **Concrete settings & micro-insights:**
  - Bevy Book: alternative linkers might not provide a substantial benefit; Rust 1.90.0 made lld the default on x86_64-unknown-linux-gnu. Mold is Linux-only with limited platform support and occasional stability issues.
  - Cranelift is nightly-only and about 30% faster at compiling than LLVM; it works best on Linux, can crash on macOS Bevy apps, does not work for WASM, produces unoptimized binaries, and breaks local variable inspection because of missing DWARF.
  - sccache gives little benefit in a standard local workflow; it helps across multiple target directories, feature toggles and containers. Removing unused Bevy features also reduces compile time.
  - config_fast_builds.toml: LLD is enabled for Windows via linker = "rust-lld.exe"; on macOS the default linker is faster than LLD; Mold is disabled by default; the macOS Mold fork Sold is unmaintained and about as fast as ld64.
  - Nightly options there: -Zthreads=0 uses all cores; -Zcache-proc-macros can reduce incremental time by 5-10%; no-embed-metadata can shrink the target directory by about 5%; optional [profile.dev] debug = 1 (line tables only) helps most on macOS.
  - bevy-website issue 642: incremental compilation has been default since Rust 1.60, and incremental builds plus a good linker overlap with dynamic linking's benefit.
- **Trade-off:** Nightly flags speed iteration but reduce debuggability and portability.
- **Sources:** [1](https://bevy.org/learn/book/development-practices/fast-compiles/) [2](https://raw.githubusercontent.com/bevyengine/bevy/main/.cargo/config_fast_builds.toml) [3](https://gitmemories.com/bevyengine/bevy-website/issues/642)
- **Linked challenges:** `pairs_with` `ch_bevy_dynamic_linking_windows_symbol_limit`: Dynamic linking caveats on Windows.; `pairs_with` `ch_bevy_rustc_compile_time_regression`: Measure before attributing slow builds to linkers.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Bevy cold compile time doubles after a Rust nightly update (`ch_bevy_rustc_compile_time_regression`)
- **Symptom:** A fresh Bevy project suddenly takes about twice as long to compile after a toolchain update, with no project change.
- **Fix:** Compare toolchains before tuning linkers; pin the Rust toolchain in CI and check whether a known compiler regression applies.
- **Concrete settings & micro-insights:**
  - rust-lang/rust issue 153910: cold compile of a fresh Bevy project took 48.5 s on 1.94 stable and 46.9 s on 1.94 nightly, versus 85.8 s on 1.95 nightly and 86 s on 1.96 nightly.
  - Bisected to nightly-2026-02-18, PR #149904 (-Znext-solver trait solver change), not LLVM: Cranelift compilation time doubled too (1.96 nightly + cranelift 82 s). A Dioxus app showed no difference.
  - cargo-timings: bevy_ecs unaffected; bevy_render 8.99 -> 17.25; bevy_pbr 16.6 -> 32.9.
  - On 1.94 stable, debug=false reduced the cold build to 42.5 s and line-tables-only to 43.6 s.
  - Later comment: already fixed on nightly, with backport PR #154712.
- **Trade-off:** Pinning toolchains avoids surprise regressions but delays fixes and language improvements.
- **Sources:** [1](https://gitmemories.com/rust-lang/rust/issues/153910)
- **Linked challenges:** `pairs_with` `ch_bevy_fast_compile_linker_options`: Toolchain choice affects compile time more than some linker swaps.; `pairs_with` `ch_bevy_minor_version_breaking_changes`: Pin Bevy and Rust versions together.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.7.

### Wave 4 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Engine comparisons: separate iteration time, install size, shipped size and runtime ceilings, and record engine version and what was timed. Same-project reports put Godot script compile near 0.3-0.5 s versus Unity 15.4-15.5 s, but build-time figures differ between write-ups.
- Shipped size floor: Godot 4.7 Windows release template 37.843 MB download / 109.160 MB extracted; Unity empty Windows about 40-70 MB; Unreal blank Shipping about 300 MB. Unreal Development to Shipping cut a tiny UE 4.27 game from 595 MB to 228 MB uncompressed.
- Godot web: WebGL 2 Compatibility only, no WebGPU, no C# export. Custom templates can shrink the wasm, but LTO and optimize=size did not reduce Godot 4.3 web output.
- Web engine minimal downloads (DriftEngine, 2026-12-17, Brotli): Three.js WebGL2 164.3 KB, Babylon.js about 348 KB, PlayCanvas 572.3 KB, Bevy 4.3 MB, Godot 6.6 MB.
- Open Cloud Luau Execution: write scope to create tasks; read or write to get results and logs; ten incomplete tasks per place before HTTP 429; place scripts and physics do not run; DataModel changes are not persisted; DataStore calls can touch cloud data.
- Editor agents: treat instruction files, rules files, issue HTML comments, serialized assets and MCP tool descriptions as untrusted input; scan hidden Unicode and strip third-party HTML comments.
- Godot CI: import with --headless --import on 4.3+ before export; cache .godot/imported per target, version and asset hash; judge logs, not only exit codes.
- Unity CI: UNITY_LICENSE holds the .ulf, not the .alf; exit 137 after a Library restore can be stale PID files; Bee cache files contain absolute paths.
- Bevy compiles: dynamic_linking is the largest win but needs dependency optimization on Windows; a Rust nightly regression doubled a fresh cold build from 48.5 s to about 86 s.

## Subdomain Synopses & Meta-Thoughts

Category-level synthesis written by the subdomain leads and domain stewards over the Wave 4 worker findings. Each synopsis explains the recurring mechanism behind a group of challenges; each meta-thought records the design principle or process lesson that follows. Hypotheses are labelled and remain untested until a playtest or field report confirms them.

### D04.1 Engine arbitration, readiness and web engine choice

**Nodes:** `ch_engine_choice_iteration_time_same_project`, `ch_editor_install_vs_shipped_game_size`, `ch_unreal_shipping_build_size_floor`, `ch_bevy_minor_version_breaking_changes`, `ch_bevy_official_editor_not_released`, `ch_web_engine_startup_download_memory`, `ch_web_engine_object_light_ceilings`, `ch_godot_web_no_webgpu_or_csharp`

Engine choice comparisons are only useful when they separate iteration cost, toolchain size, shipped size and runtime ceilings. On one developer's horror prototype, Godot compiled scripts in 0.31-0.5 s versus Unity's 15.4-15.5 s, loaded the project in about 13.5 s versus about 1 min 20 s, and installed at about 164 MB versus about 21 GB; build timings differ between reports (about 15 min initial Unity build versus about 53 s optimized export), and peak FPS favored Unity until a clean restart narrowed the gap. Editor size is not shipped size: Godot 4.7 Windows release template is 37.843 MB download / 109.160 MB extracted, Unity empty Windows games are about 40-70 MB, and Unreal blank Shipping builds are about 300 MB; a tiny UE 4.27 game fell from 595 MB to 228 MB uncompressed mainly by switching Development to Shipping. Bevy remains pre-1.0 and code-first: the official editor is still upcoming (community prototype Jackdaw), and migration guides carry 117, 64, 103 and 75 section headings across 0.17-0.20, including resources-as-components and web Task cancellation in 0.19. For browser 3D, DriftEngine's 2026-12-17 desktop measurements put one-cube Brotli downloads at 164.3 KB (Three.js WebGL2), 348-349 KB (Babylon.js), 572.3 KB (PlayCanvas), 4.3 MB (Bevy) and 6.6 MB (Godot), with first frames from 72 ms to 1,989 ms. Runtime ceilings diverge: Bevy instancing topped out at 65,536 (WebGPU) while the others reached millions, and light limits silently drop lights (Bevy WebGL2 holds 204; Godot 576). Godot web export is WebGL 2 Compatibility only, with no WebGPU and no C# export.

**Setup conditions:** Single-developer Unity/Godot prototype, early stage; DriftEngine desktop RX 9070 XT, locally served pages, 2026-12-17; Godot 4.7 official binaries.

**Disagreements:** Unity initial build about 15 minutes (Automaton) versus optimized export about 53 s (Outlook Respawn). PlayCanvas runtime ~1-2 MB (Cinevva) versus 572.3 KB Brotli minimal app (DriftEngine).

**Meta-thought:** Most engine-comparison numbers are setup-dependent measurements wearing the clothes of engine properties. The same developer produced different build times in two write-ups, vendor benchmarks keep code private, and secondary guides quote runtime sizes that disagree with measured minimal apps. Store each number with engine version, backend, compression, machine and what was timed, and prefer comparisons that state their method. Readiness for Bevy is better expressed as upgrade cost plus missing editor than as a yes/no.

### D04.2 Open Cloud Luau Execution and editor-agent project-file security

**Nodes:** `ch_open_cloud_luau_execution_contract`, `ch_open_cloud_luau_concurrency_and_rate_limits`, `ch_open_cloud_luau_scopes_and_side_effects`, `ch_agent_instruction_file_poisoning`, `ch_hidden_unicode_rules_file_backdoor`, `ch_github_hidden_text_agent_injection`, `ch_mcp_tool_description_poisoning`, `ch_unity_serialized_asset_agent_context`

Open Cloud Luau Execution runs a script against a place version without Studio. The cached reference caps scripts at 4 MB and 5 minutes (timeout defaults to 5 minutes), JSON return values at 4 MB, logs at 450 KB with older lines discarded, and task retention at 24 hours; binary input is at most 100 MiB and valid 15 minutes, binary output at most 256 MiB. Create calls need universe.place.luau-execution-session:write; get and logs accept :read or :write. At most ten incomplete tasks per place are allowed before HTTP 429. Physics does not run, place scripts do not auto-run, DataModel changes cannot be persisted, but DataStore calls can touch cloud data. A third-party MIT tool adds per-key-owner rates of 5 creates, 200 gets and 45 log reads per minute and retries 429 with backoff times attempt capped at 60 s. Editor agents trust project text: instruction files (AGENTS.md concatenated up to 32 KiB by Codex), rules files with zero-width or bidi characters, HTML comments in issues and READMEs, serialized Unity assets, and MCP tool descriptions or schemas. The GitHub census found 2,281 hidden AI-directed findings (about 16 per million), 47 attacks, and compliance only by the smallest replayed model (8 of 43), eliminated by stripping HTML comments.

**Setup conditions:** Open Cloud v2 reference as cached; Coding agents that auto-load repository instruction files.

**Disagreements:** Per-minute Luau rates come from a third-party tool citing the OpenAPI, not from text found in the cached reference.

**Meta-thought:** The Luau limits that matter operationally are the ones that change test meaning, not just fail a request: truncated logs hide early failures, non-running place scripts make a smoke test pass without exercising game code, and DataStore calls escape the task's isolation. The unverified 30-per-hour DevForum claim shows why quota folklore should stay out of nodes until a cached source confirms it. For injection, the common structure is trusted text the human reviewer does not see; defenses belong in loading and permission layers, because written rules in instruction files rarely have matching enforcement.

### D04.3 Headless builds, import caches, licenses and compile times

**Nodes:** `ch_godot_ci_import_pass_before_export`, `ch_godot_ci_import_cache_key`, `ch_godot_ci_plugin_import_crash`, `ch_godot_macos_headless_modal_hang`, `ch_godot_export_missing_resource_threaded_load`, `ch_unity_ci_personal_license_activation`, `ch_unity_ci_license_encoding_and_exit_codes`, `ch_unity_ci_exit_137_cached_pid`, `ch_unity_library_cache_restore_traps`, `ch_bevy_dynamic_linking_windows_symbol_limit`, `ch_bevy_fast_compile_linker_options`, `ch_bevy_rustc_compile_time_regression`

Godot CI needs an import pass before export. Since 4.3, godot --headless --import supersedes most uses of --editor --quit; older pipelines used --quit-after or timeouts, and plugin-enabled projects crashed with signal 11 on 4.3 and still on 4.4.1 for one reporter. Cache .godot/imported per export target, Godot version and asset hash, because imported textures are recompressed per target. The same 'resources have been imported' error can come from shared textures or threaded loads in exported games. On macOS, a symlinked Godot .NET binary can hang forever because a fatal GodotSharp lookup becomes an NSAlert; use a wrapper and timeout, and treat exit 124 as failure. Unity CI licensing depends on a .ulf in UNITY_LICENSE; Personal manual activation has been hidden or discontinued, Hub 3.7.0+ returns Personal seats by signing out, and pasting the .alf request causes 'Unclassified error occured'. Encoding errors, base64 secrets, and a licensing race that exits -1 with 'Access token is unavailable' (retry after 30 s) are separate failures. Exit 137 after restoring Library can be stale helper PID files, fixed by GameCI CLI v0.1.74+. Library restores must reject empty or zero-byte databases, and Bee DAG files hold absolute paths. Bevy compile time is dominated by linking: dynamic_linking helps most but needs dependency optimization on Windows to avoid LNK1189, Cranelift is about 30% faster but nightly-only, and a Rust nightly regression doubled a fresh Bevy cold build from 48.5 s to about 86 s.

**Setup conditions:** Godot 4.2-4.7 headless CI; GameCI unity-builder and orchestrator; Bevy 0.14+ on Windows and Linux.

**Disagreements:** --import fixed plugin crashes for one reporter on 4.3 but a later 4.4.1 report still crashed.

**Meta-thought:** CI failures in this domain cluster around state that survives between runs or machines: import caches, Library caches, PID files, license seats and toolchain versions. The useful diagnostic question is what was restored or reused, not only which command failed. Exit codes are weak signals in both directions: Godot can exit 0 after failures, hang with no exit, or abort with 134, while Unity 137 is a signal rather than a Unity error. Record the engine version, runner OS and cache state with every fix.

### D04.4 Import and export size

**Nodes:** `ch_godot_export_includes_all_resources`, `ch_godot_web_custom_template_size`, `ch_threejs_webgpu_entrypoint_bundle`, `ch_babylon_dual_shader_bundle`, `ch_playcanvas_explicit_component_registration`, `ch_unity_web_empty_build_stripping`

Shipped size is controlled by inclusion rules, compression choices and backend duplication more than by engine brand. Godot exports all resources by default unless the preset selects scenes or resources; switching PNGs to VRAM compression grew one export from 2.5 GB to 6.5 GB because VRAM compression targets GPU memory, not disk. A custom Godot 4.3 web template went from about 33 MB wasm to 25 MB without 3D, 15 MB with everything disabled and 13 MB after wasm-opt, then 2.4 MB Brotli; LTO and optimize=size did not help. three.js code splitting roughly halved full ESM gzip size but barely changed already tree-shaken minimal builds. Babylon.js keeps GLSL and WGSL shaders because they are imported by side effect; PlayCanvas requires explicit AppBase registration and returns null from addComponent when a system is missing. Unity 6 empty web builds fell from 10.7 MB to 2.0 MB Brotli by removing splash and packages, high stripping and disk-size LTO, while disk-size optimization before high stripping made the build larger.

**Setup conditions:** Godot 4 export presets and custom templates; Unity 6.0.23 web, Brotli; three.js, Babylon.js and PlayCanvas bundlers.

**Meta-thought:** Size optimizations interact: a setting that helps after stripping can hurt before it, and a compression mode named for memory can inflate disk size. Record the order of optimizations and the compression format. Dual-backend web engines pay for the unused backend unless imports or registration are explicit.

### Cross-domain links

Typed edges that connect this domain to other domains after the Wave 4 merge. Hypothesis links are untested.

- `ch_agent_instruction_file_poisoning` (D04) **pairs_with** `ch_agent_long_project_memory_files` (D17): Agent memory and instruction files are both trusted project text.
- `ch_ai_godot_version_drift_review` (D05) **pairs_with** `ch_agent_instruction_file_poisoning` (D04): Hypothesis, untested (D04): agent supply-chain review.
- `ch_godot_ci_import_pass_before_export` (D04) **pairs_with** `ch_godot_headless_ci_exit_zero` (D14): Import can exit 0 despite script errors.
- `ch_godot_gpu_particles_compatibility_limits` (D10) **pairs_with** `ch_godot_web_export_threads` (D04): Web exports use the Compatibility renderer.
- `ch_godot_macos_headless_modal_hang` (D04) **pairs_with** `ch_godot_headless_ci_exit_zero` (D14): Exit codes need interpretation in both directions.
- `ch_mcp_tool_description_poisoning` (D04) **pairs_with** `ch_mcp_tool_surface_budget` (D17): Tool surface size also affects agent reliability.
- `ch_mcp_tool_description_poisoning` (D04) **pairs_with** `ch_unreal_mcp_agent_editor_gotchas` (D17): Engine MCP bridges are one place tool metadata is consumed.
- `ch_open_cloud_luau_concurrency_and_rate_limits` (D04) **pairs_with** `ch_roblox_datastore_ordered_retries` (D12): Backoff patterns for Roblox cloud throttling.
- `ch_open_cloud_luau_execution_contract` (D04) **pairs_with** `ch_roblox_headless_smoke_test` (D14): D14 records the smoke-test workflow that uses these limits.
- `ch_open_cloud_luau_scopes_and_side_effects` (D04) **pairs_with** `ch_roblox_headless_smoke_test` (D14): Smoke tests must account for scripts not auto-running.
- `ch_pixel_perfect_subpixel_motion` (D03) **pairs_with** `ch_godot_texture_import_pixel_art` (D04): Pixel-art import settings decide whether snapping stays crisp.
- `ch_threejs_webgpu_entrypoint_bundle` (D04) **pairs_with** `ch_threejs_dispose_gpu_memory` (D05): three.js runtime memory is a separate concern from download size.
- `ch_unity_ci_exit_137_cached_pid` (D04) **pairs_with** `ch_unity_test_framework_ci_traps` (D14): PlayMode tests can crash with exit 139 from coverage flags.
- `ch_unity_ci_personal_license_activation` (D04) **pairs_with** `ch_unity_test_framework_ci_traps` (D14): Unity CI failures often come from runner flags.
- `ch_unity_serialized_asset_agent_context` (D04) **pairs_with** `ch_unity_mcp_domain_reload_retry` (D17): Unity editor automation already has reload timing traps.
- `ch_web_engine_object_light_ceilings` (D04) **pairs_with** `ch_mobile_per_mesh_light_limits` (D08): Per-object light limits also bite on mobile.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_pick_engine`, `qr_genre_stack`, `qr_facilitation_inference` (Triggers A & B).
- **Detailed References:** [CREATOR_FACILITATION_FRAMEWORK.md](../CREATOR_FACILITATION_FRAMEWORK.md) · [ENGINE_ARBITRATION_PANEL.md](../../engines/ENGINE_ARBITRATION_PANEL.md) · [TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md) · [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md) · [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md) · [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md) · [pygame/PLAYBOOK.md](../../engines/pygame/PLAYBOOK.md)
- **Challenge Nodes:** `ch_hot_reload_state_pitfalls`, `ch_godot_headless_ci_export`, `ch_godot_texture_import_pixel_art`, `ch_godot_web_export_threads`, `ch_unity_stripping_and_duplicate_assets` (look up with `scripts/qr.py --id` or `--neighbors`).
