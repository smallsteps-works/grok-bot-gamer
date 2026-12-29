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

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_pick_engine`, `qr_genre_stack`, `qr_facilitation_inference` (Triggers A & B).
- **Detailed References:** [CREATOR_FACILITATION_FRAMEWORK.md](../CREATOR_FACILITATION_FRAMEWORK.md) · [ENGINE_ARBITRATION_PANEL.md](../../engines/ENGINE_ARBITRATION_PANEL.md) · [TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md) · [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md) · [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md) · [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md) · [pygame/PLAYBOOK.md](../../engines/pygame/PLAYBOOK.md)
- **Challenge Nodes:** `ch_hot_reload_state_pitfalls`, `ch_godot_headless_ci_export`, `ch_godot_texture_import_pixel_art`, `ch_godot_web_export_threads`, `ch_unity_stripping_and_duplicate_assets` (look up with `scripts/qr.py --id` or `--neighbors`).
