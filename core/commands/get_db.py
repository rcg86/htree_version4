"""get_db: the one command that reads the design database.

    get_db tech                                   print all tech data
    get_db library_physical                       print the physical library summary
    get_db spine_spec                             print every spine spec, return handles
    get_db design                                 print the design summary (read_def)
    get_db selected                               objects selected in the GUI or by select_obj
    get_db .tech.layer                            leading dot is optional on paths
    get_db <path> [<name_pattern>] [-if {expr}]   objects on a path (tech.layer, layers)
    get_db <objects> .<attr>[.<attr>] [-if {expr}]
    get_db <objects> .*
"""

import os
from fnmatch import fnmatchcase

from core import objects, root_attrs, vias
from core.db import _num
from core.expr import Expr
from core.messages import HtreeError, info

NAME = "get_db"
SUMMARY = "Query objects and attributes in the design database"
# Options and their kind, for <tab> completion (get_db reads -if itself).
OPTIONS = {"-if": "value"}

USAGE = 20
UNKNOWN_PATH = 21

# Path roots: name -> function(db) returning handles.
ROOTS = {
    "tech": lambda db: _singleton(db, "tech"),
    "head": lambda db: _singleton(db, "tech"),      # Innovus alias
    "layers": lambda db: objects.get_attr(db, "tech", "layers"),
    "layer": lambda db: objects.get_attr(db, "tech", "layer"),
    "library_physical": lambda db: _singleton(db, "library_physical"),
    "lib_cells": lambda db: objects.get_attr(db, "library_physical", "lib_cells"),
    "lib_cell": lambda db: objects.get_attr(db, "library_physical", "lib_cells"),
    "spine_specs": lambda db: _spine_specs(db),
    "spine_spec": lambda db: _spine_specs(db),
    "pin_route_specs": lambda db: _pin_route_specs(db),
    "pin_route_spec": lambda db: _pin_route_specs(db),
    "route_guides": lambda db: [f"route_guide:{n}" for n in db.route_guide_names()],
    "route_guide": lambda db: [f"route_guide:{n}" for n in db.route_guide_names()],
    "design": lambda db: _design(db),
    "designs": lambda db: _design(db),
    "ports": lambda db: objects.get_attr(db, _design(db)[0], "ports"),
    "port": lambda db: objects.get_attr(db, _design(db)[0], "ports"),
    "track_patterns": lambda db: objects.get_attr(db, _design(db)[0], "track_patterns"),
    "track_pattern": lambda db: objects.get_attr(db, _design(db)[0], "track_patterns"),
    "selected": lambda db: objects.selected(db),    # GUI or select_obj; may be empty
    "track_assignments": lambda db: [f"track_assignment:{l}"
                                     for l in db.track_assignment_layers()],
    "track_assignment": lambda db: [f"track_assignment:{l}"
                                    for l in db.track_assignment_layers()],
    "insts": lambda db: [f"inst:{n}" for n in db.inst_names()],
    "inst": lambda db: [f"inst:{n}" for n in db.inst_names()],
    "route_rules": lambda db: _route_rules(db),
    "spines": lambda db: [f"spine:{n}" for n in db.spine_names()],
    "spine": lambda db: [f"spine:{n}" for n in db.spine_names()],
    "route_rule": lambda db: _route_rules(db),
    "straps": lambda db: [f"strap:{r['inst']}/{r['seq']}" for r in db.strap_rows()],
    "strap": lambda db: [f"strap:{r['inst']}/{r['seq']}" for r in db.strap_rows()],
    "pin_wires": lambda db: [f"pin_wire:{r['inst']}/{r['pin']}" for r in db.pin_wire_rows()],
    "pin_wire": lambda db: [f"pin_wire:{r['inst']}/{r['pin']}" for r in db.pin_wire_rows()],
    "net_wires": lambda db: [f"net_wire:{r['net']}/{r['seq']}" for r in db.net_wire_rows()],
    "net_wire": lambda db: [f"net_wire:{r['net']}/{r['seq']}" for r in db.net_wire_rows()],
    "nets": lambda db: _nets(db) + _stubs(db) + _plain_nets(db),
    "net": lambda db: _nets(db) + _stubs(db) + _plain_nets(db),
    "stubs": lambda db: _stubs(db),
    "stub": lambda db: _stubs(db),
    "via_defs": lambda db: [f"via_def:{n}" for n in db.via_def_names()],
    "via_def": lambda db: [f"via_def:{n}" for n in db.via_def_names()],
    "vias": lambda db: [vias.handle(r) for r in vias.rows(db)],
    "global_routes": lambda db: [f"global_route:{r['net']}/{r['seq']}"
                                 for r in db.global_route_rows(kind="shapes")],
    "global_route": lambda db: [f"global_route:{r['net']}/{r['seq']}"
                                for r in db.global_route_rows(kind="shapes")],
    "via": lambda db: [vias.handle(r) for r in vias.rows(db)],
}


