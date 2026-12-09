"""The routed length of a net from its driver to one of its loads, along its
wires (all_fanout -num_paths: the table of a path).

A net's signal wires (net_wire kind wire, and the wires of its stubs: a
leaf net's route runs along them) are taken as centre lines: a
horizontal wire (wider than tall) runs along its middle y from x1 + w/2 to
x2 - w/2, a vertical one the other way round. Two wires of the net whose
shapes overlap are joined where their centre lines meet (on the same layer,
or on two layers: route_net puts a crossing box there). A pin is reached
where a wire overlaps one of its shapes (its straps on the net, its pin
wire), at the point of the wire nearest the middle of that shape; a port at
the point nearest the port. The length from driver to load is the shortest
way along the centre lines (Dijkstra), split by layer. A stub is reached
at the first point of its wires the way comes to (where the net taps it). Shields, crossing
boxes, straps and pin wires add no length."""

import heapq
from collections import defaultdict

TOL = 1e-6
PORT_REACH = 1.5         # um: a wire this near a port's location reaches it


def _rect(text):
    return tuple(float(v) for v in text.split())


def _overlap(a, b, grow=0.0):
    return a[0] - grow <= b[2] + TOL and b[0] - grow <= a[2] + TOL and \
        a[1] - grow <= b[3] + TOL and b[1] - grow <= a[3] + TOL


class Seg:
    """A wire as a centre line: along x (horizontal) or y, at c, lo .. hi."""

    def __init__(self, layer, rect):
        x1, y1, x2, y2 = rect
        self.layer, self.rect = layer, rect
        self.horizontal = (x2 - x1) >= (y2 - y1)
        if self.horizontal:
            h = (y2 - y1) / 2
            self.c, lo, hi = (y1 + y2) / 2, x1 + h, x2 - h
        else:
            h = (x2 - x1) / 2
            self.c, lo, hi = (x1 + x2) / 2, y1 + h, y2 - h
        if lo > hi:                      # shorter than it is wide: a point
            lo = hi = (lo + hi) / 2
        self.lo, self.hi = lo, hi

    def at(self, x, y):
        """The point of the centre line nearest (x, y), as its coordinate along."""
        return min(max(x if self.horizontal else y, self.lo), self.hi)


class NetRoute:
    """The centre-line graph of one net's signal wires."""

    def __init__(self, db, net):
        rows = [r for r in db.net_wire_rows(net) if r["kind"] == "wire"] + \
            [r for r in db.stub_wire_rows(net) if r["kind"] == "stub"]
        self.segs = [Seg(r["layer"], _rect(r["rect"])) for r in rows
                     if "/" not in (r["layer"] or "")]
        self.points = defaultdict(set)   # seg index -> coordinates along it
        self.joins = defaultdict(list)   # (seg, t) -> [(seg, t)]: the same point
        for i, a in enumerate(self.segs):
            self.points[i].update((a.lo, a.hi))
        for i, a in enumerate(self.segs):
            for j in range(i + 1, len(self.segs)):
                b = self.segs[j]
                if not _overlap(a.rect, b.rect):
                    continue
                if a.horizontal != b.horizontal:
                    h, v = (a, b) if a.horizontal else (b, a)
                    ta, tb = (h.at(v.c, 0), v.at(0, h.c)) if a is h else \
                        (v.at(0, h.c), h.at(v.c, 0))
                else:                    # along the same line: where they overlap
                    m = (max(a.lo, b.lo) + min(a.hi, b.hi)) / 2
                    ta, tb = min(max(m, a.lo), a.hi), min(max(m, b.lo), b.hi)
                self._join((i, ta), (j, tb))

    def _join(self, p, q):
        self.points[p[0]].add(p[1])
        self.points[q[0]].add(q[1])
        self.joins[p].append(q)
        self.joins[q].append(p)

    def reach(self, rects, grow=0.0):
        """[(seg, t)]: where the wires reach the shapes rects."""
        found = []
        for i, s in enumerate(self.segs):
            for r in rects:
                if _overlap(s.rect, r, grow):
                    p = (i, s.at((r[0] + r[2]) / 2, (r[1] + r[3]) / 2))
                    self.points[i].add(p[1])
                    found.append(p)
        return found

    def whole(self, rects):
        """[(seg, t)]: every point of the wires that are rects (a stub's)."""
        segs = {i for i, s in enumerate(self.segs)
                for r in rects if all(abs(a - b) < TOL for a, b in zip(s.rect, r))}
        return [(i, t) for i in segs for t in self.points[i]]

    def length(self, starts, ends):
        """(um, {layer: um}) of the shortest way from any of starts to any of
        ends along the wires, or None when none joins them. ends: points, or
        a callable giving them (once starts are placed on the wires)."""
        if callable(ends):
            ends = ends()
        if not starts or not ends:
            return None
        order = {i: sorted(ts) for i, ts in self.points.items()}
        dist, back, heap = {}, {}, []
        for p in starts:
            dist[p] = 0.0
            heapq.heappush(heap, (0.0, p))
        goal = set(ends)
        while heap:
            d, p = heapq.heappop(heap)
            if d > dist.get(p, float("inf")) + TOL:
                continue
            if p in goal:
                return d, self._layers(p, back)
            i, t = p
            ts = order[i]
            k = ts.index(t)
            steps = [((i, ts[n]), abs(ts[n] - t), self.segs[i].layer)
                     for n in (k - 1, k + 1) if 0 <= n < len(ts)]
            steps += [(q, 0.0, None) for q in self.joins.get(p, ())]
            for q, w, layer in steps:
                if d + w < dist.get(q, float("inf")) - TOL:
                    dist[q] = d + w
                    back[q] = (p, w, layer)
                    heapq.heappush(heap, (d + w, q))
        return None

    @staticmethod
    def _layers(p, back):
        found = defaultdict(float)
        while p in back:
            p, w, layer = back[p]
            if layer is not None:
                found[layer] += w
        return dict(found)


