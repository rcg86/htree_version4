"""The GUI's ECO form (right click on a wire or net > ECO...): an inverter put
on a routed net at a point, with no command of its own. The form runs
existing commands, echoed in the terminal as if typed:

  create_inst          the inverter, centred on the route point nearest the
                       location given, its input pin toward the driver
  connect_pin          its input onto the net; its output to the loads picked
                       (-disconnect: they leave the net)
  legalize_placement   onto a site (plain, not -strict)
  route_pin            its pin routes, with the pin spec chosen
  route_net            the net, then the inverter's net, every kept piece held

Between route_pin and route_net the net's wires are cut at the inverter as
add_buffer_on_net cuts a routed net (core/buffer_route.py): a gap over the
cell and its straps' reach, the pieces past it put on the inverter's net.
A load whose net changes against the way the route runs (a picked load
before the point, or a load past it left unpicked) has its own branch taken
off: the wires from its pin back to where the route reaches another load.
route_net joins every piece and load to its pins again; it is a plain
route_net with the pieces held fixed (as add_buffer_on_net runs it), so the
crossing boxes, extensions and shields are made again on the right net.
"""

import math
from types import SimpleNamespace

from core import auto_via, netlist, objects
from core import buffer_route as br
from core.db import _num
from core.messages import HtreeError, info, warn

TOL = br.TOL
STUB_KINDS = ("stub", "stub_cross", "stub_shield")


def net_name(handle):
    """The plain name of a net handle (spine_net:<spine>/<net>, net:<net>) or name."""
    if handle.startswith("spine_net:"):
        return handle.rpartition("/")[2]
    return handle[len("net:"):] if handle.startswith("net:") else handle


def where(db, end):
    """The centre of a pin or port (an End)."""
    from core.commands.add_buffer_on_net import _pin_centre
    return objects.port_centre(db, end.pin) if end.kind == "port" else \
        _pin_centre(db, end.inst, end.pin)


def rule_of(db, net):
    """The route rule net was routed with, else the one rule of the db, else None."""
    rule = db.net_route_rule(net)
    if rule not in (None, "default"):
        return rule
    names = set(db.route_rule_names()) - {"default"}
    return next(iter(names)) if len(names) == 1 else None


def route_command(db, net, like=None):
    """route_net on net with the rule, -shield and -shield_nets that the net
    like (default: net itself) was routed with; None when no rule is known."""
    like = like or net
    rule = rule_of(db, like) or rule_of(db, net)
    if rule is None:
        return None
    got = db.net_route_shield(like)
    if got is None:                      # routed before route_net kept it: from its shapes
        got = (any(r["kind"] in ("shield", "stub_shield") for r in db.net_wire_rows(like)),
               None)
    return f"route_net -net {net} -rule {rule}" + (" -shield" if got[0] else "") + \
        (f" -shield_nets {{{' '.join(got[1])}}}" if got[0] and got[1] else "")


def output_net(db, inst):
    """The net on the first signal output pin of inst, or None."""
    pin = netlist.signal_pin(db, inst, "out")
    return netlist.pin_net(db, inst, pin) if pin else None


def spec_of(db, inst):
    """The named pin spec (read_pin_spec) route_pin last routed inst with,
    or None (not routed, the built-in spec, or a -spec file)."""
    kept = db.pin_spec(inst) if inst else None
    name = kept[1] if kept else None
    return name if name and name in db.pin_spec_def_names() else None


def _chain(parent, node):
    found = [node]
    while node in parent:
        node = parent[node][0]
        found.append(node)
    return found


