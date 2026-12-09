"""route_global: global routes as centre line segments, route_net's guide."""

import pytest

pytest.importorskip("scipy")

from core import global_route
from test_route_net import DEF, SPEC, err, on_track, out_of
from test_route_pin import CELL_LEF

NET = "sp_L1_inv1_Y"
NET2 = "sp_L2_inv1_Y"


@pytest.fixture
def spine(tech_session, write_lef):
    s = tech_session
    s.eval(f"read_lef -file {{{write_lef(CELL_LEF, 'c.lef')}}}")
    s.eval(f"read_def -file {{{write_lef(DEF, 'd.def')}}}")
    s.eval(f"read_spine_spec -file {{{write_lef(SPEC, 's.yaml')}}}")
    s.eval("create_spine -name sp -spec_name sp -location {0 0} -build -ref_cell INV_RP")
    for inst in ("sp_L1_inv1", "sp_L2_inv1", "sp_L3_inv1", "sp_L3_inv2"):
        s.eval(f"route_pin -inst {inst}")
    s.eval("create_route_rule -name r -layer IA -width 0.36 -spacing 0.36")
    s.eval("create_route_rule -name r -layer IB -width 0.36 -spacing 0.36 -append")
    out_of(s)
    return s


def segs(s, net):
    return [(r["layer"], global_route.box(r)) for r in s.db.global_route_rows(net)]


def connected(boxes, points=()):
    """True when the segments (and points) form one connected piece."""
    items = [b for b in boxes] + [(x, y, x, y) for x, y in points]
    touch = lambda a, b: a[0] <= b[2] + 1e-6 and b[0] <= a[2] + 1e-6 and \
        a[1] <= b[3] + 1e-6 and b[1] <= a[3] + 1e-6
    seen, todo = {0}, [0]
    while todo:
        k = todo.pop()
        for j, b in enumerate(items):
            if j not in seen and touch(items[k], b):
                seen.add(j)
                todo.append(j)
    return len(seen) == len(items)


def ends(s, net):
    return [global_route.box(r)[:2] for r in s.db.global_route_rows(net, kind="ends")]


# -- Task 1: storage ------------------------------------------------------------

def test_global_route_rows_round_trip(spine, tmp_path):
    db = spine.db
    db.set_global_route("n1", "r", [("IA", 0, 1.08, 5, 1.08), ("IB", 5, 1.08, 5, 9)],
                        [("IA", 0, 1.08)])
    assert [r["seq"] for r in db.global_route_rows("n1")] == [1, 2]
    assert db.global_route_rule("n1") == "r" and db.global_route_nets() == ["n1"]
    path = tmp_path / "x.db"
    spine.eval(f"write_db -file {{{path}}}")
    spine.eval(f"read_db -file {{{path}}}")
    assert segs(spine, "n1") == [("IA", (0, 1.08, 5, 1.08)), ("IB", (5, 1.08, 5, 9))]
    assert ends(spine, "n1") == [(0, 1.08)]
    assert spine.db.delete_global_route("n1") == 2
    assert spine.db.global_route_rows("n1", kind=None) == [] and \
        spine.db.global_route_rule("n1") is None


def test_spine_move_copy_and_rename_carry_global_routes(spine):
    spine.eval(f"route_global -net {NET} -rule r")
    before = segs(spine, NET)
    spine.eval("move_obj -direction up -distance 1.44 spine:sp")
    assert segs(spine, NET) == [(layer, (b[0], round(b[1] + 1.44, 6), b[2],
                                         round(b[3] + 1.44, 6))) for layer, b in before]
    spine.eval("copy_obj -from sp -name sq -x_shift 30")
    copied = [n for n in spine.db.global_route_nets() if n != NET]
    assert len(copied) == 1 and spine.db.global_route_rule(copied[0]) == "r"
    assert len(segs(spine, copied[0])) == len(before)
    spine.eval(f"rename_obj -from spine_net:sp/{NET} -to renamed_Y")
    assert segs(spine, "renamed_Y") and not segs(spine, NET)


