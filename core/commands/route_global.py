"""route_global -net <nets> -rule <rule>: a quick global route of signal
nets, the path route_net would take drawn as thick lines, to look at and
correct by hand before the real routing.

    route_global -net [get_db nets *L2*] -rule rule1
    route_net -net [get_db nets *L2*] -rule rule1      ;# follows it

The search is route_net's (the same terminals, the signal tracks of the
rule's horizontal and vertical layer, spine spec lanes, the design boundary),
around the real shapes of other nets. What it stores is only the global
route: centre line segments on the signal tracks, one per track run, and the
points where it reaches its pins, straps and stubs. No wire, via, crossing
box, shield, pin route extension or power link is made, and nothing else in
the database changes; check_drc, write_def and the vias never see it.

A net that is routed already (it has route_net wires or crossing boxes; its
route_pin straps, pin wires, extensions and stub wire do not count) is left
as it is, with a warning: delete_route it first. Routing a net again
replaces its global route.

route_net follows a global route as a soft corridor (route_net
-guide_weight). move_wire (Tools > Move, Shift+arrow) moves a segment to
another signal track and keeps the line connected; move_obj and
legalize_placement make the global route of the nets of the cells they move
again. delete_route -global removes it.
"""

import io

from core import global_route, objects
from core.commands import route_net
from core.messages import HtreeError, info, warn
from core.options import parse_options

NAME = "route_global"
SUMMARY = "Route nets globally: thick lines on signal tracks, no vias (a guide for route_net)"
# Options and their kind (value | flag), also used by <tab> completion.
OPTIONS = {"-net": "value", "-rule": "value"}

USAGE = 1
ROUTED = 340
LEFT_BEHIND = 341


def run(session, argv):
    opts, _ = parse_options(NAME, argv, OPTIONS)
    if "-net" not in opts or "-rule" not in opts:
        raise HtreeError(USAGE, "route_global: -net and -rule are required. Usage: "
                         "route_global -net <nets> -rule <route_rule>")
    db = session.db
    objects.require_tech(db)
    try:
        nets = route_net._nets(session, opts["-net"], session.out, NAME)
    except HtreeError as exc:
        raise HtreeError(exc.msg_id, exc.text.replace("route_net", NAME)) from None
    rule = opts["-rule"].removeprefix("route_rule:")
    return route_nets(session, nets, rule, session.out)


def route_nets(session, nets, rule, out, again=False):
    """Make the global route of nets [(spine row or None, net row)] with
    route rule rule; again (a cell moved): the old global route is the guide.
    Returns the handles of the nets given one."""
    db = session.db
    try:
        layers = route_net._rule_layers(db, rule)
    except HtreeError as exc:
        raise HtreeError(exc.msg_id, exc.text.replace("route_net", NAME)) from None
    done = [r for r in nets if global_route.routed(db, r[1]["name"])]
    if done:
        warn(ROUTED, f"{NAME}: net routing exists (route_net), no global route made: "
             f"{' '.join(r['name'] for _, r in done)} (delete_route them first)", out)
    nets = [n for n in nets if n not in done]
    if not nets:
        return ()
    grid = route_net.Grid(db, layers)
    grid.cmd = NAME
    grid.guide_weight = route_net.GUIDE_WEIGHT
    h, v = layers
    if not again:
        info(f"{NAME}: rule {rule}: {h.name} horizontal, {v.name} vertical, signal tracks "
             f"only; no vias, shields or pin route extensions made", out)
    nets = route_net._flow_order(nets)
    quiet = io.StringIO()        # route_net's notes of the pin route extensions: not made here
    pre = route_net._extend_pin_routes(db, grid, nets, quiet)    # where the route ends
    from core import spine_tracks
    spec = [(s, r) for s, r in nets if s is not None and spine_tracks.cell_tracks(db, s["name"])]
    if spec:
        pre["reserved"] = route_net._stub_tracks(db, grid, spec, pre, quiet)
    made = []
    for spine, row in nets:
        name = row["name"]
        terms = route_net.net_terms(db, grid, spine, row, pre, out)
        terms = [_followed(db, t, name, out) for t in terms]
        guide = global_route.Guide(db, name) if again and db.global_route_rows(name) else None
        _, lee = route_net.search(db, grid, spine, row, terms, route_net.VIA_WEIGHT, pre,
                                  guide=guide)
        if not route_net.lee_warnings(name, terms, lee, grid, out):
            continue
        xs, ys = lee.xs, lee.ys
        segs = global_route.segments(lee.edges, xs, ys, h, v)
        layer = lambda n: h.name if n[0] == route_net.H else v.name
        ends, pins = [], []          # (layer, node x, y, driver | end, pin x, y): terminal 0
        for k, n in sorted(lee.reached.items()):     # is the driver's output
            if n is None or terms[k].kind == "fixed":
                continue
            t = terms[k]
            px, py = _pin_point(db, t)
            ends.append((layer(n), xs[n[1]], ys[n[2]], "driver" if k == 0 else "end", px, py))
            width = global_route.pin_width(db, t.inst, t.pin, (px, py)) \
                if t.inst and t.pin else None        # the pin's width; a stub, a port: the rule's
            pins += global_route.pin_pieces((xs[n[1]], ys[n[2]]), (px, py), h.name, v.name,
                                            width or (h.width if n[0] == route_net.H
                                                      else v.width))
        db.set_global_route(name, rule, segs, ends, pins)
        um = sum(global_route.length(s[1:]) for s in segs)
        info(f"  {name}: global route {len(segs)} segment(s), {round(um, 3)} um, "
             f"{len(lee.reached) - len(lee.todo)} of {len(terms)} terminal(s)"
             + (" (made again after the cell move, the old one as its guide)" if again else ""),
             out)
        made.append(f"spine_net:{spine['name']}/{name}" if spine is not None else f"net:{name}")
    return tuple(made)


