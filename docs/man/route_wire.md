NAME
    route_wire - route a net by hand: one straight wire on a layer between
    two points

SYNOPSIS
    route_wire -net <net> -layer <layer> -points {x1 y1 x2 y2}
               [-width <w>] [-add_via [-via_level <n>]]

DESCRIPTION
    Adds one wire to the net, on the layer, with its centre line from
    (x1, y1) to (x2, y2). The wire is horizontal (y1 = y2) or vertical
    (x1 = x2). Its shape is the centre line widened by half the width on
    each side and lengthened by half the width at each end, so two wires
    that meet at a corner overlap in a full square.

    Width. -width when given; else the width of the net's route rule on
    the layer (the rule route_net -rule gave the net); else of any route
    rule with the layer; else the layer's WIDTH in the tech LEF.

    The wire is a net wire (net_wire:<net>/<n>, kind wire), as route_net
    makes: get_db <net> .net_wires lists it, and move_wire, stretch_wire,
    delete_wire, check_drc and write_def take it.

    Vias. Without -add_via no via is added. With -add_via, every crossing
    of the new wire with a wire, strap, pin wire or pin rectangle of the
    same net on a routing layer at most -via_level vias above or below
    the wire's layer gets a via (insert_vias, on this net, in the wire's
    area): one via when the layer is next to the wire's, a stack through
    the layers between when it is farther. -via_level 1 (the default)
    takes only the layers one via away: a wire on D9 gets vias to D10 and
    D8, not to D7; -via_level 2 takes D7 and D11 too. How far two layers
    are is counted in the cut layers of the via definitions, so from IA
    level 1 is G2 below and PM and IB above. Only the new wire's
    crossings are looked at; the vias insert_vias made before stay, and a
    crossing that already has one of the same two layers gets no second.
    A crossing where a shape of another net lies on a layer the stack
    passes through gets no via (insert_vias HT4-277); with no via
    definition that fits, none (HT4-311).

    The net may be any net of the netlist (a spine net, a net of no spine
    with pins or a port) or a power net that has shapes. The wire must lie
    inside the design boundary (DEF DIEAREA; touching it counts as inside).

    The GUI's Edit > Manual Route... runs this command: give the net and
    the layer (the width is shown, and can be changed), Add vias and its
    Via level (-add_via, -via_level; the layers it reaches are listed
    under it), then click the
    start and the end of the wire on the layout. Each wire made is printed
    in the terminal with a ##cmd (...) line to copy into a flow file.

OPTIONS
    -net <net>
        The net the wire is on.
    -layer <layer>
        A routing layer of the tech.
    -points {x1 y1 x2 y2}
        The two ends of the wire's centre line, in microns.
    -width <w>
        The wire's width in microns (default: see Width above).
    -add_via
        Put vias where the wire crosses its net on the layers -via_level
        vias away or nearer (see Vias above). Off: no via.
    -via_level <n>
        With -add_via: how many vias away a layer may be, a whole number
        >= 1 (default 1).
    -help
        Print the definition, usage, options and an example of the command.

RETURN VALUE
    The handle of the wire made (net_wire:<net>/<n>).

EXAMPLES
    htree> route_wire -net my_net -layer IA -points {100 200 300 200}
    route_wire: net_wire:my_net/7 on IA, width 0.72, length 200 um, {99.64 199.64 300.36 200.36}
    htree> route_wire -net my_net -layer IB -points {300 200 300 350} -width 0.72
    htree> route_wire -net my_net -layer IB -points {300 200 300 350} -add_via
    route_wire: -add_via (level 1): crossings of my_net on IB with IA HM
    htree> route_wire -net my_net -layer IB -points {300 200 300 350} -add_via -via_level 2

ERRORS
    HT4-347  -via_level without -add_via or not a whole number >= 1,
             a missing option, an unknown net or layer, a layer that is not
             a routing layer, -points not 4 numbers, a wire that is not
             horizontal or vertical or has no length, no width to take, or
             a wire that leaves the design boundary

SEE ALSO
    route_net, insert_vias, move_wire, stretch_wire, delete_wire, gui_show
