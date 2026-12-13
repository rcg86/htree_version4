"""view_schematic: the netlist around an instance (core/netlist_view.py),
printed, and in the Netlist tab of the GUI, traced pin by pin."""

import os

os.environ["QT_QPA_PLATFORM"] = "offscreen"      # before anything imports Qt

import pytest

pytest.importorskip("scipy")

from core import netlist_view
from test_connect_pin import design  # noqa: F401  (a fixture)
from test_route_pin import err, out_of


def test_cell_and_net(design):
    s = design
    c = netlist_view.cell(s.db, "sp_L2_inv1")
    assert [(p.name, p.net) for p in c.inputs] == [("A", "sp_L1_inv1_Y"), ("B", None)]
    assert [(p.name, p.net) for p in c.outputs] == [("Y", "sp_L2_inv1_Y")]
    assert netlist_view.cell(s.db, "nosuch") is None
    n = netlist_view.net(s.db, "sp_L2_inv1_Y")
    assert [d.text for d in n.drivers] == ["sp_L2_inv1/Y"]
    assert [e.text for e in n.loads] == ["sp_L3_inv1/A", "sp_L3_inv2/A"]
    assert n.stubs == [] and n.problem is None and n.fanout == 2
    leaf = netlist_view.net(s.db, "sp_L3_inv1_Y")         # a leaf's net ends at its stub
    assert leaf.loads == [] and len(leaf.stubs) == 1 and leaf.stubs[0].startswith("stub:sp/")
    root = netlist_view.net(s.db, "sp_primary_input")     # nothing drives the root yet
    assert root.problem == "no driver"
    s.eval("connect_pin -from clk -to buf1/A")
    port = netlist_view.net(s.db, "clk")
    assert [d.text for d in port.drivers] == ["port clk"] and port.problem is None


def test_printed(design):
    s = design
    assert s.eval("view_schematic -inst sp_L1_inv1") == "inst:sp_L1_inv1"
    text = out_of(s)
    assert "view_schematic: sp_L1_inv1 (INV_RP)" in text
    assert "in  A      net sp_primary_input (1 load(s)): driven by nothing  <-- no driver" in text
    assert "in  B      no net  <-- not connected" in text
    assert "out Y      net sp_L1_inv1_Y (1 load(s)): drives sp_L2_inv1/A" in text
    assert "The GUI is not open" in text
    s.eval("view_schematic -inst inst:sp_L3_inv1")        # a handle; a leaf drives its stub
    assert "drives stub sp/" in out_of(s)


def test_selected_and_errors(design):
    s = design
    s.eval("select_obj inst:buf1")
    assert s.eval("view_schematic") == "inst:buf1"
    out_of(s)
    assert "HT4-349" in err(s, "view_schematic -inst nosuch")
    assert "is a spine" in err(s, "view_schematic -inst spine:sp")
    assert "takes one instance" in err(s, "view_schematic -inst {buf1 d1}")
    s.eval("select_obj inst:d1")
    assert "2 selected" in err(s, "view_schematic")


# -- the Netlist tab ---------------------------------------------------------------------
@pytest.fixture
def window(design, tmp_path, monkeypatch):
    pytest.importorskip("PySide6")
    from core.gui import app
    monkeypatch.setenv("HTREE4_SHORTCUTS", str(tmp_path / "shortcuts.json"))
    design.eval("gui_show")
    w = app.window()
    out_of(design)
    yield design, w
    app.close()


def keys(tab):
    return set(tab.nodes)


def test_tab_one_stage_each_side(window):
    s, w = window
    s.eval("view_schematic -inst sp_L2_inv1")
    assert "Shown in the Netlist tab" in out_of(s)
    tab = w.netlist_tab
    assert w.tabs.currentWidget() is tab
    assert w.tabs.tabText(w.tabs.indexOf(tab)) == "Netlist: sp_L2_inv1"
    assert keys(tab) == {"inst:sp_L2_inv1", "inst:sp_L1_inv1", "inst:sp_L3_inv1",
                         "inst:sp_L3_inv2"}
    assert tab.nodes["inst:sp_L1_inv1"].col == -1 and tab.nodes["inst:sp_L3_inv1"].col == 1
    assert len(tab.edges) == 3


