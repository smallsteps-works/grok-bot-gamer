# Cross-Engine Assets, Narrative, Audio, Multiplayer & Publishing

> **Purpose:** One verified, commercial-safe reference shared across **Godot 4, WebGL/Phaser/KAPLAY/Three.js, Unity 6, Unreal 5.9, and Pygame-CE**. Every repository URL, license, store fee, and technical spec below was live-verified on December 26, 2026.

---

## 1. 2D Pixel Art, Sprites, Vector UI & Tilemaps

### 1.1 Verified 2D Art & Sprite Editors

| Tool | Verified Repo / URL | License | Best For & Beginner Notes |
| --- | --- | --- | --- |
| **Pixelorama** | https://github.com/Orama-Interactive/Pixelorama | **MIT** | **Top beginner pick.** Built in Godot; animation timeline, tilemap layers, PNG/spritesheet/GIF export; runs on desktop and browser. |
| **LibreSprite** | https://github.com/LibreSprite/LibreSprite | **GPL-2.0** | Free, open-source fork of the last GPLv2 Aseprite commit. Familiar Aseprite workflow at $0. |
| **Aseprite** | https://github.com/aseprite/aseprite | **Source-Available (EULA)** | Industry-standard pixel art & animation editor ($19.99 on Steam/itch.io). Personal source builds allowed under Igara Studio's EULA; do not redistribute compiled binaries. |
| **Piskel** | https://github.com/piskelapp/piskel | **Apache-2.0** | Zero-install web-based sprite editor — great for kids and day-one prototypes. |
| **Krita** | https://github.com/KDE/krita | **GPL-3.0** | Digital painting, hand-drawn 2D sprites, frame-by-frame animation, and PBR textures. |
| **Inkscape** | https://inkscape.org (Mirror: https://github.com/inkscape/inkscape) | **GPL-2.0+** | Vector UI frames, icons, logos, and crisp high-DPI Steam capsule typography. |

> **License Rule for Art Tools:** GPL licenses on authoring tools (LibreSprite, Krita, Inkscape, LMMS, Audacity) apply to the *software itself*, **not** to the PNG/SVG/WAV files you create. Exported art and audio belong 100% to you for commercial use.

