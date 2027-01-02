# Mobile App Game Development Playbook — iOS & Android (Phase 2)

> **Phase 2 Scope:** End-to-end native mobile game development and publishing for **iOS (App Store / TestFlight / Metal)** and **Android (Google Play / AAB / Vulkan & GLES 3.0)**, touch UX defaults, child-safety compliance, and Protocol 20-verified open-source mobile kits.

> **STABILITY-BEFORE-POLISH GATE:** Start no finesse or visual polish work until every glitch self-check passes (no script errors in the logs, no multiplayer desync, no save loss or corruption, input that works on every target device, and a frame-time and memory budget that is met). Only after that gate passes, apply the visual target: Roblox-compatible quality comparable to classic top-down action-adventure games, made with original art only and no third-party IP. Rerun the self-checks after each polish pass. Full rule: [Stability-Before-Polish Gate](../../GAMING_BOT_OPERATING_MANUAL.md#stability-before-polish-gate).

> **INDEPENDENT REVIEW (Protocol 27):** Keep the builder's self-checks. When a separate agent reviews or verifies the build, follow [Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md): blind it to the builder's reasoning and self-assessment, use a different verification route where possible, and base any fix on both views. Always apply before publishing, for compliance and for monetization; sample routine changes. For mobile, compare exported-build settings with a run on a device or emulator at a different screen size.

---

## 1. Core Principle #0: Silent Smart Defaults (Zero-Overwhelm)

Never overwhelm a beginner with Xcode provisioning profiles, Android NDK versions, or Gradle signing configs up front. When a creator says *"I want to make a phone game"*, the bot applies these silent defaults:

- **Orientation First:** Default to **Portrait** for one-handed casual, puzzle, card, idle, or endless-runner games; default to **Landscape** only for twin-stick action, platformers, racing, or wide-field strategy games.
- **Prototype Fast in Browser / Desktop:** Test core gameplay immediately with a simulated phone aspect ratio (e.g., `390x844` portrait or `844x390` landscape) and touch emulation before compiling heavy native iOS/Android packages.
- **Offline-First & Zero Account Wall:** Single-player mobile games launch straight into play in **< 10 seconds** with zero mandatory sign-up and full offline support.
- **Approval Gate (Protocol 13):** Never pay Apple/Google developer fees, upload to public store tracks, or enable paid IAPs without explicit owner approval.

---

## 2. iOS Deep-Dive (App Store, TestFlight & Metal)

| Area | Verified Requirement / Default | Common Gotcha |
| --- | --- | --- |
| **Account & Tooling** | **Apple Developer Program ($99/yr)**; **Xcode** on macOS (local Mac or macOS CI runner) required to sign and upload `.ipa` builds. | You cannot produce a signed App Store `.ipa` purely on Linux/Windows without a macOS build host or cloud runner. |
| **Graphics API** | **Metal** (required modern GPU backend; OpenGL ES is deprecated on iOS). | Pre-warm shaders during a splash/loading screen to prevent first-frame stutters on iPhone GPUs. |
| **Beta Testing** | **TestFlight** — Internal testing (up to 100 App Store Connect users, instant) and External testing (up to 10,000 testers via public link, requires lightweight Beta App Review). | Builds expire after 90 days on TestFlight; always bump `CFBundleVersion` (build number) on every upload. |
| **App Store Connect** | Provide screenshots for current 6.9"/6.5" iPhone (+ 13" iPad if universal), accurate **App Privacy nutrition labels**, and age rating answers. | Only request **App Tracking Transparency (ATT)** if you actually track across third-party apps/sites; otherwise omit tracking SDKs completely. |
| **Safe Areas & Cutouts** | Respect notch, **Dynamic Island**, rounded corners, and home indicator (`DisplayServer.get_display_safe_area()` in Godot, `Screen.safeArea` in Unity, `env(safe-area-inset-*)` in Web/Capacitor). | Never place pause buttons, health bars, or touch joysticks under the top Dynamic Island or bottom swipe bar. |
| **Thermal & Battery Budget** | Target **60 FPS** at < 50% sustained GPU load (offer a 30 FPS battery-saver toggle for heavy 3D). | Sustaining 100% GPU load causes iOS thermal throttling within 3–5 minutes, cutting frame rates in half. |

### iOS Kids Category & COPPA Hard Rules (Protocol 19)
- **Zero third-party behavioral ad SDKs** and zero third-party analytics that collect personal/device identifiers from children.
- **Mandatory Parental Gate** (e.g., a randomized adult math/hold prompt) before any external web link, App Store cross-promo, or in-app purchase flow.
- **No unmoderated open chat** or unrestricted user-generated text/images for kid audiences.

---

## 3. Android Deep-Dive (Google Play, AAB, Vulkan vs. GLES 3.0)

| Area | Verified Requirement / Default | Common Gotcha |
| --- | --- | --- |
| **Account & Packaging** | **Google Play Console ($25 one-time)**; **Android App Bundle (`.aab`)** is required for Play Store releases (keep `.apk` only for local sideloading). | Must include 64-bit **`arm64-v8a`** native binaries and **16 KB page-size alignment** for native `.so` libraries on Android 15+ devices. |
| **Build & Signing** | **Gradle + Android SDK & NDK** with **Play App Signing** enabled. Store your upload keystore in an encrypted vault or CI secrets—**never commit `.keystore` / `.jks` files to Git**. | Losing an unmanaged signing key permanently locks you out of updating the app; Play App Signing lets Google manage the release key safely. |
| **Testing Tracks** | **Internal** (up to 100 testers, instant) -> **Closed Testing** -> **Open Testing** -> **Production** (use staged rollouts: 5% -> 25% -> 100%). | **Personal Play Console accounts** (created after Nov 2023) must complete a **Closed Test with >= 12 opted-in testers continuously for 14 days** before unlocking Production access. |
| **Device Fragmentation Tiers** | **Low-end (2–4 GB RAM):** < 400 MB RAM footprint, ETC2/ASTC compressed textures, <= 100k visible tris. **Mid-range (6–8 GB):** standard 60 FPS. **Flagship (12+ GB):** optional 120 Hz. | Support adaptive aspect ratios from **16:9 to 21:9** plus tablets/foldables using anchor-based responsive UI—never hardcode pixel positions. |

### Vulkan vs. OpenGL ES 3.0 Fallback (`trades_off_against`)
- **OpenGL ES 3.0 (`gl_compatibility` in Godot / GLES3 in Unity):** **Smart Default** for 2D and stylized 3D mobile games. Vastly fewer driver crashes on budget Android GPUs (older Mali, PowerVR, and low-end Adreno chipsets) and smaller shader caches.
- **Vulkan (`mobile` renderer in Godot / Vulkan in Unity):** Choose only when you need higher draw-call throughput or modern compute/PBR features on mid/high-end devices—and always test on at least one budget Android phone or configure an automatic GLES 3.0 fallback.
- **Frame-pacing trade-off on Godot:** Godot's Swappy pacing only runs on the Vulkan `mobile` renderer, so a smooth-feeling 2D Godot game may prefer Vulkan with `fallback_to_opengl3` on. Google's guidance is Vulkan first with a GLES 3 fallback and a per-device selector such as VkQuality. See `ch_android_vulkan_fallback` and `ch_mobile_frame_pacing_touch_latency`.

### Google Play Families Policy Guardrails (Protocol 19)
- If the game targets children or a mixed audience (under 13 included), use **only Google Play Families-self-certified ad SDKs** (or zero ads), implement a neutral age screen, avoid manipulative "watch ad to keep playing" dark patterns, and keep all data collection strictly minimized.

---

## 4. Engine-to-Mobile Export Trade-Offs (`trades_off_against`)

| Stack | License & Cost | Typical Build Size | Best For | Key Trade-Offs |
| --- | --- | --- | --- | --- |
| **Godot 4 (Compatibility / Mobile)** *(Default 2D & Stylized 3D)* | **MIT** ($0 forever) | ~25–45 MB `.aab`/`.ipa` | Solo/indie 2D & stylized 3D mobile games with full ownership and fast iteration | Smaller out-of-the-box ad-mediation plugin ecosystem than Unity; rock-solid core export templates. |
| **WebGL + Capacitor** ([ionic-team/capacitor](https://github.com/ionic-team/capacitor)) | **MIT** ($0 forever) | ~10–25 MB wrapper + web assets | **Instant 1-URL browser game + native iOS/Android store app** from one TypeScript/Phaser/KAPLAY/Three.js codebase | Runs inside WKWebView / Android WebView—great for 2D and light 3D, slower than native Metal/Vulkan for heavy 3D. |
| **Flutter + Flame** ([flame-engine/flame](https://github.com/flame-engine/flame)) | **MIT** ($0 forever) | ~15–30 MB | UI-heavy 2D mobile games (puzzle, card, board, idle, word, cozy sims) blending rich menus with a 60/120 FPS game loop | 2D-focused (no full 3D editor); requires Dart/Flutter toolchain. |
| **libGDX** ([libgdx/libgdx](https://github.com/libgdx/libgdx)) | **Apache-2.0** ($0 forever) | ~8–20 MB | Lightweight, battle-tested Java/Kotlin 2D/3D mobile + desktop games with tight memory control | Code-first (no built-in visual scene editor); steeper for non-coders. |
| **Unity 6 Mobile** | Free Personal (< $200k rev) | ~40–100+ MB | Commercial mobile F2P/premium games needing turnkey IAP/analytics/ad mediation or heavy 3D | Heavier editor/build pipeline and proprietary license terms vs. MIT stacks. |

---

## 5. Mobile Touch UX & Ergonomics Smart Defaults

1. **Thumb-Zone Ergonomics:** Place primary actions in the lower-third arc reachable by thumbs without shifting grip; keep destructive or pause buttons in the top corners inside the safe area.
2. **Minimum Touch Targets:** Every interactive button must have a hitbox **>= 44 pt on iOS / >= 48 dp on Android** with >= 8 dp spacing between adjacent controls so players never mis-tap.
3. **Floating Virtual Joystick:** For movement sticks, prefer a **dynamic/floating origin** (appears where the left thumb lands inside the left half of the screen) over a tiny fixed-corner circle.
4. **Subtle Haptics:** Use brief **10–30 ms** tactile taps on impacts, button presses, and rewards—always paired with a **Haptics On/Off** toggle in Settings.
5. **Visual-Only Clarity:** Assume **50%+ of mobile players play on mute**. Every damage hit, collectible, timer warning, and win/loss state must read clearly with zero audio.

### 5.1 Mobile Challenge Playbook: Review, Delivery, Performance & Touch

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` node in `ontology.json`.

#### Choosing Vulkan or GLES per Android device (`ch_android_vulkan_fallback`)
- **Symptom:** One graphics API for every Android phone either wastes headroom or crashes on bad drivers.
- **Fix:** Ship both renderers with Vulkan first and GLES 3 as fallback, and pick at launch from a device/GPU/driver allow-list or deny-list.
- **Concrete settings & micro-insights:**
  - VkQuality keeps Android 9 or lower and devices without Vulkan 1.1 on GLES; v1.2.4 recommends Vulkan on unknown devices that pass dEQP 3/2024 or later.
  - Dragon Quest Walk reported battery use falling from 24% to 21% per hour and frames missing 60 fps falling from 59% to 4% after moving to Vulkan, with a remotely updatable deny-list.
  - Some OEM drivers crashed when probing the driver version, which is why VkQuality added a startup mitigation.
  - A legacy GLES engine can opt into ANGLE with the com.android.graphics.driver.prefer_angle manifest metadata.
- **Trade-off:** More performance and lower power on capable devices vs. maintaining two shader paths and a device list.
- **Options:** `res_vkquality`
- **Sources:** [1](https://developer.android.com/blog/posts/vulkan-high-performance-android-gaming) [2](https://github.com/android/vkquality)

#### Mobile feels uneven or laggy even at a steady FPS (`ch_mobile_frame_pacing_touch_latency`)
- **Symptom:** The FPS counter looks fine but motion stutters or taps feel late.
- **Fix:** Turn on frame pacing (Swappy), simulate on a fixed tick with interpolation, and react on finger-down.
- **Concrete settings & micro-insights:**
  - In Godot, Swappy frame pacing is wired into the Vulkan (Mobile) renderer, not Compatibility GL; keep fallback_to_opengl3 on.
  - The default swappy_mode auto_fps_auto_pipeline held 120 Hz 100% of the time on a test phone; the pipeline_forced_on setting held it only about 44%.
  - A 120 Hz physics tick caps tick latency at 8.3 ms; raise max_physics_steps_per_frame from 8 to 16 so a hitch up to about 133 ms does not slow the game.
  - Android agile_event_flushing delivers touches before each physics tick.
  - Act on finger-down; a tap lasts about 50–100 ms, which release-triggered input adds as lag.
  - Ignore taps on a game-over screen for about 0.4 s so the last in-game tap cannot hit Retry.
  - Put per-frame squash tweens on a child with physics_interpolation_mode OFF so they are not interpolated twice.
  - Template haptic pulses are 15 ms for light feedback and 60 ms for strong, with a 15 ms audio output latency target.
  - Measure with adb shell dumpsys SurfaceFlinger --timestats -enable and -dump and read the present-to-present histogram.
- **Trade-off:** Higher tick rate and Vulkan pacing cost CPU and a longer first launch, and uncapped 120 Hz drains battery faster on heavier games.
- **Options:** `res_godot_mobile_template`
- **Sources:** [1](https://github.com/AlparslanSemiz/godot-mobile-template/blob/main/FEEL.md) [2](https://developer.android.com/topic/performance/issues/slow-session)

#### Mobile performance collapses after several minutes (`ch_mobile_thermal_budget`)
- **Symptom:** The game runs well at first, then throttles or locks to a lower FPS as the phone heats up.
- **Fix:** Watch thermal headroom and reduce resolution, effects or frame rate gradually before the OS throttles.
- **Concrete settings & micro-insights:**
  - Android getThermalHeadroom runs from 0.0 to 1.0, where 1.0 is SEVERE; it forecasts a chosen number of seconds ahead.
  - NaN usually means it was polled more than once every 10 seconds or the device lacks support. Some devices always report THERMAL_STATUS_NONE.
  - Unity 6.5+ on iOS caps at 30 FPS in Serious and 15 FPS in Critical thermal state by default; in Unity 6.3 an unexplained iOS 30 FPS lock can come from Classes/UnityAppController+Thermal.mm.
  - Android vitals treats a session as slow when over 25% of frames miss the target frame time (50 ms for 20 FPS, 34 ms for 30 FPS).
- **Trade-off:** Sustained smoothness and battery vs. lower peak fidelity.
- **Sources:** [1](https://developer.android.com/games/optimize/adpf/thermal) [2](https://developer.android.com/topic/performance/issues/slow-session) [3](https://docs.unity.com/engine/6000.5/script-reference/unityeditor/playersettings/adjustiosfpsusingthermalstate) [4](https://discussions.unity.com/t/solution-workaround-ios-locked-at-30-fps-after-upgrading-from-unity-2022-3-lts-to-unity-6-3-lts/1731379)

#### Large mobile game download (`ch_mobile_asset_delivery`)
- **Symptom:** The install is too big or later content bloats the first download.
- **Fix:** Keep only the first playable content in the base or install-time pack and move the rest to fast-follow or on-demand packs (Android Play Asset Delivery) or Managed Background Assets (iOS 26+).
- **Concrete settings & micro-insights:**
  - Install-time packs need at least twice their size in free space to install or update.
  - After an app update, previously downloaded fast-follow or on-demand packs can briefly be invalid, so show an 'update in progress' state.
  - Apple-hosted Background Assets need iOS 26+; localized packs need iOS 27+.
- **Trade-off:** Smaller first install vs. download states, offline gaps and extra packaging.
- **Sources:** [1](https://developer.android.com/guide/playcore/asset-delivery) [2](https://developer.apple.com/help/app-store-connect/manage-asset-packs/overview-of-apple-hosted-asset-packs)

#### App Store rejection before launch (`ch_ios_review_preflight`)
- **Symptom:** An iOS game is rejected or flagged during upload.
- **Fix:** Run a preflight for completeness (2.1), distinctness (4.3, 4.2.6), accounts and privacy (5.1.1), in-app purchases (3.1.1) and the privacy manifest.
- **Concrete settings & micro-insights:**
  - 4.3: do not ship many bundle IDs of the same game or an indistinguishable reskin; 4.2.6 allows template apps only when the content provider submits them.
  - 2.1(a): remove placeholders and supply a demo account if login is needed.
  - 5.1.1: link the privacy policy inside the app, do not force login without need, and offer in-app account deletion.
  - 3.1.1: provide Restore Purchases and disclose loot-box odds before purchase.
  - PrivacyInfo.xcprivacy must declare required-reason APIs (UserDefaults, file timestamps, boot time such as mach_absolute_time, disk space); missing is ITMS-91053, invalid reason ITMS-91055.
- **Trade-off:** Template speed vs. the risk that near-identical template games are treated as spam.
- **Sources:** [1](https://developer.apple.com/app-store/review/guidelines/) [2](https://developer.apple.com/documentation/technotes/tn3181-debugging-invalid-privacy-manifest)

#### Google Play production access denied after closed testing (`ch_play_closed_testing`)
- **Symptom:** Personal developer accounts are told to keep testing.
- **Fix:** Recruit testers who will actually play, give them tasks and a feedback channel, ship fixes during the test, and keep a log to summarize in the production application.
- **Concrete settings & micro-insights:**
  - At least 12 testers must be opted in continuously for 14 days; leaving and rejoining resets that tester's count.
  - Insufficient tester engagement can require continued testing.
- **Trade-off:** Recruiting beyond the minimum costs coordination but protects against dropouts.
- **Sources:** [1](https://support.google.com/googleplay/android-developer/answer/14151465)

#### First-encounter hitching from shader / pipeline compilation (`ch_pipeline_stutter`)
- **Symptom:** The game hitches the first time an effect, material or level appears.
- **Fix:** Create pipelines before gameplay: precompile or warm up at load, and persist any driver cache between runs.
- **Concrete settings & micro-insights:**
  - Godot 4.4+ precompiles through ubershaders. Attach a hidden invisible instance of dynamic effects so they are registered at load.
  - Godot's Canvas (2D) pipelines are not precompiled. Watch the Draw monitor for gameplay-time hitches.
  - Godot Compatibility needs content shown in the view frustum for one frame during loading.
  - The Godot 4.5 shader baker stores an intermediate format that helps startup on D3D12/Metal but does not remove runtime pipeline compilation.
  - Vulkan: use one VkPipelineCache and save it to disk; Khronos measured re-creation at 24.4 ms with a cache vs 50.4 ms without.
  - On tilers use LOAD_OP_CLEAR instead of vkCmdClear*Image and cache descriptor sets.
  - Metal 3: build GPU binaries offline from a JSON pipeline script into an MTLBinaryArchive; Metal -Os reduces size.
- **Trade-off:** Longer load or build time and larger caches vs. smooth first encounters.
- **Sources:** [1](https://docs.godotengine.org/en/stable/tutorials/performance/pipeline_compilations.html) [2](https://developer.samsung.com/galaxy-gamedev/resources/articles/usage.html) [3](https://github.khronos.org/Khronos-Site/samples/latest/samples/performance/pipeline_cache/README.html) [4](https://developer.apple.com/videos/play/wwdc2022/10102/)

#### Match-3 input and board generation (`ch_match3_board_feel`)
- **Symptom:** Swaps feel fiddly, the opening board clears itself, or the board has no moves.
- **Fix:** Use a swipe threshold relative to cell size, lock input during resolution, animate invalid swaps back, generate boards without initial matches and reshuffle dead boards.
- **Concrete settings & micro-insights:**
  - Kenney Match-3 kit: swipe threshold 32 px on a 68 px cell (about half a cell), 0.3 s swap.
  - Invalid swaps revert with a pitch 2 sound; successive combo clears raise pitch by 0.1.
  - The kit's simple random fill has no guard, so add an initial no-match fill and a no-valid-move reshuffle before shipping.
- **Trade-off:** Longer lockouts read clearly but frustrate fast players; allow queued or parallel moves in advanced designs.
- **Options:** `res_kenney_match3_kit`
- **Sources:** [1](https://github.com/KenneyNL/Starter-Kit-Match-3)

#### Touch controls feel unresponsive (`ch_haptic_touch_feedback`)
- **Symptom:** Taps register late or the screen feels dead on mobile.
- **Fix:** Trigger on press rather than release and pair each tap with an immediate visual, sound or short haptic.
- **Concrete settings & micro-insights:**
  - A tap lasts about 50–100 ms, so waiting for release adds that much delay.
  - Short haptic pulses of about 15 ms on press and 60 ms on failure worked in the audited template.
  - Guard post-run menus against input for about 0.4 s.
- **Trade-off:** Press-triggered input cannot easily be cancelled by sliding off, so keep release-triggered input for destructive actions.
- **Options:** `res_godot_mobile_template`
- **Sources:** [1](https://github.com/AlparslanSemiz/godot-mobile-template/blob/main/FEEL.md)

---

## 6. Verified Open-Source Mobile Tools & Kits (Protocol 20 Audited)

All resources below were cloned read-only and verified directly against their root license files and `vulnscout-defense/audit_skills.py` (December 28, 2026):

| Resource | Verified Repo & Commit | License | Security Verdict | Role & Best Fit |
| --- | --- | --- | --- | --- |
| **Virtual-Joystick-Godot** | [github.com/MarcoFazioRandom/Virtual-Joystick-Godot](https://github.com/MarcoFazioRandom/Virtual-Joystick-Godot) (`b90891e`, 2025-01-19) | **MIT** (`LICENSE`) | **Clean** (0 findings) | Plug-and-play Godot 4 touch virtual joystick (fixed or dynamic origin, deadzone, 2D & 3D input actions). |
| **Capacitor** | [github.com/ionic-team/capacitor](https://github.com/ionic-team/capacitor) (`0297b37`, 2026-12-28) | **MIT** (`LICENSE`) | **Clean** (docs/bridge `CapacitorCookies` false positives + standard `gradlew.bat`; 0 hooks/injection) | Wraps WebGL/HTML5 games (KAPLAY, Phaser, PixiJS, Three.js) into native iOS (`.ipa`) and Android (`.aab`) apps with haptics, status bar, and storage plugins. |
| **Flame Engine** | [github.com/flame-engine/flame](https://github.com/flame-engine/flame) (`739144e`, 2026-12-28) | **MIT** (`LICENSE`) | **Clean** (1 false-positive `doc/_sphinx/make.bat`; 0 hooks/injection) | Modular Flutter/Dart 2D mobile game engine with component system, collision detection, Forge2D physics, and crisp Flutter UI overlays. |
| **libGDX** | [github.com/libgdx/libgdx](https://github.com/libgdx/libgdx) (`75732cf`, 2026-12-27) | **Apache-2.0** (`LICENSE`) | **Clean** (1 false-positive `gradlew.bat`; 0 hooks/injection) | Mature cross-platform Java/Kotlin 2D/3D game framework with tiny Android builds and iOS/desktop/HTML5 targets. |
| **VkQuality** | [`android/vkquality`](https://github.com/android/vkquality) (`2642a0d`, 2026-05-27) | **Apache-2.0** | Clean (Gradle wrapper finding is expected) | Native or Unity Android titles with both renderers; little value for single-API or very simple games. |
| **Godot Mobile Template** | [`AlparslanSemiz/godot-mobile-template`](https://github.com/AlparslanSemiz/godot-mobile-template) (`b50eb91`, 2026-11-16) | **MIT (bundled add-ons MIT)** | Caveated: bundles prebuilt AdMob and billing binaries and a patched AdMob downloader; keep ads off or strip addons/admob | One-tap 2D mobile games that need measured pacing settings; not a fit for heavy 3D titles. |
| **Godot Play Game Services** | [`godot-sdk-integrations/godot-play-game-services`](https://github.com/godot-sdk-integrations/godot-play-game-services) (`0563b54`, 2026-11-21) | **MIT** | Clean with care: checked-in .aar has matching source; prefer an official release or rebuild with Gradle | Android Play Games features; requires matching signing certificates, a custom Gradle build and no iOS counterpart. |
| **Starter Kit Match-3** | [`KenneyNL/Starter-Kit-Match-3`](https://github.com/KenneyNL/Starter-Kit-Match-3) (`4ddb3d2`, 2026-08-22) | **MIT (code); CC0 (assets)** | Clean | Fast prototype for a puzzle loop; add no-initial-match generation and reshuffles. |

---

## 7. Cross-References
- **Engine Playbooks:** [Godot 4.8](../godot/PLAYBOOK.md) · [WebGL](../webgl/PLAYBOOK.md) · [Unity 6](../unity/PLAYBOOK.md) · [PC Gaming](../pc/PLAYBOOK.md)
- **Shared Publishing & Compliance:** [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [D15 — Safety, Compliance & Licensing](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md) · [D16 — Publishing, Marketing & LiveOps](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md)

## Wave 2 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` or `failure_mode` node in `ontology/shards/`.

#### Sound effects lag behind taps and hits on phones (`ch_mobile_audio_latency`)
- **Symptom:** Sound effects arrive noticeably after the visual on Android or iOS, so hits and taps feel disconnected.
- **Fix:** Configure the platform audio path for low latency and verify it: Oboe/AAudio low-latency exclusive output at the device's native rate with a double-burst buffer, and on iOS a short preferred I/O buffer duration set before the session is activated.
- **Concrete settings & micro-insights:**
  - Android OboeTester round-trip (input-to-output) latency with every recommendation followed: 20 ms. Without low-latency performance mode: 205 ms. Requesting 44100 Hz through AAudio instead of the native rate: 160 ms (23 ms if Oboe does the sample-rate conversion). Shared instead of exclusive: 26 ms. Blocking writes on a non-MMAP device: 62 ms. Buffer set to maximum: 53 ms.
  - Android checklist: Oboe (AAudio on Android 8.1 / API 27+, OpenSL ES below), PerformanceMode::LowLatency, SharingMode::Exclusive (may be refused), leave the sample rate unset (almost always 48000 Hz), Usage::Game (matters especially on Bluetooth headsets), a data callback, and no allocation, file/network I/O, mutex waits or sleeps inside it. Oboe defaults the buffer to two bursts; with raw AAudio set it yourself to 2 x getFramesPerBurst() and watch getXRunCount() for underruns.
  - iOS: the default hardware I/O buffer duration is about 0.02 s at 44.1 kHz; Apple's low-latency example requests 0.005 s. Preferences are only requests: set category, preferred sample rate and preferred I/O buffer duration before activating the session, then read back ioBufferDuration and sampleRate to confirm.
  - iOS caveat: when sessions compete, non-mixable sessions win, so a session using the Ambient category or MixWithOthers is unlikely to get its preferred hardware settings.
  - iOS silent switch: the default audio session is silenced by the Ring/Silent switch and when the device locks, and it stops other apps' background audio. Pick the category deliberately (Ambient respects the silent switch and mixes; Playback ignores the silent switch).
- **Trade-off:** Smaller buffers cut latency but raise underrun/glitch risk and CPU wakeups; exclusive mode and non-mixable sessions can take audio focus from other apps.
- **Sources:** [1](https://developer.android.com/games/sdk/oboe/low-latency-audio) [2](https://source.android.com/docs/core/audio/latency/app) [3](https://developer.apple.com/library/archive/documentation/Audio/Conceptual/AudioSessionProgrammingGuide/OptimizingForDeviceHardware/OptimizingForDeviceHardware.html) [4](https://developer.apple.com/library/content/documentation/Audio/Conceptual/AudioSessionProgrammingGuide/AudioSessionBasics/AudioSessionBasics.html)

#### HUD or buttons hidden by notches, cutouts or system bars (`ch_mobile_cutout_safe_area`)
- **Symptom:** On notched phones, especially in landscape, buttons or HUD elements sit under the cutout or the game is letterboxed, and the behaviour changes after a target SDK upgrade.
- **Fix:** Let backgrounds extend edge to edge, but place interactive HUD inside the safe area from the platform insets, and recompute on rotation, resize and fold.
- **Concrete settings & micro-insights:**
  - Android layoutInDisplayCutoutMode: DEFAULT lets content enter the cutout only when it is inside a system bar, otherwise content may be letterboxed in landscape; SHORT_EDGES renders into the cutout in both orientations; NEVER avoids it.
  - For apps targeting SDK 35, DEFAULT, SHORT_EDGES and NEVER are interpreted as ALWAYS for non-floating windows, and on Android 15 ALWAYS is the only allowed mode for non-floating windows. So after targeting SDK 35, content goes edge to edge and the game must apply insets itself.
  - Existing mobile playbook guidance: use DisplayServer.get_display_safe_area() in Godot, Screen.safeArea in Unity, env(safe-area-inset-*) on Web/Capacitor; keep pause, health and joysticks out of the Dynamic Island and home-indicator areas.
  - Check both orientations: a cutout on the top edge in portrait moves to a side edge in landscape.
- **Trade-off:** Edge-to-edge looks immersive but requires correct inset handling; letterboxing is safe but wastes screen and can look dated.
- **Sources:** [1](https://developer.android.com/guide/topics/display-cutout)

**Nearby solutions (Protocol 25):** if a technical fix is missing or fails, follow [Nearby-Solution Reasoning](../../playbooks/nearby-solution-reasoning.md): look for transferable mechanisms in nearby nodes, including other engines, test the adaptation, and record its `insight_trace`.

**Platform rules (Protocol 26):** at project start and before publishing or updating, read the live rules of each target platform ([platform rules précis](../../textbook/platform-rules/README.md) is a guide only; live rules win) and have an independent compliance-checker agent complete the [compliance report](../../textbook/platform-rules/COMPLIANCE_REPORT_TEMPLATE.md). That checker is blinded and uses an alternate route ([Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md)).

## Wave 48 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A libGDX iOS game keeps wrong safe area insets because resize() is not called when only the insets change](../../textbook/domains/D01-creator-intent-and-onboarding.md):** `ch_libgdx_ios_resize_not_called_when_only_safe_area_insets_change` ([D01 shard](../../ontology/shards/D01.jsonl)). Update libGDX to a release with the fix (PR #7880), which also fixes a float precision issue where insets were cast to integers before scaling. On older versions, re-read the safe area insets yourself after layout changes. Self-check: Run the SafeAreaInsetsTest on an iOS device, rotate it or change the layout so insets change without a size change, and check the reported insets and UI placement.

## Wave 50 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A Cocos Creator Android or Google Play build fails on macOS or Linux because gradlew cannot run](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_cocos_android_build_fails_gradlew_permission_denied` ([D04 shard](../../ontology/shards/D04.jsonl)). Use the Cocos Creator engine v3.8.9 branch with commit 4e766e3 (PR #19216, 2026-08-26) or later, which sets gradlew to 755 for the Android and Google Play platforms. As a workaround, run chmod +x on gradlew in the generated project. Self-check: On macOS or Linux, build an Android project and a Google Play project from a clean generated folder.
- **[A Cocos Creator Google Play build fails because the minimum SDK version is too low](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_cocos_google_play_build_min_sdk_too_low_for_oss_licenses` ([D04 shard](../../ontology/shards/D04.jsonl)). Use the Cocos Creator engine v3.8.9 branch with commit 2da37ed (PR #19215, 2026-08-26) or later, which sets PROP_MIN_SDK_VERSION to 24 in the Google Play template. In an existing project, raise PROP_MIN_SDK_VERSION to 24 in gradle.properties, and check that dropping support for Android API 21 to 23 is acceptable. Self-check: Build the project for Google Play from a clean generated folder and install it on a device or emulator.

## Wave 53 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A Cocos Creator iOS build made with Xcode 27 is killed at launch on iOS 27](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_cocos53_ios27_launch_killed_without_scene_lifecycle` ([D04 shard](../../ontology/shards/D04.jsonl)). **Consider but test.** The fix is in the cocos4 line: pull request #434 added a SceneDelegate, the scene manifest and window-scene orientation handling, and is included from 4.0.0-beta.4. The v3.8.9 branch template still has no scene manifest. For a 3.8 project that cannot move yet, a reporter's workaround adds the manifest and a scene delegate by hand and reads orientation from the window scene; treat that workaround as consider but test. Self-check: Build the iOS game with Xcode 27, run it on an iOS 27 device and simulator and on an iOS 26 device, and check launch, rotation, touch, background and resume.
- **[A Cocos Creator Color constant used as a property default is overwritten when a prefab loads](../../textbook/domains/D01-creator-intent-and-onboarding.md):** `ch_cocos53_frozen_color_constant_overwritten_by_property_default` ([D01 shard](../../ontology/shards/D01.jsonl)). **Consider but test.** Give each property its own copy, for example Color.WHITE.clone(), as suggested in the issue discussion. The v3.8.9 branch still writes into the existing object, so do not rely on the constant being protected. Self-check: Load a prefab whose saved Color property differs from the constant default, then read the constant and compare it with its original value.
- **[A Cocos Creator 2D particle with a long lifetime never changes from its start color to its end color](../../textbook/domains/D10-vfx-audio-and-game-feel.md):** `ch_cocos53_particle2d_long_lifetime_color_never_changes` ([D10 shard](../../ontology/shards/D10.jsonl)). **Consider but test.** No released fix was found: pull request #19142, which stores the change with more precision, is still open. Until a fix ships, keep lifetimes short enough that the color changes by at least one step per frame, split the effect into shorter particles, or drive the color from game code. Treat these as consider but test. Self-check: Run a 2D particle system with white start color, red end color and a 32 second lifetime, and sample particle colors over time.
- **[A Cocos Creator Layout does not rearrange when a child node's scale changes](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_cocos53_layout_ignores_child_scale_change` ([D03 shard](../../ontology/shards/D03.jsonl)). Use a Cocos Creator engine build from the v3.8.9 branch that contains commit 68818ea, or call the layout update yourself after scaling a child. The fix is not in the 3.8.8 release. Self-check: Scale a child inside a Layout with affected-by-scale enabled, without moving it, and check the positions of the other children.
- **[A Cocos Creator Slider sets the wrong progress when its anchor is not centered](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_cocos53_slider_progress_wrong_with_other_anchors` ([D03 shard](../../ontology/shards/D03.jsonl)). Use a Cocos Creator engine build from the v3.8.9 branch that contains commit dbd3c43, or keep the slider anchor centered. The fix is not in the 3.8.8 release. Self-check: Set the slider anchor to several values, drag to the start, middle and end, and compare progress with the touch position.
- **[Cocos Creator Vec3.equals gives different answers from Vec2 and Vec4 equals for large coordinates](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_cocos53_vec3_equals_differs_from_vec2_and_vec4` ([D14 shard](../../ontology/shards/D14.jsonl)). Use a Cocos Creator engine build from the v3.8.9 branch that contains commit e91c978, where the instance equals calls the static relative check. On 3.8.8, use Vec3.equals(a, b) for comparisons that must match the other vector types. Self-check: Compare large Vec3 values that differ slightly, with the instance method and the static method, and compare with Vec2 and Vec4.
- **[A Cocos Creator 3D particle system does not play when the frame rate is low](../../textbook/domains/D10-vfx-audio-and-game-feel.md):** `ch_cocos53_particle_system_does_not_play_at_low_fps` ([D10 shard](../../ontology/shards/D10.jsonl)). Use Cocos Creator 3.8.8 or later, which contains commit 8c944a9. The emitter now stops only when the time is more than one frame past the end, and bursts run during the active period or when looping. Self-check: Run the effect with the frame rate limited to a low value, such as 10 frames per second, and count emitted particles and bursts.
- **[A Cocos Creator sprite's alpha does not change on native platforms](../../textbook/domains/D10-vfx-audio-and-game-feel.md):** `ch_cocos53_native_sprite_alpha_does_not_change` ([D10 shard](../../ontology/shards/D10.jsonl)). Use Cocos Creator 3.8.8 or later, which contains commit 0726f9b. Self-check: Fade a sprite in a native build and in the web build, and compare screenshots.
- **[Cocos Creator does not display every tilemap when several are rendered](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_cocos53_multiple_tilemaps_not_displayed` ([D03 shard](../../ontology/shards/D03.jsonl)). Use Cocos Creator 3.8.8 or later, which contains commit d5053e9. The index offset is computed from the vertex id. Self-check: Show two or more tilemaps in one scene and compare with each tilemap shown alone.
- **[A Cocos Creator tilemap shows shifted textures after the window is resized](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_cocos53_tilemap_texture_offset_after_resize` ([D03 shard](../../ontology/shards/D03.jsonl)). Use Cocos Creator 3.8.8 or later, which contains commit e20e7cd. The layer listens for canvas and window resize and marks its render data for update. Self-check: Resize the window and rotate the device several times while a tilemap is visible, and compare tiles with the original view.
- **[A Cocos Creator native game crashes on iOS when a download task resumes](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_cocos53_ios_crash_when_resuming_download` ([D04 shard](../../ontology/shards/D04.jsonl)). Use a Cocos Creator engine build from the v3.8.9 branch that contains commit 4fb8db6, which tracks waiting tasks in a list and counts running tasks. The fix is not in the 3.8.8 release. Self-check: On an iOS device, download many files at once with the concurrency limit lower than the number of files, and repeat.
- **[Cocos Creator keeps image assets alive because texture dependency references are not balanced](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_cocos53_texture_image_dependency_refs_not_balanced` ([D14 shard](../../ontology/shards/D14.jsonl)). Use a Cocos Creator engine build from the v3.8.9 branch that contains pull request #19226. Every matching dependency entry is now removed and released. Self-check: Load and release textures that share images many times, with image cache cleanup enabled, and track image reference counts.
- **[A Cocos Creator mesh made with createMesh is wrong when it has custom attributes or more than 65535 vertices](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_cocos53_create_mesh_custom_attribute_stride_and_large_indices` ([D04 shard](../../ontology/shards/D04.jsonl)). Use a Cocos Creator engine build from the v3.8.9 branch that contains pull request #19224. It fixes the custom attribute stride and uses 32-bit indices when an index is above 65535. Self-check: Create a mesh with custom attributes and a mesh with more than 65535 vertices, and compare them with the same meshes loaded from assets.
- **[A Cocos Creator SkinnedMeshBatchRenderer fails when reading or setting its mesh or skeleton](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_cocos53_skinned_mesh_batch_renderer_accessor_recursion` ([D14 shard](../../ontology/shards/D14.jsonl)). Use a Cocos Creator engine build from the v3.8.9 branch that contains pull request #19230. The accessors now call the base class accessors directly. Self-check: Read and set mesh and skeleton on a SkinnedMeshBatchRenderer and check the result.
- **[A Cocos Creator texture loses its image on native platforms after initDefault](../../textbook/domains/D01-creator-intent-and-onboarding.md):** `ch_cocos53_native_texture_init_default_loses_image` ([D01 shard](../../ontology/shards/D01.jsonl)). Use a Cocos Creator engine build from the v3.8.9 branch that contains commit e09b9b9. The fix is not in the 3.8.8 release. Self-check: On a native build, call initDefault on a texture and then read its image.
- **[A SpriteKit light does not light sprites because the sprite lighting mask defaults to zero](../../textbook/domains/D10-vfx-audio-and-game-feel.md):** `ch_ios53_spritekit_light_does_not_light_sprite_by_default` ([D10 shard](../../ontology/shards/D10.jsonl)). Set lightingBitMask on each sprite that should be lit to a value that shares a bit with the light's categoryBitMask. Self-check: Add a light and a sprite, leave the sprite lighting mask at its default, then set it to match the light, and compare screenshots.
- **[SpriteKit never reports contacts because the contact test mask defaults to zero](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_ios53_spritekit_contact_callback_missing_default_mask` ([D03 shard](../../ontology/shards/D03.jsonl)). Set contactTestBitMask on the bodies whose contacts the game handles, to the categories it cares about. Self-check: Move two bodies into contact with default masks, then set the contact test mask, and log delegate calls.
- **[SpriteKit playSoundFileNamed is not suitable for background music](../../textbook/domains/D10-vfx-audio-and-game-feel.md):** `ch_ios53_spritekit_playsound_not_for_music` ([D10 shard](../../ontology/shards/D10.jsonl)). Play short sound effects with playSoundFileNamed, and play music with AVAudioPlayer or another audio player that supports pause, volume and looping. Self-check: Start music with the chosen music player, pause, change volume and loop it, and check each control works.

## Wave 54 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Registering a Godot OpenXR composition layer twice leaves a dangling pointer on free](../../textbook/domains/D18-vr-xr-and-active-play.md):** `ch_godot54_openxr_double_composition_layer_dangling_ptr` ([D18 shard](../../ontology/shards/D18.jsonl)). Ensure each OpenXRCompositionLayer is registered only once on Godot 4.8-stable and earlier. Pull request #125548 (merged 2026-12-11 on master, targeting 4.9, not in 4.8-stable) makes composition layer registration idempotent. Self-check: Register an OpenXRCompositionLayer twice, unregister and free it, then advance several XR frames under AddressSanitizer or a debug build.
- **[Godot XRHandTracker.get_hand_joint_flags() returns garbage bits before first hand track](../../textbook/domains/D18-vr-xr-and-active-play.md):** `ch_godot54_xr_hand_tracker_uninitialized_joint_flags` ([D18 shard](../../ontology/shards/D18.jsonl)). Update to Godot 4.8-stable or later, which includes pull request #125564 zero-initializing hand_joint_flags. On older builds, gate joint reads on has_tracking_data before inspecting joint flags. Self-check: Query XRHandTracker.get_hand_joint_flags() on startup before either hand enters the headset cameras.
- **[Godot OpenXR chains eye-tracked foveation struct on Vulkan even when the extension is disabled](../../textbook/domains/D18-vr-xr-and-active-play.md):** `ch_godot54_openxr_eye_tracked_foveation_chained_without_ext` ([D18 shard](../../ontology/shards/D18.jsonl)). Update to Godot 4.8-stable or later, which includes pull request #125556 so the properties struct is chained only when XR_META_foveation_eye_tracked is enabled. Self-check: Launch a Vulkan OpenXR project with xr/openxr/foveation_eye_tracked disabled and OpenXR validation layers enabled.
- **[Failing OpenXR frame-loop calls flood Godot logs at 72 to 120 lines per second](../../textbook/domains/D18-vr-xr-and-active-play.md):** `ch_godot54_openxr_frame_loop_errors_log_spam` ([D18 shard](../../ontology/shards/D18.jsonl)). Update to Godot 4.8-stable or later, which includes pull request #125557 to stop repeating identical frame-loop errors every frame. Self-check: Force an OpenXR session interruption or runtime error and capture logcat/stdout for 5 seconds.
- **[Godot OpenXR spatial container teardown aborts partway through on an intermediate error](../../textbook/domains/D18-vr-xr-and-active-play.md):** `ch_godot54_openxr_spatial_container_partial_destroy_leak` ([D18 shard](../../ontology/shards/D18.jsonl)). Update to Godot 4.8-stable or later, which includes pull request #125615 so spatial container teardown logs errors and continues destroying remaining resources. Self-check: Inspect OpenXRSpatialContainerExtension destruction paths or simulate an intermediate teardown error during XR session shutdown.
- **[Godot OpenXR hand tracking checks velocity validity bits against locationFlags](../../textbook/domains/D18-vr-xr-and-active-play.md):** `ch_godot54_openxr_hand_joint_velocity_checks_location_flags` ([D18 shard](../../ontology/shards/D18.jsonl)). Update to Godot 4.8-stable or later, which includes pull request #125563 checking velocity.velocityFlags instead of location.locationFlags. Self-check: Run on a runtime or mock where locationFlags are valid but velocityFlags are 0, and read XRHandTracker joint velocity validity flags.
- **[Godot Android XR editor or app breaks when transitioning from Full Space to Home Space](../../textbook/domains/D18-vr-xr-and-active-play.md):** `ch_godot54_android_xr_fsm_to_hsm_transition_issue` ([D18 shard](../../ontology/shards/D18.jsonl)). Update to Godot 4.8-stable or later, which includes pull request #125274 fixing the FSM-to-HSM transition on Android XR. Self-check: Launch on Android XR in Full Space Mode, switch to Home Space Mode, then switch back to Full Space Mode.
- **[PlayCanvas WebGL AR camera access (XrView.textureColor) is blank on the first frame or leaks into other draws](../../textbook/domains/D18-vr-xr-and-active-play.md):** `ch_playcanvas54_webgl_xr_camera_image_missing_first_frame` ([D18 shard](../../ontology/shards/D18.jsonl)). Update to PlayCanvas v2.25.0 or later, which includes pull request #10386 copying the camera image from the first frame and restoring WebGL state cleanly. Self-check: Start an AR camera-access session on WebGL (Android Chrome) and inspect frame 1 and subsequent scene draws.
- **[PlayCanvas WebGL XrView.textureDepth stays blank because CPU depth uploads fail against its 4x4 texture](../../textbook/domains/D18-vr-xr-and-active-play.md):** `ch_playcanvas54_webgl_xr_cpu_depth_texture_upload_fails_4x4` ([D18 shard](../../ontology/shards/D18.jsonl)). Update to PlayCanvas v2.25.0 or later, which includes pull request #10376 reallocating XrView's depth texture whenever CPU depth dimensions change. Self-check: Run a WebXR depth-sensing session on a WebGL phone providing CPU depth and verify XrView.textureDepth dimensions and non-zero depth values.
- **[Unity NGO late-joining client desyncs when joining while the server is still loading a slow scene](../../textbook/domains/D12-multiplayer-netcode-and-persistence.md):** `ch_unity_ngo54_late_join_during_slow_scene_load_desync` ([D12 shard](../../ontology/shards/D12.jsonl)). On Unity NGO 3.3.0 and earlier, gate or delay client connection approval until the active scene load finishes. Pull request #4284 (merged 2026-12-30 on develop-3.x.x, after ngo/3.3.0, unreleased) fixes synchronizing scenes that are not fully loaded. Self-check: Start an async load of a heavy scene on the server and connect a client mid-load; verify scene objects and NetworkVariables after load completes.
- **[Unity NGO late time-sync packet steps client NetworkTime backward and stalls NetworkTransform](../../textbook/domains/D12-multiplayer-netcode-and-persistence.md):** `ch_unity_ngo54_late_time_sync_steps_client_time_backward` ([D12 shard](../../ontology/shards/D12.jsonl)). On Unity NGO 2.14.0 and earlier, monitor jitter/time-sync deltas and avoid resetting timestamps backward. Pull request #4263 (back-port of #4262, merged 2026-12-29 on develop-2.0.0, after v2.14.0, unreleased) prevents late time syncs from stepping client time backward and keeps NetworkTransform sending if time steps back. Self-check: Inject packet delay/reordering on a client-server test with moving NetworkTransforms and observe NetworkTime monotonicity and transform update continuity.
- **[Unity NGO NetworkTransform with HalfFloatPrecision and UnreliableDeltas snaps 2 m off for up to 1 second](../../textbook/domains/D12-multiplayer-netcode-and-persistence.md):** `ch_unity_ngo54_half_float_unreliable_delta_two_meter_offset` ([D12 shard](../../ontology/shards/D12.jsonl)). On Unity NGO 2.14.0 and earlier, disable either UseHalfFloatPrecision or UseUnreliableDeltas on fast-moving objects where 2 m pops are unacceptable. Pull request #4251 (merged 2026-12-29 on develop-2.0.0, after v2.14.0, unreleased) applies the base of a late half-float base sync. Self-check: Enable UseHalfFloatPrecision and UseUnreliableDeltas on a fast-moving NetworkTransform under simulated packet reordering and measure max position error on non-authority clients.
- **[Unity NGO NetworkTransformEditor errors when NetworkTransform is on a child of NetworkObject](../../textbook/domains/D12-multiplayer-netcode-and-persistence.md):** `ch_unity_ngo54_nested_networktransform_editor_assumption` ([D12 shard](../../ontology/shards/D12.jsonl)). Update to Unity NGO 3.3.0 (ngo/3.3.0) or later, which includes pull request #4261 unifying nested NetworkTransform support in the inspector. Self-check: Place a NetworkObject on a parent GameObject and a NetworkTransform on a child GameObject, then inspect the child in the Unity Editor.
- **[Reusing a Godot WebSocketPeer after close corrupts the next message with stale pending_message state](../../textbook/domains/D12-multiplayer-netcode-and-persistence.md):** `ch_godot54_websocket_peer_reused_keeps_pending_message` ([D12 shard](../../ontology/shards/D12.jsonl)). Update to Godot 4.8-stable or later, which includes pull request #125237 resetting pending_message inside _clear(). On older builds, instantiate a fresh WebSocketPeer on every reconnect. Self-check: Close a WebSocketPeer mid-message, immediately reuse the same instance to connect again, and exchange framed messages.
- **[Godot ENetMultiplayerPeer.create_server() passes max_channels as incoming bandwidth](../../textbook/domains/D12-multiplayer-netcode-and-persistence.md):** `ch_godot54_enet_create_server_channel_count_as_bandwidth` ([D12 shard](../../ontology/shards/D12.jsonl)). Update to Godot 4.8-stable or later, which includes pull request #124620 fixing the argument order in create_server(). Self-check: Create an ENet server with max_channels=4 and default/unlimited bandwidth (0), connect a client, and stream >10 KB/s.
- **[Godot WebRTC ignores maxPacketLifeTime configuration because of a lowercase 't' typo](../../textbook/domains/D12-multiplayer-netcode-and-persistence.md):** `ch_godot54_webrtc_maxpacketlifetime_casing_typo` ([D12 shard](../../ontology/shards/D12.jsonl)). Update to Godot 4.8-stable or later, which includes pull request #124397 correcting the key to 'maxPacketLifeTime' across implementation and docs. Self-check: Create a WebRTC data channel with maxPacketLifeTime set to 100 ms and inspect the negotiated RTCDataChannel.maxPacketLifeTime.
- **[Godot Crypto mbedTLS wrappers trigger undefined behavior on unsanitized inputs](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_godot54_mbedtls_sanitize_crypto_arguments_ub` ([D15 shard](../../ontology/shards/D15.jsonl)). Validate key sizes, non-empty buffers, and inputs before calling Crypto APIs on Godot 4.8-stable and earlier. Pull request #126287 (merged 2026-12-11 on master, targeting 4.9, not in 4.8-stable) sanitizes mbedTLS arguments and adds crypto tests. Self-check: Call Crypto sign, verify, encrypt, and decrypt helpers with empty PackedByteArrays and invalid key lengths in a test suite.
- **[Godot TLSv1.3 connections fail during poll or handshake when the server sends a NewSessionTicket](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_godot54_mbedtls_tls13_session_ticket_poll_failure` ([D15 shard](../../ontology/shards/D15.jsonl)). Update to Godot 4.8-stable or later, which includes pull request #121770 ignoring TLSv1.3 session tickets during poll and handshake. Self-check: Connect StreamPeerTLS to a TLS 1.3 server that emits NewSessionTicket frames post-handshake and call poll() repeatedly.
- **[Godot X509Certificate.save_to_string() fails or logs an invalid-character error from a trailing NUL byte](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_godot54_x509_save_to_string_trailing_nul_error` ([D15 shard](../../ontology/shards/D15.jsonl)). Update to Godot 4.8-stable or later, which includes pull request #123014 stripping the trailing NUL byte before constructing the Godot String. Self-check: Generate or load an X509Certificate, call save_to_string(), and reload it with load_from_string() while checking for engine errors.
- **[Godot NavigationServer3D.map_get_closest_point_normal() returns a vector scaled by 2x triangle area](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_godot54_navserver3d_closest_point_normal_unnormalized` ([D07 shard](../../ontology/shards/D07.jsonl)). Update to Godot 4.8-stable or later, which includes pull request #119022 returning plane_normalized. On older Godot builds, call .normalized() on the returned Vector3 before using it. Self-check: Query NavigationServer3D.map_get_closest_point_normal() on a navmesh with large (>10 m) triangles and check normal.length().
- **[Godot custom 3D builds with 2D disabled cannot use NavigationMesh](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_godot54_navmesh_unavailable_when_2d_module_disabled` ([D07 shard](../../ontology/shards/D07.jsonl)). Update to Godot 4.8-stable or later, which includes pull request #124266 registering NavigationMesh even when the 2D module is disabled. Self-check: Compile a 3D export template with disable_2d=yes and load a scene containing a NavigationRegion3D and NavigationMesh.
- **[Godot TileMapLayer.changed signal is misassumed to fire on every individual cell edit](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_godot54_tilemaplayer_changed_signal_not_cell_edits` ([D07 shard](../../ontology/shards/D07.jsonl)). Follow the clarified Godot 4.8-stable documentation (pull request #123195): override _update_cells() (or explicitly trigger rebuilds after batch set_cell calls) when you need exact cell-level update hooks rather than relying loosely on changed. Self-check: Mutate cells procedurally via set_cell() on a TileMapLayer subclass implementing _update_cells() and log received coordinates.

## Wave 55 troubleshooting

Added by Wave 55 thin-coverage research (January 2, 2027).

- **[Godot OpenXR Vendors Android hybrid app detection fails when checked before verifying the hybrid app feature flag](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_openxrvendors55_hybrid_app_detection_order_android` ([D16 shard](../../ontology/shards/D16.jsonl)). Update to Godot OpenXR Vendors 5.2.1-stable or later (pull request #558), which checks for the hybrid app feature before reading xr/hybrid_app/enabled. Self-check: Export both a standard immersive APK and a hybrid APK with Godot OpenXR Vendors 5.2.1-stable and launch each on headset.
- **[Godot OpenXR Vendors omits Android eye-tracking permission when eye-tracked foveated rendering is enabled without eye-gaze interaction](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_openxrvendors55_eye_tracked_foveated_rendering_missing_permission` ([D16 shard](../../ontology/shards/D16.jsonl)). Update to Godot OpenXR Vendors 5.2.0-stable or later (verified in 5.2.1-stable, pull request #551), which automatically requests the eye-tracking permission whenever eye-tracked foveated rendering is enabled. Self-check: Enable eye-tracked foveated rendering with eye-gaze interaction disabled, export an Android APK, and inspect AndroidManifest.xml.
- **[Three.js OrbitControls leaves touch interaction state stuck after a pinch gesture when touches.ONE is null](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_threejs55_orbitcontrols_touch_state_stuck_when_one_finger_disabled` ([D11 shard](../../ontology/shards/D11.jsonl)). Update to Three.js r188 or later (pull request #34651), which resets OrbitControls state cleanly when the one-finger touch action is disabled. Self-check: Set controls.touches.ONE = null on a touch device, perform a two-finger pinch, lift one finger, then drag the remaining finger.
- **[Godot iOS and visionOS export reads ENV_APPLE_PLATFORM_PROFILE_UUID_DEBUG instead of _RELEASE for release provisioning profiles](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_godot55_ios_visionos_release_provisioning_profile_reads_debug_env` ([D16 shard](../../ontology/shards/D16.jsonl)). On Godot 4.8-stable and earlier, set application/provisioning_profile_uuid_release directly in export_presets.cfg during CI. Pull request #126548 (merged on master after 4.8-stable, unreleased) fixes the env var lookup to ENV_APPLE_PLATFORM_PROFILE_UUID_RELEASE. Self-check: Export an iOS/visionOS release IPA in CI with distinct debug and release provisioning profile UUID env vars set and inspect embedded.mobileprovision.
- **[Godot on Android resolves GDExtension library path to the temporary copy instead of the packaged source path](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_godot55_android_gdextension_uses_copied_lib_path_not_source` ([D16 shard](../../ontology/shards/D16.jsonl)). On Godot 4.8-stable and earlier, avoid deriving asset paths from the loaded GDExtension binary path on Android. Pull request #126792 (merged on master after 4.8-stable, unreleased) updates OS_Android to use the source library path for GDExtensions. Self-check: Export an Android APK with a GDExtension plugin and inspect the resolved library path logged at startup.
- **[Godot universal macOS/iOS LipO exporter crashes when an input binary's byte size is an exact multiple of the page size](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_godot55_lipo_export_crashes_when_binary_size_page_aligned` ([D16 shard](../../ontology/shards/D16.jsonl)). Update to Godot 4.8-stable or later (pull request #125595, backported to 4.7 via #125600), which handles page-aligned binary slices cleanly in LipO. Self-check: Run Godot's LipO universal binary export with a test binary padded to an exact 4096/16384-byte multiple.
- **[Bevy mobile builds on iOS and Android ignore BEVY_SETTINGS_DIR, breaking sandboxed preferences persistence](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_bevy55_mobile_ignores_bevy_settings_dir_env` ([D16 shard](../../ontology/shards/D16.jsonl)). Pull request #26303 (merged on main after Bevy v0.20.1, unreleased) honors BEVY_SETTINGS_DIR on all Unix platforms including iOS and Android so mobile launchers can point Bevy at the app sandbox directory. Self-check: Set BEVY_SETTINGS_DIR to the iOS/Android app sandbox path at startup and verify Bevy Settings writes persist across app restarts.
