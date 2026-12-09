# route_global Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A global route per signal net (centerline segments on signal tracks, no vias), drawn as thick lines, movable by hand while staying connected, and used by route_net as a soft (cost) guide.

**Architecture:** New tables `global_route` / `global_route_net` (schema 28) hold the segments and the rule; core/global_route.py holds the geometry (tree edges to segments, guide nodes, connected moves). route_global reuses route_net's terminals and `_search` through a new `route_net.plan()` split out of `route()`. route_net's `_lee` gets an optional guide cost.

**Tech Stack:** Python 3, sqlite3, Tcl via tkinter (Session), PySide6 GUI, pytest.

**Spec:** docs/superpowers/specs/2026-11-25-route-global-design.md

## Global Constraints

- `route_global -net <nets> -rule <rule>`, no other option.
- A net with route_net wires (net_wire kind wire or cross of its own name) is skipped: warning "routing exists". Straps, pin wires, extensions, stub wires do not count.
- Global segments only on signal ('-') tracks (`route_net._signal_tracks`).
- route_global writes nothing but global_route / global_route_net rows.
- `route_net -guide_weight <w>`, default 10, >= 1; 1 = guide off.
- Moving a global segment keeps the line connected (corners, T branches stretch; a terminal end gets a jog segment).
- `delete_route -global -nets <nets>` (`-net` accepted too) removes global routes only.
- Message numbers HT4-340 and up.
- Every command: NAME/SUMMARY/OPTIONS/run + docs/man/<name>.md.

## Review Focus

1. A global segment stepped with Shift+arrow lands on a power track: must go to the next '-' track. Test in Task 4.
2. A T-branch joined mid-span is left hanging after a move. Test in Task 4.
3. check_drc / write_def / vias see global segments (they must not). Test in Task 2.
4. route_net fails a net with a guide that it routes without one (guide must be soft). Test in Task 3.
5. A cell moved alone: the re-made global line ends at the cell's new pin, not its old strap. Test in Task 5.

---

### Task 1: Storage

**Files:** Modify `core/db.py`. Test: `tests/test_route_global.py`.

**Interfaces (produces):**
- `GLOBAL_SCHEMA`: `global_route(id, net, seq, layer, x1, y1, x2, y2)` (centerline, x1<=x2, y1<=y2), `global_route_net(net PRIMARY KEY, rule)`; SCHEMA_VERSION 28; read of a 20..27 file adds the tables.
- `Database.global_route_rows(net=None) -> [Row]` ordered by net, seq; `global_route_row(net, seq)`; `global_route_rule(net) -> str|None`; `global_route_nets() -> [str]`.
- `Database.set_global_route(net, rule, segs) -> int` (segs `[(layer, x1, y1, x2, y2)]`, seq 1..n; replaces; returns old count).
- `Database.replace_global_segments(net, segs)` (keeps the rule).
- `Database.delete_global_route(net) -> int`.
- move_spine shifts its nets' global rows; spine_rows / insert_spine_rows carry `global_route`, `global_route_net` (renamed by net_map, shifted); rename_net renames them.

- [ ] Test `test_global_route_rows_round_trip` (set, rows, write_db/read_db, delete), `test_spine_move_and_copy_carry_global_routes`.
- [ ] Implement; run; full suite.

### Task 2: route_global command

**Files:** Create `core/global_route.py`, `core/commands/route_global.py`, `docs/man/route_global.md`. Modify `core/commands/route_net.py` (split `plan()` out of `route()`, `_pin_terminal()` out of `_terminal()`).

**Interfaces:**
- `route_net.plan(db, grid, spine, row, via_weight, out, pre, guide=None, guide_weight=1.0) -> (terms, lee, shapes)` or `(terms, None, shapes)` when stopped; `route()` uses it, behaviour unchanged.
- `global_route.segments(edges, xs, ys, h, v) -> [(layer, x1, y1, x2, y2)]`: tree edges of one layer merged per track; layer-change edges dropped.
- `global_route.routed(db, net) -> bool` (own wire/cross rows).
- route_global: terminals as route_net with pre from `_extend_pin_routes` (not stored); a strap/side terminal whose pin route no longer touches its instance (cell moved alone) becomes a pin terminal at the pin. Obstacles: `_obstacles` (real shapes, other nets). Stores segments + rule. Report per net: `N segment(s), L um` + unreached as route_net.