def analyse(db, net, point, skip=None):
    """How the routed net runs and where the inverter goes, for a location
    point (x, y): SimpleNamespace with net, driver (End), loads [End] in
    order along the route, rule, grid, lines, adj, dist, parent, nodes
    {load: node}, line / at (the route point nearest point, on that wire's
    centre line), cut (that point), up / down (the tree nodes before and
    past it), past [load text] (the loads past it), upstream (unit vector
    toward the driver along the wire). skip: an instance whose pins are
    not taken as loads (the inverter, once connected). HtreeError when it
    cannot be done."""
    from core.commands import route_net
    net = net_name(net)
    ends = netlist.ends(db, net)
    if not ends:
        raise HtreeError(22, f"ECO: no net {net}")
    drivers = [e for e in ends if e.drives]
    loads = [e for e in ends if e.is_load and e.inst != skip]
    if len(drivers) != 1:
        raise HtreeError(22, f"ECO: net {net} has {len(drivers) or 'no'} driver(s); "
                         f"it needs one")
    if not loads:
        raise HtreeError(22, f"ECO: net {net} has no input pin of an instance on it")
    rule = rule_of(db, net)
    if rule is None:
        raise HtreeError(22, f"ECO: net {net} has no route rule (route it with route_net "
                         f"first)")
    grid = route_net.Grid(db, route_net._rule_layers(db, rule))
    lines, adj = br.graph(db, net, grid.h, grid.v)
    if not lines:
        raise HtreeError(22, f"ECO: net {net} has no signal wires on {grid.h.name} and "
                         f"{grid.v.name}: it is not routed")
    start = br.nearest(adj, where(db, drivers[0]))
    dist, parent = br.tree(adj, start)
    nodes = {e.text: br.nearest(adj, where(db, e)) for e in loads}
    loads.sort(key=lambda e: (dist.get(nodes[e.text], math.inf), e.text))
    px, py = point
    best = None
    for line in lines:                   # the nearest point of a wire's centre line
        along, across = (px, py) if line.horizontal else (py, px)
        a = min(max(along, line.lo), line.hi)
        d = math.hypot(a - along, across - line.c)
        if dist.get(line.at(line.lo)) is None and dist.get(line.at(line.hi)) is None:
            d += 1e9                     # a wire the driver does not reach: last choice
        if best is None or d < best[0] - TOL:
            best = (d, line, a)
    _, line, at = best
    pts = sorted(line.points)
    on = next((p for p in pts if abs(p - at) < TOL), None)
    if on is not None:                   # on a node: the inverter drives what is past it
        down = line.at(on)
        up = parent[down][0] if down in parent else down
    else:
        a = max(p for p in pts if p < at)
        b = min(p for p in pts if p > at)
        ka, kb = line.at(a), line.at(b)
        if parent.get(kb, (None,))[0] == ka:
            up, down = ka, kb
        elif parent.get(ka, (None,))[0] == kb:
            up, down = kb, ka
        else:                            # a wire off the tree (a loop): by distance
            up, down = sorted((ka, kb), key=lambda k: dist.get(k, math.inf))
    past = [e.text for e in loads if nodes[e.text] in dist and
            down in _chain(parent, nodes[e.text])]
    ux, uy = up[0] - down[0], up[1] - down[1]
    if abs(ux) + abs(uy) < TOL:          # the driver's own node: away from the first load
        ux, uy = (-1.0, 0.0) if line.horizontal else (0.0, -1.0)
    upstream = (math.copysign(1.0, ux), 0.0) if abs(ux) >= abs(uy) else \
        (0.0, math.copysign(1.0, uy))
    cut = (at, line.c) if line.horizontal else (line.c, at)
    return SimpleNamespace(net=net, driver=drivers[0], loads=loads, rule=rule, grid=grid,
                           lines=lines, adj=adj, dist=dist, parent=parent, nodes=nodes,
                           line=line, at=at, cut=cut, up=up, down=down, past=past,
                           upstream=upstream, start=start)


def free_name(db, receiver, pin_out):
    """<receiver>_eco_<n>, the first n with no instance of that name and no
    net <name>_<pin_out>."""
    from core.commands.add_buffer_on_net import _used
    insts = set(db.inst_names())
    nets = set(netlist.spine_nets(db)) | set(netlist.roots(db).values()) | \
        {r["net"] for r in db.connection_rows() if r["net"]} | set(netlist.by_net(db))
    n = 1
    while _used(db, f"{receiver}_eco_{n}", pin_out, insts, nets):
        n += 1
    return f"{receiver}_eco_{n}"


