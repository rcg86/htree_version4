"""all_fanout's path tables (-num_paths): a row per cell with the routed
length of the net that reaches it, from the start, and by layer."""

import re
from types import SimpleNamespace

import pytest

pytest.importorskip("scipy")

from core import path_route
from test_route_pin import err, out_of
from test_vias import routed, via_session  # noqa: F401  (fixtures)


def tables(text):
    """{path number: [row words]} of the path tables in text."""
    found, k = {}, None
    for line in text.splitlines():
        m = re.match(r"path (\d+): ", line)
        if m:
            k = int(m.group(1))
            found[k] = []
        elif line.startswith("All paths"):
            k = None
        elif k is not None and re.match(r"\s+\d+\s", line):
            found[k].append(re.split(r"\s{2,}", line.strip()))
    return found


def head(text):
    return next(l.split("  ") for l in text.splitlines() if l.strip().startswith("#  Cell"))


def start_of(s):
    """An output pin of the routed spine that reaches more than one end."""
    return next(f"{r['driver']}/Y" for r in s.db.spine_net_rows(s.db.spine_row("sp")["id"])
                if len(r["loads"].split()) > 1)


def test_one_table_by_default_and_n_with_num_paths(routed):
    s = routed
    start = start_of(s)
    ends = s.split_list(s.eval(f"all_fanout -from {start}"))
    text = out_of(s)
    assert len(ends) > 1
    assert list(tables(text)) == [1]
    assert "All paths:" in text and "-num_paths <n> for more" in text
    s.eval(f"all_fanout -from {start} -num_paths 2")
    assert list(tables(out_of(s))) == [1, 2]
    s.eval(f"all_fanout -from {start} -num_paths 99")          # more than there are
    assert len(tables(out_of(s))) == len(ends)


def test_the_rows_add_up_by_layer(routed):
    s = routed
    s.eval(f"all_fanout -from {start_of(s)}")
    text = out_of(s)
    cols = [c.strip() for c in head(text) if c.strip()]
    assert cols[:5] == ["#", "Cell", "Ref name", "Route (um)", "Total (um)"]
    layers = [c[:-5] for c in cols[5:] if not c.startswith("Total")]
    assert set(layers) <= {"IA", "IB"} and layers
    rows = tables(text)[1]
    total = 0.0
    for r in rows:
        route, run = float(r[3]), float(r[4])
        by = [float(v) for v in r[5:5 + len(layers)]]
        total += route
        assert route > 0 or r[1].startswith("stub ")
        assert run == pytest.approx(total, abs=2e-3)
        assert sum(by) == pytest.approx(route, abs=2e-3)
    assert sum(float(r[-1]) + float(r[-2]) for r in rows[-1:]) == pytest.approx(total, abs=4e-3)


def test_an_unrouted_net_is_marked_and_left_out(routed):
    s = routed
    start = start_of(s)
    first = s.split_list(s.eval(f"all_fanout -from {start}"))[0]
    out_of(s)
    net = s.eval(f"get_db pin:{start} .net.name")
    s.eval(f"delete_route -nets {net}")
    out_of(s)
    s.eval(f"all_fanout -from {start}")
    text = out_of(s)
    assert "not routed" in tables(text)[1][0]
    assert "* 1 net(s) of the path without a route" in text
    assert first


def test_num_paths_must_be_a_whole_number(routed):
    s = routed
    start = start_of(s)
    for bad in ("0", "-1", "two"):
        assert "-num_paths must be a whole number" in err(s, f"all_fanout -from {start} "
                                                           f"-num_paths {bad}")


def test_the_length_runs_along_the_centre_lines(monkeypatch):
    # an L: IA from x 0 to 100 at y 0, IB from y 0 to 50 at x 100 (width 1)
    rows = [{"kind": "wire", "layer": "IA", "rect": "-0.5 -0.5 100.5 0.5"},
            {"kind": "wire", "layer": "IB", "rect": "99.5 -0.5 100.5 50.5"},
            {"kind": "shield", "layer": "IA", "rect": "-0.5 2 100.5 3"}]
    db = SimpleNamespace(net_wire_rows=lambda net: rows, stub_wire_rows=lambda net: [])
    g = path_route.NetRoute(db, "n")
    um, by = g.length(g.reach([(-1, -1, 1, 1)]), g.reach([(99, 49, 101, 51)]))
    assert um == pytest.approx(150) and by == pytest.approx({"IA": 100, "IB": 50})
    # a load half way along the IA wire: only that far
    g = path_route.NetRoute(db, "n")
    um, by = g.length(g.reach([(-1, -1, 1, 1)]), g.reach([(49, -1, 51, 1)]))
    assert um == pytest.approx(50) and by == {"IA": pytest.approx(50)}
    # nothing joins a shape no wire reaches
    g = path_route.NetRoute(db, "n")
    assert g.length(g.reach([(-1, -1, 1, 1)]), g.reach([(300, 300, 301, 301)])) is None


def test_a_stub_row_has_the_stub_in_it(routed):
    s = routed
    s.eval(f"all_fanout -from {start_of(s)}")
    rows = tables(out_of(s))[1]
    last = rows[-1]
    assert last[1].startswith("stub ")
    spine, stub = last[1].split()[1].split("/")
    pts = next([float(v) for v in r["points"].split()] for r in
               s.db.spine_stub_rows(s.db.spine_row(spine)["id"]) if r["name"] == stub)
    along = sum(abs(pts[k + 2] - pts[k]) + abs(pts[k + 3] - pts[k + 1])
                for k in range(0, len(pts) - 2, 2))
    assert float(last[3]) >= along - 1e-3            # the tap, + the whole stub


def test_stub_length_straight_and_bent():
    # straight: as long as its wire; bent: centre line end to end
    assert path_route.stub_length([("IB", (0, 0, 1, 100))]) == (pytest.approx(100),
                                                                {"IB": pytest.approx(100)})
    um, by = path_route.stub_length([("IB", (0, 0, 1, 50.5)), ("IA", (0, 49.5, 30.5, 50.5)),
                                     ("IB", (29.5, 49.5, 30.5, 100))])
    assert um == pytest.approx(50 + 29.5 + 50)      # x 0.5 .. 30 between the bends
    assert by == {"IB": pytest.approx(100), "IA": pytest.approx(29.5)}


def test_the_report_to_a_file(routed, tmp_path):
    s = routed
    start = start_of(s)
    rpt = tmp_path / "fanout.rpt"
    ends = s.split_list(s.eval(f"all_fanout -from {start} -num_paths 2 -file {rpt}"))
    shown = out_of(s)
    text = rpt.read_text()
    assert list(tables(text)) == [1, 2] and "All paths:" in text
    assert "path 1:" not in shown and f"written to {rpt}" in shown
    assert text.rstrip("\n").splitlines()[-1] in shown       # the summary line
    assert len(ends) > 1
    assert "HT4-350" in err(s, f"all_fanout -from {start} -file {rpt}")
    s.eval(f"all_fanout -from {start} -file {rpt} -overwrite")
    out_of(s)
    assert list(tables(rpt.read_text())) == [1]
    assert "-overwrite needs -file" in err(s, f"all_fanout -from {start} -overwrite")
    assert "HT4-351" in err(s, f"all_fanout -from {start} -file {tmp_path}/no/such/dir/f.rpt")
