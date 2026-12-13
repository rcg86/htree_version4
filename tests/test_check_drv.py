"""check_drv -length <um>: the nets whose routed length (.route_length) is
above a limit (2026-12-12)."""

import pytest

pytest.importorskip("scipy")

from test_add_buffer_on_net import ported, routed_port  # noqa: F401  (fixtures)
from test_route_pin import err, out_of


def length(s, handle):
    return float(s.eval(f"get_db {handle} .route_length"))


def test_nets_over_the_length(routed_port):
    s = routed_port
    s.eval("route_net -net sp_L1_inv1_Y -rule r")
    out_of(s)
    clk, sp = length(s, "net:clk_in"), length(s, "spine_net:sp/sp_L1_inv1_Y")
    assert clk > 0 and sp > 0 and clk != sp
    low, high = sorted((clk, sp))
    # below both: both, the longest first
    got = list(s.split_list(s.eval(f"check_drv -length {low / 2}")))
    assert set(got) >= {"clk_in", "sp_L1_inv1_Y"}
    lens = [length(s, f"net:{n}") if not n.startswith("sp_") else
            length(s, f"spine_net:sp/{n}") for n in got]
    assert lens == sorted(lens, reverse=True) and min(lens) > low / 2
    text = out_of(s)
    assert "check_drv:" in text and "clk_in" in text and "sp_L1_inv1_Y" in text
    # between them: the longer only
    got = list(s.split_list(s.eval(f"check_drv -length {(low + high) / 2}")))
    want = "clk_in" if clk > sp else "sp_L1_inv1_Y"
    assert want in got and ({"clk_in", "sp_L1_inv1_Y"} - {want}).isdisjoint(got)
    s.eval(f"show_only -object {{{' '.join(got)}}}")          # the names work there
    s.eval("show_only -show_all")
    out_of(s)
    # above every net: none
    assert s.eval("check_drv -length 1e9") == ""
    assert "0 net(s)" in out_of(s)


def test_errors(routed_port):
    s = routed_port
    assert "-length" in err(s, "check_drv")
    assert "-length" in err(s, "check_drv -length -5")
    assert "-length" in err(s, "check_drv -length abc")
