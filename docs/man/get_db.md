NAME
    get_db - query objects and attributes in the design database

SYNOPSIS
    get_db tech
    get_db library_physical
    get_db spine_spec
    get_db design
    get_db selected
    get_db <root_attr>
    get_db root_attributes
    get_db <path> [<name_pattern>] [-if {<expr>}]
    get_db <objects> .<attr>[.<attr>...] [-if {<expr>}]
    get_db <objects> .*

DESCRIPTION
    get_db is the command that reads the design database. It follows the
    Cadence Stylus Common UI get_db conventions.

    Objects are named by handles: 'tech' for the tech data,
    'layer:<name>' for a layer (layer:IA), 'library_physical' for the
    cell library read by read_lef, 'lib_cell:<cell>' for one of its
    cells, 'lib_pin:<cell>/<pin>' for a pin, 'lib_port:<cell>/<pin>/<n>'
    for a pin's n-th PORT and 'layer_shape:<cell>/<pin>/<n>/<k>' for a
    shape in it, and 'spine_spec:<spec>', 'spine_level:<spec>/<level>'
    and 'spine_cell:<spec>/<level>/<cell>' for spine specs, and
    'design:<design>', 'port:<design>/<pin>', 'port_shape:<design>/<pin>/<k>'
    and 'track_pattern:<design>/<k>' for the design read by read_def,
    'via_def:<name>' for a via definition and 'via:<net>/<n>' for the
    n-th via of a net. Handles are plain
    strings, so they can be stored in Tcl variables and passed back to
    get_db.

    get_db <root_attr>
        Returns a root attribute's value: a setting of the commands, set
        with set_db <root_attr> <value>, e.g.
        get_db ignore_shield_less_than_routing_length -> 10
    get_db root_attributes
        Prints every root attribute with its value, its default when not
        set, and what it does.
    get_db tech
        Prints all tech data (file, LEF version, DB units, manufacturing
        grid, and every layer with its attributes and any unmodeled
        statements). Returns 'tech'. Use '.lef_text' on a layer to see its
        original LEF text.

    get_db library_physical
        Prints the cell LEF files read, the number of cells, each cell's
        class, size, site and pins, and unmodeled top-level statements. Returns
        'library_physical'.

    get_db design
        Prints the design summary: file, units, bbox, area, boundary,
        port counts by direction, use, status and shape layer, and the
        number of track patterns and their tech layers.
        Returns the design handle. get_db designs returns it without
        printing.

    get_db selected
        The objects selected in the GUI or with select_obj, in selection
        order; empty when nothing is selected. Attributes and -if work as
        usual: get_db selected .name, get_db selected -if {.direction == in}.

    get_db spine_spec
        Prints every spine spec: its attributes, each level with its cells
        and their input and output, and unmodeled keys. Returns the
        spine_spec handles. get_db spine_specs returns the same handles
        without printing.

    get_db <path>
        A path starts at a root and follows attributes separated by dots.
        Roots: tech, head (same as tech), layers, layer, library_physical,
        lib_cells, lib_cell (both same as library_physical.lib_cells),
        spine_spec, spine_specs (all spine specs), pin_route_spec,
        pin_route_specs (the named pin routing specs of read_pin_spec;
        get_db pin_route_spec alone prints each one's values), route_guides,
        route_guide (the route guides of create_route_guide: .area,
        .exclude, .all_nets, .nets; a net's .route_guide), design, designs, ports,
        port (all ports of the design), track_patterns, track_pattern,
        track_assignments, insts, route_rules (route_rule:default first),
        spines, nets or net (the same list: the nets of every built spine,
        their final stubs, which are nets too, then the nets of no spine
        with an instance pin on them, net:<name>; the nets of ports nothing
        is connected to are not listed), stubs (only the final stubs: stub:<spine>/<stub>),
        straps, pin_wires, net_wires, via_defs, via_def (the via
        definitions of the tech LEF and the DEF), vias, via (every via of
        the routing), selected. A leading
        dot is optional: get_db .tech.layer is the same as get_db tech.layer, and
        get_db .tech is the same as get_db tech.
            get_db tech.layer      -> layer:H1 layer:H2 ... (LEF order)
            get_db layers          -> same
            get_db head.layers     -> same
            get_db layers.name     -> H1 H2 ...
        An optional second word filters objects by name (glob): an
        object's own name, or its whole name after the type, with the
        names it lies in (a stub's spine, a pin's instance):
            get_db layers G*       -> layer:G1 layer:G2
            get_db stub sp*        -> the stubs of the spines named sp...
            get_db stub sp/stub1   -> stub:sp/stub1
        It may be a Tcl list of names or patterns: the matches of each in
        turn, each object once:
            get_db ports {q top}   -> port:t/q port:t/top

    get_db <objects> .<attr>
        Returns the attribute for each object. One object returns a single
        value; several return a Tcl list in input order. Empty attributes
        return an empty string. Attributes that refer to objects return
        handles, and can be chained: get_db layer:IA .tech.lef_version

    get_db <objects> .*
        Prints every attribute of each object.

    -if {<expr>}
        Keeps only the objects for which <expr> is true. As in Cadence,
        it applies to the objects at the end of the attribute chain:
          - when the last attribute returns objects, those objects are
            filtered:
              get_db lib_cell:INV .lib_pins -if {.direction == out}
          - when the last attribute is a value, the objects that own the
            value are filtered before the value is taken:
              get_db layers .name -if {.direction == vertical}
              get_db lib_cell:INV .lib_pins.name -if {.direction == in}
        Operators: == != < > <= >= && || ! and parentheses. == and != do
        glob matching when the right side has * ? or [. Comparison is
        numeric when both sides are numbers, string otherwise. A bare
        attribute is true when non-empty (!.direction finds pins with no
        DIRECTION); "" is the empty string. An attribute may be a chain
        that ends in a value, taken from the object the chain leads to:
              get_db inst:sp_L2_inv1 .pins -if {.net.name == sp_L1*}
        The Cadence form uses braces:
        -if {.name == IA}. The parenthesized form -if (.name == IA) is also
        accepted.

OPTIONS
    -if {<expr>}
        Keep only the objects for which <expr> is true (see DESCRIPTION).
    -help
        Print the definition, usage, options and an example of the command.

OBJECT ATTRIBUTES
    tech
        obj_type, file, lef_version, db_units, manufacturing_grid,
        min_layer, max_layer (the layer range of read_tech; empty when
        not given), removed_layers (the names remove_layer took out and
        add_layer has not put back), layer (handles), layers (same),
        extra (unmodeled top-level LEF text)
    layer
        obj_type, name, type, direction, pitch_x, pitch_y, offset_x,
        offset_y, width, min_width, max_width, area, min_enclosed_area,
        min_step, min_step_max_edges, min_spacing, extra (unmodeled layer
        statements), lef_text (original LAYER block), tech (handle)
    library_physical, lib_cell, lib_pin, lib_port, layer_shape
        See 'man read_lef'.
    spine_spec, spine_level, spine_cell
        See 'man read_spine_spec'.
    design, port, port_shape, track_pattern
        See 'man read_def'.
    via_def, via
        See 'man assign_via_for_route'. A net's vias:
        get_db [get_db nets *pattern*] .vias
    pin (pin:<inst>/<pin>, a pin of an instance)
        obj_type, name, inst (handle), lib_pin (handle), direction, use,
        net (handle: the net the pin is on, empty when it is on none),
        layers, rect
        The net is a spine_net (spine_net:<spine>/<net>) when it is a net
        of a built spine, else a net (net:<net>). Both have name and pins,
        so the chain goes on: get_db pin:sp_L2_inv1/A .net.name
    spine_net (spine_net:<spine>/<net>)
        obj_type, name, driver (handle of the instance), loads (names:
        instances, or the stub of a leaf's net), pins (handles: the
        instance pins on it), group, length (its centre lines as
        create_spine planned them), detour, route, route_length (um of its
        signal wires and its stub's, each wire's length added up),
        route_rule (handle), route_status (fixed | routed | unrouted;
        set_db), net_wires (handles), pin_wires and straps (handles: the
        route_pin pin wires and straps on it, of every instance), vias
        (handles), spine (handle)
    net (net:<net>, a net that is no spine's: the net of a port, such as
    the root net of a spine, or a net connect_pin made)
        obj_type, name, driver (the handle of the output pin or input
        port that drives it, empty when nothing does), pins (handles:
        the instance pins on it), ports (handle: the port of the design
        whose net it is), length (um, x + y from the driver to the
        loads: to one load the Manhattan distance; to more, a shortest-
        way tree with the way they share counted once; empty without a
        driver or a load), route_length (um of its signal wires, each
        wire's length added up: not shields or crossing boxes; 0 when not
        routed), route_rule (handle), route_status, net_wires (handles),
        pin_wires and straps (handles), vias (handles): its routing, as
        for a spine_net (route_net, route_pin)
        'get_db nets' (and 'get_db net') lists them after the spine nets
        and stubs, those with an instance pin on them.
    Distances are microns. type and direction are lowercase.

TAB COMPLETION
    At the interactive prompt, <tab> lists what can come next. Matching
    choices are listed on the first <tab>; a unique match is filled in.
        get_db .<tab>                 tech library_physical spine_spec design
        get_db .tech.<tab>            db_units extra file layer layers ...
        get_db .tech.layer.<tab>      area direction ... width
        get_db layer:<tab>            layer:G1 layer:G2 ... (needs read_tech)
        get_db layer:IA .<tab>        .* and every layer attribute
        get_db layers -if {.<tab>     attributes usable in the expression
    Lists show only the last path segment. The aliases head, layers and
    layer are completed once their first letter is typed. After a nested
    get_db the type is the one it yields: get_db [get_db spine sp] .<tab>
    lists spine attributes, get_db [get_db spine:sp .insts] .<tab>
    instance attributes; get_db [get_db selected] .<tab> the attributes of
    the types selected now. set_db [get_db selected] .<tab> lists only
    the attributes set_db can set on every selected type, and after one
    its values (route_status: fixed routed). After a variable or another
    command (get_db $objs .<tab>) the type cannot be known, so attributes
    of every object type are offered.

RETURN VALUE
    A handle list, a value, or a list of values, as described above.

EXAMPLES
    htree> get_db tech.layer
    layer:H1 layer:H2 layer:G1 layer:G2 layer:IA layer:IB
    htree> get_db [get_db tech.layer -if (.name == IA)] .min_width
    0.36
    htree> get_db layer:IA .name
    IA
    htree> get_db layers .name -if {.direction == vertical && .pitch_x > 0.2}
    G2 IB
    htree> foreach l [get_db layers] { puts "[get_db $l .name] [get_db $l .pitch_x]" }
    htree> get_db [get_db nets *L1*] .vias
    via:sp_L1_inv1_Y/1 via:sp_L1_inv1_Y/2 ...
    htree> get_db [get_db nets *L1*] .vias.cut_layer
    htree> get_db [get_db inst:sp_L2_inv1 .pins -if {.name == A}] .net
    spine_net:sp/sp_L1_inv1_Y
    htree> get_db [get_db inst:sp_L2_inv1 .pins -if {.name == A}] .net.name
    sp_L1_inv1_Y
    htree> get_db pin:sp_L2_inv1/A .net.pins
    pin:sp_L1_inv1/Y pin:sp_L2_inv1/A
    htree> get_db pin:sp_L1_inv1/A .net
    net:net

ERRORS
    HT4-020  usage error (missing argument, bad -if placement)
    HT4-021  unknown path root
    HT4-022  object does not exist
    HT4-023  unknown attribute (message lists valid ones)
    HT4-024  -if expression cannot be parsed
    HT4-025  no tech data loaded; run read_tech first
    HT4-026  no physical library loaded; run read_lef first
    HT4-027  no spine spec loaded; run read_spine_spec first
    HT4-028  no design loaded; run read_def first

SEE ALSO
    read_tech, read_lef, read_spine_spec, read_def, write_db, read_db,
    assign_via_for_route, get_obj_in_area, connect_pin, remove_layer
