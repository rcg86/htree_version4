"""route_net -min_routing_distance / -max_routing_distance: the wire from the
driver to its nearest load is that long; a shorter route goes out and back
(a hairpin) on free tracks, with as few turns as can be."""

import pytest

pytest.importorskip("scipy")

from core.commands import route_net
from test_route_net import DEF, err, out_of, spine  # noqa: F401  (spine is a fixture)

NET = "sp_L1_inv1_Y"


def lengths(s, net=NET):
    """The route length of the report line, and the line."""
    text = out_of(s)
    line = next(l for l in text.splitlines()
                if ("route length" in l and "asked" in l) or "long enough" in l)
    return float(line.split("route length ")[1].split(" um")[0]), text


def test_the_shortest_way_and_a_hairpin(spine):
    s = spine
    s.eval(f"route_net -net {NET} -rule r")
    text = out_of(s)
    short = float(text.split(f"{NET}: ")[1].split("track length ")[1].split(" um")[0])
    want = round(short + 40, 2)
    s.eval(f"route_net -net {NET} -rule r -min_routing_distance {want} "
           f"-max_routing_distance {want + 10}")
    got, text = lengths(s)
    assert want <= got <= want + 10
    assert "and back, 2 turn(s)" in text                  # out, one track over, back
    line = next(l for l in text.splitlines() if "route length" in l and "asked" in l)
    assert f"(asked {want:g} .. {want + 10:g}): out " in line
    # the wires: one leg out, the jog, the leg back; no violation of the net
    wires = [r for r in s.db.net_wire_rows(NET) if r["kind"] == "wire"]
    assert len(wires) == 3
    s.eval("check_drc")
    drc = out_of(s)
    assert not [l for l in drc.splitlines() if NET in l and "{" in l]


def test_long_enough_already_and_too_long(spine):
    s = spine
    s.eval(f"route_net -net {NET} -rule r -min_routing_distance 1")
    assert "the shortest way is long enough" in out_of(s)
    msg = err(s, f"route_net -net {NET} -rule r -min_routing_distance 1 "
                 f"-max_routing_distance 2")
    assert "HT4-300" in msg and "routing is not possible" in msg
    assert "longer than -max_routing_distance 2" in msg
    assert not [r for r in s.db.net_wire_rows(NET) if r["kind"] == "wire"]   # not routed


def test_no_room_is_an_error(spine):
    s = spine
    msg = err(s, f"route_net -net {NET} -rule r -min_routing_distance 100000")
    assert "HT4-300" in msg and "routing is not possible" in msg and NET in msg
    assert "no hairpin" in msg and "no meander" in msg and "no route through a waypoint" in msg
    assert "NOT ROUTED" in out_of(s)
    assert not [r for r in s.db.net_wire_rows(NET) if r["kind"] == "wire"]   # left unrouted


def test_options(spine):
    s = spine
    assert "goes with -min_routing_distance" in \
        err(s, f"route_net -net {NET} -rule r -max_routing_distance 10")
    assert "must be a distance in um above 0" in \
        err(s, f"route_net -net {NET} -rule r -min_routing_distance 0")
    assert "is less than -min_routing_distance" in \
        err(s, f"route_net -net {NET} -rule r -min_routing_distance 50 "
               f"-max_routing_distance 40")
    assert route_net.DEVIATION == 10.0                     # without -max_routing_distance
    s.eval(f"route_net -net {NET} -rule r -min_routing_distance 60")
    assert "60 .. 70 um (-min_routing_distance, -max_routing_distance)" in out_of(s)


def _want(s):
    """A length 40 um over the net's shortest route, routed plain first."""
    s.eval(f"route_net -net {NET} -rule r")
    text = out_of(s)
    short = float(text.split(f"{NET}: ")[1].split("track length ")[1].split(" um")[0])
    return round(short + 40, 2)


def _no_violations(s):
    s.eval("check_drc")
    drc = out_of(s)
    assert not [l for l in drc.splitlines() if NET in l and "{" in l]


def test_a_meander_where_no_hairpin_fits(spine, monkeypatch):
    s = spine
    want = _want(s)
    real = route_net._detour_folds
    # no hairpin (as in a narrow channel): the meander of 2 legs or more makes it
    monkeypatch.setattr(route_net, "_detour_folds", lambda *a: None if a[-1] == 1 else real(*a))
    s.eval(f"route_net -net {NET} -rule r -min_routing_distance {want} "
           f"-max_routing_distance {want + 10}")
    got, text = lengths(s)
    assert want <= got <= want + 10
    assert "a meander of 2 legs" in text and "HT4-300" not in text
    _no_violations(s)


def test_a_waypoint_where_no_meander_fits(spine, monkeypatch):
    s = spine
    want = _want(s)
    monkeypatch.setattr(route_net, "_detour_folds", lambda *a: None)
    s.eval(f"route_net -net {NET} -rule r -min_routing_distance {want} "
           f"-max_routing_distance {want + 10}")
    got, text = lengths(s)
    assert want <= got <= want + 10
    assert "through a waypoint at {" in text and "HT4-300" not in text
    _no_violations(s)


def test_the_hairpin_is_still_taken_first(spine):
    s = spine
    want = _want(s)
    s.eval(f"route_net -net {NET} -rule r -min_routing_distance {want} "
           f"-max_routing_distance {want + 10}")
    _, text = lengths(s)
    line = next(l for l in text.splitlines() if "route length" in l and "asked" in l)
    assert "and back, 2 turn(s)" in line and "meander" not in line and "waypoint" not in line


def test_a_window_narrower_than_the_step_says_so(spine):
    s = spine
    want = _want(s)
    msg = err(s, f"route_net -net {NET} -rule r -min_routing_distance {want + 0.1} "
                 f"-max_routing_distance {want + 0.2}")
    assert "HT4-300" in msg and ("um a detour changes the length by" in msg
                                 or "give a window at least" in msg)


def test_obeys_directions():
    from types import SimpleNamespace as NS
    from core.commands.route_net import H, V, _obeys_directions
    terms = [NS(direction="horizontal"), NS(direction=None)]
    driver = (H, 0, 0)
    along = NS(reached={0: driver, 1: (V, 5, 5)}, edges={(driver, (H, 1, 0))})
    up = NS(reached={0: driver, 1: (V, 5, 5)}, edges={(driver, (V, 0, 0))})
    assert _obeys_directions(along, terms) and not _obeys_directions(up, terms)
    terms[0].direction = "vertical"            # on the H layer: only a via leaves it
    assert _obeys_directions(up, terms) and not _obeys_directions(along, terms)
