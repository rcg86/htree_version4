"""Route guides: create_route_guide makes named areas, set_db <net>
.route_guide assigns them, route_net keeps a net inside them (or out of an
-exclude guide) as a hard limit; delete_route_guide removes them."""

import json

import pytest

pytest.importorskip("scipy")

from core.commands.create_route_guide import areas
from core.commands.route_net import GuideFence, _minus
from test_route_net import err, out_of, spine  # noqa: F401  (spine is a fixture)

NET = "sp_L1_inv1_Y"          # routed the shortest way: one IB wire, x 1.26 .. 1.62,
                              # y 1.08 .. 8.42; round BLOCK it goes up to y 15
HANDLE = f"spine_net:sp/{NET}"
BLOCK = (1.0, 3.0, 2.0, 6.0)  # across the middle of that wire
BOX = "{1 3 2 6}"


def rects(s, net=NET, kinds=("wire", "cross", "shield", "extension")):
    return [tuple(float(c) for c in r["rect"].split()) for r in s.db.net_wire_rows(net)
            if r["kind"] in kinds]


def overlaps(a, b):
    return a[0] < b[2] - 1e-6 and b[0] < a[2] - 1e-6 and a[1] < b[3] - 1e-6 and \
        b[1] < a[3] - 1e-6


def inside(a, b):
    return b[0] - 1e-6 <= a[0] and a[2] <= b[2] + 1e-6 and b[1] - 1e-6 <= a[1] and \
        a[3] <= b[3] + 1e-6


def test_names_object_and_set_db(spine):
    s = spine
    assert s.eval("create_route_guide -area {0 0 3 9}") == "route_guide_1"
    assert "no net assigned yet" in out_of(s)
    assert s.eval(f"create_route_guide -area {BOX} -exclude") == "route_guide_2"
    assert s.eval("create_route_guide -name lane -area {{0 0 3 9} {3 0 5 2}}") == "lane"
    assert s.split_list(s.eval("get_db route_guides")) == \
        ("route_guide:route_guide_1", "route_guide:route_guide_2", "route_guide:lane")
    assert s.split_list(s.eval("get_db route_guide:lane .area")) == ("0 0 3 9", "3 0 5 2")
    assert s.eval("get_db route_guide:route_guide_2 .exclude") == "true"
    assert s.eval(f"get_db {HANDLE} .route_guide") == ""            # in no guide
    assert s.db.route_guides(NET) == ([], [])
    s.eval(f"set_db {HANDLE} .route_guide {{lane route_guide:route_guide_2}}")
    assert "on route guide(s) lane route_guide_2" in out_of(s)
    assert s.split_list(s.eval(f"get_db {HANDLE} .route_guide")) == \
        ("route_guide:lane", "route_guide:route_guide_2")
    assert s.eval("get_db route_guide:lane .nets") == HANDLE
    assert s.db.route_guides(NET) == ([(0, 0, 3, 9), (3, 0, 5, 2)], [BLOCK])
    s.eval(f"set_db {HANDLE} .route_guide {{}}")                     # empty: no guide
    assert s.eval(f"get_db {HANDLE} .route_guide") == ""
    assert s.eval("get_db route_guide:lane .nets") == ""
    # the next name after the highest taken
    s.eval("delete_route_guide -name route_guide_1")
    assert s.eval("create_route_guide -area {0 0 1 1}") == "route_guide_3"


def test_exclude_goes_round(spine):
    s = spine
    s.eval(f"route_net -net {NET} -rule r")
    assert any(overlaps(r, BLOCK) for r in rects(s))            # the shortest way crosses it
    out_of(s)
    assert s.eval(f"create_route_guide -area {BOX} -exclude -net {NET}") == "route_guide_1"
    assert "HT4-346" in out_of(s)                                # routed over it now
    s.eval(f"route_net -net {NET} -rule r")
    assert "route guides: route_guide_1 out of {1 3 2 6}" in out_of(s)
    assert rects(s) and not any(overlaps(r, BLOCK) for r in rects(s))


