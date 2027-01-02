# Unreal Engine 5 Engine Pack — Playbook (UE 5.8 / 5.9 Reality Check)

> **MANDATORY BEGINNER HARDWARE GATE (CHECK BEFORE INSTALLING!):**
> Only pick Unreal Engine 5 if the owner's PC has a **dedicated DirectX 12 / Vulkan GPU (8+ GB VRAM)**, **16–32 GB RAM** (32 GB recommended), and **100–150+ GB free SSD space**. If the user is on an integrated-graphics laptop or Chromebook, kindly route them to [Godot 4.8](../godot/PLAYBOOK.md), [WebGL](../webgl/PLAYBOOK.md), [Pygame-CE](../pygame/PLAYBOOK.md), or [Roblox](../roblox/TOOLCHAIN_AND_MCP.md) instead!

> **STABILITY-BEFORE-POLISH GATE:** Start no finesse or visual polish work until every glitch self-check passes (no script errors in the logs, no multiplayer desync, no save loss or corruption, input that works on every target device, and a frame-time and memory budget that is met). Only after that gate passes, apply the visual target: Roblox-compatible quality comparable to classic top-down action-adventure games, made with original art only and no third-party IP. Rerun the self-checks after each polish pass. Full rule: [Stability-Before-Polish Gate](../../GAMING_BOT_OPERATING_MANUAL.md#stability-before-polish-gate).

> **INDEPENDENT REVIEW (Protocol 27):** Keep the builder's self-checks. When a separate agent reviews or verifies the build, follow [Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md): blind it to the builder's reasoning and self-assessment, use a different verification route where possible, and base any fix on both views. Always apply before publishing, for compliance and for monetization; sample routine changes. For Unreal, compare automation results without rendering and a real rendered viewport.

---

## 1. Licensing, UE 5.9 EULA & Fab Ecosystem (Verified Dec 2026)

- **Game Royalty:** Free to build; **5% royalty on gross revenue exceeding $1,000,000 USD** per title ([unrealengine.com/license](https://www.unrealengine.com/en-US/license)).
- **UE 5.9 Milestone Update (Dec 2026):** Introduced **Web / Browser target builds**, native **Unreal MCP**, **Unreal Canvas**, expanded Python scripting, a new EULA permitting **public distribution of Unreal Engine source code** (including modified builds), and raised the non-game seat-license threshold to **$10 million**.
- **Fab + Fab via Unreal MCP:** Epic unified Marketplace and Quixel Megascans into **[Fab](https://www.fab.com)** (Standard Personal <$100k, Standard Pro >$100k, and CC0/CC-BY assets). As of December 2026, AI agents can **search Fab, inspect licenses/prices, and install assets directly into an open UE 5.8+/UEFN project via Unreal MCP**.
- **UE 5.9 → UE 6 Note:** UE 5.9 is the final major 5.x release before UE 6 shifts toward Scene Graph + Verse. Blueprints + Python remain the fastest visual path to ship a 3D game today; UEFN + Verse is ideal for Fortnite creators.

---

## 2. Official Built-In Unreal MCP & Open-Source Community MCPs

- **Option A (Recommended on UE 5.8 / 5.9 & UEFN):** Enable Epic's **built-in Unreal MCP** — auto-launches with the Editor, stays connected across restarts, and gives Grok Bot viewport screenshots, level building, performance profiling, Python execution, and native Fab catalog installs.
- **Option B (Open-Source Community MCPs — MIT):**

| Repository | License | Notes |
| --- | --- | --- |
| [`ChiR24/Unreal_mcp`](https://github.com/ChiR24/Unreal_mcp) | **MIT** | *EngineWire* — actively maintained MIT MCP server + Unreal Editor plugin supporting UE 5.0+. |
| [`runreal/unreal-mcp`](https://github.com/runreal/unreal-mcp) | **MIT** | Lightweight MIT MCP server driven via Unreal's built-in **Python Remote Execution** (no C++ plugin compile). |
| [`timargv/UnrealMCPToolkit`](https://github.com/timargv/UnrealMCPToolkit) | **MIT** | Adds `execute_python` and `execute_console_command` tools onto Epic's official UE 5.8+ MCP server. |

---

## 3. Blueprints + Python First (Zero-Coding Beginner Rule)

- **Start 100% in Blueprints + Python Editor Scripting** for the first playable vertical slice: instant visual feedback and zero Visual Studio/Xcode C++ toolchain headaches.
- **Add C++ only when needed** (heavy per-tick math, custom GAS `UAttributeSet`s, or C++ SDKs) — and expose clean `UFUNCTION(BlueprintCallable)` / `UPROPERTY(EditAnywhere, BlueprintReadWrite)` hooks so the owner still tunes everything visually.
- **Core UE5 Systems Checklist:** Always use **Enhanced Input** (`InputAction` + `InputMappingContext`, never legacy mappings), **CommonUI** (automatic keyboard/gamepad/touch focus & prompts), and **Gameplay Ability System (GAS)** for RPG/shooter abilities and multiplayer prediction.

---

## 4. Official Free Starters & Verified Open-Source Reference Repos

**Official Free Epic Starter Kits (Fab / Epic Games Launcher):**
1. **Stack O Bot** — **#1 first UE5 starter** for beginners (compact 3D third-person platformer built 100% in Blueprints).
2. **Cropout Sample Project** — Top-down casual builder/RTS demonstrating cross-platform **CommonUI**, **Enhanced Input**, and **PCG**.
3. **Lyra Starter Game** — Modular production multiplayer sample with **GAS**, **CommonUI**, and Game Feature Plugins (best after your first solo prototype).

**Verified Open-Source Reference Repositories:**

| Repository | License | Core System Covered |
| --- | --- | --- |
| [`tranek/GASDocumentation`](https://github.com/tranek/GASDocumentation) | **MIT** | Gold-standard guide + multiplayer sample for **Gameplay Ability System (GAS)**. |
| [`XistGG/XistCommonGameSample`](https://github.com/XistGG/XistCommonGameSample) | **MIT** | Clean Lyra-style **CommonUI** HUD & **Enhanced Input** without Lyra's full bloat. |
| [`DarknessFX/UE_MinimalMenuKit`](https://github.com/DarknessFX/UE_MinimalMenuKit) | **MIT** | Minimal drop-in **CommonUI** main/pause/settings menu kit. |
| [`tomlooman/ActionRoguelike`](https://github.com/tomlooman/ActionRoguelike) | Reference (check repo) | Actively maintained UE5 C++ co-op Action Roguelike with Enhanced Input, AI, and networking. |

---

## 5. Headless `UnrealEditor-Cmd` Automation & Python Scripting

```bash
# 1. Run repeatable Python level/asset setup headlessly
UnrealEditor-Cmd.exe MyGame.uproject -ExecutePythonScript="scripts/setup_level.py" -unattended -nopause -NullRHI

# 2. Run Unreal Automation Tests headlessly and export reports
UnrealEditor-Cmd.exe MyGame.uproject -ExecCmds="Automation RunTests MyGame; Quit" -unattended -nopause -NullRHI -ReportExportPath=TestReports
```

*(Remember Protocol 5: `-NullRHI` verifies logic only — always capture a real Editor viewport screenshot via Unreal MCP to verify Lumen lighting, shaders, and HUD legibility!)*

**Nearby solutions (Protocol 25):** if a technical fix is missing or fails, follow [Nearby-Solution Reasoning](../../playbooks/nearby-solution-reasoning.md): look for transferable mechanisms in nearby nodes, including other engines, test the adaptation, and record its `insight_trace`.

**Platform rules (Protocol 26):** at project start and before publishing or updating, read the live rules of each target platform ([platform rules précis](../../textbook/platform-rules/README.md) is a guide only; live rules win) and have an independent compliance-checker agent complete the [compliance report](../../textbook/platform-rules/COMPLIANCE_REPORT_TEMPLATE.md). That checker is blinded and uses an alternate route ([Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md)).

## Wave 37 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Unreal pawn's overlap handler triggers on the pawn's own components](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_unreal_pawn_overlap_detects_own_components` ([D06 shard](../../ontology/shards/D06.jsonl)). Ignore overlaps where OtherActor is the pawn itself or is null, use AActor::NotifyActorBeginOverlap to detect other actors, or configure collision profiles so the pawn's own components do not overlap. Self-check: Spawn the pawn in an empty test level and assert no collection event fires, then move it into a collectible and assert exactly one event.
- **[Unreal pawn twists uncontrollably when its physics root collides with its own child actors](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_unreal_child_actor_collision_unstable_physics` ([D06 shard](../../ontology/shards/D06.jsonl)). Create a custom collision preset for the root mesh that collides with the world but ignores the pawn's own child actors. Keep the root able to collide with the world. Self-check: Spawn the pawn above a flat floor, simulate it, and measure its angular velocity and resting height.
- **[Unreal packaged game cannot find an Animation Blueprint class loaded by a C++ constructor](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_unreal_packaged_game_missing_anim_blueprint_class` ([D09 shard](../../ontology/shards/D09.jsonl)). Load the generated Blueprint class as a UClass and append _C to the asset path of the Animation Blueprint, then verify the path in a packaged build. Self-check: Scan C++ loaders that request animation classes from Blueprint paths and assert that their asset paths end in _C; run a packaged-build smoke test to confirm the animation class is assigned.
- **[Unreal short animation montage does not show correctly because its blend-in is too long](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_unreal_short_montage_finishes_during_blend_in` ([D09 shard](../../ontology/shards/D09.jsonl)). Open the montage and reduce its Blend In time in the asset's blend options, using a very short blend or zero if the montage itself is very short. Self-check: Scan montage assets and warn when Blend In plus Blend Out time exceeds the montage length, then play each short montage and record its blend weight.
- **[Unreal command-line automation tests hang or do not exit in a CI job](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_unreal_headless_automation_tests_do_not_exit` ([D14 shard](../../ontology/shards/D14.jsonl)). Launch the Unreal editor with the project and -ExecCmds="Automation RunTests <test filter>", plus -unattended -nopause -testexit="Automation Test Queue Empty" and -log=<file>. Self-check: Run a CI smoke job with one known passing and one intentionally failing test, enforce a timeout, and parse the resulting log.

## Wave 46 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[An Unreal VR camera uses the wrong tracking origin for a seated or standing experience](../../textbook/domains/D01-creator-intent-and-onboarding.md):** `ch_unreal_vr_tracking_origin_mismatch_seated_standing` ([D01 shard](../../ontology/shards/D01.jsonl)). For seated play, raise the camera origin to the intended height and call SetTrackingOrigin with EHMDTrackingOrigin::Local (formerly Eye Level). For standing play, place the camera origin at ground level and call SetTrackingOrigin with LocalFloor (stationary) or Stage (room-scale, formerly Floor Level). Self-check: Start the VR map in the headset for the intended mode and measure the camera height above the pawn root and the tracking origin setting.
- **[Unreal frame-rate settings interfere with a VR application's own frame pacing](../../textbook/domains/D01-creator-intent-and-onboarding.md):** `ch_unreal_vr_smooth_or_fixed_frame_rate_interferes` ([D01 shard](../../ontology/shards/D01.jsonl)). In Project Settings, General Settings, Framerate section, disable Smooth Frame Rate and Use Fixed Frame Rate, and set Custom TimeStep to None for VR projects. Self-check: Inspect those three project settings in the VR project and compare headset frame timing before and after changing them.
- **[Unreal screen space reflections do not line up in VR](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_unreal_vr_screen_space_reflections_misaligned` ([D08 shard](../../ontology/shards/D08.jsonl)). Use reflection probes instead of screen space reflections for VR scenes where reflection alignment matters. Self-check: View a reflective surface in the headset with SSR enabled and then with reflection probes, and compare whether the reflection lines up with the reflected object.
- **[Unreal screen space global illumination differs between the two VR eyes](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_unreal_vr_screen_space_gi_differs_between_eyes` ([D08 shard](../../ontology/shards/D08.jsonl)). Avoid screen space global illumination in VR. Prefer static lights and lightmaps, and keep dynamic lights few and non-overlapping if dynamic lighting is required. Self-check: Capture the left and right eye views of the same frame with screen space global illumination on, then with baked lighting, and compare indirect lighting between the eyes.
- **[Polygon faces removed from unseen sides of VR props become visible](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_unreal_vr_missing_polygon_faces_become_visible` ([D08 shard](../../ontology/shards/D08.jsonl)). Keep faces on sides of VR props that a player can reach or look around, and check props from angles a desktop camera would not use. Self-check: Inspect VR props from behind, below and inside reachable spaces in the headset, and list any missing faces.

## Wave 53 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[An Unreal automation test passes or fails depending on what ran before it](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_unreal53_automation_test_assumes_previous_state` ([D14 shard](../../ontology/shards/D14.jsonl)). Follow Epic's test design guidelines: do not assume the state of the game or the Editor, leave files on disk as they were, delete files the test creates, and create and delete expected files before the test starts in case the last run ended badly. Self-check: Run the test alone, run it in the full suite in different orders, and run it after a deliberately failed earlier run.
- **[An Unreal functional test starts before its setup has finished](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_unreal53_functional_test_starts_before_setup_finishes` ([D14 shard](../../ontology/shards/D14.jsonl)). Start long setup in PrepareTest, and override IsReady to return false until that setup is complete. Call FinishTest at the end of the test. Self-check: Run the functional test with slow setup, such as a level that streams in, several times.
- **[An Unreal screenshot test warns on its first run because no ground truth exists](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_unreal53_screenshot_test_first_run_needs_ground_truth` ([D14 shard](../../ontology/shards/D14.jsonl)). Approve the first screenshot as ground truth, use Delete All Reports before a fresh set of tests, and use Add As Alternative when two images are both correct for different hardware. Self-check: Run the screenshot test twice on the same hardware after approving ground truth, and once on different hardware.
- **[Unreal sound occlusion muffles sounds that are not really blocked](../../textbook/domains/D10-vfx-audio-and-game-feel.md):** `ch_unreal53_occlusion_uses_simple_collision` ([D10 shard](../../ontology/shards/D10.jsonl)). Enable Use Complex Collision for Occlusion where simple collision gives wrong results, or adjust the simple collision. Objects can be excluded by setting their response to the occlusion trace channel to Ignore. Self-check: Move the listener around openings and complex shapes near a sound source, and note where occlusion turns on.
- **[Unreal Audio Gameplay Volume components are missing because the plugin is off](../../textbook/domains/D10-vfx-audio-and-game-feel.md):** `ch_unreal53_audio_gameplay_volumes_plugin_disabled_by_default` ([D10 shard](../../ontology/shards/D10.jsonl)). Enable the Audio Gameplay Volumes plugin: open Edit > Plugins, search for the plugin, select its checkbox, and then add the needed behavior components to the volume. Self-check: Open Edit, Plugins, search for Audio Gameplay Volumes, and check whether it is enabled before placing one.
- **[An Unreal Ambient Sound plays only once](../../textbook/domains/D10-vfx-audio-and-game-feel.md):** `ch_unreal53_ambient_sound_plays_once_unless_looping` ([D10 shard](../../ontology/shards/D10.jsonl)). Enable Looping on the Sound Wave, or use a looping Sound Cue, for ambience that should continue. Self-check: Place the Ambient Sound, play the level for longer than the sound's length, and listen.
