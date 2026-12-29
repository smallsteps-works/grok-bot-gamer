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

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` or `failure_mode` node in `ontology/shards/`.

### Replays or lockstep multiplayer desync across platforms (`ch_cross_platform_determinism`)
- **Symptom:** Two clients or a replay diverge after minutes; desyncs appear only between different platforms.
- **Fix:** Replace gameplay floats with fixed-point math, use deterministic libraries, drive logic from a fixed tick fed only by inputs, and seed randomness explicitly.
- **Concrete settings & micro-insights:**
  - Cross-platform deterministic lockstep should avoid regular floats; most built-in Unity/Unreal gameplay systems (physics, navigation, animation transitions) rely on floats and cannot be used as-is.
  - Lockstep bandwidth scales with player count and inputs, not unit count, so large unit counts are cheap to network.
  - Lockstep needs an input buffer built before the match; if any player's inputs for the tick are missing, the game waits, so one bad connection stalls everyone.
  - Rollback predicts missing inputs and resimulates when real inputs arrive, avoiding freezes.
  - Because only inputs are exchanged, directly altering game state is hard to cheat.
- **Trade-off:** Determinism enables cheap sync and replays but costs fixed-point math, engine-system replacements and input delay.
- **Sources:** [1](https://zacksinisi.com/deterministic-lockstep-networking-demystified/)

### Remote players hitch or stutter between network updates (`ch_snapshot_interpolation_buffer`)
- **Symptom:** Other players move in steps or hitch over Wi-Fi or the internet, even though it looked smooth on LAN.
- **Fix:** Buffer snapshots and render remote entities slightly in the past, interpolating between the two snapshots around that render time; size the delay to survive jitter and packet loss.
- **Concrete settings & micro-insights:**
  - Gaffer On Games rule of thumb: hold snapshots long enough to lose two packets in a row and still have one to interpolate toward; at 2-5% packet loss the best delay was about 3x the send interval. At 10 snapshots/s that is 300 ms, plus jitter of typically 1-2 frames at 60 fps, giving 350 ms.
  - Raising the send rate shrinks that delay: 30 snapshots/s needs about 150 ms, 60 snapshots/s about 85 ms.
  - Source defaults to cl_interp 0.1 (100 ms) at about 20 snapshots/s, so one lost snapshot still leaves two to interpolate between. If more than one snapshot in a row is lost, Source extrapolates linearly for at most 0.25 s (cl_extrapolate_amount).
  - Linear interpolation shows first-order discontinuities (subtle jitter) and cuts chords on curved motion (orbiting objects pulse). Hermite interpolation using velocity fixes both at 10 packets/s; for orientation, switching nlerp to slerp was enough without sending angular velocity.
  - Extrapolation to hide interpolation delay works poorly for colliding rigid bodies (cubes pass through floors and snap back); it is acceptable for mostly linear motion such as planes, boats or spacecraft over about 50-250 ms.
  - Use UDP and drop late snapshots by sequence number (Gaffer uses a 16-bit sequence) instead of waiting for resends. Colyseus renders remotes 100 ms in the past by default and offers a 'snap' threshold so respawns and teleports pop instead of gliding.
- **Trade-off:** A longer buffer is smoother under loss but adds constant view delay; a higher send rate reduces delay but costs bandwidth.
- **Sources:** [1](https://gafferongames.com/post/snapshot_interpolation/) [2](https://web.archive.org/web/2024/https://developer.valvesoftware.com/wiki/Source_Multiplayer_Networking) [3](https://docs.colyseus.io/netcode/client-prediction)

### Local player rubber-bands or waits for the server (`ch_client_prediction_reconciliation`)
- **Symptom:** The local player responds only after a round trip, or visibly jumps or slides when server corrections arrive.
- **Fix:** Predict the local player immediately with the server's movement code, store inputs, and on each server update restore the authoritative state and replay inputs the server has not yet processed; smooth small corrections and snap large ones.
- **Concrete settings & micro-insights:**
  - Source predicts only the local player and entities affected only by that player; other players cannot be predicted because their inputs are unknown. Prediction errors are smoothed over cl_smoothtime.
  - Gaffer On Games found one smoothing factor unacceptable: 0.95 is good for small jitter but too slow after seconds of packet loss. Adaptive blend: 0.95 for position errors of 25 cm or less, 0.85 for errors of 1 m or more, blended linearly between; for orientation blend the same factors between error dot products 0.1 and 0.5.
  - Colyseus reconciler smoothMs is the time constant of correction fade (about 63% per smoothMs, about 95% by 3x); default is one server patch interval, 0 applies instantly. Its example uses 65 ms.
  - Colyseus replays the buffered wire input exactly as the server decoded it, so quantized inputs reconcile by construction; keep everything the step reads in the input schema. Non-numeric fields such as grounded are copied verbatim on reconcile.
  - Predict at the server-advertised fixed step (input.stepSeconds); assert the server advertised a fixed tick rate. A 'snap' threshold pops corrections larger than it (respawn, teleport) instead of gliding.
  - One-shot effects inside a replayed step: guard presentation with a not-replay check (Colyseus ctx.isReplay), memoize values replay cannot re-derive, and declare discrete events for settlement. A rising persistent correction average signals a determinism break, not jitter.
- **Trade-off:** Smoothing hides corrections but adds visible lag to the correction; instant correction is accurate but jarring.
- **Sources:** [1](https://web.archive.org/web/2024/https://developer.valvesoftware.com/wiki/Source_Multiplayer_Networking) [2](https://gafferongames.com/post/state_synchronization/) [3](https://docs.colyseus.io/netcode/client-prediction)

### Rollback netcode feels laggy or shows jarring corrections (`ch_rollback_input_delay_budget`)
- **Symptom:** In a rollback game, inputs feel delayed, remote players' actions skip frames or teleport, or the frame rate collapses when latency rises.
- **Fix:** Split latency between a small input delay and a bounded prediction window, design animations with startup frames, and make sure the worst-case resimulation fits in one frame.
- **Concrete settings & micro-insights:**
  - GGRS defaults: input delay 0, max prediction window 8 frames; max prediction 0 enables lockstep. Input delay of typically 2-4 frames reduces rollbacks; above about 8 frames of input delay the lag is noticeable, and input delay above the prediction window stalls the session.
  - SnapNet default split at 60 Hz: up to the first 50 ms of latency is absorbed by input delay (up to 3 frames, no rollbacks, perfect consistency); the next 100 ms by prediction (50-150 ms latency gives 3 frames delay and up to 6 frames rollback); beyond that, extra latency becomes extra input delay.
  - Prediction beyond about 100-150 ms tends to become unplayable because of inconsistency. GGPO guidance: fighting-game players notice more than 1 frame of delay and experts may notice 1; slower puzzle or board games can use 4-5 frames.
  - Remote input prediction usually repeats the last input. Predicting an action that did not happen looks worse than predicting nothing. Input decay can help: apply 100%, then two-thirds, then one-third of the remote movement, and none by the fourth predicted frame (Rocket League uses this), so reversals undershoot instead of rubber-banding.
  - GGPO example: a 2-frame screen flash with frame delay 1 and 4 frames of transit gives about a 3-frame rollback that can swallow the flash entirely; raise frame delay or defer the visual.
  - CPU budget: 60 fps, 3 frames input delay and 300 ms latency means resimulating up to 15 frames in 16.66 ms, about 1.1 ms per simulated frame. If resimulation takes longer than a frame, the next frame needs even more rollback: the spiral of death.
  - GGRS sparse saving saves only the minimum confirmed frame: fewer saves, longer rollbacks; use it when saving state costs much more than advancing it. It is incompatible with synctest.
- **Trade-off:** Input delay buys consistency and fewer rollbacks at the cost of constant latency; deeper prediction feels instant but shows skipped frames and corrections.
- **Sources:** [1](https://docs.rs/ggrs/latest/ggrs/struct.SessionBuilder.html) [2](https://snapnet.dev/blog/netcode-architectures-part-2-rollback) [3](https://github.com/pond3r/ggpo/blob/master/doc/DeveloperGuide.md)

### Rollback or lockstep games desync between peers (`ch_rollback_determinism`)
- **Symptom:** Players see different outcomes after a while, a checksum mismatch ends the match, or bugs appear only after rollbacks.
- **Fix:** Make each frame's state a pure function of the previous saved state and the inputs, include all hidden state in save/load, and run a sync test that rolls back every frame and compares checksums.
- **Concrete settings & micro-insights:**
  - GGPO checklist: RNG must be deterministic, seeded identically at frame 0, and its state saved in the game state; never use wall-clock time in gameplay state (send one peer's time as input if needed); rebase pointers on load or use base+offset references; move function-local static variables into saved state.
  - Save only gameplay state: renderers, audio, lookup tables, textures and sound data usually do not need saving. Effects and sounds generated during rollback must be deferred until rollback finishes.
  - Advance gameplay in fixed quanta even if rendering is variable.
  - GGPO sync test rolls back 1 frame every frame and compares state; diff logs of the original and rollback frame to find leaked state. GGRS SyncTestSession check_distance defaults to 2, must be at least 2 to compare checksums and less than max_prediction_window (default 8); higher catches more but costs CPU.
  - GGRS desync detection compares checksums across peers at a configured interval and raises DesyncDetected.
  - Cross-platform determinism: avoid floats in gameplay and use fixed-point math; engine physics, navigation and animation transitions that use floats usually cannot be used as-is. Race conditions in multithreading also desync. Gaffer recommends deterministic lockstep for about 2-4 players at most, because everyone waits for the slowest player.
  - Audio/VFX during rollback: track only that an effect happened so it can be cancelled if mispredicted; very short effects can be left to finish.
- **Trade-off:** Determinism restricts engine features and math libraries and adds save/load work, but avoids syncing state.
- **Sources:** [1](https://github.com/pond3r/ggpo/blob/master/doc/DeveloperGuide.md) [2](https://docs.rs/ggrs/latest/ggrs/struct.SessionBuilder.html) [3](https://zacksinisi.com/deterministic-lockstep-networking-demystified/) [4](https://gafferongames.com/post/snapshot_interpolation/) [5](https://snapnet.dev/blog/netcode-architectures-part-2-rollback)

### Shots that looked on target miss, or players are hit behind cover (`ch_lag_compensation_rewind`)
- **Symptom:** High-ping shooters miss targets they clearly hit on their screen, or players are hit after they believe they reached cover.
- **Fix:** Keep a short server history of player positions and animations, rewind to the shooter's view time when the shot is processed, trace, then restore; cap the rewind and validate claimed latency.
- **Concrete settings & micro-insights:**
  - Source estimates command execution time = current server time - packet latency - client view interpolation. Leaving interpolation out of the equation causes wrong results. Source rewinds only players by default and keeps one second of history.
  - Each rewind is roughly the shooter's latency plus the time their client renders others in the past (the interpolation delay), so lowering interpolation delay also shortens rewinds.
  - Source notes hit detection is not pixel perfect: a few milliseconds of timing error can mean several inches for fast-moving objects. Client-reported hits are rejected because packets can be modified in transit.
  - History limits differ: Unity Netcode for Entities keeps up to 32 collision worlds and clamps older queries; Photon Fusion rewinds hitbox volumes while regular physics colliders are tested in their current state, and only in Server/Host modes. Objects outside the history (vehicles, doors, props) are judged where they are now.
  - Cost: VALORANT's 128-tick servers stored positions and animation state, animated every fourth frame and blended between saved frames, cutting animation cost by 75%. Cheap pre-checks help: Fusion tests a bounding sphere first; Overwatch checks a volume covering recent movement.
  - Rewind caps decide who gets the benefit of the doubt: longer windows favour high-ping shooters but let targets be hit longer after cover; Riot caps VALORANT's rewind so extreme latency cannot become a weapon. A client pretending to be further behind asks for a bigger rewind, so cap and compare against server-measured latency.
  - Colyseus ties the lag-compensation timestamp to the remote interpolation delay so the render buffer and the rewind instant come from one number, and can stamp only inputs that matter (e.g. fire).
- **Trade-off:** Shooter fairness versus target fairness ('shot behind cover'); the rewind cap moves the unfairness between them.
- **Sources:** [1](https://web.archive.org/web/2024/https://developer.valvesoftware.com/wiki/Source_Multiplayer_Networking) [2](https://edgegap.com/glossary/lag-compensation) [3](https://docs.colyseus.io/netcode/client-prediction)

### Roblox player data loss or item duplication across server hops and shutdown (`ch_roblox_session_lock_shutdown`)
- **Symptom:** Progress rolls back, or traded items duplicate, after a fast rejoin, teleport, or server shutdown.
- **Fix:** Keep one in-memory copy per player, lock the DataStore key inside the same UpdateAsync that loads it, refuse to write default data after a failed load, save in parallel on BindToClose, and end the session immediately when the player leaves.
- **Concrete settings & micro-insights:**
  - BindToClose callbacks run in parallel and share one 30-second window; after 30 seconds the server shuts down even if saves are still running. Save every loaded player in parallel, and drop older queued writes for that key so the final save is the one that lands.
  - Roblox allows only one live connection per client, but the previous server's final save can still be retrying, throttled, or delayed behind a yielding PlayerRemoving handler when the next server loads the key. That race is a known item-duplication path, especially with trading and teleports.
  - The official sample autosaves every 180 seconds and says the interval must be shorter than the session-lock expiry. Offset each player's first autosave by a random delay inside that interval; the sample's shared loop can make servers that started together flush together.
  - If the initial load fails, mark the profile errored and do not write the default data later. Check that error before allowing purchases.
  - ProfileStore defaults: autosave every 300 seconds, retry a conflicted load after 5 seconds then every 10 seconds, steal a stuck session after 40 seconds, treat a lock with no update for 630 seconds as a crashed server, and give up starting a session after 120 seconds.
  - ProfileStore StartSessionAsync with Steal=true bypasses the lock and is documented as debug-only because it defeats duplication prevention. If a profile finishes loading after shutdown has started, ProfileStore saves and releases it immediately and returns nil.
  - ProfileStore considers a load slower than 5 seconds too slow, often because EndSession was not called immediately on PlayerRemoving. Errors inside PlayerRemoving are easy to miss in a solo Studio test because the tester has already left.
  - OnLastSave may apply final Profile.Data changes only before it yields. Do not use OnSessionEnd for final changes. OnLastSave can fail to fire if the server crashes, so logout penalties must not depend on it. Skip combat-logout penalties when the reason is Shutdown.
  - ProfileStore does not reject unsavable data: NaN, mixed string and number keys, sparse numeric arrays, cyclic tables, and userdata such as Vector3 or CFrame can make the save fail.
  - Each DataStore request queue holds 30 requests; overflow fails with errors 301-306. UpdateAsync consumes both the read and write budgets. Standard writes are 300 + concurrentUsers * 20 per minute experience-wide, shared with Open Cloud. Per-key write throughput is 4 MB per minute, and throughput is rounded up to the next kilobyte per request.
  - Studio BindToClose may not finish in offline playtests, so a shutdown-save test in Studio is not proof the live 30-second save works.
- **Trade-off:** A shorter autosave loses less on a crash but spends write budget and can refresh locks more often; a long lock expiry protects against brief outages but delays recovery after a crash. Session stealing recovers a stuck lock but can discard the previous server's unsaved final changes.
- **Sources:** [1](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing) [2](https://create.roblox.com/docs/cloud-services/data-stores/best-practices) [3](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits) [4](https://create.roblox.com/docs/reference/engine/classes/DataModel/BindToClose) [5](https://github.com/MadStudioRoblox/ProfileStore)

### BindToClose 30-Second Save Cutoff (`fm_roblox_bindtoclose_cutoff`)
- **Failure mode:** The server waits 30 seconds for all BindToClose callbacks, which run in parallel, then shuts down even if player saves are unfinished.

### DataStore retries that overwrite newer writes (`ch_roblox_datastore_ordered_retries`)
- **Symptom:** A purchase or progress update disappears after a DataStore error, even though a later save seemed to succeed.
- **Fix:** Process DataStore requests for one key in series. Retry transient failures with capped exponential backoff plus jitter. Do not retry invalid requests. Prefer UpdateAsync when the write depends on the current value.
- **Concrete settings & micro-insights:**
  - Official retry example: 5 attempts, base delay 2 seconds, cap 32 seconds, plus random jitter. That pattern alone does not preserve order.
  - Scenario from the docs: request A sets key K to 1 and fails; request B sets K to 2; the retry of A then writes 1 over 2.
  - UpdateAsync still has to be ordered. An out-of-order purchase can subtract coins before a coin addition is applied and produce a negative balance.
  - A failed call can mean the response was lost after the backend already wrote. Treat unknown outcomes as possibly committed.
  - The official wrapper keeps stale requests until shutdown, then skipAllQueuesToLastEnqueued drops everything except the latest request so BindToClose can finish inside 30 seconds.
  - Do not pre-compress DataStore values. Storage counts the compressed size of the latest version only, with a limit of 500 MB + 1 MB per lifetime user. Key, name, and scope are each limited to 50 characters; a value is limited to 4,194,304 bytes.
- **Trade-off:** Letting every queued request finish preserves read-your-write behavior during play, but shutdown must abandon older queued writes to fit the 30-second close window.
- **Sources:** [1](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing) [2](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits)

### RemoteEvent payloads that bypass checks with NaN, spoofed tables, or spam (`ch_roblox_remote_nan_payload`)
- **Symptom:** An exploiter creates a trade, purchase, or action the server thought it had range-checked, or floods remotes until the server stalls.
- **Fix:** On every client-triggered handler: rate-limit first, then check typeof, reject non-finite numbers with math.isfinite, bound lengths, require real Instances that descend from the expected folder, then check distance and game state.
- **Concrete settings & micro-insights:**
  - NaN passes typeof == "number". Both (NaN < 0) and (NaN > max) are false, and (NaN > gold) is false, so a trade offer can be created with no gold. Reject with math.isfinite, which also rejects +/-inf.
  - A table can spoof an Instance by copying Name, ClassName, Parent, and a nested Price. Require typeof(item) == "Instance" and item:IsDescendantOf(the server folder). A spoofed Price of 0 or a negative price can grant currency.
  - Oversized strings are a server-cost attack when later work scales with string length. Cap length before any expensive processing.
  - Client-to-server RemoteEvents and UnreliableRemoteEvents are each limited to about 500 requests per second per client, shared across all remotes of that type. Reliable remotes delay excess events instead of dropping them; unreliable remotes drop the excess.
  - UnreliableRemoteEvent payloads larger than 1000 bytes are dropped and never resent. If order matters, send a sequence number and ignore older messages.
  - RemoteEvent order is preserved across different RemoteEvent instances in one direction, but only for when handlers start. A yielding handler can let the next message start first. RemoteFunction order is not guaranteed relative to RemoteEvents.
  - If no handler is connected, reliable remote messages queue until one connects, then drop further messages and log a Remote event invocation error once the queue is full. Unreliable messages with no handler are discarded immediately.
  - Never rely on a client-side rate limit. Token buckets allow a short burst and then enforce the refill rate.
- **Trade-off:** Strict server checks add a little latency and reject some laggy but honest shots unless distance checks include a latency tolerance. Reliable remotes preserve order under spam but can build a delayed backlog; unreliable remotes stay fresh but drop data.
- **Sources:** [1](https://create.roblox.com/docs/scripting/security/client-server-boundary) [2](https://create.roblox.com/docs/scripting/events/remote) [3](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent) [4](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent)

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_multiplayer_bug`, `qr_save_data` (Triggers B & C).
- **Detailed References:** [DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md)
- **Challenge Nodes:** `ch_cross_platform_determinism`, `ch_snapshot_interpolation_buffer`, `ch_client_prediction_reconciliation`, `ch_rollback_input_delay_budget`, `ch_rollback_determinism`, `ch_lag_compensation_rewind`, `ch_roblox_session_lock_shutdown`, `fm_roblox_bindtoclose_cutoff`, `ch_roblox_datastore_ordered_retries`, `ch_roblox_remote_nan_payload` (look up with `scripts/qr.py --id` or `--neighbors`).
