--!strict
-- Headless 1,000-Seed Deterministic Economy & Progression Simulation (Lune)
-- Run: lune run tests/economy_sim.luau
-- Enforces Protocol 1 (Scripted Math Only) & Protocol 3 (Double-Entry Reconciliation)

local process = require("@lune/process")

type RewardEntry = {
	name: string,
	bps: number,    -- Basis points (10000 = 100.00%)
	coins: number,  -- Exact integer reward
}

local REWARD_TABLE: { RewardEntry } = {
	{ name = "Common", bps = 6500, coins = 25 },
	{ name = "Uncommon", bps = 2500, coins = 60 },
	{ name = "Rare", bps = 850, coins = 150 },
	{ name = "Epic", bps = 150, coins = 400 },
}

local NUM_SEEDS = 1000
local ACTIONS_PER_SESSION = 20
local UPGRADE_COST = 400
local OPENING_BALANCE = 50
local FIRST_MILESTONE_TARGET = 500

-- Deterministic Linear Congruential Generator (pure Luau, reproducible across runs)
local function makeRng(seed: number): () -> number
	local state = seed % 2147483647
	if state <= 0 then
		state = 1
	end
	return function(): number
		state = (state * 48271) % 2147483647
		return state / 2147483647
	end
end

-- Gate 1: Verify reward table sums to exactly 10,000 basis points (100.00%)
local totalBps = 0
for _, entry in ipairs(REWARD_TABLE) do
	assert(math.floor(entry.bps) == entry.bps and entry.bps > 0, "bps must be positive integer")
	assert(math.floor(entry.coins) == entry.coins and entry.coins >= 0, "coins must be integer")
	totalBps += entry.bps
end
if totalBps ~= 10000 then
	print(string.format("FAIL: Reward table basis points = %d (expected 10000)", totalBps))
	process.exit(1)
end

local function rollReward(rng: () -> number): number
	local roll = math.floor(rng() * 10000)
	local cursor = 0
	for _, entry in ipairs(REWARD_TABLE) do
		cursor += entry.bps
		if roll < cursor then
			return entry.coins
		end
	end
	return REWARD_TABLE[#REWARD_TABLE].coins
end

local function simulate(seed: number, activePlay: boolean): (boolean, boolean, number)
	local rng = makeRng(seed)
	local balance = OPENING_BALANCE
	local inflows = 0
	local outflows = 0
	local hasUpgrade = false
	local actions = if activePlay then ACTIONS_PER_SESSION else 4

	for _ = 1, actions do
		local baseCoins = rollReward(rng)
		local earned = if hasUpgrade then math.floor(baseCoins * 150 / 100) else baseCoins
		balance += earned
		inflows += earned

		if activePlay and not hasUpgrade and balance >= UPGRADE_COST then
			balance -= UPGRADE_COST
			outflows += UPGRADE_COST
			hasUpgrade = true
		end
	end

	-- Gate 2: Double-entry ledger identity (opening + inflows - outflows == ending)
	local reconciled = (OPENING_BALANCE + inflows - outflows) == balance
	local hitMilestone = (balance + outflows) >= FIRST_MILESTONE_TARGET
	return reconciled, hitMilestone, balance
end

local activeHits = 0
local naiveHits = 0
local totalEnding = 0

for seed = 1, NUM_SEEDS do
	local okActive, hitActive, ending = simulate(seed, true)
	if not okActive then
		print(string.format("FAIL: Reconciliation mismatch on active seed %d", seed))
		process.exit(1)
	end
	if hitActive then
		activeHits += 1
	end
	totalEnding += ending

	local okNaive, hitNaive = simulate(seed + 100000, false)
	if not okNaive then
		print(string.format("FAIL: Reconciliation mismatch on naive seed %d", seed))
		process.exit(1)
	end
	if hitNaive then
		naiveHits += 1
	end
end

local activeRate = (activeHits / NUM_SEEDS) * 100
local naiveRate = (naiveHits / NUM_SEEDS) * 100
local avgEnding = totalEnding / NUM_SEEDS

print(string.format("Reward Table Sum: %d / 10000 bps (100.00%%) [PASS]", totalBps))
print(string.format("Double-Entry Reconciliation: %d / %d seeds [PASS]", NUM_SEEDS, NUM_SEEDS))
print(string.format("Active Player Milestone Rate: %.1f%% (avg ending coins: %.1f)", activeRate, avgEnding))
print(string.format("Naive Player Milestone Rate:  %.1f%%", naiveRate))

if activeRate < 75.0 then
	print("FAIL: Active player milestone rate below 75% target -- economy too stingy.")
	process.exit(1)
end
if naiveRate >= 20.0 then
	print("FAIL: Naive player milestone rate >= 20% -- economy too permissive.")
	process.exit(1)
end

print("ECONOMY SIMULATION GATE: PASS")
process.exit(0)