# -- Task 2: route_global -----------------------------------------------------------

def test_route_global_stores_segments_on_signal_tracks(spine, tmp_path):
    drc_before = spine.eval("check_drc")
    vias_before = spine.eval("get_db vias .location")
    assert spine.eval(f"route_global -net {{{NET} {NET2}}} -rule r") == \
        f"spine_net:sp/{NET} spine_net:sp/{NET2}"
    text = out_of(spine)
    assert "global route" in text and "HT4-172" not in text
    for net in (NET, NET2):
        found = segs(spine, net)
        assert found
        for layer, (x1, y1, x2, y2) in found:
            if layer == "IA":
                assert y1 == y2 and on_track(y1)
            else:
                assert layer == "IB" and x1 == x2 and on_track(x1)
        assert connected([b for _, b in found], ends(spine, net))
        assert len(ends(spine, net)) >= 2
    # nothing physical: no wires, vias, pin route extensions; DRC as before
    assert spine.db.net_wire_rows(NET) == [] and spine.db.net_wire_rows(NET2) == []
    assert spine.eval("get_db vias .location") == vias_before      # route_pin's only
    assert not spine.db.stretch_rows()
    assert spine.eval("check_drc") == drc_before
    path = tmp_path / "o.def"
    spine.eval(f"write_def -output {{{path}}}")
    assert "global" not in path.read_text().lower()


def test_route_global_skips_routed_nets(spine):
    spine.eval(f"route_net -net {NET} -rule r")
    out_of(spine)
    assert spine.eval(f"route_global -net {NET} -rule r") == ""
    text = out_of(spine)
    assert "HT4-340" in text and "net routing exists" in text and NET in text
    assert segs(spine, NET) == []


def test_route_global_options(spine):
    assert "HT4-001" in err(spine, f"route_global -net {NET} -rule r -shield")
    assert "-net and -rule are required" in err(spine, f"route_global -net {NET}")
    assert "no net 'nope'" in err(spine, "route_global -net nope -rule r")
    assert "route_global" in err(spine, "route_global -net nope -rule r")
    assert "no route rule 'zz'" in err(spine, f"route_global -net {NET} -rule zz")


def test_route_global_again_replaces(spine):
    spine.eval(f"route_global -net {NET} -rule r")
    first = segs(spine, NET)
    spine.eval(f"route_global -net {NET} -rule r")
    assert segs(spine, NET) == first
    assert [r["seq"] for r in spine.db.global_route_rows(NET)] == list(range(1, len(first) + 1))


# -- Task 3: route_net follows the guide -------------------------------------------

def _longest(s, net):
    rows = s.db.global_route_rows(net)
    return max(rows, key=lambda r: global_route.length(global_route.box(r)))


def _wire_tracks(s, net, layer):
    found = set()
    for r in s.db.net_wire_rows(net):
        if r["kind"] == "wire" and r["layer"] == layer:
            x1, y1, x2, y2 = (float(c) for c in r["rect"].split())
            found.add(round((x1 + x2) / 2, 6) if layer == "IB" else round((y1 + y2) / 2, 6))
    return found


def test_route_net_follows_a_moved_global_route(spine):
    spine.eval(f"route_global -net {NET} -rule r")
    row = _longest(spine, NET)
    assert row["layer"] == "IB"           # the vertical spine: its trunk is vertical
    x = row["x1"]
    spine.eval(f"move_wire -wires global_route:{NET}/{row['seq']} -next_track right")
    spine.eval(f"move_wire -wires global_route:{NET}/{row['seq']} -next_track right")
    moved = spine.db.global_route_row(NET, row["seq"])["x1"]
    assert moved == pytest.approx(x + 1.44)
    out_of(spine)
    spine.eval(f"route_net -net {NET} -rule r")
    text = out_of(spine)
    assert "global route followed:" in text and "none of it" not in text
    assert round(moved, 6) in _wire_tracks(spine, NET, "IB")
    assert segs(spine, NET)               # kept after route_net


