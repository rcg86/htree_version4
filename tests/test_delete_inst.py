"""delete_inst: an instance deleted, the loads of its output on the net of
its input (that net keeps its name and driver). The buffers of
add_buffer_on_net taken out again give back the net as it was."""

import pytest

pytest.importorskip("scipy")

from test_add_buffer_on_net import (ADD, PORT_ADD, ROUTED_ADD, attr, long, lst,  # noqa: F401
                                    ported, routed_port)
from test_route_pin import err, out_of


def spine_state(s):
    return (lst(s, "get_db spine:sp .insts"), lst(s, "get_db spine:sp .spine_nets"),
            attr(s, "sp_L2_inv1_Y", "loads"), attr(s, "sp_L2_inv1_Y", "route"),
            float(attr(s, "sp_L2_inv1_Y", "length")),
            [(m["inst"], m["driver"]) for m in s.db.spine_members(s.db.spine_row("sp")["id"])])


def test_one_buffer_on_a_spine_net(long):
    s = long
    s.eval(ADD)
    out_of(s)
    got = s.eval("delete_inst -inst sp_L2_inv1_buf2")
    text = out_of(s)
    assert got == "spine_net:sp/sp_L2_inv1_buf1_Y"
    assert "delete_inst: sp_L2_inv1_buf2 (INV_RP) deleted; net sp_L2_inv1_buf2_Y joined to " \
           "net sp_L2_inv1_buf1_Y (driver sp_L2_inv1_buf1/Y), loads moved: " \
           "sp_L2_inv1_buf3/A" in text
    assert s.db.inst_row("sp_L2_inv1_buf2") is None
    assert "spine_net:sp/sp_L2_inv1_buf2_Y" not in lst(s, "get_db spine:sp .spine_nets")
    assert attr(s, "sp_L2_inv1_buf1_Y", "loads") == "sp_L2_inv1_buf3"
    assert float(attr(s, "sp_L2_inv1_buf1_Y", "length")) == pytest.approx(100)
    assert s.eval("get_db pin:sp_L2_inv1_buf3/A .net.name") == "sp_L2_inv1_buf1_Y"
    members = {m["inst"]: m["driver"] for m in s.db.spine_members(s.db.spine_row("sp")["id"])}
    assert members["sp_L2_inv1_buf3"] == "sp_L2_inv1_buf1"


def test_every_buffer_of_a_spine_net_gives_the_net_back(long):
    s = long
    before = spine_state(s)
    s.eval(ADD)
    out_of(s)
    s.eval("delete_inst -inst [get_db insts sp_L2_inv1_buf*]")
    assert spine_state(s) == before
    assert s.eval("get_db pin:sp_L3_inv2/A .net.name") == "sp_L2_inv1_Y"


def test_buffers_on_a_port_net(ported):
    s = ported
    pins = set(lst(s, "get_db net:clk_in .pins"))
    s.eval(PORT_ADD)
    out_of(s)
    s.eval("delete_inst -inst {clk_rep1 clk_rep2 clk_rep3 clk_rep4 clk_rep5}")
    assert set(lst(s, "get_db net:clk_in .pins")) == pins
    assert s.eval("get_db net:clk_in .driver") == "port:t/clk"
    assert not [r for r in s.db.connection_rows() if "clk_rep" in r["inst"] + (r["driver"] or "")]


def test_a_routed_net_keeps_its_wires_under_the_input_net(routed_port):
    s = routed_port
    s.eval(ROUTED_ADD)
    out_of(s)
    wires = {n: len(s.db.net_wire_rows(n)) for n in
             ("clk_in", "rep_1_Y", "rep_2_Y", "rep_3_Y", "rep_4_Y")}
    top = max(r["seq"] for r in s.db.net_wire_rows("clk_in"))
    first = min(r["seq"] for r in s.db.net_wire_rows("rep_1_Y"))
    s.db.selection[:] = ["inst:rep_1", "net:rep_1_Y", f"net_wire:rep_1_Y/{first}", "pin:d1/A"]
    s.eval("delete_inst -inst rep_1")
    text = out_of(s)
    assert "HT4-356" in text and "route_net -net clk_in -rule r -eco" in text
    assert "its route_pin shapes went with it" in text
    assert s.db.net_wire_rows("rep_1_Y") == []
    rows = s.db.net_wire_rows("clk_in")
    assert len(rows) == wires["clk_in"] + wires["rep_1_Y"]
    seqs = [r["seq"] for r in rows]
    assert len(set(seqs)) == len(seqs)                    # numbered on, after its own
    assert sorted(seqs)[-wires["rep_1_Y"]:] == list(range(top + 1, top + 1 + wires["rep_1_Y"]))
    assert s.db.strap_rows("rep_1") == [] and s.db.pin_wire_rows("rep_1") == []
    assert s.db.selection == ["net:clk_in", f"net_wire:clk_in/{top + 1}",
                              "pin:d1/A"]
    s.eval("delete_inst -inst {rep_2 rep_3 rep_4}")
    out_of(s)
    assert set(lst(s, "get_db net:clk_in .pins")) == {"pin:sp_L1_inv1/A", "pin:d1/A"}
    assert len(s.db.net_wire_rows("clk_in")) == sum(wires.values())
    s.eval("check_drc")
    assert "net clk_in: no path" in out_of(s)            # open where the cells were
    s.eval("route_net -net clk_in -rule r -eco")         # closes it
    out_of(s)
    s.eval("check_drc")
    assert "clk_in" not in out_of(s)


def test_refused(long):
    s = long
    for inst, code, text in (("sp_L1_inv1", 355, "is the root of a spine"),
                             ("sp_L3_inv1", 355, "is a leaf"),
                             ("nosuch", 353, "no instance 'nosuch'"),
                             ("spine:sp", 353, "is not an instance")):
        msg = err(s, f"delete_inst -inst {inst}")
        assert f"HT4-{code}" in msg and text in msg, inst
    assert s.db.inst_row("sp_L1_inv1") is not None
    s.eval("set_db spine_net:sp/sp_L1_inv1_Y .route_status fixed")
    assert "HT4-286" in err(s, "delete_inst -inst sp_L2_inv1")
    # every check first: one that fails deletes none
    s.eval("set_db spine_net:sp/sp_L1_inv1_Y .route_status routed")
    assert "HT4-355" in err(s, "delete_inst -inst {sp_L2_inv1 sp_L1_inv1}")
    assert s.db.inst_row("sp_L2_inv1") is not None
    assert "HT4-001" in err(s, "delete_inst")


def test_a_mid_spine_cell(long):
    s = long
    s.eval("delete_inst -inst sp_L2_inv1")
    out_of(s)
    assert attr(s, "sp_L1_inv1_Y", "loads") == "sp_L3_inv1 sp_L3_inv2"
    assert s.eval("get_db pin:sp_L3_inv1/A .net.name") == "sp_L1_inv1_Y"
    members = {m["inst"]: m["driver"] for m in s.db.spine_members(s.db.spine_row("sp")["id"])}
    assert members["sp_L3_inv1"] == members["sp_L3_inv2"] == "sp_L1_inv1"


def test_an_instance_on_no_net(long):
    s = long
    s.eval("create_inst -name lone -ref_cell INV_RP -location {40 20}")
    out_of(s)
    assert s.eval("delete_inst -inst inst:lone") == ""
    assert "lone (INV_RP) deleted; it was on no net" in out_of(s)
    assert s.db.inst_row("lone") is None
