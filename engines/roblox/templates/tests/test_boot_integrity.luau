--!strict
-- Tier 0 Boot-Integrity Gate (headless, Lune)
-- Run from the project root:
--   lune run tests/test_boot_integrity.luau                  -- self-test of the checker only
--   lune run tests/test_boot_integrity.luau -- . build.rbxl  -- check a project (+ its built place)
--
-- Five Tier 0 boot invariants:
--   (a) Zero circular require loops across Luau modules.
--   (b) 100% of waited-on remote names exist in Remotes.luau.
--   (c) SpawnLocations exist ONLY in the Lobby.
--   (d) Main Script / LocalScript are enabled in the built .rbxl.
--   (e) Isolated pcall startup with the HUD initialized first.

local fs = require("@lune/fs")
local process = require("@lune/process")
local roblox = require("@lune/roblox")

type Sources = { [string]: string } -- relative path -> file text
type Place = any

local LOBBY_NAME = "lobby" -- case-insensitive; override with --lobby=Name
local MAIN_NAMES = { main = true, server = true, client = true }

-- ---------- text helpers ----------

-- Removes -- line comments and --[[ ]] block comments (keeps line count stable).
local function stripComments(text: string): string
	local out = text:gsub("%-%-%[%[.-%]%]", function(block: string)
		return (block:gsub("[^\n]", ""))
	end)
	local lines = {}
	for line in (out .. "\n"):gmatch("(.-)\n") do
		local cut = line:find("%-%-")
		table.insert(lines, if cut then line:sub(1, cut - 1) else line)
	end
	return table.concat(lines, "\n")
end

local function isLuau(path: string): boolean
	return path:match("%.luau$") ~= nil or path:match("%.lua$") ~= nil
end

local function dirOf(path: string): string
	return path:match("^(.*)/[^/]*$") or ""
end

local function baseOf(path: string): string
	return path:match("([^/]*)$") or path
end

local function joinPath(a: string, b: string): string
	if a == "" then
		return b
	end
	return a .. "/" .. b
end

local function normalize(path: string): string
	local parts = {}
	for part in path:gmatch("[^/]+") do
		if part == ".." then
			table.remove(parts)
		elseif part ~= "." then
			table.insert(parts, part)
		end
	end
	return table.concat(parts, "/")
end

local function collectSources(root: string): Sources
	local sources: Sources = {}
	local function walk(dir: string, rel: string)
		for _, name in fs.readDir(dir) do
			local full = joinPath(dir, name)
			local r = joinPath(rel, name)
			if fs.isDir(full) then
				if
					name ~= "Packages"
					and name ~= "DevPackages"
					and name ~= "builds"
					and name ~= ".git"
				then
					walk(full, r)
				end
			elseif isLuau(name) then
				sources[r] = fs.readFile(full)
			end
		end
	end
	local srcDir = joinPath(root, "src")
	if fs.isDir(srcDir) then
		walk(srcDir, "src")
	end
	return sources
end

-- ---------- (a) circular require loops ----------

-- Maps a Rojo-style source path to the instance node it represents.
-- init.luau / init.server.luau / init.client.luau represent their folder.
local function nodeOfFile(path: string): string
	local base = baseOf(path)
	if base:match("^init%.") then
		return dirOf(path)
	end
	return (path:gsub("%.luau$", ""):gsub("%.lua$", ""))
end

local function buildNodeIndex(sources: Sources): { [string]: string }
	local index = {}
	for path in sources do
		index[nodeOfFile(path)] = path
	end
	return index
end