def test_guide_weight_1_ignores_it(spine):
    spine.eval(f"route_net -net {NET} -rule r")
    plain = _wire_tracks(spine, NET, "IB")
    spine.eval(f"delete_route -nets {NET}")
    spine.eval(f"route_global -net {NET} -rule r")
    row = _longest(spine, NET)
    spine.eval(f"move_wire -wires global_route:{NET}/{row['seq']} -next_track right")
    out_of(spine)
    spine.eval(f"route_net -net {NET} -rule r -guide_weight 1")
    assert "global route followed" not in out_of(spine)
    assert _wire_tracks(spine, NET, "IB") == plain


def test_guide_is_soft(spine):
    """A global route through a blockage: route_net still routes the net."""
    spine.eval(f"route_global -net {NET} -rule r")
    row = _longest(spine, NET)
    x, y1, _, y2 = global_route.box(row)
    # another net's wire over the middle of the global route's track
    mid = (y1 + y2) / 2
    spine.db.set_net_wires("blocker", [("wire", "IB", f"{x - 0.18} {mid - 3} {x + 0.18} {mid + 3}")])
    out_of(spine)
    spine.eval(f"route_net -net {NET} -rule r")
    text = out_of(spine)
    assert "HT4-174" not in text and spine.db.net_wire_rows(NET)
    assert "global route followed: 0 of" in text and "none of it on the global route" in text


def test_guide_weight_errors(spine):
    assert "-guide_weight must be a number >= 1" in err(
        spine, f"route_net -net {NET} -rule r -guide_weight 0.5")
    assert "-guide_weight must be a number >= 1" in err(
        spine, f"route_net -net {NET} -rule r -guide_weight x")


# -- Task 4: moving segments ----------------------------------------------------------

T_SEGS = [("IA", 0, 0, 10.08, 0),            # 1: the line moved
          ("IB", 5.04, 0, 5.04, 5.04),       # 2: a branch up from its middle
          ("IB", 10.08, -5.04, 10.08, 0)]    # 3: a corner down at its right end
T_ENDS = [("IA", 0, 0), ("IB", 5.04, 5.04), ("IB", 10.08, -5.04)]


def t_net(s):
    s.db.set_global_route("t", "r", T_SEGS, T_ENDS)
    return "t"


def shapes(s, net):
    return sorted((layer, tuple(round(c, 6) for c in b)) for layer, b in segs(s, net))


def test_move_keeps_corner_and_branch_connected_and_jogs_at_terminal(spine):
    net = t_net(spine)
    assert spine.eval("move_wire -wires global_route:t/1 -next_track up") == "global_route:t/1"
    text = out_of(spine)
    assert "y 0 -> 0.72" in text and "jog(s) global_route:t/" in text
    got = shapes(spine, net)
    assert ("IA", (0, 0.72, 10.08, 0.72)) in got
    assert ("IB", (5.04, 0.72, 5.04, 5.04)) in got         # the branch shortened
    assert ("IB", (10.08, -5.04, 10.08, 0.72)) in got      # the corner lengthened
    assert ("IB", (0, 0, 0, 0.72)) in got                  # the jog from the terminal
    assert connected([b for _, b in segs(spine, net)], [e[1:] for e in T_ENDS])
    # moved back (Undo Edit's -delta): as it was, the jog gone
    spine.eval("move_wire -wires global_route:t/1 -delta {0 -0.72}")
    assert shapes(spine, net) == sorted((l, tuple(b)) for l, *b in T_SEGS)


