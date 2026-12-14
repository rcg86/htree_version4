"""promote_port_to_layer -port <ports> -layer <layer> -width <um>: put ports of
the design on a routing layer, -width wide.

    promote_port_to_layer -port mgt_clk_ctm2_iose_local_clk_25 -layer IB -width 0.72

Each port's shapes (DEF PINS) are replaced by one rectangle on -layer: -width
across the layer's direction (x on a vertical layer, y on a horizontal one),
along it as long as the old shapes were and at least -width; a layer of no
direction gets a -width square. It is centred where the old shapes were, and
moved in just far enough to lie inside the design boundary when it would
stick out (a port on the die edge stays on the edge). Its corners go on the
manufacturing grid.

-snap_to_track: then moved across the layer's direction so its centre line
is on the nearest signal track of the layer (the tracks route_net uses: every
DEF track, or the '-' ones of assign_track_for_route) that keeps it inside
the boundary: a route on that track runs straight onto it.

route_net then reaches the port on that layer: with -layer one of the route
rule's layers the route ends on it, connected, where it ended near the port,
not connected (HT4-266), before. write_def writes the promoted ports in
PINS, with their new shape and layer in place of the old. read_def of the
design gives the port its old shapes again (and write_def leaves it out).

-extend_direction <left|right|top|down>: a route wire of the port's net
(-wire, else the one wire selected) is stretched along itself to the design
boundary in that direction, as stretch_wire does (auto vias, fixed nets
left as they are), and the port is put at that end: on the wire's layer, a
square as wide as the wire (or -width), on the wire's centre line, its
outer edge on the boundary. The port defaults to the port of the wire's
net. Shapes of other nets the stretch runs over are warned (HT4-360).

    promote_port_to_layer -wire net_wire:clk_in/3 -extend_direction top
    promote_port_to_layer -extend_direction left            (the selected wire)
"""

from core import objects, vias
from core.db import _num
from core.messages import HtreeError, info, warn
from core.options import parse_options
from core.placement import rect_in_polygon

NAME = "promote_port_to_layer"
SUMMARY = "Put ports of the design on a routing layer, a given width wide"
# Options and their kind (value | flag), also used by <tab> completion.
OPTIONS = {"-port": "value", "-layer": "value", "-width": "value", "-snap_to_track": "flag",
           "-wire": "value", "-extend_direction": "value", "-pull_back": "value"}
USAGE = ("promote_port_to_layer -port <ports> -layer <layer> -width <um> [-snap_to_track]"
         "  |  promote_port_to_layer -extend_direction <left|right|top|down> [-wire <wire>] "
         "[-port <port>] [-layer <layer>] [-width <um>] [-pull_back <um>]")
# -extend_direction: the edge of the wire that moves (stretch_wire's names)
DIRECTIONS = {"left": "left", "right": "right", "top": "top", "up": "top",
              "down": "bottom", "bottom": "bottom"}

NO_PORT = 315
BAD_LAYER = 316
OUTSIDE = 317                # WARN: the new shape is not inside the design boundary
FAR_TRACK = 318              # WARN: -snap_to_track moved a port more than a track pitch
NOT_EXTENDED = 359           # -extend_direction: the wire / port / direction do not fit
OVER_OTHERS = 360            # WARN: the stretched wire runs over shapes of other nets
NO_VIA = 361                 # WARN: no via fits between the wire and the port's layer
PULL_BACK = 1.0              # -pull_back default: -layer not the wire's, the wire stops
                             # this short of the boundary
OVERLAP_TRIES = 4            # the overlap for the vias: up to this many wire widths
TOL = 1e-6


