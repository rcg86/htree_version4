"""clear_highlight: the highlight colour off objects, or off every one."""

import pytest

pytest.importorskip("scipy")

from core import highlight
from test_route_pin import err, out_of
from test_vias import _route, routed, via_session  # noqa: F401  (fixtures)

NET = "spine_net:sp/sp_L1_inv1_Y"


def test_clear_a_net_an_instance_then_all(routed):
    s = routed
    s.eval("highlight -object {sp_L1_inv1_Y sp_L2_inv1_Y} -color red")
    s.eval("highlight -object inst:sp_L1_inv1 -color blue")
    out_of(s)
    assert s.eval("clear_highlight -object sp_L1_inv1_Y") == NET
    assert "clear_highlight: colour taken off 1 object(s): spine_net:sp/sp_L1_inv1_Y" \
        in out_of(s)
    assert [h for h, _ in highlight.coloured(s.db)] == \
        ["spine_net:sp/sp_L2_inv1_Y", "inst:sp_L1_inv1"]
    s.eval("clear_highlight -object sp_L1_inv1")                 # an instance by name
    assert [h for h, _ in highlight.coloured(s.db)] == ["spine_net:sp/sp_L2_inv1_Y"]
    s.eval("clear_highlight")
    assert highlight.coloured(s.db) == [] and s.db.highlights == []
    assert "colour taken off every object (1)" in out_of(s)
    s.eval("clear_highlight")
    assert "clear_highlight: nothing was highlighted" in out_of(s)


def test_a_wire_of_a_coloured_net(routed):
    s = routed
    s.eval("highlight -object sp_L1_inv1_Y -color red")
    wire = s.split_list(s.eval("get_db net_wires sp_L1_inv1_Y/*"))[0]
    s.eval(f"clear_highlight -object {wire}")
    assert s.db.highlights[-1] == (wire, None)                  # off the net's colour too
    assert "none of them was highlighted itself" in out_of(s)


def test_errors(routed):
    s = routed
    assert "HT4-291" in err(s, "clear_highlight -object nope")
    assert "clear_highlight: unknown option '-color'" in err(s, "clear_highlight -color red")
    assert s.db.highlights == []                                 # nothing changed
