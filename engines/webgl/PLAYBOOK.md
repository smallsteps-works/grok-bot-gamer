# WebGL / Browser Game Engine Pack — Playbook (Zero-Install Instant Play)

> **Why Browser Games Win for Beginners + Grok Bots:** One URL plays instantly on any phone, Chromebook, or laptop with zero downloads or app-store review — and gives Grok Bot a 100% automated **Vite + TypeScript + Vitest + Playwright** closed-loop test and visual screenshot pipeline!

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
