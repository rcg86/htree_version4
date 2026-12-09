"""Global routes (route_global): the path of a signal net as centre line
segments on the signal tracks of a route rule's two layers, without vias,
crossing boxes or shields. Not a physical shape: route_net follows it as a
soft corridor (Guide), move_wire moves its segments keeping the line
connected (move), the GUI draws it as thick lines.

A segment is horizontal (y1 == y2, on the rule's horizontal layer) or
vertical (x1 == x2, on the vertical layer). The terminal points of the route
(where it reaches its pins, straps and stubs) are kept with it as rows of
kind end, so a moved segment stays joined to them by a jog.
"""

import bisect

from core.db import _num

TOL = 1e-6


def handle(net, seq):
    return f"global_route:{net}/{seq}"


def parse(h):
    """(net, seq) of a global_route:<net>/<seq> handle, or None."""
    if not h.startswith("global_route:"):
        return None
    net, _, seq = h[len("global_route:"):].rpartition("/")
    return (net, int(seq)) if net and seq.isdigit() else None


def box(r):
    return (r["x1"], r["y1"], r["x2"], r["y2"])


def horizontal(b):
    """Is segment b (x1, y1, x2, y2) horizontal (a point counts as one)."""
    return abs(b[1] - b[3]) < TOL


def flat_layer(db, layer):
    """Is layer a horizontal routing layer (its segments run along x)."""
    row = db.layer_row(layer)
    return row is not None and (row["direction"] or "").lower() == "horizontal"


def length(b):
    return abs(b[2] - b[0]) + abs(b[3] - b[1])


def pin_pieces(crossing, pin, h, v, width):
    """The pieces from a pin's centre to the track crossing the route reaches
    it at, width wide (the pin's): along x at the crossing's y (on the
    horizontal layer h), then along y at the pin's x (on the vertical layer
    v). [(layer, x1, y1, x2, y2, width)], none when the pin is at it."""
    (ax, ay), (bx, by) = crossing, pin
    found = []
    if abs(ax - bx) > TOL:
        found.append((h, min(ax, bx), ay, max(ax, bx), ay, width))
    if abs(ay - by) > TOL:
        found.append((v, bx, min(ay, by), bx, max(ay, by), width))
    return found


def pin_width(db, inst, pin, point):
    """The width of a pin (the narrow side of its shape at point, else of
    its largest shape), or None when it has no shapes."""
    from core import objects
    boxes = []
    for _, _, pts in objects.pin_shapes(db, f"pin:{inst}/{pin}"):
        xs, ys = pts[0::2], pts[1::2]
        boxes.append((min(xs), min(ys), max(xs), max(ys)))
    if not boxes:
        return None
    on = [b for b in boxes if b[0] - TOL <= point[0] <= b[2] + TOL
          and b[1] - TOL <= point[1] <= b[3] + TOL]
    b = max(on or boxes, key=lambda b: (b[2] - b[0]) * (b[3] - b[1]))
    return round(min(b[2] - b[0], b[3] - b[1]), 6)


def routed(db, net):
    """True when net has route_net wiring of its own (wires or crossing boxes
    under its name; straps, pin wires, extensions and stub wires do not
    count)."""
    return any(r["kind"] in ("wire", "cross") for r in db.net_wire_rows(net))


def segments(edges, xs, ys, h, v):
    """[(layer, x1, y1, x2, y2)] of a Lee tree's edges: the steps along each
    track merged into segments; layer changes are corners, not shapes."""
    from core.commands.route_net import H
    runs = {}                    # (H | V, track index) -> [(lo, hi)] in coordinates
    for a, b in edges:
        if a[0] != b[0]:
            continue
        layer, i, j = a
        _, i2, j2 = b
        if layer == H:
            runs.setdefault((H, j), []).append(tuple(sorted((xs[i], xs[i2]))))
        else:
            runs.setdefault((layer, i), []).append(tuple(sorted((ys[j], ys[j2]))))
    found = []
    for (layer, k), spans in sorted(runs.items()):
        for lo, hi in _merge(spans):
            if layer == H:
                found.append((h.name, lo, ys[k], hi, ys[k]))
            else:
                found.append((v.name, xs[k], lo, xs[k], hi))
    return found


