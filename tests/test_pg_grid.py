"""insert_pg_grid: wires of the power nets on a layer's power tracks, from
the design boundary to the boundary, short of it by -pull_back_distance,
broken clear of other nets' shapes."""

import pytest

pytest.importorskip("scipy")

from test_move_spine import build, err
from test_route_pin import out_of

# the test die is an L: x 0 .. 100 up to y 40, then x 60 .. 100 up to y 200;
# IA tracks at y 0.36 + 0.72 k, VDD on k % 8 == 0, VSS on k % 8 == 4


def rects(s, net=None):
    return [tuple(float(c) for c in r["rect"].split()) for r in s.db.net_wire_rows("pg_grid:IA")
            if net is None or r["shield_net"] == net]


@pytest.fixture
def grid(tech_session, write_lef):
    s = build(tech_session, write_lef, rows=False)
    s.eval("route_pin -inst [get_db insts .name]")
    s.eval("create_route_rule -name r -layer {IA IB} -width 0.36 -spacing 0.36")
    out_of(s)
    return s


def test_every_power_track_boundary_to_boundary(grid):
    s = grid
    made = s.split_list(s.eval("insert_pg_grid -layer IA -pull_back_distance 1"))
    text = out_of(s)
    assert made and len(made) == len(rects(s))
    assert "insert_pg_grid: IA horizontal power tracks, 0.36 wide" in text
    # the first VDD track, y 0.36, is in the wide part: 1 um in from x 0 and x 100
    assert (1, 0.18, 99, 0.54) in rects(s, "VDD")
    # VSS at y 3.24 too; nothing on the signal and NA tracks
    assert (1, 3.06, 99, 3.42) in rects(s, "VSS")
    assert {r[1] for r in rects(s)} <= {round(0.18 + 0.72 * k, 6) for k in range(0, 278, 4)}
    # in the narrow part, x 60 .. 100: from 61 to 99 where nothing is in the way
    high = [r for r in rects(s) if r[1] > 150]
    assert high and all(r[0] >= 61 - 1e-6 and r[2] <= 99 + 1e-6 for r in high)
    assert (61, 190.26, 99, 190.62) in rects(s, "VDD")                 # k = 264


def test_broken_clear_of_the_spine_cells(grid):
    s = grid
    s.eval("check_drc")
    shorts = [l for l in out_of(s).splitlines() if l.startswith("  short")]
    s.eval("insert_pg_grid -layer IA")
    text = out_of(s)
    assert "left out where shapes of other nets are on IA" in text
    # a track over the cells' straps is cut, at least the spacing from them
    straps = [tuple(float(c) for c in r["rect"].split()) for r in s.db.strap_rows()
              if r["layer"] == "IA" and r["net"] not in ("VDD", "VSS")]
    for g in rects(s):
        for st in straps:
            dy = max(st[1] - g[3], g[1] - st[3], 0)
            dx = max(st[0] - g[2], g[0] - st[2], 0)
            assert max(dx, dy) >= 0.36 - 1e-6, (g, st)
    s.eval("check_drc")
    drc = out_of(s)
    # the test spine's own strap overlaps stay; no grid wire is in a short or too near
    assert [l for l in drc.splitlines() if l.startswith("  short")] == shorts
    assert "  spacing   tech    -       0" in drc
    assert not [l for l in drc.splitlines()
                if "pg_grid" in l and ("overlap" in l or "apart" in l)]


def test_again_replaces_and_pull_back(grid):
    s = grid
    s.eval("insert_pg_grid -layer IA")
    n = len(rects(s))
    s.eval("insert_pg_grid -layer IA -pull_back_distance 0")
    assert "(replacing" in out_of(s) and len(rects(s)) == n
    assert (0, 0.18, 100, 0.54) in rects(s, "VDD")
    # write_def writes them under their power net
    assert s.eval("get_db [lindex [get_db net_wires pg_grid:IA/*] 0] .kind") == "pg_grid"


def test_errors(grid):
    s = grid
    assert "-layer is required" in err(s, "insert_pg_grid")
    assert "HT4-309" in err(s, "insert_pg_grid -layer H2")              # no track assignment
    assert "not in tech" in err(s, "insert_pg_grid -layer NOPE")
    assert "-pull_back_distance must be" in err(s, "insert_pg_grid -layer IA "
                                                   "-pull_back_distance -1")
    assert rects(s) == []


def test_write_def_writes_them_under_their_power_net(grid, tmp_path):
    s = grid
    s.eval("insert_pg_grid -layer IA")
    out_of(s)
    path = tmp_path / "g.def"
    s.eval(f"write_def -output {path}")
    text = path.read_text()
    special = text[text.index("SPECIALNETS"):text.index("END SPECIALNETS")]
    nets = {}                            # each special net's statement
    for part in special.split("\n- ")[1:]:
        name = part.split()[0]
        nets[name] = part[:part.index(";")]
    assert "+ RECT IA ( 1000 180 ) ( 99000 540 )" in nets["VDD"]     # the first VDD track
    assert "+ RECT IA ( 1000 3060 ) ( 99000 3420 )" in nets["VSS"]


