"""load_spine_info -version 1 -spine <name> -data {...}: put back a spine
dump_spine_info wrote. The command is the content of the dump file; source
the file:

    source mgt_clk_hor1.tcl

Read tech, LEF and DEF of the design first. Everything is checked before
anything is written, and an error leaves the database as it was:
  - the file version is known, and -spine names the spine in the data;
  - the tech is read and has every layer of the shapes, the library has
    every ref_cell;
  - the spine name, the instance names, the spine net names and the owners
    of the wires are free (rename_obj, or copy_obj to another name, makes
    room);
  - a route rule of the same name as one in the data has the same layers,
    widths and spacings.
Then the spine spec is read from its YAML text when no spec of its name is
loaded (one that is loaded and differs is kept, with a warning), the route
rules, named pin routing specs (read_pin_spec), generated via definitions
and via assignments that are missing are
added (an assignment that differs is kept, with a warning), and the spine's
rows are written as they were dumped, in one transaction: the spine keeps
its root net, each instance its pin routing spec (.pin_spec). A dump with
-with_driver_path also gives its driver path: the buffers and the nets
between them; the first buffer's input is open (connect it). The vias are derived from the wires. A track assignment that
differs from the dumped one is warned about (the wires are written anyway),
as are connections to a driver that is not in the design. Then the spine is
checked as copy_obj checks a copy: cells on sites, shapes inside the design,
cells over other cells.
"""

import json
import os
import tempfile

from core import netlist
from core.commands import copy_obj, move_obj
from core.messages import HtreeError, info, warn
from core.options import parse_options
from core.spine_spec import SpineSpecError, parse_spine_spec

NAME = "load_spine_info"
SUMMARY = "Put back a spine dump_spine_info wrote (source the dump file)"
# Options and their kind (value | flag), also used by <tab> completion.
OPTIONS = {"-version": "value", "-spine": "value", "-data": "value"}

USAGE = 1
BAD_DATA = 333
MISSING = 334
NAME_TAKEN = 335
RULE_DIFFERS = 336
TRACKS_DIFFER = 337
KEPT = 338
SPEC_DIFFERS = 339
VERSIONS = ("1",)


def run(session, argv):
    opts, _ = parse_options(NAME, argv, OPTIONS)
    usage = "Usage: load_spine_info -version 1 -spine <name> -data {...} (source a " \
            "dump_spine_info file)"
    if any(k not in opts for k in ("-version", "-spine", "-data")):
        raise HtreeError(USAGE, f"load_spine_info: -version, -spine and -data are required. "
                         f"{usage}")
    if opts["-version"] not in VERSIONS:
        raise HtreeError(BAD_DATA, f"load_spine_info: file version {opts['-version']} is not "
                         f"known (known: {' '.join(VERSIONS)}); dump the spine again")
    data = _parse(opts["-data"])
    db, out = session.db, session.out
    spine = (data.get("spine") or [None])[0]
    if spine is None or spine["name"] != opts["-spine"]:
        raise HtreeError(BAD_DATA, f"load_spine_info: the data holds no spine "
                         f"'{opts['-spine']}'")
    return load(session, data)


