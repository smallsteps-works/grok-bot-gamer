# Protocol 27 — Blinded, Alternate-Route Independent Verification

Whenever a separate agent rechecks another agent's work, the checker must be **blinded**, and, where possible, must check by an **alternate objective route**. A different view is more likely to reveal something the producer missed. The insights from both routes must inform the fix for any issue found. This applies to every game bot built or guided by this repository and extends [Protocol 7](../GAMING_BOT_OPERATING_MANUAL.md). Run silently behind Core Principle #0; the creator only gets a short plain-language summary if something affects them.

## 1. Blinding

The coordinator (or the producer, preparing a separate packet) freezes one version of the artifact and starts a **different agent in a fresh context**. The verifier must not inherit the producer's conversation, notes or memory of this task.

| Shared before the first verdict | Hidden until the verifier has recorded its findings |
|---|---|
| The original task or creator requirement, in neutral words | The producer's reasoning, design justification and chain of thought or logs |
| Acceptance criteria agreed before the work, constraints, target engine and version, target devices and audience | The producer's conclusion or claimed result (for example "fixed", "works", "all tests pass") |
| The frozen artifact itself (build, code, scene, save data, or the bare claims of a draft) and its version or hash | The producer's self-assessment, self-check or test results, and confidence scores |
| Access to live official rules and docs, raw source material needed to check a claim, engine tools, and the neutral list of items to cover (such as the Protocol 26 checklist) | The producer's cited-source list, chosen screenshots, reasoning-laden comments and commit or pull-request descriptions, where these would steer the checker |
| A neutral method label for the route the producer used (for example `static`, `runtime`, `measure`), so the verifier can pick a different one | The producer's identity or model, approach names, and which variant is preferred (for trials, use anonymous labels in random order) |
| Safety constraints and the verification budget | The expected verdict or any hint about what the coordinator hopes to hear |

Prepare the packet by copying only the shared items; do not hand over a whole project folder and ask the verifier to ignore parts of it. When practical, give the verifier a copy stored outside the producer's notes, or name the exact files it may open. Strip confidence notes and justifications from a copied draft only; never alter the behavior of the artifact. Keep required implementation details, licenses and safety warnings.

Some claims cannot be checked without knowing what is claimed. Share the bare claim under test (for example "saving twice after reconnecting grants one reward") as the statement to verify, without saying how the producer justified it. For text claims that have only one possible primary source, such as a license text or a live platform rule, the verifier may read that same source; it still reads it directly and records that there was no other source.

The coordinator records the blinding status as `blind`. If the verifier sees hidden material by accident, it records `partially_blind` with what it saw, and a fresh verifier is used for a mandatory check when possible. If no separate agent is available, run the strongest deterministic checks, record the result as `not_independent`, and do not call it verified by an independent agent. Mandatory checks then wait for an independent verifier.

## 2. Alternate route

Choose a route that differs from the producer's in **method or evidence**, not just in who repeats the same steps. Rerunning the producer's exact test script is still useful as a regression check, but it does not count as an alternate route. If the neutral method label is unavailable, the verifier starts with runtime behavior or another route unlikely to repeat a documentation or code read, then records what it used.

| Domain | Producer route | Alternate objective route |
|---|---|---|
| Programming and gameplay (D05–D06) | Reading the code or diff | Run the build in a playtest or write an automated test from the acceptance criteria: press jump just after leaving a ledge and measure whether coyote time still allows the jump. Reverse the routes if the producer only playtested. |
| Math, physics and economy (D06) | Trusting the formula or the producer's calculation | Recompute from first principles with a separate script and check units: derive jump height from `h = v² / (2g)` in studs or metres per second, or confirm every earned and spent coin satisfies `opening + inflows - outflows = ending`. |
| APIs, tools and resources (D04, D17) | Reading a forum answer, tutorial or other source the producer cited | Read the official engine documentation for the actual engine version, or inspect the pinned library source and its license file directly. |
| Procedural generation, physics and netcode (D07, D12) | A live run | Replay a recorded input sequence or a deterministic seed in a clean session and compare the resulting level, positions or save state. Also compare with a fresh live run when the producer used a replay. |
| Art, animation, characters, UI and audio (D08–D11) | Inspecting the scene tree or serialized scene | Capture a rendered screenshot or video frames chosen by the verifier: a shop button present in the scene tree may be hidden behind a phone notch. Reverse it by inspecting transforms, visibility and collision settings when the producer supplied a screenshot. For audio, compare a captured recording's waveform or loudness with the mixer settings. |
| Engine integration and multiplayer (D04, D12, D18) | One engine API path | Observe the same state through a different API: compare a Roblox touched-event result with a spatial query, a Unity `OnTriggerEnter` with a `Physics.OverlapBox` query, or a Godot collision signal with a physics raycast. Compare client-visible state with server state after reconnecting. Confirm API names against official docs for the engine version (Protocol 2). |
| Saves, input and edge cases (D11–D12) | A few example tests | Write a property or fuzz test against owned test data: save and load many generated inventories and check that the inventory is unchanged, currency never becomes negative, and a duplicated test receipt never grants a second reward. |
| Performance (D13) | Editor estimates or asset counts | Measure frame time and memory in an exported build on the target device or a headless benchmark, with the same scene. |
| Knowledge nodes, descriptions and other text claims (all domains) | One cited source | Find a second independent source, such as official docs plus a separate practitioner postmortem, or reproduce the behavior. A copy or summary of the same original source is not independent. |
| Compliance, safety, privacy and licensing (D15) | Reading the game code and the précis | Read the live official rules directly, then play the game as the target audience and inspect real behavior: open the chat, the shop and the privacy screen, and check what data the game actually sends in a private test. Only afterward compare with the précis. |
| Publishing and monetization (D16) | Reading purchase or reward code | Run sandbox or test purchases, including a retry of the same receipt, and recompute the granted items, prices and displayed odds from the saved state. Use the platform's built-in test and review tools where they exist. |
| VR and mobile (D18) | Desktop or editor emulation | Play on the target device where available, or use a different emulated screen size or tracking mode, and compare recorded device metrics. |

