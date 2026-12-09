NAME
    clear_highlight - take the highlight colour off nets, instances and
    other objects; with no -object, off every one

SYNOPSIS
    clear_highlight [-object <objects>]

DESCRIPTION
    Takes back what highlight (or the Edit > Highlight panel) coloured.
    The same as highlight -clear [-object <objects>].

    -object takes what highlight -object takes: handles (net:<name>,
    spine_net:<spine>/<net>, inst:<name>, a wire, strap, pin wire, via,
    pin or port), or names and glob patterns of nets, instances, spines
    and stubs. A net, stub or spine is cleared with what it coloured (its
    wires, vias, pins); an instance with its pins. An object coloured with
    its net or spine (a wire of a highlighted net) loses that colour too
    and is drawn in its layer colour.

    Without -object every colour is taken off. The colours are session
    state: the database does not change.

OPTIONS
    -object <objects>
        The objects to clear: one or a Tcl list. Default: every
        highlighted object.
    -help
        Print the definition, usage, options and an example of the command.

RETURN VALUE
    The handles cleared; nothing without -object.

EXAMPLES
    htree> highlight -object {sp_L1_inv1_Y inst:sp_L2_inv1} -color red
    htree> clear_highlight -object sp_L1_inv1_Y
    clear_highlight: colour taken off 1 object(s): spine_net:sp/sp_L1_inv1_Y
    spine_net:sp/sp_L1_inv1_Y
    htree> clear_highlight -object [get_db selected]
    htree> clear_highlight
    clear_highlight: colour taken off every object (1)

ERRORS
    HT4-291  no net, instance, spine or stub of that name: nothing is
             cleared

SEE ALSO
    highlight, show_only, select_obj