def load(session, data, new=None, dx=0.0, dy=0.0, who=NAME, snap_sites=False):
    """Write the dump's data (_parse) into the session: as dumped, or with
    new, as spine new, every instance and net renamed by renamed() and
    everything (dx, dy) um away (load_full_dump); snap_sites: then each
    instance on the nearest site, with its pin routes (move_obj -legal).
    Checked before anything is written. Returns the spine handle."""
    db, out = session.db, session.out
    old = data["spine"][0]["name"]
    name = new or old
    insts0 = [r["name"] for r in data.get("inst", [])]
    nets0 = [r["name"] for r in data.get("spine_net", []) + data.get("driver_path_net", [])]
    inst_map = {n: renamed(n, old, name) for n in insts0}
    net_map = {n: renamed(n, old, name) for n in nets0}
    _check(db, name, data, inst_map, net_map, who)

    # spec, rules, via definitions and assignments the rows need
    spec_note = _spec(session, data, who)
    pin_note = _pin_specs(db, data, out, who)
    with db.conn:
        for r in data.get("route_rule", []):
            if not db.route_rule_layer_row(r["name"], r["layer"]):
                db.conn.execute("INSERT INTO route_rule (name, layer, width, spacing, "
                                "spacing_given) VALUES (?, ?, ?, ?, ?)",
                                (r["name"], r["layer"], r["width"], r["spacing"],
                                 r["spacing_given"]))
        for d in data.get("via_def", []):
            if db.via_def_row(d["name"]) is not None:
                continue
            cols = list(d)
            vid = db.conn.execute(f"INSERT INTO via_def ({', '.join(cols)}) VALUES "
                                  f"({', '.join('?' * len(cols))})",
                                  [d[c] for c in cols]).lastrowid
            for sh in data.get("via_def_shape", []):
                if sh["via_def"] == d["name"]:
                    c2 = [c for c in sh if c != "via_def"]
                    db.conn.execute(f"INSERT INTO via_def_shape (via_def_id, {', '.join(c2)}) "
                                    f"VALUES (?, {', '.join('?' * len(c2))})",
                                    [vid] + [sh[c] for c in c2])
        kept = []
        for a in data.get("via_assignment", []):
            a = dict(a, net=net_map.get(a["net"], a["net"]))
            had = db.conn.execute("SELECT * FROM via_assignment WHERE bottom = ? AND top = ? "
                                  "AND net = ?", (a["bottom"], a["top"], a["net"])).fetchone()
            if had is None:
                cols = list(a)
                db.conn.execute(f"INSERT INTO via_assignment ({', '.join(cols)}) VALUES "
                                f"({', '.join('?' * len(cols))})", [a[c] for c in cols])
            elif had["via_def"] != a["via_def"]:
                kept.append(f"{a['bottom']}-{a['top']} {a['net'] or '(every net)'}: "
                            f"{had['via_def']} kept, dumped {a['via_def']}")
    insts = list(inst_map.values())
    nets = list(net_map.values())
    rows = {t: data.get(t, []) for t in db.spine_rows_tables()}
    spine = dict(rows["spine"][0])
    if spine.get("root_net") and new:   # a root net of its own, renamed as the rest
        spine["root_net"] = renamed(spine["root_net"], old, name)
    rows["spine"] = [spine]
    straps, pin_wires, wires, stretches = db.insert_spine_rows(
        rows, name, inst_map, net_map, dx, dy, keep_root=True, port_drivers=True)
    db.via_stamp = None                  # derived again from the wires
    db.netlist = None
    info(f"{who}: spine {name} loaded: {len(insts)} instance(s), {len(nets)} "
         f"net(s), {straps} strap(s), {pin_wires} pin wire(s), {wires} routed shape(s) "
         f"(wires, crossing boxes, shields, stubs), {stretches} strap stretch(es); "
         f"{spec_note}; {pin_note}", out)
    path_nets = [net_map[r["name"]] for r in data.get("driver_path_net", [])]
    if path_nets:
        members = {inst_map[m["inst"]] for m in data.get("spine_member", [])}
        path = [n for n in insts if n not in members]
        opens = [f"{i}/{netlist.signal_pin(db, i, 'in')}" for i in path
                 if netlist.signal_pin(db, i, "in")
                 and netlist.pin_net(db, i, netlist.signal_pin(db, i, "in")) is None]
        info(f"  driver path: {len(path)} instance(s) {' '.join(path)}; {len(path_nets)} "
             f"net(s) {' '.join(path_nets)}"
             + (f"; open, to connect: {' '.join(opens)}" if opens else ""), out)
    if kept:
        warn(KEPT, f"{who}: via assignments of this session kept, not the dumped "
             "ones: " + "; ".join(kept), out)
    if snap_sites:
        move_obj._snap_to_sites(db, insts, out, pin_routes=True)
    _warn_tracks(db, data, out, who)
    _warn_drivers(db, data, out, inst_map, who)
    copy_obj._check_sites(db, {n: n for n in insts}, out)
    copy_obj._check_routes(db, insts, nets, out)
    move_obj._check_place(db, insts, set(insts), out)
    return f"spine:{name}"


