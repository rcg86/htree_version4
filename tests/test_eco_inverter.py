"""The GUI ECO form's inverter on a routed net (core/eco_inverter.py): where
it goes, the loads past it, the commands it runs and the wire cut between
route_pin and route_net. The form itself: test_eco_form.py."""

import pytest

pytest.importorskip("scipy")

from core import eco_inverter as eco
from test_add_buffer_on_net import drc_counts, lst, ported, routed_port  # noqa: F401
from test_route_pin import out_of


def run(s, a, ref, name, picked, spec=None, rule_from="driver"):
    """The ECO as the form runs it: the commands, the cut, route_net."""
    before, after, new_net = eco.commands(s.db, a, ref, name, picked, spec, rule_from)
    for cmd in before:
        s.eval(cmd)
    held = eco.cut(s, a, name, new_net, picked)
    try:
        for cmd in after:
            s.eval(cmd)
    finally:
        eco.release(s.db, held)
    return before, after, new_net, out_of(s)


def test_the_point_and_the_loads_past_it(routed_port):
    s = routed_port
    a = eco.analyse(s.db, "net:clk_in", (1.0, 200.0))    # on the trunk: both loads past
    assert a.cut == pytest.approx((1.44, 200.0))
    assert sorted(a.past) == ["d1/A", "sp_L1_inv1/A"]
    assert a.upstream == (0.0, 1.0)                      # the port is up the trunk
    a = eco.analyse(s.db, "clk_in", (25.0, 16.0))        # on the branch to d1
    assert a.cut == pytest.approx((25.0, 15.12))
    assert a.past == ["d1/A"]
    assert a.upstream == (-1.0, 0.0)


def test_name_and_commands(routed_port):
    s = routed_port
    a = eco.analyse(s.db, "clk_in", (25.0, 16.0))
    assert eco.free_name(s.db, "d1", "Y") == "d1_eco_1"
    before, after, new_net = eco.commands(s.db, a, "INV_RP", "d1_eco_1", ["d1/A"],
                                          "vertical_routing", "driver")
    assert before[0].startswith("create_inst -ref_cell INV_RP -location {")
    assert before[0].endswith("-name d1_eco_1 -orient N") or \
        before[0].endswith("-name d1_eco_1 -orient FS")
    assert before[1:3] == ["connect_pin -from clk_in -to d1_eco_1/A",
                           "connect_pin -from d1_eco_1/Y -to {d1/A} -disconnect"]
    assert before[-1] == "route_pin -inst d1_eco_1 -spec_name vertical_routing"
    assert after == ["route_net -net clk_in -rule r", "route_net -net d1_eco_1_Y -rule r"]
    assert new_net == "d1_eco_1_Y"


def test_inverter_on_the_branch(routed_port):
    s = routed_port
    base = drc_counts(s)
    a = eco.analyse(s.db, "clk_in", (25.0, 16.0))
    *_, text = run(s, a, "INV_RP", "d1_eco_1", ["d1/A"])
    assert not any(f"HT4-17{k}" in text for k in (0, 1, 2, 4, 7)), text
    assert set(lst(s, "get_db net:d1_eco_1_Y .pins")) == {"pin:d1_eco_1/Y", "pin:d1/A"}
    assert "pin:d1_eco_1/A" in lst(s, "get_db net:clk_in .pins")
    assert "pin:d1/A" not in lst(s, "get_db net:clk_in .pins")
    assert [r for r in s.db.net_wire_rows("d1_eco_1_Y") if r["kind"] == "wire"]
    assert not [r for r in s.db.net_wire_rows("d1_eco_1_Y") + s.db.net_wire_rows("clk_in")
                if r["status"] == "fixed"]                # released again
    assert drc_counts(s) == base, text


def test_picked_load_before_the_point(routed_port):
    """Picked against the route: the root is before a point on the branch,
    its branch comes off clk_in and route_net routes it to the inverter."""
    s = routed_port
    base = drc_counts(s)
    a = eco.analyse(s.db, "clk_in", (25.0, 16.0))
    *_, text = run(s, a, "INV_RP", "d1_eco_1", ["d1/A", "sp_L1_inv1/A"])
    assert "branch taken off for sp_L1_inv1/A" in text
    assert not any(f"HT4-17{k}" in text for k in (0, 1, 2, 4, 7)), text
    assert set(lst(s, "get_db net:d1_eco_1_Y .pins")) == \
        {"pin:d1_eco_1/Y", "pin:d1/A", "pin:sp_L1_inv1/A"}
    s.eval("check_drc -check_open_only -net {clk_in d1_eco_1_Y}")
    report = out_of(s)
    assert "open" in report
    assert not [l for l in report.splitlines() if l.startswith("  open") and
                not l.rstrip().endswith(" 0")], report
    assert drc_counts(s) == base, text


def test_on_the_trunk_both_loads(routed_port):
    s = routed_port
    base = drc_counts(s)
    a = eco.analyse(s.db, "clk_in", (1.44, 200.0))
    *_, text = run(s, a, "INV_RP", "sp_L1_inv1_eco_1", a.past)
    assert not any(f"HT4-17{k}" in text for k in (0, 1, 2, 4, 7)), text
    assert lst(s, "get_db net:clk_in .pins") == ["pin:sp_L1_inv1_eco_1/A"]
    assert set(lst(s, "get_db net:sp_L1_inv1_eco_1_Y .pins")) == \
        {"pin:sp_L1_inv1_eco_1/Y", "pin:sp_L1_inv1/A", "pin:d1/A"}
    assert drc_counts(s) == base, text


def test_a_load_past_the_point_left_on_the_net(routed_port):
    """d1 is past a point on the trunk but not picked: its branch comes off
    the inverter's net and route_net routes it back on clk_in."""
    s = routed_port
    base = drc_counts(s)
    a = eco.analyse(s.db, "clk_in", (1.44, 200.0))
    *_, text = run(s, a, "INV_RP", "sp_L1_inv1_eco_1", ["sp_L1_inv1/A"])
    assert "branch taken off for d1/A" in text
    assert not any(f"HT4-17{k}" in text for k in (0, 1, 2, 4, 7)), text
    assert set(lst(s, "get_db net:clk_in .pins")) == {"pin:sp_L1_inv1_eco_1/A", "pin:d1/A"}
    assert drc_counts(s) == base, text


def test_unrouted_net_is_refused(ported):
    with pytest.raises(Exception, match="not routed|no route rule"):
        eco.analyse(ported.db, "clk_in", (0, 0))