local function resolveRequire(fromPath: string, expr: string, index: { [string]: string }): string?
	local e = expr:gsub("%s+", ""):gsub("^%(", ""):gsub("%)$", "")
	-- String requires: require("./X") or require("../X")
	local str = e:match('^"([^"]+)"%)$') or e:match("^'([^']+)'%)$")
	if str then
		local target = normalize(joinPath(dirOf(fromPath), str))
		if index[target] then
			return index[target]
		end
		if index[target .. "/init"] then
			return index[target .. "/init"]
		end
		return nil
	end
	if not e:match("^script") then
		return nil -- dynamic or service-rooted require; not resolved statically
	end
	local node = nodeOfFile(fromPath)
	local rest = e:sub(#"script" + 1)
	for segment in rest:gmatch("[%.%:]([%w_]+)") do
		if segment == "Parent" then
			node = dirOf(node)
		elseif segment ~= "WaitForChild" and segment ~= "FindFirstChild" then
			node = joinPath(node, segment)
		end
	end
	local waited = rest:match('WaitForChild%("([^"]+)"%)')
		or rest:match("WaitForChild%('([^']+)'%)")
	if waited then
		node = joinPath(node, waited)
	end
	return index[node]
end

local function checkCircularRequires(sources: Sources): { string }
	local problems = {}
	local index = buildNodeIndex(sources)
	local graph: { [string]: { string } } = {}
	for path, text in sources do
		local deps = {}
		local clean = stripComments(text)
		for expr in clean:gmatch("require%s*(%b())") do
			local dep = resolveRequire(path, expr, index)
			if dep and dep ~= path then
				table.insert(deps, dep)
			end
		end
		graph[path] = deps
	end

	local state: { [string]: number } = {} -- 1 = visiting, 2 = done
	local stack: { string } = {}
	local function dfs(node: string)
		state[node] = 1
		table.insert(stack, node)
		for _, dep in graph[node] or {} do
			if state[dep] == 1 then
				local cycle = {}
				local started = false
				for _, s in stack do
					if s == dep then
						started = true
					end
					if started then
						table.insert(cycle, s)
					end
				end
				table.insert(cycle, dep)
				table.insert(problems, "(a) circular require: " .. table.concat(cycle, " -> "))
			elseif state[dep] == nil then
				dfs(dep)
			end
		end
		table.remove(stack)
		state[node] = 2
	end
	local paths = {}
	for path in sources do
		table.insert(paths, path)
	end
	table.sort(paths)
	for _, path in paths do
		if state[path] == nil then
			dfs(path)
		end
	end
	return problems
end

-- ---------- (b) waited-on remotes exist in Remotes.luau ----------

local function findRemotesFile(sources: Sources): string?
	for path in sources do
		if baseOf(path) == "Remotes.luau" or baseOf(path) == "Remotes.lua" then
			return path
		end
	end
	return nil
end

local function checkRemotes(sources: Sources): { string }
	local problems = {}
	local remotesPath = findRemotesFile(sources)
	local declared: { [string]: boolean } = {}
	if remotesPath then
		local clean = stripComments(sources[remotesPath])
		for name in clean:gmatch('"([%w_]+)"') do
			declared[name] = true
		end
		for name in clean:gmatch("'([%w_]+)'") do
			declared[name] = true
		end
		-- Table keys such as RoundStarted = ... also count as declarations.
		for name in clean:gmatch("([%a_][%w_]*)%s*=") do
			declared[name] = true
		end
	end

	local paths = {}
	for path in sources do
		table.insert(paths, path)
	end
	table.sort(paths)
	for _, path in paths do
		if path ~= remotesPath then
			local clean = stripComments(sources[path])
			-- Names bound to the Remotes folder, e.g. local Remotes = RS:WaitForChild("Remotes")
			local aliases: { [string]: boolean } = { Remotes = true, remotes = true }
			for alias in
				clean:gmatch("local%s+([%a_][%w_]*)%s*=%s*[^\n]-WaitForChild%(%s*[\"']Remotes[\"']")
			do
				aliases[alias] = true
			end
			for alias in clean:gmatch("local%s+([%a_][%w_]*)%s*=%s*[^\n]-%.Remotes%f[^%w_]") do
				aliases[alias] = true
			end
			local function report(name: string)
				if not remotesPath then
					table.insert(
						problems,
						"(b) "
							.. path
							.. " waits for remote '"
							.. name
							.. "' but no Remotes.luau exists"
					)
				elseif not declared[name] then
					table.insert(
						problems,
						"(b) "
							.. path
							.. " waits for remote '"
							.. name
							.. "' which is not declared in "
							.. remotesPath
					)
				end
			end
			for alias, name in
				clean:gmatch("([%a_][%w_]*)%s*[:%.]%s*WaitForChild%s*%(%s*[\"']([%w_]+)[\"']")
			do
				if aliases[alias] and name ~= "Remotes" then
					report(name)
				end
			end
			-- Chained form: WaitForChild("Remotes"):WaitForChild("Name")
			for name in
				clean:gmatch(
					"WaitForChild%(%s*[\"']Remotes[\"']%s*%)%s*[:%.]%s*WaitForChild%(%s*[\"']([%w_]+)[\"']"
				)
			do
				report(name)
			end
		end
	end
	return problems
end

-- ---------- (c) SpawnLocations only in the Lobby ----------

local function hasLobbyAncestor(inst: Place, lobbyName: string): boolean
	local cur = inst.Parent
	while cur do
		if tostring(cur.Name):lower() == lobbyName then
			return true
		end
		cur = cur.Parent
	end
	return false
end

local function checkSpawns(place: Place?, lobbyName: string): { string }
	local problems = {}
	if not place then
		return problems
	end
	for _, d in place:GetDescendants() do
		if d:IsA("SpawnLocation") and not hasLobbyAncestor(d, lobbyName) then
			table.insert(problems, "(c) SpawnLocation outside the Lobby: " .. d:GetFullName())
		end
	end
	return problems
end

-- ---------- (d) Main Script / LocalScript enabled in the built place ----------

local function checkMainEnabled(place: Place?): { string }
	local problems = {}
	if not place then
		return problems
	end
	local foundServer, foundClient = false, false
	for _, d in place:GetDescendants() do
		if d:IsA("BaseScript") and MAIN_NAMES[tostring(d.Name):lower()] then
			if d:IsA("Script") then
				foundServer = true
			end
			if d:IsA("LocalScript") then
				foundClient = true
			end
			if d.Disabled == true then
				table.insert(
					problems,
					"(d) "
						.. d.ClassName
						.. " "
						.. d:GetFullName()
						.. " is Disabled in the built place"
				)
			end
		end
	end
	if not foundServer then
		table.insert(
			problems,
			"(d) no server Main Script found (expected a Script named Main or Server)"
		)
	end
	if not foundClient then
		table.insert(
			problems,
			"(d) no client Main LocalScript found (expected a LocalScript named Main or Client)"
		)
	end
	return problems
end

-- ---------- (e) isolated pcall startup, HUD first ----------

local function checkStartup(sources: Sources): { string }
	local problems = {}
	local paths = {}
	for path in sources do
		table.insert(paths, path)
	end
	table.sort(paths)
	for _, path in paths do
		local base = baseOf(path)
		local server = base:match("%.server%.luau$") ~= nil
		local client = base:match("%.client%.luau$") ~= nil
		if server or client then
			local clean = stripComments(sources[path])
			if not clean:find("pcall%s*%(") and not clean:find("xpcall%s*%(") then
				table.insert(problems, "(e) " .. path .. " startup is not isolated in pcall/xpcall")
			end
			if client then
				local hudPos = clean:find("[Hh][Uu][Dd]")
				if not hudPos then
					table.insert(problems, "(e) " .. path .. " never initializes the HUD")
				else
					for pos, name in clean:gmatch("()([%a_][%w_]*)%s*[%.%:]%s*[%a_][%w_]*%s*%(") do
						if
							pos < hudPos
							and (name:match("Controller$") or name:match("Service$"))
							and not name:lower():find("hud")
						then
							table.insert(
								problems,
								"(e) " .. path .. " starts " .. name .. " before the HUD"
							)
							break
						end
					end
				end
			end
		end
	end
	return problems
end

-- ---------- runner ----------

local function runChecks(sources: Sources, place: Place?, lobbyName: string): { string }
	local problems = {}
	local lists = {
		checkCircularRequires(sources),
		checkRemotes(sources),
		checkSpawns(place, lobbyName),
		checkMainEnabled(place),
		checkStartup(sources),
	}
	for _, list in lists do
		for _, p in list do
			table.insert(problems, p)
		end
	end
	return problems
end

local function makePlace(opts: { straySpawn: boolean?, disableClient: boolean? }): Place
	local game = roblox.Instance.new("DataModel")
	local function svc(parent: Place, class: string): Place
		local s = parent:FindFirstChildOfClass(class)
		if not s then
			s = roblox.Instance.new(class)
			s.Parent = parent
		end
		return s
	end
	local ws = svc(game, "Workspace")
	local lobby = roblox.Instance.new("Folder")
	lobby.Name = "Lobby"
	lobby.Parent = ws
	local spawn = roblox.Instance.new("SpawnLocation")
	spawn.Name = "LobbySpawn"
	spawn.Parent = lobby
	if opts.straySpawn then
		local track = roblox.Instance.new("Folder")
		track.Name = "Track"
		track.Parent = ws
		local stray = roblox.Instance.new("SpawnLocation")
		stray.Name = "TrackStartPad"
		stray.Parent = track
	end
	local server = roblox.Instance.new("Script")
	server.Name = "Server"
	server.Parent = svc(game, "ServerScriptService")
	local client = roblox.Instance.new("LocalScript")
	client.Name = "Client"
	client.Disabled = opts.disableClient == true
	client.Parent = svc(svc(game, "StarterPlayer"), "StarterPlayerScripts")
	return roblox.deserializePlace(roblox.serializePlace(game))
end

local GOOD: Sources = {
	["src/server/init.server.luau"] = "local RoundService = require(script.Parent.RoundService)\nlocal ok, err = pcall(function()\n\tRoundService.Start()\nend)\n",
	["src/server/RoundService.luau"] = "local RoundService = {}\nfunction RoundService.Start() end\nreturn RoundService\n",
	["src/server/VictoryService.luau"] = "local RoundService = require(script.Parent.RoundService)\nreturn {}\n",
	["src/shared/Remotes.luau"] = 'return { "RoundStateChanged", "RequestStart" }\n',
	["src/client/init.client.luau"] = "local HudController = require(script.Parent.HudController)\nlocal ok = pcall(function()\n\tHudController.Init()\n\tlocal InputController = require(script.Parent.InputController)\n\tInputController.Start()\nend)\n",
	["src/client/HudController.luau"] = "return {}\n",
	["src/client/InputController.luau"] = 'local ReplicatedStorage = game:GetService("ReplicatedStorage")\nlocal Remotes = ReplicatedStorage:WaitForChild("Remotes")\nlocal state = Remotes:WaitForChild("RoundStateChanged")\nreturn {}\n',
}

local function clone(t: Sources): Sources
	local c = {}
	for k, v in t do
		c[k] = v
	end
	return c
end

local function expect(label: string, problems: { string }, tag: string?)
	if tag == nil then
		if #problems > 0 then
			error(
				"SELF-TEST FAIL: "
					.. label
					.. " should pass, got: "
					.. table.concat(problems, " | ")
			)
		end
	else
		local hit = false
		for _, p in problems do
			if p:sub(1, #tag) == tag then
				hit = true
			end
		end
		if not hit then
			error(
				"SELF-TEST FAIL: "
					.. label
					.. " should report "
					.. tag
					.. ", got: "
					.. table.concat(problems, " | ")
			)
		end
	end
	print("  self-test PASS: " .. label)
end

local function selfTest()
	print("=== Boot-Integrity checker self-test ===")
	expect("healthy project", runChecks(GOOD, makePlace({}), LOBBY_NAME), nil)

	local cyc = clone(GOOD)
	cyc["src/server/RoundService.luau"] =
		"local VictoryService = require(script.Parent.VictoryService)\nreturn {}\n"
	expect("circular require detected", runChecks(cyc, makePlace({}), LOBBY_NAME), "(a)")

	local rem = clone(GOOD)
	rem["src/client/InputController.luau"] =
		'local Remotes = game:GetService("ReplicatedStorage"):WaitForChild("Remotes")\nlocal x = Remotes:WaitForChild("MissingRemote")\nreturn {}\n'
	expect("missing remote detected", runChecks(rem, makePlace({}), LOBBY_NAME), "(b)")

	expect(
		"stray SpawnLocation detected",
		runChecks(GOOD, makePlace({ straySpawn = true }), LOBBY_NAME),
		"(c)"
	)
	expect(
		"disabled client Main detected",
		runChecks(GOOD, makePlace({ disableClient = true }), LOBBY_NAME),
		"(d)"
	)

	local noPcall = clone(GOOD)
	noPcall["src/server/init.server.luau"] =
		"local RoundService = require(script.Parent.RoundService)\nRoundService.Start()\n"
	expect("unprotected startup detected", runChecks(noPcall, makePlace({}), LOBBY_NAME), "(e)")

	local hudLate = clone(GOOD)
	hudLate["src/client/init.client.luau"] =
		"local ok = pcall(function()\n\tlocal InputController = require(script.Parent.InputController)\n\tInputController.Start()\n\tlocal HudController = require(script.Parent.HudController)\n\tHudController.Init()\nend)\n"
	expect("HUD-not-first detected", runChecks(hudLate, makePlace({}), LOBBY_NAME), "(e)")
end

selfTest()

local args = process.args
local root: string? = nil
local placePath: string? = nil
local lobbyName = LOBBY_NAME
for _, a in args do
	if a:match("^%-%-lobby=") then
		lobbyName = (a:match("^%-%-lobby=(.+)$") :: string):lower()
	elseif a:match("%.rbxlx?$") then
		placePath = a
	elseif not a:match("^%-%-") then
		root = a
	end
end

if root then
	print("=== Boot-Integrity Gate: " .. root .. " ===")
	local sources = collectSources(root)
	local place: Place? = nil
	if placePath then
		place = roblox.deserializePlace(fs.readFile(placePath))
	else
		print(
			"NOTE: no .rbxl given; checks (c) SpawnLocations and (d) Main enabled are skipped. Pass the built place, e.g. -- . build.rbxl"
		)
	end
	local problems = runChecks(sources, place, lobbyName)
	if #problems > 0 then
		for _, p in problems do
			print("FAIL " .. p)
		end
		print("BOOT-INTEGRITY GATE: FAIL (" .. #problems .. " problem(s))")
		process.exit(1)
	else
		print("BOOT-INTEGRITY GATE: PASS")
	end
else
	print("BOOT-INTEGRITY SELF-TEST: PASS (pass a project root to check a real project)")
end
