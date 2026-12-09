"""Objects > Show stub (right panel, below Tracks): every stub of the design
drawn over the layout while it is ticked."""

import os

os.environ["QT_QPA_PLATFORM"] = "offscreen"      # before anything imports Qt

import pytest

pytest.importorskip("scipy")

from test_gui_vias import shown  # noqa: F401  (a fixture)
from test_vias import routed, via_session  # noqa: F401  (fixtures)


def test_below_tracks_and_off_at_start(shown):
    from core.gui.main_window import OBJECTS
    s, w = shown
    keys = [k for k, _ in OBJECTS]
    assert keys[keys.index("tracks") + 1] == "stubs"
    box = w.object_boxes["stubs"]
    assert box.text() == "Show stub"
    assert not box.isChecked()
    assert w.canvas.stub_items == []


def test_ticked_draws_every_stub(shown):
    s, w = shown
    rects, lines = w.stub_shapes()
    stubs = s.db.conn.execute("SELECT count(*) FROM spine_stub").fetchone()[0]
    wires = s.db.conn.execute("SELECT count(*) FROM net_wire WHERE kind = 'stub'").fetchone()[0]
    assert stubs and len(lines) == stubs and len(rects) == wires
    box = w.object_boxes["stubs"]
    assert box.isEnabled()
    box.setChecked(True)
    items = w.canvas.stub_items
    assert len(items) >= len(rects) + len(lines)
    assert all(i.isVisible() for i in items)
    w.refresh()                                    # a command ran: drawn again
    assert w.canvas.stub_items and all(i.isVisible() for i in w.canvas.stub_items)
    box.setChecked(False)
    assert w.canvas.stub_items == []
