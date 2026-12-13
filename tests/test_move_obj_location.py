"""move_obj -location {x y}: a spine (its -location point) or an instance (its
lower-left corner) moved to a place, not by a distance (2026-12-11)."""

import pytest

pytest.importorskip("scipy")

from test_copy_obj import routed  # noqa: F401  (a fixture)
from test_move_spine import build, err
from test_route_net import out_of


@pytest.fixture
def spine(tech_session, write_lef):
    return build(tech_session, write_lef)          # sp at {70 100}, rows, 5.76 step


def _insts(s):
    return {r["name"]: (r["x"], r["y"]) for r in s.db.inst_rows()}


def test_spine_to_a_location(spine):
    s = spine
    before = _insts(s)
    got = s.eval("move_obj -location {70 130} sp")
    text = out_of(s)
    assert got == "spine:sp"
    row = s.db.spine_row("sp")
    assert (row["x"], row["y"]) == pytest.approx((70, 130))
    after = _insts(s)
    for name, (x, y) in before.items():
        assert after[name] == pytest.approx((x, y + 30)), name
    assert "to {70 130}" in text


def test_spine_to_a_location_legal(routed):
    # routed on IB only (vertical): x in 5.76 steps, dx 5 -> one step; y moves keep
    # the wires on their tracks, so dy 30 stays. The same as -direction -legal
    s = routed
    s.eval("move_obj -location {75,130} -legal sp")
    text = out_of(s)
    row = s.db.spine_row("sp")
    assert (row["x"], row["y"]) == pytest.approx((75.76, 130))
    assert "rounded to" in text and "to {75.76 130}" in text
    assert "HT4-201" not in text                       # on the tracks still


def test_inst_to_a_location(spine):
    s = spine
    s.eval("create_inst -name u1 -ref_cell INV_RP -location {10 10}")
    out_of(s)
    assert s.eval("move_obj -location {20 5} u1") == "inst:u1"
    r = s.db.inst_row("u1")
    assert (r["x"], r["y"]) == pytest.approx((20, 5))
    s.eval("move_obj -location {30.05 5} -legal inst:u1")     # then onto a site
    r = s.db.inst_row("u1")
    assert r["x"] == pytest.approx(30.0) and r["y"] != pytest.approx(5)
    assert abs(r["y"] - 5) < 1.778


def test_location_errors_change_nothing(spine):
    s = spine
    s.eval("create_inst -name u1 -ref_cell INV_RP -location {10 10}")
    s.eval("create_inst -name u2 -ref_cell INV_RP -location {20 10}")
    before = _insts(s)
    assert "one object" in err(s, "move_obj -location {1 2} {u1 u2}")
    assert "-location" in err(s, "move_obj -location {1 2} -direction up -distance 1 u1")
    assert "-location" in err(s, "move_obj -location {1} u1")
    assert "-location" in err(s, "move_obj -location {a b} u1")
    assert _insts(s) == before
