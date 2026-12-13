"""check_drv -length <um>: the nets whose routing is longer than a limit.

    check_drv -length 1000

A net's routing is its route length (get_db <net> .route_length): the lengths
of its signal wires added up, each wire its longer side; a spine net's stub
wires too. Shields, crossing boxes, vias, straps and pin wires are not
counted. The nets checked: those of the built spines and the nets of no
spine (a port's, connect_pin's, create_buffer_tree's, add_buffer_on_net's),
and the net of a port with wires but no pin. A net with no wires is 0.

Prints a table of the nets above -length, the longest first (net, route
length, how much over), and returns their names in that order.
"""

import math

from core import netlist, objects
from core.db import _num
from core.messages import HtreeError, info
from core.options import parse_options

NAME = "check_drv"
SUMMARY = "List the nets whose routed length is above -length um"
# Options and their kind (value | flag), also used by <tab> completion.
OPTIONS = {"-length": "value"}
USAGE = "check_drv -length <um>"


def lengths(db):
    """{net name: route length um} of every signal net (see the module doc)."""
    spine = netlist.spine_nets(db)
    names = set(spine) | set(netlist.by_net(db))
    if db.has_design():
        names |= {n for n in db.port_net_names() if db.net_wire_rows(n)}
    found = {}
    for n in names:
        rows = list(db.net_wire_rows(n))
        if n in spine:
            rows += list(db.stub_wire_rows(n))
        found[n] = objects.route_length(rows)
    return found


def run(session, argv):
    opts, _ = parse_options(NAME, argv, OPTIONS)
    if "-length" not in opts:
        raise HtreeError(1, f"{NAME}: -length is required. Usage: {USAGE}")
    try:
        limit = float(opts["-length"])
    except ValueError:
        limit = -1.0
    if not math.isfinite(limit) or limit < 0:
        raise HtreeError(1, f"{NAME}: -length must be a length in um, 0 or more, got "
                         f"'{opts['-length']}'. Usage: {USAGE}")
    db, out = session.db, session.out
    all_ = lengths(db)
    over = sorted(((um, n) for n, um in all_.items() if um > limit),
                  key=lambda p: (-p[0], p[1]))
    info(f"{NAME}: {len(over)} net(s) of {len(all_)} with a route length above "
         f"{_num(limit)} um", out)
    if over:
        head = ("Net", "Route length (um)", "Over (um)")
        rows = [(n, f"{um:.3f}", f"{um - limit:.3f}") for um, n in over]
        wide = [max(len(h), *(len(r[i]) for r in rows)) for i, h in enumerate(head)]
        for r in [head, tuple("-" * w for w in wide)] + rows:
            info("  " + "  ".join(c.ljust(w) if i == 0 else c.rjust(w)
                                  for i, (c, w) in enumerate(zip(r, wide))), out)
    return tuple(n for _, n in over)