def _merge(spans):
    out = []
    for lo, hi in sorted(spans):
        if out and lo <= out[-1][1] + TOL:
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))
    return out


class Guide:
    """A net's global route as route_net's soft corridor: its box (the run's
    grid is made to cover it) and the grid nodes on it."""

    def __init__(self, db, net):
        self.segs = [box(r) for r in db.global_route_rows(net)]
        self.box = (min(b[0] for b in self.segs), min(b[1] for b in self.segs),
                    max(b[2] for b in self.segs), max(b[3] for b in self.segs))

    def nodes(self, xs, ys):
        """{(H, i, j)} on its horizontal segments and {(V, i, j)} on its
        vertical ones (by direction, whatever their layer)."""
        from core.commands.route_net import H, V
        found = set()
        for x1, y1, x2, y2 in self.segs:
            if horizontal((x1, y1, x2, y2)):
                for j in _at(ys, y1):
                    found.update((H, i, j) for i in _between(xs, x1, x2))
            if abs(x1 - x2) < TOL:
                for i in _at(xs, x1):
                    found.update((V, i, j) for j in _between(ys, y1, y2))
        return found


def _at(values, c):
    k = bisect.bisect_left(values, c - TOL)
    return [k] if k < len(values) and abs(values[k] - c) < TOL else []


def _between(values, lo, hi):
    return range(bisect.bisect_left(values, lo - TOL), bisect.bisect_right(values, hi + TOL))


def report(lee, xs, ys):
    """(um on the guide, um in all, [(x, y)] where the route leaves it) of a
    Lee run made with a guide."""
    on_guide = lee.guide or set()
    total = on = 0.0
    left = []
    for a, b in sorted(lee.edges):
        if a[0] != b[0]:
            continue
        d = abs(xs[a[1]] - xs[b[1]]) + abs(ys[a[2]] - ys[b[2]])
        total += d
        if a in on_guide and b in on_guide:
            on += d
        else:
            for n in (a, b):
                if n in on_guide:
                    left.append((xs[n[1]], ys[n[2]]))
    return on, total, sorted(set(left))


# -- moving a segment ---------------------------------------------------------

def next_track(db, row, direction):
    """The distance across its length that takes segment row to the next
    signal ('-') track of its layer in direction (up, down: a horizontal
    segment; left, right: a vertical one), or (None, why)."""
    from core.commands.route_net import _signal_tracks
    from core.messages import HtreeError
    b = box(row)
    flat = flat_layer(db, row["layer"])
    if (direction in ("up", "down")) != flat:
        return None, f"a {'horizontal' if flat else 'vertical'} segment moves " \
            f"{'up or down' if flat else 'left or right'}"
    axis = "y" if flat else "x"
    try:
        tracks = _signal_tracks(db, row["layer"], axis)
    except HtreeError as exc:
        return None, exc.text
    c = b[1] if flat else b[0]
    sign = 1 if direction in ("up", "right") else -1
    k = bisect.bisect_right(tracks, c + TOL) if sign > 0 else bisect.bisect_left(tracks, c - TOL) - 1
    if not 0 <= k < len(tracks):
        return None, f"no signal track of {row['layer']} {direction} of {axis} {_num(c)}"
    return round(tracks[k] - c, 6), ""


def snap(db, row, dx, dy):
    """A drag (dx, dy) of segment row as a move across its length onto the
    nearest signal track of its layer (along it: none). Returns the distance
    across, or None (no signal track)."""
    from core.commands.route_net import _signal_tracks
    from core.messages import HtreeError
    b = box(row)
    flat = flat_layer(db, row["layer"])
    c, d = (b[1], dy) if flat else (b[0], dx)
    try:
        tracks = _signal_tracks(db, row["layer"], "y" if flat else "x")
    except HtreeError:
        return None
    k = bisect.bisect_left(tracks, c + d)
    best = min(tracks[max(0, k - 1):k + 1], key=lambda t: abs(t - c - d))
    return round(best - c, 6)