def _pin_route_specs(db):
    """The named pin routing specs read_pin_spec read."""
    return [f"pin_route_spec:{n}" for n in db.pin_spec_def_names()]


def _design(db):
    objects.require_design(db)
    return [f"design:{db.design_row()['name']}"]


def _spine_specs(db):
    objects.require_spine_specs(db)
    return [f"spine_spec:{n}" for n in db.spine_spec_names()]


def _route_rules(db):
    return ["route_rule:default"] + [f"route_rule:{n}" for n in db.route_rule_names()]


def _stubs(db):
    """Every final stub of every built spine (stubs are nets too)."""
    return [h for s in db.spine_names() for h in objects.get_attr(db, f"spine:{s}", "stubs")]


def _nets(db):
    """Every net of every built spine."""
    return [h for s in db.spine_names() for h in objects.get_attr(db, f"spine:{s}", "spine_nets")]


def _plain_nets(db):
    """Every net of no spine with an instance pin on it (net:<name>): a
    spine's root net, a port's that connect_pin put loads on, and the nets
    connect_pin, connect_spine, add_buffer_on_net and create_buffer_tree
    made. The nets of the design's other ports (nothing on them: the DEF's
    thousands) are not listed; get_db net:<name> or port .net reaches them."""
    from core import netlist
    return [f"net:{n}" for n in netlist.plain_nets(db)]


def _singleton(db, handle):
    objects.check_exists(db, handle)
    return [handle]


