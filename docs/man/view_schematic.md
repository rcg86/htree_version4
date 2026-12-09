NAME
    view_schematic - show the netlist around an instance, one stage each
    side, and trace it pin by pin in the GUI

SYNOPSIS
    view_schematic [-inst <instance>]

DESCRIPTION
    Draws the instance in the Netlist tab of the GUI with its signal
    pins (inputs on the left, outputs on the right), the driver of the
    net on each input pin and the loads of the net on each output pin.
    Drivers are in the column to the left, loads in the column to the
    right. The netlist is the one route_net and write_def use (get_db
    pin .net): the spines, connect_pin, connect_spine and the cells of
    add_buffer_on_net and create_buffer_tree.

    In the tab:
      - double-click an input pin: its net's driver is drawn to the left.
      - double-click an output pin: its net's loads are drawn to the
        right. A net with more than 20 loads shows the first 20 and a
        "+N more" box; double-click the box for the next 20.
      - a cell already drawn is not drawn again: the wire goes to it.
        A traced pin gets a white edge.
      - right-click a cell or an input pin: Fan-in stages (a number, 1
        by default, then the last one given) and Trace fan-in. It opens
        that many stages back at once: 1 draws the driver, 2 the driver
        and its driver, and so on. From a cell (or its output pin) every
        input pin is traced. It stops early at an input port, a net with
        no driver or a loop, and says so in the status bar.
      - a click on a cell selects it (select_obj), so the Layout tab
        shows it.
      - the wheel zooms, a drag pans. The window's Fit (F), Zoom In,
        Zoom Out and Zoom Selected act on the tab shown, with their
        keyboard shortcuts (Edit > Shortcuts): in the Netlist tab, Zoom
        Selected zooms to the selected instances drawn there.
      - a tooltip on a wire gives the net, its driver and its number of
        loads.
    An input port of the design is a flag pointing right, an output
    port one pointing left, a stub of a spine a purple bar (the end of a
    leaf's net).

    In red: a net with no driver or with more than one (its wires and
    name), and a pin on no net. A net with no driver ends in a dashed
    red wire on its input pin.

    The tab is drawn again when the database changes (each command that
    changes it), with what was opened in it; a stage whose cell is gone
    is dropped. A later view_schematic starts the tab again on its
    instance.

    The stage is also printed in the terminal, with "<--" on a problem.
    Without the GUI open it is only printed (gui_show opens it).

    The right-click menu of an instance in the Layout tab has Open
    schematic, which runs view_schematic -inst <instance>.

OPTIONS
    -inst <instance>
        The instance: its name or an inst: handle (get_db insts,
        get_db selected). Without -inst, the one instance selected.
    -help
        Print the definition, usage, options and an example of the command.

RETURNS
    The handle of the instance, inst:<name>.

EXAMPLES
    The forward buffer of a horizontal spine:
    htree> view_schematic -inst mgt_clk_hor1_fwd_clk_mgt_clk_hor1
    view_schematic: mgt_clk_hor1_fwd_clk_mgt_clk_hor1 (INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04)
      in  A      net mgt_clk_spine_ver_main_L4_inv1_Y (4 load(s)): driven by mgt_clk_spine_ver_main_L4_inv1/Y
      out Y      net mgt_clk_hor1_fwd_clk_mgt_clk_hor1_Y (1 load(s)): drives mid_buffer_3/A
    Shown in the Netlist tab: double-click a pin to open the next stage.

    The instance selected in the window:
    htree> view_schematic

ERRORS
    HT4-001  an unknown option
    HT4-349  -inst names no instance, is another kind of object or more
             than one, or no -inst is given and not exactly one instance
             is selected

SEE ALSO
    all_fanout, connect_pin, connect_spine, get_db, gui_show, select_obj
