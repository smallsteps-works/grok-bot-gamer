# D02 — Game Design & Player Experience

> **Scope:** Making the first 60 seconds unmistakable, the core loop genuinely fun in greybox, and progression balanced by math rather than guesswork.

## 1. Subdomains
- **Core Loop & First-Principles Fun:** action → feedback → reward → escalation.
- **60-Second FTUE (First-Time User Experience):** players know what to do within 5 seconds of spawning, with zero wall-of-text tutorials.
- **Difficulty Curve, Pacing & Rewards:** scripted progression tables and retention hooks.
- **Greybox Fun Validation:** Junior Curiosity (diverge on ≥2–3 loop variants) → Senior Rigor (kill-gate in greybox before spending time on polish).

## 2. Smart Defaults (Silent)
- Never start art polish until the greybox core loop is playable and fun.
- Run all progression, drop-rate, and economy math through scripts (Protocol 1 — no mental arithmetic).
- Give every player an immediate sightline from spawn to the main objective.
- **5-Step Simplification (Protocol 17):** question every feature → delete mechanics, menus, and currencies the core loop does not need → simplify what remains → speed up the playable loop → automate last. Every extra tap, menu, or tutorial wall between the player and the fun is a flaw to remove.
- **Story Plan Before More Areas (§6.15):** after the first polished cell, agree on the hero's goal, opposition, the question that keeps the player going, twist and ending, side quests, and difficulty rewards; keep it retellable in one minute; then split it into cells, one cell per chapter, before building more ([CROSS_ENGINE §6.15](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#615-polish-one-complete-cell-then-multiply-it-waves-plain-words-feedback-and-parallel-copies-vetted-december-28-2026)).
- Respawn or retry immediately and offer an opt-in assist rather than a hidden punishment (`ch_difficulty_assist`).

## 3. Verified AI / Superintelligence Integrations
- **Simulated Player & Economy Runs:** headless Luau/Python simulations (`economy_sim.luau`) to catch runaway inflation or dead-end progression.
- **Autoresearch Balance Loops (Protocol 11):** structured keep-or-discard parameter sweeps for pacing, speed, and reward tuning.

## 4. Failure Modes & Trade-Offs
- **Scope vs. Time-to-Playable:** adding features before the 1-minute loop feels good wastes builds.
- **Unclear goal on spawn:** caught by Protocol 5 (spawn sightline check).

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` node in `ontology.json`.

### Flat or relentless pacing: an AI pacing director (`ch_pacing_director`)
- **Symptom:** Encounters never let up or never build tension.
- **Fix:** Track a player intensity score and cycle spawns through Build Up, Sustain Peak, Peak Fade and Relax.
- **Concrete settings & micro-insights:**
  - Left 4 Dead intensity rises with damage taken, incapacitation and nearby enemy deaths, and does not decay while enemies are actively engaging the player.
  - Sustain Peak keeps the full threat for 3–5 s after the peak threshold.
  - Peak Fade stops new threats and waits for intensity to leave the peak range, so the ongoing fight does not consume the rest period.
  - Relax lasts 30–45 s or until the players travel far enough.
- **Trade-off:** A director shapes drama per run but gives up hand-authored encounter timing.
- **Options:** `res_godot_limboai`
- **Sources:** [1](https://archive.org/stream/valve-publications/2009/ai_systems_of_l4d_mike_booth_djvu.txt)

### Players stuck or quitting on difficulty (`ch_difficulty_assist`)
- **Symptom:** Repeated failure drives players away, or a fixed difficulty bores skilled players.
- **Fix:** Choose between an opt-in assist mode and hidden adaptive difficulty, and make retries nearly instant.
- **Concrete settings & micro-insights:**
  - Hades God Mode is opt-in: 20% damage reduction plus 2% per death up to 80%, and the accrued bonus survives toggling it off.
  - Original Resident Evil 4 secretly adjusted difficulty with player performance, an opposite, hidden approach.
  - Super Meat Boy respawns instantly and shows all failed attempts together only after the level is finished.
- **Trade-off:** Opt-in assist is transparent and keeps the base challenge intact; hidden adaptation is seamless but can feel patronizing once discovered.
- **Sources:** [1](https://www.rockpapershotgun.com/hades-god-mode-hell-mode) [2](https://www.supergiantgames.com/blog/hades-faq/) [3](https://www.engadget.com/2015-06-03-resident-evil-4-difficulty.html) [4](https://gamesbeat.com/a-minor-inconvenience-made-major/)

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_start_new_game`, `qr_playtest_ready` (Triggers A & B).
- **Detailed References:** [ROBLOX_LIFECYCLE_OUTLINE.md](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md) · [GENERAL_GAMING_LIFECYCLE.md](../../lifecycle/GENERAL_GAMING_LIFECYCLE.md) · [DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md) · [economy_sim.luau](../../engines/roblox/templates/tests/economy_sim.luau)
- **Challenge Nodes:** `ch_pacing_director`, `ch_difficulty_assist` (look up with `scripts/qr.py --id` or `--neighbors`).
