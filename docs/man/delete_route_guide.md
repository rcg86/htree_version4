NAME
    delete_route_guide - delete route guides, and take them off their nets

SYNOPSIS
    delete_route_guide -name <guides> | -all

DESCRIPTION
    Deletes route guides made by create_route_guide. The nets assigned to
    them lose them from their .route_guide; a net left with none is not
    bound by any guide. The routing is not changed.

OPTIONS
    -name <guides>
        Guide names, glob patterns or route_guide:<name> handles, one or a
        Tcl list.
    -all
        Every route guide.
    -help
        Print the definition, usage, options and an example of the command.

RETURN VALUE
    The names of the guides deleted.

EXAMPLES
    htree> delete_route_guide -name route_guide_1
    delete_route_guide: 1 route guide(s) deleted: route_guide_1; taken off 1 net(s): clk_Y
    route_guide_1
    htree> delete_route_guide -all

ERRORS
    HT4-001  neither -name nor -all, or both
    HT4-348  no route guide of that name

SEE ALSO
    create_route_guide, set_db, get_db