def run(session, argv):
    db = session.db
    words, if_text = _split_if(list(argv))
    if not words:
        raise HtreeError(USAGE, "get_db: missing object or path. "
                         "Usage: get_db <path|objects> [.attr] [-if {expr}]")
    if len(words) > 2:
        raise HtreeError(USAGE, f"get_db: unexpected argument '{words[2]}'")
    expr = Expr(if_text) if if_text is not None else None
    target = words[0]
    if target.startswith(".") and target != ".*":
        target = target[1:]                       # '.tech.layer' == 'tech.layer'
    second = words[1] if len(words) == 2 else None

    if target in root_attrs.ATTRS and second is None and expr is None:
        value = root_attrs.get(db, target)        # get_db <root_attr>
        return _num(value) if isinstance(value, float) else value
    if target == "root_attributes" and second is None and expr is None:
        for name, attr in root_attrs.ATTRS.items():
            value = root_attrs.get(db, name)
            info(f"{name} = {_num(value) if isinstance(value, float) else value}"
                 + ("" if root_attrs.is_set(db, name) else
                    f"  (default: {attr.default_text})") + f"\n    {attr.help}", session.out)
        return tuple(root_attrs.names())
    if target == "tech" and second is None and expr is None:
        objects.require_tech(db)
        _dump_tech(db, session.out)
        return "tech"
    if target == "library_physical" and second is None and expr is None:
        objects.require_library(db)
        _dump_library(db, session.out)
        return "library_physical"
    if target == "design" and second is None and expr is None:
        handles = _design(db)                     # 'designs' lists without printing
        _dump_design(db, handles[0], session.out)
        return tuple(handles)
    if target == "pin_route_spec" and second is None and expr is None:
        handles = _pin_route_specs(db)            # 'pin_route_specs' lists without printing
        if not handles:
            info("get_db: no pin routing spec read (read_pin_spec -file <yaml>)", session.out)
        for handle in handles:
            _dump_pin_route_spec(db, handle, session.out)
        return tuple(handles)
    if target == "spine_spec" and second is None and expr is None:
        handles = _spine_specs(db)                # 'spine_specs' lists without printing
        for handle in handles:
            _dump_spine_spec(db, handle, session.out)
        return tuple(handles)

    items = list(session.split_list(target))
    if items and all(objects.is_handle(i) for i in items):
        for handle in items:
            objects.check_exists(db, handle)
        handles, tail = items, []
    else:
        if len(items) != 1:
            raise HtreeError(UNKNOWN_PATH, f"get_db: '{target}' is neither a path nor a list of objects")
        handles, tail = _walk_path(db, items[0])

    if second is not None and not second.startswith("."):
        if tail:
            raise HtreeError(USAGE, f"get_db: name pattern '{second}' cannot follow an attribute path")
        # its own name, or its whole one: stub4 or mgt_clk/stub4 (spine_net, stub, pin ...);
        # a Tcl list of names or patterns: the matches of each in turn, each object once
        found = {}
        for pattern in session.split_list(second) or [second]:
            for h in handles:
                if fnmatchcase(_name(h), pattern) or fnmatchcase(h.partition(":")[2], pattern):
                    found.setdefault(h)
        handles = list(found)
        second = None

    if second is not None and second != ".*":
        tail = tail + _attr_chain(second)
    handles, attr = _walk_chain(db, handles, tail)

    # Like Cadence, -if filters the objects at the end of the chain: the
    # returned objects (.lib_pins), or the owners of a returned value (.name).
    if expr is not None:
        handles = [h for h in handles if expr.evaluate(lambda a, h=h: _as_text(db, h, a))]

    if second == ".*":
        for handle in handles:
            _print_all(db, handle, session.out)
        return ""
    return _values(db, handles, attr)


def _split_if(argv):
    """Remove '-if <expr>' from argv. The (…) form arrives as several words."""
    if "-if" not in argv:
        return argv, None
    i = argv.index("-if")
    if i + 1 >= len(argv):
        raise HtreeError(USAGE, "get_db: -if needs an expression")
    first = argv[i + 1]
    if not first.startswith("("):
        return argv[:i] + argv[i + 2:], first
    depth, j, parts = 0, i + 1, []
    while j < len(argv):
        parts.append(argv[j])
        depth += argv[j].count("(") - argv[j].count(")")
        j += 1
        if depth <= 0:
            break
    if depth > 0:
        raise HtreeError(USAGE, f"get_db: -if expression has no closing ')': {' '.join(parts)}")
    return argv[:i] + argv[j:], " ".join(parts)


def _attr_chain(word: str):
    chain = word[1:].split(".")
    if not all(chain):
        raise HtreeError(USAGE, f"get_db: bad attribute '{word}'")
    return chain


def _walk_path(db, path: str):
    """Resolve 'tech.layer' style paths. Returns (handles, remaining value attrs)."""
    segs = path.split(".")
    if segs[0] not in ROOTS or not all(segs):
        raise HtreeError(UNKNOWN_PATH, f"get_db: unknown path '{path}'. "
                         f"Paths start with: {' '.join(ROOTS)}")
    handles = ROOTS[segs[0]](db)
    rest = segs[1:]
    while rest and handles and objects.is_relation(handles[0], rest[0]):
        handles = _follow(db, handles, rest[0])
        rest = rest[1:]
    if rest and handles:
        objects.get_attr(db, handles[0], rest[0])  # raises for unknown attrs
    return handles, rest