def placement(db, a, ref):
    """(lower-left x, y, orientation) of ref centred on the cut point, its
    input pin on the driver's side of its output pin."""
    from core.commands.add_buffer_on_net import _pin_offset
    from core.commands.write_def import cell_pin
    cell = db.lib_cell_row(ref)
    if cell is None or not cell["size_x"]:
        raise HtreeError(22, f"ECO: no library cell {ref} with a SIZE (read_lef)")
    pin_in, pin_out = cell_pin(db, ref, "in"), cell_pin(db, ref, "out")
    if not pin_in or not pin_out:
        raise HtreeError(22, f"ECO: cell {ref} needs a signal input and output pin")
    orient = br.orient_for(db, cell, pin_in, pin_out, a.upstream, _pin_offset)
    grid_um = db.tech_row()["manufacturing_grid"] if db.has_tech() else None
    snap = (lambda v: round(round(v / grid_um) * grid_um, 6)) if grid_um else \
        (lambda v: round(v, 6))
    return (snap(a.cut[0] - cell["size_x"] / 2), snap(a.cut[1] - cell["size_y"] / 2), orient,
            pin_in, pin_out)


def commands(db, a, ref, name, picked, spec_name, rule_from):
    """The commands of the ECO before the cut, and those after it:
    ([create_inst, connect_pin x2, legalize_placement, route_pin],
    [route_net on the net, route_net on the inverter's net]).
    rule_from: 'driver' (the net's rule) or 'receiver' (the rule of the net
    the first picked load drives, else the net's)."""
    x, y, orient, pin_in, pin_out = placement(db, a, ref)
    before = [f"create_inst -ref_cell {ref} -location {{{_num(x)} {_num(y)}}} -name {name} "
              f"-orient {orient}",
              f"connect_pin -from {a.net} -to {name}/{pin_in}",
              f"connect_pin -from {name}/{pin_out} -to {{{' '.join(picked)}}} -disconnect"]
    if db.has_site_rows():
        before.append(f"legalize_placement -inst {name}")
    before.append(f"route_pin -inst {name}" + (f" -spec_name {spec_name}" if spec_name else ""))
    like = a.net
    if rule_from == "receiver":
        got = output_net(db, picked[0].partition("/")[0])
        if got and rule_of(db, got) and db.net_wire_rows(got):
            like = got
    new_net = f"{name}_{pin_out}"
    after = [route_command(db, a.net), route_command(db, new_net, like)]
    return before, after, new_net


