"""create_route_guide -area <area> [-name <name>] [-net <nets>] [-exclude]
[-all_nets]: a named route guide, an area the routes of the nets assigned to
it must stay inside (or, with -exclude, out of). Returns its name.

    create_route_guide -area {100 200 900 260}                  -> route_guide_1
    create_route_guide -area {{100 200 900 260} {880 200 940 1400}} -name clk_lane
    create_route_guide -area {400 180 500 300} -exclude -net clk_Y
    create_route_guide -area {400 180 500 300} -exclude -all_nets
    set_db [get_db nets clk_*] .route_guide clk_lane
    set_db net:clk_Y .route_guide {}                             no guide

A net is bound by the guides assigned to it (set_db <net> .route_guide, or
-net here) and by every -all_nets exclude guide; a net with none is free.
Several guides (and several areas of one) to stay inside are one region.
route_net and route_track keep it as a hard limit, as they keep the design
boundary: a net that cannot be routed in it is not routed (HT4-345).
"""

import re

from core.commands import route_net
from core.messages import HtreeError, info, warn
from core.options import parse_options

NAME = "create_route_guide"
SUMMARY = "Make a named route guide: an area nets are routed only inside (or out of)"
# Options and their kind (value | flag), also used by <tab> completion.
OPTIONS = {"-area": "value", "-name": "value", "-net": "value", "-exclude": "flag",
           "-all_nets": "flag"}

USAGE = 1
BAD_AREA = 245
TAKEN = 347           # a route guide of that name exists
OUTSIDE_NOW = 346     # WARN: a net's routing now leaves its guides: route it again
TOL = 1e-6
PLAIN = re.compile(r"^[A-Za-z_][\w.\-]*$")


def run(session, argv):
    opts, _ = parse_options(NAME, argv, OPTIONS)
    db, out = session.db, session.out
    usage = ("Usage: create_route_guide -area {x1 y1 x2 y2} [-name <name>] [-net <nets>] "
             "[-exclude] [-all_nets]")
    if "-area" not in opts:
        raise HtreeError(USAGE, f"{NAME}: -area is required. {usage}")
    if opts["-all_nets"] and not opts["-exclude"]:
        raise HtreeError(USAGE, f"{NAME}: -all_nets is for an -exclude guide (an area no net "
                         f"is routed over). {usage}")
    if opts["-all_nets"] and "-net" in opts:
        raise HtreeError(USAGE, f"{NAME}: -all_nets binds every net: not with -net. {usage}")
    rects = areas(session, opts["-area"])
    nets = net_names(session, opts["-net"], NAME) if "-net" in opts else []
    name = opts.get("-name") or db.next_route_guide_name()
    if not PLAIN.match(name):
        raise HtreeError(USAGE, f"{NAME}: -name must be a plain name (letters, digits, _ . -), "
                         f"got '{name}'")
    if db.route_guide_def(name) is not None:
        raise HtreeError(TAKEN, f"{NAME}: there is a route guide '{name}' already (get_db "
                         f"route_guides; delete_route_guide)")
    db.create_route_guide(name, rects, opts["-exclude"], opts["-all_nets"])
    for net in nets:
        db.set_net_route_guides(net, db.net_route_guide_names(net) + [name])
    what = "an area kept free" if opts["-exclude"] else "an area to route inside"
    who = ("every net" if opts["-all_nets"] else
           f"assigned to {' '.join(nets)}" if nets else
           "no net assigned yet (set_db <net> .route_guide " + name + ")")
    info(f"{NAME}: route guide {name}: {what}, {route_net._rects(rects)}; {who}", out)
    if opts["-all_nets"]:
        check_now(db, [r["name"] for s in db.spine_names()
                       for r in db.spine_net_rows(db.spine_row(s)["id"])], out, NAME)
    else:
        check_now(db, nets, out, NAME)
    return name


def net_names(session, text, cmd):
    """The net names of -net (names, patterns, spine_net:/net: handles)."""
    try:
        found = route_net._nets(session, text, None, cmd)
    except HtreeError as exc:
        raise HtreeError(exc.msg_id, exc.text.replace("route_net:", f"{cmd}:")) from None
    return [row["name"] for _, row in found]


def areas(session, text, cmd=NAME):
    """[(x1, y1, x2, y2)] of {x1 y1 x2 y2} or {{x1 y1 x2 y2} {...}}."""
    words = list(session.split_list(text))
    flat = all(len(session.split_list(w)) == 1 for w in words)
    boxes = [words[k:k + 4] for k in range(0, len(words), 4)] if flat else \
        [list(session.split_list(w)) for w in words]
    rects = []
    for box in boxes:
        try:
            x1, y1, x2, y2 = (float(w) for w in box)
        except (ValueError, TypeError):
            raise HtreeError(BAD_AREA, f"{cmd}: -area needs {{x1 y1 x2 y2}} (microns), or a "
                             f"list of them, got '{text}'") from None
        if abs(x2 - x1) < TOL or abs(y2 - y1) < TOL:
            raise HtreeError(BAD_AREA, f"{cmd}: -area {{{' '.join(box)}}} has no width or "
                             f"no height")
        rects.append((min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)))
    if not rects:
        raise HtreeError(BAD_AREA, f"{cmd}: -area needs {{x1 y1 x2 y2}} (microns)")
    return rects


def check_now(db, nets, out, cmd):
    """Say which nets' routing now leaves their guides (HT4-346)."""
    bad = []
    for net in dict.fromkeys(nets):
        include, exclude = db.route_guides(net)
        if not include and not exclude:
            continue
        fence = route_net.GuideFence(None, include, exclude)
        off = sum(1 for r in db.net_wire_rows(net)
                  if r["kind"] in ("wire", "cross", "extension", "shield")
                  and not fence.holds(tuple(float(c) for c in r["rect"].split())))
        if off:
            bad.append(f"{net} ({off} shape(s))")
    if bad:
        warn(OUTSIDE_NOW, f"{cmd}: routing now outside the route guides of: {', '.join(bad)}; "
             f"route_net them again", out)
