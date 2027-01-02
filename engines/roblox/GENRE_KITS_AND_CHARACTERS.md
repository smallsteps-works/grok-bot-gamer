# Roblox Engine Pack — Genre Starter Kits, Rigged Characters & Drop-In Gameplay Systems

> **Engine Pack:** `engines/roblox/` (Phase 1)  
> **Applies to:** [Stages 1, 3, 4, 5](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md)  
> **Core Protocols Enforced:** [Protocol 4 (Never-Overwrite Versioned Builds), Protocol 5 (Playtest & Legibility Gate), Protocol 6 (Asset Upload-Status Check), Protocol 12 (Drop-In Preservation), Protocol 13 (Licensing & Supply-Chain Screen)](../../GAMING_BOT_OPERATING_MANUAL.md)  
> **Verified:** December 26, 2026 — all 23 official Roblox reference templates, community genre kits across 8 genres, rigged character & animation packs, and drop-in gameplay systems below were live-verified against Roblox Creator Hub, GitHub, and X.

**License Hygiene Rule:** Every GitHub repository below was checked directly for its license. **Prefer MIT, Apache-2.0, MPL-2.0, or CC0-1.0** for commercial Roblox experiences. Copyleft (**GPL-3.0 / AGPL-3.0**) and **Unspecified** repos are explicitly flagged as *Reference / Study-only* unless the creator obtains permission or complies with copyleft terms.

Related chapters:
- [ASSETS_3D_VFX_AUDIO_UI.md](ASSETS_3D_VFX_AUDIO_UI.md) — CC0 3D, texture, skybox, VFX, audio & UI libraries
- [LUAU_ARCHITECTURE_AND_PATTERNS.md](LUAU_ARCHITECTURE_AND_PATTERNS.md) — copy-ready strict Luau patterns for hardening any adopted kit
- [DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](DESIGN_NETCODE_MONETIZATION_LIVEOPS.md) — genre blueprints, Server Authority, ProfileStore, and Paid Random Items compliance
- [X_COMMUNITY_INDEX.md](X_COMMUNITY_INDEX.md) — Part 4 lists the verified X threads behind this catalog
- [GENRE_UX_CONVENTIONS.md](GENRE_UX_CONVENTIONS.md) — Smart-Defaults Doctrine: after picking a genre kit, apply the player-expected lobby, camera, HUD, and mobile ergonomics conventions for that genre automatically

---

## 1. Official Roblox Open-Source Reference Templates, Developer Modules & Sample Places

