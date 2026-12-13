"""delete_inst -inst <insts>: delete instances, each one's input net joined
to its output net.

    delete_inst -inst sp_L2_inv1_buf2
    delete_inst -inst [get_db insts sp_L2_inv1_buf*]

The loads of the instance's output go onto the net of its input, which keeps
its name and its driver; the output net is gone. Its routing becomes the
input net's (the wires numbered on), with a gap where the cell was: route_net
-net <net> -eco closes it. The cell's own shapes go with it (route_pin straps
and pin wires, optimize_pg_connection wires, auto vias on them). See
docs/man/delete_inst.md.
"""

from core import netlist, objects
from core.messages import HtreeError, info, warn
from core.options import parse_options
from core.route_status import SKIPPED

NAME = "delete_inst"
SUMMARY = "Delete instances, joining each one's input net to its output net"
# Options and their kind (value | flag), also used by <tab> completion.
OPTIONS = {"-inst": "value"}

USAGE = 1
NO_INST = 353            # no such instance
NOT_A_STAGE = 354        # not one input and one output: no net to join to which
NOT_JOINABLE = 355       # a root, a leaf, the driver of a port, or across spines
ROUTED = 356             # WARN: the joined net is routed, open where the cell was


def run(session, argv):
    from core.commands import route_global       # a net it changes loses its global route
    before = route_global.pins_now(session.db)
    result = _run(session, argv)
    route_global.drop_changed(session.db, before, NAME, session.out)
    return result


def _run(session, argv):
    opts, _ = parse_options(NAME, argv, OPTIONS)
    db, out = session.db, session.out
    words = list(dict.fromkeys(session.split_list(opts.get("-inst", ""))))
    if not words:
        raise HtreeError(USAGE, "delete_inst: -inst is required. Usage: delete_inst -inst "
                         "<insts>")
    names = [_inst(db, w) for w in words]
    for name in names:           # every check first: one that fails deletes nothing
        _plan(db, name)
    joined = []
    for name in names:           # one at a time: a row of cells joins step by step
        plan = _plan(db, name)
        _delete(db, name, plan)
        _follow(db, name, plan)
        _report(db, name, plan, out)
        if plan["net_in"] is not None:
            joined.append(plan["net_in"])
    return tuple(dict.fromkeys(netlist.net_handle(db, n) for n in joined if
                               n in netlist.by_net(db) or n in netlist.spine_nets(db)))


def _inst(db, word):
    if objects.is_handle(word):
        if objects.obj_type(word) != "inst":
            raise HtreeError(NO_INST, f"delete_inst: '{word}' is not an instance")
        word = word.partition(":")[2]
    if db.inst_row(word) is None:
        raise HtreeError(NO_INST, f"delete_inst: no instance '{word}' (get_db insts lists "
                         f"them)")
    return word


