"""promote_port_to_layer, and how route_net ends at a port: on a layer of its
rule, connected; else left to the top level, at least 1 um from it."""

import pytest

pytest.importorskip("scipy")

from core.commands.route_net import Layer, Terminal, _port_drop
from test_route_net_no_spine import err, lst, ported, rects  # noqa: F401  (ported: fixture)
from test_route_pin import out_of


def shape(s, port):
    return [(r["layer"], [float(c) for c in r["points"].split()])
            for r in s.db.port_shape_rows(s.db.port_row(port)["id"])]


def test_the_port_on_the_layer_the_width_given(ported):
    s = ported
    # clk: H2 {-30.1 29.9 -29.9 30.1}; on IB (vertical): 0.36 across x, along y as long
    # as it was (0.2) and at least the width
    assert lst(s, "promote_port_to_layer -port clk -layer IB -width 0.36") == ["port:t/clk"]
    assert shape(s, "clk") == [("IB", [-30.18, 29.82, -29.82, 30.18])]
    assert "port clk: on IB at {-30.18 29.82 -29.82 30.18}, 0.36 x 0.36 (was H2 " \
        "{-30.1 29.9 -29.9 30.1})" in out_of(s)
    # longer than wide along the layer: kept; across it the width given
    s.eval("promote_port_to_layer -port port:t/clk2 -layer IA -width 0.2")
    assert shape(s, "clk2") == [("IA", [19.76, 30.14, 20.56, 30.34])]   # was 0.8 x 0.8
    # on the die edge (x 100): moved in to lie inside the boundary, still on the edge
    s.eval("promote_port_to_layer -port edge -layer IA -width 0.36")
    assert shape(s, "edge") == [("IA", [99.64, -20.18, 100.0, -19.82])]
    assert "HT4-317" not in out_of(s)


def test_snap_to_track(ported):
    s = ported
    # clk's middle is x -30; the IB signal tracks are 0.72 apart, -30.24 the nearest
    s.eval("promote_port_to_layer -port clk -layer IB -width 0.36 -snap_to_track")
    assert shape(s, "clk") == [("IB", [-30.42, 29.82, -30.06, 30.18])]
    text = out_of(s)
    assert "on the IB signal track at x -30.24 (moved -0.24)" in text and "HT4-318" not in text
    s.eval("route_net -net clk_in -rule r")
    assert "driver port clk: connected on IB" in out_of(s)
    # promoted again, on IA: from the IB shape it has now, its y onto the nearest IA
    # track (30.24)
    s.eval("promote_port_to_layer -port clk -layer IA -width 0.36 -snap_to_track")
    assert shape(s, "clk") == [("IA", [-30.42, 30.06, -30.06, 30.42])]
    assert "on the IA signal track at y 30.24 (moved 0.24)" in out_of(s)
    # edge (x 100) is beyond the last IB signal track (x 50.4): moved there, with a warning
    s.eval("promote_port_to_layer -port edge -layer IB -width 0.36 -snap_to_track")
    assert shape(s, "edge")[0][1][0::2] == [50.22, 50.58]
    assert "HT4-318" in out_of(s)


def test_errors(ported):
    s = ported
    before = shape(s, "clk")
    for options in ("-layer IB -width 1", "-port clk -width 1", "-port clk -layer IB",
                    "-port clk -layer IB -width 0", "-port clk -layer IB -width wide",
                    "-port {} -layer IB -width 1"):
        assert "HT4-001" in err(s, f"promote_port_to_layer {options}"), options
    assert "HT4-315" in err(s, "promote_port_to_layer -port nosuch -layer IB -width 1")
    assert "HT4-316" in err(s, "promote_port_to_layer -port clk -layer C6 -width 1")
    assert "HT4-316" in err(s, "promote_port_to_layer -port clk -layer NOPE -width 1")
    assert "HT4-315" in err(s, "promote_port_to_layer -port idle -layer IB -width 1")
    assert shape(s, "clk") == before


def test_route_net_reaches_a_promoted_port(ported):
    s = ported
    s.eval("route_net -net clk_in -rule r")
    assert "HT4-266" in out_of(s)                  # on H2: left to the top level
    s.eval("promote_port_to_layer -port clk -layer IA -width 0.36")
    out_of(s)
    s.eval("route_net -net clk_in -rule r")
    text = out_of(s)
    assert "HT4-266" not in text and "driver port clk: connected on IA" in text
    # an IA wire on the track by the port (y 30.24, 0.06 off its middle), over it
    assert any(r[1] <= 30.18 and r[3] >= 29.82 and r[0] <= -29.82 and r[2] >= -30.18
               for r in rects(s, "clk_in", "wire", "IA"))