def test_double_click_traces(window):
    from PySide6.QtCore import Qt
    from PySide6.QtTest import QTest
    s, w = window
    s.eval("view_schematic -inst sp_L2_inv1")
    tab = w.netlist_tab
    tab.fit()
    at = tab.nodes["inst:sp_L3_inv1"].pins["Y"][2]       # the leaf's output: its stub
    QTest.mouseDClick(tab.viewport(), Qt.LeftButton, pos=tab.mapFromScene(at))
    stub = [k for k in tab.nodes if k.startswith("stub:sp/")]
    assert len(stub) == 1 and tab.nodes[stub[0]].col == 2
    tab.expand("inst:sp_L1_inv1", "A")                   # the root: no driver, nothing added
    assert ("inst:sp_L1_inv1", "A") in tab.opened
    assert not any(k.startswith("port:") for k in tab.nodes)
    n = len(tab.nodes)
    tab.expand("inst:sp_L3_inv1", "Y")                   # twice: nothing more
    tab.expand("inst:sp_L2_inv1", "B")                   # on no net: nothing
    assert len(tab.nodes) == n
    assert tab.steps == [("pin", "inst:sp_L3_inv1", "Y"), ("pin", "inst:sp_L1_inv1", "A")]


def test_a_cell_drawn_once_and_port(window):
    s, w = window
    s.eval("connect_pin -from clk -to sp_L1_inv1/B")
    s.eval("connect_pin -from sp_L1_inv1_Y -to d1/A")
    s.eval("view_schematic -inst sp_L1_inv1")
    tab = w.netlist_tab
    assert "port:clk" in tab.nodes and tab.nodes["port:clk"].col == -1
    assert {"inst:sp_L2_inv1", "inst:d1"} <= keys(tab)
    tab.expand("inst:d1", "A")                           # back to sp_L1_inv1: no new box
    assert sum(k == "inst:sp_L1_inv1" for k in tab.nodes) == 1
    assert ("inst:sp_L1_inv1", "Y", "inst:d1", "A") in tab.edges


def test_more_box(window, monkeypatch):
    from core.gui import netlist_schematic
    monkeypatch.setattr(netlist_schematic, "BATCH", 1)
    s, w = window
    s.eval("connect_pin -from sp_L1_inv1_Y -to d1/A")
    s.eval("connect_pin -from sp_L1_inv1_Y -to d2/A")
    s.eval("view_schematic -inst sp_L1_inv1")
    tab = w.netlist_tab
    more = [k for k in tab.nodes if k.startswith("more:")]
    assert len(more) == 1
    tab._more(more[0])                                   # the next one, and a box again
    more = [k for k in tab.nodes if k.startswith("more:")]
    assert len(more) == 1
    tab._more(more[0])
    assert not any(k.startswith("more:") for k in tab.nodes)
    assert {"inst:sp_L2_inv1", "inst:d1", "inst:d2"} <= keys(tab)


def test_reload_keeps_what_was_opened(window):
    s, w = window
    s.eval("view_schematic -inst sp_L2_inv1")
    tab = w.netlist_tab
    tab.expand("inst:sp_L3_inv1", "Y")
    s.eval("connect_pin -from sp_L2_inv1_Y -to d1/A")    # the database changes
    assert "inst:d1" in tab.nodes                        # drawn again from it
    assert any(k.startswith("stub:") for k in tab.nodes)  # with the stage opened


def test_click_selects_and_menu_opens(window):
    from PySide6.QtCore import QPointF, Qt
    from PySide6.QtTest import QTest
    s, w = window
    menu = w.context_menu("inst:buf1")
    act = [a for a in menu.actions() if a.text() == "Open schematic"]
    assert act and act[0].toolTip() == "view_schematic -inst buf1"
    act[0].trigger()
    tab = w.netlist_tab
    assert tab.root == "buf1" and w.tabs.currentWidget() is tab
    s.eval("view_schematic -inst sp_L2_inv1")
    tab.fit()
    box = tab.nodes["inst:sp_L1_inv1"].item
    at = box.pos() + QPointF(box.rect().width() / 2, 10)
    QTest.mouseClick(tab.viewport(), Qt.LeftButton, pos=tab.mapFromScene(at))
    assert s.db.selection == ["inst:sp_L1_inv1"]


def test_fanin_stages(window):
    s, w = window
    s.eval("view_schematic -inst sp_L3_inv1")
    tab = w.netlist_tab
    assert "inst:sp_L2_inv1" in tab.nodes and "inst:sp_L1_inv1" not in tab.nodes
    assert tab.trace_fanin("inst:sp_L3_inv1", None, 2) == 2      # back two cells
    assert tab.nodes["inst:sp_L1_inv1"].col == -2
    assert ("pin", "inst:sp_L2_inv1", "A") in tab.steps
    assert ("inst:sp_L1_inv1", "A") not in tab.opened            # 2 stages only
    # more stages than there are: stops at the root (its net has no driver)
    assert tab.trace_fanin("inst:sp_L3_inv1", "A", 5) == 3
    assert ("inst:sp_L1_inv1", "A") in tab.opened