def run(session, argv):
    opts, _ = parse_options(NAME, argv, OPTIONS)
    db, out = session.db, session.out
    if "-extend_direction" in opts:
        return _extend(session, opts)
    for option in ("-wire", "-pull_back"):
        if option in opts:
            raise HtreeError(1, f"{NAME}: {option} goes with -extend_direction. Usage: {USAGE}")
    missing = [o for o in ("-port", "-layer", "-width") if o not in opts]
    if missing:
        raise HtreeError(1, f"{NAME}: {' '.join(missing)} required. Usage: {USAGE}")
    try:
        width = float(opts["-width"])
    except ValueError:
        width = None
    if width is None or not width > 0:
        raise HtreeError(1, f"{NAME}: -width must be a width in um above 0, got "
                         f"'{opts['-width']}'")
    objects.require_tech(db)
    layer = opts["-layer"].removeprefix("layer:")
    if vias.tech_layers(db).get(layer, (0, ""))[1] != "routing":
        raise HtreeError(BAD_LAYER, f"{NAME}: -layer '{layer}' is not a routing layer of the "
                         f"tech (get_db layers .name)")
    ports = _ports(session, opts["-port"])
    direction = (db.layer_row(layer)["direction"] or "").lower()
    grid = (db.tech_row()["manufacturing_grid"] or 0) if db.has_tech() else 0
    snap = (lambda v: round(round(v / grid) * grid, 6)) if grid else (lambda v: round(v, 6))
    boundary = [float(v) for v in (db.design_row()["boundary"] or "").split()]
    made = []
    for name in ports:
        row = db.port_row(name)
        old = db.port_shape_rows(row["id"])
        v = [float(c) for s in old for c in s["points"].split()]
        if v:
            box = (min(v[0::2]), min(v[1::2]), max(v[0::2]), max(v[1::2]))
        elif row["x"] is not None:
            box = (row["x"], row["y"], row["x"], row["y"])
        else:
            raise HtreeError(NO_PORT, f"{NAME}: port {name} has no shapes and no location "
                             f"(DEF PINS): nowhere to put it")
        cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
        w = width if direction != "horizontal" else max(width, box[2] - box[0])
        h = width if direction != "vertical" else max(width, box[3] - box[1])
        rect = [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2]
        if boundary:                     # moved in off the boundary's bbox, if it sticks out
            bx1, by1 = min(boundary[0::2]), min(boundary[1::2])
            bx2, by2 = max(boundary[0::2]), max(boundary[1::2])
            dx = max(bx1 - rect[0], 0) - max(rect[2] - bx2, 0)
            dy = max(by1 - rect[1], 0) - max(rect[3] - by2, 0)
            rect = [rect[0] + dx, rect[1] + dy, rect[2] + dx, rect[3] + dy]
        on_track = ""
        if opts["-snap_to_track"]:       # its centre line on the nearest signal track
            rect, on_track, moved, pitch = _on_track(db, layer, direction, rect, boundary, name)
            if pitch and abs(moved) > pitch + 1e-6:
                warn(FAR_TRACK, f"{NAME}: port {name}: the nearest {layer} signal track inside "
                     f"the boundary is {_num(round(abs(moved), 6))} um away (the track pitch "
                     f"is {_num(round(pitch, 6))}): the port is moved that far", out)
        rect = [snap(c) for c in rect]
        db.set_port_shapes(row["id"], [(layer, "rect", " ".join(_num(c) for c in rect))],
                           promoted=layer)
        was = ", ".join(dict.fromkeys(s["layer"] for s in old)) or "no shapes"
        info(f"{NAME}: port {name}: on {layer} at {{{' '.join(_num(c) for c in rect)}}}, "
             f"{_num(round(rect[2] - rect[0], 6))} x {_num(round(rect[3] - rect[1], 6))} "
             f"(was {was} {{{' '.join(_num(round(c, 6)) for c in box)}}}){on_track}", out)
        if boundary and not rect_in_polygon(tuple(rect), boundary):
            warn(OUTSIDE, f"{NAME}: port {name}: its shape on {layer} is not inside the design "
                 f"boundary", out)
        made.append(f"port:{db.design_row()['name']}/{name}")
    return tuple(made)


