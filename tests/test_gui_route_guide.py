"""route_guide areas drawn in the GUI: dashed green (inside), hatched red
(-exclude), with the Route guides checkbox and show_only."""

import os

os.environ["QT_QPA_PLATFORM"] = "offscreen"      # before anything imports Qt

import pytest

pytest.importorskip("scipy")

from test_gui_vias import shown  # noqa: F401  (a fixture)
from test_route_pin import out_of
from test_vias import routed, via_session  # noqa: F401  (fixtures)

NET = "sp_L1_inv1_Y"
OTHER = "sp_L2_inv1_Y"


def rects(w):
    from PySide6.QtWidgets import QGraphicsRectItem
    return [i for i in w.canvas.guide_items if isinstance(i, QGraphicsRectItem)]


def test_drawn_with_a_checkbox(shown):
    from PySide6.QtCore import Qt
    from core.gui.canvas import GUIDE_EXCLUDE, GUIDE_INCLUDE
    s, w = shown
    box = w.object_boxes["guides"]
    assert box.text() == "Route guides (create_route_guide)" and not box.isEnabled()
    assert rects(w) == []
    s.eval(f"create_route_guide -net {NET} -area {{0 0 3 9}}")
    s.eval("create_route_guide -area {1 3 2 6} -exclude -all_nets")
    out_of(s)
    assert box.isEnabled() and box.isChecked() and "hatched red" in box.toolTip()
    got = rects(w)
    assert len(got) == 2 and len(w.canvas.guide_items) == 4          # with their labels
    inside, out = got                                                  # made in this order
    assert inside.pen().color().name() == GUIDE_INCLUDE and inside.pen().style() == Qt.DashLine
    assert out.pen().color().name() == GUIDE_EXCLUDE and out.brush().style() == Qt.BDiagPattern
    assert inside.toolTip() == f"route guide route_guide_1 {{0 0 3 9}}: {NET}: routed only inside"
    assert out.toolTip() == "route guide route_guide_2 {1 3 2 6}: every net: kept out of (-exclude)"
    labels = [i.text() for i in w.canvas.guide_items if hasattr(i, "text")]
    assert labels == ["route_guide_1", "route_guide_2 (exclude)"]
    assert all(i.isVisible() for i in w.canvas.guide_items)
    box.setChecked(False)
    assert not any(i.isVisible() for i in w.canvas.guide_items)
    box.setChecked(True)
    assert all(i.isVisible() for i in w.canvas.guide_items)
    s.eval("delete_route_guide -all")
    out_of(s)
    assert rects(w) == [] and not box.isEnabled()


def test_show_only_and_clicks_through(shown):
    s, w = shown
    s.eval(f"create_route_guide -net {NET} -area {{0 0 3 9}}")
    s.eval(f"create_route_guide -net {OTHER} -area {{0 0 3 20}}")
    s.eval("create_route_guide -area {1 3 2 6} -exclude -all_nets")
    s.eval(f"show_only -object spine_net:sp/{NET}")
    out_of(s)
    seen = {i.data(5): i.isVisible() for i in rects(w)}
    assert seen == {NET: True, OTHER: False, "*": True}             # every-net areas stay
    s.eval("show_only -show_all")
    out_of(s)
    assert all(i.isVisible() for i in rects(w))
    # the guide is over the wires but a click still finds the wire under it
    from core.gui.canvas import scene
    w.canvas.fit()                       # a command keeps the view: zoom in to click
    view = w.canvas.mapFromScene(scene(1.44, 4.0))
    assert w.canvas.handle_at(view).startswith("net_wire:")