def test_exclude_every_net(spine):
    s = spine
    s.eval(f"create_route_guide -area {BOX} -exclude -all_nets")
    assert "every net" in out_of(s)
    s.eval(f"route_net -net {NET} -rule r")
    assert "(every net)" in out_of(s)
    assert rects(s) and not any(overlaps(r, BLOCK) for r in rects(s))


def test_inside_two_guides_with_shields(spine):
    s = spine
    area = (-10.0, -10.0, 10.0, 20.0)
    s.eval(f"create_route_guide -name in -area {{{' '.join(map(str, area))}}}")
    s.eval(f"create_route_guide -name out -area {BOX} -exclude")
    s.eval(f"set_db {HANDLE} .route_guide {{in out}}")
    s.eval(f"route_net -net {NET} -rule r -shield")
    out_of(s)
    got = rects(s)
    assert got and all(inside(r, area) for r in got)            # shields too
    assert not any(overlaps(r, BLOCK) for r in got)


def test_no_way_inside_is_an_error(spine):
    s = spine
    s.eval(f"route_net -net {NET} -rule r")
    s.eval(f"create_route_guide -area {{0 0 3 5}} -net {NET}")  # the load (y 8) is outside
    out_of(s)
    msg = err(s, f"route_net -net {NET} -rule r")
    assert "HT4-345" in msg and "routing is not possible inside the route guides" in msg
    assert NET in msg
    assert "NOT ROUTED (route guide)" in out_of(s)
    assert not rects(s, kinds=("wire",))                         # left unrouted
    s.eval(f"set_db {HANDLE} .route_guide {{}}")                 # free again: routed
    s.eval(f"route_net -net {NET} -rule r")
    assert rects(s, kinds=("wire",))


def test_length_inside_the_guide(spine):
    s = spine
    s.eval(f"create_route_guide -area {{1 0 2 9}} -net {NET}")  # only the straight column
    out_of(s)
    msg = err(s, f"route_net -net {NET} -rule r -min_routing_distance 100")
    assert "HT4-300" in msg and "(kept inside its route guides)" in msg


def test_delete(spine):
    s = spine
    s.eval(f"create_route_guide -area {{0 0 3 9}} -net {NET}")
    s.eval("create_route_guide -name lane -area {0 0 3 9}")
    out_of(s)
    assert s.split_list(s.eval("delete_route_guide -name route_guide_*")) == ("route_guide_1",)
    assert f"taken off 1 net(s): {NET}" in out_of(s)
    assert s.db.net_route_guide_names(NET) == []
    assert s.eval("delete_route_guide -all") == "lane"
    assert s.eval("get_db route_guides") == ""
    assert "no route guide 'x'" in err(s, "delete_route_guide -name x")
    assert "give -name <guides> or -all" in err(s, "delete_route_guide")


def test_errors(spine):
    s = spine
    assert "-area is required" in err(s, "create_route_guide -name a")
    assert "-area needs" in err(s, "create_route_guide -area {0 0 1}")
    assert "no width" in err(s, "create_route_guide -area {0 0 0 1}")
    assert "no net 'nope'" in err(s, "create_route_guide -net nope -area {0 0 1 1}")
    assert "-all_nets is for an -exclude guide" in \
        err(s, "create_route_guide -area {0 0 1 1} -all_nets")
    assert "plain name" in err(s, "create_route_guide -name {a b} -area {0 0 1 1}")
    s.eval("create_route_guide -name g -area {0 0 1 1}")
    assert "HT4-347" in err(s, "create_route_guide -name g -area {0 0 1 1}")
    assert "no route guide 'h'" in err(s, f"set_db {HANDLE} .route_guide h")


def test_rename_keeps_the_guides(spine):
    s = spine
    s.eval(f"create_route_guide -area {{0 0 3 9}} -net {NET}")
    s.eval(f"rename_obj -from {NET} -to renamed_Y")
    assert s.db.net_route_guide_names("renamed_Y") == ["route_guide_1"]
    assert s.db.net_route_guide_names(NET) == []


