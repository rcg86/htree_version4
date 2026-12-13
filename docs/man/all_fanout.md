NAME
    all_fanout - the paths from a port forward, with the buffers and
    inverters on each

SYNOPSIS
    all_fanout -from <port or output pin> [-to <port or input pin>]
               [-num_paths <n>] [-file <file> [-overwrite]] [-cell_list]

DESCRIPTION
    Follows the netlist from -from (an input port of the design, or an
    output pin of an instance) forward: from a net to the input pins on
    it, through each cell to the nets of its signal outputs, and on. Each
    path ends at -to (an output port or an input pin), or without -to at
    each end of the fanout: an output port, a stub of a spine (shown as
    stub <spine>/<stub>), an input pin of a cell whose outputs drive
    nothing, or the driving pin of a net with nothing more on it. A
    leaf's net ends at its stubs only when it drives no cell: one that
    also drives a cell (the buffer connect_spine or connect_pin puts on
    it toward another spine) is followed on through that cell, into the
    next spine and on to its stubs, ports or last cells. The netlist is as get_db pin .net has
    it: the spines, connect_pin, and the cells of add_buffer_on_net,
    connect_spine and create_buffer_tree. A loop is not followed round
    again; at most 10000 paths are listed.

    Report. A table for each of the first -num_paths paths (default 1),
    headed path <n>: <from> -> <end>, with a row per cell on the path and
    one for its end:
      Cell, Ref name   the instance (or the end) and its library cell
      Route (um)       the routed length of the net that reaches it, from
                       the pin that drives that net to this one, along the
                       net's wires
      Total (um)       the Route of this row and every row above it
      IA (um), IB (um) Route on each layer the path's wires are on
      Total IA, IB     the same, from the start
    then the number of buffers and of inverters (and of other cells), and
    "(polarity inverted)" when the inverters are odd. With more than one
    path, an "All paths" table follows: per path its end, cells,
    buffers, inverters and routed length (Total of its last row).

    Routed length. The net's signal wires (and, for a leaf net, the wires
    of its stubs, which its route runs along) are taken as centre lines:
    the length is the shortest way along them from where they reach the
    driving pin (its straps on the net, its pin wire; a port: its
    location) to where they reach the next pin, split by layer. Wires
    whose shapes overlap are joined where their centre lines meet. A stub
    end's row is the way to the first point of its wires (where the net
    taps it) plus the stub's own length: its wires' centre lines and half
    the width at each end of the stub (a straight stub: its wire's length;
    a bent one: its centre line end to end), by layer. Shields, crossing
    boxes, straps and pin wires add no length, and a wire's half-width
    ends are not counted, so a net with one load is up to one wire width
    per wire shorter than its .route_length. A net with no wires shows
    "not routed", one whose wires do not join the two pins "not joined";
    neither is in the totals (marked *). A cell is an
    inverter or a buffer as create_buffer_tree was told (-inverter_ref,
    -buffer_ref; kept in the database). A library cell it was not told
    about is an inverter when its name has INV in it, a buffer when it has
    BUF (any case); any other is counted apart.

OPTIONS
    -from <port or output pin>
        Where the paths start: one input port (handle or name) or one
        output pin (pin:<inst>/<pin> or <inst>/<pin>).
    -to <port or input pin>
        Where they end: one output port or input pin. Without it, every
        end of the fanout.
    -num_paths <n>
        Print the tables of the first n paths (a whole number >= 1,
        default 1). The return value lists every path whatever n is.
    -file <file>
        Write the report (the path tables, the All paths table and the
        summary line) to this file instead of the terminal; the terminal
        gets the summary line and the file name.
    -overwrite
        Replace the file when it exists.
    -cell_list
        Return the cells of the path instead: the instances between -from
        and the end, in order from -from (the -from pin's own instance and
        the end pin's instance are not in it). With -num_paths n above 1,
        one such list per path, for the first n paths. The report is
        printed as usual.
    -help
        Print the definition, usage, options and an example of the command.

RETURN VALUE
    A list with an element per path: {{<end>} <buffers> <inverters>}, e.g.
    lindex [lindex $r 0] 2 is the inverters of the first path.
    With -cell_list: the instance names in order (one path), or a list of
    such lists (-num_paths n above 1); empty when -from drives the end
    directly.

EXAMPLES
    htree> all_fanout -from sp_L1_inv1/Y -num_paths 2
    path 1: sp_L1_inv1/Y -> stub sp/stub1
      #  Cell           Ref name  Route (um)  Total (um)  IA (um)  IB (um)  Total IA (um)  Total IB (um)
      -  -------------  --------  ----------  ----------  -------  -------  -------------  -------------
      1  sp_L2_inv1     INV_RP       120.000     120.000   20.000  100.000         20.000        100.000
      2  sp_L3_inv1     INV_RP        60.000     180.000    0.000   60.000         20.000        160.000
      3  stub sp/stub1  -             50.000     230.000    0.000   50.000         20.000        210.000
      number of buffers: 0  number of inverters: 2
    path 2: sp_L1_inv1/Y -> stub sp/stub2
      ...
    All paths:
       #  End            Cells  Buffers  Inverters  Route (um)
      --  -------------  -----  -------  ---------  ----------
       1  stub sp/stub1      2        0  2             230.000
       2  stub sp/stub2      2        0  2             230.000
    2 path(s); buffers 0 .. 0, inverters 2 .. 2
    {{stub sp/stub1} 0 2} {{stub sp/stub2} 0 2}
    (the numbers are an illustration)

    htree> all_fanout -from [get_db ports clk] -num_paths 36 -file fanout.rpt -overwrite
    36 path(s); buffers 0 .. 0, inverters 12 .. 17
    all_fanout: 36 path table(s) and the All paths table written to fanout.rpt

    htree> all_fanout -from drv/Y -to s1/A -cell_list
    ...
    ct_1 ct_2 ct_3 ct_4 ct_5 ct_6 ct_7 ct_8
    (from the test design of create_buffer_tree: the cells from drv to s1)
    htree> route_pin -inst [all_fanout -from drv/Y -to s1/A -cell_list]

ERRORS
    HT4-001  -from missing, -from or -to not one port or pin, a -from
             that drives nothing, -num_paths not a whole number >= 1, or
             -overwrite without -file
    HT4-022  -from or -to names no port or pin
    HT4-305  no path from -from (to -to) in the netlist
    HT4-350  the -file exists; use -overwrite
    HT4-351  the -file cannot be written

SEE ALSO
    create_buffer_tree, connect_spine, add_buffer_on_net, get_db