- [ ] Tests: `test_route_global_stores_segments_on_signal_tracks` (every segment centerline on a '-' track, both layers, connected tree, no net_wire rows, no vias, check_drc unchanged), `test_route_global_skips_routed_nets` (warning text "routing exists"), `test_route_global_only_two_options` (unknown option error), `test_route_global_again_replaces`.
- [ ] Implement; run; full suite.

### Task 3: route_net follows the guide

**Files:** Modify `core/commands/route_net.py`, `docs/man/route_net.md`.

**Interfaces:** `global_route.guide_nodes(db, net, xs, ys, h, v) -> set[node]` (nodes on a segment: horizontal segments -> H nodes, vertical -> V). `_lee(..., guide=None, guide_weight=1.0)`: a step along a track costs length × guide_weight unless both nodes are in guide. route_net option `-guide_weight` (default 10, >= 1). Report: `on the global route L of T um; left it at {x y} ...`.

- [ ] Tests: `test_route_net_follows_a_moved_global_route` (global route, segment moved 2 tracks, route_net wire on that track), `test_guide_is_soft` (guide through a blockage: still routed), `test_guide_weight_1_ignores_it`, `test_guide_weight_errors`.
- [ ] Implement; run; full suite.

### Task 4: Moving global segments

**Files:** Modify `core/global_route.py`, `core/commands/move_wire.py`, `docs/man/move_wire.md`.

**Interfaces:** `global_route.move(db, net, seq, axis_delta) -> (new segs, text)`: the segment shifted across its length; every other segment of the net with an end on the old line (corner or T) has that end moved onto the new line; every terminal point on the old segment that is not on another segment gets a jog segment from it to the new line; zero-length segments dropped; then segments merged. `global_route.next_track(db, row, direction) -> delta | None` (next '-' track of its layer). move_wire: `global_route:<net>/<seq>` handles go this way (-next_track and -delta; a -delta across the length snapped to the nearest signal track, along it ignored); mixing with real wires is an error; `db.redrawn` gets the old and new handles of the net.

- [ ] Tests: `test_next_track_skips_power_tracks` (with an assignment pattern), `test_move_keeps_corner_and_branch_connected`, `test_move_adds_jog_at_terminal`, `test_delta_snaps_to_signal_track`, `test_undo_by_delta_back`.
- [ ] Implement; run; full suite.

### Task 5: Delete, cell moves, split nets

**Files:** Modify `core/commands/delete_route.py`, `core/commands/delete_wire.py`, `core/commands/move_obj.py`, `core/commands/legalize_placement.py`, `core/commands/add_buffer_on_net.py`, `core/commands/connect_pin.py`, their man pages.

**Interfaces:** `delete_route -global -nets|-net`. delete_wire on global handles: removes those segments (undo puts them back). `global_route.reroute(session, insts, out)`: nets of insts with a global route and no real routing routed again with their kept rule, old route as guide; called by move_obj and legalize_placement after moving. A net split by add_buffer_on_net / connect_pin: global route deleted, note.

- [ ] Tests: `test_delete_route_global`, `test_delete_wire_global_and_undo`, `test_move_obj_reconnects_global_route` (line ends at the cell's new pin), `test_buffer_drops_global_route`.
- [ ] Implement; run; full suite.

### Task 6: get_db and GUI

**Files:** Modify `core/objects.py`, `core/commands/get_db.py`, `core/gui/layout_data.py`, `core/gui/canvas.py`, `core/gui/main_window.py`. Test: `tests/test_route_global.py` (offscreen, as tests/test_gui.py).

**Interfaces:** handle `global_route:<net>/<seq>`, attrs obj_type name net layer rect points length; net / spine_net attr `global_routes`; `get_db global_routes`. Layout `global_routes: [Strap]` (rect = centerline ± rule width/2, `thick=True`). Canvas draws them unfilled with a cosmetic 4 px pen in the layer colour, z 8, shown with Objects "Global route" checkbox and the layer box; selectable, Move tool drag (snap to signal tracks of its layer), Shift+arrow, Delete; redraw via db.redrawn.

- [ ] Tests: `test_get_db_global_routes`, `test_gui_draws_global_routes`.
- [ ] Implement; run full suite; man pages; real-design check on a copy of runs/test2.db.
