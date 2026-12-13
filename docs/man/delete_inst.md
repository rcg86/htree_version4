NAME
    delete_inst - delete instances, joining each one's input net to its
    output net

SYNOPSIS
    delete_inst -inst <insts>

DESCRIPTION
    Deletes each instance given and connects what it drove to what drove
    it: the loads of its output net go onto its input net. The input net
    keeps its name and its driver; the output net is gone.

        delete_inst -inst sp_L2_inv1_buf2
        delete_inst -inst [get_db insts sp_L2_inv1_buf*]

    An instance is given as inst:<name> or <name>; several as a Tcl list.
    They are deleted one after the other, so a row of buffers comes out as
    one net. Every one is checked before any is deleted: one that cannot be
    deleted stops the command and none is.

    Spine nets. When the output net is a spine net the instance drives (a
    cell of a spine, a buffer of add_buffer_on_net), the two spine nets
    become one: the loads of the output net take the place of the instance
    among the loads of the input net, the centre lines follow on (route,
    ref_route), the lengths add up. The spine members the instance drove
    are driven by its driver. Deleting every buffer add_buffer_on_net put
    on a net gives the net back as it was.

    Other nets (a port's, connect_pin's): the loads are connected as
    connect_pin connects them, to the driver of the input net.

    What goes with the instance: its route_pin straps, pin wires and spec,
    its optimize_pg_connection wires (pg:<inst>), the auto vias on them, its
    spine membership, its connect_pin rows. A connect_spine link that names
    it as a buffer names none. The selection, show_only and highlight drop
    the instance and its pins; the output net's handles become the input
    net's.

    Routing. The wires, crossing boxes and shields of the output net become
    the input net's, numbered on after its own; so do the straps, pin wires
    and strap stretches named after it. The route is then open where the
    cell was (HT4-356, which names the net's rule): route_net -net <net>
    -rule <rule> -eco closes it.
    What the output net alone had (route rule, route status, via
    assignments, global route, route_net -shield, route guides) goes; the
    input net keeps its own.

    Not deleted (HT4-355, HT4-354):
      the root of a spine     the spine starts at it (its input is the
                              spine's root net)
      a leaf                  it drives a stub
      the driver of an        the port's net is the design's; the input
      output port             net cannot take its name
      more than one input or  which input net takes over which output is
      output on a net         not known: disconnect_pin the others first
      a spine net driver      whose input is not a load of a spine net of
                              the same spine
      a net fixed             set_db <net> .route_status fixed on the input
                              or output net (HT4-286)

    An instance on no net is deleted. One whose output drives no load is
    deleted and taken off its input net.

    GUI: right-click an instance (or with one selected) > Delete instance
    (delete_inst). The entry is off, its tooltip saying why, where
    delete_inst refuses the instance; it asks before it deletes.

    Polarity is not checked: deleting one inverter of a chain inverts the
    signal after it.

OPTIONS
    -inst <insts>
        The instances to delete: inst:<name> or <name>, several as a Tcl
        list. Required.
    -help
        Print the definition, usage, options and an example of the command.

RETURN VALUE
    The input nets the output nets were joined to (spine_net:<spine>/<net>
    or net:<net>).

EXAMPLES
    htree> add_buffer_on_net -net sp_L2_inv1_Y -ref_cell INV_RP -first_distance 30 -distance 50
    htree> delete_inst -inst sp_L2_inv1_buf2
    delete_inst: sp_L2_inv1_buf2 (INV_RP) deleted; net sp_L2_inv1_buf2_Y joined to net sp_L2_inv1_buf1_Y (driver sp_L2_inv1_buf1/Y), loads moved: sp_L2_inv1_buf3/A
    spine_net:sp/sp_L2_inv1_buf1_Y
    htree> get_db pin:sp_L2_inv1_buf3/A .net.name
    sp_L2_inv1_buf1_Y

ERRORS
    HT4-001  -inst missing
    HT4-353  ERROR: no such instance
    HT4-354  ERROR: not one input and one output, or the input net has no
             single driver
    HT4-355  ERROR: a root, a leaf, the driver of an output port, or spine
             nets that cannot be joined
    HT4-356  WARN: the joined net is routed and open where the cell was
    HT4-286  ERROR: the input or output net is fixed

SEE ALSO
    add_buffer_on_net, connect_pin, disconnect_pin, route_net (-eco),
    rename_obj
