NAME
    load_spine_info - put back a spine dump_spine_info wrote

SYNOPSIS
    load_spine_info -version 1 -spine <name> -data {<rows>}

DESCRIPTION
    The command a dump_spine_info file holds: source the file to run it.
    Read the tech, LEF and DEF of the design first.

    Checked before anything is written; an error leaves the database as
    it was:
      - the file version is known, and -spine names the spine in the
        data;
      - a tech is read with every layer of the spine's shapes, and the
        library has every cell of its instances;
      - the spine name, its instance names, its net names and the owners
        of its wires are free in this session (rename_obj them, or
        copy_obj the spine there to another name, first);
      - a route rule of this session with the name of one in the data has
        the same layers, widths and spacings.

    Then:
      - the spine spec is read from the data when no spec of its name is
        loaded; one that is loaded and differs is kept (HT4-339);
      - the route rules, named pin routing specs (read_pin_spec),
        generated via definitions and via assignments that are missing
        are added; a via assignment that differs is kept (HT4-338), and
        so is a named pin routing spec read in this session that differs
        (HT4-339);
      - the spine's rows are written as dumped, in one transaction: its
        location, cells, pin routes, stubs, nets, wires and route status.
        The spine keeps its root net, each instance the pin routing
        spec route_pin routed it with (.pin_spec). A dump written before
        pin specs were kept has none: route_pin those instances again
        (or set_db .pin_spec). A dump written with -with_driver_path
        also gives the buffers that drive the spine and the nets between
        them; the input of the first buffer is open, and the summary
        names it (open, to connect: <inst>/<pin>). The vias follow from
        the wires.

    Reported, not changed: track assignments that differ from the dumped
    ones (HT4-337: the wires are written as dumped, assign_track_for_route
    as for the original before routing again), connections to a driver
    not in the design (HT4-334: the loads stay on their net, undriven),
    and what copy_obj reports of a copy: cells not on a site (HT4-283),
    shapes outside the design (HT4-284), cells outside it (HT4-203) or
    over another cell (HT4-204).

OPTIONS
    -version 1
        The file version. Required.
    -spine <name>
        The spine in -data. Required.
    -data {<rows>}
        The rows: one JSON object per line, as dump_spine_info writes
        them. Required.
    -help
        Print the definition, usage, options and an example of the command.

RETURN VALUE
    The handle of the spine (spine:<name>).

EXAMPLES
    htree> source mgt_clk_hor1.tcl
    (the file runs: htree> load_spine_info -version 1 -spine mgt_clk_hor1 -data {...})
    load_spine_info: spine mgt_clk_hor1 loaded: 8 instance(s), 8 net(s), 0 strap(s), 32 pin wire(s), 412 routed shape(s) (wires, crossing boxes, shields, stubs), 0 strap stretch(es); spine spec custom_spine_h5p2 read from the data; 8 instance pin spec(s), pin routing spec(s) horizontal_routing read from the data
    spine:mgt_clk_hor1

ERRORS
    HT4-001  -version, -spine or -data missing
    HT4-333  an unknown file version, a data line that is not a row, no
             spine -spine in the data, or a spec that cannot be read
    HT4-334  no tech, or layers or cells not in this session; WARN:
             connections to drivers not in the design
    HT4-335  the spine's names are taken in this session
    HT4-336  a route rule of the same name differs
    HT4-337  WARN: track assignments differ from the dumped ones
    HT4-338  WARN: a via assignment of this session kept
    HT4-339  WARN: the loaded spine spec differs from the dumped one; kept

SEE ALSO
    dump_spine_info, copy_obj, read_db, source
