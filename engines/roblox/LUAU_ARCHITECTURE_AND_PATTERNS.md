# Roblox Luau Architecture & Production Starter Patterns

> **Audience:** Your Game-Building Grok Bot (and users who opt into Level 3 technical detail).  
> **Standard:** Every script uses `--!strict`, passes `stylua --check`, `selene`, and `luau-analyze`, and separates pure logic from Roblox engine bindings so core math and economy rules run headlessly in **Lune** without opening Studio.

---

## 1. Standard Rojo Project Layout & Strict Module Boundaries

Use this exact layout (paired with [templates/default.project.json](templates/default.project.json) and [templates/rokit.toml](templates/rokit.toml)):

```text
my-roblox-game/
├── default.project.json
├── rokit.toml
├── selene.toml
├── stylua.toml
├── scripts/
│   └── build.sh
├── src/
│   ├── shared/                 # ReplicatedStorage.Shared (PURE Luau where possible)
│   │   ├── Config.luau         # Immutable constants, prices, tuning parameters
│   │   ├── EconomyMath.luau    # Pure integer math & reward rolls (Lune-testable!)
│   │   ├── Types.luau          # Shared strict Luau types
│   │   └── Remotes.luau        # RemoteEvent / Blink / ByteNet definitions
│   ├── server/                 # ServerScriptService.Server (Authoritative truth)
│   │   ├── init.server.luau    # Single entry point; wires services in deterministic order
│   │   ├── Validation.luau     # Rate limiting, type/NaN/distance guards
│   │   ├── DataService.luau    # ProfileStore + ProcessReceipt double-entry ledger
│   │   └── GameplayService.luau
│   └── client/                 # StarterPlayerScripts.Client (Presentation & input only)
│       ├── init.client.luau    # Single entry point
│       ├── InputController.luau# Input Action System (IAS) cross-platform bindings
│       ├── FtueController.luau # First-60-seconds onboarding state machine + beam
│       └── HudController.luau  # Mobile-first UI (>= 48 px touch targets, safe insets)
└── tests/
    ├── run_tests.luau          # Headless Lune unit tests
    ├── run.luau                # Tier 0 runner: boot-integrity + economy gates
    ├── test_boot_integrity.luau# Tier 0 Boot-Integrity Gate (5 boot invariants)
    └── economy_sim.luau        # 1,000-seed deterministic Monte Carlo balance gate
```

### Dependency Direction Rules (Never Violate)
1. `src/shared/` **never** imports `src/server/` or `src/client/`. Pure modules in `src/shared/` avoid `game:GetService(...)` at module load so **Lune** can `require()` them directly in headless CI.
2. `src/server/` owns **all authoritative state** (currency, inventory, cooldowns, positions, damage, quest completion).
3. `src/client/` sends **intent only** (e.g., `RequestBuyItem(itemId)`), never outcomes (never `SetCoins(99999)`).

---

## 2. Server-Authoritative Remote Validation Pattern

Every `RemoteEvent` or `Blink`/`ByteNet` packet handler MUST validate four layers in order: **rate limit -> strict types -> finite-number/bounds check -> world distance & game-state check**.

```luau
--!strict
-- src/server/Validation.luau

export type RateLimiter = {
	Allow: (self: RateLimiter, player: Player, cost: number?) -> boolean,
	Cleanup: (self: RateLimiter, player: Player) -> (),
}

type Bucket = {
	tokens: number,
	lastRefill: number,
}

local Validation = {}

--- Creates a per-player token-bucket rate limiter (burst capacity + refill/sec).
function Validation.createRateLimiter(capacity: number, refillPerSec: number): RateLimiter
	local buckets: { [Player]: Bucket } = {}

	local limiter = {} :: any

	function limiter:Allow(player: Player, cost: number?): boolean
		local spend = cost or 1
		local now = os.clock()
		local bucket = buckets[player]
		if not bucket then
			bucket = { tokens = capacity, lastRefill = now }
			buckets[player] = bucket
		end

		local elapsed = math.max(0, now - bucket.lastRefill)
		bucket.tokens = math.min(capacity, bucket.tokens + elapsed * refillPerSec)
		bucket.lastRefill = now

		if bucket.tokens < spend then
			return false
		end
		bucket.tokens -= spend
		return true
	end

	function limiter:Cleanup(player: Player)
		buckets[player] = nil
	end

	return limiter :: RateLimiter
end

--- Guards against NaN (n ~= n), +/- math.huge, non-numbers, and out-of-range values.
function Validation.isFiniteIntegerInRange(value: unknown, minVal: number, maxVal: number): boolean
	if typeof(value) ~= "number" then
		return false
	end
	local n = value :: number
	if n ~= n or math.abs(n) == math.huge then
		return false
	end
	if math.floor(n) ~= n then
		return false
	end
	return n >= minVal and n <= maxVal
end

--- Guards against malformed strings or oversized payloads.
function Validation.isSafeIdString(value: unknown, maxLen: number): boolean
	if typeof(value) ~= "string" then
		return false
	end
	local s = value :: string
	return #s >= 1 and #s <= maxLen and string.match(s, "^[%w_%-]+$") ~= nil
end

--- Verifies the player's server-side HumanoidRootPart is within maxStuds of targetPos.
function Validation.isWithinDistance(player: Player, targetPos: Vector3, maxStuds: number): boolean
	local character = player.Character
	if not character then
		return false
	end
	local hrp = character:FindFirstChild("HumanoidRootPart")
	if not hrp or not hrp:IsA("BasePart") then
		return false
	end
	return (hrp.Position - targetPos).Magnitude <= maxStuds
end

return Validation
```

**Usage in a server handler:**
```luau
--!strict
local buyLimiter = Validation.createRateLimiter(5, 2) -- max 5 burst, 2/sec sustained

buyRemote.OnServerEvent:Connect(function(player: Player, itemId: unknown, qty: unknown)
	if not buyLimiter:Allow(player) then
		return
	end
	if not Validation.isSafeIdString(itemId, 32) then
		return
	end
	if not Validation.isFiniteIntegerInRange(qty, 1, 99) then
		return
	end
	if not Validation.isWithinDistance(player, shopCounter.Position, 16) then
		return
	end
	-- Proceed with server-side price lookup and integer currency deduction
end)
```

---

## 3. `ProfileStore` + `MarketplaceService.ProcessReceipt` Double-Entry Economy Ledger

Follows **Protocol 3** (integer currency, session locking, schema `Reconcile()`, `PurchaseId` idempotency, append-only transaction log, and GDPR erasure hook).

```luau
--!strict
-- src/server/DataService.luau
local Players = game:GetService("Players")
local MarketplaceService = game:GetService("MarketplaceService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local ProfileStore = require(ReplicatedStorage.Packages.ProfileStore)

export type LedgerEntry = {
	ts: number,
	kind: string,         -- "REWARD" | "SHOP_BUY" | "DEV_PRODUCT"
	delta: number,        -- Exact signed integer
	balanceAfter: number, -- Running reconciled balance
	refId: string,        -- PurchaseId or deterministic event key
}

export type PlayerData = {
	Coins: number,
	Gems: number,
	ProcessedReceipts: { [string]: boolean },
	Ledger: { LedgerEntry },
	FtueStep: number,
}

local PROFILE_TEMPLATE: PlayerData = {
	Coins = 0,
	Gems = 0,
	ProcessedReceipts = {},
	Ledger = {},
	FtueStep = 0,
}

-- ProductId -> exact integer Gem grant (server-only source of truth)
local PRODUCT_GRANTS: { [number]: number } = {
	-- [123456789] = 500,
}

local MAX_LEDGER_ENTRIES = 200
local PlayerStore = ProfileStore.New("PlayerData_v1", PROFILE_TEMPLATE)
local ActiveProfiles: { [Player]: any } = {}

local DataService = {}

local function appendLedger(data: PlayerData, kind: string, delta: number, refId: string)
	data.Gems += delta
	table.insert(data.Ledger, {
		ts = os.time(),
		kind = kind,
		delta = delta,
		balanceAfter = data.Gems,
		refId = refId,
	})
	if #data.Ledger > MAX_LEDGER_ENTRIES then
		table.remove(data.Ledger, 1)
	end
end

function DataService.GetProfile(player: Player): any?
	return ActiveProfiles[player]
end

local function onPlayerAdded(player: Player)
	local profile = PlayerStore:StartSessionAsync("Player_" .. tostring(player.UserId), {
		Cancel = function()
			return player.Parent ~= Players
		end,
	})

	if profile == nil then
		player:Kick("Unable to load your save safely. Please rejoin.")
		return
	end

	profile:AddUserId(player.UserId) -- GDPR compliance tagging
	profile:Reconcile()              -- Fill any new schema fields safely

	profile.OnSessionEnd:Connect(function()
		ActiveProfiles[player] = nil
		if player.Parent == Players then
			player:Kick("Save session ended on another server. Please rejoin.")
		end
	end)

	if player.Parent == Players then
		ActiveProfiles[player] = profile
	else
		profile:EndSession()
	end
end

local function onPlayerRemoving(player: Player)
	local profile = ActiveProfiles[player]
	if profile ~= nil then
		profile:EndSession()
		ActiveProfiles[player] = nil
	end
end

--- GDPR Right-to-Erasure helper (call from an Open Cloud / admin erasure handler)
function DataService.EraseUserAsync(userId: number): boolean
	local ok = pcall(function()
		PlayerStore:RemoveAsync("Player_" .. tostring(userId))
	end)
	return ok
end

--- Double-entry idempotent ProcessReceipt handler
MarketplaceService.ProcessReceipt = function(receiptInfo): Enum.ProductPurchaseDecision
	local player = Players:GetPlayerByUserId(receiptInfo.PlayerId)
	if not player then
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end

	local profile = ActiveProfiles[player]
	if not profile or not profile:IsActive() then
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end

	local data: PlayerData = profile.Data
	local purchaseId = tostring(receiptInfo.PurchaseId)

	-- Idempotency check: already granted in this or a prior session
	if data.ProcessedReceipts[purchaseId] then
		return Enum.ProductPurchaseDecision.PurchaseGranted
	end

	local grantAmount = PRODUCT_GRANTS[receiptInfo.ProductId]
	if not grantAmount then
		warn("Unknown ProductId in ProcessReceipt:", receiptInfo.ProductId)
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end

	-- Apply mutation + idempotency key atomically before saving
	data.ProcessedReceipts[purchaseId] = true
	appendLedger(data, "DEV_PRODUCT", grantAmount, purchaseId)

	-- Never return PurchaseGranted until the save is confirmed
	local saveOk = pcall(function()
		profile:Save()
	end)
	if not saveOk then
		-- Roll back in-memory state if save failed so Roblox retries cleanly
		data.ProcessedReceipts[purchaseId] = nil
		appendLedger(data, "ROLLBACK", -grantAmount, purchaseId)
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end

	return Enum.ProductPurchaseDecision.PurchaseGranted
end

function DataService.Start()
	for _, player in ipairs(Players:GetPlayers()) do
		task.spawn(onPlayerAdded, player)
	end
	Players.PlayerAdded:Connect(onPlayerAdded)
	Players.PlayerRemoving:Connect(onPlayerRemoving)
end

return DataService
```

---

## 4. Input Action System (IAS) Cross-Platform Controller Pattern

Use Roblox's **Input Action System (IAS)** instead of legacy `UserInputService` key-by-key branching so PC, mobile touch buttons, and console gamepads stay unified and accessible.

```luau
--!strict
-- src/client/InputController.luau
local Players = game:GetService("Players")

export type ActionCallback = (isPressed: boolean) -> ()

local InputController = {}

--- Creates a mobile-safe touch button (>= 48 px, inside CoreUISafeInsets) bound to an InputAction.
local function createMobileTouchButton(parent: ScreenGui, label: string, position: UDim2): TextButton
	local button = Instance.new("TextButton")
	button.Name = label .. "TouchButton"
	button.Text = label
	button.Size = UDim2.fromOffset(64, 64) -- >= 48 px mobile touch target
	button.Position = position
	button.AnchorPoint = Vector2.new(1, 1)
	button.BackgroundColor3 = Color3.fromRGB(30, 136, 229)
	button.TextColor3 = Color3.fromRGB(255, 255, 255)
	button.TextScaled = true
	button.Parent = parent

	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0.5, 0)
	corner.Parent = button

	return button
end

function InputController.BindGameplayActions(onInteract: ActionCallback, onSprint: ActionCallback)
	local player = Players.LocalPlayer
	local playerGui = player:WaitForChild("PlayerGui")

	local context = Instance.new("InputContext")
	context.Name = "GameplayContext"
	context.Enabled = true
	context.Parent = playerGui

	local touchGui = Instance.new("ScreenGui")
	touchGui.Name = "TouchActionHud"
	touchGui.ScreenInsets = Enum.ScreenInsets.CoreUISafeInsets
	touchGui.ResetOnSpawn = false
	touchGui.Parent = playerGui

	-- 1) Interact action: Keyboard E + Gamepad X + Mobile Touch Button
	local interactAction = Instance.new("InputAction")
	interactAction.Name = "Interact"
	interactAction.Type = Enum.InputActionType.Bool
	interactAction.Parent = context

	local interactKey = Instance.new("InputBinding")
	interactKey.KeyCode = Enum.KeyCode.E
	interactKey.Parent = interactAction

	local interactPad = Instance.new("InputBinding")
	interactPad.KeyCode = Enum.KeyCode.ButtonX
	interactPad.Parent = interactAction

	local interactTouch = Instance.new("InputBinding")
	interactTouch.UIButton = createMobileTouchButton(touchGui, "USE", UDim2.new(1, -24, 1, -110))
	interactTouch.Parent = interactAction

	interactAction.StateChanged:Connect(function(state: boolean)
		onInteract(state)
	end)

	-- 2) Sprint action: LeftShift + Gamepad L3 + Mobile Touch Button
	local sprintAction = Instance.new("InputAction")
	sprintAction.Name = "Sprint"
	sprintAction.Type = Enum.InputActionType.Bool
	sprintAction.Parent = context

	local sprintKey = Instance.new("InputBinding")
	sprintKey.KeyCode = Enum.KeyCode.LeftShift
	sprintKey.Parent = sprintAction

	local sprintPad = Instance.new("InputBinding")
	sprintPad.KeyCode = Enum.KeyCode.ButtonL3
	sprintPad.Parent = sprintAction

	local sprintTouch = Instance.new("InputBinding")
	sprintTouch.UIButton = createMobileTouchButton(touchGui, "RUN", UDim2.new(1, -104, 1, -110))
	sprintTouch.Parent = sprintAction

	sprintAction.StateChanged:Connect(function(state: boolean)
		onSprint(state)
	end)

	return context
end

return InputController
```

---

## 5. First-60-Seconds FTUE & Onboarding State Machine Pattern

A new player must understand **where to go in < 5 seconds** and earn their **first concrete reward in < 30 seconds**. Instrument every step with `AnalyticsService:LogOnboardingFunnelStepEvent`.

```luau
--!strict
-- src/client/FtueController.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

export type FtueState = "Spawned" | "FollowBeam" | "FirstAction" | "FirstReward" | "FreePlay"

local STEP_INDEX: { [FtueState]: number } = {
	Spawned = 1,
	FollowBeam = 2,
	FirstAction = 3,
	FirstReward = 4,
	FreePlay = 5,
}

local FtueController = {}
local currentState: FtueState = "Spawned"
local activeBeam: Beam? = nil

--- Attaches a bright directional Beam from the player's torso to the first objective.
local function showGuidanceBeam(targetAttachment: Attachment)
	local player = Players.LocalPlayer
	local character = player.Character or player.CharacterAdded:Wait()
	local hrp = character:WaitForChild("HumanoidRootPart") :: BasePart

	local startAtt = hrp:FindFirstChild("FtueStartAttachment") :: Attachment?
	if not startAtt then
		startAtt = Instance.new("Attachment")
		startAtt.Name = "FtueStartAttachment"
		startAtt.Parent = hrp
	end

	if activeBeam then
		activeBeam:Destroy()
	end

	local beam = Instance.new("Beam")
	beam.Name = "FtueGuideBeam"
	beam.Attachment0 = startAtt
	beam.Attachment1 = targetAttachment
	beam.Width0 = 0.6
	beam.Width1 = 0.6
	beam.FaceCamera = true
	beam.Color = ColorSequence.new(Color3.fromRGB(255, 224, 71))
	beam.TextureSpeed = 2.0
	beam.Parent = hrp
	activeBeam = beam
end

local function clearGuidanceBeam()
	if activeBeam then
		activeBeam:Destroy()
		activeBeam = nil
	end
end

--- Transitions state deterministically and notifies server to log AnalyticsService funnel step.
function FtueController.Advance(nextState: FtueState, objectiveAttachment: Attachment?)
	if STEP_INDEX[nextState] <= STEP_INDEX[currentState] then
		return -- Enforce monotonic progression
	end
	currentState = nextState

	-- Server calls AnalyticsService:LogOnboardingFunnelStepEvent(player, step, name)
	local ftueRemote = ReplicatedStorage.Shared:FindFirstChild("FtueStepRemote")
	if ftueRemote and ftueRemote:IsA("RemoteEvent") then
		ftueRemote:FireServer(STEP_INDEX[nextState], nextState)
	end

	if nextState == "FollowBeam" and objectiveAttachment then
		showGuidanceBeam(objectiveAttachment)
	elseif nextState == "FirstReward" or nextState == "FreePlay" then
		clearGuidanceBeam()
	end
end

return FtueController
```

**Server-side Analytics hook (authoritative):**
```luau
--!strict
local AnalyticsService = game:GetService("AnalyticsService")

ftueStepRemote.OnServerEvent:Connect(function(player: Player, stepNum: unknown, stepName: unknown)
	if not Validation.isFiniteIntegerInRange(stepNum, 1, 5) then
		return
	end
	if not Validation.isSafeIdString(stepName, 24) then
		return
	end
	AnalyticsService:LogOnboardingFunnelStepEvent(player, stepNum :: number, stepName :: string)
end)
```

---

## 6. Headless Lune Economy Sim & Playtest Legibility Audit Checklist

### A. 1,000-Seed Deterministic Economy Simulation (`templates/tests/economy_sim.luau`)
Copy [templates/tests/economy_sim.luau](templates/tests/economy_sim.luau) into your project's `tests/` folder and run:

```bash
lune run tests/economy_sim.luau
```

What it enforces automatically (zero mental math — Protocol 1 & Protocol 3):
- **Loot/reward probability sum:** Exact `10,000` basis points (`100.00%`).
- **Double-entry reconciliation:** `opening + total_inflows - total_outflows == ending` on all 1,000 seeds.
- **Balanced progression band:** Average player reaches first milestone in the target window (e.g., 75%–90% completion rate) while a naive/idle strategy stays `< 20%`.

