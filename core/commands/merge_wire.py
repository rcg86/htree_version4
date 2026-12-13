"""merge_wire -wires {<wire> <wire>}: make two wires of one net on one layer
one rectangle; merge_wire -undo splits the last merge again.

    merge_wire -wires {net_wire:sp_L2_inv1_Y/3 net_wire:sp_L2_inv1_Y/7}
    merge_wire -wires [get_db selected]
    merge_wire -undo

The two are net wires (net_wire:, route_net / route_final_stub / route_wire
wires, shields, extensions) of the same net and the same electrical net (a
shield's power net), on the same layer. The one with the lower number stays
and takes the new rectangle; the other goes, its auto vias (stretch_wire,
insert_vias) move onto the one that stays. Where a filled gap crosses a
same-net wire a layer away with no via there yet, an auto via is added, as
stretch_wire does (not where either wire was already).

The new rectangle is the bounding box of the two, and it must not add metal
beside them: the two must be in line with the same width (the same y1 y2 for
horizontal wires, the same x1 x2 for vertical ones), or one must hold the
other. A gap between two wires in line is filled (reported, with its
length). Two wires that are not in line, or of different widths, are not
merged (HT4-357): their bounding box would cover metal neither had.

Not merged: straps and pin wires (they belong to their instance's pins),
crossing boxes and vias (two layers), route_pin's pin pieces (pg:<inst>
pin_layer). Wires of a fixed net, or fixed themselves, are left as they are
(HT4-286).

The merges are kept, in this session only, so -undo can put the two wires
back as they were (same handles, same auto vias); again for the merge before
it. The GUI's right-click menu runs this command on two selected wires
(Merge wires), and Undo Edit runs merge_wire -undo.
"""

from core import auto_via, route_status
from core.commands.move_wire import USAGE, check_tracks, rect_of, rect_text, wire_rows
from core.db import _num
from core.messages import HtreeError, info, warn
from core.options import parse_options

NAME = "merge_wire"
SUMMARY = "Merge two net wires of one net on one layer into one rectangle; -undo splits them"
# Options and their kind (value | flag), also used by <tab> completion.
OPTIONS = {"-wires": "value", "-undo": "flag"}

NOT_MERGED = 357
UNDO = 358
TOL = 1e-6
NOT_WIRES = ("via", "insert_via", "pin_layer")      # kinds that are not a wire to merge


def run(session, argv):
    opts, _ = parse_options(NAME, argv, OPTIONS)
    if opts["-undo"] == ("-wires" in opts):
        raise HtreeError(USAGE, "merge_wire: give -wires or -undo. Usage: merge_wire "
                         "-wires {<wire> <wire>}  |  merge_wire -undo")
    if opts["-undo"]:
        return _undo(session)
    db = session.db
    rows = wire_rows(session, opts["-wires"], NAME)
    plan_ = plan(db, rows)
    held = route_status.fixed_shapes(db, rows)
    if held:
        route_status.skip(NAME, "wire(s) of fixed nets", [h for h, _, _ in held], session.out)
        return ""
    keep, gone = plan_["keep"], plan_["gone"]
    old = rect_of(keep[2])
    mine, theirs = auto_via.owner(keep[0]), auto_via.owner(gone[0])
    vias = {o: [dict(r) for r in db.net_wire_rows(o)] for o in (mine, theirs)}
    with db.conn:                    # the auto vias of the one that goes: onto the other
        db.conn.execute("UPDATE net_wire SET net = ? WHERE net = ?", (mine, theirs))
    db.delete_wires([("net_wire", gone[2]["id"])])
    new = rect_text(plan_["rect"])
    db.set_wire_rect("net_wire", keep[2]["id"], new)
    added, _ = auto_via.after_stretch(db, keep[0], old, plan_["rect"],
                                      [plan_["fill"]] if plan_["fill"] else [])
    db.merged_wires.append({"keep": keep[0], "keep_row": dict(keep[2]), "gone": gone[0],
                            "gone_row": dict(gone[2]), "rect": new, "vias": vias})
    info(f"merge_wire: {keep[0]} and {gone[0]} merged into {keep[0]} "
         f"({keep[2]['layer']} {{{new}}})", session.out)
    if plan_["gap"] > TOL:
        info(f"  the gap of {_num(round(plan_['gap'], 6))} between them is filled "
             f"(check_drc finds what it may short to)", session.out)
    if vias[theirs]:
        info(f"  the {len(vias[theirs])} auto via(s) of {gone[0]} are on {keep[0]} now",
             session.out)
    for text in added:
        info(f"  auto via {text}", session.out)
    info("  merge_wire -undo splits them again", session.out)
    check_tracks(db, [keep[0]], session.out, NAME)
    return keep[0]


