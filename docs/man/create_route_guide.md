NAME
    create_route_guide - make a named route guide: an area the routes of
    its nets stay inside, or (-exclude) out of

SYNOPSIS
    create_route_guide -area <area> [-name <name>] [-net <nets>]
                       [-exclude] [-all_nets]

DESCRIPTION
    Makes a route guide object, route_guide:<name>, and returns its name.
    With no -name the guides are named route_guide_1, route_guide_2, ...
    A design may have any number of guides.

    A guide binds the nets assigned to it: set_db <net> .route_guide
    <guides> (or -net here). A net with no guide (.route_guide empty) is
    not bound by any. route_net and route_track keep a net's guides as a
    hard limit, as they keep the design boundary: every wire, crossing
    box, extension and shield of the net.

    Without -exclude, the net is routed only inside the guide's areas.
    All the areas of the net's guides to stay inside are one region: the
    route may use any of them, nothing outside them. Areas side by side
    along a wire join (a wire may run from one into the next), but across
    its width a wire must lie inside one area. The net's pins must be
    reached from inside.

    With -exclude, the net is never routed over the areas (no shape
    touches their inside; one may end on an edge). With -all_nets as
    well, no net is routed over them, assigned or not.

    A net that cannot be routed inside its guides is NOT routed: it loses
    its old routing and gets no wires. The other nets of the command are
    routed; then route_net fails with HT4-345, naming each such net and
    the pins it could not reach. With -min_routing_distance the longer
    route (hairpin, meander or waypoint) stays inside the guides too.

    Guides and their nets are kept in the database (write_db); a net that
    rename_obj renames keeps its guides. Making or assigning a guide
    changes no routing: route_net the nets again. HT4-346 names the nets
    whose routing now is outside their guides. Stub wires
    (route_final_stub) and route_pin's straps and pin wires do not take
    guides. In the GUI guides are drawn under Objects > Route guides.

    get_db route_guides lists the guides; a guide's .area, .exclude,
    .all_nets and .nets, a net's .route_guide. delete_route_guide removes
    guides.

OPTIONS
    -area <area>
        {x1 y1 x2 y2} in microns, or a list of them:
        {{x1 y1 x2 y2} {x1 y1 x2 y2}}. Required.
    -name <name>
        The guide's name: letters, digits, _ . and -. Default:
        route_guide_<n>, n one more than the highest taken.
    -net <nets>
        Nets to assign the guide to at once (added to their .route_guide):
        names, glob patterns, spine_net:<spine>/<net> or net:<name>
        handles, as route_net -net takes them.
    -exclude
        The areas are kept free of the guide's nets.
    -all_nets
        With -exclude: the areas are kept free of every net.
    -help
        Print the definition, usage, options and an example of the command.

RETURN VALUE
    The name of the guide made (route_guide_1, ...).

EXAMPLES
    htree> create_route_guide -area {5550 2050 5700 4000}
    create_route_guide: route guide route_guide_1: an area to route inside, {5550 2050 5700 4000}; no net assigned yet (set_db <net> .route_guide route_guide_1)
    route_guide_1
    htree> set_db spine_net:mgt_clk_spine_bot/spine_connect_bot_mgt_clk_spine_bot_Y .route_guide route_guide_1
    htree> create_route_guide -name keep_free -area {5600 3300 5650 3400} -exclude -all_nets
    keep_free
    htree> get_db route_guides
    route_guide:route_guide_1 route_guide:keep_free
    htree> get_db route_guide:route_guide_1 .nets
    spine_net:mgt_clk_spine_bot/spine_connect_bot_mgt_clk_spine_bot_Y
    htree> set_db spine_net:mgt_clk_spine_bot/spine_connect_bot_mgt_clk_spine_bot_Y .route_guide {}

ERRORS
    HT4-001  a usage error: no -area, -all_nets without -exclude or with
             -net, -name not a plain name
    HT4-245  -area is not {x1 y1 x2 y2} or a list of them, or has no
             width or height
    HT4-347  a route guide of that name exists
    HT4-170  no net of that name
    HT4-346  WARN: the routing a net has now is outside its guides
    HT4-345  (route_net, route_track) a net cannot be routed inside its
             guides: it is left unrouted and the command fails

SEE ALSO
    delete_route_guide, set_db, get_db, route_net, route_track
