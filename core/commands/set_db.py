"""set_db <objects> <.attr> <value>: set an attribute on objects in the database.
set_db <root_attr> <value>: set a root attribute (a setting of the commands).

    set_db [get_db nets *L4*] .route_rule rule1
    set_db spine_net:sp1/sp1_L1_1_Y .route_rule default
    set_db [get_db insts] .place_status fixed
    set_db [get_db nets sp_L1*] .route_status fixed
    set_db ignore_shield_less_than_routing_length 20

Only the attributes in SETTABLE can be set; every object is checked before
any is changed.
"""

from core import objects, root_attrs
from core.commands.create_route_rule import DEFAULT
from core.commands.select_obj import handles_from
from core.db import _num
from core.messages import HtreeError, info, warn

NAME = "set_db"
SUMMARY = "Set an attribute on objects (e.g. a net's .route_rule)"

USAGE = 1
NOT_SETTABLE = 140
BAD_VALUE = 141
NO_OBJECTS = 142


def _route_rule_value(db, value):
    """Rule name for .route_rule; None is the default rule."""
    name = value.removeprefix("route_rule:")
    if name == DEFAULT:
        return None
    if not db.route_rule_layers(name):
        raise HtreeError(BAD_VALUE, f"set_db: there is no route rule '{name}' (rules: "
                         f"{' '.join([DEFAULT] + db.route_rule_names())}); create it with "
                         f"create_route_rule")
    return name


def _set_net_route_rule(db, handle, rule):
    if objects.obj_type(handle) == "stub":     # stubs are nets too, keyed apart
        spine, _, stub = handle.partition(":")[2].partition("/")
        db.set_net_route_rule(objects.stub_key(spine, stub), rule)
    else:
        db.set_net_route_rule(objects.name_of(handle), rule)


ROUTE_STATUSES = ("fixed", "routed")
FREE_WORDS = ("route", "unfixed", "free")      # said for routed


def _route_status_value(db, value):
    """True to fix; routed (or route, unfixed, free) frees (the status then
    follows the wires)."""
    status = value.lower()
    if status in FREE_WORDS:
        status = "routed"
    if status not in ROUTE_STATUSES:
        raise HtreeError(BAD_VALUE, f"set_db: .route_status must be fixed (no routing command "
                         f"changes the net's routes) or routed (frees them), got '{value}'; "
                         f"unrouted comes from removing the routes: delete_route")
    return status == "fixed"


def _wire_row(db, handle):
    net, _, seq = handle.partition(":")[2].rpartition("/")
    return db.net_wire_row(net, int(seq)) if seq.isdigit() else None


def _fixable_wire(db, handle):
    """A wire alone: a route_net wire (kind wire) of a net."""
    row = _wire_row(db, handle)
    if row is None or row["kind"] != "wire":
        kind = "no such wire" if row is None else f"a {row['kind']}"
        raise HtreeError(BAD_VALUE, f"set_db: {handle} is {kind}: .route_status is set on "
                         f"route_net wires (kind wire) one by one; the shields, extensions and "
                         f"crossing boxes are made again round them. Select the wires alone, "
                         f"e.g. [get_db selected -if {{.kind == wire}}], or fix the whole net")


def _set_route_status(db, handle, fixed):
    if objects.obj_type(handle) == "net_wire":
        db.set_wire_fixed(_wire_row(db, handle)["id"], fixed)
    elif objects.obj_type(handle) == "stub":     # stubs are nets too, keyed apart
        spine, _, stub = handle.partition(":")[2].partition("/")
        db.set_net_fixed(objects.stub_key(spine, stub), fixed)
    else:
        db.set_net_fixed(objects.name_of(handle), fixed)


PLACE_STATUSES = ("placed", "fixed", "cover")


def _place_status_value(db, value):
    status = value.lower()
    if status not in PLACE_STATUSES:
        raise HtreeError(BAD_VALUE, f"set_db: .place_status must be one of "
                         f"{' '.join(PLACE_STATUSES)}, got '{value}'")
    return status


def _set_inst_status(db, handle, status):
    db.set_inst_status(objects.name_of(handle), status)


def _pin_spec_value(db, value):
    """(spec, name) of a named pin routing spec (read_pin_spec), or of the
    built-in one (default)."""
    if value == "default":
        from core.commands.route_pin import DEFAULTS
        return DEFAULTS, None
    kept = db.pin_spec_def(value)
    if kept is None:
        names = db.pin_spec_def_names()
        raise HtreeError(BAD_VALUE, f"set_db: .pin_spec must be a pin routing spec read by "
                         f"read_pin_spec, or default; got '{value}'"
                         + (f" (read: {' '.join(names)})" if names else
                            " (none read: read_pin_spec -file <yaml>)"))
    return kept[0], value