def _on_track(db, layer, direction, rect, boundary, name):
    """rect moved across the layer's direction so its centre line is on the
    nearest signal track of the layer (route_net's: every DEF track, or the
    '-' ones of assign_track_for_route) that keeps it inside the boundary's
    bbox; (rect, the words for the report, how far it moved, the pitch of
    the signal tracks)."""
    from core.commands import route_net
    if direction not in ("horizontal", "vertical"):
        raise HtreeError(1, f"{NAME}: -snap_to_track: {layer} has no direction, so no tracks "
                         f"to snap port {name} to")
    axis = "x" if direction == "vertical" else "y"
    try:
        tracks = route_net._signal_tracks(db, layer, axis)
    except HtreeError as exc:
        raise HtreeError(exc.msg_id, exc.text.replace("route_net:", f"{NAME}: -snap_to_track:"))
    k = 0 if axis == "x" else 1
    c, half = (rect[k] + rect[k + 2]) / 2, (rect[k + 2] - rect[k]) / 2
    lo = min(boundary[k::2]) if boundary else None
    hi = max(boundary[k::2]) if boundary else None
    fits = [p for p in tracks if lo is None or (p - half >= lo - 1e-6 and p + half <= hi + 1e-6)]
    if not fits:
        raise HtreeError(1, f"{NAME}: -snap_to_track: no signal track of {layer} keeps port "
                         f"{name} inside the design boundary")
    at = min(fits, key=lambda p: (abs(p - c), p))
    rect = list(rect)
    rect[k], rect[k + 2] = at - half, at + half
    pitch = min((b - a for a, b in zip(tracks, tracks[1:])), default=0.0)
    return rect, (f", on the {layer} signal track at {axis} {_num(round(at, 6))} (moved "
                  f"{_num(round(at - c, 6))})"), at - c, pitch


def _ports(session, text):
    """The port names of -port: names or port:<design>/<name> handles."""
    db = session.db
    words = session.split_list(text)
    if not words:
        raise HtreeError(1, f"{NAME}: -port is empty")
    names = []
    for word in words:
        name = word.rpartition("/")[2] if word.startswith("port:") else word
        if not db.has_design() or db.port_row(name) is None:
            raise HtreeError(NO_PORT, f"{NAME}: no port '{word}' of the design (get_db ports "
                             f"lists them)")
        names += [name] if name not in names else []
    return names


