"""The right-click menu on an instance in the GUI: Select nets > Select input
net, Select output net, Select all nets."""

import os

os.environ["QT_QPA_PLATFORM"] = "offscreen"      # before anything imports Qt

import pytest

pytest.importorskip("scipy")

from test_gui_vias import shown  # noqa: F401  (a fixture)
from test_route_pin import out_of
from test_vias import routed, via_session  # noqa: F401  (fixtures)

INST = "inst:sp_L2_inv1"
IN, OUT = "sp_L1_inv1_Y", "sp_L2_inv1_Y"            # its input and output nets


def wires(s, net):
    """Its routed wires, and the pin wires and straps route_pin put on it."""
    ex = s.db.conn.execute
    return {f"net_wire:{net}/{r['seq']}" for r in s.db.net_wire_rows(net)} | \
        {f"pin_wire:{r[0]}/{r[1]}" for r in ex("SELECT inst, pin FROM pin_wire WHERE net = ?",
                                                (net,))} | \
        {f"strap:{r[0]}/{r[1]}" for r in ex("SELECT inst, seq FROM strap WHERE net = ?", (net,))}


def submenu(w, owner):
    menu = w.context_menu(owner)
    act = next(a for a in menu.actions() if a.text() == "Select nets")
    return menu, {a.text(): a for a in act.menu().actions() if a.text()}


def test_which_instance(shown):
    s, w = shown
    assert w.context_inst(INST) == INST                          # its outline
    assert w.context_inst("pin:sp_L2_inv1/A") == INST           # one of its pins
    assert w.context_inst("") is None                            # nothing there, none selected
    s.eval(f"select_obj {INST}")
    assert w.context_inst("") == INST                            # the selected one
    assert w.context_inst("net_wire:sp_L2_inv1_Y/1") is None     # a wire under the cursor
    assert w.inst_nets(INST) == {"in": [f"spine_net:sp/{IN}"], "out": [f"spine_net:sp/{OUT}"]}


def test_the_three_entries_select_the_nets(shown):
    s, w = shown
    menu, acts = submenu(w, INST)
    assert menu.actions()[0].text() == INST and not menu.actions()[0].isEnabled()
    assert list(acts) == ["Select input net", "Select output net", "Select all nets"]
    assert all(a.isEnabled() for a in acts.values())
    lines = []
    s.notify = lines.append
    acts["Select input net"].trigger()
    nets = f"[get_db [get_db {INST} .pins -if {{.direction == in}}] .net]"
    assert lines[-1].startswith(f"select_obj [concat [get_db {nets} .net_wires] "
                                f"[get_db {nets} .pin_wires] [get_db {nets} .straps]]")
    assert set(s.db.selection) == wires(s, IN)
    kinds = {h.partition(":")[0] for h in s.db.selection}
    assert kinds == {"net_wire", "pin_wire", "strap"}            # all three kinds
    s.eval("deselect_obj -all")
    acts["Select output net"].trigger()
    assert set(s.db.selection) == wires(s, OUT)
    s.eval("deselect_obj -all")
    acts["Select all nets"].trigger()
    assert set(s.db.selection) == wires(s, IN) | wires(s, OUT)
    out_of(s)


def test_an_instance_on_no_net(shown):
    s, w = shown
    s.eval("create_inst -name lone -ref_cell INV_RP -location {5 5}")
    out_of(s)
    _, acts = submenu(w, "inst:lone")
    assert not any(a.isEnabled() for a in acts.values())
    assert "no net on these pins" in acts["Select input net"].toolTip()


def test_get_db_pin_wires_and_straps_of_a_net(shown):
    s, w = shown
    pw = s.split_list(s.eval(f"get_db spine_net:sp/{OUT} .pin_wires"))
    st = s.split_list(s.eval(f"get_db spine_net:sp/{OUT} .straps"))
    assert "pin_wire:sp_L2_inv1/Y" in pw and all(h.startswith("pin_wire:") for h in pw)
    assert st and all(h.startswith("strap:") for h in st)
    assert set(pw) | set(st) == {h for h in wires(s, OUT) if not h.startswith("net_wire:")}
    # chained from a pin: the net's, of every instance on it
    assert list(s.split_list(s.eval("get_db [get_db pin:sp_L2_inv1/Y .net] .pin_wires"))) == list(pw)
    assert s.eval("get_db [get_db [get_db pin:sp_L2_inv1/Y .net] .straps] .layer")