If no alternate route exists or the only alternate route is unavailable, the verifier **says so explicitly**, explains why, and uses the strongest available check. It marks that limitation in the record instead of presenting the check as cross-verified.

## 3. Reconciliation and feedback

1. **Record first.** The verifier writes its own findings before seeing anything hidden. Do not edit the artifact during the check.
2. **Then compare.** The coordinator reveals both sets of findings. If the routes disagree, record both views with their evidence and methods; do not reduce the result to a single pass or fail. Look for the condition that explains the difference (engine version, device, frame rate, seed, timing, units, a wrong test, or a wrong assumption). Use one targeted additional check if it is needed to decide.
3. **Fix using both routes.** The fix states what the producer's route showed, what the verifier's route showed, and how both shaped the change. Even when both routes agree, keep any useful observation.
4. **Recheck the fix.** Confirm the corrected artifact against both the original check and the alternate check. A corrected mandatory item gets a fresh blinded check before release.
5. **Leave scar tissue.** Every confirmed failure becomes a permanent regression test or static check (Protocol 9), shown to fail on the faulty version and pass on the fixed one. Record it in `docs/garden-log.md`.
6. **Improve the knowledge.** Add the verified insight to the relevant node's `challenge.micro_insights`, or as a new version of its `core_insight` with `scripts/insight_feedback.py`. For a derived node, record it in the `insight_trace` (in the relevant hop or in `final.verification`) while keeping earlier evidence, and rate traces through Protocol 21. Share only anonymized findings under the creator's existing opt-in.

An unresolved disagreement is recorded as `disputed`. It blocks publishing, compliance approval or monetization if it affects that gate. An idea that remains unproven without being disproved stays `consider_but_test`, with a test that could settle it.

Example: the producer's code review says a platformer jump reaches 12 studs. The verifier's runtime measurement shows 9 studs at low frame rates. The fix keeps the producer's correct takeoff velocity, moves jump integration into the fixed physics step as the runtime result suggested, and adds a regression test that measures the jump at several frame rates.

### Record

Save a short record in the project's local notes (for example `.grok-bot-local/verification/`). Keep confidential project details out of public contributions.

```markdown
- Artifact version:
- Blinding: <blind | partially_blind | not_independent> and any exposure
- Producer route (filled in after the verifier records its findings): method, observation, evidence
- Verifier route: method, observation, evidence
- If no alternate route: why none was available and which strongest check was used
- Outcome: <agree | fixed | disputed | unverified> ; for each disagreement, both views
- Fix: change and what each route contributed
- Regression test: test or check name
- Knowledge update: node or trace updated
```

## 4. Budget by risk and usage headroom

Use the same headroom snapshot as [Protocol 22](../textbook/APPROACH_COMPARISON.md#6-usage-aware-budget-governor). Without a snapshot, use the moderate column. The sampling rates below are starting defaults and may be adjusted as results come in.

| Risk | Plentiful | Moderate or unknown | Tight | Opt-out |
|---|---|---|---|---|
| **Mandatory:** before every publish or public update; every compliance check; every purchase, reward or other monetization change; player safety and privacy | Always: one blinded verifier with up to 2 alternate routes | Always: one blinded verifier with 1 alternate route | Always: one minimal blinded verifier with 1 alternate route, reusing automated checks | Always: one minimal blinded verifier with 1 alternate route |
| **Higher-risk, reversible:** saves, replication, core mechanics, derived nodes before wider use | Every change, 1 alternate route | 1 in 2 changes | 1 in 5 changes | 1 in 10 changes, or batch until the next mandatory check |
| **Routine:** small, reversible edits, cosmetic changes, ordinary docs | 1 in 5 changes | 1 in 10 changes | 1 in 20 changes | No extra sampled agent checks; keep automated self-checks |

- Combine publishing, compliance and monetization into **one** blinded pre-release review of the same artifact version instead of starting three separate reviews.
- Choose routine samples randomly or by hashing the change identifier, **before** seeing the producer's result. If a sample finds a failure, check more changes of the same kind.
- Low headroom or opting out of Protocol 22 comparison trials reduces depth and sampling only. It never turns a mandatory check into a pass. If even the minimal mandatory check cannot run, hold the release and tell the creator plainly.
- The weekly limits on Protocol 22 comparison trials govern optional experiments; they do not cancel mandatory verification.

## 5. Where it applies

- **Compliance:** [Protocol 26](../textbook/platform-rules/README.md) and its [compliance report](../textbook/platform-rules/COMPLIANCE_REPORT_TEMPLATE.md).
- **Trials:** [Protocol 22](../textbook/APPROACH_COMPARISON.md) blind judging and the hard correctness gate.
- **Traces:** [Protocol 25](nearby-solution-reasoning.md) derived nodes and insight traces.
- **Field reports:** [Protocol 21](../textbook/RESOURCE_BENCHMARKS.md).
- **Build and review loops:** [getting-started skill](../skills/gamer-getting-started/SKILL.md), [engine playbooks](../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#66-independent-review), and [review routing](../textbook/PRN_REVIEW_ROUTING.md).
