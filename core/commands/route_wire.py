"""route_wire -net <net> -layer <layer> -points {x1 y1 x2 y2} [-width <w>]
[-add_via [-via_level <n>]]: route a net by hand, one straight wire from
(x1, y1) to (x2, y2).

    route_wire -net soc_clk_hor1_fwd_clk_soc_clk_hor1_Y -layer IA -points {2720.52 10055.88 5643.72 10055.88}
    route_wire -net my_net -layer IB -points {100 200 100 350} -width 0.72

The GUI's Edit > Manual Route runs this command: a click starts the wire, a
second click ends it.

The wire is horizontal or vertical (x1 = x2 or y1 = y2). Its width is
-width, else the width of the net's route rule on the layer (set by
route_net -rule), else of any route rule with the layer, else the layer's
WIDTH in the tech LEF. The wire's shape is its centre line widened by half
the width on each side, and lengthened by half the width at each end, so two
wires that meet at a corner overlap in a full square.

The wire is a net wire (net_wire:<net>/<n>, kind wire) as route_net makes:
move_wire, stretch_wire, delete_wire, check_drc, write_def and get_db
<net> .net_wires take it.

Vias. Without -add_via none is added. With -add_via, insert_vias runs on the
net in the wire's area for each routing layer at most -via_level vias away
(default 1) above or below the wire's layer: a crossing of the wire with a
wire, strap, pin wire or pin rectangle of the same net there gets a via, a
stack when the layer is more than one via away. How far two layers are is
counted in cut layers of the via definitions (vias.hop_distance), so level 1
from IA is G2 below and PM and IB above (II_PM and II join IA to them). The net may be any net of the
netlist (a spine net or a net of no spine) or a power net with shapes.

Errors: an unknown net or layer, a wire that is not horizontal or vertical,
or of no length, no width to take, or a wire that leaves the design boundary
(DEF DIEAREA; touching it counts as inside), HT4-347.
"""

from core import netlist
from core.messages import HtreeError, info
from core.options import parse_options

NAME = "route_wire"
SUMMARY = "Route a net by hand: one straight wire on a layer between two points"
# Options and their kind (value | flag), also used by <tab> completion.
OPTIONS = {"-net": "value", "-layer": "value", "-points": "value", "-width": "value",
           "-add_via": "flag", "-via_level": "value"}

BAD = 347                    # ERROR: the wire cannot be made
TOL = 1e-6
USAGE_TEXT = ("Usage: route_wire -net <net> -layer <layer> -points {x1 y1 x2 y2} "
              "[-width <w>] [-add_via [-via_level <n>]]")


def _num(v):
    return f"{v:.4f}".rstrip("0").rstrip(".")


def known_net(db, net):
    """Is net a net of the design: of the netlist (a spine net or a net of
    no spine with pins or a port), or one with shapes (a power net)."""
    if netlist.net_handle(db, net).startswith("spine_net:") or netlist.ends(db, net):
        return True
    ex = db.conn.execute
    return any(ex(f"SELECT 1 FROM {t} WHERE net = ? LIMIT 1", (net,)).fetchone()
               for t in ("net_wire", "strap", "pin_wire"))


def net_width(db, net, layer):
    """The width a wire of net on layer takes with no -width (see the
    module docstring); 0 with none."""
    from core.pin_access import _rule
    return _rule(db, net, layer)[0]


def via_layers(db, layer, level):
    """The routing layers at most level vias from layer (above and below),
    nearest first, then in tech order."""
    from core import vias
    distance = vias.hop_distance(db)
    found = []
    for name in db.layer_names():
        if name == layer or (db.layer_row(name)["type"] or "").upper() != "ROUTING":
            continue
        d = distance(layer, name)
        if d is not None and 1 <= d <= level:
            found.append((d, name))
    return [name for _, name in sorted(found, key=lambda f: f[0])]


def wire_rect(points, width):
    """The shape (x1, y1, x2, y2) of a wire with centre line points
    (x1, y1, x2, y2), widened and lengthened by half the width."""
    x1, y1, x2, y2 = points
    h = width / 2
    return (min(x1, x2) - h, min(y1, y2) - h, max(x1, x2) + h, max(y1, y2) + h)