def _plan(db, name):
    """What deleting name does: {pin_in, net_in, pin_out, net_out, driver (the
    End on net_in that drives it), loads [(inst, pin)] of net_out, spine
    (in row, out row) when net_out is a spine net, ref}. Raises when it
    cannot be done."""
    mine = netlist.pins(db).get(name, {})
    ins, outs = [], []
    for pin, net in mine.items():
        rows = objects._pin_rows(db, f"pin:{name}/{pin}")
        direction = (rows[2]["direction"] or "").lower() if rows else ""
        (ins if direction == "in" else outs if direction == "out" else []).append((pin, net))
    if len(ins) > 1 or len(outs) > 1:
        raise HtreeError(NOT_A_STAGE, f"delete_inst: {name} has "
                         + (f"{len(ins)} inputs" if len(ins) > 1 else f"{len(outs)} outputs")
                         + " on nets (" + ", ".join(f"{p} {n}" for p, n in ins + outs)
                         + "): which input net takes over which output is not known; "
                         "disconnect_pin the others first")
    pin_in, net_in = ins[0] if ins else (None, None)
    pin_out, net_out = outs[0] if outs else (None, None)
    plan = {"pin_in": pin_in, "net_in": net_in, "pin_out": pin_out, "net_out": net_out,
            "driver": None, "loads": [], "spine": None, "ref": db.inst_row(name)["ref_cell"]}
    if net_out is None:
        return plan
    out_end = netlist.End("pin", name, pin_out, "out")
    if netlist.stubs(db, net_out):
        raise HtreeError(NOT_JOINABLE, f"delete_inst: {name} is a leaf: it drives a stub "
                         f"(net {net_out}); a stub needs its leaf")
    port = netlist.drives_port(db, name, pin_out)
    if port is not None:
        raise HtreeError(NOT_JOINABLE, f"delete_inst: {name} drives output port {port} "
                         f"(net {net_out}, the port's): the input net {net_in} cannot take "
                         f"the port's name; connect_pin -from <driver> -to {port} "
                         f"-disconnect -ref_cell <cell> puts another buffer there")
    plan["loads"] = netlist.loads(db, net_out, out_end)
    if net_in is None:
        if plan["loads"]:
            raise HtreeError(NOT_A_STAGE, f"delete_inst: {name}/{pin_in or '<input>'} is on "
                             f"no net: the loads of {net_out} would have no driver")
        return plan
    if name in netlist.roots(db) and net_in == netlist.roots(db)[name]:
        raise HtreeError(NOT_JOINABLE, f"delete_inst: {name} is the root of a spine (its "
                         f"input is the root net {net_in}): the spine starts at it")
    drives = [e for e in netlist.ends(db, net_in) if e.drives]
    if len(drives) != 1:
        raise HtreeError(NOT_A_STAGE, f"delete_inst: the input net {net_in} of {name} has "
                         + ("no driver" if not drives else f"{len(drives)} drivers")
                         + f": the loads of {net_out} would have none")
    plan["driver"] = drives[0]
    fixed = [n for n in (net_in, net_out) if n in db.fixed_nets()]
    if fixed:
        raise HtreeError(SKIPPED, f"delete_inst: net {' and '.join(fixed)} is fixed "
                         f"(.route_status): {name} is not deleted; set_db <net> .route_status "
                         f"routed frees it")
    spine_nets = netlist.spine_nets(db)
    out_row = spine_nets.get(net_out, (None,))[0]
    if out_row is not None and out_row["driver"] == name:
        member = db.conn.execute("SELECT driver FROM spine_member WHERE inst = ?",
                                 (name,)).fetchone()
        if member is not None and not member["driver"]:
            raise HtreeError(NOT_JOINABLE, f"delete_inst: {name} is the root of a spine "
                             f"(its input is on net {net_in}): the spine starts at it")
        in_row = spine_nets.get(net_in, (None,))[0]
        if in_row is None or in_row["spine_id"] != out_row["spine_id"] or \
                name not in in_row["loads"].split():
            raise HtreeError(NOT_JOINABLE, f"delete_inst: {name} drives spine net {net_out}, "
                             f"but its input is not a load of a net of the same spine (net "
                             f"{net_in}): the spine nets cannot be joined")
        plan["spine"] = (in_row, out_row)
    return plan


def _delete(db, name, plan):
    ex = db.conn.execute
    net_in, net_out = plan["net_in"], plan["net_out"]
    with db.conn:
        if plan["spine"] is not None:            # one spine net from the two
            in_row, out_row = plan["spine"]
            loads = []
            for w in in_row["loads"].split():
                loads += out_row["loads"].split() if w == name else [w]
            ex("UPDATE spine_net SET loads = ?, length = ?, detour = ?, route = ?, "
               "ref_route = ? WHERE id = ?",
               (" ".join(dict.fromkeys(loads)),
                round((in_row["length"] or 0) + (out_row["length"] or 0), 6),
                round((in_row["detour"] or 0) + (out_row["detour"] or 0), 6),
                _join(in_row["route"], out_row["route"]),
                _join(in_row["ref_route"], out_row["ref_route"]), in_row["id"]))
            ex("DELETE FROM spine_net WHERE id = ?", (out_row["id"],))
        elif net_in is not None:
            netlist.disconnect_load(db, name, plan["pin_in"])
        spine_loads = set(plan["spine"][1]["loads"].split()) if plan["spine"] else set()
        for inst, pin in plan["loads"]:          # by hand (connect_pin) and of no spine
            if inst in spine_loads and pin == netlist.signal_pin(db, inst, "in"):
                continue
            netlist.connect_load(db, inst, pin, net_in, plan["driver"])
        plan["straps"] = db.drop_inst(name)
        plan["seqs"] = db.merge_net_routes(net_out, net_in) if net_out and net_in else {}
        if net_out and not net_in:               # a spine net without a load: gone
            ex("DELETE FROM spine_net WHERE name = ? AND driver = ?", (net_out, name))
    db.netlist = None


