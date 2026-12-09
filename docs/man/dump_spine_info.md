NAME
    dump_spine_info - write a built spine, as it is now, to a Tcl file
    that sourced gives it back

SYNOPSIS
    dump_spine_info -spine <spine> -output <file> [-overwrite]
                    [-with_driver_path]

DESCRIPTION
    Writes the spine -spine, with every correction made to it by hand
    (placement, pin routes, wires, tracks), to -output. Sourcing the file
    in a session with the same tech, LEF and DEF read puts the spine back
    exactly as it was (load_spine_info); copy_obj can then copy it again,
    without building and correcting the first spine anew.

    The file is one Tcl command:
        # dump_spine_info: spine mgt_clk_hor1 of design cf999, 2026-11-25 08:30
        # Source it after read_tech, read_lef and read_def of that design.
        load_spine_info -version 1 -spine mgt_clk_hor1 -data {
        {"table": "spine", "name": "mgt_clk_hor1", ...}
        {"table": "inst", "name": "mgt_clk_hor1_L1_inv1", ...}
        ...
        }
    with one JSON object per line: a row of the database.

    Written: every row the spine owns, as copy_obj copies them: the
    spine (location, bent path, root net), its instances (cell,
    location, orientation, placement status), their route_pin straps,
    strap stretches and pin wires, the pin routing spec route_pin routed
    each instance with (.pin_spec), the connect_pin connections of its
    instances, its members, stubs and nets (centre lines), the route
    rule and route_status of its nets and stubs, and every shape of its
    nets and stubs: wires, crossing boxes, shields, extensions, stub
    wires, optimize_pg_connection pieces and auto vias. And what is
    needed to read them back: the spine spec it was built from (its
    YAML text), the named pin routing specs (read_pin_spec) its
    instances were routed with, the route rules its nets use, the via
    assignments of the
    nets of its shapes (its nets, the power nets of its pin routes and
    shields) and the one for every net, the via definitions insert_vias
    generated (VIARULE arrays) that its shapes use, a stack of them for
    a via through several layers, and the track
    assignments of the layers of its shapes. The via table is not
    written: it is derived from the wires, as after read_db.

    Not written: what is not the spine's: connect_spine's link buffers,
    port nets, the power grid (insert_pg_grid), other spines. A
    connection of the root to a link buffer is written; loaded where the
    buffer is not, the root's input stays on its net, undriven.

OPTIONS
    -spine <spine>
        The spine: a name or spine: handle ([get_db spine sp]). One
        built spine. Required.
    -output <file>
        The file to write. Required.
    -overwrite
        Replace -output when it exists.
    -with_driver_path
        Also write the buffers that drive the spine from outside it: the
        forward buffer of connect_spine and the buffers add_buffer_on_net
        put on its net, from the main spine to this one. The path is
        followed back from each cell of the spine whose input is driven by
        an instance of no spine (connect_pin's connections), through such
        instances, to the first one driven by another spine's cell, a port
        or nothing. Written with them, as for the spine's cells: their
        pin routes, pin routing spec, pin-layer pieces and auto vias, their
        connections, and the nets between them (route rule, route status,
        via assignments, every wire, shield and crossing box).
        The input of that first buffer is left open: no connection, its
        pin wire and strap on SIGNAL, and nothing of the other spine's net
        (its wire to the buffer stays with that spine). After loading,
        connect it to the stub you choose (connect_pin -from
        <stub driver>/Y -to <buffer>/A, then route_net). The summary names
        the path, the input left open and any load of the path's nets the
        file does not hold.
    -help
        Print the definition, usage, options and an example of the command.

RETURN VALUE
    The file name.

    With -with_driver_path, also:
    dump_spine_info: spine soc_clk_hor1 written to 'soc_clk_hor1.dump': 10 instance(s), 8 net(s), 0 strap(s), 40 pin wire(s), 168 routed shape(s), 2 instance pin spec(s), spec custom_spine_h5p2
      driver path: 2 instance(s) mid_buffer_10 soc_clk_hor1_fwd_clk_soc_clk_hor1; 2 net(s) mid_buffer_10_Y soc_clk_hor1_fwd_clk_soc_clk_hor1_Y
      left open: soc_clk_hor1_fwd_clk_soc_clk_hor1/A (on soc_clk_spine_ver_main_L4_inv1_Y here; on no net in the file, its pin routes on SIGNAL)

EXAMPLES
    htree> dump_spine_info -spine [get_db spine mgt_clk_hor1] -output mgt_clk_hor1.tcl
    dump_spine_info: spine mgt_clk_hor1 written to 'mgt_clk_hor1.tcl': 8 instance(s), 8 net(s), 0 strap(s), 32 pin wire(s), 412 routed shape(s), 8 instance pin spec(s), spec custom_spine_h5p2
    htree> # a new session, later:
    htree> read_tech -file tech.lef
    htree> read_lef -file cells.lef
    htree> read_def -file cf999.def
    htree> source mgt_clk_hor1.tcl
    htree> copy_obj -from mgt_clk_hor1 -name mgt_clk_hor2 -y_shift -1324.8

ERRORS
    HT4-001  -spine or -output missing
    HT4-330  -spine is not one built spine
    HT4-331  -output exists and -overwrite is not given
    HT4-332  the data cannot be put between Tcl braces (unbalanced
             braces or a backslash before a brace in a name); nothing is
             written

SEE ALSO
    load_spine_info, copy_obj, write_db, read_db, create_spine