def test_the_wire_menu_stays(shown):
    s, w = shown
    texts = [a.text() for a in w.context_menu("net_wire:sp_L2_inv1_Y/1").actions() if a.text()]
    assert "Select nets" not in texts and "Select net" in texts
    s.eval(f"select_obj {INST}")                     # a selected instance, nothing under it
    texts = [a.text() for a in w.context_menu("").actions() if a.text()]
    assert texts[:2] == [INST, "Select nets"] and texts[-2:] == ["Show all", "Deselect all"]


def test_route_eco_on_its_input_and_output_nets(shown):
    from test_check_drc import check
    s, w = shown
    rule = s.db.net_route_rule(OUT)
    shield = any(r["kind"] == "shield" for r in s.db.net_wire_rows(OUT))
    cmd, why = w.inst_eco_command(INST)
    assert why is None
    assert cmd == f"route_net -eco -net {{{IN} {OUT}}} -rule {rule}" + (" -shield" if shield
                                                                        else "")
    acts = {a.text(): a for a in w.context_menu(INST).actions() if a.text()}
    act = acts["Route ECO input and output nets"]
    assert act.isEnabled() and act.toolTip() == cmd
    s.eval(f"delete_wire -wires net_wire:{OUT}/1")               # the output net open
    out_of(s)
    assert check(s, f"-check_open_only -net {OUT}")[0] > 0
    lines = []
    s.notify = lines.append
    act.trigger()
    assert lines[-2].startswith(cmd)                              # echoed as typed
    assert lines[-1] == f"##cmd ({cmd})"                         # then for the flow file
    assert check(s, f"-check_open_only -net {OUT}")[0] == 0       # mended
    assert check(s, f"-check_open_only -net {IN}")[0] == 0


def test_route_eco_off_without_a_net_or_a_rule(shown):
    s, w = shown
    s.eval("create_inst -name lone -ref_cell INV_RP -location {5 5}")
    out_of(s)
    cmd, why = w.inst_eco_command("inst:lone")
    assert cmd is None and why == "no net on its input or output pins"
    acts = {a.text(): a for a in w.context_menu("inst:lone").actions() if a.text()}
    assert not acts["Route ECO input and output nets"].isEnabled()
    assert acts["Route ECO input and output nets"].toolTip() == why


def eco_entry(w, owner=""):
    return next(a for a in w.context_menu(owner).actions()
                if a.text().startswith("Route ECO this net")
                or a.text().startswith("Route ECO selected nets"))


def test_strap_and_pin_wire_give_their_net(shown):
    s, w = shown
    straps = [f"strap:{r[0]}/{r[1]}" for r in s.db.conn.execute(
        "SELECT inst, seq FROM strap WHERE net = ?", (OUT,))]
    assert straps
    assert w.wire_net(straps[0]) == f"spine_net:sp/{OUT}"      # a plain name made a handle
    power = s.db.conn.execute("SELECT inst, seq FROM strap WHERE net IN ('VSS', 'VDD')"
                              ).fetchall()
    assert power
    for inst, seq in power:                                     # power: no signal net
        assert w.wire_net(f"strap:{inst}/{seq}") is None


def test_select_a_net_then_route_eco_on_it(shown):
    s, w = shown
    s.eval(f"select_obj {INST}")
    _, acts = submenu(w, INST)
    acts["Select input net"].trigger()
    assert w.selected_nets() == [f"spine_net:sp/{IN}"]
    act = eco_entry(w)
    assert act.text() == "Route ECO this net (route_net -eco)"
    assert act.isEnabled()
    assert act.toolTip().startswith(f"route_net -eco -net {IN} -rule ")


