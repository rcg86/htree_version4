# dump_spine_info / load_spine_info: a spine saved to a file and sourced back

## Why

The user builds the first spine, corrects it by hand (placement, tracks,
routes), and copies it with copy_obj. To redo the copies today the first
spine has to be rebuilt and corrected again. A file holding the corrected
spine, sourced into a new session, gives it back exactly, so copy_obj can
run from it.

## Goals

- `dump_spine_info -spine <spine> -output <file> [-overwrite]` writes one
  Tcl file.
- `source <file>` in a session with the same tech, LEF and DEF read gives
  the spine back as dumped: get_db, check_drc, write_def, copy_obj and the
  route commands see it as they saw the original.
- Hand corrections survive: every shape is stored, nothing is re-derived
  by routing.

## Non-goals

- Not a spec: the file is not editable intent and does not rebuild at
  another -location (copy_obj does the moving).
- No renaming on load (copy_obj -name does that after).
- Not the design outside the spine: connect_spine link buffers, port nets,
  the power grid (insert_pg_grid), other spines.

## Anti-goals

- A load that silently differs from the dump (a shape dropped, a name
  changed, a via different) is a failure even if it routes.
- A load that half-writes the db on an error.

## Approaches (picked: A)

- **A, picked.** The dump file calls a new loader with every row the spine
  owns; the loader writes them back unchanged. Exact, keeps hand fixes.
- B. A replay of create_spine, set_db and route_* commands: no command
  recreates a given wire, and routing again gives a new route, not the
  corrected one. Rejected.
- C. write_db / read_db: the whole session, cannot add one spine to a
  session holding other work. Rejected.

## Design

**One definition of "what a spine owns".** db.copy_spine is split into
`spine_rows(name)` (collect) and `insert_spine_rows(rows, inst_map, net_map,
dx, dy)` (write, atomic). copy_obj = collect + insert with its renames and
shift (behaviour unchanged, its tests must pass as they are); load = insert
with identity maps and no shift. The rows are those copy_spine copies
today: spine (with root_net), spine_member, spine_stub, spine_net, inst,
strap, strap_stretch, pin_wire, connection (connect_pin rows of its
instances), net_route_rule, net_route_status, net_wire (wires, shields,
crossing boxes, stub wires, pg:<inst> pieces, auto vias).

**Also in the dump, needed to read the rows back:**
- the spine spec the spine was built from (its YAML text): read on load
  when no spec of that name is loaded; when one is and its text differs,
  the loaded one is kept and a warning says so;
- the route rules its nets use (create_route_rule values): made on load
  when missing; an error when a rule of that name differs;
- the via_assignment rows of its nets, and the generated via definitions
  (insert_vias VIARULE arrays) its wires' vias use;
- the track assignments of the layers its wires are on: checked on load,
  a warning when they differ (the wires are written anyway).
The via table itself is derived from the wires, as after read_db.

**The file.** Tcl, readable, one row per line:

    # dump_spine_info: spine mgt_clk_hor1 from test2.db, 2026-11-25 08:30
    # needs: read_tech, read_lef, read_def of the design it came from
    load_spine_info -version 1 -spine mgt_clk_hor1 -data {
    {"table": "spine", "name": "mgt_clk_hor1", ...}
    {"table": "inst", "name": "mgt_clk_hor1_L1_inv1", "x": 2708.46, ...}
    ...
    }

Each line a JSON object. dump refuses data with a backslash or an
unbalanced brace (cannot happen with the names the tools make; checked so
the brace quoting never breaks). load_spine_info is a command of its own
(also usable by hand), documented with a man page.

**Load checks, all before anything is written (then one transaction):**
tech read and every layer of the rows in it; every ref_cell in the
library; the spine name, instance names, net names (spine nets, root net
when it has pins already, stub owners) free, else an error listing them
(copy_obj or rename_obj to make room); file version known. After writing:
the counts, as copy_obj prints them, and the same site / boundary /
overlap checks copy_obj runs.

## Left to the builder

Exact JSON keys (column names), message numbers (next free HT4 numbers),
how the spec text is stored if spine_spec does not keep it (yaml_text),
tests: dump -> fresh session -> source -> every table's rows for the
spine equal (ids aside), check_drc counts equal, copy_obj from the loaded
spine equal to copy_obj from the original; errors leave the db unchanged.