def pin_rects(db, inst, pin, net):
    """The shapes a route reaches a pin on: the instance's straps on net and
    the pin's pin wire."""
    rects = [_rect(r["rect"]) for r in db.strap_rows(inst) if r["net"] == net and r["rect"]]
    w = db.pin_wire_row(inst, pin)
    if w is not None and w["rect"]:
        rects.append(_rect(w["rect"]))
    return rects


def port_rects(db, name):
    row = db.port_row(name)
    if row is None or row["x"] is None:
        return []
    return [(row["x"], row["y"], row["x"], row["y"])]


def stub_rects(db, net, spine, stub):
    """The shapes of the stub wires of the stub (stub_wires)."""
    return [rect for _, rect in stub_wires(db, net, spine, stub)]


def stub_length(wires):
    """(um, {layer: um}) of a stub's wires [(layer, rect)]: their centre
    lines, and half the width at each end of the stub (an end of a wire no
    other wire of the stub overlaps): a straight stub is as long as its
    wire, a bent one as its centre line from end to end."""
    total, by = 0.0, {}
    for k, (layer, rect) in enumerate(wires):
        seg = Seg(layer, rect)
        half = ((rect[3] - rect[1]) if seg.horizontal else (rect[2] - rect[0])) / 2
        um = seg.hi - seg.lo
        for t in (seg.lo, seg.hi):
            end = (t - half, seg.c - half, t + half, seg.c + half) if seg.horizontal \
                else (seg.c - half, t - half, seg.c + half, t + half)
            if not any(_overlap(end, r) for n, (_, r) in enumerate(wires) if n != k):
                um += half
        total += um
        by[layer] = by.get(layer, 0.0) + um
    return total, by


def stub_wires(db, net, spine, stub):
    """[(layer, rect)]: the stub wires (route_final_stub) of the stub of
    spine a leaf net drives, matched to the stub's centre line along it."""
    srow = db.spine_row(spine)
    pts = next(([float(v) for v in r["points"].split()] for r in
                db.spine_stub_rows(srow["id"]) if r["name"] == stub), None) if srow else None
    rows = [r for r in db.stub_wire_rows(net) if r["kind"] == "stub"]
    every = [(r["layer"], _rect(r["rect"])) for r in rows]
    if not pts:
        return every
    xs, ys = pts[0::2], pts[1::2]
    box = (min(xs) - 10, min(ys) - 10, max(xs) + 10, max(ys) + 10)
    along = (min(xs), min(ys), max(xs), max(ys))
    found = []
    for r in rows:
        rect = _rect(r["rect"])
        vertical = (rect[3] - rect[1]) > (rect[2] - rect[0])
        a = (along[1], along[3]) if vertical else (along[0], along[2])
        b = (rect[1], rect[3]) if vertical else (rect[0], rect[2])
        if _overlap(rect, box) and b[0] < a[1] - TOL and a[0] < b[1] - TOL:
            found.append((r["layer"], rect))
    return found or every
