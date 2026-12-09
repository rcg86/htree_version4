"""dump_spine_info -spine <spine> -output <file> [-overwrite] [-with_driver_path]: write a built
spine, as it is now (hand fixes included), to a Tcl file. Sourced into a
session with the same tech, LEF and DEF read, the file gives the spine back
(load_spine_info).

    dump_spine_info -spine [get_db spine mgt_clk_hor1] -output mgt_clk_hor1.tcl
    source mgt_clk_hor1.tcl

The file is one command, load_spine_info -version 1 -spine <name> -data {...},
with one JSON object per line: every row the spine owns, as copy_obj copies it
(Database.spine_rows: the spine, its instances, their straps, strap stretches,
pin wires, connect_pin rows and the pin routing spec route_pin routed each
instance with (.pin_spec), its members, stubs and nets, the route rules
and route status of its nets and stubs, and every wire of its nets and stubs:
wires, shields, crossing boxes, stub wires, pg pieces, auto vias). Also what
is needed to read them back: the spine spec it was built from (its YAML text),
the named pin routing specs (read_pin_spec) of its instances,
the route rules its nets use, the via assignments of the nets of its shapes
(its nets, the power nets of its pin routes and shields) and the one for every
net, the via definitions insert_vias generated that they use, and the
track assignments of the layers of its wires (checked on load). The vias are
not written: they are derived from the wires, as after read_db.

-with_driver_path: also the buffers that drive the spine from outside it
(connect_spine's forward buffer, add_buffer_on_net's buffers), followed back
from the spine's cells through instances of no spine to the first one after
another spine or a port, with everything of theirs the spine's cells have,
and the nets between them with their wires. The input of that first buffer
is left open: on no net, its pin routes on SIGNAL, no wire of the other
spine's net. Connect it after loading (connect_pin, connect_spine, route_net).
"""

import datetime
import json
import os

from core.messages import HtreeError, info
from core.options import parse_options

NAME = "dump_spine_info"
SUMMARY = "Write a built spine (cells, pin routes, routing) to a Tcl file load_spine_info reads"
# Options and their kind (value | flag), also used by <tab> completion.
OPTIONS = {"-spine": "value", "-output": "value", "-overwrite": "flag",
           "-with_driver_path": "flag"}

USAGE = 1
NO_SPINE = 330
EXISTS = 331
NOT_QUOTABLE = 332
VERSION = 1


def run(session, argv):
    opts, _ = parse_options(NAME, argv, OPTIONS)
    usage = "Usage: dump_spine_info -spine <spine> -output <file> [-overwrite] " \
            "[-with_driver_path]"
    if "-spine" not in opts or "-output" not in opts:
        raise HtreeError(USAGE, f"dump_spine_info: -spine and -output are required. {usage}")
    db = session.db
    words = session.split_list(opts["-spine"])
    names = [w[len("spine:"):] if w.startswith("spine:") else w for w in words]
    if len(names) != 1 or names[0] not in db.spine_names():
        what = "one spine" if len(names) != 1 else f"no spine '{names[0]}'"
        raise HtreeError(NO_SPINE, f"dump_spine_info: -spine takes {what} (get_db spines: "
                         f"{' '.join(db.spine_names()) or 'none'})")
    name, path = names[0], opts["-output"]
    if os.path.exists(path) and not opts["-overwrite"]:
        raise HtreeError(EXISTS, f"dump_spine_info: '{path}' exists; use -overwrite to "
                         f"replace it")
    path_ = db.driver_path(name) if opts["-with_driver_path"] else None
    found = tables(db, name, path_)
    lines = [json.dumps({"table": t, **r}) for t, rows in found for r in rows]
    data = "\n".join(lines)
    bad = _unquotable(data)
    if bad:
        raise HtreeError(NOT_QUOTABLE, f"dump_spine_info: {bad}: the data cannot be put in "
                         f"Tcl braces as it is; nothing written")
    design = db.design_row()["name"] if db.has_design() else "(no design)"
    when = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    text = (f"# dump_spine_info: spine {name} of design {design}, {when}\n"
            f"# Source it after read_tech, read_lef and read_def of that design.\n"
            f"load_spine_info -version {VERSION} -spine {name} -data {{\n{data}\n}}\n")
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        f.write(text)
    os.replace(tmp, path)
    counts = {t: len(rows) for t, rows in found}
    info(f"dump_spine_info: spine {name} written to '{path}': {counts['inst']} instance(s), "
         f"{counts['spine_net']} net(s), {counts['strap']} strap(s), {counts['pin_wire']} pin "
         f"wire(s), {counts['net_wire']} routed shape(s), {counts['pin_spec']} instance pin "
         f"spec(s), spec {db.spine_row(name)['spec']}",
         session.out)
    if path_ is not None:
        insts, nets, opens = path_
        if not insts:
            info(f"dump_spine_info: -with_driver_path: no instance of no spine drives spine "
                 f"{name}; only the spine written", session.out)
        else:
            info(f"  driver path: {len(insts)} instance(s) {' '.join(insts)}; {len(nets)} "
                 f"net(s) {' '.join(nets)}", session.out)
            for inst, pin, net in opens:
                info(f"  left open: {inst}/{pin} (on {net} here; on no net in the file, its "
                     f"pin routes on SIGNAL)", session.out)
            _warn_other_loads(db, name, insts, nets, session.out)
    return path