def _follow(db, handles, attr):
    out, seen = [], set()
    for handle in handles:
        value = objects.get_attr(db, handle, attr)
        for h in (value if isinstance(value, list) else [value]):
            if h is not None and h not in seen:      # None: the object has no such relation
                seen.add(h)
                out.append(h)
    return out


def _walk_chain(db, handles, chain):
    """Follow the object attrs in chain. Returns (objects, value attr or None)."""
    while chain and handles and objects.is_relation(handles[0], chain[0]):
        handles = _follow(db, handles, chain[0])
        chain = chain[1:]
    if not chain or not handles:
        return handles, (chain[-1] if chain else None)
    if len(chain) > 1:
        objects.get_attr(db, handles[0], chain[0])  # raises for unknown attrs
        raise HtreeError(USAGE, f"get_db: '.{chain[0]}' is a value, not an object; "
                         f"it cannot be followed by '.{chain[1]}'")
    return handles, chain[0]


def _values(db, handles, attr):
    if attr is None:
        return tuple(handles)
    values, listed = [], False
    for handle in handles:
        value = objects.get_attr(db, handle, attr)
        if isinstance(value, list):
            listed = True
            values.extend(objects.format_value(v) for v in value)
        else:
            values.append(objects.format_value(value))
    if len(handles) == 1 and not listed:
        return values[0]
    return tuple(values)


def _name(handle: str) -> str:
    return objects.name_of(handle)


def _as_text(db, handle, attr):
    if "." in attr:                               # -if {.net.name == clk}
        handles, attr = _walk_chain(db, [handle], _attr_chain("." + attr))
        value = _values(db, handles, attr) if handles else None
        value = list(value) if isinstance(value, tuple) else value
    else:
        value = objects.get_attr(db, handle, attr)
    if isinstance(value, list):
        return " ".join(objects.format_value(v) for v in value)
    return objects.format_value(value)


def _print_all(db, handle, out):
    info(f"Object: {handle}", out)
    for attr in objects.attr_names(handle):
        value = objects.get_attr(db, handle, attr)
        if isinstance(value, list):
            text = " ".join(value) if attr != "extra" else "; ".join(value)
        else:
            text = objects.format_value(value)
        if "\n" in text:
            text = "\n    " + text.replace("\n", "\n    ")
        info(f"  {attr}: {text}", out)


def _dump_tech(db, out):
    tech = db.tech_row()
    layers = db.layer_names()
    info("tech", out)
    for attr in ("file", "lef_version", "db_units", "manufacturing_grid"):
        info(f"  {attr:<20}: {objects.format_value(tech[attr])}", out)
    for attr, name in zip(("min_layer", "max_layer"), db.tech_layer_range()):
        if name:
            info(f"  {attr:<20}: {name}", out)
    if db.removed_layers():
        info(f"  {'removed_layers':<20}: {' '.join(db.removed_layers())}", out)
    info(f"  {'layers':<20}: {len(layers)}", out)
    skip = {"obj_type", "name", "lef_text", "tech", "extra"}
    for name in layers:
        handle = f"layer:{name}"
        info(handle, out)
        for attr in objects.LAYER_ATTRS:
            if attr in skip:
                continue
            info(f"  {attr:<20}: {objects.format_value(objects.get_attr(db, handle, attr))}", out)
        for stmt in objects.get_attr(db, handle, "extra"):
            info(f"  {'extra':<20}: {stmt}", out)
    extras = db.tech_extra()
    if extras:
        info("tech extra (not modeled, kept verbatim)", out)
        for row in extras:
            first = row["text"].splitlines()[0] if row["text"] else ""
            info(f"  line {row['line']:<6} {row['kind']:<20}: {first}", out)