### B. Automated Playtest & Legibility Geometry Audit Checklist (Protocol 5 + Protocol 6)
Before handing any `.rbxl` build to a human playtester, verify every item in code (via Lune / Studio MCP) and visually at spawn:

| # | Gate Check | Deterministic Formula / Pass Criterion |
|---|---|---|
| 1 | **Signage Facing Spawn** | Compute `dot = signPart.CFrame.LookVector:Dot((spawnPos - signPart.Position).Unit)`. Must be `> 0.5` (sign front faces the approaching player, never backward). |
| 2 | **Spawn-to-Objective Sightline** | Raycast from `spawnPos + Vector3.new(0, 5, 0)` toward `firstObjectivePos`. Must hit the objective (or unobstructed air) within `< 80` studs — zero walls or pillars blocking the first-5-second view. |
| 3 | **Mobile UI & Text Legibility** | All primary action buttons `>= 48 x 48 px`, inside `Enum.ScreenInsets.CoreUISafeInsets`, with contrast ratio `>= 4.5:1`. |
| 4 | **NPC Walk Animation vs. Sliding** | Every moving NPC has an `Animator` under `Humanoid`, an uploaded walk `AnimationId` (not `rbxassetid://0`), and `walkTrack.IsPlaying == true` whenever `hrp.AssemblyLinearVelocity.Magnitude > 1.0`. |
| 5 | **Asset Upload-Status Check** | Zero occurrences of `rbxassetid://0` or local unuploaded `.glb`/`.fbx`/`.wav` paths anywhere in `src/` or the built `.rbxl`. |
| 6 | **First-60-Second Reward** | Timed walkthrough confirms a brand-new player reaches their first concrete reward (coins, unlock, or chime + VFX) in `<= 30` seconds. |

---

## 7. Mandatory Tier 0 Boot-Integrity Gate

> **Verified live in Roblox playtesting, December 27, 2026.** Template: [templates/tests/test_boot_integrity.luau](templates/tests/test_boot_integrity.luau), wired into [templates/tests/run.luau](templates/tests/run.luau) and [templates/scripts/build.sh](templates/scripts/build.sh).

### Why it is mandatory
A live bug showed how one boot failure hides everything else: a **circular `require`** between two services (`RoundService` <-> `VictoryFinaleService`) killed the server `Main` script **before** the `Remotes` were created. Every client HUD script then waited forever on a remote that never appeared, and track start-pad `SpawnLocation`s stranded players out on the track. Lint and type checks do not catch this, so the Boot-Integrity Gate runs first, as **Tier 0**.

### The 5 Tier 0 boot invariants
| # | Invariant | How the template checks it |
|---|---|---|
| (a) | **Zero circular `require` loops** across Luau modules. | Builds the `require` graph from `src/` (Rojo `script.Parent` paths and relative string paths) and fails on any cycle, printing the loop. |
| (b) | **100% of waited-on remote names exist in `Remotes.luau`.** | Finds `Remotes:WaitForChild("Name")` (and `WaitForChild("Remotes"):WaitForChild("Name")`) and fails if `Name` is not declared in `Remotes.luau`. |
| (c) | **`SpawnLocation`s exist only in the Lobby** (never stranded on active tracks/arenas). | Opens the built `.rbxl` with Lune and fails on any `SpawnLocation` without a `Lobby` ancestor (rename with `--lobby=Name`). |
| (d) | **`Main` Script / LocalScript are enabled** in the built `.rbxl`. | Fails if the server or client entry script (named `Main`, or `Server` / `Client` in the Rojo template) is missing or `Disabled`. |
| (e) | **Isolated `pcall` startup with the HUD initialized first.** | Fails if a `*.server.luau` / `*.client.luau` entry has no `pcall`/`xpcall`, or if the client entry starts another controller before the HUD. |

### Run it
```bash
rojo build default.project.json -o build.rbxl
lune run tests/test_boot_integrity.luau -- . build.rbxl
```
With no arguments, the script runs its own self-test: a healthy sample project must pass, and one broken sample per invariant must fail. Without a `.rbxl`, checks (c) and (d) are skipped, so always pass the built place.

### Recommended startup shape
```luau
--!strict
-- src/client/init.client.luau
local HudController = require(script.Parent.HudController)

local hudOk, hudErr = pcall(HudController.Init) -- HUD first, so players always see status
if not hudOk then
	warn("[Boot] HUD failed:", hudErr)
end

local ok, err = pcall(function()
	-- start the other controllers here
end)
if not ok then
	warn("[Boot] Client startup failed:", err)
end
```

Break require cycles by moving the shared piece into a third module (for example `RoundState.luau`) that both services require.

## Wave 2 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` or `failure_mode` node in `ontology/shards/`.

#### Roblox player data loss or item duplication across server hops and shutdown (`ch_roblox_session_lock_shutdown`)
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

#### RemoteEvent payloads that bypass checks with NaN, spoofed tables, or spam (`ch_roblox_remote_nan_payload`)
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

#### StreamingEnabled client scripts that index nil or hang on WaitForChild (`ch_roblox_streaming_waitforchild`)
- **Symptom:** Client errors such as attempt to index nil, or a loading screen that never dismisses, especially away from spawn.
- **Fix:** Use WaitForChild with a timeout when the instance is required, FindFirstChild when it is optional, Atomic models when descendants must arrive together, and PersistentLoaded before touching Persistent models. Do not block the loading screen on a spatial instance before the character exists.
- **Concrete settings & micro-insights:**
  - StreamingEnabled is on by default for new places and cannot be changed from a script. Only Workspace descendants stream; ReplicatedStorage and ReplicatedFirst do not.
  - WaitForChild without a timeout prints an infinite-yield warning after 5 seconds and can yield forever if the instance never streams in. Pass a timeout and handle nil.
  - CharacterAdded can fire before the character's descendants have replicated under streaming, so character.Humanoid can be nil.
  - A RemoteEvent and the instance it refers to travel independently. The event can arrive before the part exists, or the part may never stream to that client. RequestStreamAroundAsync before the teleport makes the minimum radius likely, not guaranteed.
  - Atomic models deliver their initial descendants with the model, but descendants added later still need WaitForChild. Persistent models arrive before Workspace.PersistentLoaded; wait for that event.
  - PersistentPerPlayer is Persistent only for players added with AddPersistentPlayer, and Atomic for everyone else. A Persistent child inside an Atomic or PersistentPerPlayer model makes the ancestor stay persistent. Staff confirmed this is by design.
  - Persistent models never stream out and permanently occupy memory. Use them rarely.
  - A streamed-out instance is parented to nil, not destroyed. Reading Position afterwards succeeds but returns the last replicated value, which can be arbitrarily stale. Test FindFirstAncestorWhichIsA("Workspace") before trusting client-side distance.
  - ChildAdded, ChildRemoved, and CollectionService added/removed signals also fire on stream in and stream out, so they are not proof of a real spawn or removal.
  - Cloning a map from ReplicatedStorage into Workspace and waiting for it on the client can hang the loading screen: before the character spawns there is no replication focus, so the spatial instance never streams in. AddReplicationFocus at the spawn, or dismiss loading after the character and nearby area are ready.
  - Recommended defaults: StreamingMinRadius 64, StreamingTargetRadius 1024, StreamingIntegrityMode PauseOutsideLoadedArea, StreamOutBehavior Opportunistic to reduce OOM risk. Target must stay larger than minimum or there is no buffer and network pauses increase.
  - Test with StreamingTargetRadius at its minimum of 64, and test edges and transitions, not only spawn.