def _join(a, b):
    """Two centre line texts ("x1 y1 x2 y2;..."), one after the other; a
    segment that runs straight on from the one before it is one with it."""
    segs = [[float(v) for v in s.split()] for t in (a, b) if t for s in t.split(";")
            if s.strip()]
    joined = []
    for s in segs:
        if joined:
            p = joined[-1]
            same = (abs(p[1] - p[3]) < 1e-9 and abs(s[1] - s[3]) < 1e-9 and
                    abs(p[1] - s[1]) < 1e-9) or \
                   (abs(p[0] - p[2]) < 1e-9 and abs(s[0] - s[2]) < 1e-9 and
                    abs(p[0] - s[0]) < 1e-9)
            if same and abs(p[2] - s[0]) < 1e-9 and abs(p[3] - s[1]) < 1e-9 and \
                    (s[2] - s[0]) * (p[2] - p[0]) >= 0 and (s[3] - s[1]) * (p[3] - p[1]) >= 0:
                p[2], p[3] = s[2], s[3]
                continue
        joined.append(s)
    from core.db import _num
    return ";".join(" ".join(_num(round(v, 6)) for v in s) for s in joined) or None


def _follow(db, name, plan):
    """The selection, show_only and highlight: the instance's handles go,
    the output net's are the input net's."""
    net_in, net_out, seqs = plan["net_in"], plan["net_out"], plan.get("seqs") or {}
    new = netlist.net_handle(db, net_in) if net_in else None

    def mapped(handle):
        kind, _, rest = handle.partition(":")
        if kind == "inst" and rest == name:
            return None
        if kind in ("pin", "strap", "pin_wire") and rest.startswith(name + "/"):
            return None
        if net_out is None:
            return handle
        if (kind == "net" and rest == net_out) or \
                (kind == "spine_net" and rest.rpartition("/")[2] == net_out):
            return new
        if kind == "net_wire" and rest.rpartition("/")[0] == net_out:
            seq = rest.rpartition("/")[2]
            if new is None or not seq.isdigit() or int(seq) not in seqs:
                return None
            return f"net_wire:{net_in}/{seqs[int(seq)]}"
        return handle

    for state in (db.selection, db.show_only):
        state[:] = list(dict.fromkeys(h for h in map(mapped, state) if h is not None))
    db.highlights[:] = [(mapped(h), c) for h, c in db.highlights if mapped(h) is not None]


def _report(db, name, plan, out):
    net_in, net_out = plan["net_in"], plan["net_out"]
    loads = " ".join(f"{i}/{p}" for i, p in plan["loads"]) or "none"
    if net_out and net_in:
        info(f"delete_inst: {name} ({plan['ref']}) deleted; net {net_out} joined to net "
             f"{net_in} (driver {plan['driver'].text}), loads moved: {loads}", out)
    elif net_in:
        info(f"delete_inst: {name} ({plan['ref']}) deleted; it drove no net, taken off net "
             f"{net_in}", out)
    elif net_out:
        info(f"delete_inst: {name} ({plan['ref']}) deleted; its output net {net_out} had no "
             f"load and is gone", out)
    else:
        info(f"delete_inst: {name} ({plan['ref']}) deleted; it was on no net", out)
    straps, wires = plan["straps"]
    if straps or wires:
        info(f"  its route_pin shapes went with it: {straps} strap(s), {wires} pin wire(s)",
             out)
    if net_in and (plan.get("seqs") or netlist.routed(db, net_in)):
        rule = db.net_route_rule(net_in) or "<rule>"
        warn(ROUTED, f"delete_inst: net {net_in} is routed and is open where {name} was "
             f"(its wires to the cell's pins stay): route_net -net {net_in} -rule {rule} "
             f"-eco closes it", out)
