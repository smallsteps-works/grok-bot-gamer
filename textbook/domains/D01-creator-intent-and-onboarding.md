# D01 — Creator Intent & Onboarding

> **Scope:** Turning an unskilled creator's spark (or an existing game folder) into a clear, confirmed `GAME_SPEC.md` with zero jargon or overwhelm.

## 1. Subdomains
- **Fresh Start vs. Non-Destructive Drop-In:** silently inspect the workspace before asking anything.
- **Outcome-First Intake:** when a creator says *"make it like X"*, separate the surface mechanism from the fun feeling they actually want, and confirm *"So what you actually want is…"* in plain words.
- **5-Card Onboarding & Echo-Back:** one single-question card at a time (≤2 plain sentences above it), ending with a plain-English echo-back of `GAME_SPEC.md`.
- **Adaptive Facilitation & Progressive Disclosure (L0–L3):** silent creator-mode detection, 3 human-native goal signals, live up-shift to full technical depth on fluency, and instant down-shift on fatigue. See [CREATOR_FACILITATION_FRAMEWORK.md](../CREATOR_FACILITATION_FRAMEWORK.md).

## 2. Smart Defaults (Silent)
- Never show internal audits, tool lists, or textbook prose to beginners (Core Principle #0).
- Save detailed workspace audits quietly to a file; reply in 1–2 friendly sentences + one simple card.
- Protect the creator's 1–2 unique creative ideas while auto-filling standard genre UX defaults.
- **Question the Request, Keep the Dream (Protocol 16):** when a creator asks for a huge feature list or copies a hyped game, gently separate what they want players to *feel* from the literal list, and confirm the smaller playable version in plain words.
- Keep a one-page scope behind the intake: the player's action, must-haves, won't-haves and done (`ch_scope_one_page`).

## 3. Verified AI / Superintelligence Integrations
- **Silent Context Audit:** automated file/engine detection before the first reply.
- **Intent Extraction & Plain-Language Summarization:** translate rough ideas or voice notes into structured `GAME_SPEC.md` milestones without asking technical questions.

## 4. Failure Modes & Trade-Offs
- **Overwhelm / wall-of-text drop-off:** cured by Core Principle #0 cards.
- **Scope creep vs. time-to-playable:** lock a 60-second playable vertical slice first; defer extra worlds/modes to v2.
- **`fm_platform_jargon_wall`:** quizzing an unskilled creator on Roblox vs. Godot vs. Unity vs. WebGL or Steam vs. itch.io before the fun is defined causes paralysis and drop-off; use the 3 plain-English signals + silent inference instead.
- **`fm_creator_overwhelm_dropoff`:** dumping walls of text, failing to down-shift when replies grow short or hesitant, or locking a fluent developer inside beginner scaffolding breaks trust; adapt with the bidirectional L0–L3 depth dial.

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` node in `ontology.json`.

### Scoping a game idea before building (`ch_scope_one_page`)
- **Symptom:** The idea keeps growing, or the team cannot say what done looks like.
- **Fix:** Write one page: a single sentence describing what the player does, the must-haves, an explicit won't-have list and a definition of done. Prove the core with a throwaway prototype before investing in art.
- **Concrete settings & micro-insights:**
  - List won't-haves explicitly so cut features stay cut.
  - Thomas Was Alone began as a 24-hour prototype; later attempts to replace its rectangles with costumed characters felt worse, so the essential look stayed.
  - Reuse of a starter kit still needs a distinct hook; near-identical reskins risk App Store guideline 4.3.
- **Trade-off:** A tight scope ships sooner but leaves some appealing ideas for later.
- **Sources:** [1](https://unity.com/blog/one-page-game-design-document) [2](https://www.gamedeveloper.com/business/-i-thomas-was-alone-i-from-24-hour-prototype-to-fully-fledged-game)

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_start_new_game`, `qr_drop_in_existing`, `qr_facilitation_inference`, `qr_progressive_disclosure` (Trigger A; progressive disclosure also Trigger E).
- **Detailed References:** [CREATOR_FACILITATION_FRAMEWORK.md](../CREATOR_FACILITATION_FRAMEWORK.md) · [SKILL.md](../../skills/gamer-getting-started/SKILL.md) · [UPGRADE_PATCH_DROP_IN.md](../../UPGRADE_PATCH_DROP_IN.md) · [GAMING_BOT_OPERATING_MANUAL.md](../../GAMING_BOT_OPERATING_MANUAL.md) · [ROBLOX_LIFECYCLE_OUTLINE.md](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md)
- **Challenge Nodes:** `ch_scope_one_page` (look up with `scripts/qr.py --id` or `--neighbors`).