def test_keep_out_margins_per_instance(grid):
    # two cells in the wide part, nothing else near, each over a VDD track (y 11.88 and
    # 23.4): pg_keepout_margin gives k1 {2 0 2 0} and k2 {5 0 1 0}; the IA power tracks
    # over each stop that far before its left and after its right edge; the others pass
    s = grid
    ref = s.db.inst_rows()[0]["ref_cell"]
    s.eval(f"create_inst -name k1 -ref_cell {ref} -location {{20 11}}")
    s.eval(f"create_inst -name k2 -ref_cell {ref} -location {{40 22.5}}")
    s.eval("pg_keepout_margin -keepout_instance k1 -keep_out_distance {2 0 2 0}")
    assert "pg_keepout_margin: 1 instance(s): no insert_pg_grid wire within 2 0 2 0 um" \
        in out_of(s)
    s.eval("pg_keepout_margin -keepout_instance inst:k2 -keep_out_distance {5 0 1 0}")
    assert s.eval("get_db inst:k1 .pg_keepout") == "2 0 2 0"
    assert s.eval("get_db inst:k2 .pg_keepout") == "5 0 1 0"
    out_of(s)
    s.eval("insert_pg_grid -layer IA")
    assert "and 2 by their pg_keepout_margin margins" in out_of(s)
    for name, left, right in (("k1", 2, 2), ("k2", 5, 1)):
        x1, y1, x2, y2 = (float(c) for c in s.eval(f"get_db inst:{name} .bbox").split())
        over = [r for r in rects(s) if r[1] < y2 and r[3] > y1]          # tracks over it
        assert over, name
        for r in over:                   # none inside the box, ends right at its edges
            assert r[2] <= x1 - left + 1e-6 or r[0] >= x2 + right - 1e-6, (name, r)
        ends = {round(r[2], 6) for r in over} | {round(r[0], 6) for r in over}
        assert round(x1 - left, 6) in ends and round(x2 + right, 6) in ends, name
    # a track just above k1 (0 there): through, 1 um from both die edges
    y2 = float(s.eval("get_db inst:k1 .bbox").split()[3])
    assert any(y2 <= r[1] < y2 + 3 and r[0] == 1 and r[2] == 99 for r in rects(s))
    # kept in the database; -remove drops it: with no -inst_spacing the track over k2
    # runs through again
    s.eval("pg_keepout_margin -keepout_instance k2 -remove")
    assert s.eval("get_db inst:k2 .pg_keepout") == ""
    s.eval("insert_pg_grid -layer IA -inst_spacing 0")
    x1, y1, x2, y2 = (float(c) for c in s.eval("get_db inst:k2 .bbox").split())
    assert any(r[1] < y2 and r[3] > y1 and r[0] == 1 and r[2] == 99 for r in rects(s))
    for options in ("-keep_out_distance {2 0 2 0}", "-keepout_instance k1",
                    "-keepout_instance k1 -keep_out_distance {2 0 2}",
                    "-keepout_instance k1 -keep_out_distance {2 -1 2 0}",
                    "-keepout_instance k1 -keep_out_distance {2 0 2 0} -remove"):
        assert "HT4-001" in err(s, f"pg_keepout_margin {options}"), options
    assert "nosuch" in err(s, "pg_keepout_margin -keepout_instance nosuch -remove")


def test_inst_spacing_around_every_instance(grid):
    # no pg_keepout_margin: every instance is kept 1.5 um clear on all four sides by
    # default, -inst_spacing sets another distance, 0 none
    s = grid
    ref = s.db.inst_rows()[0]["ref_cell"]
    s.eval(f"create_inst -name k1 -ref_cell {ref} -location {{20 11}}")
    out_of(s)
    for option, gap in (("", 1.5), ("-inst_spacing 3", 3.0)):
        s.eval(f"insert_pg_grid -layer IA {option}")
        assert f"instance(s) by {gap:g} um" in out_of(s)
        x1, y1, x2, y2 = (float(c) for c in s.eval("get_db inst:k1 .bbox").split())
        near = [r for r in rects(s) if r[1] < y2 + gap - 1e-6 and r[3] > y1 - gap + 1e-6]
        assert near, option                   # tracks over it and within gap above / below
        for r in near:
            assert r[2] <= x1 - gap + 1e-6 or r[0] >= x2 + gap - 1e-6, (option, r)
        for g in rects(s):                    # no grid wire nearer than gap on any side
            dx = max(x1 - g[2], g[0] - x2, 0)
            dy = max(y1 - g[3], g[1] - y2, 0)
            assert max(dx, dy) >= gap - 1e-6, (option, g)
    s.eval("insert_pg_grid -layer IA -inst_spacing 0")
    assert "kept out of" not in out_of(s)
    x1, y1, x2, y2 = (float(c) for c in s.eval("get_db inst:k1 .bbox").split())
    assert any(r[1] < y2 and r[3] > y1 and r[0] == 1 and r[2] == 99 for r in rects(s))
    assert "-inst_spacing must be" in err(s, "insert_pg_grid -layer IA -inst_spacing -1")
