# D07 — Levels, Worlds & Procedural Generation

> **Scope:** Readable greybox spaces, terrain, skies, cohesive lighting moods, and world props placed with visual purpose.

## 1. Subdomains
- **Greybox Sightlines & Flow:** clear landmarks, spawn framing, leading lines, and collision margins tested before art pass.
- **Terrain, Sky & Atmosphere:** clipmap terrain, day/night sky cycles, atmospheric perspective for distance readability.
- **Reasoned Set Dressing:** foliage, props, and wear belong where physics/ecology puts them (reeds by water, moss in shade, wear on paths) — never uniform random scatter.
- **Procedural & Reconstructed Worlds:** seeded dungeon/track generators and real-world scale reconstruction.

## 2. Smart Defaults (Silent)
- Every asset source in a scene must share **one unified lighting mood** (palette, sun angle, fog, exposure) — never mix five clashing lighting setups.
- Test edge-case routes (diagonal wall-walks, corner wedges, jump gaps, locked-goal retries) during greybox.

## 3. Verified AI / Superintelligence Integrations
- **Godot World Pair:** `TokisanGames/Terrain3D` (MIT) + `TokisanGames/Sky3D` (MIT atmospheric day/night cycle).
- **Real-World Reconstruction:** `TiElixir/blender-anything` (MIT) for rebuilding filmed real-world spaces in Blender at scale (verify scale independently).
- **2D Tilemaps:** `LDtk` + `godot-ldtk-importer` / `YATI` (MIT).
- **Road and prop placement add-ons (§6.16):** optional MIT Godot tools: [Godot Road Generator](https://github.com/TheDuckCow/godot-road-generator) for editable 3D roads, intersections, and lane traffic (Godot 4.4+, not feature complete), and [ProtonScatter](https://github.com/HungryProton/scatter) (`main`, Godot 4) for procedural prop, grass, and tree placement. Use ProtonScatter's shapes, negative shapes, and masks so placement still follows Reasoned Set Dressing ([CROSS_ENGINE §6.16](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#616-godot-road-generator-protonscatter-gdevelop-a-frame-and-renpy-plus-webcam-steering-and-push--kill--leave-alone-notes-vetted-december-28-2026)).
- **Staged Blender World Building (§6.17):** optional [3DWorldBuilding.skill](https://github.com/Newzil-git/3DWorldBuilding.skill) (MIT; keep its attribution notice) builds one small representative sample first, then checks layout in Workbench, look in EEVEE, and final lighting in Cycles, with approval before scaling up. Offline environment art and pre-rendered backdrops only; decimate and bake before engine import ([CROSS_ENGINE §6.17](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#617-physika-offline-cloth-and-soft-body-bakes-and-the-3dworldbuilding-staged-blender-world-workflow-vetted-december-28-2026)).

## 4. Failure Modes & Trade-Offs
- **Lighting mismatch across asset sources (`fm_lighting_mismatch`):** combining free packs from different authors without a shared lighting/material pass makes the world look pasted together.
- **Scale & collision drift:** always verify player height vs. doorways and jump arcs in greybox.

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` or `failure_mode` node in `ontology/shards/`.

### Wave 3 challenge nodes (16)

Merged from the Wave 3 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Players get lost or miss the route because wayfinding cues are too subtle or inconsistent (`ch_level_wayfinding_readability`)
- **Symptom:** New players circle the same rooms, walk past the exit, or ask where to go, even though the designer can see the intended route.
- **Fix:** Treat every element as wayfinding information and stack aids by how many players notice them. Start subtle (composition, sightlines, lighting) and add coarser aids (breadcrumbs, landmarks) only where playtests show confusion. Light primary exits more strongly than side spaces, spawn the player facing the route, and keep interactive-object colors consistent.
- **Concrete settings & micro-insights:**
  - The Level Design Book rates wayfinding aids by rough '% certainty' that players perceive them: subtle cues such as following NPCs/wildlife ~7%, ambient sound ~15%, typology ~20%; coarse cues such as composition/sightlines ~35%, lighting and color ~40%, in-world signage ~40% (easily mistaken for set dressing), environmental storytelling trails ~50%, ground composition ~55%; situational cues such as breadcrumb trails of items ~80%, cutscene revealing a door ~90%; direct barriers ~95-98%. Start at the top and add less subtle aids in response to playtests.
  - Half-Life 2 city reveal: the exit door frame points outward into the square and a flock of birds flies up, exploiting three habits: players do not look up unless something draws the eye, they look in the direction they move, and they focus on contrast in color, shape, lighting and movement.
  - Lighting passes in order: global lights, then wayfinding/critical-path lights (local fixtures beside important doorways, brighter for main exits, dimmer for secondary spaces), then gameplay/encounter lights, then detail and mood. A dark far wall reads as a back door, not a primary exit.
  - Leading lines only guide where the player has a choice; in a one-way corridor they do no guidance work.
  - Landmark 'reward and denial': show the goal, route the player so it disappears, then reveal it again closer.
  - Spawn framing: start players facing the intended direction with a clear view of the path ahead.
  - Heavy landmarking and breadcrumbing makes a space feel like a theme park; for wilderness or route-finding play, deliberate anti-wayfinding can be the goal.
- **Trade-off:** More obvious guidance reduces getting lost but can feel hand-holding and artificial; subtle cues preserve discovery but only a minority of players read them.
- **Sources:** [1](https://book.leveldesignbook.com/process/blockout/wayfinding) [2](https://book.leveldesignbook.com/process/lighting.md) [3](https://unity.com/blog/level-design-basics)
- **Linked challenges:** `pairs_with` `fm_lighting_mismatch`: Functional lighting for wayfinding depends on one unified lighting mood.; `pairs_with` `ch_procgen_landmark_dead_end_readability`: Generated levels need placed landmarks and purposeful dead ends to stay readable.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.55.

### Greybox doors, halls and steps feel wrong because scale metrics were never fixed (`ch_level_metrics_greybox_scale`)
- **Symptom:** Players snag on door frames, corridors feel tight, stairs feel too tall, or platform gaps turn out unreachable after art is placed.
- **Fix:** Measure player metrics in-engine (bounding box, eye height, max step, max slope, jump height and distance), then set building metrics (wall, hall, door, step) in the engine's units. Keep halls at least twice the player width, and playtest usability and feel separately in greybox.
- **Concrete settings & micro-insights:**
  - Common player sizes: Unity 1.0 x 1.8 m (or 1.0 x 2.0 m), eye 1.5-1.7 m; Unreal 60 x 176 cm capsule (half-height 88), eye 152 cm; Quake/Source lineage 32 x 72 in, eye 64 in. Collision boxes are usually bigger than the model for stable movement.
  - Common building metrics: Unity walls 0.1 x 3.0 m, min hall 2.0 m, doors 1.25 x 2.5 m, steps 0.1 x 0.15 m; Unreal walls 20 x 300 cm, min hall 150 cm, doors 110 x 220 cm, steps 15 x 25 cm; Source walls 16 x 128 in, min hall 64 in, doors 56 x 112 in, steps 8 x 12 in.
  - Minimum hallway width should be at least double the player width, and even then it feels a bit narrow.
  - Domestic stairs: landings every 12-16 steps, slope about 30-35 degrees (arctan(7/11) = 32 degrees). Longer or steeper stairs read as industrial or monumental.
  - Finalize camera/eye height early; it changes how big the whole world feels.
  - Psychonauts 2 used an editor 'jump preview' that runs the jump simulation at edit time so designers can see whether a gap or ledge is reachable by each jump type.
  - Team Fortress 2 community metrics: close-range weapons within 256 units, medium within 1024, rocket spam/snipers 2048; max drop without fall damage 256 units; most Badwater drops are 256 high with a few at 320.
- **Trade-off:** Metrics speed up greybox decisions and keep kits consistent, but they are guidelines, not guarantees of fun; stylized games deliberately exaggerate scale.
- **Sources:** [1](https://book.leveldesignbook.com/process/blockout/metrics.md)
- **Linked challenges:** `pairs_with` `ch_character_stair_autostep`: Step height metrics must match the character controller's autostep limit.; `pairs_with` `ch_platformer_forgiveness`: Jump metrics and forgiveness windows decide which gaps are fair.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.48.

### Procedural dungeon leaves rooms or the boss unreachable (`ch_procgen_dungeon_connectivity`)
- **Symptom:** Some generated rooms, loot or the exit cannot be reached; connectivity looked fine on the room graph but fails on the finished map.
- **Fix:** Join rooms by chaining each new room to the previous one, or by growing a minimum spanning tree (Prim) that always adds the closest unjoined room. Add extra corridors for loops. Then flood-fill from the entrance over the final tiles with props as solid, and repair by joining the closest lost room to a reached one, or reject and regenerate within a bounded retry count.
- **Concrete settings & micro-insights:**
  - Nearest-neighbour joining (each room links to its closest room) strands rooms on 449 of seeds 1-500 in one Godot 4.7.2 test; on seed 214 it made three islands and lost 6 of 9 rooms. Rooms that are each other's nearest neighbours form islands.
  - Chain and spanning-tree joining never lost a room on seeds 1-500. On seed 214 both used 8 corridors, but the chain totalled 105 corridor cells versus 54 for the spanning tree.
  - A spanning tree has exactly rooms-1 corridors, so one route exists between any two rooms; blocking one corridor cuts off everything behind it.
  - TinyKeep builds an MST then adds back some discarded Delaunay edges: 15% originally, 8-10% in Adonaac's version. Rooms and Mazes gives culled connectors a small chance to open.
  - Repair: flood fill, split reached/lost, join the closest reached-lost pair, repeat. Across seeds 1-500 it never needed more than 4 repairs; seed 214 needed 2.
  - Check the finished map, not the room graph: a crate in a one-cell doorway can block a joined layout. Use the same neighbour set as movement (diagonal moves need 8-way fill).
  - BSP dungeons connect each leaf to its sister, then connect parent sub-regions upward; split positions between 0.45 and 0.55 give homogeneous rooms, 0.1 to 0.9 heterogeneous ones.
  - Songs of Conquest repeatedly logged blocked ways on random maps from 2022 to 2025 and in 2026 added a finished-map test with up to five attempts.
- **Trade-off:** Construction guarantees connectivity but constrains layout shape; validation plus repair allows freer generators but costs a flood fill per level and needs a retry cap.
- **Sources:** [1](https://codingquests.io/blog/procedural-dungeon-every-room-reachable) [2](https://web.archive.org/web/2015/http://journal.stuffwithstuff.com/2014/12/21/rooms-and-mazes/) [3](https://chizaruu.github.io/roguebasin/basic_bsp_dungeon_generation) [4](https://raw.githubusercontent.com/depuschm/procedural-generation-guidelines/main/specific/dungeons/README.md)
- **Linked challenges:** `pairs_with` `ch_procgen_lock_key_solvability`: Connectivity ignores locks; solvability needs key order.; `requires` `ch_procgen_seed_determinism`: Seed sweeps that measure failure rates need reproducible seeds.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### Generated lock-and-key level is connected but cannot be finished (`ch_procgen_lock_key_solvability`)
- **Symptom:** Players reach a locked door with no reachable key, or get softlocked after using a shared key on a side door.
- **Fix:** Plan progression as a mission graph (locks, keys, abilities, event flags) before laying out space, or number rooms in the order they are created and place each key in a lower-numbered room than its lock. Validate every level: BFS ignoring locks to find orphans, then repeat flood-fill through doors whose keys are held and collect keys until no new key appears; the exit must be reached.
- **Concrete settings & micro-insights:**
  - Solvability is a search over (room, keys held), not rooms. The fixpoint loop runs at most (number of keys + 1) BFS rounds, each O(V+E).
  - Fill with locked doors treated as walls from the entrance; the key must lie in the area that fill reaches.
  - Creation-order numbering (Captive 1990, Metazelda/Lenna's Inception): if every place is dug from an existing one, a path back to the entrance only crosses smaller numbers, so key number < lock number guarantees order. It fails if a passage is cut later or becomes a one-way drop.
  - Hidden keys: in one model one key in eight lay in a hidden room and 7 of 100 games ended at a locked door. Dead Cells stopped putting main scrolls in secret areas after its seventh update. Put required items where they can be seen; hide only extras.
  - Fungible keys: if any key opens any lock, one working order is not enough. Obstacle Tower counts locks that do not lead to the exit and requires more reachable keys than that.
  - Shattered Planet did not store which room was the locked one, so a key could lie beside its own door and about half the time there was no treasure behind it. Keep each room's role (main path, side, locked) for later passes.
  - Locks and keys can be abstract: items, upgrades, passwords, event flags; soft locks (a tough monster) can be bypassed by skilled players.
- **Trade-off:** Mission-graph-first generation guarantees order but constrains spatial variety; validate-and-reject allows freer layouts but discards seeds and needs bounded retries.
- **Sources:** [1](https://www.boristhebrave.com/2021/02/27/lock-and-key-dungeons/) [2](https://kindatechnical.com/graph-theory/graphs-in-other-domains-games-procedural-generation-and-beyond.html) [3](https://codingquests.io/blog/procedural-dungeon-every-room-reachable) [4](https://raw.githubusercontent.com/depuschm/procedural-generation-guidelines/main/specific/dungeons/README.md)
- **Linked challenges:** `pairs_with` `ch_procgen_dungeon_connectivity`: Run connectivity first, then key-order solvability.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.7.

### Generated platformer route is open on the map but impossible to traverse (`ch_procgen_platformer_route_guarantee`)
- **Symptom:** Some generated platformer levels cannot be completed, or players fall into pits they cannot leave.
- **Fix:** Either construct a solution path through room slots and fill each slot with an authored room whose exits match the path, or search layouts while a player AI checks reachability under standing, running, full-jump and half-jump states, backtracking when an addition breaks feasibility. Afterwards check that every reachable place can still reach the goal, treating drops as one-way.
- **Concrete settings & micro-insights:**
  - Spelunky: 16 rooms in a 4x4 grid, entrance on the top row, exit on the bottom. Type 0 rooms are off the path; type 1 connects left-right; type 2 connects left, right and bottom (top too if the room above is type 2); type 3 connects left, right and top.
  - Spelunky rooms are 10 x 8 tiles (80-character strings); about 50 basic layouts per tileset; roughly 80% hand-crafted and 20% random, with traps and monsters placed procedurally. Some isolated rooms deliberately need bombs.
  - Room templates need an exit contract: tag the sides each template opens on and ensure its interior connects those exits, or the layout guarantee breaks when rooms are filled.
  - Cloudberry Kingdom: a player AI checks whether each added block is reachable and whether it breaks the feasible route, backtracking several steps; hazards are then added away from the AI's successful path. Reachability differs for standing vs full-speed run and full vs half jump.
  - One path from start to goal is not enough: a player who leaves it can drop into a pit with no way back. Require every place reachable from the start to still reach the goal.
  - A fill that ignores direction reports one-way drops as passable.
- **Trade-off:** Authored room contracts are cheap and readable but limit variety to the template library; player-model search allows freer geometry but needs an accurate movement model and more compute.
- **Sources:** [1](https://vgkami.com/how-a-platformer-can-generate-a-million-beatable-levels/) [2](https://raw.githubusercontent.com/depuschm/procedural-generation-guidelines/main/specific/dungeons/README.md) [3](https://codingquests.io/blog/procedural-dungeon-every-room-reachable)
- **Linked challenges:** `pairs_with` `ch_platformer_forgiveness`: Solvability margins should include coyote time and buffers the player actually has.; `pairs_with` `ch_level_metrics_greybox_scale`: Jump metrics define the reachable gaps.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.64.

### Generated levels feel samey, maze-like or full of empty dead ends (`ch_procgen_landmark_dead_end_readability`)
- **Symptom:** Players describe generated floors as repetitive or confusing; they retrace long dead-end branches and cannot tell areas apart.
- **Fix:** Decide entrance and exit positions before generation and keep main exits far apart. Connect with a spanning tree, then open a small share of extra connections for loops. Remove dead ends or put rewards/special rooms there. Place a few recognizable landmark rooms at chosen points, and reject layouts that fail openness, room-size or reachability checks early.
- **Concrete settings & micro-insights:**
  - Cogmind plans procedural layouts as orientation mockups first; guaranteed entrances/exits are placed far apart and built into the layout, with optional barriers that make routes more circuitous. Some maps fail validation dozens of times, but checks run right after layout generation, before content, so it is not noticeable.
  - Cogmind visualizes shortest paths between access points and room seclusion (distance from a room's doorway to the nearest main route) to spot outlier layouts; the designer watches generation previews for about 30 minutes per map type.
  - Perfect mazes (one path between any two points) force backtracking; imperfect mazes with loops let players circle around.
  - Rooms and Mazes: rooms use odd sizes and positions so they align with mazes; connectors are tiles adjacent to two regions; regions are merged like a spanning tree, then culled connectors get a chance to open; dead ends (tiles with walls on three sides) are filled repeatedly.
  - Dead ends: Eldritch players learned to skip dead ends until loot was put there. Alien: Isolation has hardly any dead ends because a hunter can be anywhere.
  - Landmarks: Minecraft Dungeons places a landmark room, for example after five rooms, in one of four variations; use fewer where getting lost is intended.
  - Deep Rock Galactic keeps cave systems fairly simple and shapes rooms to funnel players toward the next exit; an average Unexplored floor holds only a couple of embedded cycles.
  - Place required content by graph distance: boss or exit in the farthest dead end from the start.
- **Trade-off:** More loops and landmarks improve navigation but reduce maze tension; more dead ends add exploration if rewarded, but feel tedious when empty.
- **Sources:** [1](https://www.gridsagegames.com/blog/2019/03/roguelike-level-design-addendum-procedural-layouts/) [2](https://web.archive.org/web/2015/http://journal.stuffwithstuff.com/2014/12/21/rooms-and-mazes/) [3](https://raw.githubusercontent.com/depuschm/procedural-generation-guidelines/main/specific/dungeons/README.md)
- **Linked challenges:** `pairs_with` `ch_level_wayfinding_readability`: Hand-authored wayfinding principles applied to generated layouts.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.85, novelty 0.66.

### Hand-made prefab rooms break generated maps or repeat and mutate unexpectedly (`ch_procgen_prefab_embedding`)
- **Symptom:** Prefab rooms seal off passages, the player enters from an unintended side, the same room appears twice on one floor, or rotating one placed prefab rotates others.
- **Fix:** Seed large or key prefabs (entrances, exits, set pieces) before map generation so they shape it; embed other prefabs afterwards into known rooms, rotating single-door prefabs so their entry faces the door. Track occupied rectangles so later passes do not overwrite structures. Duplicate shared prefab resources before flipping or rotating, and make every piece size a multiple of one base measure.
- **Concrete settings & micro-insights:**
  - Cogmind seeds prefabs before generation for key locations; later room-based prefabs are drawn facing south by default and rotated/flipped. Prefabs restricted to one door are rotated so their bottom edge faces the door, so the designer always knows the entry direction.
  - Cogmind encounter selection supports count limits, mutual exclusivity groups, and access limits (often exactly 1 door) for layout control.
  - Terraria keeps a map of occupied rectangles during world generation; structures check it before building and register their area after.
  - Shared resources: Dome Keeper flipped monster groups at random, but one flip changed every use of that group. Godot returns a cached resource when loaded again; use duplicate() before modifying a placed copy.
  - Warframe advice: a layout should use about 15-20% of its piece pool, otherwise the search runs out of fitting pieces; include plain pieces with opposite doorways to separate bends.
  - XCOM 2 pieces must all be multiples of one base measure; once roads became pieces too, a designer could assemble a layout in about an hour.
  - Graph-based dungeons should place nodes on a grid from the start: Unexplored starts from about a 5x5 grid of nodes that rules mark but never move.
- **Trade-off:** More authored prefabs add meaning and control but need embedding rules, larger piece libraries and repetition control.
- **Sources:** [1](https://www.gridsagegames.com/blog/2017/01/map-prefabs-in-depth/) [2](https://raw.githubusercontent.com/depuschm/procedural-generation-guidelines/main/specific/dungeons/README.md)
- **Linked challenges:** `pairs_with` `ch_procgen_dungeon_connectivity`: Re-check connectivity after embedding prefabs.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.6.

### Wave Function Collapse hits contradictions, stalls on retries, or repeats the same failure (`ch_wfc_contradictions_restarts`)
- **Symptom:** Generation aborts with a contradiction, hangs in repeated retries, or produces the same failed attempt again.
- **Fix:** Check whether the tileset is loose (many valid configurations) or tight (features that must continue, like walls or pipes with no end piece). For small outputs with local constraints, restart on contradiction; use backtracking when global constraints are added; for large outputs generate overlapping blocks from known-good borders. Derive each retry seed from the world seed and attempt number, and bound retries with a fallback.
- **Concrete settings & micro-insights:**
  - Arc consistency (AC-3) is sound but incomplete: it never removes a needed tile, but can leave domains with no global solution, so WFC without backtracking can contradict even when a solution exists.
  - Gumin: deciding whether a bitmap admits other nontrivial bitmaps with the same NxN patterns is NP-hard, yet contradictions are surprisingly rare in practice because game tilesets are loose and far from the satisfiability phase transition.
  - Tilesets with a tile for every combination of edge labels can be filled in scan order without failing, even around pre-placed tiles; tiles that force long thin features to continue fail often. Let such features end or branch.
  - The overlapping model extracts every NxN pattern (N typically 3), so domains are bigger, propagation heavier and contradictions more frequent than the simple tiled model.
  - Cell choice matters: picking cells at random is pathological and causes many conflicts; lowest entropy avoids the directional bias of a scan, but on some large outputs a scan fails far less often, so measure both.
  - Reference WFC passes the same seed to all ten of its retries, so a retry repeats the same choices and the same contradiction. Derive retry seeds from world seed + attempt number.
  - Contradiction handling options: restart, backtracking (slow, memory-heavy, keep outputs small), modifying in blocks, or conflict-driven clause learning in professional solvers.
  - WaveFunctionCollapse switched to support counts (AC-4 style) in 2018; its author reports about a 20x speed-up for one of its two models from this and related changes.
  - Townscaper picks the highest-priority tile instead of a weighted random tile, giving deterministic output players can steer.
- **Trade-off:** Restarts are simple and cheap when contradictions are rare; backtracking is complete but slow and memory-heavy; block generation scales but cannot express constraints larger than a block.
- **Sources:** [1](https://github.com/mxgmn/WaveFunctionCollapse) [2](https://www.boristhebrave.com/2021/10/31/constraint-based-tile-generators/) [3](https://gamedev-canon.alekseiprikhodko.com/m11-wfc.html) [4](https://raw.githubusercontent.com/depuschm/procedural-generation-guidelines/main/general/constraint-solving.md)
- **Linked challenges:** `pairs_with` `ch_wfc_global_structure_connectivity`: Global constraints raise contradiction rates and favour backtracking.; `requires` `ch_procgen_seed_determinism`: Retry seeds must be derived deterministically.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.68.

### WFC output looks locally right but has disconnected rooms, mixed biomes or no large-scale structure (`ch_wfc_global_structure_connectivity`)
- **Symptom:** Generated maps look plausible up close but have isolated rooms, no route from entrance to exit, incoherent biome mixing, or repetitive large areas.
- **Fix:** Lay out coarse structure with another method and fix it as constraints, or add a global path constraint that forces annotated tiles to form one connected component. Pre-place entrances, exits and set pieces before solving. Disable tiles that do not belong to the chosen biome, and run WFC with different samples on map sub-regions.
- **Concrete settings & micro-insights:**
  - Boris the Brave: WFC has no global structure; it only makes output look like the input locally, in small rectangles.
  - Path constraint (DeBroglie ConnectedConstraint) forces a path between annotated tiles; without it WFC often makes disconnected rooms. LoopConstraint forces at least two independent paths; AcyclicConstraint forbids loops. Path constraints are heavier and usually need backtracking.
  - For rivers and roads, the path constraint guarantees a route but not a simple one; remove T-junction tiles or give them very low weight.
  - Fixed tiles set before generation integrate seamlessly: entrances, exits, authored content, boundaries.
  - Marching-cubes-style tilesets defined by corner states tolerate missing tiles: WFC plans around them, useful in 3D where obscure tiles are hard to author.
  - Bad North bans cliffs on some islands and uses forestry, ruins or graveyards on others; only about 10% of islands have caves. It also uses large multi-cell tiles for smooth beaches.
  - Caves of Qud subdivides the map and runs WFC with different templates on subsets (ruins area, city area).
  - Design tiles so structures need foundations: castle tiles at least as wide at the base as at the top cannot be placed unsupported.
  - Roads with straights and forks but no corners approximate recursive subdivision, useful for grid layouts.
- **Trade-off:** Global constraints and pre-planning give structure and connectivity but add cost, backtracking and authoring work.
- **Sources:** [1](https://www.boristhebrave.com/2020/02/08/wave-function-collapse-tips-and-tricks/) [2](https://raw.githubusercontent.com/BorisTheBrave/DeBroglie/master/docs/articles/path_constraints.md) [3](https://raw.githubusercontent.com/depuschm/procedural-generation-guidelines/main/general/constraint-solving.md)
- **Linked challenges:** `pairs_with` `ch_procgen_dungeon_connectivity`: Connectivity checks still apply after constraint solving.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### Infinite or chunked worlds change with visit order or show seams at chunk borders (`ch_infinite_chunk_generation_determinism`)
- **Symptom:** The same seed gives different terrain or cities depending on travel direction; chunk borders show seams where smoothing, paths or constraints cross them.
- **Fix:** Do not solve chunks in player-visit order. Use a fixed dependency pattern so each block depends only on a bounded set of earlier blocks, evaluate dependencies recursively, and cache them. For contextual layers, keep strict separation between a layer's input and output so operations can read across chunk borders deterministically.
- **Concrete settings & micro-insights:**
  - Constraint propagation in WFC reaches arbitrarily far, so a cell cannot be evaluated independently; chunked WFC constrained by already-generated neighbours depends on evaluation order. Marian42's city generator is not deterministic even with the same seed.
  - Infinite Modifying in Blocks: 4 layers of offset square grids; layer 1 blocks are separated and independent, each later block overlaps and depends on exactly two blocks from the previous layer, and the dependency depth equals the layer number.
  - Each layer-4 block needs 12 earlier blocks evaluated, so work per block is constant; by layer 4 every tile has been replaced at least once, hiding the block pattern.
  - Cost: about 4x the work of a simple approach without caching. If a block fails, tiles from earlier layers can be carried forward if layer 1 started from a known-good background.
  - Patterns or constraints larger than a block cannot be represented; larger blocks reduce visible block artifacts.
  - LayerProcGen (MPL-2.0) supports contextual deterministic generation across chunk borders (blurring, point relaxation, path-finding) by separating layer input and output; chunks in different layers can differ by orders of magnitude for top-down planning.
  - LayerProcGen infinity is limited by 32-bit integer coordinate range.
- **Trade-off:** Deterministic lazy generation costs extra block evaluations and limits feature size to block scale; visit-order generation is simpler but not reproducible.
- **Sources:** [1](https://www.boristhebrave.com/2021/11/08/infinite-modifying-in-blocks/) [2](https://raw.githubusercontent.com/runevision/LayerProcGen/master/README.md) [3](https://raw.githubusercontent.com/depuschm/procedural-generation-guidelines/main/general/constraint-solving.md)
- **Linked challenges:** `pairs_with` `ch_procgen_seed_determinism`: Position-based seeds keep chunks independent of order.; `pairs_with` `ch_chunk_streaming_hitch_budget`: Generated chunks must also stream within the frame budget.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.8.

### Streaming world chunks causes frame hitches, popping or players walking into unloaded areas (`ch_chunk_streaming_hitch_budget`)
- **Symptom:** Periodic hitches while moving through an open world, visible pop-in, holes where chunks are rebuilding, or falling through terrain that has not streamed in.
- **Fix:** Move generation and IO off the main thread, and cap main-thread integration time per frame. Keep old content visible until replacements are ready. Keep a buffer zone between the minimum guaranteed radius and the target radius, prefetch areas the player is likely to need (teleports, respawns), and use an integrity mode that pauses when the player leaves loaded space.
- **Concrete settings & micro-insights:**
  - Unity Application.backgroundLoadingPriority caps main-thread integration time per frame for all async loads: Low 2 ms, BelowNormal 4 ms (default), Normal 10 ms, High 50 ms. UWP overrides to High, consoles to Normal; no effect in the Editor. Profiler marker: 'Application.Integrate Assets in Background'.
  - Roblox streaming defaults: StreamingMinRadius 64 (recommended to keep, so low-end devices can scale down), StreamingTargetRadius 1024. Target must exceed minimum; the band between them buffers temporary network stalls, and equal values increase network pauses.
  - Roblox StreamOutBehavior: LowMemory (default) unloads beyond the minimum radius only under memory pressure; Opportunistic unloads beyond the target radius even without pressure and is recommended against out-of-memory crashes.
  - Roblox StreamingIntegrityMode PauseOutsideLoadedArea is recommended; Player.GameplayPaused can drive a custom pause screen. Predictive streaming prefetches likely areas, expires unused predictions, and is skipped on resource-constrained clients.
  - Roblox: streamed-out instances are parented to nil, not destroyed; local-only property changes can be lost when they stream back. Large moving assemblies stream in as whole units and can spike network/CPU.
  - Unreal World Partition cells have unloaded, loaded (in memory, not visible, no tick or collision) and activated (visible, ticking, colliding) states; a streaming source can be placed at a teleport destination, then deactivated after arrival. 'Streaming Source Should Block On Slow Streaming' stalls the game thread when loading falls behind.
  - Three.js endless terrain test: building a full-detail chunk cost about 2.7 ms (~21 noise calls per height sample plus four more samples per vertex for normals); building in Web Workers with transferable arrays kept frames smooth, and a chunk keeps its old LOD on screen until the new one arrives.
  - Level design can mask streaming: size transition corridors or sequences to cover streaming time.
- **Trade-off:** Smaller per-frame budgets reduce hitches but stream more slowly and may need pause screens; larger radii reduce pop-in but cost memory and bandwidth.
- **Sources:** [1](https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-backgroundLoadingPriority.html) Roblox Creator Hub, Instance streaming documentation (create.roblox.com; read from the shared web cache) [3](https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-in-unreal-engine) [4](https://www.shanebrumback.com/articles/threejs-terrain-lod.html) [5](https://book.leveldesignbook.com/process/blockout/metrics.md)
- **Linked challenges:** `pairs_with` `ch_roblox_streaming_waitforchild`: Roblox client scripts must tolerate instances that have not streamed in.; `pairs_with` `ch_threejs_dispose_gpu_memory`: Unloaded chunks must dispose GPU resources.; `pairs_with` `ch_terrain_lod_cracks_seams`: Streamed terrain chunks also need LOD and seam handling.; `pairs_with` `ch_roblox_streamout_cleanup_leak`: Hypothesis: streamed-out instances parented to nil can leave client connections alive (D13). (untested)
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.58.

### Large or endless worlds jitter, snap or glitch far from the origin (`ch_large_world_precision_jitter`)
- **Symptom:** Vertex shimmer, z-fighting, physics jitter or shadow instability that appears only far from the origin or after long travel.
- **Fix:** Estimate the maximum distance from the origin. If the playable area fits single precision, center it on the origin. Otherwise shift the world origin back toward the player in whole steps, or enable double-precision large world coordinates where the platform can afford it. Keep procedural generation in fixed-point or integer world coordinates and convert to scene space after subtracting the origin.
- **Concrete settings & micro-insights:**
  - Godot docs recommended maximum single-precision range without rendering artifacts or physics glitches: about 2048-4096 units for first-person 3D, 4096-8192 for third-person, 16384-32768 for top-down; past 32768-65536 double precision is usually required.
  - Single precision represents all integers only between -16,777,216 and 16,777,216. Godot says open worlds with a playable on-foot area not exceeding 8192 x 8192 m centered on the origin usually do not need large world coordinates.
  - Godot large world coordinates require recompiling editor and export templates with precision=double (binaries get a .double suffix); GDExtensions must be rebuilt; multiplayer peers should use the same build type.
  - Even in Godot double builds, shaders stay single precision: triplanar mapping, GPUParticles3D with Local Coords disabled, and shaders using skip_vertex_transform or world_vertex_coords do not gain precision; reconstruct world position in vertex() and pass it as a varying.
  - Godot suggests origin shifting on low-end platforms instead of double precision; it is more complex, especially in multiplayer.
  - Godot precision tracker #98655: planetary-scale issues (> ~1e6 m) mostly come from near/far plane precision; the editor camera far distance is limited to 1,000,000; OmniLight3D shadows were reported failing past ~171 units in one issue.
  - LayerProcGen computes generation in fixed-point world coordinates, subtracts the floating origin, then converts to floating-point scene coordinates.
  - Float precision also breaks procedural hashing on GPUs: floor() of a value slightly below an integer misplaces instances; adding a 0.00001 bias before discarding the fraction fixed it in Catlike Coding's hashing tutorial.
- **Trade-off:** Double precision is simpler for game logic but costs performance and memory and needs custom builds; origin shifting works in single precision but complicates logic, physics interpolation and multiplayer.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/large_world_coordinates.rst) [2](https://web.archive.org/web/2025/https://github.com/godotengine/godot/issues/98655) [3](https://dev.epicgames.com/documentation/en-us/unreal-engine/large-world-coordinates-in-unreal-engine-5) [4](https://raw.githubusercontent.com/runevision/LayerProcGen/master/README.md) [5](https://catlikecoding.com/unity/tutorials/pseudorandom-noise/hashing/)
- **Linked challenges:** `pairs_with` `ch_reversed_z_depth_precision`: Distant depth precision is a separate but related large-world artifact.; `pairs_with` `ch_infinite_chunk_generation_determinism`: Chunk coordinates should stay integer/fixed-point far from the origin.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### Baked navmesh has holes on stairs, wrong clearance, stray islands or freezes the bake (`ch_navmesh_bake_parameters`)
- **Symptom:** Navmesh missing across stairs or curbs, too close to walls, covering unreachable surfaces, or the editor/game freezes during baking.
- **Fix:** Start from the agent cylinder (Recast example: radius 0.4, height 2.0 for a human in meters). Set cell size to radius/2 outdoors or radius/3 indoors, cell height about half the cell size, and convert climb, height and radius to voxels with ceil. Tune simplification and region pruning, and keep navmesh and map cell sizes consistent.
- **Concrete settings & micro-insights:**
  - Recast: cs recommended r/2 or r/3; generation time grows exponentially as cs shrinks; practical minimum cs and ch around 0.05. ch starting point is half of cs; decrease ch if holes appear at stairs or curbs.
  - Recast conversions: walkableClimb = ceil(maxClimb / ch), walkableHeight = ceil(agentHeight / ch), walkableRadius = ceil(radius / cs). walkableSlopeAngle practical upper limit about 85 degrees.
  - Recast maxSimplificationError good range [1.1, 1.5], start at 1.3: below 1.1 sawtooth edges, above 1.5 corners get cut. maxEdgeLen about walkableRadius * 8.
  - Recast minRegionArea removes isolated regions smaller than its square in voxels, useful for table tops and box tops.
  - Unity NavMeshSurface default voxel size is one third of agent radius (3 voxels per radius); 1-2 voxels per radius for big open areas, 4-6 for tight indoors, more than 8 rarely helps. Default tile size 256 voxels.
  - Unity Minimum Region Area may fail to remove small areas that straddle a tile boundary, because pruning runs before neighbouring tiles are accessible.
  - Godot NavigationMesh defaults: cell_size 0.25, cell_height 0.25, agent_radius 0.5. agent_radius is rounded up to a multiple of cell_size; agent_max_climb is rounded down to a multiple of cell_height. With agent_radius 0.0, invalid outline overlaps cannot be fixed.
  - Godot warns a too small cell_size or cell_height can create so many voxels that it freezes or crashes.
  - Godot runtime rebake cost is usually the main-thread source geometry parsing (SceneTree is not thread-safe; TileMaps have polygons per cell; mesh nodes stall rendering), not the threaded bake. Use collision shapes or raw data arrays.
  - Godot 3D baking has no concept of 'inside': navmesh can appear inside geometry; fill interiors with dummy geometry or a NavigationObstacle3D set to bake.
- **Trade-off:** Finer voxels capture narrow passages but cost bake time and memory; larger agent radius simplifies runtime checks but closes narrow doors.
- **Sources:** [1](https://recastnav.com/structrcConfig.html) [2](https://raw.githubusercontent.com/needle-mirror/com.unity.ai.navigation/master/Documentation~/NavMeshSurface.md) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_navigationmesh.rst) [4](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/navigation/navigation_using_navigationmeshes.rst)
- **Linked challenges:** `pairs_with` `ch_navmesh_chunk_maps_corner_cutting`: Chunked navmeshes add edge alignment and map separation issues.; `pairs_with` `ch_character_stair_autostep`: Navmesh climb should match the character's step capability.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.6.

### Chunked navmeshes leave gaps, report edge merge errors, or agents cut corners off the mesh (`ch_navmesh_chunk_maps_corner_cutting`)
- **Symptom:** Agents stop at region borders, paths end early, synchronization errors appear, or agents scrape or get stuck on wall corners.
- **Fix:** For tiled bakes, set a baking bound larger than the chunk plus a border_size so chunk edges align despite agent_radius erosion. Put each agent size on its own navigation map. If the edge merge error appears, lower merge_rasterizer_cell_scale to see whether tiny edges are the cause; if it persists at the minimum, look for overlapping navmesh geometry. Keep agent steering from leaving the mesh at corners.
- **Concrete settings & micro-insights:**
  - Godot PR #87378 (merged Feb 8, 2024) added NavigationMesh border_size: the baking AABB limits source geometry, while border_size trims the resulting surface and is unaffected by agent_radius offsets, so tile edges align and merge by edge keys.
  - Godot border_size works with filter_baking_aabb and edge_max_error <= 1.0 for tile-aligned bakes; non-zero border_size is rounded up to a multiple of cell_size. In 3D border_size only applies on the xz-axis.
  - Godot issue #108263: a navmesh baked with defaults worked in 4.4.1 but agents stopped at the region edge in 4.5 betas; lowering navigation/3d/merge_rasterizer_cell_scale fixed it. Maintainer: 4.5 merges edges per region first, but the rasterization issue existed before.
  - If merge_rasterizer_cell_scale at its lowest (raster grid 0.01) still errors, edges overlap exactly; scaling the whole level up (e.g. root scale 100) can reveal microscopic edges in corners.
  - Godot navigation_layers is a query filter, not geometry separation. Different agent sizes need different navigation maps: create maps via NavigationServer at game start, activate them, and assign regions and agents with set_navigation_map().
  - A common 2D pitfall: TileMap built-in navmesh left enabled under a baked NavigationRegion2D causes perfect overlap.
  - Godot issues #60354 and #88237: NavigationAgent takes shortcuts outside the navmesh around corners and obstacles and gets stuck; reducing target_desired_distance mitigates it but around 0.2 the agent can get stuck and return its own position. Archived threads without a confirmed engine fix, so treat steering containment as game-side work.
- **Trade-off:** Border padding duplicates bake area and needs consistent chunk sizes; separate maps per agent size cost memory and rebakes.
- **Sources:** [1](https://web.archive.org/web/2025/https://github.com/godotengine/godot/pull/87378) [2](https://github.com/godotengine/godot/issues/108263) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/navigation/navigation_using_navigationmeshes.rst) [4](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_navigationmesh.rst) [5](https://web.archive.org/web/2024/https://github.com/godotengine/godot/issues/60354) [6](https://web.archive.org/web/2025/https://github.com/godotengine/godot/issues/88237)
- **Linked challenges:** `pairs_with` `ch_navmesh_bake_parameters`: Bake parameters feed chunk alignment.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.72.

### Terrain LOD shows cracks at chunk borders, lighting seams, or collision that changes with LOD (`ch_terrain_lod_cracks_seams`)
- **Symptom:** Sky shows through thin gaps between terrain chunks, a lighting line appears along region borders, or the player bobs when terrain LOD changes.
- **Fix:** Add vertical skirts around chunk edges (no neighbour knowledge needed) or stitch fine edges to coarse neighbours (cleaner, but rebuild when neighbours change LOD). Compute normals from the height function with a fixed step, or from vertex-read heights at region borders. Use the full-detail height source for physics and placement regardless of displayed LOD.
- **Concrete settings & micro-insights:**
  - Three.js test rings: 0-1 chunks from player at 32 quads per side (2,048 triangles), ring 2 at 16 (512), ring 3+ at 8 (128). Each step cuts triangles by four; view distance doubled from 4 to 8 chunks (214 vs 63 chunks) for about 67,000 terrain triangles with skirts versus 129,000 before.
  - A full-detail chunk edge has a vertex every 2 units while its coarse neighbour has one every 8; on slopes the fine edge bends away from the coarse straight edge.
  - Skirts need no neighbour knowledge and suit chunks that change LOD constantly; stitching snaps fine edge vertices onto the coarse line but requires rebuilds when a neighbour changes LOD.
  - Normals computed per chunk jump at borders; computing them from the height function with one fixed step makes neighbours match exactly.
  - Terrain3D issue #185: normal artifacts about 2 vertices wide along region borders came from fragment texture() linear filtering blending across height-map region edges; nearest/texelfetch fixed it but made normals blocky. Workaround: near region borders (within ~0.5-1.5 texels) use heights read in the vertex stage and passed as varyings; fixed in #353.
  - Never read collision from the render mesh when LOD changes; sample the full-detail height function, which also gives slope to stop walking up cliffs.
  - Slope/height shading example: rock where the surface tilts past about 30 degrees; snow high up only where flat enough.
  - SebLague Procedural-Landmass-Generation issue #20: after seams were fixed in episode 12, lowering LOD caused large height gaps between chunks because chunks no longer lined up; seam fixes that assume one LOD can break when neighbouring LODs differ.
- **Trade-off:** Skirts are robust and cheap but can stretch textures and show at grazing angles; stitching is cleaner but couples chunk rebuilds.
- **Sources:** [1](https://www.shanebrumback.com/articles/threejs-terrain-lod.html) [2](https://www.gitmemories.com/TokisanGames/Terrain3D/issues/185) [3](https://www.gitmemories.com/SebLague/Procedural-Landmass-Generation/issues/20)
- **Linked challenges:** `pairs_with` `ch_chunk_streaming_hitch_budget`: LOD rebuilds should happen off the main thread.; `pairs_with` `res_godot_terrain3d`: Terrain3D region border normal artifact and workaround.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.64.

### Same seed produces different worlds, or neighbouring seeds and chunks show patterns (`ch_procgen_seed_determinism`)
- **Symptom:** Players report a shared seed looks different on another device or after an update; changing one generation setting changes unrelated areas; chunks differ depending on load order; random placement shows lines or repeats.
- **Fix:** Drive all generation from explicit seeded generators or hashes, never the global RNG. Derive sub-seeds by hashing world seed + system name + coordinates so order does not matter. Use a tested coordinate hash (xxHash, PCG variants) rather than reseeding an RNG per coordinate. Make branching decisions with integers, fix iteration order, and store a generator version with each seed.
- **Concrete settings & micro-insights:**
  - Rune Skovbo Johansen (Unity): taking the first number from sequences seeded 0..65535 plots coordinates into thin lines, barely better than a linear function. RNGs suit sequences; random-access coordinates need a hash.
  - xxHash and MD5 had comparable randomness in those tests, and xxHash was about 50 times faster. Refactoring byte conversion away can triple speed; fixed 1-3 integer overloads were about 4-5x faster.
  - Hash the seed before using it as an RNG seed when using multiple seeds, so streams are independent.
  - Unreal: use FRandomStream (or Blueprint 'from Stream' nodes), not FMath::Rand/global nodes. Epic notes the stream's lower bits are poor, so use RandRange instead of modulus. Each placed Blueprint instance gets a new Initial Seed unless set. A pure 'from Stream' node wired twice draws twice.
  - One shared stream means changing a chance earlier in generation changes how many draws happen and re-rolls everything after; give each pass, chunk or system its own stream.
  - Godot issue #119322: RandomNumberGenerator auto-randomizes from a microsecond clock; in exported 4.6.2 headless release builds, about two-thirds of consecutive constructions got identical seeds (669,907 of 999,999 on an M-series Mac; 688,573 on a fast Windows desktop), with per-iteration time around 312-332 ns. Set seeds explicitly for per-chunk RNGs.
  - Adjacent seeds can give similar streams; mix seeds with SplitMix64 or a seed sequence after adding per-stream offsets.
  - MetaDrive started all road-block sizes from one number, so in 30,000 maps every right turn was wide and every left turn tight.
  - Cross-platform float differences (sin/cos last bits) matter when a value sits on a threshold; decide on integers and hash results to compare platforms.
  - Returnal: moving one decorative object changed every seed's layout; only inputs that affect the result should reach the seed.
  - Store generator version with seeds, pin noise library versions, and keep outputs of a few fixed seeds as regression checks.
- **Trade-off:** Position-based hashing gives order independence and parallelism but needs a well-tested hash; sequential streams are simpler but fragile to call order.
- **Sources:** [1](https://unity.com/blog/engine-platform/primer-on-repeatable-random-numbers) [2](https://store.algosyntax.com/blog/deterministic-procedural-generation-unreal-engine/) [3](https://github.com/godotengine/godot/issues/119322) [4](https://raw.githubusercontent.com/depuschm/procedural-generation-guidelines/main/general/randomness.md) [5](https://catlikecoding.com/unity/tutorials/pseudorandom-noise/hashing/)
- **Linked challenges:** `pairs_with` `ch_cross_platform_determinism`: Cross-platform determinism rules also apply to generated worlds shared by seed.; `pairs_with` `ch_rollback_determinism`: Hypothesis, untested: generation RNG must not share state with rollback simulation RNG (D12). Seeded generation must not consume shared RNG state used by rollback simulation.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### Wave 3 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Connectivity: join dungeon rooms with a chain or spanning tree, not nearest neighbour (nearest neighbour stranded rooms on 449 of seeds 1-500 in one test); then flood-fill the finished tiles with props solid, locks as walls and drops one-way.
- Solvability: check key order with a fixpoint search over (place, keys held); keep required keys visible (one model: 1 key in 8 hidden, 7 of 100 games stuck).
- WFC: derive each retry seed from world seed + attempt number; the reference program passes the same seed to all ten retries, repeating the contradiction. Pick the next cell beside decided area, never at random.
- Infinite WFC: lazy chunks solved in visit order are order-dependent; use fixed layered block dependencies (layer-4 block needs 12 earlier blocks, about 4x work).
- Streaming budgets: Unity background integration caps 2/4/10/50 ms (Low/BelowNormal/Normal/High); Roblox StreamingMinRadius 64 and StreamingTargetRadius 1024 by default, keep a buffer between them.
- Precision: Godot single-precision guidance about 2048-4096 units first person, 4096-8192 third person, 16384-32768 top-down; shaders stay single precision even in double builds.
- Godot navmesh chunks: use border_size with filter_baking_aabb so tile edges align; navigation_layers do not separate geometry, so different agent sizes need separate navigation maps.
- Terrain3D region-border normal artifact came from linear filtering across region edges; workaround reads heights in the vertex stage near borders; fixed in #353.
- Godot RandomNumberGenerator auto-seeds from a microsecond clock; consecutive constructions often share a seed (about two thirds in exported 4.6.2 tests). Seed per-chunk RNGs explicitly.
- Wayfinding cue certainty (Level Design Book): composition/sightlines ~35%, lighting/color ~40%, breadcrumbs ~80%, barriers ~95-98%.

### Wave 5 challenge nodes (30)

Merged from the Wave 5 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Players miss the way forward or never find optional side areas because lighting gives no route hierarchy (`ch_level_lighting_path_highlighting_hints`)
- **Symptom:** In a plainly lit room players do not know where to go next, or they walk straight past an optional side passage or pickup.
- **Fix:** Light the goal area more strongly than the rest of the room (exit highlighting). In complex rooms light each step of the correct route (path highlighting). Hint optional passages with slightly raised light that still stands out but does not interfere with the main lighting, and keep the level readable rather than pitch dark unless darkness is a mechanic.
- **Concrete settings & micro-insights:**
  - Functional lighting (Magnar Jenssen): exit highlighting raises the intensity of the exit area so it draws the player in; when playtests say an area is confusing, highlighting the correct way forward is a first fix.
  - Path highlighting extends exit highlighting by showing each step of the route, for example a door at the far end of a room and then the catwalk beyond it.
  - Hinting: light an optional side slightly so it is more likely to be explored, but do not make the hint too obvious or it lessens discovery, and keep it from interfering with the main lighting.
  - A pitch dark level is usually bad unless darkness is a mechanic (examples given: Amnesia, Doom 3); players need to read the environment to choose cover or routes.
  - Enemy presentation: backlight enemies that attack from above to strengthen silhouettes; light streaking from a door shows where enemies enter.
  - Level Design Book lighting passes: after global lights, light important entrances and exits along the critical path from the desired approach, with more important-looking light on big exits and dimmer light on secondary spaces.
  - The Level Design Book rates lighting and color as coarse wayfinding cues at about 40% certainty, for example a path implied by light placement in Left 4 Dead or a bright blue door in a dark orange landscape.
- **Trade-off:** Stronger exit and path light guides reliably but can feel directed; dimmer hints preserve discovery but some players miss them.
- **Sources:** [1](https://www.worldofleveldesign.com/categories/wold-members-tutorials/magnar_jenssen/functional-lighting-magnar-jenssen.php) [2](https://book.leveldesignbook.com/process/lighting.md) [3](https://book.leveldesignbook.com/process/blockout/wayfinding)
- **Linked challenges:** `pairs_with` `ch_level_wayfinding_readability`: Extends the wayfinding ladder with lighting-specific techniques.; `pairs_with` `fm_lighting_mismatch`: Guidance lighting must still match the scene mood.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.45.

### Level geometry is hard to read because lighting contrast is too flat or too harsh (`ch_level_contrast_ratio_space_readability`)
- **Symptom:** Playtesters misjudge ledges, corners or depth in a space that looks fine to the artist, either because the lighting is very even or because deep shadows swallow parts of the geometry.
- **Fix:** Begin with a moderate contrast ratio around 3:1 between key and fill. Raise contrast for tension, lower it for calm, but avoid going so low that 3D contours disappear (except in cartoon styles with strong color contrast) or so high that the scene breaks into fragments.
- **Concrete settings & micro-insights:**
  - Steve Theodore (Game Developer, 2005): contrast is expressed as the key-fill ratio; high ratios suggest tension or drama, low ratios give even, gentle tones.
  - Start experimenting with a moderate contrast ratio in the region of 3:1; much lower makes 3D contours hard to perceive, except in cartoonish environments with very strong color contrasts.
  - Very high contrast ratios tend to disassemble the scene, which hurts reading unfamiliar spaces.
  - TV comedies and talk shows typically use 2:1 or 3:1, which carries no ominous undertone.
  - People distinguish roughly 100 to 200 shades between black and white, and the eye stretches that range as overall brightness changes, so relative contrast, not absolute brightness, carries the reading.
  - The Level Design Book notes players focus on contrast in color, shape, lighting and movement, and do not look up unless something draws the eye.
- **Trade-off:** Moderate contrast keeps spaces readable but limits dramatic mood; strong contrast adds drama but can hide routes and hazards.
- **Sources:** [1](https://www.gamedeveloper.com/art/lighting-design-fundamentals-using-contrast-in-your-game) [2](https://book.leveldesignbook.com/process/blockout/wayfinding)
- **Linked challenges:** `pairs_with` `ch_level_lighting_path_highlighting_hints`: Route highlighting depends on readable contrast.; `pairs_with` `ch_level_wayfinding_readability`: Contrast is one of the cues players focus on.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.5.

### Leading lines and ground detail fail to guide players, or guide them into the wrong route (`ch_level_ground_composition_leading_lines`)
- **Symptom:** The designer laid tracks, planks or lines of props toward the goal, but players still miss the route or follow a decorative line into a side area.
- **Fix:** Treat ground composition and leading lines as coarse wayfinding cues: make the line lead to a visibly lit exit, keep decorative lines from pointing at dead ends, and only add stronger cues such as item breadcrumbs where playtests show confusion.
- **Concrete settings & micro-insights:**
  - The Level Design Book lists ground composition as a coarse wayfinding method at about 55% certainty: planks extending off a ledge (Uncharted), train tracks (Team Fortress 2), scratchy ledge markers (Tomb Raider).
  - Composition and sightlines are rated about 35%, lighting and color about 40%, environmental storytelling trails about 50%, and lines of collectible items about 80%.
  - Half-Life 2 city reveal: the exit door frame points outward into the square, using the habit that players look in the direction they are moving.
  - Existing wayfinding guidance: leading lines only guide where the player has a choice; in a one-way corridor they do no guidance work.
  - In-world signage is rated about 40% and is easily mistaken for irrelevant set dressing, so a sign alone is a weak leading cue.
- **Trade-off:** Ground lines are subtle and immersive but only a share of players read them; breadcrumbs are clearer but feel more directed.
- **Sources:** [1](https://book.leveldesignbook.com/process/blockout/wayfinding)
- **Linked challenges:** `pairs_with` `ch_level_wayfinding_readability`: Adds ground-composition detail to the existing wayfinding node.; `pairs_with` `ch_level_lighting_path_highlighting_hints`: Lines should end at a lit goal.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.4.

### Roblox decorative meshes or trees have an invisible wall or block doorways after the art pass (`ch_roblox_mesh_collision_invisible_wall`)
- **Symptom:** Players bump into or get stuck on an invisible boundary around a decorative mesh, or cannot walk through an opening that is clearly visible.
- **Fix:** Inspect the mesh CollisionFidelity in Studio (Visualization Options, Collision fidelity). If it is Box, try Hull or PreciseConvexDecomposition. If concave openings still fail, set CanCollide false on the decoration and add invisible simple parts (for example a cylinder for a trunk) sized to the visible shape.
- **Concrete settings & micro-insights:**
  - Roblox CollisionFidelity Default uses a voxel-based convex-hull decomposition that is relatively fast but may not be highly accurate, especially for holes, doorways and cavities.
  - Hull uses the convex hull of the visual mesh, so any opening or hollow is filled. Box uses a bounding box around the mesh and is documented as ideal for small or non-interactive objects.
  - PreciseConvexDecomposition uses a HACD variant and is the most accurate option, with built-in tolerances that reduce hull count by compromising accuracy; it has the highest performance cost.
  - A newer Tunable fidelity supports a precision slider for convex decomposition; existing experiences are unaffected.
  - DevForum thread 'Mesh has invisible wall' (March 2022): a tree had an invisible wall around it; the reply suggested checking CollisionFidelity, trying PreciseConvexDecomposition or Hull if it was Box, and otherwise disabling the tree collision and adding an invisible cylinder or two where the hitbox should be.
  - CanCollide false stops physical collision but Touched events still fire, so decorative triggers keep working.
- **Trade-off:** Precise collision matches art but costs physics time on many decorative meshes; simple invisible proxies are cheap and predictable but must be placed and updated by hand.
- **Sources:** [1](https://create.roblox.com/docs/workspace/collisions) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/enums/CollisionFidelity.yaml) 
- **Linked challenges:** `pairs_with` `ch_level_metrics_greybox_scale`: Collision margins set in greybox must survive the art pass.; `pairs_with` `ch_decorative_collision_proxy_handoff`: Same handoff problem across engines.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.6.

### Godot imported art meshes snag players on small details or cost too much because collision copies the render mesh (`ch_godot_decorative_mesh_collision_proxy`)
- **Symptom:** Players snag on small decorative details of imported meshes, or collision is slow because every art triangle is a collision triangle.
- **Fix:** Model a simplified collision mesh alongside the art and import it with the -colonly suffix so the visible mesh and the collision are separate. Use -col (trimesh) for level geometry when accuracy matters, avoid -convcol for level geometry because convex shapes fill openings, and exclude small details from collision for performance and game feel.
- **Concrete settings & micro-insights:**
  - Godot import suffix -col adds a child static collision node using the same geometry as the mesh: a triangle mesh collision shape, slow but accurate, usually what you want for level geometry.
  - -convcol creates a convex shape, which cannot represent concave angles, so convex collision shapes are generally not suited for level geometry.
  - -colonly removes the mesh on import and creates a StaticBody3D collision instead, which separates the visual mesh from the actual collision; -convcolonly does the same with a convex shape.
  - The docs warn that in both -col and -convcol cases the visual geometry may be too complex or not smooth enough for collisions, creating physics glitches and slowing the engine.
  - Godot collision shapes guide: if a level has small details, exclude them from collision for performance and game feel by building a simplified collision mesh in a 3D modeler.
  - Concave (trimesh) shapes only work within StaticBodies, and contact reporting can be less precise than primitive shapes.
- **Trade-off:** Trimesh collision from art is accurate but slow and snaggy; simplified proxies are smooth and cheap but need authoring and can drift from the art when it changes.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/assets_pipeline/importing_3d_scenes/node_type_customization.rst) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/collision_shapes_3d.rst)
- **Linked challenges:** `pairs_with` `ch_decorative_collision_proxy_handoff`: Godot-specific import workflow for the same handoff.; `pairs_with` `ch_level_metrics_greybox_scale`: Keep greybox collision margins when art replaces blockout.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.55.

### Unreal art meshes block openings or catch players because auto-generated simple collision fills gaps (`ch_unreal_simple_collision_proxy_openings`)
- **Symptom:** After replacing blockout with art, players cannot pass through visible openings or catch on collision that does not match the mesh.
- **Fix:** Show Simple Collision in the Static Mesh editor and inspect hulls. Replace one big hull with several convex hulls placed around openings, or author convex UCX_MeshName_00 hulls in a modeller and import them with the mesh. Use Blocking Volumes for invisible blockers, and reserve Complex Collision (per-triangle) for rare cases because it is expensive.
- **Concrete settings & micro-insights:**
  - World of Level Design UE5 guide: imported collision hulls must be convex and cannot be concave or have holes; a concave collision shape is rounded out by UE5, altering the hull.
  - UCX_ prefix (for example UCX_Cube_00) marks convex collisions on FBX import; UE5 then ignores Generate Missing Collisions for that mesh. UBX_, USP_ and UCP_ exist for box, sphere and capsule.
  - Doorway example: five primitive collision hulls around the opening keep the doorway passable.
  - Auto convex decomposition settings mentioned: 8-16 max vertices per hull and 100,000-500,000 precision; aim for the lowest hull and vertex count that stays accurate.
  - Complex Collision uses the mesh triangles, is expensive for complex meshes and unnecessary for most environment assets.
  - Blocking Volumes are invisible in game and prevent players passing through.
  - If a mesh already has UE5-generated collisions, remove them before reimporting UCX hulls to avoid extra collisions added on top.
- **Trade-off:** Multiple convex hulls keep openings clear and stay cheap but take authoring time; complex collision is exact but costly and can catch players on detail.
- **Sources:** [1](https://www.worldofleveldesign.com/categories/ue5/collisions-guide.php)
- **Linked challenges:** `pairs_with` `ch_decorative_collision_proxy_handoff`: Unreal-specific proxy workflow.; `pairs_with` `ch_level_metrics_greybox_scale`: Openings sized in greybox must stay open after art.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.5.

### Greybox-to-art handoff introduces invisible snags because decorative meshes bring their own collision (`ch_decorative_collision_proxy_handoff`)
- **Symptom:** Players get stuck on invisible edges, ledges or walls that appeared with the art pass, or slide oddly over decorative detail.
- **Fix:** Keep the tested greybox collision (or simple proxies) as the gameplay collision where possible. For decorative meshes, disable collision or use simplified convex proxies, and keep small details out of collision. Re-run the greybox traversal test after the art pass and visualize collision geometry in the editor.
- **Concrete settings & micro-insights:**
  - Roblox: Default CollisionFidelity may be inaccurate for holes, doorways and cavities; Box wraps the bounding box, which is documented as ideal for small or non-interactive objects.
  - Godot: exclude small level details from collision for performance and game feel, using a simplified collision mesh; -colonly separates visual mesh and collision.
  - Unreal: convex hulls cannot have holes, so openings need several hulls; Blocking Volumes give invisible blockers.
  - Godot: most games do not have 100% accurate collision and hide the inaccuracy or make it unnoticeable in normal play.
  - Hollow Knight production order put the art dressing pass after blockout and before enemy and interactivity placement, so collision-relevant checks belong after dressing.
- **Trade-off:** Proxy collision keeps movement predictable but can leave visible gaps between art and collision; art-derived collision matches visuals but adds snags and cost.
- **Sources:** [1](https://create.roblox.com/docs/workspace/collisions) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/collision_shapes_3d.rst) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/assets_pipeline/importing_3d_scenes/node_type_customization.rst) [4](https://www.worldofleveldesign.com/categories/ue5/collisions-guide.php) [5](https://www.pcgamer.com/how-to-design-a-great-metroidvania-map/)
- **Linked challenges:** `pairs_with` `ch_level_metrics_greybox_scale`: Greybox metrics are the baseline the art pass must preserve.; `pairs_with` `ch_roblox_mesh_collision_invisible_wall`: Roblox case.; `pairs_with` `ch_godot_decorative_mesh_collision_proxy`: Godot case.; `pairs_with` `ch_unreal_simple_collision_proxy_openings`: Unreal case.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.55.

### Metroidvania progression feels linear or over-gated because ability gates are all mandatory (`ch_metroidvania_ability_gating_optional_powerups`)
- **Symptom:** Players feel funnelled through one route, or progression stalls because every branch needs a specific upgrade.
- **Fix:** Tie progression to new mechanics (double jump, dash, new movement) rather than arbitrary keys. Past the opening, keep at least two or three areas explorable at any time. Soften hard gating so some power-ups are optional, and leave unintended skips in unless they let players get stuck.
- **Concrete settings & micro-insights:**
  - Game Wisdom defines Metroidvania as using new mechanics and systems as a form of gating progression, and says there should always be at least two or three different areas the player can explore at any given time past the opening.
  - Hollow Knight (PC Gamer interview): the team started with abilities in a rough linear order, then sectioned the progression to be less linear and chipped away at hard gating until many power-ups were optional; speedrunners finish with barely any power-ups.
  - Hollow Knight skip policy: leave unintended skips in unless a player can easily, without realizing it, get stuck; some flying enemies were placed specifically so players can bounce off them and skip areas, such as a mosquito early in Greenpath.
  - Hollow Knight contrasts its get-lost-and-discover approach with roller-coaster, funnelled Metroidvanias such as Guacamelee, which give a clearer goal and make it easier to know what the player has at any point.
- **Trade-off:** Optional gates and skips reward mastery and discovery but make it harder to know the player's state; hard gates give pacing control but feel linear.
- **Sources:** [1](https://game-wisdom.com/critical/metroidvania-game-design) [2](https://www.pcgamer.com/how-to-design-a-great-metroidvania-map/)
- **Linked challenges:** `pairs_with` `ch_procgen_lock_key_solvability`: Ability gates are abstract locks; order must stay solvable.; `pairs_with` `ch_metroidvania_backtracking_connections`: Gating choices shape backtracking.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.55.

### Backtracking in a metroidvania is tedious because areas lack shortcuts and connections (`ch_metroidvania_backtracking_connections`)
- **Symptom:** Players complain that returning to earlier areas is boring, or cannot find how areas connect.
- **Fix:** Connect areas with as many links, loops and shortcuts as possible so backtracking becomes a short route. Keep the world spatially consistent (no paradoxical room connections) so players can map it mentally. Make return trips worthwhile with new areas, upgrades or secrets rather than small currency.
- **Concrete settings & micro-insights:**
  - Hollow Knight (PC Gamer): the team wanted as many connections between areas as possible because it helps backtracking; it is annoying to be very close to a place you want to reach and unable to get there.
  - Hollow Knight kept the world about 98% spatially pure, with only small cheats such as a tiny room extending lower than it should, and never a room that is a paradox, so players can map it in their heads.
  - Game Wisdom: forced backtracking is considered poor design, but leaving breadcrumbs of areas to return to motivates exploration; there must be a good reason to return, not just extra health or currency.
  - Castlevania: Symphony of the Night hidden paths led to new areas, health increases, items and a second harder castle for the true ending.
  - Hollow Knight cut a very large area partly because the game was already overwhelming for some players, who must keep much of the map in their head.
- **Trade-off:** Many connections shorten backtracking but make progression harder to control; fewer links control order but add tedious travel.
- **Sources:** [1](https://www.pcgamer.com/how-to-design-a-great-metroidvania-map/) [2](https://game-wisdom.com/critical/metroidvania-game-design)
- **Linked challenges:** `pairs_with` `ch_metroidvania_ability_gating_optional_powerups`: Gates decide when connections open.; `pairs_with` `ch_procgen_landmark_dead_end_readability`: Loops and landmarks reduce maze-like backtracking.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.55.

### Metroidvania map planned only as a critical path feels game-like and lacks discovery (`ch_metroidvania_world_first_layout_discovery`)
- **Symptom:** The map works as a route but players say it feels artificial, or getting lost leads only to blockades and repeated enemies.
- **Fix:** Lay out areas as a coherent world first (a central crossroads with regions around it), then fit progression into it. Block out rooms quickly with plain tiles and test reach, then dress and place enemies. Put small secrets and unique enemies in side rooms so wandering pays off.
- **Concrete settings & micro-insights:**
  - Hollow Knight (PC Gamer): the team started with the idea of the world rather than an analytical path, and contrasted this with building the world around the path, as more funnelled games do.
  - Early structure: a town at the top, Forgotten Crossroads in the middle, fungus area left, desert right, City of Tears below, with one boss per outer land; the finished game keeps that shape blown up.
  - The original game jam idea used prefab rooms rearranged procedurally; it was abandoned as a headache and not fun for storytelling, design or technically.
  - Blockout used black 64x64 pixel tiles that were quick to paint and test; from memory, a world took about two days of tiling from sketches and about four days for the art pass to reach roughly 85-90%.
  - To reward getting lost, the team added little secrets and a diverse range of enemies, such as a room with an enemy found nowhere else.
  - The Level Design Book notes that building around a critical path usually results in a video-game-y feeling space.
- **Trade-off:** World-first layout supports discovery and coherence but gives less control over pacing; path-first layout controls pacing but can feel artificial.
- **Sources:** [1](https://www.pcgamer.com/how-to-design-a-great-metroidvania-map/) [2](https://www.gamedeveloper.com/design/how-the-i-hollow-knight-i-devs-mapped-out-their-metroidvania-) [3](https://book.leveldesignbook.com/process/layout/criticalpath.md)
- **Linked challenges:** `pairs_with` `ch_metroidvania_backtracking_connections`: World coherence supports mental mapping.; `pairs_with` `ch_level_wayfinding_readability`: Deliberate anti-wayfinding suits discovery-led worlds.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.5.

### GroundsJS footprints and tracks disappear after long trips, teleports or many visited areas (`ch_groundsjs_reactive_track_cache_retirement`)
- **Symptom:** Footprints or tyre tracks are gone when the player walks back, especially after a long trip, a teleport or visiting many areas.
- **Fix:** Treat the reactive cache as short-term memory. For trails that must persist across the world, record contact events (position, kind, direction, tick) in the host and re-stamp them when the area returns. Avoid instant moves of a full window width or more when history matters, and keep coordinates local in large worlds.
- **Concrete settings & micro-insights:**
  - README limits: the reactive field follows a player or camera; a fixed-size cache retains recently visited tracks just outside the detailed area, and long trips, teleports and cache pressure can retire them. Use a local coordinate system for large worlds.
  - REACTIVE.md: the outer window spans three field widths and stores up to 2 * resolution recently allocated blocks of 12 x 12 samples; a full cache reuses the oldest slots, and moving beyond the outer window retires their contents.
  - An instantaneous move of at least one fine window width on either axis clears all history. For persistent trails over an entire world, save contacts in the host.
  - Source history.js: capacity = n * 2 blocks of 12 x 12 samples, allocated round-robin, so the oldest block is reused when full. Source field.js: history is kept only when the move is under n cells on both axes.
  - Test 'a return trip restores an older cut, while wind, reset and travel still retire it' checks that a gradual return restores the cut, wind ages stored cuts, clear() removes them, and a long stepped trip retires them.
  - Default window is 12 m wide with 512 samples per side at high, 384 at medium and 256 at low quality.
- **Trade-off:** A bounded cache keeps memory fixed and restores nearby tracks cheaply, but world-wide persistence needs a host-side contact log and replay.
- **Sources:** [1](https://raw.githubusercontent.com/maxliebscher/groundsjs/main/README.md) [2](https://raw.githubusercontent.com/maxliebscher/groundsjs/main/docs/REACTIVE.md) [3](https://cdn.jsdelivr.net/gh/maxliebscher/groundsjs@main/src/reactive/history.js) [4](https://cdn.jsdelivr.net/gh/maxliebscher/groundsjs@main/src/reactive/field.js) [5](https://cdn.jsdelivr.net/gh/maxliebscher/groundsjs@main/test/reactive.test.mjs)
- **Linked challenges:** `pairs_with` `ch_groundsjs_deformation_replay_determinism`: Replaying saved contacts depends on ordered stamps.; `pairs_with` `ch_large_world_precision_jitter`: Local coordinates also protect precision far from the origin.; `pairs_with` `ch_chunk_streaming_hitch_budget`: Large worlds stream areas in and out around the player.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.75.

### Deformable ground in multiplayer may differ between clients if stamps or ticks arrive in different orders (`ch_groundsjs_deformation_replay_determinism`)
- **Symptom:** Players in a shared session see different tracks, or a late joiner's ground does not match others.
- **Fix:** Use createDeformation (the simulation without a mesh, intended for a game server) as the authority or run the same ordered event stream on every peer. Stamp once per planted foot, use sweeps for continuous motion, step with fixed ticks, and apply inputs in the same order on the same ticks. Compare field samples between peers in tests.
- **Concrete settings & micro-insights:**
  - REACTIVE.md: createDeformation runs the same simulation without a mesh, for instance on a game server. step(seconds) accumulates time in 1/60 s ticks; for deterministic replay, apply inputs in the same order on the same ticks. stamp is immediate.
  - Test 'equal fixed steps replay bit for bit including across physical texture seams': two fields with the same stamps, one stepped 120 times by 1/120 s and one 25 times by 1/25 s, both reach time 1 and have deeply equal sample data, for snow, mud, sand and wetSand.
  - Test 'rendering and server fields agree through off-screen weather and repeated visits': createDeformation and createReactiveGround given the same moves, stamps and steps return deeply equal surfaceAt samples.
  - Stamps are not stored as a log: stamp.js writes straight into the sample grid, and the history cache stores sample values, so the host must keep the contact list if it wants to replay.
  - Stamp edges use a seeded integer-hash grain and noise anchored in world metres, so the seed must match across peers; the default seed is 815.
  - The library documents same-runtime replay; it does not document bit-identical results across different browsers or JavaScript engines, and no answer to the multiplayer determinism question was found in the repository docs.
- **Trade-off:** Sending ordered contact events is compact and lets each peer simulate, but any ordering or tick mismatch diverges; sending field snapshots is robust but heavy.
- **Sources:** [1](https://raw.githubusercontent.com/maxliebscher/groundsjs/main/docs/REACTIVE.md) [2](https://cdn.jsdelivr.net/gh/maxliebscher/groundsjs@main/test/reactive.test.mjs) [3](https://cdn.jsdelivr.net/gh/maxliebscher/groundsjs@main/src/reactive/stamp.js) [4](https://cdn.jsdelivr.net/gh/maxliebscher/groundsjs@main/src/reactive/field.js)
- **Linked challenges:** `pairs_with` `ch_procgen_seed_determinism`: Shared seeds need stable hashes and matching generator versions.; `pairs_with` `ch_groundsjs_reactive_track_cache_retirement`: Retired history cannot be restored without saved contacts.; `pairs_with` `ch_godot_voxel_multiplayer_sync_experimental`: Server-authoritative terrain edits face the same ordering problem.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.78.

### GroundsJS static grounds get heavy or imprecise when stretched beyond a small site or across a large world (`ch_groundsjs_static_site_size_and_local_coords`)
- **Symptom:** A large static ground takes long to build, looks coarse, or behaves badly far from the origin.
- **Fix:** Keep each static ground within about 40 x 40 m, tile larger areas from several sites, and use the player-following reactive ground for tracks. Use local coordinates for large worlds, and place the reactive group with an identity transform.
- **Concrete settings & micro-insights:**
  - README limits: static sites are intended for up to about 40 x 40 m per ground; the surface mesh and stones are built up front, and blades are built as the camera approaches.
  - Use a local coordinate system for large worlds (README limits).
  - REACTIVE.md: the group uses world coordinates and should have an identity transform; the mesh holds grid addresses for vertex displacement, so use at() for support instead of a CPU raycast on its buffer geometry.
  - Reactive sampling uses the triangle the mesh diagonal defines; bilinear interpolation would let a foot pass through the side of a deep print (field.js comment).
  - Walking-line defaults in IMPRESSIONS.md: stride 0.70 m, transverse spacing 0.18 m, foot length 0.29 m, width 0.10 m, depth 0.019 m.
- **Trade-off:** Small sites keep detail and build time manageable but need tiling and blending at borders.
- **Sources:** [1](https://raw.githubusercontent.com/maxliebscher/groundsjs/main/README.md) [2](https://raw.githubusercontent.com/maxliebscher/groundsjs/main/docs/REACTIVE.md) [3](https://cdn.jsdelivr.net/gh/maxliebscher/groundsjs@main/src/reactive/field.js) [4](https://raw.githubusercontent.com/maxliebscher/groundsjs/main/docs/IMPRESSIONS.md)
- **Linked challenges:** `pairs_with` `ch_large_world_precision_jitter`: Local coordinates are the same remedy as floating origin.; `pairs_with` `ch_groundsjs_reactive_track_cache_retirement`: Reactive windows follow the player instead of covering the site.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### GroundsJS WebGPU node entry looks different or compiles slowly on untested GPUs and browsers (`ch_groundsjs_webgpu_node_entry_experimental`)
- **Symptom:** Grounds render differently, fail to build, or hitch on first display when using the WebGPU node path.
- **Fix:** Use the main entry with WebGLRenderer unless WebGPU is required. If using groundsjs/nodes, keep each ground and its renderer on the same path, call renderer.compileAsync or precompile the visible ground before showing it, avoid logarithmic depth, and run the comparison page on target hardware.
- **Concrete settings & micro-insights:**
  - README: the node entry remains experimental because hardware validation covers one GPU, browser and Three.js revision; it passed 250 of 250 image comparisons on an RTX 3080 Laptop with Chrome 159 and Three r187.
  - On a 0-255 scale, WebGPU's highest RGB mean absolute errors were 2.466 for ash stripes and 1.926 for volcanic rock, next highest 0.782; WebGL2 nodes peaked at 0.070.
  - Custom GLSL is limited: only constructs used by GroundsJS are translated, and unsupported statements fail at material build time.
  - Height and depth: regular meshes only for depth; await depth.prepare(renderer) before updating; logarithmic depth is unsupported.
  - First compilation takes longer with nodes, about 0.2 to 1.1 seconds per ground in the reported run; prepare grounds before showing them.
  - Peer dependency: three >=0.185.1 <0.189. Main entry and node entry must not be mixed for one ground.
- **Trade-off:** The node entry enables WebGPURenderer but carries single-GPU validation and longer compiles; the classic entry is proven on WebGL2 but cannot use WebGPU.
- **Sources:** [1](https://raw.githubusercontent.com/maxliebscher/groundsjs/main/README.md) [2](https://raw.githubusercontent.com/maxliebscher/groundsjs/main/docs/NODES.md) [3](https://raw.githubusercontent.com/maxliebscher/groundsjs/main/package.json)
- **Linked challenges:** `pairs_with` `ch_groundsjs_static_site_size_and_local_coords`: Same library limits.; `trades_off_against` `ch_groundsjs_reactive_track_cache_retirement`: Renderer choice does not change cache behaviour but adds compile cost.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.7.

### Choosing between a deformable reactive ground library and a layered realistic snow shading lab (`ch_groundsjs_vs_layered_snow_lab_choice`)
- **Symptom:** The team picks a snow resource and later finds it lacks either believable deformation or the layered look they wanted.
- **Fix:** If actors must sink, leave persistent tracks, or query support height, compaction, grip and slide, use a reactive ground such as GroundsJS. If the goal is realistic snow appearance in a small area, use a layered shading lab and diagnose look problems by layer. Both can be combined by using one for simulation and studying the other for shading cues.
- **Concrete settings & micro-insights:**
  - GroundsJS README: 58 surfaces with height, wetness, wear and footstep data; the mesh and the rolling ball use the same height data.
  - REACTIVE.md default depths: snow 0.46 m, mud 0.155 m, sand 0.124 m, wetSand 0.074 m; surfaceAt reports sinkDepth, compaction, waterDepth, resistance, grip and slide.
  - Choose a cell smaller than about a quarter of the narrowest contact so tread blocks resolve.
  - The wobble-fx snow lab (MIT, Three.js, WebGL 2), already recorded in the VFX chapter, builds realistic snow from twelve toggleable layers and maps symptoms to layers, with sharp detail covering about 14 m and phone performance unmeasured.
  - GroundsJS blades and stones receive shadows but do not cast them.
- **Trade-off:** Simulation gives gameplay feedback but costs CPU field updates; layered shading gives a rich look without gameplay deformation.
- **Sources:** [1](https://raw.githubusercontent.com/maxliebscher/groundsjs/main/README.md) [2](https://raw.githubusercontent.com/maxliebscher/groundsjs/main/docs/REACTIVE.md)
- **Linked challenges:** `pairs_with` `ch_groundsjs_reactive_track_cache_retirement`: Reactive ground persistence limits.; `pairs_with` `ch_terrain_lod_cracks_seams`: Terrain shading and slope rules for large snow areas.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Procedural vegetation looks uniform or grows on roads, cliffs and river beds (`ch_vegetation_cascade_placement_rules`)
- **Symptom:** Vegetation looks like uniform random scatter, repeats species unnaturally, or grows where it should not.
- **Fix:** Build placement as stacked rules. Spawn large trees first, then medium trees around them, then small trees and bushes. Filter by density, scale, slope and spacing, then by sun direction, species per terrain material, and inclusion or exclusion masks such as flow maps, river beds and cliffs. Combine rules with a delete threshold, and remove roads, railways, water and footpaths automatically.
- **Concrete settings & micro-insights:**
  - Ghost Recon Wildlands vegetation (80.lv interview with technical artist Maximilien Cleda): a cascade of vegetation where big trees spawn medium trees, which spawn small trees and bushes.
  - Rule layers: first density, scale, slope and space between assets; then sun direction, which species on which material splatting, and material inclusion or exclusion such as flow maps, river beds and cliffs; several rules can be combined with a delete threshold between them.
  - Roads, railway, water area and footpath are removed automatically.
  - Asset side: use different growth steps of the same species and avoid too many species per rule; more species make a natural result harder and cost memory.
  - Vegetation rules were matched to terrain material repartition rules, so the amount of vegetation-friendly material, rocks and flow maps directly affected how a forest looked.
- **Trade-off:** More rule layers give believable distribution but add tuning and dependencies on terrain masks.
- **Sources:** [1](https://80.lv/articles/vegetation-generation-in-ghost-recon-wildlands)
- **Linked challenges:** `pairs_with` `ch_terrain_mask_driven_material_and_scatter`: Placement reads masks produced by the terrain pipeline.; `pairs_with` `res_protonscatter`: Scatter add-on that can project and filter placements.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.62.

### Terrain materials and props ignore slope, altitude, flow and curvature, so landscapes look painted at random (`ch_terrain_mask_driven_material_and_scatter`)
- **Symptom:** Cliffs have grass on vertical faces, river beds lack stones, and props ignore the terrain shape.
- **Fix:** Generate terrain masks such as slope, height, flow map, density, deposition and curvature, and use them as parameters for procedural terrain material sets. Reuse the same terrain information for scatter rules: materials, curvature, align on slope, cliff and road detection.
- **Concrete settings & micro-insights:**
  - Ghost Recon Wildlands landscape pipeline (80.lv): procedural materials called Terrain Procedural Set use parameters by slope, height, flow map, density map, deposition map and curvature.
  - Rock scattering used terrain information to define scattering rules, as the decal tools did: materials, curvature, align on slope, cliff and road detection; with 11 ecosystems, rules differed per part of the world.
  - Horizon Zero Dawn world data maps include Erosion_Wear, Erosion_Flow, Erosion_Deposition, Terrain_Cavity and Water_Flow at 0.5 m resolution, alongside placement maps at 1.0-2.0 m.
  - Existing terrain LOD guidance: slope and height shading example puts rock where the surface tilts past about 30 degrees and snow high up only where flat enough.
- **Trade-off:** Shared masks keep materials and props consistent but tie art changes to mask generation.
- **Sources:** [1](https://80.lv/articles/landscape-and-material-pipeline-of-ghost-recon-wildlands) [2](https://www.guerrilla-games.com/media/News/Files/GDC2017_VanMuijden_GPUBasedProceduralPlacementInHorizonZeroDawn.pdf)
- **Linked challenges:** `pairs_with` `ch_vegetation_cascade_placement_rules`: Vegetation rules consume these masks.; `pairs_with` `ch_terrain_lod_cracks_seams`: Slope and height shading rules.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.58.

### Runtime procedural placement changes when the player moves or revisits, or objects overlap (`ch_density_map_placement_local_stability`)
- **Symptom:** Procedural props shift between visits, or trees and rocks intersect.
- **Fix:** Do not place objects directly from random draws tied to visit order. Generate density maps from streamed world data, discretize them with a dither pattern whose spacing matches the footprint, and use layered density maps with a two-sided threshold test so layers with the same footprint do not collide. Keep placement deterministic and locally stable.
- **Concrete settings & micro-insights:**
  - Horizon Zero Dawn GDC 2017 (Jaap van Muijden): goals were quick iterations, large variety, believable look and art directability, with data driven, deterministic and locally stable placement.
  - Density-based placement: procedural logic does not directly place objects; it generates 2D density maps that are discretized.
  - The GENERATE step is dither based and responsible for collision; patterns follow even spread thresholds and maximize 2D distance, scaled to the footprint.
  - Collisions between layers with different footprints need read-back and dependencies; layers with the same footprint use layered dithering with two values in the density map and a two-sided threshold test.
  - Reported scale: procedural placement for all nature, 500+ asset types, 100,000+ objects in scene, about 250 microseconds average busy load on GPU.
  - World data is a collection of streamed 2D maps, all generated and all paintable, about 4 MB per km2.
  - Ecotopes describe environments and determine asset types, distribution, colorization, weather, effects, sound and wildlife.
- **Trade-off:** Density maps and dithering keep placement stable and parallel but constrain spacing to pattern footprints.
- **Sources:** [1](https://www.guerrilla-games.com/media/News/Files/GDC2017_VanMuijden_GPUBasedProceduralPlacementInHorizonZeroDawn.pdf) [2](https://www.guerrilla-games.com/read/gpu-based-procedural-placement-in-horizon-zero-dawn) [3](https://media.gdcvault.com/gdc2018/presentations/gilbert_sanders_between_tech_and.pdf)
- **Linked challenges:** `pairs_with` `ch_infinite_chunk_generation_determinism`: Local stability is the placement form of visit-order independence.; `pairs_with` `ch_vegetation_cascade_placement_rules`: Rule layers feed density.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.86, novelty 0.7.

### Dense forests cost too much because every instance uses the same LOD distances (`ch_foliage_density_lod_distance_modulation`)
- **Symptom:** Frame rate drops in dense forests even though sparse areas run fine.
- **Fix:** Make LOD switch distances depend on local density: denser areas use more aggressive distances and switch sooner to the last LOD, an imposter. Generate imposters inside the engine so they match the 3D model, with channels for light direction, fake shadowing and translucency.
- **Concrete settings & micro-insights:**
  - Ghost Recon Wildlands vegetation: instead of a fixed LOD distance per asset, the team modulated those values depending on vegetation density; the same asset may have different LOD values depending on its position in the world.
  - More density means more aggressive values and a quicker switch to the last LOD, the imposter.
  - Imposters are dynamic billboards showing different side views depending on camera angle, generated inside the engine to avoid mismatch with the 3D model.
- **Trade-off:** Density-based LOD saves cost in forests but can make dense areas look flatter sooner.
- **Sources:** [1](https://80.lv/articles/vegetation-generation-in-ghost-recon-wildlands)
- **Linked challenges:** `pairs_with` `ch_vegetation_cascade_placement_rules`: Density comes from the placement rules.; `pairs_with` `ch_mesh_lod_simplification_seams`: LOD switching artifacts on meshes.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.55.

### Scatter tools place props on a flat plane or inside excluded areas instead of on terrain and rocks (`ch_scatter_modifier_stack_projection_negative_shapes`)
- **Symptom:** Props are placed on a plane rather than the ground, or appear where they should not, such as roads and clearings.
- **Fix:** Use ProtonScatter or a similar modifier stack: create points on a grid, randomly or along edges, define the domain with Box, Sphere and Path shapes, mark shapes negative to exclude areas, and project points onto surfaces using colliders.
- **Concrete settings & micro-insights:**
  - ProtonScatter README: a ProtonScatter node holds positioning rules edited like Blender's modifier stack; some modifiers create points, others change their transforms.
  - Scatter shapes are Box, Sphere and Path and can be combined; a shape shown in red is marked negative and new items will not appear inside.
  - Showcase: large rocks are placed randomly, then trees, grass and details are projected onto the rocks' collider surfaces; mushrooms are projected in a random direction until they hit a tree.
  - ProtonScatter is a Godot 4 add-on.
- **Trade-off:** Projection onto colliders follows real surfaces but needs collision on target meshes, which can conflict with simplified decorative collision.
- **Sources:** [1](https://raw.githubusercontent.com/HungryProton/scatter/main/README.md)
- **Linked challenges:** `pairs_with` `res_protonscatter`: Existing resource entry.; `pairs_with` `ch_vegetation_cascade_placement_rules`: Exclusion shapes implement road and path removal.; `pairs_with` `ch_decorative_collision_proxy_handoff`: Projection needs colliders on decorative meshes.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.45.

### Godot Voxel Tools project picks the wrong edition or Godot version and loses features or export support (`ch_godot_voxel_edition_and_version_choice`)
- **Symptom:** Exports fail to open scenes, SIMD noise is missing, or the extension crashes where the module does not.
- **Fix:** Choose the module edition for the most tested path and FastNoise2, accepting custom editor builds and export templates. Choose the GDExtension to use official Godot 4.4.1 or later and normal templates, but expect less testing and no FastNoise2. Do not mix a module build with the extension, or classes conflict.
- **Concrete settings & micro-insights:**
  - Getting Voxel Tools: the GDExtension works with an official build of Godot 4.4.1 or later; it is more recent and has had less testing.
  - Differences list: FastNoise2 is not included in the GDExtension.
  - Module exports need custom templates containing the module; a vanilla template fails to open some scenes.
  - GDExtension config lists Windows x86_64, Linux x86_64, macOS x86_64 and arm64, iOS arm64, Android x86_64 and Android arm64.
  - Switching from module to GDExtension requires an official Godot without the module, otherwise classes conflict.
  - Changelog: 1.7 (20/08/2026) fixed extension crashes in inspector previews; 1.7.1 dev fixed GDExtension metadata loading (only the first metadata loaded) and a VoxelBlockSerializer crash in the GDExtension build.
  - C# with the module needs a self-generated SDK; extension classes are reached from C# through reflection calls.
- **Trade-off:** The module is mature and includes FastNoise2 but needs custom builds; the extension is easier to install but less tested and lacks FastNoise2.
- **Sources:** [1](https://voxel-tools.readthedocs.io/en/latest/getting_the_module/) [2](https://voxel-tools.readthedocs.io/en/latest/changelog/) [3](https://raw.githubusercontent.com/Zylann/godot_voxel/master/README.md)
- **Linked challenges:** `pairs_with` `ch_godot_voxel_fastnoise2_platform_limits`: FastNoise2 availability depends on edition and CPU.; `pairs_with` `res_godot_terrain3d`: Heightmap terrain alternative in Godot.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.62.

### Multiplayer voxel terrain is out of sync, has holes on clients, or cannot use LOD terrain (`ch_godot_voxel_multiplayer_sync_experimental`)
- **Symptom:** Clients see holes in terrain, blocks that differ from the server, or edits missing near other players.
- **Fix:** Make the server authoritative. On the server add VoxelTerrain with a VoxelTerrainMultiplayerSynchronizer child, create a VoxelViewer per player with network_peer_id and requires_data_block_notifications, and turn off require_visuals for remote players. On the client add the synchronizer with the same name and one local VoxelViewer with a slightly larger view distance than the server. Set up multiplayer before the terrain starts processing.
- **Concrete settings & micro-insights:**
  - Multiplayer docs: not all engine features are supported; support is still very experimental and might change.
  - 2023/04/13 setup uses VoxelTerrainMultiplayerSynchronizer; the client needs a VoxelViewer to know when to unload, because the server does not send that, and a slightly larger client view distance reduces holes.
  - Older 2022/01/31 setup: if a block was never edited (info.are_voxels_edited()), the server can tell the client to generate it locally instead of sending data; try_set_block_data cancels blocks still loading so a received edited block is not overwritten.
  - With VoxelLodTerrain: no support for now, but planned.
  - Protocol notes: RPCs use UDP; large voxel sends could be limited in speed; a diff map with 1 bit per voxel could send only differences when less than 30% of a block changed, if clients may know the world seed.
  - Issue #569 (October 2023): block_loaded does not fire on clients; the maintainer suggested polling VoxelTool.is_area_editable or VoxelTerrain.is_area_meshed to hold player movement until terrain is ready.
- **Trade-off:** Server authority keeps edits consistent but costs bandwidth and setup; letting clients generate unedited blocks saves bandwidth but requires deterministic generators.
- **Sources:** [1](https://raw.githubusercontent.com/Zylann/godot_voxel/master/doc/source/multiplayer.md) [2](https://www.gitmemories.com/Zylann/godot_voxel/issues/569)
- **Linked challenges:** `pairs_with` `ch_godot_voxel_generator_determinism_multipass`: Local generation on clients needs deterministic generators.; `pairs_with` `ch_groundsjs_deformation_replay_determinism`: Ordered edits versus snapshots trade-off.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.7.

### Continuous voxel editing lags seconds behind or shows temporary holes between neighbouring meshes (`ch_godot_voxel_realtime_edit_backlog`)
- **Symptom:** Terrain updates take up to seconds during continuous editing, and seams or holes flicker between neighbouring chunks.
- **Fix:** Do not issue edits every frame faster than the engine can apply them. Limit edits to physics ticks or about 30 per second, or only edit when get_statistics().remaining_main_thread_blocks is 0. Use bulk functions such as do_sphere, do_box and paste instead of per-voxel set_voxel, test in release_debug or release builds, and turn off collision generation while sculpting if raycasts are not needed.
- **Concrete settings & micro-insights:**
  - Issue #225 (January 2021): do_sphere once per frame became very slow, taking up to a few seconds to update when requesting one update per frame; rebuilding in release_debug gave an instant increase and allowed near-realtime spheres of radius 5, and turning off visible collision shapes allowed radius 10.
  - Waiting until remaining_main_thread_blocks == 0 before the next do_sphere allowed radius 15 with a reduced update rate.
  - Maintainer: main-thread tasks run within an 8 ms budget per frame and are limited by mesh upload and collision shape creation; collision construction is on the main thread and among the slowest steps.
  - Uncapped FPS can spam edits far more than 60 times per second; use _physics_process or reduce to about 30 edits per second.
  - Temporary holes between adjacent meshes happen because updates are asynchronous.
  - Performance docs: a single set_voxel locks the block, may allocate uniform blocks, schedules remeshing, may schedule an area-changed RPC and updates instancer contacts; bulk edits pay that overhead once.
  - LOD terrain editing applies to LOD0.
- **Trade-off:** Throttling edits keeps updates responsive but lowers sculpting smoothness; disabling collisions speeds edits but breaks collision-based raycasts.
- **Sources:** [1](https://www.gitmemories.com/Zylann/godot_voxel/issues/225) [2](https://voxel-tools.readthedocs.io/en/latest/performance/)
- **Linked challenges:** `pairs_with` `ch_godot_voxel_fast_movement_mesh_destroy_spikes`: Main-thread mesh work also spikes when moving fast.; `pairs_with` `ch_chunk_streaming_hitch_budget`: Main-thread integration budgets.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.62.

### Godot 4 voxel terrain stutters when the player moves fast near many small chunks (`ch_godot_voxel_fast_movement_mesh_destroy_spikes`)
- **Symptom:** Frame time spikes when moving fast near terrain with many chunks.
- **Fix:** Increase mesh block size from the default 16 to 32 to reduce mesh count, limit player speed near voxels, or reduce LOD distance. Expect the built-in mitigation to spread destruction over time without removing the slowdown.
- **Concrete settings & micro-insights:**
  - Performance docs: Godot 4's Vulkan allocator is much slower to destroy mesh buffers than Godot 3 and does so on the main thread; creation is cheap, destruction is expensive.
  - The problem reproduces when many small meshes (16x16 pieces of terrain) are destroyed while thousands already exist.
  - Meshes cannot simply be pooled because new meshes need new buffers; work is deferred to the end of the frame.
  - Workarounds: mesh block size 32 at the expense of edition cost, limit player speed near voxels, reduce LOD distance at the expense of quality.
  - Mesh block size defaults to 16; 32 reduces draw calls but may increase voxel modification time.
- **Trade-off:** Larger mesh blocks cut draw calls and destruction spikes but make each edit remesh more data.
- **Sources:** [1](https://voxel-tools.readthedocs.io/en/latest/performance/)
- **Linked challenges:** `pairs_with` `ch_chunk_streaming_hitch_budget`: Streaming hitches and budgets.; `pairs_with` `ch_godot_voxel_realtime_edit_backlog`: Mesh block size also affects edit cost.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.6.

### Voxel worlds with multipass generators or strength-based edits differ by generation order (`ch_godot_voxel_generator_determinism_multipass`)
- **Symptom:** The same seed yields different border structures, or edits are not exactly reproducible.
- **Fix:** Keep generators deterministic and free of race conditions, and do not expect a generator to be called only once per chunk. For structures overlapping neighbours, decide which voxel types can be overwritten. For very large structures spanning dozens of chunks, generate a deterministic blueprint and rasterize it per column.
- **Concrete settings & micro-insights:**
  - Generators docs: generating the same column again must always give the same result with the same position and seed, but multipass column passes run in parallel and players can cause columns to generate from any direction, so order is unpredictable.
  - Overlapping trees from neighbouring columns can overwrite trunks or leaves; the result might no longer be deterministic unless overwrite rules are chosen.
  - Multipass generators only work with VoxelTerrain and cache partially generated columns beyond view distances, which can exceed visible chunks in memory.
  - The column cache is not saved; saving generated blocks with VoxelStream.save_generator_output mitigates regeneration differences after restart.
  - Changelog 1.7.1 dev: VoxelTool improved determinism of some operations with strength=1, which previously did not always give the exact same result depending on previous values, due to floating point errors and internal voxel quantization (#916).
  - Smooth terrain: with LOD, 16-bit SDF keeps gradients at coarse LODs, while 8-bit gradients get clamped and look blocky.
- **Trade-off:** Strict determinism supports saves and multiplayer but limits cross-column structure rules.
- **Sources:** [1](https://voxel-tools.readthedocs.io/en/latest/generators/) [2](https://voxel-tools.readthedocs.io/en/latest/changelog/) [3](https://voxel-tools.readthedocs.io/en/latest/smooth_terrain/)
- **Linked challenges:** `pairs_with` `ch_infinite_chunk_generation_determinism`: Visit-order independence for chunked worlds.; `pairs_with` `ch_procgen_seed_determinism`: Seed determinism basics.; `pairs_with` `ch_godot_voxel_multiplayer_sync_experimental`: Clients generating blocks locally rely on determinism.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Voxel Tools FastNoise2 noise is slow on non-x86 devices or unavailable in the GDExtension (`ch_godot_voxel_fastnoise2_platform_limits`)
- **Symptom:** Noise generation is slower than expected on mobile ARM devices, or FastNoise2 classes are missing.
- **Fix:** Check the edition and target CPU. Use FastNoise2 in the module edition on x86; on ARM or in the GDExtension, use ZN_FastNoiseLite or measure scalar FastNoise2. Call update_generator after changing FastNoise2 properties, and match encoded node trees to FastNoise2 0.10.0-alpha.
- **Concrete settings & micro-insights:**
  - Getting Voxel Tools: SIMD noise with FastNoise2 0.10 can only benefit from an x86 CPU and falls back to scalar otherwise, which is slower.
  - The GDExtension edition does not include FastNoise2.
  - FastNoise2 class docs: the integration uses FastNoise2 0.10.0-alpha; encoded node trees from the Noise Tool must match that version; the node graph is not editable inside Godot.
  - After changing properties, call update_generator for the internal graph to be rebuilt.
  - Upstream FastNoise2 README lists NEON and WASM SIMD support, so the x86-only limit is specific to the Voxel Tools integration.
- **Trade-off:** FastNoise2 speeds x86 generation but adds platform and edition constraints.
- **Sources:** [1](https://voxel-tools.readthedocs.io/en/latest/getting_the_module/) [2](https://voxel-tools.readthedocs.io/en/latest/api/FastNoise2/) [3](https://raw.githubusercontent.com/Auburn/FastNoise2/master/README.md)
- **Linked challenges:** `pairs_with` `ch_fastnoise2_simd_cross_platform_determinism`: SIMD level also affects exact output.; `pairs_with` `ch_godot_voxel_edition_and_version_choice`: Edition choice decides FastNoise2 availability.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### FastNoise2 terrain differs slightly between machines or CPU SIMD levels (`ch_fastnoise2_simd_cross_platform_determinism`)
- **Symptom:** The same seed gives slightly different heights or biome values on different machines.
- **Fix:** If exact reproducibility matters, enable FASTNOISE2_STRICT_FP and force one SIMD level for all nodes, for example SSE2, accepting lower performance on stronger CPUs. Otherwise tolerate rounding-level differences, and avoid deriving discrete decisions from values extremely close to thresholds.
- **Concrete settings & micro-insights:**
  - FastNoise2 FAQ: different SIMD levels (SSE2, AVX2, AVX512 and others) can produce slightly different floating point results due to instruction ordering and precision, within floating point rounding error.
  - For exact reproducibility: enable the FASTNOISE2_STRICT_FP CMake option, and lock the SIMD level, for example FastNoise::New<FastNoise::Simplex>(FastSIMD::FeatureSet::SSE2).
  - README platform support: Scalar, SSE2, SSE4.1, AVX2, AVX512, NEON and WASM SIMD, selected at runtime through FastSIMD.
  - Compiling notes: MSVC has known SIMD compiler bugs that can cause incorrect noise generation; ClangCL is strongly recommended on Windows.
- **Trade-off:** Locking SIMD and strict FP gives identical results but loses SIMD speedups on newer CPUs.
- **Sources:** [1](https://raw.githubusercontent.com/wiki/Auburn/FastNoise2/FAQ.md) [2](https://raw.githubusercontent.com/Auburn/FastNoise2/master/README.md) [3](https://raw.githubusercontent.com/wiki/Auburn/FastNoise2/Compiling-FastNoise2.md)
- **Linked challenges:** `pairs_with` `ch_procgen_seed_determinism`: Seed determinism across platforms.; `pairs_with` `ch_godot_voxel_fastnoise2_platform_limits`: Voxel Tools integration limits.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.66.

### Noise generation is slow because samples are taken one at a time or node outputs are combined in separate passes (`ch_fastnoise2_batch_generation_and_node_fusion`)
- **Symptom:** Chunk generation is CPU-bound in noise sampling.
- **Fix:** Use GenUniformGrid or, fastest, GenPositionArray with precomputed positions reused across calls. Never call GenSingle in a loop. Build combinations (fractals, blends, domain warp, terrace) as node graphs so intermediate values stay in SIMD registers. For 3D grids, avoid xCount = 1 for slices; use yCount = 1 or zCount = 1.
- **Concrete settings & micro-insights:**
  - FAQ: GenSingle is very slow and should never be used in a loop; GenPositionArray is the fastest option, and pre-generating uniform grid positions once and reusing them helps across many calls.
  - For 3D/4D uniform grids, avoid xCount = 1 for a 2D slice; use yCount = 1 or zCount = 1.
  - README: node graphs keep generation and operations within the SIMD pipeline so intermediate values stay in SIMD registers rather than being written to memory.
  - README benchmark, 3D million points per second on Intel 7820X at 4.9 GHz: FastNoise2 AVX2 Perlin 261.10 versus FastNoise Lite 47.93; Simplex 268.44 versus 36.83; cellular 52.43 versus 12.49.
  - Generation methods are const and thread-safe; do not modify node parameters while another thread generates.
  - Feature Scale is the size of one noise period in world units, the inverse of frequency, and is independent of sampling step size.
- **Trade-off:** Batch generation and fused graphs are fast but require organizing generation per chunk rather than per sample.
- **Sources:** [1](https://raw.githubusercontent.com/wiki/Auburn/FastNoise2/FAQ.md) [2](https://raw.githubusercontent.com/Auburn/FastNoise2/master/README.md)
- **Linked challenges:** `pairs_with` `ch_fastnoise2_simd_cross_platform_determinism`: Performance choices interact with reproducibility.; `pairs_with` `ch_chunk_streaming_hitch_budget`: Chunk generation cost feeds streaming hitches.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.55.

### Generated or edited levels can be completed from the start but trap players who take a different route (`ch_softlock_detection_all_reachable_states`)
- **Symptom:** Some players get permanently stuck even though the level is solvable along the main route.
- **Fix:** Express softlock freedom as AG(EF(goal)): from every reachable state, a goal state is still reachable. Build a state graph over discretized position and velocity, pose and item set, then model-check the property. Inspect counterexample traces to see which action order caused the trap.
- **Concrete settings & micro-insights:**
  - Mawhorter and Smith, FDG 2021: a softlock is a state where the player is stuck without winning or losing; the property P = AG(EF(goal)) says it is possible to reach the goal from every reachable state.
  - Super Metroid abstraction keeps discretized position and velocity, player pose and item set; pose changes the hitbox from 1 x 3 standing to 1 x 2 spin-jumping and 1 x 1 ball.
  - Counterexample: after an edit, the player can get missiles before morph ball, then enter a passageway that needs missiles to enter but morph ball to escape, and becomes stuck.
  - Running times on a laptop with an unoptimized single-threaded Python search: 3645 states, total 6.72 s for the passing example; 4700 states, total 8.67 s for the failing example, averaged over 5 trials.
  - A level can pass verification yet require frame-perfect or glitch moves no human can execute, so the abstraction defines the playable traces.
  - CTL checking is O(|p| * (|S| + |R|)), but states per position can grow exponentially with velocity and item sets.
- **Trade-off:** Full state-space checks catch order-dependent traps but cost more than flood fills and need an accurate movement model.
- **Sources:** [1](https://adamsmith.as/papers/fdg21-softlock.pdf)
- **Linked challenges:** `pairs_with` `ch_procgen_lock_key_solvability`: Key-order fixpoint checks are a lighter progression check.; `pairs_with` `ch_procgen_platformer_route_guarantee`: Every reachable place must still reach the goal.; `pairs_with` `ch_generated_level_bot_persona_validation`: Bot playthroughs complement formal checks.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.86, novelty 0.72.

### Bot playthroughs wrongly reject playable generated levels, or accept levels only one play style can finish (`ch_generated_level_bot_persona_validation`)
- **Symptom:** Validation reports mark good seeds as unplayable, or miss that some players never reach the exit.
- **Fix:** Separate completability from play style. Use an agent whose objective is reaching the exit to test whether a level can be finished, run several personas to measure exploration, collection or combat coverage, give each a time budget, and record timeouts separately from proven failures. Combine bots with deterministic reachability checks.
- **Concrete settings & micro-insights:**
  - Holmgard et al., procedural personas (arXiv 1802.06881): Runner, Monster Killer, Treasure Collector and Completionist personas built on MCTS with evolved selection criteria act as synthetic playtesters.
  - MiniDungeons 2 testbed: the evolved Runner reached the exit in all maps, and the evolved Completionist also completed all maps in all trials.
  - Map 6: Runner and Completionist reached the exit in all playthroughs, while Monster Killer and Treasure Collector never did and consistently reached the 300 second timeout, so a failed persona run does not prove a level unbeatable.
  - Treasure Collector win ratio had a significant negative correlation with shortest path length to the exit, and it handled winding corridors poorly.
  - Evaluation survey (arXiv 2404.18657) defines simulated play by agents as any calculation of features by giving an agent control of a surrogate player avatar, such as jumps used or time to complete.
- **Trade-off:** Goal-directed bots give quick completability signals but say little about fun; multiple personas add coverage but cost more runs and need interpretation.
- **Sources:** [1](https://ar5iv.labs.arxiv.org/html/1802.06881) [2](https://arxiv.org/html/2404.18657)
- **Linked challenges:** `pairs_with` `ch_softlock_detection_all_reachable_states`: Formal checks prove absence of traps that bots may miss.; `pairs_with` `ch_procgen_platformer_route_guarantee`: Player AI checks in platformer generation.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.62.

### Wave 5 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Lighting guidance: exit highlighting, path highlighting for each step of a route, and subtle hinting for optional sides; start near a 3:1 key-fill contrast ratio for readable spaces.
- Art-pass collision: Roblox Default CollisionFidelity can be inaccurate for holes, doorways and cavities; Box wraps a bounding box. Godot -colonly imports a separate simplified collision mesh. Unreal convex hulls cannot have holes, so doorways need several hulls or UCX_ imports.
- Metroidvania: keep two or three areas open past the opening, soften hard gates, add many connections to shorten backtracking, and keep the world spatially coherent.
- GroundsJS reactive cache stores up to 2 * resolution blocks of 12 x 12 samples across an outer window of three field widths; a jump of one fine window width clears history; save contacts in the host for persistent trails.
- GroundsJS replay is documented for the same inputs in the same order on the same 1/60 s ticks; static sites are intended for about 40 x 40 m; the WebGPU node entry is experimental and validated on one GPU.
- Placement: cascade big to medium to small vegetation, filter by slope, spacing, sun, material and exclusion masks, and remove roads and water automatically; density-based placement with dither patterns keeps runtime placement locally stable.
- Godot Voxel Tools GDExtension needs official Godot 4.4.1 or later, has had less testing and excludes FastNoise2; multiplayer is experimental and absent for VoxelLodTerrain.
- FastNoise2 results can differ slightly across SIMD levels; use FASTNOISE2_STRICT_FP and a locked SIMD level for exact cross-machine results; avoid GenSingle in loops.
- Softlock freedom is AG(EF(goal)): the goal must remain reachable from every reachable state. Bot failures caused by timeouts or off-goal personas do not prove a level unbeatable.

### Wave 7 challenge nodes (2)

Merged from the Wave 7 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Signs or boards in the world are unreadable because they face away from the player (`fm_roblox_surfacegui_faces_away_from_players`)
- **Symptom:** A player cannot find a board or sign that exists, or sees blank backs of signs.
- **Failure class:** ui_scaling
- **Root cause:** SurfaceGui content renders on one face, and the part is oriented so that face points away from the spawn or approach direction.
- **Fix:** Orient sign parts so the rendered face points toward the approach, render on both faces, and place key boards in front of spawn facing the player.
- **Self-check (runtime):** From the spawn and each approach path, raycast to every wayfinding sign and check the first hit face is a face that renders its SurfaceGui. Pass when: Every required sign shows its content from the approach direction.
- **Concrete settings & micro-insights:**
  - SurfaceGui content faces the direction of the surface it is on, set by the Face property.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/SurfaceGui.yaml)
- **Linked challenges:** `pairs_with` `ch_level_wayfinding_readability`: Wayfinding cues.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### Players snag on queue barrier edges and can walk out of a line that should be continuous (`fm_queue_lane_gaps_and_snag_corners`)
- **Symptom:** The player keeps bumping into the edges of a zigzag queue, the line has gaps at the turns, and there is no clear entry.
- **Failure class:** physics_collision
- **Root cause:** Queue barriers built as separate segments leave gaps at turns and corner edges that catch the character, and no marked entrance.
- **Fix:** Build the queue as one closed perimeter with a single marked entrance and exit, make turns wide enough for characters, and mark lanes with floor stripes.
- **Self-check (runtime):** Sample the barrier loop for gaps other than the entrance and exit, measure turn widths against character width, and run a bot from entrance to end. Pass when: The loop is closed except at the entrance and exit, turns are wide enough, and the bot stays in the lane.
- **Concrete settings & micro-insights:**
  - Corner snags often come from seams between separate collider segments.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://create.roblox.com/docs/workspace/collisions)
- **Linked challenges:** `pairs_with` `ch_tile_seam_ghost_collision_snag`: Snagging on seams.; `pairs_with` `ch_level_wayfinding_readability`: Clear entry points.
- **Evidence prior:** single practitioner report, validity 0.58, novelty 0.5.

### Wave 8 challenge nodes (2)

Merged from the Wave 8 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Phaser tiles added or changed after setup let the player fall through (`fm_phaser_tiles_placed_later_not_collidable`)
- **Symptom:** Walls that appear later in the level, or tiles that changed, don't stop the player.
- **Failure class:** physics_collision
- **Root cause:** Collision flags live on tile instances or on remembered indexes; setup calls that only mark existing tiles, or index changes that do not refresh flags, leave later tiles with stale collision.
- **Fix:** After placing tiles at runtime, set collision on each new tile with tile.setCollision(true), or use setCollision by index so later tiles of those indexes collide. After randomize, replace, swap or shuffle, set collision again.
- **Signals:** player falls through tiles placed later; tile collision not updated after replace
  - Variant (phaser, Phaser 4 guide): Call tile.setCollision(true) on tiles placed later, or mark collision by index with setCollision/setCollisionBetween; re-apply collision after index-changing calls.
- **Self-check (runtime):** Scan scripts for setCollisionByProperty or setCollisionFromCollisionGroup, and for putTileAt, fill, randomize, replaceByIndex, swapByIndex or shuffle called afterwards. In a test, place or change tiles at runtime, then move the player into each changed tile that should be solid. Pass when: Every runtime-placed or changed tile that should be solid blocks the player.
- **Concrete settings & micro-insights:**
  - Phaser tilemaps guide: setCollision and setCollisionBetween remember their indexes, so a tile placed later with putTileAt or fill collides if its index is one of them.
  - setCollisionByExclusion remembers the indexes that were in the layer when it was called.
  - setCollisionByProperty and setCollisionFromCollisionGroup mark only the tiles in the layer when called; for a tile placed later, call tile.setCollision(true).
  - fill makes its tiles collide if their index was set to collide by setCollision or setCollisionBetween; randomize, weightedRandomize, replaceByIndex, swapByIndex and shuffle change indexes only and leave each tile's collision as it was, so collision should be set after them.
  - putTileAt changes the index of the tile already in the cell, and the tile keeps its properties.
- **Trade-off:** Index-based collision is convenient but makes every tile of that index solid, including decorative copies.
- **Sources:** [1](https://phaser.io/oss/docs/phaser/concepts/tilemaps)
- **Linked challenges:** `same_root_cause` `fm_arcade_physics_pair_never_registered`: Both leave a pair without the collision setup it needs.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.68.

### Generated chunks connect hallways in the middle or facing the wrong way because chunk bounds or connection sockets do not match the templates (`fm_chunk_hallway_connects_at_wrong_socket`)
- **Symptom:** Hallways between generated chunks overlap rooms or connect at the wrong point, so passages do not line up.
- **Failure class:** physics_collision
- **Root cause:** Chunk connectors are placed from declared bounds and sockets. If those do not match the actual geometry, paths are routed to the wrong point.
- **Fix:** Set each chunk's bounds to match its assets exactly, and make sure connection points sit on the chunk edge where the doorway is. Keep hallway templates simple and provide the variants the generator needs, such as shortened corners. Check that door sockets on neighbouring chunks meet.
- **Signals:** overlapping into the chunks; facing the wrong direction
- **Versions:** LevelGenerator issue from 2018.
- **Self-check (runtime):** Generate many seeds and, for each pair of connected chunks, check that hallway openings meet at the shared chunk boundary and that no hallway overlaps a room interior. Pass when: Every connection meets at matching edge sockets and no hallway overlaps room geometry.
- **Concrete settings & micro-insights:**
  - LevelGenerator issue thread (gitmemories mirror): hallways overlapped into chunks, connecting the hallway centre with the chunk door instead of the template edge, with designated edges facing the wrong direction.
  - Maintainer reply: the generator assumed rooms were smaller than they actually were; adjust the Abstract Bounds so the mesh overlaps the assets perfectly.
  - Same thread: hallways are generated on a grid by connecting nodes on the shortest path; extra nodes existed because bounds were too small.
  - Reporter noted the connecting point of the grid was in the middle of the hallway rather than on its edge.
- **Trade-off:** Exact bounds and sockets take setup time per chunk but prevent misaligned connections.
- **Sources:** [1](https://www.gitmemories.com/Moolt/LevelGenerator/issues/4)
- **Linked challenges:** `pairs_with` `ch_procgen_prefab_embedding`: Authored pieces embedded in generated maps.; `pairs_with` `ch_procgen_dungeon_connectivity`: Connectivity checks on generated dungeons.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.72.

### Wave 8 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Phaser setCollisionByProperty and setCollisionFromCollisionGroup mark only tiles present at call time; set collision on tiles placed later.
- Chunk bounds and sockets must match template geometry.

### Wave 9 challenge nodes (2)

Merged from the Wave 9 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Rooms or props placed while the game runs look unlit or wrongly lit in the build, although they looked baked in the editor (`fm_runtime_instantiated_prefab_loses_baked_lighting`)
- **Symptom:** The level I built by hand looks nicely lit, but levels the game builds itself, or rooms spawned from prefabs, look flat, dark or wrong after I export.
- **Failure class:** rendering_animation
- **Root cause:** Baked lighting belongs to the scene that was baked, and build-time stripping keeps only variants that built scenes use, so content placed at runtime has neither its lightmap assignment nor necessarily the shader variants to show it.
- **Fix:** For runtime-placed baked content, reassign lightmap index and scale-offset by script, or load the baked scene additively so Unity loads and remaps its lightmaps. Set Graphics > Shader Stripping > Lightmap Modes to Custom and enable the modes the prefabs use, check build-profile Graphics overrides, and in URP keep Mixed Lighting enabled when Shadowmask or Subtractive is used. Use realtime lights and probes for truly generated layouts.
- **Signals:** lightmaps on my prefab missing in a build; Lightmap Modes; Fog Modes
- **Versions:** Unity 6; Custom was called Manual in Unity 2018.2 and earlier.
  - Variant (unity): Reassign lightmap index and offset by script or load the baked scene additively; set Lightmap Modes (and Fog Modes) to Custom with the needed modes enabled, and check build profile overrides and URP Mixed Lighting.
- **Self-check (build):** Build the player, generate or instantiate the runtime level, and compare lighting of runtime-placed renderers with the same prefabs placed in the editor: check lightmapIndex is not the unassigned value for renderers meant to be baked, and scan logs and captures for missing lightmap or fog appearance. Pass when: Runtime-placed objects that should use baked lighting show it in the build, and runtime-enabled fog appears in the build.
- **Concrete settings & micro-insights:**
  - Unity Support (updated November 2026): the lightmap index and offset of each Mesh Renderer are stored in the scene's lighting data, not in the prefab; when the prefab is instantiated in a different scene it does not bring its lightmap assignment with it.
  - Same article: reassign by script with Renderer.lightmapIndex, Renderer.lightmapScaleOffset and LightmapSettings.lightmaps, or load the baked scene additively; additive loading loads its lightmaps and remaps renderers automatically.
  - Same article: with Lightmap Modes set to Automatic, Unity keeps only the lightmap modes used by scenes included in the build; a prefab instantiated into a scene with no baked lighting, or loaded at runtime, can need variants no scene in the build uses.
  - Same article: build profiles (Unity 6.1 and later) can have their own Graphics settings that replace Project Settings; URP strips mixed lighting variants when Mixed Lighting is disabled in the URP Asset.
  - Same article: Fog Modes works like Lightmap Modes, so fog enabled at runtime through RenderSettings.fog can be missing in the build unless Fog Modes is Custom.
- **Trade-off:** Custom lightmap modes keep more shader variants and increase build size; additive baked scenes limit how freely a level can be rearranged.
- **Sources:** [1](https://support.unity.com/hc/en-us/articles/208400853-Why-are-the-lightmaps-on-my-prefab-missing-in-a-build)
- **Linked challenges:** `same_root_cause` `ch_unity_shader_stripping_substitutes_similar_variant`: Automatic lightmap and fog mode stripping is a specific case of variants removed because built scenes do not use them.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.8.

### Occlusion culling stops working when levels are loaded additively because the scenes were baked separately (`fm_occlusion_data_mismatch_with_additive_scenes`)
- **Symptom:** When the game loads extra pieces of the level on top of the main scene, performance gets worse because hidden rooms are still drawn.
- **Failure class:** performance_memory
- **Root cause:** Occlusion culling uses a single baked visibility dataset, so scenes combined at runtime only cull correctly if they were baked into that same dataset.
- **Fix:** Decide how scenes load at runtime. For Single loading, bake each scene separately. For additive loading, open all scenes of the group together in the editor and bake them together, then load the first scene with Single and the others additively. Runtime-generated layouts cannot rely on editor-baked occlusion data.
- **Signals:** OcclusionCullingData; occlusion culling not working additive
  - Variant (unity): Bake additive scene groups together with all scenes open; bake separately only for scenes loaded with LoadSceneMode.Single.
- **Self-check (runtime):** Load the level as the game does, list loaded scenes and their occlusion culling data references, and check that all additively loaded scenes reference the same asset as the active scene. Pass when: Every additively loaded scene shares the active scene's occlusion data asset, or occlusion culling is not expected for that level.
- **Concrete settings & micro-insights:**
  - Unity manual, multiple scenes for occlusion culling: at runtime Unity loads only one occlusion culling data asset at a time, no matter how many scenes are open.
  - Same page: for additive loading, open the first scene, additively open the others, bake all open scenes together; the data is saved as Assets/[active Scene name]/OcclusionCullingData.asset and referenced by all open scenes.
  - Same page: if Unity finds that the occlusion data of an additively loaded scene is the same as that of the active scene, occlusion culling works as intended; the shared asset is larger on disk but has no additional runtime CPU impact.
- **Trade-off:** Shared occlusion data ties the scenes together, so changing which scenes load together requires rebaking.
- **Sources:** [1](https://docs.unity3d.com/6000.4/Documentation/Manual/occlusion-culling-scene-loading.html)
- **Linked challenges:** `pairs_with` `fm_runtime_instantiated_prefab_loses_baked_lighting`: Baked scene data such as occlusion culling and lightmaps does not automatically carry over when level pieces are combined at runtime.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### Wave 9 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Runtime-instantiated prefabs do not carry baked lightmap assignments, and automatic lightmap mode stripping can remove their variants in builds.

### Wave 10 challenge nodes (2)

Merged from the Wave 10 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A streamed Roblox world lags badly or runs out of memory because one Atomic model holds nearly the whole map (`fm_roblox_atomic_container_model_streams_whole_map`)
- **Symptom:** After I turned on a streaming setting for my maps, the game lags constantly and the connection ping goes through the roof, even on a good computer.
- **Failure class:** performance_memory
- **Root cause:** An atomic streaming group is replicated as one unit, so grouping most of a world into one atomic container makes streaming deliver the whole world at once and removes the memory and bandwidth savings streaming exists for.
- **Fix:** Keep Atomic models small and local. Use Atomic only on models whose parts belong together, such as one building, vehicle or map section, and never on a container that holds most of the world. Put large maps under a non-atomic root and make their sections smaller Atomic children. Decompose container models that group many unrelated props or NPCs into smaller models of physically close parts.
- **Signals:** ModelStreamingMode Atomic; continuous lag; high ping
- **Versions:** Roblox streaming with ModelStreamingMode Atomic, as reported in 2025.
  - Variant (roblox): Split the oversized Atomic model into many smaller Atomic models; a non-atomic root with smaller Atomic children worked well in staff testing.
- **Self-check (static):** In a place with Workspace.StreamingEnabled on, list every Model whose ModelStreamingMode is Atomic and count its BasePart descendants and the spatial extent of those parts; compare each count with the total BasePart count in Workspace. Pass when: No Atomic model holds a large share of the world's parts or spans most of the map; large maps use a non-atomic root with smaller Atomic children.
- **Concrete settings & micro-insights:**
  - Roblox DevForum bug report (2025): setting race maps to Atomic caused continuous lag and very high ping on all maps, even on a high-end PC, while non-atomic mode worked.
  - Staff reply in that thread: one Atomic model contained nearly every instance in the world, so the whole world replicated as one unit; many smaller Atomic models, and in staff testing a non-atomic root with smaller Atomic children, greatly improved performance.
  - ModelStreamingMode reference: an Atomic model and all its descendants stream in together when any descendant BasePart is eligible to stream in, and stream out together only when all descendant BaseParts are eligible to stream out.
  - Streaming techniques guide: container models, a single huge model holding many NPCs or props, decrease streaming efficiency and are not optimal for model level of detail; decompose them into smaller models with physically close or logically related parts.
  - Same guide: use Atomic when a script needs all parts of a model, but atomicity only guarantees the initial descendants; instances added later stream normally.
- **Trade-off:** Atomic models let client scripts read all initial descendants without waiting for each one, but the larger the Atomic model, the more streams in as one unit.
- **Sources:** [1](https://create.roblox.com/docs/workspace/streaming/techniques.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/enums/ModelStreamingMode.yaml)
- **Linked challenges:** `same_root_cause` `ch_roblox_streaming_waitforchild`: That node recommends Atomic so descendants arrive together; this node covers the opposite failure when the Atomic model is too large.; `same_root_cause` `fm_roblox_slim_lod_offset_on_large_partial_model`: Both come from models whose spatial extent is too large for streaming and level of detail.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.7.

### Roblox parts appear shifted away from their real position because a large SLIM model is only partly streamed in and shows its level-of-detail stand-in (`fm_roblox_slim_lod_offset_on_large_partial_model`)
- **Symptom:** Some parts of my map look like they are in the wrong place, shifted away from where they really are and from their selection boxes, when streaming is on.
- **Failure class:** rendering_animation
- **Root cause:** A level-of-detail stand-in represents a whole model. When streaming leaves only part of a very large model on the client, the stand-in is drawn for the model as a whole and its parts can appear away from the real positions of the parts that are present.
- **Fix:** Do not put SLIM level of detail on one very large model. Split large models into smaller models whose parts are close together, and enable SLIM on those smaller models; making the large model Atomic is a fallback. Keep each SLIM model's spatial extent small so the whole model tends to stream in together. If a removed part of a nested model leaves a ghost with the same artifact, check whether an outer model has level of detail enabled.
- **Signals:** parts visually offset from their bounding box; LevelOfDetail SLIM
- **Versions:** Roblox StreamingEnabled with SLIM model level of detail, reported 2026.
  - Variant (roblox): Make the large SLIM model Atomic, or preferably split it into smaller spatially localized models with SLIM enabled on them.
- **Self-check (runtime):** In a streaming-enabled client playtest, find models with LevelOfDetail set to SLIM, measure the spatial extent of each, and move the player so that each model is partly inside and partly outside the streamed area; compare rendered part positions with the parts' actual positions or bounding boxes. Pass when: No SLIM model spans a large area, and rendered parts stay aligned with their actual positions while the model is partly streamed in.
- **Concrete settings & micro-insights:**
  - Roblox DevForum bug report (2026): with StreamingEnabled, parts became visually offset from their bounding boxes or actual positions.
  - Staff reply: the suspected cause is a very large model with SLIM enabled; when the whole model is not on the client, the client shows the model's level-of-detail representation, which causes the offset. Suggested fixes: make the model Atomic, or preferably split it into smaller spatially localized models, likely Atomic, with SLIM enabled.
  - Follow-up in the same thread: destroying a Persistent model on the client after PersistentLoaded removed it from Explorer but it stayed visible with the same artifacts; staff asked whether it was nested inside another model with level of detail enabled, because removing part of such an outer model makes the client show the outer model's level of detail.
  - Streaming techniques guide: keep the spatial extent of each model under about 64 cubic studs to increase the likelihood that the entire actual model streams in together; break very large models into smaller modular models.
  - SLIM docs: for nested models, the root SLIM-enabled model groups all descendants together and ignores their LevelOfDetail settings; models modified at runtime are excluded from SLIM.
- **Trade-off:** Smaller SLIM models align better and stream together, but many tiny SLIM models reduce the draw-call savings SLIM provides.
- **Sources:**  [2](https://create.roblox.com/docs/workspace/streaming/techniques.md) [3](https://create.roblox.com/docs/workspace/streaming/slim.md)
- **Linked challenges:** `same_root_cause` `ch_roblox_slim_distant_composites`: Same SLIM stand-in system; that node covers what SLIM supports and excludes, this one covers misalignment when a large SLIM model is partly streamed.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.72.

### Wave 10 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Do not make one Atomic model that holds most of a Roblox map; use a non-atomic root with smaller Atomic children.
- Keep SLIM models spatially small, or split large ones, so a partly streamed model does not show an offset level-of-detail stand-in.

### Wave 11 challenge nodes (1)

Merged from the Wave 11 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Live terrain sculpting either leaves shoreline, foam and scatter out of date or stalls because every brush edit rebuilds derived fields for the whole map (`fm_editable_terrain_derived_fields_rebuilt_globally_or_stale`)
- **Symptom:** When I reshape the island, the shoreline and waves lag behind or the editor freezes for a moment, and plants pop in late.
- **Failure class:** performance_memory
- **Root cause:** Derived world data such as shoreline distance, foam and props depends on the terrain. After an edit it must be recomputed, which is costly for the whole map on every dab, or it stays stale.
- **Fix:** Separate the edited data from the fields derived from it. Keep the heightfield on the CPU as the source of truth, grow one dirty rectangle per edit, and upload only that rectangle to the GPU once per frame. Mark derived fields that depend on the whole map, such as a shoreline distance field built by flood fill and jump flooding, as stale when any height changes, and rebuild them at most once per frame in a prepass rather than after every dab. Let settling simulation finish over several frames within a small time slice, and regrow scatter only on ground that changed from sea to land. Store undo entries as the changed rectangle of each layer, not full snapshots, and cap the history length.
- **Signals:** terrain.edited; stale; dirty; colonise
- **Versions:** Source read December 2026.
  - Variant (webgl2): Upload dirty height rectangles once per frame, rebuild global shoreline fields once per frame when stale, spread stroke settling across frames, and store undo as changed rectangles.
- **Self-check (runtime):** Run an automated sculpt script that raises, lowers and flattens terrain across a shoreline for several seconds, recording frame time and, after each stroke settles, comparing the shoreline field and scatter with a full rebuild from the final heights. Undo and redo every stroke and compare heights with the saved state. Pass when: No frame during sculpting exceeds the frame budget by more than the allowed margin, derived fields match a full rebuild once the stroke settles, and undo followed by redo restores identical heights.
- **Concrete settings & micro-insights:**
  - MIT-licensed browser island editor source (read as raw files): the editable heightfield keeps CPU arrays as the source of truth, and flush mirrors edits to the GPU once per frame using the union of dirty texel rectangles.
  - Same source: heights are rounded to a 1/1024 m grid when a stroke settles, so saved heights are exact.
  - Same source, shoreline field: any terrain change that moved heights, or a tide change, marks the shore field stale; the prepass rebuilds the whole field once, using a flood for water access and jump flooding for distance, then clears the stale flag. Paint-only changes do not rebuild it.
  - Same source, history: finishing a stroke lets the ground come to rest for at most 48 steps, works on the closing stroke for about 3 ms per frame, and stores only the rectangle of each layer that differs from the previous entry; undo history keeps 40 entries.
  - Same source, scatter: after a stroke, plants and shore items colonise only the edited rectangle, only where ground that was not dry before is now above max(1, tide + wet margin), and only if that fresh area is at least 4 square metres; each item carries its own seed so the same terrain and seed regrow the same result.
  - Same source: a push brush is split into steps of at most a fifth of the brush radius so fast drags do not skip ground.
- **Trade-off:** Rebuilding global derived fields once per frame is simple and seam-free but costs a full-map pass while sculpting; dirty-rectangle uploads keep the height data cheap.
- **Sources:** [1](https://github.com/xikhar/shadeland) [2](https://raw.githubusercontent.com/xikhar/shadeland/main/src/world/terrain.js) [3](https://raw.githubusercontent.com/xikhar/shadeland/main/src/world/history.js) [4](https://raw.githubusercontent.com/xikhar/shadeland/main/src/world/scatter.js) [5](https://raw.githubusercontent.com/xikhar/shadeland/main/src/water/shore.js)
- **Linked challenges:** `same_root_cause` `ch_godot_voxel_realtime_edit_backlog`: Both concern terrain edits arriving faster than derived meshes and fields can be rebuilt.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### Wave 11 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Rebuild global derived terrain fields at most once per frame when stale.

### Wave 12 challenge nodes (7)

Merged from the Wave 12 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### One-pixel lines flash between tiles while the camera moves in a Phaser tilemap (`fm_phaser_tile_seams_flash_when_camera_scrolls`)
- **Symptom:** Thin lines flicker between the tiles whenever the camera scrolls.
- **Failure class:** rendering_animation
- **Root cause:** When tiles are drawn at fractional pixel offsets, sampling at tile edges picks up background or neighbouring texels, which shows as thin flashing lines.
- **Fix:** Make the camera scroll in whole pixels. Turn on roundPixels, and if the camera follows a sprite that moves by fractions of a pixel, follow a separate point that is moved in rounded pixels instead of following the sprite directly. If tiles show a sliver of the neighbouring tile in the tileset, also turn off antialiasing.
- **Signals:** roundPixels; antialias; 1 pixel lines
- **Versions:** Phaser 3.5.1 report.
- **Self-check (runtime):** Scroll the camera across the tilemap at several speeds and capture frames. Pass when: No lines appear between tiles during camera movement.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 157869 (Phaser 3.5.1, accepted answer): one-pixel lines flashed on the tile map perpendicular to movement while the camera followed the hero.
  - Accepted answer: the camera was not moving in round pixels; following a point moved in round pixels, together with the round pixels game setting, removed the lines, jitter and artifacts for static and dynamic layers.
  - Comment: in a similar case roundPixels was not relevant, and setting antialias to false fixed a 1 px line of the adjacent tile from the tileset.
- **Trade-off:** Rounded camera motion can look slightly steppy at slow speeds.
- **Sources:** [1](https://gamedev.stackexchange.com/q/157869)
- **Linked challenges:** `same_root_cause` `ch_texture_atlas_mip_bleeding`: Both show seams at tile or atlas edges from sampling across boundaries.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Thin cracks appear between terrain or map chunks even near the origin, because the chunk offset is baked into a combined matrix before the vertex offset is added (`fm_chunk_border_gaps_from_combined_view_model_matrix`)
- **Symptom:** I see thin flickering lines between the chunks of my map, even though the map is close to the center of the world.
- **Failure class:** rendering_animation
- **Root cause:** Floating-point addition is not associative. Two ways of computing the same world position, one adding an offset before rotation and one after, round differently, so vertices that should coincide end up slightly apart.
- **Fix:** Apply the chunk offset to the vertex first, then apply the view-projection matrix separately, instead of combining model, view and projection into one matrix on the CPU. When the offset is rotated into the combined matrix first, rounding differs between a vertex at the positive edge of one chunk and the matching vertex at the negative edge of the next, so shared edges no longer meet.
- **Signals:** chunk_offset; projection_view_matrix; precision
- **Versions:** Engine-independent; shown with OpenGL fixed or combined matrices.
- **Self-check (runtime):** Fly the camera over chunk borders at several angles and zoom levels and capture frames. Pass when: No cracks or flickering lines appear along chunk borders.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 90527 (OpenGL, chunked MMO map of 16x16 chunks, accepted answer): glitches appeared between chunks although nothing was far from the origin.
  - Accepted answer: the precision loss comes from rotation inside the combined matrix that merges the model (chunk offset) with view and projection; add the chunk offset to the vertex in the vertex shader before applying the projection-view matrix.
  - Accepted answer: separating the operations makes a vertex at +0.5 and a vertex at -0.5 plus a chunk offset of 1.0 produce exactly the same value, which is then rotated with the same rounding.
- **Trade-off:** Sending offsets separately costs one extra uniform and a small addition per vertex.
- **Sources:** [1](https://gamedev.stackexchange.com/q/90527)
- **Linked challenges:** `same_root_cause` `ch_large_world_precision_jitter`: Both are floating-point precision artifacts in world placement; here the cause is matrix combination order rather than distance from the origin.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Procedural noise terrain has sudden breaks near zero because the integer lattice cell is found by casting to int instead of flooring (`fm_noise_lattice_index_truncated_toward_zero`)
- **Symptom:** My generated terrain has a strange seam or jump along the lines where coordinates cross zero.
- **Failure class:** rendering_animation
- **Root cause:** Truncation toward zero and floor agree for positive numbers but differ for negative numbers. Grid lookups that truncate put negative coordinates in the wrong cell, breaking continuity at zero.
- **Fix:** Find the lattice cell with floor, not with a cast to int. Casting truncates toward zero, so values between -1 and 0 land in cell 0 instead of cell -1, and the noise becomes discontinuous around zero. Use floor for every axis, including negative coordinates.
- **Signals:** (int)x; floor; discontinuities near zero
- **Versions:** Engine-independent.
- **Self-check (static):** Search noise and grid code for integer casts of coordinates, and generate a map that spans negative and positive coordinates. Pass when: Lattice indices use floor, and the generated map has no seam where coordinates cross zero.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 49514 (C++, Perlin noise terrain, accepted answer): unexpected breaks appeared in the generated 3D terrain grid.
  - Accepted answer: converting the coordinate to int truncates toward zero; use floor to avoid discontinuities near zero.
- **Trade-off:** floor is slightly more expensive than a cast, which is negligible next to noise evaluation.
- **Sources:** [1](https://gamedev.stackexchange.com/q/49514)
- **Linked challenges:** `same_root_cause` `fm_negative_world_coords_modulo_or_division_rounds_wrong`: Both break grid indexing on negative coordinates because integer conversion rounds toward zero.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Voxel or chunk lookups return the wrong block on the negative side of the world because remainder and integer division round toward zero (`fm_negative_world_coords_modulo_or_division_rounds_wrong`)
- **Symptom:** My endless world works on one side of the start point, but blocks on the negative side show up in the wrong chunk or crash the lookup.
- **Failure class:** script_errors
- **Root cause:** Integer division and remainder in many languages truncate toward zero, while grid indexing needs results that round toward negative infinity. Negative world coordinates therefore map to the wrong cell.
- **Fix:** Compute chunk and local block coordinates so negative values wrap correctly. In languages whose remainder keeps the sign of the dividend, such as C#, Java and JavaScript, a negative coordinate gives a negative remainder; for chunk sizes that are powers of two, masking with size minus one (for example coordinate & 15 for size 16) wraps correctly for negative values. Otherwise use floor division and a floored modulo, and compute the chunk index with floor division rather than truncation.
- **Signals:** -15 % 16; & 15; negative chunk
- **Versions:** C#, Java, JavaScript and similar languages with truncating remainder.
- **Self-check (runtime):** Query blocks in chunks on both sides of the origin, including the blocks at -1 and at negative multiples of the chunk size, and compare with expected values. Pass when: Block and chunk lookups return the correct cell for negative and positive coordinates.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 194101 (C# voxel game, 16x16x16 chunks, accepted answer): chunks spawned at negative positions and block lookups inside them were wrong.
  - Accepted answer: C# remainder is symmetric, so -15 % 16 is -15; adding the chunk size fixes most negative cases, but -16 % 16 is 0 and needs the result to wrap to the first block.
  - Comments: for power-of-two sizes, bitwise AND with size minus one wraps correctly for negative numbers because of two's complement.
- **Trade-off:** Bit masking is fast but only works for power-of-two chunk sizes.
- **Sources:** [1](https://gamedev.stackexchange.com/q/194101)
- **Linked challenges:** `same_root_cause` `ch_infinite_chunk_generation_determinism`: Both concern consistent addressing of chunked worlds.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A mesh built from code renders completely black with any lit shader because it has no normals (`fm_procedural_mesh_black_missing_normals`)
- **Symptom:** The terrain or shape my script generates shows up solid black, whatever material I put on it.
- **Failure class:** rendering_animation
- **Root cause:** Lit shading depends on surface normals. A mesh created in code starts with zero-length normals unless they are computed, and zero normals produce zero lighting.
- **Fix:** Give generated meshes normals. In Unity, call RecalculateNormals on the mesh after setting vertices and triangles, or compute normals yourself. Recalculated normals smooth across shared vertices and leave hard edges where vertices are split, such as UV seams, so supply custom normals when that matters.
- **Signals:** RecalculateNormals; (0, 0, 0); black
- **Versions:** Unity Mesh API.
- **Self-check (runtime):** Generate each procedural mesh, check that its normals array is non-empty and non-zero, and capture it under a directional light. Pass when: Generated meshes are lit and shaded, not black.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 182811 (Unity, procedural mesh, accepted answer): the generated mesh came out black with any shader.
  - Accepted answer: without explicit normals they stay at the default (0, 0, 0), and the lighting dot product with a zero normal is always zero, so there is no lighting.
  - Accepted answer: RecalculateNormals computes normals from triangle data, with smooth shading across shared vertices and hard creases at vertex splits.
- **Trade-off:** Recalculated normals are easy but may not match the intended hard or smooth edges.
- **Sources:** [1](https://gamedev.stackexchange.com/q/182811)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Diamond-square terrain patches stitched into an infinite world show seams because their shared borders were generated independently (`fm_diamond_square_patches_do_not_share_edges`)
- **Symptom:** When I join generated terrain tiles together, the edges don't line up and I see seams.
- **Failure class:** rendering_animation
- **Root cause:** Diamond-square displaces points using random offsets that depend on the patch. Unless the shared edge values are fixed identically for both neighbours, each patch generates a different border.
- **Fix:** Make neighbouring diamond-square patches share identical border values before generation: set the outermost boundary values, and the midpoints generated on them, equal on both sides of each shared edge. Better, sample a continuous noise function such as Perlin noise by world coordinate, which gives matching borders automatically.
- **Signals:** diamond-square; midpoint displacement; seamless
- **Versions:** Engine-independent.
- **Self-check (runtime):** Generate neighbouring patches with the same seed scheme and compare heights along shared edges. Pass when: Heights along every shared edge match exactly between neighbouring patches.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 109984 (Java, midpoint displacement, accepted answer): two generated maps patched together did not look seamless.
  - Accepted answer: before diamond-square begins, the outer borders of neighbouring maps, including the midpoints generated along them, must be given the same values on both sides, in both x and y.
  - Comment: sampling a noise function such as Perlin noise by position avoids the stitching problem.
- **Trade-off:** Shared borders constrain each patch; coordinate-based noise is simpler to tile but has a different look.
- **Sources:** [1](https://gamedev.stackexchange.com/q/109984)
- **Linked challenges:** `same_root_cause` `ch_infinite_chunk_generation_determinism`: Both require chunk borders to be generated from shared, order-independent inputs.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Scaled tilemaps show seams along tile edges when linear filtering blends each tile with its neighbours in the tileset (`fm_tile_linear_filter_bleeds_diagonal_seams`)
- **Symptom:** When I scale my tile map up, thin lines appear along the edges of tiles, especially on diagonal edges.
- **Failure class:** rendering_animation
- **Root cause:** Linear filtering averages texels around the sample point. At a tile edge, those texels can come from a different tile in the tileset, so the edge picks up foreign colors.
- **Fix:** Render the tiles to an offscreen buffer at 1:1 with nearest filtering, then draw that buffer to the screen at the target scale with linear filtering. Filtering the composed image blends neighbouring pixels of the drawn map rather than neighbouring tiles in the tileset. Extruding tile borders can also help, but blended edges may leave blobs.
- **Signals:** GL_NEAREST; GL_LINEAR; framebuffer
- **Versions:** Engine-independent.
- **Self-check (runtime):** Scale the tilemap up and down and capture frames, including diagonal tile edges. Pass when: No seams or foreign-colored lines appear along tile edges at any scale.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 68053 (libGDX, OpenGL, accepted answer): diagonal lines showed filtering problems on adjacent tiles.
  - Accepted answer: draw the tiles into an offscreen framebuffer at native size with nearest filtering, then draw that texture to the screen at the wanted scale with linear filtering.
  - Comment: adding a 1 pixel border around tiles produced blobs, thought to come from blended or aliased parts.
  - Game Dev Stack Exchange question 152383 (JavaScript canvas, accepted answer): seams between adjacent sprites are an anti-aliasing artifact, and browsers differ in how well they handle disabled anti-aliasing.
- **Trade-off:** An offscreen buffer costs memory and a second draw, and linear upscaling softens pixel art.
- **Sources:** [1](https://gamedev.stackexchange.com/q/68053) [2](https://gamedev.stackexchange.com/q/152383)
- **Linked challenges:** `same_root_cause` `ch_texture_atlas_mip_bleeding`: Both bleed neighbouring texels across tile or atlas boundaries.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.62.

### Wave 12 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Use floor, not int casts, for noise lattice cells, and handle negative chunk coordinates with floored division or power-of-two masks.

### Wave 13 challenge nodes (6)

Merged from the Wave 13 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Procedurally generated terrain tiles show lighting seams at their edges because edge normals are computed without the neighbouring tile's data (`fm_procedural_tile_normals_missing_neighbour_border`)
- **Symptom:** My generated terrain shows visible lines or lighting changes along the borders between tiles.
- **Failure class:** rendering_animation
- **Root cause:** A normal is a neighbourhood calculation. At a tile boundary the neighbourhood crosses into the next tile, so computing it from one tile alone gives a different normal on each side.
- **Fix:** Normals at a tile edge depend on heights just outside the tile. Generate a one-sample border around each tile, or read neighbour heights, before computing normals so edge normals use the real neighbouring heights.
- **Signals:** seams between procedurally-generated
- **Versions:** Unity procedural planet generation.
- **Self-check (runtime):** Generate adjacent terrain tiles and compare normals of shared edge vertices from both tiles. Pass when: Shared edge vertices have matching normals and no lighting seam is visible.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 112206 (Unity procedural planet tiles, accepted answer): the seams came from normals on tile edges, which cannot be calculated without the next tile.
  - Accepted answer: generate a border row around the tile, or voxel chunk, so mesh building can determine the real normals.
- **Trade-off:** A border adds a ring of extra samples per tile.
- **Sources:** [1](https://gamedev.stackexchange.com/q/112206)
- **Linked challenges:** `same_root_cause` `ch_terrain_lod_cracks_seams`: Both produce seams at terrain tile borders from per-tile calculations.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A heightmap terrain built from quads shows the outline of every quad because each quad is split along the same diagonal (`fm_heightmap_quad_diagonal_split_shows_grid`)
- **Symptom:** My generated terrain looks like a grid, with each square of the heightmap visible.
- **Failure class:** rendering_animation
- **Root cause:** Two triangles interpolate a quad differently depending on which diagonal splits it. A consistent diagonal creates a repeating directional pattern.
- **Fix:** A heightmap quad split into two triangles along one diagonal interpolates heights differently from the other diagonal, which shows as a pattern aligned with the grid. Alternate or choose the split diagonal based on the heights, or use a triangulation that follows the terrain, and check lighting on the mesh.
- **Signals:** lighting artifact on my dynamic terrain mesh
- **Versions:** Unity dynamic terrain mesh.
- **Self-check (runtime):** Render the generated terrain under angled light and look for a repeating grid pattern. Pass when: No regular quad outlines are visible on the terrain.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 90177 (Unity dynamic terrain mesh, accepted answer): the visible quads were not caused by UVs or normals but by triangle interpolation, a common problem for quad-based heightmaps.
  - Accepted answer: each heightmap quad was split into triangles by a diagonal connecting the same pair of corners, so the interpolation pattern repeated across the grid.
- **Trade-off:** Choosing diagonals per quad adds a small build step.
- **Sources:** [1](https://gamedev.stackexchange.com/q/90177)
- **Linked challenges:** `pairs_with` `fm_procedural_tile_normals_missing_neighbour_border`: Other generated-terrain lighting artifacts.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Perlin noise shows lines along the lattice because the distance vector to the opposite lattice corner is computed as 1 minus the fraction instead of the fraction minus 1 (`fm_perlin_opposite_corner_offset_uses_one_minus_x`)
- **Symptom:** My Perlin noise has obvious lines between the lattice points.
- **Failure class:** rendering_animation
- **Root cause:** Gradient noise dots each corner gradient with the vector from that corner to the sample. A sign error on the far corners makes the contribution discontinuous across cell borders.
- **Fix:** The distance vector from the far lattice corner must point from that corner toward the sample, so its component is the fractional position minus 1, which is negative. Using 1 minus the fraction gives the opposite sign and breaks continuity at cell borders, which shows up as lines on the lattice. Compute each corner distance as sample position minus that corner position.
- **Signals:** lines being drawn between the points of the lattice
- **Versions:** Classic 2D gradient noise implementations.
- **Self-check (runtime):** Render the noise and inspect cell borders, and compare values just on either side of each lattice line. Pass when: Noise is continuous across lattice lines, with no visible grid.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 139542 (accepted answer by the asker): lattice lines disappeared after changing the opposite-corner distance from 1 minus the normalized fraction to the fraction minus 1.
  - The question code built the far-corner distance as 1 minus the fractional coordinate before the dot product with that corner gradient.
- **Trade-off:** None; the corrected sign is the standard formulation.
- **Sources:** [1](https://gamedev.stackexchange.com/q/139542)
- **Linked challenges:** `pairs_with` `fm_noise_lattice_index_truncated_toward_zero`: Other lattice-noise discontinuities.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Generated noise has sharp edges because one interpolation blends the wrong pair of lattice corners (`fm_noise_bilinear_blend_uses_wrong_corner`)
- **Symptom:** My noise image has sharp edges instead of smooth changes.
- **Failure class:** rendering_animation
- **Root cause:** Smooth noise depends on each cell edge being interpolated from the same two corner values on both sides of the edge. Mixing corners breaks that shared edge.
- **Fix:** Bilinear interpolation blends the two corners along one edge, then the two corners along the opposite edge, then blends those two results. If one of those blends uses a corner from the other edge, the cell no longer matches its neighbours and sharp edges appear. Check that each horizontal blend uses the two corners of the same row.
- **Signals:** sharp edges
- **Versions:** Value or gradient noise with bilinear interpolation.
- **Self-check (runtime):** Sample noise along lines that cross cell borders and plot the values. Pass when: Values change smoothly across cell borders, with no jumps.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 52846 (accepted answer): sharp edges came from a typo in the interpolation, where one blend used the diagonally opposite corner instead of the corner on the same row.
- **Trade-off:** None.
- **Sources:** [1](https://gamedev.stackexchange.com/q/52846)
- **Linked challenges:** `pairs_with` `fm_perlin_opposite_corner_offset_uses_one_minus_x`: Other noise interpolation mistakes that create lattice artifacts.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Terrain thresholds placed near the middle of Perlin noise reveal straight grid-aligned bands (`fm_perlin_threshold_near_midpoint_shows_grid`)
- **Symptom:** My terrain noise looks stretched and lined up with a grid, especially the sand band.
- **Failure class:** rendering_animation
- **Root cause:** Lattice gradient noise is constrained at grid corners. A contour taken near the value it is forced to at those corners follows the grid.
- **Fix:** Perlin noise crosses zero at every corner of its square lattice, so slicing it near zero shows grid-aligned shapes. When the noise is remapped to 0..1, that zero becomes 0.5. Move terrain thresholds away from 0.5, add more octaves, or rotate or warp the sample coordinates so the lattice alignment is less visible.
- **Signals:** elongated and straight
- **Versions:** Unity Mathf.PerlinNoise remaps to 0..1.
- **Self-check (runtime):** Generate terrain with the planned thresholds and look for straight, grid-aligned bands. Pass when: Terrain bands do not follow the noise lattice.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 187581 (accepted answer): a single octave of Perlin noise crosses zero at every lattice corner, and a sand cutoff near the remapped midpoint of 0.5 highlights that anisotropy.
  - Accepted answer: moving the threshold away from that midpoint reduces the artifact.
- **Trade-off:** Moving thresholds changes the amount of each terrain type, so retune the bands afterwards.
- **Sources:** [1](https://gamedev.stackexchange.com/q/187581)
- **Linked challenges:** `pairs_with` `fm_perlin_opposite_corner_offset_uses_one_minus_x`: Other Perlin artifacts tied to the lattice.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### The same procedural seed produces different worlds in two languages because each language uses its own random generator (`fm_cross_platform_noise_differs_by_random_generator`)
- **Symptom:** The same seed makes a different map in the browser build than in the desktop build.
- **Failure class:** rendering_animation
- **Root cause:** Procedural output is determined by the random sequence. Different generators, or an unseeded generator, produce different sequences from the same seed.
- **Fix:** Built-in random generators differ between languages, and JavaScript has no standard way to seed Math.random. Use the same explicitly seeded generator in both languages, such as a small 32-bit generator implemented identically, and test that a fixed seed produces the same sequence on each platform.
- **Signals:** Same noise generator
- **Versions:** Cross-language procedural generation.
- **Self-check (runtime):** Generate content from the same set of seeds in each language or platform and compare hashes of the output. Pass when: The same seed produces identical output on every platform.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 178399 (accepted answer): JavaScript cannot be seeded in a standard portable way, so the answer implements the same small seeded generator in JavaScript and C#.
- **Trade-off:** A shared generator must be kept identical, including integer overflow behavior.
- **Sources:** [1](https://gamedev.stackexchange.com/q/178399)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Wave 14 challenge nodes (6)

Merged from the Wave 14 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A Phaser tilemap loaded from Tiled appears shifted even though its position is correct, because the map tile size differs from the tileset image tile size (`fm_phaser_tilemap_offset_when_tileset_tile_size_differs`)
- **Symptom:** My tilemap looks shifted or drawn wrong, but the debug output says its position is right.
- **Failure class:** rendering_animation
- **Root cause:** A tilemap cuts its tileset image into tiles using the map's tile size; if the image was drawn with a different tile size, every tile is cut from the wrong place.
- **Fix:** Make the tile size set in the Tiled map match the tile size of every tileset image it uses. In the report the map tile size was 10 px while the added tilesets used 20x20 or 50x50 px tiles, which caused the visual offset and rendering problems.
- **Signals:** tile size mismatch; tilemap shifted; addTilesetImage
- **Versions:** Reported on Phaser 3.
- **Self-check (static):** Compare the tilewidth and tileheight in the Tiled map with the tile size of each tileset image. Pass when: Every tileset image uses the map's tile size, and the map renders without offsets.
- **Concrete settings & micro-insights:**
  - Phaser forum thread (Phaser 3, Tiled map): the rendered map appeared shifted down by about 80 px while debug information showed the correct position.
  - Replies suggested checking the origin marker and the camera scroll.
  - Solution found by the reporter: the map tile size was 10 px, but the tilesets used tile sizes such as 20x20 or 50x50 px.
- **Trade-off:** Re-exporting the map or tileset at one tile size takes art work but avoids scaling hacks.
- **Sources:** [1](https://phaser.discourse.group/t/tilemap-appears-visually-shifted-down-by-80px-but-debugging-shows-correct-position/15245)
- **Linked challenges:** `pairs_with` `fm_phaser_tall_tiles_align_top_instead_of_bottom`: Both are Phaser tileset alignment problems.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Taller tiles in a Phaser isometric tilemap align to the top of the cell and sink below the terrain (`fm_phaser_tall_tiles_align_top_instead_of_bottom`)
- **Symptom:** My buildings are taller than the ground tiles and appear sunk into the map.
- **Failure class:** rendering_animation
- **Root cause:** Tiles of different heights share one anchor point at the top of the cell, so taller tiles extend downward unless an offset moves them.
- **Fix:** Tiles are aligned to the top of their cell by default. Shift taller tiles down with the tileset's tileOffset so their bottoms line up with the terrain tiles; in the report, setting tileset.tileOffset.y to a positive value (229) after creating the tileset worked when the offset passed at creation was not applied.
- **Signals:** tileOffset; isometric; sink underneath
- **Versions:** Reported on Phaser 3.
- **Self-check (runtime):** Render the isometric map and compare the bottom edges of tall tiles with the terrain tiles. Pass when: Tall tiles line up with the bottom of the terrain tiles.
- **Concrete settings & micro-insights:**
  - Phaser forum thread: an isometric map used terrain tiles and building tiles of double height; buildings aligned to the top and sank underneath the map.
  - Solution found by the reporter: the tileOffset values were not being set, and setting tileset.tileOffset.y after creating the tileset worked.
  - Same post: a positive offset was needed.
- **Trade-off:** A per-tileset offset is simple but must be recalculated if tile art sizes change.
- **Sources:** [1](https://phaser.discourse.group/t/tilemap-with-varying-height-tiles-aligned-to-bottom/15196)
- **Linked challenges:** `pairs_with` `fm_phaser_tilemap_offset_when_tileset_tile_size_differs`: Both are Phaser tileset alignment problems.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Levels contain gaps, passages or ledges that the character cannot navigate because sizes were never tested against the controls (`ch_level_design_metrics_gym_for_navigable_sizes`)
- **Symptom:** Players get stuck on gaps or ledges that looked fine in the editor.
- **Failure class:** physics_collision
- **Root cause:** Whether a layout is navigable depends on the character's movement abilities, so sizes chosen by eye can exceed what the controls can do.
- **Fix:** Build a test level, often called a gym, with passages of different widths, corners of different sharpness and gaps of different lengths, and try each with the current character, controls and camera. From the results, write down metrics: sizes of passages, features and spacings that are navigable and comfortable. Record jump trajectories to see how much room and timing a jump allows. Designers then build levels from these metrics. For harder games, metrics can be tightened toward what is just possible.
- **Signals:** level design metrics; gym level; navigable
- **Versions:** General practice.
- **Self-check (runtime):** Compare every gap, passage and ledge in each level with the recorded metrics, and run a traversal test. Pass when: Every required route is within the navigable metrics and can be completed.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange accepted answer: build a gym level with passages of varying widths, corners of varying sharpness and pits of varying lengths, tested alone or in combination.
  - Same answer: derive metrics, specified sizes and spacings, so level designers know layouts are navigable.
  - Same answer: for most games the focus is comfort, enough space for player, camera and AI, and clearly telling a reachable ledge from a wall.
  - Same answer: recording a jump trajectory shows room for obstacles and timing windows for moving hazards; a script can try input combinations to cover possible trajectories.
- **Trade-off:** Metrics constrain level variety, but they prevent unplayable layouts.
- **Sources:** [1](https://gamedev.stackexchange.com/q/153657)
- **Linked challenges:** `pairs_with` `ch_procgen_dungeon_connectivity`: Both concern whether levels can be traversed.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A saved tilemap or chunk loads rotated or scrambled because the load index uses a different row and column order than the save (`fm_saved_tilemap_loads_transposed_from_index_order`)
- **Symptom:** My saved map loads, but the tiles are rotated or rearranged.
- **Failure class:** persistence_data_loss
- **Root cause:** A flat list has no row and column structure, so swapping the index formula swaps rows and columns when reading.
- **Fix:** Use the same index formula when saving and loading a 2D grid stored as a flat list. For row-major order, index = row * width + column. In the report, loading used i + j * size instead of i * size + j, which transposed the data. Saving values separated by spaces and reading them in the same nested loop order avoids mismatched parsing.
- **Signals:** loaded rotated; index; chunk
- **Versions:** General practice.
- **Self-check (runtime):** Save a map with an asymmetric pattern, load it, and compare every tile with the saved map. Pass when: The loaded map matches the saved map exactly.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question: tilemap data saved from a 2D array loaded rotated.
  - Accepted answer: the rotation came from the index calculation in loading, which should be i * size + j.
  - Same answer: saving with spaces instead of commas lets the file be read back in the same loop order.
- **Trade-off:** A fixed format is simple but must include width and height if map sizes can change.
- **Sources:** [1](https://gamedev.stackexchange.com/q/183767)
- **Linked challenges:** `pairs_with` `fm_texture_pixel_index_swaps_row_and_column`: Both swap rows and columns through an index formula.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A marching cubes terrain generated from a displaced plane has holes because the displacement pushes the surface outside the sampled volume (`fm_marching_cubes_holes_when_displaced_surface_leaves_sampled_volume`)
- **Symptom:** My generated terrain mesh has empty patches where the surface should be.
- **Failure class:** rendering_animation
- **Root cause:** An isosurface algorithm only finds surfaces inside its sample grid, so displaced surfaces that leave the grid are not generated.
- **Fix:** Marching cubes only creates triangles where the surface crosses the sampled cells. If noise displaces a plane so that parts of it move outside the sampled range, those cells find no crossing and leave holes. Move the base plane inside the sampled volume, or enlarge the sampled volume so it contains the whole displaced surface.
- **Signals:** marching cubes; empty spots; holes
- **Versions:** General technique.
- **Self-check (runtime):** Generate terrain with the largest expected displacement and check the mesh for holes. Pass when: The generated terrain has no unintended holes.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question: marching cubes terrain based on a displaced plane had empty spots.
  - Accepted answer: the empty spots result from the plane being distorted away; the density moved plane points up or down, roughly half below and half above.
  - Same answer: put the plane higher as a test, and if that works, make the marching cubes area larger so it contains the entire distorted plane.
- **Trade-off:** A larger sampled volume costs more memory and generation time.
- **Sources:** [1](https://gamedev.stackexchange.com/q/69106)
- **Linked challenges:** `pairs_with` `fm_heightmap_quad_diagonal_split_shows_grid`: Both are terrain mesh generation artifacts.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A heightmap brush leaves a jagged rim around raised hills because its effect stops abruptly at the brush radius (`fm_terrain_brush_hard_radius_cutoff_makes_jagged_rim`)
- **Symptom:** Hills I paint on the terrain have rough, stepped edges.
- **Failure class:** rendering_animation
- **Root cause:** Repeated additions with a hard edge accumulate a step at the boundary, which shows as a jagged rim on a grid.
- **Fix:** A brush that applies its full effect inside a radius and nothing outside creates a sharp discontinuity at the edge, which becomes more visible as elevation accumulates. Use a falloff that fades smoothly toward zero at and beyond the radius, or adjust the radius so boundary grid cells are not skipped.
- **Signals:** jagged; brush; radius cutoff
- **Versions:** General technique.
- **Self-check (runtime):** Raise terrain with the brush several times and inspect the hill edges. Pass when: Brush edges are smooth without jagged rims.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question: raising terrain with a brush produced jagged edges around the hill.
  - Accepted answer: the likely cause is the harsh cutoff at the radius, which makes the boundary very discontinuous as elevation accumulates.
  - Same answer: use a slightly wider filter that tends toward zero outside the radius, or shrink the filter to avoid missing boundary grid cells.
- **Trade-off:** A smooth falloff spreads the brush slightly beyond the nominal radius.
- **Sources:** [1](https://gamedev.stackexchange.com/q/113775)
- **Linked challenges:** `pairs_with` `fm_marching_cubes_holes_when_displaced_surface_leaves_sampled_volume`: Both are terrain generation artifacts.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

## Subdomain Synopses & Meta-Thoughts

Category-level synthesis written by the subdomain leads and domain stewards over the Wave 3 worker findings. Each synopsis explains the recurring mechanism behind a group of challenges; each meta-thought records the design principle or process lesson that follows. Hypotheses are labelled and remain untested until a playtest or field report confirms them.

### Level readability, wayfinding and greybox metrics

**Nodes:** `ch_level_wayfinding_readability`, `ch_level_metrics_greybox_scale`

Readability failures are usually cue-strength and consistency failures, not missing content. Players read some cues far more reliably than others (subtle cues such as NPC movement or ambient sound are noticed by a small share; breadcrumbs, barriers and lighting/contrast are read by most), so the design principle is to start subtle and escalate only where playtests show confusion, while keeping one consistent visual language. Lighting is the cheapest strong cue: light the critical path and primary exits before mood, and treat a dark far wall as a back door. Scale is the other half of readability: fix player metrics (size, eye height, step, jump) before building metrics, keep halls at least twice player width, and preview jump arcs at edit time. Metrics are starting points for greybox, not proof of fun.

**Meta-thought (steward synthesis at merge):** Judge readability by what playtesters actually notice, not by what the designer sees: escalate cue strength only where confusion appears, and settle player scale before building scale. Greybox metrics are hypotheses about feel, so confirm them in play rather than treating them as proof.

### Procgen connectivity and solvability

**Nodes:** `ch_procgen_dungeon_connectivity`, `ch_procgen_lock_key_solvability`, `ch_procgen_platformer_route_guarantee`

Most 'unreachable' bugs come from guaranteeing connectivity on the wrong representation. A room graph joined by nearest neighbour can strand whole islands (449 of 500 seeds in one measured test), while a chain or spanning tree cannot lose a room; and a correct room graph can still be blocked by a prop in a doorway, a locked door or a one-way drop on the finished tiles. The recurring principle is: construct with a rule that cannot strand, then verify the finished map with the same movement rules the player has (locks as walls, drop direction, diagonal neighbours), and repair or reject within a bounded retry count. Solvability is stricter than connectivity: it is a search over (place, keys held), so key order, hidden required keys and fungible keys need their own fixpoint check. Platformers add physics: a path must be traversable under the player's movement states, and every reachable place must still be able to reach the goal.

**Meta-thought (steward synthesis at merge):** Guarantee properties by construction, then verify them on the representation the player actually traverses. Connectivity, solvability and traversability are three different checks on three different graphs (rooms, key state, movement states), and a generator that passes one can still fail the next.

### Generated-level readability, landmarks, dead ends and prefab embedding

**Nodes:** `ch_procgen_landmark_dead_end_readability`, `ch_procgen_prefab_embedding`

A connected generated level can still feel like a maze. The pattern across Cogmind, Spelunky-style templates and dungeon write-ups is to decide structure before detail: place entrance and exit far apart first, connect with a tree, add a small share of loops, and either prune dead ends or reward them. Recognizable landmark rooms and simple layouts do the wayfinding work that hand-made levels do with lighting. Hybrid levels fail at the seams between authored and generated content: prefabs overwrite corridors, face the wrong way, repeat, or mutate every copy because a shared resource was flipped in place. Principles: seed structure-defining prefabs early, embed later ones by door constraints, record occupied areas, duplicate shared resources before transforming, keep one base grid measure, and re-run connectivity after embedding. Validate early, before content is placed, so rejected layouts cost little.

**Meta-thought (steward synthesis at merge):** Structure first, detail second, and validate before content is placed so rejected layouts are cheap. Hybrid authored/generated levels fail at their seams, so treat prefab embedding as a contract (doors, occupied cells, resource copies) and re-run connectivity afterwards.

### Wave Function Collapse contradictions and global structure

**Nodes:** `ch_wfc_contradictions_restarts`, `ch_wfc_global_structure_connectivity`

Contradictions are a property of the tileset and the constraints, not bad luck. Local arc consistency is sound but incomplete, so a solver without backtracking can fail even when a solution exists; loose tilesets rarely contradict, while tiles that force long features to continue, overlapping models with large patterns, and added global constraints contradict more. Practitioner threads and write-ups converge on: diagnose the tileset, choose the next cell beside decided area (lowest entropy or scan, never random), pick recovery by output size (restart small, backtrack with global constraints, modify in blocks when large), derive each retry seed from the world seed plus attempt number because reusing the seed repeats the contradiction, and bound retries with a fallback. Separately, WFC only matches small neighbourhoods, so connected rooms, rivers and biomes need global path constraints, pre-placed fixed tiles, biome tile disabling, or a coarse layout from another generator, followed by a connectivity check.

**Meta-thought (steward synthesis at merge):** When a solver fails, debug the tileset and constraint design before blaming randomness. Local consistency cannot enforce global structure, so layer a coarse global layout or explicit global constraints on top, and make retries reproducible by deriving each retry seed from the world seed and attempt number.

### Infinite and chunked generation determinism

**Nodes:** `ch_infinite_chunk_generation_determinism`

Constraint propagation reaches arbitrarily far, so generating chunks lazily in the order the player visits them makes the world depend on travel direction; Marian42's chunked city generator is the cited example of same-seed, order-dependent output. The design principle is a fixed, finite dependency pattern: layered overlapping blocks where each block depends only on a bounded set of earlier blocks (a layer-4 block needs 12 earlier blocks, about 4x the work of a simple approach), with earlier-layer tiles as a fallback when a block fails. Contextual operations such as blurring or paths need strict separation of layer input and output so they can read across borders. The cost is that features larger than a block cannot be expressed, and integer coordinate range bounds the 'infinite' world.

**Meta-thought (steward synthesis at merge):** Determinism in infinite worlds depends on a fixed dependency order, not on the seed alone. Bound what each chunk may depend on, accept the cost of that bound, and document which large-scale features the bound makes impossible.

### Chunk streaming and seamless worlds

**Nodes:** `ch_chunk_streaming_hitch_budget`

Streaming hitches are usually main-thread integration and instantiation, not disk or network alone. Engines expose explicit budgets: Unity caps background integration per frame at 2/4/10/50 ms by priority; Roblox keeps a buffer between StreamingMinRadius (64) and StreamingTargetRadius (1024) and pauses the player outside loaded areas; Unreal World Partition separates loaded from activated cells and can preload a teleport destination or block on slow streaming. The principle is to generate off-thread, cap main-thread work, keep old content visible until replacements arrive, keep a radius buffer, prefetch likely destinations, and design a pause or corridor that covers the case where the player outruns streaming. Stream-out is not destruction: Roblox parents streamed-out instances to nil and can drop local-only property changes, which links to the D13 streaming cleanup nodes rather than duplicating them.

**Meta-thought (steward synthesis at merge):** Treat streaming as a frame budget plus a failure plan: move generation off the main thread, cap integration work, keep a radius buffer, and design what happens when the player outruns loading. Stream-out is a lifecycle event distinct from destruction, so cleanup and client scripts must key off it.

### Large-world precision and floating origin

**Nodes:** `ch_large_world_precision_jitter`

Jitter far from the origin is a precision budget problem that depends on camera distance: Godot's single-precision guidance is roughly 2048-4096 units for first person, 4096-8192 third person, 16384-32768 top-down, with integers exact only to 16,777,216. Root causes split into world-position precision and depth precision (far/near ratios around 1e6 break SSAO/SSR/DOF). Double-precision builds help logic and physics but shaders stay single precision (triplanar, non-local GPU particles), and low-end mobile may prefer origin shifting. Design principle: keep generation in integer or fixed-point world coordinates, subtract the origin, then convert to scene space; center modest open worlds on the origin. One floating-origin blog post was internally inconsistent and was not used as evidence.

**Meta-thought (steward synthesis at merge):** Precision is a budget set by camera distance and by the weakest stage in the pipeline (often single-precision shaders). Keep world logic in integer or fixed-point coordinates and convert to camera-relative space late; discard sources whose own numbers contradict each other.

### Navmesh baking, chunk alignment and agent steering

**Nodes:** `ch_navmesh_bake_parameters`, `ch_navmesh_chunk_maps_corner_cutting`

Navmesh bugs cluster around unit conversions and borders. Recast and engine docs derive voxel size from agent radius (r/2 outdoors, r/3 or smaller indoors), round radius up and climb down to cell multiples, and warn that tiny cells can freeze a bake; runtime rebake cost in Godot is often main-thread geometry parsing rather than the threaded bake. Issue and PR threads show the border problems: agent_radius erosion shrinks tile edges so chunks do not merge, which is why Godot PR #87378 added border_size that trims the baked surface without the radius offset; 'more than 2 edges tried to occupy the same map rasterization space' (issue #108263, Godot 4.5 beta on macOS, worked on 4.4.1) is diagnosed by lowering merge_rasterizer_cell_scale, and if it persists the cause is real overlap, often a TileMap's built-in navmesh left enabled under a baked region. navigation_layers filter queries and do not separate geometry, so different agent sizes need different navigation maps. Steering can still leave the mesh at corners; lowering target_desired_distance helps but around 0.2 agents can stall, so containment is partly game-side.

**Meta-thought (steward synthesis at merge):** Navmesh problems are usually unit, border or overlap problems rather than pathfinding problems. Check cell-size derivation, tile borders and duplicate navigation geometry first, and remember that staying on the mesh is partly the steering and game logic's job.

### Terrain LOD seams and region normals

**Nodes:** `ch_terrain_lod_cracks_seams`

Terrain seams have three distinct causes that need different fixes. Geometric cracks appear where a fine edge bends away from a coarse neighbour's straight edge; skirts hide them without neighbour knowledge and suit LODs that change often, while stitching is cleaner but forces rebuilds when a neighbour changes LOD. Lighting seams come from normals computed per chunk or, in Terrain3D issue #185, from linear texture filtering blending heights across region boundaries, producing an artifact about two vertices wide; the thread's workaround reads heights in the vertex stage near region borders instead of fragment texture(), and a later fix landed in #353, with padding (region size 1022) suggested as an alternative. The third cause is gameplay: collision read from the render mesh changes when LOD changes, so physics should sample the full-detail height function. SebLague landmass issue #20 shows a seam fix that worked at one LOD leaving large height gaps when LOD was lowered.

**Meta-thought (steward synthesis at merge):** Separate the seam by cause before choosing a fix: geometry cracks, normal/lighting seams and LOD-dependent collision each need a different remedy. A fix verified at one LOD can fail at another, so test across LOD transitions.

### Seeds and deterministic generation

**Nodes:** `ch_procgen_seed_determinism`

Seed bugs come from hidden shared state and from using sequence generators where random access is needed. Reseeding an RNG per coordinate gives correlated first values that plot as lines; a coordinate hash (xxHash comparable to MD5 and about 50x faster in Unity's tests) is the right tool, and hashing a coordinate to seed a short local sequence is fine inside one unit. One shared stream makes an earlier change re-roll everything after it, so derive sub-seeds from the world seed plus stable keys and mix them through a good hash. Engine specifics matter: Godot issue #119322 shows RandomNumberGenerator auto-seeding from a microsecond clock, with about two thirds of consecutive constructions sharing a seed in exported 4.6.2 builds, which breaks per-chunk RNG patterns; Unreal's FRandomStream has weak low bits, so use RandRange rather than modulus, and pure Blueprint stream nodes draw again if wired twice. Cross-platform float last bits and generator or noise-library version changes break shared seeds, so decide on integers, version the generator, and keep fixed-seed regression outputs.

**Meta-thought (steward synthesis at merge):** Random access needs hashing, not sequences, and independent subsystems need derived sub-seeds rather than one shared stream. Engine RNG defaults, weak low bits and library versions are part of the determinism contract, so version the generator and keep fixed-seed regression outputs.

### D07.1 Greybox sightlines, landmarks and flow: lighting guidance, leading lines, collision handoff, metroidvania gating

**Nodes:** `ch_level_lighting_path_highlighting_hints`, `ch_level_contrast_ratio_space_readability`, `ch_level_ground_composition_leading_lines`, `ch_roblox_mesh_collision_invisible_wall`, `ch_godot_decorative_mesh_collision_proxy`, `ch_unreal_simple_collision_proxy_openings`, `ch_decorative_collision_proxy_handoff`, `ch_metroidvania_ability_gating_optional_powerups`, `ch_metroidvania_backtracking_connections`, `ch_metroidvania_world_first_layout_discovery`

Guidance without markers is a hierarchy of light and ground cues. Functional lighting splits into exit highlighting (raise the intensity of the exit area), path highlighting (light each step of the route in complex rooms) and hinting (light an optional side slightly, without making it obvious or competing with the main light). A pitch dark level is usually bad unless darkness is the mechanic. The Level Design Book rates lighting and color at about 40% wayfinding certainty and ground composition (planks off a ledge, train tracks, ledge markers) at about 55%, while item breadcrumbs reach about 80%. Contrast decides whether geometry can be read at all: start near a key-fill ratio of about 3:1, since much lower hides 3D contours (except strong-color cartoon styles) and very high contrast breaks the scene apart. Collision regressions in the greybox-to-art handoff come from coarse or art-derived collision on decoration. Roblox Default CollisionFidelity is a voxel-based convex-hull decomposition that may be inaccurate for holes, doorways and cavities; Box wraps a bounding box; a 2022 DevForum tree thread recommends checking for Box, trying PreciseConvexDecomposition or Hull, or disabling mesh collision and adding invisible cylinders. Godot -col builds trimesh collision from the render mesh, -convcol is convex and unsuited to level geometry, and -colonly imports a separate simplified collision mesh. Unreal convex hulls cannot have holes, so doorways need several hulls, imported as UCX_ meshes or built as Blocking Volumes. Metroidvania flow depends on ability gating and connections: keep two or three areas open at a time past the opening, soften hard gates so some power-ups are optional, add as many connections as possible to shorten backtracking, and keep the world spatially coherent (Hollow Knight kept it about 98% pure) so players can map it mentally.

**Meta-thought:** Readability and collision are both handoff problems: the greybox intent is lost when lighting, dressing or collision is added later. A level steward should re-run the traversal and wayfinding playtest after the art and lighting passes, and treat decorative collision as opt-in rather than inherited from the render mesh.

### D07.2 Terrain, sky and atmosphere: GroundsJS deformable procedural grounds

**Nodes:** `ch_groundsjs_reactive_track_cache_retirement`, `ch_groundsjs_deformation_replay_determinism`, `ch_groundsjs_static_site_size_and_local_coords`, `ch_groundsjs_webgpu_node_entry_experimental`, `ch_groundsjs_vs_layered_snow_lab_choice`

GroundsJS (Apache-2.0 code with NOTICE credit, CC BY 4.0 media, Three.js peer >=0.185.1 <0.189) offers 58 procedural surfaces and a reactive field for snow, mud, sand and wet sand. The reactive window is 12 m by default, with 512, 384 or 256 samples per side by quality. Returning over a path restores recent cuts from a fixed cache: the outer window spans three field widths and stores up to 2 * resolution blocks of 12 x 12 samples, reusing the oldest slots when full. An instantaneous move of at least one fine window width on either axis clears all history, so persistent world-wide trails must be saved as contacts by the host. Stamps write straight into the sample grid and are not logged. The docs say that for deterministic replay, inputs must be applied in the same order on the same ticks of the fixed 1/60 s clock; repository tests show equal fixed steps replay bit for bit (120 steps of 1/120 s versus 25 of 1/25 s) and that createDeformation, meant for a game server, agrees with the rendered field through weather and repeated visits. Cross-browser bit identity is not documented, and the multiplayer question from the X reply has no answer in the docs. Static sites are intended for up to about 40 x 40 m per ground, and large worlds should use local coordinates. The WebGPU node entry is experimental: 250 of 250 image comparisons passed on one RTX 3080 Laptop, Chrome 159 and Three r187, and first compilation took about 0.2 to 1.1 s per ground. Compared with the wobble-fx layered snow lab already in the repo, GroundsJS is the simulation and contact-query choice, while wobble-fx is the layered appearance choice.

**Meta-thought:** Deformable ground is a cache plus an event stream. The library keeps a bounded local memory, so persistence and multiplayer agreement are host responsibilities: log ordered contacts with ticks, replay them deterministically, and keep coordinates local. Treat renderer parity claims as limited to the hardware that was tested.

### D07.3 Reasoned set dressing: rule-based prop and foliage placement

**Nodes:** `ch_vegetation_cascade_placement_rules`, `ch_terrain_mask_driven_material_and_scatter`, `ch_density_map_placement_local_stability`, `ch_foliage_density_lod_distance_modulation`, `ch_scatter_modifier_stack_projection_negative_shapes`

Believable placement comes from masks and layered rules, not uniform scatter. Ghost Recon Wildlands used a vegetation cascade: big trees spawn medium trees, which spawn small trees and bushes. Rules start with density, scale, slope and spacing, then add sun direction, species per terrain material, and inclusion or exclusion masks such as flow maps, river beds and cliffs, combined with a delete threshold; roads, railway, water and footpaths are removed automatically. Its terrain materials used slope, height, flow, density, deposition and curvature, and rock scattering reused terrain information such as curvature, slope alignment, cliffs and roads. Horizon Zero Dawn placed all nature procedurally with density-based placement that is data driven, deterministic and locally stable: density maps are discretized with dither patterns sized to footprints, and layers with the same footprint avoid collisions through layered dithering with a two-sided threshold test. It reported 500+ asset types, 100,000+ objects and about 250 microseconds average GPU busy load, with world data about 4 MB per km2. Dense forests modulated LOD distances by density so dense areas switch to imposters sooner. In Godot, ProtonScatter stacks modifiers, projects points onto collider surfaces and marks exclusion shapes negative.

**Meta-thought:** Placement rules are a shared vocabulary with terrain: the same slope, flow and curvature masks should drive materials, rocks and vegetation, otherwise forests and ground disagree. Stability across visits matters as much as looks, which links dressing to chunk determinism.

### D07.5 Procedural terrain, biomes and infinite worlds: Godot Voxel Tools and FastNoise2

**Nodes:** `ch_godot_voxel_edition_and_version_choice`, `ch_godot_voxel_multiplayer_sync_experimental`, `ch_godot_voxel_realtime_edit_backlog`, `ch_godot_voxel_fast_movement_mesh_destroy_spikes`, `ch_godot_voxel_generator_determinism_multipass`, `ch_godot_voxel_fastnoise2_platform_limits`, `ch_fastnoise2_simd_cross_platform_determinism`, `ch_fastnoise2_batch_generation_and_node_fusion`

Godot Voxel Tools (MIT) provides blocky and smooth Transvoxel terrain with LOD, in-game editing, chunk paging and custom generators. It ships as an engine module with custom templates, or as a GDExtension for official Godot 4.4.1 or later that has had less testing and does not include FastNoise2. Multiplayer is experimental and server-authoritative: the 2023 setup uses VoxelTerrainMultiplayerSynchronizer with per-player VoxelViewers, clients get a slightly larger view distance to avoid holes, and VoxelLodTerrain has no multiplayer support. Clients have no block_loaded signal, so poll is_area_editable or is_area_meshed before letting players move. Continuous editing backs up in main-thread mesh and collision work within an 8 ms budget; issue #225 found release_debug builds, disabled collision shapes, edit throttling and waiting for remaining_main_thread_blocks == 0 restored near-realtime edits. Fast movement near many small chunks spikes on Godot 4 Vulkan mesh destruction, mitigated by mesh block size 32. Multipass generators can lose determinism because column order is unpredictable, and 1.7.1 improved determinism of strength=1 edits affected by quantization. Voxel Tools' FastNoise2 0.10 SIMD only benefits x86 and falls back to scalar otherwise. FastNoise2 (MIT) fuses node graphs inside SIMD registers; its FAQ says different SIMD levels can produce slightly different results within rounding error, fixed for exact reproducibility with FASTNOISE2_STRICT_FP and a locked SIMD level. GenSingle is very slow and should never be used in a loop; GenPositionArray with reused positions is fastest. MSVC SIMD compiler bugs can cause incorrect generation, so ClangCL is recommended on Windows.

**Meta-thought:** Voxel and noise libraries expose determinism as a platform property: SIMD level, compiler, edition and generation order can all change results. For shared seeds or client-side generation in multiplayer, pin versions, SIMD level and edition, and test equality across the target devices rather than assuming it.

### D07.6 Generated-level validation: softlock detection and bot playthroughs

**Nodes:** `ch_softlock_detection_all_reachable_states`, `ch_generated_level_bot_persona_validation`

Reachability from the start is not enough: a softlock is a reachable state from which the goal can no longer be reached. Mawhorter and Smith formalize freedom from softlocks as AG(EF(goal)), checked on a Super Metroid abstraction that keeps discretized position and velocity, pose (1 x 3 standing, 1 x 2 spin-jumping, 1 x 1 ball hitboxes) and item set. Their counterexample shows a player getting missiles before morph ball and entering a passage that needs missiles to enter but morph ball to leave. Unoptimized single-threaded Python checks took 6.72 s for 3645 states and 8.67 s for 4700 states. A passing check can still require frame-perfect moves, so the abstraction defines playable traces. Bot playthroughs complement formal checks but depend on the agent's objective: in MiniDungeons 2, evolved Runner and Completionist personas reached the exit in all maps, while on map 6 the Monster Killer and Treasure Collector never did and hit the 300 second timeout. Treat timeouts and off-objective failures as inconclusive, and combine bots with deterministic reachability and softlock checks.

**Meta-thought:** Validation should ask two questions separately: can the level be finished, and can any reachable state still finish it. Bots answer the first cheaply but only for their own objective; state-space checks answer the second but need a faithful movement and item model.

### Wave 10 Physics and collision failures (physics_collision)

**Nodes:** 

Sources on vertical dungeons describe how to build multiple floors, and reachability guides repeat that one-way drops need a directed fill, which existing nodes already record.

**Meta-thought:** Check reachability with a directed search that follows only moves the player can make, in both directions between start and exit.

### Wave 10 Performance and memory failures (performance_memory)

**Nodes:** `fm_roblox_atomic_container_model_streams_whole_map`

Streaming and PSO systems fail when the unit of work is wrong or coverage is incomplete. One Roblox Atomic model that holds nearly the whole map makes streaming replicate the world as one unit, so the fix is structural: smaller Atomic models under a non-atomic root. Unreal PSO captures mostly confirmed existing coverage: precaching still misses post-processing PSOs at camera cuts, widening precaching adds far more permutations than the few that were missed, and bundled caches remain the complement. Offscreen captures can show low Nanite LODs or untextured meshes because there is no readiness callback.

**Meta-thought:** Check model grouping before tuning radii: flag Atomic or SLIM models that contain a large share of the world. For PSO hitches, run a cleared-driver-cache flythrough and list missed PSOs by pass, then decide between bundled coverage and targeted precaching.

### Wave 11 Performance and memory failures (performance_memory)

**Nodes:** `fm_editable_terrain_derived_fields_rebuilt_globally_or_stale`

The editable island editor keeps CPU height arrays as the truth, uploads dirty rectangles once per frame, rebuilds whole-map shoreline fields once per frame when stale, spreads stroke settling over frames within a few milliseconds, and stores undo as changed rectangles. Its context-loss rescue reloads instead of rebuilding, counts crashes, waits out the browser's refusal period and skips the effect that was drawing when the driver died.

**Meta-thought:** Script a sculpt session and compare derived fields with a full rebuild; force context loss with WEBGL_lose_context and check that rescue restores the world without looping.

### Wave 14 Persistence and data loss failures (persistence_data_loss)

**Nodes:** `fm_saved_tilemap_loads_transposed_from_index_order`, `ch_roblox_datastore_scope_partitions_keys_and_defaults_to_global`

Saved grids load transposed when the index order differs, and Roblox DataStore scopes separate the same key.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 14 Physics and collision failures (physics_collision)

**Nodes:** `ch_level_design_metrics_gym_for_navigable_sizes`

Level sizes need metrics tested against the character controls.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 14 Rendering and animation failures (rendering_animation)

**Nodes:** `fm_marching_cubes_holes_when_displaced_surface_leaves_sampled_volume`, `fm_terrain_brush_hard_radius_cutoff_makes_jagged_rim`, `ch_vr_spectator_view_uses_mirror_output_not_frame_streaming`, `fm_pixi_shapes_not_rendered_on_some_android_chrome_vulkan`

Terrain generation leaves holes when a displaced surface leaves the sampled volume, and hard brush cutoffs make jagged rims. VR spectators need an undistorted mirror view.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 46 domain synopsis: D07

D07: World and terrain APIs can throw, ignore mismatched data, omit resources from builds, return size without position, or leave parts on stale collision group names.

**Domain meta-thought (steward-D07):** Validate terrain inputs and build placeholders, separate stored scale from measured size, and update parts after world-rule changes.

### Wave 46: Terrain materials, heightmaps and runtime Terrain resources (syn_D07_2_w46)

*D07.2 Terrain, Sky & Day-Night Atmosphere; synthesized for lead-D07-2 and steward-D07.*

Terrain APIs fail quietly or by throwing when inputs or build contents do not match their rules. Roblox Terrain:GetMaterialColor() throws for Air or Water. Godot HeightMapShape3D.set_map_data() ignores an array whose size is not map_width times map_depth. Unity leaves Terrain engine resources out of a build unless a scene in the build profile contains a Terrain.

**Setup conditions:** godot (4.8 docs), roblox (creator-docs 5ed90bf), unity (6000.7 manual).

**Nodes:** `ch_roblox_terrain_getmaterialcolor_throws_for_air_or_water`, `ch_godot_heightmapshape3d_map_data_size_mismatch_ignored`, `ch_unity_terrain_created_only_at_runtime_missing_from_build`.

**Backlog assignments:** `D07.2-010`.

**Meta-thought:** Validate terrain material arguments, heightmap array sizes, and build-time Terrain placeholders before treating terrain setup as complete.

**Hypotheses:** 

### Wave 46: Model bounds, scale, mesh libraries and instancing flags (syn_D07_3_w46)

*D07.3 Reasoned Set Dressing & Environmental Storytelling; synthesized for lead-D07-3 and steward-D07.*

World dressing APIs return stored values or ignore later setup. Roblox Model:GetExtentsSize() returns size only, not the bounding-box position. Model:GetScale() returns the canonical scale set by ScaleTo(), not a live measurement of descendant sizes. A Godot MeshLibrary uses materials inside meshes and ignores materials set on the node. MultiMesh.use_colors and use_custom_data take effect only while instance_count is 0 or less.

**Setup conditions:** godot (4.8 docs), roblox (creator-docs 5ed90bf).

**Nodes:** `ch_roblox_model_getextentssize_returns_size_without_position`, `ch_roblox_model_getscale_does_not_directly_change_descendant_size`, `ch_godot_gridmap_meshlibrary_ignores_materials_set_on_node`, `ch_godot_multimesh_use_colors_ignored_after_instance_count`.

**Backlog assignments:** `D07.3-009`.

**Meta-thought:** Separate stored scale and size from position, put materials in the mesh resource, and set MultiMesh format flags before the instance count.

**Hypotheses:** 

### Wave 46: Streaming, collision groups, kill planes and room-scale movement (syn_D07_6_w46)

*D07.6 World Streaming, Reconstruction & Generated-Level Validation; synthesized for lead-D07-6 and steward-D07.*

World rules can be read-only at runtime, leave stale names, differ by script context, or track the wrong position. Roblox FallenPartsDestroyHeight and FallHeightEnabled can be read by scripts but set only in Studio. RenameCollisionGroup() does not update BasePart.CollisionGroup on parts. GetPersistentPlayers() returns all players from a Script but only checks LocalPlayer from a LocalScript. A Godot XR origin under CharacterBody3D represents the tracking-space center, so physical walking is not where collisions are checked.

**Setup conditions:** godot (4.8 docs), roblox (creator-docs 5ed90bf).

**Nodes:** `ch_roblox_fallen_parts_destroy_height_cannot_be_set_by_scripts`, `ch_roblox_rename_collision_group_leaves_parts_on_old_name`, `ch_roblox_model_getpersistentplayers_differs_between_script_and_localscript`, `ch_godot_xr_room_scale_characterbody_parent_checks_wrong_location`.

**Backlog assignments:** `D07.6-011`.

**Meta-thought:** Set Studio-only world properties before publishing, update parts after collision-group changes, interpret persistence lists by script context, and base room-scale collision on the tracked head.

**Hypotheses:** 

### Wave 46 cross-domain links

- `ch_roblox_rename_collision_group_leaves_parts_on_old_name` (D07) **pairs_with** `fm_roblox_collision_groups_split_across_scripts_race` (D01): Both concern Roblox collision group registration and assignment.
- `ch_godot_xr_room_scale_characterbody_parent_checks_wrong_location` (D07) **pairs_with** `ch_unity_more_than_one_active_xr_origin` (D01): Both concern how the XR origin relates to the player's tracked position.
- `ch_godot_xr_room_scale_characterbody_parent_checks_wrong_location` (D07) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.

### Wave 50 domain synopsis: D07

D07: Room queries, texture groups, orthographic resize, render targets and VR view spaces can return stale or wrong world content.

**Domain meta-thought (steward-D07):** Compare queried world state with the live scene, and test texture groups, resize and stereo views on each target.

### Wave 50: Scene, room and texture data that export or load the wrong content (syn_D07_6_w50)

*D07.6 World Streaming, Reconstruction & Generated-Level Validation; synthesized for lead-D07-6 and steward-D07.*

World and asset state can be stale, incomplete or read from the wrong place. GameMaker room_get_info with live true returned old instance positions, texturegroup_add missed static sprite handles, and some DDS buffers crashed or showed wrong mips. Armory orthographic cameras kept the old aspect after a resize. GameMaker OpenGL multiple render targets left target 0 unusable. WebGL EXT_conservative_depth does not support depth_unchanged. OpenXR world rendering should use xrLocateViews rather than the VIEW reference space.

**Setup conditions:** armory (armory_legacy de80adb), gamemaker (GameMaker bug tracker and manual 1deab73), vr (OpenXR specification 1.1.67), webgl (Khronos WebGL extensions 2b9666b).

**Nodes:** `ch_gamemaker_room_get_info_live_returns_stale_instance_positions`, `ch_gamemaker_texturegroup_add_misses_static_sprite_handles`, `ch_gamemaker_texturegroup_add_dds_crashes_or_shows_wrong_mips`, `ch_armory_orthographic_camera_aspect_not_updated_on_resize`, `ch_webgl_conservative_depth_rejects_depth_unchanged`, `ch_gamemaker_opengl_mrt_target_zero_surface_unusable`, `ch_openxr_view_space_used_instead_of_locate_views_for_world`.

**Backlog assignments:** `D07.6-012`.

**Meta-thought:** Compare exported or queried world state with the live scene, and test texture groups, resize, MRT and stereo views on each target.

**Hypotheses:** 

### Wave 50 cross-domain links

- `ch_openxr_view_space_used_instead_of_locate_views_for_world` (D07) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.

### Wave 52 domain synopsis: D07

**Empty GDevelop string variables must stay empty (syn_D07_gdevelop_w52):** An empty predeclared string became "0". Update and check comparisons against empty strings.

**Nodes:** `ch_gdevelop52_empty_predeclared_string_variable_becomes_zero`

**Roblox streaming can leave clients with stale or client-only instances (syn_D07_roblox_w52):** Property reads after stream-out can be stale, and client-only clones or destroys desynchronize later streaming. Keep authoritative changes on the server.

**Nodes:** `ch_roblox52_streamed_out_property_reads_are_stale`, `ch_roblox52_client_only_clone_or_destroy_desyncs_streaming`

**Netcode scene and spawn state must match across peers (syn_D07_unity_ngo_w52):** Disabled in-scene objects, hidden objects moved between scenes, and local-space anticipated transforms can spawn or appear incorrectly. Compare server and client state after the change.

**Nodes:** `ch_ngo52_scene_migration_hidden_object_wrong_scene`, `ch_ngo52_disabled_in_scene_object_never_spawns`, `ch_ngo52_anticipated_transform_ignores_local_space`

**OpenXR spaces and environment raycasts can report changed or invalid poses (syn_D07_vr_w52):** A stationary space can change origin, and a raycast pose is not always valid. Check support, generation ids and hit status before using the result.

**Nodes:** `ch_openxr52_stationary_reference_space_origin_changes`, `ch_openxr52_environment_raycast_requires_future_and_hit_status`

### Wave 54 domain synopsis: D07

**Godot 4.8-stable fixes 3D navmesh normals, debug colors, 2D-disabled NavigationMesh, and TileMapLayer signal clarity (syn_D07_godot_world_w54):** NavigationServer3D normal normalization (#119022), live NavigationRegion3D debug colors (#120939), 3D-only NavigationMesh builds (#124266), and TileMapLayer _update_cells docs (#123195) are in 4.8-stable; TileMapView visibility toggle errors (#126375) are fixed on master targeting 4.9.

**Nodes:** `ch_godot54_navserver3d_closest_point_normal_unnormalized`, `ch_godot54_navregion3d_debug_color_stale_until_restart`, `ch_godot54_navmesh_unavailable_when_2d_module_disabled`, `ch_godot54_tilemaplayer_errors_on_tilemapview_visibility_change`, `ch_godot54_tilemaplayer_changed_signal_not_cell_edits`

**Three.js r188 and Phaser v4.3.0 remove major procedural geometry and spatial-index bottlenecks (syn_D07_web_world_w54):** Three.js r188 rewrites MarchingCubes with indexed BufferGeometry (#36082), and Phaser v4.3.0 eliminates per-leaf bbox allocations in RTree queries (#7418).

**Nodes:** `ch_threejs54_marching_cubes_unindexed_geometry_bottleneck`, `ch_phaser54_rtree_leaf_bbox_allocation_per_query`

**Rojo v7.8.1 prevents syncback panics and live-serve crashes during Roblox world editing (syn_D07_roblox_rojo_w54):** AssetContentMap syncback support (#1388) and out-of-order directory deletion handling in ChangeProcessor (#1381) both ship in Rojo v7.8.1.

**Nodes:** `ch_rojo54_syncback_panics_on_assetcontentmap_property`, `ch_rojo54_change_processor_crash_dir_removed_before_children`

### Cross-domain links

Typed edges that connect this domain to other domains after the Wave 3 merge. Hypothesis links are untested.

- `ch_chunk_streaming_hitch_budget` (D07) **pairs_with** `ch_roblox_streaming_waitforchild` (D13): Roblox client scripts must tolerate instances that have not streamed in.
- `ch_chunk_streaming_hitch_budget` (D07) **pairs_with** `ch_roblox_streamout_cleanup_leak` (D13): Hypothesis: streamed-out instances parented to nil can leave client connections alive (D13). (untested)
- `ch_chunk_streaming_hitch_budget` (D07) **pairs_with** `ch_threejs_dispose_gpu_memory` (D05): Unloaded chunks must dispose GPU resources.
- `ch_large_world_precision_jitter` (D07) **pairs_with** `ch_reversed_z_depth_precision` (D08): Distant depth precision is a separate but related large-world artifact.
- `ch_level_metrics_greybox_scale` (D07) **pairs_with** `ch_character_stair_autostep` (D06): Step height metrics must match the character controller's autostep limit.
- `ch_level_metrics_greybox_scale` (D07) **pairs_with** `ch_platformer_forgiveness` (D03): Jump metrics and forgiveness windows decide which gaps are fair.
- `ch_level_wayfinding_readability` (D07) **pairs_with** `fm_lighting_mismatch` (router): Functional lighting for wayfinding depends on one unified lighting mood.
- `ch_local_avoidance_rvo_orca_deadlocks` (D06) **pairs_with** `ch_navmesh_chunk_maps_corner_cutting` (D07): Hypothesis, untested: corner cutting in chunked navmeshes may interact with ORCA corner deadlocks (D07, staged by stream A).
- `ch_navmesh_bake_parameters` (D07) **pairs_with** `ch_character_stair_autostep` (D06): Navmesh climb should match the character's step capability.
- `ch_procgen_platformer_route_guarantee` (D07) **pairs_with** `ch_platformer_forgiveness` (D03): Solvability margins should include coyote time and buffers the player actually has.
- `ch_procgen_seed_determinism` (D07) **pairs_with** `ch_cross_platform_determinism` (D05): Cross-platform determinism rules also apply to generated worlds shared by seed.
- `ch_procgen_seed_determinism` (D07) **pairs_with** `ch_rollback_determinism` (D12): Hypothesis, untested: generation RNG must not share state with rollback simulation RNG (D12). Seeded generation must not consume shared RNG state used by rollback simulation.
- `ch_terrain_lod_cracks_seams` (D07) **pairs_with** `res_godot_terrain3d` (router): Terrain3D region border normal artifact and workaround.
- `ch_foliage_density_lod_distance_modulation` (D07) **pairs_with** `ch_mesh_lod_simplification_seams` (D08): LOD switching artifacts on meshes.
- `ch_godot_navagent_corner_cutting_stuck` (D06) **pairs_with** `ch_navmesh_bake_parameters` (D07): Baked agent_radius sets path clearance.
- `ch_godot_navagent_corner_cutting_stuck` (D06) **pairs_with** `ch_navmesh_chunk_maps_corner_cutting` (D07): Corner cutting across chunked meshes.
- `ch_godot_navagent_desired_distance_overshoot` (D06) **pairs_with** `ch_navmesh_chunk_maps_corner_cutting` (D07): Corner cutting also comes from steering leaving the mesh.
- `ch_godot_navagent_map_change_repath` (D06) **pairs_with** `ch_navmesh_bake_parameters` (D07): Runtime rebake cost and source geometry parsing.
- `fm_godot_collision_shape_indirect_child_ignored` (D06) **pairs_with** `ch_godot_decorative_mesh_collision_proxy` (D07): Collision proxies.
- `fm_queue_lane_gaps_and_snag_corners` (D07) **pairs_with** `ch_tile_seam_ghost_collision_snag` (D14): Snagging on seams.
- `fm_roblox_floor_missing_for_client_or_streamed_out` (D06) **pairs_with** `ch_roblox_mesh_collision_invisible_wall` (D07): Mesh collision fidelity.
- `fm_roblox_viewportframe_blank_outside_playergui` (D11) **pairs_with** `fm_roblox_surfacegui_faces_away_from_players` (D07): SurfaceGui placement and facing.
- `fm_phaser_tiles_placed_later_not_collidable` (D07) **same_root_cause** `fm_arcade_physics_pair_never_registered` (D06): Both leave a pair without the collision setup it needs.
- `fm_scan_mesh_too_dense_open_or_zero_thickness` (D08) **pairs_with** `ch_godot_decorative_mesh_collision_proxy` (D07): Use a simplified collision mesh instead of the scan surface.
- `fm_scan_mesh_too_dense_open_or_zero_thickness` (D08) **pairs_with** `ch_roblox_mesh_collision_invisible_wall` (D07): Roblox mesh collision fidelity decides how scan shapes collide.
- `fm_tree_lod_or_billboard_pop_and_wind_lod_jump` (D08) **pairs_with** `ch_foliage_density_lod_distance_modulation` (D07): Density-based LOD distances for forests.
- `fm_unity_navmesh_agent_setup_prevents_movement` (D06) **same_root_cause** `ch_navmesh_bake_parameters` (D07): Bake radius and step height decide reachable areas.
- `fm_unreal_world_partition_actors_missing_or_clustered` (D13) **pairs_with** `ch_chunk_streaming_hitch_budget` (D07): Streaming hitches and popping.
- `fm_runtime_instantiated_prefab_loses_baked_lighting` (D07) **same_root_cause** `ch_unity_shader_stripping_substitutes_similar_variant` (D13): Automatic lightmap and fog mode stripping is a specific case of variants removed because built scenes do not use them.
- `fm_shared_cached_resource_carries_runtime_edits` (D05) **pairs_with** `ch_procgen_prefab_embedding` (D07): That node notes Godot returns a cached resource when loaded again and advises duplicate() before modifying a placed copy.
- `fm_upgrade_stops_automatic_environment_lighting_bake` (D04) **pairs_with** `fm_runtime_instantiated_prefab_loses_baked_lighting` (D07): Both leave Unity scenes without the baked lighting the creator expected.
- `fm_playthrough_passes_while_progress_stalled` (D14) **same_root_cause** `ch_softlock_detection_all_reachable_states` (D07): Both look for states where the goal can no longer be reached; one checks play traces, the other model-checks the state graph.
- `fm_roblox_atomic_container_model_streams_whole_map` (D07) **same_root_cause** `ch_roblox_streaming_waitforchild` (D13): That node recommends Atomic so descendants arrive together; this node covers the opposite failure when the Atomic model is too large.
- `fm_roblox_slim_lod_offset_on_large_partial_model` (D07) **same_root_cause** `ch_roblox_slim_distant_composites` (D13): Same SLIM stand-in system; that node covers what SLIM supports and excludes, this one covers misalignment when a large SLIM model is partly streamed.
- `fm_phaser_tile_seams_flash_when_camera_scrolls` (D07) **same_root_cause** `ch_texture_atlas_mip_bleeding` (D08): Both show seams at tile or atlas edges from sampling across boundaries.
- `fm_tile_linear_filter_bleeds_diagonal_seams` (D07) **same_root_cause** `ch_texture_atlas_mip_bleeding` (D08): Both bleed neighbouring texels across tile or atlas boundaries.
- `fm_saved_tilemap_loads_transposed_from_index_order` (D07) **pairs_with** `fm_texture_pixel_index_swaps_row_and_column` (D08): Both swap rows and columns through an index formula.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_genre_stack`, `qr_visual_polish` (Triggers A & B).
- **Detailed References:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md) · [ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md)

### Wave 18 challenge nodes (7)

Added by Wave 18 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Unity Netcode logs an error unloading a scene loaded before the server started** (`fm_unity_ngo_unload_scene_loaded_before_server_start_errors`; engine unity_ngo; platforms pc, mobile; code type csharp; game types multiplayer)
  - Symptom: In client-server mode, unloading through the network scene manager a scene that was additively loaded before the session started logs an error about failing to remove scene handles, although the scene is unloaded.
  - Fix: Update to a Netcode for GameObjects version that includes the fix for the server not tracking scene handles for pre-loaded scenes.
  - Root cause: The network scene manager recorded scenes already loaded when the server started in its loaded-scenes table but not in its server-to-client handle table, so unloading passed the first check and failed on the second, and the unloaded scene stayed in the loaded list for the rest of the session.
  - Self-check (log): Additively load a scene before starting the host, then unload it through the network scene manager. Pass when: The scene unloads with no scene handle error.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/4140
- **Armory camera appears at the origin after changing scenes in Blender 4.2** (`fm_armory_camera_spawns_at_origin_after_scene_change_blender_4_2`; engine armory; platforms pc, web; code type haxe; game types any)
  - Symptom: At runtime, after changing to another scene, the camera spawns at the origin instead of its placed position, so the scene content is not shown. It worked in Blender 3.6.
  - Fix: Update to an Armory version that includes the fix for camera spawn position in Blender 4.2. The reported workaround was to click the camera and save the blend file, repeated after each time the file was opened and for every scene.
  - Root cause: Not stated in the source beyond the Blender 4.2 export behavior.
  - Self-check (runtime): Open the blend file fresh, change scenes at runtime. Pass when: The camera appears at its placed position.
  - Sources: https://github.com/armory3d/armory_legacy/issues/3131
- **Roblox players spawn on another team's spawn location** (`fm_roblox_team_spawn_left_neutral_spawns_any_team`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Players of different teams appear at the wrong team's spawn location.
  - Fix: For each team spawn, uncheck the SpawnLocation's Neutral checkbox and set its TeamColor to the TeamColor of the intended team, for example Lapis for a team whose TeamColor is Lapis.
  - Root cause: SpawnLocations are neutral by default, so any player can spawn on them until each one is locked to a team.
  - Self-check (runtime): Join as players on each team and respawn several times. Pass when: Each player spawns only on their own team's spawn locations.
  - Sources: https://create.roblox.com/docs/players/teams
- **Phaser does not turn Tiled object layer shapes into Matter collision bodies** (`fm_phaser_matter_tiled_object_layer_shapes_not_converted`; engine phaser; platforms web, mobile; code type js_ts; game types any)
  - Symptom: A Tiled object layer holds collision shapes, but there is no direct way to use them as Matter physics bodies.
  - Fix: Iterate over the object layer's objects and add a static Matter circle, rectangle or polygon for each, using the shape flags. For polygons, join the vertices into a string and create the body with fromVertices. If a rectangle must be rotated, set its angle in the creation config.
  - Root cause: Tile collision helpers work from tile collision data, not from object layer shapes, so object shapes must be converted one by one.
  - Self-check (runtime): Load the map and show Matter debug shapes. Pass when: Collision bodies match the object layer shapes, including rotated ones.
  - Sources: https://phaser.discourse.group/t/use-object-layers-of-tilemap-for-collision-detection/14007
- **Procedurally generated level is not fully connected** (`ch_procgen_level_connectivity_checked_as_graph`; engine agnostic; platforms unknown; code type none; game types platformer)
  - Symptom: Noise-based terrain generation sometimes creates a level where the character cannot get from one side to the other.
  - Fix: Represent the level as a graph of adjacent building blocks and of connected areas, derive area connectivity from block adjacency, and check that the graph is connected; repair or regenerate levels that are not.
  - Root cause: Connectedness is a property of graphs, and any level can be represented as a graph of what connects to what.
  - Self-check (runtime): Generate many levels and run a connectivity check from the start to the goal. Pass when: Every accepted level is connected.
  - Sources: https://gamedev.stackexchange.com/q/16817
- **Cellular automata caves have passages too narrow for the player** (`ch_procgen_cellular_automata_passages_fit_large_player`; engine agnostic; platforms unknown; code type none; game types roguelike)
  - Symptom: A cave generated by cellular automata has corridors too narrow for a player that occupies 3 by 3 tiles.
  - Fix: Widen the automaton kernel, for example to 5 by 5 so it can detect passages 3 tiles wide with walls on either side, or add more cell values that act like a simplified distance field, marking empty cells adjacent to walls and empty cells touching only empty space, so even a 3 by 3 neighborhood can tell a narrow passage from a wide one.
  - Root cause: A binary cellular automaton cannot see features larger than its neighborhood, so it cannot tell a narrow passage from open space.
  - Self-check (runtime): Generate many caves and test whether the player can move between rooms. Pass when: The player can pass through every passage between connected rooms.
  - Sources: https://gamedev.stackexchange.com/q/171436
- **Procedural cave map has small isolated caves** (`ch_procgen_isolated_cave_regions_removed_by_connected_components`; engine agnostic; platforms unknown; code type none; game types any)
  - Symptom: A generated cave map contains small isolated caves that cannot be reached, where items could spawn.
  - Fix: Find connected regions of open cells with flood fill, treating each region as a node, and fill regions that are too small by cell count or bounds. Dilating and then constricting the open areas by 1 to 2 cells also removes small caves but changes fine detail in larger areas.
  - Root cause: Small unreachable regions are separate connected components, so labeling components lets only the unwanted regions be removed.
  - Self-check (runtime): Generate maps and label connected open regions. Pass when: No small isolated open regions remain, and large areas keep their detail.
  - Sources: https://gamedev.stackexchange.com/q/151339

### Wave 19 challenge nodes (1)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Biome borders on hexagonal terrain look straight and grid-like** (`ch_threejs_noisy_biome_borders_on_dual_mesh_shader`; engine threejs; platforms web, mobile; code type js_ts, glsl_hlsl_wgsl; game types any)
  - Symptom: Generated biomes on a hexagonal terrain have straight borders that show the hex grid.
  - Fix: Draw the dual of the tiles, triangles, instead of the hexagons, pick the biome in the fragment shader with barycentric coordinates, and add noise to those coordinates seeded per hex so borders become irregular and continuous.
  - Root cause: Biome boundaries followed the hexagon edges, so the grid was visible.
  - Self-check (runtime): Render the terrain with biomes. Pass when: Borders are irregular and continuous, without visible hex edges.
  - Sources: https://gamedev.stackexchange.com/q/139326

### Wave 21 challenge nodes (12)

Added by Wave 21 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Armory terrain generator makes only two squares when sectors lack heightmap images** (`fm_armory_terrain_generator_needs_one_named_image_per_sector`; engine armory; platforms pc, web; code type haxe; game types any)
  - Symptom: Generating terrain with the bundled Armory terrain feature gives two squares, one heightmap and one plane, no matter how many sectors are chosen.
  - Fix: Terrain generation needs one properly named image per sector. The reporter had used one image with several sectors. The naming rules are in the Armory terrain wiki page.
  - Root cause: The generator builds each sector from its own heightmap image, so missing images leave sectors empty.
  - Self-check (runtime): Generate terrain with several sectors and one named heightmap image per sector. Pass when: Each sector shows terrain from its own heightmap.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2522
- **Wave Function Collapse chunks change depending on where generation starts** (`ch_wfc_chunks_deterministic_by_hashed_border_corners`; engine core; platforms unknown; code type unknown; game types any)
  - Symptom: A chunk generated by Wave Function Collapse looks different depending on the starting position or the order chunks are generated.
  - Fix: Separate chunks with a one-tile border strip. Generate the grid corners first, at positions (i * (n+1), j * (n+1)) for chunks of n by n tiles, by hashing the corner coordinates together with the world seed and using the bits to pick a tile. Use neighboring corners to fill the border edges, then fill each chunk inside its completed border. A noise function sampled at corners can add large-scale structure such as sea, lowland or mountains.
  - Root cause: If a tile depends on neighbors or generation order, the same place changes when the player approaches from another direction.
  - Self-check (runtime): Generate the same area starting from different positions and compare tiles. Pass when: The same coordinates give the same tiles every time.
  - Sources: https://gamedev.stackexchange.com/q/188719
- **Perlin noise maps repeat because the seed cannot be set directly** (`ch_perlin_noise_seed_by_randomize_or_offset_sampling`; engine core; platforms unknown; code type unknown; game types any)
  - Symptom: Every new game generates the same Perlin noise map, and the noise library has no obvious seed setting.
  - Fix: Use the library's own randomize function for its permutation table when it has one. If the seed cannot be set, shift the sampling coordinates by a random offset. Avoid random scaling, because many noise functions return zero at integer coordinates, so scaled integer samples can land on zeros.
  - Root cause: Without changing the noise inputs or its internal table, the same coordinates always give the same values.
  - Self-check (runtime): Generate maps with several seeds or offsets. Pass when: Different seeds produce different maps, and no map is flat because of zero samples.
  - Sources: https://gamedev.stackexchange.com/q/166148
- **Procedural worlds differ across platforms because of floating-point differences** (`ch_cross_platform_procedural_generation_float_determinism`; engine core; platforms unknown; code type unknown; game types any)
  - Symptom: The same seed generates different worlds on different platforms or compilers.
  - Fix: Floating-point math can be deterministic in theory, but in general use it usually is not across platforms. On 32-bit x86, library code can change rounding, precision or denormal settings for the thread. Compilers can evaluate expressions in different orders or reuse cached sub-expressions, which can change float results. Fixed-point math or integer-only generation avoids these differences.
  - Root cause: Float results depend on rounding modes, precision and evaluation order, which vary by platform and compiler.
  - Self-check (runtime): Generate the same seed on each target platform and compare the output. Pass when: All platforms produce identical worlds.
  - Sources: https://gamedev.stackexchange.com/q/202475
- **Updates to procedural generation change worlds in existing saves** (`ch_procgen_updates_break_saved_worlds_store_generator_version`; engine core; platforms unknown; code type unknown; game types any)
  - Symptom: After a game update changes the generator, players' saved worlds no longer match, and built structures end up in the wrong place.
  - Fix: Store the generator version in the save file. Options: keep every old generator version in the game and use the one matching the save, which makes bug fixes harder; warn the player and link to the old version as a separate program, which suits short campaigns; or keep only the last few versions. Using separate generators or reseeding by area, such as spatial hashes, limits how far a change spreads, but can still break content inside one area.
  - Root cause: A changed generator produces different output from the same seed, so saved edits no longer line up.
  - Self-check (runtime): Load saves made with older generator versions after an update. Pass when: Saved worlds and player edits still match.
  - Sources: https://gamedev.stackexchange.com/q/119891
- **Player-built rooms on a tilemap are not detected** (`ch_tilemap_rooms_detected_by_flood_fill`; engine core; platforms unknown; code type unknown; game types simulation)
  - Symptom: A building game on a tilemap cannot tell when walls and doors enclose a new room.
  - Fix: Use a flood fill, such as depth-first search, from a tile: collect every connected tile of the same type, moving up, down, left and right, and keep within map bounds. A filled area that never reaches the map edge is an enclosed room.
  - Root cause: A room is a connected set of floor tiles bounded by walls and doors, which a flood fill finds directly.
  - Self-check (runtime): Build and remove walls and doors, then run room detection. Pass when: Each enclosed area is found as one room, and open areas are not.
  - Sources: https://gamedev.stackexchange.com/q/183309
- **Phaser 3.55 tilemap layer getBounds returns wrong position** (`fm_phaser_355_tilemap_layer_getbounds_wrong`; engine phaser; platforms web, mobile; code type js_ts; game types any)
  - Symptom: A tilemap layer placed at (10, 10) draws in the right place, but getBounds() reports a top-left of (0, 0) instead of (10, 10), so an image aligned to the bounds is misplaced.
  - Fix: Call setOrigin(0, 0) on the tilemap layer to correct the bounds in Phaser 3.55.
  - Root cause: In Phaser 3.55 the tilemap layer bounds calculation used the wrong origin.
  - Self-check (runtime): Create a tilemap layer at a nonzero position and read getBounds(). Pass when: The bounds top-left matches the layer position.
  - Sources: https://phaser.discourse.group/t/tilemap-image-position-not-aligned-with-tilemap-layer/13042
- **GDevelop reading an array variable past its end creates holes and a later copy crashes** (`fm_gdevelop_array_read_past_end_creates_holes_copy_crashes`; engine gdevelop; platforms pc, web, mobile; code type visual_scripting; game types any)
  - Symptom: Reading an array child at an index beyond the array length, such as Foo[2] on a one-item array, creates that child and leaves holes. A later copy of the array, for example Add variable to array or Array tools conditions, crashes on the first hole.
  - Fix: Update GDevelop to a version that includes pull request 9291, which handles array holes when copying or cloning a variable.
  - Root cause: Reading past the end created only the requested index, leaving empty slots that the copy code did not expect.
  - Self-check (runtime): Read an array past its end, then copy the array. Pass when: The copy completes without a crash.
  - Sources: https://github.com/4ian/GDevelop/issues/9289, https://github.com/4ian/GDevelop/pull/9291
- **PixiJS WebGL multisampled render target with a depth-stencil texture is incomplete** (`fm_pixijs_msaa_render_target_with_depth_stencil_texture_incomplete`; engine pixijs; platforms web, mobile; code type js_ts; game types any)
  - Symptom: On the WebGL renderer in PixiJS 8.22.0, a multisampled render target that uses a depth-stencil texture fails with FRAMEBUFFER_INCOMPLETE_MULTISAMPLE.
  - Fix: Update PixiJS to a version that includes pull request 12276.
  - Root cause: The multisample counts of the color and depth-stencil attachments did not match, which WebGL rejects.
  - Self-check (runtime): Render to a multisampled render target with a depth-stencil texture on WebGL and check for GL errors. Pass when: No FRAMEBUFFER_INCOMPLETE_MULTISAMPLE error is reported.
  - Sources: https://github.com/pixijs/pixijs/issues/12274, https://github.com/pixijs/pixijs/pull/12276
- **PixiJS nested filters crash after the renderer is resized** (`fm_pixijs_nested_filters_crash_after_renderer_resize`; engine pixijs; platforms web, mobile; code type js_ts; game types any)
  - Symptom: In PixiJS 8.21.0, a filtered object inside another filtered container renders once, but after the renderer is resized, the next render warns that a texture source and sampler were destroyed while still bound, then crashes.
  - Fix: Update PixiJS to a version that includes pull request 12257.
  - Root cause: Resizing destroyed cached filter textures that nested filter passes still referenced.
  - Self-check (runtime): Render nested filters, resize the renderer, and render again. Pass when: The second render succeeds and the content stays visible.
  - Sources: https://github.com/pixijs/pixijs/issues/12251, https://github.com/pixijs/pixijs/pull/12257
- **PixiJS setMask with mask null does not clear the mask** (`fm_pixijs_setmask_null_does_not_clear_mask`; engine pixijs; platforms web, mobile; code type js_ts; game types any)
  - Symptom: In PixiJS 8.23.0, calling setMask({ mask: null }) leaves the existing mask in place, although the documentation says null clears it.
  - Fix: Set container.mask = null to clear a mask, or update PixiJS to a version that includes pull request 12471.
  - Root cause: The setMask option path ignored a null mask instead of removing it.
  - Self-check (runtime): Apply a mask, call setMask({ mask: null }), and render. Pass when: The object is drawn without the mask.
  - Sources: https://github.com/pixijs/pixijs/issues/12468, https://github.com/pixijs/pixijs/pull/12471
- **PixiJS ParticleContainer ignores the alpha of an ancestor render group** (`fm_pixijs_particlecontainer_ignores_ancestor_render_group_alpha`; engine pixijs; platforms web, mobile; code type js_ts; game types any)
  - Symptom: In PixiJS 8.19.0, particles do not fade when an ancestor container with isRenderGroup true fades. With the ancestor render group at alpha 0.5, the particle shader still received alpha 1.0.
  - Fix: Update PixiJS to a version that includes pull request 12132.
  - Root cause: The particle shader was the only one without the world color and alpha uniform, so only the container's own group alpha was applied.
  - Self-check (runtime): Put a ParticleContainer under a render group with alpha 0.5 and compare with a sprite. Pass when: Particles and sprites fade by the same amount.
  - Sources: https://github.com/pixijs/pixijs/issues/12127, https://github.com/pixijs/pixijs/pull/12132

### Wave 23 challenge nodes (12)

Added by Wave 23 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Grass over a whole field costs too much, or swims when the camera moves** (`ch_anime_meadow_sliding_grass_patches_keep_world_positions`; engine web; platforms web, pc; code type js_ts; game types any)
  - Symptom: Covering a large field with grass geometry is expensive, and moving grass with the camera makes tufts appear to slide or swim.
  - Fix: Draw grass from two small instanced patches that slide along with the view. In the vertex shader each tuft is wrapped back into the patch around a middle point ahead of the camera, so a tuft that leaves one side comes back on the other, always at the same spots in the world. The near patch holds 11,000 tufts of 7 blades over a 34 m span drawn from 0 to 19 m; the far patch holds 9,000 tufts of 6 simpler blades over 96 m drawn from 13 to 54 m. The patch middle sits 11 m ahead of the camera.
  - Root cause: Grass only needs detail near the viewer, and wrapping positions modulo the patch size keeps each tuft tied to a fixed world position.
  - Self-check (runtime): Walk and turn the camera across the field and watch tufts near the patch edges. Pass when: Tufts stay fixed in the world and the grass cost stays constant.
  - Sources: https://github.com/andrewtdiz/anime-meadow

- **A code-built landscape is too slow on weaker computers** (`ch_anime_meadow_rich_setting_halves_grass_and_leaves`; engine web; platforms web, pc; code type js_ts; game types any)
  - Symptom: A fully procedural landscape runs well on a strong GPU but is too slow on a slower computer.
  - Fix: Provide one quality switch. In anime-meadow, setting rich to false draws half the grass and leaves, smaller shadows and a coarser picture; the far leaves that remain are drawn bigger (a 1.32 size factor) to keep coverage. The full scene takes about 9 ms a frame at 1920 x 1080 on a Radeon RX 9060 XT.
  - Root cause: Instance counts dominate foliage cost, so halving instances is the cheapest quality step, and enlarging the remaining leaves hides the loss.
  - Self-check (measure): Measure frame time on the target low-end device with the quality switch off. Pass when: Frame time fits the budget and the field still looks covered.
  - Sources: https://github.com/andrewtdiz/anime-meadow

- **Procedurally scattered foliage looks different each time the scene loads** (`ch_procedural_scatter_seeded_generator_for_repeatable_checks`; engine web; platforms web, pc; code type js_ts; game types any)
  - Symptom: Trees and foliage built by scripts change between runs, so a visual check or screenshot comparison cannot tell a real change from random variation.
  - Fix: Drive scattering from a seeded generator so results are the same every run. anime-meadow uses a small seeded generator (seed * 16807 + 11, modulo 2147483647) and notes that the remainder operator on such large numbers is slow when called some hundred thousand times, so it computes the remainder by hand.
  - Root cause: Unseeded randomness makes procedural art non-deterministic, and slow modulo operations add up when scattering hundreds of thousands of items.
  - Self-check (runtime): Load the scene twice with the same seed and compare object transforms. Pass when: Both runs place every item identically.
  - Sources: https://github.com/andrewtdiz/anime-meadow

- **Leaf cards on procedural trees look flat or noisy instead of like painted volumes** (`ch_anime_meadow_leaf_cards_lit_by_crown_mass`; engine web; platforms web, pc; code type glsl_hlsl_wgsl; game types any)
  - Symptom: Tree crowns made of flat leaf cards look flat, or each card is lit on its own so the crown looks noisy.
  - Fix: Build each crown as a heap of rounded masses and cover them with sprays: flat cards that turn to face the view and carry a painted cluster of small leaves. Light each spray by the mass it sits on, not by its own card, so light falls over the crown in soft painted volumes while the outline stays ragged.
  - Root cause: Lighting per card follows the card's own orientation, while lighting by the underlying mass gives the crown one coherent shading.
  - Self-check (runtime): Render a tree under the scene sun and inspect the crown shading. Pass when: The crown shades as soft volumes and keeps a leafy outline.
  - Sources: https://github.com/andrewtdiz/anime-meadow

- **Grass blades or leaf cards right in front of the camera fill the screen** (`ch_anime_meadow_near_camera_blades_sink`; engine web; platforms web, pc; code type glsl_hlsl_wgsl; game types any)
  - Symptom: When the camera passes close to grass or leaves, single blades or cards grow huge and cover the view.
  - Fix: Shrink items that come very close to the camera. anime-meadow scales grass blades by smoothstep(0.35, 1.5, distance to camera) so blades against the lens sink instead of filling the screen, and shrinks leaf sprays with smoothstep(0.55, 1.7, distance - size * 0.3).
  - Root cause: Perspective makes very near geometry cover many pixels, so near items must fade out by size.
  - Self-check (runtime): Move the camera through grass and foliage. Pass when: No blade or card fills the screen.
  - Sources: https://github.com/andrewtdiz/anime-meadow

- **Terrain chunks generated from noise show seams at chunk borders** (`ch_chunk_noise_sampled_in_world_coordinates`; engine core; platforms pc, web, mobile; code type unknown; game types any)
  - Symptom: Chunks of procedurally generated terrain do not line up: the height jumps at the border between neighbouring chunks.
  - Fix: Sample the noise at world coordinates, not chunk-local coordinates, so neighbouring chunks evaluate the same point at their shared edge. A 2D noise has no seam as long as sampling stays away from the noise function's own borders, which are set by floating-point range.
  - Root cause: If each chunk samples noise from its own origin, the shared edge is evaluated at different coordinates in each chunk.
  - Self-check (runtime): Generate two neighbouring chunks and compare heights along the shared edge. Pass when: Heights on the shared edge are identical.
  - Sources: https://gamedev.stackexchange.com/q/104342

- **3D noise with marching cubes leaves floating pieces of terrain** (`ch_voxel_floating_terrain_connectivity_check`; engine core; platforms pc, web, mobile; code type unknown; game types any)
  - Symptom: Terrain generated from 3D Perlin noise and marching cubes contains floating bits of terrain separated from the ground.
  - Fix: To remove floating terrain completely, test connectivity: start from a known connected point such as the bottom of the world and breadth-first traverse connected solid voxels, flagging them as you go; this can be done per chunk. Cheaper partial options: bias solid voxels with a gradient that falls off above ground level, use height-map noise plus a subtractive noise layer for caves and overhangs, or use fewer octaves.
  - Root cause: 3D noise has no notion of ground, so solid regions can form anywhere, including in the air.
  - Self-check (runtime): After generation, run the connectivity pass and count solid voxels not connected to the base. Pass when: No solid voxel is disconnected from the base.
  - Sources: https://gamedev.stackexchange.com/q/33110

- **Terrain types chosen by height meet at hard, rigid lines** (`ch_terrain_type_transitions_gradient_lookup`; engine core; platforms pc, web, mobile; code type unknown; game types any)
  - Symptom: Colors or textures picked by clamping and mixing height-map values meet at hard lines that look unnatural.
  - Fix: Use a gradient lookup that predefines the color at each distance between two terrain colors, for example grass to sand, which gives in-between states and full control over the transition. The gradient can also change with height.
  - Root cause: A hard threshold on height maps a continuous value to a sudden change of terrain type.
  - Self-check (runtime): Render the terrain across a height boundary. Pass when: The boundary blends through in-between colors without a hard line.
  - Sources: https://gamedev.stackexchange.com/q/13819

- **Overlapping regions such as biomes or systems blend abruptly or in the wrong order** (`ch_overlapping_region_blend_by_radial_weights`; engine core; platforms pc, web, mobile; code type unknown; game types any)
  - Symptom: When a player moves between overlapping regions, each with its own look such as a background color, the look jumps or blends wrongly where regions overlap or nest.
  - Fix: Treat it like blending sprites: find all regions overlapping the point, compute each region's color and alpha from a radial gradient, sort by size so smaller regions draw on top of larger ones, start from a fixed base color and alpha-blend in that order. Order-independent blend modes such as multiplication or addition make the sorting unnecessary.
  - Root cause: Without weights and a defined order, overlapping regions compete and the result depends on which one is checked first.
  - Self-check (runtime): Move the camera through overlapping regions and record the blended value. Pass when: The value changes smoothly and nested small regions stay visible.
  - Sources: https://gamedev.stackexchange.com/q/75909

- **Roads or rivers in an infinite world need precomputed start and end points** (`ch_infinite_paths_from_hashed_voronoi_cells`; engine core; platforms pc, web, mobile; code type unknown; game types any)
  - Symptom: Procedural roads or rivers that need a start and end point, or terrain generated in advance, cannot be queried at arbitrary coordinates in an infinite world.
  - Fix: Divide the world into grid cells, hash each cell's address (xgrid, ygrid) into a cell seed, and use it to place Voronoi points. Use the Voronoi edges and nodes as a path network. Generate the Voronoi points of all neighbouring cells too, so paths do not break at cell borders. For smooth curves, use the midpoint of each connection and its direction as tangents for a Bezier interpolation.
  - Root cause: Hashing cell coordinates makes the layout a pure function of position, and neighbour cells are needed because Voronoi edges depend on points across the border.
  - Self-check (runtime): Query paths in cells generated in different orders, including across cell borders. Pass when: Paths are identical regardless of order and continuous across borders.
  - Sources: https://gamedev.stackexchange.com/q/59314

- **External tilemap shows hidden layers in preview** (`fm_gdevelop_external_tilemap_hidden_layers_shown`; engine gdevelop; platforms pc, web, mobile; code type visual_scripting; game types any)
  - Symptom: An external tilemap (TMJ) set to display only visible layers shows all layers in preview, including hidden collision layers, although the editor shows it correctly. It worked in 5.5.242 and broke in 5.5.243.
  - Fix: Update to the release that fixes it (pull request 7919).
  - Root cause: A tilemap change in 5.5.243 stopped respecting hidden layers of external tilemaps at runtime.
  - Self-check (runtime): Preview a scene with an external tilemap that has hidden layers. Pass when: Hidden layers stay hidden in preview.
  - Sources: https://github.com/4ian/GDevelop/issues/7913, https://github.com/4ian/GDevelop/pull/7919

- **Child objects do not load when Stream Scene is enabled** (`fm_armory_stream_scene_skips_child_objects`; engine armory; platforms pc, web; code type haxe; game types any)
  - Symptom: With Stream Scene enabled, objects parented to other objects do not load or render. LOD objects break because LOD meshes are child objects, and cameras parented to players or vehicles do not load.
  - Fix: Update to the version with iron pull request 104, which fixes scene streaming.
  - Root cause: Streamed scenes did not instantiate child objects.
  - Self-check (runtime): Parent a cube to another object, enable Stream Scene and run. Pass when: The child object appears.
  - Sources: https://github.com/armory3d/armory_legacy/issues/1571

### Wave 25 challenge nodes (13)

Added by Wave 25 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **PlayCanvas shows blotchy vertex colors on GLB COLOR_0 stored as packed uint8 RGB** (`fm_playcanvas_glb_color0_uint8_rgb_3byte_stride_blotchy`; engine playcanvas; platforms web; code type js_ts; game types any)
  - Symptom: Some GLB models render with blotchy vertex colors in PlayCanvas while three.js and Babylon.js render them correctly. The files were meshopt-compressed, but meshopt was not the cause.
  - Fix: Update to the PlayCanvas release that includes fix #10140, which copies the color bytes one by one. As a workaround, pad COLOR_0 to a 4-byte stride or export it as RGBA.
  - Root cause: COLOR_0 was stored uncompressed as tightly packed uint8 RGB with 3 bytes per vertex. The glTF spec requires 4-byte alignment, and the validator reported 108 MESH_PRIMITIVE_ACCESSOR_UNALIGNED errors, but WebGL allows a 3-byte stride, so other engines accepted it while PlayCanvas copied 32-bit words.
  - Self-check (runtime): Load the affected GLB in PlayCanvas and compare vertex colors with three.js, and run the Khronos glTF validator. Pass when: Vertex colors match the reference render.
  - Sources: https://github.com/playcanvas/engine/issues/10138

- **Roblox terrain voxel reads and writes need a grid-aligned region** (`fm_roblox_terrain_voxel_region_not_grid_aligned`; engine roblox; platforms roblox; code type luau; game types sandbox)
  - Symptom: Terrain ReadVoxels, WriteVoxels and FillRegion fail or misbehave when the region is not aligned to the voxel grid, the resolution is not 4, or the region is too large.
  - Fix: Align the region with Region3:ExpandToGrid(), pass resolution 4, keep the region at or below 4,194,304 voxels, and make WriteVoxels arrays exactly match the region dimensions in voxels.
  - Root cause: Voxel methods address whole 4x4x4 stud voxels, so region bounds must fall on voxel boundaries and array sizes must match the voxel counts.
  - Self-check (static): Before each voxel call, check that region bounds are multiples of 4, resolution is 4, and the voxel count is at most 4,194,304. Pass when: All voxel calls use aligned regions within the limit.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Terrain.yaml

- **Roblox heightmap import loses detail when stretched over a large region** (`ch_roblox_heightmap_stretched_loses_detail`; engine roblox; platforms roblox; code type none; game types sandbox)
  - Symptom: An imported heightmap is stretched to fill the selection region, so terrain detail is lost when each pixel covers many voxels.
  - Fix: Size the selection so each pixel covers one voxel, which is 4 studs, for the most detail. Studio warns if each pixel has to cover more than two voxels. Heightmaps can be at most 4096x4096 pixels in .jpg or .png.
  - Root cause: The import maps image pixels onto the selected region, so a larger region spreads each pixel over more voxels.
  - Self-check (static): Compare the selection size in studs with the heightmap size in pixels. Pass when: Each pixel covers about one voxel (4 studs), and never more than two voxels.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/parts/terrain.md

- **Client raycast misses distant parts or streaming imposters** (`fm_roblox_client_raycast_misses_unstreamed_or_imposter_geometry`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: With instance streaming enabled, a client raycast may not detect a hit because distant parts have not streamed in. Low-detail imposter terrain and models generated by streaming are purely visual and are not eligible raycast targets.
  - Fix: Do not rely on client raycasts against distant geometry when streaming is enabled; run gameplay raycasts on the server or after the target area is streamed in, and do not expect hits on imposters.
  - Root cause: Streaming removes or replaces distant instances on the client, and the replacement imposters exist only for rendering.
  - Self-check (runtime): On a streaming client, cast rays toward distant targets and compare hits with the server. Pass when: Gameplay raycasts hit the real geometry, not missing parts or imposters.
  - Sources: https://create.roblox.com/docs/workspace/raycasting

- **GDevelop TileMapMask fails when added to the scene before the TileMap** (`fm_gdevelop_tilemap_collision_mask_added_before_tilemap_fails`; engine gdevelop; platforms web, pc, mobile; code type visual_scripting; game types platformer)
  - Symptom: A TileMapMask for a Tiled map shows a red error and no collisions, even though the TileMap object loads the same map.
  - Fix: Add the TileMap instance to the scene before the collision mask instance. If the tileset is in a separate file, include it, because it contains the collision mask for each tile.
  - Root cause: The cache system failed when the collision object instance was added to the scene before the tile map object instance.
  - Self-check (runtime): Load a scene with a TileMapMask and check that collision shapes exist around solid tiles. Pass when: The collision mask loads without errors and blocks the player on solid tiles.
  - Sources: https://github.com/4ian/GDevelop/issues/4900

- **GDevelop deleting the last sprite frame loses the custom collision mask** (`fm_gdevelop_deleting_last_sprite_frame_loses_collision_mask`; engine gdevelop; platforms web, pc, mobile; code type none; game types any)
  - Symptom: Deleting the last frame of a sprite animation leaves the animation empty and loses the custom collision mask, even if 'share same collision mask' is ticked, so collisions stop working.
  - Fix: Add the replacement frame before deleting the old last frame, so the animation never becomes empty. Recreate the custom mask if it was lost.
  - Root cause: Collision masks are unique per image, so deleting all images of a sprite removes the custom mask.
  - Self-check (runtime): After editing sprite frames, check each animation has at least one frame and its custom collision mask is intact. Pass when: No animation is empty and custom collision masks match the intended shapes.
  - Sources: https://github.com/4ian/GDevelop/issues/5541

- **PixiJS cullArea uses global coordinates despite docs saying local** (`fm_pixijs_cullarea_uses_global_coordinates`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: In PixiJS 8.11.0, a cullable child with cullArea new Rectangle(0, 0, 10, 10) placed far out of view, for example at x = 10000, still reports culled false.
  - Fix: Apply the fix from PR #11598 or update to a PixiJS release that includes it. Until then, express cullArea in global coordinates.
  - Root cause: cullArea was compared in global coordinates, although the documentation said it uses the container's local space.
  - Self-check (runtime): Enable culling, set a small cullArea on a child far outside the view, and read child.culled. Pass when: The off-screen child is culled.
  - Sources: https://github.com/pixijs/pixijs/issues/11597

- **WebGL S3TC compressed mipmaps required power-of-two level sizes** (`ch_webgl_s3tc_mipmaps_required_power_of_two_levels`; engine webgl; platforms web; code type glsl_hlsl_wgsl; game types any)
  - Symptom: Mipmapped S3TC (DXT) compressed textures, including Basis Universal textures transcoded to S3TC at runtime, had to be power-of-two sized, because every level beyond width or height 1 or 2 had to be divisible by 4.
  - Fix: In WebGL 2.0 contexts on browsers with the relaxed rule, level 0 must be aligned to the 4x4 block size and other mip levels can be any size, as long as they form the mip pyramid. WebGL 1.0 still does not support mipmapped non-power-of-two textures. Keep compressed mipmapped textures power-of-two when targeting WebGL 1 or older browsers.
  - Root cause: The ANGLE_texture_compression_dxt restriction, lifted into WEBGL_compressed_texture_s3tc, required levels larger than 1 or 2 to be multiples of 4, which forces power-of-two sizes down the chain.
  - Self-check (runtime): Upload a mipmapped S3TC texture with non-power-of-two sizes such as 12x12, 6x6, 3x3, 1x1 in a WebGL 2 context and check completeness and errors. Pass when: The texture is complete and renders without errors on the target browsers, or a power-of-two fallback is used.
  - Sources: https://github.com/KhronosGroup/WebGL/issues/3117

- **PixiJS children attached to a RenderLayer ignore parent filters** (`ch_pixijs_renderlayer_children_skip_parent_filters`; engine pixijs; platforms web; code type js_ts; game types any)
  - Symptom: Filters on a parent container do not affect children that are attached to a RenderLayer.
  - Fix: Apply the filter to each attached child, or attach a filtered wrapper to the layer. Treat this as a known RenderLayer limitation.
  - Root cause: Children attached to a RenderLayer are lifted out of their parent's rendering scope, and filters capture only what is drawn between the parent's push and pop.
  - Self-check (runtime): Attach filtered-parent children to a RenderLayer and compare their appearance with the same children rendered normally. Pass when: The intended filter is visible on layer children.
  - Sources: https://github.com/pixijs/pixijs/issues/11826

- **PlayCanvas draws alpha-tested materials before opaque ones under SORTMODE_MATERIALMESH** (`fm_playcanvas_alpha_tested_drawn_before_opaque`; engine playcanvas; platforms web; code type js_ts; game types any)
  - Symptom: Under SORTMODE_MATERIALMESH, materials with alphaTest or alphaToCoverage are drawn before opaque materials, the opposite of the intended order.
  - Fix: Update to the PlayCanvas release that includes fix #10299.
  - Root cause: MeshInstance#updateKey sets bit 22 (0x400000) for alpha-tested materials so they render after opaque, but SORTMODE_MATERIALMESH sorts the forward key in descending order, so those instances come first.
  - Self-check (runtime): Capture a frame with alpha-tested and opaque meshes under SORTMODE_MATERIALMESH and inspect draw order. Pass when: Opaque meshes draw before alpha-tested meshes.
  - Sources: https://github.com/playcanvas/engine/issues/10289

- **MonoGame Vulkan artifacts when switching PreserveContents render targets** (`fm_monogame_vulkan_preservcontents_artifacts_switching_targets`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: In MonoGame 3.8.5-preview.7 on Vulkan, switching RenderTarget2D targets with PreserveContents produced visual artifacts on Windows. OpenGL and preview.6 were fine.
  - Fix: Update to the hotfix that includes #9484. Creating the target with mipMap true hid the artifacts on Windows NVIDIA, but on Mac mipMap true turned the target magenta, so do not rely on that workaround across platforms.
  - Root cause: Synchronization issues when switching render targets on the Vulkan backend.
  - Self-check (runtime): Switch between PreserveContents render targets each frame on Vulkan and inspect the output on Windows and Mac. Pass when: No artifacts appear on any tested platform.
  - Sources: https://github.com/MonoGame/MonoGame/issues/9425

- **MonoGame DesktopGL Clear clears only the viewport region** (`fm_monogame_desktopgl_clear_only_clears_viewport`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: On DesktopGL, GraphicsDevice.Clear clears only the current Viewport region, while on WindowsDX, WindowsDX12 and DesktopVK it clears the entire backbuffer, so content outside the viewport remains on GL.
  - Fix: Do not depend on Clear affecting only the viewport on any backend. On DesktopGL, clear the whole target explicitly when that is intended, or update to a release that changes GL to match XNA.
  - Root cause: The GL backend applied the viewport to clears, while the other backends clear the entire target; XNA matched the DX behavior.
  - Self-check (runtime): Set a smaller viewport, draw, then call Clear and compare pixels outside the viewport on DesktopGL and a DX backend. Pass when: Clear behaves the same on every backend.
  - Sources: https://github.com/MonoGame/MonoGame/issues/9500

- **WebGL2 feedback-loop check rejects reading one mip level while rendering to another** (`ch_webgl2_feedback_loop_check_blocks_separate_mip_levels`; engine webgl2; platforms web; code type glsl_hlsl_wgsl; game types any)
  - Symptom: Browsers reject a draw that binds the same texture as a shader input and a framebuffer attachment, even when the shader reads one mip level and renders to another, which makes manual mipmap generation difficult.
  - Fix: Limit the sampled range with texture level parameters so validation can prove there is no overlap. Setting TEXTURE_MAX_LEVEL worked where TEXTURE_MAX_LOD did not; TEXTURE_BASE_LEVEL and TEXTURE_MAX_LEVEL bound the accessible levels, and array layers can be limited similarly.
  - Root cause: Browser validation treats any overlap of the same texture as a feedback loop unless texture parameters restrict which levels or layers can be sampled.
  - Self-check (runtime): Render to one mip level while sampling another from the same texture and check for feedback-loop errors. Pass when: The draw succeeds without a feedback-loop error and the target level is written.
  - Sources: https://github.com/KhronosGroup/WebGL/issues/3577

### Wave 27 challenge nodes (6)

Added by Wave 27 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Anchoring a second part splits a welded Roblox assembly** (`fm_roblox_anchoring_second_part_splits_assembly`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A model built from parts welded into one assembly falls apart or behaves as separate bodies after more than one of its parts is anchored.
  - Fix: Anchor only one part of an assembly, normally the root part. If more than one part is anchored, the assembly splits and the WeldConstraint between the anchored groups deactivates, because a weld cannot stay active between two anchored assemblies.
  - Root cause: An assembly is one rigid body only while its joints are active; anchoring two parts of it pins two points, so the engine separates them into two assemblies and turns off the weld between them.
  - Self-check (runtime): In a play test, anchor one part of a welded model, then anchor a second part, and read AssemblyRootPart for each part before and after. Pass when: With one anchored part every welded part reports the same assembly root; the check flags any model where two or more parts are anchored and the weld between them is inactive.
  - Sources: https://create.roblox.com/docs/physics/assemblies

- **Roblox welds do nothing while the parts are stored outside Workspace** (`fm_roblox_welds_inactive_outside_workspace`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Parts welded together in storage such as ServerStorage or ReplicatedStorage do not act as one assembly, and assembly properties read there do not match what happens after the model is placed.
  - Fix: Parent the welded parts into Workspace or a WorldModel before relying on assembly behavior, and compute assembly data only after the model is in one of those containers.
  - Root cause: The joints that combine parts into assemblies are only active in Workspace or a WorldModel, so welds stored elsewhere are non-functional even though the constraint instances exist.
  - Self-check (runtime): For each welded model, check its ancestry before reading assembly properties or moving it as a unit. Pass when: Every model whose assembly properties are read is a descendant of Workspace or a WorldModel.
  - Sources: https://create.roblox.com/docs/physics/assemblies

- **Roblox ProceduralModel regeneration drops joints made with Joint Surfaces** (`fm_roblox_procedural_model_regeneration_drops_surface_joints`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Joints created by dragging parts together with Joint Surfaces enabled disappear when a ProceduralModel regenerates.
  - Fix: Do not rely on dragger-created surface joints inside generated content. Create required joints in the generator's OnGenerate output, and keep OnGenerate from modifying the main DataModel directly.
  - Root cause: Regeneration replaces generated content, and joints added afterwards by draggers are not part of the generator output, so they are not preserved.
  - Self-check (runtime): Regenerate each ProceduralModel and compare joints before and after. Pass when: Every required joint is still present after regeneration.
  - Sources: https://create.roblox.com/docs/parts/procedural-models

- **Deleting a MaterialVariant makes a Roblox terrain slot lose its variant** (`fm_roblox_terrain_slot_loses_deleted_materialvariant`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Terrain in a custom material slot keeps its base material and tint but loses the variant look after that MaterialVariant is deleted, and recreating a variant with the same name does not bring it back.
  - Fix: Call SetMaterialSlot() again after recreating the variant. Also avoid writing the index of a slot that was never set, which throws, and repaint terrain that turns bright purple after ResetMaterialSlot().
  - Root cause: A slot stores a reference to its variant; deleting the variant clears that reference, and a new instance with the same name is a different object.
  - Self-check (runtime): After material edits, check each used terrain slot still resolves to its intended MaterialVariant. Pass when: Every used slot shows its intended variant, and no script writes an unset slot index.
  - Sources: https://create.roblox.com/docs/parts/custom-terrain-materials

- **three.js getViewPosition reconstructs the wrong position with reversed depth on the WebGL backend** (`fm_threejs_get_view_position_wrong_with_webgl_reversed_depth`; engine threejs; platforms web; code type js_ts; game types any)
  - Symptom: With WebGPURenderer forced to WebGL and reversed depth enabled, view-space positions rebuilt from depth are wrong, and temporal antialiasing rejects too much history when zooming out.
  - Fix: Use a three.js version that maps reversed-depth values with the [0, 1] range on the WebGL branch. The WebGL branch mapped depth to [-1, 1], which is wrong for reversed-depth projections.
  - Root cause: Reversed depth changes the clip-space depth range, so reconstruction code that assumes the standard range produces wrong view positions.
  - Self-check (runtime): Reconstruct a known plane's view-space depth with standard and reversed depth and compare. Pass when: The reconstructed position is the same with standard and reversed depth.
  - Sources: https://github.com/mrdoob/three.js/issues/34723

- **MonoGame clears earlier back buffer drawing after switching render targets** (`fm_monogame_setrendertarget_discards_backbuffer`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: Drawing to the back buffer, then to a render target, then back to the back buffer loses the earlier drawing.
  - Fix: Set RenderTargetUsage.PreserveContents in the presentation parameters so the back buffer keeps its contents when render targets change. The default discards contents.
  - Root cause: By default, changing render targets does not preserve what was previously drawn to the back buffer.
  - Self-check (runtime): Draw a marker, switch to a render target and back, and check the marker remains. Pass when: Earlier back buffer drawing remains after returning from a render target.
  - Sources: https://gamedev.stackexchange.com/q/83822, Attribution: Game Development Stack Exchange question 83822 and its answer; licensed CC BY-SA; content paraphrased

### Wave 30 challenge nodes (6)

Added by Wave 30 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **A coarse Roblox terrain voxel-buffer draw adds terrain but cannot carve terrain edited at a finer resolution** (`fm_roblox_terrain_voxel_coarse_draw_cannot_carve_fine_terrain`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A Difference or replace draw at a coarser resolution leaves detailed terrain in place, while adding terrain still works.
  - Fix: Draw at a resolution at least as fine as the terrain being edited when the operation must remove or replace terrain. Resolution must be a power of two and at least 4. Voxel buffers are an early access beta, so avoid designing around exact limits.
  - Root cause: A draw at a coarser resolution than terrain already edited at a finer resolution can add terrain in that area but cannot remove or replace it.
  - Self-check (runtime): Edit terrain at resolution 4, then apply a Difference draw at resolution 8 over the same area and check whether the fine terrain is removed. Pass when: Terrain that must be removed is drawn at a resolution no coarser than the resolution used to create it.
  - Sources: https://create.roblox.com/docs/parts/terrain-voxel-buffers

- **Changing a Roblox terrain material color recolors every area of that material** (`fm_roblox_terrain_material_color_changes_all_terrain`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Recoloring one cliff or one patch of grass changes the color of all terrain that uses the same material.
  - Fix: Create a custom terrain material for the area that needs its own color. A material color applies to all terrain of that material in the place, and it does not change custom terrain materials.
  - Root cause: Terrain material colors are global to the material, not per region.
  - Self-check (runtime): Change a default material color and check other areas of that material, then assign a custom material to one area and recolor it. Pass when: Only the area with the custom material changes color.
  - Sources: https://create.roblox.com/docs/parts/terrain, https://create.roblox.com/docs/parts/voxel-buffer-examples/island-scene

- **Roblox frustum streaming increases streamed instances and does not cull objects hidden behind walls** (`fm_roblox_frustum_streaming_adds_instances_without_occlusion`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: After enabling frustum streaming, client memory rises and distant objects behind walls are still streamed.
  - Fix: Treat frustum streaming as an addition for long-range visibility, not as an optimization. Keep instance and bandwidth budgets in mind, and do not expect it to reduce streaming work or to skip geometry hidden by walls or terrain.
  - Root cause: Frustum streaming adds instances inside the camera-view frustum beyond the normal streaming radius. It does not shrink the primary streaming area, and the frustum does not account for occlusion.
  - Self-check (runtime): Enable frustum streaming, stand where a wall blocks the view of distant objects, and compare streamed instance counts and memory with frustum streaming off. Pass when: Memory and instance counts are acceptable, and the design does not rely on frustum streaming to hide occluded objects.
  - Sources: https://create.roblox.com/docs/workspace/streaming/frustum

- **Adding a new frame to a GDevelop sprite does not update the automatic collision mask** (`fm_gdevelop_new_sprite_frame_collision_mask_not_updated`; engine gdevelop; platforms pc, web, mobile; code type js_ts; game types any)
  - Symptom: After changing animation, a platformer character falls through a platform.
  - Fix: Update to GDevelop 5.2.168 or later, which fixes automatic collision masks for newly added frames. On older versions, recheck the collision mask after adding frames.
  - Root cause: A newly added sprite frame did not adapt its automatic collision mask, so the platformer collision no longer matched.
  - Self-check (runtime): Give a sprite two animations, change animation while jumping, and check whether it lands on the platform. Pass when: The character lands on the platform after the animation change.
  - Sources: https://github.com/4ian/GDevelop/issues/5499

- **GDevelop layers that contain only 2D objects resize themselves when the layer is angled** (`fm_gdevelop_2d_layers_resize_when_angled`; engine gdevelop; platforms pc, web, mobile; code type js_ts; game types any)
  - Symptom: After an update, a top-down game looks broken because some layers rescale when angled, while layers that contain 3D objects stay correct.
  - Fix: Update to the GDevelop version that fixes angled 2D layers. Layers without 3D objects were resizing to fit the screen when angled.
  - Root cause: Angled layers that had no 3D objects were automatically resized to fit the screen.
  - Self-check (runtime): Angle a 2D-only layer and a layer with 3D objects and compare their scale. Pass when: The 2D-only layer keeps its intended scale when angled.
  - Sources: https://github.com/4ian/GDevelop/issues/8109

- **The GDevelop condition that checks whether a platformer object is on a platform stops working in 5.3.200** (`fm_gdevelop_platformer_is_on_platform_condition_broken`; engine gdevelop; platforms pc, web, mobile; code type js_ts; game types any)
  - Symptom: Events that depend on the platformer object being on a platform no longer run, while the same project works in 5.3.199.
  - Fix: Update past GDevelop 5.3.200 to a version that includes the fix from pull request 6538.
  - Root cause: Version 5.3.200 broke the platformer is-on-platform condition.
  - Self-check (runtime): Stand a platformer object on a platform and check the is-on-platform condition. Pass when: The condition is true while the object is on the platform.
  - Sources: https://github.com/4ian/GDevelop/issues/6537

### Wave 32 challenge nodes (9)

Added by Wave 32 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **libGDX fails to load a Tiled map whose tileset is a collection of images** (`fm_libgdx_tiled_image_collection_tile_paths_resolved_from_tmx`; engine libgdx; platforms pc, mobile; code type java_kotlin; game types any)
  - Symptom: Loading a .tmx map that uses a tileset made of a collection of images fails with "Texture cannot be null" and a path that does not exist. The same map loaded in older libGDX versions.
  - Fix: Update to a libGDX version that resolves collection-of-images tile paths relative to the .tsx tileset file. Until then, keep image tilesets in the same folder as the .tmx, or use a single tileset image.
  - Root cause: addStaticTiles resolved the image paths of collection-of-images tiles relative to the .tmx map instead of relative to the .tsx tileset that stores them, a regression introduced around commit 284898b before 1.14.1.
  - Self-check (runtime): Load a map whose external .tsx tileset is a collection of images stored in a different folder from the .tmx. Pass when: Every image tile loads and no texture-cannot-be-null error is thrown.
  - Sources: https://github.com/libgdx/libgdx/issues/7818

- **libGDX gives Tiled objects created from templates the wrong tile GID** (`fm_libgdx_tiled_template_object_instances_get_wrong_gids`; engine libgdx; platforms pc, mobile; code type java_kotlin; game types any)
  - Symptom: Objects placed from a Tiled template that uses a tile show the wrong tile, or no tile, when the map is loaded in libGDX.
  - Fix: Update to a libGDX version that merges template object data and rebinds the template GID to the map's tilesets. Until then, avoid tile-based template objects, or set the GID directly on each object.
  - Root cause: The GID stored in a template is relative to the template's tileset, but the loader treated it as if it were already rebound to the map's tilesets, so the tile index pointed at the wrong tile.
  - Self-check (runtime): Create a template with a tile object, place instances in a map that uses several tilesets, load it in libGDX, and compare each instance's tile with Tiled. Pass when: Template instances show the same tile in libGDX as in Tiled.
  - Sources: https://github.com/libgdx/libgdx/issues/7726

- **libGDX 1.14 fails to load a Tiled tileset whose class property has an empty default value** (`fm_libgdx_tsx_default_class_property_empty_object_fails_loading`; engine libgdx; platforms pc, mobile; code type java_kotlin; game types any)
  - Symptom: A map that loaded in libGDX 1.13.x fails in 1.14 when a tileset property of class type has no value set, because the default is an empty JSON object.
  - Fix: Set an explicit value for the class property in Tiled, or update to a libGDX version that handles missing class defaults. A try/catch around reading the property is a temporary workaround.
  - Root cause: libGDX 1.14 added loadMapPropertiesClassDefaults, which reads the default values of class properties. When a class property is not set, the default is an empty object, and converting it with asString fails.
  - Self-check (runtime): Load a map whose tileset defines a class-type property with no value, on libGDX 1.14. Pass when: The map loads, and the class property gets its default values.
  - Sources: https://github.com/libgdx/libgdx/issues/7717

- **A Roblox procedural model generator is terminated with a Script Timeout error** (`fm_roblox_procedural_generator_script_timeout_without_pause`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Generating a procedural model fails with a "Script Timeout" error when the generator does a lot of work.
  - Fix: Add calls to parameters:Pause() in the generator, for example at the start of loops, so the engine can defer the remaining work to a later frame. Pause is very inexpensive and usually returns immediately, so it can be called liberally.
  - Root cause: As a failsafe, a generator module that does too much work without yielding is terminated.
  - Self-check (runtime): Generate the most complex configuration of the procedural model and watch the output for a Script Timeout error. Pass when: Generation completes without a Script Timeout error.
  - Sources: https://create.roblox.com/docs/parts/procedural-models

- **Roblox custom terrain materials appear as grass when Expanded Terrain is not enabled** (`fm_roblox_custom_terrain_materials_appear_as_grass_without_expanded_terrain`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Custom terrain materials show as grass, or the Expanded Terrain change does not take effect after the restart prompt.
  - Fix: Set Expanded Terrain to Enabled on Workspace, then save, close and reopen the place, because enabling it swaps the terrain backend. Places edited with custom terrain materials during Early Access still need Expanded Terrain enabled. In Team Create, the restart prompt is not enough: exit the place and wait about 15 seconds before reopening it.
  - Root cause: Expanded Terrain is off by default and enabled per place. Without it, custom materials might appear as grass, and the backend swap only applies after the place reopens.
  - Self-check (runtime): Open a place that uses custom terrain materials, check the Expanded Terrain setting, and look at the terrain after reopening. Pass when: Custom terrain materials show their own appearance, not grass.
  - Sources: https://create.roblox.com/docs/parts/custom-terrain-materials

- **Roblox Terrain:ReplaceMaterial does not replace custom terrain materials** (`fm_roblox_replace_material_leaves_custom_terrain_materials`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A script calls Terrain:ReplaceMaterial to swap a terrain material, but custom materials stay in place.
  - Fix: Replace custom terrain materials with the terrain tools or with methods that address material slots, and do not expect ReplaceMaterial to change them.
  - Root cause: ReplaceMaterial replaces only default materials. It leaves custom materials alone, even ones with the same base material. Methods that take an Enum.Material write slots 2 to 22, which hold the default materials.
  - Self-check (runtime): Paint custom terrain material, call ReplaceMaterial for its base material, and check whether the custom material changed. Pass when: The script accounts for custom materials, and the terrain ends up with the intended materials.
  - Sources: https://create.roblox.com/docs/parts/custom-terrain-materials

- **Thin Roblox terrain disappears on the client when streaming uses a small radius** (`fm_roblox_thin_terrain_disappears_with_small_streaming_radius`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Thin terrain features are missing on the client or in playtesting when streaming is enabled with a small streaming radius.
  - Fix: Add thickness to the terrain. With Expanded Terrain, making terrain thinner than 16 voxels saves little or no memory, so thinning is not recommended as a memory optimization.
  - Root cause: When streaming is enabled with a small streaming radius, terrain features less than 16 voxels thick might disappear on the client or in playtesting.
  - Self-check (runtime): Enable streaming with a small radius, playtest on the client, and look for missing thin terrain. Pass when: Thin terrain features remain visible on the client.
  - Sources: https://create.roblox.com/docs/parts/custom-terrain-materials

- **Rotating a Roblox terrain region with the rotate rings snaps instead of rotating freely** (`fm_roblox_terrain_region_rotation_snaps_unexpectedly`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A terrain region jumps in fixed angle steps when rotated with the visual rotate rings, so it cannot be set to an arbitrary angle.
  - Fix: Before rotating a region with the visual rotate rings, check the rotation snapping setting in the Studio toolbar, and disable rotation snapping for free-form rotation. Holding Shift while dragging a rotate ring toggles between snapping and free-form rotation.
  - Root cause: Rotation snapping constrains the rotate rings to fixed angle steps.
  - Self-check (runtime): Rotate a terrain region with snapping enabled and disabled, and check whether arbitrary angles are possible. Pass when: The region can be rotated to the intended angle.
  - Sources: https://create.roblox.com/docs/studio/terrain-editor, https://create.roblox.com/docs/parts/terrain

- **A NetworkObject instantiated at runtime before the session starts reports InScenePlaced true in Netcode for GameObjects 2.13.1** (`fm_unity_ngo_runtime_prefab_instance_marked_in_scene_placed_before_session`; engine unity_ngo; platforms pc; code type csharp; game types multiplayer)
  - Symptom: A pooling setup pre-warms network prefab instances after a scene loads but before the session starts. The instances print InScenePlaced as False right after instantiation, then True later, and pooled instances that are never spawned can be treated as in-scene placed. Clients connecting to the host can receive a series of despawn ids and warnings.
  - Fix: Update to Netcode for GameObjects 2.13.2 or later, whose changelog says network prefab instances created at runtime before a session starts are spawned as dynamic objects and not as in-scene placed. Until then, delay creating pooled instances until the session has started, or keep inactive instances in a separate scene. Do not trust InScenePlaced on an instance that is disabled and not yet spawned; the value is only reliable after the object is active and spawned.
  - Root cause: In 2.13 the in-scene marker changed from a nullable boolean to a plain boolean, and scene processing can mark runtime instances created before the session as in-scene placed. The flag is corrected only when the object is spawned.
  - Self-check (runtime): In 2.13.1, instantiate a network prefab after the scene loads and before StartHost, disable it, then start the host and spawn it. Read InScenePlaced before and after the spawn, and repeat on 2.13.2 or later. Pass when: After spawning, runtime-created instances are not in-scene placed, and connecting clients log no unexpected despawn warnings.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/4118

### Wave 35 Thin-Coverage Challenge Playbook & Micro-Insights

#### Roblox loose parts riding on a vehicle stutter when another client owns them (`fm_roblox_loose_parts_on_vehicle_owned_by_other_client`)
- **Symptom:** Cargo or loose parts sitting on a moving vehicle jitter or lag behind because a different client simulates them.
- **Fix:** Assign network ownership of loose BaseParts on top of a vehicle to the same client that controls the vehicle.
- **Core insight:** Give loose parts riding a vehicle the same network owner as the vehicle.
- **Micro-insights:**
  - The network ownership doc recommends giving loose parts on a vehicle the same owner as the vehicle for smooth, responsive behavior.
  - Anchored parts are always owned by the server.
- **Self-check (runtime):** While a vehicle moves with cargo, assert every loose part on it reports the same network owner as the vehicle. Pass when: All loose parts on the vehicle share the vehicle controller's network owner.
- **Sources:** [1](https://create.roblox.com/docs/physics/network-ownership)

#### Roblox ball socket limits rotate around the wrong axis when attachment axes differ (`fm_roblox_ball_socket_limit_axes_misaligned`)
- **Symptom:** A limited BallSocketConstraint bends or twists in an unexpected direction.
- **Fix:** Orient both attachments so their Axis (yellow arrow) points in the same direction.
- **Core insight:** Align both attachment axes of a limited ball socket, or its tilt and twist limits act around the wrong axis.
- **Micro-insights:**
  - When LimitsEnabled is on, the orientation of the attachments affects how the socket rotates.
  - UpperAngle limits tilt within a cone; TwistLimitsEnabled adds twist limits.
- **Self-check (static):** For each BallSocketConstraint with LimitsEnabled, compare Attachment0.Axis and Attachment1.Axis in world space and assert they point the same way. Pass when: Both attachment axes of every limited ball socket are aligned.
- **Sources:** [1](https://create.roblox.com/docs/physics/constraints/ball-socket)

#### Roblox Torque or VectorForce accelerates parts to very high speeds (`fm_roblox_torque_and_vectorforce_runaway_speed`)
- **Symptom:** A part driven by Torque or VectorForce keeps speeding up without bound.
- **Fix:** Use AngularVelocity or LinearVelocity when a steady speed is wanted; set AssemblyAngularVelocity or AssemblyLinearVelocity if only an initial speed is needed.
- **Core insight:** Torque and VectorForce apply constant acceleration; use velocity constraints when you need a steady speed.
- **Micro-insights:**
  - Torque applies constant torque and angular acceleration, so very high speeds may result if no other forces act.
  - VectorForce applies constant force and acceleration with the same runaway risk.
- **Self-check (runtime):** Simulate parts driven by Torque or VectorForce for several seconds and assert speed stays within the design limit. Pass when: Driven parts stay within their intended speed.
- **Sources:** [1](https://create.roblox.com/docs/physics/constraints/torque) [2](https://create.roblox.com/docs/physics/constraints/vector-force)

#### Roblox orthographic camera works in Studio but cannot ship in a published game (`fm_roblox_orthographic_camera_is_studio_beta_only`)
- **Symptom:** A 2D, isometric or top-down Roblox view built with Camera.ProjectionType Orthographic looks right in Studio but is not available to published games.
- **Fix:** Treat orthographic projection as a Studio beta. For a published game, approximate the look with a perspective camera that has a narrow FieldOfView placed far away, and re-check the camera doc before relying on Orthographic in production.
- **Core insight:** Roblox orthographic projection is a Studio beta that published games cannot use yet.
- **Micro-insights:**
  - Orthographic projection keeps objects the same size at any distance and is useful for 2D, isometric and top-down views.
  - The camera doc states orthographic projection is a Studio beta, so published games can't use it yet.
  - Zoom an orthographic camera with OrthographicSize, not FieldOfView.
- **Self-check (static):** Search project scripts and saved places for ProjectionType set to Orthographic and flag them for published builds. Pass when: No published build depends on orthographic projection while it remains a Studio beta.
- **Sources:** [1](https://create.roblox.com/docs/workspace/camera/index)

#### Phaser shows gaps or lines between adjacent images when the camera moves (`fm_phaser_gaps_between_tiles_when_camera_moves`)
- **Symptom:** Images placed edge to edge show thin lines between them at some camera positions.
- **Fix:** In Phaser v4, check vertex rounding: with roundPixels on, the default vertexRoundMode safeAuto rounds objects that are only moved, not scaled or rotated, so a scaled image and an unscaled neighbor round differently. Also check the source images: crops made by some tools (reported with JIMP and ImageMagick) produced seams, while Photoshop and IrfanView crops did not.
- **Core insight:** Tile seams appear when neighboring images are rounded differently or the crop tool altered edge pixels.
- **Micro-insights:**
  - safeAuto only rounds objects which are just moved, not scaled or rotated.
  - An image scaled with setDisplaySize is not rounded, but one next to it which isn't scaled is.
  - Images cropped with Photoshop and IrfanView worked; those processed with JIMP and Magick did not.
- **Self-check (runtime):** Pan and zoom the camera across tiled images and scan for background-colored pixels between tiles. Pass when: No seam pixels appear between adjacent tiles at any camera position.
- **Sources:** [1](https://github.com/phaserjs/phaser/issues/6927)

#### GameMaker drawn tiles flicker because random values are regenerated every draw (`fm_gamemaker_random_values_regenerated_in_draw_event`)
- **Symptom:** Squares colored from random values constantly flicker between colors.
- **Fix:** Generate the random values once, for example in the Create event, store them (such as in a ds_grid), and only draw the stored values in the Draw event.
- **Core insight:** Random values computed in the Draw event change every frame; generate once and store them.
- **Micro-insights:**
  - The Draw event runs every frame, so random values computed there change every frame.
  - randomize() only changes the seed and is not the cause.
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Capture consecutive frames of the generated map and assert colors are identical. Pass when: Generated colors stay constant across frames.
- **Sources:** [1](https://stackoverflow.com/questions/50849503)

#### Unreal instanced static mesh ignores rotation when instance scale is zero (`fm_unreal_instanced_mesh_zero_scale_zeroes_rotation`)
- **Symptom:** Instances added with a random rotation all end up with zero rotation, while scale and location are set.
- **Fix:** Do not add instances with zero scale; use a tiny non-zero scale if the instance should start hidden, then grow it.
- **Core insight:** A zero-scale instance loses its rotation; start hidden instances at a tiny non-zero scale.
- **Micro-insights:**
  - If the scale is set to zero, it also set the rotation to zero.
  - The symptom looks like rotation being ignored.
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Add instances with the intended rotations and assert stored instance rotations match, and no instance has zero scale. Pass when: Instance rotations are preserved.
- **Sources:** [1](https://stackoverflow.com/questions/44044430)

#### Armory modifiers are not applied on objects in scenes loaded later (`fm_armory_modifiers_not_applied_when_loading_scenes`)
- **Symptom:** When a scene is loaded with set or spawn, modifiers on its objects are not applied in the exported game.
- **Fix:** Update Armory to a version that includes the export fix, which loops over the collections of each scene instead of all collections in the blend file.
- **Core insight:** Armory skipped modifiers in loaded scenes because export scanned the wrong collections.
- **Micro-insights:**
  - It works sometimes, if each scene is run separately and then the main scene.
  - The modifiers problem always occurs in the exported game.
- **Self-check (build):** Export the game, load each secondary scene, and assert modified meshes match their modified shape. Pass when: Modifiers are applied in every loaded scene.
- **Sources:** [1](https://github.com/armory3d/armory_legacy/issues/1466)

#### WebGL tilemap shows bleeding grid lines between tiles when zooming (`fm_webgl_tilemap_grid_bleeding_between_atlas_tiles`)
- **Symptom:** Thin lines appear between tiles of a smoothly scrolling and zooming tilemap.
- **Fix:** Draw the tilemap in the fragment shader: store tile ids in a tilemap texture, look up the tile for each pixel, and sample the tile texture with NEAREST filtering.
- **Core insight:** Tile bleeding comes from filtering across atlas borders; shader lookup with NEAREST avoids it.
- **Micro-insights:**
  - With gl.NEAREST sampling set on the tile texture you'll never get any bleeding.
  - Tile ids can be stored as the x,y coordinate of the tile in the tile texture.
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Zoom and pan the tilemap and scan for lines between tiles. Pass when: No grid lines appear between tiles.
- **Sources:** [1](https://stackoverflow.com/questions/53462726)

## Wave 38: Challenge Playbook & Micro-Insights

### A drunkard walk generator carves big open blobs instead of corridors (`ch_drunkard_walk_makes_blobs_without_direction_bias`)
- **Platforms / Engine / Language:** roblox, web, vr | `core` | none
- **Symptom:** A random walker starts at a point and moves to random neighboring tiles, but the result is large clumps of open space rather than winding paths.
- **Root cause:** Choosing each step independently makes the walker turn often and revisit nearby tiles, which fills areas. Favoring the previous direction makes longer straight runs and more corridor-like paths.
- **Fix:** Remember the direction of the last step and bias the next random choice toward continuing in that direction. One approach is to draw a random number up to the number of directions plus a bias amount, and reuse the last direction when the number falls in the bias range.
- **Self-check (measure):** Generate many maps with and without the bias and measure the share of open tiles and the average straight run length. Pass when: Generated maps show corridors with the intended width and fewer large open blobs.
- **Micro-insights:** Paraphrased from Game Development Stack Exchange, CC BY-SA.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://gamedev.stackexchange.com/q/109902), [2](https://gamedev.stackexchange.com/a/109919)
- **Attribution:** Game Development Stack Exchange question 109902 and answer 109919, licensed CC BY-SA; content paraphrased

### Cellular automata smoothing leaves a noisy map with small holes (`ch_cellular_automata_smoothing_skips_empty_cells`)
- **Platforms / Engine / Language:** roblox, web, vr | `core` | none
- **Symptom:** A map is randomly filled, then smoothed by counting neighbors, but the result stays messy and full of tiny gaps.
- **Root cause:** If smoothing only evaluates cells that are already land, empty cells can never be filled, so small holes and noise remain.
- **Fix:** Apply the neighbor rule to every cell, including empty ones. For example, turn an empty cell into land when enough neighbors are land, which fills tiny ponds. For more control, use expansion and contraction steps or structural checks instead of only counting neighbors.
- **Self-check (measure):** Run the smoothing passes and count isolated single-cell holes and one-cell specks in the result. Pass when: The smoothed map has few isolated holes or specks and keeps the intended large shapes.
- **Micro-insights:** Neighbor counting is simpler; structural analysis gives more control. Paraphrased from Game Development Stack Exchange, CC BY-SA.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://gamedev.stackexchange.com/q/154540), [2](https://gamedev.stackexchange.com/a/154542)
- **Attribution:** Game Development Stack Exchange question 154540 and answer 154542, licensed CC BY-SA; content paraphrased

### Laying out pre-made rooms with walkable hallways is hard to generate without breaking the path (`ch_premade_room_layout_by_replacing_hallways_with_detours`)
- **Platforms / Engine / Language:** roblox, web, vr | `core` | none
- **Symptom:** A level uses pre-made rooms on a grid, joined by real hallways. Random placement often leaves rooms disconnected or overlapping.
- **Root cause:** Replacing a hallway with a longer path through new rooms keeps the start and end connected, because the new path joins the same two rooms the hallway joined.
- **Fix:** Start with a straight chain of rooms and hallways from start to end. Repeatedly pick a hallway, replace it with a detour through two new rooms placed to one side where space is free, and renumber. Skip hallways where neither side has room.
- **Self-check (runtime):** After generation, run a flood fill from the start room through hallways and check that the end room and every placed room are reached, and that no rooms overlap. Pass when: All rooms are reachable from the start and no two rooms occupy the same grid cell.
- **Micro-insights:** Adding rooms sideways can create backtracking paths. Paraphrased from Game Development Stack Exchange, CC BY-SA.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-38-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-38-troubleshooting)
- **Sources:** [1](https://gamedev.stackexchange.com/q/146660), [2](https://gamedev.stackexchange.com/a/147269)
- **Attribution:** Game Development Stack Exchange question 146660 and answer 147269, licensed CC BY-SA; content paraphrased

### Local changes to Roblox parts disappear after the player walks away and comes back (`ch_roblox_streamed_out_instance_loses_local_property_changes`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A client script changes a property locally, such as a door color or a part's transparency. After the area streams out and streams back in, the change is gone.
- **Root cause:** When an instance streams out it is parented to nil, and local-only property changes that were not replicated to the server can be lost when it streams back in.
- **Fix:** Keep client-only state in script data, and reapply it when the instance streams back in, for example by listening for the instance or using a persistent tag lookup. Put changes that everyone should see on the server.
- **Self-check (runtime):** In a streaming-enabled playtest, make a local change, move far enough for the area to stream out, return, and compare the property with the intended value. Pass when: The local change is still visible after the instance streams back in.
- **Micro-insights:** Removal signals such as ChildRemoved fire on the parent when an instance streams out, but the instance is not destroyed like with Destroy.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-38-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/workspace/streaming/index)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox NPC path computed while the character is falling starts in the wrong place (`ch_roblox_pathfinding_computed_while_character_falling`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An NPC asks for a path while jumping or falling, and the path starts from an unexpected position or fails.
- **Root cause:** If the path is computed while the character is falling through the air, the pathfinder has to guess an appropriate start position for the path.
- **Fix:** Wait until the humanoid is touching the ground before computing the path, as the official pathfinding example does.
- **Self-check (log):** Make an NPC jump and request paths during the jump and after landing, and log the first waypoint position. Pass when: Paths are only computed while grounded, and the first waypoint is near the NPC.
- **Micro-insights:** Recompute a path only when a blocked waypoint is ahead of the NPC, not behind it.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-38-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/characters/pathfinding)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox procedural terrain cannot be filled with custom terrain materials using the fill methods (`ch_roblox_terrain_fill_methods_write_only_default_materials`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A generator uses Terrain fill methods to paint custom terrain materials, but the result shows default materials, or reads report Grass.
- **Root cause:** The terrain fill methods only write default materials. The SolidMaterial channel and ReadVoxels report every custom material as Grass, so custom slots must be written and read through the voxel channels.
- **Fix:** Write custom material slot indices with Terrain:WriteVoxelChannels on the SolidMaterialIndex channel, and read them back with ReadVoxelChannels. Enable custom terrain materials as required.
- **Self-check (runtime):** Generate a region with a custom material, read SolidMaterialIndex with ReadVoxelChannels, and compare with the intended slot. Pass when: The read slot indices match the intended custom materials.
- **Micro-insights:** Related nodes cover custom materials appearing as grass when Expanded Terrain is off, and ReplaceMaterial not replacing custom materials.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-38-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/parts/terrain), [2](https://create.roblox.com/docs/parts/custom-terrain-materials)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

## Wave 46: Challenge Playbook & Micro-Insights

### Roblox Terrain:GetMaterialColor() throws when asked for Air or Water (`ch_roblox_terrain_getmaterialcolor_throws_for_air_or_water`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A terrain setup script loops over terrain materials and reads each color, and it errors when it reaches Air or Water.
- **Root cause:** Terrain:GetMaterialColor() returns the color tint applied to a terrain material's base texture, but passing Enum.Material.Air or Enum.Material.Water throws an error because those materials do not support custom colors.
- **Fix:** Skip Enum.Material.Air and Enum.Material.Water before calling GetMaterialColor(), or wrap the call in pcall when the material list can include them.
- **Self-check (runtime):** Call Terrain:GetMaterialColor() for Grass, Air and Water and record which calls succeed. Pass when: Grass returns a Color3, and Air and Water are skipped or handled so the script does not stop with an error.
- **Micro-insights:** Synopsis: Terrain materials, heightmaps and runtime Terrain resources (syn_D07_2_w46). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-02.
- **Linked challenges:** `pairs_with` `fm_roblox_terrain_material_color_changes_all_terrain`: Both concern Roblox terrain material colors.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/Terrain.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox Model:GetExtentsSize() gives a bounding-box size but not its position (`ch_roblox_model_getextentssize_returns_size_without_position`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A placement or camera script uses GetExtentsSize() as if it described where the model's bounds are, and the bounds are offset for rotated or off-pivot models.
- **Root cause:** Model:GetExtentsSize() returns the size of the smallest bounding box that contains all BaseParts in the model. Its orientation matches the pivot, either the PrimaryPart pivot or the WorldPivot. It returns only the size, so the position of the bounding box must be obtained separately.
- **Fix:** Use GetExtentsSize() only for the size. Get the bounds position with a method that returns it, such as Model:GetBoundingBox(), which returns the box CFrame and size.
- **Self-check (runtime):** Rotate a model whose pivot is not at its center, call GetExtentsSize(), and compare the size and orientation with Model:GetBoundingBox(). Pass when: Size comes from GetExtentsSize(), and any code that needs the bounds position uses the bounding-box CFrame.
- **Micro-insights:** Synopsis: Model bounds, scale, mesh libraries and instancing flags (syn_D07_3_w46). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-02.
- **Linked challenges:** `pairs_with` `ch_roblox_model_getscale_does_not_directly_change_descendant_size`: Both are Roblox Model queries that return less than a full transform or size.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/Model.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox Model:GetScale() is a stored scale factor, not a measurement of descendant size (`ch_roblox_model_getscale_does_not_directly_change_descendant_size`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script reads Model:GetScale() expecting the current size of the parts, or expects changing parts by hand to update the scale.
- **Root cause:** Models keep a canonical scale factor that starts at 1 and changes when Model:ScaleTo() is called. GetScale() returns that factor. It does not directly affect the size of instances under the model; it is used to remember how the model was scaled relative to its original size. The factor is applied to joint offsets of animations played on an AnimationController under that model, so scaled rigs play animations correctly.
- **Fix:** Use GetScale() as the canonical scale relative to the original model, and use ScaleTo() to change it. Measure actual part sizes directly when the size itself is needed.
- **Self-check (runtime):** Scale a model with ScaleTo(2), read GetScale(), then resize one part by hand and read GetScale() again. Pass when: GetScale() returns 2 after ScaleTo(2) and does not change when a descendant part is resized by hand.
- **Micro-insights:** Synopsis: Model bounds, scale, mesh libraries and instancing flags (syn_D07_3_w46). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-02.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/Model.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox script cannot change Workspace.FallenPartsDestroyHeight or FallHeightEnabled (`ch_roblox_fallen_parts_destroy_height_cannot_be_set_by_scripts`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A game tries to move or disable the kill plane at runtime from a script, and the assignment fails.
- **Root cause:** Workspace.FallenPartsDestroyHeight sets the height where falling BaseParts and their ancestor Models are removed, and it is clamped between -50,000 and 50,000. FallHeightEnabled disables that removal when false. Both can be read by scripts, but can only be set by plugins, the command bar, or the properties window in Studio.
- **Fix:** Set FallenPartsDestroyHeight and FallHeightEnabled in Studio before publishing. If falling objects must be handled differently at runtime, remove or respawn them with game code instead of changing these properties.
- **Self-check (runtime):** From a server Script, try to assign Workspace.FallenPartsDestroyHeight and Workspace.FallHeightEnabled, and record whether the assignment is rejected. Pass when: The runtime assignment is rejected, and the intended values are set in Studio.
- **Micro-insights:** Synopsis: Streaming, collision groups, kill planes and room-scale movement (syn_D07_6_w46). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-02.
- **Linked challenges:** `pairs_with` `ch_roblox_rename_collision_group_leaves_parts_on_old_name`: Both are Roblox world physics settings that scripts cannot fully control or that leave parts in a stale state.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/Workspace.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Renaming or removing a Roblox collision group leaves parts on the old group name (`ch_roblox_rename_collision_group_leaves_parts_on_old_name`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** After WorldRoot:RenameCollisionGroup() or UnregisterCollisionGroup(), parts that used the group stop colliding as expected.
- **Root cause:** RenameCollisionGroup() renames the registered group but does not rename BasePart.CollisionGroup on parts that use it. It throws on an invalid or empty name and when called from a client. UnregisterCollisionGroup() throws for the reserved name Default or when called from a client; parts in a removed group keep the old name, and their physical behavior is undefined.
- **Fix:** After renaming a group, set BasePart.CollisionGroup on every part that used the old name. Before unregistering a group, move its parts to another group such as Default. Do these calls on the server.
- **Self-check (runtime):** Put parts in a group, rename the group on the server, and read BasePart.CollisionGroup on those parts; then unregister a group and check the parts that were in it. Pass when: Every affected part has a CollisionGroup that matches a registered group, and no rename or unregister call runs on the client.
- **Micro-insights:** Synopsis: Streaming, collision groups, kill planes and room-scale movement (syn_D07_6_w46). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-02.
- **Linked challenges:** `pairs_with` `fm_roblox_collision_groups_split_across_scripts_race`: Both concern Roblox collision group registration and assignment.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/WorldRoot.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox Model:GetPersistentPlayers() returns a different set on the client than on the server (`ch_roblox_model_getpersistentplayers_differs_between_script_and_localscript`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A streaming check calls GetPersistentPlayers() in a LocalScript and treats the result as the full list of players the model is persistent for.
- **Root cause:** When Model:GetPersistentPlayers() is called from a Script, it returns all Player objects that the model is persistent for. When called from a LocalScript, it only checks whether the model is persistent for Players.LocalPlayer.
- **Fix:** Use the server result when the full list is needed. On the client, treat the result only as whether the model is persistent for the local player.
- **Self-check (runtime):** Make a model persistent for two players, call GetPersistentPlayers() from a server Script and from each player's LocalScript, and compare the lists. Pass when: The server list contains both players, and each client result only reflects its own LocalPlayer.
- **Micro-insights:** Synopsis: Streaming, collision groups, kill planes and room-scale movement (syn_D07_6_w46). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-02.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/Model.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Godot HeightMapShape3D ignores map_data whose size does not match width times depth (`ch_godot_heightmapshape3d_map_data_size_mismatch_ignored`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** A terrain collision heightmap is updated from code, but the collision stays flat or unchanged.
- **Root cause:** HeightMapShape3D.map_data must have a size equal to map_width multiplied by map_depth. In Godot 4.8-stable, set_map_data() returns without changing anything when the array size differs. The returned array is copied, so changing the returned array does not update the property.
- **Fix:** Set map_width and map_depth first, build an array of exactly map_width * map_depth heights, and assign it to map_data. To edit heights, copy map_data, change the copy, and assign it back.
- **Self-check (runtime):** Assign a map_data array with the wrong length and read map_data back; then assign an array of the correct length and read it back. Pass when: The wrong-length assignment leaves the previous data unchanged, and the correct-length assignment is stored.
- **Micro-insights:** Synopsis: Terrain materials, heightmaps and runtime Terrain resources (syn_D07_2_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_unity_terrain_created_only_at_runtime_missing_from_build`: Both are terrain setup failures that leave collision or rendering missing.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_heightmapshape3d.rst), [2](https://github.com/godotengine/godot/blob/6b1d9928daae3867beddb1110a99468b4b09cf34/scene/resources/3d/height_map_shape_3d.cpp)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased Godot Engine source, licensed MIT; content paraphrased

### A Godot MeshLibrary exported from a scene ignores materials set on the mesh node (`ch_godot_gridmap_meshlibrary_ignores_materials_set_on_node`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** GridMap tiles appear with the wrong material or no material after the MeshLibrary is created from a scene.
- **Root cause:** When Godot 4.8-stable exports a MeshLibrary from a scene (MeshLibraryEditor::_import_scene_parse_node), it duplicates each MeshInstance3D's Mesh and copies per-surface MeshInstance3D surface_material_override entries onto the duplicated mesh, but it ignores GeometryInstance3D.material_override and material_overlay set on the node. (Older docs state broadly that all node materials are ignored.)
- **Fix:** Assign the material inside the Mesh resource or via MeshInstance3D surface_material_override instead of GeometryInstance3D.material_override or material_overlay, then regenerate the MeshLibrary.
- **Self-check (runtime):** Create a MeshLibrary from a scene whose MeshInstance3D uses GeometryInstance3D.material_override (with no mesh surface material), then move that material into the Mesh or surface_material_override, re-export, and inspect the GridMap tile. Pass when: material_override is ignored on export, while the material stored in the Mesh or surface_material_override appears on the GridMap tile.
- **Micro-insights:** Synopsis: Model bounds, scale, mesh libraries and instancing flags (syn_D07_3_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_godot_multimesh_use_colors_ignored_after_instance_count`: Both are Godot instancing or tile setups that ignore material or color data set at the wrong place or time.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/3d/using_gridmaps.rst), [2](https://github.com/godotengine/godot/blob/6b1d9928daae3867beddb1110a99468b4b09cf34/editor/scene/3d/mesh_library_editor_plugin.cpp)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; Godot Engine source, licensed MIT; content paraphrased

### A Godot XR setup parented under CharacterBody3D checks collisions at the tracking-space center, not at the player (`ch_godot_xr_room_scale_characterbody_parent_checks_wrong_location`)
- **Platforms / Engine / Language:** vr, pc | `godot` | gdscript
- **Symptom:** In room-scale VR, the player physically walks off a virtual cliff or is swung around the room when turning with the controller.
- **Root cause:** When XROrigin3D is a child of a CharacterBody3D, the origin represents the center of the tracking space, not the player's position. Physical walking moves the XRCamera3D inside that space, so controller movement checks collisions in the wrong location, and rotating the character body moves a player who is away from the center around the room.
- **Fix:** Use an origin-centric or character-centric room-scale setup as described in the Godot XR room-scale guide, so movement and turning follow the tracked head position rather than the tracking-space center.
- **Self-check (runtime):** In a headset, walk away from the center of the play space, move with the controller toward an edge, and turn with the controller; record whether collisions and rotation follow the head. Pass when: Collision checks happen at the player's tracked position, and controller turning does not swing the player around the room.
- **Micro-insights:** Synopsis: Streaming, collision groups, kill planes and room-scale movement (syn_D07_6_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_unity_more_than_one_active_xr_origin`: Both concern how the XR origin relates to the player's tracked position.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/xr/xr_room_scale.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### Unity Terrain created only at runtime is missing its engine resources in the build (`ch_unity_terrain_created_only_at_runtime_missing_from_build`)
- **Platforms / Engine / Language:** pc | `unity` | csharp
- **Symptom:** A game generates Terrain objects at runtime, and they fail or render incorrectly in the player even though they work in the Editor.
- **Root cause:** The Terrain system uses dedicated engine resources that Unity includes at build time when at least one Terrain instance is in a scene listed by the build profile. If Terrain is only created at runtime, those resources may be left out.
- **Fix:** Include at least one Terrain component as a placeholder in a scene listed by the build profile. Hide it by deactivating its GameObject or placing it in a scene the application does not load.
- **Self-check (build):** Build a player whose scenes contain no Terrain, create Terrain at runtime, and compare with a build that includes a hidden placeholder Terrain. Pass when: The build that includes the placeholder Terrain creates runtime Terrain correctly.
- **Micro-insights:** Synopsis: Terrain materials, heightmaps and runtime Terrain resources (syn_D07_2_w46). API names were checked against Unity 6000.7 manual, current LTS docs on 2027-01-02.
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://docs.unity.com/en-us/engine/6000.7/manual/creating-environments/script-terrain/terrain-runtime.md)
- **Attribution:** Unity Manual 6000.7, copyright Unity Technologies; content paraphrased

### Godot MultiMesh ignores use_colors or use_custom_data set after instance_count (`ch_godot_multimesh_use_colors_ignored_after_instance_count`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** Scattered props or grass instances do not receive per-instance colors or custom data.
- **Root cause:** MultiMesh.use_colors and use_custom_data can only be set when instance_count is 0 or less. Setting instance_count clears and resizes the buffers, and setting data format or flags afterwards has no effect.
- **Fix:** Enable use_colors or use_custom_data before setting instance_count, or temporarily reset instance_count to 0, enable the flag, and set the count again.
- **Self-check (runtime):** Set instance_count first and then enable use_colors, read is_using_colors(), then reset instance_count to 0, enable use_colors, restore the count, and read it again. Pass when: is_using_colors() is true only when use_colors was enabled while instance_count was 0 or less.
- **Micro-insights:** Synopsis: Model bounds, scale, mesh libraries and instancing flags (syn_D07_3_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_multimesh.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

## Wave 50: Challenge Playbook & Micro-Insights

### GameMaker room_get_info with live true returns old instance positions (`ch_gamemaker_room_get_info_live_returns_stale_instance_positions`)
- **Platforms / Engine / Language:** pc, web | `gamemaker` | none
- **Symptom:** room_get_info is called with live set to true after instances have moved. The returned instance x and y values do not change.
- **Root cause:** With live set to true, the function was supposed to report live data for the current room or a persistent room, but instance coordinates were not updated.
- **Fix:** Update to GameMaker 2026.2 or later, where YoYo staff marked the bug fixed on the C++ runner, HTML5 and GMRT. The manual says the instances array holds storage data, including instances added at runtime, and the layers array holds the current live instances. Read live instance positions from the layers data, and do not treat the instances array as the live state.
- **Self-check (runtime):** Move instances in the current room, call room_get_info with live true, and compare the returned positions with the instances' current x and y. Pass when: The live positions match the current instance positions.
- **Micro-insights:** Synopsis: Scene, room and texture data that export or load the wrong content (syn_D07_6_w50). API names were checked against GameMaker bug tracker staff replies and the GameMaker manual source (1deab73).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/16349), [2](https://github.com/YoYoGames/GameMaker-Manual/blob/1deab7357f3a4aeafa5ef7a83d35eb1a01b23f9b/Manual/contents/GameMaker_Language/GML_Reference/Asset_Management/Rooms/room_get_info.htm)
- **Attribution:** GameMaker bug tracker reports and staff replies, and GameMaker manual (copyright YoYo Games); content paraphrased

### GameMaker texturegroup_add does not replace sprites referenced by static handles, and unloading can break them (`ch_gamemaker_texturegroup_add_misses_static_sprite_handles`)
- **Platforms / Engine / Language:** pc, web, mobile | `gamemaker` | none
- **Symptom:** A texture group added at runtime with texturegroup_add does not override sprites that the project refers to by their normal sprite handle. Only dynamic references from asset_get_index change. After the group is unloaded, asset_get_index can return an invalid reference when the previous reference was a static sprite handle.
- **Root cause:** texturegroup_add updated only dynamic asset_get_index references, and unloading did not restore a previous static sprite handle correctly.
- **Fix:** Update to GameMaker 2026.1 or later. YoYo staff said the current runtime problem was fixed for 2026.1, and that a deeper GMRT issue still needed to be looked at. On GMRT, test this path before relying on it. Until then, refer to replaceable sprites through asset_get_index.
- **Self-check (runtime):** Add a texture group that overrides a sprite, draw the sprite both by its static handle and through asset_get_index, then unload the group and draw both again, on the C++ runner and on GMRT. Pass when: Both references show the added texture while the group is loaded, and both return to the original sprite after it is unloaded.
- **Micro-insights:** Synopsis: Scene, room and texture data that export or load the wrong content (syn_D07_6_w50). Staff fixed the runtime problem for 2026.1 but said a deeper GMRT issue remains, so GMRT is a consider-but-test case until that is confirmed. API names were checked against GameMaker bug tracker staff replies and the GameMaker manual source (1deab73).
- **Linked challenges:** `pairs_with` `ch_gamemaker_texturegroup_add_dds_crashes_or_shows_wrong_mips`: Both are texturegroup_add failures.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/15711)
- **Attribution:** GameMaker bug tracker reports and staff replies, and GameMaker manual (copyright YoYo Games); content paraphrased

### A GameMaker texture group added from a DDS buffer crashes or shows the wrong mip levels (`ch_gamemaker_texturegroup_add_dds_crashes_or_shows_wrong_mips`)
- **Platforms / Engine / Language:** pc, mobile | `gamemaker` | none
- **Symptom:** texturegroup_add is given a DDS buffer. An uncompressed A8R8G8B8 DDS can crash when the texture is first drawn, an R8G8B8A8 DX10 DDS can show the wrong mip levels on DirectX 11, and gpu_set_tex_mip_enable(mip_off) can be ignored.
- **Root cause:** The runner only understood compressed DDS headers (BC3/DXT5 and BC7). An uncompressed header was rejected, but texturegroup_add continued, and the texture failed when first drawn. On DirectX 11, uncompressed mip levels were read as if they were block-compressed. A texture that brought its own mips kept them even when mips were turned off.
- **Fix:** Update to GameMaker 2026.2 or later. YoYo staff said uncompressed 32-bit DDS is now supported, mip levels are read at the right size, and mip_off uses only the top level. texturegroup_add now throws a catchable error for a DDS format the runner cannot read or a buffer shorter than its header. Supported DDS formats are BC3/DXT5, BC7, and uncompressed 32-bit RGBA/BGRA, with or without a full mip chain. With mip_markedonly, a DDS that includes its own mips uses them.
- **Self-check (runtime):** Add texture groups from a BC3 DDS, a BC7 DDS, an uncompressed A8R8G8B8 DDS and an R8G8B8A8 DX10 DDS with mips, on DirectX 11 and OpenGL. Draw them with mip_off and with mip_markedonly. Pass when: None of the supported DDS buffers crash, mip levels show the correct images, and mip_off uses only the top level.
- **Micro-insights:** Synopsis: Scene, room and texture data that export or load the wrong content (syn_D07_6_w50). API names were checked against GameMaker bug tracker staff replies and the GameMaker manual source (1deab73).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/16441)
- **Attribution:** GameMaker bug tracker reports and staff replies, and GameMaker manual (copyright YoYo Games); content paraphrased

### An Armory orthographic camera keeps the old aspect after the window is resized (`ch_armory_orthographic_camera_aspect_not_updated_on_resize`)
- **Platforms / Engine / Language:** pc, web | `armory` | haxe
- **Symptom:** The window is resized, and an orthographic camera stretches or crops the view because its projection still uses the old aspect ratio.
- **Root cause:** The orthographic projection used the stored left and right values and did not recompute them from the current aspect. A resize also rebuilt the projection only when no custom resize handler was set.
- **Fix:** Update to Armory 26.12 or later. buildProjection recomputes the orthographic left and right from the aspect, keeping the vertical size and the center, and a resize always rebuilds the active camera projection. A minimized 0 by 0 window uses aspect 1.
- **Self-check (runtime):** Run an orthographic scene, resize the window to a different aspect, and compare the projection with a fresh start at the new size. Also minimize and restore the window. Pass when: After resize, the orthographic projection matches a fresh start at the new size, and minimizing does not produce an invalid projection.
- **Micro-insights:** Synopsis: Scene, room and texture data that export or load the wrong content (syn_D07_6_w50). API names were checked against Armory 3D armory_legacy main source (de80adb).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/armory3d/armory_legacy/blob/de80adb52036cf42849579030e4b19100448a11e/armory/Sources/iron/object/CameraObject.hx), [2](https://github.com/armory3d/armory_legacy/blob/de80adb52036cf42849579030e4b19100448a11e/armory/Sources/iron/App.hx), [3](https://github.com/armory3d/armory_legacy/commit/3ae2fa026e6e06b8f794e2c334e105ea2fd66b53)
- **Attribution:** Armory 3D source (armory_legacy), licensed zlib; content paraphrased

### A WebGL shader using EXT_conservative_depth fails when it asks for depth_unchanged (`ch_webgl_conservative_depth_rejects_depth_unchanged`)
- **Platforms / Engine / Language:** web, mobile | `webgl` | js_ts, glsl_hlsl_wgsl
- **Symptom:** A shader enables EXT_conservative_depth and declares depth_unchanged, and the shader fails to compile.
- **Root cause:** The WebGL extension EXT_conservative_depth does not support the depth_unchanged layout qualifier.
- **Fix:** Do not use depth_unchanged in WebGL shaders. Use a supported conservative depth qualifier from the extension, or write gl_FragDepth only when needed and accept that early depth tests may be disabled.
- **Self-check (runtime):** Compile the shader with EXT_conservative_depth enabled, once with depth_unchanged and once with a supported qualifier. Pass when: The shader without depth_unchanged compiles, and the game does not depend on depth_unchanged.
- **Micro-insights:** Synopsis: Scene, room and texture data that export or load the wrong content (syn_D07_6_w50). API names were checked against Khronos WebGL extension registry (2b9666b).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/WebGL/blob/2b9666b8a8d14939e0f3133b6b1e74f0e41b8d4b/extensions/EXT_conservative_depth/extension.xml)
- **Attribution:** Khronos WebGL extension registry; content paraphrased

### On GameMaker OpenGL targets, the surface in render target 0 is empty after drawing to multiple render targets (`ch_gamemaker_opengl_mrt_target_zero_surface_unusable`)
- **Platforms / Engine / Language:** pc, mobile | `gamemaker` | none
- **Symptom:** On OpenGL targets, a surface set as target 0 with surface_set_target_ext cannot be read or drawn after a multiple render target draw. Targets 1 to 3 are correct, and target 0 is empty.
- **Root cause:** surface_reset_target detached the extra color attachments but left the framebuffer draw buffers referring to them, so the framebuffer was incomplete (GL_FRAMEBUFFER_INCOMPLETE_DRAW_BUFFER) and reads returned nothing.
- **Fix:** Update to GameMaker 2026.2 or later, where YoYo staff marked the bug fixed. On older OpenGL runtimes, avoid reading target 0 after an MRT pass, or copy it before resetting the targets, and test that copy.
- **Self-check (runtime):** On an OpenGL target, draw to several surfaces with surface_set_target_ext, reset the target, and read or draw the surface that was target 0. Compare it with targets 1 to 3. Pass when: Target 0 contains what was drawn, the same as the other targets and the same as on Windows.
- **Micro-insights:** Synopsis: Scene, room and texture data that export or load the wrong content (syn_D07_6_w50). API names were checked against GameMaker bug tracker staff replies and the GameMaker manual source (1deab73).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/16321)
- **Attribution:** GameMaker bug tracker reports and staff replies, and GameMaker manual (copyright YoYo Games); content paraphrased

### An OpenXR app renders the world from the VIEW reference space and the view is wrong or uncomfortable (`ch_openxr_view_space_used_instead_of_locate_views_for_world`)
- **Platforms / Engine / Language:** vr | `vr` | none
- **Symptom:** World content is placed or rendered relative to the VIEW reference space. The view does not match the eye poses, ignores eye orientation, or a large head-locked overlay feels uncomfortable.
- **Root cause:** The VIEW reference space tracks the view origin used for the primary viewer, or the centroid of the view origins in stereo. It points forward for the viewer without the user's eye orientation, and it is not gravity-aligned. Content rendered in VIEW stays fixed on the headset.
- **Fix:** Call xrLocateViews each frame to get the view and projection transforms for rendering world content. Use the VIEW space for a targeting ray from the user's perspective, or for small head-locked content such as a reticle, and keep head-locked content small.
- **Self-check (runtime):** Render a world object and a small reticle. Compare the world view from xrLocateViews with a view built from the VIEW space while the user turns their eyes and head. Pass when: World content follows the poses from xrLocateViews, and only small head-locked content uses the VIEW space.
- **Micro-insights:** Synopsis: Scene, room and texture data that export or load the wrong content (syn_D07_6_w50). API names were checked against Khronos OpenXR specification 1.1.67.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/spaces.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

## Wave 52: Challenge Playbook & Micro-Insights

### A hidden NetworkObject appears in the wrong scene after moving to another scene (`ch_ngo52_scene_migration_hidden_object_wrong_scene`)
- **Platforms / Engine / Language:** pc, web, mobile | `unity_ngo` | csharp
- **Symptom:** A NetworkObject moved into another scene while hidden from a client appears in that client's active scene when it is shown with NetworkShow, instead of the scene it is in on the server. Clients that did not observe a moved object could also log 'Trying to synchronize NetworkObjectId but it was not spawned'.
- **Root cause:** Scene migration was sent to clients that did not observe the object, and a hidden object's scene was not updated before it was shown again.
- **Fix:** Update to Netcode for GameObjects 3.2.0 or later, which lists the fixes for pull request #4176.
- **Self-check (runtime):** Hide an object from one client, move it to another loaded scene on the server, show it again, and compare its scene on that client with the server. Pass when: The object appears in the same scene on the client as on the server, and no synchronization error is logged.
- **Micro-insights:** Synopsis: Netcode scene and spawn state must match across peers (syn_D07_unity_ngo_w52). API names were checked against Netcode for GameObjects changelog and develop-3.x.x source 76330f0 (3.3.1).
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-52-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/76330f01e5cf442329043fd35a52f380af1b5d58/com.unity.netcode.gameobjects/CHANGELOG.md)
- **Attribution:** Unity Netcode for GameObjects changelog and source (Unity Companion License); content paraphrased

### In-scene Netcode objects that start disabled never spawn (`ch_ngo52_disabled_in_scene_object_never_spawns`)
- **Platforms / Engine / Language:** pc, web, mobile | `unity_ngo` | csharp
- **Symptom:** NetworkObjects placed in a scene and disabled at start do not spawn when enabled later. Pre-instantiated prefab instances could also be treated as in-scene placed.
- **Root cause:** Initially disabled in-scene placed objects were not spawned, and pre-instantiated network prefab instances were marked as in-scene placed.
- **Fix:** Update to Netcode for GameObjects 2.13.2 or later, which lists the fixes for pull request #4093. The same change stops runtime-created NetworkObjects with a GlobalObjectIdHash of zero from spawning.
- **Self-check (runtime):** Start a session with some in-scene NetworkObjects disabled, enable them later, and check IsSpawned on the server and clients. Pass when: Each enabled object spawns on the server and on observing clients.
- **Micro-insights:** Synopsis: Netcode scene and spawn state must match across peers (syn_D07_unity_ngo_w52). API names were checked against Netcode for GameObjects changelog and develop-3.x.x source 76330f0 (3.3.1).
- **Linked challenges:** `pairs_with` `fm_unity_ngo_in_scene_objects_not_spawned_after_dontdestroyonload_in_awake`: Both leave in-scene NetworkObjects unspawned, for different reasons.
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-52-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/76330f01e5cf442329043fd35a52f380af1b5d58/com.unity.netcode.gameobjects/CHANGELOG.md)
- **Attribution:** Unity Netcode for GameObjects changelog and source (Unity Companion License); content paraphrased

### AnticipatedNetworkTransform ignores the In Local Space setting (`ch_ngo52_anticipated_transform_ignores_local_space`)
- **Platforms / Engine / Language:** pc, web, mobile | `unity_ngo` | csharp
- **Symptom:** An AnticipatedNetworkTransform configured to use local space behaves as if it used world space, so parented objects appear in the wrong place.
- **Root cause:** AnticipatedNetworkTransform did not respect the InLocalSpace flag.
- **Fix:** Update to Netcode for GameObjects 2.13.1 or later, which lists the fix for pull request #3995.
- **Self-check (runtime):** Parent an object with AnticipatedNetworkTransform and In Local Space enabled to a moving parent, move it locally, and compare its world position on the authority and on other peers. Pass when: All peers show the object at the same world position relative to its parent.
- **Micro-insights:** Synopsis: Netcode scene and spawn state must match across peers (syn_D07_unity_ngo_w52). API names were checked against Netcode for GameObjects changelog and develop-3.x.x source 76330f0 (3.3.1).
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-52-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/76330f01e5cf442329043fd35a52f380af1b5d58/com.unity.netcode.gameobjects/CHANGELOG.md)
- **Attribution:** Unity Netcode for GameObjects changelog and source (Unity Companion License); content paraphrased

### An empty predeclared GDevelop string variable becomes "0" (`ch_gdevelop52_empty_predeclared_string_variable_becomes_zero`)
- **Platforms / Engine / Language:** pc, web | `gdevelop` | visual_scripting
- **Symptom:** A string variable that is declared ahead of time and left empty reads as "0" in the debugger and in expressions, instead of an empty string.
- **Root cause:** The rule that gives empty number variables the value 0 was also applied to empty string variables.
- **Fix:** Use GDevelop 5.6.267 or later, which contains pull request #8473. After updating, check scenes that test whether a string variable is empty.
- **Self-check (runtime):** Declare a string variable, leave it empty, start a preview, and read its value in the debugger and through an expression. Pass when: The empty string variable reads as an empty string, not "0".
- **Micro-insights:** Synopsis: Empty GDevelop string variables must stay empty (syn_D07_gdevelop_w52). API names were checked against GDevelop source 7cbb3b0 (release 5.7.290).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/4ian/GDevelop/issues/7267)
- **Attribution:** GDevelop source, licensed MIT; content paraphrased

### A Roblox client reads an old position from an instance that streamed out (`ch_roblox52_streamed_out_property_reads_are_stale`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A client script measures distance to a part, but the result is wrong after the part streams out. Reading the property does not fail.
- **Root cause:** Once an instance streams out, its property updates are no longer replicated to that client. Reads such as BasePart.Position still succeed, but they return the last replicated value, which can be arbitrarily stale.
- **Fix:** Move distance checks and other position-sensitive logic to the server, which sees all instances. On the client, skip the check when the instance is no longer present, for example when Instance:FindFirstAncestorWhichIsA("Workspace") is false, or detect stream-out. If the part must always be available, put it in a Model whose ModelStreamingMode is Persistent, and use that sparingly because persistent models never stream out and keep using memory.
- **Self-check (runtime):** In a streaming-enabled place, walk away until a tracked part streams out, move that part on the server, and compare the client's cached position with the server position. Pass when: Client logic does not use a streamed-out instance's stale position for gameplay decisions.
- **Micro-insights:** Synopsis: Roblox streaming can leave clients with stale or client-only instances (syn_D07_roblox_w52). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Linked challenges:** `pairs_with` `ch_roblox52_client_only_clone_or_destroy_desyncs_streaming`: Both make client-side Roblox state disagree with the server when streaming is enabled.; `pairs_with` `ch_roblox_streamed_out_instance_loses_local_property_changes`: Both concern instances that are no longer streamed in on the client.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-52-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/workspace/streaming/techniques)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Cloning, destroying or reparenting a Roblox instance only on the client desynchronizes streaming (`ch_roblox52_client_only_clone_or_destroy_desyncs_streaming`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A client clones a server object into Workspace, or destroys or reparents a server-owned object locally. Later the copy stops receiving updates, or the destroyed object streams back in with its original state.
- **Root cause:** A client-only clone is no longer part of the server replication pipeline, so it does not receive property updates from the original server-owned instance. Destroying a server-owned object on the client removes it only locally, and it streams in again when eligible. Reparenting locally from ReplicatedStorage to Workspace can also make the instance eligible to stream out.
- **Fix:** Treat client-side desynchronization as an exception. Make changes that must persist on the server, and audit client scripts for local Clone, Destroy or reparent calls on server-owned instances.
- **Self-check (runtime):** On a client, clone, destroy and reparent server-owned instances locally, then move the player away and back so streaming runs, and compare the client world with the server. Pass when: Objects the player should see match the server after streaming, and no client-only copy is used as if it were replicated.
- **Micro-insights:** Synopsis: Roblox streaming can leave clients with stale or client-only instances (syn_D07_roblox_w52). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-52-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/workspace/streaming/techniques)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### An OpenXR stationary reference space moves or is unavailable (`ch_openxr52_stationary_reference_space_origin_changes`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** World-locked VR content shifts after tracking loss, or creating a stationary space fails, or the app assumes the origin is on the floor.
- **Root cause:** XR_EXT_stationary_reference_space provides a world-locked origin that is not changed by recenter or by the room boundary. The runtime may choose an origin unrelated to the user or the floor, and it can change the origin, which is reported through a generation id. If the system cannot remember the location, creating the space returns XR_ERROR_REFERENCE_SPACE_UNSUPPORTED.
- **Fix:** Enable the extension, check that xrEnumerateReferenceSpaces returns XR_REFERENCE_SPACE_TYPE_STATIONARY_EXT, and handle XR_ERROR_REFERENCE_SPACE_UNSUPPORTED with another space. Do not assume the stationary origin is at eye height, floor height, or a particular forward direction. Detect origin changes with the generation id and update placed content.
- **Self-check (runtime):** Create the stationary space, recenter, redefine the boundary, remove and replace the headset, and compare the generation id and the position of world-locked content. Pass when: World-locked content stays in place across recenter, or the app detects an origin change and updates content. Unsupported systems fall back without crashing.
- **Micro-insights:** Synopsis: OpenXR spaces and environment raycasts can report changed or invalid poses (syn_D07_vr_w52). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/ext/ext_stationary_reference_space.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### An OpenXR environment raycast fails to start or uses an invalid hit pose (`ch_openxr52_environment_raycast_requires_future_and_hit_status`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** Creating an instance with environment raycast fails, or the app places an object using a raycast pose that is not valid.
- **Root cause:** XR_META_environment_raycast requires XR_EXT_future. Without it, xrCreateInstance returns XR_ERROR_EXTENSION_DEPENDENCY_NOT_ENABLED. A completed raycast can report a status other than a successful hit, and some statuses leave the pose invalid.
- **Fix:** Enable XR_EXT_future together with XR_META_environment_raycast. Use the hit pose only when the status says the pose is valid. Do not use the pose for NO_HIT, HIT_POINT_OUTSIDE_OF_FOV or RAY_OCCLUDED. HIT_POINT_OCCLUDED still has a pose, but it may be inaccurate. HIT_INVALID_ORIENTATION has a position but not a usable orientation.
- **Self-check (runtime):** Create the instance once without XR_EXT_future and once with it, then raycast at surfaces that are visible, occluded and outside the camera field of view, and record the status before using the pose. Pass when: Instance creation succeeds only when the dependency is enabled, and the app ignores poses whose status marks them invalid.
- **Micro-insights:** Synopsis: OpenXR spaces and environment raycasts can report changed or invalid poses (syn_D07_vr_w52). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/meta/meta_environment_raycast.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

## Wave 54: Challenge Playbook & Micro-Insights

### Godot NavigationServer3D.map_get_closest_point_normal() returns a vector scaled by 2x triangle area (`ch_godot54_navserver3d_closest_point_normal_unnormalized`)
- **Platforms / Engine / Language:** pc, web, mobile | `godot` | gdscript, cpp
- **Symptom:** Aligning characters, slopes, or surface decals to NavigationServer3D.map_get_closest_point_normal() produces distorted transforms or NaN/overshoot scaling on large navmesh triangles.
- **Root cause:** nav_mesh_queries_3d.cpp returned the raw cross product of two triangle edges whose magnitude is 2 * triangle_area instead of a unit-length normal (1.0).
- **Fix:** Update to Godot 4.8-stable or later, which includes pull request #119022 returning plane_normalized. On older Godot builds, call .normalized() on the returned Vector3 before using it.
- **Trade-off:** Calling .normalized() defensively on older builds adds one sqrt per query and prevents transform blowups.
- **Self-check (runtime):** Query NavigationServer3D.map_get_closest_point_normal() on a navmesh with large (>10 m) triangles and check normal.length(). Pass when: Returned normal length is 1.0 within 1e-4 tolerance.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/119022)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot NavigationRegion3D debug gizmo colors do not update until the editor restarts (`ch_godot54_navregion3d_debug_color_stale_until_restart`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript, cpp
- **Symptom:** Changing NavigationRegion3D debug colors while iterating on multi-layer or multi-cost navmeshes in the Godot editor leaves the viewport showing stale colors until restarting the editor.
- **Root cause:** navigation_region_3d_gizmo_plugin.cpp did not refresh gizmo materials when debug color settings changed at edit time.
- **Fix:** Update to Godot 4.8-stable or later, which includes pull request #120939 updating NavigationRegion3D debug gizmo colors live without an editor restart.
- **Trade-off:** None; improves level-design iteration speed.
- **Self-check (runtime):** Change navigation debug colors in Project Settings while a NavigationRegion3D is visible in the 3D viewport. Pass when: Viewport navmesh gizmo colors update immediately without restarting Godot.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/120939)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot custom 3D builds with 2D disabled cannot use NavigationMesh (`ch_godot54_navmesh_unavailable_when_2d_module_disabled`)
- **Platforms / Engine / Language:** pc, web, mobile | `godot` | cpp, gdscript
- **Symptom:** Slimming a 3D Godot export template by compiling with the 2D module disabled causes NavigationMesh scenes and resources to fail to load.
- **Root cause:** scene/register_scene_types.cpp registered NavigationMesh behind a 2D-enabled guard even though NavigationMesh does not depend on the 2D module.
- **Fix:** Update to Godot 4.8-stable or later, which includes pull request #124266 registering NavigationMesh even when the 2D module is disabled.
- **Trade-off:** Allows 3D-only web/mobile builds to strip 2D code for smaller binaries without breaking 3D pathfinding.
- **Self-check (build):** Compile a 3D export template with disable_2d=yes and load a scene containing a NavigationRegion3D and NavigationMesh. Pass when: The NavigationMesh resource loads and pathfinding works with zero missing-class errors.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/124266)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot TileMapLayer editor throws errors when TileMapView visibility toggles (`ch_godot54_tilemaplayer_errors_on_tilemapview_visibility_change`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript, cpp
- **Symptom:** Toggling TileMapView visibility while editing TileMapLayer or TileSetAtlasSource triggers editor errors during level authoring.
- **Root cause:** tile_map_layer_editor.cpp and tile_set_atlas_source_editor.cpp did not guard against visibility state transitions on TileMapView.
- **Fix:** Fixed on Godot master by pull request #126375 (merged 2026-12-14, after 4.8-stable, targeting 4.9, unreleased). On 4.8-stable, avoid toggling TileMapView visibility mid-stroke and save scenes before switching docks.
- **Trade-off:** Track 4.9 / backport releases for the permanent editor fix.
- **Self-check (runtime):** Open a TileMapLayer in the editor, toggle TileMapView visibility repeatedly while selecting atlas tiles, and inspect the Output panel. Pass when: Zero editor errors are printed when toggling visibility.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/126375)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot TileMapLayer.changed signal is misassumed to fire on every individual cell edit (`ch_godot54_tilemaplayer_changed_signal_not_cell_edits`)
- **Platforms / Engine / Language:** pc, web, mobile | `godot` | gdscript
- **Symptom:** Procedural level scripts or minimap/navmesh rebuilders listening only to TileMapLayer.changed miss or misunderstand when cell updates actually take effect.
- **Root cause:** TileMapLayer documentation was ambiguous about when 'changed' emits versus when the virtual _update_cells() callback runs for modified tile coordinates.
- **Fix:** Follow the clarified Godot 4.8-stable documentation (pull request #123195): override _update_cells() (or explicitly trigger rebuilds after batch set_cell calls) when you need exact cell-level update hooks rather than relying loosely on changed.
- **Trade-off:** Overriding _update_cells() requires a small TileMapLayer subclass but gives exact modified cell coordinates.
- **Self-check (runtime):** Mutate cells procedurally via set_cell() on a TileMapLayer subclass implementing _update_cells() and log received coordinates. Pass when: _update_cells() receives the exact modified tile coordinates deterministically.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/123195)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Three.js MarchingCubes procedural meshes allocate excessive unindexed vertices and stall web frames (`ch_threejs54_marching_cubes_unindexed_geometry_bottleneck`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** Procedural metaball or voxel terrain built with older Three.js MarchingCubes hits severe CPU/GPU stalls and high vertex-buffer memory at moderate grid resolutions.
- **Root cause:** Older MarchingCubes emitted unindexed triangle soups with redundant vertices and suboptimal per-cell extraction.
- **Fix:** Update to Three.js r188 or later, which includes pull request #36082 rewriting MarchingCubes from scratch with indexed BufferGeometry (Uint16Array/Uint32Array) while preserving the same public API.
- **Trade-off:** Indexed buffers cut vertex count dramatically; ensure downstream custom shaders or wireframe tools support indexed BufferGeometry.
- **Self-check (runtime):** Generate a MarchingCubes surface at resolution >= 48 in Three.js r188 and inspect geometry.index and frame time. Pass when: geometry.index is non-null (Uint16Array or Uint32Array) and frame update time stays within budget.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/pull/36082), [2](https://github.com/mrdoob/three.js/commit/018d65df)
- **Attribution:** Three.js source and pull requests, licensed MIT; content paraphrased

### Phaser RTree spatial queries allocate a temporary bounding-box object for every leaf checked (`ch_phaser54_rtree_leaf_bbox_allocation_per_query`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** Large 2D worlds with many Arcade/world objects suffer GC pauses during RTree.search(), RTree.collides(), or bulk loading.
- **Root cause:** RTree leaf checks and distBBox called toBBox() on every leaf item, allocating a fresh bounding-box object per leaf visit.
- **Fix:** Update to Phaser v4.3.0 or later, which includes pull request #7418 eliminating per-item bbox allocations in RTree leaf checks and bulk-load calculations.
- **Trade-off:** None; drops GC pressure in spatial queries with identical query semantics.
- **Self-check (runtime):** Profile 1,000 RTree.search() queries per frame over 2,000 world bodies in Chrome DevTools Allocation Profiler. Pass when: RTree leaf checks show zero per-item temporary bbox allocations.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/pull/7418), [2](https://github.com/phaserjs/phaser/commit/8f419363)
- **Attribution:** Phaser source and pull requests, licensed MIT; content paraphrased

### Rojo syncback panics when a Roblox place contains instances with AssetContentMap properties (`ch_rojo54_syncback_panics_on_assetcontentmap_property`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau, rust
- **Symptom:** Running 'rojo syncback' to pull edited Studio world geometry or instances back into source control crashes with an unhandled variant panic.
- **Root cause:** hash_variant and variant_eq lacked a match arm for Roblox's AssetContentMap property variant.
- **Fix:** Update Rojo to v7.8.1 or later, which includes pull request #1388 handling AssetContentMap in hash_variant and variant_eq so syncback records changes cleanly.
- **Trade-off:** None; unblocks round-trip Studio-to-Git world editing for modern Roblox instances.
- **Self-check (build):** Run 'rojo syncback' on a .rbxl place containing an instance with an AssetContentMap property. Pass when: Syncback completes with exit code 0 and preserves the property diff.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/rojo-rbx/rojo/pull/1388)
- **Attribution:** Rojo source and pull requests, licensed MPL-2.0; content paraphrased

### Rojo live serve crashes in ChangeProcessor when a world folder is deleted before its child events arrive (`ch_rojo54_change_processor_crash_dir_removed_before_children`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau, rust
- **Symptom:** Deleting a level or module directory while 'rojo serve' is running crashes the Rojo server when the OS delivers the directory removal event before child file removals.
- **Root cause:** ChangeProcessor assumed child nodes were removed before or alongside their parent directory and crashed when encountering out-of-order OS watcher removal events.
- **Fix:** Update Rojo to v7.8.1 or later, which includes pull request #1381 fixing ChangeProcessor when a directory is removed before its children.
- **Trade-off:** Safe out-of-order directory teardown prevents live-sync crashes during branch switches and level refactors.
- **Self-check (runtime):** Run 'rojo serve' and recursively delete a nested level folder (rm -rf) or switch git branches. Pass when: Rojo stays running and cleanly removes the corresponding Roblox instances in Studio.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/rojo-rbx/rojo/pull/1381)
- **Attribution:** Rojo source and pull requests, licensed MPL-2.0; content paraphrased

## Wave 56: Challenge Playbook & Micro-Insights

Added by Wave 56 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### libGDX DelaunayTriangulator returns extra overlapping triangles for some point sets (`fm_libgdx56_delaunay_triangulator_overlapping_triangles_axis_aligned`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** Triangulating points that line up on an axis produces more triangles than expected and they overlap; shifting the same points slightly fixes it.
- **Root cause:** Floating-point orientation and in-circle tests gave inconsistent answers for near-degenerate, axis-aligned inputs (libgdx/libgdx issue #7487).
- **Fix:** Update to libGDX 1.14.2 or later, which includes pull request #7800: Shewchuk exact predicates and an infinite super-triangle.
- **Trade-off:** Exact predicates cost a little more computation than plain floating-point tests.
- **Self-check (runtime):** Triangulate the six points listed in issue #7487 and count the triangles and check for overlaps. Pass when: Exactly 4 non-overlapping triangles are produced, the same as for the shifted copy of the points.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/7487), [2](https://github.com/libgdx/libgdx/pull/7800)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### SpriteKit tile map tiles cannot have their own physics body or z position (`ch_spritekit56_tile_map_tiles_are_not_nodes`)
- **Platforms / Engine / Language:** mobile | `ios` | swift_objc
- **Symptom:** A developer tries to attach physics or change the layering of individual tiles in an SKTileMapNode and finds tiles are not nodes.
- **Root cause:** A tile map does not expose its tiles as nodes, so individual tiles cannot be given a different physics body or zPosition.
- **Fix:** Layer tile map nodes at different zPositions, and place invisible SKNodes with physics bodies on top of the tile map for collision.
- **Trade-off:** Invisible collision nodes must be kept in sync with the tile layout.
- **Self-check (runtime):** Build a tile map level and check that collisions and layering behave as designed. Pass when: The player collides with solid tiles and layers draw in the intended order.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://developer.apple.com/documentation/spritekit/sktilemapnode)
- **Attribution:** Apple developer documentation, (c) Apple Inc.; content paraphrased

## Wave 57: Challenge Playbook & Micro-Insights

Added by Wave 57 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### WebXR placement rays miss real-world meshes or fail when results are read later (`ch_webxr57_hit_test_default_planes_and_stale_pose`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** AR objects cannot be placed on non-planar surroundings, or placing an object throws InvalidStateError.
- **Root cause:** A WebXR hit test examines only plane entities unless entityTypes is specified. An XRHitTestResult pose can be read only while the frame that produced it is active.
- **Fix:** Request the hit-test feature and set entityTypes to the needed values among plane, point, and mesh. Read getPose() inside the same XR frame callback and copy the resulting position and orientation for later use.
- **Trade-off:** Supporting additional entity types can place objects on surfaces that are less flat.
- **Self-check (runtime):** Create an emulated mesh-only surface and test both default and mesh hit tests; also retrieve a result and defer getPose() until after the frame callback. Pass when: The mesh-enabled test finds the surface, the copied pose remains usable, and the game never reads an inactive result.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://immersive-web.github.io/hit-test/)
- **Attribution:** immersive-web/hit-test specification, licensed under the W3C Software and Document License; content paraphrased

### Roblox runtime boolean geometry disappears or snaps back to an old position (`ch_roblox57_boolean_result_placement_moving_parts`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** After a runtime union or subtraction, the new shape is invisible, overlaps the original, or appears where a moving part used to be.
- **Root cause:** Successful GeometryService operations leave the original parts intact and return new parts without a Parent. If the main part moved during the asynchronous calculation, the result still needs the current transform.
- **Fix:** Wrap the operation in pcall. On success, parent returned parts alongside the main part, copy the current main-part CFrame and Anchored state, then remove the original parts. Keep the originals if the operation fails.
- **Trade-off:** Replacing whole instances requires separately transferring any children that must survive.
- **Self-check (runtime):** Perform a subtraction on a stationary part and a moving part, and simulate a failed operation. Count visible parts and compare positions. Pass when: Successful operations leave only the resulting geometry at the main part final position; failed operations leave the original geometry unchanged.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-57-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/parts/solid-modeling)
- **Attribution:** Roblox Creator Docs prose, licensed CC BY 4.0; content paraphrased

### Roblox destructible or modified level geometry loses attachments and constraints (`ch_roblox57_boolean_preserve_constraints`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A wall, bridge, or prop stops moving correctly after a scripted boolean operation because its constraints disappeared.
- **Root cause:** Returned boolean geometry is a separate set of instances. Destroying the original parts without transferring their attachments and constraints removes those connections.
- **Fix:** Before destroying the originals, call GeometryService:CalculateConstraintsToPreserve() and apply its recommendations for attachments, constraints, NoCollisionConstraint, and WeldConstraint. Alternatively substitute the new geometry into the existing part with PartOperation:SubstituteGeometry() or MeshPart:ApplyMesh() when supported.
- **Trade-off:** Preserving connections adds processing and cannot retain constraints whose supporting geometry was removed.
- **Self-check (runtime):** Cut a test assembly containing an attachment constraint, a weld, and a no-collision constraint, then inspect the resulting connections and run physics. Pass when: Required connections remain valid and attached to surviving geometry, and the assembly stays stable.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-57-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/parts/solid-modeling)
- **Attribution:** Roblox Creator Docs prose, licensed CC BY 4.0; content paraphrased

### Complex Roblox boolean operations simplify the mesh or fail (`ch_roblox57_boolean_triangle_limit`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A combined procedural level piece loses detail, or a GeometryService operation returns an error.
- **Root cause:** Solid-modeling results with more than 20,000 triangles are simplified to 20,000 triangles. If simplification is impossible, often because thousands of components do not overlap, the operation errors.
- **Fix:** Split large generated geometry into smaller groups, combine nearby overlapping parts, and leave separate disconnected details as individual objects.
- **Trade-off:** Keeping separate objects increases instance and draw-call counts.
- **Self-check (runtime):** Run the generator on its densest expected inputs and record operation errors and triangle counts for every resulting part. Pass when: All operations succeed, each result stays within the triangle limit, and important silhouettes and openings remain intact.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-57-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/parts/solid-modeling)
- **Attribution:** Roblox Creator Docs prose, licensed CC BY 4.0; content paraphrased

### Client-side Roblox boolean changes do not appear for other players (`ch_roblox57_boolean_client_replication`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A hole cut into a level on one client is invisible to the server and other players, or the client operation fails.
- **Root cause:** GeometryService operations on a client are limited to objects created on that client, and client changes do not replicate to the server.
- **Fix:** Run authoritative level changes on the server. Use client-side operations only for local effects on client-created objects.
- **Trade-off:** Server-side computation consumes server resources and replicates new geometry to clients.
- **Self-check (runtime):** Perform one shared geometry change on the server and one local effect on a client with two connected clients. Pass when: Both clients and the server see the shared change, while the local effect remains only on the originating client.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-57-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/parts/solid-modeling)
- **Attribution:** Roblox Creator Docs prose, licensed CC BY 4.0; content paraphrased

### Roblox distant-view streaming retains or removes objects differently than expected (`ch_roblox57_frustum_streamout_persistence`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Objects that leave a distant camera view either retain memory or disappear soon after the player turns away.
- **Root cause:** For frustum-streamed instances, Opportunistic StreamOutBehavior retains objects outside all streaming areas for 1.5 seconds before removing them. LowMemory retains them until client memory runs low and they are outside the camera view.
- **Fix:** Choose Workspace.StreamOutBehavior deliberately, and make client scripts handle streamed-out instances by rediscovering them when they return. Do not assume every streamed instance remains available for the session.
- **Trade-off:** Retaining objects longer reduces repeated loading but uses more memory.
- **Self-check (runtime):** Enable frustum streaming, look at a distant object, turn away, and record whether the object remains on the client under each StreamOutBehavior. Pass when: The object follows the selected mode, and turning back restores the object without errors from stale client references.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-57-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/workspace/streaming/frustum)
- **Attribution:** Roblox Creator Docs prose, licensed CC BY 4.0; content paraphrased

### Roblox long-distance frustum streaming stops on low graphics or low frame rates (`ch_roblox57_frustum_low_graphics_disabled`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Distant landmarks are visible on a powerful computer but missing on a slower device even though frustum streaming is enabled.
- **Root cause:** Frustum streaming extends only to the lesser of the client draw distance and an engine maximum. If draw distance falls to or below the normal streaming target radius, the engine disables frustum streaming for that client.
- **Fix:** Keep critical navigation targets available through another route, such as a replication focus or an on-screen objective indicator, and reduce scene cost so slower devices sustain a longer draw distance. Enable scope streaming on the server during the equip animation to avoid the Automatic mode activation delay.
- **Trade-off:** Additional replication foci use bandwidth and memory.
- **Self-check (runtime):** Test distant navigation at high and low graphics quality, and equip a scoped weapon while both idle and moving. Pass when: Players can always locate essential objectives, and the server enables the required streaming mode before the scope view opens.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-57-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/workspace/streaming/frustum)
- **Attribution:** Roblox Creator Docs prose, licensed CC BY 4.0; content paraphrased

### OpenXR room-scale level setup treats missing play-area bounds as a zero-sized room (`ch_openxr57_stage_bounds_unavailable`)
- **Platforms / Engine / Language:** vr | `vr` | cpp
- **Symptom:** A VR level refuses to start room-scale gameplay or places the play area incorrectly on some headsets.
- **Root cause:** Not every runtime or reference space provides bounds. xrGetReferenceSpaceBoundsRect returns XR_SPACE_BOUNDS_UNAVAILABLE and zero dimensions when bounds are unavailable; available STAGE bounds are centered at the origin, with width along X and height along Z.
- **Fix:** Enumerate reference spaces before choosing STAGE. Check the bounds result explicitly, map XrExtent2Df.width to X and height to Z around the origin, and fall back to a seated or teleport-based layout when bounds are unavailable.
- **Trade-off:** A fallback layout may restrict physical walking.
- **Self-check (runtime):** Test a mock runtime with rectangular bounds and one without bounds. Pass when: The rectangular test creates a correctly oriented centered play area, and the unavailable test activates the fallback without dividing by zero.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/spaces.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### OpenXR recenter compensation uses an undefined previous pose (`ch_openxr57_recenter_unknown_previous_pose`)
- **Platforms / Engine / Language:** vr | `vr` | cpp
- **Symptom:** World-locked VR content jumps after the player recenters the headset.
- **Root cause:** XrEventDataReferenceSpaceChangePending describes only the natural origin change and excludes offsets supplied to xrCreateReferenceSpace. If poseValid is false, poseInPreviousSpace is undefined.
- **Fix:** When the XrEventDataReferenceSpaceChangePending event arrives, apply compensation at changeTime only when poseValid is true, accounting separately for application-defined reference-space offsets. If poseValid is false, discard the dependent world-locked placement or ask the player to recalibrate.
- **Trade-off:** Recalibration briefly interrupts play after an unknown origin change.
- **Self-check (runtime):** Inject reference-space change events with poseValid true and false, using both identity and offset reference spaces. Pass when: Valid changes preserve world placement at the specified time, and invalid changes trigger the recalibration path without reading undefined pose data.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/spaces.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### Game relies on public OpenStreetMap tile servers as if they were a free hosting service (`ch_osm57_game_runtime_tile_dependency`)
- **Platforms / Engine / Language:** web, vr, pc | `agnostic` | js_ts
- **Symptom:** A released game loads map tiles directly from OpenStreetMap community services and may lose access when usage grows.
- **Root cause:** The open-data license does not provide a free map API or map-tile service for third parties; the API, tile, and Nominatim services have separate usage policies.
- **Fix:** Build the game world from downloaded data during production, or use a tile provider or self-hosted service intended for the game. Follow the applicable usage policy for any import or geocoding requests.
- **Trade-off:** Prebuilding or hosting map data requires storage and update maintenance.
- **Self-check (runtime):** Run the game while recording network requests and flag requests to public OpenStreetMap API, tile, or Nominatim endpoints. Pass when: Normal gameplay uses the packaged world or the chosen provider, with no unplanned requests to community services.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://www.openstreetmap.org/copyright)
- **Attribution:** OpenStreetMap documentation, licensed CC BY-SA 2.0; content paraphrased

### Tiled object templates fail to save or lose properties in the game loader (`ch_tiled57_template_external_tileset_export`)
- **Platforms / Engine / Language:** web, pc, mobile | `agnostic` | none
- **Symptom:** A tile object cannot be saved as a Tiled template, or template-based objects load into the game without their inherited properties.
- **Root cause:** Template files cannot refer to embedded tilesets. Tiled template instances store references to template files, and some game loaders do not resolve those references.
- **Fix:** Store the tileset externally before creating a template from a tile object, and keep template files inside the Tiled project. If the game loader does not support templates, enable Detach templates in the export options.
- **Trade-off:** Detached exports duplicate inherited data and separate the shipped output from the editable templates.
- **Self-check (runtime):** Export a map containing template instances through the production pipeline and load the exported map with the game loader. Pass when: Every exported object has the expected tile, type, and resolved properties, including inherited template values.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://doc.mapeditor.org/en/stable/manual/using-templates/)
- **Attribution:** Tiled manual, copyright Tiled contributors; content paraphrased

### Tiled automapping uses legacy behavior because a rules map contains a regions layer (`ch_tiled57_automap_legacy_regions`)
- **Platforms / Engine / Language:** web, pc, mobile | `agnostic` | none
- **Symptom:** New Tiled automapping rules ignore expected inputs or produce unexpected level decoration.
- **Root cause:** Automapping changed significantly in Tiled 1.9. The presence of a regions layer enables the old automapping system.
- **Fix:** For new rules, remove regions layers and define rules using the post-1.9 system. Check that the map uses the intended rules file: a rules.txt beside a map overrides the project-wide automapping rules.
- **Trade-off:** Older hand-authored rules need review and conversion.
- **Self-check (runtime):** Scan all rule maps for legacy regions layers and run representative automapping fixtures through the same rules configuration used by the project. Pass when: New rule maps use the current system and produce the expected output at interior cells and map boundaries.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://doc.mapeditor.org/en/stable/manual/automapping/)
- **Attribution:** Tiled manual, copyright Tiled contributors; content paraphrased

### Tiled automapping drops or misdetects generated level objects (`ch_tiled57_automap_object_region`)
- **Platforms / Engine / Language:** web, pc, mobile | `agnostic` | none
- **Symptom:** An automapping rule creates tiles but omits some objects, or deletes more level objects than intended.
- **Root cause:** Automapping approximates object membership: it ignores object rotation, treats polygons and polylines as points at their positions, and checks point positions exclusively within cells. DeleteTiles also deletes overlapping objects.
- **Fix:** Add connected Ignore tiles to a tile output layer at the positions of output objects to make those objects part of the rule. Keep manually placed objects in a separate layer that automapping does not target.
- **Trade-off:** Additional helper tiles and layers make rule maps slightly more complex.
- **Self-check (runtime):** Run the rules on fixtures containing tile objects, points, polygons, and manually placed objects near the rule boundary, then compare object counts. Pass when: All intended generated objects appear and manually placed objects in the protected layer remain unchanged.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://doc.mapeditor.org/en/stable/manual/automapping/)
- **Attribution:** Tiled manual, copyright Tiled contributors; content paraphrased

### Tiled bucket fill stops early on an infinite map or conversion produces unexpected bounds (`ch_tiled57_infinite_map_bucket_fill`)
- **Platforms / Engine / Language:** web, pc, mobile | `agnostic` | none
- **Symptom:** Filling an infinite Tiled map covers only part of the desired area, or converting the map to fixed size gives a surprising map extent.
- **Root cause:** On infinite maps, bucket fill affects only the current bounds of the tile layer. Converting to a fixed-size map determines width and height from the bounds of all tile layers.
- **Fix:** Place boundary tiles to establish the desired extent before using bucket fill, or use a fixed-size map for a predefined level. Before converting, inspect every tile layer for stray distant tiles and verify the resulting dimensions.
- **Trade-off:** Infinite maps require the game loader to support chunked tile data.
- **Self-check (runtime):** Create an infinite map with a small tile region, fill it, expand its bounds, and fill again; then convert a copy to fixed size. Pass when: The filled region matches the layer bounds, and the converted map dimensions match the intended extent without stray tiles.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://doc.mapeditor.org/en/stable/manual/using-infinite-maps/)
- **Attribution:** Tiled manual, copyright Tiled contributors; content paraphrased

### Procedural map generator misidentifies peninsulas as bays (`ch_procgen57_detect_bays_coastline_sinuosity`)
- **Platforms / Engine / Language:** web, pc, roblox | `agnostic` | none
- **Symptom:** A generated world places harbors or water features on land, or misses natural bays.
- **Root cause:** A large ratio between coastline distance and straight-line distance occurs for both inward bays and outward peninsulas.
- **Fix:** Compare coastline length divided by straight-line distance for pairs of coastal points, cap the straight-line distance, and combine this with the area enclosed between the coastline and the connecting line. Keep candidates whose interior is water; among overlapping mouth candidates, prefer a smaller mouth width.
- **Trade-off:** A simple midpoint water test can fail on irregular coastlines, so additional interior samples may be needed.
- **Self-check (runtime):** Run detection on synthetic maps containing a narrow bay, a wide bay, a peninsula, and a straight coast. Pass when: The two bays are detected and the peninsula and straight coast are not labeled as bays.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://gamedev.stackexchange.com/q/169723), [2](https://gamedev.stackexchange.com/a/169737)
- **Attribution:** Game Development Stack Exchange question 169723 and answer 169737, licensed CC BY-SA 4.0; content paraphrased

### Procedural road mesh has uneven segments or the wrong width (`ch_procgen57_2d_road_spline_world_unit_sampling`)
- **Platforms / Engine / Language:** web, vr, roblox, pc | `agnostic` | unknown
- **Symptom:** A road or track generated along a spline bunches vertices in some curves and stretches them elsewhere, or is twice as wide as intended.
- **Root cause:** Equal increments of the spline parameter do not generally represent equal distances. Offsetting both edges by a thickness value makes the full road twice that thickness.
- **Fix:** Express the sampling step in world units and advance the parameter approximately by step divided by the derivative length. Normalize the derivative, rotate it 90 degrees for a 2D road, and offset each side by half the desired road width; append the final endpoint to complete the mesh.
- **Trade-off:** Derivative-based stepping is approximate and must handle points where the derivative is zero.
- **Self-check (runtime):** Generate roads from splines with unevenly spaced control points and measure distances between successive segment centers and distances between opposite edges. Pass when: Segment spacing remains near the requested world-unit step, the endpoint is present, and road width matches the requested width.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-57-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-57-troubleshooting)
- **Sources:** [1](https://gamedev.stackexchange.com/q/75182), [2](https://gamedev.stackexchange.com/a/75205)
- **Attribution:** Game Development Stack Exchange question 75182 and answer 75205, licensed CC BY-SA 3.0; content paraphrased
