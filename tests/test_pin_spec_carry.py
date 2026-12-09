"""The pin routing spec route_pin routed an instance with (.pin_spec) goes
with the instance: copy_obj gives each copy its source's, dump_spine_info /
load_spine_info write and read it back (and the named specs it names), and
rename_obj keeps it under the new name."""

import json

import pytest

pytest.importorskip("scipy")

from test_copy_obj import routed  # noqa: F401  (a fixture)
from test_route_net import out_of
from test_spine_info import dumped, fresh

NAMED = """pin_routing:
  narrow:
    width: 0.36
    spacing: 0.36
    nets: [VSS, VDD_SOC, SIGNAL, VSS, SIGNAL, VDD_SOC]
"""


def specs(s, prefix):
    """{inst suffix: (spec, file)} of the instances named prefix_*."""
    return {n[len(prefix):]: s.db.pin_spec(n) for n in s.db.inst_names()
            if n.startswith(prefix + "_")}


@pytest.fixture
def named(routed, write_lef):
    """The routed spine, sp_L1_inv1 routed again with the named spec narrow."""
    s = routed
    s.eval(f"read_pin_spec -file {write_lef(NAMED, 'named.yaml')}")
    s.eval("route_pin -inst sp_L1_inv1 -spec_name narrow")
    out_of(s)
    return s


def test_every_routed_instance_has_its_spec(named):
    s = named
    got = specs(s, "sp")
    assert got and all(v is not None for v in got.values())
    assert s.eval("get_db inst:sp_L1_inv1 .pin_spec") == "narrow"
    assert s.eval("get_db inst:sp_L2_inv1 .pin_spec") == "default"


def test_copy_obj_gives_each_copy_its_sources_spec(named):
    s = named
    s.eval("copy_obj -from sp -name cp -x_shift 11.52")
    assert specs(s, "cp") == specs(s, "sp")
    assert s.eval("get_db inst:cp_L1_inv1 .pin_spec") == "narrow"
    assert s.eval("get_db inst:cp_L2_inv1 .pin_spec") == "default"
    # the copy's pin routes are made again with it, not the built-in spec
    s.eval("route_pin -inst cp_L1_inv1")
    assert s.db.pin_spec("cp_L1_inv1")[1] == "narrow"

    def heights(inst):
        return sorted({round(float(r["rect"].split()[3]) - float(r["rect"].split()[1]), 6)
                       for r in s.db.strap_rows(inst)})
    assert heights("cp_L1_inv1") == heights("sp_L1_inv1") == [0.36]     # narrow's width
    assert heights("cp_L2_inv1") == [0.72]                              # the built-in's


def test_dump_and_load_carry_the_specs_and_the_named_ones(named, tmp_path, write_lef):
    s = named
    path = dumped(s, tmp_path)
    rows = [json.loads(line) for line in path.read_text().split("-data {\n")[1][:-3].splitlines()]
    kept = {r["inst"]: r["file"] for r in rows if r["table"] == "pin_spec"}
    assert kept["sp_L1_inv1"] == "narrow" and kept["sp_L2_inv1"] is None
    assert [r["name"] for r in rows if r["table"] == "pin_spec_def"] == ["narrow"]
    t = fresh(write_lef)                               # narrow not read here
    t.eval(f"source {path}")
    text = out_of(t)
    assert "instance pin spec(s), pin routing spec(s) narrow read from the data" in text
    assert specs(t, "sp") == specs(s, "sp")
    assert t.db.pin_spec_def("narrow") == s.db.pin_spec_def("narrow")
    assert t.eval("get_db inst:sp_L1_inv1 .pin_spec") == "narrow"


def test_load_keeps_a_named_spec_of_the_session_that_differs(named, tmp_path, write_lef):
    s = named
    path = dumped(s, tmp_path)
    t = fresh(write_lef)
    t.eval(f"read_pin_spec -file {write_lef(NAMED.replace('0.36', '0.5'), 'other.yaml')}")
    mine = t.db.pin_spec_def("narrow")
    out_of(t)
    t.eval(f"source {path}")
    assert "(HT4-339)" in out_of(t) and t.db.pin_spec_def("narrow") == mine
    assert specs(t, "sp") == specs(s, "sp")           # the instances keep what they had


def test_a_dump_without_specs_still_loads(named, tmp_path, write_lef):
    s = named
    path = dumped(s, tmp_path)
    text = "\n".join(line for line in path.read_text().splitlines()
                     if '"table": "pin_spec' not in line)
    path.write_text(text + "\n")
    t = fresh(write_lef)
    assert t.eval(f"source {path}") == "spine:sp"
    assert "no instance pin spec in the data" in out_of(t)
    assert all(v is None for v in specs(t, "sp").values())


def test_rename_obj_keeps_the_spec(named):
    s = named
    s.eval("rename_obj -from sp_L1_inv1 -to blk_inv")
    assert s.db.pin_spec("blk_inv")[1] == "narrow" and s.db.pin_spec("sp_L1_inv1") is None
    assert s.eval("get_db inst:blk_inv .pin_spec") == "narrow"
