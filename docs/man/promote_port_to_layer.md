NAME
    promote_port_to_layer - put ports of the design on a routing layer,
    a given width wide

SYNOPSIS
    promote_port_to_layer -port <ports> -layer <layer> -width <um>
                          [-snap_to_track]
    promote_port_to_layer -extend_direction <left|right|top|down>
                          [-wire <wire>] [-port <port>] [-layer <layer>]
                          [-width <um>] [-pull_back <um>]

DESCRIPTION
    Replaces the shapes of each port given (DEF PINS) with one rectangle
    on -layer, so a route on that layer can reach it. A port on a layer
    below the route rule's is left to the top level by route_net: the
    route stops at least 1 um from it, not connected (HT4-266). Promoted
    to one of the rule's layers, the route ends on it, connected.

    The rectangle:
      - across the layer's direction (x on a vertical layer, y on a
        horizontal one) it is -width;
      - along it, as long as the old shapes were, and at least -width;
        a layer with no direction gets a -width square;
      - its centre is the centre of the old shapes (or of the port's
        location when it has none);
      - when it would stick out of the design boundary it is moved in
        just far enough: a port on the die edge stays on the edge;
      - with -snap_to_track, it is then moved across the layer's
        direction so its centre line is on the nearest signal track of
        the layer that keeps it inside the boundary: the tracks route_net
        uses (every DEF track of the layer, or the '-' ones of
        assign_track_for_route). A route on that track then runs straight
        onto the port. The report gives the track and how far the port
        moved; a move of more than one track pitch is warned (HT4-318);
      - its corners are on the manufacturing grid.

    -extend_direction. A route wire of the port's net is stretched to
    the design boundary and the port is put at that end, so the port
    sits on the die edge, on the wire's layer and track:
      - the wire is -wire, else the one wire selected (get_db selected,
        the GUI). It is a net wire of a signal net on one layer
        (net_wire:), not a strap, pin wire, crossing box, via or shield;
      - it is stretched along itself only: a horizontal wire (its
        layer's direction, else its shape) left or right, a vertical one
        top or down (up and bottom are taken too). Its edge goes to the
        first edge of the DIEAREA polygon its centre line meets that way
        (a notch counts). A wire already on the boundary is not changed.
        The stretch is stretch_wire's: auto vias where the new part
        crosses the net on the next layer, a wire of a fixed net left as
        it is (HT4-286), off-track wires reported (HT4-222);
      - the port is -port, else the port of the wire's net
        (db: its DEF net, else its name). A -port on another net is an
        error;
      - the port's new shape is a square, -width (default: the wire's
        width) a side, on the wire's centre line, its outer edge on the
        boundary, corners on the manufacturing grid. Its old shapes go,
        as above (write_def writes it in PINS);
      - shapes of other nets on the layer that the stretched part runs
        over are warned (HT4-360): those are shorts, check_drc reports
        them; the wire is stretched all the same.
    -layer another than the wire's (the port on G2, the wire on IB): the
    wire stops -pull_back (default 1 um) short of the boundary instead
    (pulled back when it reached further), and the port on -layer runs
    from the boundary in by the pull back and an overlap with the wire:
    -width across (default the wire's width), pull back + the wire's
    width along. A wire of the net on -layer is laid under the port
    (net_wire:, kind wire): write_def writes it in the net's routing with
    the wire, and get_db, check_drc and the GUI take it. insert_vias puts
    the via stack between the two layers on the overlap of that wire
    with the wire given only (G2 to IB: GI and II); another wire of the
    net under the port gets none. write_def writes the vias with the
    net and their generated definitions in VIAS. When no via definition fits on the overlap, it is grown by
    the wire's width, up to 4 times; then HT4-361 and the port is left
    unconnected. -snap_to_track does not go with -extend_direction.

    The database keeps it (write_db). write_def writes each promoted port
    in PINS, its new shape and layer in place of the old. read_def of the
    design gives the ports their old shapes again (write_def then leaves
    them out).

OPTIONS
    -port <ports>
        The ports, as a Tcl list of names or port:<design>/<name>
        handles (get_db ports). Required.
    -layer <layer>
        A routing layer of the tech. Required.
    -width <um>
        The width of the new shape across the layer's direction, in
        microns, above 0. Required.
    -snap_to_track
        Put the port's centre line on the nearest signal track of the
        layer. Default: centred where the old shapes were.
    -extend_direction <left|right|top|down>
        Stretch the wire to the design boundary that way and put the
        port at its end (see above). -port, -layer and -width are then
        optional.
    -wire <wire>
        With -extend_direction: the wire (net_wire: handle). Default:
        the one wire selected.
    -layer <layer>
        With -extend_direction: the port's layer. Default: the wire's.
        Another layer: the wire stops -pull_back short of the boundary
        and the port reaches it by vias (see above).
    -pull_back <um>
        With -extend_direction and a -layer other than the wire's: how
        far short of the boundary the wire stops, 0 or more. Default 1.
        0: the wire runs to the boundary, the port is the overlap only.
    -help
        Print the definition, usage, options and an example of the command.

RETURN VALUE
    The handles of the ports promoted.

EXAMPLES
    htree> promote_port_to_layer -port mgt_clk_ctm2_iose_local_clk_25 -layer IB -width 0.72
    promote_port_to_layer: port mgt_clk_ctm2_iose_local_clk_25: on IB at {5559.838 0 5560.558 0.72}, 0.72 x 0.72 (was D12 {5560.138 0 5560.258 0.09175})
    port:cf999/mgt_clk_ctm2_iose_local_clk_25
    htree> promote_port_to_layer -port mgt_clk_ctm2_iose_local_clk_25 -layer IB -width 0.72 -snap_to_track
    promote_port_to_layer: port mgt_clk_ctm2_iose_local_clk_25: on IB at {5559.84 0 5560.56 0.72}, 0.72 x 0.72 (was D12 {5560.138 0 5560.258 0.09175}), on the IB signal track at x 5560.2 (moved 0.002)
    htree> route_net -net [get_db nets mgt_clk_ctm2_iose_local_clk_25] -rule rule1
    htree> promote_port_to_layer -wire net_wire:clk_in/1 -extend_direction top
    promote_port_to_layer: net_wire:clk_in/1 top edge 30.42 -> 100 (longer by 69.58), to the design boundary
    promote_port_to_layer: port clk: on IB at {-31.14 99.64 -30.78 100}, 0.36 x 0.36 (was H2 {-30.1 29.9 -29.9 30.1}), at the top end of net_wire:clk_in/1
    port:t/clk
    htree> promote_port_to_layer -wire net_wire:mgt_clk_ctm2_scp_local_clk_20/2 -extend_direction down -layer G2 -pull_back 1
    promote_port_to_layer: net_wire:mgt_clk_ctm2_scp_local_clk_20/2 bottom edge 3431.52 -> 3407.32 (longer by 24.2), 1 um short of the design boundary (3406.32), for the vias to the port on G2
    insert_vias: G2 to IB in {1.44 3406.32 2.16 3408.04}: 1 crossing(s) of wires of one net
    promote_port_to_layer: port mgt_clk_ctm2_scp_local_clk_20: on G2 at {1.44 3406.32 2.16 3408.04}, 0.72 x 1.72 (was D11 {0 3432.822 0.09175 3432.942}), at the bottom end of net_wire:mgt_clk_ctm2_scp_local_clk_20/2
    htree> select_obj net_wire:clk_in/1
    htree> promote_port_to_layer -extend_direction top

ERRORS
    HT4-001  an option missing, -pull_back below 0 or without a -layer
             other than the wire's, -port empty, -width not a number
             above 0, or -snap_to_track on a layer with no direction or
             with no signal track that keeps the port inside the boundary
    HT4-025  no tech read (read_tech)
    HT4-315  no such port, a port with no shapes and no location, or
             (-extend_direction) no port on the wire's net
    HT4-316  -layer is not a routing layer of the tech
    HT4-317  (warning) the new shape is not inside the design boundary
    HT4-318  (warning) -snap_to_track moved the port more than a track
             pitch
    HT4-286  (warning) -extend_direction: the wire's net is fixed; nothing
             changed
    HT4-359  -extend_direction: the wire is not a net wire of a signal
             net, it runs across the direction, -port is on another net,
             there is no boundary edge that way, or (-layer another)
             the wire lies within -pull_back of the boundary
    HT4-360  (warning) -extend_direction: the stretched wire, or the
             port's wire on -layer, runs over shapes of other nets
    HT4-361  (warning) -extend_direction -layer: no via fits where the
             port's wire overlaps the wire; the port is not connected

SEE ALSO
    route_net, stretch_wire, get_db, read_def
