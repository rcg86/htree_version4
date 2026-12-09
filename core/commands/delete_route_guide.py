"""delete_route_guide -name <guides> | -all: route guides gone, and taken off
every net they were assigned to.

    delete_route_guide -name route_guide_1
    delete_route_guide -name {clk_lane route_guide_*}
    delete_route_guide -name [get_db route_guides]
    delete_route_guide -all
"""

import fnmatch

from core.messages import HtreeError, info
from core.options import parse_options

NAME = "delete_route_guide"
SUMMARY = "Delete route guides (create_route_guide), off their nets too"
# Options and their kind (value | flag), also used by <tab> completion.
OPTIONS = {"-name": "value", "-all": "flag"}

USAGE = 1
NO_GUIDE = 348


def run(session, argv):
    opts, _ = parse_options(NAME, argv, OPTIONS)
    db = session.db
    if opts["-all"] == ("-name" in opts):
        raise HtreeError(USAGE, f"{NAME}: give -name <guides> or -all. Usage: "
                         f"delete_route_guide -name <guides> | -all")
    every = db.route_guide_names()
    if opts["-all"]:
        names = every
    else:
        names = []
        for word in session.split_list(opts["-name"]):
            word = word.removeprefix("route_guide:")
            hits = [n for n in every if fnmatch.fnmatchcase(n, word)]
            if not hits:
                raise HtreeError(NO_GUIDE, f"{NAME}: no route guide '{word}' (get_db "
                                 f"route_guides: {' '.join(every) or 'none'})")
            names += [n for n in hits if n not in names]
    freed = sorted({net for n in names for net in db.route_guide_nets(n)})
    for name in names:
        db.delete_route_guide(name)
    info(f"{NAME}: {len(names)} route guide(s) deleted"
         + (f": {' '.join(names)}" if names else "")
         + (f"; taken off {len(freed)} net(s): {' '.join(freed)}" if freed else ""),
         session.out)
    return tuple(names)
