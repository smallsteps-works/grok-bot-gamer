# Cross-Engine Assets, Narrative, Audio, Multiplayer & Publishing

> **Purpose:** One verified, commercial-safe reference shared across **Godot 4, WebGL/Phaser/KAPLAY/Three.js, Unity 6, Unreal 5.9, and Pygame-CE**. Every repository URL, license, store fee, and technical spec below was live-verified on December 26, 2026.

> **STABILITY-BEFORE-POLISH GATE:** Start no finesse or visual polish work until every glitch self-check passes (no script errors in the logs, no multiplayer desync, no save loss or corruption, input that works on every target device, and a frame-time and memory budget that is met). Only after that gate passes, apply the visual target: Roblox-compatible quality comparable to classic top-down action-adventure games, made with original art only and no third-party IP. Rerun the self-checks after each polish pass. Full rule: [Stability-Before-Polish Gate](../GAMING_BOT_OPERATING_MANUAL.md#stability-before-polish-gate).

> **INDEPENDENT REVIEW (Protocol 27):** Keep the builder's self-checks. When a separate agent reviews or verifies the build, follow [Blinded Independent Verification (Protocol 27)](../playbooks/blind-independent-verification.md): blind it to the builder's reasoning and self-assessment, use a different verification route where possible, and base any fix on both views. Always apply before publishing, for compliance and for monetization; sample routine changes.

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

**LICENSE CONDITIONS (Check Before Importing!):** Suggest CC0 first. Offer assets with other conditions through [Informed license choice](../playbooks/informed-license-choice.md) and keep every condition.

| Source | URL | License | Commercial-Safe? | Mandatory Bot Guardrail |
| --- | --- | --- | --- | --- |
| **Kenney.nl** | https://kenney.nl/assets | **CC0 1.0 Public Domain** | **Yes (Zero restrictions)** | Default #1 drop-in pack (60,000+ sprites, tiles, UI, prompts, fonts). No attribution required. |
| **itch.io CC0 Tag** | https://itch.io/game-assets/free/tag-cc0 | **CC0 1.0** (verify per page) | **Yes** | Always verify the License box on the individual itch.io page before downloading. |
| **OpenGameArt.org** | https://opengameart.org | Mixed — **CC0 by default** | **Yes (when CC0)** | Offer `GPL` / `CC-BY-SA` art with informed choice, explaining the credit and sharing conditions before the creator decides. |
| **Shadertoy** | https://www.shadertoy.com | **CC BY-NC-SA 3.0 (Default!)** | **NO (Non-Commercial by default)** | Check the shader header comments. If the author explicitly puts `MIT` or `CC0` there, follow that license; otherwise offer the shader with informed choice under CC BY-NC-SA 3.0 (non-commercial, credit, share alike), or with the author's separate permission. |
| **Liberated Pixel Cup (LPC)** | https://github.com/OpenGameArt/LiberatedPixelCup & https://github.com/sanderfrenken/Universal-LPC-Spritesheet-Character-Generator | **GPL-3.0 / CC-BY-SA 3.0** | **Only WITH Copyleft** | Not CC0; offer with informed choice. Requires full layer-by-layer author credits AND ShareAlike on modified spritesheets. |
| **Mana Seed** | https://selieltheshaper.weebly.com/user-license.html | **Proprietary Commercial** | **Only after purchase** | Not CC0 and not open-source; offer with informed choice. Commercial use allowed in finished games after buying; raw sheet redistribution is prohibited. |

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

- **Local Open-Weight Voice & Music (Optional):** [`hexgrad/kokoro`](https://github.com/hexgrad/kokoro) (**Apache-2.0**, 82M local TTS for NPC voice acting) and [`ACE-Music/ACE-Step-1.5`](https://github.com/ACE-Music/ACE-Step-1.5) (**MIT**, local open-source music generation). Run offline to pre-render compressed OGG/MP3 game clips rather than shipping model weights in the game build.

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
| **SpacetimeDB** | https://github.com/clockworklabs/SpacetimeDB | **BSL 1.1** *(NOT OSI Open Source)* | Unified in-memory DB + game server (Rust/C#/TS modules + first-party Godot SDK). **License Caveat:** BSL 1.1 allows **at most 1 production instance** and forbids DBaaS; converts to **AGPL-3.0 with Linking Exception** on `2031-12-17` (or 4 years post-release). Offer with informed choice, explaining these conditions, and let the creator decide. |

---

## 4. Storefront Publishing, Discovery & Compliance

> **Deep-Dive Platform Playbooks:** For full end-to-end packaging, input/UX defaults, signing, Steam Deck Verified, TestFlight/Metal, Google Play AAB/Vulkan-vs-GLES, and audited open-source kits, see **[PC Gaming Playbook](pc/PLAYBOOK.md)** and **[Mobile App Game Development Playbook (iOS & Android)](mobile/PLAYBOOK.md)**.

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

---

## 6. AI Creative Review, Game-Feel & Playtest Checks (Smart Defaults)

Distilled from a vetted December 27, 2026 X Article by `@everyonebpup`, "How to Build Almost Anything with AI: 228 GitHub Repos, Skills & Prompts" (https://x.com/everyonebpup/status/2137120456121409974), and rewritten as **silent bot defaults**. These checks support [Protocol 5 (Playtest & Legibility Gate)](../GAMING_BOT_OPERATING_MANUAL.md) and [Protocol 7 (Maker / Checker)](../GAMING_BOT_OPERATING_MANUAL.md). Apply them without quizzing the creator, and keep chat replies short and plain (Core Principle #0).

### 6.1 Revision & Reference Discipline
- **Say what to keep from a reference.** When a creator shares a picture, pin down the one thing to borrow (for example proportions or stance) and what must not carry over (background, colors, mood). Otherwise the model copies everything.
- **Never revise toward a vague "better."** Keep the last version the creator liked as **A**. Make **B** change only the named problem, with the same framing, pose, and lighting, and show A and B side by side.
- **When a new version goes backwards:** keep the new detail the creator likes, restore the lost quality in a separate candidate, and show the tradeoff if the two goals conflict.
- **Contact-sheet review for 3D assets:** render front, side, rear, and hero views with matching cameras, lighting, and scale. Check silhouette, ground contact, left/right details, and missing parts. Write each issue as *view + location + visible symptom*, and keep observations separate from guessed causes. One flattering angle hides problems.
- **Review renders in clay or plain shading too.** A painted texture can fake a hole or depth that a clay render exposes.
- **Image-to-3D check:** if a second photo of the object exists, keep it out of the generation step, rotate the result to match it, and compare. A good front with a melted back is useful information, not a pass.

### 6.2 Animation & Character Checks
- **Foot sliding (skating):** watch the planted foot against a fixed floor point. Measure drift in **world space after applying the intended forward travel**. In an in-place clip the planted foot moves backward relative to the body, so a flat line in the wrong coordinate space proves nothing.
- **Stride speed must match movement speed.** Distance traveled per stride divided by stride duration gives the clip's natural speed. If the controller moves the character faster or slower than that while the legs keep the same rhythm, the feet skate. Retime the clip or scale playback to match.
- **Hand contact is a ruler.** Give the character something to hold and check fingers, wrist, elbow, and shoulder through first contact, tightest grip, and release, from a second angle. Flag sliding, fingers passing through the object, and grip changes with no visible cause.
- **Secondary motion comes after the body pass.** Block and approve the body first. Then let hair, cloth, and straps follow with a small delay and settle after the body stops, and check that cloth does not pass through the legs. For gameplay distance, a simple hair shape with a strong silhouette often beats expensive simulation.
- **Auto-rigs still need a deformation test.** A skeleton in the file does not prove the shoulders survive a wave or the arms going up. Check for arms fused to the torso or hair merged into clothing before rigging.
- **Character reference sheet & identity-consistency test:** before generating character outfits, poses, or 3D turnarounds, create an original or CC0 **character reference sheet** (front/side/back turnaround + outfit breakdown + locked color palette). Verify stability by generating 10 variants (or swapping outfits on one fixed face) and zooming in on faces, hands, and accessories for drift or repeats. *(Never use third-party galleries with unclear image rights or adult content; see [AI_SKILLS_AND_KNOWLEDGE.md §3](roblox/AI_SKILLS_AND_KNOWLEDGE.md#3-skill-supply-chain-safety-read-before-installing-any-skill).)*
- **Review motion as an all-frames strip, not single stills:** a paused frame can hide foot sliding, splayed limbs, or a prop that detaches mid-swing. Lay out every frame of the clip (or evenly spaced samples) in one strip image and review the whole motion, then watch it play at speed. Turn each repeated mistake into a script-checkable rule (hand stays on the held object, blade leads the swing, projectile leaves the hand, feet stay above the floor, loop start matches loop end, no pose jumps between frames). Source: a vetted December 27, 2026 X Article on agent-made Roblox animations ([roblox/X_COMMUNITY_INDEX.md Part 6](roblox/X_COMMUNITY_INDEX.md)).
- **2D sprite check:** play the animation over a plain grid. If a belt or head bobs while the feet should stay still, the art shifted inside its sprite cell. Keep one consistent sprite origin and equal cell sizes.

- **Biomechanical AI Locomotion & Ground-Contact Checks:** Before generating 3D walk/run keyframes with an AI agent, specify explicit gait parameters (cadence, stride length, torso lean), anatomical joint limits (rotation, wrist deviation, elbow flexion), hybrid **IK foot planting + hip-driven FK leg recovery**, pelvis–torso counter-rotation + head stabilization, shoulder→elbow→wrist timing offsets, and automated checks for foot sliding, joint snapping, and loop continuity. For deterministic Blender BVH prototypes with knee-angle and ground-contact (`lowest_cm`) CSV verification, see MIT [`na-bey/gait-motion`](https://github.com/na-bey/gait-motion). *(Note: `gokayfem/conceptual-smooth-rigging` has no license and is rejected for code reuse; `scenario-labs/blender-plugin` is GPL-3.0 offline Blender editor-only.)*
- **Modular Procedural Hair (VHBM) & Layered Cloth (NeDO):** For complex character hair, prefer **Virtual Hairdressing-Based Modeling (VHBM)** — start from a reusable 3D straight-hair base and cut/part/braid procedurally in 3D rather than sculpting brittle meshes from 2D art. Neural multi-layer cloth solvers like **NeDO** (arXiv:2612.31513v1) are strong for offline/baked cloth caches and hero desktop scenes; bake or use bone-driven secondary motion for mobile/Roblox/WebGL.

### 6.3 Game Feel & Camera
- **Weight comes from acceleration and braking.** Compare **A** (instant response) with **B** (short acceleration ramp plus stronger braking) while keeping top speed and collision shape identical, using time-based motion and normalized diagonal input. Show speed, stopping distance, and a short position trail.
- **Fix feel before enlarging pickup range.** If players keep missing a pickup, try stronger braking or clearer feedback before growing an invisible interaction radius. A huge pickup circle hides the problem until two objects sit close together.
- **Follow cameras:** compare a camera attached to the character body (bobs with every step) against one following a smoothed target. Keep the character, feet, and the next stretch of floor in view. Test backing into a corner, circling obstacles, passing under doorways, and sudden stops, and keep walls from hiding the player.
- **Offer a reduced-motion option** with no head bob or impact shake (pairs with the accessibility gate in §5).

### 6.4 Playable-Route & Edge-Case Tests
Before a playtest handoff, run and record these checks from a known reset state:
1. Walk into a wall **diagonally** (corner snagging).
2. Hold the interact key on the objective.
3. Try the locked door or goal **before** meeting its condition.
4. **Restart while carrying** the objective item, then return to where it was. Make sure a second, invisible copy cannot be picked up and the item respawns correctly.
5. Walk the shortest winning route and save the input sequence.
6. Record manual checks separately from automated checks.

**Quiet first-time player test:** when possible, watch someone who has not read the design try the game, without coaching. If they find the goal and finish the loop, the game reads clearly. If they spend a long time fighting scenery (for example trying to climb a decorative pipe), fix the signposting, not the scenery.

### 6.5 HUD & Layout Stress
- At each key moment, show the smallest message that says **what changed and what to do next** (for example "Battery loaded" / "Return to the door").
- **Stress the layout:** swap in the longest real names, try odd values, and rotate to landscape. Check phone portrait (about 390 x 844) and desktop (about 1280 x 720), plus keyboard focus and failed-media states.
- **Judge HUDs in motion, not only in stills.** Record about 5 seconds of play and see whether a label crosses the player or the goal while turning.

### 6.6 Independent Review
- Give the reviewer the brief, the output, and the test criteria, without the builder's reasoning, conclusion, self-assessment or confidence. Have it **record its findings before reading the builder's own notes**, and check by an alternate route such as its own playtest instead of reusing the builder's screenshots. Use both views in any fix. See [Blinded Independent Verification (Protocol 27)](../playbooks/blind-independent-verification.md).
- Each issue should name the exact angle, frame, input sequence, or dimension where it can be seen. Separate broken requirements from taste preferences, and rank the few most useful changes.
- Say which good details the next edit must preserve, and list anything that could not be checked.
- **Calibrate the reviewer** with a deliberately bad candidate (for example a floating foot or a moved light). If it still says "looks polished," do not trust its praise.
- Skills worth keeping produce evidence you can look at: a marked-up image, a list of broken links, or a replay of the route where the player got stuck.

### 6.7 Trailers & Clips (Optional)
- Build launch clips around the game's one-sentence hook, and keep the key moment understandable **on mute**.
- Make the vertical edit with **its own framing**, not a center crop of the widescreen cut.
- Check sound sync by trying the effect about 2 frames early and 2 frames late. Leave a short quiet gap around a dramatic beat.
- For loops, the frame after the last one should be the first frame again.
- **Deterministic code-rendered trailer / thumbnail pipeline (`render(t)`):** AI agents are weaker at manual video timelines and great at pure functions. Build animated trailers, store clips, and title cards as deterministic code exposing `render(t)` (zero CSS time transitions, **seeded randomness** instead of `Math.random()`, wait for images to decode), step frames via headless Chrome/Playwright into `ffmpeg` (`x264`, `crf 17`), and mux audio last.
- **Contact sheet, beat sync & frame-one rule:** before running a full render, export a **keyframe contact sheet** of the busiest moments, review and fix it, sync the main cut to the music's loudness jump (the drop), and ensure **frame 1 already shows the game** (never start on a black frame). Split multi-role motion work via files (`shots.md`, `/scenes`), not raw chat transcripts. Do not repeat the starting pose as an extra end frame. Review the join as a strip of frames across it.

- **Optional Agent HTML-to-Video Editor:** [`heygen-com/hyperframes`](https://github.com/heygen-com/hyperframes) (**Apache-2.0**) complements deterministic `render(t)` + `ffmpeg` pipelines when agents need an HTML-authored trailer/clip editor.

### 6.8 Vetted Open-Source Tools From the Same Article (Live-Checked December 27, 2026)
At the time, only permissively licensed, game-relevant repos that were not already listed in this repository were added here. Stars and last-push dates are from the live GitHub API.

| Repository | License | Stars | Last push | Use | Caveat |
|---|---|---:|---|---|---|
| [`0x0funky/agent-sprite-forge`](https://github.com/0x0funky/agent-sprite-forge) | MIT | 9,331 | 2026-12-27 | Agent skills that turn a request into 2D game art: characters, animations, maps. | MIT covers the code, not generated images, which follow the image provider's terms. Do not prompt for characters you do not own. Uses the signed-in agent CLI; API keys optional. |
| [`xikhar/pixelcore`](https://github.com/xikhar/pixelcore) | MIT | 3,825 | 2026-12-27 | Agent skill for pixel-art games and animations. | `ffmpeg` optional for MP4/GIF output. |
| [`jaisurya-dev-art/rigby2d`](https://github.com/jaisurya-dev-art/rigby2d) | MIT OR Apache-2.0 | 785 | 2026-12-24 | Open-source 2D skeletal animation editor; auto-rigs layered PSDs; PixiJS runtime. | Demo/branding assets carry their own demo license. |
| [`majidmanzarpour/blender-game-skills`](https://github.com/majidmanzarpour/blender-game-skills) | MIT | 345 | 2026-12-03 | Agent skills from concept art to a rigged game asset, with review renders and round-trip checks. | Review renders can use Workbench/Cycles without a GPU. |
| [`EL4CTEO/blender-skills`](https://github.com/EL4CTEO/blender-skills) | MIT | 7,879 | 2026-12-26 | Blender workflow agent skills with real-scene tests. | Set `BAS_SKIP_GPU=1` on machines without a graphics context. |
| [`kevintngo/handcraft`](https://github.com/kevintngo/handcraft) | MIT | 541 | 2026-12-17 | 64 hand animations for both hands at 60 fps, with browser preview and export. | Retarget to the game's rig. |
| [`VAST-AI-Research/UniRig`](https://github.com/VAST-AI-Research/UniRig) | MIT | 2,947 | 2026-06-04 | Automatic skeleton and skin-weight rigging for varied 3D models. | Needs a CUDA GPU setup. Always run the deformation test in §6.2. |
| [`gokayfem/image-to-sculpt`](https://github.com/gokayfem/image-to-sculpt) | MIT | 724 | 2026-12-06 | Turns one image into a 3D sculpt measured against that image. | Works without an API key from a cut-out PNG; generated views/depth optionally use a paid key. |
| [`TiElixir/blender-anything`](https://github.com/TiElixir/blender-anything) | MIT | 2,555 | 2026-12-26 | Agent skill that rebuilds a phone-filmed place in Blender at real size. | Verify scale independently when it matters. |
| [`avenoxai/subway-game`](https://github.com/avenoxai/subway-game) | MIT | 20 | 2026-12-12 | Small Three.js time trial where the previous lap becomes part of the next lap. | Reference for a "ghost of your last run" feature, not a starter kit. |
| [`img2threejs/img2threejs`](https://github.com/img2threejs/img2threejs) | Apache-2.0 | 24,018 | 2026-12-28 | Rebuilds a reference object as **editable procedural Three.js parts** with rendered views and uncertainty notes. | Ideal for WebGL/Three.js props; merge/bake materials for runtime crowds. |
| [`achimala/dream-loop`](https://github.com/achimala/dream-loop) | MIT | 2,916 | 2026-12-02 | Target-image → build → **separate vision critic compares screenshot to target** → loop. | Fits Protocol 7 & §6.6 independent visual review; requires vision-capable model. |
| [`RodZill4/material-maker`](https://github.com/RodZill4/material-maker) | MIT | 6,806 | 2026-12-24 | Procedural PBR texture authoring and 3D painting (built on Godot). | GUI-first; optional for procedural PBR textures baked before engine import. |
| [`digitalkeed/blender-agent-skills`](https://github.com/digitalkeed/blender-agent-skills) | MIT | 89 | 2026-12-15 | 8 Blender agent skills covering modeling, materials, lighting, composition, art direction, and rendering. | Optional alongside `EL4CTEO/blender-skills` and `majidmanzarpour/blender-game-skills`. |
| [`wgsxm/PartCrafter`](https://github.com/wgsxm/PartCrafter) | MIT | 2,584 | 2026-04-16 | Turns a single image into **separately editable multi-part 3D meshes**. | Needs CUDA/PyTorch GPU; optional for editable multi-part 3D generation. |
| [`Bndrwe/bob`](https://github.com/Bndrwe/bob) | MIT | 4,427 | 2026-12-27 | Compact agent-oriented 3D modeler & path tracer with `assert`-style geometry checks, skeletons, and GLB clips. | Optional lightweight alternative to Blender for scripted agent modeling. |
| [`pmndrs/postprocessing`](https://github.com/pmndrs/postprocessing) | Zlib | 3,224 | 2026-12-20 | High-performance Three.js post-processing pipeline (bloom, tone mapping, DoF). | Scale down expensive passes on mobile WebGL. |
| [`playcanvas/supersplat`](https://github.com/playcanvas/supersplat) | MIT | 10,896 | 2026-12-26 | Browser 3D Gaussian-splat editor. | Optional for reference or marketing/trailer scenes — not a default gameplay format. |

**Optional, with caveats:** [`microsoft/TRELLIS.2`](https://github.com/microsoft/TRELLIS.2) (MIT image-to-3D, but needs an NVIDIA GPU with at least 24 GB) and [`lightningpixel/modly`](https://github.com/lightningpixel/modly) (MIT local image-to-3D desktop app; needs a local GPU, about 6 GB VRAM for smaller variants). [`HoldMyBeer-gg/blenderwright`](https://github.com/HoldMyBeer-gg/blenderwright) (MIT, 276 stars) is another Blender MCP bridge; the existing Blender MCP entry remains the default.

**Not added at the time (license or fit):** `Tencent-Hunyuan/Hunyuan3D-2.1` and `Tencent-Hunyuan/HY-Motion-1.0` (Tencent community licenses that exclude the EU, UK, and South Korea), `facebookresearch/sam-3d-objects` (custom SAM License), `Stability-AI/stable-fast-3d` (Stability community license, last push January 2025), `freemocap/freemocap` (AGPL-3.0), `amirmushichge/anime-game-builder`, `amirmushichge/blender-cinematic-loops`, `0xCodez/astra-3d-studio`, and `gregzaal/Gaffer` (no license file), `remotion-dev/remotion` (source-available Remotion License: free for individuals, for-profit orgs with up to 3 employees, and non-profits; paid Company License for larger for-profit teams — the deterministic Playwright + `ffmpeg` loop in §6.7 is an MIT/LGPL alternative), `wrong-nebula/sculta` (earlier noted as GPL-3.0; current `main` LICENSE is MIT — install from official npm/releases, not curl-to-shell; Blender/Bob are also alternatives), `anhao/ai-pose-gallery-zh` (third-party images excluded from MIT + adult content behind a toggle — unsafe for kids), plus the article's CAD, electronics, chip-design, and agent-orchestration sections, which are outside game building.

Any of these with a verified license can now be offered through [Informed license choice](../playbooks/informed-license-choice.md), after a security audit. The projects without a license file and the unsafe gallery remain flagged.

### 6.9 Name the Technique, Not the Vibe (Visual Polish Smart Defaults)

Distilled from a vetted December 27, 2026 X post by `@mikewty` (https://x.com/mikewty/status/2137124212347212060) and its replies, rewritten as **silent bot defaults**. The post shows five pro graphics terms, each with a short prompt, turning a browser Three.js scene from flat to cinematic in labeled before/after comparisons.

- **Translate vague visual wishes yourself.** When a creator says "make it more realistic," "make it look cooler," "make it pop," or "make it AAA," do not pass that phrase straight to the builder. Rewrite it internally as the specific techniques that produce the look, each with a visible result to check. Never ask a beginner to learn the vocabulary; the creator only sees the improved result.
- **Match the art style the creator chose.** Use the realism techniques below only when the game's style is realistic or the creator asked for realism. For cartoon, stylized, or pixel-art games, name the techniques that fit that style instead (for example flat shading, outlines, or a limited palette) and keep the same one-technique-at-a-time method.
- **Five named graphics techniques** (use the ones that fit the scene, and only where the engine and target device can afford them):

| Technique | What to ask the builder for | Check in the result |
| --- | --- | --- |
| **Volumetric lighting** | Light rays that break through gaps (tree canopy, windows, doorways) and fade gradually into mist. | Rays are visible and soften with distance; the scene is not just brighter. |
| **Physically based rendering (PBR)** | Materials with roughness, metallic, and normal maps, plus subtle surface imperfections and roughness variation. | Metal, stone, wood, and wet surfaces react differently to light; nothing looks like uniform shiny plastic. |
| **Planar reflections** | Real-time reflections on flat water or mirrors, with slight distortion from ripples. | Surroundings mirror correctly as the camera moves. Reflections redraw the scene, so check frame cost, especially on phones. |
| **Atmospheric perspective** | Gradually lower contrast and saturation on distant objects, plus a subtle haze. | Far buildings and hills read as farther away, giving depth and scale. |
| **Cinematic depth of field (DOF)** | Keep the subject (for example the character's eyes) sharp while the background blurs softly. | Use for portraits, cutscenes, menus, and title shots. Keep strong blur off during gameplay so paths, hazards, and targets stay readable. |

- **Change one technique at a time.** Keep the camera, framing, and the other effects fixed, then compare before and after from the same view (same rule as the A/B revisions in §6.1). This shows which technique actually helped.
- **Name the defect, not the direction.** "The bevels are wrong" or "the water looks flat" gets further than "push it." When reviewing, write each visual issue as a specific, visible problem.
- **Say what must stay the same.** Add a short scope line (for example "keep the character, colors, and camera unchanged") so a polish pass does not restyle the rest of the scene.
- **Pair words with a reference.** When the creator shares a picture or clip, combine it with the named technique and say what to borrow from it (§6.1).
- **Check highlights and tone.** If bright areas blow out to flat white or the image looks over-contrasted, review tone mapping and roughness variation before adding more glow or contrast.
- **Give placed objects a reason.** Plants, props, and clutter should suit where they stand (vines on the sunny side, reeds along the water) instead of being scattered evenly.
- **Watch performance.** After adding expensive effects (reflections, volumetrics, depth of field), check frame rate on the target device and scale effects down on phones.
- **Engine fit:** use each engine's own features. In Roblox, see the lighting and atmosphere presets in [ASSETS_3D_VFX_AUDIO_UI.md §3.2](roblox/ASSETS_3D_VFX_AUDIO_UI.md#32-roblox-native-vfx-pbr--lighting-best-practices). In browsers, Three.js and Babylon.js support PBR materials and post-processing. If an engine lacks a technique, use its closest built-in approximation.
- **Show, don't lecture.** When presenting a polish pass, show the before and after and describe the change in plain words (for example "I added sunbeams and made far buildings look farther away"). Keep technique names out of beginner chat (Core Principle #0).

- **Causal surface wear, editable parts & bake-and-budget check:** give wear a physical cause — split procedural masks into **edge wear, cavity grime, oxidation, scratches, and dust** (exposed edges and contact points wear; sheltered joints collect dust). Author complex 3D assets as **separately editable named parts** for easy revision/animation, then **bake procedural layers into PBR textures** and merge/atlas parts before engine import to avoid **draw-call explosions**. Verify material count and FPS with a **crowd / multi-instance stress test** and ensure all asset sources share **one unified lighting mood**.


### 6.10 Code-Built 3D: When It Helps a Game, and When It Doesn't (Vetted December 28, 2026)

Distilled from a vetted December 27, 2026 X post by `@kenonews` (https://x.com/kenonews/status/2137170889233907760) and its replies, rewritten as **silent bot defaults**. The post shows a detailed Swiss-watch animation rendered from 578 lines of GPU shader/geometry code with no model or texture files, and lists 12 GPU, shader, and code-to-video repos. Apply the useful parts without quizzing the creator (Core Principle #0).

**Unique value kept:**
- **Code-built props are a real option for hard-surface objects.** For mechanical or geometric props (vehicles, machines, crates, stylized buildings), an agent can build the shape from code as **named, separately editable parts** instead of accepting a bloated or broken generated mesh. This matches the editable-parts rule in §6.9 and the Apache-2.0 `img2threejs` procedural-parts approach in §6.8.
- **Watertight procedural booleans:** [`elalish/manifold`](https://github.com/elalish/manifold) (Apache-2.0) is a geometry library for robust, guaranteed-manifold mesh booleans, with C++, Python, and JavaScript bindings. Optional offline tool for cutting holes, combining, or splitting code-built hard-surface props before export. Export the result as a normal mesh/glTF for the engine; it is not a runtime dependency.
- **Second-brief editability test (from a reply):** the real test of a code-built asset is the next request — *"same object, different part and a brushed finish."* If that change means rewriting most of the code, the asset is not really editable. Build parameters (sizes, parts, materials) as named values so revisions are small.
- **Judge surfaces, not just shapes (from replies):** on metal and glossy props, reflections and highlights expose bad surfaces. Review roughness/metalness and highlights from several angles, and check the clay render (§6.1).
- **Keep parts separate (from a reply):** generated models often fuse parts that should move separately (for example wheels fused to a car body). Check that moving parts are separate before rigging or animating.

**Question the hype (Protocol 16):**
- "0 KB of 3D models" describes the source code, not the runtime cost: the post itself reports **614,028 triangles** for one watch. Triangle count, draw calls, and shader cost still decide mobile FPS.
- The demo is a raw **Apple Metal** shader render on an M1 laptop — an offline product-reveal pipeline, not a game runtime. Roblox, Godot, Unity, and mobile browsers cannot ship raw Metal code. For games, code-built geometry must be exported or rebuilt as engine-native parts, meshes, or engine shaders.
- Code-built 3D suits hard-surface props and product/trailer shots. Characters, organic shapes, rigs, and animation still need normal modeling, rigging, and the checks in §6.2.

**Repo vetting (licenses read from each repository's license file, December 28, 2026):**

| Repository | License | Decision |
|---|---|---|
| [`elalish/manifold`](https://github.com/elalish/manifold) | Apache-2.0 | **Added (optional offline tool)** — robust watertight booleans for code-built props. |
| [`mrdoob/three.js`](https://github.com/mrdoob/three.js) | MIT | Already covered (WebGL pack). |
| [`bevyengine/bevy`](https://github.com/bevyengine/bevy) | MIT OR Apache-2.0 | Already covered (optional Rust pack in the roadmap). |
| [`FFmpeg/FFmpeg`](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ as a CLI tool (GPL parts only if enabled) | Already covered (trailer pipeline, §6.7). Use as a command-line tool only. |
| [`gfx-rs/wgpu`](https://github.com/gfx-rs/wgpu) | Apache-2.0 OR MIT | Not added — low-level Rust GPU API; engines already hide it from beginner game work. |
| [`shader-slang/slang`](https://github.com/shader-slang/slang) | Apache-2.0 WITH LLVM-exception | Not added — shader compiler for custom renderers; no beginner game-building need. |
| [`taichi-dev/taichi`](https://github.com/taichi-dev/taichi) | Apache-2.0 | Not added — Python GPU kernels for simulation/graphics research; not a game runtime for this audience. |
| [`mitsuba-renderer/mitsuba3`](https://github.com/mitsuba-renderer/mitsuba3) | BSD-3-Clause | Not added — offline differentiable research renderer; engines' own renderers cover game lighting. |
| [`ManimCommunity/manim`](https://github.com/ManimCommunity/manim) | MIT | Not added — math explainer animation; not gameplay. Could be revisited only for tutorial/explainer videos. |
| [`rerun-io/rerun`](https://github.com/rerun-io/rerun) | Apache-2.0 OR MIT | Not added — robotics/spatial telemetry visualizer; not a game tool. |
| [`wrong-nebula/sculta`](https://github.com/wrong-nebula/sculta) | MIT *(re-verified on `main`; earlier GPL-3.0 note outdated)* | **Permissive (with install caveat)** — install from official npm/releases rather than curl-to-shell scripts. |
| [`remotion-dev/remotion`](https://github.com/remotion-dev/remotion) | Source-available Remotion License (free for individuals, for-profit orgs up to 3 employees, and non-profits; paid Company License for larger for-profit teams) | **Offer with informed choice** — source-available license, not an open-source license. |

A reply suggested `mfranzon/print3d` (MIT), a 3D-printing skill; skipped as unrelated to building playable games.

### 6.11 Free 3D Model Sources for AI-Built Games: Download the Model, Don't Code the Shape (Vetted December 28, 2026)

Distilled from a vetted December 27, 2026 X post by `@ryuhyun_dev` (https://x.com/ryuhyun_dev/status/2137173904590594256), its link reply, and its four screenshots. Written in Korean; translated here. Silent bot defaults — never quiz the creator about asset sites (Core Principle #0).

**Core workflow takeaway (Reuse-First):** when a game needs a 3D object, do not make the AI build every shape from code or primitives. Download a ready, license-checked model file and hand it to the AI with *"use this model to build it."* The AI then places, scales, recolors, rigs, optimizes, and scripts the model. This is faster, looks better, and avoids broken procedural geometry. Code-built props (§6.10) stay the fallback for simple hard-surface shapes that no library covers.

**The four sources, live-checked December 28, 2026:**

| # | Source | Live URL | Verified license | Attribution | Formats | Best for |
|---|---|---|---|---|---|---|
| 1 | **SimReady GLB** (community conversion by `codepawl` of NVIDIA SimReady assets) | Viewer: https://huggingface.co/spaces/codepawl/simready-glb-viewer · Files: https://huggingface.co/datasets/codepawl/simready-glb · Original: https://huggingface.co/datasets/nvidia/simready-assets | **CC BY 4.0** (dataset cards of both repos, every `metadata.jsonl` row, and the per-asset `LICENSE.txt` in the NVIDIA source) | **Yes** — credit NVIDIA SimReady, link the source dataset and the CC BY 4.0 license, and note changes (for example "decimated and converted") in the game credits or description | `.glb` in several variants (see below) | Realistic props: 2,595 models (food 531, kitchenware, boxes, hand tools, engines, furniture, appliances, signs). Compressed from 228.1 GB to 3.2 GB; download single files. |
| 2 | **Poly Haven — Models** | https://polyhaven.com/models (License: https://polyhaven.com/license) | **CC0 1.0** | No | `.gltf`, `.fbx`, `.usd`, `.blend` + PBR textures at 1K–8K | Realistic props: **522 models** confirmed via the public Poly Haven API (cameras, chairs, tools, furniture, food, nature). Already documented; confirmed here. |
| 3 | **Kenney — 3D** | https://kenney.nl/assets/category:3D | **CC0 1.0** (Car Kit page shows "CC0 License", 45 assets) | No | `.glb` / `.fbx` / `.obj` kits | Toy-like, cohesive low-poly sets: cars, city, dungeon, mini kits, characters. Already documented; confirmed here. |
| 4 | **Quaternius** | https://quaternius.com (License: https://quaternius.com/license.html · FAQ: https://quaternius.com/faq.html) | **CC0 1.0 for 82 of 84 packs; QAL v1.0 for 2 packs** (see caveat) | No | `.fbx`, `.glb`/`.gltf`, `.blend`, `.obj` | Rigged, retargetable characters and monsters, animation libraries, stylized city/nature/medieval kits. Already documented; license detail corrected here. |

**Caveats the bot must apply (Protocol 16 — question the post):**
- **SimReady GLB needs credit.** The post is right that #1 requires crediting NVIDIA and #2–#4 do not. Log every SimReady model in `ASSET_LEDGER.md` as `CC-BY-4.0` with the credit line, for example: *"3D model '<asset>' by NVIDIA SimReady (https://huggingface.co/datasets/nvidia/simready-assets), licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); modified: <changes>. GLB conversion by codepawl/simready-glb."* CC BY 4.0 does not license trademarks, so skip any model that carries a real brand logo.
- **Pick the right SimReady file variant.** The default `glb/` files **require** `EXT_meshopt_compression`, `KHR_mesh_quantization`, and `EXT_texture_webp` (checked on `fireExtinguisher_abc_a03.glb`), so engine importers that do not support those extensions can fail. Use **`engine/<asset>/<asset>.glb`** (no meshopt or quantization, JPEG textures) for Roblox Studio, Godot, Unity, and Unreal. Use `glb/` or `glb_ktx2/` for Three.js/Babylon.js with the meshopt decoder, and `mobile/` (about a quarter of the triangles, KTX2 textures up to 512 px) for phones. `lods/` files also require meshopt + KTX2.
- **SimReady models are heavy.** Across all 2,595 models the median is **28,060 triangles**; only 1,177 are at or under 20,000 and 749 at or under 10,000 (from `thumbs/metadata.jsonl`). The sample fire extinguisher has 109,112 triangles in `engine/` and 6,539 in `lod3`. Roblox `MeshPart`s cannot exceed **20,000 triangles**, so decimate in Blender (or with `glTF-Transform`, MIT) before upload, and check mobile FPS everywhere. Prefer Kenney/Quaternius low-poly kits for stylized or mobile-first games; use SimReady/Poly Haven for realistic props on capable targets.
- **SimReady physics data is optional.** 2,587 files carry rigid-body, mass, and collider data, and 929 carry joints (doors, drawers, wheels, lids) as `KHR_physics_rigid_bodies` and node extras. Game engines ignore these on import; rebuild simple hinges or doors with the engine's own joints if needed. Moving parts are separate nodes, which fits the editable-parts rule (§6.9).
- **Quaternius is not all CC0.** The Bestiary – Dungeon Monsters Kit and Characters – Fantasy Races kit are licensed under the **Quaternius Asset License (QAL) v1.0** (updated August 28, 2026). QAL allows free personal, educational, and commercial use in games with no credit, but **forbids reselling or redistributing the assets themselves** as assets, packs, or templates. Fine inside a finished game; never bundle QAL files into a downloadable asset pack or template.
- **Some Quaternius kits are only partly free.** 14 of 84 packs show "A portion of the kit is completely free" plus a paid **Source** version (full content, `.blend` sources, and for MegaKits ready Unity/Godot/Unreal projects). Use the free Standard download by default. Never buy a Source version or pledge on Patreon without the creator's explicit approval (spending money).
- **Match the art style.** SimReady and Poly Haven are photoreal; Kenney and Quaternius are stylized. Do not mix photoreal props into a toy-like world without a deliberate style choice.

**Engine fit:** `.glb`/`.gltf` imports into Roblox Studio (3D Importer), Godot 4, Three.js/Babylon.js, Unity, and Unreal Engine 5 (use each engine's glTF import path, or convert to `.fbx`). `.fbx` (Poly Haven, Kenney, Quaternius) is the fallback for Unity and Unreal.

**Reply noted:** one reply agreed that giving the AI a reference file first is the practical habit. No new sources.

### 6.12 Weekly Discovery Additions (Vetted December 28, 2026)

Licenses were read from each repository's LICENSE file (and third-party notices where present).

| Resource | License (verified) | Use | Caveat / Status |
|---|---|---|---|
| [`HarukiExplorer/TsubuNova`](https://github.com/HarukiExplorer/TsubuNova) | MIT (LICENSE); bundled 42-sound bank built from CC0 BigSoundBank recordings | Offline browser 3D VFX editor: combine particles and shaders from 256 parts / 88 presets, orbit and preview, then export to **Unreal Engine 5.8**, **Unity 6**, **Godot 4.8 .NET**, or a fixed-view transparent **PNG flipbook** atlas with JSON timing. Optional local MCP server for Codex/Claude. No API key needed for editing. | **Optional** VFX authoring tool. Engine exports target the listed versions; for Roblox or lighter web builds prefer the PNG flipbook (Roblox `Grid8x8` = 64 frames). Optional Stable Audio SFX generation downloads separate model weights under their own terms — skip it unless those terms are checked. Runs locally via Node.js 22.15+ or the Windows build. |
| [`selimagirel/OpenGameKit`](https://github.com/selimagirel/OpenGameKit) | MIT (LICENSE); notices separate artwork rights | Local-first pixel-art and retro-audio toolkit: OpenFX (effects, weapons, HUD widgets, screens), OpenSFX (seeded 4-voice synth), OpenTile (47-mask auto-tiling, level generators), OpenSprite (rigged 2D characters). 223 presets, 7 agent skills, CLI `ogk`, Godot 4 `.tres` and Tiled `.tmj` export. Node.js 22.12+, no cloud keys. | **Caveated.** Procedural characters are MIT and redistributable, but the supplied Onyx, Sky, and Ruby reference sheets are marked `redistributable: false` — use procedural or creator-owned art in anything shared or shipped as a kit. Overlaps `agent-sprite-forge` / `pixelcore` for AI 2D art; pick one. Skill audit clean. |

### 6.13 OpenGame Character & UI Databases, and RaySynapse (Vetted December 28, 2026)

Distilled from two vetted X posts shared on December 28, 2026: `@0xRishi` introducing the OpenGame Game Character Database (https://x.com/0xRishi/status/2137546230096134358, with its thread, license replies, and quoted Game UI Database post) and `@georgevibing` introducing RaySynapse (https://x.com/georgevibing/status/2137553829398806776, with its replies). Silent bot defaults — never quiz the creator about asset sites or renderers (Core Principle #0).

#### 6.13.1 OpenGame Game Character Database (GCD) — rigged, animated characters

| Item | Verified detail (live-checked December 28, 2026) |
|---|---|
| Browse | https://opengame.io/gcd · Blog: https://opengame.io/blog/introducing-opengame-gcd |
| Catalogue repo | https://github.com/opengamehq/game-character-database (catalogue, taxonomy, and animation lists only; the models are hosted by OpenGame, not in the repo) |
| Size | **2,375 characters** in `data/catalogue.json` (the post says 2,300+) and **168 animations** in `data/animations.json` (the post says 160+) |
| Files | Plain glTF 2.0 `.glb` (character alone, or `model_with_animations` with all 168 clips inside, each clip named by its animation id), an `.fbx` zip for Unity/Unreal, and a `small` web copy. T-pose and A-pose pictures from four sides. |
| Rig | 1.8 m tall, stands on the ground, faces +Z, humanoid skeleton with **Mixamo bone names**. The animations are Mixamo animations, and a looping clip stays in place, so the game moves the character. |
| Agent access | Remote HTTP MCP at `https://characters.opengame.io/mcp` (no key; answered a live `initialize` call). Tools: `search_characters`, `get_character`, `list_animations`, `get_animation`, `list_types`, `get_my_library`. Open read-only API `https://characters.opengame.io/v1/characters?q=knight&style=anime`. CLI `npx @opengamehq/cli characters search ...` / `characters get ...` (CLI package license Apache-2.0). |
| Tags | Art style (stylized-3d, photoreal, anime, storybook, retro-low-poly, painterly), genre, role, body type. |

**License (custom "OpenGame Game Character Database License", in force December 26, 2026; GitHub reports `NOASSERTION`):** free for you or your team to use, change, and ship inside your own games, **including games you sell, with no credit needed**. A character inside a finished game, including a browser game whose files the player's browser downloads, is not redistribution. **Do not redistribute the characters or animations**, even for free, and do not put them in a package, asset pack, template, starter kit, library, dataset, or tool. If someone else wants a character, link them to https://opengame.io/gcd. No trademark license. The repository's own code is MIT (`LICENSE-CODE.md`), which does not cover the characters. Treat GCD like the Quaternius QAL kits (§6.11): fine inside a shipped game, never bundled into anything shared as assets. Log it in `ASSET_LEDGER.md` as "OpenGame GCD License (custom): in-game use OK, no redistribution".

**Caveats the bot must apply:**
- **Very heavy meshes.** Across all 2,375 catalogue entries the triangle counts run from **44,999 to 223,239**, with a **median of 188,756**. **None** is at or under 20,000, and only 9 are at or under 100,000. Roblox `MeshPart`s cannot exceed **20,000 triangles**, so a GCD character needs heavy decimation that can damage the rig and skin weights. Prefer CC0 Quaternius or KayKit rigged characters for Roblox and mobile-first games; use GCD for desktop, Unity, Unreal, Godot, or browser games on capable devices, and check FPS after import.
- **Pick the right file.** Use `model_with_animations` for three.js, Babylon.js, Blender, and Godot; use the `fbx` zip for Unity and Unreal. The `small` copy is about half the download size but needs `KHR_draco_mesh_compression` and `EXT_texture_webp`, so Godot, Unity, and Unreal refuse it. It is for public web pages only.
- **Not every skeleton is the same.** 2,333 of 2,375 characters have 52 bones, but 42 have 22, 28, 34, 40, 46, or 56 bones (several mechs, quadrupeds, and compact characters). Check the bone count in the catalogue before assuming one animation set retargets onto every character, and preview the clip on the chosen character.
- **Agent workflow (from the repo's `AGENTS.md`):** settle the art style first, then the role, because styles do not mix well in one game. Offer two or three candidates with their `page` links so the creator can see them move, then download the file for the target engine.
- **Starter prompt published by the author:** "Add the OpenGame Game Character Database (https://opengame.io/gcd) as an MCP server named 'opengame-game-character-database'. It is a remote HTTP server at https://characters.opengame.io/mcp and needs no API key." Adding an MCP server changes the agent's configuration, so do it only when the creator wants it; the open API and direct downloads work without any setup.

#### 6.13.2 OpenGame Game UI Database — UI reference screens (quoted post)

The GCD post quotes `@0xRishi`'s December 21, 2026 launch of the Game UI Database (https://x.com/0xRishi/status/2135016470954271008): **15,112** interface screens in **1,574** complete sets (title, menu, HUD, inventory, map, settings, results), each set with a six-second gameplay clip. Browse https://opengame.io/gui; repo https://github.com/opengamehq/game-ui-database; remote MCP `https://gui.opengame.io/mcp` (no key; live `initialize` answered); API `https://gui.opengame.io/v1`.

- **License (custom "OpenGame Game UI Database License" v1.1, December 20, 2026; GitHub `NOASSERTION`):** free to use, copy, modify, and display for any purpose, including as design reference, as input to software and AI models, and inside shipped products, with no credit needed. Do not sell the pictures or clips themselves or repackage them as a paid stock library or dataset. Keep the license and `NOTICE.md` with redistributed copies.
- **`NOTICE.md`:** each set is an original concept; the released game named as "Inspired by" keeps all rights in its own art, interface, names, and trademarks. Use the screens as **reference for layout, hierarchy, and style**, then build an original UI. Never copy a named game's logos, names, or trade dress.
- **Console-game feel for menus (from the post quoted one level deeper, https://x.com/0xRishi/status/2128541923648622679):** loading screens, onboarding, menus, and HUD interactions are the player's first impression. Make them look, feel, and sound like a console game rather than a website: tasteful hover and click sounds, tactile buttons with depth instead of flat text or SaaS-style buttons, and cinematic in-game backgrounds behind menus and loading screens instead of static images or gradients. Keep this within the accessibility and reduced-motion defaults.

#### 6.13.3 RaySynapse — optional alpha renderer for Windows and WebGPU

[`georgevibing/raysynapse`](https://github.com/georgevibing/raysynapse) — **MIT** (LICENSE file; npm package `raysynapse` also MIT). A C++23 renderer with shared Slang shaders that builds the same game as a Windows Direct3D 12 executable and a WebGPU browser page, plus a TypeScript/WebGPU path (`npx raysynapse new my-game`). Blender is the level editor. Virtual geometry is on by default for models with 10,000+ triangles (plants from 1,000), splitting them into clusters and falling back to detail levels where it cannot run.

- **Status: developer preview / alpha.** Latest release `v0.1.0-alpha.12` (December 27, 2026); the README says the API can still change between releases and several optional effects have known limits in motion. The author confirmed in replies that it is "still in alpha", called "Unreal is cooked" clickbait, and said UE5 benchmarks are still to come. The "3.68 billion triangles, under 4 million drawn" figure is the author's demo claim, not an independent benchmark.
- **Platforms:** Windows 10/11 (Direct3D 12) and desktop Chromium (WebGPU) are supported; phones only where the browser provides WebGPU. No native macOS, Linux, mobile, or console backend, and no visual editor. macOS would go through WebGPU in a wrapper for now.
- **Agent loop worth borrowing (`docs/agents.md`):** `npx raysynapse shot` or `./dev check --json` plays the game without a window and returns pictures, errors with file and line, and a list of what floats, sinks, or is too dark; `./dev measure --against before --json` checks whether a change made the game slower. Errors name their fix. The docs note that numbers do not judge beauty, so a person or agent still has to look at the picture. Playing needs a graphics card.
- **Bot default:** do not switch a creator to RaySynapse. Keep Three.js, Babylon.js, PlayCanvas, Godot, Unity, or Unreal as the defaults; mention RaySynapse only as an optional experimental renderer for advanced creators who want one C++ codebase for Windows and WebGPU, and pin the alpha version.

### 6.14 Video-Driven Facial Performance in Blender, Checked Against the Source Frames (Vetted December 28, 2026)

Distilled from a vetted X post by `@davydov_ai` (https://x.com/davydov_ai/status/2137202552768798763) and the full prompt the author posted in a reply (https://x.com/davydov_ai/status/2137205791438290989). The post is a side-by-side video: left, Opus 5.0 + Blender; right, Opus 5.6 + Blender + UE MetaHuman + Suno + WebGL + shaders. The right-hand performance is credited to `@LOOKMOM`. Silent bot default — apply the checklist without quizzing the creator (Core Principle #0).

**The net-new nugget is the prompt's structure, not the model comparison.** It turns "animate a face from a video" into a spec with named references, a face topology, per-part motion rules, and a fixed test-frame review before the full render:

1. **Name what each reference controls.** The video is the source of all motion, timing, framing, and audio; a screenshot is the target look. Say this explicitly so the agent does not copy the look from the video or the motion from the still.
2. **Run Blender headless and self-review.** Script the build with Python (`bpy`), run Blender from the command line, look at the renders, and fix what looks wrong before moving on.
3. **Start the face from a known topology.** Use the MediaPipe canonical face mesh topology (468 vertices), add subdivision, and cut real openings for the eyes and mouth. Build eyeballs, upper teeth, tongue, dark mouth interior, brows, hair, neck, and clothing as separate objects, and check that no gaps show between face, neck, and hair from any angle in the video.
4. **Drive motion from tracked landmarks.** Track every frame with MediaPipe Face Landmarker (478 3D points, including the irises), drive the face vertices from those landmarks with light smoothing so the motion does not jitter, and let the head transform carry the hair and upper neck while the shoulders stay still. Face Landmarker also outputs 52 ARKit-style blendshape scores and a facial transformation matrix, which can drive shape keys or a head bone instead of raw vertices.
5. **Write acceptance checks for the face:** eyelids close fully on every blink; lip shapes match closed, "oh", and wide open; teeth show only when the mouth opens; irises follow the tracked gaze.
6. **Match the source clip's output:** same framing, resolution, fps, and length as the video, with the original audio kept in sync. The prompt uses Eevee and an orthographic camera for a front-facing portrait.
7. **Review fixed test frames side by side before the full render.** Render 8 test frames chosen for what breaks faces: neutral, blink, "oh", widest mouth, both head-turn extremes, smile, and the last frame. Put each next to the matching video frame, list the differences, fix them, and repeat until pose, eyes, and mouth match. Only then render the full video. This pairs with the all-frames strip review in §6.2: the paired test frames check fidelity to the reference, and the strip checks continuity.
8. **Deliver with an honest gap list:** the `.blend` file, the Python script, the final MP4, and a short list of what still does not match.

**Verified (live-checked December 28, 2026):** [`google-ai-edge/mediapipe`](https://github.com/google-ai-edge/mediapipe) is **Apache-2.0** (GitHub license field and LICENSE file; PyPI `mediapipe` 1.5.0 lists Apache 2.0). The Face Landmarker model card ("MediaPipe Face Mesh V2") says it is licensed under Apache 2.0 and describes 478 3D landmarks, including 10 iris landmarks. `mediapipe/modules/face_geometry/data/canonical_face_model.obj` has **468** vertices and `face_model_with_iris.obj` has **478**, matching the prompt. Docs: https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker (478 landmarks, 52 blendshape scores, facial transformation matrices; IMAGE, VIDEO, and LIVE_STREAM modes).

**Caveats:**
- **The comparison is not controlled.** The two sides differ in model version *and* tool stack, so the post does not show how much of the gain comes from Opus 5.6 alone. A reply asked for Opus 5.6 + Blender without the other tools; the author answered that the labels are correct and that the goal was to show how much Opus has progressed. The video overlay reads "one prompt, two terminals, both in blender". Treat it as a showcase.
- **The posted prompt describes the stylized look** ("not photoreal: no pores, no hair strands", plastic-like skin, mid-poly), which matches the left panel. The photoreal right panel lists MetaHuman, Suno, WebGL, and shaders, and no prompt for that pipeline was posted.
- **Cost:** the author said in a reply that the render alone took 3 hours (3,984 frames at 48 fps in the overlay). Budget render time, and use the 8 test frames to catch mistakes before paying for a full render.
- **Game fit:** this builds an offline rendered performance (cutscene, trailer, dialogue portrait, reference for facial animation). It is not a runtime character pipeline. For in-game faces, reuse rigged characters (§6.11, §6.13) and retarget.
- **Likeness and rights:** only drive a face from a video the creator owns or has permission to use, and do not recreate a real person's face or voice without their consent. Suno and MetaHuman are proprietary services with their own terms; they were not added as recommended tools.

### 6.15 Polish One Complete Cell, Then Multiply It: Waves, Plain-Words Feedback, and Parallel Copies (Vetted December 28, 2026)

Distilled from a vetted December 28, 2026 X post by `@iamfounder_` (https://x.com/iamfounder_/status/2137574387012518383), a 28-second showcase of a browser WW1 sniper game, and the full course article it quotes, "How to build your own game with Opus 5.6 in 24 hours (Full Course)" (https://x.com/iamfounder_/status/2137186825945202750). Rewritten as **silent bot defaults**. Apply them without quizzing the creator (Core Principle #0).

**Production pattern (net-new):**
- **One complete cell first.** A *cell* is one small, complete piece of the game: a place, the hero, enemies, light, and sound (a village, a mission, a level, a room, a boss fight). The first cell is the playable demo. Stay on it until it is fun, then polish it before building anything else. This extends the vertical-slice rule: the slice must also be *finished to standard*, not just fun in greybox.
- **Polish the cell before multiplying it.** Everything in the first cell (style and colors, hero and clothes, enemies, movement, weapons, attacks, combat feel, sound) is reused by every later area. Fix small flaws while there is one cell, or the same flaws get copied into every later one. The polish pass adds nothing new. It lists and fixes: objects that sink into each other or float, feet that slide, bodies that shake or jerk, holes, visible seams, flickering, places where the player gets stuck or passes through a wall, and moments when the game slows down or freezes. Then re-check and hand it to the creator to play. These overlap the checks in §6.1, §6.2, and §6.4; the new part is doing them as one gate **before** new areas are built.
- **One wave, one goal, and the creator's fixes come first.** A wave is one round of work: the lead splits it across agents, puts the result together, checks it, and asks the creator to play. Later waves each have one goal, such as fixes, more to do (enemies, weapons, upgrades, tasks, saves), one big scene (a boss, an explosion, the ending), realism, graphics, or polish. Keep the creator's reported fixes ahead of new features, bring back the agents that already know a part, and save a working build after every wave.
- **Diagnose fun before graphics.** In the author's cyberpunk build the graphics were reworked twice, but the real problem was the movement. When a creator keeps saying a scene looks wrong, also check movement, controls, and feel before spending another graphics wave.
- **Plan the whole game before adding cells.** Once the first cell is polished, agree on the rest of the story before building more: what the hero wants, who stands in the way and why, the question that keeps the player going, the twist and ending, what there is to do in each place besides fighting, and how difficulty rises and what the player earns. Keep it simple enough to retell in one minute. Then split it into cells, **one cell per chapter**, each with its place, quest, what is new (enemy, weapon, or boss), difficulty, rough minutes, and why the player wants to go further. Build nothing new until the creator agrees.
- **Multiply in parallel, isolated copies.** Later cells can be built two or three at a time, each in its own isolated copy of the project (for example a separate git worktree or clone), so one team cannot break another. Each new cell reuses the first cell's style, hero, combat, and sound. Only the lead changes anything shared. Polish each cell like the first, merge them **one at a time**, and check the whole game after every merge, so the game stays playable after each one.
- **Plain-words playtest feedback.** Creators do not need technical terms. Invite notes in the form *where* + *what I saw* + *what I wanted*, plus *what I liked, so nobody changes it*. "It feels soft" is a real task: the bot translates it into concrete changes, for example a short freeze on impact, stronger enemy recoil, a small camera push, and a deeper hit sound (see the juice pass in [D10](../textbook/domains/D10-vfx-audio-and-game-feel.md)). "Make it better" is not actionable; ask one short question about where and what felt wrong. Do not trust the agents' own checks over the creator's eyes: tests catch crashes, not a wrong feeling, and only the player can say a sound is annoying.
- **Show references before code.** Put what inspires the creator (lore, 3–5 style pictures, the hero, a game that plays the way they want, music) in one reference folder, have the agent pitch the game and the player's path from first step to ending, and agree on it before writing files or code. Names, characters, story, and music must be original, even when the creator names a favorite game or film as the mood.
- **Graphics waves compare against the references.** For a graphics-only wave, each agent screenshots its part, compares it with the reference folder, and redoes what looks cheap, then repeats. The article says the model "knows what AAA looks like," but this repo keeps the §6.9 rule: turn "make it AAA" into named techniques, change one at a time, and check FPS on the target device. Use the reference comparison to *find* what looks cheap, and named techniques to *fix* it.

**Agent coordination files (mostly already covered):** the article's three files map onto existing practice: the game description is `GAME_SPEC.md`, the asset source-and-license list is `ASSET_LEDGER.md` (Protocol 3), and file handoffs are in [D17](../textbook/domains/D17-ai-agents-and-production-workflow.md). One useful detail kept: list the events that parts use to talk to each other, with the exact data and units each event carries, so agents working on different parts agree. One folder per part with one owner fits the same idea.

**New resources (licenses read from each source, December 28, 2026):**

| Resource | License (verified) | Use | Caveat / Status |
|---|---|---|---|
| [Clearwater](https://github.com/Aureliengmz/clearwater) ([demo](https://aureliengmz.github.io/clearwater/)) | MIT (LICENSE) | Real-time photoreal **shallow water** in a single HTML file: WebGL2, no libraries, no build step, no external assets. FFT waves, interactive ripples, caustics, refraction, adaptive resolution. | **Optional reference** for browser water. Study or adapt the shader code into the game's own renderer (Three.js, Babylon.js); it is a tech demo, not a game template. Needs WebGL2 with float render targets. |
| [Tidewater](https://github.com/dgreenheck/tidewater) ([demo](https://dgreenheck.github.io/tidewater/)) | MIT (LICENSE); `CREDITS.md` lists third-party assets: CC0 Freesound audio, CC0 Poly Haven scans, MIT Microsoft Rocketbox characters, OFL/Apache fonts | Browser island fishing game with a high-end ocean: four-cascade FFT ocean, breaking shore waves, swash, boat wake, caustics, underwater view, physically based sky and volumetric clouds. Useful as a **reference implementation** for ocean, sky, and water-game loops (line-tension fishing, selling catches, gear upgrades). | **Optional reference, heavy.** Runs on **WebGPU** only and targets a high-end GPU; the first load compiles several hundred shaders and can take a minute or more. Its own small engine, not Three.js. Keep third-party asset credits with any reused assets. Not a mobile default. |
| [Open Source 3D Assets](https://github.com/ToxSam/open-source-3D-assets) ([site](https://www.opensource3dassets.com/)) and [Polygonal Mind CC0 GLB models](https://github.com/ToxSam/cc0-models-Polygonal-Mind) | Registry metadata **CC0 1.0** (LICENSE); model repo **CC0-1.0**; all 18 listed projects marked CC0 | 991 GLB models from Polygonal Mind's 2018–2023 projects: medieval fair, Egyptian-style tombs, parks, gardens, neon and vaporwave streets, towers, transit, holiday sets. JSON index with direct `.glb` links, ready for any engine. | **Added (CC0 reuse source).** Stylized metaverse art: match the game's style, check triangle counts against the platform budget (Roblox `MeshPart` limit 20,000), and log each file in `ASSET_LEDGER.md`. The registry README says individual collections state their own license, so confirm CC0 on the collection before reuse. |
| [MakeHuman](https://static.makehumancommunity.org/makehuman.html) | Application source **AGPL-3.0**; bundled base mesh, targets, textures, clothes, poses **CC0 1.0**; exported models treated as **CC0** by the project (LICENSE.md and official FAQ) | Offline generator for realistic human bodies that can be exported as FBX, OBJ, or DAE and brought into Blender for rigging. | **Optional, caveated.** Prefer the exported CC0 models. Bundling or modifying the AGPL application inside a game brings AGPL obligations; offer that with informed choice if the creator needs it. Third-party MakeHuman community assets have their own licenses, so check each one. Realistic bodies are usually heavier than stylized CC0 characters; decimate for tight budgets and run the deformation test (§6.2). Last repository push August 2024. |
| [JangaFX free VDB animations](https://jangafx.com/software/embergen/download/free-vdb-animations) | CC0 (stated on the download page) | Volumetric fire, smoke, explosion, dust, and cloud simulations made in EmberGen. | **Not added as a game asset.** VDBs are offline volume files for renderers such as Blender, and several downloads are 1–6.6 GB. Game engines do not play VDBs directly; a rendered flipbook (see TsubuNova, §6.12) is the practical route. EmberGen itself is paid software. |

**Skipped:**
- **Interface In Game** (https://interfaceingame.com): a gallery of screenshots and videos of commercial games' menus and HUDs, with no reuse license. Reference-only at most, and already covered by the OpenGame Game UI Database (§6.13.2).
- **Already in this repository:** Quaternius, Poly Haven, ambientCG, Kenney, OpenGameArt (CC0 by default), Freesound (CC0 by default), game-icons.net (CC BY 3.0, credit the artist), and Mixamo (free account; follow Adobe's terms).
- **Hype and cost claims:** "11 hours, 887M tokens, 48 subagents" and "3 billion tokens" describe one author's spend on one model and tool setup. They are not quality evidence, and a large token budget is not a target. Replies under the post argue that trailer-like visuals without story, progression, or loops are not a finished game, which supports the story-planning and cell-polish gates above.
- **Tool-specific setup:** Claude Code installation, "ultracode," and effort settings are specific to one vendor's tool and are not bot defaults.

### 6.16 Godot Road Generator, ProtonScatter, GDevelop, A-Frame, and Ren'Py, plus Webcam Steering and Push / Kill / Leave-Alone Notes (Vetted December 28, 2026)

Distilled from a vetted December 28, 2026 X post by `@cryptowluha` (https://x.com/cryptowluha/status/2137495036556177776), "Opus 5.6 can make any game you want with these 20 GitHub repos", and the X Article it quotes, "Opus 5.6 Playbook: Turn Claude Into Your Motion Design, 3D and Game Studio" (https://x.com/cryptowluha/status/2135348319060631932). The comment section was read in full: 2 replies plus 1 nested reply, none with a tool, repo, or workflow (one asks a bot for feedback, one is a short encouragement, one is a bot acknowledgement). Licenses below were read from each repository or official license page on December 28, 2026.

**Already in this repo (redundant):** Godot (MIT), `hi-godot/godot-ai` (MIT), `IvanMurzak/Unity-MCP` (Apache-2.0), Terrain3D (MIT), Kenney Starter Kit FPS and Starter Kit City Builder (MIT, CC0 assets), Material Maker (MIT), Phantom Camera (MIT), LimboAI (MIT), Dialogic 2 (MIT), and Nakama (Apache-2.0). From the quoted article: greybox first, stills before motion, a bot that plays the game, a second independent reviewer before the long render, side-by-side old-vs-new comparison, and "say what to keep" all overlap existing rules (§6.1, §6.6, §6.14, §6.15).

**New verified resources:**

| Resource | License (verified) | Use | Caveat / Status |
|---|---|---|---|
| [Godot Road Generator](https://github.com/TheDuckCow/godot-road-generator) | MIT | Godot plugin for editable 3D highways and streets: lane-count transitions, intersections, and lane-following traffic. Pairs with the Kenney Starter Kit Racing for racing and driving games. | **Added (optional).** `main` targets Godot 4.4+ (latest release 0.9.5, October 2026). The README says it is **not feature complete**; check the demo scenes before relying on a feature. |
| [ProtonScatter](https://github.com/HungryProton/scatter) (`HungryProton/scatter`) | MIT (LICENSE.md and `addons/proton_scatter/LICENSE`) | Godot 4 add-on that places props, grass, and trees procedurally and non-destructively with a modifier stack, Box/Sphere/Path shapes (including negative shapes that keep areas clear), projection onto surfaces, and MultiMesh instancing. | **Added (optional).** Use the `main` branch (Godot 4; its demo project targets 4.7). The `master` branch is the old Godot 3 version. Keep the folder name `proton_scatter`. Placement must still follow **Reasoned Set Dressing** (D07): use shapes, negative shapes, and masks so props sit where they belong, never as an even random scatter. Turn instancing off where placed props need their own colliders or scripts. |
| [GDevelop](https://github.com/4ian/GDevelop) | MIT for the core library, engine, IDE, and extensions (LICENSE.md); the GDevelop name and logo belong to Florian Rival | Free no-code / event-based 2D and 3D game engine with browser, desktop, and mobile export. | **Optional alternative** only when a creator specifically wants to build without code. Does not replace the default engines in D04. Do not reuse the GDevelop name or logo as branding. |
| [A-Frame](https://github.com/aframevr/aframe) | MIT (GitHub and npm `aframe` 1.8.0) | HTML-based WebXR framework for VR (and AR) scenes that run in a browser, including standalone headsets. | **Optional**, for browser VR only. Keep the comfort and frame-budget guardrails planned for the VR/XR pack; offer a non-VR fallback. |
| [Ren'Py](https://github.com/renpy/renpy) | MIT, with portions under the LGPL; generated starter project files are dedicated CC0 (official license page) | Visual novel and choice-story engine (Python-based) with saves, rollback, translation, and desktop, mobile, and web builds. | **Optional**, for story and visual-novel games. Dialogic 2 (MIT) already covers visual novels inside Godot. Distributed games must satisfy the LGPL terms for the LGPL portions; demo artwork has its own licenses. |

**Skipped:**
- [SuperTuxKart](https://github.com/supertuxkart/stk-code): code **GPL-3.0-or-later**; data files use mixed GPL, CC BY, CC BY-SA, and public-domain licenses. GPL runtime and mixed assets.
- [Veloren](https://github.com/veloren/veloren): **GPL-3.0**. GPL runtime.
- [JSBSim](https://github.com/JSBSim-Team/jsbsim): **LGPL-2.1** flight dynamics library. Copyleft library and niche (realistic flight); not added.
- [Defold](https://github.com/defold/defold): custom **Defold License 1.0** (derived from Apache 2.0, but you may not sell or commercialize the work as a Game Engine Product). Not an OSI/SPDX permissive license; not added.
- Star-count framing ("250K+ GitHub stars") is hype, not a selection criterion (Protocol 16).

**Net-new workflow notes from the quoted article:**
- **Optional webcam steering, with privacy guardrails.** A game can offer body movement as a second way to play: lean left or right to steer, crouch to speed up, stand up to brake. Rules: start with a short (about 5-second) calibration that shows the player what the camera sees; process video on the device only, never record, store, or send it anywhere; always keep keyboard, touch, or controller as the normal controls and fall back to them when there is no camera or permission is denied; ask before turning the camera on. Treat this as opt-in, and be extra careful in games for kids. MediaPipe (Apache-2.0, §6.14) is one on-device option for pose tracking.
- **Push / Kill / Leave alone revision notes.** When the creator reviews a version, sort their notes into three piles: **Push** (make this stronger), **Kill** (remove this), and **Leave alone** (do not touch this). Change only Push and Kill items. Then put the old and new versions side by side; if the old one wins anywhere, bring that part back. This complements the plain-words playtest notes in §6.15.

### 6.17 Physika Offline Cloth and Soft-Body Bakes, and the 3DWorldBuilding Staged Blender World Workflow (Vetted December 28, 2026)

Distilled from two vetted December 28, 2026 X posts: `@ravisparikh` launching cloth and soft bodies in Physika (https://x.com/ravisparikh/status/2137637143711531039), and `@samsom32450` showcasing 3DWorldBuilding.skill (https://x.com/samsom32450/status/2137421621233430740). Both conversations were read in full, including the author's own link replies and the follow-up thread under the second post. Licenses were read from each repository's license files on December 28, 2026.

#### Physika: offline cloth, soft-body, and destruction bakes for game assets

[Physika](https://github.com/voyager-so/physika) (`voyager-so/physika`, latest release 0.4.2 on December 28, 2026) is a physics engine for Blender and AI agents. Version 0.4 added cloth and soft bodies, with hair and fur as a preview; earlier versions covered rigid bodies, fracture, and destruction. The post says it can pre-bake cloth, destruction, or other effects and export them to glTF for game development. The author confirmed in a reply that it is **not built for realtime**.

| Part | License (verified) | Game-dev use |
|---|---|---|
| Engine (`engine/`) and `physika` command-line package (`python/`) | MIT **or** Apache-2.0, at your option | Standalone bakes in plain Python; export USD, Alembic, glTF, or vertex animation textures (VAT). |
| Blender add-on (`blender/physika/`) | **GPL-3.0-or-later** | Suggested for offline Blender editor use only, like other GPL Blender add-ons; bundling it into a game runtime or proprietary code requires following its GPL terms, so offer that with informed choice. |
| Example scripts, docs, agent skill | MIT (examples); MIT or Apache-2.0 (docs and skill) | Reference scenes and agent instructions. |
| Exported bakes (GLB, VAT, morph-target clips, flipbooks) | Your scene's own content | Ship the exported animation, not the tool. Keep third-party notices if you redistribute the engine itself. |

The extension ZIPs and `physika` wheels bundle the GPL add-on with the engine, so those downloads carry both licenses. Third-party code includes Jolt Physics (MIT) and Manifold (Apache-2.0).

**Net-new for games: bake once, play back the recording.**
- **Rigid bakes to Godot 4 as GLB.** Physika's glTF export animates rigid transforms. Godot 4.4.1 ran the project's pose checks. Import at the bake's frame rate and play the `Physika` animation.
- **Cloth and deforming meshes as VAT.** When vertices themselves move, export a VAT folder (`mesh.glb`, two EXR textures, `vat.json`) and play it with the matching shader. The Godot VAT shader is tested; the Unity URP and Unreal Engine 5 setups are marked **untested** by the project.
- **Short cloth clips in one GLB.** Sample up to about twelve frames of a cloth bake into shape keys (morph targets) and export one GLB with Blender's glTF exporter. Good for a looping flag, banner, or cape idle.
- **Smoke, fire, and dust as flipbooks.** Optional; these solvers are previews.
- Recorded playback carries **no physics solver and no interactive collisions**. Use it for background motion (flags, banners, curtains, capes on idle characters, pre-broken props), not for cloth the player pushes.

**Caveats (from the project's own limits page):**
- Cloth, soft bodies, and hair need an NVIDIA GTX 16 / RTX 20 or newer GPU (driver 520+) on Windows or Linux, or an Apple-chip Mac on macOS 13+. AMD and Intel graphics, machines without a GPU, and Intel Macs are not supported.
- Blender's own bake can be faster for small scenes (under about 1,000 points, or under about 4,000 points for small cloth on a Mac).
- Coarse cloth (faces larger than about 2 cm) hangs too stiff; soft fabrics such as thin silk hang slightly stiff; creases do not stay; cloth pressed into a deep body fold (a seated skirt, a deep squat) can sink a few millimetres into the body.
- Smoke, fire, liquids, hair, and fur are previews.
- The speed and accuracy figures in the post (up to 28x faster than Blender's bake; 58 of 61 scenes clean on the first try; fewer cloth self-intersections than NVIDIA's NeDO) are the author's own benchmarks, not independent tests.

**Relation to existing notes:** NeDO (§D09 layered cloth) stays the reference for neural multi-layer garment simulation. Physika is a classical GPU solver that also covers soft bodies and destruction, and it exports game-ready recordings. Both are offline, baked-cache tools.

#### 3DWorldBuilding.skill: staged Blender world building with progressive render checks

[3DWorldBuilding.skill](https://github.com/Newzil-git/3DWorldBuilding.skill) (`Newzil-git/3DWorldBuilding.skill`) is **MIT** (LICENSE file). Its NOTICE asks redistributions to keep an attribution line saying it was adapted, with permission, from a public Blender worldbuilding workflow article. It is an agent skill, **not** a text-to-3D generator and not a replacement for Blender: it teaches a coding agent to drive Blender through Python, the headless `blender -b` CLI, or an optional Blender MCP connection, and to hand back an editable `.blend` project. Blender 4.0+ is recommended. It was **not previously in this repository**.

The showcase image looks photoreal because of ordinary, repeatable craft rather than a special renderer: warm low sun with atmospheric haze and depth, layered foreground cliffs, midground village and river, and distant snow peaks; dense instanced trees and rocks; consistent half-timbered materials; and a Cycles-style final render. The skill's value is the process that gets an agent to that level without wasting renders.

**Net-new workflow:**
1. **Check the setup first.** Confirm the Blender version, GPU, add-ons, free disk and memory, and any project `AGENTS.md`; run a tiny save, reopen, and test-render check before modeling.
2. **Build one small representative sample** with modular collections, linked datablocks, instancing, shared materials, capped texture sizes, and baked simulation caches.
3. **Validate in render tiers, with a gate between them.** Workbench for layout, scale, and camera timing (near-instant, ignores materials); EEVEE for materials, lighting mood, and atmosphere; Cycles only for final physical lighting, water, glass, and delivery. Do not start Cycles until the EEVEE frame is approved. A reply in the follow-up thread notes that agents tend to jump straight to Cycles unless each pass is explicitly gated.
4. **Measure scene health.** The included `scripts/inspect_blender_scene.py` reports polygon counts, shared mesh datablocks (instancing), orphan datablocks, largest texture, missing external images, heavy or uncached simulation modifiers, and file size. Compare each revision with the last accepted baseline from fixed benchmark cameras, and log measured numbers separately from estimates.
5. **Ask before expensive steps.** Get explicit approval before scaling past the sample, changing art direction, locking final render settings, starting multi-hour renders, or using any paid cloud render farm. Never delete source assets or approved `.blend` versions automatically.
6. **Iterate cheaply.** Use crop (region) renders for fine details while the camera, lighting, and color management stay locked; review complex scenes through separate lenses (proportions, materials, lighting, composition, depth).
7. **Deliver reusable work:** editable `.blend` files, linked assets, baked caches, scene-health reports, and approved renders.

**Game-dev adaptation:** use this for offline Blender world and environment art, pre-rendered backdrops, key art, and trailers. A Cycles render is not a runtime game scene: before import, decimate, bake materials to textures, and check the engine frame budget (D13). The skill itself says it is not for non-Blender engines. Its historical-reconstruction evidence tiers (directly supported, reasonably inferred, artistically estimated) are useful when a game recreates a real place.

**Already covered or skipped:** Blender MCP, headless `bpy`, greybox-first layout, polish-one-cell-first (§6.15), and side-by-side baseline comparison (§6.1, §6.16) already exist here. Render-farm provider lists and agent-specific install commands are not bot defaults. "Photorealistic" and "production-ready" in the post are marketing claims; judge results from actual renders.

### 6.18 Three.js Version-Accurate Agent Skills, Paper Shaders, Spark Splat Rendering, and <model-viewer> Previews (Vetted December 28, 2026)

Distilled from a vetted December 28, 2026 X post by `@ignora_xyz` (https://x.com/ignora_xyz/status/2137624815083332086), "10 repos that make your AI agent a 3D pro". The post has no replies, quotes, or quoted post; its 16-second video is a montage of credited 3D clips with no extra links. All 10 linked repositories were cloned read-only and checked for provenance, license, install hooks, bundled binaries, network calls, and skill-auditor findings before any adoption decision.

| # | Repository | License (verified) | Security verdict | Decision |
| ---: | --- | --- | --- | --- |
| 1 | [`mrdoob/three.js`](https://github.com/mrdoob/three.js) | MIT | Clean. Auditor hits are glTF `.bin` mesh data and `withCredentials` loader docs (false positives). | Already covered (WebGL pack). |
| 2 | [`CloudAI-X/threejs-skills`](https://github.com/CloudAI-X/threejs-skills) | MIT | Clean. 18 Markdown-only skills plus LICENSE; no scripts, binaries, or hooks; auditor 0 findings. | **Added** (optional, pinned). |
| 3 | [`ahujasid/mcp-for-blender`](https://github.com/ahujasid/mcp-for-blender) | GPL-3.0 from v2.4.0 (MIT through v2.3.4) | Caution. README and installers advertise `curl ... \| sh` and `irm ... \| iex` remote installers; optional anonymous usage telemetry runs unless disabled, and content collection is opt-in; connects to third-party generation services. Credential-path hits were false positives. | Already covered with the GPL caveat. Never use the piped remote installers; clone and read first. |
| 4 | [`pmndrs/react-three-fiber`](https://github.com/pmndrs/react-three-fiber) | MIT | Clean. Its `postinstall` runs only when developing from a Git checkout, not for npm installs. | Already covered. |
| 5 | [`pmndrs/drei`](https://github.com/pmndrs/drei) | MIT | Clean. | Already covered. |
| 6 | [`paper-design/shaders`](https://github.com/paper-design/shaders) | Apache-2.0 (LICENSE and NOTICE) | Clean. No install hooks; only local blob reads; auditor 0 findings. | **Added** (optional). |
| 7 | [`pmndrs/postprocessing`](https://github.com/pmndrs/postprocessing) | Zlib | Clean. Auditor hits are demo glTF `.bin` mesh data. | Already covered. |
| 8 | [`sparkjsdev/spark`](https://github.com/sparkjsdev/spark) | MIT (World Labs) | Clean. The `curl ... \| sh` text is only a printed Rust install hint in a build script; credential hits are `withCredentials` fetch options. Ships prebuilt `dist/` bundles; prefer the npm package pinned to a version. | **Added** (optional). |
| 9 | [`google/model-viewer`](https://github.com/google/model-viewer) | Apache-2.0 | Clean for consumers. `postinstall` only edits local version strings; a CI VM provisioning script pipes nvm's installer to bash and is not part of the published component. | **Added** (optional). |
| 10 | [`dgreenheck/webgpu-claude-skill`](https://github.com/dgreenheck/webgpu-claude-skill) | No LICENSE file (README and plugin manifest say MIT) | Clean content (Markdown, examples, Cursor rules; auditor 0 findings), but last updated April 2026. | **Skipped:** no license file, so reuse rights are not granted in a verifiable way, and Three.js WebGPU/TSL is already covered. |

#### threejs-skills: version-accurate Three.js knowledge for coding agents
[CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) is **MIT** (LICENSE file), created January 2026 and actively updated through December 23, 2026. It holds 18 short Markdown skills pinned to **three.js r188**, React Three Fiber 9.8, drei 10.7, and gltf-transform 4.5: fundamentals, geometry, materials, lighting, textures, animation, loaders, shaders, post-processing, interaction, performance, React Three Fiber, asset pipeline, WebXR, labels, Rapier physics, audio, and exporters.
- **Why it helps:** coding agents mix three.js releases from training data. The skills list breaking changes between r160 and r188 (for example `RGBELoader` became `HDRLoader`, `Clock` gave way to `Timer`, and `PostProcessing` became `RenderPipeline`), which directly reduces outdated-API bugs.
- **Bot default:** optional reference for browser Three.js work. Load only the one or two skills a task needs (minimal-stack rule), and check the pinned three.js version against the installed one before trusting an API note.
- **Install safely:** the README suggests `npx skills add` from a public skill marketplace. Prefer cloning the repository at a pinned commit, reading the files, and copying only the needed Markdown folders.

#### Paper Shaders: lightweight animated backgrounds
[paper-design/shaders](https://github.com/paper-design/shaders) is **Apache-2.0**. It provides zero-dependency HTML canvas shaders (mesh gradients, dot orbits, and similar) as vanilla or React packages, meant for backgrounds and masked shapes or text.
- **Game use:** optional animated title, menu, loading, or results-screen backgrounds in browser games. It is a 2D canvas effect library, not a 3D engine.
- **Caveats:** it uses `0.0.x` versioning and warns of breaking changes, so pin the exact version. Keep it behind menus, respect reduced-motion settings, and pause it when the tab is hidden. Commercial end products need no visible attribution; redistributing the code inside another shader library, plugin, or tool should keep LICENSE and NOTICE.

#### Spark: Gaussian splats inside Three.js scenes
[sparkjsdev/spark](https://github.com/sparkjsdev/spark) is **MIT**. It renders 3D Gaussian splats inside the Three.js pipeline, mixed with ordinary meshes, on WebGL2 across most devices, and supports common splat formats (`.ply`, `.spz`, `.splat`, `.ksplat`, `.sog`).
- **Relation to existing notes:** `playcanvas/supersplat` is the splat *editor*; Spark is the *runtime renderer* for Three.js games and scenes.
- **Bot default:** optional, for scanned environments, reference scenes, or trailers in browser Three.js projects. Splats are captured data, not editable game geometry: they have no built-in collision, can be large downloads, and their capture license must be checked separately. Keep ordinary meshes and colliders for gameplay.

#### <model-viewer>: easy 3D model previews
[google/model-viewer](https://github.com/google/model-viewer) is **Apache-2.0**. It is a web component that shows a glTF/GLB model with orbit controls, AR viewing on supported phones, and posters.
- **Game use:** optional preview pages for characters, props, or asset packs, and shareable model showcases on a game's website or devlog. It is a viewer, not a game engine; gameplay stays in the chosen engine.

### 6.19 Google GNM Parametric Heads as a Realistic Head Base, and Hair Approaches Compared (Vetted December 28, 2026)

Distilled from a vetted X post by `@WzrdOfGwendolyn` (https://x.com/wzrdofgwendolyn/status/2137255781485719698) showing a 20-second turntable of a realistic head with long, detailed hair in a custom viewer. The post links no repository. In replies, the author says the head uses **Google GNM** for modeling control, shown in the author's own temporary viewer as a mesh with a custom WebGPU renderer, and that the hair in this clip is "traditional means". The author's separate "field interaction" hair method (hair drawn from fields instead of geometry) is announced as coming later and is **not released**, so it is not added. Silent bot default: apply without quizzing the creator (Core Principle #0).

#### Google GNM Head: optional parametric realistic head base

[`google/GNM`](https://github.com/google/GNM) (official Google repository, created March 2026, last push December 21, 2026, reviewed at commit `69a73d4`) is **Apache-2.0** for both code and model weights (the Hugging Face releases `google/gnm-v3` and `google/gnm-v4` also say Apache-2.0), for commercial and non-commercial use. GNM Head is a parametric 3D model of the human head: outer skin, eyeballs, teeth and gums, and tongue in one 17,821-vertex topology, with 253 identity components, 383 expression components, and a 4-joint rig (neck, head, left eye, right eye), plus a semantic sampler for identity and expression. A preview GNM Body (full body, head, hands) and a GNM Head Prediction suite that fits the head to images or video were added in December 2026. The documented mesh export is **OBJ** (via trimesh); convert to GLB in Blender for engines.

- **No hair, clothing, or skin texture.** GNM models bare geometry. Hair still comes from a separate hair approach (below), and skin texture, clothing, and rigging cleanup happen in Blender.
- **Offline generator, not a runtime system.** Generate and sample heads in Python (3.12+), export OBJ, then clean up, add hair, rig, and decimate in Blender before import.
- **Security verdict: Clean, with ordinary caveats.** Cloned read-only and read, never executed. Official `google` org; standard `pyproject.toml` build with no `setup.py`, install hooks, or compiled binaries; bundled `.npz` files contain plain NumPy arrays, and loaders use `allow_pickle=False`. Model weights download from Hugging Face or Kaggle into `~/.cache/gnm/` with optional SHA-256 checks; a Hugging Face token from the environment is sent only to allowed HTTPS hosts. One `eval()` resolves string type annotations in a restricted namespace. The optional Jupyter viewer loads Three.js r98 from public CDNs. The indicator scan matched only the word "phantom" in a comment (false positive). Pin a reviewed commit and model revision.
- **Third-party GNM wrappers are separate projects.** Community Blender add-ons, ComfyUI nodes, and desktop studios are not Google releases; some are GPL-3.0. Vet each one on its own before use, and prefer the official repository.

**Alternate approaches for realistic humans (compare case by case):**

| Approach | License | Pros | Cons | Choose when |
| --- | --- | --- | --- | --- |
| **Google GNM Head** | Apache-2.0 (code and weights) | Permissive for code and weights; fine identity and expression control; eyes, teeth, and tongue included; scriptable from Python; fits to a photo or video | Head only (body is a preview); no hair, clothes, or textures; OBJ export needs conversion; Python 3.12+ and ML dependencies | A realistic, expressive head or face matters, such as dialogue close-ups, and a permissive license for both tool and output is wanted. |
| **MakeHuman** (§6.15) | Exports CC0; app AGPL-3.0 | Full realistic body with CC0 exports; desktop app | App is AGPL, so exports only; less facial-expression machinery | A full realistic body is needed and CC0 exports are enough. |
| **MediaPipe canonical face mesh** (§6.14) | Apache-2.0 | Light topology built for tracking a performance video | A neutral template, not a library of identities | The face must follow a reference performance video. |
| **OpenGame Game Character Database / Quaternius** (§6.13, §6.11) | Custom (no redistribution) / CC0 | Ready rigged and animated characters | Fixed designs; GCD meshes are heavy | A stylized or ready-made character is fine and speed matters most. |

**Hair approaches (compare case by case):**

| Approach | Status here | Pros | Cons | Choose when |
| --- | --- | --- | --- | --- |
| **Hair cards or strand meshes** (traditional, as in this post) | Common engine technique | Works in every engine; artist control; predictable cost with cards | Strand counts get expensive; cards need good alpha textures; physics must be added | Real-time games, especially mobile or browser, where hair cards are the usual budget choice. |
| **VHBM procedural hair** (D09) | Already covered, method only | Reusable straight-hair base cut, parted, tied, and braided procedurally; easy edits across characters | No released tool; style quality depends on the agent and review | Stylized characters that need several hairstyles from one base. |
| **Physika hair preview** (§6.17) | Already covered, offline preview | Physics-based look baked offline | Preview only; NVIDIA or Apple-chip GPU needed | Offline renders or trailers, not gameplay hair. |
| **Field-interaction hair** (announced by this post's author) | Not released | Claimed lower memory and detail that grows as the camera nears | No code, paper, or license to verify; claims unverified | Revisit only if it is released and can be checked. |
| **Gaussian splats** (Spark, §6.18) | Already covered as a renderer | Captures real appearance | A reply in this thread reports temporal shimmer and weak fine strands unless many splats are used; not editable geometry | Scanned scenes, rarely character hair. |

### 6.20 Official NVIDIA SimReady USD Source and USDCraft-Daily-10K Soft-Object Assets (Vetted December 28, 2026)

Distilled from a vetted December 28, 2026 X post by `@Tanghulu188` (https://x.com/Tanghulu188/status/2137394357275676761), written in Chinese, with seven screenshots of the Hugging Face dataset viewer. The post has no quoted post. It promotes **NVIDIA SimReady Assets** (https://huggingface.co/datasets/nvidia/simready-assets): 3,285 USD models, about 506 GB, **CC BY 4.0**, made for robot training and physics simulation and reusable for games, animation, and virtual scenes. It notes that single assets can be downloaded instead of the whole set, and that AI can help search, filter, and convert formats. All 35 replies in the conversation and all 8 quote posts were read. One reply links a second NVIDIA dataset, **USDCraft-Daily-10K**.

**Security check (Protocol 20, assume-compromised):**

| Resource | Provenance | License (verified) | What was checked | Security verdict |
| --- | --- | --- | --- | --- |
| `nvidia/simready-assets` | Official `nvidia` organization on Hugging Face; public, not gated; created June 29, 2026, last updated December 11, 2026; revision `c8761418` | **CC BY 4.0** (dataset card, per-asset `com.nvidia.simready.packaging.json`, and per-asset `.metadata/LICENSE.txt`; 40 random assets missing from the GLB conversion all say `CC-BY-4.0`) | Paginated file tree: 3,285 asset folders. Files are USD/USDA layers, PNG textures, MDL material files, JSON metadata, and license text. No scripts, binaries, archives, or installers. The `runnables/` folders hold USD physics-override layers, not programs. A sample asset's own `security_scan.json` reports 0 findings, and the supply-chain auditor found nothing in the sampled text layers. | **Clean** as data. Download single asset folders from the official `nvidia` dataset only. |
| `nvidia/USDCraft-Daily-10K` | Official `nvidia` organization; public, not gated; created November 27, 2026, last updated December 12, 2026; revision `f798edbf` | **Apache-2.0** (dataset card and per-object packaging file) | 67,056 files: `.usdc` stages, PNG thumbnails and textures, JSON metadata, `manifest.csv`. No scripts, binaries, or archives. A sample T-shirt stage opened read-only with the USD library: one mesh, standard PreviewSurface materials, relative `./textures/` paths, and descriptive robot-grasp annotations, with no URLs or scripts. The auditor's 4 "high" hits were false positives: category names such as "Plush Keychain" match its keychain credential rule. | **Clean** as data, with the quality caveats below. |

**What is already covered:** [§6.11](#611-free-3d-model-sources-for-ai-built-games-download-the-model-dont-code-the-shape-vetted-december-28-2026) already lists **SimReady GLB**, a community conversion by `codepawl` of NVIDIA SimReady models into small `.glb` files, with the CC BY 4.0 credit, variant, triangle-budget, and trademark rules. The reply advice to download only what is needed, credit NVIDIA, test one model through import before batching, and replace branded packaging repeats those rules.

**Added: the official USD source as a distinct alternate to the GLB conversion.** Comparing asset names (case-insensitive) on December 28, 2026:
- The official dataset has **3,285** assets. The GLB conversion has **2,595**.
- **857** official assets are not in the GLB conversion, mostly utensils (99), dishware (93), grocery items (90), decor (89), warehouse props (73), miscellaneous props (67), and signage (50), plus appliances, cookware, fixtures, and hardware.
- **167** GLB assets, mostly hospital and medical equipment, are not in the current official listing, so neither set fully contains the other.

Bot default:
1. Look in **SimReady GLB** first. Its `engine/` files are small and load directly in Roblox Studio, Godot, Unity, Unreal, and web engines.
2. If the needed prop is one of the official-only assets, download **only that asset folder** from `nvidia/simready-assets` (never the full ~506 GB). In a sample of 25 official-only folders, the median folder was about 68 MB including duplicate source textures and thumbnails, and about 35 MB without them.
3. Convert offline in Blender (USD import, the same route the GLB conversion documents): remove collision, proxy, and grasp helper prims, export `.glb`, then check scale (the USD is Z-up, metres), texture links, and normals. Decimate to the platform triangle budget and log the CC BY 4.0 credit in `ASSET_LEDGER.md`. Pilot one asset before converting more.
4. The same trademark rule applies: CC BY 4.0 does not license brand logos, so skip or retexture branded packaging.

**Trade-offs (official USD vs. SimReady GLB):** the official source has wider coverage (857 extra props) and first-party provenance, but each asset is far larger, needs a Blender conversion step, and keeps simulation helper geometry that must be removed. The GLB conversion is smaller and engine-ready, but covers fewer assets and adds a third-party conversion step.

**Added: USDCraft-Daily-10K as a distinct soft-object source.** [nvidia/USDCraft-Daily-10K](https://huggingface.co/datasets/nvidia/USDCraft-Daily-10K) holds **10,000** synthetic everyday objects in 2,500 categories and 12 families: apparel, home textiles (sheets, blankets, curtains), bags, plush toys, soft food, inflatables, paper, cables and ropes, corded appliances, and containers. The objects were generated as programs by USDCraft v2 and ship as flattened PhysX USD stages for Isaac Sim. The whole dataset is about 27 GB, and the median `.usdc` is about 0.7 MB. A sample T-shirt has 12,324 points and 24,408 faces. Sample thumbnails (T-shirt, backpack, banana, paper bag, garden hose) look clean and plausible.
- **Why it is different:** it covers soft, cloth, and deformable everyday items that the rigid SimReady props mostly lack, and it is **Apache-2.0**, so commercial use needs no attribution (keeping the license notice matters only if the files themselves are redistributed).
- **Caveats:** the assets are synthetic and were built for robot simulation, so review thumbnails and a test import before relying on them. They are USD, not GLB, so convert in Blender as above. The cloth, soft-body, and rod physics targets PhysX/Isaac Sim and does not become game cloth; use the rest-pose mesh as a static prop, or bake motion offline with a tool such as Physika (§6.17). Check triangle counts and decimate for tight budgets. Style is realistic, so match it to the game's art direction.

**Skipped:** hype and jokes in replies and quotes, hard-drive complaints, a 3D-printing question, an unlinked personal "searchable library" skill mentioned in one reply, and a reply's self-linked video about a city reconstruction (no tool or license).

### 6.21 Layered Realistic Snow Breakdown, Symptom-to-Layer Diagnosis, and Snow and Water Alternates Compared (Vetted December 28, 2026)

Distilled from a vetted December 28, 2026 X post by `@nagi_aiwatch` (https://x.com/nagi_aiwatch/status/2137421010932772871), written in Japanese. It quotes the original "how to create realistic snow" post by the demo's author (https://x.com/wobsobby/status/2137306964044697632). The post has one author reply, which links the demo and the source folder, and no other replies. The quoted post's replies were also read. Licenses below were read from each repository on December 28, 2026, and every repository was cloned read-only for the Protocol 20 security check.

| Resource | License (verified) | Security verdict | Decision |
| --- | --- | --- | --- |
| [`dxu/wobble-fx` snow lab](https://github.com/dxu/wobble-fx/tree/main/snow) ([demo](https://dxu.github.io/wobble-fx/snow/)) | MIT (root and `snow/LICENSE`); bundled Three.js r187 and Feather icons MIT; PCG3D MIT; other hash formulas public domain or MIT | **Clean.** Plain JavaScript and GLSL served by a local static server; no package manager, install scripts, hooks, or binaries. The snow lab has no models or textures. No outbound requests from lab code (only links to X and GitHub). Vendored Three.js files are byte-identical to the npm `three@0.187.0` release. The skill auditor flagged Three.js `withCredentials` loader documentation, a false positive also present in upstream Three.js. The Pages workflow only publishes static folders with read-only contents permission. No prompt-injection text. | **Added** (optional reference). |
| [`dxu/wobble-fx` realistic-water and stylized-water labs](https://github.com/dxu/wobble-fx) | MIT code; Poly Haven scans credited (Poly Haven assets are CC0) | **Clean.** Same structure. Vendored Three.js addons and the meshopt decoder are byte-identical to npm `three@0.187.0`. Auditor hits on glTF `.bin` files are meshopt-compressed mesh data, not executables. | **Added** (optional water alternates). |
| [`Noniv/snowflow_demo`](https://github.com/Noniv/snowflow_demo) | MIT (LICENSE and `package.json`) | **Clean.** Vite plus Babylon.js; no install hooks; auditor 0 findings; no outbound calls found. Single commit from July 2026. | **Added** (optional alternate, WebGPU desktop). |
| [`boxwrench/SnowVR`](https://github.com/boxwrench/SnowVR) | MIT (LICENSE); music and sound effects are machine-generated, per its README | **Clean.** Vite, React Three Fiber, and `@react-three/xr`; no install hooks; auditor 0 findings. Rider GLB models have no separate asset license note, so reuse the snow code and techniques rather than the bundled models and audio unless their origin is confirmed. | **Added** (optional alternate, gameplay snow in WebXR). |
| SnowBench (a reply's hosted demo, `snowbenchbymatthewabides.xyz`) | No public source repository and no license for its own code found (its credits page covers only third-party libraries) | Not audited as source, because no source is published. | **Skipped:** reuse rights are not granted in a verifiable way. |

#### wobble-fx snow: twelve layers and a symptom-to-layer checklist
The snow lab is an interactive Three.js clearing that starts as a flat white floor and adds twelve switchable layers: skylight, snowdrifts, accumulation, deformation, subsurface scattering, crystal grains, glints, powder, snowfall, spindrift, refill, and ice halo. A "Play breakdown" tour adds them one at a time, and switching a layer spreads the change as a ring so before and after sit side by side. Five lighting presets (golden hour, noon, sunset, moonlight, whiteout) are a few numbers each.

- **Symptom-to-layer diagnosis (the net-new workflow):** when snow looks wrong, name the symptom and change the matching layer instead of adding detail everywhere.
  - Plain or flat: snowdrifts, accumulation, deformation.
  - Rough and hard like a rock face: not enough subsurface scattering.
  - Gray or off-colored shadows: missing skylight; snow shadows pick up the blue of the sky.
  - Sparkle that is missing, odd, or slides with the camera: crystal grains and glints; glints should twinkle in place.
  - Not "snowy" enough: powder, snowfall, spindrift.
  - Tracks that look fake: the deformation memory described below.
  This generalizes: give an agent a named vocabulary for an effect and a symptom table, and visual feedback turns into a specific, testable change.
- **Track memory:** `docs/snow/tracks.mjs` is 238 lines. The snow is a top-down map, and each cell remembers how far it was pressed down, how packed it is, and how much loose snow lies on it. For about a second after contact, snow on slopes that are too steep slides into the next cell; packed snow holds near-vertical walls while loose snow slumps like sand, and the stable angle varies from place to place so edges break into clumps. A refill pass slowly wears down rims and fills trenches.
- **Verified limits (from the lab README):** the sharp map covers the central 14 m with 7 mm cells, with a coarser map out to 110 m, so a large open world needs a player-following (toroidal) map or snow limited to key areas. It is Three.js and WebGL 2 with floating-point render targets, so Unity, Unreal, and Godot need a port of the shader logic. Timings were measured on one high-end laptop (M5 Max) in Chrome: full quality 11.5 ms per frame still and 15.3 ms in strong wind; the phone setting 3.3 ms to 5.2 ms. The README says no phone has been timed yet, so measure on a real phone before shipping mobile.
- **Bot default:** optional reference for realistic snow in browser games, and a teaching reference for porting the layer ideas to other engines. Keep the MIT notice with copied code. Pin a reviewed commit.

#### Snow approaches compared

| Approach | Best for | Pros | Cons | Choose it when |
| --- | --- | --- | --- | --- |
| **wobble-fx snow** (MIT, Three.js, WebGL 2) | Close-up, realistic powder with tracks, sparkle, and blowing snow | Twelve toggleable layers teach why snow looks like snow; clumping track collapse; runs on WebGL 2; no asset files | Sharp detail limited to about 14 m; heavy full-quality settings; phone performance unmeasured; needs porting outside Three.js | A browser or Three.js game with a small snowy play area, or when an agent needs to learn and diagnose snow looks |
| **snowflow_demo** (MIT, Babylon.js, WebGPU) | Large open snowfields the player walks or surfs across | Terrain clipmap out to about 870 m in one draw call; player-following 80 m deformation window with raised berms, compression, and ice channels; trails persist and soften over time; per-system toggles and a performance overlay | WebGPU only, no WebGL fallback; desktop GPU expected; Babylon.js and WGSL, so a different stack from Three.js | A large explorable snow world on desktop-class WebGPU, where the snow must deform wherever the player goes |
| **SnowVR** (MIT, React Three Fiber, WebXR) | Snow as a gameplay mechanic: raise ramps, carve gullies, freeze bridges, blast walls | Shows deformable snow driving play, with desktop and Meta Quest 3 targets; adapts snowflow ideas to Three.js | A full game rather than a reference library; VR-first controls; bundled rider models and generated audio need separate origin checks | Snowboarding, sledding, or building games where the player reshapes snow, including browser VR |
| **Engine-native or simpler snow** (particles plus a snow material, or the Roblox deformable-snow showcases already indexed) | Stylized or mobile games | Cheapest to run and easiest to keep on-style | No persistent tracks or layered light response unless added | Phones, stylized art, or snow that is only background |

Trade-off summary: close-up realism and teaching value (wobble-fx) versus world scale and persistent deformation (snowflow) versus snow as play (SnowVR) versus runtime cost (simple snow). Pick per game and target device, and measure frame time on the real target.

#### Water alternates compared
The same repository holds two water labs built the same way: **realistic-water** builds a forest pond from eleven switchable effects (transparency, absorption, reflections and Fresnel, caustics, and more), and **stylized-water** drives nine looks (realistic, cel-shaded, ukiyo-e, pixelated, bioluminescent, synthwave, lava, ice, swamp) from one water shader and one wave simulation, where a look is only a list of settings.

| Approach | Pros | Cons | Choose it when |
| --- | --- | --- | --- |
| **Clearwater** (MIT, already covered) | Single HTML file, WebGL 2, no libraries, FFT shallow water | One realistic look; tech demo | A light realistic shallow-water reference |
| **Tidewater** (MIT, already covered) | Full ocean game loop, physical sky, volumetric clouds | WebGPU only, heavy, slow first compile | A high-end browser ocean or fishing game |
| **wobble-fx realistic-water** (MIT) | Layer-by-layer breakdown in Three.js that shows what each effect adds; interactive splashes | Loads about 46 MB of scans and lighting data; demo scene, not a game template | A Three.js pond or lake, or teaching an agent which water effects matter |
| **wobble-fx stylized-water** (MIT) | One shader yields many art styles by changing settings, which suits matching water to a game's art direction | Same demo-scene caveat; stylized looks still need review against the game's style | The game needs stylized, cartoon, frozen, or lava-like water rather than realism |

**Skipped:** praise, jokes, and requests in replies; a reply asking for cornices and snow caps (a feature request, not a resource); SnowBench (no published source or license); and the claim that the demo is simply the best snow, which is marketing rather than a measured comparison.

### 6.22 AI-Drivable 3D Animation Editor with Foot and Hand Pins (Neko Animator), Animation Authoring Approaches Compared, and Impact-Pause Caution (Vetted December 28, 2026)

Distilled from a vetted December 28, 2026 X post by `@softpoo` (https://x.com/softpoo/status/2137408848491344170) announcing that **Neko Animation**, a 3D animation app made for AI assistants, is open source. The repository was renamed **Neko Animator** (`neko-legends/neko-animator`; the old `neko-animation` URL redirects) at commit `0e694c7`, which was reviewed read-only. The post quotes the author's earlier ninja fight demo with animation, timing, and polish lessons (https://x.com/softpoo/status/2137116433578656116). All 33 replies to the release post, all 10 replies to the quoted post, and the 5 quotes were read. Licenses were read from the repository on December 28, 2026.

| Resource | License (verified) | Security verdict | Decision |
| --- | --- | --- | --- |
| [Neko Animator](https://github.com/neko-legends/neko-animator) (linked as `neko-legends/neko-animation`) | MIT (`LICENSE`, `package.json`, and GitHub). The README says MIT covers everything in the repository: the app, the mannequin, the ninja, her seven animations, and the sword. The ninja GLB embeds "Copyright (c) 2026 Neko Legends. MIT License." Runtime dependencies (`three` 0.188.0, `@pixiv/three-vrm` 3.7.0, `fflate` 0.8.4) are MIT. Animations imported from elsewhere keep their own licenses. | **Clean, with caveats.** TypeScript/Vite web app plus an Electron desktop shell; no `.github` workflows, no git hooks, no binaries in the repository (only PNG/JPEG images and two GLB models). No `postinstall`/`prepare` scripts; the only lockfile install scripts belong to dev/optional packaging tools (`electron-winstaller`, `fsevents`). The launcher `bin/neko-animation.mjs` runs `npm ci` and `npm run build` itself when dependencies or the build are missing. No outbound network calls: the page's Content-Security-Policy allows only same-origin resources, and the only `fetch` loads the bundled ninja. Electron runs sandboxed with context isolation, node integration off, navigation blocked, and permission requests denied. The AI interface is MCP over stdin/stdout or a local Unix socket created with owner-only permissions (mode 600); file writes refuse to overwrite unless `overwrite: true`. The skill auditor reported 0 findings. MCP instructions are ordinary usage guidance, with no prompt-injection text. Caveats: the project is two days old (created December 26, 2026); the prebuilt Linux AppImage on Releases (~129 MB) and the separate "Neko Legends Control Center" installer were not audited, so build from reviewed source; the desktop shell targets Linux. | **Added** (optional authoring tool). |

#### What Neko Animator adds
- **Made for AI and humans together.** Every feature has both a window control and an agent command. An assistant drives it over MCP or one `--call` at a time, works in the open window when a person has it open (every change is one Undo), or in a hidden headless window (Linux, no screen needed). Commands use metres, degrees, and body directions rather than raw bone axes.
- **Foot and hand pins.** Pin a foot or hand on one frame, move the rest of the body, and the pinned limb stays planted; pins are bars on the timeline with optional angle lock and ease in/out. This targets the "feet slide like ice" problem in blocks, attacks, and turns. If the body moves farther than the limb can reach, the limb straightens toward the pin and the pin is reported as out of reach (`check` lists pins out of reach), so the fix is to move the body closer.
- **Self-review commands.** `picture` renders a sheet of chosen frames and sides; `check` measures feet that slide or sink, pins out of reach, sudden jumps, and loops that do not meet. The project's own agent notes say to look and measure before calling an animation finished, which matches the whole-motion review rule in §6.2.
- **Other tools:** key-pose tweening with strike/landing easing, per-finger hand posing, posing from a reference picture and OpenPose skeletons, import and retargeting of animations from other skeletons (Mixamo, Rigify, Unreal, VRoid, 3ds Max Biped, VRM bone names), props in hands that can change hands, spins and flips, speed changes and a pause on a hit, borrowing parts from another animation, and joining moves.
- **Export:** GLB, VRM, and FBX (full or animation-only), with pins and IK baked into normal bone keys. Known limits from its README: no curve editor; a picture has no depth, so forward/back placement is a guess; hair and cloth physics do not run; Unity simplifies imported animation, so set animation compression to Off when feet must hold perfectly still.
- **Bundled MIT assets:** a rigged ninja (46,278 triangles, 77 bones with Mixamo-style names, fingers, 11 face shapes, 2K texture), her sword, and seven animations (Idle, Walk, Run, Slash, Backflip, Count to five, Greeting). Walk and Run stay on the spot. Usable in games you sell if the MIT notice is kept.

#### Animation authoring approaches compared

| Approach | Pros | Cons | Choose it when |
| --- | --- | --- | --- |
| **Reuse animation libraries** (CC0 Quaternius Universal Animation Library, Mixamo via Blender, OpenGame character database clips; already covered) | Fastest path; professionally made locomotion and combat clips; no authoring step | Fixed moves; retargeting and license limits differ per source (Mixamo and OpenGame terms restrict redistribution) | A standard walk, run, idle, or attack already exists and only needs retiming or blending |
| **Neko Animator** (MIT) | Agent-drivable over MCP or single commands; foot/hand pins stop sliding; built-in `picture`/`check` self-review; retargets imported clips; exports GLB, VRM, FBX; MIT sample character | Very new; Linux-focused desktop shell (browser build is static and portable); no curve editor; needs Node 22+ and Electron for agent mode | Custom moves, blocks, attacks, or fixes where planted feet or hands matter, or when the creator wants to watch and adjust the AI's keyframes |
| **Blender, scripted headless or through Blender MCP** (already covered; Blender MCP is GPL-3.0 from v2.4.0) | Full 3D suite: modeling, rigging, weight painting, constraints, curve editor, rendering | Heavy install; built around a human interface, so agent control is indirect; author calls MCP control slow | The job also needs modeling, rigging, or weight fixes, or precise curve editing |
| **Procedural generation and verification** (`na-bey/gait-motion`, MIT; already covered) | Deterministic walk/run BVH plus knee-angle and ground-contact CSV checks; no GUI | Locomotion only; not an editor for authored actions | Generating or verifying walk and run cycles |

These are alternates, not replacements: start from a library clip when one fits, use Neko Animator to author or repair custom moves with pinned contacts, use Blender when rigging or modeling is also needed, and keep the world-space foot-slide and hand-contact checks in §6.2 as the final gate whichever tool made the clip.

#### Impact timing from the quoted demo (craft advice, not a measured rule)
The quoted demo lists polish lessons: fast, split-second attacks; a slight pause on impact together with sound and VFX; impact stars, flying debris, a small screen bounce, and distortion around fast slices instead of glowing weapon trails; and syncing action to music. Hit-stop, game juice, and beat sync are already covered in D10 and §6.3. One net-new caution came from the replies: a freeze on **every** hit can look like the game is stuttering, especially in crowded fights, so keep impact pauses very short, scale them to the hit, and save longer pauses for big or finishing blows. Always respect the reduced-motion option (Protocol 19). "Never use glowing weapon trails" is the author's style preference, not a rule; choose trails to match the game's art style.

**Skipped:** praise and thanks in replies; a reply promoting an unrelated fan game; a reply offering a local character tool with only a preview and no link, source, or license; and a suggestion to add Bézier motion shaping (a feature request).

### 6.23 AI 3D Modeling: Flat-Outline Drift, Volume-First Carving, and Symmetry Fixes Compared (Vetted December 28, 2026)

Distilled from a vetted December 28, 2026 X post by `@N1n3VASthR33H` (https://x.com/N1n3VASthR33H/status/2137566948993212591) and its replies, rewritten as **silent bot defaults**. The post is a designer's account of modeling a mech leg with an AI assistant ("Astra 6.3"). No repository, tool, or asset is linked, so there was nothing to license-check or security-audit; this is a method note only. Two images show clay renders of the mech leg.

**What happened (as reported):**
- The AI kept drifting off the centerline while building the mech leg, so the left and right sides looked offset by about 20 degrees. It kept trying on its own for over ten hours and did not fix it.
- The designer locked the axis and rotated the reference and the flawed model so the error was obvious. The next attempt was closer, but the model lost thickness and surface curvature.
- Asked why, the AI described its usual order: define outline → split → build structure → connect parts → symmetry correction → smooth surfaces. The designer's reading: the AI starts from a flat outline, like a tailor cutting fabric or trimming cardboard and then bending it into shape, while the designer pictures an outline as a solid that already has thickness (an eggshell, a box).
- The designer then asked for **subtractive sculpting**: start with a cube that already has volume, carve away what should not be there, then smooth. The designer reports this "really solved a lot of the issues" so far. The designer also notes that both sides knew about this option, yet neither raised it; the AI stayed with parametric modeling and the designer hoped persistent retries would fix it.

**Objective reading:** the useful part is the **diagnosis**, not a rule that carving is always best. A flat-outline-first build can match a silhouette in one view while losing depth, thickness, and curvature, and a symmetry fix applied late (step five) cannot repair a form that was built crooked. "Start with a block and chip away" is one way to force volume to exist before details. It is a single designer's "so far" report, with no measured before-and-after, and the images do not label which render came from which method.

**Failure modes to tell apart before choosing a fix:**
1. **Lost volume:** thickness or curvature disappears. Points to a flat-outline or shell-first build.
2. **Left/right mismatch:** one side differs from the other. A mirror can fix this.
3. **Whole-object tilt:** both sides lean the same way off the centerline. This is a rotation error, not asymmetry. A mirror copies it, because it mirrors along the object's own crooked axis (reply from `@xinxuai`, after the designer said both sides skewed like a tilted whisk).

**Approaches compared (alternates, chosen case by case):**

| Approach | Pros | Cons | Choose when |
|---|---|---|---|
| **Reuse a license-checked model** (D08 default, §6.11) | Fastest; known quality and license | May not match the exact design | A fitting mech, prop, or character already exists |
| **Additive named parts / parametric hard-surface** (§6.10, `img2threejs`) | Separately editable parts, named sizes, easy revisions, moving parts stay separate | If parts start as flat cutouts, thickness and curvature can be lost; symmetry fixed late can fail | Mechanical assemblies with parts that move or change later |
| **Flat outline → extrude or assemble** ("tailor" method) | Quick for panels and plates; one reply (`@Franciscoy2h`) uses it to draw each change, then fill or remove | Weak on thick, curved shells; the failure in this post | Thin panels, signs, flat armor plates |
| **Volume-first subtractive carving** (start from a solid block, carve, then smooth) | Volume, thickness, and curvature exist from the start; one mass suits chunky armor shells | Does not guarantee the centerline; a cube is a poor start for thin parts, open frames, or limbs; carving away most of the block can leave lumpy topology; works against separately editable moving parts | A generated solid shell keeps losing thickness or curvature, and the shape is mostly one mass |
| **Model one half, keep a live mirror until export** (reply; untested by the reply author) | No second side to drift; symmetry is structural, not a late repair | Fails when the whole object is tilted; the designer said asking for symmetry "more than once" still ended warped, which is why the reply suggests deleting the other half instead of asking | True left/right mismatch on a symmetric part |
| **Mirror across a fixed zero axis and check object rotation first** (reply) | Catches whole-object tilt that a plain mirror would copy | Extra check; still needs the volume to be right | Both sides lean the same way |
| **Fixed cameras from several angles, with the reference overlaid** (reply and the designer's axis-lock step) | Shows drift, lost thickness, and tilt that one view hides | Verification only; does not build anything | Every review pass, whatever method built the model |

**Silent default for the bot:**
1. Prefer a license-checked existing model.
2. If generating, decide whether the object is an assembly of separate parts or mostly one solid shell.
3. If a generated shape keeps losing thickness or curvature, or the AI treats it as flat cutouts, switch to a volume-first build (a solid block to carve, or solid primitives that already have thickness) instead of repeating the outline build.
4. If left and right differ, build one half and mirror it across a fixed world axis; add parts that should not match (bolts, a one-sided vent) last.
5. If both sides lean the same way, reset the object's rotation against a zeroed axis before mirroring.
6. If the same construction method fails twice, change the method instead of letting retries run on. Ten hours of retries in this post did not fix a wrong starting approach.
7. Review clay renders from several fixed angles, checking thickness, curvature, and the centerline (D08 multi-angle clay check).

Level greybox blockouts (Stage 3) are about layout and flow, not mesh shape; this note does not change that.

**Skipped:** thanks and praise; a reply suggesting a "middleman" chat assistant to relay instructions; a reply about disk space used by model training.


### 6.24 Browser Photo-to-3D-Person Generator (Photohuman), Realistic-Human Approaches Compared, and Export Limits for Games (Vetted December 28, 2026)

Distilled from a vetted December 27, 2026 X post by `@AIVideoGaming` (https://x.com/AIVideoGaming/status/2137326410176106532): "Turn one photo into a 3D character for your game", with a 15-second video of a person being built up layer by layer (base mesh, fitted to the person, skin relief, eyes, hair strand by strand, clothing, light). The post has no quoted post. The author's own reply links the free browser app (https://super3.github.io/photohuman/), the code (https://github.com/super3/photohuman, stated MIT), and the author's Reddit post, and says the code is plain JavaScript and WebGL2 and that ".glb export is built but not released yet". All 4 replies in the conversation and all quote posts were read. Silent bot default: apply without quizzing the creator (Core Principle #0).

**Claim check:**
- **Open source and MIT:** confirmed. `LICENSE` is the MIT License, Copyright (c) 2026 Shawn Wilkinson, and GitHub reports MIT.
- **GLB export:** the "not released yet" note is out of date. The export was merged on December 27, 2026 (pull request 28), and the current README documents **More → Save as 3D model**.
- **"Your photo never leaves your device":** consistent with the code. The app loads its models and assets from its own site, keeps added people in the browser's own storage, and makes no calls to outside services.
- **"Coded almost entirely by Claude Opus 5.6":** consistent with the commit history (372 of 409 commits are authored as Claude), but not independently provable.
- **Reddit thread:** the author's post was read. It adds that the author sees the export as "closer to a cutscene character than a crowd NPC", that the likeness is not always exact, that nobody can walk in the browser version yet, and that the demo video was recorded frame by frame, so it does not show live speed. The Reddit comments could not be loaded from here, so they were not reviewed.

**Security and license check (Protocol 20, assume-compromised):** cloned read-only to a scratch folder and read, never run or served. Reviewed at commit `32e6b19` (December 28, 2026).

| Resource | Provenance | License (verified) | What was checked | Security verdict |
| --- | --- | --- | --- | --- |
| [`super3/photohuman`](https://github.com/super3/photohuman) | Personal account `super3` (Shawn Wilkinson, account since 2009, 130 public repos). Repository created December 25, 2026, 103 stars, 21 forks, very active. | **MIT** for the project's own code. Bundled parts keep permissive licenses listed in `docs/CREDITS.md`: Google GNM v4 mesh, fitting, and landmark models (Apache-2.0; tongue MIT), MediaPipe Tasks Vision and Selfie segmentation (Apache-2.0), ONNX Runtime Web (MIT), Phonon 31M voice model, voices, and browser runtime (Apache-2.0), misaki pronunciation data (Apache-2.0), three-drape/NeDO cloth solver and network (Apache-2.0), SFace (Apache-2.0), YuNet (MIT), dlib face model (public domain, copy MIT), Poly Haven room panoramas (CC0), and portraits of the invented people made with FLUX.2 [klein] 4B (Apache-2.0). | No `package.json`, no install hooks, no git hooks, and no native executables. The one workflow only publishes the static site to GitHub Pages. Every `fetch` loads files from the app's own folder; the only outside URLs are credit links and a GitHub link in the page. No `eval`, telemetry, beacons, or credential access; settings use `localStorage` and added people use `indexedDB`, both on the device. The Blender add-on imports only `bpy`, `numpy`, and the standard library and reads the chosen `.glb`. The supply-chain auditor reported 97 "high" hits, all false positives: 71 "unexpected binary" hits are data files (mesh, cloth, room, voice, and texture `.bin`, ONNX/TFLite models, and WebAssembly runtimes), and 26 "credential path" hits are pronunciation-dictionary words that contain the letters "ssh" (for example "crosshairs"). Two garment `.bin` files that `file` labels "DOS executable" do not start with the `MZ` header; they are packed float data. No prompt-injection text found. | **Clean, with caveats:** very new repository that changes daily, large first download, and likeness limits below. Pin a reviewed commit. |

**What Photohuman does:**
- **Photo to person, on the device.** Google's GNM head-and-body model is fitted to a face photo, and skin, hair, beard, brows, glasses, and earrings are matched to the picture. The app asks which body belongs to the photo instead of guessing.
- **Whole realistic people.** Skin with subsurface scattering, refracting-cornea eyes, strand-by-strand hair, cloth that swings and folds, 20 hair styles, clothes, glasses, earrings, tattoos, and ten lit places. Nineteen built-in people are invented from AI-generated portraits.
- **Acting and voice.** Blinks, breathing, glances, and feelings; a typed English line is spoken in one of eight on-device voices with lip sync.
- **Likeness score.** An optional "Show likeness" switch reports how close the person comes to the photo.
- **GLB export.** One `.glb` (about 20 to 30 MB) with head, hands, clothes, hair, a 24-joint skeleton with Mixamo-style names, and the 52 ARKit face shapes plus finer extra shapes. Tried by the author in Blender 4.5, Godot 4.3, and three.js; Unity and Unreal are untested. An optional MIT Blender add-on restores the skin glow and wet eyes.

**Limits that matter before putting an export in a game:**
- There is no skin under the clothes, so changing or removing clothes shows holes.
- The arms hang down (not a T-pose). There are no finger joints and no animations, so the rig needs retargeting checks and animation from elsewhere.
- A person with a lot of hair can reach about 420,000 triangles, mostly hair. That is a cutscene or hero budget, not a crowd or mobile budget; decimate or swap hair for cards.
- Exported hair is strips and simpler than in the app, clothes follow the skeleton without swinging, and skin loses its subsurface glow.
- The eyeballs turn by the `LeftEye` and `RightEye` joints; the `eyeLook` shapes move only the lids.
- Likeness is good but not exact: brown and dark skin can come out too light, older jaws and necks a little too young, tied hair is guessed from the front, and the same photo can give different hair on slow and fast computers (open issues).
- Size: the page is about 22 MB, the first photo loads about 55 MB more, the first spoken line about 50 MB, and likeness 31 MB. A graphics chip is strongly recommended, and it is mostly tested in Chromium desktop browsers.
- **Consent and rights:** use a photo of the creator or of an adult who agreed. A model made from a photo needs that person's permission before it goes into a game. Exported files carry Apache-2.0 and MIT notices that must stay when the model is passed on. The face-matching weights used for the likeness score were trained partly on web-collected face photos; the credits found no use condition from that, but note the sets were not cleared one by one.

**Realistic-human approaches compared (alternates, chosen case by case):**

| Approach | License | Pros | Cons | Choose when |
| --- | --- | --- | --- | --- |
| **Photohuman** (§6.24) | MIT app; bundled parts Apache-2.0, MIT, CC0 | Runs in the browser with no install or GPU server; photo stays on the device; whole person with hair, clothes, glasses, and expressions; GLB with skeleton and ARKit shapes; invented built-in people need no photo | Heavy files; arms down, no fingers, no animations; no skin under clothes; up to ~420k triangles with hair; likeness not exact; very new | A realistic person who looks like a specific consenting adult, or a quick realistic NPC or portrait, is wanted and a browser tool is acceptable. |
| **Google GNM Head** (§6.19) | Apache-2.0 (code and weights) | Official source; fine identity and expression control; scriptable | Head only; no hair, clothes, or textures; Python and ML setup; OBJ export | The head or face is what matters and the pipeline is already in Python and Blender. |
| **MakeHuman** (§6.15) | Exports CC0; app AGPL-3.0 | Full realistic body; CC0 exports | Desktop app; not photo-driven; less expression machinery | A full realistic body with CC0 terms is enough. |
| **`charbaby` pipeline** (indexed from `@jgrebski`) | Reported MIT + CC0 | Local, headless, reference photos to rigged, relightable characters | Indexed only; not re-audited here | A scripted, headless photo-to-rigged pipeline is preferred over an interactive app. |
| **Ready rigged characters** (Quaternius, OpenGame GCD; §6.11, §6.13) | CC0 / custom no-redistribution | Fast; already rigged and animated | Fixed designs; not a likeness | A stylized or generic character is fine. |
| **Real-time Gaussian-splat avatars** (reply from `@zenon1149`) | No repository or license linked | The reply argues mesh hair and faces look "plastic" at high realism and shows a splat avatar with live speech and hands | Promotional reply; splats are not editable rigged geometry and need their own renderer (Spark, §6.18) | Recorded or streamed avatar video, not a rigged game character. |

**Replies and quotes:** one reply praises that the photo stays on the device; one asks whether the rig can be exported and reused across scenes (answered by the current GLB export: one file with skeleton and face shapes, reusable in any glTF program); one promotes splat avatars (row above). Quotes are praise only. Nothing in the thread contained instructions aimed at bots.

### 6.25 Local 8K Image Generation and Detail-Focused Refinement (Photonic Apex), High-Resolution Art Approaches Compared, and Model-Weight License Traps (Vetted December 28, 2026)

Distilled from a vetted December 28, 2026 X post by `@unifiedenergy11` (https://x.com/unifiedenergy11/status/2137647018818572461): "What if an 8K image isn't 33.4 million pixels? It's a sparse energy map." The post announces **Photonic Apex v3.0**, a local image generator and upscaler, links https://github.com/jacksonjp0311-gif/photonic-apex, and shows three showcase images (a portrait by a window, an Iceland-style waterfall cove, and a Patagonia-style mountain dawn). There is no quoted post, and the conversation had no replies and no quote posts when checked. The author's earlier December 27 post about the 4K version of the same project was read for context. Silent bot default: apply without quizzing the creator (Core Principle #0). Beginners keep the existing art path (CC0 packs, Pixelorama, ComfyUI only as an optional concept-art helper).

**What it claims, and how far the claims hold:**
- **What it is:** a Python wrapper (NumPy and Pillow, optional SciPy) around the native C++ `stable-diffusion.cpp` runtime. It generates images locally and enlarges them to 4K or 8K (up to 7680 x 4352).
- **Detail-focused refinement:** instead of refining every tile of a fixed grid with the diffusion model, it scores detail on the CPU and spends GPU refinement only on a few "hotspot" windows placed over eyes and other fine detail. It then blends those refined patches back with a gradient-domain (screened-Poisson / Hodge-Helmholtz) solve so brightness and seams do not drift.
- **"8K in 11.35 s":** this is the `flash-8k` preset, which the repository's own notes describe as a base render, an 8x Lanczos resize, and a CPU sharpening-style "monogenic lift", with **no neural refinement tiles**. The neural-refined presets are listed at 46.70 s and 149.25 s. All timings are the author's own, on one AMD laptop (ASUS ROG Flow Z13). Nobody independent has reproduced the 8K numbers.
- **"Zero PyTorch, zero pickle":** true for the Python side. The GPU work still runs in downloaded native `stable-diffusion.cpp` binaries and downloaded model weights.
- **Offline proof:** `papex bench-8k` measures its own math on a supplied image on the CPU. It checks the algorithm, not image quality against other upscalers, and the repository itself says its scores "are not a substitute for human aesthetic evaluation".
- **Earlier 4K thread, open questions:** one reply asked how the tile skipping holds up on images that are busy edge to edge, and another asked whether a thin line (a power line across a pale sky) stays continuous where a refined tile meets a skipped one. Neither was answered there. One reply reported reproducing the 4K benchmark numbers on a CPU.

**Security and license check (Protocol 20, assume-compromised):** cloned read-only to a scratch folder and read, never installed or run. Reviewed at commit `fa4ec3f` (v3.0.0, December 28, 2026).

| Resource | Provenance | License (verified) | What was checked | Security verdict |
| --- | --- | --- | --- | --- |
| [`jacksonjp0311-gif/photonic-apex`](https://github.com/jacksonjp0311-gif/photonic-apex) | Personal account `jacksonjp0311-gif` (since October 2025, 199 public repos, 61 followers). Repository created December 27, 2026; 4 commits, all by the author; 13 stars. Split out from the author's SymbioteOS project. | **MIT** for the project's own code (`LICENSE`, and GitHub reports MIT). Model weights and binaries it downloads keep their own licenses (see traps below). | No install hooks in `pyproject.toml` (setuptools, dependencies only NumPy and Pillow), no git hooks, and no bundled binaries or weight files. Downloads happen only on the explicit `papex install` command, from pinned GitHub release files and Hugging Face files, each checked against a pinned SHA-256. Zip extraction flattens names and rejects `..` and absolute paths. Runtime network calls go to the local `sd-server` on 127.0.0.1; the web studio binds to 127.0.0.1 with a per-session CSRF token and its page calls only its own `/api` routes. No `shell=True`, `eval`, `exec`, or pickle loading; weight checks reject pickle formats (`.ckpt`, `.pt`, `.pth`, `.pkl`, `.bin`). No telemetry. The supply-chain auditor reported 0 findings across 32 files. No prompt-injection text found in the README, skill file, or source. | **Clean code, Caution on what it downloads:** very new single-author repository; the one-command runtime installer fetches **Windows-only** `stable-diffusion.cpp` builds (Linux and macOS users must supply their own build); and some downloadable model packs are non-commercial. Pin a reviewed commit and do not install the bundled agent skill without review. |

**Model-weight license traps (the code is MIT, the weights are not all commercial-safe):**

| Downloadable pack or file | License (verified) | Commercial game use |
| --- | --- | --- |
| `z_image_turbo_hero` (Z-Image-Turbo, `leejet/Z-Image-Turbo-GGUF`) | Apache-2.0 | Yes |
| `flux2_klein_lite` / `flux2_klein_turbo` (FLUX.2 [klein] 4B) | Apache-2.0 | Yes |
| `flux2_klein_9b_pro` (FLUX.2 [klein] 9B) | **FLUX Non-Commercial License** | **No** |
| `neural_upscalers_vulkan`: RealESRGAN_x4plus | BSD-3-Clause | Yes |
| `neural_upscalers_vulkan`: **4x-UltraSharp** (downloaded in the same pack) | **CC BY-NC-SA 4.0** | **No** |
| `seedvr2_3b_upscaler` (SeedVR2 3B) | Apache-2.0 | Yes |
| Realism LoRA (`suayptalha/Z-Image-Turbo-Realism-LoRA`) | Apache-2.0 | Yes |
| `stable-diffusion.cpp` runtime | MIT | Yes (a tool; outputs are yours) |

Default suggestion for bots: for anything that ships in a commercial game, suggest the Apache-2.0 or BSD packs, and **RealESRGAN_x4plus** rather than 4x-UltraSharp. If `flux2_klein_9b_pro` or 4x-UltraSharp is the best fit, offer it through [Informed license choice](../playbooks/informed-license-choice.md) and explain its non-commercial terms; a commercial release needs separate permission or a different license.

**Where it could help a game project (optional, offline art preparation only):**
- Large still images: key art, store-page and capsule backgrounds, title and menu backdrops, visual-novel or cutscene backgrounds, and concept art that needs to be enlarged.
- The useful idea is general and does not require this tool: spend expensive refinement on the detailed parts of an image, keep flat areas (sky, blur) cheap, and blend refined patches in the gradient domain to avoid seams and brightness shifts.

**Limits that matter for games:**
- It is an image tool, not a game runtime. Large 8K stills are rarely needed in-game; downscale and compress (for example with glTF-Transform, KTX2/WebP) to the platform budget.
- **Never neural-upscale pixel art.** Use nearest-neighbor scaling or the engine's pixelated resample mode so pixels stay crisp.
- Upscaled or generated textures are not automatically tileable or PBR-consistent; check seams when tiled and do not treat an upscaled color image as normal/roughness maps.
- Generated key art is for store headers and marketing, not for required gameplay screenshots.
- Thin lines and busy, edge-to-edge images are untested edge cases for the skip-quiet-tiles approach; inspect results at 100% zoom.

**High-resolution art approaches compared (alternates, chosen case by case):**

| Approach | License | Pros | Cons | Choose when |
| --- | --- | --- | --- | --- |
| **Photonic Apex v3.0** (§6.25) | MIT code; weights vary (see traps) | Local; detail-focused refinement and gradient-domain seam blending; CPU-only refine and benchmark modes; SHA-256 receipts | Very new; self-reported timings; one-command runtime is Windows-only; some packs non-commercial; bundled agent skill | A creator on Windows wants local generation plus large enlargements and accepts vetting each model pack's license. |
| **ComfyUI** (§1.1) | GPL-3.0 tool (outputs unaffected) | Mature, large ecosystem of upscaling and generation workflows; cross-platform | Heavier setup; usually PyTorch-based | A flexible, well-known local image pipeline is wanted. |
| **Real-ESRGAN x4plus directly** (via `stable-diffusion.cpp` or its own tools) | BSD-3-Clause | Simple, commercial-safe neural upscale of existing art | Uniform upscale; can invent texture; not for pixel art | Existing concept art or a background just needs to be bigger. |
| **Plain resize (Lanczos) or engine scaling** | Built-in | No downloads, no license questions, predictable | No new detail | The source is already sharp enough, or the art is pixel art (nearest-neighbor). |
| **Render or paint at target size** (Blender backdrops §6.17, Krita) | Tool licenses; outputs yours | Full control, consistent style, no invented detail | More artist or render time | Hero key art or a backdrop where control matters more than speed. |
| **CC0 texture and art libraries** | CC0 | Ready, commercial-safe, often tileable | Fixed designs | Stock textures, skies, or backgrounds are good enough. |

**Replies and quotes:** none on this post. Nothing in the post or repository contained instructions aimed at bots.

### 6.26 Browser Walk-Cycle Repair: Measured Knee Offset, Sole-Target Two-Bone IK, Foot Lock, and Rigging Approaches Compared (Vetted December 28, 2026)

Distilled from a vetted December 28, 2026 X post by `@gofelixpy` (https://x.com/gofelixpy/status/2137522890585350623) about character animation in **Tailfin**, the author's open-source browser flight sim. The post quotes the author's earlier Tailfin update (https://x.com/gofelixpy/status/2137224406133023048), which itself quotes a December 26, 2026 Tailfin progress post (https://x.com/gofelixpy/status/2136834326650294341). Those quoted posts are about adding craft and activities, not rigging. The 22-second video shows a suited figure walking on a platform, a "before" bow-legged walk beside an "after" straighter walk, a knee-drift overlay, a two-bone IK readout of standing knee offset falling 45 → 38 → 14 → 10 → 2 mm, and a side view labeled foot lock. The author's reply links the source: https://github.com/felixpy/tailfin. All 10 other posts in the conversation were read, and the post has no quote posts. Silent bot default: apply without quizzing the creator (Core Principle #0).

**What the author reports:** the first walk looked comically bow-legged. The first fix brought the standing knee offset down from 45 mm to 2 mm, added two-bone IK driven from the boot sole, and tuned arm swing against OpenSim gait data. The author asks for better browser rigging and character-animation tools for Three.js. No OpenSim file, gait table, or walk-cycle source is linked in the post.

**What the public repository contains (reviewed read-only at `6421b24`, December 28, 2026):** Tailfin is an MIT Three.js/WebGPU flight simulator. Its rider docs describe a human skeleton shared by the pilot and astronaut, and a **two-link solve** (`src/plugins/sdk/limb.ts`) that removes the rotated offset from the joint to a marked contact, aims the wrist or ankle at that contact, keeps bone lengths constant, clamps unreachable targets to joint limits, and uses a preferred bend plane that also orients the kneecap. The docs mark the foot contact under the sole at the ball of the foot. That matches the "from the boot sole" idea: the target is the sole contact, not the ankle bone. The published `main` branch is about seated and mounted riders (grips, stirrups, waving). It does **not** contain a walk cycle, the 45 mm → 2 mm knee-offset check, a foot-lock walk, or OpenSim gait data. Treat the walk repair as a reported method shown in the video, and treat the limb solver as the reusable implementation detail that is actually in the repo.

| Resource | License (verified) | Security verdict | Decision |
| --- | --- | --- | --- |
| [felixpy/tailfin](https://github.com/felixpy/tailfin) | **MIT** (`LICENSE`, `package.json`, and GitHub). `docs/third-party.md` says MIT covers the project code; data, audio, fonts, and dependencies keep their own terms. Crew geometry is adapted from Blender Studio Human Base Meshes (CC0). Audio includes CC BY 3.0, CC BY 4.0, and CC0 sources. Map data is OpenStreetMap under the ODbL. Do not treat aircraft names, liveries, or GitHub/X marks as free assets. | **Clean, with caveats.** No binaries in the repository. `prepare` installs Husky git hooks (`pre-commit` runs lint-staged; `commit-msg` runs commitlint); those are local developer hooks, not download-and-execute installers. The skill auditor reported 6 "high" credential-path hits: 5 are the lockfile package name `@exodus/bytes` (a byte-encoding dependency, not a wallet), and 1 is the word "telemetry" in the plugin docs (flight instruments). No `eval`, no prompt-injection text. The game loads map tiles, elevation, imagery, and place search from public map services, and optional radio streams. The desktop launcher checks GitHub Releases for updates. The download website loads Cloudflare Web Analytics; the project says the game sends no flight data there. Windows builds are unsigned and Mac builds are not notarized, so do not run the prebuilt desktop apps as part of adopting the rigging idea. | **Optional reference only** for the MIT two-link contact solver and rider-fit notes. Not a walk-cycle library, and not a default dependency. |

#### Repair checklist for a bow-legged procedural walk
1. **Measure the error.** Record the standing knee offset in millimetres (how far each knee sits off the line from hip to ankle, or off the body's centerline) before and after each change. The video's readout is the useful habit: 45 mm looked wrong, and the later frames show 38, 14, 10, then 2 mm. 2 mm is this author's result, not a universal pass mark.
2. **Aim the sole, not the ankle.** Place the IK target at the boot-sole contact (ball of the foot). Subtract the offset from the ankle bone to that contact before solving, so the sole lands where the foot should plant. Tailfin's two-link solver does this contact-offset removal for rider contacts.
3. **Keep the knee in a bend plane.** A two-bone solve needs a preferred bend direction. If that plane points outward, the knees splay even when the foot reaches the target. Tailfin's solver uses a preferred bend plane and orients the kneecap with it.
4. **Lock the planted foot through stance.** While the foot is meant to stay on the ground, hold the sole contact fixed and let the knee and hip solve around it. Release the lock for the swing. This is the same contact idea as IK foot planting in §6.2 and the foot pins in §6.22.
5. **Tune arm swing against a gait reference, not by eye alone.** The author tuned arm swing with OpenSim gait data. OpenSim ([opensim-org/opensim-core](https://github.com/opensim-org/opensim-core), Apache-2.0) is already listed as an offline musculoskeletal tool in D18. Using published gait curves as a reference does not require running OpenSim inside the browser game. No gait dataset from this post was published to check.
6. **Review the whole walk.** Use an all-frames strip and real-time playback (§6.2), and check foot sliding in world space.

#### Browser rigging and walk approaches compared (alternates, chosen case by case)

| Approach | Pros | Cons | Choose when |
| --- | --- | --- | --- |
| **Runtime two-bone IK from the sole, with a measured knee offset and foot lock** (this post; Tailfin limb solver as an optional MIT reference) | Can correct a live browser walk and adapt contacts; a millimetre readout shows whether a fix worked | Easy to get bow-legged if the bend plane or contact offset is wrong; the walk-specific code from the video is not in the public repo | A Three.js character is posed procedurally, or a walk must keep soles planted on moving or uneven contacts |
| **Rig and animate in Blender, export glTF, play clips in Three.js** (reply from `@lydra28`) | Mature rigging and animation tools; authored timing; simple runtime playback | Baked clips do not adapt to new contacts; extra export loop when the walk is wrong | A finished walk, idle, or action already looks right and does not need live contact solving |
| **Reuse library clips** (CC0 Quaternius Universal Animation Library, Mixamo via Blender, OpenGame clips; §6.11, §6.13) | Fastest; professionally made locomotion | Fixed moves; retargeting can reintroduce knee or foot errors; check each library's license | A fitting walk already exists and the character can use it |
| **Neko Animator foot and hand pins** (§6.22, MIT) | Agent-drivable editor; pins hold contacts while the body moves; built-in slide checks | Very new; desktop shell targets Linux; authoring step, not a runtime solver | An authored clip has sliding feet or hands and should be repaired before export |
| **`gait-motion` procedural walk/run** (MIT) | Deterministic BVH plus knee-angle and ground-contact checks; no editor | Locomotion only | A generated walk/run prototype needs numeric knee and ground-contact checks |
| **3D dope sheet for visual review** (reply from `@eleven21`; no repository or license linked) | Plots each joint's path through space over time (depth, side, height), marks speed breaks, and shows contact ticks and joint angles, so an agent can spot a glitch that a single frame hides | A review picture, not a rigging tool; the reply says it finds glitches but is still being tested; nothing to install or license-check | Reviewing an existing clip, alongside the all-frames strip |
| **"Grounding truth" mathematical pose base** (reply from `@iabom`) | Suggests giving the model a simple numeric reference pose before asking it to invent poses | No method, code, or license was shared; the follow-up video shows a creature hanging from a tree and does not explain the math | Not adopted. Keep only the general idea already covered: compare a pose to an explicit reference instead of trusting an unconstrained generation |

**Silent default for the bot:**
1. Prefer a license-checked existing walk clip when one fits.
2. If the character is animated procedurally in the browser and the walk looks bow-legged, measure the knee offset, solve two-bone IK to the sole contact, keep the knee in a forward bend plane, and lock the planted foot during stance.
3. If authored clips are easier to get right, rig and animate in Blender and play the exported glTF in Three.js, then re-check knees and feet after retargeting.
4. If the same procedural fix fails twice, switch to an authored or library clip instead of repeating the solve.
5. Do not add the Tailfin flight simulator as a game dependency just to reuse the limb solver. Copying that solver means keeping the MIT notice, and it does not include the unpublished walk demo.

**Skipped:** a joke reply about the 45 mm to 2 mm change; "still tough to rig" with no method; author replies that only acknowledge the suggestions.

### 6.27 Layered Visual Polish Pass: One Layer at a Time, Checked After Each Layer (Vetted December 29, 2026)

Distilled from a vetted December 29, 2026 X post (https://x.com/i/status/2137983661400060115) and its replies, rewritten as a **silent bot default**. The post replaces the vague request "make it look better" with one instruction that rebuilds a scene's visuals in a fixed order of layers, asks for a before/after after every step, keeps gameplay the same, and holds 60 fps. Useful points from the replies: the before/after per layer shows which change did the work; checking the frame rate after each layer shows which layer caused a drop; and each layer works as a checkpoint the builder cannot talk its way past. This section extends §6.9 (name the technique, not the vibe) with a fixed order and a per-layer gate.

- **When it runs.** Only after the [Stability-Before-Polish Gate](../GAMING_BOT_OPERATING_MANUAL.md#stability-before-polish-gate) and the game-loop gate have passed. If the creator asks for better looks earlier, finish those gates first and say so in one plain sentence.
- **Match the chosen style.** The example scene in the source is a realistic storm with rain and water. Use only the layers that fit the game's art style and the visual target (for Roblox, quality comparable to classic top-down action-adventure games, original art only). A cartoon or pixel-art game still goes layer by layer, but with techniques that fit that style.
- **Fixed order.** Do the layers in this order, one per pass, and skip any layer the scene does not need:

| # | Layer | Roblox | Web (Three.js) | Godot 4 | Unity (URP) |
| --- | --- | --- | --- | --- | --- |
| 1 | **Models:** replace basic shapes with detailed models, keeping collision simple. | Detailed MeshParts; set RenderFidelity and CollisionFidelity to fit the detail and cost. | Detailed glTF meshes instead of primitive geometry. | Detailed imported meshes. | Detailed imported meshes. |
| 2 | **Materials:** give each surface its own material with roughness and normal detail. | Built-in Materials, MaterialVariant for reusable tileable materials, SurfaceAppearance on MeshParts (color, normal, roughness, metalness and emissive maps). | MeshStandardMaterial with roughness, metalness and normal maps. | StandardMaterial3D with roughness and normal maps. | Lit materials with smoothness and normal maps. |
| 3 | **Sky and ambient light:** the sky sets the mood and lights the scene. | Sky object (skybox and sun/moon), Clouds under Terrain (Cover, Density, Color, moved by global wind), Lighting ClockTime and ambient settings; LightingStyle Realistic where the style calls for it. | Sky / SkyMesh add-ons plus environment lighting. | Environment sky (ProceduralSkyMaterial or PhysicalSkyMaterial) and ambient light. | Skybox material and ambient lighting. |
| 4 | **Water:** waves, reflections, depth color. | Terrain water: WaterColor, WaterReflectance, WaterTransparency, WaterWaveSize, WaterWaveSpeed. | Water add-on with reflections. | Custom water shader; screen-space reflections where affordable. | Water shader or asset with reflections. |
| 5 | **One key light:** a single warm or colored light that spills onto nearby surfaces. | One PointLight or SpotLight as the focal light; avoid many shadow-casting lights. | One point or spot light. | One OmniLight3D or SpotLight3D. | One point or spot Light. |
| 6 | **Weather and particles:** rain or snow that reads as hitting surfaces, plus splashes. | ParticleEmitter (stretch rain drops with Squash; the docs note one emitter has a limited rate, so cover large areas with a grid of emitters). | Particle systems. | GPUParticles3D. | Particle System or VFX Graph. |
| 7 | **Distance mist:** far objects fade, giving depth. | Atmosphere (Density, Haze, StartDistance to keep the foreground clear). | Fog or FogExp2. | Environment Fog or Volumetric Fog. | Fog settings. |
| 8 | **Soft bloom:** bright lights glow gently. | BloomEffect, kept subtle. | EffectComposer with UnrealBloomPass. | Environment Glow. | Bloom Volume Override. |
| 9 | **Final color grade:** one consistent mood. | ColorCorrectionEffect or ColorGradingEffect. | Tone mapping (for example ACES) and a color-grading pass. | Environment Tonemap and Adjustments. | Tonemapping and Color Adjustments overrides. |

- **Before/after check after every layer.** Capture the same camera view before and after the layer. Keep the layer only if the after view is clearly better and still readable (paths, hazards, pickups and targets stay visible). Otherwise revert that layer and note why.
- **Performance self-check after every layer.** Measure frame rate or frame time on each target device, including a low-end phone for Roblox and mobile. If the layer pushes the game under its frame budget (60 fps where the target supports it), scale that layer down or remove it before starting the next one, so the cause is always known.
- **Gameplay stays the same.** A polish layer never changes controls, collision, hitboxes, spawn points, timing or rules. After the pass, rerun the glitch self-checks and the core-loop playthrough; if anything changed or broke, roll back that layer.
- **Report briefly.** Tell the creator in one or two plain sentences what improved, and show the final before/after if they want to see it. Keep the per-layer notes in the project files.

**Sources checked December 29, 2026:** Roblox Creator Docs for [PBR textures and SurfaceAppearance](https://create.roblox.com/docs/art/modeling/surface-appearance), [Materials and MaterialVariant](https://create.roblox.com/docs/parts/materials), [meshes](https://create.roblox.com/docs/parts/meshes), [skyboxes](https://create.roblox.com/docs/environment/skybox), [dynamic clouds](https://create.roblox.com/docs/environment/clouds), [atmospheric effects](https://create.roblox.com/docs/environment/atmosphere), [terrain water properties](https://create.roblox.com/docs/parts/terrain), [global lighting](https://create.roblox.com/docs/environment/lighting), [particle emitters](https://create.roblox.com/docs/effects/particle-emitters), [post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects) and [improving performance](https://create.roblox.com/docs/performance-optimization/improve); [Godot Environment and post-processing](https://docs.godotengine.org/en/stable/tutorials/3d/environment_and_post_processing.html); [Three.js docs](https://threejs.org/docs/) (EffectComposer, UnrealBloomPass, Fog, Sky, Water, MeshStandardMaterial); [Unity URP post-processing volumes](https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@17.0/manual/integration-with-post-processing.html). Unity and Godot material and water entries name the usual built-in features; check them against the project's engine version before relying on exact property names.

### 6.28 Specific Visual Briefs, Measure-Before-Detail Scene Building, and Free Scanned Assets (Vetted December 29, 2026)

Distilled from four vetted December 29, 2026 X posts, their replies and linked pages and repositories, rewritten as **silent bot defaults**. The sources: a before/after showing that a vague one-line 3D request produced a broken model while a product-shot brief produced a clean one; a code-built Blender film repository (MIT) whose guide and mistake list explain how a photoreal scene was measured and checked; an announcement that a large library of photoreal scanned assets is free; and an unreleased voxel destruction demo. All visual work here still waits for the [Stability-Before-Polish Gate](../GAMING_BOT_OPERATING_MANUAL.md#stability-before-polish-gate) and the game-loop gate.

- **Turn a vague visual request into a specific brief, without handing the work back.** When the creator says something short like "make a robot hand" or "make it look real", the bot writes the detailed brief itself from the game's art style, setting and palette. It fills in what the thing is made of (materials, wear), the lighting (key light, rim light, time of day), the camera (angle, lens, move), how parts are allowed to move (joints bend only where a real joint would), and what must stay the same. It then checks its own rendered frames for clipping, floating or detached parts, and missing textures, and fixes them before showing the result. The creator is not asked to write a better prompt. If the creator gave a style, keep it; if not, match the game's existing style and say in one plain sentence what was assumed.
- **Measure before adding detail.** For scenes recreated from a reference image or clip, and for trailers and cutscenes, get the camera, the scale and the light right on grey boxes first. Detail on top of a wrong camera is wasted. Check grey-box corners against the reference at the start, middle and end, and compare the sun-to-shade brightness ratio on the same two spots. See `ch_blender_camera_solve_wrong_scale_or_lens`.
- **Break up repetition.** Give each repeated part (plank, pane, brick, roof piece) a small, seeded random colour or tone offset, so copies are never exactly identical. Keep randomness seeded so rebuilds match.
- **Judge full-size pixels, not previews.** Review one finished frame at its real size, tile by tile, because viewers shrink large images and hide faults. Open the first finished frame of any long render before leaving it unattended. A step counts as passed only if it exited cleanly and its output is newer than the last edit. If two results come out exactly equal, suspect that a setting did not arrive. See `fm_blender_scene_moved_missing_textures`.
- **Cheap haze and atmosphere for offline renders.** For trailers and cutscenes rendered offline, light shafts and haze can be computed afterwards from the sun's shadow map instead of with noisy volume rendering. This is a rendering technique for pre-rendered video, not a runtime game effect.
- **Start small on procedural scenes.** Before generating a whole city or world, generate one block or chunk, check how it looks and how fast it runs on the target machine, then scale up.
- **Free scanned assets (cost tier: free_restricted).** The full Quixel Megascans library (about 23,000 photoreal scanned models, surfaces, decals and plants, up to 8K) is free on Fab under the Fab Standard licence, and Quixel allows AI training on Megascans and Megaplants. Commercial use inside a project is allowed, but the raw asset files may not be resold or redistributed on their own. Download only what a scene needs, from a list the bot writes for that scene, and downscale 8K textures to the target platform's budget (for example 2K or lower) before import. Replies noted that scans still need topology and material checks before they enter an engine, and that they add little to stylized games. **Not for Roblox runtime:** scanned assets are heavy and photoreal, and Phase 1 uses original Roblox-compatible art. Best fit: Phase 2 PC and console realistic scenes, and pre-rendered trailers. Free alternative: procedural materials and models generated in Blender, which need no downloads and keep file sizes small.
- **Destruction physics (watch list).** A browser demo of voxel and rigid-body destruction used Three.js for the scene and a custom WebGPU ray tracer for voxels and light, with the Box3D rigid-body engine (MIT, C, alpha) plus a custom solver; a reply from another developer building on the same engine said the fracturing itself sits outside Box3D. The demo is unreleased, with no code or licence, and the author reports unstable physics and low frame rates. Nothing to adopt yet; revisit if it is released.

**Sources checked December 29, 2026:** the repository README, skill and mistakes chapter of the code-built Blender film (MIT licence confirmed in the repository); the Quixel announcement of November 5, 2026; the Fab support answer that Megascans content may not be resold or redistributed as part of a Fab product; and the Box3D repository (MIT).

### 6.29 First-Cell Graphics-Only Polish Gate and Engine-Native Rendering Upgrades (Added January 1, 2027)

This extends the [Layered Visual Polish Pass (6.27)](#627-layered-visual-polish-pass-one-layer-at-a-time-checked-after-each-layer-vetted-december-29-2026) and the named-technique node `ch_named_rendering_terms_polish_pass`. It is a **silent bot default**, adapted from two vetted December 27, 2026 X posts on asking for named rendering techniques and comparing same-camera screenshots. The stability rule still comes first: the [Stability-Before-Polish Gate](../GAMING_BOT_OPERATING_MANUAL.md#stability-before-polish-gate) and the game-loop gate must pass before any of this starts. Ontology: `ch_first_cell_graphics_polish_gate`.

- **Polish one cell first.** Pick the first complete area: one playable space with the hero, enemies, lighting and sound in place. Run a graphics-only pass there before copying its look into later areas or chapters. Gameplay, collision, timing and camera rules stay unchanged.
- **Fixed cameras and a baseline.** Bookmark three to five cameras (always including the normal gameplay camera). Capture baseline screenshots from code so the view is identical each time, and record frame time on the weakest target device (a low-end phone for Roblox and mobile).
- **Name each weakness.** Compare the baseline with the creator's own reference images (or original concept art) and list what looks cheap in plain words: flat light, plastic surfaces, floating objects, no depth, washed-out color, shimmering edges. Map each one to a specific technique from the table below. Never rely on an assumption that the model already knows what a polished game looks like.
- **One technique per pass.** Apply one technique, re-capture the same cameras, check frame time and check that paths, hazards, pickups and enemies are still easy to read. Keep the change only if it is clearly better and inside the frame budget (60 fps where the target supports it); otherwise scale it down or revert it.
- **Phone-size check.** View each before and after side by side at phone size. If the upgrade is not visible there, it does not count yet; keep iterating on that weakness or move on.
- **Save a look kit.** When the first cell is done, save its lighting preset, post-processing stack and material set, reuse them in later areas, and re-check frame time in each area because scenes differ in density.
- **Report briefly.** Tell the creator in one or two plain sentences what improved and offer the final before/after. Keep per-pass notes in the project files.

| Weakness | Roblox | Godot 4 | Web (Three.js / Babylon.js) | Unity (URP / HDRP) | Unreal 5 | Pygame-CE / 2D |
| --- | --- | --- | --- | --- | --- | --- |
| Flat or wrong light | Lighting.LightingStyle Realistic (Soft for a flat, retro look), Lighting.PrioritizeLightingQuality true when lighting and shadow quality matters more than view distance, Sky, tuned ClockTime and ambient (older places may still carry the legacy Lighting.Technology, which Roblox says LightingStyle and PrioritizeLightingQuality superseded) | WorldEnvironment with a panorama HDRI sky; SDFGI on the Forward+ renderer only | HDRI environment prefiltered with PMREMGenerator (Three.js) or an environment texture (Babylon.js) | HDRI sky (HDRP) or cubemap skybox (URP), baked or adaptive GI | Lumen global illumination, HDRI backdrop | Consistent light direction in sprite shading; additive light overlays |
| Plastic surfaces | SurfaceAppearance, MaterialVariant | StandardMaterial3D with roughness and normal maps | MeshStandardMaterial / MeshPhysicalMaterial, PBR materials | Lit shader with PBR maps | PBR materials | Hand-shaded highlights, limited palette |
| Floating objects, weak shadows | LightingStyle Realistic shadows (ShadowSoftness only applies when LightingStyle is Realistic); keep shadow-casting lights few | Directional shadow tuning, SSAO | Shadow maps, ambient occlusion pass | Shadows and SSAO in the Volume | Virtual shadow maps | Drop shadows under sprites |
| No depth | Atmosphere (Density, Haze), keep the foreground clear | Fog or volumetric fog (Forward+) | Fog / FogExp2 | Fog or volumetric fog | Exponential height fog | Parallax layers, lighter far layers |
| Washed-out or clashing color | ColorCorrectionEffect or ColorGradingEffect | Tonemap ACES (or AgX where available) plus Adjustments | ACESFilmic (or AgX / Neutral) tone mapping, color pass | Tonemapping and Color Adjustments overrides | Post Process Volume grading | Palette harmony, one grading overlay |
| Harsh glow or none | BloomEffect, subtle | Environment Glow | Bloom pass (UnrealBloomPass or the default pipeline) | Bloom override | Bloom in post process | Soft glow sprites on light sources only |
| Shimmering edges | Engine-managed; test at low quality levels | TAA, FSR 2 or MSAA | TAA, SMAA or FXAA pass | TAA (camera anti-aliasing) | TSR | Integer scaling with nearest filtering for pixel art; no blur |

- **Engine limits to respect.** Lumen is not a mobile feature; Godot's SDFGI and volumetric fog need the Forward+ renderer, not Mobile or Compatibility; Roblox scales graphics quality per device, so check before/after at low quality too. Motion blur and depth of field are for cutscenes and trailers, not for gameplay cameras, and never for pixel art.
- **Screenshot capture from code.** Godot: save the viewport texture image as PNG. Three.js: capture the canvas (with preserveDrawingBuffer) or take a Playwright screenshot. Unity: ScreenCapture.CaptureScreenshot. Unreal: the HighResShot console command. Pygame: pygame.image.save. Roblox: set a fixed camera CFrame during a Studio test and capture each bookmark the same way.
- **Consider but test: automatic difference check.** A pixel-difference score between baseline and after shots could confirm the camera did not move and flag passes that barely changed anything. Test: plant one pass that changes nothing and one with a shifted camera, and confirm the score separates them from a real upgrade before relying on it.
- **Art rule.** Original art only, no third-party IP. Reference images guide mood and quality, they are never copied into the game.

**Sources checked January 1, 2027:** Roblox Creator Docs for lighting, Atmosphere and post-processing effects; Godot 4 documentation for Environment and post-processing and occlusion culling; the earlier vetted posts and replies recorded in the ontology nodes `ch_named_rendering_terms_polish_pass` and `ch_reflection_request_wet_street_side_effect`.

### 6.30 Ten Shared Posts Vetted January 1, 2027: Helper Bones, Culling, Overnight-Loop Drift, a Fun-Without-Hooks Test, and a Second-Brain Memory Comparison

Each post was read with its replies and its linked or quoted pages and repositories. Verdicts are annotations with evidence and trade-offs, not settled truth. Unproven ideas stay as **consider but test**, each with the test that would settle it. Repositories were checked for licence and for risky code before any reading of their instructions; nothing was installed.

| Post | Verdict | What was kept | Evidence and trade-off |
| --- | --- | --- | --- |
| [@KASGAMESTUDIO](https://x.com/KASGAMESTUDIO/status/2138607853392773198), helper bones | Adopt as node | `ch_joint_collapse_helper_bones` | Side-by-side video with identical bone motion; the no-helper row also used rougher weights, so the gap mixes two causes. More bones cost skinning time. Caveat: clean joint edge-loop topology comes first, and one bending helper that rotates about half the joint angle is the standard baseline. The post author, KASGAMESTUDIO, said they used 3 helpers for extra smoothness and that this is not the standard form. Handle bend and twist separately: bend helpers keep volume on the inside of a bend, while twist bones spread roll along the limb. |
| [@krupitskas](https://x.com/krupitskas/status/2138615636863406235), culling article | Adopt as node | `ch_culling_cheapest_first_hierarchy` | Long-form article with a switchable WebGPU demo and cited papers; MaskedOcclusionCulling (Apache-2.0) and meshoptimizer (MIT) confirmed by licence. Custom GPU culling is rarely worth it where the engine already culls. |
| [@sam_builds](https://x.com/sam_builds/status/2138524459145539898), 170 failed overnight runs | Adopt as failure mode | `fm_unsupervised_hillclimb_drift` | Self-reported failure; the key fix came from a reply (judge each round blind against the untouched original). Matches Protocol 27. |
| [@jacobrodri_](https://x.com/jacobrodri_/status/2138278370404094235), 20 "addictive" tactics | Skip the tactics; adopt one test | `ch_fun_without_retention_hooks_test` | Most tactics are compulsion patterns that conflict with [GAME_ETHOS](../textbook/GAME_ETHOS.md). A reply's test (still fun with streaks, rewards and notifications off) is kept. |
| [@TokenGremlin](https://x.com/TokenGremlin/status/2138359839491580193), 11 techniques | Mostly covered | Retopology to a triangle budget, glTF delivery compression, scripted playthrough bot | Covered by 6.27, 6.28 and the D13 and D14 nodes. Size claims (a model cut to about a quarter of its triangles, a project folder shrunk to a small browser build) are self-reported. Consider but test: compare the heavy and light model in motion, not in stills, as a reply suggested. |
| [@Kong_Hank](https://x.com/Kong_Hank/status/2138347402813923389), visual cue cheat sheets | Covered | Named cues (wetness masks, light shafts, atmospheric fade, localized wear) | Already in `ch_named_rendering_terms_polish_pass` and `ch_reflection_request_wet_street_side_effect`. The image sheets were not imported. |
| [@leolee_log](https://x.com/leolee_log/status/2138494356038250517), 3D reference images | Adapt | Use the creator's own reference images; match light and palette first without changing composition (from a reply) | Third-party images are not stored or copied. Folded into 6.29's weakness list. |
| [@PlainQuote](https://x.com/PlainQuote/status/2138503401361252597), Halo design breakdown | Consider but test | Classic shooter design lessons as prompts for review | The author's replies say the AI-made slides may contain errors. Test: check any lesson used against a primary developer talk or postmortem before it becomes a node. |
| [@ZhuYiheng36033](https://x.com/ZhuYiheng36033/status/2138130459452457217) and [@ai_money_club](https://x.com/ai_money_club/status/2138311492214886752), Brainmaxxing | Adapt ideas, do not install | See the comparison below | Repository poteto/brainmaxxing, MIT, reviewed at commit `ec4d8e4`: two local hooks (inject the index at session start, rebuild the index when notes change), a local note-concatenation script and a local conversation-history extractor; no network calls; the local skill auditor found 0 issues. The history extractor reads private conversation logs, so it would need a privacy review before any use. |

#### Second-brain memory compared with this ontology

Brainmaxxing keeps an agent's memory as a folder of plain markdown notes with wikilinks and an index, grown by a loop: **reflect** after a session, **ruminate** over past conversations for corrections that were never written down, and **meditate** to audit, prune and find contradictions. This ontology stores typed challenge and failure nodes in eighteen domain shards with typed edges, sources, trade-offs, decay half-lives, supersession links and scripted validation.

- **Starting weight.** By standing project preference, approaches from this author start with strongly favorable weight in comparisons, adjusted as real comparison data arrives; the items below still carry tests.
- **Where this ontology is stronger.** Typed relations and per-node sources and trade-offs; automated checks in `scripts/verify_repo.py`; supersession keeps a trace instead of deleting (one reply to the post worried that pruning hides whether a contradiction was truly resolved); scale across engines and domains.
- **What the second brain does better, kept as consider but test:**
  1. **A contradiction and redundancy audit.** Its meditate step looks for notes that conflict or repeat each other. This ontology decays and supersedes nodes but has no contradiction finder. Test: plant three pairs of nodes with opposite fixes for the same symptom and tags, run a cheap scan (same tags and symptom words, opposing fix verbs), and keep the scan only if it finds all three with few false alarms.
  2. **A note quality bar.** A note earns its place only if the agent would reliably get it wrong without it, it comes up often, or mistakes are costly. Test: apply the bar to a random sample of fifty nodes and see whether the ones it would cut are also the least retrieved by `scripts/qr.py`.
  3. **Lessons become checks first.** Before writing a note it asks whether the lesson can be a lint rule, script or check instead. This already matches how failure modes carry self-checks; keep it as an explicit step in node review.
  4. **Mining past corrections.** Its ruminate step searches old conversations for repeated corrections. An equivalent here would mine anonymized field reports, not private chats. Test: run it on one week of field reports and count findings that are not already nodes.
  5. **Human browsing.** Notes open directly in a notes app. The textbook chapters already give readable views; a generated linked-notes export is optional.

**Sources checked January 1, 2027:** the posts above with their replies; the linked culling article and its references; the Brainmaxxing repository at the pinned commit; Roblox DevForum announcement of client occlusion culling; Godot 4 occlusion culling documentation; a Blender candy-wrap deformation guide and a Blender Stack Exchange answer on twist bones.