IB, IA = Layer("IB", 0.72, 0.72), Layer("IA", 0.72, 0.72)


def port(layer, box):
    return Terminal("port", "port p", box, pin="p", point=((box[0] + box[2]) / 2,
                                                         (box[1] + box[3]) / 2),
                    shapes=[(layer, box)])


def test_the_drop_from_the_crossing_to_a_port():
    # the route ends at the crossing (5560.2, 1.8); the port on IB below it, on the
    # IB track: an IB wire from the crossing down to the middle of the port
    t = port("IB", (5559.838, 0, 5560.558, 0.72))
    layer, rect, cross = _port_drop(t, 5560.2, 1.8, IA, IB, [])
    assert layer == "IB" and rect == (5559.84, 0.36, 5560.56, 2.16)
    assert cross == pytest.approx((5559.84, 1.44, 5560.56, 2.16))
    # on IA, beside the crossing on its track: an IA wire to it
    layer, rect, _ = _port_drop(port("IA", (5565, 1.6, 5566, 2.0)), 5560.2, 1.8, IA, IB, [])
    assert layer == "IA" and rect == (5559.84, 1.44, 5565.5, 2.16)
    # not on the track (no wire on it would touch the port), or a shape of another net
    # in the way: none
    assert _port_drop(port("IB", (5562, 0, 5562.7, 0.72)), 5560.2, 1.8, IA, IB, []) is None
    assert _port_drop(t, 5560.2, 1.8, IA, IB, [("IB", (5560.0, 0.9, 5560.4, 1.0))]) is None
    assert _port_drop(port("H2", (5559.8, 0, 5560.6, 0.7)), 5560.2, 1.8, IA, IB, []) is None


def test_write_def_writes_a_promoted_port_in_pins(ported, tmp_path):
    from core.def_parser import parse_def
    s = ported
    s.eval(f"write_def -output {tmp_path / 'a.def'}")
    assert "PINS" not in (tmp_path / "a.def").read_text()      # none promoted: no PINS
    s.eval("promote_port_to_layer -port clk -layer IB -width 0.36")
    s.eval(f"write_def -output {tmp_path / 'b.def'}")
    assert "PINS 1" in out_of(s)
    text = (tmp_path / "b.def").read_text()
    # only the promoted port; its new shape and layer, not the old H2 one, about its
    # placement point (FIXED ( -30000 30000 ) N in the design's DEF)
    assert ("PINS 1 ;\n"
            "- clk + NET clk_in + DIRECTION INPUT + USE CLOCK\n"
            "  + LAYER IB ( -180 -180 ) ( 180 180 )\n"
            "  + FIXED ( -30000 30000 ) N ;\n"
            "END PINS\n") in text
    assert "H2" not in text[text.index("PINS 1"):text.index("END PINS")]
    assert text.index("END COMPONENTS") < text.index("PINS 1") < text.index("SPECIALNETS")
    # read back: the same port, on IB, where the database has it
    (port,) = [p for p in parse_def(str(tmp_path / "b.def")).ports if p.name == "clk"]
    assert (port.direction, port.net) == ("in", "clk_in")
    assert [(sh.layer, sh.points) for sh in port.shapes] == [("IB", shape(s, "clk")[0][1])]
    # -sections without pins: not written
    s.eval(f"write_def -output {tmp_path / 'c.def'} -sections specialnets")
    assert "PINS" not in (tmp_path / "c.def").read_text()


# -extend_direction: a wire of the port's net stretched to the design boundary,
# the port put at its end on the boundary.

def ib_wire(s, net="clk_in"):
    (h,) = [h for h in lst(s, f"get_db net:{net} .net_wires")
            if s.eval(f"get_db {h} .kind") == "wire" and s.eval(f"get_db {h} .layer") == "IB"]
    return h


def wire_rect(s, h):
    return [float(v) for v in s.eval(f"get_db {h} .rect").split()]


def test_extend_the_wire_to_the_boundary(ported):
    s = ported
    s.eval("route_net -net clk_in -rule r")
    out_of(s)
    h = ib_wire(s)
    x1, y1, x2, _ = wire_rect(s, h)          # IB at x -30.96, 0.36 wide, up to y 30.42
    assert lst(s, f"promote_port_to_layer -wire {h} -extend_direction top") == ["port:t/clk"]
    # the wire runs up to the die edge (y 100); the port (the net's) on IB, the
    # wire's width square, at that end
    assert wire_rect(s, h) == [x1, y1, x2, 100.0]
    assert shape(s, "clk") == [("IB", [-31.14, 99.64, -30.78, 100.0])]
    text = out_of(s)
    assert f"{h} top edge 30.42 -> 100 (longer by 69.58)" in text
    assert "port clk: on IB at {-31.14 99.64 -30.78 100}, 0.36 x 0.36 (was H2 " \
        "{-30.1 29.9 -29.9 30.1}), at the top end of " + h in text
    assert "HT4-317" not in text


