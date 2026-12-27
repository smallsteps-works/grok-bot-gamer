--!strict
-- Tier 0 headless test runner (Lune). Runs every template gate in order and
-- exits non-zero if any gate fails.
-- Run from the project root: lune run tests/run.luau [build.rbxl]

local process = require("@lune/process")

local place = process.args[1]
local gates = {
	{
		name = "Boot-Integrity Gate (Tier 0)",
		script = "tests/test_boot_integrity.luau",
		args = if place then { ".", place } else { "." },
	},
	{ name = "Economy Simulation Gate", script = "tests/economy_sim.luau", args = {} },
}

-- Use the same lune binary that launched this runner (works even if lune is not on PATH).
local luneBin = "lune"
local cwd = process.cwd
for _, candidate in { cwd .. "/lune", "lune" } do
	local probe = pcall(function()
		return process.exec(candidate, { "--version" })
	end)
	if probe then
		luneBin = candidate
		break
	end
end

local failed = 0
for _, gate in gates do
	print("\n>>> " .. gate.name)
	local result = process.exec(luneBin, { "run", gate.script, "--", table.unpack(gate.args) })
	if result.stdout ~= "" then
		print(result.stdout)
	end
	if result.stderr ~= "" then
		print(result.stderr)
	end
	if not result.ok then
		failed += 1
		print(">>> FAILED: " .. gate.name)
	end
end

if failed > 0 then
	print("\nTIER 0 TEST RUNNER: FAIL (" .. failed .. " gate(s))")
	process.exit(1)
end
print("\nTIER 0 TEST RUNNER: PASS")