def _dump_library(db, out):
    names = db.lib_cell_names()
    info("library_physical", out)
    for path in db.lef_files():
        info(f"  {'file':<20}: {path}", out)
    info(f"  {'lib_cells':<20}: {len(names)}", out)
    for name in names:
        row = db.lib_cell_row(name)
        size = "" if row["size_x"] is None else \
            f"{objects.format_value(row['size_x'])} x {objects.format_value(row['size_y'])}"
        info(f"lib_cell:{name}", out)
        info(f"  {'class':<20}: {objects.format_value(row['class'])}", out)
        info(f"  {'size':<20}: {size}", out)
        info(f"  {'site':<20}: {objects.format_value(row['site'])}", out)
        info(f"  {'pins':<20}: {' '.join(db.lib_pin_names(row['id']))}", out)
    extras = db.lef_extra()
    if extras:
        info("library_physical extra (not modeled, kept verbatim)", out)
        for row in extras:
            first = row["text"].splitlines()[0] if row["text"] else ""
            info(f"  {os.path.basename(row['file'])}:{row['line']:<6} {row['kind']:<20}: {first}", out)


def _dump_pin_route_spec(db, handle, out):
    info(handle, out)
    for attr in objects.PIN_ROUTE_SPEC_ATTRS:
        if attr in ("obj_type", "name"):
            continue
        value = objects.get_attr(db, handle, attr)
        if attr == "insts":
            value = f"{len(value)} instance(s) routed with it"
        info(f"  {attr:<20}: {objects.format_value(value)}", out)


def _dump_spine_spec(db, handle, out):
    skip = {"obj_type", "name", "spine_levels", "extra", "yaml_text"}
    info(handle, out)
    for attr in objects.SPINE_SPEC_ATTRS:
        if attr not in skip:
            value = objects.get_attr(db, handle, attr)
            info(f"  {attr:<20}: {objects.format_value(value)}", out)
    levels = objects.get_attr(db, handle, "spine_levels")
    info(f"  {'levels':<20}: {len(levels)}", out)
    for level in levels:
        info(f"  {objects.name_of(level)}", out)
        for cell in objects.get_attr(db, level, "spine_cells"):
            values = {a: objects.get_attr(db, cell, a) for a in ("input", "output", "location")}
            parts = [f"{a} {objects.format_value(v)}" for a, v in values.items() if v is not None]
            parts += objects.get_attr(db, cell, "extra")
            info(f"    {objects.name_of(cell):<18}: {'  '.join(parts)}", out)
    for stmt in objects.get_attr(db, handle, "extra"):
        info(f"  {'extra':<20}: {stmt}", out)


def _dump_design(db, handle, out):
    row = db.design_row()
    info(handle, out)
    for attr in ("file", "def_version", "units", "bbox", "area"):
        info(f"  {attr:<20}: {objects.format_value(objects.get_attr(db, handle, attr))}", out)
    points = row["boundary"].split()
    kind = "rectangle" if len(points) == 8 else "polygon"
    info(f"  {'boundary':<20}: {kind}, {len(points) // 2} points (.boundary)", out)
    total = sum(db.port_counts("direction").values())
    info(f"  {'ports':<20}: {total}", out)
    for column in ("direction", "use", "status"):
        counts = "  ".join(f"{objects.format_value(k) or '(none)'} {n}"
                           for k, n in db.port_counts(column).items())
        info(f"    {column:<18}: {counts}", out)
    tech = set(db.layer_names())
    tracks = db.track_pattern_ids()
    track_layers = db.track_layers()
    info(f"  {'track_patterns':<20}: {len(tracks)} on {len(track_layers)} layers", out)
    if tech:
        info(f"    {'tech layers':<18}: "
             f"{' '.join(l for l in track_layers if l in tech) or '(none)'}", out)
    layers = db.port_shape_layer_counts()
    info(f"    {'shape layers':<18}: " + "  ".join(
        f"{l} {n}" + ("" if l in tech or not tech else "*") for l, n in layers.items()), out)
    if tech and any(l not in tech for l in layers):
        info(f"    {'':<18}  (* not in tech, ignored in calculations)", out)