**Optional AI helpers (not beginner defaults):**
- **Concept art — [`Comfy-Org/ComfyUI`](https://github.com/Comfy-Org/ComfyUI):** **GPL-3.0** offline desktop tool. The GPL covers the software, not the pictures you generate, so generated concept art is commercial-safe. Requires a local GPU. Keep Pixelorama / the CC0 packs above as the beginner path; use generated concept art as reference, not as shipped store screenshots.
- **Pixel-art MCP — [`diivi/aseprite-mcp`](https://github.com/diivi/aseprite-mcp):** **MIT** MCP server, optional **only if the creator already owns paid Aseprite**. **Pixelorama stays the beginner default.**
- **Advanced 3D worlds — [`Tencent-Hunyuan/HY-World-2.0`](https://github.com/Tencent-Hunyuan/HY-World-2.0):** advanced CUDA 3D world generator. **Warning:** the Tencent HY-World 2.0 Community License **does not apply in the EU, UK, and South Korea**, and a licensee whose products exceed **1 million monthly active users** must request a separate license from Tencent before using it. Prefer CC0 model libraries (Kenney, Quaternius) for beginner 3D.

### 1.2 Level & Tilemap Editors (+ Verified Engine Importers)

| Editor | Verified Repo | License | Why Use It |
| --- | --- | --- | --- |
| **LDtk** (Level Designer Toolkit) | https://github.com/deepnight/ldtk | **MIT** | Auto-layer rules paint terrain automatically from an IntGrid; multi-level world grid; "Super Simple Export" (PNG + CSV + JSON) works in any engine with zero plugins. |
| **Tiled** | https://github.com/mapeditor/tiled | **GPL** (editor) / **BSD-2-Clause** (`libtiled`) | Industry standard for orthogonal, isometric, staggered, and hexagonal maps with universal engine importers. |

**Verified Cross-Engine Importers:**
- **Godot 4 + LDtk:** [`heygleeson/godot-ldtk-importer`](https://github.com/heygleeson/godot-ldtk-importer) (**MIT**), [`afk-mario/amano-ldtk-importer`](https://github.com/afk-mario/amano-ldtk-importer) (**MIT**)
- **Godot 4 + Tiled:** [`Kiamo2/YATI`](https://github.com/Kiamo2/YATI) (**MIT**)
- **Unity + LDtk:** [`Cammin/LDtkToUnity`](https://github.com/Cammin/LDtkToUnity) (**MIT**)
- **Unity + Tiled:** [`Seanba/SuperTiled2Unity`](https://github.com/Seanba/SuperTiled2Unity) (**MIT**)
- **Phaser (WebGL):** Built-in Tiled loader (`this.load.tilemapTiledJSON()`); LDtk loads via Super Simple Export in ~20 lines of TypeScript.
- **Pygame-CE:** [`bitcraft/pytmx`](https://github.com/bitcraft/pytmx) (**LGPL-3.0**) for Tiled; standard Python `json` + `csv` for LDtk Super Simple Export.

### 1.3 Shaders, 2D Skeletal Animation & Critical Asset License Traps

**2D Skeletal & Shaders:**
- **Godot Native 2D Rigging (Built-in, MIT):** `Skeleton2D` + `Bone2D` + `Polygon2D` + `AnimationTree` — full cutout/mesh rigging with zero paid runtime fees.
- **DragonBones** ([`DragonBones/DragonBonesJS`](https://github.com/DragonBones/DragonBonesJS), **MIT**): Open-source 2D skeletal animation runtime for TypeScript/WebGL (Phaser/PixiJS).
- **GodotShaders** (https://godotshaders.com): Community 2D/3D shaders. All shader code is **CC0, MIT, or GNU GPL v3** (check the license badge on each shader page; preview images/videos are NOT covered).

**CRITICAL LICENSE TRAP WARNINGS (Check Before Importing!):**

| Source | URL | License | Commercial-Safe? | Mandatory Bot Guardrail |
| --- | --- | --- | --- | --- |
| **Kenney.nl** | https://kenney.nl/assets | **CC0 1.0 Public Domain** | **Yes (Zero restrictions)** | Default #1 drop-in pack (60,000+ sprites, tiles, UI, prompts, fonts). No attribution required. |
| **itch.io CC0 Tag** | https://itch.io/game-assets/free/tag-cc0 | **CC0 1.0** (verify per page) | **Yes** | Always verify the License box on the individual itch.io page before downloading. |
| **OpenGameArt.org** | https://opengameart.org | Mixed — **filter to CC0** | **Yes (when CC0)** | Never mix `GPL` / `CC-BY-SA` art into a closed commercial game without owner approval. |
| **Shadertoy** | https://www.shadertoy.com | **CC BY-NC-SA 3.0 (Default!)** | **NO (Non-Commercial by default)** | **TRAP:** Never copy a Shadertoy shader into a commercial game unless the author explicitly puts `MIT` or `CC0` in the shader header comments. |
| **Liberated Pixel Cup (LPC)** | https://github.com/OpenGameArt/LiberatedPixelCup & https://github.com/sanderfrenken/Universal-LPC-Spritesheet-Character-Generator | **GPL-3.0 / CC-BY-SA 3.0** | **Only WITH Copyleft** | **TRAP:** NOT CC0! Requires full layer-by-layer author credits AND ShareAlike on modified spritesheets. |
| **Mana Seed** | https://selieltheshaper.weebly.com/user-license.html | **Proprietary Commercial** | **Only after purchase** | **TRAP:** NOT CC0 / NOT open-source. Commercial use allowed in finished games after buying; raw sheet redistribution is prohibited. |

---

## 2. Narrative, Dialogue & Audio Tooling

### 2.1 Branching Dialogue Systems (MIT, Cross-Engine)

Keep dialogue in dedicated narrative files so writing, branching, and localization stay clean:

| System | Verified Repo | License | Verified Engine Integrations |
| --- | --- | --- | --- |
| **ink** (inkle) | https://github.com/inkle/ink | **MIT** | **Unity:** [`inkle/ink-unity-integration`](https://github.com/inkle/ink-unity-integration) · **Godot:** [`paulloz/godot-ink`](https://github.com/paulloz/godot-ink) (MIT) · **Web/JS/Phaser:** [`y-lohse/inkjs`](https://github.com/y-lohse/inkjs) (MIT). Includes Inky desktop editor. |
| **Yarn Spinner** | https://github.com/YarnSpinnerTool/YarnSpinner | **MIT** | **Unity:** [`YarnSpinnerTool/YarnSpinner-Unity`](https://github.com/YarnSpinnerTool/YarnSpinner-Unity) (MIT) · **Godot Pure GDScript (4.6+, no .NET needed!):** [`YarnSpinnerTool/YarnSpinner-Godot-GDScript`](https://github.com/YarnSpinnerTool/YarnSpinner-Godot-GDScript) · **Godot C#:** [`YarnSpinnerTool/YarnSpinner-Godot`](https://github.com/YarnSpinnerTool/YarnSpinner-Godot) (MIT) · **Unreal (Alpha):** [`YarnSpinnerTool/YarnSpinner-UnrealEngine`](https://github.com/YarnSpinnerTool/YarnSpinner-UnrealEngine) · **Rust:** [`YarnSpinnerTool/YarnSpinner-Rust`](https://github.com/YarnSpinnerTool/YarnSpinner-Rust) (Apache-2.0). |

### 2.2 Open-Source Audio Libraries, SFX & DAWs

| Tool / Library | Verified Repo / URL | License | Role |
| --- | --- | --- | --- |
| **miniaudio** | https://github.com/mackron/miniaudio | **Unlicense / MIT-0** | Single-file C audio playback & capture library (zero dependencies). |
| **SoLoud** | https://github.com/jarikomppa/soloud | **zlib/libpng** | Portable C++ game audio engine (3D audio, filters, speech synth) with C/C#/Python bindings. |
| **jsfxr** | https://github.com/grumdrig/jsfxr | **Unlicense** | Instant browser 8-bit retro SFX generator (jump, coin, laser, explosion WAVs). |
| **Bfxr** | https://github.com/increpare/bfxr | **Open-Source** | Classic retro SFX generator; generated WAVs are commercial-safe. |
| **ChipTone** | https://sfbgames.itch.io/chiptone | **Freeware** | Visual pitch/envelope retro & chiptune SFX synthesizer; exported WAVs are commercial-safe. |
| **LMMS** | https://github.com/LMMS/lmms | **GPL-2.0** | Free cross-platform DAW for synth, chiptune, and MIDI game soundtracks. |
| **Ardour** | https://github.com/Ardour/ardour | **GPL-2.0** | Multi-track DAW for recording, mixing, and mastering game music. |
| **Audacity** | https://github.com/audacity/audacity | **GPL-3.0 / GPL-2.0+** | Fast trimming, noise reduction, -14 to -16 LUFS normalization, and batch OGG/WAV export. |

### 2.3 Commercial Audio Middleware (Verified Indie Free Tiers)

- **FMOD Studio** (https://www.fmod.com/licensing): **Free Indie License** for commercial games when developer has **< $200,000 USD annual revenue** AND **< $600,000 USD development budget**. Requires project registration and displaying the FMOD logo.
- **Wwise** (https://www.audiokinetic.com/en/free-wwise-for-indie-developers/): **Free Indie License** with **unlimited sounds/assets** and full PC/mobile/console access for projects with a **total production budget under $250,000 USD**. Requires project registration and Wwise logo attribution.

---

## 3. Open-Source Multiplayer & Game Backends

| Backend / Transport | Verified Repo | License | Best Fit & Guardrails |
| --- | --- | --- | --- |
| **ENet** | https://github.com/lsalzman/enet | **MIT** | Reliable UDP C library **built directly into Godot** as `ENetMultiplayerPeer`. Zero external deps for co-op/LAN/Steam-relay games. |
| **Colyseus** | https://github.com/colyseus/colyseus | **MIT** | **#1 beginner & WebGL multiplayer server.** Authoritative Node.js/TypeScript rooms with binary delta state sync (`@colyseus/schema`) + SDKs for JS/TS/Phaser, Unity, Godot. |
| **LiteNetLib** | https://github.com/RevenantX/LiteNetLib | **MIT** | Lightweight C#/.NET reliable UDP transport (NAT punchthrough, channels) for Unity and Godot C#. |
| **Nakama** (Heroic Labs) | https://github.com/heroiclabs/nakama | **Apache-2.0** | Full Go game backend (accounts, friends, chat, leaderboards, cloud saves, matchmaking, authoritative matches) with Godot/Unity/Unreal/JS SDKs. Truly OSI open-source with no instance caps. |
| **SpacetimeDB** | https://github.com/clockworklabs/SpacetimeDB | **BSL 1.1** *(NOT OSI Open Source)* | Unified in-memory DB + game server (Rust/C#/TS modules + first-party Godot SDK). **License Caveat:** BSL 1.1 allows **at most 1 production instance** and forbids DBaaS; converts to **AGPL-3.0 with Linking Exception** on `2031-12-17` (or 4 years post-release). Confirm with owner before adopting. |

---

## 4. Storefront Publishing, Discovery & Compliance

### 4.1 itch.io — #1 Recommended First Launchpad for Beginners
- **Fee & Rev Share:** **$0 upfront**. Open revenue share (default 10%, configurable 0%–100%).
- **Why First:** Instant in-browser HTML5/WebGL play removes download friction for friends & playtesters, built-in Game Jams bring free feedback, and there is no 21-day waiting period.
- **Delta Uploads with `butler`:** [`itchio/butler`](https://github.com/itchio/butler) (**MIT**) uploads only changed bytes:
  ```bash
  butler push ./build/web username/my-game:html5 --userversion 0.1.0
  ```
  *(Zero-CLI alternative: the itch desktop app v26.12.0+ includes a graphical **Builds** page powered by `butler`.)*

### 4.2 Steam / Steamworks (PC Commercial Launch)
- **Fee & Timeline** (https://partner.steamgames.com/steamdirect): **$100 USD** Steam Direct deposit per app (recouped at **$1,000 Adjusted Gross Revenue**), mandatory **21-day wait** for tax/business verification, plus minimum **2-week public "Coming Soon" page** before launch. Standard split: 70/30 (scales to 75/25 at $10M, 80/20 at $50M).
- **Updated High-DPI Store Capsule Dimensions** (https://partner.steamgames.com/doc/store/assets/standard):
  - **Header Capsule (Required):** `920px × 430px`
  - **Small Capsule (Required):** `462px × 174px` (logo must stay legible at tiny sizes)
  - **Main Capsule (Required):** `1232px × 706px`
  - **Vertical Capsule (Required):** `748px × 896px` (no quotes or marketing text beyond title)
  - **Screenshots (Required):** Real gameplay only — no concept art, pre-rendered cinematics, award badges, or marketing text overlays.
- **December 2026 Steam Next Fest Update:** On **December 1, 2026**, Valve **canceled the February 2027 Steam Next Fest** to rework submission curation following a surge of low-effort AI-generated entries. **Strategy:** Never rely on Next Fest as a zero-to-one launchpad. Build organic wishlists first via **itch.io WebGL prototype → Steam Demo → genre-specific Steam Festivals → creator outreach**, then treat Next Fest (when reopened) as an amplifier. *(Benchmark tiers from How To Market A Game: Diamond 10,000+ / Gold 7,000–9,999 / Silver 1,000–6,999 / Bronze <1,000 wishlists.)*

### 4.3 iOS App Store & Google Play (Mobile Publishing)

| Requirement | Apple App Store (iOS) | Google Play (Android) |
| --- | --- | --- |
| **Developer Fee** | **$99 / year** | **$25 one-time** |
| **Small-Indie Commission** | **15%** (Small Business Program, <$1M/yr) | **15%** on first $1M/yr (enroll in Play Console) |
| **Age Rating** | Built-in Apple questionnaire | **IARC** free built-in questionnaire (issues ESRB/PEGI/USK/etc.) |
| **Privacy & Legal** | Privacy Policy URL + App Privacy Nutrition Labels + ATT prompt (if ad IDs) | Privacy Policy URL + Data Safety form + Families Policy (if under-13) |
| **Build & Test Gate** | Requires **macOS + Xcode** to sign & upload; TestFlight for beta | Personal accounts (Nov 2023+) require a **14-day closed test with ≥12 opted-in testers** before production launch |

---

## 5. Mandatory 4-Point Game Accessibility Gate (Pre-Ship)

Verified from **Game Accessibility Guidelines — Basic** (https://gameaccessibilityguidelines.com/basic/). Every public build must pass all four checks:

1. **Remappable Controls & Motor Options:** Allow key/button remapping (or a simplified one-handed/auto-assist mode), sensitivity sliders, consistent menu navigation with gameplay input, and large well-spaced touch targets.
2. **Text Size & UI Legibility:** Clean scalable fonts, strong contrast (**WCAG AA ≥ 4.5:1** for HUD text), and zero cramped text walls on 1080p or mobile screens.
3. **Colorblind-Safe Design:** Never encode critical state (teams, rarity, danger telegraphs, puzzles) with **color alone**. Always pair color with distinct shapes, icons, patterns, or text labels, and inspect screenshots through Deuteranopia / Protanopia / Tritanopia filters.
4. **Subtitles & Visual Audio Cues:** Toggleable subtitles with high-contrast backing boxes and speaker names, separate Master / Music / SFX / Voice volume sliders, and visual indicators for critical gameplay sounds.
