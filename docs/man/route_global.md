NAME
    route_global - route nets globally: the path route_net would take, as
    thick lines on the signal tracks, with no vias (a guide for route_net)

SYNOPSIS
    route_global -net <nets> -rule <route_rule>

DESCRIPTION
    A quick global route of signal nets, to look at and correct by hand
    before the real routing. The search is route_net's: the same terminals
    (straps, side pins, stubs, ports), the signal ('-') tracks of the
    rule's horizontal and vertical layer, the spine spec's tracks and the
    design boundary, around the real shapes of other nets (their wires,
    straps and pin wires; other global routes do not block it).

    What it stores is the global route only: centre line segments on the
    signal tracks, one per run along a track, and the points where the
    route reaches its pins, straps and stubs. No wire, via, crossing box,
    shield, pin route extension or power link is made and nothing else in
    the database changes: check_drc, write_def and the vias never see a
    global route. Shielding is not part of it.

    A net that is routed already (it has route_net wires or crossing boxes;
    its route_pin straps, pin wires, extensions and stub wire do not count)
    is left as it is: "net routing exists" (HT4-340). delete_route it first.
    Routing a net again replaces its global route.

    The GUI draws a global route as boxes of the rule's width round its
    centre lines, each net in a colour of its own (Objects > Global route),
    pin to pin. From each pin's centre a pin piece (kind pin) runs to the
    track crossing where the route reaches it, along y then x, as wide as
    the pin (a stub or port: the rule's width), off the tracks; it can be
    selected and deleted (Tools > Delete, delete_wire), not moved, and
    route_net does not follow it, and there a filled square marks the driver (the output pin) and
    a ring each load (an input pin, or a stub's point), in the net's colour. In Tools > Move a segment is
    dragged, or moved with Shift+arrow, onto another signal track of its
    layer (never a power track), and the line stays connected: the
    segments joined to it at a corner or along its span stretch or shrink
    to meet it, and where it reached a pin a short segment is added from
    the pin to its new track (move_wire). Tools > Delete removes a selected
    segment (delete_wire).

    route_net follows a net's global route as a soft corridor: a step off
    it costs -guide_weight (default 10) times its length, so it leaves the
    global route only where pin access, a blockage, the boundary or a spine
    spec track makes it (route_net -guide_weight).

    When move_obj or legalize_placement moves cells, the global route of
    every net on them that has one (and no real routing) is made again
    with the rule it was made with, the old one as its guide, so it
    reconnects and keeps the hand edits where it can. A cell moved alone
    keeps its pin routes where they were; the global route then goes to
    the pin itself (HT4-341). A spine moved or copied whole (move_obj of a
    spine, copy_obj, move_spine_to_boundary) takes its global routes with
    it; dump_spine_info writes them. add_buffer_on_net and connect_pin
    remove the global route of a net they split.

OPTIONS
    -net <nets>
        Net names, glob patterns, or spine_net: and net: handles, as
        route_net takes them. Required.
    -rule <route_rule>
        A rule from create_route_rule with a horizontal and a vertical
        layer, as route_net takes it. It is kept with the global route for
        the remake after a cell move. Required.
    -help
        Print the definition, usage, options and an example of the command.

OBJECTS AND ATTRIBUTES
    get_db global_routes lists the segments and pin pieces,
    global_route:<net>/<seq>, with .kind (seg: on a track, pin: a pin
    piece) .net .layer .rect (the centre line, x1 y1 x2 y2) .width .length. A net and a
    spine_net have .global_routes.

RETURN VALUE
    The handles of the nets given a global route.

EXAMPLES
    htree> route_global -net [get_db nets *L2*] -rule r1
    route_global: rule r1: IA horizontal, IB vertical, signal tracks only; no vias, shields or pin route extensions made
      v_L2_inv1_Y: global route 3 segment(s), 412.56 um, 3 of 3 terminal(s)
    htree> move_wire -wires global_route:v_L2_inv1_Y/2 -next_track up
    htree> route_net -net v_L2_inv1_Y -rule r1 -shield
    htree> delete_route -global -nets v_L2_inv1_Y

ERRORS
    HT4-001  -net or -rule missing, or an unknown option.
    HT4-170  no such net.
    HT4-171  no such rule, or one without a horizontal and a vertical layer.
    HT4-340  WARN: the net has route_net routing; no global route made.
    HT4-341  WARN: a cell's pin route is off the cell; the route goes to
             the pin.

SEE ALSO
    route_net, move_wire, delete_route, delete_wire, move_obj
