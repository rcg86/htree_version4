"""The right-click menu on a net's wire (or a selected net) in the GUI: Route
ECO this net runs route_net -eco with the rule, -shield and -shield_nets the
net was last routed with."""

import os

os.environ["QT_QPA_PLATFORM"] = "offscreen"      # before anything imports Qt

import pytest

pytest.importorskip("scipy")

from test_gui_vias import shown  # noqa: F401  (a fixture)
from test_route_pin import out_of
from test_vias import routed, via_session  # noqa: F401  (fixtures)

NET = "sp_L2_inv1_Y"
WIRE = f"net_wire:{NET}/1"
TEXT = "Route ECO this net (route_net -eco)"


def eco_action(w, owner):
    return next(a for a in w.context_menu(owner).actions() if a.text() == TEXT)


def test_the_rule_it_was_routed_with(shown):
    s, w = shown
    act = eco_action(w, WIRE)
    assert act.isEnabled()
    assert act.toolTip() == f"route_net -eco -net {NET} -rule r"
    assert s.db.net_route_shield(NET) == (False, None)         # kept by route_net


def test_shield_and_shield_nets_given_before(shown):
    s, w = shown
    s.eval(f"route_net -net {NET} -rule r -shield -shield_nets {{VSS VDD}}")
    out_of(s)
    assert s.db.net_route_shield(NET) == (True, ["VSS", "VDD"])
    cmd = f"route_net -eco -net {NET} -rule r -shield -shield_nets {{VSS VDD}}"
    assert eco_action(w, f"net_wire:{NET}/1").toolTip() == cmd
    s.eval(f"route_net -net {NET} -rule r -shield")             # -shield alone: no nets
    out_of(s)
    assert eco_action(w, f"net_wire:{NET}/1").toolTip() == \
        f"route_net -eco -net {NET} -rule r -shield"


def test_a_selected_net_and_the_run(shown):
    from test_check_drc import check
    s, w = shown
    s.eval(f"select_obj spine_net:sp/{NET}")
    assert w.context_net("") == (f"spine_net:sp/{NET}", f"spine_net:sp/{NET}")
    act = eco_action(w, "")
    cmd = act.toolTip()
    assert cmd == f"route_net -eco -net {NET} -rule r"
    s.eval(f"delete_wire -wires {WIRE}")                        # the net open
    out_of(s)
    assert check(s, f"-check_open_only -net {NET}")[0] > 0
    lines = []
    s.notify = lines.append
    act.trigger()
    assert lines[-2].startswith(cmd)                             # echoed as typed
    assert lines[-1] == f"##cmd ({cmd})"                        # then for the flow file
    assert check(s, f"-check_open_only -net {NET}")[0] == 0      # mended


def test_not_there_without_a_net(shown):
    s, w = shown
    texts = [a.text() for a in w.context_menu("").actions()]     # nothing there
    assert TEXT not in texts


def test_renamed_net_keeps_it(shown):
    s, w = shown
    s.eval(f"route_net -net {NET} -rule r -shield -shield_nets {{VSS VDD}}")
    s.eval(f"rename_obj -from {NET} -to renamed_Y")
    out_of(s)
    assert s.db.net_route_shield("renamed_Y") == (True, ["VSS", "VDD"])
    assert s.db.net_route_shield(NET) is None