def test_next_track_skips_power_tracks(spine):
    spine.eval("assign_track_for_route -net {VDD_SOC - VSS -} -layer IB")
    spine.eval(f"route_global -net {NET} -rule r")
    row = _longest(spine, NET)
    pattern = ["VDD_SOC", "-", "VSS", "-"]
    k = round((row["x1"] + 49.68) / 0.72)
    assert pattern[k % 4] == "-"
    spine.eval(f"move_wire -wires global_route:{NET}/{row['seq']} -next_track right")
    x = spine.db.global_route_row(NET, row["seq"])["x1"]
    assert x == pytest.approx(row["x1"] + 1.44)            # over the VSS track
    assert pattern[round((x + 49.68) / 0.72) % 4] == "-"
    assert connected([b for _, b in segs(spine, NET)], ends(spine, NET))


def test_delta_snaps_to_a_signal_track_across_only(spine):
    t_net(spine)
    spine.eval("move_wire -wires global_route:t/1 -delta {3 1.0}")
    assert spine.db.global_route_row("t", 1)["y1"] == pytest.approx(0.72)
    assert spine.db.global_route_row("t", 1)["x1"] == 0


def test_move_errors_and_wrong_way(spine):
    t_net(spine)
    spine.eval(f"route_net -net {NET} -rule r")
    wire = f"net_wire:{NET}/1"
    assert "not global route segments" in err(
        spine, f"move_wire -wires {{global_route:t/1 {wire}}} -next_track up")
    assert "not global route segments" in err(spine, "move_wire -wires global_route:t/9 "
                                                     "-next_track up")
    out_of(spine)
    assert spine.eval("move_wire -wires global_route:t/1 -next_track left") == ""
    assert "HT4-226" in out_of(spine)                      # a horizontal one goes up or down


def test_move_lists_redrawn_handles(spine):
    t_net(spine)
    spine.db.redrawn = []
    spine.eval("move_wire -wires global_route:t/1 -next_track up")
    assert "global_route:t/1" in spine.db.redrawn
    assert any(h not in [f"global_route:t/{k}" for k in (1, 2, 3)] for h in spine.db.redrawn)


# -- Task 5: delete, cell moves, changed nets --------------------------------------------

def test_delete_route_global(spine):
    spine.eval(f"route_global -net {{{NET} {NET2}}} -rule r")
    spine.eval(f"route_net -net {NET2} -rule r")          # its real routing stays
    wires = len(spine.db.net_wire_rows(NET2))
    assert spine.eval(f"delete_route -global -net {NET2}") == NET2
    assert segs(spine, NET2) == [] and segs(spine, NET)
    assert len(spine.db.net_wire_rows(NET2)) == wires
    assert spine.eval("delete_route -global -nets {sp_L1*}") == NET
    assert spine.db.global_route_nets() == []
    out_of(spine)
    assert spine.eval(f"delete_route -global -nets {NET}") == ""
    assert "no global route" in out_of(spine)
    assert "not both" in err(spine, f"delete_route -global -nets {NET} -net {NET}")


def test_delete_wire_global_and_undo(spine):
    t_net(spine)
    assert spine.eval("delete_wire -wires global_route:t/2") == "global_route:t/2"
    assert spine.db.global_route_row("t", 2) is None and spine.db.global_route_row("t", 1)
    spine.eval("delete_wire -undo")
    assert shapes(spine, "t") == sorted((l, tuple(b)) for l, *b in T_SEGS)


def test_move_obj_remakes_the_global_route_to_the_new_pin(spine):
    from core import objects
    spine.eval(f"route_global -net {NET} -rule r")
    old = segs(spine, NET)
    out_of(spine)
    spine.eval("move_obj -direction right -distance 5.76 inst:sp_L2_inv1")
    text = out_of(spine)
    assert "made again after the cell move" in text and "HT4-341" in text
    assert segs(spine, NET) != old
    px, py = objects.pin_centre(spine.db, "sp_L2_inv1", "A")
    assert min(abs(x - px) + abs(y - py) for x, y in ends(spine, NET)) < 1.5
    assert connected([b for _, b in segs(spine, NET)], ends(spine, NET))


