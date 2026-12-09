"""route_shield: shield routed nets (again) as route_net -shield does, without
routing them again."""

import os

os.environ["QT_QPA_PLATFORM"] = "offscreen"      # before anything imports Qt

import pytest

pytest.importorskip("scipy")

from tkinter import TclError
from test_move_spine import build
from test_route_net import out_of

L2 = "sp_L2_inv1_Y"


def _routed(s, shield):
    for inst in s.split_list(s.eval("get_db insts .name")):
        s.eval(f"route_pin -inst {inst}")
    s.eval("create_route_rule -name w -layer {IA IB} -width 0.72 -spacing 0.72")
    s.eval("route_net -net [get_db nets .name] -rule w" + (" -shield" if shield else ""))
    out_of(s)
    return s


@pytest.fixture
def plain(tech_session, write_lef):
    """The mirrored spine routed with rule w, no shields."""
    return _routed(build(tech_session, write_lef, mirror=True, rows=False), False)


@pytest.fixture
def shielded(tech_session, write_lef):
    """The same, routed with -shield."""
    return _routed(build(tech_session, write_lef, mirror=True, rows=False), True)


def shapes(s, kinds=("shield", "shield_ext", "cross")):
    """{(net, kind, layer, rect, power net)} of the shields and power links
    (crossing boxes on a power net) of every net."""
    return {(r["net"], r["kind"], r["layer"], r["rect"], r["shield_net"])
            for r in s.db.net_wire_rows() if r["kind"] in kinds
            and (r["kind"] != "cross" or r["shield_net"])}


def stretches(s):
    return {(r["owner"], r["inst"], r["seq"], r["kind"]) for r in s.db.stretch_rows()
            if r["kind"] == "shield_ext"}


def test_shields_made_again_are_the_ones_route_net_made(shielded):
    s = shielded
    before, straps = shapes(s), stretches(s)
    assert any(k == "shield" for _, k, *_ in before)
    done = s.eval("route_shield -net [get_db nets .name]")
    text = out_of(s)
    assert L2 in s.split_list(done)
    assert "old shield shape(s) removed" in text
    assert shapes(s) == before
    assert stretches(s) == straps


def test_unshielded_nets_get_shields_and_power_links(plain):
    s = plain
    assert not shapes(s)
    s.eval(f"route_shield -net {L2}")
    text = out_of(s)
    mine = [r for r in s.db.net_wire_rows(L2) if r["kind"] == "shield"]
    assert {r["shield_net"] for r in mine} <= {"VDD", "VSS", "VDD_SOC"}
    assert len(mine) >= 2
    assert f"  {L2} (rule w):" in text
    # only the net given is shielded
    assert {n for n, *_ in shapes(s)} == {L2}


def test_twice_gives_the_same_shields(plain):
    s = plain
    s.eval("route_shield -net [get_db nets .name]")
    first = shapes(s)
    s.eval("route_shield -net [get_db nets .name]")
    assert shapes(s) == first


def test_a_fixed_net_is_left_as_it_is(shielded):
    s = shielded
    before = {x for x in shapes(s) if x[0] == L2}
    s.eval(f"set_db spine_net:sp/{L2} .route_status fixed")
    out_of(s)
    s.eval(f"route_shield -net {L2}")
    assert "HT4-286" in out_of(s)
    assert {x for x in shapes(s) if x[0] == L2} == before


def test_unrouted_net_is_said_and_left(tech_session, write_lef):
    s = build(tech_session, write_lef, mirror=True, rows=False)
    s.eval("create_route_rule -name w -layer {IA IB} -width 0.72 -spacing 0.72")
    out_of(s)
    assert s.eval(f"route_shield -net {L2} -rule w") == ""
    text = out_of(s)
    assert "HT4-342" in text and "no route wires (route_net first)" in text


def test_bad_options(plain):
    s = plain
    with pytest.raises(TclError, match="-net is required"):
        s.eval("route_shield")
    with pytest.raises(TclError, match="-shield_nets takes two nets"):
        s.eval(f"route_shield -net {L2} -shield_nets VDD")
    with pytest.raises(TclError, match="no net 'nope'"):
        s.eval("route_shield -net nope")


def test_stub_shields_made_again(plain):
    s = plain
    s.eval("route_final_stub -rule w -shield")
    out_of(s)
    stub = lambda: {x for x in shapes(s, ("stub_shield",))}
    before = stub()
    assert before
    s.eval("route_shield -net [get_db nets]")
    text = out_of(s)
    assert "stub:sp/" in text
    assert stub() == before