def _extend(session, opts):
    """-extend_direction: the wire stretched to the boundary, the port at its end."""
    from core import auto_via, route_status
    from core.commands import stretch_wire
    from core.commands.move_wire import check_tracks, rect_of, rect_text, wire_rows
    db, out = session.db, session.out
    word = opts["-extend_direction"].lower()
    if word not in DIRECTIONS:
        raise HtreeError(1, f"{NAME}: -extend_direction must be left, right, top or down, got "
                         f"'{opts['-extend_direction']}'")
    if opts["-snap_to_track"]:
        raise HtreeError(1, f"{NAME}: -snap_to_track does not go with -extend_direction (the "
                         f"port goes on the wire's centre line)")
    edge = DIRECTIONS[word]
    objects.require_tech(db)
    if "-wire" in opts:
        text = opts["-wire"]
    else:
        picked = [h for h in objects.selected(db) if objects.is_handle(h)
                  and objects.obj_type(h) in objects.WIRE_TABLES]
        if len(picked) != 1:
            raise HtreeError(1, f"{NAME}: -extend_direction: give -wire, or select one wire "
                             f"({len(picked)} selected)")
        text = picked[0]
    rows = wire_rows(session, text, NAME)
    if len(rows) != 1:
        raise HtreeError(1, f"{NAME}: -extend_direction: one wire at a time, got {len(rows)}")
    handle, table, row = rows[0]
    layer = row["layer"]
    if table != "net_wire" or "/" in layer or row["kind"] in ("via", "insert_via", "pin_layer"):
        raise HtreeError(NOT_EXTENDED, f"{NAME}: {handle} is not a route wire of a net (a "
                         f"net_wire: on one layer; not a strap, pin wire, crossing box or via)")
    net = auto_via.electrical(table, row)
    if net != row["net"]:
        raise HtreeError(NOT_EXTENDED, f"{NAME}: {handle} is a shield or power extension "
                         f"({net}), not a wire of the net {row['net']}")
    port_layer = opts["-layer"].removeprefix("layer:") if "-layer" in opts else layer
    if vias.tech_layers(db).get(port_layer, (0, ""))[1] != "routing":
        raise HtreeError(BAD_LAYER, f"{NAME}: -layer '{port_layer}' is not a routing layer of "
                         f"the tech (get_db layers .name)")
    pull_back = PULL_BACK
    if "-pull_back" in opts:
        if port_layer == layer:
            raise HtreeError(1, f"{NAME}: -pull_back goes with a -layer other than the wire's "
                             f"({layer}): on its own layer the wire runs to the boundary")
        try:
            pull_back = float(opts["-pull_back"])
        except ValueError:
            pull_back = -1.0
        if not pull_back >= 0:
            raise HtreeError(1, f"{NAME}: -pull_back must be a length in um, 0 or more, got "
                             f"'{opts['-pull_back']}'")
    rect = rect_of(row)
    horizontal = edge in ("left", "right")
    direction = (db.layer_row(layer)["direction"] or "").lower() if db.layer_row(layer) else ""
    along = direction if direction in ("horizontal", "vertical") else \
        ("horizontal" if rect[2] - rect[0] >= rect[3] - rect[1] else "vertical")
    if (along == "horizontal") != horizontal:
        raise HtreeError(NOT_EXTENDED, f"{NAME}: {handle} is a {along} wire ({layer}): it is "
                         f"stretched {'left or right' if along == 'horizontal' else 'top or down'}"
                         f", not {word}")
    # the port: given (on the wire's net), else the wire's net's
    if "-port" in opts:
        names = _ports(session, opts["-port"])
        if len(names) != 1:
            raise HtreeError(1, f"{NAME}: -extend_direction: one port, at the end of the wire")
        name = names[0]
        from core import netlist
        if netlist.port_net(db, name) != row["net"]:
            raise HtreeError(NOT_EXTENDED, f"{NAME}: port {name} is on net "
                             f"{netlist.port_net(db, name)}, not on the wire's net {row['net']}")
    else:
        port = db.port_of_net(row["net"]) if db.has_design() else None
        if port is None:
            raise HtreeError(NO_PORT, f"{NAME}: net {row['net']} of {handle} has no port "
                             f"(give -port)")
        name = port["name"]
    across = (rect[3] - rect[1]) if horizontal else (rect[2] - rect[0])
    width = across
    if "-width" in opts:
        try:
            width = float(opts["-width"])
        except ValueError:
            width = -1.0
        if not width > 0:
            raise HtreeError(1, f"{NAME}: -width must be a width in um above 0, got "
                             f"'{opts['-width']}'")
    boundary = [float(v) for v in (db.design_row()["boundary"] or "").split()] \
        if db.has_design() else []
    if len(boundary) < 8:
        raise HtreeError(NOT_EXTENDED, f"{NAME}: no design boundary (DIEAREA) to extend to")
    to = boundary_hit(boundary, word, rect)
    if to is None:
        raise HtreeError(NOT_EXTENDED, f"{NAME}: {handle} {{{row['rect']}}}: no boundary edge "
                         f"{word} of it (is it inside the design?)")
    if route_status.fixed_shapes(db, rows):
        route_status.skip(NAME, "wire(s) of fixed nets", [handle], out)
        return ""
    k = stretch_wire.EDGES[edge]
    inward = 1 if k < 2 else -1          # from the boundary into the design
    other_layer = port_layer != layer
    end = to + inward * pull_back if other_layer else to
    old = rect[k]
    new = list(rect)
    new[k] = end
    if new[2] - new[0] < TOL or new[3] - new[1] < TOL:
        raise HtreeError(NOT_EXTENDED, f"{NAME}: {handle} {{{row['rect']}}} lies within "
                         f"{_num(pull_back)} um of the boundary: nothing is left of it once "
                         f"pulled back")
    if abs(end - old) > TOL:
        longer = (end - old) * -inward > 0
        db.set_wire_rect(table, row["id"], rect_text(new))
        added, dropped = auto_via.after_stretch(db, handle, rect, tuple(new))
        where = (f"{_num(pull_back)} um short of the design boundary ({_num(round(to, 6))}), "
                 f"for the vias to the port on {port_layer}") if other_layer \
            else "to the design boundary"
        info(f"{NAME}: {handle} {edge} edge {_num(round(old, 6))} -> {_num(round(end, 6))} "
             f"({'longer' if longer else 'shorter'} by {_num(round(abs(end - old), 6))}), "
             f"{where}", out)
        for text in added:
            info(f"  auto via {text}", out)
        if dropped:
            info(f"  auto via(s) no longer on the wire removed: {'; '.join(dropped)}", out)
        if longer:
            gained = (min(old, end), rect[1], max(old, end), rect[3]) if horizontal \
                else (rect[0], min(old, end), rect[2], max(old, end))
            _warn_over(db, handle, net, layer, gained, out)
        check_tracks(db, [handle], out, NAME)
    grid = (db.tech_row()["manufacturing_grid"] or 0) if db.has_tech() else 0
    snap = (lambda v: round(round(v / grid) * grid, 6)) if grid else (lambda v: round(v, 6))
    c = (rect[1] + rect[3]) / 2 if horizontal else (rect[0] + rect[2]) / 2

    def port_box(length):
        """The port: width across, length along from the boundary in."""
        lo, hi = sorted((to, to + inward * length))
        box = [lo, c - width / 2, hi, c + width / 2] if horizontal else \
            [c - width / 2, lo, c + width / 2, hi]
        return [snap(v) for v in box]

    made_vias, g2 = (), None
    if not other_layer:                  # a width x width square at the end
        box = port_box(width)
    else:
        # on port_layer from the boundary in: the pull back, then an overlap with the
        # wire for the vias: the wire's width, more when no via fits on that
        box, made_vias, g2 = _port_on_other_layer(session, handle, row["net"], layer,
                                                  port_layer, across, port_box, pull_back)
    prow = db.port_row(name)
    old_shapes = db.port_shape_rows(prow["id"])
    v = [float(q) for s in old_shapes for q in s["points"].split()]
    was_box = (min(v[0::2]), min(v[1::2]), max(v[0::2]), max(v[1::2])) if v else None
    db.set_port_shapes(prow["id"], [(port_layer, "rect", " ".join(_num(q) for q in box))],
                       promoted=port_layer)
    was = ", ".join(dict.fromkeys(s["layer"] for s in old_shapes)) or "no shapes"
    was_text = f" {{{' '.join(_num(round(q, 6)) for q in was_box)}}}" if was_box else ""
    info(f"{NAME}: port {name}: on {port_layer} at {{{' '.join(_num(q) for q in box)}}}, "
         f"{_num(round(box[2] - box[0], 6))} x {_num(round(box[3] - box[1], 6))} "
         f"(was {was}{was_text}), at the {edge} end of {handle}", out)
    if other_layer:
        info(f"  {g2} on {port_layer} under the port; {len(made_vias)} via(s) from "
             f"{min((layer, port_layer), key=lambda n: vias.tech_layers(db)[n][0])} to "
             f"{max((layer, port_layer), key=lambda n: vias.tech_layers(db)[n][0])} where it "
             f"overlaps {handle}: {' '.join(made_vias)}", out)
        _warn_over(db, g2, net, port_layer, tuple(box), out)
    if not rect_in_polygon(tuple(box), boundary):
        warn(OUTSIDE, f"{NAME}: port {name}: its shape on {port_layer} is not inside the "
             f"design boundary", out)
    return (f"port:{db.design_row()['name']}/{name}",)