def test_select_all_nets_then_route_eco_on_both(shown):
    from test_check_drc import check
    s, w = shown
    s.eval(f"select_obj {INST}")
    _, acts = submenu(w, INST)
    acts["Select all nets"].trigger()
    assert set(w.selected_nets()) == {f"spine_net:sp/{IN}", f"spine_net:sp/{OUT}"}
    act = eco_entry(w)
    assert act.text() == "Route ECO selected nets (2, route_net -eco)"
    assert act.isEnabled()
    cmd = act.toolTip()
    assert IN in cmd and OUT in cmd
    s.eval(f"delete_wire -wires net_wire:{OUT}/1")               # the output net open
    out_of(s)
    assert check(s, f"-check_open_only -net {OUT}")[0] > 0
    act.trigger()
    assert check(s, f"-check_open_only -net {OUT}")[0] == 0      # mended


def test_nets_of_different_shield_get_one_route_net_each(shown):
    s, w = shown
    s.eval(f"route_net -net {OUT} -rule r -shield -shield_nets {{VSS VDD}}")
    out_of(s)
    cmd, why = w.net_eco_command([IN, OUT])
    assert why is None
    parts = cmd.split("; ")
    assert len(parts) == 2
    assert f"route_net -eco -net {OUT} -rule r -shield -shield_nets {{VSS VDD}}" in parts
    assert any(p.startswith(f"route_net -eco -net {IN} -rule r") for p in parts)
    assert w.inst_eco_command(INST) == (cmd, None)                # the instance entry too


def test_route_command_printed_for_the_flow_file(shown):
    s, w = shown
    s.eval(f"route_net -net {OUT} -rule r -shield -shield_nets {{VSS VDD}}")
    out_of(s)
    cmd, _ = w.net_eco_command([IN, OUT])
    lines = []
    s.notify = lines.append
    w.run_command(cmd)
    marks = lines[-1].splitlines()                               # last: after the output
    assert marks == [f"##cmd ({part})" for part in cmd.split("; ")]
    assert f"##cmd (route_net -eco -net {OUT} -rule r -shield -shield_nets {{VSS VDD}})" \
        in marks
    lines.clear()
    w.run_command("deselect_obj -all")                           # not a route command
    assert not any(line.startswith("##cmd") for line in lines)


# -- Delete instance (delete_inst) ------------------------------------------------------

def delete_action(w, owner):
    menu = w.context_menu(owner)
    return menu, next(a for a in menu.actions() if a.text() == w.DELETE_TEXT)


def test_delete_instance_asks_then_deletes(shown, monkeypatch):
    s, w = shown
    menu, act = delete_action(w, INST)
    assert act.isEnabled()
    assert act.toolTip().startswith("delete_inst -inst sp_L2_inv1\n")
    assert f"Net {OUT} is joined to net {IN}" in act.toolTip()
    asked = []
    monkeypatch.setattr(w, "confirm_delete", lambda *a: asked.append(a) or False)
    act.trigger()                                        # No: nothing happens
    assert asked and s.db.inst_row("sp_L2_inv1") is not None
    lines = []
    s.notify = lines.append
    monkeypatch.setattr(w, "confirm_delete", lambda *a: True)
    act.trigger()
    assert lines[0].startswith("delete_inst -inst sp_L2_inv1\ndelete_inst: sp_L2_inv1")
    assert s.db.inst_row("sp_L2_inv1") is None
    assert s.eval("get_db pin:sp_L3_inv1/A .net.name") == IN
    assert INST not in {i.handle for i in w.layout.insts}      # redrawn, no refresh by hand
    out_of(s)


def test_delete_instance_is_off_where_delete_inst_refuses(shown):
    s, w = shown
    _, act = delete_action(w, "inst:sp_L1_inv1")             # the root
    assert not act.isEnabled()
    assert "HT4-355" in act.toolTip() and "root of a spine" in act.toolTip()
    _, act = delete_action(w, "inst:sp_L3_inv1")             # a leaf
    assert not act.isEnabled() and "is a leaf" in act.toolTip()
