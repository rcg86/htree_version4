# dump_spine_info / load_spine_info Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Save one built spine (hand fixes included) to a Tcl file that, sourced into a session with the same tech/LEF/DEF, gives the spine back exactly.

**Architecture:** db.copy_spine is split into `spine_rows` (collect) and `insert_spine_rows` (write, atomic); copy_obj, dump_spine_info and load_spine_info all use them, so "what a spine owns" has one definition. The dump file is `load_spine_info -version 1 -spine <name> -data {...}` with one JSON object per line.

**Tech Stack:** Python 3, sqlite3 (core/db.py), Tcl via tkinter (Session), pytest.

**Spec:** docs/superpowers/specs/2026-11-25-dump-spine-info-design.md

## Global Constraints

- Commands: `dump_spine_info -spine <spine> -output <file> [-overwrite]`, `load_spine_info -version 1 -spine <name> -data {<json lines>}`.
- File version 1; an unknown version is an error.
- Load is all-or-nothing: every check before any write, then one transaction.
- copy_obj behaviour and its tests unchanged.
- Message numbers: next free HT4 numbers (grep `= [0-9]+$` in core/commands for the highest).
- Each command: module in core/commands (NAME, SUMMARY, OPTIONS, run) + docs/man/<name>.md.

## Review Focus

1. Root net: a loaded spine keeps its dumped root_net and its root's pin routes on it (copy_obj renames them; load must not). Test in Task 3.
2. Names taken in the target session (spine, inst, net, stub owner): error listing them, db unchanged. Test in Task 3.
3. A spec of the same name already loaded with different text: kept, warning. Test in Task 3.
4. A route rule of the same name with other values: error, db unchanged. Test in Task 3.
5. Vias: derived vias after load equal the original's (same count, defs, positions), including generated VIARULE defs. Test in Task 3.

---

### Task 1: Split db.copy_spine

**Files:**
- Modify: `core/db.py` (copy_spine)
- Test: `tests/test_copy_obj.py` (existing, unchanged), `tests/test_spine_info.py` (new)

**Interfaces:**
- Produces: `Database.spine_rows(name) -> dict[str, list[dict]]` — keys `spine, inst, strap, strap_stretch, pin_wire, connection, spine_member, spine_stub, spine_net, net_route_rule, net_route_status, net_wire`; rows as dicts without `id`/`spine_id`; the same rows copy_spine copies today (spine includes root_net).
- Produces: `Database.insert_spine_rows(rows, new, inst_map, net_map, dx, dy, keep_root=False, port_drivers=False) -> tuple(straps, pin_wires, net_wires, stretches)` — writes them atomically with copy_spine's renaming and shift; keep_root writes spine.root_net as given; port_drivers keeps connection rows whose driver is the instance itself.
- `copy_spine(...)` becomes `insert_spine_rows(spine_rows(name), new, ...)`.

- [ ] Step 1: test `test_spine_rows_holds_what_copy_obj_copies` (routed fixture of test_copy_obj): every key present; inst rows == spine members; net_wire owners all map (net, `<net>_stub`, `pg:<inst>`, `auto_via:`).
- [ ] Step 2: run, FAIL (no spine_rows).
- [ ] Step 3: implement the split.
- [ ] Step 4: run tests/test_spine_info.py and tests/test_copy_obj.py: PASS.

### Task 2: dump_spine_info

**Files:**
- Create: `core/commands/dump_spine_info.py`, `docs/man/dump_spine_info.md`
- Test: `tests/test_spine_info.py`

**Interfaces:**
- Consumes: `spine_rows`.
- Produces: file text: header comments, `load_spine_info -version 1 -spine <name> -data {`, one line per row `{"table": <t>, ...columns}`, `}`. Extra tables: `spine_spec` ({"name","yaml_text","file"}), `route_rule` (rows of the rules its nets use), `via_assignment` (rows for its nets), `via_def` + `via_def_shape` (source gen, used by its wires: net_wire.via_def and via_assignment), `track_assignment` (layers of its wires).

- [ ] Step 1: tests `test_dump_writes_one_load_command`, `test_dump_refuses_an_existing_file_without_overwrite`, `test_dump_errors` (no such spine; -output missing).
- [ ] Step 2: FAIL.
- [ ] Step 3: implement; refuse data containing `\` or unbalanced braces (error).
- [ ] Step 4: PASS.

### Task 3: load_spine_info (round trip)

**Files:**
- Create: `core/commands/load_spine_info.py`, `docs/man/load_spine_info.md`
- Test: `tests/test_spine_info.py`

**Interfaces:**
- Consumes: `insert_spine_rows(..., keep_root=True, port_drivers=True)`, identity maps, dx = dy = 0.
- Checks before writing: version 1; tech read, every layer used known; every ref_cell in the library; names free (spine, inst, spine nets, root net if it has pins, stub owners); route rules equal or absent. Then: spec (read from yaml_text when absent; warn and keep when text differs), route rules made when absent, via defs added when absent, via assignments, track assignment check (warn on difference), rows inserted; db.via_stamp = None, db.netlist = None; counts; copy_obj's _check_sites / _check_routes / move_obj._check_place.

- [ ] Step 1: tests: `test_dump_then_source_gives_the_spine_back` (fresh tech_session + same LEF/DEF; every spine_rows table equal; vias equal; check_drc lines equal; get_db spine .root_net equal), `test_copy_obj_from_a_loaded_spine`, `test_load_refuses_taken_names_and_changes_nothing`, `test_load_keeps_a_loaded_spec_that_differs`, `test_load_refuses_a_different_route_rule`, `test_load_unknown_version`.
- [ ] Step 2: FAIL.
- [ ] Step 3: implement.
- [ ] Step 4: PASS; full suite PASS.
- [ ] Step 5: replay on a copy of runs/test2.db: dump mgt_clk_hor1, fresh session with run.tcl's read_* lines, source, compare check_drc and row counts.