def renamed(name, old, new):
    """The name of a dumped instance or net when spine old is loaded as spine
    new: old replaced by new wherever it is in the name, else new_ put in
    front (mid_buffer_3 -> <new>_mid_buffer_3). As it was when new is old."""
    if new == old:
        return name
    return name.replace(old, new) if old in name else f"{new}_{name}"


def _parse(text):
    """{table: [row dict]} of the data lines."""
    data = {}
    for k, line in enumerate(text.splitlines(), start=1):
        line = line.strip()
        if not line:
            continue
        try:
            row = json.loads(line)
            table = row.pop("table")
        except (ValueError, KeyError, AttributeError):
            raise HtreeError(BAD_DATA, f"load_spine_info: data line {k} is not a row of the "
                             f"dump: {line[:60]}") from None
        data.setdefault(table, []).append(row)
    return data


def _check(db, name, data, inst_map=None, net_map=None, who=NAME):
    """Raise before anything is written when the data cannot go in (its
    names as renamed by inst_map and net_map)."""
    from core.db import Database
    inst_map = inst_map or {r["name"]: r["name"] for r in data.get("inst", [])}
    net_map = net_map or {r["name"]: r["name"] for r in
                          data.get("spine_net", []) + data.get("driver_path_net", [])}
    if not db.has_tech():
        raise HtreeError(MISSING, f"{who}: no tech read: read_tech, read_lef and "
                         "read_def of the design first")
    layers = set()
    for table in ("strap", "pin_wire", "net_wire"):
        for r in data.get(table, []):
            layers.update(r["layer"].split("/"))
    gone = sorted(lyr for lyr in layers if db.layer_row(lyr) is None)
    cells = sorted({r["ref_cell"] for r in data.get("inst", [])
                    if db.lib_cell_row(r["ref_cell"]) is None})
    if gone or cells:
        raise HtreeError(MISSING, f"{who}: not in this session: "
                         + "; ".join(p for p in (
                             gone and f"layer(s) {' '.join(gone)} (read_tech)",
                             cells and f"cell(s) {' '.join(cells)} (read_lef)") if p))
    taken = []
    if name in db.spine_names():
        taken.append(f"spine {name}")
    insts = set(inst_map.values()) & set(db.inst_names())
    taken += [f"instance {n}" for n in sorted(insts)]
    nets = set(net_map.values())
    used = set(netlist.spine_nets(db)) | set(netlist.by_net(db))
    taken += [f"net {n}" for n in sorted(nets & used)]
    owners = {Database._spine_owner(r["net"], inst_map, net_map) or r["net"]
              for r in data.get("net_wire", [])}
    held = {r[0] for r in db.conn.execute("SELECT DISTINCT net FROM net_wire")}
    taken += [f"wires of {n}" for n in sorted((owners & held) - nets)]
    if taken:
        more = f" and {len(taken) - 10} more" if len(taken) > 10 else ""
        fix = "give another -name" if who != NAME else \
            "rename_obj them, or copy_obj the spine there to another name, first"
        raise HtreeError(NAME_TAKEN, f"{who}: taken in this session: "
                         f"{', '.join(taken[:10])}{more}; {fix}")
    differ = []
    for r in data.get("route_rule", []):
        old = db.route_rule_layer_row(r["name"], r["layer"])
        if old is not None and (abs(old["width"] - r["width"]) > 1e-9 or
                                abs(old["spacing"] - r["spacing"]) > 1e-9):
            differ.append(f"{r['name']} {r['layer']} (here width {old['width']} spacing "
                          f"{old['spacing']}, dumped {r['width']} {r['spacing']})")
    rules = {r["name"] for r in data.get("route_rule", [])}
    for rule in sorted(rules & set(db.route_rule_names())):
        dumped = {r["layer"] for r in data["route_rule"] if r["name"] == rule}
        if set(db.route_rule_layers(rule)) != dumped:
            differ.append(f"{rule} (here layers {' '.join(db.route_rule_layers(rule))}, "
                          f"dumped {' '.join(sorted(dumped))})")
    if differ:
        raise HtreeError(RULE_DIFFERS, f"{who}: route rule(s) differ from the "
                         f"dumped ones: {'; '.join(differ)}; give this session's another "
                         f"name, or remake it as dumped")


