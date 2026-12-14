"""core/grid_index.py and the fast paths insert_vias takes with it: each must
give what a scan of every box (or one query per net / per via) gives."""

import random

from core import db as dbmod
from core import route_status, vias
from core.commands.get_obj_in_area import _inside
from core.grid_index import MAX_CELLS, GridIndex


def _random_box(rng, span=200.0, size=30.0):
    x, y = rng.uniform(-span, span), rng.uniform(-span, span)
    # some on cell edges exactly, some thin as a wire, some as small as a via
    if rng.random() < 0.3:
        x, y = round(x / 10) * 10, round(y / 10) * 10
    w = rng.choice([rng.uniform(0.01, size), 0.36, 0.72, 10.0])
    h = rng.choice([rng.uniform(0.01, size), 0.36, 0.72, 10.0])
    return (x, y, x + w, y + h)


def test_query_finds_every_overlapping_box_in_order():
    rng = random.Random(7)
    boxes = [_random_box(rng) for _ in range(800)]
    grid = GridIndex(10.0)
    for b in boxes:
        grid.add(b)
    for _ in range(400):
        q = _random_box(rng)
        want = [k for k, b in enumerate(boxes) if vias._overlap(q, b)]
        found = grid.query(q)
        assert found == sorted(set(found))                  # ascending, no repeats
        assert [k for k in found if vias._overlap(q, boxes[k])] == want


def test_touching_and_contained_boxes_are_candidates():
    grid = GridIndex(10.0)
    grid.add((0, 0, 10, 10))                 # ends on a cell edge
    grid.add((10, 0, 20, 10))                # starts on it
    grid.add((-100, -100, 100, 100))         # holds the query
    # touching at x = 10: both returned; the exact test decides
    assert grid.query((10, 5, 10.5, 5.5)) == [0, 1, 2]
    # _inside with its tolerance: the area that holds the box is a candidate
    near = [b for b, _ in grid.items((50, 50, 60, 60))]
    assert any(_inside((50, 50, 60, 60), a) for a in near)


def test_huge_boxes_and_queries():
    grid = GridIndex(1.0)
    big = (0, 0, 1000, 1000)                 # more than MAX_CELLS cells: kept apart
    assert 1000 * 1000 > MAX_CELLS
    grid.add((5, 5, 6, 6))
    grid.add(big)
    assert grid.query((500, 500, 501, 501)) == [1]
    assert grid.query((-5000, -5000, 5000, 5000)) == [0, 1]   # a huge query
    assert grid.query((5.5, 5.5, 5.6, 5.6)) == [0, 1]


def test_add_net_wires_bulk_seq_as_one_net_at_a_time(session, monkeypatch):
    """Above BULK_NETS nets the last seq of each is read in one pass: the
    seqs given must be those of the query per net."""
    def fill(s):
        s.db.add_net_wires([(f"n{k}", "wire", "IA", f"0 {k} 1 {k + 0.5}", None, None)
                            for k in range(0, 120, 3)])
        s.db.add_net_wires([("n0", "wire", "IA", "5 5 6 6", None, None)])
        rows = [(f"n{k % 90}", "wire", "IB", f"{k} 0 {k + 0.5} 1", None, None)
                for k in range(200)]
        return s.db.add_net_wires(rows)

    from core.htree_builder import Session
    import io
    bulk = fill(session)
    monkeypatch.setattr(dbmod, "BULK_NETS", 10 ** 9)       # one query per net
    single = fill(Session(out=io.StringIO()))
    assert bulk == single
    assert ("n0", 3) in bulk                                # after the two n0 had


def test_owner_lookup_matches_the_query(session):
    """shape_key with find (owner_lookup) gives the key the per-via query gives."""
    db = session.db
    db.add_net_wires([("a", "wire", "IA", "0 0 1 1", None, None),
                      ("a", "wire", "IA", "0 2 1 3", None, None),
                      ("b_stub", "stub", "IA", "0 4 1 5", None, None)])
    find = route_status.owner_lookup(db)
    for owner in ("net_wire:a/1", "net_wire:a/2", "net_wire:b_stub/1", "net_wire:a/9",
                  "strap:x/1", "pin_wire:x/A"):
        row = {"net": f"auto_via:{owner}", "kind": "insert_via"}
        assert route_status.shape_key(db, "net_wire", row, {}, find) == \
            route_status.shape_key(db, "net_wire", row, {})
