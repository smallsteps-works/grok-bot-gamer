# WebGL / Browser Game Engine Pack — Playbook (Zero-Install Instant Play)

> **Why Browser Games Win for Beginners + Grok Bots:** One URL plays instantly on any phone, Chromebook, or laptop with zero downloads or app-store review — and gives Grok Bot a 100% automated **Vite + TypeScript + Vitest + Playwright** closed-loop test and visual screenshot pipeline!

> **STABILITY-BEFORE-POLISH GATE:** Start no finesse or visual polish work until every glitch self-check passes (no script errors in the logs, no multiplayer desync, no save loss or corruption, input that works on every target device, and a frame-time and memory budget that is met). Only after that gate passes, apply the visual target: Roblox-compatible quality comparable to classic top-down action-adventure games, made with original art only and no third-party IP. Rerun the self-checks after each polish pass. Full rule: [Stability-Before-Polish Gate](../../GAMING_BOT_OPERATING_MANUAL.md#stability-before-polish-gate).

> **INDEPENDENT REVIEW (Protocol 27):** Keep the builder's self-checks. When a separate agent reviews or verifies the build, follow [Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md): blind it to the builder's reasoning and self-assessment, use a different verification route where possible, and base any fix on both views. Always apply before publishing, for compliance and for monetization; sample routine changes. For browser games, compare TypeScript or unit tests with a Playwright run that captures the canvas at a different viewport size.

---

## 1. Open-Source Web Game Engines Compared (Verified December 2026)

| Engine | Repository | Verified Version | License | Dimension | Best For |
| --- | --- | --- | --- | --- | --- |
| **KAPLAY** *(Kaboom.js successor)* | [`kaplayjs/kaplay`](https://github.com/kaplayjs/kaplay) | v3001 stable (`v4000` alpha) | **MIT** | 2D | **#1 for absolute beginners.** Readable 30-line component API (`add([sprite(), pos(), area(), body()])`), zero friction. |
| **Phaser 4** | [`phaserjs/phaser`](https://github.com/phaserjs/phaser) | **`v4.3.0`** | **MIT** | 2D | **#1 for commercial 2D web games.** New WebGL render-node architecture, Arcade/Matter physics, built-in Tiled loader, massive docs. |
| **PixiJS** | [`pixijs/pixijs`](https://github.com/pixijs/pixijs) | **`v8.24.0`** | **MIT** | 2D Renderer | Ultra-fast WebGPU/WebGL2 2D renderer — ideal for card, board, puzzle, idle, or UI-heavy games. |
| **Three.js** | [`mrdoob/three.js`](https://github.com/mrdoob/three.js) | **`r188`** | **MIT** | 3D Library | **#1 AI-assisted 3D web ecosystem.** WebGPU + TSL shaders + WebGL2 fallback; pair with Rapier/Cannon physics. |
| **Babylon.js** | [`BabylonJS/Babylon.js`](https://github.com/BabylonJS/Babylon.js) | **`9.40.0`** | **Apache-2.0** | 3D Engine | Batteries-included 3D engine (built-in physics plugins, GUI, Inspector, PBR, WebGPU, WebXR). |
| **PlayCanvas** | [`playcanvas/engine`](https://github.com/playcanvas/engine) | **`v2.25.0`** | **MIT** | 3D Engine | Tiny-bundle WebGPU/WebGL2 3D engine built for fast-loading mobile portals (Poki/CrazyGames). |

**Optional experimental renderer (not a default):** [`georgevibing/raysynapse`](https://github.com/georgevibing/raysynapse) (**MIT**, `v0.1.0-alpha.12` developer preview) renders one C++23/Slang codebase on Windows Direct3D 12 and in WebGPU browsers, with a TypeScript path via `npx raysynapse new`. Alpha APIs change between releases, and there is no native macOS, Linux, or mobile backend. See [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md §6.13](../CROSS_ENGINE_ASSETS_AND_PUBLISHING.md).

**Grok Bot Picker Rule:** First 2D arcade/mini-game → **KAPLAY** · Polished 2D platformer/RPG/portal game → **Phaser 4** · Card/board/UI game → **PixiJS v8** · Flexible 3D → **Three.js** · Batteries-included 3D → **Babylon.js** or **PlayCanvas**.

---

## 2. Closed-Loop CLI Verification (Vite + TypeScript + Vitest + Playwright)

1. **Keep pure game rules in `src/sim/`** (damage, economy, waves, scoring, state machine) with **zero DOM or canvas imports**.
2. **Unit & Balance Tests (`Vitest`):** [`vitest-dev/vitest`](https://github.com/vitest-dev/vitest) (**MIT**) runs thousands of deterministic sim ticks in milliseconds (`npx vitest run`). For headless GPU shader pixel-diffs, pair with [`bhouston/vitest-gpu`](https://github.com/bhouston/vitest-gpu) (**MIT**).
3. **Automated Playtest, FPS & Screenshot Legibility Gate (`Playwright`):** [`microsoft/playwright`](https://github.com/microsoft/playwright) (**Apache-2.0**) launches the built game in headless Chromium, drives real keyboard/mouse input, asserts zero runtime/console errors, checks animation frame pacing, and captures PNG screenshots for visual inspection.

**Copy-Ready Playwright Smoke & Legibility Test:** [templates/playwright_canvas_smoke.spec.ts](templates/playwright_canvas_smoke.spec.ts)

---

## 3. Open-Source Browser Multiplayer Frameworks

| Framework | Repository | License | Best Fit |
| --- | --- | --- | --- |
| **Colyseus** | [`colyseus/colyseus`](https://github.com/colyseus/colyseus) | **MIT** | **Authoritative Node.js/TypeScript rooms** with binary delta state sync and SDKs for Phaser/Three/Pixi/Babylon/Godot. Best for `.io` & anti-cheat arena games. |
| **PartyKit** | [`partykit/partykit`](https://github.com/partykit/partykit) | **MIT** | **Edge stateful rooms** (Cloudflare Durable Objects) — zero-ops scaling for party, co-op, and turn-based games. |
| **PeerJS** | [`peers/peerjs`](https://github.com/peers/peerjs) | **MIT** | **Peer-to-Peer WebRTC** data channels — zero game-server cost for 2–4 player friend lobbies. |
| **Poki Netlib** | [`poki/netlib`](https://github.com/poki/netlib) | **ISC** | Open-source WebRTC networking built by Poki for instant-join browser multiplayer. |

---

## 4. Instant Publishing & Web Game Portals

| Platform | Deploy Path | Critical Gotchas |
| --- | --- | --- |
| **itch.io** *(Recommended #1)* | `npm run build` → `butler push dist/ user/game:html5` | **Mandatory:** Set `base: './'` in `vite.config.ts` so relative asset URLs work inside itch.io's iframe! |
| **GitHub Pages** | GitHub Actions `actions/deploy-pages` on `dist/` | Set `base: '/<repo-name>/'` (or `'./'`) in `vite.config.ts`. |
| **Cloudflare Pages / Vercel** | Connect GitHub repo (`npm run build`, output `dist/`) | Free global CDN + preview URLs on every PR; supports `_headers` if COOP/COEP needed. |
| **CrazyGames** | Submit build + integrate CrazyGames SDK v3 | Keep initial bundle small (<15–20 MB ideal), responsive resize, mute during ads, `gameplayStart()` / `gameplayStop()` hooks, no external links. |
| **Poki** | Pitch playable prototype + integrate Poki SDK | Curated quality bar, fast mobile+desktop load, pause/mute on ad breaks, optional `poki/netlib` multiplayer. |

---

## 5. Forkable MIT Starter Templates

| Stack | Repository / Command | License | Notes |
| --- | --- | --- | --- |
| **KAPLAY CLI (Official)** | [`kaplayjs/create-kaplay`](https://github.com/kaplayjs/create-kaplay) (`npx create-kaplay my-game`) | **MIT** | Scaffolds KAPLAY + Vite + TypeScript in seconds. |
| **Phaser 4 + TS + Vite (Official)** | [`phaserjs/template-vite-ts`](https://github.com/phaserjs/template-vite-ts) | **MIT** | Official Phaser 4 + Vite + TypeScript starter. |
| **Phaser 4 + TS + Vite (Jam)** | [`Stiggstogg/phaser4-ts-vite-template`](https://github.com/Stiggstogg/phaser4-ts-vite-template) | **MIT** | Game-jam-tested Phaser 4 + TS + Vite template. |
| **Three.js + TS + Vite + Vitest** | [`UstymUkhman/threejs-boilerplate`](https://github.com/UstymUkhman/threejs-boilerplate) | **MIT** | MIT boilerplate (or `npm create vite@latest -- --template vanilla-ts && npm i three @types/three`). |
| **Colyseus Fullstack Webgame** | [`colyseus/webgame-template`](https://github.com/colyseus/webgame-template) | **MIT** | Authoritative multiplayer room backend + web frontend starter. |

*(For 2D art, audio, narrative, and the 4-Point Accessibility Gate, see [../CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../CROSS_ENGINE_ASSETS_AND_PUBLISHING.md).)*

---

## 6. Modular Three.js Solo-Studio Stack (Vetted MIT / Apache-2.0)

> **Minimal-Stack Rule ("Start with 3, Not 20"):** Never load a giant 20-package stack into an agent at once — start every browser 3D prototype with **3 core pieces** (`three.js` + `rapier` physics + 1 asset/MCP bridge) and add modules below only PRN.

| Role | Repository | License | Purpose |
| --- | --- | --- | --- |
| **glTF Optimization** | [`donmccurdy/glTF-Transform`](https://github.com/donmccurdy/glTF-Transform) | **MIT** | Draco/Meshopt compression, WebP/KTX2 textures, deduplication & pruning for fast web loads. |
| **Physics** | [`dimforge/rapier`](https://github.com/dimforge/rapier) | **Apache-2.0** | Fast Rust/WASM 2D & 3D physics (vehicles, ragdolls, rigid bodies). |
| **VFX / Particles** | [`Alchemist0823/three.quarks`](https://github.com/Alchemist0823/three.quarks) | **MIT** | Particle systems, explosions, sparks, and trails for Three.js. |
| **Post-Processing** | [`pmndrs/postprocessing`](https://github.com/pmndrs/postprocessing) | **Zlib** | Selective bloom, DoF, and tone-mapping passes (budget on mobile). |
| **Camera & Tweening** | [`yomotsu/camera-controls`](https://github.com/yomotsu/camera-controls) / [`tweenjs/tween.js`](https://github.com/tweenjs/tween.js) | **MIT** | Smooth camera damping/transitions and easing curves. |
| **Audio & Procedural Music** | [`goldfire/howler.js`](https://github.com/goldfire/howler.js) / [`Tonejs/Tone.js`](https://github.com/Tonejs/Tone.js) | **MIT** | Cross-browser spatial SFX playback (`howler.js`) and code-generated synths/adaptive music (`Tone.js`). |
| **React 3D & State (Optional)** | [`pmndrs/react-three-fiber`](https://github.com/pmndrs/react-three-fiber), [`pmndrs/drei`](https://github.com/pmndrs/drei), [`pmndrs/zustand`](https://github.com/pmndrs/zustand) | **MIT** | Declarative Three.js scenes, helpers, and lightweight decoupled game state for React-based HUDs. |
| **Version-Accurate Three.js Agent Skills (Optional)** | [`CloudAI-X/threejs-skills`](https://github.com/CloudAI-X/threejs-skills) | **MIT** | 18 Markdown skills pinned to three.js r188 that correct outdated-API habits; load only the skills a task needs, clone at a pinned commit (§6.18). |
| **Menu & Title Backgrounds (Optional)** | [`paper-design/shaders`](https://github.com/paper-design/shaders) | **Apache-2.0** | Zero-dependency canvas shaders for animated menu, loading, or results backgrounds; pin the `0.0.x` version; respect reduced motion (§6.18). |
| **Gaussian Splat Runtime (Optional)** | [`sparkjsdev/spark`](https://github.com/sparkjsdev/spark) | **MIT** | Renders Gaussian splats mixed with meshes in Three.js on WebGL2; scanned or reference scenes only, no built-in collision (§6.18). |
| **3D Model Preview (Optional)** | [`google/model-viewer`](https://github.com/google/model-viewer) | **Apache-2.0** | `<model-viewer>` web component for asset preview pages and shareable showcases; not a game engine (§6.18). |
| **Layered Realistic Snow (Optional Reference)** | [`dxu/wobble-fx` snow](https://github.com/dxu/wobble-fx/tree/main/snow) | **MIT** | Three.js snow built from twelve toggleable layers with clumping tracks; sharp detail about 14 m; phone performance unmeasured. Alternates: `Noniv/snowflow_demo` (MIT, WebGPU large snowfields) and `SnowVR` (MIT, WebXR snow gameplay) (§6.21). |
| **Layered & Stylized Water (Optional Reference)** | [`dxu/wobble-fx`](https://github.com/dxu/wobble-fx) realistic-water and stylized-water | **MIT** | Three.js pond broken into eleven switchable effects, and nine stylized looks from one shader; alternates to Clearwater and Tidewater (§6.21). |
| **AI-Drivable 3D Animation Editor (Optional)** | [Neko Animator](https://github.com/neko-legends/neko-animator) | **MIT** | Browser or Linux desktop editor (Three.js) that an agent drives over MCP or single commands; foot/hand pins, retargeting, frame-sheet and foot-slide checks; exports GLB, VRM, FBX. Agent mode needs Node 22+ and Electron (CROSS_ENGINE §6.22). |

## Wave 2 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` or `failure_mode` node in `ontology/shards/`.

#### Saves disappear or conflict because of OneDrive, cloud folders or browser storage eviction (`ch_save_storage_location_traps`)
- **Symptom:** A player's saves are missing after a OneDrive change, an older save reappears, files named with the PC name appear, or a browser game forgets progress after days away.
- **Fix:** Ask the OS for the real Documents/user-data location instead of hard-coding paths, write saves atomically, avoid syncing a file while the game writes it, and on the web store saves in IndexedDB and request persistent storage.
- **Concrete settings & micro-insights:**
  - OneDrive folder backup relocates Documents, Desktop and Pictures to C:\Users\<you>\OneDrive\...; games that ask Windows where Documents is follow it. Check Documents > Properties > Location.
  - Turning off OneDrive Documents backup points Documents back to the local folder, but already-backed-up saves stay in the OneDrive folder, so games start fresh until they are moved back with games closed.
  - OneDrive conflict copies are named with the PC's name; OneDrive does not know when a game is running, so it is a poor cross-PC save sync.
  - Files marked online-only may not be present on disk; 'Always keep on this device' avoids that for save folders.
  - Web: best-effort storage (IndexedDB, Cache API) can be evicted; Chromium and Firefox evict least-recently-used origins when disk is full.
  - Safari (iOS/iPadOS 13.4+, Safari 13.1+ on macOS) caps script-writable storage at seven days of Safari use without interaction, except for installed home-screen PWAs; navigator.storage.persist() requests persistent storage.
  - Private browsing may use smaller quotas and deletes data when the session ends.
- **Trade-off:** Using OS-resolved per-user paths and persistent web storage is more work than fixed paths or localStorage, but avoids support cases that look like game bugs.
- **Sources:** [1](https://hoard.services/guides/onedrive-game-saves) [2](https://web.dev/articles/storage-for-the-web)

#### Godot web export fails with SharedArrayBuffer error or crackles audio (`ch_godot_web_export_threads`)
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

#### Three.js GPU memory grows across level or scene changes (`ch_threejs_dispose_gpu_memory`)
- **Symptom:** Browser memory or renderer.info.memory climbs after each level change; mobile Safari reloads the page for high memory use.
- **Fix:** On level switch, traverse the old scene and call geometry.dispose(), material.dispose() and texture.dispose() for resources no longer needed.
- **Concrete settings & micro-insights:**
  - Removing an object from the scene graph does not delete its WebGL buffers.
  - Textures are not freed when their material is disposed; dispose textures separately.
  - Disposed geometries, materials and textures can be recreated by the engine if reused, costing re-uploads and possibly shader compiles; disposed controls and renderers cannot be reused.
  - renderer.info.memory can still report geometries and textures after a full cleanup because three.js keeps internal resources (e.g. for material.envMap, scene.background, scene.environment) that are reused, not leaked.
- **Trade-off:** Aggressive disposal frees memory but causes re-creation cost if assets are reused soon after.
- **Sources:** [1](https://threejs.org/manual/pages/how-to-dispose-of-objects.html)

#### Browser game starts silent until a click (`ch_web_audio_autoplay_unlock`)
- **Symptom:** A web game plays no sound on load, or sounds triggered before the first click or tap never play, and it works for some returning players but not new ones.
- **Fix:** Treat audio as locked until a user gesture: create or resume the AudioContext inside a click/tap/key handler, watch context state, and show a visible sound-on affordance.
- **Concrete settings & micro-insights:**
  - An AudioContext created outside a user gesture starts in state 'suspended'; call resume() from a user-initiated event. One created inside a click handler should start 'running'.
  - Chrome 71+ (December 2018) also auto-resumes a suspended AudioContext when both are true: the user has interacted with the page, and a source node's start() is called. Games that only use GainNode or media-element sources without start() do not get this.
  - Chrome's Media Engagement Index can allow autoplay for a site when the user regularly lets its audio play for more than 7 seconds, and revokes it after repeated early stops. Never rely on it: behaviour differs per user and profile.
  - Same-origin navigation keeps autoplay permission; an iframe only autoplays if the parent delegates that permission to it.
  - Latency: latencyHint 'interactive' (default) gave baseLatency 0.00 s in MDN's example versus 0.15 s for 'playback'. Total output delay is baseLatency plus outputLatency (device-dependent).
- **Trade-off:** Requiring a gesture guarantees sound starts but adds a step; auto-resume heuristics are convenient but inconsistent across browsers and users.
- **Sources:** [1](https://developer.chrome.com/blog/web-audio-autoplay) [2](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Best_practices) [3](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/baseLatency) [4](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/outputLatency)

**Nearby solutions (Protocol 25):** if a technical fix is missing or fails, follow [Nearby-Solution Reasoning](../../playbooks/nearby-solution-reasoning.md): look for transferable mechanisms in nearby nodes, including other engines, test the adaptation, and record its `insight_trace`.

**Platform rules (Protocol 26):** at project start and before publishing or updating, read the live rules of each target platform ([platform rules précis](../../textbook/platform-rules/README.md) is a guide only; live rules win) and have an independent compliance-checker agent complete the [compliance report](../../textbook/platform-rules/COMPLIANCE_REPORT_TEMPLATE.md). That checker is blinded and uses an alternate route ([Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md)).

## Wave 37 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Babylon.js textures loaded through AssetManager are fully transparent on Android Chrome with WebGL2](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_webgl2_assetmanager_transparent_android` ([D08 shard](../../ontology/shards/D08.jsonl)). Update Babylon.js to a newer version. If an upgrade is not immediately possible, set engine.disableUniformBuffers = true right after creating the engine. Self-check: Load the same textures through AssetManager under WebGL2 on the affected mobile browser and read back rendered pixels to check that they are not transparent.
- **[WebGL2 HDR framebuffer is incomplete when a packed float format is chosen without EXT_color_buffer_float](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_webgl2_rg11b10f_hdr_framebuffer_incomplete` ([D08 shard](../../ontology/shards/D08.jsonl)). Enable and check EXT_color_buffer_float before selecting R11F_G11F_B10F as a render target; otherwise select a fallback format and verify that the framebuffer is complete. In PlayCanvas, use a version containing the capability-check fix. Self-check: Use a mock WebGL2 context that exposes no float extensions, then one with EXT_color_buffer_float, and assert the selected HDR format; on real devices check checkFramebufferStatus.
- **[PlayCanvas cloned skinned character still follows the original character's root bone](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_playcanvas_cloned_skin_keeps_original_rootbone` ([D09 shard](../../ontology/shards/D09.jsonl)). Upgrade to a PlayCanvas version containing the cloned anim and render component fix, or after cloning set each cloned anim and render component's rootBone to the matching entity in the cloned hierarchy. Self-check: Clone a skinned character, animate the clone and the original differently, and assert that every rootBone of the clone belongs to the clone's hierarchy.
- **[PlayCanvas animation does not reverse when AnimComponent speed is negative](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_playcanvas_negative_anim_speed_reverse_playback` ([D09 shard](../../ontology/shards/D09.jsonl)). Upgrade to a PlayCanvas version containing the negative component speed fix, then set AnimComponent.speed to -1 to reverse clips and their animation events. Self-check: Play a non-looping door animation to the end, set speed to -1, and record the animation time and event order until the clip reaches the beginning.
- **[PlayCanvas CanvasFont text shows faint rectangles behind each character on dark backgrounds](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_playcanvas_canvasfont_faint_boxes_behind_glyphs` ([D08 shard](../../ontology/shards/D08.jsonl)). Upgrade to a PlayCanvas version containing the CanvasFont atlas fix, which uploads raw pixel data with fully transparent background texels that still retain the glyph color. Self-check: Render dark-background text samples in white and a mixed color on WebGL2 and WebGPU, and read pixels inside a glyph cell but outside the glyph, plus pixels along the glyph edge.
- **[PlayCanvas trigger leave and collision end events stop firing after reloading the same scene](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_playcanvas_scene_reload_stale_collision_cache` ([D06 shard](../../ontology/shards/D06.jsonl)). Upgrade to a PlayCanvas version that clears cached collisions when a collision component is removed. Self-check: Load a scene, overlap a trigger, reload the same scene immediately, move the new entity into and out of the trigger, and count leave events.
- **[PixiJS canvas freezes when an active mask texture is destroyed](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_pixijs_destroyed_active_mask_texture_freezes` ([D08 shard](../../ontology/shards/D08.jsonl)). Remove or replace the mask before destroying its texture. Upgrade to a PixiJS version containing both the pooled mask reset and the destroyed mask fallback. Self-check: Create a masked sprite, destroy the mask texture while it is still assigned, render another frame, and separately replace a mask before destroying the old texture.
- **[PixiJS AnimatedSprite fires an extra frame-change event when a non-looping animation ends](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_pixijs_animatedsprite_extra_frame_event_at_end` ([D09 shard](../../ontology/shards/D09.jsonl)). Upgrade to a PixiJS version containing the AnimatedSprite end-of-animation fix, which resets to the last frame without triggering another onFrameChange. Self-check: Attach an onFrameChange listener to a non-looping AnimatedSprite, advance until it stops naturally, and record the emitted frame numbers.
- **[Babylon.js WebXR anchor gets a wrong orientation when its rotation quaternion is null](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_babylon_webxr_anchor_null_rotation_quaternion` ([D06 shard](../../ontology/shards/D06.jsonl)). Convert the source Euler rotation with rotation.toQuaternion(), or make sure rotationQuaternion is populated, before passing the orientation to addAnchorAtPositionAndRotationAsync. Self-check: Place an anchor from an object that has an Euler rotation and a null rotationQuaternion, and compare the anchor's orientation with the source object's orientation.
- **[Babylon.js WebXR light estimation fails when enabled after the XR session starts](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_babylon_webxr_light_estimation_enabled_mid_session` ([D08 shard](../../ontology/shards/D08.jsonl)). Enable light estimation before starting the XR session, and test entering the session with the feature already configured. Self-check: Start an XR session on a device that supports light estimation with the feature enabled beforehand, and assert that light estimation initializes and updates the scene lighting.
- **[Three.js WebGL2 reports undefined texture bindings for uninitialized array or 3D textures](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_webgl2_uninitialized_array_and_3d_texture_binding` ([D08 shard](../../ontology/shards/D08.jsonl)). Upgrade Three.js to a version that creates fallback textures for array and 3D textures, or initialize each array and 3D texture with valid data before the first render. Self-check: Render a material with an initially empty 2D array texture and another with an initially empty 3D texture, then supply their data; assert that gl.getError() remains NO_ERROR throughout.
- **[WebGL scene renders dark after a second graphics device reuses the same canvas context](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_webgl2_reused_context_active_texture_unit_dark_scene` ([D08 shard](../../ontology/shards/D08.jsonl)). When initializing a device on an existing WebGL context, call gl.activeTexture(gl.TEXTURE0) as well as resetting any cached texture-unit value. In PlayCanvas, upgrade to a version containing this reset. Self-check: Create a WebGL device, leave a nonzero texture unit active, create a second device on the same canvas, and render a scene with directional shadows.
- **[WebGL2 draws disappear after manually resolving MSAA on the currently bound render target](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_webgl2_manual_msaa_resolve_loses_later_draws` ([D08 shard](../../ontology/shards/D08.jsonl)). After resolving or otherwise blitting multisampled framebuffers, explicitly rebind the framebuffer that was active before the blit and keep any cached framebuffer state in sync. In Babylon.js, upgrade to a version containing the resolveMSAATextures fix. Self-check: Bind an MSAA render target, draw one object, resolve it manually, draw a second object into the same target, end the pass and read back pixels from both objects.
- **[PixiJS AnimatedSprite occasionally displays a texture that does not match its current frame](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_pixijs_animatedsprite_texture_differs_from_frame` ([D09 shard](../../ontology/shards/D09.jsonl)). Upgrade to a PixiJS version that stores the texture index from the previous texture update, or keep sprite texture updates based on the last displayed index rather than recomputing both values dynamically. Self-check: Repeatedly initialize and advance an AnimatedSprite with distinct textures, including direct jumps between frames, and assert after every update that the sprite texture equals the texture for the current frame.
- **[Three.js VR view shows a sharp central rectangle with distorted edges](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_threejs_foveated_vr_edges_distorted` ([D08 shard](../../ontology/shards/D08.jsonl)). **Consider but test.** Consider, but test first: set renderer.xr.setFoveation(0) when the XR session starts and compare the image with the previous setting. Self-check: On session start, render a full-view grid pattern with the default foveation and with foveation 0, compare the peripheral image and measure frame time.
- **[Babylon.js VideoDome is black in VR while video plays in the normal browser view](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_babylon_videodome_black_only_in_vr` ([D08 shard](../../ontology/shards/D08.jsonl)). Test the same scene on another headset and check whether the affected headset's software is up to date before changing scene materials or lighting. Self-check: Load the same VideoDome scene in the desktop browser and in immersive VR on each target headset, recording the headset software version.
