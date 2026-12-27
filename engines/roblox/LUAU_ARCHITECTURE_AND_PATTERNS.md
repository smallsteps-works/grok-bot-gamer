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
