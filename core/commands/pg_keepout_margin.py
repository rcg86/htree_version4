"""pg_keepout_margin -keepout_instance <insts> -keep_out_distance {left top right
bottom} | -remove: the keep-out of instances for insert_pg_grid.

    pg_keepout_margin -keepout_instance [get_db insts *clk*] -keep_out_distance {2 0 2 0}
    pg_keepout_margin -keepout_instance buf_1 -keep_out_distance {5 1 5 1}
    pg_keepout_margin -keepout_instance buf_1 -remove

Each instance keeps its margins (um, 0 or more, past its left, top, right and
bottom edge): insert_pg_grid then lays no grid wire over the instance's box
grown by them, the wire stopping at the box's edge exactly. Given again, an
instance's margins are replaced, so different cells can have different ones.
Kept in the database (write_db); get_db inst:<name> .pg_keepout gives them.
"""

from core.db import _num
from core.messages import HtreeError, info
from core.options import parse_options

NAME = "pg_keepout_margin"
SUMMARY = "Keep insert_pg_grid's wires a margin away from instances"
# Options and their kind (value | flag), also used by <tab> completion.
OPTIONS = {"-keepout_instance": "value", "-keep_out_distance": "value", "-remove": "flag"}
USAGE = "pg_keepout_margin -keepout_instance <insts> -keep_out_distance {left top right " \
        "bottom} | -remove"


def margins(text):
    """(left, top, right, bottom) of a -keep_out_distance value, um."""
    try:
        v = [float(w) for w in text.replace("{", " ").replace("}", " ").split()]
    except ValueError:
        v = []
    if len(v) != 4 or any(not 0 <= d < float("inf") for d in v):
        raise HtreeError(1, f"{NAME}: -keep_out_distance takes four distances in um, 0 or "
                         f"more, {{left top right bottom}} (as {{2 0 2 0}}), got '{text}'")
    return tuple(v)


def run(session, argv):
    opts, _ = parse_options(NAME, argv, OPTIONS)
    if "-keepout_instance" not in opts or ("-keep_out_distance" in opts) == opts["-remove"]:
        raise HtreeError(1, f"{NAME}: give -keepout_instance and one of -keep_out_distance or "
                         f"-remove. Usage: {USAGE}")
    from core.commands.route_pin import inst_names
    try:
        names = inst_names(session, opts["-keepout_instance"])
    except HtreeError as exc:
        raise HtreeError(exc.msg_id, exc.text.replace("route_pin:", f"{NAME}:"))
    db, out = session.db, session.out
    if opts["-remove"]:
        db.set_pg_keepouts({n: None for n in names})
        info(f"{NAME}: {len(names)} instance(s) without a keep-out now", out)
        return tuple(f"inst:{n}" for n in names)
    m = margins(opts["-keep_out_distance"])
    db.set_pg_keepouts({n: m for n in names})
    info(f"{NAME}: {len(names)} instance(s): no insert_pg_grid wire within "
         f"{' '.join(_num(v) for v in m)} um past their left, top, right and bottom edges "
         f"({len(db.pg_keepouts())} instance(s) with a keep-out in all)", out)
    return tuple(f"inst:{n}" for n in names)
