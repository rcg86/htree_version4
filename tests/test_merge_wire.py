"""merge_wire: two net wires of one net on one layer made one rectangle, and
-undo; the GUI's right-click Merge wires entry."""

import os

os.environ["QT_QPA_PLATFORM"] = "offscreen"      # before anything imports Qt

import pytest

from test_route_pin import err, out_of, placed  # noqa: F401  (placed is a fixture)


def table(s):
    return [dict(r) for r in s.db.conn.execute("SELECT * FROM net_wire ORDER BY id")]


def rect(s, handle):
    return tuple(float(v) for v in s.eval(f"get_db {handle} .rect").split())


def test_two_wires_in_line_with_a_gap(placed):
    s = placed
    s.db.set_net_wires("manual", [("wire", "IA", "0 3 6 3.36"), ("wire", "IB", "5 0 5.36 6"),
                                  ("wire", "IA", "8 3 12 3.36")])
    s.db.set_net_wires("auto_via:net_wire:manual/3", [("via", "IA/IB", "9 3 9.36 3.36",
                                                       "manual")])
    before = table(s)
    out_of(s)
    assert s.eval("merge_wire -wires {net_wire:manual/3 net_wire:manual/1}") == \
        "net_wire:manual/1"
    text = out_of(s)
    assert "net_wire:manual/1 and net_wire:manual/3 merged into net_wire:manual/1 " \
           "(IA {0 3 12 3.36})" in text
    assert "the gap of 2 between them is filled" in text
    assert "the 1 auto via(s) of net_wire:manual/3 are on net_wire:manual/1 now" in text
    assert rect(s, "net_wire:manual/1") == pytest.approx((0, 3, 12, 3.36))
    assert "net_wire:manual/3" not in s.eval("get_db net_wires")
    assert [r["rect"] for r in s.db.net_wire_rows("auto_via:net_wire:manual/1")] == \
        ["9 3 9.36 3.36"]
    assert s.db.net_wire_rows("auto_via:net_wire:manual/3") == []
    # -undo: both back as they were, the via under its own wire
    assert s.eval("merge_wire -undo") == "net_wire:manual/1 net_wire:manual/3"
    assert sorted(table(s), key=lambda r: r["id"]) == before
    assert "HT4-358" in err(s, "merge_wire -undo")


def test_one_holds_the_other_and_vertical_overlap(placed):
    s = placed
    s.db.set_net_wires("manual", [("wire", "IB", "5 0 5.36 6"), ("wire", "IB", "5 4 5.36 9"),
                                  ("wire", "IB", "5 1 5.36 2")])
    out_of(s)
    s.eval("merge_wire -wires {net_wire:manual/1 net_wire:manual/2}")
    text = out_of(s)
    assert "gap" not in text
    assert rect(s, "net_wire:manual/1") == pytest.approx((5, 0, 5.36, 9))
    s.eval("merge_wire -wires {net_wire:manual/3 net_wire:manual/1}")
    assert rect(s, "net_wire:manual/1") == pytest.approx((5, 0, 5.36, 9))
    assert s.eval("get_db net_wires") == "net_wire:manual/1"
    s.eval("merge_wire -undo")
    s.eval("merge_wire -undo")
    assert [r["rect"] for r in table(s)] == ["5 0 5.36 6", "5 4 5.36 9", "5 1 5.36 2"]


def test_refused(placed):
    s = placed
    s.eval("route_pin -inst u1")
    s.db.set_net_wires("manual", [("wire", "IA", "0 3 6 3.36"), ("wire", "IB", "5 0 5.36 6"),
                                  ("wire", "IA", "8 3 12 3.5"), ("wire", "IA", "8 4 12 4.36"),
                                  ("shield", "IA", "0 4 6 4.36", "VSS"),
                                  ("cross", "IA/IB", "5 3 5.36 3.36")])
    s.db.set_net_wires("other", [("wire", "IA", "8 3 12 3.36")])
    before = table(s)
    out_of(s)
    for wires, text in (("net_wire:manual/1", "two wires are merged, got 1"),
                        ("{net_wire:manual/1 net_wire:manual/2}", "not on the same layer"),
                        ("{net_wire:manual/1 net_wire:other/1}", "not of the same net"),
                        ("{net_wire:manual/1 net_wire:manual/5}", "carrying VSS"),
                        ("{net_wire:manual/1 net_wire:manual/3}", "do not make one rectangle"),
                        ("{net_wire:manual/1 net_wire:manual/4}", "do not make one rectangle"),
                        ("{net_wire:manual/1 net_wire:manual/6}", "crossing box or via"),
                        ("{strap:u1/1 strap:u1/2}", "belong to their instance's pins")):
        msg = err(s, f"merge_wire -wires {wires}")
        assert "HT4-357" in msg and text in msg, wires
    assert "HT4-220" in err(s, "merge_wire -wires {net_wire:manual/1 inst:u1}")
    assert "HT4-001" in err(s, "merge_wire")
    assert "HT4-001" in err(s, "merge_wire -wires net_wire:manual/1 -undo")
    s.db.set_net_wires("other", [("wire", "IA", "8 3 12 3.36"), ("wire", "IA", "12 3 14 3.36")])
    s.eval("set_db net_wire:other/1 .route_status fixed")
    out_of(s)
    assert s.eval("merge_wire -wires {net_wire:other/1 net_wire:other/2}") == ""
    assert "HT4-286" in out_of(s)
    assert [r["rect"] for r in s.db.net_wire_rows("other")] == ["8 3 12 3.36", "12 3 14 3.36"]
    assert [r for r in table(s) if r["net"] == "manual"] == \
        [r for r in before if r["net"] == "manual"]


