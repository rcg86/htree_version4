"""dump_spine_info / load_spine_info: a built spine, hand fixes included,
written to a Tcl file that sourced into a session with the same tech, LEF and
DEF gives the spine back as it was."""

import pytest

pytest.importorskip("scipy")

from test_copy_obj import routed  # noqa: F401  (a fixture)
from test_route_net import err, out_of

TABLES = {"spine", "inst", "strap", "strap_stretch", "pin_wire", "connection", "spine_member",
          "spine_stub", "spine_net", "net_route_rule", "net_route_status", "net_wire",
          "global_route", "global_route_net", "pin_spec", "driver_path_net"}


def test_spine_rows_holds_what_copy_obj_copies(routed):
    s = routed
    rows = s.db.spine_rows("sp")
    assert set(rows) == TABLES
    assert [r["name"] for r in rows["spine"]] == ["sp"]
    assert {r["name"] for r in rows["inst"]} == \
        {m["inst"] for m in s.db.spine_members(s.db.spine_row("sp")["id"])}
    assert all("id" not in r and "spine_id" not in r for t in rows.values() for r in t)
    nets = {r["name"] for r in rows["spine_net"]}
    insts = {r["name"] for r in rows["inst"]}
    for w in rows["net_wire"]:
        n = w["net"]
        assert n in nets or n.endswith("_stub") or n[3:] in insts or n.startswith("auto_via:"), n
    assert len(rows["net_wire"]) == sum(
        1 for r in s.db.conn.execute("SELECT net FROM net_wire")
        if r["net"] in nets or r["net"][:-5] in nets or r["net"][3:] in insts
        or (r["net"].startswith("auto_via:") and any(f":{o}/" in r["net"] or f":pg:{o}/" in
                                                       r["net"] for o in nets | insts)))


def test_dump_writes_one_load_command(routed, tmp_path):
    import json
    s = routed
    path = tmp_path / "sp.tcl"
    s.eval(f"dump_spine_info -spine [get_db spine sp] -output {path}")
    assert "spine sp written to" in out_of(s)
    text = path.read_text()
    head, _, body = text.partition("-data {\n")
    assert head.splitlines()[0].startswith("# dump_spine_info: spine sp of design")
    assert head.splitlines()[-1] == "load_spine_info -version 1 -spine sp "
    assert body.endswith("\n}\n")
    rows = [json.loads(line) for line in body[:-3].splitlines()]
    tables = {r["table"] for r in rows}
    held = {t for t, r in s.db.spine_rows("sp").items() if r}   # a table with no rows: no line
    assert tables == held | {"spine_spec", "route_rule", "track_assignment"}
    spec = next(r for r in rows if r["table"] == "spine_spec")
    assert spec["name"] == "sp" and "levels:" in spec["yaml_text"]
    assert [r["name"] for r in rows if r["table"] == "route_rule"] == ["r", "r"]
    assert sum(r["table"] == "net_wire" for r in rows) == len(s.db.spine_rows("sp")["net_wire"])
    # the file is one Tcl command: complete as it is
    assert s.tcl.eval(f"info complete {{{text}}}") == "1"


def test_dump_refuses_an_existing_file_without_overwrite(routed, tmp_path):
    s = routed
    path = tmp_path / "sp.tcl"
    path.write_text("keep")
    assert "HT4-331" in err(s, f"dump_spine_info -spine sp -output {path}")
    assert path.read_text() == "keep"
    s.eval(f"dump_spine_info -spine sp -output {path} -overwrite")
    assert path.read_text().startswith("# dump_spine_info")


def test_dump_errors(routed, tmp_path):
    s = routed
    assert "HT4-330" in err(s, f"dump_spine_info -spine nope -output {tmp_path / 'x'}")
    assert "-spine and -output are required" in err(s, "dump_spine_info -spine sp")
    assert not (tmp_path / "x").exists()


# -- load_spine_info: the dump sourced into another session ----------------------------