def test_old_form_converted(spine):
    """Guides of the first form (areas kept on the net) become named guides."""
    s = spine
    put = lambda k, v: s.db.conn.execute("INSERT INTO meta VALUES (?, ?)", (k, json.dumps(v)))
    put(f"route_guide:{NET}", [{"rect": [0, 0, 3, 9], "exclude": False},
                               {"rect": [1, 1, 2, 2], "exclude": True}])
    put("route_guide:*", [{"rect": [5, 5, 6, 6], "exclude": True}])
    assert s.db.route_guide_names() == ["route_guide_1", "route_guide_2", "route_guide_3"]
    assert s.db.net_route_guide_names(NET) == ["route_guide_1", "route_guide_2"]
    assert s.db.route_guides(NET) == ([(0, 0, 3, 9)], [(1, 1, 2, 2), (5, 5, 6, 6)])
    assert s.db.route_guide_def("route_guide_3")["all_nets"]


def test_fence_bands():
    f = GuideFence(None, [(0, 0, 10, 10), (10, 0, 20, 5)], [(4, 4, 6, 6)])
    assert f.row(1, 2) == [(0, 20)]                              # both rects: one span
    assert f.row(4.5, 5.5) == [(0, 4), (6, 10)]                  # the exclude cut out
    assert f.row(7, 8) == [(0, 10)]
    assert f.col(12, 13) == [(0, 5)]
    assert f.row(11, 12) == []                                    # outside every include
    assert f.holds((0, 1, 20, 2)) and not f.holds((5, 4.5, 7, 5.5))
    assert _minus([(0, 10)], [(2, 3), (5, 12)]) == [(0, 2), (3, 5)]


def test_area_forms(spine):
    s = spine
    assert areas(s, "1 2 3 4") == [(1, 2, 3, 4)]                 # as -area gets them
    assert areas(s, "3 4 1 2") == [(1, 2, 3, 4)]
    assert areas(s, "{1 2 3 4} {5 6 7 8}") == [(1, 2, 3, 4), (5, 6, 7, 8)]


def test_completion(spine):
    from test_complete import comp
    strip = lambda got: [m.strip() for m in got]
    s = spine
    s.eval("create_route_guide -name lane -area {0 0 3 9}")
    assert strip(comp(s, f"set_db {HANDLE} .route_guide ")) == ["lane"]
    assert "route_guide:lane" in strip(comp(s, "get_db route_guide:"))


def test_strap_tap_keeps_clear_of_other_nets(spine):
    """A strap's tap (the crossing the route reaches it from) whose drop to
    the strap passes another net's wire is not used: here every tap of a
    strap is boxed in by foreign wires, and the net is refused, not shorted."""
    from core.commands.route_net import Terminal
    from types import SimpleNamespace as NS
    h, v = NS(width=0.72, spacing=0.72), NS(width=0.72, spacing=0.72, name="IB")
    t = Terminal("strap", "c/Y (strap 5)", (0, 4.8, 6, 5.2), strap=(0, 4.8, 6, 5.2))
    xs, ys = [1.0, 3.0, 5.0], [2.0, 5.0]
    assert sorted(n[1] for n in t._at(0, xs, ys, h, v, None)) == [0, 1, 2]
    stub = ("IB", (0.64, 3.0, 1.36, 20.0))           # a stub on track x 1 ending above y 2
    other = ("IB", (2.64, 0.0, 3.36, 3.5))           # another net's wire on track x 3
    assert sorted(n[1] for n in t._at(0, xs, ys, h, v, None, [stub, other])) == [2]
    assert t._at(0, xs, ys, h, v, None, [stub, other, ("IB", (4.64, 4, 5.36, 9))]) == {}
    assert sorted(n[1] for n in t._at(0, xs, ys, h, v, None, [("IA", (0, 0, 9, 9))])) == \
        [0, 1, 2]                                    # the other layer: no matter