def test_a_routed_net_is_not_remade_after_a_move(spine):
    spine.eval(f"route_global -net {NET} -rule r")
    old = segs(spine, NET)
    spine.eval(f"route_net -net {NET} -rule r")
    out_of(spine)
    spine.eval("move_obj -direction right -distance 5.76 inst:sp_L2_inv1")
    assert "made again" not in out_of(spine) and segs(spine, NET) == old


def test_buffer_drops_the_global_route_of_the_net_it_splits(spine):
    spine.eval(f"route_global -net {{{NET} {NET2}}} -rule r")
    out_of(spine)
    spine.eval(f"add_buffer_on_net -net {NET} -ref_cell INV_RP -buffer_count 1 -spread "
               f"-name gb")
    text = out_of(spine)
    assert "their global routes are removed" in text
    assert segs(spine, NET) == [] and segs(spine, NET2)


# -- Task 6: get_db and the GUI -------------------------------------------------------------

def test_get_db_global_routes(spine):
    spine.eval(f"route_global -net {NET} -rule r")
    hs = list(spine.split_list(spine.eval("get_db global_routes")))
    assert hs == [f"global_route:{NET}/{r['seq']}"
                  for r in spine.db.global_route_rows(NET, kind="shapes")]
    assert list(spine.split_list(spine.eval(f"get_db spine_net:sp/{NET} .global_routes"))) == hs
    h = hs[0]
    assert spine.eval(f"get_db {h} .net") == f"spine_net:sp/{NET}"
    assert spine.eval(f"get_db {h} .route_rule") == "route_rule:r"
    assert spine.eval(f"get_db {h} .layer") in ("IA", "IB")
    assert float(spine.eval(f"get_db {h} .length")) > 0
    assert len(spine.eval(f"get_db {h} .rect").split()) == 4


@pytest.fixture
def gui(spine):
    import os
    os.environ["QT_QPA_PLATFORM"] = "offscreen"
    pytest.importorskip("PySide6")
    from core.gui import app
    spine.eval(f"route_global -net {NET} -rule r")
    spine.eval("gui_show")
    w = app.window()
    w.resize(1000, 800)
    out_of(spine)
    yield spine, w
    app.close()


def test_gui_draws_and_moves_global_routes(gui):
    from test_edit_tools import _shift
    s, w = gui
    lay = w.layout
    assert lay.global_routes and all(g.thick for g in lay.global_routes)
    # each net its own colour; one driver end (square) and its loads (rings)
    s.eval(f"route_global -net {NET2} -rule r")
    lay = w.layout
    colours = {g.net: g.color for g in lay.global_routes}
    assert len(set(colours.values())) == 2
    for net in (NET, NET2):
        mine = [e for e in lay.global_ends if e.net == net]
        assert sum(e.driver for e in mine) == 1 and len(mine) >= 2
        assert all(e.color == colours[net] for e in mine)
    from PySide6.QtWidgets import QGraphicsItem
    marks = [i for i in w.canvas.global_marks
             if i.flags() & QGraphicsItem.ItemIgnoresTransformations]
    assert len(marks) == len(lay.global_ends)
    # the route goes on to each pin: its pin pieces are drawn boxes too
    pieces = [g for g in lay.global_routes
              if s.db.global_route_row(*global_route.parse(g.handle))["kind"] == "pin"]
    assert pieces and all(g.handle in w.canvas.owner_items for g in pieces)
    assert w.object_boxes["global"].isEnabled()
    row = _longest(s, NET)
    h = f"global_route:{NET}/{row['seq']}"
    items = w.canvas.owner_items[h]
    from PySide6.QtWidgets import QGraphicsRectItem
    assert items and isinstance(items[0], QGraphicsRectItem)      # a box, the net's colour
    assert items[0].brush().color().name() == next(
        g.color for g in lay.global_routes if g.handle == h)
    w.canvas.set_show("global", False)
    assert not items[0].isVisible()
    w.canvas.set_show("global", True)
    assert items[0].isVisible()
    # Tools > Move, Shift+arrow: the next signal track; Undo Edit puts it back
    w.on_select([h], "replace")
    w.set_tool("move")
    _shift(w, "right")
    assert s.db.global_route_row(NET, row["seq"])["x1"] == pytest.approx(row["x1"] + 0.72)
    assert connected([b for _, b in segs(s, NET)], ends(s, NET))
    drawn = {i.data(0) for items in w.canvas.strap_items.values() for i in items}
    assert {f"global_route:{NET}/{r['seq']}" for r in s.db.global_route_rows(NET)} <= drawn
    w.undo_edit()
    assert s.db.global_route_row(NET, row["seq"])["x1"] == pytest.approx(row["x1"])
    # Tools > Delete
    w.on_select([h], "replace")
    w.delete_selected()
    assert s.db.global_route_row(NET, row["seq"]) is None
    assert h not in w.canvas.owner_items


