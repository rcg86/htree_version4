"""load_full_dump -name <name> -dump_file <file>: a dump_spine_info file read
as a new spine, every instance and net renamed, everything shifted together
(the driver path's buffers too)."""

import pytest

pytest.importorskip("scipy")

from test_copy_obj import routed  # noqa: F401  (a fixture)
from test_driver_path_dump import driven, net  # noqa: F401  (a fixture)
from test_route_net import err, out_of
from test_spine_info import fresh
from core.commands.load_spine_info import renamed


def dumped(s, tmp_path, *flags):
    path = tmp_path / "sp.tcl"
    s.eval(f"dump_spine_info -spine sp -output {path} -overwrite {' '.join(flags)}")
    out_of(s)
    return path


def rects(s, owner):
    return sorted((r["kind"], r["layer"], tuple(round(float(c), 6) for c in r["rect"].split()))
                  for r in s.db.conn.execute("SELECT * FROM net_wire WHERE net = ?", (owner,)))


def shifted(items, dy):
    return sorted((k, lyr, tuple(round(c + (dy if i % 2 else 0), 6) for i, c in enumerate(r)))
                  for k, lyr, r in items)


def violations(s):
    s.eval("check_drc -signal")
    return [l for l in out_of(s).splitlines() if l.startswith(("  short", "  open", "  Total"))]


def test_names():
    assert renamed("sp_L1_inv1", "sp", "hor2") == "hor2_L1_inv1"
    assert renamed("sp_fwd_clk_sp", "sp", "hor2") == "hor2_fwd_clk_hor2"
    assert renamed("mid_buffer_3", "sp", "hor2") == "hor2_mid_buffer_3"
    assert renamed("mid_buffer_3", "sp", "sp") == "mid_buffer_3"


def test_the_spine_and_its_driver_path_come_in_renamed_and_shifted(driven, tmp_path,
                                                                    write_lef):
    s = driven
    path = dumped(s, tmp_path, "-with_driver_path")
    b1y, b2y = net(s, "b1/Y"), net(s, "b2/Y")
    t = fresh(write_lef)
    assert t.eval(f"load_full_dump -name hor2 -dump_file {path} -y_shift -40.32") == "spine:hor2"
    text = out_of(t)
    assert "spine hor2 loaded: 10 instance(s), 10 net(s)" in text
    assert "open, to connect: hor2_b1/A" in text
    assert "HT4-344" not in text                         # 7 whole track steps
    assert {"hor2_L1_inv1", "hor2_mirror_L3_inv2", "hor2_b1", "hor2_b2"} <= set(t.db.inst_names())
    assert not set(t.db.inst_names()) & set(s.db.inst_names())
    assert net(t, "hor2_b2/A") == renamed(b1y, "sp", "hor2")
    assert net(t, "hor2_L1_inv1/A") == net(t, "hor2_mirror_L1_inv1/A") == \
        renamed(b2y, "sp", "hor2")
    assert net(t, "hor2_b1/A") == ""
    for n in (b1y, b2y, "sp_L1_inv1_Y", "sp_L3_inv1_Y_stub"):
        assert rects(t, renamed(n, "sp", "hor2")) == shifted(rects(s, n), -40.32) != [], n
    for new, old in (("hor2_L1_inv1", "sp_L1_inv1"), ("hor2_b1", "b1")):
        assert t.db.pin_spec(new) == s.db.pin_spec(old)
        r, o = t.db.inst_row(new), s.db.inst_row(old)
        assert (round(r["x"] - o["x"], 6), round(r["y"] - o["y"], 6)) == (0, -40.32)
    # the same shorts as the spine sourced as it was (the fixture's own: its two L1
    # cells overlap), none more
    u = fresh(write_lef)
    u.eval(f"source {path}")
    out_of(u)
    assert [l for l in violations(t) if "short" in l] == [l for l in violations(u) if "short" in l]


def test_a_shift_rounds_to_the_track_step(routed, tmp_path):
    s = routed
    path = dumped(s, tmp_path)
    s.eval(f"load_full_dump -name hor2 -dump_file {path} -x_shift 13")
    text = out_of(s)
    assert "-x_shift 13 rounded to 11.52, the nearest whole number of the track step 5.76" in text
    o, r = s.db.inst_row("sp_L2_inv1"), s.db.inst_row("hor2_L2_inv1")
    assert round(r["x"] - o["x"], 6) == 11.52


def test_without_a_shift_and_the_root_net(routed, tmp_path):
    s = routed
    path = dumped(s, tmp_path)
    root = s.eval("get_db spine:sp .root_net")
    s.eval(f"load_full_dump -name hor2 -dump_file {path}")
    out_of(s)
    if root:
        assert s.eval("get_db spine:hor2 .root_net") == "net:" + renamed(root[4:], "sp", "hor2")
    assert rects(s, "hor2_L1_inv1_Y") == rects(s, "sp_L1_inv1_Y")


def test_errors(routed, tmp_path):
    s = routed
    path = dumped(s, tmp_path)
    assert "-name and -dump_file are required" in err(s, "load_full_dump -name x")
    assert "HT4-343" in err(s, f"load_full_dump -name x -dump_file {tmp_path / 'none'}")
    bad = tmp_path / "bad.tcl"
    bad.write_text("puts hello\n")
    assert "not a dump_spine_info file" in err(s, f"load_full_dump -name x -dump_file {bad}")
    assert "must be a plain name" in err(s, f"load_full_dump -name a/b -dump_file {path}")
    assert "must be a number" in err(s, f"load_full_dump -name x -dump_file {path} -y_shift up")
    before = s.db.conn.total_changes
    msg = err(s, f"load_full_dump -name sp -dump_file {path}")            # its own names
    assert "HT4-335" in msg and "give another -name" in msg
    s.eval(f"load_full_dump -name hor2 -dump_file {path} -x_shift 11.52")
    out_of(s)
    assert "spine hor2" in err(s, f"load_full_dump -name hor2 -dump_file {path} -x_shift 23.04")
    assert before < s.db.conn.total_changes
