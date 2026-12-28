# D12 — Multiplayer, Netcode & Persistence

> **Scope:** Server-authoritative gameplay that resists exploits, safe player saves with session locking, and tamper-proof economies.

## 1. Subdomains
- **Server Authority & Replication:** clients send *intents* (jump, buy, shoot); the server validates cooldowns, distance, ownership, and math before mutating state.
- **Runtime Validation & Rate Limits:** type-check every remote payload (`t` / strict guards) and throttle abusive call rates.
- **Persistence & Session Locking:** `ProfileStore` / DataStore session locking, schema versioning, safe migrations, retry backoff.
- **Double-Entry Economy Ledgers (Protocol 3):** every currency grant/spend is idempotent, logged, and bounded.

## 2. Smart Defaults (Silent)
- Never trust client-reported damage, currency totals, or teleport coordinates.
- Always test save/load + reconnect + rapid double-click purchase idempotency before shipping.

## 3. Verified AI / Superintelligence Integrations
- **Vetted Luau Libraries:** `ProfileStore`, `t` (runtime type validation), `RbxObservers`, `economy_sim.luau`.
- **Cross-Engine Backends:** Nakama / Colyseus / GodotSteam (flagging non-permissive backends like SpacetimeDB BSL 1.1).

## 4. Failure Modes & Trade-Offs
- **Missing remote (`fm_missing_remote`):** client `WaitForChild` hangs forever if remote names diverge from `Remotes.luau`.
- **Responsiveness vs. Strict Server Validation:** use local visual prediction for feel while the server remains final authority on hits and currency.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_multiplayer_bug`, `qr_save_data` (Triggers B & C).
- **Detailed References:** [DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md)