def move(db, net, seq, d):
    """Move segment seq of net's global route d across its length (a
    horizontal one up by d, a vertical one right by d), keeping the line
    connected: every other segment across it that touched its old line has
    its end there moved onto the new line (a corner, or a branch joining it
    along its span), a crossing one is lengthened to reach it; a terminal
    point on it, and the end of a segment on its track touching it, gets a
    jog from there to the new line. Segments left with no length go.
    Returns (changed {seq: box}, added [(layer, box)], removed [seq])."""
    rows = db.global_route_rows(net, kind=None)
    segs = {r["seq"]: box(r) for r in rows if r["kind"] == "seg"}
    layers = {r["seq"]: r["layer"] for r in rows if r["kind"] == "seg"}
    ends = [box(r)[:2] for r in rows if r["kind"] in ("driver", "end")]
    me = segs[seq]
    flats = {s: flat_layer(db, layer) for s, layer in layers.items()}
    flat = flats[seq]
    old = me[1] if flat else me[0]
    new = round(old + d, 6)
    lo, hi = (me[0], me[2]) if flat else (me[1], me[3])
    changed = {seq: (me[0], new, me[2], new) if flat else (new, me[1], new, me[3])}
    other = _other_layer(db, net, layers, flats, flat)

    def on_old(p):               # point (along, across) on the old line of the segment
        return abs(p[1] - old) < TOL and lo - TOL <= p[0] <= hi + TOL

    jogs = []                    # points along the line that need a jog
    for s, b in segs.items():
        if s == seq:
            continue
        if flats[s] == flat:       # on a track parallel to it: joined end to end on its track
            a1, c1, a2 = (b[0], b[1], b[2]) if flat else (b[1], b[0], b[3])
            for p in ((a1, c1), (a2, c1)):
                if on_old(p):
                    jogs.append(p[0])
            continue
        # across it: x of a vertical one (flat), its span in y
        pos, s_lo, s_hi = (b[0], b[1], b[3]) if flat else (b[1], b[0], b[2])
        if not (lo - TOL <= pos <= hi + TOL and s_lo - TOL <= old <= s_hi + TOL):
            continue             # does not touch the old line
        if abs(s_lo - old) < TOL and abs(s_hi - old) < TOL:
            n_lo, n_hi = sorted((old, new))          # a point: becomes the jog
        elif abs(s_lo - old) < TOL:                  # its low end on the line
            n_lo, n_hi = sorted((new, s_hi))
        elif abs(s_hi - old) < TOL:
            n_lo, n_hi = sorted((s_lo, new))
        else:                    # crossing it: reaches the new line too
            n_lo, n_hi = min(s_lo, new), max(s_hi, new)
        changed[s] = (pos, n_lo, pos, n_hi) if flat else (n_lo, pos, n_hi, pos)
    for x, y in ends:
        p = (x, y) if flat else (y, x)
        if on_old(p):
            jogs.append(p[0])
    added = []
    for a in sorted(set(round(a, 6) for a in jogs)):
        if not any(_covers(changed.get(s, b), a, old, new, flat)
                   for s, b in segs.items() if s != seq and flats[s] != flat):
            n_lo, n_hi = sorted((old, new))
            added.append((other, (a, n_lo, a, n_hi) if flat else (n_lo, a, n_hi, a)))
    removed = [s for s, b in changed.items() if length(b) < TOL and s != seq]
    for s in removed:
        del changed[s]
    return changed, added, removed


def _covers(b, a, old, new, flat):
    """Does segment b (across the moved one) already join point a of the old
    line to the new line."""
    pos, s_lo, s_hi = (b[0], b[1], b[3]) if flat else (b[1], b[0], b[2])
    return abs(pos - a) < TOL and s_lo - TOL <= min(old, new) and max(old, new) <= s_hi + TOL


def _other_layer(db, net, layers, flats, flat):
    """The layer of a jog across a horizontal (flat) segment: the net's
    vertical segments' layer, else its rule's vertical layer; and the other
    way round."""
    for s, layer in layers.items():
        if flats[s] != flat:
            return layer
    from core.commands.route_net import _rule_layers
    h, v = _rule_layers(db, db.global_route_rule(net))
    return v.name if flat else h.name