def fresh(write_lef, tracks=True):
    """A second session with the tech, LEF and DEF of the routed spine's, no spine."""
    import io
    import test_move_spine as m
    from conftest import TECH_LEF
    from core.htree_builder import Session
    s = Session(out=io.StringIO())
    s.eval(f"read_tech -file {{{TECH_LEF}}}")
    s.eval(f"read_lef -file {{{write_lef(m.LEF, 'c2.lef')}}}")
    s.eval(f"read_def -file {{{write_lef(m.DEF % '', 'd2.def')}}}")
    if tracks:
        s.eval(f"assign_track_for_route -layer IA -net {m.PATTERN}")
        s.eval(f"assign_track_for_route -layer IB -net {m.PATTERN}")
    out_of(s)
    return s


def dumped(s, tmp_path, spine="sp"):
    path = tmp_path / f"{spine}.tcl"
    s.eval(f"dump_spine_info -spine {spine} -output {path}")
    out_of(s)
    return path


def src_err(s, path):
    """The error a sourced dump stopped with: source's and the command's."""
    msg = err(s, f"source {path}")
    return msg + out_of(s)


def via_set(s):
    from core import vias
    return sorted((v["net"], v["via_def"], v["bottom"], v["top"], round(v["x"], 6),
                   round(v["y"], 6)) for v in vias.rows(s.db))


def drc(s):
    s.eval("check_drc")
    return [l for l in out_of(s).splitlines() if l.startswith(("  short", "  spacing", "  width",
                                                                 "  open", "  Total"))]


def test_dump_then_source_gives_the_spine_back(routed, tmp_path, write_lef):
    s = routed
    s.eval("set_db [get_db nets sp_L1_inv1_Y] .route_status fixed")     # kept as it is too
    path = dumped(s, tmp_path)
    t = fresh(write_lef)
    assert t.eval(f"source {path}") == "spine:sp"
    text = out_of(t)
    assert "load_spine_info: spine sp loaded:" in text and "read from the data" in text
    assert "HT4-337" not in text and "HT4-335" not in text
    assert t.db.spine_rows("sp") == s.db.spine_rows("sp")              # every row, as it was
    assert via_set(t) == via_set(s)
    assert drc(t) == drc(s)
    for attr in ("root_net", "insts", "spine_output", "stub_length", "path"):
        assert t.eval(f"get_db spine:sp .{attr}") == s.eval(f"get_db spine:sp .{attr}"), attr
    assert t.eval("get_db [get_db nets sp_L1_inv1_Y] .route_status") == "fixed"
    assert t.db.route_rule_layers("r") == s.db.route_rule_layers("r")


def test_copy_obj_from_a_loaded_spine(routed, tmp_path, write_lef):
    s = routed
    path = dumped(s, tmp_path)
    t = fresh(write_lef)
    t.eval(f"source {path}")
    for x in (s, t):
        x.eval("copy_obj -from sp -name sp2 -x_shift 11.52")
    assert t.db.spine_rows("sp2") == s.db.spine_rows("sp2")
    assert drc(t) == drc(s)


def test_a_renamed_root_net_and_its_pin_routes_stay(routed, tmp_path, write_lef):
    s = routed
    s.eval("rename_obj -from [get_db spine:sp .root_net] -to clk_in")
    out_of(s)
    t = fresh(write_lef)
    t.eval(f"source {dumped(s, tmp_path)}")
    assert t.eval("get_db spine:sp .root_net") == "net:clk_in"
    assert t.db.spine_rows("sp") == s.db.spine_rows("sp")


def test_load_refuses_taken_names_and_changes_nothing(routed, tmp_path, write_lef):
    s = routed
    path = dumped(s, tmp_path)
    t = fresh(write_lef)
    t.eval("create_inst -name sp_L2_inv1 -ref_cell INV_RP -location {5 5}")
    before = t.db.conn.total_changes
    msg = src_err(t, path)
    assert "HT4-335" in msg and "instance sp_L2_inv1" in msg
    assert t.db.conn.total_changes == before and t.db.spine_names() == []
    assert t.db.spine_spec_row("sp") is None                          # nothing read either
    s2 = src_err(s, path)                                     # the spine is there
    assert "HT4-335" in s2 and "spine sp" in s2


def test_load_keeps_a_loaded_spec_that_differs(routed, tmp_path, write_lef):
    from test_move_spine import SPEC
    s = routed
    path = dumped(s, tmp_path)
    t = fresh(write_lef)
    t.eval(f"read_spine_spec -file {{{write_lef(SPEC.replace('deviation: 1', 'deviation: 3'), 'o.yaml')}}}")
    out_of(t)
    t.eval(f"source {path}")
    text = out_of(t)
    assert "HT4-339" in text and "spine spec sp as loaded" in text
    assert t.db.spine_spec_row("sp")["deviation"] == 3