def _port_on_other_layer(session, handle, net, layer, port_layer, across, port_box,
                         pull_back):
    """A wire of net on port_layer under the port, from the boundary in by
    pull_back and an overlap with the wire (handle, on layer), and the vias
    between the two layers there (insert_vias on that wire). The overlap is
    the wire's width (across), grown by that much up to OVERLAP_TRIES times
    while no via fits on it. Returns (the port box, the via handles, the
    handle of the wire on port_layer)."""
    from core import auto_via
    from core.commands import insert_vias
    db = session.db
    tech = vias.tech_layers(db)
    bottom, top = sorted((layer, port_layer), key=lambda n: tech[n][0])
    seq = None
    for tries in range(1, OVERLAP_TRIES + 1):
        box = port_box(pull_back + across * tries)
        text = " ".join(_num(q) for q in box)
        if seq is None:
            ((_, seq),) = db.add_net_wires([(net, "wire", port_layer, text, None, None)])
            g2 = f"net_wire:{net}/{seq}"
        else:
            db.set_wire_rect("net_wire", objects.wire_row(db, g2)["id"], text)
        # the vias only where the port's wire overlaps the wire given (no other
        # wire of the net there gets one)
        overlap = auto_via._box(box, vias._rect(objects.wire_row(db, handle)["rect"]))
        if overlap is None:
            continue
        made = insert_vias.run(session, ["-top_layer", top, "-bottom_layer", bottom,
                                         "-nets", net, "-area",
                                         " ".join(_num(q) for q in overlap)], wire=g2)
        if made:
            return box, made, g2
    warn(NO_VIA, f"{NAME}: no via from {bottom} to {top} fits where {g2} on {port_layer} "
         f"overlaps {handle} (overlap up to {_num(round(across * OVERLAP_TRIES, 6))} um tried); "
         f"the port is not connected to the wire", session.out)
    return box, (), g2


