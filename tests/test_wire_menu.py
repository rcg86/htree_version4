"""The right-click menu on a wire in the GUI (select net, show only this net,
check DRC connectivity on this net), and check_drc -net that it runs."""

import os

os.environ["QT_QPA_PLATFORM"] = "offscreen"      # before anything imports Qt

import tkinter

import pytest

pytest.importorskip("scipy")

from test_check_drc import check, rules, wires  # noqa: F401  (rules is a fixture)
from test_gui_vias import shown  # noqa: F401  (a fixture)
from test_route_pin import out_of
from test_vias import routed, via_session  # noqa: F401  (fixtures)

N2 = "spine_net:sp/sp_L2_inv1_Y"


# -- check_drc -net ------------------------------------------------------------------

def test_net_limits_the_report(rules):
    s = rules
    wires(s, "a", ("wire", "MA", "0 0 10 0.2"))
    wires(s, "b", ("wire", "MA", "8 0.1 12 0.3"))          # a short of a and b
    wires(s, "c", ("wire", "MA", "20 0 30 0.2"))
    wires(s, "d", ("wire", "MA", "29 0.1 40 0.3"))          # a short of c and d
    assert check(s, "-check_shorts_only")[0] == 2
    count, found, text = check(s, "-check_shorts_only -net a")
    assert count == 1 and "net_wire:a/1 (a) and net_wire:b/1 (b)" in found["Shorts"][0]
    assert "  Nets given (-net): a; only their violations are reported" in text
    assert check(s, "-check_shorts_only -net {b d}")[0] == 2
    assert check(s, "-check_shorts_only -net net_wire:d/1")[0] == 1     # a wire: its net


def test_net_takes_a_spine_net_handle(routed):
    s = routed
    s.eval("delete_wire -wires net_wire:sp_L2_inv1_Y/1")
    out_of(s)
    assert check(s, "-check_open_only")[0] == 2
    assert check(s, f"-check_open_only -net {N2}")[0] == 2
    assert check(s, "-check_open_only -net spine_net:sp/sp_L1_inv1_Y")[0] == 0


def test_net_unknown(rules):
    with pytest.raises(tkinter.TclError, match="HT4-170.*no net 'nope'"):
        rules.eval("check_drc -net nope")


# -- the menu ------------------------------------------------------------------------

def test_menu_net_of_the_wire(shown):
    s, w = shown
    wire = "net_wire:sp_L2_inv1_Y/1"
    assert w.context_net(wire) == (wire, N2)
    assert w.context_net("") == (None, None)            # nothing under it, nothing selected
    s.eval(f"select_obj {wire}")
    assert w.context_net("") == (wire, N2)              # the selected wire
    assert [t for t, _ in w.context_commands(N2)] == [
        "Select net", "Show only this net", "Check DRC connectivity on this net"]


def test_menu_commands_run_and_are_printed(shown, capsys):
    s, w = shown
    cmds = dict(w.context_commands(N2))
    lines = []
    s.notify = lines.append
    ok, _ = w.run_command(cmds["Select net"])
    assert ok and lines[-1].startswith(f"select_obj [get_db {N2} .net_wires]")
    mine = {f"net_wire:sp_L2_inv1_Y/{r['seq']}" for r in s.db.net_wire_rows("sp_L2_inv1_Y")}
    assert mine <= set(s.db.selection)
    ok, _ = w.run_command(cmds["Show only this net"])
    assert ok and lines[-1].startswith(f"show_only -object {N2}")
    assert s.db.show_only
    ok, text = w.run_command(cmds["Check DRC connectivity on this net"])
    assert ok and lines[-1].startswith(f"check_drc -check_open_only -net {N2}")
    assert "Nets given (-net): sp_L2_inv1_Y" in text


def test_menu_show_all(shown):
    s, w = shown
    texts = lambda owner: {a.text(): a for a in w.context_menu(owner).actions() if a.text()}
    acts = texts("")                                  # no wire: Show all, Deselect all
    assert list(acts) == ["Show all", "Deselect all"]
    assert not acts["Show all"].isEnabled() and not acts["Deselect all"].isEnabled()
    s.eval(f"show_only -object {N2}")
    acts = texts("net_wire:sp_L2_inv1_Y/1")
    assert list(acts)[1:] == ["Select net", "Show only this net",
                              "Check DRC connectivity on this net",
                              "Route ECO this net (route_net -eco)", "ECO...", "Highlight net",
                              "Show all",
                              "Deselect all"]
    assert acts["Show all"].isEnabled()
    lines = []
    s.notify = lines.append
    acts["Show all"].trigger()
    assert lines[-1].startswith("show_only -show_all") and s.db.show_only == []


def test_menu_highlight_net(shown):
    s, w = shown
    menu = w.context_menu("net_wire:sp_L2_inv1_Y/1")
    sub = next(a for a in menu.actions() if a.text() == "Highlight net").menu()
    acts = {a.text(): a for a in sub.actions() if a.text()}
    assert list(acts)[:2] == ["red", "orange"] and list(acts)[-1] == "Clear highlight"
    lines = []
    s.notify = lines.append
    acts["red"].trigger()
    assert lines[-1].startswith(f"highlight -object {N2} -color red")
    assert s.db.highlights
    acts["Clear highlight"].trigger()
    assert lines[-1].startswith(f"highlight -clear -object {N2}")
    assert not s.db.highlights
    # no wire: no Highlight net
    assert "Highlight net" not in [a.text() for a in w.context_menu("").actions()]


def test_menu_deselect_all(shown):
    s, w = shown
    s.eval("select_obj {net_wire:sp_L2_inv1_Y/1 net_wire:sp_L1_inv1_Y/1}")
    acts = {a.text(): a for a in w.context_menu("").actions() if a.text()}
    assert acts["Deselect all"].isEnabled()
    lines = []
    s.notify = lines.append
    acts["Deselect all"].trigger()
    assert lines[-1].startswith("deselect_obj -all") and s.db.selection == []