- **Trade-off:** Atomic and Persistent models simplify client scripts but send more instances together and hold memory. Opportunistic stream-out saves memory but makes stale client references more common.
- **Sources:** [1](https://create.roblox.com/docs/workspace/streaming) [2](https://create.roblox.com/docs/workspace/streaming/techniques) [3](https://create.roblox.com/docs/reference/engine/classes/Instance/WaitForChild) [4](https://create.roblox.com/docs/workspace/streaming/index.md)

#### Cleanup tied to Destroying never runs when streaming parents an instance to nil (`ch_roblox_streamout_cleanup_leak`)
- **Symptom:** Client memory grows as the player moves through a streamed world, or effects stay bound to parts that streamed out.
- **Fix:** Treat stream-out as Parent becoming nil. Use Streamable, which observes Parent, or clean up from ancestry changes. Keep Destroying links for actual destruction only.
- **Concrete settings & micro-insights:**
  - When an instance streams out it is parented to nil so existing Luau references reconnect if it streams back. ChildRemoved fires on the parent, but the instance is not destroyed the way Destroy() destroys it.
  - Instance.Destroying fires when the instance or an ancestor is destroyed via Destroy(). It is not the stream-out signal.
  - Trove.AttachToInstance connects instance.Destroying and also errors if the instance is not currently a descendant of game, so it cannot be attached while the instance is streamed out.
  - Janitor.LinkToInstance likewise connects Destroying.
  - Streamable watches GetPropertyChangedSignal("Parent") and cleans the shown trove when Parent is nil, which matches stream-out.
  - Local-only property changes are lost if the instance streams out and back in. Client Destroy() on a server-owned object removes it locally, and it can stream in again with the server state.
  - A client-side clone from ReplicatedStorage into Workspace is not in the server replication pipeline and will not receive later server property updates.
- **Trade-off:** Parent-nil cleanup also runs if gameplay temporarily unparents an object, so temporary unparenting needs an explicit exception. Destroying-only cleanup is simpler but misses streaming.
- **Sources:** [1](https://create.roblox.com/docs/workspace/streaming) [2](https://github.com/Sleitnick/RbxUtil) [3](https://github.com/howmanysmall/Janitor)

#### Luau --!native and Parallel Luau that do not pay off or fail to compile (`ch_roblox_native_parallel_luau`)
- **Symptom:** Adding --!native or Actors does not speed the game up, increases server startup, or hits native code size limits.
- **Fix:** Mark hot numeric functions with @native, annotate Vector3 parameters, measure with the Script Profiler, and split parallel work across many Actors while keeping require and instance writes in the serial phase.
- **Concrete settings & micro-insights:**
  - Native code generation is supported for server-side scripts and for client-side scripts on Android. Do not assume desktop, iOS, or console clients run client scripts natively.
  - Putting --!native on every script increases startup compile time and memory, and there is a total native-code limit. After that limit, remaining code runs interpreted. Prefer @native on hot functions.
  - Native compilation assumes a + b is numeric and t.X is a table access. An unannotated Vector3 argument is assumed to be a table and gets extra checks. Annotate Vector3 parameters.
  - getfenv/setfenv, math library calls with non-numeric arguments, and wrongly typed arguments can deoptimize or fall back to interpretation. Breakpoints disable native execution for that function.
  - Limits: one code block over 64K instructions, one function over 32K internal blocks, or one script over 1 million instructions stops native compilation for that code. debug.dumpcodesize() in Server view reports native size against the limit.
  - Scripts under an Actor still run serially until task.desynchronize() or ConnectParallel. Scripts in the same Actor always run sequentially, so one Actor for all NPCs does not parallelize them.
  - require() cannot run in the desynchronized parallel phase. Require modules first in serial code.
  - For raycast validation, the docs suggest 64 or more Actors even on 4-core devices so work can balance, but not so many that the system becomes hard to maintain. Divide by logic units.
  - Parallel code generally cannot write the DataModel. Compute in parallel, then task.synchronize() before writing instances. WriteVoxels must run in the serial phase.
  - Long unyielding work can still lag even in parallel. API members with no thread-safety tag default to Unsafe.
- **Trade-off:** Native code and more Actors can raise throughput for numeric or embarrassingly parallel work, but they add memory, startup cost, and synchronization points that can erase the gain on small workloads.
- **Sources:** [1](https://create.roblox.com/docs/luau/native-code-gen) [2](https://create.roblox.com/docs/scripting/multithreading)

#### Roblox mobile out-of-memory crashes and draw-call overload (`ch_roblox_mobile_memory_oom`)
- **Symptom:** The game runs in Studio but low-end phones crash or hitch after joining, especially in cluttered areas.
- **Fix:** Test on a real baseline phone, watch Developer Console memory and Shift+F2 draw stats, enable streaming with opportunistic stream-out, reuse meshes and built-in materials, and keep heavy content out of ReplicatedStorage.
- **Concrete settings & micro-insights:**
  - Roblox's low-end example: if frame rate drops in a cluttered area, inspect Draw (scene) and consider staying below 1,000 draw calls and 1,000,000 triangles on that baseline device. Treat those as an example measurement, not a universal engine cap.
  - Studio's device emulator is useful for aspect ratio and controls, but Studio runs server and client together, so its memory use is significantly higher than a real client.
  - Roblox cannot use all device memory; the OS and other apps reserve some.
  - At the lowest graphics quality, draw distance is still at least 500 studs. Do not script visual changes from SavedQualityLevel; that fights automatic scaling.
  - At 60 FPS the frame budget is 16.67 ms. A 100 ms job every frame caps the game at 10 FPS. Running it once per second causes one 100 ms stutter. Split it into about 5 ms per frame so the result arrives over about 20 frames.
  - Do not store everything in ReplicatedStorage; the client loads that container. Use ServerStorage for server-only content.
  - Built-in materials use far less memory than custom textures. Texture memory depends on pixel count, not file size on disk. The importer does not deduplicate meshes.
  - The Performance dashboard needs at least 100 daily active users before client and server charts appear. Unexpected out-of-memory exits include low-memory warnings and are directionally accurate, not complete.
  - Server OOM snapshots are captured as JSON before shutdown. A crash within minutes of startup suggests an acute initialization spike, such as assets cloned into memory and never destroyed.
- **Trade-off:** Smaller streaming radii and opportunistic stream-out reduce OOM risk but increase pop-in and stale client references. Lower draw distance helps weak devices but hides distant detail.
- **Sources:** [1](https://create.roblox.com/docs/performance-optimization/design) [2](https://create.roblox.com/docs/studio/optimization/memory-usage) [3](https://create.roblox.com/docs/production/analytics/performance) [4](https://create.roblox.com/docs/production/analytics/crashes)

## Wave 37 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox numeric comparison of device trust levels rejects legitimate players with unknown trust](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_device_trust_numeric_comparison_rejects_unknown` ([D15 shard](../../ontology/shards/D15.jsonl)). List the allowed trust levels explicitly, including Unknown if the game accepts it. Reject players through the IntegrityService.EvaluatePlayerDeviceTrust callback rather than in Players.PlayerAdded, before the trust level is usually available. Self-check: Evaluate the access policy for every device trust level, including Unknown and Pending, and compare the results with the explicit allow list.
- **[Roblox device trust callback admits a player when slow operations time out](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_device_trust_callback_timeout_accepts_player` ([D15 shard](../../ontology/shards/D15.jsonl)). Keep data store reads and HTTP requests out of EvaluatePlayerDeviceTrust or minimize them, and enforce every trust-gated action on the server at the moment of the action. Self-check: Simulate a slow dependency in the policy callback and measure its duration, and call each gated server remote directly with a disallowed trust level.
- **[Roblox save data write fails or grows without limit when a remote stores client-supplied tables](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_datastore_invalid_client_strings_and_tables` ([D15 shard](../../ontology/shards/D15.jsonl)). Before saving, validate client data recursively: reject Instance values, cap string lengths, allow only known keys, reject invalid table indices, and check every string key and value with utf8.len(). Self-check: Send a test remote valid data and invalid payloads containing an Instance, an oversized string, an unexpected key and an invalid UTF-8 byte; assert that only the valid payload is saved.
- **[Roblox chat messages go to the wrong window or vanish when custom TextChannels share names](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_duplicate_textchannel_names_misroute_chat` ([D15 shard](../../ontology/shards/D15.jsonl)). Parent every TextChannel to TextChatService, give each one a unique name, and reuse an existing channel instead of creating another with the same name. Self-check: Scan all TextChannel instances after server startup and after rounds restart, asserting that each is a child of TextChatService and that all names are unique.

## Wave 38 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Local changes to Roblox parts disappear after the player walks away and comes back](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_roblox_streamed_out_instance_loses_local_property_changes` ([D07 shard](../../ontology/shards/D07.jsonl)). Keep client-only state in script data, and reapply it when the instance streams back in, for example by listening for the instance or using a persistent tag lookup. Put changes that everyone should see on the server. Self-check: In a streaming-enabled playtest, make a local change, move far enough for the area to stream out, return, and compare the property with the intended value.
- **[A Roblox NPC path computed while the character is falling starts in the wrong place](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_roblox_pathfinding_computed_while_character_falling` ([D07 shard](../../ontology/shards/D07.jsonl)). Wait until the humanoid is touching the ground before computing the path, as the official pathfinding example does. Self-check: Make an NPC jump and request paths during the jump and after landing, and log the first waypoint position.
- **[Roblox procedural terrain cannot be filled with custom terrain materials using the fill methods](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_roblox_terrain_fill_methods_write_only_default_materials` ([D07 shard](../../ontology/shards/D07.jsonl)). Write custom material slot indices with Terrain:WriteVoxelChannels on the SolidMaterialIndex channel, and read them back with ReadVoxelChannels. Enable custom terrain materials as required. Self-check: Generate a region with a custom material, read SolidMaterialIndex with ReadVoxelChannels, and compare with the intended slot.

## Wave 39 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A Roblox AlignPosition moves the wrong part, or the moved part also spins](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_alignposition_moves_only_attachment0` ([D06 shard](../../ontology/shards/D06.jsonl)). Put the part that should move on Attachment0, because by default AlignPosition applies force only to Attachment0 while Attachment1 stays unaffected. To apply equal and opposite force to both attachments, enable ReactionForceEnabled. If the moved part spins, the force is applied at Attachment0's location away from the center of mass; enable ApplyAtCenterOfMass to apply force at the center of mass. Self-check: In a test place, enable the constraint and log the positions and orientations of both parts over time.
- **[A Roblox camera or movement driven by InputAction.StateChanged stops updating while the stick is held steady](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_inputaction_analog_statechanged_fires_once` ([D06 shard](../../ontology/shards/D06.jsonl)). For continuous analog input, poll InputAction:GetState() every frame instead of relying on StateChanged, and multiply by delta time for frame-rate-independent motion. StateChanged fires whenever the state changes, except when the state attempts to transition to the same state, so a stick held still does not fire it again. Self-check: Hold a virtual thumbstick at a fixed angle for two seconds and measure camera rotation during the hold.

## Wave 40 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox join setup never runs in a solo Studio playtest, or skips players who joined before the script connected](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_playeradded_missed_for_players_already_present` ([D02 shard](../../ontology/shards/D02.jsonl)). Put the per-player setup in a function, connect it to Players.PlayerAdded, and then call it for every player already in Players:GetPlayers(). The creator documentation says PlayerAdded does not work as expected in solo playtest mode because the player is created before scripts run that connect to PlayerAdded, and recommends an onPlayerAdded function that also covers scripts added after a player enters. Make the setup idempotent so a player handled by both paths is not set up twice. Self-check: In Studio, start a solo playtest and assert that the per-player setup objects (for example the leaderstats folder) exist for the local player within a few seconds. Repeat with a server that already has players before the setup script is enabled, and assert each player is set up exactly once.
- **[Changing StarterPlayer.CharacterWalkSpeed or jump settings during play does not change the current character](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_starterplayer_defaults_apply_only_to_future_spawns` ([D02 shard](../../ontology/shards/D02.jsonl)). StarterPlayer character properties are starting values for characters that spawn later. The reference says changing CharacterWalkSpeed, CharacterJumpHeight or CharacterUseJumpPower does not change existing player characters and only takes effect when a player respawns. To change a living character, set Humanoid.WalkSpeed, Humanoid.JumpHeight or Humanoid.UseJumpPower on that character, and also set the StarterPlayer property if future spawns should keep the change. Defaults: CharacterWalkSpeed 16, CharacterJumpHeight 7.2, CharacterUseJumpPower true. Self-check: In a playtest, change StarterPlayer.CharacterWalkSpeed while a character is alive and read that character's Humanoid.WalkSpeed; then respawn and read it again. If the design expects an immediate change, assert the live Humanoid.WalkSpeed changed without a respawn.
- **[A Roblox death or retry flow never starts because Humanoid.Died does not fire](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_humanoid_died_not_fired_outside_workspace_or_dead_state_disabled` ([D02 shard](../../ontology/shards/D02.jsonl)). Check the two documented conditions. Humanoid.Died only fires if the Humanoid is a descendant of Workspace, and it does not fire if the Dead HumanoidStateType is disabled. Characters stored outside Workspace, such as NPC templates in ServerStorage, or characters removed from Workspace at death, will not raise Died. If the game disables the Dead state, detect death from Health instead, or keep Dead enabled. Connect Died again for each new character. Self-check: For each death path in a playtest (player death, NPC death, character destroyed or moved), record whether Died fired within one second of Health reaching 0. Also log Humanoid:GetStateEnabled(Enum.HumanoidStateType.Dead) and whether the Humanoid is a descendant of Workspace at that moment.
- **[Reloading a Roblox character with LoadCharacterAsync removes the player's tools and GUI](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_loadcharacterasync_clears_backpack_and_playergui` ([D02 shard](../../ontology/shards/D02.jsonl)). The Player:LoadCharacterAsync reference says the method creates a new character, removes the old one, and also clears the player's Backpack and PlayerGui. Save any tools, GUI state or runtime-created GUI that must survive, and restore or re-clone them after the reload, or avoid LoadCharacterAsync when only the character should change. Do not call LoadCharacterAsync again for the same player until that player's CharacterAppearanceLoaded event has fired. Self-check: Before and after a LoadCharacterAsync call in a playtest, list the children of the player's Backpack and PlayerGui. Assert that every tool and GUI the design says should survive is present afterwards, and that no second LoadCharacterAsync starts before CharacterAppearanceLoaded.
- **[Setting Players.RespawnTime does not change how long a Roblox retry takes](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_respawntime_ignored_when_characterautoloads_false` ([D02 shard](../../ontology/shards/D02.jsonl)). Players.RespawnTime controls the respawn delay only when Players.CharacterAutoLoads is true; it defaults to 5.0 seconds. If the game sets CharacterAutoLoads to false to control spawning itself, RespawnTime has no effect, and the game's own code decides when to call Player:LoadCharacterAsync(). When CharacterAutoLoads is true, set RespawnTime for the automatic delay. Self-check: In a playtest, kill the character and measure the time until the new character appears, with CharacterAutoLoads true and with it false. Assert the measured delay matches RespawnTime only when CharacterAutoLoads is true, and that the custom spawn path runs when it is false.
- **[Setting StarterPlayer.CharacterBreakJointsOnDeath has no effect on how Roblox characters die](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_breakjointsondeath_needs_avatarjointupgrade` ([D02 shard](../../ontology/shards/D02.jsonl)). The StarterPlayer.CharacterBreakJointsOnDeath reference says StarterPlayer.AvatarJointUpgrade must be enabled for this property to take effect. AvatarJointUpgrade is RobloxScriptSecurity (Studio Properties only, not readable or writable by normal scripts), so check it in Studio's Properties window under StarterPlayer before relying on CharacterBreakJointsOnDeath. For a single character, Humanoid.BreakJointsOnDeath controls whether that humanoid's joints break in the Dead state and defaults to true. Self-check: In Studio's Properties window under StarterPlayer, check AvatarJointUpgrade (RobloxScriptSecurity, not scriptable), set CharacterBreakJointsOnDeath, respawn, kill the character and observe whether joints break. Assert the observed behavior matches the property only when AvatarJointUpgrade is enabled, and otherwise set Humanoid.BreakJointsOnDeath directly.
- **[Roblox parts in non-colliding collision groups still fire Touched](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_collision_groups_do_not_block_touch_by_default` ([D06 shard](../../ontology/shards/D06.jsonl)). Workspace.TouchesUseCollisionGroups defaults to false and is NotScriptable (configure it in Studio's Properties window; scripts cannot toggle it at runtime). When it is enabled, parts in different groups set to not collide also ignore touch events, similar to how CanCollide is ignored. If collision groups should also suppress Touched, enable TouchesUseCollisionGroups in Studio, and retest existing touch triggers because their behavior can change. Self-check: Place parts from two non-colliding groups in overlap and count Touched events in two Studio test runs, with Workspace.TouchesUseCollisionGroups toggled off and on in Studio's Properties window (it is NotScriptable). Assert the counts match the intended trigger behavior.
- **[A Roblox model moved with Model:MoveTo ends up higher than intended or loses its rotation](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_model_moveto_lifts_over_obstacles_and_drops_rotation` ([D06 shard](../../ontology/shards/D06.jsonl)). Model:MoveTo moves the model to the position, but if obstructions such as Terrain or other parts are there, the model is moved vertically upward until nothing is in the way, and rotation is not preserved. Use PVInstance:PivotTo to place the model exactly, including inside obstructions, or TranslateBy or PivotTo when rotation must be kept. If PrimaryPart is not set, MoveTo uses a root part that is not deterministic, so set PrimaryPart. Self-check: Move a rotated model with MoveTo onto a spot containing another part and onto an empty spot. Compare the resulting position and rotation with the requested ones.
- **[A Roblox NPC does not move after a script sets Humanoid.WalkToPoint](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_walk_to_point_set_without_moveto` ([D06 shard](../../ontology/shards/D06.jsonl)). The Humanoid.WalkToPoint reference says setting WalkToPoint is not sufficient to make a humanoid start moving toward a point; call Humanoid:MoveTo() to initiate movement. MoveTo sets WalkToPoint and WalkToPart and starts the walk. Remember that a MoveTo walk times out after 8 seconds if the goal is not reached. Self-check: Set WalkToPoint alone and record the NPC position after two seconds; then call MoveTo with the same point and record again.
- **[A slowly moving Roblox part or mechanism stops before it reaches its target](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_slow_assembly_falls_asleep_and_stops` ([D06 shard](../../ontology/shards/D06.jsonl)). The sleep system stops simulating an assembly that is not moving or accelerating. An assembly counts as non-moving when its linear velocity is below 0.33 studs/s and its rotational velocity is below 0.42 studs/s, and it is accelerating only above the linear and rotational acceleration thresholds of 0.24 studs/s squared. If an assembly falls asleep when it should stay awake, the documentation says it is commonly because it is moving too slowly. Assemblies connected to actuated joints, such as a HingeConstraint motor or a non-rigid AlignPosition, use a stricter sleep velocity threshold so slow controlled motion can continue. Wake a sleeping assembly by changing a physics property, applying a non-zero impulse, or colliding with an assembly moving faster than 1 stud/s. Use the Awake parts visualization in Studio: awake parts are outlined red, sleep-checking parts orange, and sleeping parts are not outlined. Self-check: Drive the slow mechanism and enable the Awake parts visualization. Log the assembly velocity when it stops. Assert it reaches its target, and record whether it was outlined as sleeping when it stopped.
- **[A Roblox server script reads a camera position that never changes](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_server_script_reads_stationary_workspace_camera` ([D06 shard](../../ontology/shards/D06.jsonl)). The camera a player sees is controlled on that player's client. A server Script reads the server's Workspace camera, which nothing drives, so it stays stationary. Read the camera in a LocalScript, or send the needed camera data from the client to the server with a RemoteEvent, and validate it on the server if it affects gameplay. In Studio, the Current: Client / Server toggle shows which view is being inspected. Self-check: Print the camera position from a server Script and from a LocalScript while the player moves. Assert the client value changes and the server value does not.
- **[A Roblox marker placed over a 3D object is offset vertically from it](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_world_to_viewport_point_ignores_gui_inset` ([D06 shard](../../ontology/shards/D06.jsonl)). Camera:WorldToViewportPoint returns a position measured from the top-left corner of the viewport and does not account for the GUI inset. Camera:WorldToScreenPoint accounts for the GUI inset and returns a position in the same terms as GUI positions. Use WorldToScreenPoint to place GUI elements, unless the ScreenGui uses IgnoreGuiInset. Both methods return an onScreen boolean that is true when the point is within the screen bounds even if parts or terrain hide it, because neither performs raycasting. For cameras inside a ViewportFrame, WorldToViewportPoint returns X and Y in the range 0 to 1 rather than pixels. Self-check: Project a known world point with both methods and compare the marker position with the rendered object on screen, with the top bar visible.
- **[A Roblox click ray misses the object under the cursor, or a raycast from it stops after one stud](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_screen_point_to_ray_inset_and_unit_length` ([D06 shard](../../ontology/shards/D06.jsonl)). Camera:ScreenPointToRay accounts for the GUI inset, so its input starts at the top-left below the top bar. ViewportPointToRay uses device safe viewport coordinates and does not account for the CoreUISafeInsets inset. Match the method to the coordinate system of the input position. Both return a unit ray only one stud long; for a longer ray, build Ray.new(unitRay.Origin, unitRay.Direction * length), and for Workspace:Raycast pass Direction multiplied by the desired length. Both methods only work correctly for Workspace.CurrentCamera; cameras used in a ViewportFrame have an initial viewport size of (1, 1) and return an incorrect direction. Self-check: Click several objects near the top of the screen and far from the camera. Assert the hit object is the one under the cursor and that far objects can be hit.
- **[A Roblox tool's Equipped or Unequipped event never fires](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_tool_equipped_not_fired_without_handle` ([D06 shard](../../ontology/shards/D06.jsonl)). The Tool.Equipped and Tool.Unequipped references say these events do not fire when RequiresHandle is enabled and no handle is present. Either add a part named Handle, or set RequiresHandle to false for tools that should work without one. Separately, Tool.Activated does not fire if Ctrl is pressed during the click. Self-check: Equip and unequip each tool in a playtest and count Equipped and Unequipped events. Assert each fires once per equip and unequip.
- **[A Roblox character forced to sit without a seat falls over](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_humanoid_sit_without_seat_trips_character` ([D06 shard](../../ontology/shards/D06.jsonl)). The Humanoid.Sit reference says a humanoid forced into the sitting state that is not attached to a seat will trip over with no collision in its legs. A humanoid can leave the sitting state by jumping. Use a Seat or VehicleSeat if the character should stay seated, or use another state if the goal is only to stop movement. Humanoid.PlatformStand puts the humanoid in PlatformStanding, where it is free-falling and cannot move, and unlike sitting, jumping does not free it. Self-check: Set Sit true on a character away from any seat and observe whether it falls. Repeat on a Seat.

## Wave 41 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A Roblox constrained object responds late when it is connected to an anchored part](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_constraint_to_anchored_part_disables_local_simulation` ([D06 shard](../../ontology/shards/D06.jsonl)). For moving objects that players interact with closely, keep the assembly unanchored where the design allows, for example a vehicle suspension built entirely from unanchored parts. Where the object must stay anchored to the level, accept server simulation and test it with network latency. On the server, check the unanchored moving part's simulation owner with BasePart:GetNetworkOwner() (server-only; check BasePart:CanSetNetworkOwnership() first if a part may be anchored or welded to an anchored part). Self-check: Build two versions of the same constrained object, one attached to an anchored part and one unanchored, and log GetNetworkOwner() from a server script on the unanchored moving part while a client pushes each; repeat with the Studio network simulator.
- **[A Roblox spring stops dead when it reaches its length limit](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_spring_constraint_limits_stop_without_bounce` ([D06 shard](../../ontology/shards/D06.jsonl)). If the ends should bounce, combine the SpringConstraint with another constraint that provides restitution at the end of the range, such as a PrismaticConstraint or RopeConstraint. Otherwise tune SpringConstraint.Stiffness and SpringConstraint.FreeLength so normal motion stays inside the limits. Self-check: Stretch and compress the spring past both limits in a Studio test, record SpringConstraint.CurrentLength and the attached part's velocity, and check the length never leaves the allowed range.
- **[Roblox enemy characters do not jump over obstacles when AutoJumpEnabled is on](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_npc_autojump_does_not_work` ([D06 shard](../../ontology/shards/D06.jsonl)). Drive NPC jumps explicitly. Use PathfindingService with AgentCanJump enabled and set Humanoid.Jump to true when the NPC reaches a waypoint whose PathWaypoint.Action is Enum.PathWaypointAction.Jump, or raycast ahead and trigger a jump for custom movement. Self-check: Send a touch-controlled player and an NPC toward the same low obstacle with AutoJumpEnabled on both, then repeat with the NPC path follower handling jump waypoints.
- **[Roblox players start at a later checkpoint in a team-based obstacle course](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_team_checkpoint_autoassign_starts_players_later` ([D02 shard](../../ontology/shards/D02.jsonl)). Create the checkpoint teams manually and set Team.AutoAssignable to true only on the first checkpoint's team. Set AllowTeamChangeOnTouch on each checkpoint SpawnLocation and keep those spawn locations enabled. Self-check: Start a test with several new players and assert each receives the first team and spawns at the start; then move one player through each checkpoint and respawn after each.
- **[Roblox menu text stays untranslated because its localization table is in the wrong place](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_localization_table_outside_service_ignored` ([D02 shard](../../ontology/shards/D02.jsonl)). Parent shared tables to LocalizationService, or set GuiBase2d.RootLocalizationTable on the menu to the specific table. Enable AutoLocalize on that GUI object and its ancestors. For scripted text, wrap LocalizationService:GetTranslatorForPlayerAsync() in pcall because it can error. Self-check: Set the test locale to a supported language and open every menu; assert that each labeled text object shows a translated value from the table.
- **[Roblox VR controller vibration fails or is over almost instantly](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_haptic_custom_waveform_wrong_type_or_time_units` ([D02 shard](../../ontology/shards/D02.jsonl)). Set HapticEffect.Type to Enum.HapticEffectType.Custom before calling HapticEffect:SetWaveformKeys(). Build each FloatCurveKey with time in milliseconds and intensity from 0 to 1, then call HapticEffect:Play(). Provide a visual or audio cue as well for devices without haptics. Self-check: Create a custom effect, apply a waveform of a known duration, read it back with HapticEffect:GetWaveformKeys(), and assert the type and the last key's time.
- **[A Roblox VR camera behaves differently between players because each chooses a comfort setting](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_vr_third_person_follow_camera_is_user_setting` ([D02 shard](../../ontology/shards/D02.jsonl)). Read VRService.ThirdPersonFollowCamEnabled on the client and listen for its change to adapt camera-dependent gameplay. Design the game so both camera modes remain playable instead of trying to overwrite the user's comfort choice. Self-check: Run the scene with the follow-camera setting both on and off, toggle it during play, and assert that gameplay goals remain visible and no script error is logged.

## Wave 42 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox AudioEmitter is silent because its parent has no world position](../../textbook/domains/D10-vfx-audio-and-game-feel.md):** `ch_roblox_audioemitter_silent_when_parent_has_no_position` ([D10 shard](../../ontology/shards/D10.jsonl)). Parent the AudioEmitter to a BasePart, Model, Attachment or the Camera, or set AudioEmitter.PositionType to Enum.EmitterPositionType.Instance and point PositionInstance at an instance that has a position. Self-check: In a play test, scan AudioEmitter instances and flag any whose parent is not an Attachment, Camera or PVInstance while PositionType is not Enum.EmitterPositionType.Instance, and any with PositionType Instance whose PositionInstance is nil or has no world position.
- **[Roblox AudioListener hears nothing because its parent has no world position](../../textbook/domains/D10-vfx-audio-and-game-feel.md):** `ch_roblox_audiolistener_hears_nothing_when_parent_has_no_position` ([D10 shard](../../ontology/shards/D10.jsonl)). Parent the AudioListener to the Camera, a BasePart or an Attachment, or set AudioListener.PositionType to Enum.ListenerPositionType.Instance with a PositionInstance that has a position. Self-check: In a play test, check each AudioListener's parent class and, when PositionType is Enum.ListenerPositionType.Instance, its PositionInstance; move a known emitter close to the listener and read the output level.
- **[Roblox AudioAnalyzer always reads zero in a server script](../../textbook/domains/D10-vfx-audio-and-game-feel.md):** `ch_roblox_audioanalyzer_zero_on_server` ([D10 shard](../../ontology/shards/D10.jsonl)). Read the AudioAnalyzer from a client LocalScript, and if the server needs the result, send only the needed value to the server with a RemoteEvent after validating it there. Self-check: Run a test with a playing sound wired to an AudioAnalyzer; log the level from a server Script and from a client LocalScript.
- **[Roblox AudioPlayer with AutoPlay stays silent when it arrives by replication](../../textbook/domains/D10-vfx-audio-and-game-feel.md):** `ch_roblox_audioplayer_autoplay_skipped_for_replicated_players` ([D10 shard](../../ontology/shards/D10.jsonl)). Call AudioPlayer:Play() explicitly from the script that should start the sound instead of relying on AutoPlay for replicated players. Self-check: In a client/server play test, create an AudioPlayer with AutoPlay on the server at runtime and check on the client whether it is playing after it replicates.
- **[Roblox looped Sound set past its length does not wrap, and pausing keeps the old position](../../textbook/domains/D10-vfx-audio-and-game-feel.md):** `ch_roblox_sound_timeposition_past_length_does_not_wrap` ([D10 shard](../../ontology/shards/D10.jsonl)). To seek inside a loop, reduce the target modulo Sound.TimeLength before assigning TimePosition. To restart from the beginning, set TimePosition to 0 before setting Playing to true, or use Sound:Play() and Sound:Stop() as the game intends. Self-check: In a play test, set a looped Sound's TimePosition past TimeLength and read it back; pause a Sound mid-way, resume it, and check whether it starts at 0 when the design expects a restart.
- **[Roblox VehicleSeat does not drive wheels connected through a hinge](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_vehicleseat_ignores_hinge_connected_wheels` ([D06 shard](../../ontology/shards/D06.jsonl)). Connect driven wheels to the seat through rigid connections such as welds, or drive hinge-connected wheels with scripts that read the seat throttle and steer. Self-check: In a play test, sit in the seat, press throttle, and check wheel rotation; trace the joints between the seat and each motor.
- **[Roblox ControllerManager.ActiveController is set but the controller does not act](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_controllermanager_activecontroller_not_actually_active` ([D06 shard](../../ontology/shards/D06.jsonl)). Check why the controller cannot activate: make sure the controller is inside the character's WorldRoot and that a floor Part can be detected under a GroundController. Self-check: In a play test, log ActiveController and observe whether the character responds; remove the floor under a GroundController and confirm the character stops being controlled.
- **[Roblox ClimbController has no effect without a climb sensor detecting a surface](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_climbcontroller_needs_climb_sensor` ([D06 shard](../../ontology/shards/D06.jsonl)). Assign a ControllerPartSensor to ControllerManager.ClimbSensor, place it so it detects the climbable surface, and for ladders set its SensorMode to a ladder mode so ladder search settings apply. Self-check: In a play test, read ClimbSensor and its detected surface while the character tries to climb.
- **[Roblox Humanoid.FloorMaterial reads Air unexpectedly or cannot detect swimming](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_humanoid_floormaterial_air_and_swimming` ([D06 shard](../../ontology/shards/D06.jsonl)). Make sure the character collides with the floor. Use Humanoid:GetState() to detect swimming, and treat Air as not grounded. Self-check: In a play test, log FloorMaterial while standing, while a character part has CanCollide false, and while swimming; compare with GetState().
- **[Roblox tween stops early because another tween animates the same property](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_tween_same_property_cancels_earlier_tween` ([D06 shard](../../ontology/shards/D06.jsonl)). Avoid overlapping tweens on the same property, or cancel the earlier tween deliberately. Pause or cancel before replaying, and reset properties explicitly if Cancel should restore them. Self-check: In a play test, log tween PlaybackState changes and flag tweens cancelled before reaching their goal while another tween targets the same property.
- **[Roblox Debris destroys items early when more than 1,000 are queued](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_roblox_debris_oldest_destroyed_early_after_1000_items` ([D04 shard](../../ontology/shards/D04.jsonl)). Avoid adding large numbers of short-lived items to Debris; destroy items with task.delay and Destroy, or pool and reuse them. Self-check: In a stress test, add more than 1,000 items with Debris:AddItem and record whether early items vanish before their lifetime.
- **[Roblox PreloadAsync does not preload SurfaceAppearance or MaterialVariant textures](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_roblox_preloadasync_skips_surfaceappearance_and_materialvariant` ([D04 shard](../../ontology/shards/D04.jsonl)). Do not rely on PreloadAsync for these objects; give streamed textures time to appear, or check visually before hiding the loading screen. Self-check: In a play test, call PreloadAsync on SurfaceAppearance instances and observe whether textures are present immediately afterwards.

## Wave 43 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A Roblox character cannot sit back on the same Seat right after getting out](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_seat_resit_cooldown_blocks_quick_return` ([D06 shard](../../ontology/shards/D06.jsonl)). Design seat and vehicle exits so a short delay before sitting again is acceptable, and do not build gameplay timing that depends on the cooldown length. Self-check: Have a character leave a seat and touch it again after 0.5, 2 and 4 seconds, and record when sitting succeeds.
- **[A single Roblox Humanoid:Move call is overwritten on the next frame by the default control script](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_humanoid_move_overwritten_by_default_control_script` ([D06 shard](../../ontology/shards/D06.jsonl)). Call Humanoid:Move every frame, for example from RunService:BindToRenderStep, while the scripted movement should continue, or replace the default control scripts in StarterPlayerScripts. If calling Move on the server, do so only when the server has network ownership of the humanoid's assembly. Self-check: Call Move once and log the humanoid's movement direction over the next frames; then call it every frame and compare.
- **[Changing Roblox ClimbController.AccelerationTime does not change climbing](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_climbcontroller_accelerationtime_has_no_runtime_effect` ([D06 shard](../../ontology/shards/D06.jsonl)). Tune climbing speed with the requested move velocity and ControllerBase.MoveSpeedFactor instead of AccelerationTime. Self-check: Climb a ladder with different AccelerationTime values and record time to reach top speed; then change MoveSpeedFactor and compare.
- **[Roblox Explosion force does not fall off with distance inside the blast radius](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_explosion_blastpressure_same_force_regardless_of_distance` ([D06 shard](../../ontology/shards/D06.jsonl)). If knockback should fall off with distance, set BlastPressure to 0 and apply custom impulses (and any needed joint breaking) in the Explosion.Hit event based on distance. Use DestroyJointRadiusPercent only when BlastPressure is greater than 0. Self-check: Place unanchored parts at several distances inside the blast radius, trigger the explosion, and compare their velocity changes.
- **[Roblox Humanoid:UnequipTools does not unequip tools from NPCs](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_unequiptools_does_nothing_for_npc_humanoids` ([D06 shard](../../ontology/shards/D06.jsonl)). For NPCs, move the equipped Tool out of the character directly, for example by parenting it to a storage container or destroying it, and clear any NPC grip state the game keeps. Self-check: Equip a tool on an NPC and on a player, call UnequipTools on both, and check whether each tool leaves the character.
- **[Setting Roblox Model.WorldPivot has no effect when the model has a PrimaryPart](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_model_worldpivot_ignored_when_primarypart_set` ([D06 shard](../../ontology/shards/D06.jsonl)). Either clear Model.PrimaryPart and set WorldPivot, or set the PrimaryPart's pivot instead. Remember that models whose parts are joined by joints and moved by physics should keep a PrimaryPart so the pivot follows the parts. Self-check: Set WorldPivot on models with and without a PrimaryPart, call GetPivot, and compare the result with the requested pivot.
- **[Roblox BadgeService:AwardBadgeAsync fails or is unsafe when called from the client](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_awardbadge_must_run_on_server` ([D15 shard](../../ontology/shards/D15.jsonl)). Award badges on the server after the server has verified the goal. Check BadgeService:GetBadgeInfoAsync for IsEnabled, and respect the rate limit of 50 + 35 times the number of users per minute. Self-check: Scan scripts for AwardBadgeAsync and flag calls in LocalScripts or client-context scripts; complete the goal in a server test and confirm the badge is awarded once.
- **[Roblox HttpService:JSONEncode silently drops string keys from a table that also has numeric keys](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_jsonencode_drops_string_keys_when_table_mixes_keys` ([D15 shard](../../ontology/shards/D15.jsonl)). Keep each table either a pure array or a pure dictionary before encoding. Move list data and named fields into separate tables, and check decoded results for expected keys. Self-check: Encode sample tables that mix numeric and string keys, decode them, and compare with the original keys.
- **[A Roblox unban does not lift a ban made with a different ApplyToUniverse scope](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_unban_only_affects_bans_with_same_scope` ([D15 shard](../../ontology/shards/D15.jsonl)). Unban with the same ApplyToUniverse value used for the ban, and use Players:UnbanAsync when a device block from the ban should be lifted. Players.BanningEnabled must be enabled in Studio for the ban API. Self-check: Ban a test user at place scope, unban at universe scope, and check ban history; then unban at place scope and check again.
- **[Roblox secrets store returns an error during local playtesting or from a client script](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_secrets_unavailable_in_local_playtest_and_client` ([D15 shard](../../ontology/shards/D15.jsonl)). Read secrets only in server scripts. For local playtesting, add local secrets under File, Experience Settings, Security, Local Secrets, or test in collaborative testing. Never send secret values to clients. Self-check: Call GetSecret from a server script in local playtesting without and with a local secret, and from a client script, and record the results.
- **[Roblox HttpService requests fail for plain HTTP or blocked ports](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_httpservice_https_only_and_blocked_ports` ([D15 shard](../../ontology/shards/D15.jsonl)). Use HTTPS endpoints on an allowed port, enable Allow HTTP Requests, and handle request errors with pcall and backoff. Self-check: Send test requests to an HTTPS endpoint, an HTTP endpoint and an endpoint on a blocked port, and record success or error.
- **[Roblox RemoteFunction:InvokeClient can hang the server or raise client errors on the server](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_invokeclient_can_hang_or_error_on_server` ([D15 shard](../../ontology/shards/D15.jsonl)). Avoid InvokeClient where possible; send a RemoteEvent to the client and have the client reply with a RemoteEvent that the server validates. If InvokeClient is required, wrap it in pcall and do not rely on the client answering. Self-check: Make a client ignore an InvokeClient call, throw an error, and leave during the call, and observe the server thread and errors.
- **[Roblox TextChannel:DisplaySystemMessage shows text that is not filtered or localized](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_textchannel_system_message_not_filtered_or_localized` ([D15 shard](../../ontology/shards/D15.jsonl)). Only show trusted, developer-written text with DisplaySystemMessage. If a system message must include player-written text, filter that text on the server first with TextService:FilterStringAsync before sending it to the client, and localize developer text before displaying it. Self-check: Scan DisplaySystemMessage calls and flag any that include player-provided strings that are not filtered, or unlocalized developer strings in localized games.
- **[A Roblox chat message is not delivered when its metadata is longer than 200 characters](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_sendasync_metadata_over_200_characters_not_delivered` ([D15 shard](../../ontology/shards/D15.jsonl)). Keep metadata at or below 200 characters, and check the returned TextChatMessage for empty Text and Metadata to detect a rejected send. Self-check: Send messages with metadata of 200 and 201 characters and check whether other clients receive them and what the sender receives.
- **[A Roblox checkpoint or team pad stops changing teams when its SpawnLocation is disabled](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_spawnlocation_team_change_disabled_when_spawn_disabled` ([D02 shard](../../ontology/shards/D02.jsonl)). If a pad must keep assigning checkpoints or teams while spawning there is disabled, handle BasePart.Touched in a server script and set the checkpoint or team there, instead of relying on AllowTeamChangeOnTouch. Self-check: Disable a checkpoint SpawnLocation, touch it with a character, and check the player's respawn location or team; then add a Touched handler and repeat.
- **[A Roblox custom teleport loading screen does not appear for another game or a later teleport](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_teleport_gui_not_used_for_different_game_or_later_teleports` ([D02 shard](../../ontology/shards/D02.jsonl)). Call SetTeleportGui on the client before each teleport, and only expect it for places in the same game. Keep references such as SoundGroups inside the GUI tree, or recreate them there. Self-check: Teleport within the same game twice and to a place in another game, with SetTeleportGui called before each teleport and only once, and record when the custom screen appears.
- **[Setting Roblox ScrollingFrame.CanvasPosition does nothing when scroll bars are not visible](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_scrollingframe_canvasposition_ignored_when_scrollbars_hidden` ([D02 shard](../../ontology/shards/D02.jsonl)). Make sure the scroll bars are visible when setting CanvasPosition, for example by checking that the canvas content is larger than the frame, or size the content and frame so scrolling is possible. Self-check: Set CanvasPosition on a ScrollingFrame whose content fits inside it and on one whose content overflows, and read back CanvasPosition.
- **[Roblox InputBinding:Fire is silently ignored when the action or context is disabled](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_inputbinding_fire_silently_ignored_when_action_or_context_disabled` ([D02 shard](../../ontology/shards/D02.jsonl)). Set the binding's Type to Enum.InputBindingType.Scriptable, and make sure the InputAction and its InputContext are enabled before calling Fire. Check Enabled states when a programmatic input does nothing. Self-check: Call Fire with the action disabled, with the context disabled, and with both enabled, and record whether Pressed or StateChanged fires.
- **[A Roblox VR game's custom Camera.HeadScale is overridden by automatic scaling](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_vr_headscale_overridden_by_automatic_scaling` ([D02 shard](../../ontology/shards/D02.jsonl)). If the game needs to control HeadScale itself, or uses custom characters, set VRService.AutomaticScaling to VRScaling.Off before setting Camera.HeadScale. Self-check: Set HeadScale with AutomaticScaling at World and at Off, using avatars of different sizes, and read back HeadScale.

## Wave 44 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox Model:RemovePersistentPlayer() does not necessarily unload the model right away](../../textbook/domains/D13-performance-and-platform-optimization.md):** `ch_roblox_remove_persistent_player_does_not_immediately_unload` ([D13 shard](../../ontology/shards/D13.jsonl)). Set Model.ModelStreamingMode to PersistentPerPlayer in Studio or a server Script before using AddPersistentPlayer() and RemovePersistentPlayer(). Do not treat the removal call as a signal that memory was freed; wait until the area streams out, and destroy the model only if nobody needs it. Self-check: In a streaming-enabled test, make a model persistent for a player, remove persistence once while the player is nearby and once while far away, and record whether the client still has the model.
- **[Adding or removing a Roblox player's replication focus from a LocalScript has no effect](../../textbook/domains/D13-performance-and-platform-optimization.md):** `ch_roblox_replication_focus_calls_from_localscript_do_nothing` ([D13 shard](../../ontology/shards/D13.jsonl)). Call both methods from a server Script. If a client needs another area, send a request through a RemoteEvent and let the server validate it. Remove the same part that was added when the extra focus is no longer needed. Self-check: In a streaming-enabled server test, add and remove a distant replication focus from the server and from a LocalScript, and record which parts arrive and leave on the client.
- **[Changing Roblox Workspace.ReplicationFrequency during a game does not change the current server](../../textbook/domains/D13-performance-and-platform-optimization.md):** `ch_roblox_replication_frequency_only_read_at_server_start` ([D13 shard](../../ontology/shards/D13.jsonl)). Enable the alternate replication system in Studio settings before relying on this property, and configure Workspace.ReplicationFrequency before the server starts. Restart the server to apply later changes. For immediate load reduction, change the number of objects or updates the game itself produces. Self-check: Start two server sessions with different ReplicationFrequency settings under the alternate replication system, and separately change the setting mid-session; compare replication behavior.
- **[A Roblox loading bar based on ContentProvider.RequestQueueSize jumps or goes backward](../../textbook/domains/D13-performance-and-platform-optimization.md):** `ch_roblox_contentprovider_requestqueuesize_unreliable_loading_bar` ([D13 shard](../../ontology/shards/D13.jsonl)). Preload only essential assets and calculate progress from the number of those assets that have finished loading. The documentation suggests loading assets one at a time to display progress. Self-check: Load a fixed list of assets, start additional asset use during loading, and record both RequestQueueSize and the completed-asset ratio.

## Wave 45 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox Camera:GetRenderCFrame() leaves out the VR head pose when HeadLocked is false](../../textbook/domains/D18-vr-xr-and-active-play.md):** `ch_roblox_vr_render_cframe_omits_head_when_headlocked_false` ([D18 shard](../../ontology/shards/D18.jsonl)). Keep HeadLocked true unless a custom head-tracking solution is provided; Roblox advises against disabling it because of motion sickness and latency optimizations. If it is disabled, read the head pose with VRService:GetUserCFrame(Enum.UserCFrame.Head) in a LocalScript and combine it yourself. Self-check: In a VR play test, read GetRenderCFrame() while turning the headset with HeadLocked true, then set HeadLocked false and repeat.
- **[A Roblox Team Test runs the place version saved when the session started](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_roblox_team_test_runs_version_saved_when_started` ([D14 shard](../../ontology/shards/D14.jsonl)). Save the place before starting a Team Test, and restart the session after saving new changes that testers need to see. Self-check: Start a Team Test, save a visible change to the place, and check whether the running session shows it; then end and restart the Team Test.
- **[Roblox LogService:GetLogHistoryAsync() works only during a Team Test](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_roblox_getloghistoryasync_only_during_team_test` ([D14 shard](../../ontology/shards/D14.jsonl)). Call GetLogHistoryAsync() only from a Team Test client, wrap it in pcall, and use LogService:GetLogHistory() for the local log history elsewhere. Self-check: Call GetLogHistoryAsync() in a solo Studio playtest and in a Team Test, with pcall, and record the results.
- **[Roblox RunService:IsRunning() and IsEdit() both return false while a Studio simulation is paused](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_roblox_isrunning_and_isedit_both_false_while_paused` ([D14 shard](../../ontology/shards/D14.jsonl)). Do not treat IsEdit() true as the only alternative to IsRunning(). When paused state matters, check both, and treat both false as paused. Self-check: In a Studio playtest, log IsRunning() and IsEdit() while running, while paused, and after stopping.
- **[Roblox RunService:Stop() does not restore the place to its state before the simulation](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_roblox_runservice_stop_keeps_simulation_changes` ([D14 shard](../../ontology/shards/D14.jsonl)). Use the Studio Stop button when the place must return to its pre-simulation state, or restore changed objects explicitly after RunService:Stop(). Self-check: Record a part's position, run the simulation with RunService:Run(), move the part, call RunService:Stop(), and compare the position with the recorded one.
- **[Roblox RunService:IsRunMode() is false when the simulation was started with RunService:Run()](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_roblox_isrunmode_false_when_started_with_runservice_run` ([D14 shard](../../ontology/shards/D14.jsonl)). Do not use IsRunMode() to detect simulations started by RunService:Run(). Track how the simulation was started, or use IsRunning() together with the paused-state check. Self-check: Start a simulation with the Studio Run button and check IsRunMode(); stop, start one with RunService:Run(), and check again.
- **[A Roblox ScreenshotHud capture is flagged GUI-free only when both hide options are enabled](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_roblox_screenshothud_gui_free_flag_needs_both_hide_options` ([D14 shard](../../ontology/shards/D14.jsonl)). Keep both hide options enabled when captures must be flagged GUI-free, and check both properties in screenshot verification. Self-check: Capture with both options true, then with each one false, and compare the GUI-free flag on the saved captures.

## Wave 46 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox VR detection, touchpad mode and navigation requests do not work from a server Script](../../textbook/domains/D01-creator-intent-and-onboarding.md):** `ch_roblox_vrservice_client_only_members_from_server_script` ([D01 shard](../../ontology/shards/D01.jsonl)). Read VREnabled and call the touchpad and navigation methods in a LocalScript. When the server needs the result, send it from that LocalScript through a RemoteEvent. Self-check: In a VR play test, read VRService.VREnabled and call GetTouchpadMode() from a LocalScript and from a server Script, and record both results.
- **[Roblox Teams:RebalanceTeams() does not balance teams correctly](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_teams_rebalanceteams_does_not_work_correctly` ([D02 shard](../../ontology/shards/D02.jsonl)). Do not call RebalanceTeams(). Assign players with Player.Team yourself, for example by counting each team's players with Team:GetPlayers() and moving players to the smaller team. Self-check: Search scripts for RebalanceTeams, replace each call with explicit team assignment, then start a round with an odd number of players and compare team sizes.
- **[Roblox Teams:GetTeams() misses Team objects that are not direct children of Teams](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_teams_getteams_only_direct_children` ([D02 shard](../../ontology/shards/D02.jsonl)). Parent every Team directly to the Teams service. If a nested Team cannot be moved, collect teams explicitly instead of relying on GetTeams(). Self-check: Parent one Team under a Folder inside Teams, call Teams:GetTeams(), and compare the result with the Team instances in the place.
- **[The Roblox Humanoid.Strafing event does not fire when the character strafes](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox_humanoid_strafing_event_does_not_fire_when_strafing` ([D02 shard](../../ontology/shards/D02.jsonl)). Do not use Humanoid.Strafing for gameplay. Detect sideways movement by comparing Humanoid.MoveDirection with the character's facing direction. Self-check: Connect Humanoid.Strafing, move the character sideways, and log whether the event fires; compare with a MoveDirection check.
- **[Roblox Terrain:GetMaterialColor() throws when asked for Air or Water](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_roblox_terrain_getmaterialcolor_throws_for_air_or_water` ([D07 shard](../../ontology/shards/D07.jsonl)). Skip Enum.Material.Air and Enum.Material.Water before calling GetMaterialColor(), or wrap the call in pcall when the material list can include them. Self-check: Call Terrain:GetMaterialColor() for Grass, Air and Water and record which calls succeed.
- **[Roblox Model:GetExtentsSize() gives a bounding-box size but not its position](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_roblox_model_getextentssize_returns_size_without_position` ([D07 shard](../../ontology/shards/D07.jsonl)). Use GetExtentsSize() only for the size. Get the bounds position with a method that returns it, such as Model:GetBoundingBox(), which returns the box CFrame and size. Self-check: Rotate a model whose pivot is not at its center, call GetExtentsSize(), and compare the size and orientation with Model:GetBoundingBox().
- **[Roblox Model:GetScale() is a stored scale factor, not a measurement of descendant size](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_roblox_model_getscale_does_not_directly_change_descendant_size` ([D07 shard](../../ontology/shards/D07.jsonl)). Use GetScale() as the canonical scale relative to the original model, and use ScaleTo() to change it. Measure actual part sizes directly when the size itself is needed. Self-check: Scale a model with ScaleTo(2), read GetScale(), then resize one part by hand and read GetScale() again.
- **[A Roblox script cannot change Workspace.FallenPartsDestroyHeight or FallHeightEnabled](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_roblox_fallen_parts_destroy_height_cannot_be_set_by_scripts` ([D07 shard](../../ontology/shards/D07.jsonl)). Set FallenPartsDestroyHeight and FallHeightEnabled in Studio before publishing. If falling objects must be handled differently at runtime, remove or respawn them with game code instead of changing these properties. Self-check: From a server Script, try to assign Workspace.FallenPartsDestroyHeight and Workspace.FallHeightEnabled, and record whether the assignment is rejected.
- **[Renaming or removing a Roblox collision group leaves parts on the old group name](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_roblox_rename_collision_group_leaves_parts_on_old_name` ([D07 shard](../../ontology/shards/D07.jsonl)). After renaming a group, set BasePart.CollisionGroup on every part that used the old name. Before unregistering a group, move its parts to another group such as Default. Do these calls on the server. Self-check: Put parts in a group, rename the group on the server, and read BasePart.CollisionGroup on those parts; then unregister a group and check the parts that were in it.
- **[Roblox Model:GetPersistentPlayers() returns a different set on the client than on the server](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_roblox_model_getpersistentplayers_differs_between_script_and_localscript` ([D07 shard](../../ontology/shards/D07.jsonl)). Use the server result when the full list is needed. On the client, treat the result only as whether the model is persistent for the local player. Self-check: Make a model persistent for two players, call GetPersistentPlayers() from a server Script and from each player's LocalScript, and compare the lists.

## Wave 47 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Rojo Syncback drops Roblox Terrain data](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_rojo_syncback_drops_terrain_voxel_data` ([D04 shard](../../ontology/shards/D04.jsonl)). Keep Terrain outside the Syncback scope and store it in its own file. Confirm the Terrain survives a rojo build before relying on the workflow. Self-check: Run Syncback on a copy of a place that contains Terrain, with Terrain excluded from the scope, rebuild, and compare the Terrain in the rebuilt place with the original.
- **[Rojo Syncback turns an instance into one .rbxm and deletes its script files when two children share a name](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_rojo_syncback_duplicate_sibling_names_collapse_to_rbxm` ([D04 shard](../../ontology/shards/D04.jsonl)). Give sibling instances unique names before running Syncback, and review the Syncback diff for folders that were replaced by an .rbxm before committing. Self-check: Run Syncback on a copy where a model has two children with the same name, inspect the output, then rename one child and run it again.
- **[A Rojo build loses Lighting, StreamingEnabled or CharacterAutoLoads settings that were only changed in Studio](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_rojo_build_loses_settings_only_set_in_studio` ([D04 shard](../../ontology/shards/D04.jsonl)). Put place and service settings in the Rojo project file instead of only setting them in Studio, and rebuild to confirm they are kept. Self-check: Set a non-default value for Workspace.StreamingEnabled in the project file, build the place, and read the property in the built place.
- **[A Roblox AudioDeviceInput does not pick up the right player's microphone when Player or AccessType is set on the client](../../textbook/domains/D10-vfx-audio-and-game-feel.md):** `ch_roblox_audiodeviceinput_player_set_locally_does_not_replicate` ([D10 shard](../../ontology/shards/D10.jsonl)). Assign AudioDeviceInput.Player and AccessType from the server, except that a client may set Player to Players.LocalPlayer. For team-only hearing, set AccessType to Allow on the server and fill the access list with SetUserIdAccessList. Self-check: In a two-client test, set AudioDeviceInput.Player from a LocalScript to another player, then from the server, and check which player's microphone is heard. Repeat for AccessType with an allow-list.
- **[Setting Position on a welded Roblox part moves only that part and changes the weld offset](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_weldconstraint_position_moves_only_that_part` ([D06 shard](../../ontology/shards/D06.jsonl)). Move a welded assembly by setting CFrame, or by moving the assembly as a whole, instead of setting Position on one welded part. Self-check: Weld two parts, set Position on one, and record the other part's position; then restore them, set CFrame on one, and record both.
- **[Roblox TextService:FilterStringAsync throws when the text's author is not on the current server](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_filterstringasync_throws_if_author_not_on_server` ([D15 shard](../../ontology/shards/D15.jsonl)). Filter stored text while its author is still on the server when possible. If the author is offline and the call throws, do not show the text; hide it or show a safe placeholder. Do not retry the call yourself. Self-check: Save text from a player, have that player leave, then call FilterStringAsync with that player's UserId and check the result and whether the original text is displayed.
- **[Roblox TextService:FilterAndTranslateStringAsync is no longer supported and returns an empty object](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_filterandtranslatestringasync_returns_empty_object` ([D15 shard](../../ontology/shards/D15.jsonl)). Remove FilterAndTranslateStringAsync and use TextChatService for chat translation. Keep filtering non-chat text with the supported TextService filter methods. Self-check: Call FilterAndTranslateStringAsync in a test and inspect the return value, then check that chat translation goes through TextChatService.
- **[Roblox AssetService:LoadAssetAsync does not load third-party assets unless third-party loading is allowed](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_loadassetasync_third_party_assets_disabled_by_default` ([D15 shard](../../ontology/shards/D15.jsonl)). Leave third-party loading off unless the experience needs it. If it is enabled, review loaded models and grant script capabilities only to models you trust. Wrap LoadAssetAsync in pcall because the call can fail. Self-check: With the setting off, call LoadAssetAsync for a third-party public asset and for an asset owned by the creator, and compare the results. Check that the returned model is sandboxed.
- **[Roblox MarketplaceService.PromptPurchaseFinished does not fire for developer product or pass prompts](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_promptpurchasefinished_does_not_fire_for_products_or_passes` ([D15 shard](../../ontology/shards/D15.jsonl)). Use PromptProductPurchaseFinished for developer products and PromptGamePassPurchaseFinished for passes. Grant developer products through ProcessReceipt, and do not treat a prompt-finished event as proof that a purchase was processed. Self-check: Prompt a developer product and a pass, close each prompt, and check which finished events fire. Then compare the prompt result with the receipt or ownership check.
- **[Roblox Player:PromptAgeCheck from a LocalScript must target the local player, and repeated calls are ignored](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_promptagecheck_localscript_target_and_cooldown` ([D15 shard](../../ontology/shards/D15.jsonl)). From a LocalScript, call PromptAgeCheck only on Players.LocalPlayer. Do not expect a second prompt during the cooldown. Read Player.AgeChecked to see whether verification completed. Self-check: From a LocalScript, call PromptAgeCheck on LocalPlayer, then call it again immediately, and check whether the prompt appears and whether AgeChecked changes after verification.
- **[Roblox inventory reads fail until the player allows inventory access, and the permission does not persist between sessions](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_inventory_read_permission_does_not_persist` ([D15 shard](../../ontology/shards/D15.jsonl)). Prompt for inventory read access and wait for the player to confirm before reading inventory, outfits or favorites. Prompt again in a later session, and handle a declined prompt without treating it as an error in gameplay. Self-check: Call GetInventoryAsync before permission, then prompt and confirm, then rejoin and call it again.
- **[A Roblox experience notification opt-in prompt is shown without checking whether the player can be prompted](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_experience_notification_prompt_requires_canprompt_check` ([D15 shard](../../ontology/shards/D15.jsonl)). From a client script, call CanPromptOptInAsync inside pcall, and call PromptOptIn only when it returns true. Do not call these methods from the server. Self-check: From a LocalScript, call CanPromptOptInAsync in pcall and prompt only when it returns true; also try the call from a server script and confirm it is not the supported path.

## Wave 48 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A Roblox game autoplays media endlessly for players whose policy does not allow it](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_endless_autoplay_media_needs_policy_flag` ([D15 shard](../../ontology/shards/D15.jsonl)). Call GetPolicyInfoForPlayerAsync() for the player inside pcall, and start endless automatic media playback only when IsEndlessContentAutoplayAllowed is true. Otherwise wait for the player to press play. Self-check: Test with accounts or policy mocks where IsEndlessContentAutoplayAllowed is false, and check that media waits for a play action instead of autoplaying endlessly.
- **[Roblox PolicyService:GetPolicyInfoForPlayerAsync() fails when it is called too many times before a response comes back](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_policy_info_called_too_many_times_errors` ([D15 shard](../../ontology/shards/D15.jsonl)). Call GetPolicyInfoForPlayerAsync() once per player, cache the returned dictionary, and reuse it for every policy-gated feature. Wrap the call in pcall and decide on a safe default if it fails. Self-check: Log every call to GetPolicyInfoForPlayerAsync() during a session with several policy-gated features, and count calls per player.
- **[Roblox VoiceChatService:GetChatGroupsAsync() is unavailable in normal Studio playtests, and its group IDs must not be stored after a player leaves](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_voice_chat_groups_studio_team_test_and_no_storage` ([D15 shard](../../ontology/shards/D15.jsonl)). Enable Chat & Voice Groups APIs, test in Team Test, call GetChatGroupsAsync() on the server inside pcall, and keep the returned IDs only while the player is in the experience. Self-check: Run the grouping logic in a normal Studio playtest and in Team Test, and check saved data for stored chat group IDs after players leave.
- **[Roblox VoiceChatService:IsVoiceEnabledForUserIdAsync() errors or gives no answer for other players on the client](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_voice_enabled_check_limited_to_local_or_server_players` ([D15 shard](../../ontology/shards/D15.jsonl)). Check only the local player on the client, check other players on the server, and wrap the call in pcall with a safe fallback. Self-check: From a client, call the method for the local player and for another player, and simulate a failed HTTP call.
- **[Roblox CaptureService:UploadCaptureAsync() fails because the questionnaire is missing, or hits the daily video upload limit](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_capture_upload_needs_questionnaire_and_video_quota` ([D15 shard](../../ontology/shards/D15.jsonl)). Fill out the Maturity and Compliance questionnaire, handle UploadQuotaReached with a clear message that the daily video limit was reached, handle other failures separately, and keep the player informed while the upload runs. Self-check: Upload a capture before and after completing the questionnaire, and upload videos past the daily limit for one user.

## Wave 49 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A Roblox custom matchmaking setup fails because attributes or signals are missing, over the limit, or weighted as if weights were absolute](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_roblox_custom_matchmaking_attribute_and_signal_limits` ([D03 shard](../../ontology/shards/D03.jsonl)). Plan the attributes first: at most 5 server and 5 player attributes, and at most 2 custom signals per game. Store each player attribute in the chosen data store under the key template, where {UserId} is replaced by the player's user ID. Choose the aggregation for player numerical attributes (Average, Median or Sum) and the distribution for player categorical attributes (Cluster groups players with the same value, Diversify mixes different values). Tune weights relative to one another, and use Preview and Test, which scores three mock servers and highlights the winning one, before applying the configuration to places. Self-check: Check the attribute and signal counts against the limits, confirm player attribute values exist in the data store for test users, run Preview and Test with several weight combinations, and in Studio initialize server attributes with MatchmakingService's Studio helper before testing.
- **[Roblox Luau tests registered with TestService do not run, time out, or collide with another run](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_roblox_testservice_automated_luau_tests_in_studio` ([D14 shard](../../ontology/shards/D14.jsonl)). Register tests with TestService:RegisterTest() or group them with RegisterSuite(), run them with TestService:RunTestsAsync(), optionally filtered by suite, and read the results it returns. Guard registration with if not TestService.Enabled then return end so the code does nothing in published games. Give slow tests a larger TimeoutSec, and start a new run only after the previous one finishes. Self-check: Run the tests in a Studio playtest and check the printed summary, then run the same place as a published game and confirm nothing registers or runs.
- **[Roblox VR or gamepad controls cannot be tested in Studio without the hardware](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_roblox_controller_emulator_vr_poses_without_headset` ([D14 shard](../../ontology/shards/D14.jsonl)). Open the Controller Emulator in Studio and pick the device to emulate, such as a gamepad or a Quest 2 or Quest 3 headset. While the widget has focus, keyboard input goes to the emulated device using its mappings. For VR, the Headset, Left Controller and Right Controller each have a toggle; enabled parts respond to keyboard and mouse while disabled parts hold still, so the head and one hand can move independently. Use Translation sensitivity (1 to 10) for fine hand placement, Reset Positions to restore the default pose, and Edit mappings to change keys. Self-check: In a Studio playtest with the emulator, move the emulated head and each hand separately, and check that VR interactions that depend on gaze or hand position behave as designed.
- **[Roblox temporarily limits a game's text features after players hold conversations through signs or other editable text](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_temporary_text_limit_from_non_chat_conversations` ([D15 shard](../../ontology/shards/D15.jsonl)). Rate-limit every player-editable text surface that other players can see to one submission per player every 60 seconds on the server, and filter the text with TextService:FilterStringAsync() before showing it. If the game is limited, remove or rate-limit the surface, publish a new version of the root place, and wait; Roblox lifts the limit in under 24 hours after that publish. If you believe the limit is a mistake, appeal through the report and appeals page; replies typically arrive within one to two weeks. Self-check: Submit text twice within 60 seconds from the same player on each editable surface, on the server path, and check what other players see; check the Creator Hub page for a limit banner.
- **[A Roblox Studio plugin or tool breaks because an ephemeral API changed or was removed](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox_ephemeral_api_used_by_plugin_changes_without_deprecation` ([D15 shard](../../ontology/shards/D15.jsonl)). Treat ephemeral methods as temporary in plugin and tool code: isolate each call, handle failure, and do not depend on it beyond the session. Find them with ReflectionService:GetMethodsOfClass(), which returns a ReleaseState field set to "Ephemeral" for such methods, and a Context field describing what the method is for. Every call to an ephemeral method also prints a warning to the Output window. Experience scripts cannot call them, so a change never breaks a published experience. Self-check: Scan plugin and tool code for calls that print the ephemeral API warning in Output, and check each called method's ReleaseState through ReflectionService.
- **[A Roblox game is listed under the wrong genre and cannot be changed right away](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox_genre_change_limited_to_once_per_30_days` ([D16 shard](../../ontology/shards/D16.jsonl)). Choose the genre only when you are confident what genre the game is. If Roblox changes the genre and you think it is a mistake, confirm the change on the Game details page and submit an appeal through Roblox Support (Experience Genre help category) with the game's universe ID; Roblox usually answers within a few days. If the appeal is accepted, the genre returns to the previous one; if rejected, it stays and cannot be appealed again. Changing the genre through the regular selection flow while an appeal is pending cancels that appeal's review. Self-check: Record the date of the last genre change, and before changing it check that 30 days have passed and that no appeal is pending.
- **[A friend who joins a Roblox game from an invite arrives without the invite's launch data](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox_invite_launch_data_missing_right_after_join` ([D16 shard](../../ontology/shards/D16.jsonl)). On the server, wait until the launch data arrives before using it, as the documentation's sample shows, and decode JSON with HttpService:JSONDecode() if several values were encoded. Keep launch data within 200 characters, and always pass inviteOptions with the launch data as the second parameter of SocialService:PromptGameInvite(). Self-check: Send an invite with launch data, join from the notification, and log GetJoinData() on the server every fraction of a second until the data appears.
- **[Changing a Roblox private server price cancels every active subscription](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox_private_server_price_change_cancels_subscriptions` ([D16 shard](../../ontology/shards/D16.jsonl)). Decide the private server price before launch and avoid changing it while subscriptions are active. Do not combine private servers with paid access in Robux or local currency. MarketplaceService:PromptVIPServerPurchase() lets a player set up and join a new private server from inside the game at the configured price, but it only creates new private servers; players must reach existing ones from outside the game. Self-check: On a test game, check the private server settings, confirm paid access is off, and prompt a purchase with PromptVIPServerPurchase(); check that an existing private server owner is not offered a way back into it through the prompt.
- **[Roblox economy events do not appear in the analytics dashboard, or sinks show the wrong sign](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox_economy_events_missing_from_dashboard` ([D16 shard](../../ontology/shards/D16.jsonl)). Log economy events from server scripts in a published game, pass positive amounts for sinks as well as sources, and check the dashboard after playing the published game. Self-check: Play the published game, trigger a source and a sink, and check the economy dashboard for both.

## Wave 50 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A Roblox AlignOrientation turns only Attachment0, so the other part does not react](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_align_orientation_turns_only_attachment0` ([D06 shard](../../ontology/shards/D06.jsonl)). If both parts should turn, enable AlignOrientation.ReactionTorqueEnabled. The constraint then applies equal and opposite torque to both attachments. If only one part should turn, leave it off and put that part on Attachment0. Self-check: Connect two unanchored parts with AlignOrientation, first with ReactionTorqueEnabled off and then on, and record the rotation of each part.
- **[Roblox VR controller models appear transparent and cover the game's own hand models](../../textbook/domains/D10-vfx-audio-and-game-feel.md):** `ch_roblox_vr_controller_models_default_to_transparent` ([D10 shard](../../ontology/shards/D10.jsonl)). If the game draws its own hands, set VRService.ControllerModels to Enum.VRControllerModelMode.Disabled on the client. Leave the default if the built-in transparent controllers are wanted. Self-check: Enter VR with the default setting and with ControllerModels set to Disabled, and capture both controller views.
- **[A Roblox server script cannot read which VR device is used for GUI input](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_roblox_vr_gui_input_user_cframe_not_replicated` ([D06 shard](../../ontology/shards/D06.jsonl)). Read VRService.GuiInputUserCFrame in a LocalScript. If the server needs the choice, send it from the client with a RemoteEvent, and check VRService.VREnabled to see whether Roblox detects a VR device. Self-check: In a VR client, print GuiInputUserCFrame from a LocalScript and from a server Script, and compare them.

## Wave 51 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox 9-slice panel borders stretch after setting SliceCenter in code](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_roblox51_nine_slice_editor_offsets_copied_as_coordinates` ([D11 shard](../../ontology/shards/D11.jsonl)). Set ScaleType to Enum.ScaleType.Slice and set SliceCenter through the 9-Slice Editor, then read the resulting Rect. If computing it from edge offsets, consider but test Rect.new(L, T, W-R, H-B), where W and H are the source image size and L, T, R, B are the left, top, right, and bottom offsets. Use SliceScale to scale the border thickness. Self-check: Configure one image in the editor and another with the computed rectangle, then resize both to wide and tall panels.
- **[Roblox scrollbar covers buttons on the right edge of a scrolling list](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_roblox51_scrollbar_covers_list_controls` ([D11 shard](../../ontology/shards/D11.jsonl)). Set ScrollingFrame.VerticalScrollBarInset to Enum.ScrollBarInset.ScrollBar or Enum.ScrollBarInset.Always. For a horizontal scrollbar, set HorizontalScrollBarInset similarly. Keep CanvasSize larger than the frame or use AutomaticCanvasSize so the list can scroll. Self-check: Fill a scrolling list with full-width rows until a scrollbar appears, then remove rows until it disappears.
- **[Roblox rich text hides or changes player-entered characters](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_roblox51_rich_text_player_input_interpreted_as_markup` ([D11 shard](../../ontology/shards/D11.jsonl)). Escape untrusted text before inserting it into a rich text string: replace ampersands first, then <, >, and other supported special characters, or leave RichText disabled for plain player text. Filter player text on the server before displaying it to others. Self-check: Display the literal strings 10 < 100, 20 > 5, A & B, and &lt; through the label.
- **[Roblox animated text outline flickers or slows the UI](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_roblox51_text_stroke_tween_flicker` ([D11 shard](../../ontology/shards/D11.jsonl)). Keep the UIStroke.Thickness of text constant. If the text still needs emphasis, animate another property that does not change glyph size, such as the text color, and use thickness animation only on non-text shapes after testing. Self-check: Animate several outlined text labels and record frame times while watching for flicker.
- **[Roblox menu backgrounds ignore the player's transparency setting or become fully opaque over time](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_roblox51_preferred_transparency_compounds` ([D11 shard](../../ontology/shards/D11.jsonl)). Store each UI element's original BackgroundTransparency, set BackgroundTransparency to that stored value times GuiService.PreferredTransparency, and listen to changes with GuiService:GetPropertyChangedSignal("PreferredTransparency"). Apply the same rule to UI created later. Self-check: Change the Background Transparency setting repeatedly between fully opaque, an intermediate value, and the default, including for a newly created menu.
- **[Roblox interaction prompt disappears when the camera view is blocked](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_roblox51_proximity_prompt_hidden_by_camera_obstruction` ([D11 shard](../../ontology/shards/D11.jsonl)). Move the prompt to an Attachment with a clear camera path, or adjust the obstructing decoration. Set ProximityPrompt.RequiresLineOfSight to false only when seeing the prompt through obstacles is acceptable, and still validate distance and interaction rules on the server. Self-check: Check prompt visibility from several camera angles with and without an obstacle between the camera and the prompt.
- **[Roblox VR player cannot point at menus with the left hand](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_roblox51_vr_laser_pointer_hidden_or_single_handed` ([D11 shard](../../ontology/shards/D11.jsonl)). Set VRService.LaserPointer to Enum.VRLaserPointerMode.Pointer for one pointer or Enum.VRLaserPointerMode.DualPointer for a pointer on each hand. Use Enum.VRLaserPointerMode.Disabled only when another working way to operate the UI exists. Self-check: Start a VR play test with each laser pointer mode and activate the same menu button.
- **[Roblox VR navigation request is not detected by a server script](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_roblox51_vr_navigation_request_not_handled` ([D11 shard](../../ontology/shards/D11.jsonl)). Connect VRService.NavigationRequested in a LocalScript, read the requested CFrame and the requesting UserCFrame, and connect that handler to the game's movement logic. Self-check: Choose a destination in a VR play test and record the event in a LocalScript.
- **[Roblox shared memory store counter loses contributions from other servers](../../textbook/domains/D12-multiplayer-netcode-and-persistence.md):** `ch_roblox51_memory_store_shared_counter_lost_updates` ([D12 shard](../../ontology/shards/D12.jsonl)). Compute the new value inside MemoryStoreHashMap:UpdateAsync from the callback's current value, and handle an initial missing value. Wrap the call in pcall and report or reconcile failures, taking care not to apply a contribution twice when retrying. Self-check: Send simultaneous contributions from multiple test servers and compare the stored total with the number of successful contributions.
- **[Roblox remote event loses object behavior and changes table keys](../../textbook/domains/D12-multiplayer-netcode-and-persistence.md):** `ch_roblox51_remote_table_metadata_lost` ([D12 shard](../../ontology/shards/D12.jsonl)). Send a plain table containing only the needed data, using either a dense numeric array or a dictionary with string keys. Avoid nil entries, identify object types with a simple field, and rebuild any local behavior on the receiving side. Self-check: Send a representative inventory payload through the remote and compare the received keys and values with the expected plain data.
- **[Roblox cross-server announcement repeats once for every time a script resubscribed](../../textbook/domains/D12-multiplayer-netcode-and-persistence.md):** `ch_roblox51_messaging_repeated_subscriptions` ([D12 shard](../../ontology/shards/D12.jsonl)). Keep one subscription per server topic when the handler is shared. Store the returned connection and call Disconnect on connections that are no longer needed, such as when a player-specific topic is abandoned. Stay within the documented subscription limits. Self-check: Run the initialization and cleanup path several times, then publish one message.
- **[Clearing a Roblox memory store breaks matchmaking or trading](../../textbook/domains/D12-multiplayer-netcode-and-persistence.md):** `ch_roblox51_memory_store_flush_clears_live_features` ([D12 shard](../../ontology/shards/D12.jsonl)). Flush only when the game can operate without all data in that scope. For a single unwanted item, remove that item; otherwise rely on per-item expiration. Keep testing data separate from the live game. Self-check: In a test experience, remove one stale item while other memory stores contain active state.
- **[Roblox global chat tab is missing in private servers or drops fast messages](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox51_global_chat_missing_in_private_server` ([D15 shard](../../ontology/shards/D15.jsonl)). Leave private servers isolated and tell players that the Here tab remains available. Use TextChatService for player chat, apply any additional rate limiting on the server, and never use global chat messages to carry game state that must arrive reliably. Self-check: Join a public server and a private server, check both chat tabs, and send a burst of test messages in the public server.
- **[Roblox automatic deletion misses some of a player's saved data](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox51_rtbf_template_misses_player_keys` ([D15 shard](../../ontology/shards/D15.jsonl)). Compare every deletion template with the actual key names and scopes used by the game. Use the exact {UserId} token, write the correct scope_pattern for custom scopes, check the sample output when creating templates, and handle data stored inside shared records or outside data stores with a separate deletion process. Self-check: Create test records in each storage location and scope in a test experience, and compare the template outputs with those records.
- **[Roblox webhook receiver rejects valid events or accepts unsigned ones](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox51_webhook_signature_verification_fails` ([D15 shard](../../ontology/shards/D15.jsonl)). Configure a webhook secret. For custom endpoints, compute HMAC-SHA256 over the received timestamp, a period, and the unmodified request body, encode it as Base64, and compare it with v1. Reject missing signatures and timestamps outside an allowed window, such as the documented example of 10 minutes. Self-check: Send the dashboard's Test Response notification, then repeat with a modified body, a missing signature, and an old timestamp.
- **[Enabling Roblox Asset Privacy leaves older images and meshes public](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox51_asset_privacy_does_not_protect_older_assets` ([D15 shard](../../ontology/shards/D15.jsonl)). Enable Asset Privacy before uploading new assets that should be restricted. Review older assets separately, and check audio, video, and other types under their own privacy rules. Do not rely on switching to Open Use as a temporary test, because that change is irreversible. Self-check: Inspect the permissions of test assets created before and after enabling Asset Privacy.
- **[Roblox video does not play or shows a solid background](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox51_video_transparency_parent_and_concurrency` ([D08 shard](../../ontology/shards/D08.jsonl)). Parent each VideoFrame to a ScreenGui, SurfaceGui, or BillboardGui. Schedule playback so no more than two videos play at once. For transparent animated visuals, use original artwork or sprites instead of a video with an alpha channel. Self-check: Play videos in each supported container, try to start three videos, and test the replacement for any transparent effect.
- **[Roblox imported metal material looks dull or incorrectly colored](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox51_metallic_material_specular_workflow` ([D08 shard](../../ontology/shards/D08.jsonl)). Export PBR textures with a metalness workflow for Roblox. Use a grayscale metalness map, normally 0 for nonmetals and 100 percent for metals, with partial values only where intended, and assign the maps through SurfaceAppearance. Self-check: Import a test model containing a metal area and a nonmetal area and compare both under Roblox lighting.
- **[Roblox avatar emissive texture does not glow on some clothing](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox51_emissive_mask_unsupported_avatar_parts` ([D08 shard](../../ontology/shards/D08.jsonl)). Apply glowing details to supported character bodies, 3D accessories, or layered clothing through SurfaceAppearance.EmissiveMaskContent, EmissiveTint, and EmissiveStrength. Create a grayscale mask and check the whole body before publishing, because one emissive body part classifies the whole avatar body as an emissive item. Self-check: Apply the emissive asset to each intended avatar part and to a non-emissive control asset.
- **[Roblox mesh loses materials or shows one texture across differently colored parts](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox51_multiple_materials_on_one_mesh` ([D08 shard](../../ontology/shards/D08.jsonl)). Before export, combine the materials into one texture atlas with nonoverlapping UVs, or split the model into separate mesh objects, each with one material. Verify that each resulting mesh uses one texture set. Self-check: Import the revised model and compare each distinct surface with the original.
- **[Roblox live config is published but running servers keep old values or fail to start](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox51_config_snapshot_or_initial_load_failure` ([D16 shard](../../ontology/shards/D16.jsonl)). Wrap the initial ConfigService:GetConfigAsync call in pcall and use safe fallback values on failure. Connect ConfigSnapshot.UpdateAvailable and call ConfigSnapshot:Refresh(), then reapply the values to gameplay. Make sure staged changes have been published. Self-check: Publish a test change while a server is running, then simulate an initial load failure.
- **[Roblox subscription benefits remain after cancellation or are delayed after purchase](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox51_subscription_benefits_persist_after_expiry` ([D16 shard](../../ontology/shards/D16.jsonl)). Check MarketplaceService:GetUserSubscriptionStatusAsync on the server when the player joins and on Players.UserSubscriptionStatusChanged. Grant subscription benefits only while IsSubscribed is true and revoke subscription-only benefits otherwise. Preserve benefits from any earlier permanent pass, and offer subscriptions only on supported regions and platforms. Self-check: Test an active subscriber, a subscription purchased during a session, an expired subscriber, and a player who owns the replaced pass.
- **[Roblox game loses assets or API access after transfer to a group](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox51_group_ownership_transfer_breaks_assets_or_api` ([D16 shard](../../ontology/shards/D16.jsonl)). Before transferring, upload private ModuleScript and InsertService assets to the receiving group and recreate or replace user-owned packages as needed. Stop editing once the transfer process begins. Afterward, test every Open Cloud integration and create new API keys under an account with appropriate access if needed, then release the game again. Self-check: Compare a pre-transfer checklist of private assets, packages, and API integrations with a post-transfer play test.
- **[Roblox game disappears from Xbox after enabling paid access](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox51_paid_access_unavailable_on_xbox` ([D16 shard](../../ontology/shards/D16.jsonl)). Check target platforms before enabling paid access. If Xbox availability or private servers are required, keep access free and use other honest, optional purchases, or clearly accept and communicate the platform limitation. Self-check: Review the game's enabled devices and access settings in a pre-release checklist.
- **[Roblox translated score or status message fails to format](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox51_localization_mixed_parameter_specifiers` ([D16 shard](../../ontology/shards/D16.jsonl)). Rewrite each localization entry to use one parameter style consistently, for example {PlayerName} with {Score:int}, or {1} with {2:int}. Pass values in the corresponding named table or ordered list, and check every translation for the same parameters. Self-check: Scan localization entries for mixed parameter styles and format each entry in every supported locale.
- **[Roblox webhooks stop arriving after the receiving server goes offline](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox51_webhook_delivery_stops_after_retries` ([D16 shard](../../ontology/shards/D16.jsonl)). Make the receiver acknowledge notifications promptly and process them afterward. Recover missed events from the underlying service data. If the webhook stopped, update the webhook configuration with a reachable URL as the documentation directs, then use Test Response on the Webhooks configuration page. Self-check: Make a test endpoint unavailable, restore it, and send a Test Response notification.
- **[Roblox badge is not awarded after a delayed reward or queried for another player](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox51_badge_award_fails_for_departed_or_other_player` ([D16 shard](../../ontology/shards/D16.jsonl)). In Creator Hub, select the game and open Badge Service from the Monitoring dropdown to inspect statuses such as UserNotInGame, NonLocalPlayerQuery, and Forbidden. Award badges from a server Script while the player is present, or save a pending award and grant it when the player returns. Query other players' badges on the server and cache repeated lookups. Self-check: Award a badge to a present player, simulate a player leaving before a delayed reward and rejoining, and query badges for another player.

## Wave 52 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A Roblox client reads an old position from an instance that streamed out](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_roblox52_streamed_out_property_reads_are_stale` ([D07 shard](../../ontology/shards/D07.jsonl)). Move distance checks and other position-sensitive logic to the server, which sees all instances. On the client, skip the check when the instance is no longer present, for example when Instance:FindFirstAncestorWhichIsA("Workspace") is false, or detect stream-out. If the part must always be available, put it in a Model whose ModelStreamingMode is Persistent, and use that sparingly because persistent models never stream out and keep using memory. Self-check: In a streaming-enabled place, walk away until a tracked part streams out, move that part on the server, and compare the client's cached position with the server position.
- **[Cloning, destroying or reparenting a Roblox instance only on the client desynchronizes streaming](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_roblox52_client_only_clone_or_destroy_desyncs_streaming` ([D07 shard](../../ontology/shards/D07.jsonl)). Treat client-side desynchronization as an exception. Make changes that must persist on the server, and audit client scripts for local Clone, Destroy or reparent calls on server-owned instances. Self-check: On a client, clone, destroy and reparent server-owned instances locally, then move the player away and back so streaming runs, and compare the client world with the server.
- **[Roblox NPCs spend performance on Humanoid states and Humanoids they do not need](../../textbook/domains/D13-performance-and-platform-optimization.md):** `ch_roblox52_unused_humanoid_states_and_static_npcs` ([D13 shard](../../ontology/shards/D13.jsonl)). Disable unused states with Humanoid:SetStateEnabled, for example disable Climbing for an NPC that never climbs ladders. For static NPCs, use an AnimationController instead of a Humanoid. For many NPCs, play animations on the client, pool NPC models, and spawn NPCs only when players are nearby. Self-check: Profile a scene with many NPCs in the MicroProfiler, then disable unused states and replace static Humanoids with AnimationControllers, and compare the stepHumanoid and stepAnimation scopes.
- **[Roblox scenes lose frame rate from shadow casting and overlapping transparency](../../textbook/domains/D13-performance-and-platform-optimization.md):** `ch_roblox52_shadow_casting_and_transparency_overdraw` ([D13 shard](../../ontology/shards/D13.jsonl)). Turn off BasePart.CastShadow on small or distant parts where shadows are unlikely to be seen, and turn off Light.Shadows on lights that do not need to cast shadows. Limit light range and angle, and use fewer lights. Reduce layered transparency. Disabling CastShadow can cause shadow artifacts, so check the result visually. Self-check: Measure frame time in the heavy area before and after reducing shadow casters and overlapping transparency, on the target device quality level.
- **[Roblox meshes use extra memory because of precise collision fidelity](../../textbook/domains/D13-performance-and-platform-optimization.md):** `ch_roblox52_precise_collision_fidelity_memory` ([D13 shard](../../ontology/shards/D13.jsonl)). Use Box for small or non-interactive objects, and Box or Hull for small to medium objects depending on shape. For large complex objects, build custom collisions from invisible parts when possible. For objects that do not need collisions, disable collisions and still use Box or Hull. In Studio, show collision geometry with Collision fidelity in the Visualization Options widget, or filter the Explorer with CollisionFidelity=PreciseConvexDecomposition. Self-check: Count meshes with precise collision fidelity, switch suitable meshes to Box or Hull, and compare PhysicsParts memory.

## Wave 53 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A Roblox Studio Network Simulator preset does not change the playtest until Apply is selected](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_roblox53_network_simulator_preset_not_applied_until_apply` ([D14 shard](../../ontology/shards/D14.jsonl)). Select Apply after choosing a preset or editing values, then confirm the change with the ping shown in the Developer Console. Network Simulator is a Studio beta feature enabled under File, Beta Features. Self-check: Choose a preset without applying it, check the ping, then select Apply and check the ping again.
- **[The Roblox Studio Ideal Fiber preset is not a zero-delay baseline](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_roblox53_ideal_fiber_preset_adds_latency` ([D14 shard](../../ontology/shards/D14.jsonl)). For a zero-added-delay comparison, set every Network Simulator value to 0 as a custom configuration and apply it. Self-check: Apply Ideal Fiber and measure round-trip ping, then apply a custom configuration with all values at 0 and measure again.
- **[A Roblox Sound with a high Volume is overwhelming](../../textbook/domains/D10-vfx-audio-and-game-feel.md):** `ch_roblox53_sound_volume_above_two_overwhelming` ([D10 shard](../../ontology/shards/D10.jsonl)). Keep Volume modest for loud sources, and control groups of sounds with a SoundGroup. Self-check: Play each sound at its configured Volume on headphones and speakers at a normal device volume, and compare with the other sounds in the game.

## Wave 54 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Luau compiler constant folding miscompiles table fields mutated through if-local or while-local aliases](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_luau54_table_constant_folding_ignores_if_while_local_alias` ([D15 shard](../../ontology/shards/D15.jsonl)). Ensure Luau runtime/tooling is at version 0.751 or later (contains pull request #3166, merged 2026-12-02). On older Luau builds, bind the alias before the if/while statement instead of using inline if-local/while-local. Self-check: Run a Luau test that initializes a table field, mutates it through 'if local u = t then u.x = 2 end', and asserts t.x == 2 at O2 optimization.
- **[Luau strict type checker rejects forward references to class types declared later in the file](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_luau54_class_type_forward_reference_broken` ([D15 shard](../../ontology/shards/D15.jsonl)). Update Luau / luau-analyze to version 0.751 or later (contains pull request #3151, merged 2026-11-23) restoring class type forward references. Self-check: Run luau-analyze in strict mode on two mutually referencing class type declarations.
- **[Luau generalized iteration silently allows iterating over a union containing non-table primitives](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_luau54_generalized_iteration_union_non_table_unsound` ([D15 shard](../../ontology/shards/D15.jsonl)). Update to Luau 0.751 or later with flag LuauTypeCheckGeneralizedIterationSoundness (pull request #3090), and explicitly narrow union values with type(t) == 'table' before iterating. Self-check: Run luau-analyze on 'local function foo(t: boolean | number | vector | {}) for i, v in t do end end' with generalized iteration soundness enabled.
- **[Older Rojo upload commands use a legacy endpoint that misses Roblox asset permissions and pipeline checks](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_rojo54_upload_legacy_endpoint_bypasses_asset_pipeline` ([D15 shard](../../ontology/shards/D15.jsonl)). Update Rojo CLI to v7.8.1 or later (contains pull request #1355, merged 2026-12-08) so uploads route through Roblox's current asset pipeline. Self-check: Check 'rojo --version' in CI and run a staging 'rojo upload' to confirm asset permissions apply cleanly.
- **[Rojo first sync of Roblox LocalizationTables produces non-deterministic CSV field ordering](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_rojo54_localization_csv_column_order_spurious_diff` ([D15 shard](../../ontology/shards/D15.jsonl)). Update Rojo to v7.8.1 or later (contains pull request #1333, paired with rbx-dom #668) to guarantee consistent CSV field ordering. Self-check: Run 'rojo build' twice on a project containing LocalizationTables CSVs and compare the serialized entries.
- **[Rojo syncback panics when a Roblox place contains instances with AssetContentMap properties](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_rojo54_syncback_panics_on_assetcontentmap_property` ([D07 shard](../../ontology/shards/D07.jsonl)). Update Rojo to v7.8.1 or later, which includes pull request #1388 handling AssetContentMap in hash_variant and variant_eq so syncback records changes cleanly. Self-check: Run 'rojo syncback' on a .rbxl place containing an instance with an AssetContentMap property.
- **[Rojo live serve crashes in ChangeProcessor when a world folder is deleted before its child events arrive](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_rojo54_change_processor_crash_dir_removed_before_children` ([D07 shard](../../ontology/shards/D07.jsonl)). Update Rojo to v7.8.1 or later, which includes pull request #1381 fixing ChangeProcessor when a directory is removed before its children. Self-check: Run 'rojo serve' and recursively delete a nested level folder (rm -rf) or switch git branches.

## Wave 55 troubleshooting

Added by Wave 55 thin-coverage research (January 2, 2027).

- **[Luau 'block too big' allocation error hides which type exceeded its maximum byte limit](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_luau55_block_too_big_error_lacks_type_and_limit` ([D04 shard](../../ontology/shards/D04.jsonl)). Update to Luau 0.751 or later (merged in pull request #2579), which reports 'memory allocation error: [string/buffer/userdata] too big (exceeds maximum of X bytes)'. On older runtimes, guard buffer.create and string allocations against MAX_BUFFER_SIZE before allocating. Self-check: Call buffer.create with a size exceeding the runtime limit in a pcall and inspect the returned error message.
- **[Luau typechecker accepts arbitrary strings as the first argument to select() instead of number | '#'](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_luau55_select_first_arg_accepts_arbitrary_string` ([D04 shard](../../ontology/shards/D04.jsonl)). Update to Luau 0.751 or later (pull request #3081, gated behind the LuauNarrowSelectSignature fast flag), which narrows select's first argument to number | '#'. Self-check: Run luau-analyze in --!strict mode on a file calling select('bad', 1, 2) with LuauNarrowSelectSignature enabled.
- **[Rojo Studio plugin fails to connect when a creator pastes a full http:// or https:// URL without manually overriding the port](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_rojo55_plugin_pasted_http_url_port_mismatch` ([D04 shard](../../ontology/shards/D04.jsonl)). On Rojo v7.8.1 and earlier, strip the scheme and trailing slash and enter host and port manually. Pull request #1375 (merged on master after v7.8.1, unreleased) automatically sets HTTP/HTTPS URL ports and trims trailing slashes in parseAddress.lua. Self-check: Paste an https://host/ address into the Rojo Studio plugin connection dialog and verify the resolved host and port.
- **[Rojo serve exposes an unauthenticated local HTTP API vulnerable to DNS rebinding and accidental LAN exposure](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_rojo55_serve_exposed_http_api_dns_rebinding` ([D04 shard](../../ontology/shards/D04.jsonl)). Update to Rojo v7.7.0 or later (verified in v7.8.1, pull request #1270), which enforces Origin/Host validation against DNS rebinding and warns explicitly when serving on a non-loopback address. Self-check: Start rojo serve on 127.0.0.1 and send an HTTP request with a spoofed Host header (e.g., Host: evil.example).
- **[Rojo Studio plugin 'Check for Updates' toggle silently does nothing when api.github.com is blocked in Studio permissions](../../textbook/domains/D01-creator-intent-and-onboarding.md):** `ch_rojo55_plugin_update_check_silent_when_github_blocked` ([D01 shard](../../ontology/shards/D01.jsonl)). Update to Rojo v7.7.1 or later (verified in v7.8.1, pull request #1297), which locks the 'Check for Updates' setting with clear status feedback when api.github.com access is denied. Self-check: Deny api.github.com in Roblox Studio's Manage Plugins HTTP permissions for Rojo and open Rojo's Settings tab.
- **[luau-lsp flags assigning nil to nil-able Roblox Instance properties (Adornee, Part0, NextSelectionUp) as a type error](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_luaulsp55_nilable_instance_properties_rejected_as_type_error` ([D04 shard](../../ontology/shards/D04.jsonl)). On luau-lsp 1.71.0 and earlier, use a temporary type cast (nil :: any) or custom definition override. Pull request #1722 (merged on main after 1.71.0, unreleased) marks verified nil-able Instance properties as optional in the generated Roblox type definitions. Self-check: Run luau-lsp analyze on a --!strict script that assigns BillboardGui.Adornee = nil and GuiObject.NextSelectionUp = nil.
- **[luau-lsp crashes with a use-after-free in autocomplete after a required module file is deleted or renamed](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_luaulsp55_autocomplete_uaf_crash_after_module_deleted` ([D04 shard](../../ontology/shards/D04.jsonl)). Update to luau-lsp 1.71.0 or later (pull request #1649), which properly invalidates module references when a required file is erased. Self-check: Open foo.luau requiring ./required, trigger autocomplete, delete required.luau, and type in foo.luau.
- **[luau-lsp analyze crashes in CI when both sourcemap and workspace diagnostics are enabled](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_luaulsp55_analyze_crashes_with_sourcemap_and_workspace_diagnostics` ([D04 shard](../../ontology/shards/D04.jsonl)). Update to luau-lsp 1.71.0 or later (pull request #1669), which fixes CLI initialization order when sourcemap and workspace diagnostics are combined. Self-check: Run luau-lsp analyze --sourcemap=sourcemap.json with workspace diagnostics enabled in settings.
- **[StyLua sort_requires moves dependent requires above 'local require = require(...)' and breaks module loading](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_stylua55_sort_requires_reorders_custom_require_shadowing` ([D04 shard](../../ontology/shards/D04.jsonl)). Update to StyLua v2.7.0 or later (pull request #1185), which keeps 'local require = require(...)' ahead of the require statements that call it. Self-check: Format a Luau file defining 'local require = require(loader)' followed by alphabetically earlier require('Alpha') calls using stylua --sort-requires.
- **[StyLua panics with 'unknown node DoubleSlash' on Luau floor division (//) when built with only the luau Cargo feature](../../textbook/domains/D04-engine-selection-and-toolchains.md):** `ch_stylua55_floor_division_panic_with_luau_only_feature` ([D04 shard](../../ontology/shards/D04.jsonl)). Update to StyLua v2.7.0 or later (pull request #1192), which enables DoubleSlash trivia handling when the luau feature is active. Self-check: Run a luau-feature StyLua binary on a file containing 'local x = a -- comment\n // b'.
- **[Wally publish exits with code 0 even when the package registry rejects the upload](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_wally55_publish_exits_zero_on_registry_rejection` ([D16 shard](../../ontology/shards/D16.jsonl)). Update to Wally v0.4.0-alpha.1 or later (pull request #274), which bails with a non-zero exit code when response.status().is_success() is false. On older Wally releases, parse stdout for 'Error:' in CI scripts. Self-check: Run wally publish against a mock or rejected package version in CI and inspect $?.
- **[Roblox Creator Dashboard locks experience genre changes for 30 days after each update](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox55_experience_genre_change_30_day_cooldown` ([D16 shard](../../ontology/shards/D16.jsonl)). Validate genre and subgenre classification against Roblox's official Experience Genres taxonomy before public launch, and schedule any genre re-categorization at least 30 days apart. Self-check: Include a pre-launch checklist item verifying the selected Roblox experience genre and subgenre against Creator Docs before publishing.
- **[Roblox Extended Services DataStore storage quota starts at a 500 MB base (+ 1 MB per lifetime player), not 100 MB](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox55_extended_services_datastore_storage_base_500mb` ([D16 shard](../../ontology/shards/D16.jsonl)). Budget DataStore storage against the verified formula 500 MB + (1 MB * lifetime players) and monitor per-player save payload sizes so growth stays below 1 MB per lifetime player. Self-check: Measure serialized DataStore payload size per player across 100 test saves and compare projected storage against 500 MB + 1 MB * lifetime players.
- **[Roblox UIDragDetector scripted drag handlers fail when referencing nonexistent Enum.UIDragDetectorDragSpace.Relative instead of DragRelativity](../../textbook/domains/D11-ui-ux-input-and-accessibility.md):** `ch_roblox55_uidragdetector_dragrelativity_vs_dragspace_enum` ([D11 shard](../../ontology/shards/D11.jsonl)). Set detector.DragStyle = Enum.UIDragDetectorDragStyle.Scriptable and detector.DragRelativity = Enum.UIDragDetectorDragRelativity.Relative when a custom drag callback returns offsets relative to drag start. Self-check: Attach a Scriptable UIDragDetector with DragRelativity = Enum.UIDragDetectorDragRelativity.Relative to a Frame and drag it across the viewport.

## Wave 56 troubleshooting

Added by Wave 56 thin-coverage research (January 2, 2027).

- **[Roblox physics tuning copied from metric values is wrong because of stud, RMU and gravity units](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox56_units_stud_rmu_and_default_gravity` ([D02 shard](../../ontology/shards/D02.jsonl)). Convert with the Roblox units tables before tuning velocities, forces, stiffness and damping, and decide deliberately whether to keep the default gravity or set Workspace.Gravity to 35 for realistic falls. Self-check: Review physics constants in scripts against the Roblox units conversion tables.
- **[Regular content updates become unsustainable when each release needs new systems](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox56_content_cadence_needs_existing_systems` ([D02 shard](../../ontology/shards/D02.jsonl)). Plan cadenced releases as art-based variations on existing systems, such as pets, items, maps or quests, choose content players regularly want using analytics and feedback, and keep new systems for larger expansions. Self-check: For each planned update, list whether it needs new systems or only new assets for existing systems.
- **[A paper prototype seems fun but the digital version is not](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox56_paper_prototype_false_positives` ([D02 shard](../../ontology/shards/D02.jsonl)). Use paper prototypes for quick system and UI exploration, then confirm the fun in a playable Studio or engine prototype before committing to production. Self-check: After a paper prototype playtest, build a small digital prototype of the same mechanic and playtest it on the target device.
- **[Luau reports a type error because a ~= nil check leaves (string?) & ~nil](../../textbook/domains/D05-programming-architecture-and-scripting.md):** `fm_luau56_not_nil_refinement_of_blocked_type_not_simplified` ([D05 shard](../../ontology/shards/D05.jsonl)). Use Luau 0.748 or later, which includes pull request #3027; the ~nil case now waits on blocked types and unsolved type functions. Self-check: Run the type checker on the reproduction in pull request #3027.
- **[Luau treats (error)(...) or (assert)(false) as not terminating the function](../../textbook/domains/D05-programming-architecture-and-scripting.md):** `fm_luau56_grouped_error_call_loses_terminating_behavior` ([D05 shard](../../ontology/shards/D05.jsonl)). Use Luau 0.748 or later, which includes pull request #2694 and unwraps grouping around the callee. Or remove the parentheses around error or assert. Self-check: Type-check a function whose body is (error)("message") and is annotated to return never.
- **[SUPRA-Tex single-image 3D output has wrong hidden sides, extra geometry or stretched texture](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_supra_tex56_single_image_glb_needs_multiview_checks` ([D08 shard](../../ontology/shards/D08.jsonl)). Check the printed silhouette IoU and treat values below 0.9 as a warning, try --geometry-scale-search or another --seed, clean extra geometry and retexture with texturing.py, and render the GLB from front, back and sides, checking lettering for mirroring, before delivery. Prefer an RGBA input with a clean alpha. Self-check: Render the generated GLB from at least four sides and read the silhouette IoU from the run log.
- **[Roblox console players cannot see or reach parts of the UI](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox56_console_ui_tv_safe_area_and_controller_navigation` ([D15 shard](../../ontology/shards/D15.jsonl)). Use relative sizes and positions, keep important UI in TV-safe areas, make every interactive element reachable with directions, select and back, and show device-matching button icons with InputActionLabel or UserInputService:GetImageForKeyCode(). Self-check: Play the game with a controller on a console or console emulation and try to reach every menu item, checking edges.
- **[SUPRA-Tex looks MIT-licensed but its material adapter is non-commercial](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_supra_tex56_material_adapter_qwen_research_license_non_commercial` ([D15 shard](../../ontology/shards/D15.jsonl)). Treat SUPRA-Tex material generation as non-commercial unless a separate commercial license is obtained from Qwen, and check DINOv3 terms. For commercial game assets, use a commercially licensed pipeline or get permission first. It needs Linux, an NVIDIA GPU and CUDA 12.4, or the Colab notebooks. Self-check: Read the license files for each SUPRA-Tex component before using outputs in a commercial game.
- **[Getty images are used as free game art without checking the Open Content mark](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_getty56_open_content_cc0_marked_items_only` ([D15 shard](../../ontology/shards/D15.jsonl)). Use only items marked as Open Content, do not suggest or imply Getty endorsement, and optionally credit 'Digital image courtesy of Getty's Open Content Program.' The program reports over 160,000 images since 2013. Self-check: For each Getty image in the asset list, record that it shows the CC0 Open Content mark and check for visible trademarks or people.

## Wave 57 troubleshooting

Added by Wave 57 thin-coverage research (January 2, 2027).

- **[Roblox glTF export omits animations or blocks assets without export permission](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox57_gltf_export_animation_and_permissions` ([D08 shard](../../ontology/shards/D08.jsonl)). Export and retain animation separately from the original 3D authoring file. Export only assets uploaded by the user or group, or meshes and images explicitly shared with them. Self-check: Before an export, classify every asset in the model by ownership and sharing, and inspect the exported file for missing animation data.
- **[Roblox package ownership cannot be transferred after creation](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox57_package_owner_cannot_transfer` ([D17 shard](../../ontology/shards/D17.jsonl)). Decide which user or group should own the shared asset before converting it into a package, and create team packages under the group. Self-check: List packages in the project and record each package asset ID and owning user or group.
- **[Roblox Studio plugin edits have no effect because the original script copy was edited](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox57_plugin_debug_edits_wrong_script` ([D17 shard](../../ontology/shards/D17.jsonl)). Enable Plugin Debugging Enabled, delete the original script from ServerStorage, edit the plugin under PluginDebugService, and use Save and Reload Plugin. Self-check: Make a distinguishable change to the plugin in PluginDebugService, save and reload it, and click its toolbar button.
- **[Older Wally lockfiles record only shared dependencies](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_wally57_lockfile_missing_realm_dependencies` ([D15 shard](../../ontology/shards/D15.jsonl)). Update to Wally 0.3.2 or later, rerun wally install, review the expanded lockfile, and commit it. Self-check: Regenerate the lockfile with Wally 0.3.2 or later in a clean checkout containing shared, server, and client dependencies, and compare the lockfile with the committed copy.
- **[Roblox runtime boolean geometry disappears or snaps back to an old position](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_roblox57_boolean_result_placement_moving_parts` ([D07 shard](../../ontology/shards/D07.jsonl)). Wrap the operation in pcall. On success, parent returned parts alongside the main part, copy the current main-part CFrame and Anchored state, then remove the original parts. Keep the originals if the operation fails. Self-check: Perform a subtraction on a stationary part and a moving part, and simulate a failed operation. Count visible parts and compare positions.
- **[Roblox destructible or modified level geometry loses attachments and constraints](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_roblox57_boolean_preserve_constraints` ([D07 shard](../../ontology/shards/D07.jsonl)). Before destroying the originals, call GeometryService:CalculateConstraintsToPreserve() and apply its recommendations for attachments, constraints, NoCollisionConstraint, and WeldConstraint. Alternatively substitute the new geometry into the existing part with PartOperation:SubstituteGeometry() or MeshPart:ApplyMesh() when supported. Self-check: Cut a test assembly containing an attachment constraint, a weld, and a no-collision constraint, then inspect the resulting connections and run physics.
- **[Complex Roblox boolean operations simplify the mesh or fail](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_roblox57_boolean_triangle_limit` ([D07 shard](../../ontology/shards/D07.jsonl)). Split large generated geometry into smaller groups, combine nearby overlapping parts, and leave separate disconnected details as individual objects. Self-check: Run the generator on its densest expected inputs and record operation errors and triangle counts for every resulting part.
- **[Client-side Roblox boolean changes do not appear for other players](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_roblox57_boolean_client_replication` ([D07 shard](../../ontology/shards/D07.jsonl)). Run authoritative level changes on the server. Use client-side operations only for local effects on client-created objects. Self-check: Perform one shared geometry change on the server and one local effect on a client with two connected clients.
- **[Roblox union colors ignore the combined part color or look different than expected](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox57_union_face_colors` ([D08 shard](../../ontology/shards/D08.jsonl)). Choose the input with the desired overall properties as the main part. Leave PartOperation.UsePartColor disabled to retain individual face colors, or enable it to make the entire result use the part color. Self-check: Union parts with different colors and materials, reversing the choice of main part, and compare captures with UsePartColor on and off.
- **[Roblox distant-view streaming retains or removes objects differently than expected](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_roblox57_frustum_streamout_persistence` ([D07 shard](../../ontology/shards/D07.jsonl)). Choose Workspace.StreamOutBehavior deliberately, and make client scripts handle streamed-out instances by rediscovering them when they return. Do not assume every streamed instance remains available for the session. Self-check: Enable frustum streaming, look at a distant object, turn away, and record whether the object remains on the client under each StreamOutBehavior.
- **[Roblox long-distance frustum streaming stops on low graphics or low frame rates](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_roblox57_frustum_low_graphics_disabled` ([D07 shard](../../ontology/shards/D07.jsonl)). Keep critical navigation targets available through another route, such as a replication focus or an on-screen objective indicator, and reduce scene cost so slower devices sustain a longer draw distance. Enable scope streaming on the server during the equip animation to avoid the Automatic mode activation delay. Self-check: Test distant navigation at high and low graphics quality, and equip a scoped weapon while both idle and moving.
- **[Roblox model imported only into inventory lacks permission for the current game](../../textbook/domains/D15-safety-compliance-licensing-and-privacy.md):** `ch_roblox57_importer_inventory_only_permissions` ([D15 shard](../../ontology/shards/D15.jsonl)). When importing for a specific game, decide whether that game should receive access. If an inventory-only import is needed for the game later, explicitly share the restricted asset and its dependent assets with that game. Self-check: Import one test asset with Add to Workspace enabled and another with it disabled, then compare the asset permissions and load both assets in the game.
- **[Roblox texture atlas increases texture streaming memory for unrelated objects](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox57_texture_streaming_atlas_cost` ([D08 shard](../../ontology/shards/D08.jsonl)). Prefer individual textures unless the atlas is applied to batchable parts. Maintain nearly uniform texel density across UV-mapped meshes, and manually budget textures for instance types that texture streaming does not support. Self-check: Compare texture memory and load volume for an atlas build and an individual-texture build while bringing one object close to the camera; calculate texel density per UV island.
- **[Roblox Assistant ignores a custom skill or applies it to the wrong project](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox57_assistant_skill_discovery` ([D17 shard](../../ontology/shards/D17.jsonl)). Give each custom skill a unique lowercase name without rbx-, write a description stating both what it does and when to use it, and state any project restrictions in the instructions. Disable enabled when the skill should not run. Self-check: Parse all custom skill frontmatter and send matching and nonmatching requests to Assistant, checking the Loaded skill indicator.
- **[Roblox daily quests expire before players can reasonably finish them](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox57_daily_quest_scope` ([D02 shard](../../ontology/shards/D02.jsonl)). Use daily quests only for short objectives achievable in one play session with modest rewards. Put multi-session objectives into regular quest chains or achievements. As a player-friendly implementation policy, preserve earned progress and avoid penalties when a player skips an optional daily quest. Self-check: Simulate shortened play sessions across daily reset boundaries and record completion, expiration, and total rewards per day.
- **[An automated formatter should be checked for changes to Luau comments and escaped strings](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox57_stylua_preserve_comments_and_escapes` ([D17 shard](../../ontology/shards/D17.jsonl)). Use a current pinned StyLua version, and make agent formatting checks compile the formatted script and compare literal values. Keep representative comment and escaped-string fixtures in the formatter test suite. Self-check: Format fixtures containing inline comments, long expressions with trailing comments, and strings with consecutive backslashes and quotes; compile each result and compare evaluated string values.

## Wave 58 troubleshooting

Added by Wave 58 thin-coverage research (January 2, 2027).

- **[Changing a Roblox player's movement or camera mode from a LocalScript fails](../../textbook/domains/D01-creator-intent-and-onboarding.md):** `ch_roblox58_player_movement_mode_server_only` ([D01 shard](../../ontology/shards/D01.jsonl)). Set DevComputerMovementMode and the matching touch properties from a server Script, for example when the player joins, and use a RemoteEvent if the client decides when the change happens. Self-check: Set DevComputerMovementMode from a LocalScript and from a server Script, and record errors and the resulting value on keyboard and touch emulation.
- **[Changing Roblox character appearance settings after spawn does nothing](../../textbook/domains/D01-creator-intent-and-onboarding.md):** `ch_roblox58_character_appearance_change_after_spawn` ([D01 shard](../../ontology/shards/D01.jsonl)). Set CanLoadCharacterAppearance before the character loads, or call Player:LoadCharacterAsync() after changing it to reload the character with the new appearance. Self-check: Change CanLoadCharacterAppearance after spawn, observe the avatar, then call LoadCharacterAsync() and observe again.
- **[Disabling the Roblox default PlayerModule leaves players unable to move or look](../../textbook/domains/D01-creator-intent-and-onboarding.md):** `ch_roblox58_default_player_module_disabled` ([D01 shard](../../ontology/shards/D01.jsonl)). Leave CreateDefaultPlayerModule enabled unless the game supplies its own camera and control scripts, and if it is disabled, add and test replacement controls for keyboard, touch and gamepad. Self-check: Playtest with CreateDefaultPlayerModule off on keyboard, touch emulation and gamepad, and check movement and camera control.
- **[Roblox landing logic runs too early because Humanoid.Jumping false is treated as landing](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox58_jumping_false_is_not_landing` ([D02 shard](../../ontology/shards/D02.jsonl)). Detect landing by listening for the Landed state through Humanoid.StateChanged, and use Jumping only for the start of a jump. Self-check: Jump from a high platform and log Jumping and StateChanged events with timestamps.
- **[Roblox HealthChanged does not fire when health rises at or above MaxHealth](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox58_healthchanged_skips_heal_at_max_health` ([D02 shard](../../ontology/shards/D02.jsonl)). Do not rely on HealthChanged for heals that start at or above MaxHealth. Clamp health to MaxHealth, and update full-health UI from the code that applies the heal or from GetPropertyChangedSignal if that path is needed. Self-check: Set health to MaxHealth, apply a heal, and record whether HealthChanged fires.
- **[Roblox 3D sounds go silent when the sound listener object is nil](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox58_listener_object_nil_silences_3d_sounds` ([D02 shard](../../ontology/shards/D02.jsonl)). Set ListenerType to ObjectPosition or ObjectCFrame and assign ListenerObject to a BasePart or Attachment before expecting object-based listening. If the object is destroyed, assign a new listener or restore the default listener type. Self-check: Set ListenerType to ObjectPosition with ListenerObject nil, then with a valid part, and record whether a nearby 3D sound is heard.
- **[A Roblox client path fails because the destination object is not streamed in](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_roblox58_client_path_to_unstreamed_destination` ([D03 shard](../../ontology/shards/D03.jsonl)). For client-side paths, use the position of a BasePart inside a persistent model, which loads soon after the player joins and never streams out, and wait for Workspace.PersistentLoaded before reading it. Self-check: On a streaming-enabled place, compute a client path to a distant non-persistent object and to a persistent marker, before and after PersistentLoaded.
- **[Setting Roblox Player.TeamColor to an unused color leaves the player teamless](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_roblox58_teamcolor_without_matching_team` ([D03 shard](../../ontology/shards/D03.jsonl)). Set Player.Team to the Team instance instead of Player.TeamColor, and if TeamColor is used, verify that a Team with that BrickColor exists. Self-check: Set TeamColor to a color no Team uses, then set Player.Team, and record Player.Team.
- **[A Roblox ProximityPrompt never appears because of its parent](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_roblox58_proximity_prompt_invalid_parent` ([D03 shard](../../ontology/shards/D03.jsonl)). Parent the prompt to a BasePart or Attachment, or to a Model whose PrimaryPart is set, and keep that parent in Workspace. Self-check: Parent prompts to a part, an attachment, a model with PrimaryPart, and a model without PrimaryPart, and record whether each prompt appears.
- **[Nearby Roblox prompts hide each other because of Exclusivity](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_roblox58_proximity_prompt_exclusivity_hides_prompts` ([D03 shard](../../ontology/shards/D03.jsonl)). Set Exclusivity to AlwaysShow on prompts that must remain visible beside others, or give competing prompts different KeyboardKeyCode values if OnePerButton is intended. Self-check: Place two prompts with the same key close together, test default Exclusivity and AlwaysShow, and record which prompts are visible.
- **[Roblox UIGridLayout ignores scripted Size and Position of grid items](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_roblox58_uigridlayout_overrides_sibling_size_position` ([D03 shard](../../ontology/shards/D03.jsonl)). Set item size with UIGridLayout.CellSize instead of each sibling's Size, and control order with LayoutOrder or Name. Use UISizeConstraint if an item must span multiple cells. Self-check: Set Size and Position on a child of a UIGridLayout, then set CellSize, and record the displayed size and position.
- **[A Roblox DragDetector set to RunLocally does not replicate drags to the server](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_roblox58_dragdetector_runlocally_not_replicated` ([D03 shard](../../ontology/shards/D03.jsonl)). Leave RunLocally false when drags must be shared. If RunLocally is true for responsiveness, send the resulting changes to the server with a RemoteEvent and validate them there. Self-check: Drag an object with RunLocally false and true, and compare the server and other clients.
- **[Roblox ComputeRawPathAsync throws when MaxDistance is greater than 512](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_roblox58_compute_raw_path_maxdistance_limit` ([D03 shard](../../ontology/shards/D03.jsonl)). Keep MaxDistance at or below 512 when calling ComputeRawPathAsync, and wrap the call in pcall so a bad argument does not stop the script. Self-check: Call ComputeRawPathAsync with MaxDistance 512 and 513, and record errors.
- **[A Roblox CanvasGroup clips children even when clipping is turned off](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox58_canvasgroup_always_clips_descendants` ([D08 shard](../../ontology/shards/D08.jsonl)). Keep overflowing decorations outside the CanvasGroup, or enlarge the CanvasGroup so descendants fit inside its bounds. Self-check: Place a child that extends past the CanvasGroup bounds and record whether it is clipped.
- **[A Roblox CanvasGroup does not fade or tint as a group](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox58_canvasgroup_flattening_needs_sibling_zindex` ([D08 shard](../../ontology/shards/D08.jsonl)). Set the ScreenGui or other LayerCollector ZIndexBehavior to Sibling when using CanvasGroup group transparency or color. Self-check: Compare CanvasGroup group transparency under Global and Sibling ZIndexBehavior.
- **[A Roblox CanvasGroup renders blank when its texture memory cap is exceeded](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox58_canvasgroup_blank_when_memory_cap_exceeded` ([D08 shard](../../ontology/shards/D08.jsonl)). Use CanvasGroup sparingly, keep its size static, and check the UI on low quality levels. If the group goes blank, reduce size or stop using CanvasGroup for that panel. Self-check: Show a large CanvasGroup at low quality and record whether it renders blank.
- **[A Roblox UIGradient does not color child UI objects](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox58_uigradient_does_not_apply_to_descendants` ([D08 shard](../../ontology/shards/D08.jsonl)). Add a UIGradient to each object that should show the gradient, or place the gradient under a CanvasGroup if the whole group should be affected. Self-check: Parent a UIGradient to a frame with child labels and record which objects show the gradient.
- **[A Roblox UIGradient does not apply to a ScrollingFrame or TextBox](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox58_uigradient_unsupported_on_scrollingframe` ([D08 shard](../../ontology/shards/D08.jsonl)). Put the gradient on a supported child or background Frame behind the ScrollingFrame or TextBox, instead of parenting UIGradient directly to the unsupported object. Self-check: Parent UIGradient to a ScrollingFrame and to a Frame, and record whether the gradient appears.
- **[A Roblox UICorner does not round a ScrollingFrame](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox58_uicorner_not_applied_to_scrollingframe` ([D08 shard](../../ontology/shards/D08.jsonl)). Place the ScrollingFrame inside a rounded Frame, or use a 9-slice image for rounded decorative borders. Self-check: Parent UICorner to a ScrollingFrame and to a wrapper Frame, and record whether corners are rounded.
- **[Roblox TextSize changes do nothing while TextScaled is enabled](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox58_textscaled_ignores_textsize` ([D08 shard](../../ontology/shards/D08.jsonl)). Turn TextScaled off before setting TextSize, or control scaled text with a UITextSizeConstraint. Prefer AutomaticSize when the UI should grow to fit the text. Self-check: Enable TextScaled, change TextSize, and record the displayed size.
- **[A Roblox typewriter effect does not reflow as characters appear](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox58_maxvisiblegraphemes_keeps_full_layout` ([D08 shard](../../ontology/shards/D08.jsonl)). Use MaxVisibleGraphemes for typewriter reveals that should keep the final layout, and set it to -1 to show all text. If the layout must grow with revealed text, change the Text itself instead. Self-check: Reveal centered text with MaxVisibleGraphemes and compare positions with the fully visible text.
- **[Changing Roblox Trail.MinLength does not change segments already drawn](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox58_trail_minlength_affects_only_new_segments` ([D08 shard](../../ontology/shards/D08.jsonl)). Set MinLength before the trail is drawn, or clear the trail before expecting the new spacing to apply to the whole trail. Self-check: Draw a trail, change MinLength, and compare old and new segments.
- **[Roblox Lighting fog settings seem missing when an Atmosphere is present](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_roblox58_legacy_fog_hidden_by_atmosphere` ([D08 shard](../../ontology/shards/D08.jsonl)). Adjust Atmosphere properties for atmospheric fog, or remove the Atmosphere if legacy Lighting fog properties are required. Self-check: Add an Atmosphere and check whether legacy fog properties are available, then remove it and check again.
- **[Roblox tags set by a LocalScript are overwritten when tags replicate](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox58_client_tags_overwritten_by_server_replication` ([D17 shard](../../ontology/shards/D17.jsonl)). Treat server tags as authoritative. Keep client-only markers in a local table or attribute that the server does not replicate, or apply client tags again after streaming and server tag changes. Self-check: Add a client tag, then change a different server tag on the same instance, and stream the instance out and back, recording the client's tags.
- **[Roblox code assumes property replication arrives before a remote event](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox58_next_generation_replication_order` ([D17 shard](../../ontology/shards/D17.jsonl)). Send the needed values in the remote event payload, or wait until the property change is observed, instead of assuming the property arrives before the event. Self-check: With NextGenerationReplication enabled, fire a remote after changing a property and record whether the client sees the new value when the event arrives.
- **[Roblox client code runs before persistent models have been sent](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox58_loaded_does_not_mean_persistent_models_ready` ([D17 shard](../../ontology/shards/D17.jsonl)). Wait for Workspace.PersistentLoaded before client code depends on persistent models, rather than using only game.Loaded. Self-check: On a streaming-enabled client, check for persistent models at Loaded and again at PersistentLoaded.
- **[Assigning Roblox Workspace.CurrentCamera destroys other cameras in Workspace](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox58_currentcamera_assignment_destroys_other_cameras` ([D17 shard](../../ontology/shards/D17.jsonl)). Store extra cameras outside Workspace, such as in a Folder, and parent a camera to Workspace only when it should become current. Avoid setting CurrentCamera to nil. Self-check: Create two cameras in Workspace, assign CurrentCamera to one, and record whether the other still exists.
- **[Roblox Massless is ignored when the part is its own assembly root](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox58_massless_ignored_on_assembly_root` ([D17 shard](../../ontology/shards/D17.jsonl)). Weld massless parts to a part that has mass, and make sure the massless part is not the assembly root unless every part in the assembly is massless. Self-check: Set Massless on a lone part and on a part welded to a heavier part, and compare assembly mass.
- **[Roblox bans tested in Studio do not apply to the published game](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox58_banasync_studio_tests_not_production` ([D17 shard](../../ontology/shards/D17.jsonl)). Verify ban behavior on a production server with a test account, and do not treat a Studio ban as proof that live bans work. Keep BanningEnabled in mind, since it controls whether banning is enabled. Self-check: Call BanAsync in a Studio test and on a production test server, and record whether the ban applies in the live experience.
- **[Roblox climbing animation stays on because Humanoid.Climbing may not fire speed 0](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_roblox58_climbing_event_may_not_report_stop` ([D02 shard](../../ontology/shards/D02.jsonl)). Detect the end of climbing with Humanoid.StateChanged and check whether the new state is Climbing, instead of waiting for Climbing to report speed 0. Self-check: Climb a ladder and step off, logging Climbing speeds and StateChanged states.
- **[Roblox swimming state stays active because Humanoid.Swimming may not fire speed 0](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_roblox58_swimming_event_may_not_report_stop` ([D03 shard](../../ontology/shards/D03.jsonl)). Detect leaving the water with Humanoid.StateChanged rather than waiting for Swimming to report speed 0. Self-check: Swim out of Terrain water and log Swimming speeds and StateChanged states.
- **[Roblox AutoAssignable teams become uneven after players leave](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_roblox58_autoassignable_does_not_rebalance_on_leave` ([D03 shard](../../ontology/shards/D03.jsonl)). If teams must stay balanced after players leave, rebalance explicitly by setting Player.Team, for example by moving players from the larger team. Do not use the deprecated Teams:RebalanceTeams(). Self-check: Fill two AutoAssignable teams, remove players from one team, and record team sizes before and after a new player joins.
- **[Roblox camera framing changes on resize depending on FieldOfViewMode](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_roblox58_camera_fov_mode_changes_visible_view_on_resize` ([D03 shard](../../ontology/shards/D03.jsonl)). Choose Camera.FieldOfViewMode for the framing the game needs, and recheck important UI and sightlines after orientation or viewport changes. Remember FieldOfView is in degrees, not radians. Self-check: Set FieldOfViewMode to Vertical and Diagonal, resize or rotate the viewport, and record vertical and horizontal framing.
