"""The layout view stays where it is when a command changes the database
(the whole layout drawn again); it fits the design only for a new design
or a new boundary."""
import os

os.environ["QT_QPA_PLATFORM"] = "offscreen"      # before anything imports Qt

import pytest

pytest.importorskip("scipy")

from test_edit_tools import window  # noqa: F401  (window is a fixture)
from test_route_pin import placed  # noqa: F401  (placed is a fixture)


def view_of(w):
    c = w.canvas
    return c.transform(), c.mapToScene(c.viewport().rect().center())


def test_a_command_keeps_the_view(window):
    s, w = window
    w.canvas.scale(3, 3)                       # zoomed in, off the fit
    before_t, before_c = view_of(w)
    items = list(w.canvas.scene().items())
    s.eval("route_pin -inst u1")               # changes the database: drawn again
    assert list(w.canvas.scene().items()) != items
    after_t, after_c = view_of(w)
    assert after_t == before_t
    assert abs(after_c.x() - before_c.x()) < 1 and abs(after_c.y() - before_c.y()) < 1


def test_a_new_boundary_fits_again(window):
    s, w = window
    w.canvas.scale(3, 3)
    before_t, _ = view_of(w)
    w.layout.boundary = [v * 2 for v in w.layout.boundary]   # as if another design
    w.refresh()
    assert view_of(w)[0] != before_t
