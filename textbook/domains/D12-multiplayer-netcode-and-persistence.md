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

### Wave 7 challenge nodes (27)

Merged from the Wave 7 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### An object or player shows up for one player but not for another because a per-peer visibility or observer rule excludes that peer (`fm_replication_scope_hides_object_from_peer`)
- **Symptom:** My friend can't see my character, or an object appears on one player's screen but not on another's.
- **Failure class:** replication_desync
- **Root cause:** Servers send each object only to peers inside its replication scope, and scope is computed from rules such as scene membership, visibility flags and per-client views. When a rule excludes a peer that gameplay expects to see the object, that peer's world silently diverges.
- **Fix:** Decide per object which peers must see it, then check every rule that can hide it: scene membership, visibility flags and filters, per-client views, and spawners. Make sure the peer is added to the object's scope before the object spawns or updates, and re-check after scene changes and late joins.
- **Signals:** scene network objects not being enabled for clients; visibility does not affect the MultiplayerSpawner; get_cached_object: ID # not found in cache of peer 1
  - Variant (fishnet): Make sure each client is added to the scene that holds the scene objects (AddConnectionToScene after OnClientLoadedStartScenes), or review the NetworkObserver scene condition.
  - Variant (unity_ngo): If CheckObjectVisibility is assigned, confirm it returns true for every client that should see the object, and use NetworkShow(clientId) when visibility changes after spawn.
  - Variant (colyseus, StateView since Colyseus 0.16): Assign a StateView to client.view and add each schema instance whose .view() fields that client must see.
  - Variant (godot, reported on Godot 4.6): Avoid nested spawners when using network visibility, keep the spawned node's authority matching the spawner's authority (server) or give authority only to an input child, and add visibility control on dynamically loaded levels.
- **Self-check (runtime):** Run a server with two or more clients, including one that joins late and one that changes scene. After each join or scene change, list every gameplay object on the server and on each client; compare the sets against the intended visibility for that peer. Pass when: Each client holds exactly the objects it is meant to see, and no object is missing on one client while present on another that should see it.
- **Concrete settings & micro-insights:**
  - Fish-Net observers: a client that is not an observer of an object does not activate it and receives no messages for it; scene objects stay disabled and instantiated objects are not created until the client becomes an observer.
  - Fish-Net scene condition: a common problem is scene network objects not being enabled for clients, because the client is not part of the scene where the object resides. The fix adds the connection to the scene after it loads start scenes (AddConnectionToScene), which the default PlayerSpawner does only when a player object is spawned.
  - Unity Netcode for GameObjects visibility: when a NetworkObject is hidden from a client, that client despawns and destroys its clone and receives no traffic for it. CheckObjectVisibility runs when new clients connect or just before the object spawns; if it is not assigned, the object is visible to all clients.
  - Colyseus StateView (since 0.16, replacing the experimental filter decorators): fields tagged .view() are visible only to clients whose StateView contains that schema instance, and a StateView must be assigned to client.view.
  - Godot MultiplayerSynchronizer: spawners handle nodes according to synchronizer visibility only as long as the node at root_path was spawned by one of them.
  - Godot forum, nested spawners: nested visibility does not work; if a level is loaded dynamically, a spawn request can arrive before the spawner exists on the client. A later reply found that if a spawned node does not have matching authority with its spawner, synchronizer visibility is disregarded, so player scenes handed to peers spawned everywhere.
