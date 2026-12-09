NAME
    route_shield - shield routed nets: a power wire on each side of every
    signal wire, as route_net -shield makes them, without routing again

SYNOPSIS
    route_shield -net <nets> [-rule <route_rule>]
                 [-shield_nets {<left/above> <right/below>}]

DESCRIPTION
    Shields the nets as they are routed now. A net that has shields already
    has them made again: the old shields, the power strap extensions to
    them (kind shield_ext, and the straps they lengthened) and their
    crossing boxes are removed first, for every net given, so none of them
    blocks the new ones; then each net, in the order given, gets its
    shields and power links from its wires as they lie now. Use it after
    route_net without -shield, or after hand edits (move_wire,
    stretch_wire, delete_wire) left shields out of place.

    Each signal wire (kind wire) on the rule's horizontal or vertical layer
    gets one shield on each side, on the nearest track at least width +
    spacing from its centre, over its span; a vertical one also runs over
    the strap stacks of the net's cells. Its net is its track's net
    (assign_track_for_route; no shield on a signal or blank track, HT4-177),
    else -shield_nets. A shield is cut where it would come closer than the
    rule spacing to another shape on its layer, and at the design boundary.
    A wire shorter than ignore_shield_less_than_routing_length is not
    shielded. Then the power straps of the net's cells are extended to a
    shield of their net, within their max_extension (power links), and the
    power pins not reaching one are listed (HT4-177).

    Stubs: a stub named in -net (get_db nets lists them, and stub:
    handles) has its stub shields (kind stub_shield) made again round its
    routed stub wire, as route_final_stub -shield makes them. Stubs not
    named are left as they are.

    A fixed net or stub (route_status fixed) is left as it is (HT4-286). A
    net with no route wires, or no rule, is left out (HT4-342).

OPTIONS
    -net <nets>
        Net and stub names, glob patterns, or spine_net:, net: and stub:
        handles. Required.
    -rule <route_rule>
        The rule whose layers, width and spacing the shields follow.
        Default: the rule the net was routed with (route_net keeps it); for
        a stub, its own rule (set_db stub:<spine>/<stub> .route_rule), else
        -rule, else its leaf net's.
    -shield_nets {<left/above> <right/below>}
        The shield nets on a layer with no track assignment. Default
        {VDD_SOC VSS}.
    -help
        Print the definition, usage, options and an example of the command.

RETURN VALUE
    The nets and stubs shielded.

EXAMPLES
    htree> route_net -net [get_db nets] -rule r1
    htree> route_shield -net [get_db nets]
    route_shield: 6 net(s), 4 stub(s); 0 old shield shape(s) removed ...
      sp_L2_inv1_Y (rule r1):
        shield VDD: 1 wire(s), 30.36 um
        shield VSS: 1 wire(s), 30.36 um
    htree> move_wire -wires net_wire:sp_L2_inv1_Y/3 -delta {5.76 0}
    htree> route_shield -net sp_L2_inv1_Y

ERRORS
    HT4-001  -net missing, an unknown option, or -shield_nets not two nets.
    HT4-170  no such net or stub.
    HT4-171  no such rule, or one without a horizontal and a vertical layer.
    HT4-177  WARN: no shield where the next track is not a power track; or
             power pins not connected to a shield.
    HT4-286  WARN: fixed nets or stubs left as they are.
    HT4-342  WARN: a net or stub not shielded: no route wires, no stub
             wire, or no route rule.

SEE ALSO
    route_net, route_final_stub, move_wire, delete_route,
    assign_track_for_route
