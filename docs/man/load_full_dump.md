NAME
    load_full_dump - read a dump_spine_info file as a new spine: every
    instance and net renamed, everything shifted

SYNOPSIS
    load_full_dump -name <name> -dump_file <file> [-x_shift <um>]
                   [-y_shift <um>]

DESCRIPTION
    Reads a file dump_spine_info wrote, as `source <file>` does
    (load_spine_info), but as spine -name and moved by -x_shift and
    -y_shift. The dumped spine need not be in the session, and may be:
    the copy's names are its own. Use it to place a corrected spine, with
    the buffers that drive it (dump_spine_info -with_driver_path), again
    elsewhere: one hor spine dumped, loaded as hor2, hor3, ...

    Names. In each instance and net name of the file (the spine's cells,
    the buffers of the driver path, the spine nets, the nets of the
    driver path, the root net) the dumped spine's name is replaced by
    -name wherever it is; a name without it gets <name>_ in front:
        mgt_clk_hor1_L1_inv1                -> mgt_clk_hor2_L1_inv1
        mgt_clk_hor1_fwd_clk_mgt_clk_hor1   -> mgt_clk_hor2_fwd_clk_mgt_clk_hor2
        mid_buffer_3                        -> mgt_clk_hor2_mid_buffer_3
        mid_buffer_3_Y                      -> mgt_clk_hor2_mid_buffer_3_Y
    What belongs to them follows: wires, shields and crossing boxes, stub
    wires (<net>_stub), pin routes, pin-layer pieces (pg:<inst>), auto
    vias, connections (load and driver), route rules, route status, via
    assignments and pin routing specs (.pin_spec). Stubs keep their names
    (they are named within their spine). Power nets, SIGNAL and nets
    outside the file keep theirs.

    Shift. Everything moves by one shift: cells, pin routes, wires,
    stubs, the driver path's buffers. The shift is rounded as move_obj
    -legal rounds a spine move, to a whole number of the track-pattern
    period of the layers of the file's wires (5.76 um for 0.72 tracks in
    a pattern of 8), so wires stay on their tracks and shields on their
    nets' tracks (HT4-344 says when it is rounded). Then each cell goes to
    the nearest site of its orientation with its pin routes, as move_obj
    -legal puts it. Unlike move_obj on the spine afterwards, the buffers
    of the driver path move with it.

    Checked before anything is written, as by load_spine_info: tech, LEF
    layers and cells read, the copy's spine, instance, net and wire
    names free (HT4-335), route rules the same. Reported after, as for a
    copy: cells off a site, shapes or cells outside the design, cells
    over other cells. Shorts with other routes are not checked: run
    check_drc. The input a -with_driver_path dump leaves open is open in
    the copy too; the summary names it (open, to connect: ...).

OPTIONS
    -name <name>
        The new spine's name, and the name that replaces the dumped
        spine's in every instance and net name. A plain name: no blanks,
        / : or glob characters. Required.
    -dump_file <file>
        A file dump_spine_info wrote. Required.
    -x_shift <um>
        Shift in x, microns; negative is left. Rounded to whole track
        steps. Default 0.
    -y_shift <um>
        Shift in y, microns; negative is down. Rounded to whole track
        steps. Default 0.
    -help
        Print the definition, usage, options and an example of the command.

RETURN VALUE
    The handle of the new spine (spine:<name>).

EXAMPLES
    htree> dump_spine_info -spine mgt_clk_hor1 -output hor_full_with_driver.dump -with_driver_path
    htree> load_full_dump -name mgt_clk_hor2 -dump_file hor_full_with_driver.dump -y_shift -1313
    **WARN: (HT4-344): load_full_dump: -y_shift -1313 rounded to -1313.28, the nearest whole number of the track step 5.76 (move_obj -legal): signal wires on signal tracks, shields on their nets' tracks
    load_full_dump: spine mgt_clk_hor1 of 'hor_full_with_driver.dump' as spine mgt_clk_hor2, moved x 0, y -1313.28
    load_full_dump: spine mgt_clk_hor2 loaded: 10 instance(s), 10 net(s), 0 strap(s), 40 pin wire(s), 112 routed shape(s) (wires, crossing boxes, shields, stubs), 0 strap stretch(es); spine spec custom_spine_h5p2 as loaded; 2 instance pin spec(s)
      driver path: 2 instance(s) mgt_clk_hor2_mid_buffer_3 mgt_clk_hor2_fwd_clk_mgt_clk_hor2; 2 net(s) mgt_clk_hor2_mid_buffer_3_Y mgt_clk_hor2_fwd_clk_mgt_clk_hor2_Y; open, to connect: mgt_clk_hor2_fwd_clk_mgt_clk_hor2/A
      -legal: 10 instance(s) snapped to sites (up to 0.1 um), with their pin routes
    spine:mgt_clk_hor2

ERRORS
    HT4-343  the file cannot be read, is not a dump_spine_info file, or
             has a version that is not known
    HT4-335  a name of the copy is taken in this session: give another
             -name
    HT4-334  (load_spine_info) MISSING: no tech, or a layer or cell of
             the file not read
    HT4-336  a route rule of the session differs from the dumped one

SEE ALSO
    dump_spine_info, load_spine_info, copy_obj, move_obj
