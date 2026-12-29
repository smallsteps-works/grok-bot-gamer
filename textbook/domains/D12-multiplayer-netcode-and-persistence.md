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

### Wave 4 challenge nodes (35)

Merged from the Wave 4 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Speed, fly or teleport exploits work because the client owns its character (`ch_roblox_client_owned_movement_authority`)
- **Symptom:** Players fly, walk through walls, teleport across the map or move far faster than WalkSpeed, and the server accepts it.
- **Fix:** Assume the client controls its character and any unanchored part it owns. Check movement on the server against game rules, neutralize quietly (rubber-band to the last valid position), and use server authority where cheating must be impossible.
- **Concrete settings & micro-insights:**
  - Roblox security docs: a client that owns parts, including its character, can teleport anywhere, fly, change speed, set Humanoid WalkSpeed locally without firing events, bypass obstacles and alter collision.
  - Local property changes such as WalkSpeed are not readable as events, so detection must compare positions over time rather than read the client's WalkSpeed.
  - The same ownership lets a client write Inf or NaN into CFrame components or velocities of parts it owns, which can fling other characters and parts it does not own.
  - Server-side detection guidance: if a player is speed-hacking, rubber-band them to their last valid position instead of kicking immediately, and prefer reversible consequences because false positives happen.
  - Roblox describes server authority (beta in the docs) as the most reliable fix: the server simulates movement and clients only send inputs, which removes client-reported positions.
- **Trade-off:** Server-side heuristics catch blatant movement cheats but need tolerances for lag; server authority removes the weakness but requires fixed simulation, prediction and rollback-safe code.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/network-ownership.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/security-tactics.md) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/server-side-detection.md) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/server-authority/index.md)
- **Linked challenges:** `pairs_with` `ch_roblox_remote_nan_payload`: Both come from trusting client-controlled state.; `requires` `ch_server_authoritative_validation`: Movement checks belong on the server.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.62.

### Server movement checks flag laggy or landing players as speed hackers (`ch_roblox_movement_check_thresholds`)
- **Symptom:** Honest players get rubber-banded or kicked after landing, dashing or a lag spike, while slow speed hacks slip through.
- **Fix:** Compute horizontal speed from displacement and velocity, compare against WalkSpeed times a multiplier plus a margin, average over recent samples, require consecutive violations, and apply grace windows for spawns, landings and server teleports.
- **Concrete settings & micro-insights:**
  - Open-source movement validator defaults (rayanux/roblox-movement-anticheat, MIT): server samples at 20 Hz and client samples at 14 Hz; speed cap = WalkSpeed x 1.30 + 5.0 studs/s, and a reported WalkSpeed above maxSpeed 24 + 0.5 is flagged.
  - Speed is the max of horizontal displacement over dt and horizontal velocity, averaged over a window; a violation needs speedStreak 4 consecutive samples, and the streak decays by 1 on a clean sample. Above cap x 1.45 the severity rises from 4 to 6.
  - Grace fudge: within landingGrace 0.45 s of landing add WalkSpeed x 0.5; on the sample where the character first touches floor add WalkSpeed x 0.6; when the floor instance changes add 4. Spawn grace is 3.0 s.
  - Teleport check: a single-sample displacement above maxTeleport 22 studs is a teleport violation (severity 8). dt is clamped to at least 1/90 s for checks and samples with dt above 0.5 s are bounded, so a hitch does not inflate speed.
  - Horizontal checks use flat (XZ) magnitude, matching Roblox guidance to project movement onto the ground plane so vertical motion is not penalized while horizontal teleports are caught.
  - Punishment is scored: fixScore 4 triggers correction to a safe position, kickScore 18 with requireFix; score decays (scoreDecay 2). Corrections have fixCooldown 0.18 s and fixGrace 1.2 s.
- **Trade-off:** Wider margins and streaks reduce false positives but let small sustained speed boosts through longer; tight margins punish lag and unusual movement abilities.
- **Sources:** [1](https://raw.githubusercontent.com/rayanux/roblox-movement-anticheat/main/src/ReplicatedStorage/App/Config/MovementConfig.lua) [2](https://raw.githubusercontent.com/rayanux/roblox-movement-anticheat/main/src/ServerScriptService/App/SubServices/MovementChecks.lua) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/network-ownership.md) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/server-side-detection.md)
- **Linked challenges:** `requires` `ch_roblox_client_owned_movement_authority`: Thresholds exist because the client owns movement.; `pairs_with` `ch_roblox_movement_fly_noclip_checks`: Speed checks pair with air and noclip checks.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.78.

### Fly, hover and noclip slip past speed checks (`ch_roblox_movement_fly_noclip_checks`)
- **Symptom:** Players float in the air, fall slowly, or walk through walls while their horizontal speed stays normal.
- **Fix:** Track time airborne, flag hovering when vertical and horizontal speed stay low for several samples, bound vertical velocity, raycast down for ground and along the movement segment for walls, and skip checks in lenient states.
- **Concrete settings & micro-insights:**
  - Validator defaults: maxAirTime 2.5 s airborne before fly checks start; hover means |vertical velocity| <= hoverTopY 16 and horizontal speed <= hoverHoldHorizSpeed 4, held for hoverHoldFrames 8 samples.
  - Slow fall is flagged when vertical velocity is small and air time exceeds maxAirTime + 0.5 s; falling faster than fastFallY -28 studs/s clears the hover counter.
  - Vertical velocity bounds: upward above maxVyUp 90 or downward faster than maxVyDown 320 studs/s is a physics violation.
  - Noclip: raycast from the previous to the current position only if the move is at least noclipMinCast 0.25 studs; ignore non-collidable parts, truss parts and surfaces whose normal Y > wallNormalY 0.45 (floors and slopes), and require the hit to be at least 0.05 studs before the end.
  - Ground check: raycast down groundRay 8 studs; no hit, a hit farther than maxGroundDist 4.5, or a slope above maxSlope 65 degrees is a low-severity bad-ground signal (severity 2-3), not proof.
  - Climbing resets speed streaks and skips noclip checks; climbing, swimming and ragdoll are treated more leniently to reduce false positives.
- **Trade-off:** Air and noclip checks catch cheats that speed checks miss, but moving platforms, knockback, trampolines and unusual maps need exemptions.
- **Sources:** [1](https://raw.githubusercontent.com/rayanux/roblox-movement-anticheat/main/src/ReplicatedStorage/App/Config/MovementConfig.lua) [2](https://raw.githubusercontent.com/rayanux/roblox-movement-anticheat/main/src/ServerScriptService/App/SubServices/MovementChecks.lua) [3](https://raw.githubusercontent.com/rayanux/roblox-movement-anticheat/main/src/ServerScriptService/App/SubServices/PhysicsChecks.lua)
- **Linked challenges:** `pairs_with` `ch_roblox_client_owned_movement_authority`: Client ownership enables fly and noclip.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.8.

### Client movement samples are replayed, stale, or come from a part owned by someone else (`ch_roblox_movement_packet_and_ownership_checks`)
- **Symptom:** Movement validation sees bursts of old or out-of-order samples, or a character whose physics owner is not its player.
- **Fix:** Rate-limit client movement packets per player, reject samples that are too old or too far in the future, compare the last client-reported position with the server position, and flag ownership mismatches.
- **Concrete settings & micro-insights:**
  - Validator packet limits: token bucket pkRateLimit 48 packets/s with pkBurst 24; samples older than pkMaxAge 1.5 s or more than pkFutureGrace 0.25 s in the future are outside the accepted window.
  - Its bucket refills lazily from elapsed time (tokens = min(burst, tokens + gap x rate)) and starts a new key at burst - 1, so no timer loop is needed.
  - Desync check: if the last client-reported position is more than maxDesync 12 studs from the server position, record a low-severity desync (severity 2).
  - Ownership check: if GetNetworkOwner() of the root returns a player other than the character's own player, flag an ownership mismatch (severity 4) and correct.
  - Server teleports should be registered (NoteSafeTeleport) and players can be exempted temporarily, otherwise legitimate teleports look like exploits; Roblox docs likewise say games with legitimate teleport mechanics need explicit exemptions.
- **Trade-off:** Packet checks add bookkeeping and need clock alignment; without them, replayed samples can hide speed or teleport abuse.
- **Sources:** [1](https://raw.githubusercontent.com/rayanux/roblox-movement-anticheat/main/src/ReplicatedStorage/App/Config/MovementConfig.lua) [2](https://raw.githubusercontent.com/rayanux/roblox-movement-anticheat/main/src/ServerScriptService/App/SubServices/MovementChecks.lua) [3](https://raw.githubusercontent.com/rayanux/roblox-movement-anticheat/main/src/ServerScriptService/App/SubServices/PhysicsChecks.lua) [4](https://raw.githubusercontent.com/rayanux/roblox-movement-anticheat/main/src/ReplicatedStorage/App/Utilities/RateLimiter.lua) [5](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/network-ownership.md)
- **Linked challenges:** `pairs_with` `ch_remote_token_bucket_rate_limit`: Uses a token bucket for packet rate.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.8.

### One suspicious action is treated as proof of cheating (`ch_roblox_detection_signals_and_honeypots`)
- **Symptom:** A fast legitimate player is banned after one heuristic, or exploiters learn exactly which check caught them.
- **Fix:** Treat each heuristic as a signal, accumulate a suspicion score across different checks, use decoy remotes that legitimate clients never fire, and climb a consequence ladder from logging to bans.
- **Concrete settings & micro-insights:**
  - Roblox heuristics: fastest completion time (an obby world record of 30 s finished in 5 s signals teleport or speed exploits), rate of gain (100 coins per minute legitimately vs 10,000 in one second), and action cadence (100 casts at exactly 2.500 s intervals suggests a macro).
  - Any one heuristic is a signal, not proof; severe actions should wait until multiple varied detections push a suspicion score past a high threshold.
  - A honeypot RemoteEvent or RemoteFunction that no legitimate client script uses is a very high-confidence signal; the docs suggest logging and kicking. A client firing a server-to-client-only remote is similarly reliable.
  - Consequence ladder: silent logging, quiet mitigation (drop, clamp, resync), temporary restrictions, then kicks, suspensions or bans; delay visible consequences so exploiters do not learn the trigger.
  - Use the Ban API (BanAsync) for persistent offenders, version detection rules and track consequence rates to find problematic checks.
- **Trade-off:** Accumulating evidence delays punishment of real cheaters but avoids banning skilled or lucky legitimate players.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/server-side-detection.md)
- **Linked challenges:** `pairs_with` `ch_roblox_movement_check_thresholds`: Movement violations feed the score.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Remote spam floods the server, but strict limits reject honest bursts (`ch_remote_token_bucket_rate_limit`)
- **Symptom:** A spammer stalls the server or repeats a purchase or damage action, or honest players lose actions that arrived together after a lag spike.
- **Fix:** Give each player a bucket per remote: capacity is the allowed burst, refill is the sustained rate, each call costs one token, and empty buckets drop the call. Refill from elapsed time on each call.
- **Concrete settings & micro-insights:**
  - Roblox docs recommend the token bucket for server-side rate limiting: the bucket holds a number of tokens, each action spends one, and it refills at a steady rate, allowing short bursts but enforcing an average rate. Never rely only on a client-side limit.
  - Practitioner starting point: rate = what a fast human can do per second, burst about 2x that; a shop button rate 2, burst 5; a weapon firing every 0.1 s rate 12, burst 15; log rejects for a day before tightening.
  - Lazy refill: tokens = min(burst, tokens + (now - last) x rate), so nothing runs while the remote is idle; clear the player's buckets on PlayerRemoving or the table grows forever.
  - Rate-limit before validation work, then check types, NaN, integer-ness and ranges; look up item IDs in a server table instead of trusting client names or prices.
  - Engine ceiling: client-to-server RemoteEvents and UnreliableRemoteEvents are each limited to about 500 requests per second per client, shared across remotes of that type, so game limits must be far lower.
  - Rate limiting also applies to Touched events, ProximityPrompts, ClickDetectors and DragDetectors, which exploiters can trigger at any frequency.
- **Trade-off:** A larger burst absorbs lag-spike bunching and legitimate combos but lets a spammer do more work at once; a small burst rejects honest bursts.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/client-server-boundary.md) [2](https://dev.to/hero_brian_e87c52f044251e/token-bucket-rate-limiting-for-roblox-remoteevents-15-lines-of-luau-jjg) [3](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent)
- **Linked challenges:** `pairs_with` `ch_roblox_remote_nan_payload`: Rate-limit first, then validate payloads.; `trades_off_against` `ch_fixed_window_boundary_burst`: Burst handling differs between bucket and fixed windows.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.66.

### Fixed-window rate limits admit double the limit at window boundaries (`ch_fixed_window_boundary_burst`)
- **Symptom:** A limiter set to N calls per window still lets about 2N calls through in a short span around the reset.
- **Fix:** Prefer a token bucket sized to the burst the server can absorb, or a sliding log or sliding-window counter; if using fixed windows, size downstream work for twice the limit.
- **Concrete settings & micro-insights:**
  - Fixed window allows boundary burst amplification of up to twice the configured limit: 100 requests at 12:00:59 plus 100 at 12:01:00 passes a 100-per-minute limit; the 2x factor is independent of window length.
  - Fixed window state is one counter plus a window id; token bucket state is a token count plus a timestamp, both O(1) updates.
  - Sliding log is exact but stores a timestamp per request, so an attacker inflating volume inflates memory; sliding-window counters keep two integers and approximate.
  - Token bucket capacity caps banked credit: capacity 20 with refill 10 per minute admits a burst of 20 then 10 more per minute, and idling two minutes still holds only 20.
  - Setting capacity equal to the refill makes a cold bucket behave like a fixed-window dump; set capacity to the burst you can absorb and refill to the sustained rate you can afford.
  - Queue-based leaky bucket smooths output at a constant rate and holds queued work; a meter-style 'leaky bucket' behaves like a token bucket with small capacity, so check the implementation rather than the name.
- **Trade-off:** Fixed windows are simplest but weakest at boundaries; sliding logs are exact but cost memory; token buckets allow controlled bursts by design.
- **Sources:** [1](https://blog.arcjet.com/rate-limiting-algorithms-token-bucket-vs-sliding-window-vs-fixed-window/) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/client-server-boundary.md)
- **Linked challenges:** `pairs_with` `ch_remote_token_bucket_rate_limit`: Token bucket is the usual alternative.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.6.

### A minimum-interval limiter drops legitimate high-rate updates that arrive bunched (`ch_stream_rate_limit_jitter_margin`)
- **Symptom:** Normal pose, aim or movement updates are dropped intermittently even though the client sends at the allowed rate.
- **Fix:** Choose a server minimum interval comfortably shorter than the client send interval, drop updates that arrive too soon, and reject non-finite or out-of-range values.
- **Concrete settings & micro-insights:**
  - Roblox server authority VR sample: the client sends head and hand poses over an UnreliableRemoteEvent every SEND_INTERVAL = 1/20 s, while the server accepts updates at MIN_UPDATE_INTERVAL = 1/60 s, described as well under the send interval so network jitter doesn't drop normal updates.
  - The same receiver rejects CFrames with NaN or infinite components and hands farther than MAX_HAND_DISTANCE_FROM_HEAD = 5 studs from the head.
  - Unreliable events can arrive out of order, so an occasional update may be older than the previous one; send relative poses (head relative to HumanoidRootPart, hands relative to head) so they stay meaningful on the server.
  - Roblox suggests 20-30 updates per second for such VR pose streams.
- **Trade-off:** A looser minimum interval tolerates jitter but allows short bursts above the intended rate; pair it with a token bucket if bursts matter.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/server-authority/index.md)
- **Linked challenges:** `pairs_with` `ch_remote_token_bucket_rate_limit`: Token buckets also absorb jitter bursts.; `pairs_with` `ch_roblox_vr_avatar_tracking_limits`: VR pose streaming limits.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.74.

### Server distance checks reject legitimate actions from laggy players (`ch_latency_tolerant_distance_checks`)
- **Symptom:** A player standing next to a shop, target or prompt is told they are out of range, mostly when their ping is high or they are moving.
- **Fix:** Validate distance on the server but allow extra margin that grows with latency and movement speed, or rewind positions; only test static obstructions for line of sight; anchor parts that carry prompts so clients cannot move them.
- **Concrete settings & micro-insights:**
  - Roblox client-server boundary docs: the position a client reports shooting from differs slightly from the server due to latency, so extra tolerance will need to be applied.
  - Line-of-sight checks for shots should only check static geometry to avoid valid shots being rejected due to latency.
  - ProximityPrompts, ClickDetectors and DragDetectors can be triggered by an exploiter from any distance; Enabled, MaxActivationDistance and RequiresLineOfSight can be changed on the client, and only the Triggered event of a ProximityPrompt has a server-side distance check.
  - If such objects are children of unanchored parts, an exploiter can take network ownership of the parent and move it to their character, bypassing distance checks; use anchored parts or the network ownership API plus server validation.
  - Roblox movement validation guidance: simple distance-over-time checks may suffice for competitive shooters but fail with vehicles, flight or complex interactions, and validation must account for network latency.
- **Trade-off:** More tolerance accepts honest laggy actions but widens the range an exploiter can act from; rewinding is more accurate but needs position history.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/client-server-boundary.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/network-ownership.md)
- **Linked challenges:** `pairs_with` `ch_lag_compensation_rewind`: Rewinding is the accurate alternative to a fixed margin.; `requires` `ch_roblox_remote_nan_payload`: Validate payload types before distance math.; `pairs_with` `ch_client_reported_hit_validation`: D06 client-reported hit validation.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.64.

### Ping-based tolerances are wrong because the ping value is misread (`ch_ping_measurement_for_tolerance`)
- **Symptom:** Latency compensation is about twice as generous or half as generous as intended, or spikes when one packet is late.
- **Fix:** Read the API contract: GetNetworkPing returns round-trip latency in seconds. Use RTT for full round-trip allowances, RTT/2 for one way, clamp extreme values, and smooth noisy samples.
- **Concrete settings & micro-insights:**
  - Roblox API reference: Player:GetNetworkPing returns the round-trip, isolated network latency of the player in seconds; it does not involve data deserialization or processing.
  - The reference notes it is useful for masking latency, such as adjusting the speed of throwing animations for projectiles.
  - Unity Netcode docs: information a client receives is RTT/2 late, and a shot at a target reaches the server another RTT/2 later, so the desync between the shot and the actual hit is a full RTT.
  - Design tolerance from the geometry of the check: a margin proportional to speed x time covers how far a moving player or target could have moved during the delay.
- **Trade-off:** Using RTT where one-way delay is meant doubles tolerance and the cheat window; using one-way where RTT is meant rejects honest actions.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Player.yaml) [2](https://raw.githubusercontent.com/Unity-Technologies/com.unity.multiplayer.docs/main/docs/learn/dealing-with-latency.md)
- **Linked challenges:** `requires` `ch_latency_tolerant_distance_checks`: Tolerances need a correct latency value.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.7.

### Server cooldowns reject legitimate actions that arrive bunched after lag (`ch_cooldown_arrival_bunching`)
- **Symptom:** A player attacks or uses an ability at the allowed pace, but the server drops some uses during or right after lag spikes.
- **Fix:** Enforce cooldowns on the server by sustained rate, but allow a bounded burst (token bucket) so bunched arrivals are not dropped; keep client cooldowns only as UX.
- **Concrete settings & micro-insights:**
  - Roblox docs: apply cooldowns on the client and enforce rate limits on the server; for interactions expected to take a minimum time, ensure clients are not completing them too quickly.
  - The docs' lightning example uses a per-player cooldown of COOLDOWN_TIME = 3 s measured with tick() at arrival, then a 100-stud range check; arrival-time checks see network bunching, not the client's send timing.
  - Token buckets allow a short burst and then enforce the refill rate, which absorbs actions that arrive together after a stall while still capping sustained spam.
  - Roblox server authority drops late inputs and reports reasons: too old (arrived late), out of order, or buffer full (network suddenly improved or server behind), showing that arrival timing varies independently of player intent.
- **Trade-off:** Burst allowance prevents false rejections but lets a cheater fire a few actions faster than the cooldown; cap the burst tightly.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/client-server-boundary.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/server-authority/techniques.md)
- **Linked challenges:** `pairs_with` `ch_remote_token_bucket_rate_limit`: Burst allowance handles bunching.; `pairs_with` `ch_roblox_processreceipt_idempotency`: D16 repeated client requests must also be idempotent.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.72.

