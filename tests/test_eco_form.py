"""The GUI ECO form (right click on a wire or net > ECO...): opened with the
net, the location typed or picked on the layout, the loads past it checked,
the name and ref cells from the receiver, and Run: the commands echoed and
the net cut and routed (core/eco_inverter.py, test_eco_inverter.py)."""

import os

os.environ["QT_QPA_PLATFORM"] = "offscreen"      # before anything imports Qt

import pytest

pytest.importorskip("scipy")

from test_add_buffer_on_net import drc_counts, lst, ported, routed_port  # noqa: F401
from test_route_pin import out_of


@pytest.fixture
def window(routed_port, tmp_path, monkeypatch):
    pytest.importorskip("PySide6")
    from core.gui import app
    monkeypatch.setenv("HTREE4_SHORTCUTS", str(tmp_path / "shortcuts.json"))
    routed_port.eval("gui_show")
    w = app.window()
    w.resize(1000, 800)
    yield routed_port, w
    app.close()


def eco_entry(w, owner):
    return next(a for a in w.context_menu(owner).actions() if a.text() == "ECO...")


def checks(form):
    from PySide6.QtCore import Qt
    return {form.load_list.item(i).text(): form.load_list.item(i).checkState() == Qt.Checked
            for i in range(form.load_list.count())}


def test_menu_entry_opens_the_form_with_the_net(window):
    s, w = window
    act = eco_entry(w, "net_wire:clk_in/1")
    assert act.isEnabled()
    act.trigger()
    form = w.eco_form
    assert form.isVisible() and form.net_edit.text() == "clk_in"
    assert form.spec_box.itemText(0).startswith("copy")


def test_pick_location_checks_loads_past_it(window):
    s, w = window
    form = w.eco_form
    form.open("net:clk_in")
    w.canvas.ruler["snap"] = False               # on: the click snaps like the ruler
    form.pick_button.setChecked(True)
    assert w.canvas.click_tool is form
    form.click((25.0, 16.0))                     # as the canvas calls it on a left click
    assert w.canvas.click_tool is None and not form.pick_button.isChecked()
    assert form.loc_edit.text() == "25 16"
    assert "{25 15.12}" in form.cut_label.text()
    assert checks(form) == {"sp_L1_inv1/A": False, "d1/A": True}
    assert form.name_edit.text() == "d1_eco_1"
    refs = [form.ref_box.itemText(i) for i in range(form.ref_box.count())]
    assert refs == ["INV_RP"]                    # receiver d1; the driver is a port


def test_typed_location_and_receiver_follows_checks(window):
    from PySide6.QtCore import Qt
    s, w = window
    form = w.eco_form
    form.open("clk_in")
    form.loc_edit.setText("{1.44 200}")
    form.refresh()
    assert checks(form) == {"sp_L1_inv1/A": True, "d1/A": True}
    assert form.name_edit.text() == "sp_L1_inv1_eco_1"
    form.load_list.item(0).setCheckState(Qt.Unchecked)    # sp_L1_inv1 off: d1 receives
    assert form.name_edit.text() == "d1_eco_1"
    form.name_edit.setText("my_inv")                       # typed: kept
    form.load_list.item(0).setCheckState(Qt.Checked)
    assert form.name_edit.text() == "my_inv"


def test_run(window):
    s, w = window
    base = drc_counts(s)
    form = w.eco_form
    form.open("clk_in")
    form.loc_edit.setText("25 16")
    form.refresh()
    lines = []
    s.notify = lines.append
    form.on_run()
    text = "\n".join(lines)
    for cmd in ("create_inst -ref_cell INV_RP", "connect_pin -from clk_in -to d1_eco_1/A",
                "connect_pin -from d1_eco_1/Y -to {d1/A} -disconnect",
                "route_pin -inst d1_eco_1", "# ECO wire cut", "route_net -net clk_in -rule r",
                "route_net -net d1_eco_1_Y -rule r", "##cmd (route_net -net d1_eco_1_Y"):
        assert cmd in text, cmd
    assert form.note_label.text().startswith("Done: d1_eco_1 on clk_in")
    assert set(lst(s, "get_db net:d1_eco_1_Y .pins")) == {"pin:d1_eco_1/Y", "pin:d1/A"}
    out_of(s)
    assert drc_counts(s) == base


def test_errors_in_the_form(window):
    s, w = window
    form = w.eco_form
    form.open("no_such_net")
    form.loc_edit.setText("0 0")
    form.refresh()
    assert form.a is None and "no net no_such_net" in form.note_label.text()
    form.net_edit.setText("clk_in")
    form.loc_edit.setText("zz")
    form.refresh()
    assert form.a is None and "location" in form.note_label.text()
