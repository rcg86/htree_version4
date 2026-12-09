NAME
    pg_keepout_margin - keep insert_pg_grid's wires a margin away from
    instances

SYNOPSIS
    pg_keepout_margin -keepout_instance <insts>
                      -keep_out_distance {left top right bottom}
    pg_keepout_margin -keepout_instance <insts> -remove

DESCRIPTION
    Gives instances a keep-out for the power grid: insert_pg_grid lays no
    grid wire over an instance's box grown by its margins past its left,
    top, right and bottom edges. A wire crossing the box stops at its edge
    exactly (the margins are the clearance; no spacing is added), so
    {2 0 2 0} stops a horizontal wire 2 um before the cell's left edge and
    2 um after its right edge, and a vertical wire right at its top and
    bottom edges. A wire that only touches the box is kept.

    Each instance keeps its own margins: run the command again for other
    cells with other margins. Given again for an instance, its margins are
    replaced; -remove drops them. They are kept in the database (write_db)
    by instance name, and insert_pg_grid takes the box from where the
    instance is when it runs, so a moved instance keeps them; a renamed
    one (rename_obj) or a copy (copy_obj) has none. get_db
    inst:<name> .pg_keepout gives them
    ("left top right bottom", empty when none). Run insert_pg_grid after
    setting them (again, when they change).

OPTIONS
    -keepout_instance <insts>
        The instances, as a Tcl list of names, glob patterns or inst:
        handles. Required.
    -keep_out_distance {left top right bottom}
        The margins past each edge, in um, 0 or more.
    -remove
        Drop the instances' margins: the grid may cross them again.
    -help
        Print the definition, usage, options and an example of the command.

RETURN VALUE
    The handles of the instances (inst:<name>).

EXAMPLES
    htree> pg_keepout_margin -keepout_instance [get_db insts *clk_*] -keep_out_distance {2 0 2 0}
    pg_keepout_margin: 120 instance(s): no insert_pg_grid wire within 2 0 2 0 um past their left, top, right and bottom edges (120 instance(s) with a keep-out in all)
    htree> pg_keepout_margin -keepout_instance buffer_tree_ref_clk_* -keep_out_distance {5 1 5 1}
    htree> insert_pg_grid -layer IA
    htree> insert_pg_grid -layer IB
    htree> get_db inst:buffer_tree_ref_clk_1 .pg_keepout
    5 1 5 1

ERRORS
    HT4-001  -keepout_instance missing, neither or both of
             -keep_out_distance and -remove, or -keep_out_distance not
             four numbers 0 or more
    HT4-160  -keepout_instance names no instance

SEE ALSO
    insert_pg_grid, get_db
