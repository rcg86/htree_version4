"""dump_spine_info -with_driver_path: the buffers that drive a spine from
outside it (back to the first after another spine) go in the dump with the
nets between them and their wires; the first buffer's input is left open."""

import json

import pytest

pytest.importorskip("scipy")

from test_copy_obj import routed  # noqa: F401  (a fixture)
from test_route_net import err, out_of
from test_spine_info import fresh


@pytest.fixture
def driven(routed):
    """Spine sp driven from spine cp through two buffers: cp_L3_inv2/Y -> b1
    -> b2 -> the roots of sp, pins and both nets routed."""
    s = routed
    s.eval("copy_obj -from sp -name cp -x_shift 11.52")
    s.eval("create_inst -name b1 -ref_cell INV_RP -location {90.04 150.111}")
    s.eval("create_inst -name b2 -ref_cell INV_RP -location {90.04 140.111}")
    s.eval("connect_pin -from cp_L3_inv2/Y -to b1/A")
    s.eval("connect_pin -from b1/Y -to b2/A")
    s.eval("connect_pin -from b2/Y -to {sp_L1_inv1/A sp_mirror_L1_inv1/A} -disconnect")
    s.eval("route_pin -inst {b1 b2}")
    s.eval("route_net -net [list [get_db pin:b1/Y .net.name] [get_db pin:b2/Y .net.name]] -rule r -shield")
    out_of(s)
    return s


def net(s, pin):
    return s.eval(f"get_db pin:{pin} .net.name")


def rows_of(path):
    body = path.read_text().split("-data {\n")[1][:-3]
    return [json.loads(line) for line in body.splitlines()]


def test_the_path_is_found_back_to_the_other_spine(driven):
    s = driven
    insts, nets, opens = s.db.driver_path("sp")
    assert insts == ["b2", "b1"]
    assert nets == [net(s, "b2/Y"), net(s, "b1/Y")]
    assert opens == [("b1", "A", net(s, "b1/A"))]
    assert s.db.driver_path("cp") == ([], [], [])         # driven by nothing outside it


def test_dump_holds_the_path_and_leaves_its_input_open(driven, tmp_path):
    s = driven
    path = tmp_path / "sp.tcl"
    s.eval(f"dump_spine_info -spine sp -output {path} -with_driver_path")
    text = out_of(s)
    assert "driver path: 2 instance(s) b2 b1" in text
    assert f"left open: b1/A (on {net(s, 'b1/A')} here" in text
    rows = rows_of(path)
    assert {r["name"] for r in rows if r["table"] == "inst"} >= {"b1", "b2"}
    assert [r["name"] for r in rows if r["table"] == "driver_path_net"] == \
        [net(s, "b2/Y"), net(s, "b1/Y")]
    conns = {(r["inst"], r["pin"]) for r in rows if r["table"] == "connection"}
    assert ("b2", "A") in conns and ("sp_L1_inv1", "A") in conns and ("b1", "A") not in conns
    wires = [r for r in rows if r["table"] == "pin_wire" and r["inst"] == "b1"]
    assert {w["pin"]: w["net"] for w in wires}["A"] == "SIGNAL"
    owners = {r["net"] for r in rows if r["table"] == "net_wire"}
    assert net(s, "b1/Y") in owners and net(s, "b2/Y") in owners
    assert net(s, "b1/A") not in owners                    # cp's net: left to cp
    assert not any(r["shield_net"] == net(s, "b1/A") for r in rows if r["table"] == "net_wire")
    # without the option: the spine alone, as before
    s.eval(f"dump_spine_info -spine sp -output {path} -overwrite")
    assert "driver path" not in out_of(s)
    assert {r["name"] for r in rows_of(path) if r["table"] == "inst"}.isdisjoint({"b1", "b2"})


def test_load_gives_the_path_back_with_its_input_open(driven, tmp_path, write_lef):
    s = driven
    path = tmp_path / "sp.tcl"
    s.eval(f"dump_spine_info -spine sp -output {path} -with_driver_path")
    out_of(s)
    t = fresh(write_lef)
    assert t.eval(f"source {path}") == "spine:sp"
    text = out_of(t)
    assert "driver path: 2 instance(s) b2 b1; 2 net(s)" in text
    assert "open, to connect: b1/A" in text and "HT4-334" not in text
    assert net(t, "b1/A") == "" and net(t, "b2/A") == net(s, "b2/A")
    assert net(t, "sp_L1_inv1/A") == net(s, "sp_L1_inv1/A")
    for n in (net(s, "b1/Y"), net(s, "b2/Y")):
        mine = lambda x: sorted((r["kind"], r["layer"], r["rect"], r["shield_net"]) for r in
                                x.db.conn.execute("SELECT * FROM net_wire WHERE net = ?", (n,)))
        assert mine(t) == mine(s) and mine(t)
    assert t.db.pin_spec("b1") == s.db.pin_spec("b1")
    # then connected by hand, as the user does to the stub of their choice
    t.eval("create_inst -name drv -ref_cell INV_RP -location {90.04 170.111}")
    t.eval("connect_pin -from drv/Y -to b1/A")
    assert net(t, "b1/A") == net(t, "drv/Y")


def test_load_refuses_a_path_net_or_buffer_taken(driven, tmp_path, write_lef):
    s = driven
    path = tmp_path / "sp.tcl"
    s.eval(f"dump_spine_info -spine sp -output {path} -with_driver_path")
    t = fresh(write_lef)
    t.eval("create_inst -name b2 -ref_cell INV_RP -location {5 5}")
    out_of(t)
    msg = err(t, f"source {path}") + out_of(t)
    assert "HT4-335" in msg and "instance b2" in msg and t.db.spine_names() == []


def test_a_spine_with_no_driver_path(routed, tmp_path):
    s = routed
    s.eval(f"dump_spine_info -spine sp -output {tmp_path / 'x.tcl'} -with_driver_path")
    assert "no instance of no spine drives spine sp; only the spine written" in out_of(s)
