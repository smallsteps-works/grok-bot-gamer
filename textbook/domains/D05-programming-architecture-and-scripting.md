# D05 — Programming, Architecture & Scripting

> **Scope:** Clean, strictly typed, modular game code that boots reliably, never hides circular dependencies, and produces immutable versioned builds.

## 1. Subdomains
- **Project Layout & Separation:** Server / Client / Shared boundaries, data-driven config tables, single source of truth for remote/event names.
- **Strict Typing & Static QA:** `--!strict` Luau + `selene` + `stylua` + `luau-lsp`; typed GDScript/TypeScript/C#.
- **Isolated Boot & Lifecycle:** HUD initializes first; services start inside isolated `pcall` wrappers so one subsystem never hangs the whole game.
- **Immutable Versioned Builds:** never overwrite a passing build; record SHA-256 hashes (Protocol 4).

## 2. Smart Defaults (Silent)
- Every Roblox project wires **Tier 0 `test_boot_integrity.luau`** into `build.sh` and `run.luau` to block circular `require` loops, missing remotes, stray non-lobby `SpawnLocation`s, and disabled entry scripts.
- Use official machine-readable docs (`llms.txt`, API dumps) before guessing any API signature.
- **Complexity Check (Protocol 17):** before writing a custom framework, plugin system, or abstraction, ask whether an engine built-in, a vetted MIT library, or a ~30-line script gives the same result. Delete unused systems before optimizing or automating them.

## 3. Verified AI / Superintelligence Integrations
- **Official LLM-Ready Knowledge:** Roblox `llms.txt`, `best-practices.json`, 682-class API dump, `RoDocs-MCP`, `rbx-doc-search`.
- **Codebase Gardening (Protocol 9):** turn every recurring bug class into a deterministic linter or test rule.
- **Version-accurate Three.js skills (§6.18):** `CloudAI-X/threejs-skills` (MIT) gives coding agents short, r188-pinned notes that correct outdated three.js APIs; load only the skills a task needs and clone at a pinned commit. [CROSS_ENGINE §6.18](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md##618-threejs-version-accurate-agent-skills-paper-shaders-spark-splat-rendering-and-model-viewer-previews-vetted-december-28-2026).

## 4. Failure Modes & Trade-Offs
- **Circular `require` boot hang (`fm_circular_require_boot_hang`):** kills `Main.server` before remotes exist, hanging every client HUD.
- **Missing remote (`fm_missing_remote`) & stray `SpawnLocation` (`fm_stray_spawn_location`):** caught automatically by Tier 0 boot gate.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_boot_broken` (Trigger C), `qr_playtest_ready` (Trigger B).
- **Detailed References:** [LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md) · [test_boot_integrity.luau](../../engines/roblox/templates/tests/test_boot_integrity.luau) · [AI_SKILLS_AND_KNOWLEDGE.md](../../engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md)