### Lag compensation rewinds to the wrong moment because the shot time ignores interpolation (`ch_roblox_lagcomp_render_time_rewind`)
- **Symptom:** Server hit checks disagree with what the shooter saw by several studs on moving targets.
- **Fix:** Send the render timestamp of the target as the shooter saw it, convert it to server time, clamp the rewind window, and compare against the stored past position.
- **Concrete settings & micro-insights:**
  - Chrono lag compensation docs, tested at 16 studs/s target speed, median error: shot time (client sends GetServerTimeNow, server rewinds by arrival latency) 2-4 studs; ServerClock render time 0.001-0.3 studs; interpolation-buffer estimate (rewind = 2 x latency + buffer) 0.3-2 studs.
  - Shot time leaves out the interpolation buffer and the snapshot's trip to the shooter, so the rewind lands behind what the shooter saw.
  - ServerClock.ToServerTime clamps the result to the last second by default; the third argument sets the rewind limit. The interpolation-buffer method has no rewind limit, so clamp it.
  - Default MAX_SNAPSHOT_COUNT of 30 covers about 1.5 seconds at 20 Hz; times outside history return the nearest snapshot. STORE_SNAPSHOTS = true is needed for server-owned entities.
  - Chrono's hitscan example uses HIT_RADIUS = 3 studs around the rewound target position.