def _warn_other_loads(db, name, insts, nets, out):
    """Say which loads of the path's nets the file does not hold (another
    spine's cells, other instances): they are not connected after loading."""
    from core import netlist
    held = set(insts) | {m["inst"] for m in db.spine_members(db.spine_row(name)["id"])}
    others = sorted({f"{i}/{p}" for n in nets for i, p in netlist.by_net(db).get(n, [])
                     if i not in held})
    if others:
        info(f"  not in the file, loads of those nets: {' '.join(others[:10])}"
             + (f" and {len(others) - 10} more" if len(others) > 10 else ""), out)


def tables(db, name, driver_path=None):
    """[(table, [row dict])] of the dump: Database.spine_rows (with the
    driver path given, Database.driver_path), then the spec, route rules,
    via assignments, generated via definitions and track assignments needed
    to read them back."""
    rows = db.spine_rows(name, driver_path)
    found = list(rows.items())
    spine = rows["spine"][0]
    spec = db.spine_spec_row(spine["spec"]) if spine["spec"] else None
    found.append(("spine_spec", [{"name": spec["name"], "file": spec["file"],
                                  "yaml_text": spec["yaml_text"]}] if spec else []))
    # the named pin routing specs (read_pin_spec) its instances were routed with
    named = sorted({p["file"] for p in rows["pin_spec"]
                    if p["file"] and db.pin_spec_def(p["file"]) is not None})
    found.append(("pin_spec_def", [{"name": n, "spec": db.pin_spec_def(n)[0],
                                    "file": db.pin_spec_def(n)[1]} for n in named]))
    ex = db.conn.execute
    rules = sorted({r["rule"] for r in rows["net_route_rule"]})
    found.append(("route_rule", [
        {k: r[k] for k in r.keys() if k != "id"}
        for rule in rules for r in ex("SELECT * FROM route_rule WHERE name = ? ORDER BY id",
                                      (rule,)).fetchall()]))
    # the nets of its shapes: its nets, the power nets of its pin routes and shields
    nets = {r["name"] for r in rows["spine_net"] + rows["driver_path_net"]} | {""} | \
        {r["net"] for t in ("strap", "pin_wire") for r in rows[t]} | \
        {r["shield_net"] for r in rows["net_wire"] if r["shield_net"]}
    assigned = [{k: r[k] for k in r.keys() if k != "id"} for r in ex(
        "SELECT * FROM via_assignment ORDER BY id").fetchall() if r["net"] in nets]
    found.append(("via_assignment", assigned))
    # a stack of layers (insert_vias D12 to H2) names one definition per layer pair
    used = {d for w in rows["net_wire"] for d in (w["via_def"] or "").split()} | \
        {d for a in assigned for d in a["via_def"].split()}
    defs, shapes = [], []
    for name_ in sorted(used):
        d = db.via_def_row(name_)
        if d is None or d["source"] != "gen":
            continue                     # the tech's: read_tech gives it
        defs.append({k: d[k] for k in d.keys() if k != "id"})
        shapes += [{"via_def": name_, **{k: s[k] for k in s.keys()
                                         if k not in ("id", "via_def_id")}}
                   for s in ex("SELECT * FROM via_def_shape WHERE via_def_id = ? ORDER BY seq",
                               (d["id"],)).fetchall()]
    found += [("via_def", defs), ("via_def_shape", shapes)]
    layers = {w["layer"] for w in rows["net_wire"]} | {s["layer"] for s in rows["strap"]}
    found.append(("track_assignment", [
        {k: r[k] for k in r.keys() if k != "id"}
        for r in ex("SELECT * FROM track_assignment ORDER BY layer").fetchall()
        if r["layer"] in layers]))
    return found


def _unquotable(data):
    """Why data cannot go verbatim between Tcl braces, or None: braces that
    do not balance, a backslash before a brace or at a line end."""
    depth = 0
    for k, c in enumerate(data):
        if c == "\\" and k + 1 < len(data) and data[k + 1] in "{}\n":
            return f"a backslash before '{data[k + 1]!r}' at character {k}"
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth < 0:
                return f"an unbalanced '}}' at character {k}"
    return f"{depth} unbalanced '{{'" if depth else None
