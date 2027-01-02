# Godot 4 Engine Pack — Playbook (Godot 4.8-stable, MIT)

> **Why Godot 4 for Beginners + Grok Bots:** 100% open-source (**MIT**, $0 royalties forever), ~100 MB single binary, plain-text `.gd`/`.tscn`/`.tres` files that Git and AI agents edit cleanly, native Linux `--headless` CLI for tests and exports, and built-in **Jolt 3D physics** (default since Godot 4.6).

> **STABILITY-BEFORE-POLISH GATE:** Start no finesse or visual polish work until every glitch self-check passes (no script errors in the logs, no multiplayer desync, no save loss or corruption, input that works on every target device, and a frame-time and memory budget that is met). Only after that gate passes, apply the visual target: Roblox-compatible quality comparable to classic top-down action-adventure games, made with original art only and no third-party IP. Rerun the self-checks after each polish pass. Full rule: [Stability-Before-Polish Gate](../../GAMING_BOT_OPERATING_MANUAL.md#stability-before-polish-gate).

> **INDEPENDENT REVIEW (Protocol 27):** Keep the builder's self-checks. When a separate agent reviews or verifies the build, follow [Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md): blind it to the builder's reasoning and self-assessment, use a different verification route where possible, and base any fix on both views. Always apply before publishing, for compliance and for monetization; sample routine changes. For Godot, compare a headless deterministic run with a rendered playtest, because the dummy renderer does not show visual errors.

---

## 1. Verified 2026 Defaults & Critical Gotchas

- **Latest Stable Release:** **Godot `4.8-stable`** ([`godotengine/godot`](https://github.com/godotengine/godot), **MIT**, tag [`4.8-stable`](https://github.com/godotengine/godot/releases/tag/4.8-stable)).
- **Default Language — Typed GDScript:** Always default beginner projects to **typed GDScript** (`var speed: float = 200.0`, `func _physics_process(delta: float) -> void:`). Zero extra SDKs, instant headless runs, and full Web/HTML5 export support. *(Only use C# if the owner explicitly requests C# and does not need Web export; C# on Godot 4.8 requires **.NET 10**.)*
- **Built-In Jolt 3D Physics (4.6+ Default):** Jolt is built directly into Godot core and enabled by default since 4.6. **Gotcha:** Do **not** install the legacy external `addons/godot-jolt` GDExtension on Godot 4.6+ — it conflicts with the built-in module.
- **Single-Threaded Web Export (Default for itch.io / Web):** Keep `Thread Support = Off` in your Web export preset and pick the **Compatibility (`gl_compatibility`)** renderer early if Web is a target. Single-threaded HTML5 exports work on itch.io, GitHub Pages, and Cloudflare Pages without `SharedArrayBuffer` / COOP+COEP HTTP header setup.
- **GodotSteam Moved to Codeberg:** For Steamworks integration, use [`codeberg.org/godotsteam/godotsteam`](https://codeberg.org/godotsteam/godotsteam) (the legacy GitHub mirror `GodotSteam/GodotSteam` is archived).

---

## 2. Headless CLI, Deterministic Testing & the Dummy-Renderer Warning

```bash
# 1. Validate GDScript syntax & import assets headlessly
godot --headless --path . --import --quit

# 2. Run a deterministic headless simulation with a custom seed
godot --headless --path . -- --seed=1234
# (In GDScript: use a dedicated RandomNumberGenerator + OS.get_cmdline_user_args())

# 3. Export release builds (preset names must match export_presets.cfg)
mkdir -p build/web build/linux build/windows
godot --headless --path . --export-release "Web" build/web/index.html
godot --headless --path . --export-release "Linux" build/linux/game.x86_64
godot --headless --path . --export-release "Windows Desktop" build/windows/game.exe
```

> **CRITICAL PLAYTEST & LEGIBILITY WARNING:** `godot --headless` runs the **dummy renderer** (zero GPU buffers, zero shader compilation). A build can pass `--headless` tests green and still render black or crash on a real GPU! Always pair headless logic tests with a real GPU/editor or browser screenshot check before calling a build player-ready.

---

## 3. Open-Source Godot MCP Servers & AI Workflows

Pair direct plain-text `.gd`/`.tscn` editing + `--headless` CLI with a live Godot MCP server for scene inspection and screenshots:

| Repository | License | Best For |
| --- | --- | --- |
| [`hi-godot/godot-ai`](https://github.com/hi-godot/godot-ai) | **MIT** | **Top actively maintained MIT option** (about 4.4k stars; release **v4.6.6**, Dec 26, 2026). Requires **Godot 4.7 or later** in the 4.x series. Fresher than [`Coding-Solo/godot-mcp`](https://github.com/Coding-Solo/godot-mcp), last pushed April 2026. Connects an MCP client to the running editor to build scenes, edit scripts, connect signals, and run tests. |
| [`Coding-Solo/godot-mcp`](https://github.com/Coding-Solo/godot-mcp) | **MIT** | Most popular Godot MCP server: launches editor, runs projects, captures debug output, edits scenes/nodes. Last pushed April 2026. |
| [`hybridindie/godot-mcp`](https://github.com/hybridindie/godot-mcp) | **MIT** | Validated on **Godot 4.4–4.8**; 208 tools across 29 toggleable toolsets (keeps context lean). |
| [`tomyud1/godot-mcp`](https://github.com/tomyud1/godot-mcp) | **MIT** | Active MCP server + Godot editor plugin pair. |
| [`ee0pdt/Godot-MCP`](https://github.com/ee0pdt/Godot-MCP) | **MIT** | Scene and script creation/manipulation bridge. |
| [`bradypp/godot-mcp`](https://github.com/bradypp/godot-mcp) | **MIT** | Lightweight Godot project MCP server. |
| [`arjun988/blender-skills`](https://github.com/arjun988/blender-skills) | **MIT** | 94 specialist Blender agent skills via Blender MCP ([`ahujasid/mcp-for-blender`](https://github.com/ahujasid/mcp-for-blender), formerly `ahujasid/blender-mcp`) including rigging, UVs, and Godot `.glb` export. |

**Optional, with caveats — prompt-to-game skills:** [`htdt/godogen`](https://github.com/htdt/godogen) (**MIT**) can turn a prompt into a Godot game, but its asset-generation skills need **paid API keys** (OpenAI, xAI, Gemini, or Tripo) or an **NVIDIA GPU** plus [`htdt/godogen_assets`](https://github.com/htdt/godogen_assets), which has **no license file**. Do not treat `godogen_assets` output as commercial-safe, and do not make this the beginner default.

*(Also verify **Render Lens 2.0** at https://godotengine.org/asset-library/asset/5527 [MIT] for live GPU-pass profiling by AI agents.)*

---

## 4. Automated Testing & CI/CD (GUT, GdUnit4, Chickensoft, Butler)

| Tool | Repository | License | Role |
| --- | --- | --- | --- |
| **GUT (Godot Unit Test)** | [`bitwes/Gut`](https://github.com/bitwes/Gut) | **MIT** | Battle-tested GDScript unit tests (`godot --headless -s addons/gut/gut_cmdln.gd`). |
| **GdUnit4** | [`godot-gdunit-labs/gdUnit4`](https://github.com/godot-gdunit-labs/gdUnit4) | **MIT** | Unit, scene, and input testing for **GDScript & C#** (moved from `MikeSchulze/gdUnit4`). |
| **Setup Godot Action** | [`chickensoft-games/setup-godot`](https://github.com/chickensoft-games/setup-godot) | **MIT** | Installs headless Godot + export templates in GitHub Actions. |
| **Godot CI** | [`abarichello/godot-ci`](https://github.com/abarichello/godot-ci) | **MIT** | Docker images & CI templates for headless Godot exports. |
| **Godot Export Action** | [`firebelley/godot-export`](https://github.com/firebelley/godot-export) | **MIT** | Automates Godot export presets into release artifacts. |
| **butler (itch.io CLI)** | [`itchio/butler`](https://github.com/itchio/butler) | **MIT** | Delta-compressed uploads to itch.io. |

**Copy-Ready Starter Templates in This Pack:**
- Minimal Godot 4.8 project config (with single-threaded Web compatibility note): [templates/project.godot](templates/project.godot)
- GitHub Actions headless Web export → itch.io via `butler`: [templates/export_itch.yml](templates/export_itch.yml)

---

## 5. Top Verified MIT Addons & Plugins

| Addon | Repository | License | What It Solves |
| --- | --- | --- | --- |
| **Maaack's Game Template** | [`Maaack/Godot-Game-Template`](https://github.com/Maaack/Godot-Game-Template) | **MIT** | Drop-in main menu, audio/keybind options, pause menu, credits, and async scene loader. |
| **Dialogue Manager** | [`nathanhoad/godot_dialogue_manager`](https://github.com/nathanhoad/godot_dialogue_manager) | **MIT** | Lightweight plain-text branching dialogue (super AI-agent friendly). |
| **Dialogic 2** | [`dialogic-godot/dialogic`](https://github.com/dialogic-godot/dialogic) | **MIT** | Visual dialogue timelines, portraits, visual novels, and RPG conversations. |
| **Yarn Spinner (Pure GDScript)** | [`YarnSpinnerTool/YarnSpinner-Godot-GDScript`](https://github.com/YarnSpinnerTool/YarnSpinner-Godot-GDScript) | **MIT** | Official Yarn dialogue on Godot 4.6+ with zero `.NET` dependency. |
| **Phantom Camera** | [`ramokz/phantom-camera`](https://github.com/ramokz/phantom-camera) | **MIT** | Cinemachine-style 2D/3D camera follow, blending, framing, and screen shake. |
| **Beehave** | [`bitbrain/beehave`](https://github.com/bitbrain/beehave) | **MIT** | Pure-GDScript behavior trees for enemy/NPC AI. |
| **LimboAI** | [`limbonaut/limboai`](https://github.com/limbonaut/limboai) | **MIT** | High-performance C++ GDExtension behavior trees + state machines + visual debugger. |
| **Terrain3D** | [`TokisanGames/Terrain3D`](https://github.com/TokisanGames/Terrain3D) | **MIT** | Editable clipmap 3D terrain for open worlds. |
| **Sky3D** | [`TokisanGames/Sky3D`](https://github.com/TokisanGames/Sky3D) | **MIT** | Atmospheric day/night sky cycle for Godot 4; pairs cleanly with Terrain3D. |
| **Simple FPS Weapon System** | [`Jeh3no/Godot-simple-FPS-weapon-system`](https://github.com/Jeh3no/Godot-simple-FPS-weapon-system) | **MIT** | Resource-based FPS weapons (Godot 4.4–4.7) with separate shoot/reload/ammo/animation scripts + weapon manager. *(Code only — showcase sprites/SFX are not included; supply CC0 assets.)* |
| **Maneki VFX** | [`francosae/maneki-vfx`](https://github.com/francosae/maneki-vfx) | **MIT** | Agent-authored Godot 4 VFX written as JSON compiled to GLSL (63 example effects, ships as an agent skill; requires Godot 4.7+ with display/GPU). |
| **LDtk / Tiled Importers** | [`heygleeson/godot-ldtk-importer`](https://github.com/heygleeson/godot-ldtk-importer) / [`Kiamo2/YATI`](https://github.com/Kiamo2/YATI) | **MIT** | Clean 2D level import from LDtk and Tiled. |
| **GodotSteam** | [`codeberg.org/godotsteam/godotsteam`](https://codeberg.org/godotsteam/godotsteam) | **MIT** | Steamworks achievements, cloud saves, lobbies, and P2P relays. |
| **Godot Road Generator** | [`TheDuckCow/godot-road-generator`](https://github.com/TheDuckCow/godot-road-generator) | **MIT** | Editable 3D highways and streets with lane transitions, intersections, and lane-following traffic (Godot 4.4+; not feature complete). |
| **ProtonScatter** | [`HungryProton/scatter`](https://github.com/HungryProton/scatter) (`main` branch) | **MIT** | Procedural, non-destructive placement of props, grass, and trees with shapes, negative shapes, and surface projection (Godot 4). Follow Reasoned Set Dressing; do not scatter evenly. |

---

## 6. Forkable MIT / CC0 Genre Starter Kits

| Genre | Repository | License | Highlights |
| --- | --- | --- | --- |
| **Official Multi-Genre Demos** | [`godotengine/godot-demo-projects`](https://github.com/godotengine/godot-demo-projects) | **MIT** | Canonical 2D/3D platformer, RPG, multiplayer, networking, and audio demos. |
| **2D Platformer** | [`AdilDevStuff/2D-Platformer-Starter-Kit`](https://github.com/AdilDevStuff/2D-Platformer-Starter-Kit) | **MIT** | Coyote time, jump buffering, and collectibles. |
| **3D Platformer** | [`KenneyNL/Starter-Kit-3D-Platformer`](https://github.com/KenneyNL/Starter-Kit-3D-Platformer) | **MIT** (assets **CC0**) | Beginner-friendly 3D platformer with Kenney CC0 low-poly models and camera rig. |
| **FPS (Beginner)** | [`KenneyNL/Starter-Kit-FPS`](https://github.com/KenneyNL/Starter-Kit-FPS) | **MIT** (assets **CC0**) | Clean Godot 4 FPS with CC0 weapons, crosshair, enemies, and shooting. |
| **FPS (Full / 2026)** | [`Whimfoome/godot-FirstPersonStarter`](https://github.com/Whimfoome/godot-FirstPersonStarter) & [`bukkbeek/GodotFPS-Template`](https://github.com/bukkbeek/GodotFPS-Template) | **MIT** | Sprint, crouch, headbob, mouse-look FPS controllers. |
| **Action / Tactical RPG** | [`WithinAmnesia/ARPG`](https://github.com/WithinAmnesia/ARPG) & [`DAILY19/godot-tactical-rpg`](https://github.com/DAILY19/godot-tactical-rpg) | **MIT** | Top-down ARPG and grid turn-based tactical RPG starters. |
| **Horde / Survivors** | [`DarkRewar/SurvivorsStarterKit`](https://github.com/DarkRewar/SurvivorsStarterKit) & [`Mocas-12/no-survivor-game`](https://github.com/Mocas-12/no-survivor-game) | **MIT** | Auto-attack waves, XP gems, and level-up upgrades. |
| **Traditional Roguelike** | [`statico/godot-roguelike-example`](https://github.com/statico/godot-roguelike-example) | **MIT** | BSP dungeon gen, FOV/vision, inventory, and behavior-tree enemies. |
| **Cozy / Farming Sim** | [`elliotfontaine/untitled-farming-sim`](https://github.com/elliotfontaine/untitled-farming-sim) & [`robintrepte/hollowmere.tretu.de`](https://github.com/robintrepte/hollowmere.tretu.de) | **MIT** | Top-down farming mechanics (and creature collection + co-op). |
| **City Builder / Racing** | [`KenneyNL/Starter-Kit-City-Builder`](https://github.com/KenneyNL/Starter-Kit-City-Builder) & [`KenneyNL/Starter-Kit-Racing`](https://github.com/KenneyNL/Starter-Kit-Racing) | **MIT** (assets **CC0**) | Grid placement city builder and arcade vehicle physics. |

---

## 7. Export Targets Summary

- **Web (HTML5):** Single-threaded export (`Thread Support = Off`) + `gl_compatibility` renderer → works everywhere without COOP/COEP headers. Only check *"SharedArrayBuffer support"* on itch.io if you explicitly enable multi-threading.
- **Windows & Linux:** Export cleanly from Linux CI (`game.exe`, `game.x86_64`).
- **macOS & iOS:** Commercial signing/notarization requires a macOS runner + Apple Developer account.
- **Android:** Exports `.apk`/`.aab` from Linux via Android SDK + OpenJDK.
- **Shared Publishing & Accessibility Checklist:** See [../CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../CROSS_ENGINE_ASSETS_AND_PUBLISHING.md).

---

## 7. Role-Decomposed Studio Stack & Integration Gate

When assembling a multi-repo Godot game (e.g., an FPS or action adventure), pick **one vetted MIT/CC0 piece per role** rather than mixing overlapping frameworks:
1. **Engine control:** `tugcantopaloglu/godot-mcp`
2. **Assets:** CC0 libraries (Kenney / KayKit / Quaternius) + Blender
3. **Gameplay systems:** e.g., `Jeh3no/Godot-simple-FPS-weapon-system`
4. **Enemy brains:** `limbonaut/limboai` or `bitbrain/beehave`
5. **World & sky:** `TokisanGames/Terrain3D` + `TokisanGames/Sky3D`
6. **VFX & SFX:** `francosae/maneki-vfx` + `chr15m/jsfxr` / Soundza SoundKit
7. **Tester (the MVP):** `bitwes/Gut` or `GdUnit4`

**Integration Gate (before calling a multi-repo build "done"):** repos lower the floor, but quality is won in integration — verify **(a) frame budget** on target devices (especially alpha-blended rain, particles, and ground telegraphs), **(b) game feel** (recoil, hit-stop, braking), and **(c) one unified lighting mood** across assets from different sources.

**Nearby solutions (Protocol 25):** if a technical fix is missing or fails, follow [Nearby-Solution Reasoning](../../playbooks/nearby-solution-reasoning.md): look for transferable mechanisms in nearby nodes, including other engines, test the adaptation, and record its `insight_trace`.

**Platform rules (Protocol 26):** at project start and before publishing or updating, read the live rules of each target platform ([platform rules précis](../../textbook/platform-rules/README.md) is a guide only; live rules win) and have an independent compliance-checker agent complete the [compliance report](../../textbook/platform-rules/COMPLIANCE_REPORT_TEMPLATE.md). That checker is blinded and uses an alternate route ([Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md)).

## Wave 37 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Godot viewport keeps the XR render region after XR is disabled](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_godot_xr_viewport_region_remains_after_exit` ([D08 shard](../../ontology/shards/D08.jsonl)). Upgrade to a Godot version containing the fix that clears the viewport's render region whenever use_xr is set to false. Self-check: Enable XR on a viewport, disable it, and assert that the viewport's render region returns to its normal non-XR value.

## Wave 46 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Godot code reads the base project setting instead of its platform feature-tag override](../../textbook/domains/D01-creator-intent-and-onboarding.md):** `ch_godot_project_setting_feature_override_ignored_by_get_setting` ([D01 shard](../../ontology/shards/D01.jsonl)). Read settings that have feature-tag overrides with ProjectSettings.get_setting_with_override(name). Use get_setting_with_override_and_custom_features(name, features) when the override should follow a custom feature list instead of the current OS. Self-check: Add a feature-tag override for the desktop platform under test, print both ProjectSettings.get_setting() and ProjectSettings.get_setting_with_override() for that setting in an exported build, and compare them.
- **[A Godot resource pack loaded from the menu does not change scenes that were already preloaded](../../textbook/domains/D01-creator-intent-and-onboarding.md):** `ch_godot_resource_pack_loaded_after_preload_has_no_effect` ([D01 shard](../../ontology/shards/D01.jsonl)). Load the pack in an autoload script's _init(), not in _enter_tree() or _ready(), so it is mounted before other scenes preload their resources. Self-check: Build a base project whose menu preloads a scene, export a pack that replaces a resource in that scene, load the pack from the menu _ready(), then from an autoload _init(), and compare the scene.
- **[Godot GROUP_CALL_UNIQUE does not collapse repeated group calls, or drops calls with different arguments](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_godot_group_call_unique_needs_deferred_and_ignores_arguments` ([D02 shard](../../ontology/shards/D02.jsonl)). Combine GROUP_CALL_UNIQUE with GROUP_CALL_DEFERRED. Do not use UNIQUE when later calls in the same frame pass different arguments that must all be applied. Self-check: Call a group method three times in one frame with GROUP_CALL_UNIQUE alone, then with UNIQUE plus DEFERRED, then with different arguments, and count how many times each node runs it.
- **[Godot find_child() or find_children() misses nodes that were created by code](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_godot_find_children_owned_default_skips_runtime_nodes` ([D02 shard](../../ontology/shards/D02.jsonl)). Pass owned as false when searching for nodes created at runtime, or set owner on those nodes when they must be found by the default search. Self-check: Add several nodes with add_child() without setting owner, call find_children() with the default arguments and with owned set to false, and compare the counts.
- **[A short Godot Timer ends inconsistently when the frame rate is unstable](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_godot_timer_short_wait_depends_on_frame_rate` ([D02 shard](../../ontology/shards/D02.jsonl)). For very short timers, track elapsed time in code instead of using a Timer node. Keep Timer nodes for longer waits, and account for Engine.time_scale. Self-check: Run a 0.02 second Timer repeatedly while the frame rate varies, record the actual elapsed time at timeout, and compare with a manual elapsed-time check.
- **[Godot HeightMapShape3D ignores map_data whose size does not match width times depth](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_godot_heightmapshape3d_map_data_size_mismatch_ignored` ([D07 shard](../../ontology/shards/D07.jsonl)). Set map_width and map_depth first, build an array of exactly map_width * map_depth heights, and assign it to map_data. To edit heights, copy map_data, change the copy, and assign it back. Self-check: Assign a map_data array with the wrong length and read map_data back; then assign an array of the correct length and read it back.
- **[A Godot MeshLibrary exported from a scene ignores materials set on the mesh node](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_godot_gridmap_meshlibrary_ignores_materials_set_on_node` ([D07 shard](../../ontology/shards/D07.jsonl)). Assign the material inside the Mesh resource or via MeshInstance3D surface_material_override instead of GeometryInstance3D.material_override or material_overlay, then regenerate the MeshLibrary. Self-check: Create a MeshLibrary from a scene whose MeshInstance3D uses GeometryInstance3D.material_override (with no mesh surface material), then move that material into the Mesh or surface_material_override, re-export, and inspect the GridMap tile.
- **[A Godot XR setup parented under CharacterBody3D checks collisions at the tracking-space center, not at the player](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_godot_xr_room_scale_characterbody_parent_checks_wrong_location` ([D07 shard](../../ontology/shards/D07.jsonl)). Use an origin-centric or character-centric room-scale setup as described in the Godot XR room-scale guide, so movement and turning follow the tracked head position rather than the tracking-space center. Self-check: In a headset, walk away from the center of the play space, move with the controller toward an edge, and turn with the controller; record whether collisions and rotation follow the head.
- **[Godot MultiMesh ignores use_colors or use_custom_data set after instance_count](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_godot_multimesh_use_colors_ignored_after_instance_count` ([D07 shard](../../ontology/shards/D07.jsonl)). Enable use_colors or use_custom_data before setting instance_count, or temporarily reset instance_count to 0, enable the flag, and set the count again. Self-check: Set instance_count first and then enable use_colors, read is_using_colors(), then reset instance_count to 0, enable use_colors, restore the count, and read it again.
- **[Godot OpenXR foveated rendering does nothing because VRS is not set to XR or post effects disable it](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_godot_openxr_foveation_needs_vrs_xr_and_no_glow` ([D08 shard](../../ontology/shards/D08.jsonl)). On Mobile or Forward+, set the XR viewport's vrs_mode to Viewport.VRS_XR. Turn off glow, bloom and depth of field if foveation must stay active, and set foveation_level only after the OpenXR interface is initialized. Self-check: Run the VR scene on a foveation-capable headset with the foveation level set high, once with vrs_mode left default, once with VRS_XR, and once with glow enabled, and compare GPU frame time.
- **[Godot ignores imported vertex colors unless the material uses them as albedo](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_godot_imported_vertex_colors_ignored_without_flag` ([D08 shard](../../ontology/shards/D08.jsonl)). Enable vertex_color_use_as_albedo on the material that should show the mesh vertex colors. Self-check: Import a mesh with distinct vertex colors, render it with the default material flag, then enable vertex_color_use_as_albedo and compare.
- **[Godot directional shadows are missing on large objects with unsubdivided meshes](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_godot_directional_shadow_missing_on_large_unsubdivided_mesh` ([D08 shard](../../ontology/shards/D08.jsonl)). If shadows are missing on large unsubdivided meshes and the problem is not shadow bias, adjust Pancake Size. If a high value causes artifacts near the frustum edge, reduce it. Self-check: Place a large unsubdivided mesh under a directional light, record missing shadows, then change Pancake Size and compare the shadow and any edge artifacts.
- **[A Godot Decal is invisible when it has neither an albedo nor an emission texture](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_godot_decal_invisible_without_albedo_or_emission_texture` ([D08 shard](../../ontology/shards/D08.jsonl)). Assign an albedo texture even for normal-only or ORM-only decals, and use its alpha as the mask. Set albedo_mix to 0.0 when the decal should not blend albedo. Self-check: Create a decal with only a normal texture, then add an albedo texture with alpha and set albedo_mix to 0, and compare visibility.
- **[A Godot alternative tile does not inherit properties from its base tile](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_godot_alternative_tile_does_not_inherit_base_properties` ([D08 shard](../../ontology/shards/D08.jsonl)). After creating an alternative tile, copy the needed collision, navigation, occlusion and custom data properties onto it. Self-check: Create an alternative tile from a base tile that has collision, and compare the alternative tile's collision and custom data with the base tile.
- **[Godot OpenXR composition layer UI is visible in the headset but missing from the desktop spectator view](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_godot_openxr_composition_layer_ui_missing_from_spectator_view` ([D11 shard](../../ontology/shards/D11.jsonl)). If the desktop spectator view must show the UI, draw that UI in the normal scene instead of a composition layer, or accept that the composition-layer UI is headset-only. Do not rely on SubViewport update mode When Visible for a composition layer; Godot adjusts it when the viewport is assigned to the layer. Self-check: Show a composition-layer menu in the headset and capture the desktop spectator view at the same time.
- **[Godot keyboard or controller menu navigation does nothing because no control starts focused](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_godot_keyboard_navigation_needs_initial_focus` ([D11 shard](../../ontology/shards/D11.jsonl)). Call grab_focus() on the first control from _ready(), using call_deferred() so the control is ready, for example $StartButton.grab_focus.call_deferred(). Self-check: Open the menu without setting focus and press a navigation key, then set initial focus in _ready() and repeat.
- **[Manually moving a control inside a Godot Container is ignored or undone on resize](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_godot_container_child_manual_position_ignored` ([D11 shard](../../ontology/shards/D11.jsonl)). Do not set position on a Container child. Use container layout, size flags, margins, or move the control out of the Container if it must be positioned manually. Self-check: Set position on a child of a VBoxContainer, then resize the window, and read the child's position.
- **[Setting Godot LineEdit.text from code does not emit text_changed](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_godot_lineedit_text_assignment_does_not_emit_text_changed` ([D11 shard](../../ontology/shards/D11.jsonl)). After assigning LineEdit.text from code, call the handler that text_changed would have called, or emit text_changed explicitly if listeners must run. Self-check: Connect text_changed, assign text from code, and record whether the signal fires; then type into the field and compare.
- **[Godot ScrollContainer.ensure_control_visible() does not scroll to a control added in the same frame](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_godot_scrollcontainer_ensure_control_visible_same_frame` ([D11 shard](../../ontology/shards/D11.jsonl)). Add the child, await the next process frame, then call ensure_control_visible() on it. Self-check: Add a control to a ScrollContainer and call ensure_control_visible() in the same frame, then again after awaiting process_frame, and compare the scroll position.
- **[Godot RichTextLabel.append_text() cross-call BBCode closing is version-dependent and resets local style flags](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_godot_richtextlabel_append_text_cannot_close_previous_tag` ([D11 shard](../../ontology/shards/D11.jsonl)). Keep each tagged span inside one append_text() call so behavior stays consistent across Godot 4.x versions and with [b]/[i] and list tags, or append to RichTextLabel.text (which re-parses the full BBCode) when a later piece must close an earlier tag. Self-check: On the target Godot version, call append_text() with opening [color] and [b][i] tags, then call append_text() with the matching closing tags, and compare with keeping each tagged span in one append_text() call or appending via RichTextLabel.text.
- **[Godot joypad device IDs can change order after a restart](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_godot_joypad_device_order_not_stable_across_restarts` ([D11 shard](../../ontology/shards/D11.jsonl)). Do not treat a joypad device index as a permanent player slot. Identify controllers by a stable choice such as the player pressing a button to join, and map that device to the player. Self-check: Connect two controllers, note their device IDs, restart the project, and compare the IDs.