def plan(db, rows):
    """What merging the wires of rows [(handle, table, row)] does: {"keep":
    (handle, table, row) of the one that stays, "gone": the one that goes,
    "rect": the new rectangle, "gap": the length filled between them,
    "fill": that gap as a rect, or None}.
    Raises HtreeError (HT4-357) when they cannot be merged."""
    if len(rows) != 2:
        raise HtreeError(NOT_MERGED, f"merge_wire: two wires are merged, got {len(rows)}: "
                         f"{' '.join(h for h, _, _ in rows)}")
    for handle, table, row in rows:
        if table != "net_wire":
            raise HtreeError(NOT_MERGED, f"merge_wire: {handle} is a {table.replace('_', ' ')}: "
                             f"straps and pin wires belong to their instance's pins and are "
                             f"not merged (net wires only)")
        if "/" in row["layer"] or row["kind"] in NOT_WIRES:
            raise HtreeError(NOT_MERGED, f"merge_wire: {handle} is a "
                             f"{'crossing box or via' if '/' in row['layer'] else row['kind']} "
                             f"({row['layer']}), not a wire")
    (ha, _, a), (hb, _, b) = rows
    if (a["net"], auto_via.electrical("net_wire", a)) != \
            (b["net"], auto_via.electrical("net_wire", b)):
        raise HtreeError(NOT_MERGED, f"merge_wire: {ha} and {hb} are not of the same net "
                         f"({_net_text(a)}; {_net_text(b)})")
    if a["layer"] != b["layer"]:
        raise HtreeError(NOT_MERGED, f"merge_wire: {ha} and {hb} are not on the same layer "
                         f"({a['layer']}, {b['layer']})")
    ra, rb = rect_of(a), rect_of(b)
    box = (min(ra[0], rb[0]), min(ra[1], rb[1]), max(ra[2], rb[2]), max(ra[3], rb[3]))
    same = lambda i, j: abs(ra[i] - rb[i]) < TOL and abs(ra[j] - rb[j]) < TOL
    fill = None                                   # the gap between them, filled
    if _holds(ra, rb) or _holds(rb, ra):
        gap = 0.0
    elif same(1, 3):                              # in line along x, one width
        gap = max(0.0, max(ra[0], rb[0]) - min(ra[2], rb[2]))
        if gap > TOL:
            fill = (min(ra[2], rb[2]), box[1], max(ra[0], rb[0]), box[3])
    elif same(0, 2):                              # in line along y
        gap = max(0.0, max(ra[1], rb[1]) - min(ra[3], rb[3]))
        if gap > TOL:
            fill = (box[0], min(ra[3], rb[3]), box[2], max(ra[1], rb[1]))
    else:
        raise HtreeError(NOT_MERGED, f"merge_wire: {ha} {{{a['rect']}}} and {hb} "
                         f"{{{b['rect']}}} do not make one rectangle (not in line, or not "
                         f"of one width): their bounding box {{{rect_text(box)}}} would "
                         f"cover metal neither has")
    keep, gone = sorted(rows, key=lambda r: r[2]["seq"])
    return {"keep": keep, "gone": gone, "rect": box, "gap": gap, "fill": fill}


def _holds(outer, inner):
    return all(outer[k] <= inner[k] + TOL for k in (0, 1)) and \
        all(outer[k] >= inner[k] - TOL for k in (2, 3))


def _net_text(row):
    net = auto_via.electrical("net_wire", row)
    return row["net"] + (f" carrying {net}" if net != row["net"] else "")


def last_merged(db):
    """The wires -undo would split now: the wire kept, the one gone (their
    auto vias are under them)."""
    return [db.merged_wires[-1]["keep"], db.merged_wires[-1]["gone"]] \
        if db.merged_wires else []


def _undo(session):
    from core import objects
    db = session.db
    if not db.merged_wires:
        raise HtreeError(UNDO, "merge_wire: -undo: no merged wires to split")
    m = db.merged_wires.pop()
    kept = objects.wire_row(db, m["keep"])
    if kept is None or kept["rect"] != m["rect"] or objects.wire_row(db, m["gone"]) is not None \
            or db.wire_id_used("net_wire", m["gone_row"]["id"]):
        warn(UNDO, f"merge_wire: -undo: {m['keep']} and {m['gone']} not split, they changed "
             f"since the merge (moved, stretched, routed again or deleted)", session.out)
        return ""
    with db.conn:
        db.conn.execute("DELETE FROM net_wire WHERE net IN (?, ?)", tuple(m["vias"]))
    db.set_wire_rect("net_wire", kept["id"], m["keep_row"]["rect"])
    back = [("net_wire", m["gone_row"])]
    for rows in m["vias"].values():
        for r in rows:
            if db.wire_id_used("net_wire", r["id"]):     # a wire made since has its row
                r = {k: v for k, v in r.items() if k != "id"}
            back.append(("net_wire", r))
    db.restore_wires(back)
    info(f"merge_wire: split {m['keep']} {{{m['keep_row']['rect']}}} and {m['gone']} "
         f"{{{m['gone_row']['rect']}}} again", session.out)
    return (m["keep"], m["gone"])