def test_load_refuses_a_different_route_rule(routed, tmp_path, write_lef):
    s = routed
    path = dumped(s, tmp_path)
    t = fresh(write_lef)
    t.eval("create_route_rule -name r -layer {IA IB} -width 0.72 -spacing 0.72")
    msg = src_err(t, path)
    assert "HT4-336" in msg and "r IA" in msg
    assert t.db.spine_names() == []


def test_load_warns_about_other_track_assignments(routed, tmp_path, write_lef):
    s = routed
    path = dumped(s, tmp_path)
    t = fresh(write_lef, tracks=False)
    t.eval(f"source {path}")
    text = out_of(t)
    assert "HT4-337" in text and "IA: dumped" in text and "here none" in text
    assert t.db.spine_rows("sp") == s.db.spine_rows("sp")


def test_load_errors(routed, tmp_path, write_lef):
    s = routed
    path = dumped(s, tmp_path)
    t = fresh(write_lef)
    text = path.read_text()
    bad = tmp_path / "v2.tcl"
    bad.write_text(text.replace("-version 1", "-version 2"))
    msg = src_err(t, bad)
    assert "HT4-333" in msg and "version 2 is not known" in msg
    other = tmp_path / "other.tcl"
    other.write_text(text.replace("-spine sp -data", "-spine nope -data"))
    assert "no spine 'nope'" in src_err(t, other)
    assert t.db.spine_names() == []


def test_a_generated_via_definition_comes_with_the_spine(routed, tmp_path, write_lef):
    # insert_vias' VIARULE arrays live in the session, not in the tech: the dump
    # carries the ones the spine's wires use, with their shapes
    s = routed
    box = next(r for r in s.db.net_wire_rows("sp_L1_inv1_Y") if r["kind"] == "cross")
    with s.db.conn:
        vid = s.db.conn.execute("INSERT INTO via_def (name, source, is_default, via_rule, "
                                "extra, text) VALUES ('GEN_T', 'gen', 'false', 'R', "
                                "'ROWCOL 1 1', 'VIA GEN_T')").lastrowid
        for k, layer in enumerate(("IA", "IB"), start=1):
            s.db.conn.execute("INSERT INTO via_def_shape (via_def_id, seq, layer, type, "
                              "points, mask) VALUES (?, ?, ?, 'rect', "
                              "'-0.18 -0.18 0.18 0.18', NULL)", (vid, k, layer))
        s.db.conn.execute("INSERT INTO via_def (name, source, is_default, via_rule, extra, "
                          "text) VALUES ('GEN_U', 'gen', 'false', 'R', 'ROWCOL 1 1', "
                          "'VIA GEN_U')")
        # a via through several layers names a stack of definitions, one per pair
        s.db.conn.execute("UPDATE net_wire SET via_def = 'GEN_T GEN_U' WHERE id = ?",
                          (box["id"],))
        s.db.conn.execute("INSERT INTO via_assignment (bottom, cut, top, net, via_def) "
                          "VALUES ('IA', 'C', 'IB', 'VDD_SOC', 'GEN_T')")
    s.db.via_stamp = None
    t = fresh(write_lef)
    t.eval(f"source {dumped(s, tmp_path)}")
    out_of(t)
    shapes = lambda x: [tuple(r)[2:] for r in x.db.conn.execute(
        "SELECT * FROM via_def_shape WHERE via_def_id = ? ORDER BY seq",
        (x.db.via_def_row("GEN_T")["id"],))]
    assert t.db.via_def_row("GEN_T")["source"] == "gen" and shapes(t) == shapes(s)
    assert via_set(t) == via_set(s)
    assert t.db.via_def_row("GEN_U")["source"] == "gen"
    assert "GEN_T GEN_U" in {r["via_def"] for r in t.db.net_wire_rows("sp_L1_inv1_Y")}
    # the power net's assignment (its shields, its pin routes) comes too
    assert [r["via_def"] for r in t.db.via_assignment_rows() if r["net"] == "VDD_SOC"] == ["GEN_T"]
