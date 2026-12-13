NAME
    check_drv - list the nets whose routing is longer than a limit

SYNOPSIS
    check_drv -length <um>

DESCRIPTION
    Finds the nets whose route length is above -length um, prints them in
    a table (the longest first) and returns their names.

    A net's route length is get_db <net> .route_length: the lengths of
    its signal wires added up, each wire its longer side (where two wires
    overlap at a join, both are counted). A spine net's stub wires are
    counted too. Shields, crossing boxes, vias, straps and pin wires are
    not. A net with no wires is 0.

    The nets checked: the nets of the built spines, the nets of no spine
    (a port's, and those connect_pin, create_buffer_tree,
    add_buffer_on_net and connect_spine made), and the net of a port that
    has wires but no pin. Power nets are not checked.

OPTIONS
    -length <um>
        The limit, um, 0 or more. Required. A net exactly at it is not
        listed.
    -help
        Print the definition, usage, options and an example of the command.

RETURN VALUE
    The names of the nets above -length, the longest first; empty when
    there are none.

EXAMPLES
    htree> check_drv -length 1000
    check_drv: 173 net(s) of 210 with a route length above 1000 um
      Net                                       Route length (um)  Over (um)
      ----------------------------------------  -----------------  ---------
      mgt_clk_spine_ver_main_L4_inv1_Y                   1889.297    889.297
      soc_clk_spine_ver_main_L4_inv1_Y                   1888.228    888.228
      mgt_clk_spine_ver_main_mirror_L4_inv1_Y            1817.160    817.160
      ...
    (dec_13_drc_fixed_to_innovus_final.db, 2026-12-12)

    htree> show_only -object [check_drv -length 1000]

ERRORS
    HT4-001  -length missing, or not a number 0 or more

SEE ALSO
    get_db (net .route_length, .length), all_fanout, route_net, check_drc
