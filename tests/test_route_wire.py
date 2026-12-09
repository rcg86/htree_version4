"""route_wire (a net routed by hand, one straight wire) and the GUI's Edit >
Manual Route, which makes one with two clicks."""

import os

os.environ["QT_QPA_PLATFORM"] = "offscreen"      # before anything imports Qt

import pytest

pytest.importorskip("scipy")

from test_gui_vias import shown  # noqa: F401  (a fixture)
from test_route_pin import err, out_of
from test_vias import routed, via_session  # noqa: F401  (fixtures)

NET = "sp_L2_inv1_Y"


def rule_width(s, layer):
    return s.db.route_rule_layer_row(s.db.net_route_rule(NET), layer)["width"]


def box(s, layer):
    """A horizontal centre line inside the boundary on layer: from the middle
    of a wire of NET on it."""
    r = next(r for r in s.db.net_wire_rows(NET) if r["layer"] == layer and r["kind"] == "wire")
    x1, y1, x2, y2 = (float(v) for v in r["rect"].split())
    return x1, (y1 + y2) / 2, x2, (y1 + y2) / 2


def test_a_wire_with_the_nets_width(routed):
    s = routed
    layer = next(r["layer"] for r in s.db.net_wire_rows(NET) if r["kind"] == "wire")
    w = rule_width(s, layer)
    before = len(s.db.net_wire_rows(NET))
    x1, y, x2, _ = box(s, layer)
    handle = s.eval(f"route_wire -net {NET} -layer {layer} -points {{{x1} {y} {x2} {y}}}")
    out_of(s)
    rows = s.db.net_wire_rows(NET)
    assert len(rows) == before + 1
    row = rows[-1]
    assert handle == f"net_wire:{NET}/{row['seq']}"
    assert row["kind"] == "wire" and row["layer"] == layer
    got = [float(v) for v in row["rect"].split()]
    assert got == pytest.approx([x1 - w / 2, y - w / 2, x2 + w / 2, y + w / 2])
    assert handle in s.eval(f"get_db spine_net:sp/{NET} .net_wires").split()


def test_width_given(routed):
    s = routed
    layer = next(r["layer"] for r in s.db.net_wire_rows(NET) if r["kind"] == "wire")
    x1, y, x2, _ = box(s, layer)
    s.eval(f"route_wire -net {NET} -layer {layer} -points {{{x1} {y} {x2} {y}}} -width 2")
    out_of(s)
    got = [float(v) for v in s.db.net_wire_rows(NET)[-1]["rect"].split()]
    assert got[3] - got[1] == pytest.approx(2.0)


@pytest.mark.parametrize("args, says", [
    ("-net nosuch -layer {L} -points {{0 0 10 0}}", "no net nosuch"),
    ("-net {N} -layer nosuch -points {{0 0 10 0}}", "no layer nosuch"),
    ("-net {N} -layer {L} -points {{0 0 10 10}}", "not horizontal or vertical"),
    ("-net {N} -layer {L} -points {{5 5 5 5}}", "no length"),
    ("-net {N} -layer {L} -points {{1 2 3}}", "4 numbers"),
    ("-net {N} -layer {L} -points {{-100000 0 100000 0}}", "leaves the design boundary"),
    ("-net {N} -layer {L}", "give -points"),
])
def test_errors(routed, args, says):
    s = routed
    layer = next(r["layer"] for r in s.db.net_wire_rows(NET) if r["kind"] == "wire")
    before = len(s.db.net_wire_rows(NET))
    text = err(s, "route_wire " + args.format(N=NET, L=layer))
    assert "347" in text and says in text
    assert len(s.db.net_wire_rows(NET)) == before


def test_two_clicks_make_the_wire(shown):
    s, w = shown
    layer = next(r["layer"] for r in s.db.net_wire_rows(NET) if r["kind"] == "wire")
    mr = w.manual_route
    w.act_manual_route.trigger()
    assert mr.isVisible()
    mr.net_edit.setText(NET)
    mr.layer_box.setCurrentText(layer)
    mr.update_width()
    assert float(mr.width_edit.text()) == pytest.approx(rule_width(s, layer))
    mr.draw_button.setChecked(True)
    assert w.canvas.click_tool is mr
    w.canvas.ruler["snap"] = False                       # the points as clicked
    x1, y, x2, _ = box(s, layer)
    before = len(s.db.net_wire_rows(NET))
    lines = []
    s.notify = lines.append
    mr.click((x1, y))
    mr.move((x2, y + 0.01))                              # a preview, held horizontal
    assert len(mr.preview) == 2
    mr.click((x2, y + 0.01))                             # held on the start's y
    rows = s.db.net_wire_rows(NET)
    assert len(rows) == before + 1
    cmd = mr.command((x1, y), (x2, y))
    assert any(line == f"##cmd ({cmd})" for line in lines)   # for a flow file
    assert mr.start is None and mr.preview == []
    mr.draw_button.setChecked(False)
    assert w.canvas.click_tool is None


