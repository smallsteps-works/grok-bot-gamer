# D14 — QA, Playtesting & Verification

> **Scope:** Proving a build actually works with deterministic checks, edge-case playtest routes, and an independent fresh-context reviewer — never LLM self-grading.

## 1. Subdomains
- **Tier 0 Boot-Integrity Gate:** zero circular `require` loops, 100% waited-on remotes exist, `SpawnLocation`s only in lobby, entry scripts enabled, isolated `pcall` startup with HUD first.
- **Automated Engine Testing Split:**
  - **Roblox:** Open Cloud **Luau Execution** runs headless server tests directly from the Linux bot; **Roblox Studio MCP** runs locally on Mac/PC for live visual screenshots.
  - **Godot / WebGL / Pygame:** `GUT` / `GdUnit4`, Playwright canvas smoke, headless `pytest`.
- **Edge-Case Playtest Routes:** diagonal wall-walks, locked-goal retries, mid-carry restarts, rapid button mashing, reconnects.
- **Independent Veracity Review (Trigger E):** a fresh-context reviewer inspects the build/screenshots *before* reading builder notes, calibrated against known defects, and records a **three-way split** (machine-verified / needs human playtest / open risks).

## 2. Smart Defaults (Silent)
- The **tester** is the MVP of any studio stack — wire automated tests from Stage 2/3, never as an afterthought.
- Every bug found in human playtesting becomes one permanent deterministic check (Protocol 9).

## 3. Verified AI / Superintelligence Integrations
- **Visual Critic Loop:** `achimala/dream-loop` (MIT) pattern — target image → build → separate vision critic compares screenshot to target → iterate.
- **Headless Runners:** `bitwes/Gut` (MIT), Lune `test_boot_integrity.luau`, Open Cloud `luau-execution-sessions`, Playwright.

## 4. Failure Modes & Trade-Offs
- **LLM self-grading bias:** cured by fresh-context independent review + frozen deterministic checks.
- **Dummy-renderer CI blind spot:** always verify real rendered screenshots before telling a creator "ready to test."

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_boot_broken`, `qr_playtest_ready`, `qr_review_independently`, `qr_after_failure` (Triggers B, C, E).
- **Detailed References:** [PRN_REVIEW_ROUTING.md](../PRN_REVIEW_ROUTING.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md) · [test_boot_integrity.luau](../../engines/roblox/templates/tests/test_boot_integrity.luau)