def _warn_over(db, handle, net, layer, area, out):
    """Warn about shapes of other nets on layer that area runs over."""
    from core import auto_via
    others = sorted({f"{h} ({n})" for h, n, lay, r in auto_via._shapes(db)
                     if lay == layer and n not in (None, net) and h != handle
                     and r[0] < area[2] - TOL and area[0] < r[2] - TOL
                     and r[1] < area[3] - TOL and area[1] < r[3] - TOL})
    if others:
        warn(OVER_OTHERS, f"{NAME}: {handle} now runs over {len(others)} shape(s) of other "
             f"nets on {layer} (shorts; check_drc): {' '.join(others[:10])}"
             f"{' ...' if len(others) > 10 else ''}", out)


def boundary_hit(boundary, word, rect):
    """Where a ray from the wire rect, along its centre line, first meets the
    boundary polygon (flat x y list) going word (left, right, top|up,
    down|bottom): an x for left / right, a y for top / down; None if no edge
    is that way. The edge the wire is on (or past) counts: a wire on the
    boundary stays there."""
    pts = list(zip(boundary[0::2], boundary[1::2]))
    edges = list(zip(pts, pts[1:] + pts[:1]))
    word = DIRECTIONS[word]
    if word in ("left", "right"):
        y = (rect[1] + rect[3]) / 2
        xs = [a[0] for a, b in edges if abs(a[0] - b[0]) < TOL
              and min(a[1], b[1]) - TOL <= y <= max(a[1], b[1]) + TOL]
        if word == "right":
            xs = [x for x in xs if x >= rect[0] - TOL]
            return min(xs) if xs else None
        xs = [x for x in xs if x <= rect[2] + TOL]
        return max(xs) if xs else None
    x = (rect[0] + rect[2]) / 2
    ys = [a[1] for a, b in edges if abs(a[1] - b[1]) < TOL
          and min(a[0], b[0]) - TOL <= x <= max(a[0], b[0]) + TOL]
    if word == "top":
        ys = [y for y in ys if y >= rect[1] - TOL]
        return min(ys) if ys else None
    ys = [y for y in ys if y <= rect[3] + TOL]
    return max(ys) if ys else None