def test_fanin_menu(window):
    s, w = window
    s.eval("view_schematic -inst sp_L3_inv1")
    tab = w.netlist_tab
    assert tab.context_menu(None) is None
    menu = tab.context_menu("inst:sp_L3_inv1", "A")
    assert menu.spin.value() == 1                              # the default
    menu.spin.setValue(2)
    menu.button.click()
    assert "inst:sp_L1_inv1" in tab.nodes and tab.fanin_stages == 2
    assert tab.context_menu("inst:sp_L3_inv1").spin.value() == 2   # remembered
    assert tab.context_menu("inst:sp_L3_inv1", "Y") is not None    # output: its inputs


def scale(view):
    return view.transform().m11()


def test_zoom_buttons_act_on_the_tab_shown(window):
    s, w = window
    s.eval("view_schematic -inst sp_L2_inv1")
    tab = w.netlist_tab
    assert w.active_view() is tab
    before, layout = scale(tab), scale(w.canvas)
    w.act_zoom_in.trigger()
    assert scale(tab) > before and scale(w.canvas) == layout
    w.act_zoom_out.trigger()
    w.act_zoom_out.trigger()
    assert scale(tab) < before
    w.act_fit.trigger()
    w.tabs.setCurrentWidget(w.canvas)                          # the layout again
    tab_now = scale(tab)
    w.act_zoom_in.trigger()
    assert scale(w.canvas) > layout and scale(tab) == tab_now


def test_zoom_selected_in_the_tab(window):
    s, w = window
    s.eval("view_schematic -inst sp_L2_inv1")
    tab = w.netlist_tab
    s.db.selection[:] = ["inst:sp_L3_inv2"]
    tab.fit()
    before = scale(tab)
    w.act_zoom_sel.trigger()
    assert scale(tab) > before
    s.db.selection[:] = ["inst:buf1"]                          # not drawn here
    w.act_zoom_sel.trigger()
    assert "No selected instance" in w.statusBar().currentMessage()


def test_zoom_shortcut_in_the_tab(window):
    from PySide6.QtGui import QKeySequence
    from PySide6.QtTest import QTest
    from PySide6.QtCore import Qt
    s, w = window
    w.act_zoom_in.setShortcut(QKeySequence("Z"))
    s.eval("view_schematic -inst sp_L2_inv1")
    tab = w.netlist_tab
    w.activateWindow()
    tab.setFocus()
    before = scale(tab)
    QTest.keyClick(tab, Qt.Key_Z)
    assert scale(tab) > before


def test_fanout_stages(window):
    # sp_L1_inv1 -> sp_L2_inv1 -> sp_L3_inv1/2 -> their stubs
    s, w = window
    s.eval("view_schematic -inst sp_L1_inv1")
    tab = w.netlist_tab
    assert "inst:sp_L2_inv1" in tab.nodes and "inst:sp_L3_inv1" not in tab.nodes
    assert tab.trace_fanout("inst:sp_L1_inv1", None, 2) == 2     # on two cells
    assert tab.nodes["inst:sp_L3_inv1"].col == 2
    assert ("pin", "inst:sp_L2_inv1", "Y") in tab.steps
    assert not any(k.startswith("stub:") for k in tab.nodes)     # 2 stages only
    # more stages than there are: stops at the stubs of the leaves
    assert tab.trace_fanout("inst:sp_L1_inv1", "Y", 9) == 3
    assert any(k.startswith("stub:") for k in tab.nodes)


def test_fanout_menu(window):
    s, w = window
    s.eval("view_schematic -inst sp_L1_inv1")
    tab = w.netlist_tab
    menu = tab.context_menu("inst:sp_L1_inv1")
    assert menu.spin is not None and menu.out_spin is not None   # both rows
    assert menu.out_spin.value() == 1
    menu.out_spin.setValue(2)
    menu.out_button.click()
    assert "inst:sp_L3_inv1" in tab.nodes and tab.fanout_stages == 2
    assert tab.context_menu("inst:sp_L1_inv1", "A").out_spin.value() == 2   # remembered
    tab.trace_fanout("inst:sp_L1_inv1", None, 3)
    stub = next(k for k in tab.nodes if k.startswith("stub:"))
    menu = tab.context_menu(stub)                               # a stub: no fan-out row
    assert menu is None or menu.out_spin is None