- **Trade-off:** Narrower scope saves bandwidth and hides private data, but every scope rule is another way for a peer to miss an object it needs.
- **Sources:** [1](https://fish-networking.gitbook.io/docs/guides/features/observers) [2](https://docs.unity3d.com/Packages/com.unity.netcode.gameobjects@2.11/manual/basics/object-visibility.html) [3](https://docs.colyseus.io/state/view/) [4](https://raw.githubusercontent.com/godotengine/godot/master/modules/multiplayer/doc_classes/MultiplayerSynchronizer.xml) [5](https://forum.godotengine.org/t/multiplayersynchonizer-visibility-does-not-affect-spawner/137629)
- **Linked challenges:** `pairs_with` `ch_interest_management_spatial_hash`: Interest management is deliberate scope; this node covers scope that hides objects by mistake.; `same_root_cause` `fm_godot_synchronizer_visibility_authority_recursive`: Visibility control breaks when the synchronizer's authority moves to a client.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### Godot spawned objects ignore visibility or fail on the second client because authority was set recursively on their synchronizer (`fm_godot_synchronizer_visibility_authority_recursive`)
- **Symptom:** The first player who joins sees everything, but the second player gets errors and is missing objects.
- **Failure class:** replication_desync
- **Root cause:** Visibility is controlled by the peer that holds authority over the synchronizer. A recursive authority change hands that control to a client, so the server's visibility decisions stop applying to the spawned object.
- **Fix:** Keep the MultiplayerSynchronizer that controls visibility owned by the server. Call set_multiplayer_authority with recursive false on the spawned object, or set the synchronizer's authority back to the server afterwards, and give client authority only to the child node that sends input.
- **Signals:** get_cached_object: ID # not found in cache of peer 1
- **Versions:** reported on Godot 4.3
- **Self-check (static):** Find every set_multiplayer_authority call on nodes spawned by a MultiplayerSpawner whose synchronizer uses public_visibility false, set_visibility_for or visibility filters. Check that the call passes recursive false or that the synchronizer authority is reset to 1 afterwards. Pass when: Every visibility-controlling synchronizer on spawned objects keeps server authority, and a three-peer run shows no cache errors on the second client.
- **Concrete settings & micro-insights:**
  - Godot forum, solved: the problem was that SetMultiplayerAuthority set the authority recursively, including for the synchronizer that controlled visibility. Setting authority only on the parent object and leaving the synchronizer's authority on the server restored the expected behaviour.
  - Same thread: commenting out the authority assignment in the custom spawn function made the errors disappear; setting it later by RPC brought them back.
  - Setup in the report: headless dedicated server plus two clients, nested MultiplayerSpawner inside a world spawned by another spawner, world synchronizer public visibility off and enabled per peer.
  - Related forum reply: avoid giving a scene's authority away when the spawner is authed to the server; auth only a child node that sends input to the server.
- **Trade-off:** Server-owned synchronizers keep visibility control but need client input to travel by RPC.
- **Sources:** [1](https://forum.godotengine.org/t/issues-with-multiplayerspawner-multiplayersynchronizer-public-visibility-and-setvisibilityfor-get-cached-object-id-not-found-in-cache-of-peer-1/94304) [2](https://forum.godotengine.org/t/multiplayersynchonizer-visibility-does-not-affect-spawner/137629)
- **Linked challenges:** `same_root_cause` `fm_replication_scope_hides_object_from_peer`: Scope rules fail when authority over the visibility controller moves.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.72.

### A remote event arrives with nil instead of the object that was sent (`fm_remote_argument_instance_not_replicated`)
- **Symptom:** The action does nothing and the script complains about a missing object, even though it was passed along.
- **Failure class:** replication_desync
- **Root cause:** An instance reference can only cross the network if the receiver can also see that instance; otherwise the reference is replaced by nil without an error at the send site.
- **Fix:** Only pass instances that both sides can see, such as objects in Workspace or ReplicatedStorage. For server-only or client-only objects, send an identifier or the data the receiver needs instead of the instance, and check received instance arguments for nil.
- **Signals:** attempt to index nil; received nil instead of the instance
  - Variant (bevy_replicon): Entity ids differ between server and client; mark entity fields in components with #[entities] and register messages or events that carry entities with the mapped variants such as add_mapped_server_message.
- **Self-check (static):** For every FireClient, FireAllClients, FireServer or Invoke call, trace each instance argument to where it is created or parented. Flag arguments under ServerStorage, ServerScriptService, or created in a LocalScript and sent to the server. At runtime, log any handler that receives nil where an instance is expected. Pass when: Every instance passed through a remote is replicated to the receiving side, and no handler receives nil for an instance argument.
- **Concrete settings & micro-insights:**
  - Roblox remote docs: if a RemoteEvent or RemoteFunction passes a value that is only visible to the sender, it is not replicated and the receiver gets nil instead.
  - Server to client example: a part parented to ServerStorage and sent with FireClient arrives as nil because the client cannot access ServerStorage.
  - Client to server example: a part created in a LocalScript and sent with FireServer arrives as nil on the server because the server does not know about it.
  - Functions passed as remote arguments are also not replicated and arrive as nil; metatables are lost in transfer.
- **Trade-off:** Sending identifiers needs a lookup on the receiving side, but avoids silent nil arguments.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/events/remote.md)
- **Linked challenges:** `pairs_with` `ch_roblox_remote_nan_payload`: Remote argument pitfalls on Roblox.; `same_root_cause` `fm_replication_scope_hides_object_from_peer`: Both come from an object being outside what a peer can see.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.62.

### A change made only on one player's screen disappears after that player walks away and comes back (`fm_local_only_change_lost_on_stream_out`)
- **Symptom:** I changed something on my screen, walked away, came back, and it was back to how it was.
- **Failure class:** replication_desync
- **Root cause:** A streamed instance is re-created on the client from the server's replicated state, so any change that existed only on the client is not part of what comes back.
- **Fix:** Keep client-only visual state in the client script, keyed by a stable id, and re-apply it when the instance streams back in, or make the change on the server if other players should see it. Do not rely on local property edits of streamed instances surviving stream out.
- **Signals:** local-only changes lost after streaming out
- **Self-check (runtime):** In a streaming-enabled playtest, apply each client-side visual change, move the character beyond StreamingTargetRadius until the instance streams out, return, and compare the instance properties with the intended local state. Pass when: Client-side visual state is restored after stream out and stream in, or is intentionally server-owned.
- **Concrete settings & micro-insights:**
  - Roblox streaming docs: when an instance streams out it is parented to nil so existing Luau state reconnects if it streams back in; it is not destroyed like Destroy().
  - Same docs: local-only changes to instance properties, meaning changes that exist on a client and have not been replicated to the server, can be lost if the instance streams out and later streams back in.
  - Streaming applies only to descendants of Workspace; ReplicatedStorage and ReplicatedFirst are not streamed.
  - StreamingMinRadius default recommendation is 64; regions inside it never stream out.
- **Trade-off:** Re-applying local state on stream-in adds bookkeeping, but keeps client-side visuals stable.
- **Sources:** [1](https://create.roblox.com/docs/workspace/streaming)
- **Linked challenges:** `pairs_with` `ch_roblox_streaming_waitforchild`: Streaming changes which instances exist on a client.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### A synced value reaches players once and then never updates again (`fm_unreliable_field_frozen_on_websocket_transport`)
- **Symptom:** Other players stop moving or a value stays stuck at what it was when I joined.
- **Failure class:** replication_desync
- **Root cause:** A delivery option that depends on a transport feature silently stops sending updates when the transport lacks that feature, so clients keep the first value they received.
- **Fix:** Keep fields reliable unless the room runs on WebTransport. If .unreliable() is used, confirm the transport is WebTransport, and watch the room log for the warning.
- **Signals:** field reaches clients once, in the full state sync, and then freezes
- **Versions:** Colyseus 0.18 docs
- **Self-check (runtime):** Start the room on the deployed transport, change every synced field on the server several times, and record each client's view after each change. Flag fields that change on the server but not on clients, and scan room logs for warnings. Pass when: Every synced field on every client follows server changes, and no unreliable-field warning appears.
- **Concrete settings & micro-insights:**
  - Colyseus schema docs: .unreliable() sends the field on the unreliable transport channel, dropped rather than retransmitted when congested, which suits values fully replaced every tick.
  - Same docs: the feature is experimental and WebTransport only. On every WebSocket transport the field reaches clients once, in the full state sync, and then freezes; tick patches skip it and the room logs a warning.
  - Plain class properties that are not declared with a t.* builder or @type() decorator are invisible to the serializer.
- **Trade-off:** Unreliable fields save latency under congestion but tie the field to a datagram transport.
- **Sources:** [1](https://docs.colyseus.io/state/schema/)
- **Linked challenges:** `same_root_cause` `fm_replication_scope_hides_object_from_peer`: Updates never reach the client, here because of transport delivery rather than scope.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.74.

### A sync update, RPC or spawn arrives on a peer before the object it refers to exists there (`fm_update_arrives_before_target_exists_on_peer`)
- **Symptom:** When someone joins late, or a new object appears, it shows up but doesn't move, or errors fill the log.
- **Failure class:** replication_desync
- **Root cause:** Messages that refer to an object assume the receiver already has it. Separate channels, scene changes, loading time and nested spawns break that assumption, so the receiver looks up a node that does not exist yet and drops or fails the update.
- **Fix:** Do not send updates for an object until the receiving peer confirms it has created it. Use the engine's spawner or spawn handshake, keep spawners and synchronizers in a scene that exists on every peer before connecting, pause replication to a peer while it loads, and queue or defer messages that name an object the receiver does not have yet.
- **Signals:** get_node: Node not found; process_simplify_path: Parameter "node" is null; KeyNotFoundException; The player has not spawned yet on this client
  - Variant (godot): Spawn replicated nodes through MultiplayerSpawner, keep the spawner in a scene present before connecting, add synchronized children with force_readable_name true, list spawnable scenes by path rather than UID, and send late joiners the current game state before they enter the level.
  - Variant (unity_ngo, issue 790 on MLAPI 0.1.0, fixed by PR 948): Do not assume an RPC that names a newly spawned NetworkObject arrives after the spawn on older versions; upgrade past the fix, or have the receiver wait until the object is in SpawnedObjects before using it.
  - Variant (bevy_replicon): Insert Disabled on the ConnectedClient while the client loads and remove it when ready; resend any messages or events the client needs after enabling, because they are not queued while disabled.
- **Self-check (runtime):** Run a host and two clients; have client B join after client A has spawned and moved, and repeat with artificial latency and a slow scene load. Capture logs on every peer and compare the set of synced objects and their positions across peers after each join. Pass when: No missing-node, cache or spawn-order errors appear, and the late joiner sees every existing object and its subsequent updates.
- **Concrete settings & micro-insights:**
  - Godot forum, solved (4.5): a late joiner spawned the earlier client's character but it did not move, with 'get_node: Node not found' and 'process_simplify_path: Parameter "node" is null'. Reply: spawners wait for a confirmation packet before allowing their managed synchronizers to start talking; without a spawner, confirm the remote peer spawned its instance before changing visibility.
  - Same thread solution: the menu scene that handled connecting had no MultiplayerSpawner, so the client could not find the nodes. A staging scene containing the MultiplayerSpawner was loaded before connecting, then the map was added as a child.
  - Godot forum (4.6): a late join client that had not spawned the player yet got node-not-found errors; the late joiner needs the game state so it can spawn players and pickups, and should wait to receive it before changing scene.
  - Godot forum: when adding synchronized children, use add_child with force_readable_name true, otherwise the name based on peer id may be discarded. Godot docs: RPC nodes must have the same NodePath on both sides, so set force_readable_name to true in add_child for nodes that use RPCs.
  - Godot issue: MultiplayerSpawner Auto Spawn List entries given as UIDs do not spawn on clients and print get_node Node not found and process_simplify_path errors; workaround is to add spawnable scenes by path, resolving UIDs with ResourceUID.get_id_path if needed.
  - Unity Netcode for GameObjects issue 790 (MLAPI 0.1.0): an RPC that referenced a just-spawned object could arrive before the spawn because spawn calls and RPCs used different ReliableSequenced channels and lost ordering; the lookup threw KeyNotFoundException. Marked fixed by pull request 948.
  - Bevy replicon: insert Disabled on a client's server-side ConnectedClient to pause replication while it loads; on re-enable, new entities and latest values catch up, but network messages and events are not queued per disabled client for replay.
  - Godot forum, nested spawners: a peer joining after some children of a nested spawner were freed can get node-not-found errors; one repro turned out to be a missing spawn list entry for the parent spawnable, so the parent never spawned and the host then tried to spawn its child.
- **Trade-off:** Waiting for spawn confirmation delays the first updates slightly, but prevents updates from being applied to missing objects.
- **Sources:** [1](https://forum.godotengine.org/t/multiplayersynchronizer-failing-to-sync-for-late-joiners/124269) [2](https://forum.godotengine.org/t/node-not-found-multiplayersynchronizer-on-client-late-joining/137234) [3](https://forum.godotengine.org/t/host-client-desync-on-spawn/138269) [4](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/networking/high_level_multiplayer.rst) [5](https://gitmemories.com/godotengine/godot/issues/90903) [6](https://gitmemories.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/790) [7](https://docs.rs/bevy_replicon/latest/bevy_replicon/) [8](https://forum.godotengine.org/t/multiplayerspawner-node-not-found-error/90343)
- **Linked challenges:** `same_root_cause` `fm_message_targets_object_already_removed`: Both are messages that name an object the receiver does not have, one too early and one too late.; `pairs_with` `ch_roblox_boot_replication_order`: Client boot order before objects exist.; `requires` `fm_late_joiner_missing_current_state`: Late joiners need the current state before updates apply.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.72.

### An error appears when a message arrives for an object that was already destroyed or despawned (`fm_message_targets_object_already_removed`)
- **Symptom:** The game works, but errors show up in the log when something gets picked up, destroyed or goes out of view.
- **Failure class:** replication_desync
- **Root cause:** Network messages travel with latency, so a message about an object can arrive after the receiver removed it or before the receiver was given it; a receiver that treats the missing object as an error reports a race that is normal.
- **Fix:** Treat messages for objects that no longer exist as harmless and ignore them, upgrade to engine versions that do so, or keep the object deactivated for a short grace period before freeing it on the authority. Make handlers tolerate a missing target.
- **Signals:** process_confirm_path: Parameter "node" is null; An RPC called on a NetworkObject that is not in the spawned objects list; OnChangeOwner: Could not find object with netId
- **Versions:** Godot error appeared in 4.2; NGO fixed in 1.12.0
  - Variant (godot, seen in 4.2.1, not in 4.1): Deactivate the object on the server and delay queue_free briefly so in-flight RPCs still find it, or upgrade if a later release handles it.
  - Variant (unity_ngo, fixed in NGO 1.12.0): Upgrade to NGO 1.12.0 or later, which ignores RPCs for despawned objects.
  - Variant (mirror): Replicate ownership as part of the spawn payload or guard the ownership handler when the object is not spawned on that client.
- **Self-check (log):** Run a multi-peer session with simulated latency, repeatedly spawn, despawn, pick up and destroy networked objects, and move peers in and out of interest range. Scan logs for missing-node, not-spawned or netId errors. Pass when: No errors are logged for messages that target objects removed or not yet visible on the receiver.
- **Concrete settings & micro-insights:**
  - Godot forum (4.2.1): a server RPC that called QueueFree removed the object on both sides but logged 'get_node: Node not found' and 'process_confirm_path: Parameter "node" is null' on the server; the error did not occur in 4.1. Suggested workaround: deactivate the node on the server and delay freeing for a bit, only on the server.
  - Unity Netcode for GameObjects issue 3007 (NGO 1.9.1): a client RPC arriving after the host despawned the object raised 'InvalidOperationException: An RPC called on a NetworkObject that is not in the spawned objects list.' A maintainer replied it would be resolved in NGO 1.12.0, which ignores the RPC and logs a warning only when developer logging is enabled.
  - Mirror issue 2988: with interest management, a client can receive a ChangeOwnerMessage before it has spawned the object, logging 'OnChangeOwner: Could not find object with netId'.
- **Trade-off:** Ignoring late messages hides real mistakes if the target never existed, so log them at debug level.
- **Sources:** [1](https://forum.godotengine.org/t/sending-rpc-for-queufree-gets-node-not-found-error/37383) [2](https://gitmemories.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3007) [3](https://gitmemories.com/MirrorNetworking/Mirror/issues/2988)
- **Linked challenges:** `same_root_cause` `fm_update_arrives_before_target_exists_on_peer`: Messages naming objects the receiver does not have.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.68.

### Godot RPCs fail or behave oddly because the RPC declarations differ between peers (`fm_rpc_declaration_mismatch_between_peers`)
- **Symptom:** Multiplayer actions don't happen on the other player's side, and the log shows an RPC error.
- **Failure class:** replication_desync
- **Root cause:** RPCs are matched across peers by node path and a checksum over the script's RPC declarations, so any difference in declarations or names makes the receiver reject the call.
- **Fix:** Declare the same RPC functions with the same @rpc settings on every peer, keep them on the same node path, and add dynamically created nodes with force_readable_name so their names match. Make sure all peers run the same game version.
- **Signals:** The rpc node checksum failed. Make sure to have the same methods on both nodes
- **Self-check (static):** For each script with @rpc functions, confirm the same script and node path exist on server and client builds, and that every add_child of an RPC-using node passes force_readable_name true. Run two peers and scan logs for checksum errors. Pass when: RPC declarations and node paths match on all peers, and no RPC checksum errors appear in a two-peer run.
- **Concrete settings & micro-insights:**
  - Godot high-level multiplayer docs: both sides must declare the RPC with the same signature, evaluated with a checksum of all RPCs; all RPCs in a script are checked at once, even unused ones.
  - The signature includes the @rpc declaration, the function, return type and the NodePath; function arguments are not checked for matching.
  - If matching fails, the error message may be unrelated to the RPC function currently being tested.
  - Nodes expected to use RPCs must have the same NodePath and name; set force_readable_name to true when adding them with add_child.
  - Godot forum: an RPC node checksum error happens when a node path exists but the RPC method does not; a version check on connection avoids mismatches between different builds.
- **Trade-off:** Strict matching catches mismatched builds early but makes partial updates between versions fail.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/networking/high_level_multiplayer.rst) [2](https://forum.godotengine.org/t/rpc-checksum-error-handle/94782) [3](https://forum.godotengine.org/t/host-client-desync-on-spawn/138269)
- **Linked challenges:** `pairs_with` `fm_missing_remote`: Missing remote or RPC targets.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.64.

### Some multiplayer messages never take effect because they were sent unreliably and dropped (`fm_unreliable_message_dropped_without_handler_or_oversize`)
- **Symptom:** Sometimes an effect, sound or update just doesn't happen for some players.
- **Failure class:** replication_desync
- **Root cause:** Unreliable delivery trades arrival guarantees for speed, so a message can vanish when the receiver is not ready, the payload is too large, or the sender is too fast, and nothing reports the loss.
- **Fix:** Use unreliable delivery only for data that is resent continuously or is cosmetic. Connect handlers before messages can arrive, keep unreliable payloads small, and put anything that changes gameplay state on a reliable channel or replicated property.
- **Signals:** Remote event invocation; UnreliableRemoteEvent message discarded
  - Variant (roblox): Connect OnClientEvent or OnServerEvent handlers during startup; keep UnreliableRemoteEvent payloads at or under 1,000 bytes; use a reliable RemoteEvent for state changes.
  - Variant (unreal): Treat executed GameplayCues as unreliable; for state that must persist, apply the cue through a GameplayEffect and drive visuals from WhileActive and OnRemove.
- **Self-check (static):** List every unreliable message type (UnreliableRemoteEvent, unreliable RPC or channel, executed gameplay cue). Check that each carries only cosmetic or continuously refreshed data, that its handler is connected at startup before any sender can fire, and that payloads stay under the engine's unreliable size limit. In a test with simulated loss, count sent versus handled messages. Pass when: No gameplay-critical state depends on an unreliable message, handlers are connected before sending starts, and cosmetic loss stays within the tolerated rate.
- **Concrete settings & micro-insights:**
  - Roblox remote docs: UnreliableRemoteEvents guarantee neither delivery nor order. They can be dropped when lost in transit, when congested and waiting too long, when the payload is larger than 1,000 bytes, when the client fires faster than the throttling limit, or when nothing is connected to the handler when the message arrives.
  - Unlike a RemoteEvent, which queues messages until a handler connects, an UnreliableRemoteEvent discards the message immediately if no handler is connected.
  - Roblox RemoteEvents are reliable and ordered, including across different RemoteEvent instances; if no handler is connected, messages are queued in order, and once the queue is full further messages are discarded with a 'Remote event invocation' error.
  - Roblox: ordering applies to when each handler starts, not when it finishes, so a yielding handler can let the next message start first. RemoteFunction invocations and RemoteEvent messages have no guaranteed relative order.
  - Unreal GAS community documentation: executed GameplayCues are applied via unreliable multicasts and are always unreliable; for reliable cue state, apply it from a GameplayEffect and use WhileActive to add and OnRemove to remove the effect.
- **Trade-off:** Reliable delivery guarantees arrival but can delay later messages behind a lost one.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/events/remote.md) [2](https://raw.githubusercontent.com/tranek/GASDocumentation/master/README.md)
- **Linked challenges:** `pairs_with` `ch_remote_undelivered_on_disconnect`: Reliable Roblox remotes queue until a handler connects; unreliable ones do not.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### A player who left stays visible in the game as a frozen or ghost character (`fm_departed_peer_objects_not_cleaned_up`)
- **Symptom:** Someone left the game, but their character is still standing there for everyone else.
- **Failure class:** replication_desync
- **Root cause:** Object lifetime is tied to a connection only if the authority handles the disconnect and replicates removal. A missed disconnect signal, an unclean leave, or cleanup logic that skips some owned objects leaves orphans that other peers keep displaying.
- **Fix:** Have the server listen for peer disconnects from startup, remove the departed peer's player and owned objects there, and replicate the removal. Make leaving clients disconnect explicitly instead of only changing scene. Decide deliberately which owned objects survive a disconnect, and test reconnects.
- **Signals:** player still visible after disconnect; owned object left behind after client disconnects
  - Variant (godot): Connect peer_disconnected in the host setup, free the peer's node on the server and replicate it, and call disconnect_peer on the server id before the client changes scene.
  - Variant (mirror, fixed in Mirror 6.5.3): Upgrade to Mirror 6.5.3 or later, and make sure owned objects are destroyed or reassigned on disconnect even when no player controller is used.
  - Variant (unity_ngo): Set DontDestroyWithOwner on objects that must survive the owner leaving; use a current NGO version where PlayerObject handling respects it, and reassign the kept object on reconnect.
- **Self-check (runtime):** Run a server with three clients. Disconnect one client by closing it, one by leaving through the menu, and one by kicking; then reconnect one of them. After each step, compare the player and owned-object lists on the server and every remaining client with the connected peer list. Pass when: No object belonging to a departed peer remains unless it is intentionally kept for reconnect, and a reconnecting peer gets exactly one player object.
- **Concrete settings & micro-insights:**
  - Godot forum, solved (4.2.1): a player who left by changing to the menu scene still showed on other players' screens. The fix connected multiplayer.peer_disconnected on the host at startup and had the leaving client call multiplayer_peer.disconnect_peer(1) before changing scene.
  - Same thread: clients should connect to multiplayer.server_disconnected to return to the menu when the host closes; ports below 1024 need admin permissions.
  - Mirror issue 1346: an object spawned with client authority was left behind when the client disconnected; resolved in Mirror 6.5.3.
  - Mirror issue 223: owned objects persisted after disconnect when no player controller was used, for example couch co-op with several players per client; a pull request was proposed as the fix.
  - Unity Netcode for GameObjects ownership docs: set NetworkObject.DontDestroyWithOwner to true so a client-owned NetworkObject is not destroyed when its owning client leaves.
  - Unity NGO issue 1424 (1.0.0-pre.3): disconnecting destroyed the client's PlayerObject even when DontDestroyWithOwner was set; maintainers posted a fix for the next patch. Keeping the object lets a reconnecting player be reassigned it with its state intact.
- **Trade-off:** Destroying owned objects on disconnect is simple, but reconnect support needs them kept and reassigned.
- **Sources:** [1](https://forum.godotengine.org/t/godot-4-disconnect-player/58503) [2](https://gitmemories.com/MirrorNetworking/Mirror/issues/1346) [3](https://gitmemories.com/MirrorNetworking/Mirror/issues/223) [4](https://docs.unity3d.com/Packages/com.unity.netcode.gameobjects@2.11/manual/components/core/networkobject-ownership.html) [5](https://gitmemories.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/1424)
- **Linked challenges:** `pairs_with` `ch_queue_pad_teleport_flush`: Players left behind in queues after leaving.; `same_root_cause` `fm_late_joiner_missing_current_state`: Join and leave paths must keep every peer's object set equal to the server's.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.66.

### A player who joins after the game started sees an incomplete or frozen world (`fm_late_joiner_missing_current_state`)
- **Symptom:** When I join a game that's already going, I can't see the other players, or things are stuck where they started.
- **Failure class:** replication_desync
- **Root cause:** Change-based replication only sends what changes after a peer is listening. A peer that arrives later must be given the accumulated state explicitly, and any join hook tied to a scene that is no longer active never runs.
- **Fix:** When a peer becomes ready in the gameplay scene, send it a full snapshot of current players and objects, and have it wait for that snapshot before entering. Keep spawners and synchronizers present in the scene the peer connects into, and check objects whose authority changed after a disconnect.
- **Signals:** get_node: Node not found; late joiner sees objects stuck at spawn state
- **Self-check (runtime):** Start a session, let existing players move and change objects, then join a new client and reconnect a previous one. After each join, compare the new client's object list, positions and properties with the server's. Pass when: Every late joiner and reconnecting client matches the server state within a short settling time and receives later updates.
- **Concrete settings & micro-insights:**
  - Godot forum (4.6): joining worked when the character was chosen after the client joined, but choosing before the other client joined left the host player floating and produced errors. The connection signal lived in the main menu, so if the server was not in that scene peer_connected never fired for the late joiner. The fix connected peer_connected in the gameplay scene, sent the state to the new client, and had the client wait for it before changing scene.
  - Godot forum: a late joiner spawned an earlier client's character, but it did not move; the synchronizer reported node not found.
  - Godot forum, unanswered report (4.4.1): after reassigning a disconnected peer's node authority to the server, already connected clients kept receiving updates, but newly connected clients did not get synchronization for that node and it stayed at its spawned state. Treat as a lead.
  - Godot forum: nested MultiplayerSpawner node-not-found errors on reconnect or mid-game join were linked to nested spawners and freed children.
- **Trade-off:** A full snapshot on join costs bandwidth at join time but avoids half-initialized worlds.
- **Sources:** [1](https://forum.godotengine.org/t/node-not-found-multiplayersynchronizer-on-client-late-joining/137234) [2](https://forum.godotengine.org/t/multiplayersynchronizer-failing-to-sync-for-late-joiners/124269) [3](https://forum.godotengine.org/t/trouble-re-assigning-authority-of-disconnected-peers/122927) [4](https://forum.godotengine.org/t/multiplayerspawner-node-not-found-error/90343)
- **Linked challenges:** `same_root_cause` `fm_update_arrives_before_target_exists_on_peer`: Late joiners receive updates for objects they have not created yet.; `pairs_with` `ch_round_intermission_late_join`: Late joiners in round-based games.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.66.

### A physics object jumps back and forth between two positions on other players' screens (`fm_remote_physics_proxy_simulated_locally`)
- **Symptom:** The ball or crate shakes or flickers between two spots on my friend's screen, but looks fine on the host.
- **Failure class:** replication_desync
- **Root cause:** A physics body integrates its own motion every step. If a non-authority copy both simulates and receives authoritative transforms, two sources write the same state at different times and the visible result alternates between them.
- **Fix:** On peers that do not own a physics object, stop local simulation from moving it: freeze it, make it kinematic, or apply received transforms inside the physics step. Drive it from received positions and rotation, interpolate between them, and send pushes or impulses to the authority instead of applying them locally.
- **Signals:** object glitches between two locations on client; remote physics object jitters
  - Variant (godot, reported on Godot 4.6.2): Freeze the RigidBody on non-authority peers (freeze = true when not is_multiplayer_authority()), or sync placeholder position and rotation and apply them in _integrate_forces; apply impulses only on the authority and guard repeated push RPCs.
  - Variant (photon_fusion, Fusion 2.0 vs 2.1): With Forecast disabled, keep proxy rigidbodies kinematic (default in Fusion 2.1; Fusion 2.0 needs the compatibility setting), or use Forecast for interactable physics.
  - Variant (fishnet): Set NetworkTransform Component Configuration to Rigidbody or Rigidbody2D so non-owners and the server make the body kinematic and smooth it.
- **Self-check (measure):** Run a host and a client with simulated latency. For each networked physics object on non-authority peers, record position every rendered frame and count direction reversals or jumps larger than the object's normal per-frame motion. Also check that the body is frozen or kinematic there. Pass when: Remote copies move smoothly along the received path with no back-and-forth jumps, and non-authority copies do not run their own dynamics.
- **Concrete settings & micro-insights:**
  - Godot forum, solved (4.6.2): the ball was correct on the server but swapped between the server position and a client position on the client. The synchronizer and RigidBody2D update positions at different points, and RigidBody2D does not like manual position updates outside the physics step; the fix synchronized placeholder position and rotation and applied them in _integrate_forces.
  - Same thread follow-up: setting freeze = true in _ready on peers that are not the multiplayer authority, then syncing only position and rotation, fixed it.
  - Same thread: a client that sends a push RPC on contact can send it several times before the server responds, so the object is flung with an impulse about 5 times too large; worse with latency.
  - Photon Fusion physics overview: with Forecast disabled, proxies are in remote time and in Fusion 2.1 their rigidbodies are set to kinematic by default so interactions happen on the authority. Fusion 2.0 did not set proxy rigidbodies kinematic by default and has a compatibility setting.
  - Fish-Net physics docs: for client-authoritative objects, set the NetworkTransform Component Configuration to Rigidbody or Rigidbody2D so the Rigidbody is made kinematic on non-owners and the server, letting the NetworkTransform smooth it.
  - Godot forum: default Godot physics is not deterministic, so run physics only on the host and send resulting positions, not velocities; buffer the last snapshots and lerp between them to avoid jitter.
- **Trade-off:** Proxy objects cannot react physically on remote peers unless authority is handed over or prediction is added.
- **Sources:** [1](https://forum.godotengine.org/t/muliplayer-syncronizer-on-client-glitches-between-two-locations/142803) [2](https://doc.photonengine.com/fusion/2-shared/manual/physics/physics-overview) [3](https://fish-networking.gitbook.io/docs/guides/features/physics-in-networking) [4](https://forum.godotengine.org/t/physics-networking-how-can-i-properly-do-it-to-my-2d-game/34195)
- **Linked challenges:** `pairs_with` `ch_roblox_server_owned_physics_jitter`: Ownership choice affects remote jitter.; `pairs_with` `ch_snapshot_interpolation_buffer`: Interpolation smooths proxy playback.; `same_root_cause` `fm_client_authoritative_physics_trusted`: Who simulates a physics object decides both smoothness and cheat exposure.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.7.

### Remote objects jump or jitter because interpolation is off, or snap when a synced transform setting changes (`fm_network_transform_interpolation_off_or_reset`)
- **Symptom:** Other players or objects move in little jumps instead of smoothly.
- **Failure class:** replication_desync
- **Root cause:** Remote transforms arrive in discrete updates. Without buffering and interpolation each update is shown as a jump, and a runtime change to a synchronized setting restarts the interpolation state.
- **Fix:** Keep interpolation enabled on NetworkTransform for remote objects. Avoid changing synchronized NetworkTransform properties during play; if a change is needed, do it when the object is not moving or hide the one-frame jump.
- **Signals:** remote object jitter; single frame delta after NetworkTransform property change
- **Self-check (static):** Check every NetworkTransform: Interpolate enabled for objects seen by non-authorities, and no runtime writes to synchronized NetworkTransform properties while the object moves. In a two-peer test with latency, measure frame-to-frame position deltas of remote objects. Pass when: Remote objects interpolate smoothly and no runtime property change resets interpolation during motion.
- **Concrete settings & micro-insights:**
  - NGO NetworkTransform docs: interpolation is enabled by default; when disabled, changes apply immediately on non-authoritative instances, which can result in visual jitter or jumping to new states.
  - When any synchronized NetworkTransform property changes, the transform is effectively teleported: all values are resynchronized and interpolation is reset, which can cause a single frame delta.
  - NetworkTransform interpolates client-side only; hosts or servers may still see stutter from low physics update rates.
  - With unreliable delta updates (UseUnreliableDeltas, enabled by default), each instance sends one axial frame synchronization update per second while moving, so a dropped vital update is corrected within one second. At TickRate 30, losing 5 to 10% of updates over one second still gives a similar interpolated path.
  - Threshold values are not synchronized; after an ownership change the new owner uses its own local thresholds.
- **Trade-off:** Interpolation adds a small delay for remote objects in exchange for smoothness.
- **Sources:** [1](https://docs.unity3d.com/Packages/com.unity.netcode.gameobjects@1.15/manual/components/networktransform.html)
- **Linked challenges:** `pairs_with` `ch_snapshot_interpolation_buffer`: Interpolation buffer basics.; `same_root_cause` `fm_remote_physics_proxy_simulated_locally`: Remote copies need smoothed playback of received state.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Players cheat by moving or teleporting objects because the game trusts positions sent by a client or by the host (`fm_client_authoritative_physics_trusted`)
- **Symptom:** One player zooms around, teleports objects, or always wins, and nothing stops them.
- **Failure class:** replication_desync
- **Root cause:** Whoever simulates an object decides its state. If that machine belongs to a player, the game's truth depends on a party with an incentive to lie, so reported positions and physics results must be validated or moved to a trusted authority.
- **Fix:** For competitive play, keep simulation authority on a trusted server: clients send inputs, the server simulates and validates, and clients predict and reconcile. If a player hosts, accept that the host can cheat, limit host games to co-op or private matches, or validate between peers. Give physics objects nobody controls to the server.
- **Signals:** client-owned object teleports; rogue host can cheat
  - Variant (fishnet): Use server-authoritative NetworkTransform for world physics and client-side prediction with PredictionRigidbody for competitive player objects; reserve client authority for co-op or prototypes.
  - Variant (photon_fusion): Use a dedicated server for competitive sessions; treat Client Host and Shared Authority as trusting player machines.
  - Variant (roblox): Keep gameplay-critical parts server-owned with SetNetworkOwner(nil) where exploits matter, accepting possible jitter for clients, and validate client-owned movement.
- **Self-check (runtime):** Identify which peer simulates each gameplay-critical object and whether the session is hosted by a player. In an automated test, have a client or host report an impossible position or impulse for its objects and check whether the server or other peers accept it. Pass when: In competitive modes, impossible client- or host-reported states are rejected or corrected, or the mode is explicitly limited to trusted co-op.
- **Concrete settings & micro-insights:**
  - Fish-Net physics docs: with client authority the owning client runs physics and others only display what they receive; it is not cheat resistant because the server trusts whatever the client sends, and collisions between two players' objects can look wrong because each sees the other slightly in the past.
  - Fish-Net: server authority suits physics objects nobody controls, such as crates, balls and doors; client-side prediction gives responsiveness with cheat resistance but takes more work. A common mix predicts players while world physics stay server authoritative.
  - Photon Fusion topologies: Client Host runs on one player's machine and is cheaper than a dedicated server, but at the price of the state authority's trustworthiness: a rogue host can cheat. In Shared Authority, authority over objects is distributed among clients.
  - Network model guide: without dedicated servers the choice is one player hosting and being able to cheat, or distributing authority so all players can cheat; distributed authority is insecure because it trusts the client.
  - Godot high-level multiplayer docs: avoid trusting client-reported positions, timers, cooldowns or resource values without checks; send input or movement intent to the authority and validate there.
  - Roblox network ownership docs: Roblox cannot verify physics calculations when a client owns a part, so clients can send bad data such as teleporting the part or moving it through walls.
- **Trade-off:** Server authority costs hosting and needs prediction to feel responsive; client or host authority is cheaper and simpler but trusts players.
- **Sources:** [1](https://fish-networking.gitbook.io/docs/guides/features/physics-in-networking) [2](https://doc.photonengine.com/fusion/current/manual/network-topologies) [3](https://mas-bandwidth.com/choosing-the-right-network-model-for-your-multiplayer-game/) [4](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/networking/high_level_multiplayer.rst) [5](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/physics/network-ownership.md)
- **Linked challenges:** `same_root_cause` `ch_roblox_client_owned_movement_authority`: Client-owned simulation trusted by the server.; `pairs_with` `ch_server_authoritative_validation`: Server validation of client claims.; `pairs_with` `fm_roblox_client_owned_touched_and_fling`: Client-owned parts abused.; `pairs_with` `ch_roblox_server_owned_physics_jitter`: Decide one owner per physics body before tuning ownership jitter.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.58.

### A browser multiplayer or rollback game stutters or lags whenever a packet is lost (`fm_webrtc_reliable_ordered_channel_blocks_realtime_inputs`)
- **Symptom:** The online match freezes for a moment or feels delayed whenever the connection hiccups.
- **Failure class:** replication_desync
- **Root cause:** A reliable ordered channel delivers every message in order, so one lost packet holds back all newer packets until retransmission succeeds. For inputs that are superseded every frame, waiting is worse than dropping and relying on redundancy.
- **Fix:** Create separate data channels per traffic type. Send inputs and frequent state on a channel with ordered false and maxRetransmits 0, and include recent previous inputs in each packet so a lost packet is covered by the next one. Keep hashes, full state sync and session control on a reliable ordered channel. Discard stale updates by sequence number or timestamp.
- **Signals:** packets blocked behind a lost packet; SyntaxError: both maxPacketLifeTime and maxRetransmits specified
  - Variant (webrtc): createDataChannel(label, { ordered: false, maxRetransmits: 0 }) for inputs; { ordered: true } for sync and control.
  - Variant (geckos.io, autoManageBuffering since geckos.io 1.5.0): Leave autoManageBuffering on so stale unreliable messages are dropped instead of queued, and use onDrop to lower send rate for clients with heavy drops.
- **Self-check (static):** Inspect every data channel creation. For channels carrying inputs or per-frame state, confirm ordered is false and maxRetransmits is 0 (or maxPacketLifeTime is set), and that input packets include previous inputs. Confirm reliable ordered channels are used only for hashes, sync and control. Run a two-peer test with simulated packet loss and measure input arrival delay. Pass when: Real-time channels are unordered with no retransmissions, inputs carry redundancy, and simulated loss does not stall newer inputs behind older ones.
- **Concrete settings & micro-insights:**
  - MDN createDataChannel: ordered defaults to true; maxRetransmits and maxPacketLifeTime default to null; setting both to non-null values throws SyntaxError.
  - web.dev: in reliable and ordered mode a lost packet causes other packets to be blocked behind it, and the lost packet might be stale by the time it is retransmitted. For UDP semantics set maxRetransmits to 0 and ordered to false.
  - Browser rollback library docs (MIT): inputs and input acks use the unreliable channel, while hash, state sync and session control use the reliable channel; the unreliable channel is created with ordered false and maxRetransmits 0, the reliable one with ordered true. Input messages carry a tick, a count and several inputs for redundancy.
  - Cloudflare Realtime SFU changelog: with ordered delivery a delayed message can block later messages; maxPacketLifeTime is not an end-to-end age deadline, so use timestamps or sequence numbers to discard stale updates.
  - Gaffer On Games lockstep: TCP waits for resends after loss, causing hitches; redundantly including un-acked inputs in each UDP packet avoids waiting for retransmission, and worked with 25% packet loss in the demonstration.
  - geckos.io README (BSD-3-Clause): RTCDataChannel queues data it cannot send directly, which is bad for games; autoManageBuffering, default true since 1.5.0, drops messages instead of queueing them, except reliable messages. onDrop can track drops; the docs suggest lowering send rate if about 20% of messages for a client are dropped.
- **Trade-off:** Unreliable unordered inputs can arrive out of order or be lost, so the game must handle ordering and redundancy itself.
- **Sources:** [1](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/createDataChannel) [2](https://web.dev/articles/webrtc-datachannels) [3](https://raw.githubusercontent.com/someusername6/rollback-netcode/main/docs/architecture.md) [4](https://developers.cloudflare.com/changelog/post/2026-08-13-datachannels-reliability-ordering/) [5](https://gafferongames.com/post/deterministic_lockstep/) [6](https://raw.githubusercontent.com/geckosio/geckos.io/master/README.md)
- **Linked challenges:** `pairs_with` `ch_rollback_input_delay_budget`: Rollback latency budget.; `same_root_cause` `fm_unreliable_message_dropped_without_handler_or_oversize`: Choosing delivery guarantees per message type.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.7.

### A player on a slower connection sees the game fall further and further behind (`fm_send_queue_delivers_stale_state`)
- **Symptom:** One player's view of others lags more and more as the match goes on.
- **Failure class:** replication_desync
- **Root cause:** When outgoing state is queued faster than the link drains it, each queued update is older by the time it is sent, so latency grows without bound instead of dropping stale data.
- **Fix:** Do not queue superseded state. Drop unsent outdated updates or skip sending when the channel buffer is above a threshold, and lower the send rate for clients that drop many messages.
- **Signals:** bufferedAmount keeps growing; client renders old state
- **Self-check (measure):** Throttle one client to a low bandwidth in an automated session and record the age of each received state update over time, plus channel bufferedAmount. Pass when: Update age stays bounded for the throttled client instead of growing over the session.
- **Concrete settings & micro-insights:**
  - geckos.io README: by default the RTCDataChannel queues data if it can't be sent directly, which is very bad for multiplayer games because old state should not be rendered.
  - autoManageBuffering was added in 1.5.0 and is true by default; it prefers to drop messages instead of adding them to the send queue, while messages marked reliable are still queued.
  - Example in the docs: sending 30 Kbytes at 60 fps to a client with a 10 Mbit connection cannot deliver everything, so some messages must be dropped.
  - channel.onDrop reports dropped messages; if about 20% of messages for a client are dropped, decrease the send rate for that client.
- **Trade-off:** Dropping updates makes motion less detailed for slow clients but keeps them current.
- **Sources:** [1](https://raw.githubusercontent.com/geckosio/geckos.io/master/README.md)
- **Linked challenges:** `same_root_cause` `fm_webrtc_reliable_ordered_channel_blocks_realtime_inputs`: Real-time data should not wait behind older data.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.66.

### Remote objects slide too far during packet loss and then jump back (`fm_extrapolation_overshoots_and_snaps_back`)
- **Symptom:** When the connection lags, other players or objects keep sliding and then suddenly jump back.
- **Failure class:** replication_desync
- **Root cause:** Extrapolation assumes motion continues unchanged. When data is missing for long enough, or the object collides or turns, the guessed position drifts away from the true one and the correction appears as a snap.
- **Fix:** Prefer interpolation with a buffer that survives expected loss. If extrapolation is used, cap how long it runs, use it mainly for mostly linear motion, and blend back to the corrected position instead of snapping. Use smoothing actions that clamp instead of extrapolating for objects that change direction often.
- **Signals:** remote object overshoots and snaps back; extrapolation through floor
  - Variant (unity_netcode_entities, Netcode for Entities 7.3 docs): Tune ClientTickRate.MaxExtrapolationTimeSimTicks (default 20 ticks) and choose Clamp or Interpolate SmoothingAction for fields that should not extrapolate.
- **Self-check (measure):** Run a client with simulated packet loss bursts. For each remote object, record the largest distance between its displayed position and the next authoritative position when data resumes, and how long extrapolation ran. Pass when: Extrapolation never runs beyond its configured limit, and corrections after loss stay below the visible snap threshold or are blended.
- **Concrete settings & micro-insights:**
  - Unity Netcode for Entities interpolation docs (7.3): extrapolation continues in the same direction at the same rate when the next snapshot is late; it is often wrong but can beat no estimation. By default extrapolation is limited to 20 ticks, roughly a third of a second at the default 60 Hz simulation rate, adjustable with ClientTickRate.MaxExtrapolationTimeSimTicks.
  - Same docs: ghosts using static optimization never extrapolate because the server sends them only when data changes. Per GhostField SmoothingAction when snapshots run out: Clamp keeps the last value, Interpolate stops at the last value, InterpolateAndExtrapolate continues up to the limit.
  - Gaffer On Games snapshot interpolation: extrapolation works poorly for rigid bodies because their motion is non-linear; in a 200 ms extrapolation example, cubes extrapolated through the floor and sprang back. Mostly linear motion such as planes, boats or spacecraft can extrapolate well for short periods of about 50-250 ms.
  - Existing interpolation nodes record Source extrapolating linearly for at most 0.25 s when more than one snapshot in a row is lost.
- **Trade-off:** Extrapolation lowers visible delay but adds misprediction and snap-back; interpolation adds delay but stays on known data.
- **Sources:** [1](https://docs.unity3d.com/Packages/com.unity.netcode@7.3/manual/interpolation.html) [2](https://gafferongames.com/post/snapshot_interpolation/)
- **Linked challenges:** `pairs_with` `ch_snapshot_interpolation_buffer`: Interpolation buffer sizing and extrapolation trade-offs.; `pairs_with` `ch_interp_ratio_packet_loss_margin`: Loss margin for interpolation.; `same_root_cause` `ch_snapshot_interpolation_buffer`: Extrapolation limits, including the Netcode for Entities default, trade off against the interpolation delay.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### A browser or cross-platform lockstep game desyncs between players on different browsers, engines or processors (`fm_cross_platform_replay_hash_mismatch`)
- **Symptom:** The match stays in sync for a while, then players on different devices see different things.
- **Failure class:** replication_desync
- **Root cause:** Deterministic lockstep assumes every peer computes identical state from identical inputs. Platform math libraries, object creation order, NaN representations and engine versions can change low bits that compound over ticks until peers diverge.
- **Fix:** Use deterministic math for any value that feeds the simulation, including initialization; avoid platform transcendentals or use a portable library. Create and remove simulation objects in the same order on every peer. Pin engine and library versions. Run the same recorded inputs on every target platform and compare per-tick state hashes.
- **Signals:** desync only in browser; state hash mismatch across platforms
  - Variant (rapier_js, Rapier JavaScript 0.21 docs): Keep the same Rapier version, initialize with deterministic values instead of Math.sin or Math.cos, add and remove bodies in the same order, and compare MD5 of world.takeSnapshot() across machines.
  - Variant (unity): Use fixed steps and enable physics components in the same order; do not rely on Box2D matching across machines.
  - Variant (web): Run simulation in WebAssembly with compiled-in transcendentals, and avoid logic that inspects NaN sign or payload bits across browser and native engines.
- **Self-check (build):** Record one input stream. Replay it on each target: native x86-64, native ARM64, and browser builds in at least two browser engines. Hash full simulation state every tick, including RNG state, and store per-subsystem hashes. Compare hashes across targets and report the first tick, subsystem and field that differ, using raw bit patterns for floats. Pass when: All targets produce identical per-tick hashes for the whole replay.
- **Concrete settings & micro-insights:**
  - Rapier JavaScript docs (0.21): the WASM version is fully cross-platform deterministic for the same initial conditions and Rapier version, across browsers, operating systems and processors; an MD5 hash of world.takeSnapshot() taken after the same number of timesteps matches on different machines.
  - Same docs: initial conditions match only if parameters are initialized with the same values and bodies, colliders and joints are added and removed in the exact same order; Math.sin and Math.cos are not cross-platform deterministic.
  - Verse determinism docs: WebAssembly fixes basic floating-point operations to the bit, but exp, sin, cos and pow come from platform math libraries natively; hardware disagrees about a NaN's sign and payload, and browsers do not canonicalize NaNs the way that engine does. Before canonicalizing NaNs, about a third of random test programs built to look at NaN bits gave another answer in a browser-style engine.
  - Unity support: 2D physics (Box2D) is generally deterministic only on the same machine with identical inputs, fixed-step timing and consistent initialization order; cross-machine determinism is unreliable due to compiler and processor floating-point differences.
  - A public WASM float test ran a 3000-tick, 60 Hz engine simulation and reported deterministic results on one machine in Chrome and Safari; treat cross-browser generality as a lead, not a guarantee.
- **Trade-off:** Portable math and strict ordering cost some performance and convenience but make replays comparable.
- **Sources:** [1](https://rapier.rs/docs/user_guides/javascript/determinism/) [2](https://www.versemesh.org/docs/determinism) [3](https://support.unity.com/hc/en-us/articles/360015178512-Determinism-with-2D-Physics) [4](https://wasm-float-determinism-test.pages.dev/)
- **Linked challenges:** `same_root_cause` `fm_fp_compiler_fma_transcendental_desync`: Platform math differences; this node adds browser and WASM cases and a shared replay check.; `pairs_with` `ch_desync_replay_divergence_tooling`: Replay divergence tooling.; `pairs_with` `fm_rapier_libm_fixed_timestep_determinism`: Rapier determinism settings.; `same_root_cause` `fm_simd_reduction_order_cross_arch_desync`: Determinism mechanisms that surface as cross-peer state divergence.; `same_root_cause` `fm_lockstep_iteration_order_and_input_desync`: Determinism mechanisms that surface as cross-peer state divergence.; `same_root_cause` `ch_cross_platform_determinism`: Determinism mechanisms that surface as cross-peer state divergence.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### In a listen-server game the host's own objects jump back to older values (`fm_listen_server_replication_applied_back_to_host`)
- **Symptom:** When I host the game, my own objects sometimes snap back to where they were a moment ago.
- **Failure class:** replication_desync
- **Root cause:** Replication echoes delayed copies of state. If the sender and receiver share one world, those delayed copies overwrite newer local state.
- **Fix:** Do not apply incoming replication to the host's own world. Run the listen server client and server as separate apps or processes, or use receive markers that discard replication on the listen server.
- **Signals:** host objects override latest values
- **Self-check (runtime):** Start a listen server with replication enabled, move host-owned entities continuously, and record their values each tick. Flag any value that reverts to an earlier tick's value. Pass when: Host entity state never reverts to delayed replicated values.
- **Concrete settings & micro-insights:**
  - Bevy replicon docs: client and server cannot simply run in a single app for a listen server; since they operate on the same world, changes trigger replication that is sent with a delay and applied to the same entities, overriding the latest values and triggering changes again.
  - Suggested setups: two apps in one process on separate threads, two executables, or receive markers to discard replication on the listen server.
- **Trade-off:** Separate worlds cost memory and synchronization, but keep host state authoritative.
- **Sources:** [1](https://docs.rs/bevy_replicon/latest/bevy_replicon/)
- **Linked challenges:** `pairs_with` `fm_client_authoritative_physics_trusted`: Listen server behaviour.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### Save file is empty {} or misses fields such as dictionaries, properties or nested lists, with no error (`fm_serializer_silently_drops_unsupported_members`)
- **Symptom:** I saved, but when I load, my items, inventory counts or stats are back to their starting values.
- **Failure class:** persistence_data_loss
- **Root cause:** A serializer that writes only members matching its rules skips everything else without raising an error, so unsupported shapes disappear between saving and loading.
- **Fix:** Keep save data in a plain data class marked serializable. Use public fields or explicitly serialized private fields, not properties. Wrap lists, arrays or primitives in a container object. Convert dictionaries to lists of key-value pairs unless the engine version documents dictionary support. Store dates as strings or numbers and scene objects by stable name or ID. Add a round-trip test that serializes, deserializes and compares every field.
- **Signals:** {}; UAC1015; Cannot deserialize JSON to new instances of type
- **Versions:** Dictionary serialization documented for Unity 7 (7000.0); JsonUtility dictionary support not documented.
  - Variant (unity): Use a [Serializable] container class with public or [SerializeField] fields; wrap top-level lists; convert Dictionary to List of key/value entries for JsonUtility; save DateTime as string or ticks; save scene objects by name or stable ID; use FromJsonOverwrite for MonoBehaviour or ScriptableObject targets.
- **Self-check (runtime):** Build a save object with every field set to a non-default value, including dictionaries, lists, nested objects and dates. Serialize it, check the output is not {} and contains every expected key, deserialize into a fresh object and compare field by field. Pass when: The serialized text contains every save field and the deserialized object equals the original.
- **Concrete settings & micro-insights:**
  - Unity JSON docs: the serializer serializes fields only, not properties; primitive types or arrays cannot be passed directly and must be wrapped in a class or struct.
  - Unity JSON docs: if JSON lacks a value for a field, the constructed value for that field is left as is; extra JSON values are ignored.
  - Unity serialization rules: a field must be public or marked SerializeField, not static, const or readonly; multidimensional arrays, jagged arrays and collections nested directly in another collection such as List<Dictionary<string,int>> are not supported and must be wrapped.
  - Unity serialization rules: the Serializable attribute is not inherited by subclasses, so each class in a hierarchy must be marked.
  - Practitioner guide: passing a List directly to JsonUtility.ToJson returns {} without error; nested List<List<int>> and DateTime are not saved; a scene object reference saves only an ID that no longer matches after restart.
  - Unity 7 dictionary serialization docs describe Inspector dictionary serialization as opt-in with SerializeField and warning UAC1015 when missing; a practitioner reports JsonUtility dictionary round trip only in a Unity 7 alpha and notes the Unity 6.3 manual says JsonUtility does not support Dictionary, so treat dictionary support in JSON as version-dependent.
- **Trade-off:** A stricter general-purpose JSON library supports more types but is slower and adds a dependency; converting to supported shapes keeps the built-in serializer.
- **Sources:** [1](https://docs.unity3d.com/Manual/JSONSerialization.html) [2](https://docs.unity3d.com/Manual/script-serialization-rules.html) [3](https://vervecode.dev/en/gamedev/unity-save-json/) [4](https://docs.unity3d.com/7000.0/Documentation/Manual/script-serialization-dictionaries.html)
- **Linked challenges:** `same_root_cause` `ch_godot_json_save_numeric_keys_lost`: Both lose saved values because the format cannot represent the original types.; `same_root_cause` `fm_roblox_datastore_unsavable_data_silent`: Unsupported values silently fail or become nil.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.55.

### Inventory or collection saved in a browser game loads empty, or special numbers come back as null (`fm_json_drops_maps_sets_and_nonfinite_numbers`)
- **Symptom:** My collected items or unlocked set is empty after reloading the page, even though saving said it worked.
- **Failure class:** persistence_data_loss
- **Root cause:** JSON represents only objects, arrays, strings, numbers, booleans and null, so richer runtime types are converted lossily or dropped, often without an error.
- **Fix:** Before saving, convert Map to an array of entries, Set to an array, and non-finite numbers to explicit markers or reject them. Give every saved field a defined value. On load, rebuild Maps and Sets and validate numbers. Round-trip test with a Map, a Set, a sparse array and NaN.
- **Signals:** {}; null; is not a function
  - Variant (web): Serialize Map as [...map.entries()] and Set as [...set]; revive them on load; replace NaN/Infinity before saving.
  - Variant (godot): Convert Vector2, Color and similar to dictionaries or arrays, or use ConfigFile or store_var, which keep Godot types.
  - Variant (roblox): Validate saved tables for NaN and infinities before writing; preview the stored form with JSONEncode.
- **Self-check (runtime):** Static scan: flag Map, Set, Date or engine vector types placed directly in saved state without conversion. Runtime: save state containing a Map, a Set, a sparse array and a NaN, reload, and compare. Pass when: Collections keep their entries, arrays keep their shape, and no saved number loads as null.
- **Concrete settings & micro-insights:**
  - MDN: only enumerable own properties are visited, so Map, Set and similar become {}; undefined, function and symbol values are omitted in objects or changed to null in arrays.
  - MDN: Infinity, NaN and null are serialized as null; only array indices from 0 to length - 1 are serialized and other properties are ignored.
  - MDN: Date objects serialize through toJSON as ISO strings and come back as strings.
  - Roblox docs: do not store inf, -inf or nan in data stores because they do not conform to JSON; numeric keys are translated into strings if the table length is 0.
  - Godot docs: JSON cannot represent Vector2, Vector3, Color, Rect2 and Quaternion, which must be translated to supported types.
- **Trade-off:** Tagged encodings preserve more types but make the save format custom and need matching decoders.
- **Sources:** [1](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/versioning-listing-and-caching.md) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/io/saving_games.rst)
- **Linked challenges:** `same_root_cause` `fm_serializer_silently_drops_unsupported_members`: Same lossy-format mechanism on other serializers.; `same_root_cause` `ch_godot_json_save_numeric_keys_lost`: JSON key type changes.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.5.

### Items with special abilities or subtypes load as plain base items after loading a save (`fm_polymorphic_save_field_loses_derived_type`)
- **Symptom:** My special items turned into ordinary items after I loaded my save.
- **Failure class:** persistence_data_loss
- **Root cause:** Serialization by declared field type discards the runtime subclass, so polymorphic data is flattened to the base type unless type information is stored explicitly.
- **Fix:** Avoid relying on inline serialization for fields declared as a base class. Use the engine's managed-reference serialization where available, or store a stable type identifier with each object's data and construct the matching subclass when loading. Round-trip test with at least one instance of every subclass.
- **Signals:** loaded object is base class; derived fields missing after load
  - Variant (unity): Mark polymorphic fields [SerializeReference], or store a type ID and payload and rebuild subclasses on load.
- **Self-check (runtime):** Enumerate save fields whose declared type has subclasses. For each subclass, save an instance, load it and assert the loaded object's runtime type and subclass fields match. Pass when: Every subclass instance loads as the same subclass with its own fields intact.
- **Concrete settings & micro-insights:**
  - Unity serialization rules: when a derived instance is assigned to a field typed as the parent class without SerializeReference, Unity serializes only the parent class fields and instantiates the parent class on deserialize.
  - Unity serialization rules: use SerializeReference for polymorphism, null references, shared references or cycles; direct self-reference cycles in inline serialization make Unity ignore the field, and indirect cycles are serialized with a 10-level recursion limit.
  - Unity serialization rules: inline serialization duplicates an object referenced from several fields into separate copies.
- **Trade-off:** Managed references preserve types and sharing but are slower and need stable type names across renames.
- **Sources:** [1](https://docs.unity3d.com/Manual/script-serialization-rules.html)
- **Linked challenges:** `same_root_cause` `fm_serializer_silently_drops_unsupported_members`: Both drop data silently under serializer rules.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Loaded game points at missing objects, or world objects lose their state because runtime IDs or node paths changed (`fm_saved_runtime_reference_breaks_on_load`)
- **Symptom:** After loading, some chests are reset or my character's equipment points at nothing.
- **Failure class:** persistence_data_loss
- **Root cause:** Runtime identifiers are only valid within one session or scene layout, so persisting them makes saved references dangle after reload.
- **Fix:** Give every persistent world object a stable authored ID. Save that ID instead of runtime instance IDs, pointers or paths that can change, and resolve IDs through a lookup on load. Treat unresolved IDs as a logged migration case, not a silent skip.
- **Signals:** missing reference after load; object ID no longer matches
  - Variant (unity): Do not store scene object references in save data; store a stable name or ID and resolve it after loading the scene.
- **Self-check (runtime):** Save a game with several stateful world objects, restart the process, load, and compare each object's state and references with the saved snapshot; also scan save code for instance IDs or direct object references. Pass when: Every saved world object resolves to the same object with the same state after a fresh process start.
- **Concrete settings & micro-insights:**
  - Practitioner checklist: loaded game references missing objects when runtime IDs or node paths were saved; save stable authored IDs for world objects.
  - Practitioner guide: a scene object such as a Transform stored by the Unity serializer saves only an object ID that no longer matches after restart; save the object's name or your own ID instead.
  - Practitioner checklist: saves should hold an explicit schema with no engine objects inside.
- **Trade-off:** Stable IDs need authoring discipline and uniqueness checks, but survive restarts and content reordering.
- **Sources:** [1](https://www.skillsdirectory.com/skills/aimwear23-save-systems) [2](https://vervecode.dev/en/gamedev/unity-save-json/)
- **Linked challenges:** `same_root_cause` `ch_save_schema_versioning`: Stable IDs are also required for safe migrations.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.5.

### After an update or a damaged file, the game starts a new game and the next save overwrites the old progress (`fm_load_error_replaced_by_fresh_save`)
- **Symptom:** The update came out and my old save turned into a brand new game.
- **Failure class:** persistence_data_loss
- **Root cause:** Treating a failed load as a new game discards the evidence and lets the next write replace recoverable data with defaults.
- **Fix:** Separate 'no save exists' from 'save exists but failed to load'. On load failure, copy the file aside, try the backup, and if migration is missing run it before giving up. Block autosave from overwriting a failed save, and tell the player a backup or recovery is available.
- **Signals:** JsonSerializationException; ArgumentException; save reset after update
  - Variant (unity): In the load catch, copy the file to a preserved name before returning defaults, and disable autosave until the player chooses recovery.
  - Variant (unreal): Branch on SaveVersion; for undefined versions show a message and do not apply or overwrite the slot.
- **Self-check (runtime):** Prepare saves that fail to load: truncated JSON, an old schema with a changed field type, and an empty file. Launch the game on each, trigger an autosave, then check that the original bytes still exist in the save or a preserved copy, and that a backup was tried. Pass when: No failing save is overwritten by defaults, the original is preserved, and the player is told recovery happened or failed.
- **Concrete settings & micro-insights:**
  - Practitioner migration article: a type change such as a flat currency number becoming a nested currencies object makes deserialization throw; broad try-catch blocks that fall back to a fresh save then erase the old progress.
  - Practitioner Unity guide: returning new default data when the file is corrupt means the next save overwrites the corrupt file; copying it to a .bak first keeps it, but an empty file does not throw and skips that catch.
  - Practitioner checklist: a corrupted main file should load from .bak with a message to the player.
  - Migration guide for another engine: for an unknown save format, show a message and do not apply or overwrite.
- **Trade-off:** Falling back to defaults keeps the game playable, but without preserving the original it turns a recoverable error into permanent loss.
- **Sources:** [1](https://toanlb.dev/en/posts/game-save-schema-migration-unity/) [2](https://vervecode.dev/en/gamedev/unity-save-json/) [3](https://www.skillsdirectory.com/skills/aimwear23-save-systems) [4](https://uhiyama-lab.com/en/notes/ue/save-data-versioning-migration/)
- **Linked challenges:** `same_root_cause` `fm_roblox_failed_load_default_overwrite`: Default data after a failed load later overwrites real progress.; `pairs_with` `ch_atomic_save_write_recovery`: Backups make recovery possible.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.55.

### After an engine upgrade, old saves can no longer be read because the old save format library was removed (`fm_removed_save_serializer_orphans_old_saves`)
- **Symptom:** After the big update the game says my save can't be loaded, or starts over.
- **Failure class:** persistence_data_loss
- **Root cause:** Saved data is only readable by the serializer that wrote it; removing that serializer without a conversion step makes existing saves unreadable.
- **Fix:** Before upgrading past a removed serializer, release a version that still reads the old format and converts each save to the new format on load. Give players time to launch once. Keep fixtures of old-format saves to test the conversion.
- **Signals:** SYSLIB0011; 'BinaryFormatter' is obsolete
- **Versions:** BinaryFormatter unsupported in Unity 7 per practitioner report.
  - Variant (unity, Unity 7): Ship a pre-upgrade release that converts BinaryFormatter saves to JSON, then upgrade.
- **Self-check (build):** Scan save code for serializers removed in the target engine version. Keep an old-format fixture and load it with the upgraded build. Pass when: No removed serializer remains, or the previous release converted old fixtures and the upgraded build loads the converted saves.
- **Concrete settings & micro-insights:**
  - Practitioner guide: games on older Unity versions often saved with BinaryFormatter; it has security problems and is no longer supported in Unity 7, failing to compile with SYSLIB0011, and suppressing the error still throws when saving.
  - Same guide: Unity 7 cannot read old BinaryFormatter saves, so add conversion code to the version before the upgrade that reads with BinaryFormatter and writes JSON, release that version first and give players time to open the game at least once.
  - Same guide: the author tested save and load in a Unity 7 alpha but did not separately test the conversion code.
- **Trade-off:** A transitional release delays the upgrade but prevents stranding saves of players who skip versions.
- **Sources:** [1](https://vervecode.dev/en/gamedev/unity-save-json/)
- **Linked challenges:** `same_root_cause` `ch_save_schema_versioning`: Format changes need explicit migration.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.65.

### Migrated progress reverts on the next launch, or a save from a newer build is loaded and mangled by an older build (`fm_migration_result_not_saved_or_future_version_applied`)
- **Symptom:** My progress was fixed once after the update but went back, or after trying an older version my save got weird.
- **Failure class:** persistence_data_loss
- **Root cause:** Migration is complete only when its result is durable, and a reader must reject formats newer than it understands instead of interpreting them.
- **Fix:** After migrating, write the migrated save and confirm the write succeeded before using it. Accept only known versions; if the save version is higher than the current one, do not apply or overwrite it and show a clear message.
- **Signals:** Unsupported save format; Could not save the migration result
  - Variant (unreal): After migration set SaveVersion, call Save Game to Slot, branch on its return value, and only then apply the loaded save; route unknown versions to an unsupported-format message.
- **Self-check (runtime):** Load an old fixture, let migration run, restart, and check the file version equals the current version. Then create a save with version current+1, load it in the current build, and check the file is unchanged. Pass when: The migrated file carries the current version after restart, and the future-version save is refused without modification.
- **Concrete settings & micro-insights:**
  - Unreal migration guide: changing the container's values and updating the file are separate; without saving, the next load still finds the old format. Save right after migrating and confirm the write succeeded.
  - Same guide: a newer-format save opened by a build that only knows older formats should hit the default branch, show unsupported save format and stop, rather than accepting everything not below the current version.
  - Same guide: keep a copy of the pre-migration save, because detecting a failed save does not guarantee the original file is intact.
  - Practitioner checklist: saves from a newer version are refused with a clear message; an older build loading a newer save silently loses data.
- **Trade-off:** Refusing newer saves blocks players who switch back from a beta, but protects their newer progress from being rewritten.
- **Sources:** [1](https://uhiyama-lab.com/en/notes/ue/save-data-versioning-migration/) [2](https://www.skillsdirectory.com/skills/aimwear23-save-systems)
- **Linked challenges:** `same_root_cause` `ch_save_schema_versioning`: Schema versioning basics.; `pairs_with` `ch_liveops_rollback_save_compat`: Rollback exposes newer saves to older builds.; `pairs_with` `ch_save_schema_versioning`: Apply versioned migrations, then persist the result and refuse newer saves.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.5.

### A quick tap shows the effect but the action itself does not happen (`fm_rate_limit_drops_paired_release_event`)
- **Symptom:** Tapping an ability button plays its trail or sound, but the character does not perform the action.
- **Failure class:** replication_desync
- **Root cause:** A quick tap sends press and release within the remote rate-limit window, so the release that drives the action is dropped while local effects still play.
- **Fix:** Do not rate-limit the release or stop event of a paired action, or coalesce press and release; enforce cooldowns on the action itself.
- **Self-check (runtime):** Simulate quick taps shorter than the rate-limit window and check the gameplay effect occurs; check local effects never play without the gameplay effect. Pass when: Every quick tap produces the gameplay effect, not only the visual.
- **Concrete settings & micro-insights:**
  - Visual effects playing without the gameplay change point to a dropped state change.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/events/remote.md)
- **Linked challenges:** `pairs_with` `ch_remote_token_bucket_rate_limit`: Remote rate limiting.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.64.

### Wave 7 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Replication scope: check scene conditions, visibility callbacks, per-client views and spawner visibility; Godot set_multiplayer_authority is recursive and can move a visibility synchronizer to a client.
- Readiness: spawners wait for confirmation before synchronizers talk; keep spawners in a scene present before connecting; add RPC nodes with force_readable_name.
- Roblox UnreliableRemoteEvent drops messages when no handler is connected, payload exceeds 1,000 bytes, or the client exceeds the throttle.
- WebRTC inputs: ordered false and maxRetransmits 0, with redundant previous inputs; keep sync and control reliable.
- Unity Netcode for Entities extrapolation default limit is 20 ticks, about a third of a second at 60 Hz.
- Unity JsonUtility writes {} for a bare list and skips properties, nested collections and unmarked fields without error.
- JSON.stringify turns Map and Set into {} and NaN or Infinity into null.

### Wave 8 challenge nodes (16)

Merged from the Wave 8 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### One kind of synced state stops updating because a newer update of a different kind on the same ordered channel made it look old (`fm_ordered_channel_drops_unrelated_stream_update`)
- **Symptom:** Some things in the match stop updating, like the enemies freezing while players keep moving, even though nothing crashed.
- **Failure class:** replication_desync
- **Root cause:** An ordered channel discards any message older than the newest one already received on that channel. If unrelated streams share the channel, a newer message from one stream makes a still-useful older message from another stream look stale.
- **Fix:** Give each independent ordered stream its own channel, so ordering is tracked separately per stream. Only share an ordered channel between messages that really belong to one ordered sequence.
- **Signals:** ordered transfer mode; unreliable_ordered; state update dropped because newer update on same channel
- **Versions:** Godot 4.0 and later (channels and ordered mode added in 4.0)
- **Self-check (static):** List every RPC or message declared ordered (unreliable_ordered or ordered). Group them by channel number and flag any channel that carries more than one independent state stream. Then run a two-peer test with simulated reordering and count applied updates per stream. Pass when: Each ordered channel carries one logical stream, and under reordering every stream keeps applying its newest updates.
- **Concrete settings & micro-insights:**
  - Godot 4.0 multiplayer progress report: with the ordered transfer mode, do not send heterogeneous messages over the same channel; a 'players' state update could be dropped because a newer 'enemies' state has already been received on that channel.
  - Same report: reliable messages on different channels can arrive in a different order, because each channel acts independently; use a separate channel for unrelated reliable traffic such as chat to reduce latency.
  - Godot forum (ENet): ordered packets carry more overhead than reliable packets that are not guaranteed in order, and reliable packets are resent like TCP over UDP.
- **Trade-off:** Separate channels avoid cross-stream drops but reliable messages on different channels can arrive in a different order relative to each other.
- **Sources:** [1](https://godotengine.org/article/multiplayer-changes-godot-4-0-report-2/) [2](https://forum.godotengine.org/t/enet-reliable-rpc-vs-tcp/46751)
- **Linked challenges:** `same_root_cause` `fm_webrtc_reliable_ordered_channel_blocks_realtime_inputs`: Both come from ordering guarantees applied to data that does not need them.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.75.

### A client reacts to an event before the matching state change arrives, or applies two kinds of messages in the wrong order (`fm_cross_channel_state_and_event_order_not_guaranteed`)
- **Symptom:** Sometimes the game reacts to a message before the thing it talks about has changed, so a door opens with the old state or a score shows late.
- **Failure class:** replication_desync
- **Root cause:** Delivery order is guaranteed only within one channel or message class. State replication and event messages travel on separate paths, so an event can be handled before the state change that was sent before it.
- **Fix:** Do not assume order between different replication paths. Make the receiver react to the state change itself, for example by listening for the property or attribute change, or send related messages through the same remote type, or add sequence numbers and apply changes only when their prerequisites are present.
- **Signals:** property change arrives after remote; RemoteFunction and RemoteEvent order; client sees stale value in remote handler
- **Self-check (static):** Find client handlers of server remotes that read a property or attribute the server sets just before firing, and RemoteFunction results used to order RemoteEvent effects. Flag each case that does not listen for the state change or carry a sequence number. Run a two-client test with latency and log the order in which the state change and the event are observed. Pass when: No handler depends on a state change arriving before an event from a different replication path, or the dependency is enforced by listening to the change or by sequence numbers.
- **Concrete settings & micro-insights:**
  - Roblox remote guide: property and attribute changes are not ordered against remotes; if the server changes a property and then fires a remote, the client may see either first. Listen for the change itself, for example with GetPropertyChangedSignal.
  - Same guide: RemoteFunctions and RemoteEvents are not ordered against each other; if code depends on strict order, send related messages through the same remote type or add a sequence number.
  - Same guide: RemoteEvents are reliable and ordered even across different RemoteEvent instances, and ordering applies per connection and direction.
  - UnreliableRemoteEvent messages have no ordering relationship with RemoteEvents or RemoteFunctions; if order matters, include a sequence number or timestamp and ignore older messages.
- **Trade-off:** Listening for the state change itself is more robust than ordering assumptions, but handlers must tolerate the change arriving before or after the event.
- **Sources:** [1](https://www.rocode.app/guides/roblox-remoteevents) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/events/remote.md)
- **Linked challenges:** `same_root_cause` `fm_update_arrives_before_target_exists_on_peer`: Both are ordering gaps between separate delivery paths.; `pairs_with` `ch_remote_handler_yield_double_submit`: Ordering within RemoteEvents applies to handler start only.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.7.

### A reply sent just before kicking or disconnecting a player never arrives (`fm_reliable_message_lost_when_sender_disconnects_peer`)
- **Symptom:** When the server rejects a login or kicks someone, the player never sees the reason; they just get disconnected.
- **Failure class:** replication_desync
- **Root cause:** Closing a connection discards whatever is still queued for that peer. A reliable message is only reliable while the connection stays open long enough to send and acknowledge it.
- **Fix:** Do not disconnect a peer in the same step as sending it a final message. Wait until the message is acknowledged or allow a short delay, or let the client disconnect itself after it handles the message, and always show a local fallback reason if the connection closes without one.
- **Signals:** rpc not received before disconnect; disconnect_peer before rpc; kicked without reason shown
- **Versions:** Reported on Godot 4.1 and 4.2 stable
- **Self-check (static):** Search for disconnect_peer, kick or close calls that follow an RPC or send to the same peer in the same function or frame. In a two-peer test, trigger each rejection or kick path and record whether the client received the final message. Pass when: Every final message sent before a disconnect is received by the peer, or the client shows a fallback reason when it is disconnected without one.
- **Concrete settings & micro-insights:**
  - Godot forum, solved (4.1 and 4.2): a server sent a login response RPC and then called disconnect_peer; the client never received the RPC. The reply identified the disconnect_peer call as the cause.
  - Linked Godot issue report: Network.disconnect_peer() terminates client connectivity before any rpc() calls can happen; reproducible in v4.2.stable with rpc_id followed immediately by network.disconnect_peer.
  - Godot forum: the RPC was declared reliable, so reliability alone did not protect it.
- **Trade-off:** Waiting for acknowledgement before disconnecting delays the kick slightly but ensures the reason reaches the player.
- **Sources:** [1](https://forum.godotengine.org/t/server-rpc-call-not-being-received-by-client/38421)
- **Linked challenges:** `same_root_cause` `ch_remote_undelivered_on_disconnect`: Undelivered messages are lost when a connection ends; here the sender ends it.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.75.

### A player is suddenly disconnected after sending a message the server does not recognize (`fm_unhandled_message_type_disconnects_sender`)
- **Symptom:** I get kicked out of the match for no reason, sometimes right after pressing a button.
- **Failure class:** replication_desync
- **Root cause:** Some servers treat an unknown message type as a protocol violation and close the connection. A mismatch between client and server message names then looks like random disconnects.
- **Fix:** Register every message type the clients send, keep client and server message names in one shared list, and add a wildcard handler or explicit handling for unknown types if unknown messages should be logged rather than disconnect the player. Log unhandled messages with the unhandled-message hook.
- **Signals:** 4002; CloseCode.WITH_ERROR; INVALID_PAYLOAD; 4217; no_handler; Unhandled message
- **Versions:** Colyseus 0.18 docs
- **Self-check (static):** Collect message type strings sent by clients and the types registered with onMessage on the server. Flag client types with no handler and no wildcard fallback. In a test room, send one unknown type and record whether the client is disconnected. Pass when: Every client message type has a server handler, or unknown types are handled without disconnecting the player.
- **Concrete settings & micro-insights:**
  - Colyseus room lifecycle docs (0.18): after onUnhandledMessage returns, the server disconnects the client with code 4002 (CloseCode.WITH_ERROR) for room.send() and room.sendBytes(); in devMode the client stays connected and room.onError receives INVALID_PAYLOAD (4217).
  - Same docs: room.request() with no handler is rejected with a no_handler error instead.
  - Same docs: a "*" fallback handler accepts every message type instead of disconnecting the client, but it does not answer room.request().
  - Colyseus reconnection docs: close code 4002 means closed due to an error.
- **Trade-off:** Disconnecting on unknown messages limits abuse, while a wildcard handler keeps players connected but must still validate payloads.
- **Sources:** [1](https://docs.colyseus.io/room/lifecycle) [2](https://docs.colyseus.io/room/reconnection)
- **Linked challenges:** `same_root_cause` `fm_unreliable_message_dropped_without_handler_or_oversize`: Missing handlers lose messages; here they also drop the connection.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### After reconnecting, players see doubled or leftover copies of objects (`fm_reconnect_duplicates_previously_replicated_entities`)
- **Symptom:** After my connection dropped and came back, I see two of some objects, or old objects that should be gone.
- **Failure class:** replication_desync
- **Root cause:** A reconnect starts a new replication session. Client-side copies from the old session are not matched to the new session's entities unless they are removed or explicitly repaired, so the new copies arrive alongside the old ones.
- **Fix:** On disconnect, clean up replicated entities on the client, or keep replication state across reconnects with reconnect repair that removes replicated components that did not come back. Hold the player on a loading screen until the first server replication message and any initialization messages have arrived.
- **Signals:** duplicated entities after reconnect; replicated as new entities on reconnect; ServerInitTick
- **Versions:** bevy_replicon 0.29 with bevy_replicon_repair 0.11
- **Self-check (runtime):** Connect a client, disconnect it, reconnect it, and count client entities carrying replicated components, grouped by the server entity they map to. Repeat with a reconnect during active gameplay. Pass when: After reconnect the client has exactly one copy of each replicated entity and no stale copies from the previous session.
- **Concrete settings & micro-insights:**
  - bevy_replicon_repair docs (0.11, for bevy_replicon 0.29): without the crate, all bevy_replicon replicated entities must be cleaned up manually on a client when it disconnects, since those entities will be replicated as new entities on reconnect.
  - Same docs: client and server events can fail if sent at or after a disconnect, so state tied to events may be stale; the server should send initialization messages to a newly connected client.
  - Same docs: keep the client in a loading screen until initialization arrives; change detection on ServerInitTick shows when the first server replication message arrives.
  - Same docs: renet does not support automatic reconnects; a reconnect needs a new connect token and recreated renet client and transport resources.
- **Trade-off:** Cleaning up on disconnect is simple; repair keeps client state across reconnects but still needs initialization messages for event-based state.
- **Sources:** [1](https://docs.rs/bevy_replicon_repair/latest/bevy_replicon_repair/)
- **Linked challenges:** `pairs_with` `fm_late_joiner_missing_current_state`: Reconnect behaves like a new join for state delivery.; `same_root_cause` `fm_load_without_clearing_current_state_duplicates_entities`: Rebuilding a world without clearing the previous session leaves duplicate entities.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.75.

### A player who briefly loses connection comes back as a new player or loses their place (`fm_reconnect_grace_state_removed_too_early`)
- **Symptom:** My internet hiccuped for a second and when I came back my character was gone or I was treated as a new player.
- **Failure class:** replication_desync
- **Root cause:** A dropped connection is not always a departure. Removing session state at the moment of the drop destroys the identity a reconnect needs, so the returning player cannot be matched to their earlier state.
- **Fix:** Hold the player's seat and state for a grace period when the disconnect was not consented. Mark the player disconnected instead of removing them, restore them on reconnect, and remove state only when the player leaves for good or the grace period expires. Store the reconnection token so a page reload can rejoin.
- **Signals:** onDrop; allowReconnection; 4003 FAILED_TO_RECONNECT; reconnectionToken
- **Versions:** Colyseus 0.18 docs
  - Variant (unity, Netcode for GameObjects 2.10 docs): Unity Netcode for GameObjects session management: a reconnecting player gets a new default Player Object; restore its state from session data saved on disconnect or periodically, keyed by a player identifier, in OnNetworkSpawn. For manually owned objects, keep them on disconnect and map the player identifier to their NetworkObjectIds, then reassign ownership in OnClientConnectedCallback.
- **Self-check (runtime):** Join a client, drop its connection without consent, reconnect within the grace period, then repeat with a reconnect after the grace period and with a consented leave. Compare the player's session identity and state after each case. Pass when: A reconnect within the grace period restores the same player and state, and state is removed only after a consented leave or an expired grace period.
- **Concrete settings & micro-insights:**
  - Colyseus reconnection docs (0.18): call allowReconnection(client, seconds) inside onDrop to hold the seat; the example uses 30 seconds, and "manual" holds it until the code rejects it.
  - Same docs: onDrop fires for non-consented disconnections such as abnormal closure 1006, tab closed 1001 and no status 1005; a consented leave (4000) goes directly to onLeave.
  - Same docs: do not remove player data in onDrop, wait for onLeave; mark players disconnected in state so others can show it.
  - Same docs: on automatic reconnection the server sends a full state snapshot reconciled into the existing tree, so callbacks stay valid; after a manual reconnect the new room receives the snapshot as initial state.
  - Same docs: persist room.reconnectionToken, for example in sessionStorage, after joining and after each reconnection; suggested windows are about 30 seconds for fast-paced games and 5 minutes for turn-based games.
- **Trade-off:** Longer grace periods help returning players but keep seats and state occupied for players who left.
- **Sources:** [1](https://docs.colyseus.io/room/reconnection)
- **Linked challenges:** `pairs_with` `fm_departed_peer_objects_not_cleaned_up`: Objects kept for reconnect must still be cleaned up when the grace period ends.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.65.

### When the host leaves and another player takes over, some objects, loot or progress disappear or roll back (`fm_host_migration_loses_state_successor_never_received`)
- **Symptom:** The host left, the game carried on with someone else hosting, but some enemies, items or progress vanished or went back to how they were earlier.
- **Failure class:** replication_desync
- **Root cause:** Host migration can only restore what surviving peers already hold. Any state that lived only on the old host, or that a successor was not receiving, is lost unless it was copied to potential successors ahead of time.
- **Fix:** Before migration is needed, deliver periodic full baselines of host state to every peer that could become host, including state they cannot currently see. On promotion, restore missing host-owned entities from the newest complete baseline before applying leave policies, keep network identities stable, and choose the baseline interval based on how much recent change the game can afford to lose.
- **Signals:** host migration in progress; lost loot after host migration; entities missing after new host
  - Variant (unity, Fusion 1 manual; Fusion 2 sample 2.1.2 uses NetworkTypeId instead of NetworkGuid): Photon Fusion: enable Host Migration in Network Project Config; in OnHostMigration shut down the runner with ShutdownReason.HostMigration, start a new runner with the HostMigrationToken, and in HostMigrationResume respawn each object from GetResumeSnapshotNetworkObjects and copy state with CopyStateFrom.
- **Self-check (runtime):** Run a host with three clients, hide some host-owned entities from one client through interest filtering, then kill the host while messages are in flight and promote that client. Compare the entity list and key state after migration with a snapshot taken just before the host died. Pass when: The new host holds every surviving entity with state no older than the configured baseline interval, and no entity is duplicated.
- **Concrete settings & micro-insights:**
  - Netick host migration docs (v3): the successor combines live proxies it already holds with a recent baseline keyframe from the old host, which recovers entities the successor could not see because of interest filtering or because they were created after its last live update.
  - Same docs: backfill must run before peer-leave handling; it adds old-host state the successor lacks but does not replace entities the successor kept receiving, whose state is newer.
  - Same docs: a two-second baseline cadence can restore cold entities up to roughly two seconds old; if no valid baseline exists, unseen host-owned entities cannot be recovered.
  - Same docs: a difference baseline is only usable against the exact baseline it was encoded from; send a keyframe to a peer that does not hold the previous baseline complete.
  - Photon Fusion host migration manual (Fusion 1): the snapshot interval defaults recommendation is 30 seconds for most games; only the latest snapshot is stored, so changes between the last snapshot and the migration are lost. The snapshot is sent only to the new host, and a new runner must be created.
  - Edgegap host migration glossary: rebuilding state that existed only on the old host is the step behind lost loot or progress; the Warframe wiki notes mission pickups can be lost on a failed host migration because rewards are determined client-side.
- **Trade-off:** More frequent baselines reduce lost state but cost bandwidth to every potential successor.
- **Sources:** [1](https://netick.net/docs/3/host-client/core/host-migration) [2](https://doc.photonengine.com/fusion/v1/manual/host-migration) [3](https://edgegap.com/glossary/host-migration)
- **Linked challenges:** `same_root_cause` `fm_late_joiner_missing_current_state`: Both need a full state baseline for a peer that missed earlier updates.; `pairs_with` `fm_replication_scope_hides_object_from_peer`: Interest filtering decides what a successor has seen.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.85.

### After the host drops, players end up split between two new hosts, or old messages corrupt the new session (`fm_host_migration_successor_conflict_or_stale_peer`)
- **Symptom:** After the host left, some players continued in one game and others in a different one, or strange old positions came back.
- **Failure class:** replication_desync
- **Root cause:** State transfer does not settle who is in charge or which session a packet belongs to. Without one agreed successor and a way to tell old occupants from new ones, migration can split the match or apply stale data.
- **Fix:** Use one authority, such as a backend, lobby owner or explicit election, to declare the host gone and name exactly one successor. Treat a short route interruption as not departed. When a peer slot is reused by a new session, give it a higher epoch and reject packets from older epochs. Reapply per-connection settings such as interest groups after peers reconnect to the successor.
- **Signals:** split brain; two hosts after migration; LocalEpoch; delayed packets from previous occupant
- **Self-check (runtime):** Simulate host loss with a network partition between clients, and check that exactly one successor is chosen. Reuse a departed peer number with delayed packets from the old occupant and check they are rejected. After migration, compare interest groups on the new host with those before. Pass when: All surviving peers follow one successor, packets from a previous occupant of a reused peer slot are rejected, and connection settings are restored on the new host.
- **Concrete settings & micro-insights:**
  - Netick host migration docs: Netick does not elect a new host or detect that the old host failed; if two partitions independently promote different peers, ownership convergence cannot prevent the product-level split brain.
  - Same docs: call the peer-leave handling only after the application has declared a peer departed; a temporary route interruption is not sufficient, because the call may destroy entities.
  - Same docs: when a new process reuses an old numeric peer slot, create it with a higher LocalEpoch; preserve the epoch across reconnects of the same occupancy, so delayed packets from a previous occupant are not accepted.
  - Same docs: connection state is not migrated; reapply group interest, endpoint-to-peer mapping and per-peer sync settings on the new connections.
  - Mirror FAQ: host migration is not built into Mirror; the suggested workaround stores a backup host on each client, reconnects everyone to it on disconnect and restores saved positions and variables.
- **Trade-off:** A backend or lobby authority avoids split brain but adds a dependency outside the match.
- **Sources:** [1](https://netick.net/docs/3/host-client/core/host-migration) [2](https://mirror-networking.gitbook.io/docs/manual/faq)
- **Linked challenges:** `same_root_cause` `fm_host_migration_loses_state_successor_never_received`: Other half of host migration: choosing and reconnecting to the successor.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.85.

### When the host quits, other players are left frozen in the world instead of returning to the menu (`fm_host_departure_leaves_clients_stranded`)
- **Symptom:** The host left and now I'm stuck looking at the corner of the map and can't move.
- **Failure class:** replication_desync
- **Root cause:** In a host-client session the host is the authority. When it disappears, clients keep their last scene unless they react to the server-disconnect event.
- **Fix:** On every client, connect the server-disconnected signal at startup and return to the menu or start host migration. Also handle connection failure separately from a later disconnect.
- **Signals:** server_disconnected; clients stuck after host left; cannot move after host quit
- **Self-check (static):** Check that client code connects multiplayer.server_disconnected (or the engine's equivalent host-lost callback) and that the handler leaves the match scene or starts migration. In a test, close the host and observe each client. Pass when: Every client leaves the match or migrates within a short time after the host disconnects.
- **Concrete settings & micro-insights:**
  - Godot forum (4.6): when the host left, the host returned to the menu, but the other players saw the corner of the map and could not move; the answer was to connect to the multiplayer.server_disconnected signal on clients.
  - Earlier solved Godot thread recorded in the departed-peer node: clients should connect to multiplayer.server_disconnected to return to the menu when the host closes.
- **Trade-off:** Returning to the menu is simple; host migration keeps the match but needs state transfer.
- **Sources:** [1](https://forum.godotengine.org/t/how-to-check-if-the-host-left-the-game-multiplayer/133115) [2](https://forum.godotengine.org/t/godot-4-disconnect-player/58503)
- **Linked challenges:** `pairs_with` `fm_departed_peer_objects_not_cleaned_up`: Disconnect signals on both sides.; `pairs_with` `fm_host_migration_loses_state_successor_never_received`: Migration is the alternative to returning to the menu.; `pairs_with` `ch_roblox_session_lock_shutdown`: Server shutdown must save and release session state before players move on.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.55.

### Players get disconnected when one side pauses, loads a level or stops processing for a while (`fm_peer_timeout_when_network_not_polled`)
- **Symptom:** Sometimes everyone gets disconnected for no reason, like when the game pauses or loads.
- **Failure class:** replication_desync
- **Root cause:** Liveness detection is based on receiving traffic within a timeout. A peer that is alive but not servicing its network connection looks dead to the other side.
- **Fix:** Keep polling the multiplayer connection during pauses and loads, spread heavy loading so the process keeps servicing the network, or raise the peer timeout for sessions where long stalls are expected. Do not treat a timeout during a known stall as a real disconnect without checking.
- **Signals:** peer timeout; disconnect at breakpoint; ENET_PEER_TIMEOUT_MINIMUM
- **Self-check (runtime):** Run a host and client, block the main thread of one side for longer than the minimum peer timeout (5 seconds by default in ENet), and record whether the other side reports a disconnect. Pass when: A temporary stall shorter than the configured timeout does not disconnect peers, and long loads keep the connection serviced.
- **Concrete settings & micro-insights:**
  - Godot forum (4.4.1): debugging a client or server in Visual Studio disconnects the other side at a breakpoint, because the multiplayer API is not being polled; setting timeouts high on both sides, for example 10 minutes, avoided it.
  - Same thread: the default ENet timeout values are listed as 32, 5000 and 30000, matching ENET_PEER_TIMEOUT_LIMIT, ENET_PEER_TIMEOUT_MINIMUM and ENET_PEER_TIMEOUT_MAXIMUM in enet.h; SetTimeout takes the limit, minimum and maximum.
  - Same thread: running both peers in one scene tree makes both pause together at a breakpoint.
- **Trade-off:** Longer timeouts tolerate stalls but delay detecting peers that really disconnected.
- **Sources:** [1](https://forum.godotengine.org/t/peer-timeout-disconnect-when-debugging-c-visual-studio/107358)
- **Linked challenges:** `pairs_with` `fm_host_departure_leaves_clients_stranded`: Unexpected disconnects on clients.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.7.

### Other players move smoothly on a local network but look choppy online (`fm_remote_state_lerped_once_per_update`)
- **Symptom:** Other players move in a jerky way, especially when the internet is uneven.
- **Failure class:** replication_desync
- **Root cause:** Smoothing must advance with time, not with packet arrival. A correction applied only when a packet arrives moves in steps set by network timing, so jitter in arrival becomes visible jitter.
- **Fix:** Store the received target and move toward it continuously every frame, over the expected time between updates. Better, buffer snapshots and interpolate along a timeline slightly in the past.
- **Signals:** lerp on receive; choppy remote players online but smooth on LAN
- **Self-check (static):** Find remote-entity smoothing that applies a lerp only inside a receive handler or RPC and not per frame. Then run a client with simulated jitter and measure frame-to-frame speed changes of remote entities. Pass when: Remote entities are advanced every frame toward buffered or timed targets, and speed stays steady under jitter.
- **Concrete settings & micro-insights:**
  - Godot forum (4.2.1): a custom synchronizer lerped 0.85 toward each received position and 0.9 toward rotation only when the RPC arrived; the reply said that when updates arrive at random intervals this starts feeling choppy, and suggested storing the received position and lerping toward it continuously in _process.
  - Godot forum interpolation thread: a fixed smooth_speed lerp not based on network timing was replaced by lerping over the average time between synchronizations, measured from the synchronized signal; the author reported smooth movement even at 300 ms latency.
- **Trade-off:** Continuous or buffered interpolation is smoother under jitter but adds a small display delay.
- **Sources:** [1](https://forum.godotengine.org/t/custom-multiplayersynchronizer/50233) [2](https://forum.godotengine.org/t/is-it-possible-to-achieve-network-interpolation-with-multiplayer-synchronizer/48514)
- **Linked challenges:** `same_root_cause` `fm_network_transform_interpolation_off_or_reset`: Remote motion needs time-based interpolation.; `pairs_with` `ch_snapshot_interpolation_buffer`: Buffered interpolation is the robust form.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.65.

### Other players look choppy even though the frame rate is fine (`fm_render_settings_stall_network_updates`)
- **Symptom:** Other players stutter or jump even though my game says it runs smoothly.
- **Failure class:** replication_desync
- **Root cause:** Network updates are applied by the game loop. Frame-time spikes from rendering delay when updates are applied, so remote motion hitches even when the average frame rate is high.
- **Fix:** When remote players are choppy but the frame rate looks fine, test with expensive rendering features turned off, and compare network update timing rather than average FPS. Keep frame hitches low enough that received updates are applied on time, and interpolate remote entities.
- **Signals:** SDFGI; multiplayer choppy while fps fine
- **Self-check (measure):** With two peers and simulated latency, record frame times and the time between applied remote updates. Repeat with heavy rendering features such as SDFGI toggled. Pass when: Remote update application intervals stay close to the send interval and no rendering setting introduces recurring frame spikes.
- **Concrete settings & micro-insights:**
  - Godot forum: remote players looked very choppy with replication interval 0.0 while _process and _physics_process ran fast; the author later found that enabling SDFGI really messed up network smoothness, and disabling it fixed the choppiness. The underlying mechanism was not explained.
  - Same thread: setting the synchronizer process priority to -1 reduced jitter for another user but did not remove it.
- **Trade-off:** Disabling heavy rendering features can restore smooth remote motion at a visual quality cost.
- **Sources:** [1](https://forum.godotengine.org/t/multiplayer-is-visually-very-choppy-even-with-process-and-physics-process-running-fine/143149)
- **Linked challenges:** `pairs_with` `fm_network_transform_interpolation_off_or_reset`: Interpolation hides small timing variation but not long stalls.
- **Evidence prior:** single practitioner report, validity 0.6, novelty 0.7.

### Shots that looked on target miss because the server rewound to a different moment than the one the shooter saw (`fm_lagcomp_rewind_timeline_differs_from_client_view`)
- **Symptom:** I shot right at someone and it didn't count, or a hit counted on someone who had just teleported.
- **Failure class:** replication_desync
- **Root cause:** A hit test is fair only if the server reconstructs the target exactly as the shooter rendered it. Any difference between the client's display timeline or interpolation method and the server's rewind timeline moves the target away from where the shooter aimed.
- **Fix:** Record which display mode each target uses on clients and rewind on the matching timeline: snapshot render time for interpolated targets, reckoned time for forward-extrapolated targets. Use step interpolation for discrete motion such as teleports, keep the rewind stamp tied to the client's actual interpolation delay, and make sure the maximum rewind covers the interpolation delay plus round-trip time plus one tick.
- **Signals:** hit but no damage; double-compensate; rewind clamp truncates; SubtickAccuracy
- **Versions:** Colyseus 0.18 and later; Photon Fusion 2 docs
  - Variant (unity): Photon Fusion: enable SubtickAccuracy for queries against the exact interpolated pose; remember regular PhysX colliders included with IncludePhysX are tested at their current state; split hitboxes across several roots above 31 Hitbox nodes per HitboxRoot.
- **Self-check (runtime):** For each lag-compensated target type, record the client display mode (interpolated, extrapolated, step). In a test with a moving target, a forward-extrapolated target and a teleporting target, fire at the rendered position from a client with 150 ms latency and compare the server's rewound position with the position the client rendered. Pass when: The rewound position matches the rendered position for every target type, including extrapolated and teleporting targets, and legitimate rewinds are not truncated by the maximum rewind.
- **Concrete settings & micro-insights:**
  - Colyseus lag compensation docs (0.18): mode "snapshot" rewinds to the client's renderTime for interpolated targets; mode "reckon" rewinds to the client's reckonTime for forward-extrapolated targets, because rewinding a forward-reckoned target to the raw snapshot stamp would double-compensate.
  - Same docs: interpolate "step" holds the last sample for discrete motion like teleports, where a lerp would smear across the jump.
  - Same docs: the real rewind distance is roughly renderDelay + RTT + one tick; if maxRewindMs (default 500) is smaller, the clamp truncates legitimate rewinds and hits land slightly ahead of the crosshair.
  - Same docs: a per-attach delay that differs from the Predict default delay breaks the pairing between render delay and rewind stamp; reverting remotes to damped smoothing silently degrades the rewind to an approximation.
  - Photon Fusion lag compensation docs: by default queries resolve against the From or To state used for view interpolation; the SubtickAccuracy hit option queries the interpolated state at the exact interpolation factor seen when the input was polled.
  - Same Fusion docs: a lag-compensated raycast can include regular PhysX colliders with IncludePhysX, but those are seen in their current state, not rewound; limit of 31 Hitbox nodes per HitboxRoot.
- **Trade-off:** Matching each target's display timeline improves fairness but requires the server and clients to agree on display modes.
- **Sources:** [1](https://docs.colyseus.io/netcode/lag-compensation) [2](https://doc.photonengine.com/fusion/v2/manual/advanced/lag-compensation)
- **Linked challenges:** `same_root_cause` `ch_roblox_lagcomp_render_time_rewind`: Rewind must use the time the shooter rendered.; `pairs_with` `ch_dual_time_streams_interaction`: Interpolated and predicted objects live on different timelines.; `same_root_cause` `fm_roblox_hitreg_shot_time_ignores_render_time`: Roblox case of rewinding to a different moment than the shooter saw; this node adds display-mode mismatch and teleport smear.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.75.

### A browser match freezes because the fast connection stopped delivering without reporting an error (`fm_stale_datagram_transport_falls_back_silently`)
- **Symptom:** The match suddenly froze and other players stopped moving, even though I was still connected.
- **Failure class:** replication_desync
- **Root cause:** Unreliable transports can stop delivering without closing. Liveness must be judged by arriving game state, and queued stale state should be replaced by the newest state.
- **Fix:** Watch the time since the last state arrived; if none arrives for a short window, close the fast session and continue over the reliable fallback, retrying the fast path later with backoff. When the network is busy, replace a waiting state with the newest one instead of queueing old states, keep critical events on the reliable channel, and repeat recent inputs so a lost release is not lost.
- **Signals:** session looks open and no states come; WebTransport fallback; requireUnreliable
- **Self-check (runtime):** In a browser multiplayer test, block UDP traffic mid-match without closing the session and measure how long until the client detects missing states and switches to the fallback transport. Also check that a key release is delivered when input datagrams are dropped. Pass when: The client switches to the fallback within about half a second of states stopping, the match continues, and releases are not lost.
- **Concrete settings & micro-insights:**
  - BrowserBall write-up: a broken UDP path often says nothing; after 300 to 500 milliseconds without a state in a live match, depending on jitter, the browser closes the session and the match carries on over WebSocket.
  - Same write-up: it tries the fast lane again 5 seconds later, then waits twice as long after each failure, up to a minute.
  - Same write-up: if the network is busy when a new state is ready, it replaces the one still waiting to be sent.
  - Same write-up: each input datagram repeats the last two inputs, and a copy goes by WebSocket so letting go of a key is never lost; goals and tackles go by WebSocket.
  - Same write-up: snapshots are about 400 bytes for a three-against-three match at 60 states a second and must fit in 1,150 bytes; larger snapshots go by WebSocket. The one-use ticket is good for 15 seconds.
- **Trade-off:** A second transport and fallback add complexity, a native dependency and a UDP port, in exchange for fewer freezes on lossy connections.
- **Sources:** [1](https://browserball.io/webtransport)
- **Linked challenges:** `pairs_with` `fm_send_queue_delivers_stale_state`: Replace queued stale states with the newest.; `pairs_with` `fm_rate_limit_drops_paired_release_event`: A lost release leaves an action held; redundancy protects it.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.75.

### Bevy save loads without global progress or some entity data because it was never written (`fm_bevy_world_snapshot_misses_resources_or_unsaved_components`)
- **Symptom:** After loading, my character is back but world progress like unlocked doors or boss flags is reset, or some objects lost their data.
- **Failure class:** persistence_data_loss
- **Root cause:** A snapshot that only walks entities and components, or only registered serializable types, silently omits state kept elsewhere, such as resources or components without serialization support.
- **Fix:** Decide explicitly what is saved: mark saveable entities, make every saved component serializable (Reflect for reflection-based savers), and save resource state either in a custom save struct or with a snapshot system that captures resources. Round-trip test with every saved field non-default.
- **Signals:** resources not saved; component not saved after load; world flags reset after loading
  - Variant (bevy, Bevy 0.18 guide; bevy_save 2.x): Use a custom serde save struct that includes resources, or bevy_save snapshots, which capture saveable resources, entities and components; with reflection savers, derive Reflect on every saved component and mark saved entities.
- **Self-check (runtime):** Set world flags stored in resources and every saved component to non-default values, save, restart the app, load, and compare. Scan saved component types for missing Reflect derives. Pass when: Loaded resources and components equal the saved values.
- **Concrete settings & micro-insights:**
  - Bevy save/load guide (Bevy 0.18): DynamicScene serializes entities and components only, not Resource types by default, and has no built-in versioning or migration support.
  - Same guide: rendering components, re-derivable physics state, UI and transient gameplay state should be skipped; tag saveable entities with a marker component.
  - bevy_atomic_save README: any component which does not derive Reflect is not saved; entities are marked with a Save component.
  - moonshine_save README: saved components must derive Reflect and entities are marked with Save; the crate separates saved model state from view entities.
- **Trade-off:** Saving the whole world is simpler but stores view and asset data that breaks across versions; selective saving needs a maintained list of saved types.
- **Sources:** [1](https://unpkg.com/gamecodex@2.0.1/docs/bevy-arch/guides/G8_save_load_persistence.md) [2](https://lib.rs/crates/bevy_atomic_save) [3](https://raw.githubusercontent.com/Zeenobit/moonshine_save/main/README.md)
- **Linked challenges:** `same_root_cause` `fm_serializer_silently_drops_unsupported_members`: Saved data silently omitted by serializer rules.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.75, novelty 0.8.

### Loading a save while playing duplicates the player or objects, or leaves old objects behind (`fm_load_without_clearing_current_state_duplicates_entities`)
- **Symptom:** After I load my save in the middle of playing, there are two players or old enemies and items are still there.
- **Failure class:** persistence_data_loss
- **Root cause:** A load is a spawn of saved entities into a live world, so any current-session entity that is not removed first remains alongside the loaded copy.
- **Fix:** Before applying a loaded save, despawn the entities that belong to the current session's saved state and their view entities, then spawn the saved entities and rebuild views. Make loading idempotent: loading twice gives the same world as loading once.
- **Signals:** duplicated entities after load; old entities remain after loading
  - Variant (bevy): Mark saved entities with Save and view entities with Unload (moonshine_save or bevy_atomic_save), so the load step despawns them before spawning loaded entities.
- **Self-check (runtime):** Start a game, play, load a save without restarting, and count entities per saved type and view type; repeat the load twice. Pass when: Entity counts after loading match the saved state, and loading again does not change them.
- **Concrete settings & micro-insights:**
  - bevy_atomic_save README: loading starts by deserializing the file and then despawning (recursively) all entities marked with Save or Unload components, then spawns new entities and begins the post-load stage.
  - moonshine_save README: before loading, mark visual and aesthetic entities (view entities) with Unload; the default load observer unloads all entities marked with Unload and loads the saved data.
  - Bevy discussion on reloading a scene asset without duplicating entities exists on a blocked host; not read.
- **Trade-off:** Despawning on load must not remove persistent managers or UI that should survive; mark exactly the session entities.
- **Sources:** [1](https://lib.rs/crates/bevy_atomic_save) [2](https://raw.githubusercontent.com/Zeenobit/moonshine_save/main/README.md)
- **Linked challenges:** `pairs_with` `fm_bevy_world_snapshot_misses_resources_or_unsaved_components`: Other Bevy save/load completeness problem.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.75, novelty 0.75.

### Wave 8 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Godot ordered mode tracks one sequence per channel; unrelated ordered streams need separate channels.
- Roblox property and attribute changes are not ordered against remotes, and RemoteFunctions are not ordered against RemoteEvents.
- Godot disconnect_peer right after an RPC can drop that RPC, even if reliable.
- Host migration restores only what successors hold; send periodic baselines and pick one successor through a single authority.
- Colyseus lag compensation rewinds interpolated targets to render time and extrapolated targets to reckon time; step interpolation suits teleports.
- Bevy DynamicScene does not save resources by default; mark saved entities and unload current saved and view entities before loading.
- Browser storage holds strings only; stringify objects, and guard against two tabs writing the same key.

### Wave 10 challenge nodes (2)

Merged from the Wave 10 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Changes and effects made just before an actor stops replicating never reach other players (`fm_replication_disabled_before_pending_updates_sent`)
- **Symptom:** When a pooled object is put away, other players never see its last state change or its final effect, even though the reliable event arrives.
- **Failure class:** replication_desync
- **Root cause:** Turning replication off removes the actor from the next network update, so any change or unreliable message that had not been sent yet is discarded. Reliable messages survive only because they are sent immediately.
- **Fix:** Do not turn replication off in the same frame as the last state changes. Wait until clients have received them, for example by having clients confirm receipt with a server RPC, use TearOff when the actor will not replicate again, or use dormancy, which waits for clients to acknowledge all changes before the actor becomes fully dormant.
- **Signals:** SetReplicates(false); ROLE_None; ServerReplicateActors_BuildConsiderList
- **Versions:** reported on UE 5.4
  - Variant (unreal, reported on UE 5.4): Confirm receipt from clients before SetReplicates(false), call TearOff when the actor will not replicate again, or switch to dormancy and call FlushNetDormancy after changing a dormant actor.
- **Self-check (runtime):** Find every SetReplicates(false) call on pooled or retired actors. In a listen-server or dedicated-server test with a client, change a replicated property and send an unreliable multicast just before each call, then compare the client's property value and received effects with the server's. Pass when: Every property change and multicast issued before replication is disabled is observed on each relevant client.
- **Concrete settings & micro-insights:**
  - Unreal forum thread (UE 5.4, actor pooling, marked solution): SetReplicates(false) sets the remote role to ROLE_None, and ServerReplicateActors_BuildConsiderList drops the actor on the next net update.
  - Same thread: reliable multicasts are sent immediately, while unreliable multicasts wait for the next property update and are dropped when replication is turned off first.
  - Same thread: alternatives are client confirmation through a server RPC, AActor::TearOff if the actor will not replicate again, or dormancy, which waits for clients to acknowledge all changes before going fully dormant.
  - Same thread: an RPC on a dormant actor opens a channel and forces an initial replication, and a client entering relevancy gets an initial replication even while the actor is dormant.
  - Same thread, later reply: a level-placed actor using Dormancy_All runs only its initial OnRep when it enters relevancy; later changes need FlushNetDormancy, and out-of-range actors deliver no RPCs or OnReps except to their owner.
- **Trade-off:** Waiting for client confirmation adds a round trip before the actor can be pooled, and TearOff ends replication for that actor permanently.
- **Sources:** [1](https://forums.unrealengine.com/t/setreplicates-does-not-send-prior-rpcs-or-that-frames-property-changes/2531151)
- **Linked challenges:** `same_root_cause` `fm_unreliable_message_dropped_without_handler_or_oversize`: Both lose unreliable messages silently; here the loss comes from ending replication before the pending send.; `same_root_cause` `ch_remote_undelivered_on_disconnect`: Both lose messages that were queued but not yet delivered when the channel closes.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.72.

### A character turns on its own screen but other players and the server never see it turn (`fm_owning_client_rotation_change_stays_local`)
- **Symptom:** My character faces the cursor on my screen, but other players see it facing the wrong way, and the server acts as if it never turned.
- **Failure class:** replication_desync
- **Root cause:** A replicated character's facing is derived from state the owning client sends to the server, such as control rotation. A direct local transform change bypasses that path, so it exists only on the machine that made it.
- **Fix:** On the owning client, do not rotate a replicated character directly. Turn off Orient Rotation to Movement and, only when the pawn is locally controlled, set the control rotation toward the target. With Use Controller Rotation Yaw on, the control rotation reaches the server and the movement component replicates the yaw. If the camera must stay fixed, rotate only the mesh locally and send the yaw to the server with an unreliable Server RPC.
- **Signals:** Set Actor Rotation; server never sees the client characters rotate
  - Variant (unreal): Disable Orient Rotation to Movement, set control rotation on the locally controlled pawn, enable Use Controller Rotation Yaw; or rotate the mesh locally and send yaw with an unreliable Server RPC.
- **Self-check (runtime):** Scan owning-client code for Set Actor Rotation or direct rotation writes on replicated characters. In a two-player test, rotate the client character and compare its yaw on the server and on the other client with the owning client's yaw. Pass when: The server and other clients show the same facing as the owning client within a short settling time.
- **Concrete settings & micro-insights:**
  - Unreal forum thread (marked solution): Set Actor Rotation on the owning client stays local; the server never sees the client characters rotate.
  - Same thread: turn off Orient Rotation to Movement and call Set Control Rotation toward the cursor only when Is Locally Controlled; with Use Controller Rotation Yaw on, the control rotation reaches the server automatically and the movement component replicates the yaw.
  - Same thread: if the camera must stay fixed, rotate the mesh locally and send the yaw by an unreliable Server RPC; a Blueprint Interface between pawn and controller avoids casting.
  - Same thread, later reply: player-index nodes break in multiplayer because index 0 is the host on a listen server; use Get Controller, and do not cache it in BeginPlay because the controller may not exist yet.
- **Trade-off:** Driving rotation through the control rotation couples facing to the camera; keeping the camera fixed needs a separate yaw RPC.
- **Sources:** [1](https://forums.unrealengine.com/t/struggling-with-rotation-in-multiplayer/2839891)
- **Linked challenges:** `same_root_cause` `fm_local_only_change_lost_on_stream_out`: Both are changes made only on one client that the server never learns about.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.66.

### Wave 10 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Before disabling replication on a pooled Unreal actor, make sure its last property changes and unreliable multicasts have been sent.
- Rotate a replicated Unreal character through control rotation on the owning client, not with a direct actor rotation.

### Wave 11 challenge nodes (1)

Merged from the Wave 11 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Saved state is not restored after a scene change because the same object has a different save identifier in each scene (`fm_unity_saveable_entity_id_differs_between_scenes`)
- **Symptom:** Saving, quitting and loading works, but when I walk into the next area my progress there is back to the start.
- **Failure class:** persistence_data_loss
- **Root cause:** Per-object save data is keyed by an identifier stored on the object. If the same logical object carries different identifiers in different scenes, loading after a scene change looks up a key that was never saved.
- **Fix:** Give each persistent object the same save identifier in every scene where it appears, for example the player. When a save loads correctly after quit and reload but not after a scene change, compare the identifier of the object in each scene before debugging the save code. Keep the editor check that regenerates duplicate or empty identifiers from silently giving a copied object a new id.
- **Signals:** not retained between scenes; uniqueIdentifier; JsonSaveableEntity
- **Versions:** Reported November 2026 with a course JSON saving system.
  - Variant (unity): Make the persistent object's unique identifier identical in every scene, and check copied objects whose identifier was regenerated by the editor uniqueness check.
- **Self-check (static):** For every object that should persist across scenes, collect its save identifier in each scene that contains it, and flag identifiers that differ for the same logical object or that are shared by different objects. Then load a save, change scenes, and compare the restored state. Pass when: Each persistent object has one identifier across all scenes, identifiers are unique within a scene, and state saved before a scene change is restored after it.
- **Concrete settings & micro-insights:**
  - GameDev.tv community thread (November 2026, Unity JSON saving system, solved by the poster): saving, quitting and loading again worked, but information was not retained between scenes.
  - Poster's solution: the player object in the village scene did not have the same unique identifier as the player object in the swamp scene; making them match fixed the restore.
  - The saveable entity component in that thread generates a GUID in the editor when the identifier is empty or not unique, so duplicating an object into another scene can leave the copy with a different identifier without any error.
  - Restore looks up saved state by identifier, so a mismatched identifier simply finds nothing to restore and the object keeps its scene defaults.
- **Trade-off:** Sharing one identifier across scenes keeps per-object state continuous, but two objects that share an identifier by mistake will overwrite each other's state.
- **Sources:** [1](https://community.gamedev.tv/t/json-saving-system-not-saving-between-scenes/256906)
- **Linked challenges:** `same_root_cause` `fm_save_folder_moves_when_identity_changes`: Both lose saved progress because the key used to find it changed; here the key is the per-object identifier across scenes.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.7.

### Wave 11 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Keep persistent object save identifiers identical across scenes.

### Wave 13 challenge nodes (5)

Merged from the Wave 13 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### After an Unreal listen-server host migration, restored timers restart or health returns to its starting value because BeginPlay runs after the restore and writes start values (`fm_unreal_host_migration_restored_state_reset_by_beginplay`)
- **Symptom:** After the host drops and another player takes over, some timers start over and health goes back to full.
- **Failure class:** replication_desync
- **Root cause:** Restored state and default initialization both write the same fields. If initialization runs after the restore, it replaces migrated values with defaults.
- **Fix:** During a migration, saved state is restored before BeginPlay runs on the new host, so BeginPlay code that sets starting values overwrites the restored state. In BeginPlay, check whether the actor was restored from a migration and skip start-value setup when it was. Start timers that must continue in the migration-resumed handler instead of BeginPlay.
- **Signals:** Timers start over, or health is back at its start value; Was Actor Restored
- **Versions:** Unreal Engine 5.5 to 5.8 listen servers, per HostMigrationCore documentation.
- **Self-check (runtime):** Run a listen-server match with two or more clients, change health and start timers, kill the host process, and compare those values on the new host after migration. Pass when: Health, scores and running timers continue from their pre-migration values on the new host.
- **Concrete settings & micro-insights:**
  - HostMigrationCore documentation for Unreal Engine listen servers (supports UE 5.5 to 5.8): during a migration the state is restored before BeginPlay, and a restored or respawned actor already has its saved migration id in BeginPlay.
  - Troubleshooting table: timers start over, or health is back at its start value, because BeginPlay runs after the restore; start timers in the host-migration-resumed event and check whether the actor was restored.
  - Same documentation: SaveGame-marked variables on actors, components, PlayerStates, GameState and GameMode carry over, and the actor transform is always saved.
- **Trade-off:** Guarding BeginPlay adds a branch to every migrated actor, but keeps one setup path for normal starts.
- **Sources:** [1](https://hostmigrationcore.eeldev.com/docfiles/getting_started/troubleshooting) [2](https://hostmigrationcore.eeldev.com/docfiles/features/what-gets-saved)
- **Linked challenges:** `same_root_cause` `fm_host_migration_loses_state_successor_never_received`: Both lose migrated state, one before restore and one after it.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### After an Unreal host migration, actors appear twice or migrated data is missing because the game respawns runtime actors or actors lack a migration id or SaveGame flag (`fm_unreal_host_migration_runtime_actors_duplicated_or_unsaved`)
- **Symptom:** After another player takes over as host, some objects show up twice, or some progress comes back missing.
- **Failure class:** replication_desync
- **Root cause:** A migration restores actors from a snapshot while the new host also runs its normal startup spawning. Without stable ids and cleanup, the two sources disagree and produce duplicates or gaps.
- **Fix:** Actors spawned at runtime by the game, in BeginPlay, by spawners or in the GameMode, are spawned again on the new host and are also in the snapshot, so they can exist twice unless the new host removes the runtime actors it spawned that are not in the snapshot. Give every actor that must survive a unique migration id, and mark every variable to carry over, including struct members, as SaveGame. Duplicate migration ids, for example from two level instances loaded at the same place, mean only one of the actors is saved.
- **Signals:** Actors exist twice on the new host; Host Migration Id; is used by both
- **Versions:** Unreal Engine 5.5 to 5.8 listen servers, per HostMigrationCore documentation.
- **Self-check (runtime):** Before and after a forced host migration, count each migrated actor class and compare saved variables. Pass when: Actor counts match the pre-migration match, migration ids are unique, and saved variables keep their values.
- **Concrete settings & micro-insights:**
  - HostMigrationCore troubleshooting: actors exist twice on the new host because the game spawns them again.
  - Same table: the match comes back without your data when the actor has no migration id, or the variable or a struct member inside it is not marked SaveGame.
  - What-gets-saved page: placed actors, runtime-spawned actors and player pawns need a migration id; PlayerStates are matched by unique net id; each migration id must belong to one actor, and a log warning reports an id used by two actors.
  - Known limitations: actors without a migration id keep references only for placed actors; references to PlayerStates of players who have not reconnected yet come back null, so store the unique net id; soft object pointers to runtime-spawned actors do not survive.
- **Trade-off:** Cleaning up respawned runtime actors avoids duplicates but must not remove actors the snapshot expects.
- **Sources:** [1](https://hostmigrationcore.eeldev.com/docfiles/getting_started/troubleshooting) [2](https://hostmigrationcore.eeldev.com/docfiles/features/what-gets-saved) [3](https://hostmigrationcore.eeldev.com/docfiles/features/known-limitations) [4](https://hostmigrationcore.eeldev.com/docfiles/features/game-ready)
- **Linked challenges:** `pairs_with` `fm_unreal_host_migration_restored_state_reset_by_beginplay`: Other Unreal host migration restore failures.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### After an Unreal host migration the state comes back and then the match starts over, because the game sets up the match after the map loads and the restore ran too early (`fm_unreal_host_migration_restore_before_match_setup`)
- **Symptom:** After the host changes, the saved match appears for a moment and then everything resets as if the match just started.
- **Failure class:** replication_desync
- **Root cause:** Restore timing must follow the game's own initialization order. A restore that lands before the objects holding match state exist is overwritten by the setup that creates them.
- **Fix:** Some games finish setting up the match after the map has loaded its actors: they load game mode data, features or components asynchronously and only then spawn pawns and add components that hold scores. Restoring before that puts the state on objects that do not exist yet, and the later setup starts the match from scratch. Delay the restore until the game reports that match setup is finished, and send that ready signal on every match start.
- **Signals:** The state comes back, then the match starts over; Notify Game Ready was not called within
- **Versions:** Unreal Engine 5.5 to 5.8 listen servers, per HostMigrationCore documentation.
- **Self-check (runtime):** Force a host migration in a game that sets up its match asynchronously after map load, and watch scores and spawned actors for a minute afterwards. Pass when: Restored state stays in place after match setup finishes, with no reset.
- **Concrete settings & micro-insights:**
  - HostMigrationCore page on games that set up the match later: by default the new host restores saved state as soon as the map has loaded its actors; restoring before later setup is too early, and the game then starts the match from scratch.
  - With Wait For Game Ready on, the new host loads the map and is announced right away so others can connect while it waits; after the game calls Notify Game Ready, the plugin restores actors, GameMode, GameState and players, including players who connected while it waited.
  - If Notify Game Ready is not called within the Game Ready Timeout, 30 seconds by default, the plugin restores anyway. Troubleshooting lists "The state comes back, then the match starts over".
- **Trade-off:** Waiting for setup delays the restore, so players see the reconnecting screen longer.
- **Sources:** [1](https://hostmigrationcore.eeldev.com/docfiles/features/game-ready) [2](https://hostmigrationcore.eeldev.com/docfiles/getting_started/troubleshooting)
- **Linked challenges:** `pairs_with` `fm_unreal_host_migration_restored_state_reset_by_beginplay`: Both lose restored state to later initialization.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### An Unreal client with a brief network problem splits off or drops to the menu because a lost connection is treated as the host leaving (`fm_unreal_client_hiccup_mistaken_for_host_loss`)
- **Symptom:** My connection hiccups for a moment, and I end up alone in a separate match or back at the main menu while my friends keep playing.
- **Failure class:** replication_desync
- **Root cause:** A connection loss is ambiguous: it can be the client's own network, a map change, or the host leaving. Treating every loss as host loss starts unnecessary migrations and splits the match.
- **Fix:** A dropped connection does not always mean the host is gone. When the connection drops, check whether the host is still in the session through lobby membership: if it is, rejoin the same host and get state back as a returning player instead of migrating. Detect a crashed host that is still listed by its lobby heartbeat: hosts update it every heartbeat interval (default 5 seconds), and clients treat it as gone if it has not changed for the heartbeat timeout (default 15 seconds, at least three times the interval). Do not migrate while only this client lost the host but the host still has other players. Hold back the engine disconnect travel to the main menu while waiting. Presence and announcements from the session backend are needed; without them, two hosts can still happen on a LAN.
- **Signals:** Host lost; not migrating; RejoiningHost
- **Versions:** Unreal Engine 5.5 to 5.8 listen servers, per HostMigrationCore documentation.
- **Self-check (runtime):** In a listen-server match with three clients, briefly interrupt one client's network while the host stays up, then crash the host and measure what each client does. Pass when: A client with a brief interruption rejoins the same host, and clients migrate only after the host is confirmed gone.
- **Concrete settings & micro-insights:**
  - HostMigrationCore lost-connection page: if the host is still in the session, the client rejoins it for up to the rejoin timeout and gets its state back as a returning player, so a hiccup never splits off into a match of its own.
  - Same page: every host updates a heartbeat in the lobby every Heartbeat Interval (default 5 s); if it has not changed for Heartbeat Timeout (default 15 s), the client migrates without waiting for the lobby to drop the crashed host. The check is skipped when the client could not follow the host to a new map, because a loading host does not update its heartbeat.
  - Same page: while waiting, the engine disconnect travel (?closed, normally to the main menu) is held back; when a host closes the connection itself, the client waits 1.5 seconds before deciding to rejoin, migrate or leave.
  - Known limitations: rejoining and split-brain detection need an adapter with presence and announcements (Steam, EOS); with the Null adapter, two hosts can still happen on a LAN.
  - Troubleshooting: players end up in the main menu when the host leaves if a session plugin destroys the session, or the host left with a plain open, which ends the match.
- **Trade-off:** Waiting to confirm the host is gone delays migration after a real crash by up to the heartbeat timeout.
- **Sources:** [1](https://hostmigrationcore.eeldev.com/docfiles/features/lost-connection) [2](https://hostmigrationcore.eeldev.com/docfiles/features/known-limitations) [3](https://hostmigrationcore.eeldev.com/docfiles/getting_started/troubleshooting)
- **Linked challenges:** `same_root_cause` `fm_host_migration_successor_conflict_or_stale_peer`: Both concern deciding that the host is gone and keeping one successor.; `pairs_with` `fm_host_departure_leaves_clients_stranded`: Related Unreal listen-server host departure behavior.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Phaser multiplayer objects ignore or fight network updates because position is written on the sprite, velocity is not sent, or updates are applied as soon as they arrive (`fm_phaser_network_state_applied_outside_update`)
- **Symptom:** Collision and movement do not match between players in my Phaser multiplayer game.
- **Failure class:** replication_desync
- **Root cause:** A physics engine owns movement state and applies it on its own schedule. Writing the display object, omitting velocity, or writing outside the physics step leaves the simulation out of sync with the network state.
- **Fix:** Send every piece of state that affects movement, including velocity, not only position. For physics sprites, set the physics body position rather than the sprite position, because the body overrides the sprite. Buffer incoming updates and apply them during the update step, because Phaser expects physics changes at specific times.
- **Signals:** Collision not working
- **Versions:** Phaser with Arcade or similar physics and a Node server.
- **Self-check (runtime):** Run two clients against the server, move and collide objects, and compare body positions and velocities after updates arrive. Pass when: Clients agree on positions and collisions, and network updates are applied during the update step.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 141727 (accepted answer): position alone is not enough, because velocity also affects how bodies move; send state that affects movement and interpolate those properties.
  - Same answer: for physics-enabled sprites, set the body position, not the sprite position, because the body overrides it.
  - Same answer: applying updates as soon as they arrive does not play well with Phaser; buffer them and apply them in update().
- **Trade-off:** Buffering adds up to one frame of delay.
- **Sources:** [1](https://gamedev.stackexchange.com/q/141727)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Wave 14 challenge nodes (3)

Merged from the Wave 14 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A scene saved with ResourceSaver fails to load with "Class hides a global script class" because external scripts were bundled into it (`fm_godot_saved_scene_bundles_scripts_and_hides_global_class`)
- **Symptom:** I save a scene from code, and loading it later fails with an error that a class hides a global script class.
- **Failure class:** persistence_data_loss
- **Root cause:** A save flag that embeds external resources turns shared script files into copies inside the scene, and a copied script with a global class name conflicts with the original when the scene loads.
- **Fix:** Check the flags passed to ResourceSaver.save(). The flag that bundles external resources copies scripts into the saved scene, and loading it then fails because the bundled script hides the global script class already loaded from the project. Save without that flag so scripts stay external references. Also remember that res:// is writable from the editor but not at runtime in an exported game, so runtime saves belong in user://. Only exported (@export or @export_storage) variables are saved with the scene.
- **Signals:** hides a global script class; ResourceSaver.save; bundling external resources
- **Versions:** Reported on Godot 4.8 stable.
- **Self-check (runtime):** Save scenes from code, reload each saved scene, and check the console for load errors. Pass when: Every saved scene reloads without class or path errors.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.8 stable): a scene saved as .tscn loaded with "Error loading scene, it must be inside the project path" and "Class hides a global script class".
  - Solution: the save bundled external resources, which scripts are, so loading failed while parsing the bundled script that was already loaded from the project; removing the flag value 2 from the ResourceSaver.save() call fixed it.
  - Reply: res:// cannot be written at runtime; it is only writable from the editor.
  - Replies: variables must be exported to be saved, and @export_storage saves them without showing them in the inspector.
- **Trade-off:** Bundling makes a scene self-contained for sharing, but it duplicates scripts and breaks global class names.
- **Sources:** [1](https://forum.godotengine.org/t/can-i-save-and-a-scene-as-tscn-during-runtime-to-res-without-errors/148468)
- **Linked challenges:** `pairs_with` `fm_save_written_to_readonly_project_path`: Both concern where and how Godot writes saved files.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A respawned Godot multiplayer player has no authority because the old spectator node is only queued for deletion and still holds the player name (`fm_godot_respawn_loses_authority_because_queued_node_keeps_name`)
- **Symptom:** After respawning, the player cannot control the character and its UI does not appear, and the authority check always returns false.
- **Failure class:** replication_desync
- **Root cause:** Deferred deletion keeps the old node in the tree for the rest of the frame, and a sibling added meanwhile with the same name is renamed, so name-based lookups and authority point at the wrong node.
- **Fix:** queue_free() deletes a node later, at the end of the frame, so a node freed that way still occupies its name when the replacement is added. If multiplayer authority or node paths depend on the node name, rename the old node immediately, for example to a random string, and then call queue_free(), because renaming happens at once.
- **Signals:** authority always returns false; queue_free; respawn
- **Versions:** Reported on Godot 4.8.
- **Self-check (runtime):** Respawn each player several times in a multiplayer session and check is_multiplayer_authority() and the node name of the new player. Pass when: Every respawned player keeps its expected name and reports authority on its owning peer.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.8): when players respawned during gameplay, the new player spawned and its authority was set, but authority checks always returned false, so the UI did not spawn and the player could not be controlled.
  - Solution by the reporter: queue_free() takes time, and the player was instantiated before the spectator was freed; renaming the spectator to a random string and then calling queue_free() fixed it, because changing the name is instantaneous.
- **Trade-off:** Renaming before freeing is simple, but code that stored the old node path must not rely on it.
- **Sources:** [1](https://forum.godotengine.org/t/player-upon-respawns-authority-always-returns-false/148452)
- **Linked challenges:** `same_root_cause` `ch_godot_double_death_before_free`: Both come from queue_free deleting nodes later.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Roblox DataStore data seems missing because it was written under a different scope, and omitting the scope uses the default scope global (`ch_roblox_datastore_scope_partitions_keys_and_defaults_to_global`)
- **Symptom:** My saved data cannot be found, even though the DataStore name and key are correct.
- **Failure class:** persistence_data_loss
- **Root cause:** A key is identified by store, scope and key together, so a different scope points to a different stored value.
- **Fix:** A DataStore scope partitions data like a subfolder inside the DataStore. When no scope is given, the default scope "global" is used. A key written with one scope is not found when read with another scope, so use the same DataStore name, scope and key for writing and reading. Scopes are optional and mainly help organize data.
- **Signals:** scope; global; DataStore
- **Versions:** Roblox DataStore.
- **Self-check (runtime):** Save and load player data and log the DataStore name and scope used for each call. Pass when: Loads use the same store and scope as saves, and saved data is found.
- **Concrete settings & micro-insights:**
  - Roblox Developer Forum thread: asked how scopes work and how the DataStore hierarchy looks.
  - Solution: scopes partition data into sections like subfolders; when no scope is specified, the default scope "global" is used.
  - Same post: getting a DataStore opens the named store, and the scope selects the subfolder, defaulting to global.
- **Trade-off:** Scopes organize data but add another name that must match between reads and writes.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/versioning-listing-and-caching.md)
- **Linked challenges:** `pairs_with` `fm_profilestore_steal_and_studio_live_keys`: Both concern Roblox DataStore keys.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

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

### Wave 7 Replication and desync failures (replication_desync)

**Nodes:** `fm_replication_scope_hides_object_from_peer`, `fm_godot_synchronizer_visibility_authority_recursive`, `fm_remote_argument_instance_not_replicated`, `fm_local_only_change_lost_on_stream_out`, `fm_unreliable_field_frozen_on_websocket_transport`, `fm_update_arrives_before_target_exists_on_peer`, `fm_message_targets_object_already_removed`, `fm_rpc_declaration_mismatch_between_peers`, `fm_unreliable_message_dropped_without_handler_or_oversize`, `fm_departed_peer_objects_not_cleaned_up`, `fm_late_joiner_missing_current_state`, `fm_remote_physics_proxy_simulated_locally`, `fm_network_transform_interpolation_off_or_reset`, `fm_client_authoritative_physics_trusted`, `fm_webrtc_reliable_ordered_channel_blocks_realtime_inputs`, `fm_send_queue_delivers_stale_state`, `fm_extrapolation_overshoots_and_snaps_back`, `fm_cross_platform_replay_hash_mismatch`, `fm_listen_server_replication_applied_back_to_host`

Replication desyncs cluster into a few mechanisms. Scope: peers only receive objects inside their replication scope, so scene conditions (Fish-Net), visibility callbacks (Unity NGO), StateViews (Colyseus) and Godot visibility plus recursive authority can hide objects from some peers, and Roblox remotes turn instances the receiver cannot see into nil. Readiness and ordering: updates, RPCs and nested spawns can arrive before the target exists on a peer, or after it was removed; spawn handshakes, spawners present before connecting, readable node names and tolerant handlers fix these. Lifecycle: departed peers leave ghosts unless the server handles disconnects and replicates removal, and late joiners need a full state snapshot. Authority: non-authority physics copies must be proxies (frozen or kinematic) or they fight received state, and client- or host-simulated physics is trusted and exploitable. Delivery: reliable ordered channels and send queues hold newer real-time data behind older data, so WebRTC inputs use ordered false with maxRetransmits 0 plus redundancy. Determinism: platform math, creation order and NaN bits cause cross-platform divergence.

**Meta-thought:** The checks that catch most of these: a multi-peer runtime comparison of object sets and state after join, late join, scene change, disconnect and reconnect, with simulated latency and loss; static checks of channel settings, authority and visibility ownership, and handler connection order; and cross-target replay hashes.

### Wave 7 Persistence and data loss failures (persistence_data_loss)

**Nodes:** `fm_save_written_to_readonly_project_path`, `fm_web_memory_filesystem_not_flushed`, `fm_save_folder_moves_when_identity_changes`, `fm_cross_site_iframe_storage_not_persisted`, `fm_save_subdirectory_missing_or_case_mismatch`, `fm_serializer_silently_drops_unsupported_members`, `fm_json_drops_maps_sets_and_nonfinite_numbers`, `fm_polymorphic_save_field_loses_derived_type`, `fm_saved_runtime_reference_breaks_on_load`, `fm_load_error_replaced_by_fresh_save`, `fm_removed_save_serializer_orphans_old_saves`, `fm_migration_result_not_saved_or_future_version_applied`, `fm_consumable_purchase_not_consumed_blocks_rebuy`, `fm_multiquantity_purchase_granted_as_one`, `fm_store_purchase_granted_before_finalized_or_reversed`, `fm_inventory_remove_misses_split_stacks`, `fm_inventory_stack_operations_break_conservation`, `fm_concurrent_item_actions_not_atomic`, `fm_save_timing_gap_duplicates_moved_items`, `fm_destructive_restore_paths_untested`

Persistence failures in this harvest are mostly silent successes: the write reports no error, but the data is not where the next launch looks, not flushed, or not representable. Save paths that are writable in the editor (Godot res://, Unity relative paths) fail or move after export; the save folder is derived from company, product or bundle identity, so renaming orphans saves; Unity WebGL keeps writes in an in-memory file system until FS sync or autoSyncPersistentDataPath; cross-site portal iframes accept storage writes that do not survive reload. Serializers drop unsupported members without error: Unity serializes fields not properties and not nested collections, inline polymorphism flattens derived types, and JSON turns Map and Set into {}, and NaN or Infinity into null. Load failures that fall back to defaults let the next save destroy recoverable progress; removed serializers such as BinaryFormatter strand old saves; migrations must be written back and newer versions refused. Purchases lose or block items when consumables are not consumed (ITEM_ALREADY_OWNED), multi-quantity purchases grant one, and Steam grants must follow FinalizeTxn and be clawed back on reversal. Inventory duplication comes from removals that skip smaller split stacks, stack transfers that do not conserve counts, concurrent double submits, and the two sides of a move being saved at different times. Three automated checks catch most of these: a write-restart-read round trip run in the exported build and after a full browser tab close; a serialize-deserialize equality check with every field non-default, including dictionaries, collections, subclasses and engine types; and a destructive restore suite (kill mid-write, corrupt or truncate, clear storage, reinstall, old and future fixtures). For economies, add an item-conservation invariant over random stack operations and interrupted moves, and idempotent grant tests that replay the same receipt, order or operation ID.

**Meta-thought:** Treat every save and grant as unconfirmed until a read-back after a real restart proves it, and treat every failed load as recoverable data rather than a new game.

### Wave 8 Replication and desync failures (replication_desync)

**Nodes:** `fm_ordered_channel_drops_unrelated_stream_update`, `fm_cross_channel_state_and_event_order_not_guaranteed`, `fm_reliable_message_lost_when_sender_disconnects_peer`, `fm_rpc_call_remote_skips_sender_state`, `fm_unhandled_message_type_disconnects_sender`, `fm_friend_follow_bypasses_lobby_admission`, `fm_reconnect_duplicates_previously_replicated_entities`, `fm_reconnect_grace_state_removed_too_early`, `fm_host_migration_loses_state_successor_never_received`, `fm_host_migration_successor_conflict_or_stale_peer`, `fm_host_departure_leaves_clients_stranded`, `fm_peer_timeout_when_network_not_polled`, `fm_remote_state_lerped_once_per_update`, `fm_render_settings_stall_network_updates`, `fm_lagcomp_rewind_timeline_differs_from_client_view`, `fm_stale_datagram_transport_falls_back_silently`

This wave's replication failures extend Wave 7's scope, readiness, lifecycle and authority groups with delivery-contract and session-continuity mechanisms. Delivery contracts: ordering holds only within one channel or message class, so unrelated ordered streams sharing a Godot channel drop each other's updates, and Roblox property changes or RemoteFunction results can arrive in a different order than remotes. A reliable message is lost if the sender disconnects the peer right after sending it, and Colyseus disconnects a client that sends an unknown message type (close code 4002). Lobby state: an RPC without call_local updates everyone except the sender, and friend joins into reserved servers skip lobby admission. Session continuity: reconnects duplicate replicated entities unless old copies are cleaned or repaired, dropped clients lose their seat if state is removed before the grace period ends, and ENet times out peers that stop polling. Host migration can only restore what successors already hold, so filtered or recent state needs periodic baselines, and successor choice and peer epochs must be agreed to avoid split brain or stale packets; clients must react to server_disconnected when no migration exists. Remote motion: smoothing applied once per received packet turns arrival jitter into visible choppiness, and heavy rendering settings can delay update handling. Hit registration: the rewind timeline must match how the client displayed the target (interpolated, extrapolated or stepped across teleports). Browser datagram transports can go silent without closing and need state-arrival watchdogs and fallback.

**Meta-thought:** Most of these are caught by a multi-peer scenario runner that exercises join, late join, ready toggles, kick-after-reply, unknown message, drop and reconnect within and after grace, host kill with a filtered successor, and simulated jitter, loss and reordering, then compares each peer's view with the authority. Static checks add value for ordered channels shared by several streams, remote handlers that read state sent on another path, disconnect calls right after sends, missing call_local, missing server_disconnected handlers, and smoothing applied only on receive.

### Wave 10 Replication and desync failures (replication_desync)

**Nodes:** `fm_replication_disabled_before_pending_updates_sent`, `fm_owning_client_rotation_change_stays_local`

The captured replication failures share one pattern: a change exists on one machine but never enters the path that carries it to the others. A Roblox server re-casts shots against targets whose replicated positions lag the shooter's view, an Unreal client rotates its own character locally instead of through control rotation, and turning replication off drops updates that were still waiting to be sent. Relevancy adds a second pattern: clients destroy dynamic actors the server stops considering relevant.

**Meta-thought:** Most of these are caught by a two-machine comparison test: perform the action on the owning client or server, then compare the resulting state on the server and on a second client, including pooled actors right before replication is disabled and characters right after a client-side rotation.

### Wave 10 Persistence and data loss failures (persistence_data_loss)

**Nodes:** 

The only DataStore capture is partial. It reports HTTP 429 responses and two inventory wipes, staff saw no rate limiting on their side, and the author's closing note says the issue was ProfileService without giving a cause.

**Meta-thought:** Existing nodes already cover throttle queues, failed-load default overwrites, session locks and ProfileStore session end; a wipe blamed on rate limits needs the full thread before it can be tied to one of them.

### Wave 11 Persistence and data loss failures (persistence_data_loss)

**Nodes:** `fm_unity_saveable_entity_id_differs_between_scenes`

A save that works across quit and reload but not across scene changes points at the per-object key: the same logical object carried different identifiers in two scenes.

**Meta-thought:** Compare save identifiers of persistent objects across scenes whenever state is lost only on scene change.

### Wave 13 Replication and desync failures (replication_desync)

**Nodes:** `fm_unreal_host_migration_restored_state_reset_by_beginplay`, `fm_unreal_host_migration_runtime_actors_duplicated_or_unsaved`, `fm_unreal_host_migration_restore_before_match_setup`, `fm_unreal_client_hiccup_mistaken_for_host_loss`

Unreal listen-server migration fails after the snapshot is restored: BeginPlay overwrites restored values, runtime actors are spawned again, and match setup runs after an early restore. A client hiccup can also be mistaken for the host leaving.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 13 Replication and desync failures (replication_desync)

**Nodes:** `fm_phaser_network_state_applied_outside_update`

Network updates applied outside the update step, or written to the sprite instead of the body, desync Phaser multiplayer motion.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 14 Persistence and data loss failures (persistence_data_loss)

**Nodes:** `fm_godot_saved_scene_bundles_scripts_and_hides_global_class`

Bundling scripts into a saved Godot scene makes it fail to load.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 14 Replication and desync failures (replication_desync)

**Nodes:** `fm_godot_respawn_loses_authority_because_queued_node_keeps_name`

A node queued for deletion still holds its name, so a respawned player can lose authority.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 51 domain synopsis: D12

**Roblox shared data needs atomic updates and controlled subscriptions (syn_D12_roblox_w51):** Data shared across Roblox servers or between client and server can lose updates or change shape during transfer. Use atomic operations, plain data, and a single owner for each subscription.

**Nodes:** `ch_roblox51_memory_store_shared_counter_lost_updates`, `ch_roblox51_remote_table_metadata_lost`, `ch_roblox51_messaging_repeated_subscriptions`, `ch_roblox51_memory_store_flush_clears_live_features`

**VR shared state needs completion and presence tracking (syn_D12_vr_w51):** Starting an asynchronous VR operation does not prove that data was saved or delivered. Wait for completion, use persistent identifiers, and handle partial failures.

**Nodes:** `ch_openxr_multiplayer_avatar_presence_after_headset_removed`, `ch_openxr_anchor_share_async_failure`, `ch_openxr_colocation_discovery_package_or_stopped_advertising`, `ch_openxr_meta_anchor_partial_save`, `ch_openxr_ext_persistent_anchor_ids`, `ch_webxr51_stale_frame_pose_invalid_state`

**Browser multiplayer and saves need stable copies (syn_D12_web_w51):** WebXR frames and live JavaScript objects have limited lifetimes or cannot always be cloned. Copy supported values at the correct time before sending or saving them.

**Nodes:** `ch_web51_indexeddb_save_data_clone_error`

**Wave 51 cross-domain links:**

- `ch_openxr_multiplayer_avatar_presence_after_headset_removed` (D12) **pairs_with** `ch_webxr51_angular_velocity_null_when_position_emulated` (D11): Both require handling missing or inactive tracking data.
- `ch_openxr_anchor_share_async_failure` (D12) **pairs_with** `ch_openxr_group_shared_anchors_privacy_and_expiry` (D15): Sharing anchors requires both completion handling and player consent.
- `ch_openxr_ext_persistent_anchor_ids` (D12) **pairs_with** `ch_openxr_deprecated_android_anchor_persistence` (D16): Both concern saving spatial anchors across sessions.
- `ch_webxr51_stale_frame_pose_invalid_state` (D12) **pairs_with** `ch_web51_webgpu_destroyed_canvas_texture_reused` (D08): Both objects are valid only within the lifetime of a frame.

### Wave 54 domain synopsis: D12

**Colyseus 0.18.x hardens WebTransport tunnels, Vite dev startup, and GeoIP recovery (syn_D12_colyseus_w54):** Upgrade @colyseus/tunnel to 0.18.2 to prevent 7+ header WebTransport crashes, and use Colyseus 0.18.13+ so Vite holds matchmaking until room registration completes and GeoIP evicts failed init promises.

**Nodes:** `ch_colyseus54_tunnel_webtransport_seven_headers_crash`, `ch_colyseus54_vite_matchmaking_520_before_rooms_register`, `ch_colyseus54_geoip_failed_init_cached_forever`

**bevy_replicon v0.45.11 fixes snapshot cursors, mutate-tick ordering, despawned refs, and Update markers (syn_D12_bevy_replicon_w54):** All four replication state-machine bugs (#774, #770, #755, #744) are fixed in bevy_replicon v0.45.11.

**Nodes:** `ch_bevy_replicon54_mutations_for_despawned_entity_refs`, `ch_bevy_replicon54_initial_snapshot_cursor_not_recorded`, `ch_bevy_replicon54_mutate_tick_confirmed_before_apply`, `ch_bevy_replicon54_marker_component_in_update_skipped_rules`

**Unity NGO scene-sync, time-sync, and half-float delta fixes span ngo/3.3.0 and unreleased develop branches (syn_D12_unity_ngo_w54):** Nested NetworkTransform inspector support (#4261) is in ngo/3.3.0; slow-scene late-join sync (#4284 on develop-3.x.x), backward time-sync prevention (#4263 on develop-2.0.0), and late half-float base sync (#4251 on develop-2.0.0) are merged after 3.3.0/2.14.0.

**Nodes:** `ch_unity_ngo54_late_join_during_slow_scene_load_desync`, `ch_unity_ngo54_late_time_sync_steps_client_time_backward`, `ch_unity_ngo54_half_float_unreliable_delta_two_meter_offset`, `ch_unity_ngo54_nested_networktransform_editor_assumption`

**Godot 4.8-stable fixes WebSocketPeer reuse, ENet argument order, WebRTC config casing, and macOS TCP errors (syn_D12_godot_net_w54):** Reusing WebSocketPeer, passing ENet create_server() channel/bandwidth parameters, configuring WebRTC maxPacketLifeTime, and detecting macOS non-blocking TCP connect failures are all fixed in Godot 4.8-stable.

**Nodes:** `ch_godot54_websocket_peer_reused_keeps_pending_message`, `ch_godot54_enet_create_server_channel_count_as_bandwidth`, `ch_godot54_webrtc_maxpacketlifetime_casing_typo`, `ch_godot54_macos_netsocketunix_connect_missing_so_error`

**Roblox DataStoreService enforces strict 4 MB key and 4 MB/min write ceilings with Error 302 queue drops (syn_D12_roblox_w54):** Coalesce writes in memory and flush on spaced cadences plus PlayerRemoving/BindToClose to avoid Error 302 SetAsyncThrottle drops.

**Nodes:** `ch_roblox54_datastore_error_302_and_4mb_per_min_write_limit`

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
- `ch_godot_json_save_numeric_keys_lost` (D02) **pairs_with** `fm_json_drops_maps_sets_and_nonfinite_numbers` (D12): Pick a save format that preserves types without decoding arbitrary objects.
- `fm_client_authoritative_physics_trusted` (D12) **pairs_with** `ch_server_authoritative_validation` (D15): Server validation of client claims.
- `fm_cross_platform_replay_hash_mismatch` (D12) **same_root_cause** `ch_cross_platform_determinism` (D05): Determinism mechanisms that surface as cross-peer state divergence.
- `fm_cross_platform_replay_hash_mismatch` (D12) **pairs_with** `ch_desync_replay_divergence_tooling` (D14): Replay divergence tooling.
- `fm_departed_peer_objects_not_cleaned_up` (D12) **pairs_with** `ch_queue_pad_teleport_flush` (D03): Players left behind in queues after leaving.
- `fm_json_drops_maps_sets_and_nonfinite_numbers` (D12) **same_root_cause** `ch_godot_json_save_numeric_keys_lost` (D02): JSON key type changes.
- `fm_late_joiner_missing_current_state` (D12) **pairs_with** `ch_round_intermission_late_join` (D03): Late joiners in round-based games.
- `fm_load_error_replaced_by_fresh_save` (D12) **pairs_with** `ch_atomic_save_write_recovery` (D05): Backups make recovery possible.
- `fm_local_only_change_lost_on_stream_out` (D12) **pairs_with** `ch_roblox_streaming_waitforchild` (D13): Streaming changes which instances exist on a client.
- `fm_migration_result_not_saved_or_future_version_applied` (D12) **pairs_with** `ch_liveops_rollback_save_compat` (D16): Rollback exposes newer saves to older builds.
- `fm_migration_result_not_saved_or_future_version_applied` (D12) **pairs_with** `ch_save_schema_versioning` (D05): Apply versioned migrations, then persist the result and refuse newer saves.
- `fm_migration_result_not_saved_or_future_version_applied` (D12) **same_root_cause** `ch_save_schema_versioning` (D05): Schema versioning basics.
- `fm_removed_save_serializer_orphans_old_saves` (D12) **same_root_cause** `ch_save_schema_versioning` (D05): Format changes need explicit migration.
- `fm_roblox_humanoid_state_change_ignored` (D06) **same_root_cause** `ch_roblox_network_owner_visualization_check` (D12): Roblox physics behaviour depends on which peer owns the assembly.
- `fm_roblox_humanoid_state_change_ignored` (D06) **same_root_cause** `ch_roblox_server_owned_physics_jitter` (D12): Roblox physics behaviour depends on which peer owns the assembly.
- `fm_roblox_humanoid_state_change_ignored` (D06) **pairs_with** `fm_roblox_anchor_resets_network_ownership` (D12): Ownership decides who simulates the character.
- `fm_roblox_humanoid_state_change_ignored` (D06) **same_root_cause** `fm_roblox_anchor_resets_network_ownership` (D12): Roblox physics behaviour depends on which peer owns the assembly.
- `fm_saved_runtime_reference_breaks_on_load` (D12) **same_root_cause** `ch_save_schema_versioning` (D05): Stable IDs are also required for safe migrations.
- `fm_serializer_silently_drops_unsupported_members` (D12) **same_root_cause** `ch_godot_json_save_numeric_keys_lost` (D02): Both lose saved values because the format cannot represent the original types.
- `fm_unreliable_message_dropped_without_handler_or_oversize` (D12) **pairs_with** `ch_remote_undelivered_on_disconnect` (D14): Reliable Roblox remotes queue until a handler connects; unreliable ones do not.
- `fm_update_arrives_before_target_exists_on_peer` (D12) **pairs_with** `ch_roblox_boot_replication_order` (D05): Client boot order before objects exist.
- `fm_completion_not_reevaluated_after_requirement_change` (D16) **same_root_cause** `ch_roblox_profile_migration_reconcile_versions` (D12): Load-time reconciliation after content changes.
- `fm_cross_channel_state_and_event_order_not_guaranteed` (D12) **pairs_with** `ch_remote_handler_yield_double_submit` (D14): Ordering within RemoteEvents applies to handler start only.
- `fm_localstorage_object_stored_without_serialization` (D05) **same_root_cause** `fm_json_drops_maps_sets_and_nonfinite_numbers` (D12): Both lose data because of what the storage format can represent.
- `fm_parallel_browser_tabs_overwrite_save` (D05) **same_root_cause** `ch_cloud_save_conflict_timestamp_lock` (D12): Two writers of one save without conflict detection.
- `fm_progress_counter_delta_reapplied_on_retry` (D02) **same_root_cause** `ch_roblox_datastore_ordered_retries` (D12): Retries can restore stale data.
- `fm_progress_counter_delta_reapplied_on_retry` (D02) **pairs_with** `fm_roblox_datastore_throttle_queue_dropped` (D12): Saving on intervals instead of every event.
- `fm_reliable_message_lost_when_sender_disconnects_peer` (D12) **same_root_cause** `ch_remote_undelivered_on_disconnect` (D14): Undelivered messages are lost when a connection ends; here the sender ends it.
- `fm_rpc_call_remote_skips_sender_state` (D03) **pairs_with** `fm_late_joiner_missing_current_state` (D12): Late joiners also need the current lobby state.
- `fm_save_write_failure_ignored_while_memory_updates` (D05) **same_root_cause** `fm_load_error_replaced_by_fresh_save` (D12): Reverting unreadable data to defaults can discard recoverable settings.
- `fm_roblox_studio_datastore_api_access_off` (D04) **pairs_with** `fm_profilestore_steal_and_studio_live_keys` (D12): Once Studio access is on, Studio writes live keys; test on a separate copy or with mock stores.
- `fm_replication_disabled_before_pending_updates_sent` (D12) **same_root_cause** `ch_remote_undelivered_on_disconnect` (D14): Both lose messages that were queued but not yet delivered when the channel closes.
- `fm_turn_order_tie_left_to_unstable_sort` (D03) **same_root_cause** `fm_lockstep_iteration_order_and_input_desync` (D12): Both come from an order the engine leaves undefined, such as hash iteration or unstable sorting.
- `fm_unity_saveable_entity_id_differs_between_scenes` (D12) **same_root_cause** `fm_save_folder_moves_when_identity_changes` (D05): Both lose saved progress because the key used to find it changed; here the key is the per-object identifier across scenes.
- `fm_godot_respawn_loses_authority_because_queued_node_keeps_name` (D12) **same_root_cause** `ch_godot_double_death_before_free` (D05): Both come from queue_free deleting nodes later.
- `fm_godot_saved_scene_bundles_scripts_and_hides_global_class` (D12) **pairs_with** `fm_save_written_to_readonly_project_path` (D05): Both concern where and how Godot writes saved files.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_multiplayer_bug`, `qr_save_data` (Triggers B & C).
- **Detailed References:** [DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md)
- **Challenge Nodes:** `ch_cross_platform_determinism`, `ch_snapshot_interpolation_buffer`, `ch_client_prediction_reconciliation`, `ch_rollback_input_delay_budget`, `ch_rollback_determinism`, `ch_lag_compensation_rewind`, `ch_roblox_session_lock_shutdown`, `fm_roblox_bindtoclose_cutoff`, `ch_roblox_datastore_ordered_retries`, `ch_roblox_remote_nan_payload` (look up with `scripts/qr.py --id` or `--neighbors`).

### Wave 15 challenge nodes (6)

Merged from the Wave 15 research streams (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **A GDevelop mobile game forgets a saved global variable after restart** (`fm_gdevelop_save_and_load_use_different_storage_keys`; engine gdevelop; platforms web, pc, mobile; code type visual_scripting, js_ts; game types any)
  - Symptom: I save my trophies counter, but after restarting the game it is 0 again.
  - Fix: Check that the read and write storage actions use the same key and group. In the reported case the game read "Coins" from group "Save" into the global variable but wrote the variable under "Trophies" in group "Save", so the load never found the saved value. Use one key name for both, and test by saving, fully closing and reopening the game.
  - Root cause: Storage reads and writes are matched only by key and group names, so a mismatched name loads nothing and falls back to the default without an error.
  - Self-check (runtime): Change the saved value, close the game completely, reopen it and read the value. Pass when: The value after reopening equals the value that was saved.
  - Sources: https://forum.gdevelop.io/t/gdevelop-save-load/78542
- **A Godot multiplayer throw applies an impulse only on the host** (`fm_godot_client_apply_impulse_only_works_on_host`; engine godot; platforms web, pc, mobile; code type gdscript; game types any)
  - Symptom: When the host throws an object it flies, but when a client throws, nothing happens or only the client sees it.
  - Fix: Clients must not apply physics to objects they do not control. Send the request to the server: the client calls rpc_id(1, node_path, direction, force), and the server resolves the node with get_node(path) and applies the impulse. Keep the server as the authority for physics objects and replicate the result to clients.
  - Root cause: In an authoritative multiplayer model, only the authority may change shared physics state, so client-side impulses are ignored or overwritten.
  - Self-check (runtime): Have a client throw the object and compare the object state on the server and all clients. Pass when: The throw happens and all peers see the same result.
  - Sources: https://forum.godotengine.org/t/multiplayer-apply-impulse-is-only-working-on-host/146283
- **A Unity WebGL build cannot open WebSockets through the normal .NET socket APIs** (`fm_unity_webgl_no_direct_websocket_api`; engine unity; platforms web; code type csharp; game types any)
  - Symptom: My multiplayer code works on desktop, but the WebGL build cannot connect to the server.
  - Fix: The Unity scripting API does not expose direct WebSocket access in WebGL. Call the browser API from JavaScript: create a .jslib file that defines the functions, for example WebSocketInit and WebSocketSend using the browser WebSocket, put it in Assets/Plugins, and import each function in C# with [DllImport("__Internal")] private static extern. WebSockets are not raw TCP sockets: they add framing and masking, so the server must speak the WebSocket protocol.
  - Root cause: Browser builds run in a sandbox that exposes networking only through browser APIs, so native socket code must be bridged to JavaScript.
  - Self-check (runtime): Connect the WebGL build to the game server in a browser and exchange one message. Pass when: The connection opens and messages are exchanged.
  - Sources: https://gamedev.stackexchange.com/q/176842
- **A Unity Netcode client sees its own shot only after a server round trip** (`fm_unity_netcode_client_waits_for_server_spawned_projectile`; engine unity_ngo; platforms pc, mobile, console; code type csharp; game types any)
  - Symptom: When I click to shoot, the projectile appears late on my own screen.
  - Fix: If the shot is fully server managed, the client waits for the ServerRpc and the replicated spawn. For responsiveness, spawn the projectile locally on click and also send the ServerRpc; the server broadcasts a ClientRpc that spawns the projectile on the other clients, and the owner skips that ClientRpc so it does not get a duplicate. Keep hit validation on the server.
  - Root cause: Waiting for authoritative replication adds a round trip to the local player feedback, so local cosmetic actions should start immediately and be reconciled.
  - Self-check (measure): Measure the delay between the fire input and the projectile appearing on the shooting client. Pass when: The local projectile appears within one frame of the input, and other clients see exactly one projectile.
  - Sources: https://gamedev.stackexchange.com/q/203390
- **A browser multiplayer game sends large JSON messages and latency suffers** (`fm_socket_json_property_names_bandwidth_overhead`; engine core; platforms web; code type unknown; game types any)
  - Symptom: My real-time game sends JSON over sockets, and I worry the repeated property names waste bandwidth.
  - Fix: JSON repeats property names in every message, which adds overhead. Use short property names, prefer enum-like integers over strings, and compress messages. A delimiter-separated format is smaller but must be parsed and loses JSON convenience.
  - Root cause: Text formats that repeat field names spend bandwidth on structure rather than data.
  - Self-check (measure): Measure bytes per second sent per client during normal play. Pass when: Message sizes stay within the bandwidth budget.
  - Sources: https://gamedev.stackexchange.com/q/28488
- **A real-time browser multiplayer game feels laggy or lets clients cheat on positions** (`ch_browser_multiplayer_server_authority_client_prediction`; engine core; platforms web; code type unknown; game types any)
  - Symptom: Players see delayed movement, or clients can report positions the server should not trust.
  - Fix: Run the game logic on the server and on the client. The server stays authoritative: each server frame it applies inputs received from the network and sends state to players at a fixed rate. The client collects input, sends it to the server, and updates positions locally while waiting for server updates, then corrects toward the authoritative state.
  - Root cause: Authority and responsiveness pull in opposite directions: the server must decide state, while the client must respond immediately.
  - Self-check (runtime): Add artificial latency and play; compare client movement response and final agreement with the server. Pass when: Local movement responds immediately and converges to the server state.
  - Sources: https://gamedev.stackexchange.com/q/61642

### Wave 16 challenge nodes (1)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Writing to external storage on Android fails despite the manifest permission** (`fm_android_external_storage_needs_runtime_permission`; engine libgdx; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Writing a file to external storage fails even though the permission is declared in the manifest.
  - Fix: On Android 6 and later, check the permission at run time and request it with requestPermissions from the Android launcher activity.
  - Root cause: Android 6 moved dangerous permissions to run-time approval, so a manifest entry alone no longer grants access.
  - Self-check (runtime): Install fresh, deny and then grant the permission, and retry the write. Pass when: The write succeeds only after the permission is granted.
  - Sources: https://gamedev.stackexchange.com/q/116628

### Wave 18 challenge nodes (14)

Added by Wave 18 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **GDevelop object links disappear after loading a saved state** (`fm_gdevelop_object_links_lost_after_save_state_reload`; engine gdevelop; platforms pc, mobile, web; code type visual_scripting; game types any)
  - Symptom: Logic that relies on links between objects works until the game is loaded from a saved state, after which the linked objects are no longer connected.
  - Fix: Update to a GDevelop version that includes the fix for link persistence; the maintainers added persistence of links and confirmed a sample project kept its links after reloading the save, even after the game was closed and restarted.
  - Root cause: The experimental save and load state feature did not save object link connections, so links created before saving were gone after loading.
  - Self-check (runtime): Link two objects, save the state, close and restart the game, then load the state. Pass when: Logic that uses the links still works after loading.
  - Sources: https://github.com/4ian/GDevelop/issues/8497
- **GDevelop storage never appears to be created** (`fm_gdevelop_storage_loaded_but_never_written_is_not_saved`; engine gdevelop; platforms pc, mobile, web; code type visual_scripting; game types any)
  - Symptom: A storage that is loaded and then changed never shows up as saved, so it looks as if loading a non-existing storage failed.
  - Fix: Loading a storage that does not exist creates and opens it in memory, like variables. After changing values, use the action that writes the storage permanently; otherwise the changes stay in memory and the storage stays hidden until it is written.
  - Root cause: Loading only opens the storage in memory; nothing is persisted until the write action runs.
  - Self-check (runtime): Load a new storage, change a value, write it, restart the game and read it back. Pass when: The saved value is read back after restart.
  - Sources: https://github.com/4ian/GDevelop/issues/4699
- **Colyseus clients log refId not found when the server is busy** (`fm_colyseus_pending_state_patch_overwritten_by_next_patch`; engine colyseus; platforms web, mobile; code type js_ts; game types multiplayer)
  - Symptom: When the server's CPU was starved, browsers intermittently logged the schema decoder error "refId" not found, and clients missed new state.
  - Fix: Update to @colyseus/core 0.18.20 or later, which detaches encoded state and patch buffers. A workaround used before the fix copied each encoded patch once per encode, by wrapping the room encoder's encode to return a copy.
  - Root cause: State patches and the full state were handed to the socket as views of a reused buffer; if the next patch was encoded before the previous one left the socket, the previous one went out with its own length but the new patch's bytes.
  - Self-check (runtime): Delay socket writes under load and compare client state with the server. Pass when: No decoder errors and client state matches the server.
  - Sources: https://github.com/colyseus/colyseus/issues/982
- **Colyseus room never disposes after a reconnect with a wrong token** (`fm_colyseus_bad_reconnection_token_leaks_room_forever`; engine colyseus; platforms web, mobile; code type js_ts; game types multiplayer)
  - Symptom: One reconnect attempt with a missing or wrong reconnection token leaves the room alive forever.
  - Fix: Update to @colyseus/core 0.18.11 or later, which requires the issued token for a reconnect-held seat before the join mutates timers or seat state.
  - Root cause: On join, the reconnecting client's seat-reservation grace timer and the room's auto-dispose timer were cleared and the seat marked consumed before the reconnection token was validated, and the bad-token branch threw without restoring them.
  - Self-check (runtime): Drop a client, attempt a reconnect with a bad token, then wait for the grace period. Pass when: The grace period still expires and the room is disposed; a correct-token retry still reconnects.
  - Sources: https://github.com/colyseus/colyseus/issues/962
- **Colyseus page refresh mid-session never resumes behind some proxies** (`fm_colyseus_deferred_leave_kills_freshly_reconnected_client`; engine colyseus; platforms web, mobile; code type js_ts; game types multiplayer)
  - Symptom: Behind a proxy that discards in-flight data when the client connection dies, a page refresh mid-session reconnects successfully and then dies shortly after, ending as a permanent leave. It does not reproduce on localhost.
  - Fix: Update to @colyseus/core 0.17.48 or later, which skips the deferred leave when the client's reference has been replaced by a successful reconnection. Not awaiting allowReconnection in onDrop also avoids it.
  - Root cause: The deferred leave from the force-close path of the old connection ran against the replaced client reference whenever onDrop awaited allowReconnection.
  - Self-check (runtime): Refresh the page mid-match behind the deployment proxy with onDrop awaiting allowReconnection. Pass when: The session resumes and the reconnected client stays connected.
  - Sources: https://github.com/colyseus/colyseus/issues/950
- **Colyseus second filtered client gets a snapshot with an unknown refId** (`fm_colyseus_filtered_snapshot_missing_refid_for_second_client`; engine colyseus; platforms web, mobile; code type js_ts; game types multiplayer)
  - Symptom: In a room with a StateView-filtered map field and a non-view schema field, the second client to join after non-view state changed receives a snapshot whose first patch references a refId the client decoder never registered.
  - Fix: Update @colyseus/schema to a version that includes the fix emitting per-view reference introductions before the baseline in the full state.
  - Root cause: The full state snapshot for a later filtered client did not introduce references that earlier mutations of non-view fields relied on.
  - Self-check (runtime): Join a second filtered client after mutating non-view state. Pass when: The second client decodes its snapshot without refId errors.
  - Sources: https://github.com/colyseus/colyseus/issues/935
- **Bevy Replicon server rebroadcasts its own messages in a loop** (`fm_bevy_replicon_broadcast_message_loops_back_on_server`; engine bevy_replicon; platforms pc; code type rust; game types multiplayer)
  - Symptom: A server that receives client messages and broadcasts them back fills its own received-from-client messages with the messages it sent, creating an infinite feedback loop.
  - Fix: Send with SendMode::CLIENTS_ONLY instead of SendMode::Broadcast when the server should not receive its own message.
  - Root cause: The server is also treated as a client with a special ID to support listen servers, so Broadcast also delivers the message locally by draining and resending the event as if received over the network.
  - Self-check (runtime): Have a client send a message that the server broadcasts, and count server-side receives. Pass when: Each client message is handled once and no loop forms.
  - Sources: https://github.com/simgine/bevy_replicon/issues/685
- **Bevy Replicon client sees a replicated component change several times** (`fm_bevy_replicon_client_change_detection_fires_more_than_once`; engine bevy_replicon; platforms pc, web; code type rust; game types multiplayer)
  - Symptom: On the client, a query filtered by Changed on a replicated component triggers multiple times for a single mutation from the server.
  - Fix: Treat client change detection as not guaranteed to match the server. Use write_if_neq, added for this, to avoid writing unchanged values, or make the on-change processing cheap enough that extra triggers do not matter.
  - Root cause: Replicon does not fully guarantee identical change detection on client and server; making it consistent would require sending a tick per entity in each message, which costs bandwidth.
  - Self-check (runtime): Mutate a replicated component once on the server and count Changed triggers on the client. Pass when: Client logic gives the same result even if Changed fires more than once.
  - Sources: https://github.com/simgine/bevy_replicon/issues/652
- **Bevy Replicon diff replication sends full component snapshots** (`fm_bevy_replicon_replicate_diff_sends_full_snapshots`; engine bevy_replicon; platforms pc; code type rust; game types multiplayer)
  - Symptom: Components registered with replicate_diff appear to be sent as full snapshots instead of diffs after the initial snapshot.
  - Fix: Update to a bevy_replicon version that includes the cursor tracking fix.
  - Root cause: While collecting changes, the diff cursors of mutations were not recorded after writing, so later updates were sent as full snapshots.
  - Self-check (measure): Apply repeated small changes to a diff-replicated component and measure bytes sent. Pass when: Updates after the first snapshot are sent as diffs.
  - Sources: https://github.com/simgine/bevy_replicon/issues/767
- **Bevy Replicon delayed reference to a despawned entity skips other updates** (`fm_bevy_replicon_delayed_entity_reference_skips_other_mutations`; engine bevy_replicon; platforms pc; code type rust; game types multiplayer)
  - Symptom: A delayed reference to a despawned entity causes later mutations for live entities to be skipped on the client.
  - Fix: Update to a bevy_replicon version that handles mutations for despawned entity references.
  - Root cause: The delayed reference recreated an empty placeholder entity; a later mutation targeting it failed with a missing history component error, and the remaining mutations in the message were skipped.
  - Self-check (runtime): Despawn a referenced entity, then mutate other replicated entities. Pass when: Mutations for live entities are still applied on the client.
  - Sources: https://github.com/simgine/bevy_replicon/issues/773
- **Unity Netcode client sees the default NetworkVariable value right after spawn** (`fm_unity_ngo_networkvariable_changed_in_server_spawn_arrives_as_default`; engine unity_ngo; platforms pc, mobile; code type csharp; game types multiplayer)
  - Symptom: When the server changes a NetworkVariable in OnNetworkSpawn right after spawning, the client sees the default value in its own OnNetworkSpawn and first frame.
  - Fix: Update to Netcode for GameObjects 2.9.2 or later, which fixes NetworkVariable changes made during spawn or post-spawn.
  - Root cause: The initial create message carried the default value, and the modified value only arrived later in a delta message, so the client briefly used the wrong value. A maintainer traced it to a regression.
  - Self-check (runtime): Set a NetworkVariable in the server's OnNetworkSpawn and read it in the client's OnNetworkSpawn. Pass when: The client reads the server-set value.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3876
- **Unity Netcode in-scene NetworkObjects never spawn** (`fm_unity_ngo_in_scene_objects_not_spawned_after_dontdestroyonload_in_awake`; engine unity_ngo; platforms pc, mobile; code type csharp; game types multiplayer)
  - Symptom: In version 2.13.0, NetworkObjects present in the scene before starting the host are never spawned: OnNetworkSpawn is never called and properties such as IsSpawned are never set, while 2.12.0 worked.
  - Fix: Update to Netcode for GameObjects 2.13.1 or later.
  - Root cause: The reporter found that calling DontDestroyOnLoad in Awake triggered the bug.
  - Self-check (runtime): Start a host with in-scene NetworkObjects that call DontDestroyOnLoad in Awake. Pass when: OnNetworkSpawn runs on every in-scene NetworkObject.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/4072
- **Unity Netcode owner-written NetworkList values set on spawn are missing on the host** (`fm_unity_ngo_owner_write_networklist_changes_in_spawn_not_synced`; engine unity_ngo; platforms pc, mobile; code type csharp; game types multiplayer)
  - Symptom: A NetworkList with owner write permission that is filled in OnNetworkSpawn on the owning client does not sync to the host.
  - Fix: Update to Netcode for GameObjects 2.8.1 or later.
  - Root cause: NetworkList did not update correctly with owner write permissions in client-server mode when changes were made in OnNetworkSpawn or OnNetworkPostSpawn; a maintainer said this scenario was missed while fixing similar issues.
  - Self-check (runtime): Have the owning client add list values in OnNetworkSpawn and inspect the host. Pass when: The host shows the same list values as the client.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3848
- **Armory save data never changes on Windows** (`fm_armory_windows_storage_does_not_overwrite_existing_save`; engine armory; platforms pc; code type visual_scripting, haxe; game types any)
  - Symptom: Writing storage appears to do nothing, and the loaded value never changes.
  - Fix: Update to Armory SDK 2022.03 or later, which includes the Windows storage fix, and read the stored value into the variable when the game starts.
  - Root cause: On Windows, already saved files were not overwritten, and the storage system wrote an empty save file when first initialized, so later writes did nothing. Separately, the reported logic never read the stored value into the variable at start, so it always began at 0.
  - Self-check (runtime): Save a value, restart the game and load it on Windows. Pass when: The loaded value matches the last saved value.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2432

### Wave 19 challenge nodes (3)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Cocos2d-x C++ code cannot call the Game Center APIs directly** (`ch_cocos2dx_game_center_from_cpp_via_objective_cpp_wrapper`; engine cocos; platforms mobile; code type cpp; game types any)
  - Symptom: A Cocos2d-x game wants to query Game Center from C++ without writing Objective-C.
  - Fix: Declare the needed functions in a C++ header and implement them in an Objective-C++ (.mm) file that wraps the Game Center APIs such as GKScore and GKLeaderboard.
  - Root cause: The Game Center API is Objective-C, so pure C++ cannot call it directly.
  - Self-check (build): Build the iOS target with the .mm wrapper and call the C++ functions. Pass when: Scores and leaderboards work from C++ code.
  - Sources: https://gamedev.stackexchange.com/q/88434
- **Unity game progress saved in PlayerPrefs is not robust** (`ch_unity_save_progress_to_persistent_data_path_file`; engine unity; platforms pc, mobile, web; code type csharp; game types any)
  - Symptom: A Unity game needs to save the player's progress reliably.
  - Fix: Write gameplay progress to a file under Application.persistentDataPath with normal C# file IO instead of keeping it in PlayerPrefs.
  - Root cause: PlayerPrefs is plain-text storage meant for preferences, not for gameplay save data.
  - Self-check (runtime): Save progress, restart the game, and load it. Pass when: Progress is restored from the file.
  - Sources: https://gamedev.stackexchange.com/q/113829
- **Unity mobile game does not pause reliably when sent to the background** (`fm_unity_mobile_onapplicationpause_unreliable_use_focus`; engine unity; platforms mobile; code type csharp; game types any)
  - Symptom: On mobile, the game does not always react when it goes to the background, depending on the Run in background setting.
  - Fix: Handle both OnApplicationPause and OnApplicationFocus, set Time.timeScale to 0 when the app loses pause or focus, and back to 1 when it returns. Save progress in these callbacks.
  - Root cause: OnApplicationPause is not reliable for background transitions on mobile, while OnApplicationFocus reports them consistently.
  - Self-check (runtime): Send the app to the background and bring it back. Pass when: The game pauses and resumes correctly.
  - Sources: https://gamedev.stackexchange.com/q/95982

## Wave 51: Challenge Playbook & Micro-Insights

### Multiplayer VR avatar keeps standing in place after a player removes the headset (`ch_openxr_multiplayer_avatar_presence_after_headset_removed`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** Other players still see an active avatar, or the game keeps running, after the local player takes off the headset.
- **Root cause:** User presence is decoupled from the OpenXR session lifecycle, and the relationship between session state and presence differs across runtimes.
- **Fix:** Use XR_EXT_user_presence and check XrSystemUserPresencePropertiesEXT.supportsUserPresence with xrGetSystemProperties. Read XrEventDataUserPresenceChangedEXT through xrPollEvent, and replicate isUserPresent to mark the avatar inactive or pause local play. If presence sensing is unsupported, treat the user as present.
- **Self-check (runtime):** Start the session, remove and replace the headset, and record both session-state and presence events; repeat on a runtime without presence sensing. Pass when: The initial presence state arrives when the session starts, remote avatars reflect each change, and unsupported runtimes do not leave the player permanently marked absent.
- **Micro-insights:** Synopsis: VR shared state needs completion and presence tracking (syn_D12_vr_w51). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Linked challenges:** `pairs_with` `ch_webxr51_angular_velocity_null_when_position_emulated`: Both require handling missing or inactive tracking data.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/ext/ext_user_presence.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### Shared VR anchor never reaches other players (`ch_openxr_anchor_share_async_failure`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** The host's call to share a spatial anchor reports success, but another player's headset never receives the anchor, or the host waits forever after a failed share.
- **Root cause:** xrShareSpacesFB is asynchronous: the eventual result arrives in XrEventDataSpaceShareCompleteFB, and no completion event is posted if the initial call fails.
- **Fix:** Enable the XR_SPACE_COMPONENT_TYPE_SHARABLE_FB component before sharing. Handle an immediate xrShareSpacesFB error directly; otherwise match XrEventDataSpaceShareCompleteFB by requestId and inspect result. Tell users about mapping, localization, network, and disabled cloud storage errors instead of waiting indefinitely.
- **Self-check (runtime):** Inject an immediate call failure and, separately, completion events containing XR_SUCCESS and XR_ERROR_SPACE_NETWORK_TIMEOUT_FB. Pass when: Each share request ends exactly once in success or a reported failure, and only successful shares are marked as delivered.
- **Micro-insights:** Synopsis: VR shared state needs completion and presence tracking (syn_D12_vr_w51). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Linked challenges:** `pairs_with` `ch_openxr_group_shared_anchors_privacy_and_expiry`: Sharing anchors requires both completion handling and player consent.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/fb/fb_spatial_entity_sharing.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### Nearby VR headsets cannot find the same local multiplayer room (`ch_openxr_colocation_discovery_package_or_stopped_advertising`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** Two headsets in one room fail to discover each other, or discovery works at first and stops later.
- **Root cause:** On Android, XR_META_colocation_discovery treats applications as the same only when their Android package names are bytewise identical, and the runtime may stop advertisement without the application asking.
- **Fix:** Publish compatible builds under the same Android package name. Check supportsColocationDiscovery, wait for XrEventDataStartColocationAdvertisementCompleteMETA, and track XrEventDataColocationAdvertisementCompleteMETA to learn when advertising stops. If the room should remain discoverable, start a new advertisement and distribute its new advertisementUuid.
- **Self-check (runtime):** Run two devices with matching builds, then with a separately named test build, and simulate the runtime ending an advertisement. Pass when: Matching builds discover each other; a stopped advertisement is detected and replaced, and peers use the UUID from the new advertisement.
- **Micro-insights:** Synopsis: VR shared state needs completion and presence tracking (syn_D12_vr_w51). Every successful start returns a new advertisementUuid. API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/meta/meta_colocation_discovery.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### VR anchors partly disappear after restarting on another headset or account (`ch_openxr_meta_anchor_partial_save`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** Some saved VR objects return after a restart and others do not, or none return when the player switches headsets.
- **Root cause:** xrSaveSpacesMETA saves only for the same user, device, and app. If its completion event reports an error, any subset of the requested spaces may still have been saved.
- **Fix:** Enable the XR_SPACE_COMPONENT_TYPE_STORABLE_FB component, save with xrSaveSpacesMETA, and wait for XrEventDataSpacesSaveResultMETA. After an error, rediscover saved entities with XR_META_spatial_entity_discovery and reconcile the game's save file before retrying. Use an appropriate sharing extension if other devices or users need the anchors.
- **Self-check (runtime):** Save several anchors, simulate a partial save error, restart the app, and compare discovered spaces with the game save. Pass when: The game save lists exactly the anchors that can be restored, and a retry creates no duplicate objects.
- **Micro-insights:** Synopsis: VR shared state needs completion and presence tracking (syn_D12_vr_w51). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/meta/meta_spatial_entity_persistence.adoc), [2](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/meta/meta_spatial_entity_discovery.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### VR scene saved with session entity IDs cannot be restored (`ch_openxr_ext_persistent_anchor_ids`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** Objects placed in the real world are correct during one session but cannot be found, or point to the wrong entity, after the VR app restarts.
- **Root cause:** XrSpatialEntityIdEXT identifies an entity within an XrSpatialContextEXT; persistence across application sessions uses XrUuid.
- **Fix:** Use XR_EXT_spatial_persistence and XR_EXT_spatial_persistence_operations. Enumerate scopes with xrEnumerateSpatialPersistenceScopesEXT and create a persistence context for XR_SPATIAL_PERSISTENCE_SCOPE_LOCAL_ANCHORS_EXT. Persist each anchor with xrPersistSpatialEntityAsyncEXT, check the completion result, and save the returned XrUuid with the game data. On restart, discover persisted entities and match them by UUID.
- **Self-check (runtime):** Place and persist two objects, close and reopen the app, and restore both objects from saved game data. Pass when: Both saved UUIDs resolve to the original real-world locations, and no session-only entity ID is stored as a permanent key.
- **Micro-insights:** Synopsis: VR shared state needs completion and presence tracking (syn_D12_vr_w51). XR_SPATIAL_PERSISTENCE_SCOPE_SYSTEM_MANAGED_EXT is read-only; trying to persist an entity there returns XR_ERROR_PERMISSION_INSUFFICIENT. API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Linked challenges:** `pairs_with` `ch_openxr_deprecated_android_anchor_persistence`: Both concern saving spatial anchors across sessions.; `pairs_with` `ch_openxr_meta_anchor_partial_save`: Both require reconciling saved game data with persisted spatial anchors.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/ext/ext_spatial_persistence.adoc), [2](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/ext/ext_spatial_persistence_operations.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### Roblox shared memory store counter loses contributions from other servers (`ch_roblox51_memory_store_shared_counter_lost_updates`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Several Roblox servers add items to a shared inventory or counter, but the final value is lower than the total contributed.
- **Root cause:** Reading with MemoryStoreHashMap:GetAsync and writing back a computed value with SetAsync allows another server to write between those calls. Even atomic updates can end with a conflict after repeated contention.
- **Fix:** Compute the new value inside MemoryStoreHashMap:UpdateAsync from the callback's current value, and handle an initial missing value. Wrap the call in pcall and report or reconcile failures, taking care not to apply a contribution twice when retrying.
- **Self-check (runtime):** Send simultaneous contributions from multiple test servers and compare the stored total with the number of successful contributions. Pass when: The stored value equals the sum of applied contributions, and every failed update is reported.
- **Micro-insights:** Synopsis: Roblox shared data needs atomic updates and controlled subscriptions (syn_D12_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/cloud-services/memory-stores/hash-map.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox remote event loses object behavior and changes table keys (`ch_roblox51_remote_table_metadata_lost`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A Luau object or table sent through a Roblox RemoteEvent arrives without its methods or metatable fields, some keys have become strings, or part of a mixed table is missing.
- **Root cause:** Remote calls copy table data. They do not transfer metatables or functions, convert non-string indices such as instances, userdata, and functions to strings, and should not be given tables that mix numeric and string keys.
- **Fix:** Send a plain table containing only the needed data, using either a dense numeric array or a dictionary with string keys. Avoid nil entries, identify object types with a simple field, and rebuild any local behavior on the receiving side.
- **Self-check (runtime):** Send a representative inventory payload through the remote and compare the received keys and values with the expected plain data. Pass when: All intended keys and values arrive unchanged, and the receiver reconstructs the expected behavior.
- **Micro-insights:** Synopsis: Roblox shared data needs atomic updates and controlled subscriptions (syn_D12_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Linked challenges:** `pairs_with` `ch_web51_indexeddb_save_data_clone_error`: Both fail when runtime objects are copied instead of plain serializable data.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/scripting/events/remote.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox cross-server announcement repeats once for every time a script resubscribed (`ch_roblox51_messaging_repeated_subscriptions`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A Roblox server shows the same cross-server message two or more times after a module reloads or players join and leave.
- **Root cause:** MessagingService:SubscribeAsync can subscribe multiple times to the same topic, and each subscription invokes its callback.
- **Fix:** Keep one subscription per server topic when the handler is shared. Store the returned connection and call Disconnect on connections that are no longer needed, such as when a player-specific topic is abandoned. Stay within the documented subscription limits.
- **Self-check (runtime):** Run the initialization and cleanup path several times, then publish one message. Pass when: The final active handler runs once per published message.
- **Micro-insights:** Synopsis: Roblox shared data needs atomic updates and controlled subscriptions (syn_D12_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/MessagingService.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Clearing a Roblox memory store breaks matchmaking or trading (`ch_roblox51_memory_store_flush_clears_live_features`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** After a developer clears temporary data in a live Roblox game, matchmaking queues, trades, or other live features lose their state.
- **Root cause:** A memory store flush clears all queues, sorted maps, and hash maps in the selected scope, not just one data structure.
- **Fix:** Flush only when the game can operate without all data in that scope. For a single unwanted item, remove that item; otherwise rely on per-item expiration. Keep testing data separate from the live game.
- **Self-check (runtime):** In a test experience, remove one stale item while other memory stores contain active state. Pass when: Only the intended item is removed, and the other live feature data remains.
- **Micro-insights:** Synopsis: Roblox shared data needs atomic updates and controlled subscriptions (syn_D12_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/cloud-services/memory-stores/index.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### WebXR multiplayer pose sync throws InvalidStateError after awaiting (`ch_webxr51_stale_frame_pose_invalid_state`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** A browser VR game records a controller position to send to other players, but reading the pose inside a delayed callback throws InvalidStateError.
- **Root cause:** An XRFrame is active only while its callback runs. XRFrame.getPose throws InvalidStateError for an inactive frame or for spaces belonging to a different session.
- **Fix:** Read the needed poses during the XRSession.requestAnimationFrame callback and copy their position and orientation values into plain data. Send or store that copy later. After starting a new session, discard reference spaces and input spaces from the previous session.
- **Self-check (runtime):** Copy a pose in a frame callback and send it after an await; separately verify that querying the old frame or an old session's space fails. Pass when: The delayed send contains the copied pose and succeeds, and no reference space from an ended session is reused.
- **Micro-insights:** Synopsis: VR shared state needs completion and presence tracking (syn_D12_vr_w51). API names were checked against the specification sources named in this node.
- **Linked challenges:** `pairs_with` `ch_web51_webgpu_destroyed_canvas_texture_reused`: Both objects are valid only within the lifetime of a frame.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-51-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/immersive-web/webxr/blob/0662ded8f98c60b8fb518e9650d9220ad2a3bfaf/index.bs)
- **Attribution:** immersive-web/webxr specification, licensed under the W3C Software and Document License; content paraphrased

### Web game save fails when the save object contains functions (`ch_web51_indexeddb_save_data_clone_error`)
- **Platforms / Engine / Language:** web | `web` | js_ts
- **Symptom:** Saving a browser game to IndexedDB throws DataCloneError after a new object is added to the game state.
- **Root cause:** IndexedDB stores values with the structured clone algorithm, which cannot clone functions and some other objects.
- **Fix:** Build a plain save record containing only serializable state before calling the IndexedDB write. Catch synchronous exceptions around put or add as well as transaction errors, and keep the previous successful save.
- **Self-check (runtime):** Save a normal game state and a state accidentally containing a function. Pass when: The valid state is stored, and the invalid state reports an error without replacing the previous save.
- **Micro-insights:** Synopsis: Browser multiplayer and saves need stable copies (syn_D12_web_w51). API names were checked against the specification sources named in this node.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/w3c/IndexedDB/blob/f9f83f196f8501429282ff1747ebcbe35d41381a/index.bs)
- **Attribution:** w3c/IndexedDB specification, licensed under the W3C Document License; content paraphrased

## Wave 54: Challenge Playbook & Micro-Insights

### Colyseus tunnel agent crashes for all players when one WebTransport client sends 7+ headers (`ch_colyseus54_tunnel_webtransport_seven_headers_crash`)
- **Platforms / Engine / Language:** web | `colyseus` | js_ts
- **Symptom:** A single player whose browser sends 7 or more HTTP headers on a WebTransport request crashes the Colyseus tunnel agent and disconnects every connected player.
- **Root cause:** Combined with the 4 headers added by the edge, 7+ client headers overflowed a header-count limit in the embedded quic-zig tunnel binary.
- **Fix:** Update @colyseus/tunnel to 0.18.2 or later (pull request #1024, released 2027-01-02), which ships rebuilt macOS and Linux tunnel agents with the quic-zig fix.
- **Trade-off:** Requires upgrading the tunnel agent binary across dev and staging environments.
- **Self-check (runtime):** Connect to a Colyseus tunnel over WebTransport with a browser sending 8+ request headers. Pass when: The tunnel agent stays up and establishes the WebTransport session cleanly.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/colyseus/colyseus/pull/1024), [2](https://github.com/colyseus/colyseus/commit/cf24d8be)
- **Attribution:** Colyseus source and pull requests, licensed MIT; content paraphrased

### Colyseus Vite dev server returns 520 'room name not defined' to early join requests (`ch_colyseus54_vite_matchmaking_520_before_rooms_register`)
- **Platforms / Engine / Language:** web | `colyseus` | js_ts
- **Symptom:** A web client that joins immediately on dev-server startup receives HTTP 520 'provided room name ... not defined' even though the room is defined in the server entry.
- **Root cause:** Vite invokes the plugin's configureServer post-hook without awaiting it, so the server begins listening and accepting matchmaking requests before the server entry finishes registering rooms.
- **Fix:** Update to Colyseus 0.18.13 or later (contains pull request #997), which holds matchmaking requests until the server entry finishes loading and properly reloads Express routes.
- **Trade-off:** First join on cold dev startup waits briefly for server entry compilation instead of failing with 520.
- **Self-check (runtime):** Start the Colyseus Vite dev server with an auto-joining client page already open. Pass when: The client joins cleanly once rooms register with zero 520 errors.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/colyseus/colyseus/pull/997), [2](https://github.com/colyseus/colyseus/commit/db47af86)
- **Attribution:** Colyseus source and pull requests, licensed MIT; content paraphrased

### Colyseus GeoIPPlugin caches a failed database load forever and blocks all future rooms (`ch_colyseus54_geoip_failed_init_cached_forever`)
- **Platforms / Engine / Language:** web | `colyseus` | js_ts
- **Symptom:** If the GeoIP database file is temporarily missing or unreadable at first room creation, every subsequent room creation fails permanently until the server process is restarted.
- **Root cause:** GeoIPPlugin stored the initialization promise in a shared cache and never evicted it on rejection, so later rooms reused the rejected promise even after the database file became available.
- **Fix:** Update Colyseus / GeoIPPlugin to include pull request #973 (present in 0.18.x releases), which evicts failed initialization promises so subsequent room creations retry cleanly.
- **Trade-off:** Retries on failure mean a persistently missing database will re-attempt disk reads until fixed, so monitor error logs.
- **Self-check (runtime):** Trigger room creation with the GeoIP DB missing, restore the DB file without restarting the server, and create another room. Pass when: The second room initializes GeoIP and succeeds without a process restart.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/colyseus/colyseus/pull/973), [2](https://github.com/colyseus/colyseus/commit/a024485f)
- **Attribution:** Colyseus source and pull requests, licensed MIT; content paraphrased

### bevy_replicon fails or desyncs when mutations reference an entity that was already despawned (`ch_bevy_replicon54_mutations_for_despawned_entity_refs`)
- **Platforms / Engine / Language:** pc, web | `bevy_replicon` | rust
- **Symptom:** Client replication breaks or mishandles incoming component mutations that carry Entity references pointing to an entity despawned on the server.
- **Root cause:** Client mutation application did not safely handle entity references targeting already-despawned entities.
- **Fix:** Update to bevy_replicon v0.45.11 or later, which includes pull request #774 handling mutations for despawned entity references.
- **Trade-off:** Component schemas holding Entity references should still tolerate missing/despawned targets cleanly in gameplay logic.
- **Self-check (runtime):** In a server-client test, mutate a component referencing entity B in the same window that B is despawned, then step client reception. Pass when: Client applies the mutation stream without panicking or corrupting entity mappings.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/simgine/bevy_replicon/pull/774), [2](https://github.com/simgine/bevy_replicon/commit/d65d5829)
- **Attribution:** bevy_replicon source and pull requests, licensed MIT OR Apache-2.0; content paraphrased

### bevy_replicon server never advances mutation cursors after the initial snapshot (`ch_bevy_replicon54_initial_snapshot_cursor_not_recorded`)
- **Platforms / Engine / Language:** pc, web | `bevy_replicon` | rust
- **Symptom:** Server-side replication cursor tracking fails to advance on client mutation acknowledgments after an initial snapshot, causing redundant or stale mutation handling.
- **Root cause:** Cursors from initial snapshots were not recorded on the server, and mutation acks could only advance an already-existing cursor entry.
- **Fix:** Update to bevy_replicon v0.45.11 or later, which includes pull request #770 recording initial snapshot cursors properly.
- **Trade-off:** None; fixes baseline cursor tracking correctness.
- **Self-check (runtime):** Connect a new client, receive the initial snapshot, send and acknowledge a component mutation, and inspect server cursor state. Pass when: The server records the initial snapshot cursor and advances it on subsequent mutation acks.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/simgine/bevy_replicon/pull/770), [2](https://github.com/simgine/bevy_replicon/commit/5ee7397d)
- **Attribution:** bevy_replicon source and pull requests, licensed MIT OR Apache-2.0; content paraphrased

### bevy_replicon custom receive functions see a mutate tick as confirmed before mutations are written (`ch_bevy_replicon54_mutate_tick_confirmed_before_apply`)
- **Platforms / Engine / Language:** pc, web | `bevy_replicon` | rust
- **Symptom:** Custom client receive hooks that check confirmed mutate ticks read pre-mutation component values even though the tick already appears confirmed.
- **Root cause:** Client message processing marked the mutate tick as confirmed before applying the message's component mutations.
- **Fix:** Update to bevy_replicon v0.45.11 or later, which includes pull request #755 confirming mutate ticks only after mutations are applied.
- **Trade-off:** Custom receive code that previously assumed confirmation preceded writes must expect confirmation strictly after application.
- **Self-check (runtime):** Register a custom receive function that inspects confirmed mutate ticks during mutation application. Pass when: The mutate tick is not reported as confirmed until after the component writes complete.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/simgine/bevy_replicon/pull/755), [2](https://github.com/simgine/bevy_replicon/commit/fa63c5f6)
- **Attribution:** bevy_replicon source and pull requests, licensed MIT OR Apache-2.0; content paraphrased

### bevy_replicon skips marker-component replication rules when the marker arrives in an Update message (`ch_bevy_replicon54_marker_component_in_update_skipped_rules`)
- **Platforms / Engine / Language:** pc, web | `bevy_replicon` | rust
- **Symptom:** When the server includes a marker component M on a replicated entity in an Update message, custom replication rules registered for M fail to run on the client.
- **Root cause:** Marker components arriving inside an Update message were not applied immediately before running marker-keyed replication rules on the receiver.
- **Fix:** Update to bevy_replicon v0.45.11 or later, which includes pull request #744 applying marker components immediately when part of an Update message.
- **Trade-off:** None; aligns Update message marker behavior with expected replication rule execution.
- **Self-check (runtime):** Replicate a marker component M with a custom replication rule in an Update message and verify the rule executes on the client. Pass when: The receiver applies marker M immediately and runs its associated replication rules.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/simgine/bevy_replicon/pull/744), [2](https://github.com/simgine/bevy_replicon/commit/f4b2aa3c)
- **Attribution:** bevy_replicon source and pull requests, licensed MIT OR Apache-2.0; content paraphrased

### Unity NGO late-joining client desyncs when joining while the server is still loading a slow scene (`ch_unity_ngo54_late_join_during_slow_scene_load_desync`)
- **Platforms / Engine / Language:** pc, mobile, vr | `unity_ngo` | csharp
- **Symptom:** A client that connects while the server is midway through loading a large scene receives incomplete scene synchronization or mismatched NetworkObject state.
- **Root cause:** NetworkSceneManager had a timing window where scene synchronization ran for a late-joining client before the server's scene load completed.
- **Fix:** On Unity NGO 3.3.0 and earlier, gate or delay client connection approval until the active scene load finishes. Pull request #4284 (merged 2026-12-30 on develop-3.x.x, after ngo/3.3.0, unreleased) fixes synchronizing scenes that are not fully loaded.
- **Trade-off:** Holding connection approval briefly during heavy scene loads adds a short join wait but guarantees clean initial scene sync.
- **Self-check (runtime):** Start an async load of a heavy scene on the server and connect a client mid-load; verify scene objects and NetworkVariables after load completes. Pass when: The late-joining client finishes with the exact same loaded scenes and NetworkObject states as the server.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/pull/4284), [2](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/commit/76330f01)
- **Attribution:** Unity Netcode for GameObjects source and pull requests, licensed MIT; content paraphrased

### Unity NGO late time-sync packet steps client NetworkTime backward and stalls NetworkTransform (`ch_unity_ngo54_late_time_sync_steps_client_time_backward`)
- **Platforms / Engine / Language:** pc, mobile, vr | `unity_ngo` | csharp
- **Symptom:** Under network jitter or delayed packets, a client's NetworkTime jumps backward and its NetworkTransform stops sending state updates until time catches up.
- **Root cause:** An out-of-order late time-sync message stepped client network time backward, and NetworkTransform skipped sends whenever current time was behind its last-sent timestamp.
- **Fix:** On Unity NGO 2.14.0 and earlier, monitor jitter/time-sync deltas and avoid resetting timestamps backward. Pull request #4263 (back-port of #4262, merged 2026-12-29 on develop-2.0.0, after v2.14.0, unreleased) prevents late time syncs from stepping client time backward and keeps NetworkTransform sending if time steps back.
- **Trade-off:** Monotonic client time clamps sudden backward steps smoothly rather than snapping.
- **Self-check (runtime):** Inject packet delay/reordering on a client-server test with moving NetworkTransforms and observe NetworkTime monotonicity and transform update continuity. Pass when: Client NetworkTime never steps backward on late sync packets and NetworkTransform continues sending updates.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/pull/4263), [2](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/commit/b3be857c)
- **Attribution:** Unity Netcode for GameObjects source and pull requests, licensed MIT; content paraphrased

### Unity NGO NetworkTransform with HalfFloatPrecision and UnreliableDeltas snaps 2 m off for up to 1 second (`ch_unity_ngo54_half_float_unreliable_delta_two_meter_offset`)
- **Platforms / Engine / Language:** pc, mobile, vr | `unity_ngo` | csharp
- **Symptom:** A non-authority NetworkTransform with both UseHalfFloatPrecision and UseUnreliableDeltas enabled renders roughly 2 meters away from its true position for up to a second.
- **Root cause:** When a half-float delta hit MaxDelta and triggered a base sync, a late-arriving half-float base sync was not applied properly on the non-authority peer.
- **Fix:** On Unity NGO 2.14.0 and earlier, disable either UseHalfFloatPrecision or UseUnreliableDeltas on fast-moving objects where 2 m pops are unacceptable. Pull request #4251 (merged 2026-12-29 on develop-2.0.0, after v2.14.0, unreleased) applies the base of a late half-float base sync.
- **Trade-off:** Disabling half-float or unreliable deltas slightly increases transform bandwidth until the post-2.14.0 release ships.
- **Self-check (runtime):** Enable UseHalfFloatPrecision and UseUnreliableDeltas on a fast-moving NetworkTransform under simulated packet reordering and measure max position error on non-authority clients. Pass when: Non-authority position error stays within normal interpolation tolerance with no ~2 m offset spikes.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/pull/4251), [2](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/commit/1a0511d6)
- **Attribution:** Unity Netcode for GameObjects source and pull requests, licensed MIT; content paraphrased

### Unity NGO NetworkTransformEditor errors when NetworkTransform is on a child of NetworkObject (`ch_unity_ngo54_nested_networktransform_editor_assumption`)
- **Platforms / Engine / Language:** pc, mobile, vr | `unity_ngo` | csharp
- **Symptom:** Selecting a child GameObject that has a NetworkTransform (while its NetworkObject lives on a parent) throws inspector errors in the Unity Editor.
- **Root cause:** NetworkTransformEditor assumed the NetworkTransform component always resided on the same GameObject as its NetworkObject.
- **Fix:** Update to Unity NGO 3.3.0 (ngo/3.3.0) or later, which includes pull request #4261 unifying nested NetworkTransform support in the inspector.
- **Trade-off:** None; supports nested child NetworkTransform hierarchies cleanly.
- **Self-check (runtime):** Place a NetworkObject on a parent GameObject and a NetworkTransform on a child GameObject, then inspect the child in the Unity Editor. Pass when: The NetworkTransform inspector renders with zero NullReferenceException or console errors.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/pull/4261), [2](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/commit/ba9f1308)
- **Attribution:** Unity Netcode for GameObjects source and pull requests, licensed MIT; content paraphrased

### Reusing a Godot WebSocketPeer after close corrupts the next message with stale pending_message state (`ch_godot54_websocket_peer_reused_keeps_pending_message`)
- **Platforms / Engine / Language:** web, pc, mobile | `godot` | gdscript, cpp
- **Symptom:** Reconnecting by reusing the same WebSocketPeer instance while a previous connection was closing produces truncated or garbled messages.
- **Root cause:** WSLPeer::_clear() did not reset pending_message, so reusing a peer retained the prior partial message size and applied it to the next incoming message.
- **Fix:** Update to Godot 4.8-stable or later, which includes pull request #125237 resetting pending_message inside _clear(). On older builds, instantiate a fresh WebSocketPeer on every reconnect.
- **Trade-off:** Creating a fresh WebSocketPeer per reconnect is a clean, low-cost workaround on pre-4.8 builds.
- **Self-check (runtime):** Close a WebSocketPeer mid-message, immediately reuse the same instance to connect again, and exchange framed messages. Pass when: The first message on the new connection arrives intact with exact byte length.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/125237), [2](https://github.com/godotengine/godot/commit/70f3cd8c)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot ENetMultiplayerPeer.create_server() passes max_channels as incoming bandwidth (`ch_godot54_enet_create_server_channel_count_as_bandwidth`)
- **Platforms / Engine / Language:** pc, mobile | `godot` | gdscript, cpp
- **Symptom:** A Godot ENet server created with explicit channel count or bandwidth caps throttles incoming traffic to a tiny number of bytes per second or misconfigures outgoing bandwidth.
- **Root cause:** ENetMultiplayerPeer::create_server() called create_host_bound() without passing in_bandwidth, shifting all subsequent arguments (max_channels, in_bandwidth, out_bandwidth) by one position.
- **Fix:** Update to Godot 4.8-stable or later, which includes pull request #124620 fixing the argument order in create_server().
- **Trade-off:** None; restores documented ENetMultiplayerPeer.create_server() parameter behavior.
- **Self-check (runtime):** Create an ENet server with max_channels=4 and default/unlimited bandwidth (0), connect a client, and stream >10 KB/s. Pass when: Server throughput is not artificially capped to 4 bytes/s and channels work as configured.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/124620), [2](https://github.com/godotengine/godot/commit/0a53ba10)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot WebRTC ignores maxPacketLifeTime configuration because of a lowercase 't' typo (`ch_godot54_webrtc_maxpacketlifetime_casing_typo`)
- **Platforms / Engine / Language:** web, pc, mobile | `godot` | gdscript, cpp
- **Symptom:** Setting maxPacketLifeTime on a Godot WebRTCMultiplayerPeer or WebRTCPeerConnection data channel has no effect, leaving channels unreliable-without-timeout or falling back to defaults.
- **Root cause:** webrtc_multiplayer_peer.cpp spelled the WebRTC dictionary key as 'maxPacketLifetime' (lowercase 't') instead of the standard 'maxPacketLifeTime'.
- **Fix:** Update to Godot 4.8-stable or later, which includes pull request #124397 correcting the key to 'maxPacketLifeTime' across implementation and docs.
- **Trade-off:** Code on older Godot versions that worked around the typo with lowercase 't' must switch to standard camelCase 'maxPacketLifeTime' on 4.8+.
- **Self-check (runtime):** Create a WebRTC data channel with maxPacketLifeTime set to 100 ms and inspect the negotiated RTCDataChannel.maxPacketLifeTime. Pass when: The negotiated data channel reports maxPacketLifeTime == 100.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/124397), [2](https://github.com/godotengine/godot/commit/96880e43)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot non-blocking TCP connect on macOS misses asynchronous connection errors (`ch_godot54_macos_netsocketunix_connect_missing_so_error`)
- **Platforms / Engine / Language:** pc | `godot` | cpp, gdscript
- **Symptom:** On macOS, StreamPeerTCP / NetSocketUnix non-blocking inet connect fails to detect refused or failed connections cleanly, leaving clients stuck in connecting state.
- **Root cause:** NetSocketUnix inet connect did not check SO_ERROR via getsockopt after poll/connect on macOS.
- **Fix:** Update to Godot 4.8-stable or later, which includes pull request #124878 adding the SO_ERROR check to NetSocketUnix.
- **Trade-off:** None; brings macOS socket error reporting into parity with Linux.
- **Self-check (runtime):** Attempt a non-blocking StreamPeerTCP connection to a closed localhost port on macOS and poll status. Pass when: The peer transitions promptly to STATUS_ERROR instead of hanging in STATUS_CONNECTING.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/124878), [2](https://github.com/godotengine/godot/commit/5b879c5b)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Roblox DataStore SetAsync drops saves with Error 302 or hits the 4 MB/min per-key write ceiling (`ch_roblox54_datastore_error_302_and_4mb_per_min_write_limit`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** High-frequency saves or large player inventories drop DataStore writes with Error 302 (SetAsyncThrottle: queue full) or fail when exceeding the 4,194,304-byte key value limit or 4 MB/minute per-key write throughput.
- **Root cause:** Roblox DataStoreService caps each key value at 4,194,304 bytes and per-key write throughput (SetAsync, IncrementAsync, UpdateAsync, RemoveAsync) at 4 MB per minute; bursting writes faster than the queue drains drops requests with Error 302.
- **Fix:** Batch player state changes in memory and flush on a spaced autosave cadence plus PlayerRemoving/BindToClose, use UpdateAsync with exponential backoff, and keep serialized payloads well under 4,194,304 bytes and 4 MB/minute per key.
- **Trade-off:** Coalescing saves reduces write frequency and prevents Error 302 drops, at the cost of a small rollback window if a server crashes between flushes.
- **Self-check (runtime):** Measure serialized JSON byte length of the largest player save and simulate rapid currency/inventory changes over 60 seconds while logging DataStore error codes. Pass when: Serialized payload is well below 4,194,304 bytes, per-key write volume stays under 4 MB/min, and zero Error 302 drops occur.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-54-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits)
- **Attribution:** Roblox Creator Documentation; content paraphrased