Roblox maintains **23 official uncopylocked Studio Templates** (source: [Creator Hub Templates](https://create.roblox.com/docs/resources/templates) and [Roblox/creator-docs templates manifest](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/templates.md)). All templates are free to open, remix, and publish as the foundation of your own Roblox experience under the Roblox Terms of Use. Official templates are the **safest first foundation** for a beginner: no third-party license questions and no community backdoor risk.

### 1.1 Tier-1 Modern Gameplay Reference Templates (Best for Forking & Learning)
| Template | Place ID | Universe ID | What Systems It Provides / Teaches |
|---|---|---|---|
| **Platformer** | `18636963376` | `6314775459` | Modern 3D character controller (double jump, dash, roll, long jump), moving platforms, one-way platforms, coin pickups, example tower course. |
| **Laser Tag** | `17823019220` | `6106389365` | Full FPS blaster system (configurable damage, ammo, recoil, spread via Attributes), extensible round & scoring loop, PBR arena. |
| **FPS System** | `17823017290` | `6106388692` | Isolated FPS blaster system extracted from Laser Tag + shooting range targets (ideal for dropping FPS mechanics into a custom map). |
| **Racing** | `16078915506` | `5557500170` | Modern working race car chassis + modular winding track pieces for rapid track assembly. |
| **UGC Homestore** | `110446511895848` | `6680068955` | Modular store architecture + interactive try-on/buy mannequins that auto-populate with your published Marketplace UGC items. |
| **Modern City** | `13165709401` | `4594822820` | Modular snapping walls, windows, and doors kit demonstrating grid-aligned architectural kitbashing. |
| **Concert** | `10275826693` | `3760683948` | Large-scale live-event stage, lighting rigs, and crowd-ready spatial layout. |

### 1.2 Classic & Genre-Specific Official Templates
| Template | Place ID | Universe ID | Core Systems / Environment Included |
|---|---|---|---|
| **Classic Obby** | `203812057` | `93412282` | Checkpoints, speed pads, jump pads, and player hazards — fastest zero-code obby starting point. |
| **Line Runner** | `301530843` | `115791780` | Infinite side-scrolling runner scripts, obstacle lanes, and high-score round loop. |
| **Capture the Flag** | `92721754` | `37613887` | Red/Blue team assignment, 5-minute round timer, flag pickup/return scoring loop. |
| **Team / FFA Arena** | `301529772` | `115791512` | Team vs. Free-for-All combat arena round logic and spawn management. |
| **Combat** | `203885589` | `93431584` | Basic PvP combat starter arena and tool setup. |
| **Move It Simulator** | `5353920686` | `1876281622` | Official simulator-style starter place (progression + activity loop reference). |
| **Mansion of Wonder** | `6936227200` | `2653926164` | VFX/particle showcase and hub-world layout reference. |
| **Classic Racing** | `215383192` | `95830130` | Lightweight legacy track + vehicle template. |
| **Village** | `520390648` | `202770430` | Rural houses, gardens, and orchards for RPG/farming hubs. |
| **Castle** | `203810088` | `93411794` | Destructible medieval castle and foliage kit. |
| **Suburban** | `366130569` | `138962641` | Neighborhood homes, playground, gas station (roleplay/tycoon backdrop). |
| **Pirate Island** | `264719325` | `107387509` | Destructible pirate ship with working cannons + multi-island Terrain Editor examples. |
| **Starting Place** | `379736082` | `142606178` | Beginner Studio sandbox covering parts and Terrain Editor basics. |
| **Baseplate** | `95206881` | `28220420` | Clean 4x4 stud-grid baseplate canvas for Rojo-first builds. |
| **Classic Baseplate** | `6560363541` | `2464612126` | Classic baseplate canvas for Rojo-first builds. |
| **Flat Terrain** | `95206192` | `28223770` | Flat terrain canvas for Rojo-first builds. |

**Count check:** 7 Tier-1 templates + 16 classic/genre templates = **23 official templates**.

### 1.3 Official Roblox Developer Modules & Open-Source GitHub Repositories
- **Roblox Developer Modules** (https://create.roblox.com/docs/resources/modules): Official plug-and-play social & gameplay modules built to work out-of-the-box and be customized:
  - **Selfie Mode**, **Photo Booth**, **Merch Booth** (in-game avatar item shop), **Friends Locator**, **Spawn With Friends**, **Emote Bar**, **Profile Card**, **Surface Art**, **Scavenger Hunt**, and **Event Sequencer** (https://create.roblox.com/docs/resources/modules/event-sequencer).
- **Roblox/creator-docs** (https://github.com/Roblox/creator-docs): Full official documentation, Luau code samples, template manifests, and design guides (e.g., [Introduction to Quest Design](https://create.roblox.com/docs/production/game-design/introduction-to-quest-design)).
- **Roblox/open-game-eval** (https://github.com/Roblox/open-game-eval): Official Roblox open-source evaluation suite containing structured sample-game benchmark places for testing AI-assisted Roblox game building.

---

## 2. Community Open-Source Forkable Genre Starter Kits (8 Genres)

Every repository below was live-verified on December 26, 2026. Repositories with **MIT / Apache-2.0 / MPL-2.0** licenses are safe to fork and build commercial Roblox games upon. **AGPL-3.0 / GPL-3.0** repositories can be offered through [Informed license choice](../../playbooks/informed-license-choice.md) (see §2.2); embedding them in a commercial game requires following their copyleft terms, such as sharing source code. **Unspecified** repositories are study-only until a license is verified.

The 8 genres covered are: **1. Obby / Platformer**, **2. Tycoon / Base Builder**, **3. Simulator / Pet / RNG**, **4. RPG / Dungeon**, **5. Survival / Crafting**, **6. Horror**, **7. PvP / Combat / FPS**, and **8. Racing / Vehicle**. A **Round-Based / Party / Minigame** foundation built from official Roblox templates is included alongside them, plus a Rojo base scaffold and a community meta-catalog.

### 2.1 Commercial-Safe Permissive Kits (MIT / Apache-2.0 / MPL-2.0) + Official Remixable Foundations

| Genre | Repository / Kit | URL | License | What It Provides & How to Use It |
|---|---|---|---|---|
| **Rojo Base Starter** | **rojo-template** (`Newspicel`) | https://github.com/Newspicel/rojo-template | **MIT** | Clean Rojo project scaffold for starting any genre from scratch with Git + Studio sync. |
| **Obby / Platformer** | **roblox-obby** (`isaaccarrington`) | https://github.com/isaaccarrington/roblox-obby | **Apache-2.0** | Minimal, clean Luau codebase for checkpoint-based obbies; pair with Roblox's official **Platformer** template (`18636963376`) for double-jump/dash/roll physics. |
| **Tycoon / Base Builder** | **roblox-tycoon-kit** (`gue-hub`) | https://github.com/gue-hub/roblox-tycoon-kit | **MIT** | Modular Roblox tycoon framework: plots, droppers, buyable buttons, and server-authoritative purchase validation wired via simple Studio naming conventions. |
| **Survival / Crafting** | **SurvivorCore** (`TemujinCalidius`) | https://github.com/TemujinCalidius/SurvivorCore | **MIT** | Batteries-included, creator-extensible survival game framework (mechanics decoupled from art/content — bring your own items, world, and CC0 models). |
| **Horror / First-Person** | **RENTED_old_rbx** (`ReRand`) | https://github.com/ReRand/RENTED_old_rbx | **Apache-2.0** | Complete open-source first-person 3D sit-and-survive horror game (published Roblox experience source) — great reference for tension pacing, AI threats, and atmosphere. |
| **PvP / Melee Combat** | **AMS (Advanced Melee System)** (`hatmatty`) | https://github.com/hatmatty/AMS | **MIT** | Open-source melee combat framework; pair with MIT `ClientCast` or `RaycastHitbox` for lag-compensated hit detection. |
| **Racing / Vehicle** | **OpenChassis** (`OpenChassis`) | https://github.com/OpenChassis/OpenChassis | **MIT** | Clean MIT-licensed motored vehicle chassis system for Roblox — ideal permissive base for driving/racing games. |
| **Racing / Vehicle** | **A-Chassis** (`lisphm`) | https://github.com/lisphm/A-Chassis | **MPL-2.0** | Industry-standard community Roblox car chassis with suspension, gearing, tuning docs, and active releases (MPL-2.0 allows commercial use while keeping edits to MPL files MPL). |
| **Round-Based / Party / Minigame** | **Capture the Flag** (`92721754`) + **Laser Tag** (`17823019220`) + **Event Sequencer** | https://create.roblox.com/docs/resources/templates | Roblox ToS (Free to remix) | Combine Laser Tag's round state machine (`Intermission -> Active -> PostRound`) with Roblox's official [Event Sequencer](https://create.roblox.com/docs/resources/modules/event-sequencer) module for party/minigame lobbies. |

**Genre coverage note:** Every verified community kit for **Simulator / Pet / RNG** and **RPG / Dungeon** is *Unspecified* or **AGPL-3.0**. Unspecified kits are study-only, and AGPL kits can be offered with informed choice (§2.2). For the default suggestion in those genres, start from an official template (**Move It Simulator** `5353920686` for simulators; **Village** `520390648` or **Castle** `203810088` for RPG hubs), add the permissive drop-in systems in §4, and write original Luau. For the default commercial FPS suggestion, use the official **FPS System** (`17823017290`) or **Laser Tag** (`17823019220`) plus `FastCast2` instead of the GPL-3.0 SPEARHEAD weapon system.

### 2.2 Copyleft and Reference Kits (Copyleft AGPL-3.0 / GPL-3.0 or Unspecified License)

Offer AGPL-3.0 / GPL-3.0 kits through [Informed license choice](../../playbooks/informed-license-choice.md). If the creator chooses one, the game must follow its source-sharing terms or the creator needs separate permission. Kits with an unspecified license are for reference only; tell the creator plainly that their permission is unknown.

| Genre | Repository / Kit | URL | License | What It Provides & How to Use It |
|---|---|---|---|---|
| **Simulator / Pet** | **roblox-petsystem** (`SeenKid`) | https://github.com/SeenKid/roblox-petsystem | Unspecified *(verify / reference)* | Drop-in pet follow/equip system for simulator and collector games; pair with `ProfileStore` for persistent inventory. |
| **Simulator / RNG** | **colorrng** (`OttoHatt`) | https://github.com/OttoHatt/colorrng | **AGPL-3.0** *(Offer with informed choice — copyleft)* | Complete RNG Roblox game architecture using the Nevermore ecosystem. **Warning**: AGPL-3.0 requires disclosing full source if modified; study the loop pattern and write clean MIT Luau. |
| **Simulator / RNG** | **UGC-Box-RNG** (`f1shyondrugs`) | https://github.com/f1shyondrugs/UGC-Box-RNG | Unspecified *(Study/Reference)* | Full RNG box-opening game structure for studying roll tables, pity/luck curves, and UI presentation (enforce May 2026 Paid Random Items compliance). |
| **RPG / Dungeon** | **roblox-rpg-kit** (`jakierice`) | https://github.com/jakierice/roblox-rpg-kit | Unspecified *(Study/Reference)* | Assets and modular RPG functionality (character progression, combat hooks, world structure). Combine with MIT `SimpleDialogue` + `Questline` + `Satchel` for a clean permissive RPG stack. |
| **Horror / Co-op** | **haunted-mansion-roblox-game** (`freesk`) | https://github.com/freesk/haunted-mansion-roblox-game | Unspecified *(Study/Reference)* | Co-op Roblox horror mansion escape project structure. |
| **PvP / FPS / Weapons** | **SPEARHEAD** (`Nyemse`) | https://github.com/Nyemse/SPEARHEAD | **GPL-3.0** *(Offer with informed choice — copyleft)* | Open-source Roblox weapon system. **Note**: Because it is GPL-3.0, the default permissive suggestion is Roblox's official **FPS System** (`17823017290`) or **Laser Tag** (`17823019220`) + `FastCast2` for permissive commercial FPS builds. |
| **PvP / Combat & Vehicles** | **combatframework** (`Woster0`) & **CombatSystems** (`monobrov1234`) | https://github.com/Woster0/combatframework · https://github.com/monobrov1234/CombatSystems | Unspecified *(Study/Reference)* | Community combat and vehicle/gun library references. |

### 2.3 Meta-Catalog

| Catalog | Repository | URL | Type | What It Provides |
|---|---|---|---|---|
| **Meta-Catalog** | **OpenRoblox** (`officialmmt`) | https://github.com/officialmmt/OpenRoblox | Community Directory | Continuously updated GitHub index of open-source Roblox tools, frameworks, and libraries. |

Check each repository listed by a community directory individually for its license before adopting it.

---

## 3. Open-Source Rigged Character Packs, R15/R6/Custom Rigs & Animation Systems

### 3.1 Official Roblox Reference Rigs (Blender / Maya / FBX)
- **Character Body Reference Files** (https://create.roblox.com/docs/art/characters/project-files): Official downloadable `.fbx`, `.blend`, and `.ma` project files for building custom avatars and NPCs, including:
  - **Advanced R15 Rigs** (with articulated fingers, shoulders, dynamic heads, layered accessories, and 2K PBR textures): `Mannequin-HigherFidelity.zip`, `Robuta-HigherFidelity.zip` (anime-style), and `HipToBeSquare-HigherFidelity.zip` (blocky-style).
  - Standard R15/R6 rig references for clean bone-naming compliance when importing into Studio's **3D Importer**.

### 3.2 CC0 Rigged 3D Character & Animation Libraries (Roblox-Importable via Blender `.fbx`/`.glb`)
| Asset Pack / Library | URL | License | Contents & Roblox Import Notes |
|---|---|---|---|
| **Quaternius — Universal Animation Library (v1 & v2)** | https://quaternius.itch.io/universal-animation-library · glTF mirror: https://github.com/J-Ponzo/gltf-universal-animation-library | **CC0-1.0** | Industry-favorite free humanoid animation library (walk, run, jump, roll, sword/attack combos, idle, death) on a clean standard rig. Import `.glb`/`.fbx` via Studio **3D Importer** or retarget in Blender to Roblox R15. Validated on X by `@MohammedAshraf` & `@daniel_nguyenx` (Dec 2026). |
| **KayKit — Character Pack: Skeletons 1.0** | https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Skeletons-1.0 | **CC0-1.0** | 4 stylized low-poly rigged skeleton characters (minion, rogue, warrior, mage) with modular weapons/props — drop straight into dungeon/RPG/horror games as skinned `MeshPart` NPCs. |
| **KayKit — Character Animations** | https://kaylousberg.itch.io/kaykit-character-animations | **CC0-1.0** | Clean, snappy stylized character animation set designed to pair with all KayKit character rigs (Adventurers, Skeletons, Knights). |
| **Mixamo -> Blender -> Roblox R15 Pipeline** | https://www.mixamo.com + https://create.roblox.com/docs/art/characters/project-files | Royalty-free (Adobe Mixamo ToS) | Upload any humanoid `.fbx` to Mixamo for free auto-rigging + motion-capture animations, download FBX, clean/retarget bone hierarchy in Blender if needed, and import via Roblox Studio **3D Importer** -> **Animation Editor** (`Publish to Roblox` to get an `rbxassetid://`). *Community caveat*: Avoid raw unedited Mixamo emotes in polished games (players recognize them instantly, per `@NPCAcid` Dec 2026); blend, trim, or layer with IK. |

### 3.3 Open-Source Roblox IK, Procedural Animation, NPC Pathfinding & Behavior Trees
| System | URL | License | What It Does |
|---|---|---|---|
| **roblox-movement-system** (`luaupawed`) | https://github.com/luaupawed/roblox-movement-system | **MIT** | Viral Dec 2026 open-source Luau movement & procedural IK system (2,641 likes on X): sprint, stamina, crouch, slide, dynamic foot IK on uneven terrain, edge balance, vaulting, and fall rolls with ID-based animation slots. |
| **Roblox Native `IKControl`** | https://create.roblox.com/docs/animation/inverse-kinematics | Built-in Engine API | Roblox's native real-time Inverse Kinematics instance (`LookAt`, `Transform`, `Position`, `Rotation` modes) for foot planting, head tracking, and object-carry rigs (demonstrated by `@SyncdStudios` on X for adjustable R15 carry systems). |
| **SimplePath** (`grayzcale`) | https://github.com/grayzcale/simplepath | **MIT** | Battle-tested open-source wrapper around Roblox `PathfindingService` with automatic recomputation, stuck detection, jump handling, and waypoint visualization for chasing/patrolling NPCs. |
| **NoobPath** (Creator Store) | https://create.roblox.com/store/asset/135165598765146/NoobPath | Creator Store | Modern lightweight pathfinding module designed as a cleaner, easier-to-configure successor to SimplePath for NPCs and pets. |
| **RbxBehaviorTree** (`Fangous`) | https://github.com/Fangous/RbxBehaviorTree | **MIT** | Clean Luau Behavior Tree implementation (`Sequence`, `Selector`, `Condition`, `Task` nodes) for modular enemy AI, boss phases, and horror stalkers without spaghetti `if/else` loops. |

Every imported character mesh or animation still passes [Protocol 6 (Asset Upload-Status Check)](../../GAMING_BOT_OPERATING_MANUAL.md) before a build is called playable.

---

## 4. Drop-In Open-Source Gameplay Systems

These modular libraries drop cleanly into Rojo (`src/ReplicatedStorage/Packages/` or `Modules/`) so beginners never have to reinvent finicky engine plumbing. Most are MIT / MPL-2.0; any library without a verified permissive license is flagged in the License column:

| Category | Library / Module | URL | License | Why Use It |
|---|---|---|---|---|
| **Hotbar & Backpack UI** | **Satchel** (`RyanLua`) | https://github.com/RyanLua/Satchel | **MPL-2.0** | Modern, customizable, controller/mobile-friendly open-source replacement for Roblox's dated default CoreGui Backpack/Hotbar. |
| **Dialogue System** | **SimpleDialogue** (`Crabzzai`) | https://github.com/Crabzzai/SimpleDialogue | **MIT** | Lightweight branching NPC dialogue system for RPGs, tycoon tutorials, and story games. |
| **Quest System** | **Questline** (`FarFromLittle`) | https://github.com/FarFromLittle/Questline | Unspecified *(check repo)* | Modular Roblox quest creation and objective tracking module; pair with Roblox's official [Quest Design Guide](https://create.roblox.com/docs/production/game-design/introduction-to-quest-design). |
| **Projectiles & Ballistics** | **FastCast2** (`weenachuangkud`) / **FastCast: Redux** | https://github.com/weenachuangkud/FastCast2 · https://create.roblox.com/store/asset/4453855787/FastCast-Redux | Open-Source (GitHub / Creator Store) | Modernized, statically-typed, Parallel-Luau-capable projectile simulation (gravity, piercing, ricochet, visual cosmetic bullets) without laggy physics parts. |
| **Melee Hitboxes (Shapecast)** | **ShapecastHitbox** (`x-up`) | https://github.com/x-up/ShapecastHitbox | Unspecified *(check repo)* | Modern hitbox module built on Roblox's native `Workspace:Shapecast()` API — avoids thin-ray tunneling on fast sword swings. |
| **Melee Hitboxes (Client-Lag-Comp)** | **ClientCast** (`Pyseph`) | https://github.com/Pyseph/ClientCast | **MIT** | Client-sided attachment raycast hitboxes with server validation so melee swings feel responsive even at 150ms+ ping. |
| **Melee Hitboxes (Classic)** | **RaycastHitbox** (`Swordphin`) | https://github.com/Swordphin/raycastHitboxRbxl | **MIT** | Classic attachment-point raycast hitbox library with clear Studio examples and debug rays. |
| **Camera Feel & Juice** | **RbxCameraShaker** (`Sleitnick`) | https://github.com/Sleitnick/RbxCameraShaker | **MIT** | Drop-in procedural camera shake presets (explosions, footsteps, earthquakes, hits) for instant game feel. |
| **General Luau Utilities** | **RbxUtil** (`Sleitnick`) | https://github.com/Sleitnick/RbxUtil | **MIT** | Essential modular utilities (`Shake`, `Trove` cleanup, `Signal`, `Comm`, `Timer`, `Input`, `Component`) used across top Roblox games. |
| **Vehicle Chassis** | **OpenChassis** (`OpenChassis`) & **A-Chassis** (`lisphm`) | https://github.com/OpenChassis/OpenChassis · https://github.com/lisphm/A-Chassis | **MIT** / **MPL-2.0** | Drop-in drivable car physics without writing wheel suspension constraints from scratch. |
| **Narrative & Dialogue (ink)** | **ink-luau** (`yuna0x0`) | https://github.com/yuna0x0/ink-luau | **MIT** | Community Luau port of inkle's ink (ink 1.2.1): compile `.ink` in Luau or load story JSON, multiplayer server-run dialogue UI (`InkRoblox`), Studio dialogue editor plugin, Wally/pesde packages, Lune CLI. Announced by `@yunaNULL` on X (2026-12-17). |
| **Observer Utilities** | **RbxObservers** (`Sleitnick`) | https://github.com/Sleitnick/RbxObservers | **MIT** | Observer helpers that run callbacks as players, characters, or tagged instances appear and disappear, with automatic cleanup. |
| **Runtime Type Checks / Remote Validation** | **t** (`osyrisrblx`) | https://github.com/osyrisrblx/t | **MIT** | Runtime type checker (`t.tuple`, `t.string`, `t.optional`, ...) designed to validate RemoteEvent/RemoteFunction arguments from exploiters before the server uses them. |
| **Ragdoll** | **RagdollService** (`Brawldude2`) | https://github.com/Brawldude2/RagdollService | **MIT** | Strict-Luau ragdoll module with rig configs for R15, R15 legacy, and R6. |
| **2D Physics (UI / minigames)** | **Nature2D** (`jaipack17`) | https://github.com/jaipack17/Nature2D | **MIT** | 2D physics engine for Roblox UI elements and simple mechanics (rigid bodies, constraints, quadtree collisions). Marked v0.7.1-beta. |
| **Player Data (alternative)** | **Lyra** (`paradoxum-games`) | https://github.com/paradoxum-games/lyra | **MIT** | Session locking, validation, migrations, auto-sharding, and transactions for trading. README says it is still in early development and transactions are not yet battle-tested at scale — prefer ProfileStore/Accord for production saves. |

Libraries marked *Unspecified*, or listed only as "Open-Source" without a stated permissive license, must pass the §5 license check before any code is copied into a commercial game.

---

## 5. Safe-Forking & Anti-Clone Adoption Protocol (5 Steps)

When a creator with **only an idea and zero dev experience** asks their Game-Building Grok Bot to build a Roblox game, starting from a verified kit cuts time-to-first-playable from weeks to hours—**if** the bot enforces strict safety and originality gates:

1. **Match Genre -> Permissive Kit by Default; Copyleft with Informed Choice**:
   - Pick **one** primary foundation: e.g., Roblox **Platformer** (`18636963376`) for obby/platformer, **`gue-hub/roblox-tycoon-kit`** (MIT) for tycoon, **`TemujinCalidius/SurvivorCore`** (MIT) for survival, **`ReRand/RENTED_old_rbx`** (Apache-2.0) for horror, Roblox **Laser Tag** (`17823019220`) for FPS, or **`OpenChassis`** (MIT) for racing.
   - Run a **License & Attribution Check**: confirm MIT / Apache-2.0 / MPL-2.0 / CC0-1.0 / Roblox Template. Offer AGPL/GPL kits for direct code embedding only through [Informed license choice](../../playbooks/informed-license-choice.md), and preserve required copyright/MIT notices in `THIRD_PARTY_LICENSES.md`.
2. **Audit & Strip Bloat Before Importing into Rojo (Backdoor Scan)**:
   - Scan every script in the kit for `require(numericAssetId)` (potential backdoor/virus in community `.rbxm`/`.rbxl` files), `getfenv`/`setfenv`, obfuscated strings, or hardcoded remote endpoints. **Never** run an uninspected Toolbox model.
   - Delete placeholder branding, unused maps, and demo ads. Keep only the core state machine, data schema, and verified modules.
3. **Wire into Versioned Rojo Structure**:
   - Map kit scripts cleanly into `src/ServerScriptService/`, `src/ReplicatedStorage/Modules/`, and `src/StarterPlayerScripts/` with `default.project.json` and `rokit.toml`.
   - Snapshot the untouched base build (`v0.1-kit-baseline.rbxl`) before making gameplay edits (Never-Overwrite rule).
4. **Harden Server Authority & Persistence**:
   - Verify all currency grants, purchases, and hit validation run server-side (never trust client damage/price arguments).
   - Wire player progression to `ProfileStore` (or `Accord`) and `ProcessReceipt` double-entry ledger rules if monetizing.
5. **Transform the Game So It Is Genuinely Original (Anti-Clone Gate)**:
   - Replace **all** default template art/props with a cohesive palette (e.g., CC0 KayKit/Quaternius/Kenney packs + Poly Haven PBR materials + custom skybox + lighting atmosphere).
   - Modify **at least 2 core mechanics** (e.g., add `luaupawed/roblox-movement-system` vaulting/slide + custom power-up loop + original UI theme via `Satchel` or `Fusion`) so the experience plays and feels unmistakably like the creator's own idea.
   - Run the **Playtest & Legibility Gate** (spawn check, 0 console errors, mobile/controller HUD check, 60-second fun-loop test) before publishing.

In Drop-In mode ([Protocol 12](../../GAMING_BOT_OPERATING_MANUAL.md)), never replace the user's existing game with a kit; adopt kit pieces only into real gaps, after the backup and SHA-256 hash. Map adopted scripts using the Rojo layout in [templates/rokit.toml](templates/rokit.toml) and [LUAU_ARCHITECTURE_AND_PATTERNS.md](LUAU_ARCHITECTURE_AND_PATTERNS.md), and restyle with the CC0 libraries in [ASSETS_3D_VFX_AUDIO_UI.md](ASSETS_3D_VFX_AUDIO_UI.md).

**Plain-English version for the creator:** *"We'll start from a free, safe starter game that matches your idea, check it for hidden junk, make it save progress safely, and then change the look and at least two ways it plays so it becomes truly yours."*

## Wave 37 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox layered clothing shows artifacts or fails to stretch when the clothing mesh leaves its cage volume](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_layered_clothing_outside_cage_volume` ([D09 shard](../../ontology/shards/D09.jsonl)). Move the clothing mesh so it lies entirely between the inner and outer cages, keep the outer cage close to the clothing, and make sure the outer cage encloses the inner cage. Self-check: In the modeling tool, check clothing vertices against the inner and outer cages, then equip the item over another layered item in Studio and capture several poses.
- **[Roblox dynamic head validation cannot project facial landmarks or detect their animation](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_dynamic_head_landmark_projection_fails` ([D09 shard](../../ontology/shards/D09.jsonl)). Place cage landmark vertices directly over the matching facial areas, keep the cage outside and close to the head, close holes or gaps under the landmarks, and project landmarks onto the head mesh rather than separate eyeball or mouthbag meshes, widening the projection area slightly if needed. Self-check: Run head validation for every required expression and check that every landmark projects onto the head mesh and moves during that expression.
- **[Roblox facial-animation head import fails on corrective poses or duplicate joint names](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_dynamic_head_corrective_import_errors` ([D09 shard](../../ontology/shards/D09.jsonl)). Give every joint a unique name, rename unknown controls to standard FACS poses, and fix correctives so each uses at most three controls, excludes Neutral, lists no control twice, and has each of its base poses defined. Delete a corrective that needs more than three control names. Self-check: Before export, scan the rig and facial metadata for duplicate joint names, unknown FACS names and invalid corrective definitions, and fail the export on any mismatch.
- **[Roblox character appearance does not match its description after direct asset changes](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_appearance_mixed_direct_asset_changes` ([D09 shard](../../ontology/shards/D09.jsonl)). Make each appearance change through one path: read the character's current description with Humanoid:GetAppliedDescription(), change that description, and apply it with Humanoid:ApplyDescriptionAsync(), without also changing the character's assets directly. Self-check: Apply two successive appearance changes to the same character and compare every resulting asset with the description requested after each change.

## Wave 38 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A Roblox layered accessory lets the body clip through it or float inside it](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_wraplayer_target_shaping_lets_body_clip_or_float` ([D09 shard](../../ontology/shards/D09.jsonl)). Keep WrapLayer.TargetShaping at 0 unless the looser fit is intended, and check the accessory on several body shapes. If a value above 0 is needed for style, test each supported body shape for clipping. Self-check: Find WrapLayer instances with TargetShaping above 0, then capture each accessory on the smallest and largest supported body shapes from several angles.
- **[A custom Roblox animation that replaces a default animation such as running does not loop or end correctly](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_default_animation_replacement_needs_end_keyframe` ([D09 shard](../../ontology/shards/D09.jsonl)). Before exporting an animation that will replace a default character animation, rename its final keyframe to End. The name is case-sensitive. In the Animation Editor, right-click the final keyframe marker, choose Rename Keyframe, type End and save. Self-check: Load the exported animation's keyframe sequence and check that its last keyframe is named exactly End.

## Wave 40 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[AdjustWeight or a second Stop on a Roblox AnimationTrack does nothing while it fades out](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_animationtrack_adjustweight_ignored_after_stop` ([D09 shard](../../ontology/shards/D09.jsonl)). The AnimationTrack:Stop reference says that after Stop(), later calls to Stop() and AdjustWeight() do not work as expected, and that to adjust a track that is fading out you must first call Play() to reset IsPlaying to true. If the animation should come back or change weight during the fade, call Play() first, then AdjustWeight(). Self-check: Play a track, call Stop with a fadeTime of 1, then call AdjustWeight with a higher weight during the fade and record WeightTarget and WeightCurrent over the next frames. Repeat with Play() called before AdjustWeight.
- **[Stopping a Roblox animation with fadeTime 0 leaves the rig frozen in the animation pose](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_stop_fadetime_zero_freezes_motor6d_joints` ([D09 shard](../../ontology/shards/D09.jsonl)). The Stop reference says it is not recommended to use a fadeTime of 0 to end the animation immediately for Motor6D joints whose Motor.MaxVelocity is zero, because this causes the joints to freeze in place. If the animation must end immediately, make sure the Motor.MaxVelocity of the rig's Motor6Ds is high enough for them to snap properly, or use a short non-zero fade. This warning is conditional on Motor6D joints with MaxVelocity 0; rigs using other joint types may behave differently, so test the rig in use. Self-check: On the target rig, play an animation, call Stop(0), and after a few frames compare joint transforms with the default pose. Log Motor.MaxVelocity for each Motor6D.
- **[Roblox AnimationTrack.KeyframeReached never fires for keyframes left with the default name](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_keyframereached_skips_default_named_keyframes` ([D09 shard](../../ontology/shards/D09.jsonl)). KeyframeReached fires only when playback reaches a Keyframe whose name is not the default name Keyframe. Rename the keyframes that should trigger code in the Animation Editor; keyframe names cannot be set by a script on an existing animation before playing it. For named event markers, AnimationTrack:GetMarkerReachedSignal(name) fires only for the specified KeyframeMarker. Self-check: Play the animation and count KeyframeReached events. Compare with the number of keyframes whose name is not Keyframe, read from the animation asset or editor.
- **[Roblox animation timing code reads Length 0 or GetTimeOfKeyframe errors right after loading a track](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_animation_length_zero_until_loaded` ([D09 shard](../../ontology/shards/D09.jsonl)). AnimationTrack.Length returns 0 until the animation has fully loaded. GetTimeOfKeyframe returns an error if the keyframe name is invalid or the underlying animation has not yet loaded; the reference says to make sure the names are correct and that the animation has loaded, and to check loading by verifying that Length is greater than zero. Wait until Length > 0 before reading timing, and handle unknown keyframe names. Self-check: Load a track and immediately read Length, then poll until Length > 0 and call GetTimeOfKeyframe for a known name. Assert no timing logic runs while Length is 0.
- **[A Roblox script waiting for an animation blend to finish never sees WeightCurrent equal WeightTarget](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_weightcurrent_compared_with_equality` ([D09 shard](../../ontology/shards/D09.jsonl)). The WeightCurrent reference says these values should not be checked for equality with the == operator because both are floats, and recommends checking that the distance between them is sufficiently small. Compare math.abs(WeightCurrent - WeightTarget) against a small tolerance. Self-check: Fade a track's weight and poll both values each frame for longer than the fadeTime. Assert the tolerance check becomes true, and record whether exact equality ever became true.
- **[Code chained to a Roblox animation runs while the character is still fading out of the pose](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_animation_stopped_vs_ended_timing` ([D09 shard](../../ontology/shards/D09.jsonl)). AnimationTrack.Stopped fires when the track finishes playing. AnimationTrack.Ended fires when the track is completely done moving anything, meaning the animation has finished playing and the fade out is finished, and the subject is in a neutral pose. Use Ended when the next step must wait until the fade out is complete, and Stopped when it only needs to know playback finished. DidLoop fires when a looped track completes a loop, on the next update; the reference says it may also fire at the exact end of a non-looped track but that this should not be relied upon. Self-check: Play a non-looped animation with a noticeable fade out, and log the time of Stopped and Ended and the pose at each. Assert the follow-up action starts only after the pose is neutral when that is required.
- **[Other players' or distant NPCs' Roblox animations look choppy](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_remote_character_animation_lod_throttling` ([D09 shard](../../ontology/shards/D09.jsonl)). Animator.PreferLodEnabled is true by default, and the engine may reduce animation evaluation frequency for remotely simulated characters based on distance, screen coverage and frame budget. Set PreferLodEnabled to false on an Animator that must always animate smoothly, such as an important NPC. Disabling LOD for many animators at once can hurt performance. This property controls only per-animator LOD throttling; Workspace.ClientAnimatorThrottling (using Enum.ClientAnimatorThrottlingMode) can independently disable or enable throttling for all animators. Animator.EvaluationThrottled reports whether evaluation was skipped on this frame. Self-check: Watch a remote character at several distances and log Animator.EvaluationThrottled each frame. Compare with PreferLodEnabled false on that Animator.
- **[A Roblox skinned mesh bends visually, but players still collide with its original shape](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_bone_animation_does_not_change_collision_shape` ([D09 shard](../../ontology/shards/D09.jsonl)). The rigging documentation says that when Bone objects are used in animation, they affect the appearance of the parts but do not change the physical shape in cases such as collision detection. If collision must follow the animated shape, move separate collision parts with the animation, or keep gameplay collision on simple parts that match the poses that matter. Also note that while Bone instances themselves are saved and replicated as part of the rig, their animated transform properties (Bone.Transform, TransformedCFrame, and TransformedWorldCFrame) are not replicated or serialized, so do not rely on reading animated Bone transforms on another machine. Self-check: Animate the skinned mesh through its extreme poses and cast rays or move a character against the visible surface. Record where collision differs from the visible mesh.
- **[A custom Roblox character does not play standard R15 animations correctly under Adaptive Animation](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_adaptive_animation_requires_fifteen_mapped_joints` ([D09 shard](../../ontology/shards/D09.jsonl)). The Adaptive Animation documentation says the system requires at least 15 of the character's joints to map to Roblox's standardized 15-joint skeleton. The automated import tries to assign them, but joints can be checked and reassigned by selecting the HumanoidRigDescription or DigitsRigDescription and using the joint assignment tool. Unassigned required joints show as gray indicators. Set up the standard T-pose baseline with the T-pose tooling, including Enforce T-pose, so animations retarget from the expected pose. Self-check: Select the HumanoidRigDescription and count assigned required joints in the visual picker. Play several R15 animations, including walk, jump and an emote, and look for limbs that do not move.

## Wave 41 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A Roblox IKControl does nothing because it is in the wrong place or missing a setting](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_ikcontrol_requires_parent_animator_and_targets` ([D09 shard](../../ontology/shards/D09.jsonl)). Parent the IKControl to the Humanoid or AnimationController with an Animator. Set IKControl.Type, IKControl.EndEffector, IKControl.Target and IKControl.ChainRoot, making ChainRoot an ancestor of EndEffector, and use IKControl.Weight to blend with the underlying animation. Self-check: Scan every IKControl in each character and assert its parent, the presence of an Animator, non-nil required properties and the ancestor relationship; then run the rig and measure the distance from EndEffector to a reachable target.
- **[Roblox layered clothing ignores its fitted skinning or does not deform with the body](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_layered_clothing_autoskin_disabled_or_overriding` ([D09 shard](../../ontology/shards/D09.jsonl)). Keep StarterPlayer.LoadCharacterLayeredClothing set to Enum.LoadCharacterLayeredClothing.Enabled (or Default) in Studio (it is NotScriptable at runtime). Set WrapLayer.AutoSkin to Enum.WrapLayerAutoSkin.EnabledPreserve when hand-authored skinning should remain, or to Enum.WrapLayerAutoSkin.EnabledOverride when the body should supply new skinning for every such garment. Self-check: Load a character wearing one pre-skinned garment and one unskinned garment, pose several joints, and record the clothing vertices or bounding boxes; compare the pre-skinned garment against its expected deformation.
- **[A Roblox accessory ends up on the head or in the wrong place](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_accessory_attachment_name_mismatch` ([D09 shard](../../ontology/shards/D09.jsonl)). Put an Attachment under the Accessory's Handle and give it exactly the same name as the target character Attachment, such as BodyBackAttachment for a backpack. Look for the resulting Weld under the Handle when writing code that inspects the connection. Self-check: For every rigid accessory, assert that Handle contains an Attachment whose name matches one of the character's attachments; equip each accessory in a test and measure the distance between the two attachments.

## Wave 42 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox AnimationTrack.TimePosition cannot be set while the track is stopped](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_animationtrack_timeposition_requires_playing` ([D09 shard](../../ontology/shards/D09.jsonl)). Call AnimationTrack:Play() first, then set TimePosition; pause or adjust speed afterwards if the pose should hold. Self-check: In a play test, set TimePosition on a stopped track and read it back, then repeat while playing.
- **[Roblox animation does not move a rig part whose name differs from the animation pose](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_rig_part_names_must_match_animation_poses` ([D09 shard](../../ontology/shards/D09.jsonl)). Rename rig parts to match the pose names in the animation, or re-author the animation with the rig's names. Self-check: Compare the set of Motor6D.Part1.Name values in the rig with the pose names in the KeyframeSequence and list unmatched names.
- **[Roblox code fails or finds no joints on upgraded AnimationConstraint rigs](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_animationconstraint_c0_readonly_and_joint_lookup` ([D09 shard](../../ontology/shards/D09.jsonl)). Do not write to the C0, C1, Part0 or Part1 aliases on AnimationConstraint. Find joints with FindFirstChildWhichIsA("AnimationConstraint") first, then fall back to Motor6D for older rigs. Self-check: Load both an older Motor6D rig and an upgraded AnimationConstraint rig, run the joint code, and check the Output for errors and for missing joints.
- **[Roblox animation registered locally plays in Studio but not in the published game](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_registered_animation_clip_id_studio_only` ([D09 shard](../../ontology/shards/D09.jsonl)). Upload the AnimationClip to Roblox and use the uploaded asset ID in Animation.AnimationId for published games; keep registered IDs for local testing only. Self-check: Scan Animation instances in the place for temporary registered IDs, and run a published or team test to confirm each animation loads.

## Wave 43 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox AnimationPlayer.Ended never fires while the animated image loops](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_animationplayer_ended_not_fired_while_looping` ([D09 shard](../../ontology/shards/D09.jsonl)). Set AnimationPlayer.Loop to false when code must react to the end of playback, or use AnimationPlayer.Stopped, which fires when playback is stopped, for looped animations that are stopped by code. Self-check: Play an animated image with the default Loop and listen for Ended for longer than the clip length; then set Loop to false and repeat.
- **[Calling Roblox Animator:StepAnimations from a game script fails](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_animator_stepanimations_plugin_security_only` ([D09 shard](../../ontology/shards/D09.jsonl)). Use StepAnimations only in plugin or command bar tooling. In a running game, control playback with AnimationTrack methods such as Play, AdjustSpeed and TimePosition instead of stepping the Animator manually. Self-check: Call StepAnimations from a Script during a play test and from a plugin, and record which calls succeed.
- **[Roblox HumanoidDescription.ProportionScale has no effect when BodyTypeScale is 0](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_proportionscale_ignored_when_bodytypescale_zero` ([D09 shard](../../ontology/shards/D09.jsonl)). Set BodyTypeScale above 0 when ProportionScale should apply, then apply the description with Humanoid:ApplyDescriptionAsync. If the classic body type must stay, use HeightScale, WidthScale or DepthScale for size changes instead. Self-check: Apply descriptions with BodyTypeScale 0 and with BodyTypeScale above 0 while changing ProportionScale, and compare the resulting rig width.
- **[A Roblox animation graph connection never plays because its pin is missing from the node's input list](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_animation_graph_connection_pin_missing_from_list` ([D09 shard](../../ontology/shards/D09.jsonl)). Make sure each connection ObjectValue is named after an input pin and that the pin is in the node's ordered input list. For node types with a variable number of inputs, such as Blend1DNode, Blend2DNode, SelectNode and SequenceNode, call AnimationNodeDefinition:AddInputPin or SetOrderedInputPinNames for each connection. Self-check: In a play test, for each AnimationNodeDefinition, compare the names of its connection ObjectValues with its ordered input pin list and flag connections whose pin is not listed.
- **[A Roblox AnimationConstraint at the root of a multi-body chain oscillates even at critical damping](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_animationconstraint_root_low_frequency_oscillation` ([D09 shard](../../ontology/shards/D09.jsonl)). Increase both AnimationConstraint.AngularStrength and AngularDamping beyond their defaults for root joints of multi-body chains, and confirm IsKinematic is false if damping is expected to apply. Self-check: Drive the root joint of the chain to a target orientation and record the angle over time; repeat after raising AngularStrength and AngularDamping.
- **[Roblox Animator:ApplyJointVelocities does nothing while the rig's joints are still connected](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_roblox_applyjointvelocities_skipped_while_joints_connected` ([D09 shard](../../ontology/shards/D09.jsonl)). Disable or remove the rigid joints from the assembly before calling Animator:ApplyJointVelocities with the Motor6D list, so the parts are no longer in the same assembly. Self-check: Call ApplyJointVelocities while joints are connected and after removing them, and compare the resulting part velocities with the animated motion.