def _set_pin_spec(db, handle, kept):
    """The spec route_pin -inst (no -spec) routes the instance with next."""
    spec, name = kept
    db.set_pin_spec(objects.name_of(handle), spec, name)


def _route_guide_value(db, value):
    """[guide names] of .route_guide: names or route_guide: handles, a Tcl
    list; empty (none) takes the net off every guide."""
    import tkinter
    words = tkinter.Tcl().splitlist(value) if value.strip() else ()
    names = [w.removeprefix("route_guide:") for w in words]
    bad = [n for n in names if db.route_guide_def(n) is None]
    if bad:
        raise HtreeError(BAD_VALUE, f"set_db: no route guide '{bad[0]}' (route guides: "
                         f"{' '.join(db.route_guide_names()) or 'none'}); create it with "
                         f"create_route_guide")
    return names


def _set_net_route_guide(db, handle, names):
    db.set_net_route_guides(objects.name_of(handle), names)


# (object type, attr) -> (value check returning the stored value, setter)
SETTABLE = {("spine_net", "route_rule"): (_route_rule_value, _set_net_route_rule),
            ("net", "route_rule"): (_route_rule_value, _set_net_route_rule),
            ("stub", "route_rule"): (_route_rule_value, _set_net_route_rule),
            ("spine_net", "route_status"): (_route_status_value, _set_route_status),
            ("net", "route_status"): (_route_status_value, _set_route_status),
            ("stub", "route_status"): (_route_status_value, _set_route_status),
            ("net_wire", "route_status"): (_route_status_value, _set_route_status),
            ("inst", "place_status"): (_place_status_value, _set_inst_status),
            ("inst", "status"): (_place_status_value, _set_inst_status),
            ("inst", "pin_spec"): (_pin_spec_value, _set_pin_spec),
            ("spine_net", "route_guide"): (_route_guide_value, _set_net_route_guide),
            ("net", "route_guide"): (_route_guide_value, _set_net_route_guide)}


# (object type, attr) -> a check of each object before any is set
OBJECT_CHECKS = {("net_wire", "route_status"): _fixable_wire}


def run(session, argv):
    if len(argv) == 2:                        # set_db <root_attr> <value>
        name = argv[0].removeprefix(".")
        if argv[1].startswith(".") or name not in root_attrs.ATTRS:
            raise HtreeError(USAGE, f"set_db: no value, or no root attribute '{argv[0]}' "
                             f"(root attributes: {' '.join(root_attrs.names())}). Usage: "
                             f"set_db <root_attr> <value> | set_db <objects> <.attr> <value>")
        value = root_attrs.set_value(session.db, name, argv[1])
        info(f"set_db: {name} = {_num(value) if isinstance(value, float) else value}"
             + ("" if root_attrs.is_set(session.db, name) else " (default)"), session.out)
        return _num(value) if isinstance(value, float) else value
    if len(argv) != 3:
        raise HtreeError(USAGE, "set_db: expected 2 or 3 arguments. Usage: set_db <objects> "
                         "<.attr> <value> | set_db <root_attr> <value>")
    target, attr, value = argv
    attr = attr.removeprefix(".")
    db = session.db
    handles = handles_from(session, [target], NAME)
    if not handles:
        warn(NO_OBJECTS, "set_db: no objects given; nothing set", session.out)
        return ""
    for handle in handles:
        kind = objects.obj_type(handle)
        if (kind, attr) not in SETTABLE:
            settable = " ".join(f"{k}.{a}" for k, a in SETTABLE)
            raise HtreeError(NOT_SETTABLE, f"set_db: '{attr}' cannot be set on {kind} "
                             f"objects ({handle}). Settable: {settable}")
    for handle in handles:                    # each object, before any is changed
        check = OBJECT_CHECKS.get((objects.obj_type(handle), attr))
        if check is not None:
            check(db, handle)
    checked = {}
    for handle in handles:
        key = (objects.obj_type(handle), attr)
        check, _ = SETTABLE[key]
        if key not in checked:
            checked[key] = check(db, value)
    for handle in handles:
        key = (objects.obj_type(handle), attr)
        SETTABLE[key][1](db, handle, checked[key])
    if attr == "route_guide":
        from core.commands.create_route_guide import check_now
        nets = [objects.name_of(h) for h in handles]
        guides = checked[(objects.obj_type(handles[0]), attr)]
        info(f"set_db: {len(nets)} net(s) " + (f"on route guide(s) {' '.join(guides)}" if guides
                                               else "on no route guide"), session.out)
        check_now(db, nets, session.out, NAME)
    if attr == "pin_spec":
        names = [objects.name_of(h) for h in handles]
        info(f"set_db: {len(names)} instance(s) on pin spec {value}; route_pin -inst "
             f"{{{' '.join(names[:10])}{' ...' if len(names) > 10 else ''}}} makes their pin "
             f"routes again with it (the old ones removed)", session.out)
    return tuple(handles)
