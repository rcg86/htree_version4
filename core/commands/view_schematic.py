"""view_schematic [-inst <instance>]: the netlist around an instance, one
stage each side, in the Netlist tab of the GUI (and printed).

    view_schematic -inst mgt_clk_hor1_fwd_clk_mgt_clk_hor1
    view_schematic -inst [get_db selected]
    view_schematic                      (the selected instance)

The tab draws the instance with its signal pins, the driver of each input
net and the loads of each output net (core/netlist_view.py). Double-click a
pin to open the next stage: an input pin adds its net's driver, an output
pin the loads of its net. A net with no driver or more than one, and a pin
on no net, are red. Without the GUI open the stage is only printed
(gui_show opens it). Returns the instance handle.
"""

from core import netlist_view, objects
from core.messages import HtreeError, info
from core.options import parse_options

NAME = "view_schematic"
SUMMARY = "Show the netlist around an instance (Netlist tab; double-click a pin to trace)"
# Options and their kind (value | flag), also used by <tab> completion.
OPTIONS = {"-inst": "value"}
USAGE = "view_schematic [-inst <instance>]"

NO_INST = 349


def _inst(session, opts):
    """The instance name of -inst (a name or an inst: handle), else of the
    one instance selected."""
    db = session.db
    if "-inst" in opts:
        words = session.split_list(opts["-inst"])
        if len(words) != 1:
            raise HtreeError(NO_INST, f"view_schematic: -inst takes one instance, got "
                             f"{len(words)}. Usage: {USAGE}")
        word = words[0]
        name = word[len("inst:"):] if word.startswith("inst:") else word
        if objects.is_handle(word) and not word.startswith("inst:"):
            raise HtreeError(NO_INST, f"view_schematic: '{word}' is a "
                             f"{objects.obj_type(word)}: give an instance")
        if db.inst_row(name) is None:
            raise HtreeError(NO_INST, f"view_schematic: no instance '{name}' (get_db insts "
                             f"lists them)")
        return name
    picked = [h[len("inst:"):] for h in db.selection if h.startswith("inst:")]
    if len(picked) != 1:
        raise HtreeError(NO_INST, f"view_schematic: give -inst, or select one instance "
                         f"({len(picked)} selected). Usage: {USAGE}")
    return picked[0]


def run(session, argv):
    opts, _ = parse_options(NAME, argv, OPTIONS)
    inst = _inst(session, opts)
    for line in netlist_view.stage_text(session.db, inst):
        info(line, session.out)
    try:
        from core.gui import app
    except ImportError:
        app = None
    window = app.window() if app is not None else None
    if window is not None:
        window.show_netlist(inst)
        info("Shown in the Netlist tab: double-click a pin to open the next stage.",
             session.out)
    else:
        info("The GUI is not open (gui_show opens it): the stage is only printed.",
             session.out)
    return f"inst:{inst}"