def cut(session, a, inv, new_net, picked):
    """a: analyse() of the net before the ECO's commands. Cut the net's wires at the inverter inv (placed and pin routed) and
    put the pieces past it on new_net; take off the branch of a load whose
    net changes against the way the route runs. Every piece is held fixed;
    returns [(row id, keep fixed)] for release() after route_net."""
    db, out = session.db, session.out
    # a: taken before the commands. The wires are the same (connect_pin and
    # route_pin add none), and the loads are those of the net before connect_pin
    line, picked = a.line, set(picked)
    box = objects.inst_bbox(db, db.inst_row(inv))
    centre = ((box[0] + box[2]) / 2) if line.horizontal else ((box[1] + box[3]) / 2)
    edge_lo, edge_hi = sorted(((a.up[0] if line.horizontal else a.up[1]),
                               (a.down[0] if line.horizontal else a.down[1])))
    at = min(max(centre, edge_lo), edge_hi)
    if a.up == a.down:
        at = a.at
    under = {}                           # node -> loads at or past it
    for text, node in a.nodes.items():
        if node in a.dist:
            for k in _chain(a.parent, node):
                under.setdefault(k, set()).add(text)
    past = {k for k in a.dist if a.down in _chain(a.parent, k)}
    for ln in a.lines:
        ln.spans = []
    for k, (p, ln) in a.parent.items():  # each tree edge: on the net, or past the inverter
        if ln is None:
            continue
        pa, pk = (p[0], k[0]) if ln.horizontal else (p[1], k[1])
        if ln is line and k == a.down and p == a.up and a.up != a.down:
            ln.spans += [(min(pa, at), max(pa, at), None), (min(at, pk), max(at, pk), new_net)]
        else:
            # the wire into the cut node itself stays on the net (inverter on a node)
            ln.spans.append((min(pa, pk), max(pa, pk),
                             new_net if k in past and k != a.down else None))
    for ln in a.lines:                   # wires off the tree: the label of an end
        if not ln.spans:
            k = ln.at(ln.lo) if ln.at(ln.lo) in a.dist else ln.at(ln.hi)
            ln.spans.append((ln.lo, ln.hi, new_net if k in past else None))
    gaps = {id(ln): [] for ln in a.lines}
    g = br.gap(db, SimpleNamespace(name=inv, line=line), a.grid)
    for ln in a.lines:
        if ln.horizontal == line.horizontal and abs(ln.c - line.c) < TOL and \
                ln.row["layer"] == line.row["layer"]:
            gaps[id(ln)].append(g)
    turns = br.junctions_in(a.adj, line, *g)
    if turns:
        warn(261, f"ECO: {inv} is cut out of {a.net} where its route turns or branches "
             f"({' '.join(f'{{{_num(x)} {_num(y)}}}' for x, y in turns)}): route_net joins "
             f"the pieces again", out)
    def take(ln, p, k):
        """Cut the tree edge p-k away from wire ln (to the wire's end when
        the edge reaches the end of its centre line)."""
        lo, hi = sorted(((p[0], k[0]) if ln.horizontal else (p[1], k[1])))
        if abs(lo - ln.lo) < TOL:
            lo = -math.inf               # the end of the wire past its centre line too
        if abs(hi - ln.hi) < TOL:
            hi = math.inf
        gaps[id(ln)].append((lo, hi))

    off, shared = [], []
    for text, node in a.nodes.items():   # a load whose net changes against the route
        if node not in a.dist or (text in picked) == (text in a.past):
            continue
        k, gone = node, {node}
        while k in a.parent and under.get(k) == {text}:
            p, ln = a.parent[k]
            if ln is not None:
                take(ln, p, k)
            gone.add(p)
            k = p
        took = len(gone) > 1
        while True:                      # and the dead ends hanging off it (no load past)
            more = [(p, k, ln) for k, (p, ln) in a.parent.items()
                    if p in gone and k not in gone and k not in under]
            if not more:
                break
            for p, k, ln in more:
                if ln is not None:
                    take(ln, p, k)
                gone.add(k)
        (off if took else shared).append(text)
    if off:
        info(f"ECO: branch taken off for {' '.join(off)} (its net changes against the "
             f"route): route_net routes it again", out)
    if shared:
        warn(261, f"ECO: {' '.join(shared)}: the route to it goes on to other loads, so no "
             f"branch of its own could be taken off; its pin route may short the wire of "
             f"its old net (check_drc)", out)
    old = [ln.row for ln in a.lines]
    was_fixed = {r["id"] for r in old if r["status"] == "fixed"}
    new_rows = []
    for ln in a.lines:
        for p1, p2, lab in br.pieces(ln, gaps[id(ln)]):
            if p2 - p1 > TOL:
                new_rows.append((lab or a.net, ln.row["layer"],
                                 br.text(br.piece_rect(ln, p1, p2)), ln.row["id"] in was_fixed))
    db.delete_wires([("net_wire", r["id"]) for r in old])
    auto_via.drop(db, [f"net_wire:{a.net}/{r['seq']}" for r in old])
    made = db.add_net_wires([(n, "wire", layer, rect, None, None)
                             for n, layer, rect, _ in new_rows])
    held = [(db.net_wire_row(n, seq)["id"], keep) for (n, seq), (_, _, _, keep)
            in zip(made, new_rows)]
    for r in db.net_wire_rows(a.net):    # the stubs stay as they are
        if r["kind"] in STUB_KINDS and r["status"] != "fixed":
            held.append((r["id"], False))
    for k, _ in held:
        db.set_wire_fixed(k, True)
    moved = sum(1 for r in new_rows if r[0] == new_net)
    info(f"ECO: {a.net}: its {len(old)} wire(s) cut at {inv} into {len(new_rows)} piece(s), "
         f"{moved} on {new_net}; route_net joins them to the pins", out)
    return held


def release(db, held):
    """Free the pieces cut() held, but those cut from a fixed wire."""
    for k, keep in held:
        if not keep and db.conn.execute("SELECT 1 FROM net_wire WHERE id = ?",
                                        (k,)).fetchone():
            db.set_wire_fixed(k, False)
