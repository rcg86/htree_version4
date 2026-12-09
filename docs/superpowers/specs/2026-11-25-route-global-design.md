# route_global: a global route drawn as lines, a soft corridor for route_net

## Why

Real routing (route_net with shields, pin hookups, vias) is slow to look at
and slow to correct. The user wants a quick global route first: the path of
each signal net as a thick line on the signal tracks, cheap to make, to move
by hand and to see. route_net then follows it, so a hand-corrected plan
becomes the real route ("a quick fix on the actual routing").

## Goals

- `route_global -net <nets> -rule <rule>` (user: these two only) makes,
  per net, a global route:
  centerline segments on signal tracks of the rule's two layers. No vias,
  crossing boxes, shields, power links or pin route extensions; nothing
  else in the database changes.
- The GUI draws it as thick lines (fixed pixel width, net colour), in a
  Layers row of its own that can be hidden.
- Shift+arrow on a selected global segment moves it to the next signal
  track only (never a power track); a drag does the same, snapped to a
  signal track. The segments joined to it stretch so the line stays
  connected. Undo works.
- After a cell moves (move_obj, a spine move), the global route of every
  net on the moved cells is made again, reconnected to the new pin places.
- route_net on a net that has a global route follows it as a **soft
  corridor** (user: "a cost associated"): steps off it cost more, so it
  stays on it unless pin access, a blockage, the boundary or a spec lane
  forces it off (or leaving saves more than -guide_weight times the wire).
- A net that is routed already (it has route_net wires; route_pin straps,
  pin wires and pin route extensions do not count) is not globally routed:
  a warning says its routing exists (user).
- `delete_route -global -nets <nets>` removes the global route of those
  nets and nothing else (user's ask, written `-net` there; `-net` accepted
  as the same option).

## Non-goals

- Shielding: ignored by route_global (user: "ignore the shielding").
- Power nets: signal nets and signal tracks only.
- A global route is not physical: check_drc, write_def, via derivation,
  short and open checks never see it.

## Anti-goals

- A global line that shows on a power track, or a Shift+arrow that lands
  one there.
- route_global changing any real shape (wires, straps, pin wires, vias).
- route_net silently ignoring a global route that exists, or failing a net
  it would have routed without one (the corridor is soft).

## Approaches (picked: A)

- **A, picked.** A table of its own, `global_route` (net, seq, layer,
  x1 y1 x2 y2 centerline), schema 28. No reader of net_wire sees it.
- B. net_wire rows of a new kind "global": every net_wire reader (check_drc,
  write_def, vias, shorts, opens, copy, dump) would have to skip it; one
  missed gives false shorts or DEF output. Rejected.
- C. GUI only, not stored: lost on write_db, cannot guide route_net in a
  later session. Rejected.

## Design

**route_global.** Options: -net (names, patterns, spine_net:/net:
handles, as route_net) and -rule (required, as route_net). No other option
(user); the via weight is route_net's default. A net routed already (net_wire
rows of kind wire or cross of its own; extensions, straps, pin wires and its
stub's wire do not count) is skipped with a warning "routing exists"; fixed
nets are routed already, so skipped too. The terminals and the search are
route_net's (`_net_terminals`, spec lanes, `_search`, boundary fence), on
signal tracks, with the obstacles of real shapes of other nets only (other
nets' global routes are not obstacles). The pin route extensions route_net
makes first (`_extend_pin_routes`) are not made: a strap terminal is
reached at a crossing over the strap as it is. The result (tree edges) is
stored as merged centerline segments per track: horizontal segments on the
rule's horizontal layer, vertical on the vertical one. A table
`global_route_net` (net, rule) keeps the rule each net was routed with, for
the re-route after a cell move. A net routed again replaces its global
route. Report per net: segments, length, unreached terminals (as route_net
words them).

**route_net with a guide.** When a net has a global route, `_lee` gets the
grid nodes on its segments (by direction: horizontal segments guide the
horizontal layer, also when the rule differs). A step whose both ends are
on the guide costs its length; any other step costs its length times
`-guide_weight` (new route_net option, default 3, 1 = guide off). Layer
changes cost as before. Spec lanes, direction rules and the fence stay
hard. Report: um of the route on the guide, and every place it left it.
The global route is kept after route_net (delete_route -global removes it).
-guide_weight default 10 (my call: leaving must save 10x its length).

**Move a segment.** move_wire takes `global_route:<net>/<seq>` handles:
-next_track steps a segment across its length to the next signal track of
its layer (`_signal_tracks`), -delta moves it (GUI drag; snapped to the
nearest signal track). It always stays connected (user): every segment
that touched it (at a corner, or a branch joining it along its span) is
stretched or shortened to meet it on the new track; where the moved
segment touched a terminal (a pin or strap crossing, a stub end) that does
not move, a short perpendicular segment is added from the terminal to the
new track. Segments left zero-length are removed. Undo: move_wire -delta
back restores the rows as they were (stored before the move). Moving a
global segment never touches real routing.

**Cell moves.** After move_obj or legalize_placement moves cells, each net
of a moved cell that has a global route (and no real routing) is routed
again by route_global with its kept rule and its old global route as the
guide, so it reconnects and keeps hand edits where it can; a line per net.
A whole spine moved (db.move_spine: copy_obj shift, move_spine_to_boundary)
shifts its global routes with it, as it shifts real wires. A net that
add_buffer_on_net or connect_pin splits loses its global route, with a note.

**Delete.** `delete_route -global -nets <nets>`: global routes only;
without -global, delete_route is unchanged (real routing only). Tools >
Delete on a selected global segment removes that segment (delete_wire).

**Carried along.** copy_obj (shifted, renamed with the nets),
dump_spine_info / load_spine_info (spine_rows gets the table; dump file
version stays 1, a file without the table loads), rename_obj of a net,
write_db / read_db.

**GUI.** Segment drawn as a centerline of 4 px at every zoom in the net's
colour, selectable (handle global_route:<net>/<seq>), Layers row "global"
with a show checkbox; get_db global_routes / .global_routes on a net.

## Left to the builder

Message numbers (next free from HT4-340), exact table columns, the merge of
tree edges into segments, how corners are found for the stretch (shared
end point within TOL), test fixtures (route_net's routed fixtures), the
pixel width constant.
