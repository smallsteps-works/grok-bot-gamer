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

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_genre_stack`, `qr_visual_polish` (Triggers A & B).
- **Detailed References:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md) · [ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md)