def _pin_point(db, t):
    """Where terminal t is: the centre of its pin (strap, side or pin
    terminal), its port's, or its stub's point."""
    if t.inst and t.pin and t.kind in ("strap", "side", "pin"):
        return objects.pin_centre(db, t.inst, t.pin)
    if t.point is not None:
        return t.point
    x1, y1, x2, y2 = t.box
    return (x1 + x2) / 2, (y1 + y2) / 2


def _followed(db, t, name, out):
    """t, or the terminal of its pin itself when its pin route (strap or
    side pin wire) no longer lies on its cell (the cell moved alone)."""
    if t.kind not in ("strap", "side") or not t.inst:
        return t
    rect = t.strap if t.kind == "strap" else t.wire
    x1, y1, x2, y2 = objects.inst_bbox(db, db.inst_row(t.inst))
    if rect[0] <= x2 and x1 <= rect[2] and rect[1] <= y2 and y1 <= rect[3]:
        return t
    warn(LEFT_BEHIND, f"{name}: the pin route of {t.inst}/{t.pin} is off its cell (moved "
         f"alone); the global route goes to the pin (route_pin the cell again)", out)
    pin = route_net._pin_terminal(db, t.inst, t.pin)
    pin.direction = None
    return pin


def reroute(session, insts, out):
    """After cells insts moved: the global route of every net on them that
    has one (and no real routing) made again with its kept rule, the old
    one as its guide."""
    db = session.db
    insts = set(insts)
    have = db.global_route_nets()
    if not have or not insts:
        return ()
    found, every = {}, []
    for net in have:             # a net gone since (split, renamed): left out
        try:
            every += route_net._nets(session, net, io.StringIO(), NAME)
        except HtreeError:
            continue
    for spine, row in every:
        if insts & set(route_net._insts(spine, row)) or any(
                r["net"] == row["name"] and r["inst"] in insts for r in db.connection_rows()):
            found.setdefault(db.global_route_rule(row["name"]), []).append((spine, row))
    made = []
    for rule, nets in found.items():
        nets = [n for n in nets if not global_route.routed(db, n[1]["name"])]
        if rule and nets:
            made += route_nets(session, nets, rule, out, again=True)
    return tuple(made)


def pins_now(db):
    """{net: its connected instance pins} of the nets with a global route."""
    from core import netlist
    have = db.global_route_nets()
    if not have:
        return {}
    nets = netlist.by_net(db)
    return {n: frozenset(nets.get(n, ())) for n in have}


def drop_changed(db, before, cmd, out):
    """Remove the global routes of the nets whose pins changed since before
    (pins_now): a net split or joined (add_buffer_on_net, connect_pin) no
    longer has the path its global route shows."""
    if not before:
        return ()
    db.netlist = None
    now = pins_now(db)
    gone = sorted(n for n, pins in before.items() if now.get(n, frozenset()) != pins)
    for n in gone:
        db.delete_global_route(n)
    if gone:
        info(f"{cmd}: the pins of {len(gone)} net(s) changed; their global routes are "
             f"removed (route_global them again): {' '.join(gone)}", out)
    return tuple(gone)