def test_extend_the_selected_wire(ported):
    s = ported
    s.eval("route_net -net clk_in -rule r")
    h = ib_wire(s)
    s.eval(f"select_obj {h}")
    out_of(s)
    # no -wire: the selected one; -width: the port's width across the layer
    s.eval("promote_port_to_layer -extend_direction up -width 0.72")
    assert wire_rect(s, h)[3] == 100.0
    assert shape(s, "clk") == [("IB", [-31.32, 99.28, -30.6, 100.0])]


def test_extend_errors(ported):
    s = ported
    s.eval("route_net -net {clk_in b1_Y} -rule r")
    h = ib_wire(s)
    before, port_before = wire_rect(s, h), shape(s, "clk")
    out_of(s)
    for options in (f"-wire {h} -extend_direction sideways",
                    f"-wire {h} -extend_direction top -snap_to_track",
                    "-extend_direction top"):                 # no -wire, nothing selected
        assert "HT4-001" in err(s, f"promote_port_to_layer {options}"), options
    # across the wire: a vertical wire is not stretched left
    assert "HT4-359" in err(s, f"promote_port_to_layer -wire {h} -extend_direction left")
    # a port that is not on the wire's net
    assert "HT4-359" in err(s, f"promote_port_to_layer -wire {h} -extend_direction top "
                               f"-port clk2")
    # a wire whose net has no port
    other = [h for h in lst(s, "get_db net:b1_Y .net_wires")
             if s.eval(f"get_db {h} .kind") == "wire"][0]
    way = "left" if s.eval(f"get_db {other} .layer") == "IA" else "top"
    assert "HT4-315" in err(s, f"promote_port_to_layer -wire {other} -extend_direction {way}")
    assert wire_rect(s, h) == before and shape(s, "clk") == port_before
    # a fixed net: left as it is
    s.eval("set_db net:clk_in .route_status fixed")
    out_of(s)
    s.eval(f"promote_port_to_layer -wire {h} -extend_direction top")
    assert "HT4-286" in out_of(s)
    assert wire_rect(s, h) == before and shape(s, "clk") == port_before


def test_the_boundary_edge_hit():
    from core.commands.promote_port_to_layer import boundary_hit
    # a die with a notch from the left edge to x -20, y 18 .. 24
    die = [-100, -100, 100, -100, 100, 100, -100, 100, -100, 24, -20, 24, -20, 18, -100, 18]
    assert boundary_hit(die, "left", (-10, 20, -5, 21)) == -20       # the notch's edge
    assert boundary_hit(die, "left", (-10, 30, -5, 31)) == -100
    assert boundary_hit(die, "right", (-10, 20, -5, 21)) == 100
    assert boundary_hit(die, "top", (-50, 0, -49, 5)) == 18          # under the notch
    assert boundary_hit(die, "down", (-50, 30, -49, 35)) == 24       # over it
    assert boundary_hit(die, "top", (0, 0, 1, 5)) == 100


def test_extend_over_other_nets_is_warned(ported):
    s = ported
    s.eval("route_net -net clk_in -rule r")
    h = ib_wire(s)
    # a wire of another net on IB across the way down (x -30.96, y -50)
    s.eval("route_wire -net clk2_in -layer IB -points {-30.96 -52 -30.96 -48} -width 0.36")
    out_of(s)
    s.eval(f"promote_port_to_layer -wire {h} -extend_direction down")
    text = out_of(s)
    assert wire_rect(s, h)[1] == -100.0
    assert shape(s, "clk")[0][1][1] == -100.0
    assert "HT4-360" in text and "net_wire:clk2_in/" in text and "(clk2_in)" in text


def g2_wires(s, net="clk_in"):
    return [h for h in lst(s, f"get_db net:{net} .net_wires")
            if s.eval(f"get_db {h} .layer") == "G2"]