def test_undo_refused_when_the_wire_changed(placed, tmp_path):
    s = placed
    s.db.set_net_wires("manual", [("wire", "IA", "0 3 6 3.36"), ("wire", "IA", "6 3 9 3.36")])
    s.eval("merge_wire -wires {net_wire:manual/1 net_wire:manual/2}")
    s.eval("move_wire -wires net_wire:manual/1 -delta {0 0.72}")
    out_of(s)
    assert s.eval("merge_wire -undo") == ""
    assert "HT4-358" in out_of(s)
    assert len(s.db.net_wire_rows("manual")) == 1
    s.db.set_net_wires("manual", [("wire", "IA", "0 3 6 3.36"), ("wire", "IA", "6 3 9 3.36")])
    s.eval("merge_wire -wires {net_wire:manual/1 net_wire:manual/2}")
    s.eval(f"write_db {tmp_path}/s.db")
    s.eval(f"read_db {tmp_path}/s.db")                   # merges are session state
    assert "HT4-358" in err(s, "merge_wire -undo")


# -- the GUI right-click entry --------------------------------------------------------------

@pytest.fixture
def window(placed):
    pytest.importorskip("PySide6")
    from core.gui import app
    placed.db.set_net_wires("manual", [("wire", "IA", "0 3 6 3.36"), ("wire", "IB", "5 0 5.36 6"),
                                       ("wire", "IA", "6 3 9 3.36")])
    placed.eval("gui_show")
    w = app.window()
    out_of(placed)
    yield placed, w
    app.close()


def merge_action(w):
    menu = w.context_menu(None)
    return next((a for a in menu.actions() if a.text() == w.MERGE_TEXT), None)


def test_merge_entry(window):
    s, w = window
    s.db.selection[:] = ["net_wire:manual/1"]
    assert merge_action(w) is None                       # one wire: no entry
    s.db.selection[:] = ["net_wire:manual/1", "net_wire:manual/2"]
    act = merge_action(w)
    assert not act.isEnabled() and "HT4-357" in act.toolTip() and "same layer" in act.toolTip()
    s.db.selection[:] = ["net_wire:manual/1", "net_wire:manual/3"]
    act = merge_action(w)
    assert act.isEnabled()
    assert act.toolTip().startswith("merge_wire -wires {net_wire:manual/1 net_wire:manual/3}")
    act.trigger()
    assert [r["rect"] for r in s.db.net_wire_rows("manual")] == ["0 3 9 3.36", "5 0 5.36 6"]
    assert "net_wire:manual/3" not in w.canvas.owner_items      # redrawn, gone
    w.undo_edit()                                        # Undo Edit: merge_wire -undo
    assert [r["rect"] for r in s.db.net_wire_rows("manual")] == \
        ["0 3 6 3.36", "5 0 5.36 6", "6 3 9 3.36"]
    assert "net_wire:manual/3" in w.canvas.owner_items          # drawn again


def test_vias_only_in_the_gap(placed):
    """A same-net wire across the gap gets an auto via; one across a wire
    that was there already does not."""
    s = placed
    s.db.set_net_wires("manual", [("wire", "IA", "0 3 6 3.36"), ("wire", "IA", "8 3 12 3.36"),
                                  ("wire", "IB", "7 0 7.36 6"), ("wire", "IB", "10 0 10.36 6")])
    out_of(s)
    s.eval("merge_wire -wires {net_wire:manual/1 net_wire:manual/2}")
    assert "auto via IA/IB {7 3 7.36 3.36} to net_wire:manual/3" in out_of(s)
    assert [r["rect"] for r in s.db.net_wire_rows("auto_via:net_wire:manual/1")] == \
        ["7 3 7.36 3.36"]
