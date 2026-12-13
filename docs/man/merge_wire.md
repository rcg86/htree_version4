NAME
    merge_wire - merge two net wires of one net on one layer into one
    rectangle; -undo splits them again

SYNOPSIS
    merge_wire -wires {<wire> <wire>}
    merge_wire -undo

DESCRIPTION
    Makes two wires one: the one with the lower number stays and takes the
    bounding box of the two as its rectangle, the other is deleted.

        merge_wire -wires {net_wire:sp_L2_inv1_Y/3 net_wire:sp_L2_inv1_Y/7}
        merge_wire -wires [get_db selected]

    The two must be net wires (net_wire:<net>/<n>: route_net,
    route_final_stub and route_wire wires, extensions, shields) of the same
    net, carrying the same electrical net (a shield's power net), on the
    same layer.

    The bounding box must not add metal beside them. They are merged when
      - they are in line with the same width: the same y1 y2 (horizontal)
        or the same x1 x2 (vertical); a gap between them is filled and its
        length reported (check_drc finds what the filled part may short to);
      - or one holds the other.
    Two wires not in line, or of different widths, are not merged (HT4-357).

    The auto vias of the wire deleted (stretch_wire, insert_vias) move onto
    the one that stays. Where a filled gap crosses a same-net wire a layer
    away with no via there yet, an auto via is added, as stretch_wire adds
    one; where either wire already was, nothing is added. A wire whose
    centre line is off its layer's tracks is reported (HT4-222).

    Not merged (HT4-357): straps and pin wires (they belong to their
    instance's pins), crossing boxes and vias (two layers), route_pin's pin
    pieces (pg:<inst>, pin_layer). Wires of a fixed net, or fixed
    themselves, are left as they are (HT4-286).

    GUI: select two wires, right-click > Merge wires (merge_wire). The entry
    is there with two wires selected, off with its tooltip saying why when
    they cannot be merged. Undo Edit runs merge_wire -undo.

OPTIONS
    -wires {<wire> <wire>}
        The two net wires to merge (net_wire: handles, get_db selected).
    -undo
        Split the last merge again: both wires back as they were, with the
        same handles and their own auto vias. Merges are kept in this
        session only (not by write_db, cleared by read_db); each -undo takes
        the one before.
    -help
        Print the definition, usage, options and an example of the command.

RETURN VALUE
    The wire kept (net_wire:<net>/<n>); with -undo, both wires.

EXAMPLES
    htree> merge_wire -wires {net_wire:clk_in/4 net_wire:clk_in/9}
    merge_wire: net_wire:clk_in/4 and net_wire:clk_in/9 merged into net_wire:clk_in/4 (IA {10 4.86 30 5.22})
      the gap of 2.5 between them is filled (check_drc finds what it may short to)
      merge_wire -undo splits them again
    net_wire:clk_in/4
    htree> merge_wire -undo
    merge_wire: split net_wire:clk_in/4 {10 4.86 17.5 5.22} and net_wire:clk_in/9 {20 4.86 30 5.22} again
    net_wire:clk_in/4 net_wire:clk_in/9

ERRORS
    HT4-001  neither or both of -wires and -undo
    HT4-220  a handle is not a route wire
    HT4-357  ERROR: not two net wires of one net on one layer, or they do
             not make one rectangle
    HT4-358  -undo: nothing to split (ERROR), or the wires changed since
             the merge (WARN)
    HT4-286  WARN: a wire of a fixed net, left as it is

SEE ALSO
    stretch_wire, move_wire, delete_wire, check_drc
