"""clear_highlight [-object <objects>]: take the highlight colour off nets,
instances and other objects highlight (or Edit > Highlight) coloured; with no
-object, off every one.

    clear_highlight -object sp_L1_inv1_Y
    clear_highlight -object {inst:sp_L1_inv1 net:clk}
    clear_highlight -object [get_db selected]
    clear_highlight

The same as highlight -clear [-object <objects>]: -object takes what
highlight -object takes (handles, names, patterns of nets, instances, spines
and stubs). An object coloured with its net or spine loses that colour too.
"""

from core import highlight as hl
from core.commands.highlight import _names, handles
from core.messages import info
from core.options import parse_options

NAME = "clear_highlight"
SUMMARY = "Take the highlight colour off objects (all with no -object)"
# Options and their kind (value | flag), also used by <tab> completion.
OPTIONS = {"-object": "value"}


def run(session, argv):
    opts, _ = parse_options(NAME, argv, OPTIONS)
    db, out = session.db, session.out
    if "-object" not in opts:
        n = len(hl.coloured(db))
        hl.clear(db)
        info(f"{NAME}: colour taken off every object ({n})" if n else
             f"{NAME}: nothing was highlighted", out)
        return None
    found = handles(session, opts["-object"])
    had = {h for h, _ in hl.coloured(db)}
    hl.clear(db, found)
    info(f"{NAME}: colour taken off {len(found)} object(s): {_names(found)}", out)
    never = [h for h in found if h not in had]
    if never and not had & set(found):
        info(f"{NAME}: none of them was highlighted itself (a net or spine coloured with "
             f"them is still coloured)", out)
    return found