def run(session, argv):
    opts, _ = parse_options(NAME, argv, OPTIONS)
    missing = [o for o in ("-net", "-layer", "-points") if o not in opts]
    if missing:
        raise HtreeError(BAD, f"{NAME}: give {' '.join(missing)}. {USAGE_TEXT}")
    db = session.db
    net, layer = opts["-net"].strip(), opts["-layer"].strip()
    if not db.has_tech() or db.layer_row(layer) is None:
        raise HtreeError(BAD, f"{NAME}: no layer {layer} in the tech (read_tech)")
    if (db.layer_row(layer)["type"] or "").upper() != "ROUTING":
        raise HtreeError(BAD, f"{NAME}: {layer} is not a routing layer")
    if not known_net(db, net):
        raise HtreeError(BAD, f"{NAME}: no net {net} in the design")
    try:
        pts = [float(v) for v in session.split_list(opts["-points"])]
    except ValueError:
        pts = []
    if len(pts) != 4:
        raise HtreeError(BAD, f"{NAME}: -points takes 4 numbers {{x1 y1 x2 y2}}. {USAGE_TEXT}")
    x1, y1, x2, y2 = pts
    if abs(x1 - x2) > TOL and abs(y1 - y2) > TOL:
        raise HtreeError(BAD, f"{NAME}: the wire is not horizontal or vertical "
                         f"({_num(x1)} {_num(y1)}) ({_num(x2)} {_num(y2)})")
    if abs(x1 - x2) <= TOL and abs(y1 - y2) <= TOL:
        raise HtreeError(BAD, f"{NAME}: the two points are the same: the wire has no length")
    if "-width" in opts:
        try:
            width = float(opts["-width"])
        except ValueError:
            width = 0.0
        if width <= 0:
            raise HtreeError(BAD, f"{NAME}: -width must be a number > 0")
    else:
        width = net_width(db, net, layer)
        if width <= 0:
            raise HtreeError(BAD, f"{NAME}: no width for {net} on {layer}: give -width, a "
                             f"route rule with {layer} (create_route_rule) or a WIDTH in "
                             f"the tech LEF")
    level = 1
    if "-via_level" in opts:
        if not opts["-add_via"]:
            raise HtreeError(BAD, f"{NAME}: -via_level goes with -add_via. {USAGE_TEXT}")
        try:
            level = int(opts["-via_level"])
        except ValueError:
            level = 0
        if level < 1:
            raise HtreeError(BAD, f"{NAME}: -via_level must be a whole number >= 1")
    rect = wire_rect(pts, width)
    boundary = [float(v) for v in ((db.design_row() or {"boundary": ""})["boundary"]
                                   or "").split()] if db.has_design() else []
    if len(boundary) >= 6:
        from core.commands.route_net import Fence
        if not Fence(boundary).holds(rect):
            raise HtreeError(BAD, f"{NAME}: the wire {{{' '.join(_num(v) for v in rect)}}} "
                             f"leaves the design boundary (DIEAREA)")
    text = " ".join(_num(v) for v in rect)
    (_, seq), = db.add_net_wires([(net, "wire", layer, text, None, None)])
    handle = f"net_wire:{net}/{seq}"
    length = abs(x2 - x1) + abs(y2 - y1)
    info(f"{NAME}: {handle} on {layer}, width {_num(width)}, length {_num(length)} um, "
         f"{{{text}}}")
    if opts["-add_via"]:
        _add_vias(session, net, layer, level, text, handle)
    return handle


def _add_vias(session, net, layer, level, area, wire):
    """insert_vias on net in the wire's area, the wire's layer with each
    layer at most level vias away: the crossings of the wire only, and no
    via insert_vias made before is removed (insert_vias.run wire=)."""
    from core import vias
    from core.commands import insert_vias
    db = session.db
    others = via_layers(db, layer, level)
    if not others:
        info(f"{NAME}: -add_via: no routing layer within {level} via(s) of {layer}")
        return
    info(f"{NAME}: -add_via (level {level}): crossings of {net} on {layer} with "
         f"{' '.join(others)}")
    tech = vias.tech_layers(db)
    before = len(vias.rows(db, net))
    for other in others:
        bottom, top = sorted((layer, other), key=lambda n: tech[n][0])
        insert_vias.run(session, ["-top_layer", top, "-bottom_layer", bottom,
                                  "-nets", net, "-area", area], wire=wire)
    info(f"{NAME}: -add_via: {net} has {len(vias.rows(db, net))} via(s), "
         f"{len(vias.rows(db, net)) - before:+d}")