def test_extend_onto_another_layer(ported):
    s = ported
    s.eval("route_net -net clk_in -rule r")
    h = ib_wire(s)
    out_of(s)
    s.eval(f"promote_port_to_layer -wire {h} -extend_direction top -layer G2")
    text = out_of(s)
    # the IB wire stops 1 um short of the die edge (y 100) ...
    assert wire_rect(s, h)[3] == 99.0
    # ... the port on G2, the wire's width, from the edge in by 1 um + the overlap with
    # the IB wire (its width, 0.36): 1.36 long
    assert shape(s, "clk") == [("G2", [-31.14, 98.64, -30.78, 100.0])]
    # a G2 wire of the net under the port, and the vias from G2 up to IB where they overlap
    (g2,) = g2_wires(s)
    assert wire_rect(s, g2) == [-31.14, 98.64, -30.78, 100.0]
    vias_ = [v for v in lst(s, "get_db vias") if v.startswith("via:clk_in/")
             or s.eval(f"get_db {v} .net") == "clk_in"]
    assert any(s.eval(f"get_db {v} .rect").split() == ["-31.14", "98.64", "-30.78", "99"]
               for v in vias_), vias_
    assert "1 um short of the design boundary" in text and "via(s) from G2 to IB" in text


def test_extend_onto_another_layer_shortens_a_wire_on_the_edge(ported):
    s = ported
    s.eval("route_net -net clk_in -rule r")
    h = ib_wire(s)
    s.eval(f"promote_port_to_layer -wire {h} -extend_direction top")
    assert wire_rect(s, h)[3] == 100.0
    out_of(s)
    # again onto G2: the wire on the edge is pulled back 1 um
    s.eval(f"promote_port_to_layer -wire {h} -extend_direction top -layer G2 -width 0.18")
    assert wire_rect(s, h)[3] == 99.0
    # -width: the port's width across; the overlap along is the wire's width (0.36)
    assert shape(s, "clk") == [("G2", [-31.05, 98.64, -30.87, 100.0])]
    assert "HT4-316" in err(s, f"promote_port_to_layer -wire {h} -extend_direction top "
                               f"-layer NOPE")


def test_extend_onto_another_layer_in_the_def(ported, tmp_path):
    s = ported
    s.eval("route_net -net clk_in -rule r")
    h = ib_wire(s)
    s.eval(f"promote_port_to_layer -wire {h} -extend_direction top -layer G2")
    s.eval(f"write_def -output {tmp_path / 'a.def'}")
    text = (tmp_path / "a.def").read_text()
    # the G2 wire under the port is written with the net's routing (DEF units, 1000),
    # beside the IB wire pulled back to y 99
    net = text[text.index("- clk_in\n"):]
    net = net[:net.index(";\n") + 2]
    assert "+ RECT G2 ( -31140 98640 ) ( -30780 100000 )" in net, net
    assert "+ RECT IB ( -31140 9089 ) ( -30780 99000 )" in net, net


def test_pull_back(ported):
    s = ported
    s.eval("route_net -net clk_in -rule r")
    h = ib_wire(s)
    out_of(s)
    s.eval(f"promote_port_to_layer -wire {h} -extend_direction top -layer G2 -pull_back 2.5")
    assert wire_rect(s, h)[3] == 97.5
    # 2.5 + the overlap (0.36) long
    assert shape(s, "clk") == [("G2", [-31.14, 97.14, -30.78, 100.0])]
    assert "2.5 um short of the design boundary" in out_of(s)
    # 0: the wire to the boundary, the port the overlap only
    s.eval(f"promote_port_to_layer -wire {h} -extend_direction top -layer G2 -pull_back 0")
    assert wire_rect(s, h)[3] == 100.0
    assert shape(s, "clk") == [("G2", [-31.14, 99.64, -30.78, 100.0])]
    for bad in ("-pull_back -1", "-pull_back far", "-pull_back 1 -layer IB", "-pull_back 1"):
        assert "HT4-001" in err(s, f"promote_port_to_layer -wire {h} -extend_direction top "
                                   f"{bad}"), bad
    assert "HT4-001" in err(s, "promote_port_to_layer -port clk -layer IB -width 1 "
                               "-pull_back 1")


def test_vias_on_the_wire_given_only(ported):
    s = ported
    s.eval("route_net -net clk_in -rule r")
    h = ib_wire(s)
    # another IB wire of the net beside it (x -30.78 .. -30.42), under the port's G2
    # wire too once that is 1 um wide (x -31.46 .. -30.46)
    s.eval("route_wire -net clk_in -layer IB -points {-30.6 95 -30.6 99.7} -width 0.36")
    out_of(s)
    s.eval(f"promote_port_to_layer -wire {h} -extend_direction top -layer G2 -width 1")
    on = [v for v in lst(s, "get_db vias") if s.eval(f"get_db {v} .net") == "clk_in"
          and s.eval(f"get_db {v} .rect").split()[1] == "98.64"]
    # one via, on the overlap with the wire given ({-31.14 98.64 -30.78 99})
    assert [s.eval(f"get_db {v} .rect") for v in on] == ["-31.14 98.64 -30.78 99"]