def test_cancel_and_unknown_net(shown):
    s, w = shown
    mr = w.manual_route
    mr.open()
    mr.net_edit.setText("nosuch")
    mr.width_edit.setText("1")
    mr.draw_button.setChecked(True)
    assert not mr.draw_button.isChecked()                # refused
    assert "no net nosuch" in mr.note_label.text()
    mr.net_edit.setText(NET)
    mr.draw_button.setChecked(True)
    mr.click((1, 1))
    assert mr.start is not None
    w.on_escape()                                        # Esc drops the wire started
    assert mr.start is None and mr.draw_button.isChecked()


# -add_via: NET has a vertical IB wire at x 4.14 .. 4.5, y 7.7 .. 29.42. In this
# tech IA is one via from IB, G2 two (G2/IA, IA/IB), G1 three.
X, Y = 4.32, 20.0


def inserted(s):
    from core import vias
    return sorted((r["bottom"], r["top"], round(r["x"], 3), round(r["y"], 3))
                  for r in vias.rows(s.db, NET) if r["kind"] == "insert")


def across(s, layer, extra=""):
    s.eval(f"route_wire -net {NET} -layer {layer} -points {{0 {Y} 8 {Y}}} {extra}")
    out_of(s)


def test_no_via_without_add_via(routed):
    across(routed, "IA")
    assert inserted(routed) == []


def test_level_1_next_layer_gets_a_via(routed):
    across(routed, "IA", "-add_via")
    assert inserted(routed) == [("IA", "IB", X, Y)]


def test_level_1_not_two_layers_away(routed):
    across(routed, "G2", "-add_via -width 0.72")
    assert inserted(routed) == []


def test_level_2_two_layers_away_gets_a_stack(routed):
    across(routed, "G2", "-add_via -via_level 2 -width 0.72")    # 0.18: no via fits
    assert inserted(routed) == [("G2", "IA", X, Y), ("IA", "IB", X, Y)]


def test_level_2_not_three_away(routed):
    across(routed, "G1", "-add_via -via_level 2 -width 0.72")
    assert inserted(routed) == []


def test_other_vias_stay_and_no_second_via(routed):
    from core import vias
    s = routed
    across(s, "IA", "-add_via")
    before = len(vias.rows(s.db, NET))
    across(s, "IA", "-add_via -via_level 3")      # the same crossing again, wider
    assert inserted(s) == [("IA", "IB", X, Y)]      # kept, not made twice
    assert len(vias.rows(s.db, NET)) == before


def test_via_layers_and_level_errors(routed):
    from core.commands.route_wire import via_layers
    s = routed
    assert set(via_layers(s.db, "IA", 1)) == {"G2", "XM", "IB"}
    assert via_layers(s.db, "G2", 2)[:2] == ["G1", "IA"]          # nearest first
    assert "goes with -add_via" in err(
        s, f"route_wire -net {NET} -layer IA -points {{0 {Y} 8 {Y}}} -via_level 2")
    assert "whole number" in err(
        s, f"route_wire -net {NET} -layer IA -points {{0 {Y} 8 {Y}}} -add_via -via_level 0")


def test_form_adds_the_options(shown):
    s, w = shown
    mr = w.manual_route
    mr.open()
    mr.net_edit.setText(NET)
    mr.layer_box.setCurrentText("G2")
    mr.update_width()
    assert not mr.level_spin.isEnabled()
    assert "-add_via" not in mr.command((0, Y), (8, Y))
    mr.via_box.setChecked(True)
    assert mr.level_spin.isEnabled()
    assert mr.command((0, Y), (8, Y)).endswith(" -add_via")
    assert mr.via_label.text() == "Vias to: G1 IA"
    mr.level_spin.setValue(2)
    assert mr.command((0, Y), (8, Y)).endswith(" -add_via -via_level 2")
    mr.width_edit.setText("0.72")                    # the 0.18 of the rule: no via fits
    mr.draw_button.setChecked(True)
    w.canvas.ruler["snap"] = False
    mr.click((0, Y))
    mr.click((8, Y))
    assert inserted(s) == [("G2", "IA", X, Y), ("IA", "IB", X, Y)]