def _spec(session, data, who=NAME):
    """Read the spec from its YAML text when no spec of its name is loaded.
    Returns a note for the summary line."""
    db = session.db
    rows = data.get("spine_spec", [])
    if not rows:
        return "no spine spec in the data"
    spec = rows[0]
    old = db.spine_spec_row(spec["name"])
    if old is not None:
        if (old["yaml_text"] or "").strip() != (spec["yaml_text"] or "").strip():
            warn(SPEC_DIFFERS, f"{who}: spine_spec {spec['name']} is loaded and "
                 f"differs from the one the spine was built from; the loaded one is kept",
                 session.out)
        return f"spine spec {spec['name']} as loaded"
    fd, path = tempfile.mkstemp(suffix=".yaml", prefix="spine_spec_")
    try:
        with os.fdopen(fd, "w") as f:
            f.write(spec["yaml_text"])
        parsed = parse_spine_spec(path)
    except SpineSpecError as exc:
        raise HtreeError(BAD_DATA, f"{who}: the dumped spine spec cannot be read: "
                         f"{exc.text}") from None
    finally:
        os.unlink(path)
    db.add_spine_specs(spec["file"] or path, parsed.specs,
                       lambda items: session.tcl.call("format", "%s", tuple(items)))
    return f"spine spec {spec['name']} read from the data"


def _pin_specs(db, data, out, who=NAME):
    """Keep the named pin routing specs of the data that are not read in this
    session (read_pin_spec); one that is read and differs is kept, with a
    warning. The instances' own specs (.pin_spec) are written with the spine's
    rows. Returns a note for the summary line."""
    rows = data.get("pin_spec", [])
    if not rows:
        return "no instance pin spec in the data (route_pin them, or a dump made " \
               "before pin specs were kept)"
    added, differ = {}, []
    for d in data.get("pin_spec_def", []):
        old = db.pin_spec_def(d["name"])
        if old is None:
            added.setdefault(d["file"], {})[d["name"]] = d["spec"]
        elif old[0] != d["spec"]:
            differ.append(d["name"])
    for source, specs in added.items():
        db.set_pin_spec_defs(specs, source)
    if differ:
        warn(SPEC_DIFFERS, f"{who}: pin routing spec(s) {' '.join(differ)} read in "
             f"this session differ from the dumped one(s); this session's are kept (the "
             f"instances keep the spec they were routed with, .pin_spec)", out)
    names = sorted(n for specs in added.values() for n in specs)
    return f"{len(rows)} instance pin spec(s)" + \
        (f", pin routing spec(s) {' '.join(names)} read from the data" if names else "")


def _warn_tracks(db, data, out, who=NAME):
    differ = []
    for t in data.get("track_assignment", []):
        old = db.track_assignment_row(t["layer"])
        if old is None or old["pattern"] != t["pattern"] or old["direction"] != t["direction"]:
            differ.append(f"{t['layer']}: dumped {{{t['pattern']}}}, here "
                          + ("none" if old is None else f"{{{old['pattern']}}}"))
    if differ:
        warn(TRACKS_DIFFER, f"{who}: track assignments differ from the dumped ones "
             "(the wires are written as dumped; assign_track_for_route as before for the "
             "routing commands): " + "; ".join(differ), out)


def _warn_drivers(db, data, out, inst_map=None, who=NAME):
    insts = set(db.inst_names())
    inst_map = inst_map or {}
    gone = sorted({c["driver"] for c in data.get("connection", [])
                   if c["driver"] and not c["driver"].startswith("port:")
                   and inst_map.get(c["driver"].partition("/")[0],
                                    c["driver"].partition("/")[0]) not in insts})
    if gone:
        warn(MISSING, f"{who}: connections to driver(s) not in this design: "
             f"{' '.join(gone)}; their loads stay on the net undriven (connect_spine or "
             f"connect_pin them again)", out)
