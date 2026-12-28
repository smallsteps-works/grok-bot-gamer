# Mobile App Game Development Playbook — iOS & Android (Phase 2)

> **Phase 2 Scope:** End-to-end native mobile game development and publishing for **iOS (App Store / TestFlight / Metal)** and **Android (Google Play / AAB / Vulkan & GLES 3.0)**, touch UX defaults, child-safety compliance, and Protocol 20-verified open-source mobile kits.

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

---

## 6. Verified Open-Source Mobile Tools & Kits (Protocol 20 Audited)

All resources below were cloned read-only and verified directly against their root license files and `vulnscout-defense/audit_skills.py` (December 28, 2026):

| Resource | Verified Repo & Commit | License | Security Verdict | Role & Best Fit |
| --- | --- | --- | --- | --- |
| **Virtual-Joystick-Godot** | [github.com/MarcoFazioRandom/Virtual-Joystick-Godot](https://github.com/MarcoFazioRandom/Virtual-Joystick-Godot) (`b90891e`, 2025-01-19) | **MIT** (`LICENSE`) | **Clean** (0 findings) | Plug-and-play Godot 4 touch virtual joystick (fixed or dynamic origin, deadzone, 2D & 3D input actions). |
| **Capacitor** | [github.com/ionic-team/capacitor](https://github.com/ionic-team/capacitor) (`0297b37`, 2026-12-28) | **MIT** (`LICENSE`) | **Clean** (docs/bridge `CapacitorCookies` false positives + standard `gradlew.bat`; 0 hooks/injection) | Wraps WebGL/HTML5 games (KAPLAY, Phaser, PixiJS, Three.js) into native iOS (`.ipa`) and Android (`.aab`) apps with haptics, status bar, and storage plugins. |
| **Flame Engine** | [github.com/flame-engine/flame](https://github.com/flame-engine/flame) (`739144e`, 2026-12-28) | **MIT** (`LICENSE`) | **Clean** (1 false-positive `doc/_sphinx/make.bat`; 0 hooks/injection) | Modular Flutter/Dart 2D mobile game engine with component system, collision detection, Forge2D physics, and crisp Flutter UI overlays. |
| **libGDX** | [github.com/libgdx/libgdx](https://github.com/libgdx/libgdx) (`75732cf`, 2026-12-27) | **Apache-2.0** (`LICENSE`) | **Clean** (1 false-positive `gradlew.bat`; 0 hooks/injection) | Mature cross-platform Java/Kotlin 2D/3D game framework with tiny Android builds and iOS/desktop/HTML5 targets. |

---

## 7. Cross-References
- **Engine Playbooks:** [Godot 4.8](../godot/PLAYBOOK.md) · [WebGL](../webgl/PLAYBOOK.md) · [Unity 6](../unity/PLAYBOOK.md) · [PC Gaming](../pc/PLAYBOOK.md)
- **Shared Publishing & Compliance:** [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [D15 — Safety, Compliance & Licensing](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md) · [D16 — Publishing, Marketing & LiveOps](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md)
