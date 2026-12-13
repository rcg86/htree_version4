"""legalize_placement -strict: a cell not of a spine keeps clear of the
routing there (stubs, other nets' routes, ports, the boundary) by two route
pitches; without -strict only cells are looked at."""

import pytest

pytest.importorskip("scipy")

from core import objects
from core.commands import legalize_placement as lp
from test_connect_spine import l_die
from test_route_pin import out_of


def box_of(s, name):
    return objects.inst_bbox(s.db, s.db.inst_row(name))


def gap(a, b):
    """x + y distance between two boxes (0 when they touch or overlap)."""
    return max(b[0] - a[2], a[0] - b[2], 0) + max(b[1] - a[3], a[1] - b[3], 0)


@pytest.fixture
def stubbed(tech_session, write_lef):
    """A buffer b1 sitting on a stub wire of another net (IA, 0.72 wide), with
    a route rule of 0.72 wide, 0.72 spaced (margin 2 * 1.44 = 2.88)."""
    s = l_die(tech_session, write_lef, rows=True)
    s.eval("create_route_rule -name r -layer IA -width 0.72 -spacing 0.72")
    s.eval("create_route_rule -name r -layer IB -width 0.72 -spacing 0.72 -append")
    s.eval("create_inst -name b1 -ref_cell INV_RP -location {20 20}")
    s.eval("legalize_placement -inst b1")
    b = box_of(s, "b1")
    cy = (b[1] + b[3]) / 2
    stub = (b[0] - 20, cy - 0.36, b[2] + 20, cy + 0.36)
    s.db.set_net_wires("leaf_net", [("stub", "IA", " ".join(f"{v:g}" for v in stub))],
                       stub=True)
    out_of(s)
    return s, stub


def test_without_strict_a_cell_on_a_stub_stays(stubbed):
    s, stub = stubbed
    before = box_of(s, "b1")
    s.eval("legalize_placement -inst b1")
    assert box_of(s, "b1") == before
    assert "-strict" not in out_of(s)


def test_strict_moves_the_cell_two_pitches_off_the_stub(stubbed):
    s, stub = stubbed
    s.eval("legalize_placement -inst b1 -strict")
    text = out_of(s)
    b = box_of(s, "b1")
    assert gap(b, stub) >= 2.88 - 1e-6
    assert "kept 2.88 um clear" in text and "HT4-352" not in text
    s.eval("legalize_placement -inst b1 -strict")       # clear now: it stays
    assert box_of(s, "b1") == b


def test_a_cell_of_a_spine_keeps_clear_of_nothing(stubbed):
    s, _ = stubbed
    keep = lp.Routing(s.db)
    spine_cell = next(iter(keep.spine))
    assert keep.clear_for(spine_cell) is None
    assert keep.clear_for("b1") is not None
    assert lp.Routing(s.db, active=False).clear_for("b1") is None


def test_own_net_route_does_not_count_but_its_stub_does(stubbed):
    s, stub = stubbed
    keep = lp.Routing(s.db)
    own = set(keep.pins.get("b1", {}).values())
    clear = keep.clear_for("b1")
    assert not clear(box_of(s, "b1"))                   # the stub (another net's)
    # a stub of its own input net counts too (stubs are never routed again)
    keep.pins["b1"] = {"A": "leaf_net"}
    assert not keep.clear_for("b1")(box_of(s, "b1"))
    # a route wire of its own net does not (routed again after the move)
    s.db.set_net_wires("leaf_net", [], stub=True)
    b = box_of(s, "b1")
    s.db.set_net_wires("leaf_net", [("wire", "IA", " ".join(f"{v:g}" for v in b))])
    keep = lp.Routing(s.db)
    keep.pins["b1"] = {"A": "leaf_net"}
    assert keep.clear_for("b1")(b)
    keep.pins["b1"] = {}                                 # another net's wire: in the way
    assert not keep.clear_for("b1")(b)
    assert own is not None


def test_no_clear_site_near_is_said_and_the_cell_still_placed(stubbed, monkeypatch):
    s, _ = stubbed
    monkeypatch.setattr(lp.Routing, "clear_for", lambda self, name: (lambda box: False)
                        if self.active and name == "b1" else None)
    s.eval("legalize_placement -inst b1 -strict")
    text = out_of(s)
    assert "HT4-352" in text and "b1" in text
    assert s.db.inst_row("b1")["x"] is not None


def test_pin_routes_past_the_cell_keep_clear_too(stubbed):
    """A port-connection wire of another net clear of the cell box by the
    margin, but not of its straps (which reach past the cell): not clear; a
    cell with no pin routes yet takes the reach of another of its ref cell."""
    s, stub = stubbed
    s.db.set_net_wires("leaf_net", [], stub=True)
    s.eval("route_pin -inst b1")
    keep = lp.Routing(s.db)
    dx, dy, _, _ = keep.reach("b1")
    assert dy > 0.5                       # the straps reach past the cell in y
    b = box_of(s, "b1")
    y = b[3] + 2.88 + dy / 2              # clear of the box by the margin, inside the reach
    s.db.set_net_wires("port_net", [("wire", "IA", f"{b[0] - 20:g} {y:g} {b[2] + 20:g} {y + 0.72:g}")])
    clear = lp.Routing(s.db).clear_for("b1")
    assert not clear(b)
    assert clear((b[0], b[1] - 10, b[2], b[3] - 10))      # further off: clear
    # a new cell of the same ref, not routed: the reach of b1
    s.eval("create_inst -name b2 -ref_cell INV_RP -location {60 60}")
    assert lp.Routing(s.db).reach("b2") == pytest.approx(keep.reach("b1"))
    s.eval("legalize_placement -inst b1 -strict")
    w = (b[0] - 20, y, b[2] + 20, y + 0.72)
    for r in s.db.strap_rows("b1"):
        assert gap(tuple(float(v) for v in r["rect"].split()), w) > 0, r["rect"]