def test_the_driver_end_is_at_the_driver(spine):
    from core import objects
    spine.eval(f"route_global -net {NET2} -rule r")
    rows = spine.db.global_route_rows(NET2, kind="ends")
    drivers = [r for r in rows if r["kind"] == "driver"]
    assert len(drivers) == 1 and len(rows) == 3                 # the driver and two loads
    px, py = objects.pin_centre(spine.db, "sp_L2_inv1", "Y")
    d = drivers[0]
    loads = [abs(r["x1"] - px) + abs(r["y1"] - py) for r in rows if r["kind"] == "end"]
    assert abs(d["x1"] - px) + abs(d["y1"] - py) < min(loads)


def test_ends_hold_the_pins_so_the_route_shows_pin_to_pin(spine):
    from core import objects
    spine.eval(f"route_global -net {NET} -rule r")
    rows = spine.db.global_route_rows(NET, kind="ends")
    pins = {"driver": objects.pin_centre(spine.db, "sp_L1_inv1", "Y"),
            "end": objects.pin_centre(spine.db, "sp_L2_inv1", "A")}
    assert sorted(r["kind"] for r in rows) == ["driver", "end"]
    for r in rows:
        assert (r["x2"], r["y2"]) == pytest.approx(pins[r["kind"]])
    from core.gui.layout_data import load_layout
    lay = load_layout(spine.db)
    got = sorted(e.pin for e in lay.global_ends)
    for a, b in zip(got, sorted(pins.values())):
        assert a == pytest.approx(b)


def test_pin_pieces_have_the_pin_width_and_can_be_deleted(spine):
    spine.eval(f"route_global -net {NET} -rule r")
    pieces = spine.db.global_route_rows(NET, kind="pin")
    assert pieces
    width = global_route.pin_width(spine.db, "sp_L1_inv1", "Y",
                                   __import__("core.objects").objects.pin_centre(
                                       spine.db, "sp_L1_inv1", "Y"))
    assert width and any(r["width"] == pytest.approx(width) for r in pieces)
    # each pin piece runs from its pin to the route: the whole is one piece
    boxes = [global_route.box(r) for r in spine.db.global_route_rows(NET, kind="shapes")]
    pins = [(r["x2"], r["y2"]) for r in spine.db.global_route_rows(NET, kind="ends")]
    assert connected(boxes, pins)
    h = f"global_route:{NET}/{pieces[0]['seq']}"
    assert spine.eval(f"get_db {h} .kind") == "pin"
    out_of(spine)
    assert spine.eval(f"move_wire -wires {h} -next_track up") == ""
    assert "a pin piece is not moved" in out_of(spine)
    assert spine.eval(f"delete_wire -wires {h}") == h
    assert spine.db.global_route_row(NET, pieces[0]["seq"]) is None
    spine.eval("delete_wire -undo")
    assert spine.db.global_route_row(NET, pieces[0]["seq"])["width"] == pieces[0]["width"]
    # the guide is the segments on the tracks only
    assert len(global_route.Guide(spine.db, NET).segs) == len(spine.db.global_route_rows(NET))