- **Trade-off:** Render-time rewind matches the shooter's view but trusts a client timestamp, so the server must clamp it; simpler shot-time rewind is easier but less accurate.
- **Sources:** [1](https://parihsz.github.io/Chrono/guides/lag-compensation/)
- **Linked challenges:** `requires` `ch_lag_compensation_rewind`: Builds on server rewind.; `pairs_with` `ch_snapshot_interpolation_buffer`: The interpolation delay is part of the rewind.; `pairs_with` `ch_client_reported_hit_validation`: D06.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.82.

### High-ping shooters hit targets behind cover because rewind is unbounded (`ch_rewind_window_limits_and_history`)
- **Symptom:** Players die after stepping behind cover, or hits against vehicles and props register differently from hits on players.
- **Fix:** Store a limited history, clamp the rewind time to a maximum, and decide explicitly which objects are rewound.
- **Concrete settings & micro-insights:**
  - Edgegap summary: Valve's Source engine stores at most one second of player location and animation history and rewinds only players by default; other entities can opt in, which Valve advises using sparingly.
  - Unity's Netcode for Entities keeps a history of up to 32 collision worlds, and queries that reach further back are clamped to the oldest.
  - Overwatch disables hit impact prediction above approximately 220 ms round-trip time and switches to extrapolation rather than rewinding a target so far back that a victim who dodged behind cover could still die.
  - Objects outside the history are judged where they are now, so shots at vehicles, doors or physics props can register differently unless added to the history.
  - SnapNet: Unreal's default smoothing and extrapolation of proxies means characters can be in places they never were on the server, so no stored timestamp matches the client's view; interpolation between two received updates lets the server recreate what the client rendered.
  - Edgegap reports that Riot caps how far back the VALORANT server rewinds, to keep extreme latency from becoming a weapon.
- **Trade-off:** Longer windows help high-ping shooters but hurt targets behind cover; shorter windows protect targets and make high-ping players lead shots.
- **Sources:** [1](https://edgegap.com/glossary/lag-compensation) [2](https://edgegap.com/blog/game-backend-deep-dive-overwatch-2016-netcode-architecture-rollback) [3](https://snapnet.dev/blog/performing-lag-compensation-in-unreal-engine-5)
- **Linked challenges:** `constrains` `ch_lag_compensation_rewind`: Caps how far rewind may go.; `pairs_with` `ch_roblox_lagcomp_render_time_rewind`: Clamp client-supplied render times.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.66.

### Client-driven targeting feels responsive but can be abused (`ch_client_driven_checks_server_sanity`)
- **Symptom:** A client picks targets or positions that the server would not allow, or latency makes the server see a different position than the client.
- **Fix:** Let the client drive low-impact selection for feel, but re-check range and validity on the server; use action anticipation (play the animation) instead of predicting outcomes the server may reject.
- **Concrete settings & micro-insights:**
  - Unity Netcode docs (Boss Room): click and AOE selection are client driven, but the AOE distance check is also done server side, so if latency makes the client click and server position differ too much, the server sanity-checks that the click is within range for its own state.
  - Rule of thumb from the same docs: ask 'Can the server correct me on this?' If it can, use server authority.
  - Action anticipation: play a melee swing animation client side while waiting for server confirmation; if the server does not confirm, only an animation played for nothing.
  - Predicting an invulnerability that the server may reject is frustrating when a sniper kills the player anyway; show a 'getting invulnerable' animation and wait for the server.
- **Trade-off:** Client-driven selection is responsive but needs server sanity checks; server-only decisions are consistent but feel delayed.
- **Sources:** [1](https://raw.githubusercontent.com/Unity-Technologies/com.unity.multiplayer.docs/main/docs/learn/dealing-with-latency.md)
- **Linked challenges:** `pairs_with` `ch_latency_tolerant_distance_checks`: Server re-check needs latency tolerance.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Interpolation delay stays at 100 ms even when the update rate rises (`ch_interp_delay_from_update_rate`)
- **Symptom:** Raising the snapshot or update rate does not reduce the view delay of remote players.
- **Fix:** Set the fixed interpolation floor to 0 and size the delay as a ratio of update intervals (default ratio 2), so delay = ratio / update rate.
- **Concrete settings & micro-insights:**
  - Source SDK 2013 code: GetClientInterpAmount() returns MAX(cl_interp, cl_interp_ratio / cl_updaterate).
  - Defaults in that code: cl_interp 0.1 (bounded 0.0 to 0.5), cl_interp_ratio 2.0, and cl_updaterate default 20, so 2/20 = 100 ms.
  - Derived from the formula with cl_interp 0 and ratio 2: 30 updates/s gives about 66.7 ms, 60 updates/s gives about 33.3 ms. With cl_interp left at 0.1, all of these stay at 100 ms.
  - The server can bound the ratio with sv_client_min_interp_ratio and sv_client_max_interp_ratio; the server knows each client's interpolation and adjusts lag compensation accordingly.
  - Source default tick: 15 ms timestep (66.67 ticks/s); the server never sends more updates than simulated ticks. Tick rates: 66 in CS:S, DoD:S and TF2, 60 in CS 1.6 and HL1, 30 in L4D, L4D2 and TFC.
- **Trade-off:** A smaller ratio lowers view delay but leaves less margin for lost snapshots; a fixed 100 ms floor is robust but wastes the benefit of higher update rates.
- **Sources:** [1](https://raw.githubusercontent.com/ValveSoftware/source-sdk-2013/master/src/game/client/cdll_bounded_cvars.cpp) [2](https://web.archive.org/web/2024/https://developer.valvesoftware.com/wiki/Source_Multiplayer_Networking) [3](https://web.archive.org/web/2024/https://developer.valvesoftware.com/wiki/Interpolation)
- **Linked challenges:** `pairs_with` `ch_snapshot_interpolation_buffer`: Refines buffer sizing by update rate.; `constrains` `ch_lag_compensation_rewind`: Server lag compensation accounts for client interpolation.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.72.

### Remote players hitch on lossy connections with a minimal interpolation buffer (`ch_interp_ratio_packet_loss_margin`)
- **Symptom:** Other players stutter or freeze briefly when packets drop, especially on Wi-Fi.
- **Fix:** Keep at least two snapshots of buffer, and raise the buffer to three or four update intervals for lossy connections.
- **Concrete settings & micro-insights:**
  - Valve interpolation page: players who suffer from packet loss may want to raise cl_interp_ratio to 3 (protects against one dropped packet) or even 4 (protects against two consecutive dropped packets).
  - The same page says the default minimum lerp of 100 ms was tuned for the era of dial-up modems, and recommends cl_interp 0 so lerp matches the update rate.
  - Source Multiplayer Networking: with 20 snapshots per second an update arrives about every 50 ms; the default 100 ms lerp means that if one snapshot is lost there are always two valid snapshots to interpolate between.
  - If more than one snapshot in a row is dropped, Source extrapolates linearly for at most 0.25 s (cl_extrapolate_amount).
  - Gaffer On Games: at 2-5% packet loss the delay that worked best was about 3x the send interval, plus jitter of typically one or two frames at 60 fps.
- **Trade-off:** More buffer survives loss but adds constant view delay that lag compensation must account for.
- **Sources:** [1](https://web.archive.org/web/2024/https://developer.valvesoftware.com/wiki/Interpolation) [2](https://web.archive.org/web/2024/https://developer.valvesoftware.com/wiki/Source_Multiplayer_Networking) [3](https://gafferongames.com/post/snapshot_interpolation/)
- **Linked challenges:** `pairs_with` `ch_interp_delay_from_update_rate`: Ratio and update rate set the delay.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.64.

### A fixed interpolation buffer is either too short on jittery links or too long on stable ones (`ch_adaptive_interpolation_buffer_jitter`)
- **Symptom:** Remote objects stutter on jittery connections, or feel delayed on stable ones, with one fixed buffer setting.
- **Fix:** Measure delivery-time jitter with an exponential moving average and adjust the buffer multiplier automatically, adding a safety tolerance.
- **Concrete settings & micro-insights:**
  - Mirror defaults: bufferTimeMultiplier 2 (local simulation is behind by sendInterval x multiplier), bufferLimit 32 snapshots.
  - Dynamic adjustment: intervalWithJitter = sendInterval + jitterStandardDeviation; multiplier = intervalWithJitter / sendInterval + dynamicAdjustmentTolerance.
  - dynamicAdjustmentTolerance default 1; the comments say 1 is realistically fine and 2 is very safe even for 20% jitter, which they call extreme.
  - Delivery time EMA duration default 2 seconds (1-2 s recommended).
  - Derived examples: with no jitter the multiplier is 1 + 1 = 2; if jitter standard deviation equals half a send interval, it is 1.5 + 1 = 2.5.
- **Trade-off:** Adaptive buffers track conditions but change view delay over time, which lag compensation and client timestamps must follow.
- **Sources:** [1](https://raw.githubusercontent.com/MirrorNetworking/Mirror/master/Assets/Mirror/Core/SnapshotInterpolation/SnapshotInterpolationSettings.cs) [2](https://raw.githubusercontent.com/MirrorNetworking/Mirror/master/Assets/Mirror/Core/SnapshotInterpolation/SnapshotInterpolation.cs)
- **Linked challenges:** `pairs_with` `ch_interp_timeline_catchup_slowdown`: Buffer changes are absorbed by timeline speed changes.; `pairs_with` `ch_snapshot_interpolation_buffer`: Adaptive sizing of the same buffer.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.8.

### Interpolated objects speed up, slow down or snap when clocks drift (`ch_interp_timeline_catchup_slowdown`)
- **Symptom:** Remote objects visibly accelerate, decelerate or jump when latency changes or clocks drift.
- **Fix:** Track drift with an exponential moving average and apply small quantized timescale changes only outside thresholds, keeping normal speed most of the time.
- **Concrete settings & micro-insights:**
  - Mirror defaults: catchupPositiveThreshold 1 and catchupNegativeThreshold -1, in frames worth of snapshots; catch-up begins when drift exceeds the positive threshold, slowdown when drift falls below the negative one.
  - catchupSpeed 0.02 (2% faster; comment says 1% is too slow) and slowdownSpeed 0.04 (4% slower, so the buffer does not run empty and jitter).
  - Drift is smoothed over driftEmaDuration 1 second; the timescale is quantized between default, catch-up and slowdown so speed is perfectly normal most of the time.
  - SnapNet: if the next snapshot is not available when needed, the client can stop updating the objects or extrapolate; both degrade the experience, so interpolation time should adapt to network conditions.
- **Trade-off:** Small speed changes hide drift but alter apparent motion speed slightly; snapping is instant but visible.
- **Sources:** [1](https://raw.githubusercontent.com/MirrorNetworking/Mirror/master/Assets/Mirror/Core/SnapshotInterpolation/SnapshotInterpolationSettings.cs) [2](https://raw.githubusercontent.com/MirrorNetworking/Mirror/master/Assets/Mirror/Core/SnapshotInterpolation/SnapshotInterpolation.cs) [3](https://snapnet.dev/blog/netcode-architectures-part-3-snapshot-interpolation/)
- **Linked challenges:** `pairs_with` `ch_adaptive_interpolation_buffer_jitter`: Drift handling complements adaptive buffers.; `pairs_with` `ch_interpolation_damping`: D05 smoothing of visual motion.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.8.

### Predicted local actions interact wrongly with interpolated remote objects (`ch_dual_time_streams_interaction`)
- **Symptom:** A player lands on an opponent's head or hits a moving object on their screen, but the server and others see a miss.
- **Fix:** Keep tightly interacting objects in the same time stream (predict them or use rollback), design slower interactions, or use backwards reconciliation for hits.
- **Concrete settings & micro-insights:**
  - SnapNet: interpolated objects are shown at a moment in the past and predicted objects at an expected future moment; objects align in time only within the same stream.
  - A predicted character dodging an interpolated projectile may be hit on the server before the dodge arrives; predicting the projectile aligns it with the character.
  - Stomping an interpolated opponent targets where they were; the flattened result appears only when the client interpolates to that snapshot, delayed by the player's latency.
  - Quake III players had to lead targets because hitscan shots were processed against later server state; backwards reconciliation rewinds to what the shooter saw.
  - Rocket League's predecessor used snapshot interpolation, and Psyonix moved to rollback because predicted cars interacted badly with an interpolated ball.
- **Trade-off:** Snapshot interpolation needs no input delay and scales to many players, but direct physical interactions between predicted and interpolated objects are inconsistent.
- **Sources:** [1](https://snapnet.dev/blog/netcode-architectures-part-3-snapshot-interpolation/)
- **Linked challenges:** `pairs_with` `ch_lag_compensation_rewind`: Backwards reconciliation addresses hitscan mismatch.; `trades_off_against` `ch_rollback_input_delay_budget`: Rollback keeps interacting objects consistent at the cost of determinism.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.85, novelty 0.7.

### Physics objects look jittery for clients when the server owns them (`ch_roblox_server_owned_physics_jitter`)
- **Symptom:** Unanchored parts or mechanisms stutter or feel delayed on players' screens after ownership is forced to the server.
- **Fix:** Use SetNetworkOwner(nil) conservatively for objects clients must not manipulate; otherwise use SetNetworkOwnershipAuto so nearby clients simulate parts.
- **Concrete settings & micro-insights:**
  - Roblox docs: manually calling SetNetworkOwner(nil) for the server on gameplay-critical objects may result in jittery physics interactions for clients, so do so conservatively.
  - By default the server owns parts; automatic ownership assigns an unanchored part to a client based on the client's hardware capacity and the player's character proximity, so parts close to a player are more likely to be player-owned.
  - The server always owns anchored parts and ownership cannot be changed while anchored; unanchoring a lone assembly loses its previous ownership and returns it to automatic handling.
  - Setting ownership on one assembly of an unanchored mechanism sets the same ownership for every assembly in that mechanism.
  - Studio visualization: green means your client owns and simulates the part; red is a buffer zone where your client simulates it but another peer owns it; white/grey means server or another client owns it; black means no owner and physics will not apply.
- **Trade-off:** Server ownership protects gameplay-critical physics from client manipulation but costs responsiveness and can look jittery; client ownership is smooth for the owner but exploitable.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/physics/network-ownership.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/BasePart.yaml)
- **Linked challenges:** `trades_off_against` `ch_roblox_client_owned_movement_authority`: Security versus responsiveness of ownership.; `pairs_with` `ch_roblox_vehicle_driver_ownership`: Vehicle ownership assignment.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.7.

### Vehicle controls lag because a passenger owns the vehicle (`ch_roblox_vehicle_driver_ownership`)
- **Symptom:** The driver of a car or the rider of a vehicle feels delayed or unresponsive controls when someone else sat first.
- **Fix:** On VehicleSeat occupant change, call SetNetworkOwner(driver); when the driver leaves, call SetNetworkOwnershipAuto(). Assign loose parts on top of the vehicle to the same client.
- **Concrete settings & micro-insights:**
  - Roblox docs: if a passenger sits in the Seat and then another player jumps into the VehicleSeat, the passenger gains physical ownership of the entire vehicle because they entered first; the driver waits several network cycles before input is recognized.
  - The documented fix listens to the VehicleSeat Changed event for Occupant, sets the driver as owner, and reverts to automatic ownership when the seat is empty.
  - Loose BaseParts on top of a vehicle should be assigned to the same client that controls the vehicle for smooth, responsive behavior.
  - SetNetworkOwner sets ownership for the part and all connected parts; passing nil makes the server the owner.
- **Trade-off:** Giving the driver ownership makes driving responsive but lets that client simulate the vehicle physics, which needs server checks for competitive play.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/physics/network-ownership.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/BasePart.yaml)
- **Linked challenges:** `pairs_with` `ch_roblox_server_owned_physics_jitter`: Ownership choice affects feel.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.66.

### Client-owned parts are teleported, flung, or used to fake Touched events (`ch_roblox_owned_part_exploit_surface`)
- **Symptom:** Objects fly away or fling players, parts pass through walls, or a sword damages players across the map.
- **Fix:** Set critical unanchored parts to server ownership or disable automatic ownership, and on the server check distance and state before honoring Touched-driven damage or pickups.
- **Concrete settings & micro-insights:**
  - Roblox docs: Roblox cannot verify physics calculations when a client owns a BasePart; clients can send bad data such as teleporting the part, making it go through walls or fly around.
  - Touched events are tied to network ownership: a client can fire Touched on a part it owns and send it to the server even if the server doesn't see contact, for example making a sword deal damage across the map.
  - An exploiter can teleport to quickly gain ownership and control of as many unanchored parts as the server allows.
  - Security docs advise that gameplay-critical fully unanchored parts or assemblies use the network ownership API to manually set ownership or turn off automatic ownership.
  - Ownership mismatch check in the movement validator flags a root whose GetNetworkOwner() is a different player.
- **Trade-off:** Server ownership of many parts increases server physics load and can add jitter; client ownership spreads load but expands the exploit surface.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/physics/network-ownership.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/network-ownership.md) [3](https://raw.githubusercontent.com/rayanux/roblox-movement-anticheat/main/src/ServerScriptService/App/SubServices/PhysicsChecks.lua)
- **Linked challenges:** `pairs_with` `ch_roblox_client_owned_movement_authority`: Same ownership trust problem.; `requires` `ch_server_authoritative_validation`: Touched gameplay needs server checks.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.68.

### Server-authoritative Roblox games show sudden corrections or mispredicted effects (`ch_roblox_server_authority_misprediction`)
- **Symptom:** Characters or balls jump or rubber-band when the server corrects a prediction, or effects play for events that never happened.
- **Fix:** Separate rendering from simulation and smooth corrections, store gameplay state in replicated attributes written inside BindToSimulation, use time() for simulation time, and design mechanics with anticipation.
- **Concrete settings & micro-insights:**
  - Setup requires Workspace.AuthorityMode = Server, which also sets NextGenerationReplication, PlayerScriptsUseInputActionSystem, SignalBehavior Deferred, UseFixedSimulation and StreamingEnabled.
  - Doc diagram: the client simulates 2 frames ahead of the server; input for frame 3 arrives on time, server state for frame 3 reaches the client on frame 7, and the client resets to frame 3 and resimulates frames 4, 5 and 6.
  - Position smoothing sample uses a massless, anchored, non-collidable renderer clone tracking the simulated part with SmoothDamp smoothTime 0.07; the Soccer template smooths the ball only when the simulated ball jumped far enough from the rendered ball.
  - Attributes on predicted instances trigger rollback on mismatch; only the first 64 attributes replicate, names at most 50 characters, string values at most 50 characters.
  - Use time() inside simulation: it is synchronized and rewinds during resimulation; tick(), os.time() and os.clock() are local and do not roll back.
  - By default other players' inputs are not forwarded, so other humanoids render slightly in the past without mispredicting; racing games can store inputs in attributes so other cars are predicted.
  - Design: slower acceleration and delayed effects (a fuse before an explosion) make network artifacts less noticeable.
- **Trade-off:** Server authority prevents movement cheats but adds prediction, rollback and rendering complexity, and some features such as Tools and VR AvatarGestures are not fully supported.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/server-authority/index.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/server-authority/techniques.md)
- **Linked challenges:** `solves` `ch_roblox_client_owned_movement_authority`: Removes client-owned movement.; `pairs_with` `ch_client_prediction_reconciliation`: Same prediction and reconciliation pattern.; `requires` `ch_fixed_timestep_input`: D05 fixed simulation step.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.8.

### Server-authoritative Roblox play feels laggy and the cause is unclear (`ch_roblox_server_authority_diagnostics`)
- **Symptom:** Corrections or dropped inputs happen often, but it is unclear whether the network, the client or the server is at fault.
- **Fix:** Open the visualizer (Ctrl+Shift+F6) and read prediction success, input accept rate, step delta, server heartbeat FPS and input drop reasons.
- **Concrete settings & micro-insights:**
  - Instance prediction success rate is the percentage of correctly predicted instances over the last 8 seconds.
  - Input accept rate is the percentage of all players' inputs that arrived on time on the server.
  - Client-server step delta is the number of frames between client and server including join time; its stability reflects connection stability.
  - RCC heartbeat FPS is the server simulation frame rate; below 59 the server cannot keep up and quality degrades.
  - Input drop reasons: too old (late arrival), out of order (rearranged and discarded), buffer full (network suddenly improved or server could not keep up).
  - Automatic prediction radius can be visualized with Are Regions Enabled (Alt+S); the green cylinder grows and shrinks with device performance.
- **Trade-off:** Diagnostics identify the cause but tuning still trades prediction scope against client performance.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/server-authority/techniques.md)
- **Linked challenges:** `verifies` `ch_roblox_server_authority_misprediction`: Visualizer measures prediction health.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.78.

### Snapshots are too large because positions, velocities and rotations are sent as full floats (`ch_snapshot_quantization_position_orientation`)
- **Symptom:** Bandwidth is dominated by per-object transforms sent as 32-bit floats.
- **Fix:** Quantize orientation with smallest-three, bound and quantize velocity and position, and drop fields that interpolation does not need at high send rates.
- **Concrete settings & micro-insights:**
  - Gaffer: uncompressed cube state is 321 bits (quaternion 128, linear velocity 96, position 96, interacting 1).
  - Smallest three: send the index of the largest quaternion component in 2 bits and the other three in [-0.707107, +0.707107]; 9 bits per component gives 2 + 9 + 9 + 9 = 29 bits instead of 128.
  - Linear velocity bounded to 32 m/s with 32 values per m/s: 11 bits per component, 33 bits total; an 'at rest' bit skips velocity for stationary cubes.
  - Position bounded to [-256, 255] m horizontally and [0, 32] m vertically at 512 values per metre (about 2 mm): 18 + 18 + 14 = 50 bits instead of 96; cube state drops to 80 bits.
  - SnapNet example: a world under 1 km cubed at 1 cm precision needs 17 bits per axis ([0, 131071]); health 0-100 fits in 7 bits.
  - Gaffer snapshot compression: at 10 snapshots/s the minimum interpolation delay is 100 ms, 150 ms with jitter, and 250-350 ms to cover one or two lost packets; uncompressed 60 Hz snapshots of 901 cubes cost 17.37 megabits per second against a 256 kilobits per second target.
- **Trade-off:** Coarser quantization saves bits but causes visible stepping or snapping; precision must match what interpolation and gameplay need.
- **Sources:** [1](https://gafferongames.com/post/snapshot_compression/) [2](https://snapnet.dev/blog/netcode-architectures-part-3-snapshot-interpolation/)
- **Linked challenges:** `pairs_with` `ch_snapshot_delta_baseline_acks`: Quantization combines with delta compression.; `pairs_with` `ch_snapshot_interpolation_buffer`: Compression pays for higher send rates that shrink interpolation delay.; `pairs_with` `ch_large_world_precision_jitter`: D07 precision far from origin affects quantized positions.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.88, novelty 0.7.

### Every snapshot resends unchanged objects (`ch_snapshot_delta_baseline_acks`)
- **Symptom:** Bandwidth stays high even when most objects are stationary.
- **Fix:** Have receivers ack the latest snapshot, encode against the most recent acked baseline, and choose between changed-bit masks and changed-object indices per snapshot.
- **Concrete settings & micro-insights:**
  - Gaffer: the big win is one bit 'not changed' for an object identical to the baseline; the receiver continually acks its most recent snapshot, so the steady-state baseline is roughly RTT in the past.
  - Before the first ack, a flag marks snapshots encoded relative to the known initial state, or the initial state is sent as one block.
  - 901 unchanged bits per snapshot at 60 packets/s is 54 kbps; sending only changed cubes with a 10-bit index is cheaper when 90 or fewer cubes changed, and a header bit selects the encoding.
  - Relative index offsets use 4 bits for [1,8], 7 bits for [9,40] and 12 bits for [41,900], averaging 5.5 bits per index.
  - Delta positions: 1 bit small per component, 5 bits for [-16,+15] or 9 bits for [-256,+255], else absolute 50 bits; average 26.1 bits per changed position. Delta smallest-three averaged 23.3 bits, 80.3% of absolute.
  - Source sends delta snapshots of changes since the last acknowledged update; full snapshots are usually sent only at start or after heavy packet loss for a couple of seconds.
- **Trade-off:** Delta compression saves large amounts of bandwidth but requires per-client baselines and acks, and makes packet generation per client more expensive.
- **Sources:** [1](https://gafferongames.com/post/snapshot_compression/) [2](https://web.archive.org/web/2024/https://developer.valvesoftware.com/wiki/Source_Multiplayer_Networking)
- **Linked challenges:** `pairs_with` `ch_snapshot_quantization_position_orientation`: Quantize before delta encoding.; `constrains` `ch_snapshot_mtu_and_per_client_cost`: Per-client deltas cost server CPU.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.88, novelty 0.72.

### Unreal replicated vectors send full doubles when centimetre precision is enough (`ch_unreal_packed_vector_quantization`)
- **Symptom:** Hit locations, velocities or positions use far more bandwidth than their needed precision.
- **Fix:** Use FVector_NetQuantize (whole units), NetQuantize10 (one decimal) or NetQuantize100 (two decimals) according to needed precision.
- **Concrete settings & micro-insights:**
  - An FVector is three doubles, 24 bytes or 192 bits in memory.
  - SerializePackedVector multiplies each component by the scale (1, 10 or 100), rounds to integers, computes the bit count needed for the largest component, writes scale and bit count, then writes the components with that bit count.
  - Example: location (0, 0, 1) as FVector_NetQuantize takes 7 bits for scale and bit count plus 3 bits for X, Y, Z, 10 bits instead of 192.
  - Example: (-4512.34, 194.10, -368.125) as NetQuantize10 becomes integers (-451234, 19410, -36813) with 20 bits per component, 67 bits total (the article writes 'bytes' but the values are bits).
  - Unreal units are centimetres, so whole-number rounding gives 1 cm precision, one decimal 1 mm, two decimals 0.1 mm.
- **Trade-off:** Lower precision saves bandwidth but can cause visible snapping for fast or precise objects.
- **Sources:** [1](https://www.unrealcode.net/Networking10Quantization/)
- **Linked challenges:** `pairs_with` `ch_snapshot_quantization_position_orientation`: Same quantization principle.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.7.

### Server bandwidth and CPU grow with every entity checked against every player (`ch_interest_management_spatial_hash`)
- **Symptom:** Bandwidth and server CPU climb as player and entity counts grow, even for objects players cannot see.
- **Fix:** Partition the world into grid cells, rebuild observers periodically, and size the visibility range larger than the camera view.
- **Concrete settings & micro-insights:**
  - Mirror spatial hashing: entities go into a grid and each connection receives its cell plus the 8 neighbours; early uMMORPG tests found it 30x faster than distance checking.
  - Defaults in Mirror code: visRange 30, grid resolution = visRange / 2, rebuildInterval 1 second.
  - Checks are on two dimensions only (XZ for 3D, XY for 2D), which is faster but ignores vertical distance.
  - Unlike scene or match interest management, spatial hashing rebuilds all entities every interval; if objects flicker or mis-position, decrease the interval.
  - SnapNet: snapshots larger than the MTU are fragmented, and losing one fragment loses the whole snapshot, so the chance of losing a snapshot grows quickly with fragment count.
- **Trade-off:** Smaller visibility ranges save bandwidth but can pop objects in and out; frequent rebuilds cost CPU.
- **Sources:** [1](https://mirror-networking.gitbook.io/docs/manual/interest-management/spatial-hashing) [2](https://raw.githubusercontent.com/MirrorNetworking/Mirror/master/Assets/Mirror/Components/InterestManagement/SpatialHashing/SpatialHashingInterestManagement.cs) [3](https://snapnet.dev/blog/netcode-architectures-part-3-snapshot-interpolation/)
- **Linked challenges:** `pairs_with` `ch_snapshot_delta_baseline_acks`: Relevancy reduces what deltas must include.; `pairs_with` `ch_chunk_streaming_hitch_budget`: D07 spatial partitioning.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### Large snapshots fragment, and per-client delta encoding dominates server CPU (`ch_snapshot_mtu_and_per_client_cost`)
- **Symptom:** Snapshots stop arriving under mild packet loss as worlds grow, or server CPU is spent mostly on building packets.
- **Fix:** Keep snapshots within packet limits through compression and relevancy, and cache shared work when generating per-client deltas.
- **Concrete settings & micro-insights:**
  - SnapNet: if snapshots exceed the MTU they are fragmented, and if a single fragment is lost the entire snapshot fails to arrive; the probability gets exponentially worse as fragments grow.
  - Delta encoding requires a unique payload per client because snapshots are encoded from each client's most recently acknowledged snapshot and relevancy differs per client.
  - SnapNet example: 4 players give 16 object deltas, 8 players give 64, so doubling players roughly quadruples packet generation time.
  - General compression such as Huffman, arithmetic coding or Oodle Network often needs a model trained on sample traffic; without retraining, payloads can become larger than uncompressed.
  - Gaffer: context-aware arithmetic coding beat his best bit-packed result by 25%.
- **Trade-off:** More compression and relevancy reduce packet size and loss risk but add CPU and complexity.
- **Sources:** [1](https://snapnet.dev/blog/netcode-architectures-part-3-snapshot-interpolation/) [2](https://gafferongames.com/post/snapshot_compression/)
- **Linked challenges:** `pairs_with` `ch_interest_management_spatial_hash`: Relevancy limits snapshot size.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.74.

### Saving game state every frame is too expensive for rollback (`ch_rollback_sparse_saving_tradeoff`)
- **Symptom:** Rollback sessions spend too much CPU or memory saving large states every frame.
- **Fix:** If saving is expensive compared with advancing, enable sparse saving and accept resimulating from the last confirmed frame; otherwise keep per-frame saves.
- **Concrete settings & micro-insights:**
  - GGRS docs: by default the state is saved on every frame advance; for a prediction window of 8, GGRS keeps up to 9 save slots (current frame + 8 predicted).
  - Sparse saving saves only the last confirmed frame, at most one save per update tick instead of one per frame, but a misprediction must resimulate from that older save.
  - Use sparse saving when saving state is expensive, such as large states or serialization to a buffer; if saves are cheap it may increase average rollback cost.
  - GGRS source: in sparse mode a rollback loads the last saved frame instead of the first incorrect frame, and saves only when the resimulation reaches the minimum confirmed frame.
  - Sparse saving is ignored in lockstep mode (max_prediction 0) and cannot be used with SyncTestSession, which returns InvalidRequest.
- **Trade-off:** Fewer saves reduce per-frame cost but lengthen each rollback; per-frame saves cost more but restore closer frames.
- **Sources:** [1](https://raw.githubusercontent.com/gschup/ggrs/main/docs/sparse-saving.md) [2](https://raw.githubusercontent.com/gschup/ggrs/main/src/sessions/p2p_session.rs)
- **Linked challenges:** `requires` `ch_rollback_determinism`: Saves must restore exactly.; `pairs_with` `ch_rollback_input_delay_budget`: Save cost feeds the resimulation budget.; `pairs_with` `ch_desync_replay_divergence_tooling`: D14 desync tooling; sparse saving is incompatible with GGRS sync tests.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.8.

### Rollback save and load is slow or desyncs because too much or hidden state is involved (`ch_rollback_state_scope_and_serialization`)
- **Symptom:** Saving state takes too long, or rollbacks desync because some state was not saved or pointers broke after loading.
- **Fix:** Isolate game state in one structure, save only what affects simulation, handle dynamic memory with offsets, and represent effects as rollback-tracked events.
- **Concrete settings & micro-insights:**
  - GGPO guide: for most games the state to save is a tiny fraction of the whole game; renderers, lookup tables, textures, sound data and code are constant or not involved and need not be saved.
  - Encapsulating all game state in a single C structure makes save and load trivial.
  - Dynamically allocated memory needs pointer rebasing on load; using base plus offset references reduces the number of pointers to fix.
  - Static local variables in C are hidden state that must be converted into saved state.
  - SnapNet: audio and particle state may be hard or infeasible to save; track that an effect occurred and cancel it if it was mispredicted, or let very short effects play out.
  - Ars Technica: Michael Stallone of NetherRealm estimated two man-years to build and optimize serialization in Mortal Kombat X when retrofitting rollback; the whole retrofit took about eight man-years over 10 months, while Skullgirls added GGPO in about two weeks early in development.
- **Trade-off:** Saving less state is faster but missing any simulation-relevant state causes desyncs; retrofitting serialization late is costly.
- **Sources:** [1](https://raw.githubusercontent.com/pond3r/ggpo/master/doc/DeveloperGuide.md) [2](https://snapnet.dev/blog/netcode-architectures-part-2-rollback) [3](https://arstechnica.com/gaming/2019/10/explaining-how-fighting-games-use-delay-based-and-rollback-netcode/)
- **Linked challenges:** `requires` `ch_rollback_determinism`: All simulation state must be saved.; `pairs_with` `ch_rollback_sparse_saving_tradeoff`: Smaller state makes saves cheaper.; `requires` `ch_cross_platform_determinism`: D05 determinism.; `pairs_with` `ch_deterministic_replay_bug_reports`: D14 replay and determinism testing.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.72.

### Rollbacks get expensive when objects are created, destroyed or mostly unchanged (`ch_rollback_partial_restore_and_deferred_deletion`)
- **Symptom:** Rollbacks hitch when many objects are restored, or destroying short-lived objects such as projectiles causes large costs when rolling back.
- **Fix:** Keep objects in structures that can restore only changed slots, and keep removed objects alive until no rollback can reach the frame where they existed.
- **Concrete settings & micro-insights:**
  - Hacker News discussion of incremental rollback: with state stored in slot maps, if 1000 slots exist and only 10 changed, only those 10 are rolled back; the physics engine itself supports rolling back a subset of the world.
  - Iron Galaxy engineer on Ars Technica: if a projectile disappears a short distance ahead, rolling back to when it existed makes removing it add a huge performance debt; save projectiles cleverly and do not destroy them until long enough in the future.
  - Same interview: work that fits in 16 ms once may need to fit in about 1 ms if simulated 10 times in a single frame.
  - Killer Instinct QA tested with 20% packet loss and 150 ms latency always on.
- **Trade-off:** Partial restore and deferred deletion save CPU but add bookkeeping and memory for objects kept alive.
- **Sources:** [1](https://news.ycombinator.com/item?id=47991280) [2](https://arstechnica.com/gaming/2019/10/explaining-how-fighting-games-use-delay-based-and-rollback-netcode/)
- **Linked challenges:** `pairs_with` `ch_rollback_state_scope_and_serialization`: Both reduce rollback cost.; `pairs_with` `ch_ecs_entity_lifetime`: Entity lifetime handling affects rollback.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.82.

### Players set input delay to 0 and every button press causes a visible rollback (`ch_rollback_fixed_input_delay_choice`)
- **Symptom:** Remote attacks skip startup frames or teleport on almost every input, even on decent connections.
- **Fix:** Use a small fixed input delay chosen for the average connection rather than letting players pick 0, and let prediction cover the remaining latency.
- **Concrete settings & micro-insights:**
  - Iron Galaxy (Ars Technica): early rollback games let users set delay and players set it to 0; with proper timesync, the other player's input then always arrives in the past, so every button press causes a rollback.
  - Killer Instinct always adds three frames of delay, giving 45 ms for the input to reach the other side, so pings up to 90 ms have no rollbacks; one or two frames of rollback are described as pretty invisible.
  - A designer noted three frames of delay gives 90 ms with basically nothing noticeable, and 150 ms ping then needs only a couple of rollback frames.
  - Three frames missing from the front of a 10-frame jab is less noticeable than from a 3-frame jab; Killer Instinct's fastest normal hits on the fifth frame.
  - Fast air dashes that travel far in their first frames make characters warp during rollback; two or three stationary or slower startup frames with the same total duration reduce artifacts.
  - Ars Technica: before switching to rollback, Mortal Kombat X's delay-based netcode fluctuated between five and 20 frames of delay, and spikes inflated delay for many seconds; Killer Instinct allowed online sets between Singapore and the Eastern US at connections approaching 200 ms ping.
- **Trade-off:** Fixed delay adds constant latency but removes most rollbacks; zero delay feels instant locally but shows frequent corrections to the opponent's actions.
- **Sources:** [1](https://arstechnica.com/gaming/2019/10/explaining-how-fighting-games-use-delay-based-and-rollback-netcode/)
- **Linked challenges:** `pairs_with` `ch_rollback_input_delay_budget`: Adds shipped-game delay choices.; `pairs_with` `ch_rollback_prediction_limit_stall`: Delay reduces how often prediction limits are hit.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.7.

### Rollback game stalls or skips frames when remote inputs are late for too long (`ch_rollback_prediction_limit_stall`)
- **Symptom:** The game freezes, skips frames or ignores inputs during a network stall.
- **Fix:** Set a prediction window that bounds inconsistency, handle the 'prediction threshold' result by not advancing, and use time-sync slowdown so peers stay close.
- **Concrete settings & micro-insights:**
  - GGPO header defines GGPO_MAX_PREDICTION_FRAMES as 8.
  - GGPO sync.cpp: local input is rejected at the prediction barrier when the frame count is at least max prediction frames and frames behind the last confirmed frame is at least that many.
  - GGPO guide: if ggpo_synchronize_inputs does not return GGPO_OK, do not advance; this usually means packets stopped arriving and the prediction limit was reached.
  - GGRS defaults: max prediction window 8, input delay 0; when frames ahead of the last confirmed frame reach max_prediction, the frame is skipped ('Prediction Threshold reached').
  - GGRS input queue length is 128, so MAX_INPUT_DELAY is 127 frames.
- **Trade-off:** A larger prediction window tolerates longer stalls before freezing but allows more inconsistency and longer resimulations.
- **Sources:** [1](https://raw.githubusercontent.com/pond3r/ggpo/master/src/include/ggponet.h) [2](https://raw.githubusercontent.com/pond3r/ggpo/master/src/lib/ggpo/sync.cpp) [3](https://raw.githubusercontent.com/pond3r/ggpo/master/doc/DeveloperGuide.md) [4](https://raw.githubusercontent.com/gschup/ggrs/main/src/sessions/p2p_session.rs) [5](https://raw.githubusercontent.com/gschup/ggrs/main/src/input_queue.rs) [6](https://docs.rs/ggrs/latest/ggrs/struct.SessionBuilder.html)
- **Linked challenges:** `pairs_with` `ch_rollback_input_delay_budget`: Window and delay jointly bound rollback.; `pairs_with` `ch_rollback_timesync_wait_recommendation`: Time sync reduces running ahead.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.7.

### One peer runs ahead of the other and sees more rollbacks (`ch_rollback_timesync_wait_recommendation`)
- **Symptom:** One player consistently experiences more rollbacks or delay than the other.
- **Fix:** Track how far ahead each peer is, and when a peer is ahead by at least the minimum, have it pause for the recommended frames; rate-limit recommendations.
- **Concrete settings & micro-insights:**
  - GGRS source: RECOMMENDATION_INTERVAL is 60 frames and MIN_RECOMMENDATION is 3 frames ahead.
  - When the current frame passes the next recommendation frame and frames_ahead is at least 3, GGRS emits WaitRecommendation with skip_frames equal to frames_ahead, then waits 60 frames before recommending again.
  - Overwatch uses time dilation instead: when the server detects input starvation it tells the client to simulate slightly faster, treating a 16 ms step as about 15.2 ms, to build up the server input buffer, then dilates back.
  - Overwatch clients bundle every input since the last acknowledged movement state, a sliding window traced to QuakeWorld, so a lost packet is repaired by the next one.
- **Trade-off:** Slowing the faster peer equalizes rollbacks but briefly changes game speed.
- **Sources:** [1](https://raw.githubusercontent.com/gschup/ggrs/main/src/sessions/p2p_session.rs) [2](https://edgegap.com/blog/game-backend-deep-dive-overwatch-2016-netcode-architecture-rollback)
- **Linked challenges:** `pairs_with` `ch_rollback_prediction_limit_stall`: Keeping peers close avoids prediction limits.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.82.

### Wave 4 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Source interpolation delay = MAX(cl_interp, cl_interp_ratio / cl_updaterate); defaults cl_interp 0.1, ratio 2, updaterate 20. Set cl_interp 0 so higher update rates reduce delay; ratio 3 protects against one dropped packet, 4 against two in a row.
- Mirror adaptive buffer multiplier = (sendInterval + jitter std dev) / sendInterval + tolerance (default tolerance 1, default multiplier 2); drift correction speeds playback 2% or slows it 4% outside a one-interval threshold.
- Roblox movement checks: client owns its character; use averaged horizontal speed against WalkSpeed x multiplier + margin, streaks, grace windows, and scored corrections before kicks. One open-source default set: 20 Hz server sampling, x1.30 + 5 studs/s, streak 4, teleport 22 studs.
- Rate limits: token bucket per player per remote; fixed windows can admit 2x the limit across a boundary. For fixed-rate streams, set the server minimum interval well below the send interval (1/60 s vs 1/20 s in Roblox's VR pose sample).
- Player:GetNetworkPing() returns round-trip latency in seconds.
- Lag compensation: send the target render time rather than shot arrival time; Chrono measured median error 2-4 studs vs 0.001-0.3 studs at 16 studs/s. Clamp rewinds (Chrono default last second; Source stores one second).
- Bandwidth: smallest-three orientation 29 bits, quantized position 50 bits in Gaffer's example; delta baselines are about RTT old; snapshots above the MTU fragment and one lost fragment loses the snapshot.
- Rollback: GGRS sparse saving saves only the minimum confirmed frame; GGPO and GGRS cap prediction at 8 frames; Killer Instinct uses a fixed 3-frame input delay.

### Wave 6 challenge nodes (30)

Merged from the Wave 6 parallel research streams (December 29, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Roblox saves silently fail with 'request dropped, throttled request queue was full' (errors 301-306) (`fm_roblox_datastore_throttle_queue_dropped`)
- **Symptom:** Players lose recent progress or purchases, and the output shows errors such as '302: SetAsync request dropped. Request was throttled, but throttled request queue was full' or 304 for UpdateAsync.
- **Fix:** Stop sending one DataStore request per gameplay event. Keep player data in server memory, save on a staggered interval, on leave and on shutdown, queue requests per key, and check GetRequestBudgetForRequestType before non-critical writes.
- **Concrete settings & micro-insights:**
  - Each of the four request queues (Set, Ordered set, Get, Ordered get) holds 30 requests; when a queue is full, further requests fail with error codes 301-306 and are dropped entirely.
  - A throttled request keeps yielding while queued; if the key itself is throttled, the request is queued but temporarily skipped.
  - Experience-wide standard limits per minute: reads 300 + concurrentUsers x 40, writes 300 + concurrentUsers x 20, lists 300 + concurrentUsers x 2, removes 300 + concurrentUsers x 40. UpdateAsync consumes both the read and write budgets.
  - Default per-server limits per minute: standard reads and writes 60 + numPlayers x 40 each, lists 5 + numPlayers x 2. Servers get a one-time startup burst; SetRateLimitForRequestType can change these limits.
  - Game servers and Open Cloud share the experience-level budget, so an admin or migration script can throttle live saves.
  - Studio Run mode uses a separate set of static limits that may be lower than configured limits; the docs recommend Team Create when testing rate limits.
  - Self-check: Count DataStore calls per player per minute in a multi-client Studio or test-server run; fail if any key is written more than once per autosave interval outside purchases, leaves and shutdown, and fail on any 301-306 error in the log.
- **Trade-off:** Buffering in memory cuts requests but widens the window of progress lost on a crash; shorter autosave intervals shrink that window but spend budget.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/error-codes-and-limits.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/best-practices.md)
- **Linked challenges:** `pairs_with` `ch_roblox_datastore_ordered_retries`: Ordered per-key retries after throttling.; `pairs_with` `ch_roblox_session_lock_shutdown`: Throttled final saves delay lock release.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.45.

### One shared Roblox DataStore key gets throttled (KeyThrottled) when many servers read or write it (`fm_roblox_datastore_per_key_throughput`)
- **Symptom:** A global value such as event weather, a shared counter or a leaderboard stops updating or errors once the game is busy, even though each server writes rarely.
- **Fix:** Keep per-player data under per-player keys. For shared read-mostly data, copy it to a fixed set of shard keys and assign each server a shard; for shared writes, batch them on one server or move fast-changing shared state to MemoryStore.
- **Concrete settings & micro-insights:**
  - Per-key throughput, across all servers, over the last 60 seconds: reads 25 MB per minute, writes 4 MB per minute. UpdateAsync counts against both read and write throughput.
  - Throughput is rounded up to the next kilobyte for every request, so many tiny writes cost at least 1 KB each.
  - A fixed 6-second write cooldown per key is not listed on the current limits page; ProfileStore's documentation says the outdated 7 second DataStore queue was replaced by a queue that runs calls to the same key as soon as earlier calls finish. Treat a fixed 6-second cooldown as legacy guidance.
  - Sharding read copies helps only per-key read throttling; it does not raise write throughput or the experience or server budgets, and copies are not updated atomically.
  - Heavy traffic to one data store can also throttle at the internal partition level; throttling shows as DatastoreThrottled or KeyThrottled.
  - Self-check: Log bytes written per key per rolling 60 s (rounded up to 1 KB per request); warn above 50% of 4 MB/min writes or 25 MB/min reads for any single key.
- **Trade-off:** Sharded copies spread reads but add writes and temporary disagreement between copies.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/error-codes-and-limits.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/best-practices.md) [3](https://madstudioroblox.github.io/ProfileStore/)
- **Linked challenges:** `pairs_with` `fm_roblox_datastore_throttle_queue_dropped`: Per-key throttling feeds the request queues.; `pairs_with` `ch_trade_leave_before_save_duplication`: A single global item index is a hot, oversized key (D06).
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.55.

### A Roblox verification read right after a failed save returns the old value (`fm_roblox_datastore_getasync_stale_cache`)
- **Symptom:** After a save error the game re-reads the key to see whether the write landed, decides wrongly, and retries or refunds incorrectly; cross-server reads can also show data a few seconds old.
- **Fix:** Verify writes with GetAsync and DataStoreGetOptions.UseCache = false, and treat a failed write as possibly committed until that uncached read confirms the stored value.
- **Concrete settings & micro-insights:**
  - GetAsync caches values locally for 4 seconds; cached reads do not count toward server or throughput limits.
  - UpdateAsync modifications update the cache immediately and restart the 4-second timer.
  - GetVersionAsync, ListVersionsAsync, ListKeysAsync and ListDataStoresAsync do not use the cache and always read the backend.
  - The cache is per data store instance, so the same key accessed through a different scope or with AllScopes can be cached differently and look inconsistent.
  - A failed write call means no successful response arrived; the backend may still have written.
  - Self-check: Static scan: any GetAsync used to confirm a write after a pcall failure must pass options with UseCache = false.
- **Trade-off:** Uncached verification reads cost budget; use them only after errors or when another server may have written.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/versioning-listing-and-caching.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/GlobalDataStore.yaml) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/error-codes-and-limits.md)
- **Linked challenges:** `requires` `ch_roblox_datastore_ordered_retries`: Unknown write outcomes must be verified before retrying.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.62.

### Roblox session locks or GDPR user-ID tags disappear after an UpdateAsync save (`fm_roblox_updateasync_metadata_userid_cleared`)
- **Symptom:** Players get locked out or data is overwritten by another server, or deletion requests miss player data, after some code path saved the key with UpdateAsync.
- **Fix:** In every UpdateAsync callback return three values: the new value, keyInfo:GetUserIds() and keyInfo:GetMetadata(), unless you intentionally change them. Never yield inside the callback.
- **Concrete settings & micro-insights:**
  - UpdateAsync callback returns up to three values: new value, UserIds array and metadata table. GetUserIds() should be returned unless the IDs change; otherwise all existing IDs are cleared. GetMetadata() should be returned unless metadata changes; otherwise all existing metadata is cleared.
  - Returning nil from the callback cancels the write.
  - If another server updated the key between the read and the write, UpdateAsync calls the callback again and discards the earlier result, until saved or until the callback returns nil.
  - The callback cannot yield; do not call task.wait() inside it.
  - The official session-lock sample stores its LockId in key metadata, so a callback that drops metadata drops the lock. ProfileStore keeps its ActiveSession inside the stored value and returns the profile's UserIds and RobloxMetaData.
  - SetAsync writes the value together with UserIds and metadata; metadata is passed through a DataStoreSetOptions object, so a SetAsync that omits it does not carry the previous metadata forward.
  - Self-check: Static scan of every UpdateAsync transform: flag callbacks whose return statement has fewer than three values unless the code never uses metadata or UserIds; flag any yielding call inside the callback.
- **Trade-off:** Always echoing metadata preserves locks and tags but means metadata changes must be deliberate.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/GlobalDataStore.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/player-data-purchasing.md)
- **Linked challenges:** `requires` `ch_roblox_session_lock_shutdown`: Lock metadata must survive every write.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.74.

### Roblox progress stops saving after a new field is added (NaN, Vector3, mixed or sparse tables) (`fm_roblox_datastore_unsavable_data_silent`)
- **Symptom:** A player's data saved fine until an update, then nothing new saves, or some values come back as nil or missing.
- **Fix:** Before saving, validate the table: no NaN or infinities, keys only strings or numbers, no mixed string and number keys, arrays sequential from 1, no cycles, no userdata such as Vector3, CFrame, Color3 or Instances. Convert userdata to plain tables or numbers.
- **Concrete settings & micro-insights:**
  - ProfileStore does not check Profile.Data for unsavable values; NaN (for example 0/0 or math.acos(2)), non-string/number keys, mixed keys, sparse numeric indexes, cyclic tables and userdata can make saves fail.
  - Sparse numeric indexes can be stored by turning the numbers into string keys, for example tostring(user_id).
  - DataStore serialization stores data as JSON; unsupported types either fail with an error or are stored as nil. HttpService:JSONEncode shows how a value will be stored.
  - Strings must be valid UTF-8; a lone byte above 127 makes SetAsync or UpdateAsync fail.
  - The serialized value limit is 4,194,304 bytes per key; names, keys and scopes are limited to 50 characters.
  - Self-check: Run a recursive serializability check on each profile before autosave: reject NaN (x ~= x), inf, userdata, non-string/number keys, mixed keys, holes in arrays and cycles; log the failing path.
- **Trade-off:** Validation costs a recursive scan per save; run it on autosave and before critical saves rather than on every change.
- **Sources:** [1](https://madstudioroblox.github.io/ProfileStore/troubleshooting/) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/versioning-listing-and-caching.md) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/error-codes-and-limits.md) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/GlobalDataStore.yaml)
- **Linked challenges:** `pairs_with` `ch_roblox_session_lock_shutdown`: Unsavable data blocks the final save and lock release.; `pairs_with` `ch_roblox_remote_nan_payload`: NaN also breaks remote validation.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.58.

### Roblox rollback after data loss finds no version from the time the player lost progress (`fm_roblox_datastore_version_history_hourly`)
- **Symptom:** Support tries to restore a player's data from before a bug, but the version history has gaps or nothing older than expected.
- **Fix:** Rely on versioning for coarse restore points only: the first write to a key in each UTC hour is kept as a backup, and backups expire 30 days after a newer write overwrites them. Take an Open Cloud snapshot before publishing any update that changes storage logic, and keep your own backups for finer recovery.
- **Concrete settings & micro-insights:**
  - SetAsync, UpdateAsync and IncrementAsync create a versioned backup from the first write to each key in each UTC hour; later writes in the same UTC hour permanently overwrite the previous data.
  - Versioned backups expire 30 days after a new write overwrites them; the latest version never expires.
  - Without a snapshot, an update published at 3:30 UTC that corrupts data overwrites data written between 3:00 and 3:30 UTC; a snapshot at 3:29 UTC preserves the latest data written in that window.
  - The snapshot API can snapshot all data stores once a day.
  - RemoveAsync leaves a tombstone; older versions remain readable through ListVersionsAsync and GetVersionAsync.
  - ProfileStore VersionQuery wraps ListVersionsAsync; its docs note a rough UTC date can be off by up to 24 hours, and Profile:SetAsync on a queried version performs the rollback and ends any active session for that profile.
  - Self-check: Release checklist: before publishing a change to save structure, record that a data store snapshot was taken; after a restore, load the restored profile and compare key fields with the expected pre-incident values.
- **Trade-off:** Hourly backups are cheap but cannot restore to an exact minute; custom backups cost storage.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/versioning-listing-and-caching.md) [2](https://madstudioroblox.github.io/ProfileStore/api/)
- **Linked challenges:** `pairs_with` `ch_cloud_save_rollback_known_good`: Cloud-save restore points on other platforms (D16).; `pairs_with` `ch_liveops_rollback_save_compat`: Snapshot before storage-logic updates (D16).; `pairs_with` `ch_roblox_datastore_snapshot_before_update`: Version history is hourly, so take a snapshot before a data-changing update.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.66.

### Roblox player rejoins to default data after a DataStore outage and later overwrites real progress (`fm_roblox_failed_load_default_overwrite`)
- **Symptom:** During an outage a player starts with starter data; after the outage ends, their real progress is gone or purchases made meanwhile vanish.
- **Fix:** If the initial load fails, mark the profile errored, never save that session's default data, block purchases, and tell the player their progress could not load. Kick instead only if the design requires it.
- **Concrete settings & micro-insights:**
  - Official sample: if the load fails, default data is used and the profile is marked errored so it is not written later; the docs recommend letting the player play with default data and clear messaging rather than kicking.
  - Check hasErrored before allowing purchases, because purchases cannot be saved without a successful load.
  - Error statuses replicated to the client are DataStoreError and SessionLocked; use them to disable purchase prompts and show warnings.
  - On leave, the sample first checks it is safe to write: data that failed to load or is still loading is not saved.
  - Self-check: Fault-injection test: make the load fail, change data and attempt a purchase, end the session, then confirm the stored key is unchanged and the purchase prompt was refused.
- **Trade-off:** Letting players play on defaults avoids kicks but risks confusion if the warning is missed; blocking purchases is mandatory either way.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/player-data-purchasing.md)
- **Linked challenges:** `pairs_with` `ch_roblox_session_lock_shutdown`: Same rule: never save fallback data.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.5.

### Roblox players wait many seconds on 'loading data' or get kicked after hopping servers (`fm_profilestore_slow_load_unreleased_session`)
- **Symptom:** Joining or teleporting takes more than about 5 seconds before data appears, or the player is kicked with a load failure.
- **Fix:** Call Profile:EndSession() immediately in PlayerRemoving, pass a Cancel function that returns true when the player left, and keep ProfileStore updated. Investigate any profile load slower than 5 seconds.
- **Concrete settings & micro-insights:**
  - ProfileStore troubleshooting: profiles loading slower than 5 seconds are loading too slow; causes include an outdated module, not calling EndSession when done, and not releasing immediately after the player leaves.
  - Errors inside PlayerRemoving are hard to notice in solo testing because the tester leaves before the error appears.
  - If the player reaches server 2 before server 1 calls EndSession, server 2 waits until server 1 releases the profile.
  - Conflict timing defaults: retry after 5 seconds (FIRST_LOAD_REPEAT), then every 10 seconds (LOAD_REPEAT_PERIOD), steal after 40 seconds (SESSION_STEAL), assume a crashed server after 630 seconds without updates (ASSUME_DEAD), stop trying after 120 seconds (START_SESSION_TIMEOUT).
  - StartSessionAsync can return nil when another server tries to start the same profile at the same time; the docs recommend kicking the player in that case.
  - Using the Cancel argument disables the default session start timeout.
  - Self-check: Log StartSessionAsync duration per join; flag loads over 5 s. In a two-server teleport test, assert EndSession is called within one frame of PlayerRemoving and the destination load finishes under 5 s.
- **Trade-off:** Faster stealing shortens waits after crashes but risks discarding the previous server's unsaved final changes.
- **Sources:** [1](https://madstudioroblox.github.io/ProfileStore/troubleshooting/) [2](https://madstudioroblox.github.io/ProfileStore/api/) [3](https://raw.githubusercontent.com/MadStudioRoblox/ProfileStore/main/ProfileStore.luau) [4](https://madstudioroblox.github.io/ProfileStore/tutorial/)
- **Linked challenges:** `pairs_with` `ch_roblox_session_lock_shutdown`: Session release timing on leave and shutdown.; `pairs_with` `fm_roblox_bindtoclose_cutoff`: Shutdown release.; `pairs_with` `ch_reconnect_session_lock_stale_load`: Fast reconnects and teleports loading stale data (D14).
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.6.

### Roblox progress made just before leaving or being kicked is lost (`fm_profilestore_write_after_session_end`)
- **Symptom:** A player is kicked with a message like 'profile session ended, please rejoin', or rewards granted by a delayed callback never persist.
- **Fix:** Treat OnSessionEnd as the end of writes: remove the profile from lookup tables, kick the player with a clear message, and check Profile:IsActive() immediately before critical writes without yielding afterwards. Apply final changes in OnLastSave, not OnSessionEnd.
- **Concrete settings & micro-insights:**
  - Changes to Profile.Data are guaranteed to save only while the session is active; after OnSessionEnd no further changes should be made.
  - Profile:IsActive() can change at any moment, so critical data must be written immediately after the check without yielding.
  - OnSessionEnd also fires when a session is stolen, whereas OnLastSave does not; the ProfileStore tutorial kicks the player on OnSessionEnd.
  - OnLastSave gives a reason: Manual, External or Shutdown. It may not fire if the server crashes, so nothing critical should depend on it.
  - A practitioner guide lists writes to Profile.Data after OnSessionEnd as a common cause of lost progress and lock-lost kicks.
  - Self-check: Wrap profile writes in a helper that asserts Profile:IsActive() and logs the call stack when a write happens after OnSessionEnd; fail tests if any such write occurs.
- **Trade-off:** Kicking on session end interrupts play but prevents the player from continuing on data that will never save.
- **Sources:** [1](https://madstudioroblox.github.io/ProfileStore/api/) [2](https://madstudioroblox.github.io/ProfileStore/tutorial/) [3](https://mattqdev.github.io/blog/datastore-lock-lost-roblox-fix)
- **Linked challenges:** `pairs_with` `ch_roblox_session_lock_shutdown`: Session end handling.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.55.

### Roblox data is overwritten by a Studio playtest or by code that forces a session (`fm_profilestore_steal_and_studio_live_keys`)
- **Symptom:** Live players lose progress or items duplicate after a developer tested in Studio, or after a 'fix' that forces loading.
- **Fix:** Never use StartSessionAsync with Steal = true for normal player loads. Use ProfileStore.Mock or a separate DataStore name in Studio, and do not start the same profile from several scripts.
- **Concrete settings & micro-insights:**
  - ProfileStore docs: Steal disregards an existing session lock and does not let the active session make final changes; it bypasses the locks needed for item dupe prevention and is for debugging.
  - By default Studio saves do not persist; with Studio access to API services enabled, ProfileStore writes live DataStore keys unless Mock is used.
  - Studio playtests share live keys, so testing while also in the live game can cause a session conflict where one side is kicked (practitioner report).
  - ProfileStore uses one SetAsync at Studio startup to check DataStore access.
  - Self-check: Static scan: fail if 'Steal = true' appears outside debug code; fail if Studio code opens the live store name without Mock when API access is enabled.
- **Trade-off:** Mock data isolates tests but does not exercise live throttling or conflicts.
- **Sources:** [1](https://madstudioroblox.github.io/ProfileStore/api/) [2](https://madstudioroblox.github.io/ProfileStore/troubleshooting/) [3](https://mattqdev.github.io/blog/datastore-lock-lost-roblox-fix)
- **Linked challenges:** `pairs_with` `ch_roblox_session_lock_shutdown`: Session lock integrity.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.52.

### Roblox gifts or offline grants arrive twice, or never arrive (`fm_profilestore_messageasync_unprocessed_repeat`)
- **Symptom:** A gifted item is delivered again every time the recipient joins, or a gift sent to an offline player never shows up.
- **Fix:** Use ProfileStore:MessageAsync for critical offline delivery, and call processed() inside the MessageHandler only after the grant is applied. Make the grant idempotent with a message or transaction ID stored in Profile.Data.
- **Concrete settings & micro-insights:**
  - If processed() is not called, the message is passed to other handlers and is broadcast again on later sessions until processed.
  - MessageAsync costs one UpdateAsync to send plus one UpdateAsync on the server holding the session; use it only for critical data such as gifting paid items, and use MessagingService when delivery may fail.
  - The profile message queue holds at most 1000 messages (MAX_MESSAGE_QUEUE).
  - MessageAsync stores the message immediately even when the target session is on the same server.
  - MessagingService delivery is best effort, so it is not suitable alone for paid gifts.
  - Self-check: Test: send a gift to an offline profile, join twice, and assert the grant count increases exactly once; scan handlers to ensure processed() is called on every success path.
- **Trade-off:** Durable messages cost DataStore writes; MessagingService is cheaper but can drop messages.
- **Sources:** [1](https://madstudioroblox.github.io/ProfileStore/api/) [2](https://madstudioroblox.github.io/ProfileStore/datause/) [3](https://raw.githubusercontent.com/MadStudioRoblox/ProfileStore/main/ProfileStore.luau) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/MessagingService.yaml)
- **Linked challenges:** `pairs_with` `ch_roblox_processreceipt_idempotency`: Same idempotent-grant principle for paid items (D16).; `pairs_with` `fm_roblox_messagingservice_best_effort`: MessagingService delivery is not guaranteed.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.68.

### Roblox currency or inventory changes during a teleport between places, or players arrive with old data (`fm_roblox_teleport_data_insecure_or_stale`)
- **Symptom:** After teleporting to another place, a player's coins reset, duplicate, or show values the player edited.
- **Fix:** Persist secure data through DataStores with session locking, end the session before teleporting, and use TeleportData only for non-secure hints. Handle TeleportInitFailed and retry failed teleports.
- **Concrete settings & micro-insights:**
  - Teleporting discards local data for that user; secure data such as currency or inventory should use data stores or memory stores between places.
  - TeleportData set with SetTeleportData is visible to the client and unencrypted; do not pass secure data.
  - A teleport call can succeed yet fail at the last moment without an error, leaving the user in the server; TeleportInitFailed fires then.
  - The docs' SafeTeleport sample retries up to 5 attempts with a 1 second delay.
  - PrivateServerId and JobId are empty in Test mode, and Team Test servers are all private, so private-server checks behave differently in Studio.
  - Self-check: Static scan: flag currency or inventory fields placed in SetTeleportData; teleport test across two places asserting EndSession precedes TeleportAsync and destination data equals source data.
- **Trade-off:** Ending the session before teleport adds a save round trip but prevents the destination from loading stale data.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/teleport.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/player-data-purchasing.md)
- **Linked challenges:** `pairs_with` `fm_profilestore_slow_load_unreleased_session`: Destination waits for the source to release.; `pairs_with` `ch_roblox_session_lock_shutdown`: Teleport races are a duplication path.; `pairs_with` `ch_reconnect_session_lock_stale_load`: Teleport handoff can load stale data (D14).; `pairs_with` `ch_roblox_teleport_data_missing_or_stripped`: TeleportData is neither secure nor guaranteed to arrive; keep important data server-side.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### Roblox player pays Robux, sees the item, then loses it after a server crash (`fm_roblox_receipt_ack_before_saved`)
- **Symptom:** A purchased currency or perk appears, then disappears after a crash or rejoin, and the purchase is not delivered again.
- **Fix:** Record the PurchaseId in the player's saved data together with the grant, save, and return PurchaseGranted only after that PurchaseId appears in the last successfully saved data (ProfileStore: Profile.LastSavedData). Return NotProcessedYet otherwise.
- **Concrete settings & micro-insights:**
  - ProfileStore developer-product guide: the official-style sample can lose a reward in the rare case where all DataStore requests fail before a server crash after returning PurchaseGranted.
  - Its safer pattern stores PurchaseIds in Profile.Data, grants at the same time, yields ProcessReceipt until Profile.LastSavedData contains the PurchaseId, then returns PurchaseGranted.
  - The official sample flow grants locally before saving, so if the save fails the player keeps the purchase for free for that session; a later successful save lets the next ProcessReceipt return PurchaseGranted.
  - If the PurchaseId is recorded as processed but not yet saved, the official sample returns NotProcessedYet.
  - ProcessReceipt can yield as long as needed; a yielded callback's result is still accepted.
  - ProfileStore Profile:Save() costs one UpdateAsync and resets the 300-second autosave timer.
  - Self-check: Fault-injection test: fail the save during ProcessReceipt and crash the server; on rejoin assert the receipt is redelivered and the grant is applied exactly once, and assert PurchaseGranted is never returned before the PurchaseId is in saved data.
- **Trade-off:** Waiting for the save delays the purchase confirmation by one DataStore write and spends write budget.
- **Sources:** [1](https://madstudioroblox.github.io/ProfileStore/devproducts/) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/player-data-purchasing.md) [3](https://madstudioroblox.github.io/ProfileStore/datause/)
- **Linked challenges:** `pairs_with` `ch_roblox_processreceipt_idempotency`: Receipt idempotency rules this node extends with save confirmation (D16).; `requires` `ch_roblox_session_lock_shutdown`: Session lock keeps the receipt record owned by one server.; `pairs_with` `ch_idempotency_key_retry_grants`: General idempotency keys for retried grants (D14).; `same_root_cause` `ch_roblox_receipt_saved_before_grant_confirmed`: Same rule: return PurchaseGranted only after the PurchaseId is saved; D16 adds forced-save-failure and double-replay checks.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.7.

### Roblox purchase granted twice after many later purchases (`fm_roblox_purchaseid_cache_eviction_double_grant`)
- **Symptom:** A player who bought many products later receives an old purchase again.
- **Fix:** Keep the PurchaseId cache large enough for the redelivery window, or store PurchaseIds durably elsewhere; if trimming, never trim IDs that Roblox could still redeliver, and log trims.
- **Concrete settings & micro-insights:**
  - ProfileStore's PurchaseId cache sample trims the oldest entries once the cache reaches PURCHASE_ID_CACHE_SIZE = 100.
  - If a receipt is redelivered after its PurchaseId was trimmed, the idempotency check no longer finds it and the grant can be applied again; this follows from the trim logic and the redelivery behavior, and should be tested.
  - The result of ProcessReceipt might fail to be recorded on the backend even after PurchaseGranted, so the purchase stays unresolved and is delivered again.
  - Official player-data guidance says every purchase, even one-time consumables, should be reflected in the DataStore so the user's purchase history is included with their session data.
  - Self-check: Test: process 101 distinct purchases, then redeliver the first receipt; fail if the grant is applied again.
- **Trade-off:** A larger cache grows the saved profile; a separate durable receipt store adds writes.
- **Sources:** [1](https://madstudioroblox.github.io/ProfileStore/devproducts/) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/MarketplaceService.yaml)
- **Linked challenges:** `pairs_with` `ch_roblox_processreceipt_idempotency`: Idempotency depends on retaining PurchaseIds (D16).; `pairs_with` `fm_roblox_receipt_ack_before_saved`: Same receipt flow.; `pairs_with` `ch_roblox_receipt_saved_before_grant_confirmed`: Stored PurchaseId history must survive for the double-grant check to hold.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.72.

### Roblox update adds or renames saved fields and old players load broken or reset data (`ch_roblox_profile_migration_reconcile_versions`)
- **Symptom:** After an update, returning players miss new stats, have nil errors in scripts, or lose renamed items.
- **Fix:** Keep a template of defaults and call Profile:Reconcile() after loading to fill missing keys. Store a schema version in the profile and run stepwise migrations for renames or type changes before gameplay reads the data. Snapshot data stores before publishing.
- **Concrete settings & micro-insights:**
  - Profile:Reconcile() fills missing nil string-key entries in Profile.Data from the template passed to ProfileStore.New; template changes apply to old profiles only when Reconcile is called.
  - The ProfileStore tutorial calls Reconcile after starting the session and adding the UserId.
  - ProfileStore profiles are backwards compatible with ProfileService, but ProfileService may have trouble loading profiles after ProfileStore:MessageAsync() has been used; test in Studio with API access first.
  - Take a snapshot before publishing any update that changes data storage logic.
  - DataStore2 is legacy; Roblox advises against it for new experiences and offers a beta migration tool from its one-data-store-per-player pattern.
  - Self-check: Keep fixture profiles from each released schema; load each through the migration path and assert required fields exist, renamed values map correctly, and a second load does not re-grant rewards.
- **Trade-off:** Reconcile handles additions only; renames and semantic changes need explicit migrations.
- **Sources:** [1](https://madstudioroblox.github.io/ProfileStore/api/) [2](https://madstudioroblox.github.io/ProfileStore/tutorial/) [3](https://madstudioroblox.github.io/ProfileStore/) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/versioning-listing-and-caching.md) [5](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/best-practices.md)
- **Linked challenges:** `pairs_with` `ch_save_schema_versioning`: General save schema versioning (D05).; `requires` `ch_save_migration_fixture_testing`: Fixture saves from each release (D16).
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.55.

### Roblox cross-server features stop working with memory store quota errors (`fm_roblox_memorystore_quota_expiry_exhaustion`)
- **Symptom:** Matchmaking, global leaderboards or cross-server trading start failing for everyone, with TotalMemoryOverLimit errors.
- **Fix:** Delete processed items explicitly, set the shortest useful expiration, keep only needed fields, and shard large structures. Do not store persistent player records in MemoryStore.
- **Concrete settings & micro-insights:**
  - Memory quota is experience-wide: 64 KB + 1.2 KB x number of users. It rises immediately when users join but takes an eight-day traceback period to fall.
  - After the memory quota is hit, requests that increase memory fail; requests that decrease or keep memory succeed.
  - Default expiration is 45 days for MemoryStoreQueue:AddAsync and MemoryStoreSortedMap:SetAsync; the maximum expiration is 3,888,000 seconds (45 days).
  - A sorted map or queue holds at most 1,000,000 items and 100 MB; item values are limited to 32 KB; hash map and sorted map keys are limited to 128 characters.
  - An Open Cloud flush clears all queues, sorted maps and hash maps in the chosen scope, including data live features still need.
  - Studio and production memory stores are isolated.
  - Self-check: Monitor MemoryStore usage against quota in a load test; fail if any item uses the default 45-day expiration without an explicit reason, and fail on TotalMemoryOverLimit.
- **Trade-off:** Short expirations free quota but can drop data still needed if set too aggressively.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/memory-stores/index.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/memory-stores/hash-map.md) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/memory-stores/best-practices.md)
- **Linked challenges:** `pairs_with` `fm_roblox_memorystore_partition_throttle`: Request limits on the same service.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.6.

### Roblox MemoryStore calls are throttled on one popular queue or key (`fm_roblox_memorystore_partition_throttle`)
- **Symptom:** A single matchmaking queue or shared counter starts returning throttling errors while the rest of the game is fine.
- **Fix:** Shard hot sorted maps and queues into several structures, spread hash map access across keys, cache reads on each server, and retry throttling with exponential backoff.
- **Concrete settings & micro-insights:**
  - Request-unit quota is experience-wide: 1000 + 120 x concurrent users per minute.
  - GetRangeAsync and queue ReadAsync consume units by items returned (minimum one); ReadAsync also consumes a unit every two seconds while waiting; hash map UpdateAsync consumes at least two; ListItemsAsync consumes partitions scanned plus items returned.
  - Per-partition throttling begins at roughly 30,000 request units per minute; these are estimates that can change. Sorted maps and queues each live on one partition.
  - Hash map per-key limits are about 5,000 write and 15,000 read request units per minute; UpdateAsync counts against both.
  - Partition or per-key throttling returns PartitionRequestsOverLimit; a data structure request limit of 100,000 request units per minute is listed as DataStructureRequestsOverLimit.
  - Hash maps have no individual memory or item limits and are automatically sharded, but one nested metadata key still funnels all requests to one key.
  - Self-check: Count MemoryStore requests per structure and per key per minute in a load test; warn when one sorted map or queue exceeds a safe share of the estimated 30,000 units/min partition rate.
- **Trade-off:** Sharding raises throughput but complicates ordering across shards.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/memory-stores/index.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/memory-stores/best-practices.md)
- **Linked challenges:** `pairs_with` `fm_roblox_datastore_per_key_throughput`: Same hot-key pattern in DataStores.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.62.

### Roblox matchmaking or job queue processes the same entry twice or loses it (`fm_roblox_memorystore_queue_duplicate_processing`)
- **Symptom:** Two servers start the same match, or a queued request disappears without being handled.
- **Fix:** Read with an invisibility timeout longer than processing, remove items by ID only after processing succeeds, and make processing idempotent. Keep item expiration longer than the worst-case queue wait.
- **Concrete settings & micro-insights:**
  - ReadAsync makes items invisible to other readers for the invisibility timeout, 30 seconds by default, to prevent duplicate processing.
  - Items must be explicitly removed with RemoveAsync before the invisibility timeout expires; otherwise they become visible again.
  - GetSizeAsync counts invisible items unless excludeInvisible is true.
  - Best practice: remove processed items consistently, and use expiration as a safety net.
  - Self-check: Two-server test: have both read the same queue while one stalls past the invisibility timeout; assert each item is acted on once by checking an idempotency record.
- **Trade-off:** Longer invisibility reduces duplicates but delays retry after a crashed worker.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/memory-stores/queue.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/memory-stores/index.md) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/MemoryStoreQueue.yaml)
- **Linked challenges:** `pairs_with` `fm_roblox_memorystore_partition_throttle`: Queue throughput.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.64.

### Roblox global announcements or cross-server commands sometimes never arrive (`fm_roblox_messagingservice_best_effort`)
- **Symptom:** Some servers miss an announcement, admin command or update notice.
- **Fix:** Treat MessagingService as a hint, not a source of truth: store the authoritative state in a DataStore or MemoryStore and let servers poll it on a staggered interval; keep messages under 1 kB.
- **Concrete settings & micro-insights:**
  - Delivery is best effort and not guaranteed; design so delivery failures are not critical.
  - Messages typically arrive within 1-2 seconds; topics are 1-80 characters; message size limit 1 kB.
  - Limits per minute: messages sent per game server 600 + 240 x players in that server; messages received per topic 40 + 80 x servers; messages received for the whole game 400 + 200 x servers; subscribe requests per server 240.
  - Subscriptions allowed per game server: 20 + 8 x players in that server.
  - Self-check: Static scan: flag game state that changes only inside a SubscribeAsync callback without a periodic DataStore or MemoryStore refresh.
- **Trade-off:** Polling adds requests but recovers missed messages.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/MessagingService.yaml)
- **Linked challenges:** `pairs_with` `fm_profilestore_messageasync_unprocessed_repeat`: Durable alternative for critical delivery.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.5.

### Cloud save from another device overwrites progress made offline (`ch_cloud_save_conflict_timestamp_lock`)
- **Symptom:** A player plays offline on one device and online on another, then one device's progress disappears.
- **Fix:** Compare whether local and cloud copies changed since the last sync. If only one changed, take it; if both changed, keep both and ask the player. Use platform locks so two devices do not write at once, and detect stale writes with write locks or versions.
- **Concrete settings & micro-insights:**
  - Xbox Game Saves compares local save time and cloud save time: neither changed means do nothing; only local changed uploads; only cloud changed downloads; both changed is a conflict that prompts 'Which one do you want to use?'.
  - Game Saves are atomic at the container (folder) level; a blob present in only one folder makes the folders conflict.
  - If another device holds the lock, the user may force-acquire it, causing the other device to lose session data, retry, or cancel into offline mode.
  - XGameSaveFiles and no-code cloud saves upload after 30 minutes since the last write; XGameSave uploads every 30 minutes of gameplay; session end uploads and releases the lock.
  - On PC, if another device took the lock during a connection loss, gameplay continues and conflicts resolve on the next sync; consoles terminate the title when the lock was taken.
  - Unity Cloud Save returns an error when saving with a stale writeLock; Play Games Saved Games sync offline writes after reconnection, a common conflict source.
  - Self-check: Conflict matrix test: run the four local/cloud change combinations and assert only the both-changed case prompts, both copies are retained until the choice, and a stale write lock is rejected.
- **Trade-off:** Prompting the player avoids silent loss but adds a dialog; automatic merges need per-field rules.
- **Sources:** [1](https://learn.microsoft.com/en-us/gaming/gdk/docs/features/common/game-save/game-saves-syncing?view=gdk-2610) [2](https://docs.unity.com/en-us/cloud-save/concepts/write-locks) [3](https://developer.android.com/games/pgs/savedgames)
- **Linked challenges:** `pairs_with` `ch_cloud_save_conflict_resolution`: Existing conflict policy node (D16).; `pairs_with` `ch_steam_cloud_saves`: Steam Cloud setup.; `pairs_with` `ch_proton_cloud_save_blank_prefix`: Blank saves syncing across platforms (D14).
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.58.

### Roblox physics object changes owner or behaves oddly after being anchored and unanchored (`fm_roblox_anchor_resets_network_ownership`)
- **Symptom:** A carried or frozen object suddenly lags, jitters or becomes controllable by another player after a script anchors and unanchors it.
- **Fix:** After unanchoring, re-apply the intended owner with SetNetworkOwner, or keep gameplay-critical parts server-owned. Remember ownership cannot be set while anchored.
- **Concrete settings & micro-insights:**
  - The server always owns anchored parts and ownership cannot be changed while anchored.
  - Unanchoring a lone assembly loses its previous ownership and returns it to automatic handling.
  - Anchoring one assembly inside a broader mechanism sends that assembly to the server but leaves other assemblies' ownership unchanged; unanchoring restores its previously set ownership.
  - Setting ownership on one assembly of an unanchored mechanism sets it for every assembly in that mechanism.
  - Automatic ownership depends on client hardware capacity and proximity to the player's character.
  - Self-check: Test: set an owner, anchor, unanchor, then assert GetNetworkOwner() equals the intended owner; flag scripts that unanchor owned parts without resetting ownership.
- **Trade-off:** Re-applying ownership after unanchoring adds bookkeeping but keeps control predictable.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/physics/network-ownership.md)
- **Linked challenges:** `pairs_with` `ch_roblox_server_owned_physics_jitter`: Ownership choice affects jitter.; `pairs_with` `ch_roblox_owned_part_exploit_surface`: Ownership changes alter who controls physics.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.66.

### Roblox physics ownership problems are hard to see while testing (`ch_roblox_network_owner_visualization_check`)
- **Symptom:** Objects jitter, lag or freeze for some players and the cause is unclear.
- **Fix:** Enable the Studio 'Network owners' visualization in a multi-client test and read outline colors to see which peer simulates each part; black outlines mean no owner and no physics.
- **Concrete settings & micro-insights:**
  - Green: your client owns and simulates the part. Red: buffer zone where your client simulates it but another peer owns it.
  - White/grey: server or another client owns it. Black: owned by neither server nor client, and physics will not apply.
  - In multi-client simulation each client gets a unique color, mirrored in the Server view.
  - Enable it from the visualization options button in the upper-right of the 3D viewport.
  - Self-check: Server-side test script logs GetNetworkOwner() for gameplay-critical unanchored parts every second; fail if a critical part is owned by a client or reports no owner while unanchored.
- **Trade-off:** Visualization is manual; pair it with logged GetNetworkOwner checks for automated tests.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/physics/network-ownership.md)
- **Linked challenges:** `solves` `ch_roblox_server_owned_physics_jitter`: Diagnosing jitter source.; `pairs_with` `fm_roblox_anchor_resets_network_ownership`: Ownership resets.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.5.

### Roblox players are flung or damaged from far away by exploiters moving loose parts (`fm_roblox_client_owned_touched_and_fling`)
- **Symptom:** Players suddenly fly off the map, or take damage from a weapon that never touched them.
- **Fix:** Server-own gameplay-critical unanchored parts, and validate Touched-based damage on the server by distance and ownership before applying it.
- **Concrete settings & micro-insights:**
  - Roblox cannot verify physics for client-owned parts; clients can teleport parts, send Inf or NaN CFrames or velocities, and fling other players' characters.
  - Touched events are tied to network ownership: a client can fire Touched on a part it owns even if the server sees no contact, for example sword damage across the map.
  - An exploiter can teleport to gain ownership of as many unanchored parts as the server allows.
  - Server authority, currently in beta per the security docs, moves physics and movement validation to the server.
  - Self-check: Server damage handler test: fire a Touched-based hit from beyond weapon range and assert no damage; scan unanchored damaging parts and flag any that can be client-owned.
- **Trade-off:** Server ownership prevents manipulation but can add jitter for clients.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/network-ownership.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/physics/network-ownership.md)
- **Linked challenges:** `pairs_with` `ch_roblox_owned_part_exploit_surface`: Existing exploit-surface node; this adds the Touched and fling self-check.; `pairs_with` `ch_roblox_client_owned_movement_authority`: Client authority over movement is the related exploit surface.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.35.

### Lockstep or replay multiplayer desyncs between debug and release builds, or between CPU vendors (`fm_fp_compiler_fma_transcendental_desync`)
- **Symptom:** Two players start the same match but see different outcomes after a while, or a replay recorded on one build fails on another.
- **Fix:** For cross-build determinism, use fixed-point math or strict IEEE modes, avoid fast-math and contraction, replace library transcendentals with a portable implementation, and pin compiler versions for patches. Compare per-tick checksums across builds.
- **Concrete settings & micro-insights:**
  - Gaffer On Games: floating point can be deterministic across computers built with the same compiler and architecture; arbitrary C/C++ float code should not be expected to match across compilers, architectures, or debug versus release.
  - MotoGP could not share input replays between Xbox and PC, or between debug and release builds, and patches had to use the exact compiler of the original release.
  - Battlezone 2 found AMD and Intel differed on sin, cos, tan and inverses, and wrapped them in non-optimized calls to keep single precision.
  - Gas Powered Games set x87 precision to 24-bit (_PC_24) and rounding to nearest, and asserted both every tick because DLLs such as Direct3D can change them.
  - Bugnet: fmadd (fused multiply-add) differs from separate multiply and add, and compilers may substitute it when fast-math is enabled; disable fast-math (-fno-fast-math, /fp:strict).
  - Integer modulo is implementation-defined in C++ when multiple compilers or platforms are used (Pandemic, quoted by Gaffer).
  - Self-check: CI: replay one recorded input stream on debug and release builds and on each target architecture, compare per-tick checksums, and fail on the first divergent tick with a subsystem breakdown.
- **Trade-off:** Strict modes and fixed-point cost performance; same-build determinism is cheaper but limits cross-platform play and replay sharing.
- **Sources:** [1](https://gafferongames.com/post/floating_point_determinism/) [2](https://bugnet.io/blog/how-to-debug-desync-in-deterministic-lockstep-games)
- **Linked challenges:** `pairs_with` `ch_rollback_determinism`: Rollback determinism checklist.; `pairs_with` `ch_cross_platform_determinism`: Cross-platform determinism overview (D05).
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.6.

### Physics-based rollback game desyncs only when one player is on Apple Silicon and the other on x86 (`fm_simd_reduction_order_cross_arch_desync`)
- **Symptom:** Cross-play matches between Mac and PC drift apart even though each platform is stable alone.
- **Fix:** Do not assume an 'enhanced determinism' feature covers SIMD reduction order. Enable scalar math paths (for glam, scalar-math), use portable libm transcendentals, and test across architectures.
- **Concrete settings & micro-insights:**
  - bevy_xpbd issue 1030: enhanced-determinism routes transcendentals through portable libm but glam 0.32.1 reduces 4-lane dots differently: SSE2 as (x^2+z^2)+(y^2+w^2), NEON pairwise as (x^2+y^2)+(z^2+w^2).
  - macOS aarch64 and Linux x86_64 builds were bit-identical for 2,314 ticks at 64 Hz, then diverged a few ticks after steering began: rotation.z and rotation.w off by 1 ULP, position.y by 16 ULPs (5.96e-8 m).
  - Same-architecture runs were byte-identical for the full 3,072-tick scenario.
  - The reporter verified the gap is at the feature-contract level and suggested enabling glam/scalar-math.
  - Self-check: Cross-architecture replay test comparing raw f32 bit patterns per tick; report the first tick and field that differ.
- **Trade-off:** Scalar math can be slower than SIMD.
- **Sources:** [1](https://gitmemories.com/Jondolf/bevy_xpbd/issues/1030)
- **Linked challenges:** `pairs_with` `fm_fp_compiler_fma_transcendental_desync`: Other floating-point divergence sources.; `pairs_with` `fm_rapier_libm_fixed_timestep_determinism`: Rapier determinism requirements.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.8.

### Rapier or Bevy physics rollback desyncs across machines or frame rates (`fm_rapier_libm_fixed_timestep_determinism`)
- **Symptom:** A physics game using rollback desyncs between platforms, or between players with different frame rates.
- **Fix:** Enable enhanced-determinism (not with simd8), use fixed timesteps, spawn and modify physics entities in the same order, and use portable math (nalgebra ComplexField, Bevy libm feature) for initial values.
- **Concrete settings & micro-insights:**
  - Rapier is locally deterministic by default with the same machine, Rapier version and Rust compiler; other computers may differ.
  - enhanced-determinism cannot be combined with simd8; parallel can be combined, and parallel solver results match sequential results regardless of thread count.
  - Use ComplexField::sin instead of f32::sin for initialization values that must match across platforms.
  - Bevy's default TimestepMode::Variable depends on frame rate; use TimestepMode::Fixed, ideally in FixedUpdate.
  - Bevy math such as Quat::from_rotation_y is not cross-platform deterministic unless Bevy's libm feature is enabled.
  - bevy_ggrs_rapier_example issue 22: M1 versus x86 desync traced to f32::sin_cos inside Quat::from_rotation_z; replacing it with libm sincosf removed the desync.
  - Self-check: Build check: assert enhanced-determinism and libm features are enabled and simd8 is not; replay test at two frame rates must give identical checksums.
- **Trade-off:** Portable math and fixed steps cost some performance and flexibility.
- **Sources:** [1](https://rapier.rs/docs/user_guides/bevy_plugin/determinism) [2](https://www.gitmemories.com/cscorley/bevy_ggrs_rapier_example/issues/22)
- **Linked challenges:** `pairs_with` `fm_simd_reduction_order_cross_arch_desync`: SIMD reduction order.; `requires` `ch_rollback_determinism`: Deterministic simulation for rollback.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.7.

### Deterministic multiplayer desyncs from hash map order, uninitialized fields or mismatched inputs (`fm_lockstep_iteration_order_and_input_desync`)
- **Symptom:** Matches diverge even though floating-point settings look correct.
- **Fix:** Hash inputs per tick separately from state, use ordered collections or sort by stable IDs, initialize every field, keep simulation single-threaded, and compare per-subsystem checksums to find the first divergence.
- **Concrete settings & micro-insights:**
  - If input hashes match but state hashes diverge, the cause is the simulation; if input hashes diverge, it is the network layer.
  - Hash map and set iteration order can vary between platforms and runs; use sorted arrays or ordered maps for simulation data.
  - Sorting by pointer or memory address differs between machines; sort by entity ID.
  - Uninitialized fields and thread scheduling are common desync sources; keep simulation logic single-threaded or behind deterministic barriers.
  - coherence lists coroutines, async code, system time and Unity physics as determinism pitfalls, and notes inputs polled only in a slower fixed network update can be lost unless sampled every Update.
  - Self-check: Per-tick log of input hash plus subsystem state hashes; on mismatch, diff structured state dumps from two replays and report the first differing line.
- **Trade-off:** Ordered structures and checksums add overhead but make desyncs diagnosable.
- **Sources:** [1](https://bugnet.io/blog/how-to-debug-desync-in-deterministic-lockstep-games) [2](https://docs.coherence.io/manual/advanced-topics/competitive-games/determinism-prediction-rollback)
- **Linked challenges:** `pairs_with` `ch_rollback_determinism`: Rollback determinism checklist.; `pairs_with` `ch_desync_replay_divergence_tooling`: Checksum and state-dump tooling for divergence (D14).
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.5.

### High-ping shooters kill players who already moved behind cover (`ch_valorant_rewind_cap_140ms`)
- **Symptom:** Players complain they were shot after reaching cover when facing high-ping opponents.
- **Fix:** Cap server rewind and tune the cap deliberately: VALORANT lowered its maximum server rewind from 200 ms to 140 ms to reduce deaths behind cover against high-ping players, accepting some hit registration inaccuracy for high-ping shooters.
- **Concrete settings & micro-insights:**
  - VALORANT patch 6.02: 'Adjusted max server rewind limit down to 140 ms from 200 ms.'
  - Riot expected fewer cases of being shot behind cover by high-ping players, and that high-ping players may start to experience hit registration inaccuracy.
  - Riot said low-ping games should not notice the change.
  - Self-check: Bot test: replay a shot from a simulated 250 ms ping shooter at a target that entered cover; record whether the hit registers under each candidate rewind cap.
- **Trade-off:** A lower cap protects targets behind cover but makes high-ping shooters miss shots that looked on target.
- **Sources:** [1](https://liquipedia.net/valorant/Patch_6.02)
- **Linked challenges:** `pairs_with` `ch_rewind_window_limits_and_history`: Existing rewind window node; adds the shipped 200 to 140 ms change.; `pairs_with` `ch_lag_compensation_rewind`: Rewind timing basics.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.86, novelty 0.62.

### Roblox shooter hits that looked on target miss on the server (`fm_roblox_hitreg_shot_time_ignores_render_time`)
- **Symptom:** Players hit enemies on their screen but the server says they missed, especially against moving targets.
- **Fix:** Rewind to the time the shooter actually rendered the target, not just the shot's send time. Send the target render time (Chrono Entity.GetTargetRenderTime) and convert it on the server, and clamp the rewind to the snapshot history.
- **Concrete settings & micro-insights:**
  - Chrono: sending workspace:GetServerTimeNow() and rewinding by arrival latency leaves out the interpolation buffer and the snapshot trip, so the rewind lands behind what the shooter saw; median error 2-4 studs at 16 studs/s.
  - ServerClock (Chrono v2.3.0+) converts the target render time; median error 0.001-0.3 studs in the same test.
  - The interpolation-buffer method subtracts the buffer and estimates latency twice; median error 0.3-2 studs, and it has no rewind limit so it must be clamped.
  - ServerClock.ToServerTime clamps to the last second by default; the third argument sets the limit.
  - Set STORE_SNAPSHOTS = true for server-owned entities or Entity.GetAt returns the current CFrame; default MAX_SNAPSHOT_COUNT of 30 covers about 1.5 seconds at 20 Hz.
  - Self-check: Server test with a moving target dummy and simulated latency: compare hit results using send-time rewind versus render-time rewind; fail if render-time rewind misses hits the shooter's view registered.
- **Trade-off:** Render-time rewind is accurate but trusts a client timestamp that must be clamped.
- **Sources:** [1](https://parihsz.github.io/Chrono/guides/lag-compensation/)
- **Linked challenges:** `pairs_with` `ch_roblox_lagcomp_render_time_rewind`: Existing Roblox render-time rewind node.; `pairs_with` `ch_lag_compensation_rewind`: General rewind timing.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Roblox exploiters claim hits on players far away or long ago (`fm_roblox_client_reported_hit_unclamped_timestamp`)
- **Symptom:** Players die from shots that clearly missed, or from across the map.
- **Fix:** Validate client-reported hits on the server against rewound hitboxes, clamp the client timestamp to a maximum rewind, check the shot origin against the shooter's rewound position, and add a server line-of-sight check because shot direction can be fabricated.
- **Concrete settings & micro-insights:**
  - RollbackHitbox (MIT) defaults: MAX_REWIND_SECONDS 0.5 s, INTERPOLATION_BUFFER 0.1 s for Roblox's roughly 20 Hz character replication delay, MAX_ORIGIN_DISTANCE 12 studs, MAX_PLAYER_SPEED 60 studs/s, BUFFER_CAPACITY 24 snapshots (about 400 ms at 60 Hz).
  - clientTimestamp is clamped to [0, MAX_REWIND_SECONDS] so a client cannot claim an arbitrarily old position.
  - The server decides headshot versus body shot by which rewound hitbox the ray intersects.
  - Documented gap: shotDirection is trusted; add a server-side line-of-sight raycast.
  - BUFFER_CAPACITY must grow if MAX_REWIND_SECONDS is raised.
  - Self-check: Exploit simulation: send hits with timestamps older than the rewind cap, origins far from the shooter, and directions through walls; assert all are rejected.
- **Trade-off:** Larger rewind and forgiveness help laggy players but widen abuse windows.
- **Sources:** [1](https://raw.githubusercontent.com/michaelvqq/RollbackHitbox/main/README.md)
- **Linked challenges:** `pairs_with` `ch_client_driven_checks_server_sanity`: Server sanity checks for client-driven actions.; `pairs_with` `ch_rewind_window_limits_and_history`: Rewind caps.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.58.

### Wave 6 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- DataStore throttling: four request queues hold 30 each; overflow drops requests with errors 301-306. Per-key throughput is 25 MB/min reads and 4 MB/min writes over the last 60 seconds, rounded up to 1 KB per request. A fixed 6-second write cooldown is not on the current limits page.
- GetAsync caches for 4 seconds. After a failed write, verify with UseCache = false because the write may still have committed.
- UpdateAsync callbacks must return GetUserIds() and GetMetadata() unless those are intentionally changed, or existing IDs and metadata, including metadata session locks, are cleared.
- ProfileStore: loads slower than 5 seconds are too slow; conflict retry 5 s then every 10 s; steal after 40 s; assume dead after 630 s; start timeout 120 s. End the session immediately on leave. Do not write Profile.Data after OnSessionEnd.
- Developer products: return PurchaseGranted only after the PurchaseId is present in saved data. ProfileStore's PurchaseId cache trims at 100 entries.
- MemoryStore: memory quota 64 KB + 1.2 KB x users, decreasing only after an eight-day traceback; default expiration 45 days; queue invisibility timeout defaults to 30 seconds.
- MessagingService delivery is best effort, typically within 1-2 seconds, message size 1 kB.
- Determinism: glam SIMD dot reductions can differ between SSE2 and NEON; one report diverged after 2,314 ticks at 64 Hz by 1 ULP in rotation and 16 ULPs in position.y.
- VALORANT patch 6.02 lowered max server rewind from 200 ms to 140 ms. Roblox render-time rewind is more accurate than shot-time rewind; clamp client timestamps.

## Subdomain Synopses & Meta-Thoughts

Category-level synthesis written by the subdomain leads and domain stewards over the Wave 4 worker findings. Each synopsis explains the recurring mechanism behind a group of challenges; each meta-thought records the design principle or process lesson that follows. Hypotheses are labelled and remain untested until a playtest or field report confirms them.

### Server authority, movement validation, rate limits and latency-tolerant checks

**Nodes:** `ch_roblox_client_owned_movement_authority`, `ch_roblox_movement_check_thresholds`, `ch_roblox_movement_fly_noclip_checks`, `ch_roblox_movement_packet_and_ownership_checks`, `ch_roblox_detection_signals_and_honeypots`, `ch_remote_token_bucket_rate_limit`, `ch_fixed_window_boundary_burst`, `ch_stream_rate_limit_jitter_margin`, `ch_latency_tolerant_distance_checks`, `ch_ping_measurement_for_tolerance`, `ch_cooldown_arrival_bunching`, `ch_roblox_lagcomp_render_time_rewind`, `ch_rewind_window_limits_and_history`, `ch_client_driven_checks_server_sanity`

Roblox movement exploits start from one engine fact: the client simulates its own character and nearby unanchored parts, so it can teleport, fly, change speed, and write Inf/NaN velocities that fling others. Server checks therefore compare observed positions over time. A concrete open-source validator shows the shape of tuned checks: server sampling at 20 Hz, speed cap = WalkSpeed x 1.30 + 5 studs/s averaged over a window, 4 consecutive violations before flagging, a 22-stud single-step teleport threshold, landing grace of 0.45 s, hover after 2.5 s airborne held for 8 samples, and scored corrections before kicks. Roblox's own guidance adds averaging over time, leaky-bucket accumulators, projecting onto the ground plane, explicit exemptions for legitimate teleports, and suspicion scores across varied heuristics rather than one-signal bans. Rate limiting converges on token buckets: Roblox recommends them, a practitioner starts at rate = fast human rate and burst about 2x, and fixed windows can admit 2x the limit across a boundary. For streams, the server-authority VR sample accepts updates at 1/60 s while the client sends at 1/20 s so jitter does not drop normal updates. Latency-aware validation needs the right ping definition: Player:GetNetworkPing() is round-trip seconds. Chrono's measurements at 16 studs/s show rewinding by shot arrival time is off by a median 2-4 studs, while sending the target's render time is off by 0.001-0.3 studs, and its server clamps rewinds to the last second by default.

**Meta-thought:** Treat every server check as a tolerance budget made of latency, jitter and legitimate movement, not a single threshold. Separate the sustained rule (speed cap, cooldown, rate) from the burst allowance (streaks, grace windows, token bucket capacity), and score repeated or varied violations instead of punishing one sample. For hit and range checks, prefer rewinding to the time the client rendered over padding a distance, but always clamp client-supplied times. Hypothesis to test: cooldown false rejections after lag spikes fall when the cooldown is implemented as a token bucket with burst 1-2 rather than a last-arrival timestamp.

### Replication, interpolation buffers, network ownership and bandwidth

**Nodes:** `ch_interp_delay_from_update_rate`, `ch_interp_ratio_packet_loss_margin`, `ch_adaptive_interpolation_buffer_jitter`, `ch_interp_timeline_catchup_slowdown`, `ch_dual_time_streams_interaction`, `ch_roblox_server_owned_physics_jitter`, `ch_roblox_vehicle_driver_ownership`, `ch_roblox_owned_part_exploit_surface`, `ch_roblox_server_authority_misprediction`, `ch_roblox_server_authority_diagnostics`, `ch_snapshot_quantization_position_orientation`, `ch_snapshot_delta_baseline_acks`, `ch_unreal_packed_vector_quantization`, `ch_interest_management_spatial_hash`, `ch_snapshot_mtu_and_per_client_cost`

Interpolation delay is a ratio of update intervals, not a constant. Source computes it as MAX(cl_interp, cl_interp_ratio / cl_updaterate), with defaults cl_interp 0.1 and ratio 2, so the 100 ms floor hides the benefit of higher update rates unless cl_interp is set to 0; with ratio 2 the delay would be about 66.7 ms at 30 updates/s and 33.3 ms at 60. Valve suggests ratio 3 or 4 for players with packet loss. Mirror makes the buffer adaptive: multiplier = (sendInterval + jitter standard deviation) / sendInterval + tolerance 1, default multiplier 2, and it corrects clock drift by changing playback speed only 2% faster or 4% slower outside a one-interval threshold. Roblox replication adds ownership: forcing server ownership can make physics jittery for clients, the first seated passenger can own a vehicle so the driver waits several network cycles, and client-owned parts can fake Touched events. Roblox server authority (beta) replaces ownership with prediction and rollback, with diagnostics such as server heartbeat below 59 FPS meaning the server cannot keep up. Bandwidth work follows Gaffer's ladder: smallest-three orientation at 29 bits, position at 50 bits, delta baselines about RTT old, and changed-index encodings; Unreal packed vectors send only the bits needed for the largest component; interest management by spatial hashing was 30x faster than distance checks in early uMMORPG tests.

**Meta-thought:** Interpolation, ownership and compression are one budget: view delay, responsiveness and bandwidth trade against each other. Express interpolation delay in snapshot intervals so it scales with send rate, add loss margin as extra intervals, and adapt to measured jitter rather than worst-case guesses. On Roblox, decide ownership per object by asking who must feel responsive and who could exploit it, and treat server authority as the path when both matter. For bandwidth, quantize first, delta against acknowledged baselines second, and limit relevancy third; watch MTU fragmentation because one lost fragment drops the whole snapshot.

### Rollback state saving, input delay and prediction limits

**Nodes:** `ch_rollback_sparse_saving_tradeoff`, `ch_rollback_state_scope_and_serialization`, `ch_rollback_partial_restore_and_deferred_deletion`, `ch_rollback_fixed_input_delay_choice`, `ch_rollback_prediction_limit_stall`, `ch_rollback_timesync_wait_recommendation`

Rollback cost is dominated by saving and resimulating state. GGRS saves every frame by default and keeps up to 9 slots for a prediction window of 8; sparse saving saves only the minimum confirmed frame, at most once per update tick, at the cost of longer rollbacks, and it is incompatible with sync tests and ignored in lockstep. GGPO advises saving only gameplay state, keeping it in one structure, using offsets instead of pointers, and finding hidden static locals; SnapNet suggests tracking effects as flags rather than saving audio and particles. Practitioners report partial rollback of only changed slot-map entries, and delaying destruction of projectiles until they leave the rollback window. Input delay choices from shipped games: Killer Instinct always adds 3 frames (45 ms one way, so up to 90 ms ping without rollback), while players given a setting tend to choose 0 and cause a rollback on every remote button press. Both GGPO and GGRS cap prediction at 8 frames; at the limit GGPO rejects local input and GGRS skips the frame. GGRS time sync recommends the peer ahead skip frames when it is at least 3 frames ahead, at most once per 60 frames.

**Meta-thought:** Design rollback around three budgets: save cost per frame, resimulation cost per rollback, and inconsistency per predicted frame. Reduce save cost by shrinking saved state before changing save frequency; use sparse saving only when saves are expensive. Choose a small fixed input delay for the average connection instead of exposing a 0 option, and keep prediction within the library cap so stalls freeze briefly rather than diverge. Plan serialization early: retrofitting Mortal Kombat X took about eight man-years, while Skullgirls added GGPO in about two weeks early in development.

### D12.5 Persistence, session locks, migrations and economy ledgers: DataStore limits, ProfileStore sessions, receipts, MemoryStore, cloud conflicts

**Nodes:** `fm_roblox_datastore_throttle_queue_dropped`, `fm_roblox_datastore_per_key_throughput`, `fm_roblox_datastore_getasync_stale_cache`, `fm_roblox_updateasync_metadata_userid_cleared`, `fm_roblox_datastore_unsavable_data_silent`, `fm_roblox_datastore_version_history_hourly`, `fm_roblox_failed_load_default_overwrite`, `fm_profilestore_slow_load_unreleased_session`, `fm_profilestore_write_after_session_end`, `fm_profilestore_steal_and_studio_live_keys`, `fm_profilestore_messageasync_unprocessed_repeat`, `fm_roblox_teleport_data_insecure_or_stale`, `fm_roblox_receipt_ack_before_saved`, `fm_roblox_purchaseid_cache_eviction_double_grant`, `ch_roblox_profile_migration_reconcile_versions`, `fm_roblox_memorystore_quota_expiry_exhaustion`, `fm_roblox_memorystore_partition_throttle`, `fm_roblox_memorystore_queue_duplicate_processing`, `fm_roblox_messagingservice_best_effort`, `ch_cloud_save_conflict_timestamp_lock`

Most Roblox save loss is a write that should not have happened, or a success that was acknowledged too early. Throttled requests sit in one of four queues that each hold 30; when a queue is full, errors 301-306 drop the request. Per-key throughput over the last 60 seconds is 25 MB/min reads and 4 MB/min writes, rounded up to 1 KB per request, and the current limits page does not list a fixed 6-second per-key write cooldown. GetAsync can return a 4-second local cache, so a verification read after a failed write must use UseCache = false, because a failed call may still have committed. An UpdateAsync callback that omits GetUserIds() or GetMetadata() clears them, which can drop a metadata session lock. Unsavable values such as NaN, userdata, mixed keys or invalid UTF-8 can stop saves. Version history keeps the first write per key per UTC hour, and backups expire 30 days after a newer write overwrites them; snapshot before storage-logic updates. A failed load must never be saved over real data, and purchases must be blocked while the load is errored. ProfileStore treats loads slower than 5 seconds as too slow, steals a conflicting session after 40 seconds, assumes a dead server after 630 seconds, and stops after 120 seconds. Writes after OnSessionEnd are lost, Steal = true bypasses duplication protection, and Studio with API access writes live keys unless Mock is used. MessageAsync redelivers until processed() is called, with a queue cap of 1000. TeleportData is client-visible, and a teleport can fail after appearing to succeed. Developer products should return PurchaseGranted only after the PurchaseId is in saved data; ProfileStore's safer cache trims at 100 IDs. Reconcile fills missing template keys but does not rename fields. MemoryStore memory quota is 64 KB + 1.2 KB per user and falls only after an eight-day traceback; default expiration is 45 days; queue reads stay invisible for 30 seconds by default and reappear if not removed. MessagingService is best effort, typically 1-2 seconds, with a 1 kB message limit. Xbox Game Saves treats both-changed local and cloud copies as a conflict and asks which one to use.

**Meta-thought:** Persistence failures are mostly ordering and ownership failures: who may write, whether the write is confirmed, and whether a retry can apply the same grant twice. The bot should treat every save, receipt and cross-server message as unconfirmed until a read-back or saved PurchaseId proves it, and should refuse to write fallback data. Automated checks can inject load failures, crashes during receipt handling, and duplicate deliveries without asking the creator.

### D12.2 Replication and network ownership: anchoring resets, ownership visualization, client-owned Touched and fling exploits

**Nodes:** `fm_roblox_anchor_resets_network_ownership`, `ch_roblox_network_owner_visualization_check`, `fm_roblox_client_owned_touched_and_fling`

Network ownership decides which peer simulates an unanchored part, and several ordinary operations silently change it. The server always owns anchored parts. Unanchoring a lone assembly loses its previous owner and returns it to automatic assignment based on client hardware and proximity. Anchoring one assembly inside a mechanism sends only that assembly to the server, and unanchoring restores its previously set owner. Studio network-owner outlines are green for the local client, red for a buffer zone, white or grey for the server or another client, and black when no peer owns the part and physics will not apply. Client-owned physics cannot be verified: owners can send Inf or NaN velocities and fling characters, and a client can fire Touched on a part it owns even when the server sees no contact. Existing nodes already cover server-owned jitter and passenger-first vehicle ownership, so these nodes add the anchor reset, the diagnostic colors, and a server-side Touched check.

**Meta-thought:** Ownership is state that scripts accidentally reset. Any anchor, unanchor or mechanism change should be followed by an ownership assertion, and any Touched damage should be rechecked on the server by distance. The visualization colors are a human debug aid; the automated check is GetNetworkOwner logged over time.

### D12.3 and D12.4 Determinism, rewind caps and Roblox hit registration

**Nodes:** `fm_fp_compiler_fma_transcendental_desync`, `fm_simd_reduction_order_cross_arch_desync`, `fm_rapier_libm_fixed_timestep_determinism`, `fm_lockstep_iteration_order_and_input_desync`, `ch_valorant_rewind_cap_140ms`, `fm_roblox_hitreg_shot_time_ignores_render_time`, `fm_roblox_client_reported_hit_unclamped_timestamp`

Cross-build desyncs come from floating-point differences that same-machine tests never show. Arbitrary C or C++ float code should not be expected to match across compilers, architectures, or debug versus release. FMA contraction and fast-math can change results; disable contraction with -ffp-contract=off and fast-math with -fno-fast-math or /fp:strict, and prefer fixed-point for simulation that must match. A bevy_xpbd report found glam 0.32.1 SIMD reductions differ between SSE2 and NEON: bit-identical for 2,314 ticks at 64 Hz, then rotation off by 1 ULP and position.y by 16 ULPs (5.96e-8 m), while same-architecture runs stayed byte-identical for 3,072 ticks. Rapier needs enhanced-determinism, which cannot combine with simd8, fixed timesteps, stable spawn order, and portable libm math. Hash-map iteration, uninitialized fields, pointer sorting and threads also desync lockstep. For rewind, VALORANT patch 6.02 lowered the maximum server rewind from 200 ms to 140 ms. On Roblox, rewinding by shot send time misses the interpolation buffer; Chrono measured median error of 2-4 studs for shot-time rewind versus 0.001-0.3 studs for ServerClock render-time conversion at 16 studs/s. RollbackHitbox clamps client timestamps to a 0.5 s rewind, uses a 0.1 s interpolation buffer, and notes shot direction is trusted unless a server line-of-sight raycast is added.

**Meta-thought:** Determinism and hit registration both fail when a test runs on only one machine or trusts one clock. The useful self-check is a replay compared bit-for-bit across debug/release and CPU architectures, plus a hit test that compares what the shooter saw with what the server rewound to, including forged timestamps and directions.

### Cross-domain links

Typed edges that connect this domain to other domains after the Wave 4 merge. Hypothesis links are untested.

- `ch_cooldown_arrival_bunching` (D12) **pairs_with** `ch_roblox_processreceipt_idempotency` (D16): D16 repeated client requests must also be idempotent.
- `ch_fighting_input_buffer_leniency` (D03) **pairs_with** `ch_rollback_input_delay_budget` (D12): Rollback delay changes perceived input timing.
- `ch_interest_management_spatial_hash` (D12) **pairs_with** `ch_chunk_streaming_hitch_budget` (D07): D07 spatial partitioning.
- `ch_interp_timeline_catchup_slowdown` (D12) **pairs_with** `ch_interpolation_damping` (D05): D05 smoothing of visual motion.
- `ch_latency_tolerant_distance_checks` (D12) **pairs_with** `ch_client_reported_hit_validation` (D06): D06 client-reported hit validation.
- `ch_obby_checkpoint_stage_order` (D03) **pairs_with** `ch_roblox_datastore_ordered_retries` (D12): Saving stages depends on reliable data store writes.
- `ch_open_cloud_luau_concurrency_and_rate_limits` (D04) **pairs_with** `ch_roblox_datastore_ordered_retries` (D12): Backoff patterns for Roblox cloud throttling.
- `ch_roblox_client_owned_movement_authority` (D12) **requires** `ch_server_authoritative_validation` (D15): Movement checks belong on the server.
- `ch_roblox_lagcomp_render_time_rewind` (D12) **pairs_with** `ch_client_reported_hit_validation` (D06): D06.
- `ch_roblox_owned_part_exploit_surface` (D12) **requires** `ch_server_authoritative_validation` (D15): Touched gameplay needs server checks.
- `ch_roblox_server_authority_misprediction` (D12) **requires** `ch_fixed_timestep_input` (D05): D05 fixed simulation step.
- `ch_roblox_shared_module_server_branch` (D05) **pairs_with** `ch_roblox_remote_nan_payload` (D12): Server handlers must validate what clients send.
- `ch_rollback_partial_restore_and_deferred_deletion` (D12) **pairs_with** `ch_ecs_entity_lifetime` (D05): Entity lifetime handling affects rollback.
- `ch_rollback_sparse_saving_tradeoff` (D12) **pairs_with** `ch_desync_replay_divergence_tooling` (D14): D14 desync tooling; sparse saving is incompatible with GGRS sync tests.
- `ch_rollback_state_scope_and_serialization` (D12) **pairs_with** `ch_deterministic_replay_bug_reports` (D14): D14 replay and determinism testing.
- `ch_rollback_state_scope_and_serialization` (D12) **requires** `ch_cross_platform_determinism` (D05): D05 determinism.
- `ch_round_intermission_late_join` (D03) **pairs_with** `ch_roblox_session_lock_shutdown` (D12): Server lifecycle affects round state.
- `ch_simulator_click_rate_limit` (D03) **pairs_with** `ch_roblox_remote_nan_payload` (D12): Remote handlers must validate payloads and rates.
- `ch_simulator_pet_equip_validation` (D03) **pairs_with** `ch_roblox_remote_nan_payload` (D12): Instance arguments from clients must be validated.
- `ch_snapshot_quantization_position_orientation` (D12) **pairs_with** `ch_large_world_precision_jitter` (D07): D07 precision far from origin affects quantized positions.
- `ch_stream_rate_limit_jitter_margin` (D12) **pairs_with** `ch_roblox_vr_avatar_tracking_limits` (D18): VR pose streaming limits.
- `ch_cloud_save_conflict_timestamp_lock` (D12) **pairs_with** `ch_cloud_save_conflict_resolution` (D16): Existing conflict policy node (D16).
- `ch_cloud_save_conflict_timestamp_lock` (D12) **pairs_with** `ch_proton_cloud_save_blank_prefix` (D14): Blank saves syncing across platforms (D14).
- `ch_fighting_rollback_unsaved_combat_state` (D03) **pairs_with** `ch_rollback_determinism` (D12): General rollback determinism checklist in D12.
- `ch_fighting_rollback_unsaved_combat_state` (D03) **pairs_with** `ch_rollback_state_scope_and_serialization` (D12): State scope for rollback saves.
- `ch_fighting_rollback_unsaved_combat_state` (D03) **same_root_cause** `fm_lockstep_iteration_order_and_input_desync` (D12): Determinism depends on every piece of simulation state being saved and ordered the same way.
- `ch_roblox_memorystore_queue_duplicate_match` (D03) **same_root_cause** `fm_roblox_memorystore_queue_duplicate_processing` (D12): MemoryStore queue items can be delivered again or expire, so matchmaking tickets need idempotent claiming.
- `ch_roblox_profile_migration_reconcile_versions` (D12) **requires** `ch_save_migration_fixture_testing` (D16): Fixture saves from each release (D16).
- `ch_roblox_profile_migration_reconcile_versions` (D12) **pairs_with** `ch_save_schema_versioning` (D05): General save schema versioning (D05).
- `ch_roblox_receipt_saved_before_grant_confirmed` (D16) **pairs_with** `ch_roblox_session_lock_shutdown` (D12): Session locking keeps purchase history current.
- `ch_roblox_teleport_client_call_or_access_settings` (D03) **pairs_with** `ch_roblox_owned_part_exploit_surface` (D12): Client authority is a recurring exploit surface.
- `ch_roblox_update_mixed_server_versions` (D16) **pairs_with** `ch_roblox_session_lock_shutdown` (D12): Restarts trigger shutdown saves that must finish within the shutdown window.
- `ch_steam_beta_branch_save_incompatibility` (D16) **pairs_with** `ch_steam_cloud_saves` (D12): Cloud sync spreads changed saves.
- `fm_fp_compiler_fma_transcendental_desync` (D12) **pairs_with** `ch_cross_platform_determinism` (D05): Cross-platform determinism overview (D05).
- `fm_lockstep_iteration_order_and_input_desync` (D12) **pairs_with** `ch_desync_replay_divergence_tooling` (D14): Checksum and state-dump tooling for divergence (D14).
- `fm_profilestore_messageasync_unprocessed_repeat` (D12) **pairs_with** `ch_roblox_processreceipt_idempotency` (D16): Same idempotent-grant principle for paid items (D16).
- `fm_profilestore_slow_load_unreleased_session` (D12) **pairs_with** `ch_reconnect_session_lock_stale_load` (D14): Fast reconnects and teleports loading stale data (D14).
- `fm_roblox_datastore_per_key_throughput` (D12) **pairs_with** `ch_trade_leave_before_save_duplication` (D06): A single global item index is a hot, oversized key (D06).
- `fm_roblox_datastore_version_history_hourly` (D12) **pairs_with** `ch_cloud_save_rollback_known_good` (D16): Cloud-save restore points on other platforms (D16).
- `fm_roblox_datastore_version_history_hourly` (D12) **pairs_with** `ch_liveops_rollback_save_compat` (D16): Snapshot before storage-logic updates (D16).
- `fm_roblox_datastore_version_history_hourly` (D12) **pairs_with** `ch_roblox_datastore_snapshot_before_update` (D16): Version history is hourly, so take a snapshot before a data-changing update.
- `fm_roblox_purchaseid_cache_eviction_double_grant` (D12) **pairs_with** `ch_roblox_processreceipt_idempotency` (D16): Idempotency depends on retaining PurchaseIds (D16).
- `fm_roblox_purchaseid_cache_eviction_double_grant` (D12) **pairs_with** `ch_roblox_receipt_saved_before_grant_confirmed` (D16): Stored PurchaseId history must survive for the double-grant check to hold.
- `fm_roblox_receipt_ack_before_saved` (D12) **pairs_with** `ch_idempotency_key_retry_grants` (D14): General idempotency keys for retried grants (D14).
- `fm_roblox_receipt_ack_before_saved` (D12) **pairs_with** `ch_roblox_processreceipt_idempotency` (D16): Receipt idempotency rules this node extends with save confirmation (D16).
- `fm_roblox_receipt_ack_before_saved` (D12) **same_root_cause** `ch_roblox_receipt_saved_before_grant_confirmed` (D16): Same rule: return PurchaseGranted only after the PurchaseId is saved; D16 adds forced-save-failure and double-replay checks.
- `fm_roblox_teleport_data_insecure_or_stale` (D12) **pairs_with** `ch_reconnect_session_lock_stale_load` (D14): Teleport handoff can load stale data (D14).
- `fm_roblox_teleport_data_insecure_or_stale` (D12) **pairs_with** `ch_roblox_teleport_data_missing_or_stripped` (D03): TeleportData is neither secure nor guaranteed to arrive; keep important data server-side.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_multiplayer_bug`, `qr_save_data` (Triggers B & C).
- **Detailed References:** [DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md)
- **Challenge Nodes:** `ch_cross_platform_determinism`, `ch_snapshot_interpolation_buffer`, `ch_client_prediction_reconciliation`, `ch_rollback_input_delay_budget`, `ch_rollback_determinism`, `ch_lag_compensation_rewind`, `ch_roblox_session_lock_shutdown`, `fm_roblox_bindtoclose_cutoff`, `ch_roblox_datastore_ordered_retries`, `ch_roblox_remote_nan_payload` (look up with `scripts/qr.py --id` or `--neighbors`).
