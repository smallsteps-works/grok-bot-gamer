# Unity 6 Engine Pack — Playbook (C# 2D/3D, Mobile & VR/XR)

> **When to Pick Unity 6:** Target **iOS/Android mobile stores**, **VR/XR headsets**, or commercial indie 2D/3D with C# and the largest Asset Store ecosystem. *(For 100% MIT open-source zero-threshold ownership, pick [Godot 4.8](../godot/PLAYBOOK.md); for zero-install browser play, pick [WebGL](../webgl/PLAYBOOK.md); for instant kid-safe multiplayer, pick [Roblox](../roblox/TOOLCHAIN_AND_MCP.md).)*

> **STABILITY-BEFORE-POLISH GATE:** Start no finesse or visual polish work until every glitch self-check passes (no script errors in the logs, no multiplayer desync, no save loss or corruption, input that works on every target device, and a frame-time and memory budget that is met). Only after that gate passes, apply the visual target: Roblox-compatible quality comparable to classic top-down action-adventure games, made with original art only and no third-party IP. Rerun the self-checks after each polish pass. Full rule: [Stability-Before-Polish Gate](../../GAMING_BOT_OPERATING_MANUAL.md#stability-before-polish-gate).

> **INDEPENDENT REVIEW (Protocol 27):** Keep the builder's self-checks. When a separate agent reviews or verifies the build, follow [Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md): blind it to the builder's reasoning and self-assessment, use a different verification route where possible, and base any fix on both views. Always apply before publishing, for compliance and for monetization; sample routine changes. For Unity, compare EditMode tests with PlayMode behavior or a built player.

---

## 1. Unity 6 Personal Licensing Reality Check (Verified Dec 2026)

Ignore outdated 2023 rumors about per-install fees (official source: [Unity Announcement](https://unity.com/blog/unity-is-canceling-the-runtime-fee)):
- **Runtime Fee Canceled:** Permanently canceled for all gaming customers.
- **Unity Personal ($0 / Free):** Free for individuals and teams with **less than $200,000 USD** in annual revenue and funding.
- **Optional Splash Screen:** In **Unity 6**, the *"Made with Unity"* splash screen is **optional** even on the free Personal tier.
- **Paid Tiers:** **Unity Pro** ($2,200/seat/yr) above $200k annual revenue/funding; **Unity Enterprise** above $25M.
- **Hardware Gate:** Mid-range PC/Mac with **8–16 GB RAM** and **10–15+ GB free disk**.

---

## 2. Open-Source Unity MCP Servers & AI Workflows

| Repository | License | Why Grok Bot Uses It |
| --- | --- | --- |
| [`CoplayDev/unity-mcp`](https://github.com/CoplayDev/unity-mcp) | **MIT** | Primary Unity Editor MCP bridge — manage assets, wire scenes/prefabs, edit C# scripts, read console compiler errors, and run Editor tasks. |
| [`IvanMurzak/Unity-MCP`](https://github.com/IvanMurzak/Unity-MCP) | **Apache-2.0** | Full AI develop-and-test loop with bundled AI skills, MCP tools, and CLI setup. |

**Recommended Loop:** Install `CoplayDev/unity-mcp` (MIT) via Unity Package Manager (Git URL) or `IvanMurzak/Unity-MCP` (Apache-2.0) via CLI. Pair with Blender MCP for 3D `.glb`/`.fbx` meshes, read console errors automatically, and run EditMode/PlayMode tests before asking the owner to press Play.

**Optional advanced AI (not beginner defaults):**
- [`undreamai/LLMUnity`](https://github.com/undreamai/LLMUnity) (**Apache-2.0**): local talking NPCs. Models are multi-GB, so skip this for a first playable.
- [`Unity-Technologies/ml-agents`](https://github.com/Unity-Technologies/ml-agents) (**Apache-2.0**): advanced reinforcement-learning toolkit for training agents. It is **not** beginner enemy AI — use simple state machines or behavior trees first.

---

## 3. Headless `-batchmode` Builds, Unity Test Framework & GameCI

```bash
# 1. Fast EditMode unit tests (pure math, economy, inventory)
Unity -batchmode -nographics -quit \
  -projectPath /path/to/MyUnityGame \
  -runTests -testPlatform EditMode \
  -testResults TestResults-EditMode.xml

# 2. PlayMode integration tests (scenes, physics, input)
Unity -batchmode -nographics -quit \
  -projectPath /path/to/MyUnityGame \
  -runTests -testPlatform PlayMode \
  -testResults TestResults-PlayMode.xml

# 3. Headless release build via C# BuildScript.PerformBuild
Unity -batchmode -nographics -quit \
  -projectPath /path/to/MyUnityGame \
  -executeMethod BuildScript.PerformBuild
```

**Verified GameCI GitHub Actions (All MIT):**
- [`game-ci/unity-builder`](https://github.com/game-ci/unity-builder) (**MIT**) — builds Windows, macOS, Linux, WebGL, Android, and iOS in GitHub Actions.
- [`game-ci/unity-test-runner`](https://github.com/game-ci/unity-test-runner) (**MIT**) — runs EditMode & PlayMode tests on every push.
- [`game-ci/unity-request-activation-file`](https://github.com/game-ci/unity-request-activation-file) & [`game-ci/unity-activate`](https://github.com/game-ci/unity-activate) (**MIT**) — free Personal or Pro CI activation. *(Note: `game-ci/orchestrator` is archived — do not use.)*

---

## 4. Top Verified Open-Source Unity Packages

| Package | Repository | License | Role |
| --- | --- | --- | --- |
| **UniTask** | [`Cysharp/UniTask`](https://github.com/Cysharp/UniTask) | **MIT** | Zero-allocation `async/await` replacing messy Coroutines. |
| **R3** | [`Cysharp/R3`](https://github.com/Cysharp/R3) | **MIT** | Modern Reactive Extensions for reactive HUD/inventory bindings. |
| **VContainer** | [`hadashiA/VContainer`](https://github.com/hadashiA/VContainer) | **MIT** | Fast GC-free Dependency Injection (prevents Singleton spaghetti). |
| **Mirror** | [`MirrorNetworking/Mirror`](https://github.com/MirrorNetworking/Mirror) | **MIT** | Battle-tested high-level multiplayer networking with huge examples. |
| **FishNet** | [`FirstGearGames/FishNet`](https://github.com/FirstGearGames/FishNet) | **Apache-2.0** | High-performance multiplayer with built-in client-side prediction & lag compensation. |
| **PurrNet** | [`PurrNet/PurrNet`](https://github.com/PurrNet/PurrNet) | **MIT** | Modern, ergonomic Unity multiplayer networking library. |
| **LitMotion** | [`annulusgames/LitMotion`](https://github.com/annulusgames/LitMotion) | **MIT** | Zero-allocation tweening for UI & game juice (**preferred MIT default** over DOTween's custom free-commercial license). |
| **Input System** | [`Unity-Technologies/InputSystem`](https://github.com/Unity-Technologies/InputSystem) | Unity Companion License | Official cross-platform keyboard/gamepad/touch input (`com.unity.inputsystem`). |
| **Cinemachine** | [`Unity-Technologies/com.unity.cinemachine`](https://github.com/Unity-Technologies/com.unity.cinemachine) | Unity Companion License | Official procedural camera follow, orbit, shake, and cutscenes (`com.unity.cinemachine`). |
| **LDtk / Tiled** | [`Cammin/LDtkToUnity`](https://github.com/Cammin/LDtkToUnity) / [`Seanba/SuperTiled2Unity`](https://github.com/Seanba/SuperTiled2Unity) | **MIT** | Clean 2D tilemap import from LDtk and Tiled. |

---

## 5. Official Open-Source Unity Starter Projects

| Repository | License | Best For |
| --- | --- | --- |
| [`UnityTechnologies/open-project-1`](https://github.com/UnityTechnologies/open-project-1) | **Apache-2.0** | *Chop Chop* — complete 3D action-adventure reference using ScriptableObject events & Input System. |
| [`Unity-Technologies/com.unity.multiplayer.samples.coop`](https://github.com/Unity-Technologies/com.unity.multiplayer.samples.coop) | Unity Companion License | *Boss Room* — official Unity 6 co-op multiplayer RPG sample. |
| [`Unity-Technologies/com.unity.multiplayer.samples.bitesize`](https://github.com/Unity-Technologies/com.unity.multiplayer.samples.bitesize) | Unity Companion License | Small focused multiplayer samples (2D shooter, physics, lobbies). |
| [`UnityTechnologies/PaddleGameSO`](https://github.com/UnityTechnologies/PaddleGameSO) | Reference (check repo) | Clean ScriptableObject architecture for small 2D/3D arcade games. |

*(For 2D art, audio, narrative, Steam/iOS/Google Play checklists, and the 4-Point Accessibility Gate, see [../CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../CROSS_ENGINE_ASSETS_AND_PUBLISHING.md).)*

---

## 6. AI Playtesting & Standalone VR (Quest 3 URP) Geometry Notes

- **Continual-Learning AI Playtester (Optional):** [`ramenvr/autopilot`](https://github.com/ramenvr/autopilot) (**Apache-2.0**) provides a real-time playtesting agent with MCP support for Unity 6 (plus Unreal 5, Godot 4, and Roblox Studio) to explore levels and catch soft-locks across runs.
- **Standalone VR Geometry vs. SDF Shader Trade-Off:** For dense outdoor VR scenes on standalone Meta Quest 3 (URP), hybrid sparse distance-field baking (e.g., Reef Strata v0.7 baking repeated static geometry into shared SDFs, ray-marching distant shapes, and restoring near meshes to cut desktop test tris from 5.5M → 300K) can control mesh budgets — **but shifts cost to GPU fragment/compute work**. Always profile on the actual Quest 3 mobile tile GPU before adopting.

**Nearby solutions (Protocol 25):** if a technical fix is missing or fails, follow [Nearby-Solution Reasoning](../../playbooks/nearby-solution-reasoning.md): look for transferable mechanisms in nearby nodes, including other engines, test the adaptation, and record its `insight_trace`.

**Platform rules (Protocol 26):** at project start and before publishing or updating, read the live rules of each target platform ([platform rules précis](../../textbook/platform-rules/README.md) is a guide only; live rules win) and have an independent compliance-checker agent complete the [compliance report](../../textbook/platform-rules/COMPLIANCE_REPORT_TEMPLATE.md). That checker is blinded and uses an alternate route ([Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md)).

## Wave 46 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A Unity XR scene has more than one active XR Origin](../../textbook/domains/D01-creator-intent-and-onboarding.md):** `ch_unity_more_than_one_active_xr_origin` ([D01 shard](../../ontology/shards/D01.jsonl)). Keep only one XR Origin active. If the scene needs different XR Origin configurations, disable the others and enable only the one in use. Self-check: Count active objects with an XROrigin component when the VR scene starts and after each configuration switch.
- **[Unity Terrain created only at runtime is missing its engine resources in the build](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_unity_terrain_created_only_at_runtime_missing_from_build` ([D07 shard](../../ontology/shards/D07.jsonl)). Include at least one Terrain component as a placeholder in a scene listed by the build profile. Hide it by deactivating its GameObject or placing it in a scene the application does not load. Self-check: Build a player whose scenes contain no Terrain, create Terrain at runtime, and compare with a build that includes a hidden placeholder Terrain.
- **[Unity XR foveated rendering is enabled in project settings but has no visible or performance effect](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_unity_foveated_rendering_setting_alone_has_no_effect` ([D08 shard](../../ontology/shards/D08.jsonl)). Enable foveated rendering in the XR provider plug-in settings, use URP, and on Windows standalone use DirectX 12 or Vulkan. Wait until the XRDisplaySubsystem is initialized, for example three frames, then set XRDisplaySubsystem.foveatedRenderingLevel between 0 and 1. Self-check: Enable only the project setting and measure GPU time; then also set foveatedRenderingLevel after three frames and measure again. Record the render pipeline and graphics API.
- **[Unity terrain detail meshes or grass textures do not paint because Read/Write is off](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_unity_terrain_detail_mesh_requires_read_write` ([D08 shard](../../ontology/shards/D08.jsonl)). Enable Read/Write on detail meshes and on textures used for Paint Details, then add them to the terrain again. Self-check: Try to add a detail mesh and a grass texture with Read/Write disabled, then enable Read/Write and add them again.
- **[A retained Unity XR InputDevice is used after the controller disconnects](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_unity_xr_inputdevice_used_after_disconnect` ([D11 shard](../../ontology/shards/D11.jsonl)). Check InputDevice.isValid at the start of each frame before using a retained device, and refresh the device from InputDevices when it is invalid. deviceConnected and deviceDisconnected can track connection changes. Self-check: Store a controller InputDevice, disconnect the controller, and read input with and without checking isValid.
- **[Unity world-space UI Toolkit stops receiving screen pointer events when no event camera is available](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_unity_world_space_ui_screen_events_disabled_without_event_camera` ([D11 shard](../../ontology/shards/D11.jsonl)). Keep an active main camera when Default Event Camera Is Main Camera is enabled, or assign one or more Event Cameras. If several cameras are listed, Unity tries them in order until one ray hits a Collider. Self-check: Click a world-space UI panel with the main camera active, then disable the main camera with no event camera assigned, and record whether the click is received.

## Wave 48 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A rejected Unity Netcode for GameObjects parent change restores the parent but leaves the object at its moved position](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_unity_ngo_rejected_parent_change_keeps_moved_position` ([D06 shard](../../ontology/shards/D06.jsonl)). Update to an NGO version with the fix (PR #4203, backported; also on develop-3.x.x in #4202), which saves the local transform before a parent change and restores it when the change is reverted. On older versions, re-apply the saved local position, rotation and scale after a rejected parent change. Self-check: On a client without parenting authority, reparent a NetworkObject with worldPositionStays false, and compare its local position, rotation and scale before and after the rejection.
- **[Unity Netcode for GameObjects interpolated objects judder because the client clock keeps overshooting](../../textbook/domains/D13-performance-and-platform-optimization.md):** `ch_unity_ngo_network_clock_adjustment_overshoot_judders_interpolation` ([D13 shard](../../ontology/shards/D13.jsonl)). Update to an NGO version with the fix (PR #4195). On older versions, keep AdjustmentRatio near its default of 0.01 and check interpolation smoothness. Self-check: After synchronization, record the client clock offset each frame and watch interpolated objects for periodic uneven motion, at the default and a higher AdjustmentRatio.
- **[Unity Netcode for GameObjects hybrid sessions leak memory on shutdown, especially with domain reload disabled](../../textbook/domains/D13-performance-and-platform-optimization.md):** `ch_unity_ngo_unified_transport_leaks_memory_on_shutdown` ([D13 shard](../../ontology/shards/D13.jsonl)). Update to an NGO version with the fix (PR #4219). The pull request reports leaked persistent allocations at editor exit dropping from 3210 to 6 over the unified PlayMode suite. Self-check: Start and stop hybrid sessions several times with domain reload disabled, and compare native memory allocations after each shutdown.
- **[After a Unity Netcode for GameObjects session owner promotion, late-joining clients fail to synchronize scenes loaded before the game started](../../textbook/domains/D13-performance-and-platform-optimization.md):** `ch_unity_ngo_promoted_session_owner_misses_loaded_scenes` ([D13 shard](../../ontology/shards/D13.jsonl)). Update to an NGO version with the fix (PR #4214 and backport #4217), which initializes the loaded scenes when a client is promoted to session owner. Self-check: Load a scene before starting a distributed authority session, promote another client to session owner, then have a new client join and check that its scenes synchronize.

## Wave 52 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Netcode for GameObjects allocates garbage on every message send and receive](../../textbook/domains/D13-performance-and-platform-optimization.md):** `ch_ngo52_message_send_receive_gc_allocations` ([D13 shard](../../ontology/shards/D13.jsonl)). Update to Netcode for GameObjects 2.13.2 or later, which lists the fix for pull request #4119 ('Resolved GC allocations in some hot paths'). Profile with the Unity Profiler GC allocation view before and after the update. Self-check: Run a host and a client exchanging normal traffic for several minutes, and record GC allocated bytes per frame from the network send and receive paths.
- **[Remote objects in Netcode for GameObjects snap instead of interpolating](../../textbook/domains/D13-performance-and-platform-optimization.md):** `ch_ngo52_interpolation_uses_local_clock` ([D13 shard](../../ontology/shards/D13.jsonl)). Update to Netcode for GameObjects 2.13.3 or later, which lists the fix for pull request #4133. The same fix corrects NetworkTransform.GetTickLatencyInSeconds, which returned an absolute network timestamp instead of a duration in seconds. Self-check: Move an object on the authority while a client watches it over a simulated delay, and record the client's rendered position each frame.
- **[Netcode for GameObjects interpolation smoothing changes with frame rate](../../textbook/domains/D13-performance-and-platform-optimization.md):** `ch_ngo52_lerp_smoothing_depends_on_frame_rate` ([D13 shard](../../ontology/shards/D13.jsonl)). Update to Netcode for GameObjects 2.13.3 or later, which lists the fix for pull request #4130. Results at 60 fps are unchanged. Avoid a maximum interpolation time of exactly 1.0 on older versions. Self-check: Run the same movement on clients capped at 30, 60 and 120 fps, and compare the smoothed positions at the same elapsed times.
- **[Stationary Netcode for GameObjects objects jitter when half-float precision is on](../../textbook/domains/D13-performance-and-platform-optimization.md):** `ch_ngo52_half_float_stationary_jitter` ([D13 shard](../../ontology/shards/D13.jsonl)). Update to Netcode for GameObjects 2.13.3 or later, which lists the fix for pull request #4128. If updating is not possible, turn off UseHalfFloatPrecision for objects that must stay perfectly still, and measure bandwidth. Self-check: Leave objects with UseHalfFloatPrecision enabled at rest on the authority, and record their rendered positions on a client for several seconds.
- **[A growable FastBufferWriter created with size 0 hangs on its first write](../../textbook/domains/D13-performance-and-platform-optimization.md):** `ch_ngo52_fastbufferwriter_zero_size_hangs` ([D13 shard](../../ontology/shards/D13.jsonl)). Update to Netcode for GameObjects 3.2.0 or later, which lists the fix for pull request #4224. On older versions, create growable writers with a nonzero initial size. Self-check: Create a growable FastBufferWriter with size 0, write more data than it holds, and use a timeout to detect a hang.
- **[Bits written with BitWriter are lost when the buffer grows](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_ngo52_bitwriter_growth_loses_earlier_bits` ([D17 shard](../../ontology/shards/D17.jsonl)). Update to Netcode for GameObjects 3.3.0 or later, which lists the fix for pull request #4226. On older versions, start the writer with enough capacity for all bits written in one bitwise context, and add a round-trip test. Self-check: Write a known bit pattern that forces the buffer to grow in the middle of a bitwise context, then read it back.
- **[A hidden NetworkObject appears in the wrong scene after moving to another scene](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_ngo52_scene_migration_hidden_object_wrong_scene` ([D07 shard](../../ontology/shards/D07.jsonl)). Update to Netcode for GameObjects 3.2.0 or later, which lists the fixes for pull request #4176. Self-check: Hide an object from one client, move it to another loaded scene on the server, show it again, and compare its scene on that client with the server.
- **[In-scene Netcode objects that start disabled never spawn](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_ngo52_disabled_in_scene_object_never_spawns` ([D07 shard](../../ontology/shards/D07.jsonl)). Update to Netcode for GameObjects 2.13.2 or later, which lists the fixes for pull request #4093. The same change stops runtime-created NetworkObjects with a GlobalObjectIdHash of zero from spawning. Self-check: Start a session with some in-scene NetworkObjects disabled, enable them later, and check IsSpawned on the server and clients.
- **[AnticipatedNetworkTransform ignores the In Local Space setting](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_ngo52_anticipated_transform_ignores_local_space` ([D07 shard](../../ontology/shards/D07.jsonl)). Update to Netcode for GameObjects 2.13.1 or later, which lists the fix for pull request #3995. Self-check: Parent an object with AnticipatedNetworkTransform and In Local Space enabled to a moving parent, move it locally, and compare its world position on the authority and on other peers.
- **[Adding a prefab to a NetworkPrefabsList during a session logs a duplicate hash error](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_ngo52_prefab_added_during_session_duplicate_hash` ([D17 shard](../../ontology/shards/D17.jsonl)). Update to Netcode for GameObjects 3.2.0 or later, which lists the fix for pull request #4184. On older versions, register all network prefabs before the session starts. Self-check: Start a session, add a prefab to the NetworkPrefabsList, spawn it, and capture the console.
- **[An exception in the Netcode connection approval callback leaves the client waiting](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_ngo52_connection_approval_exception_leaves_client_pending` ([D15 shard](../../ontology/shards/D15.jsonl)). Update to Netcode for GameObjects 3.3.0 or later, which lists the fix for pull request #4161: callbacks are wrapped with exception handling, and a throwing ConnectionApprovalCallback now denies the connection. Also catch errors inside the approval logic and deny the connection explicitly. Self-check: Make the approval callback throw for a test client, and measure how long the client waits before it is disconnected.

## Wave 54 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Unity NGO late-joining client desyncs when joining while the server is still loading a slow scene](../../textbook/domains/D12-multiplayer-netcode-and-persistence.md):** `ch_unity_ngo54_late_join_during_slow_scene_load_desync` ([D12 shard](../../ontology/shards/D12.jsonl)). On Unity NGO 3.3.0 and earlier, gate or delay client connection approval until the active scene load finishes. Pull request #4284 (merged 2026-12-30 on develop-3.x.x, after ngo/3.3.0, unreleased) fixes synchronizing scenes that are not fully loaded. Self-check: Start an async load of a heavy scene on the server and connect a client mid-load; verify scene objects and NetworkVariables after load completes.
- **[Unity NGO late time-sync packet steps client NetworkTime backward and stalls NetworkTransform](../../textbook/domains/D12-multiplayer-netcode-and-persistence.md):** `ch_unity_ngo54_late_time_sync_steps_client_time_backward` ([D12 shard](../../ontology/shards/D12.jsonl)). On Unity NGO 2.14.0 and earlier, monitor jitter/time-sync deltas and avoid resetting timestamps backward. Pull request #4263 (back-port of #4262, merged 2026-12-29 on develop-2.0.0, after v2.14.0, unreleased) prevents late time syncs from stepping client time backward and keeps NetworkTransform sending if time steps back. Self-check: Inject packet delay/reordering on a client-server test with moving NetworkTransforms and observe NetworkTime monotonicity and transform update continuity.
- **[Unity NGO NetworkTransform with HalfFloatPrecision and UnreliableDeltas snaps 2 m off for up to 1 second](../../textbook/domains/D12-multiplayer-netcode-and-persistence.md):** `ch_unity_ngo54_half_float_unreliable_delta_two_meter_offset` ([D12 shard](../../ontology/shards/D12.jsonl)). On Unity NGO 2.14.0 and earlier, disable either UseHalfFloatPrecision or UseUnreliableDeltas on fast-moving objects where 2 m pops are unacceptable. Pull request #4251 (merged 2026-12-29 on develop-2.0.0, after v2.14.0, unreleased) applies the base of a late half-float base sync. Self-check: Enable UseHalfFloatPrecision and UseUnreliableDeltas on a fast-moving NetworkTransform under simulated packet reordering and measure max position error on non-authority clients.
- **[Unity NGO NetworkTransformEditor errors when NetworkTransform is on a child of NetworkObject](../../textbook/domains/D12-multiplayer-netcode-and-persistence.md):** `ch_unity_ngo54_nested_networktransform_editor_assumption` ([D12 shard](../../ontology/shards/D12.jsonl)). Update to Unity NGO 3.3.0 (ngo/3.3.0) or later, which includes pull request #4261 unifying nested NetworkTransform support in the inspector. Self-check: Place a NetworkObject on a parent GameObject and a NetworkTransform on a child GameObject, then inspect the child in the Unity Editor.
- **[An unhandled exception in a Unity NGO user callback corrupts internal netcode state](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_unity_ngo54_user_callback_exception_breaks_netcode_loop` ([D15 shard](../../ontology/shards/D15.jsonl)). Update to Unity NGO 3.3.0 (ngo/3.3.0) or later, which includes pull request #4161 wrapping user callbacks in try/catch blocks so gameplay exceptions cannot break internal netcode loops. Self-check: Throw an exception inside one NetworkBehaviour's lifecycle/value-change callback and verify other NetworkObjects continue replicating.
