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

## 3. Verified AI / Superintelligence Integrations
- **Simulated Player & Economy Runs:** headless Luau/Python simulations (`economy_sim.luau`) to catch runaway inflation or dead-end progression.
- **Autoresearch Balance Loops (Protocol 11):** structured keep-or-discard parameter sweeps for pacing, speed, and reward tuning.

## 4. Failure Modes & Trade-Offs
- **Scope vs. Time-to-Playable:** adding features before the 1-minute loop feels good wastes builds.
- **Unclear goal on spawn:** caught by Protocol 5 (spawn sightline check).

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_start_new_game`, `qr_playtest_ready` (Triggers A & B).
- **Detailed References:** [ROBLOX_LIFECYCLE_OUTLINE.md](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md) · [GENERAL_GAMING_LIFECYCLE.md](../../lifecycle/GENERAL_GAMING_LIFECYCLE.md) · [DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md) · [economy_sim.luau](../../engines/roblox/templates/tests/economy_sim.luau)
