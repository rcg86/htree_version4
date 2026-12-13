"""all_fanout -from <port or pin> [-to <port or pin>] [-num_paths <n>]
[-file <file> [-overwrite]]: the
paths of the netlist from a port (or an output pin) forward, through every
cell, with the buffers and inverters on each.

    all_fanout -from [get_db ports clk] -to [get_db ports q]
    all_fanout -from [get_db ports clk] -num_paths 2
    all_fanout -from [get_db ports clk] -num_paths 36 -file fanout.rpt -overwrite

Report: a table for each of the first -num_paths paths (default 1): a row
per cell on the path and one for its end, with the cell's library cell, the
routed length of the net that reaches it (from its driver to this pin,
along the wires: core/path_route.py), the length from the start, and both
split by layer (IA, IB). A stub's row: the route to where its net taps
it plus the stub's own wires (path_route.stub_length). Then one line per path: its end, cells, buffers,
inverters and routed length. With -file the report goes to the file and
the terminal gets its last line and where it went.

A path goes from net to net through each cell on it, from the input pin a
net reaches to every signal output pin of the cell (core/netlist.py: the
spines, connect_pin and the buffers of add_buffer_on_net, connect_spine and
create_buffer_tree). It ends at -to (a port or an input pin), or without
-to at each end: an output port, an input pin of a cell whose outputs
drive nothing, a stub of a spine (stub <spine>/<stub>: a leaf's net
whose route goes to no cell past its stubs; one that drives a cell too,
such as the buffer connect_spine puts on it toward the next spine, is
followed on through that cell instead), or the pin that drives a net with
nothing more on it.
A cell is an inverter or a buffer as create_buffer_tree was told
(-inverter_ref, -buffer_ref), else by its name (INV, BUF in the cell's
name, ignoring case); others are counted apart. A loop is not followed
round again.

With -cell_list it returns the cells instead: the instances between -from
and the end, in order from -from (not the -from pin's instance, not the end
pin's); for -num_paths n above 1, one such list per path.

Otherwise it returns a list with an element per path: {{<end>} <buffers> <inverters>}, so
lindex [lindex $r 0] 2 is the inverters of the first path.
"""

import io
import os

from core import netlist, path_route
from core.messages import HtreeError, info
from core.options import parse_options

NAME = "all_fanout"
SUMMARY = "The paths from a port forward, with the buffers and inverters on each"
# Options and their kind (value | flag), also used by <tab> completion.
OPTIONS = {"-from": "value", "-to": "value", "-num_paths": "value", "-file": "value",
           "-overwrite": "flag", "-cell_list": "flag"}
USAGE = ("all_fanout -from <port or output pin> [-to <port or input pin>] [-num_paths <n>] "
         "[-file <file> [-overwrite]] [-cell_list]")

NO_PATH = 305
EXISTS = 350             # -file exists, no -overwrite
NO_WRITE = 351           # -file cannot be written
MOST = 10000             # paths followed at most


def kind_of(ref, kinds=None):
    """inverter, buffer or other: as create_buffer_tree was told (kinds:
    db.cell_kinds()), else by the cell name."""
    if kinds and ref in kinds:
        return kinds[ref]
    name = ref.upper()
    return "inverter" if "INV" in name else "buffer" if "BUF" in name else "other"


def count(db, path, kinds=None):
    """(the instances on path, buffers, inverters, others): each cell whose
    input pin the path passes, not the input pin it ends at."""
    kinds = db.cell_kinds() if kinds is None else kinds
    insts = [e.inst for e in path[1:-1] if e.kind == "pin" and e.direction == "in"]
    found = [kind_of(db.inst_row(i)["ref_cell"], kinds) for i in insts]
    return insts, found.count("buffer"), found.count("inverter"), found.count("other")


def _one(session, text, option):
    words = session.split_list(text)
    if len(words) != 1:
        raise HtreeError(1, f"{NAME}: {option} takes one port or pin, got '{text}'. "
                         f"Usage: {USAGE}")
    return netlist.resolve(session.db, words[0], NAME)


class Stub:
    """The end of a path at a stub of a spine (a leaf's net)."""

    kind = "stub"

    def __init__(self, spine, name):
        self.spine, self.name = spine, name
        self.text = f"stub {spine}/{name}"


def paths(db, start, end=None):
    """[[End...]]: every path from start (a port or an output pin) to end
    (an End), or to each end of the fanout without one. A path lists the
    pins it passes (each cell: its input then its output) and its end."""
    net = netlist.port_net(db, start.pin) if start.kind == "port" else \
        netlist.pin_net(db, start.inst, start.pin)
    if net is None:
        return []
    by_net, found = netlist.by_net(db), []
    spine_of = {r["name"]: (s, r) for s in db.spine_names()
                for r in db.spine_net_rows(db.spine_row(s)["id"])}

    def ref(inst):
        return db.inst_row(inst)["ref_cell"]

    def outs(inst):
        row = db.inst_row(inst)
        cell = db.lib_cell_row(row["ref_cell"]) if row is not None else None
        if cell is None:
            return []
        return [p for p in db.lib_pin_names(cell["id"])
                if (db.lib_pin_row(cell["name"], p)["direction"] or "").lower().startswith("out")
                and (db.lib_pin_row(cell["name"], p)["use"] or "signal").lower() == "signal"]

    def walk(net, trail, seen):
        if len(found) >= MOST:
            return
        before, onward = len(found), False
        stub_ends = []
        if end is None and net in spine_of:      # a leaf's net: its stubs
            spine, row = spine_of[net]
            stubs = {r["name"] for r in db.spine_stub_rows(db.spine_row(spine)["id"])}
            stub_ends = [trail + [Stub(spine, w)] for w in row["loads"].split() if w in stubs]
        port = db.port_of_net(net) if db.has_design() else None
        if port is not None and (port["direction"] or "").lower() == "out":
            e = netlist.End("port", db.design_row()["name"], port["name"], "out")
            if end is None or (end.kind == "port" and end.pin == port["name"]):
                found.append(trail + [e])
        for inst, pin in by_net.get(net, []):
            e = netlist.resolve(db, f"{inst}/{pin}", NAME)
            if not e.is_load:
                continue
            onward = True                # the net goes on to a cell: on past its stubs
            if end is not None and end.kind == "pin" and (inst, pin) == (end.inst, end.pin):
                found.append(trail + [e])
                continue
            nexts = [(o, netlist.pin_net(db, inst, o)) for o in outs(inst)]
            nexts = [(o, n) for o, n in nexts if n is not None]
            if not nexts:                # drives nothing: the path ends at its input
                if end is None:
                    found.append(trail + [e])
                continue
            if inst in seen:
                continue                 # round a loop: not again
            for o, n in nexts:
                walk(n, trail + [e, netlist.End("pin", inst, o, "out")], seen | {inst})
        if not onward:                   # nothing past the stubs: they are the ends
            found.extend(stub_ends)
        if end is None and len(found) == before and len(trail) > 1:
            found.append(trail)          # a net nothing more is on: ends at its driver
    walk(net, [start], frozenset())
    return found


def _num(v):
    return f"{v:.3f}"


class Lengths:
    """The routed length along each stage of a path (core/path_route.py),
    with the nets' graphs kept."""

    def __init__(self, db):
        self.db, self.nets = db, {}

    def net_of(self, e):
        if e.kind == "port":
            return netlist.port_net(self.db, e.pin)
        return netlist.pin_net(self.db, e.inst, e.pin)

    def rects(self, e, net):
        """(shapes, how near a wire must come) of a path element on net."""
        if isinstance(e, Stub):
            return path_route.stub_rects(self.db, net, e.spine, e.name), 0.0
        if e.kind == "port":
            return path_route.port_rects(self.db, e.pin), path_route.PORT_REACH
        return path_route.pin_rects(self.db, e.inst, e.pin, net), 0.0

    def stage(self, drv, load):
        """(net, um or None, {layer: um}): from drv to load along their net."""
        net = self.net_of(drv)
        if net is None:
            return None, None, {}
        if net not in self.nets:
            self.nets[net] = path_route.NetRoute(self.db, net)
        g = self.nets[net]
        a, b = self.rects(drv, net), self.rects(load, net)
        starts = g.reach(*a)
        if isinstance(load, Stub):       # reached where the net taps it, + the stub
            got = g.length(starts, lambda: g.whole(b[0]))
            if got is not None:
                um, by = path_route.stub_length(
                    path_route.stub_wires(self.db, net, load.spine, load.name))
                got = (got[0] + um, {n: got[1].get(n, 0.0) + by.get(n, 0.0)
                                     for n in set(got[1]) | set(by)})
        else:
            got = g.length(starts, g.reach(*b))
        return (net, None, {}) if got is None else (net, got[0], got[1])

    def stages(self, path):
        """[(load element, net, um or None, {layer: um})]: each net of the
        path, from the pin that drives it to the next element."""
        found = []
        for k in range(0, len(path) - 1, 2):
            found.append((path[k + 1],) + self.stage(path[k], path[k + 1]))
        return found


def _cell(db, e):
    if isinstance(e, Stub) or e.kind == "port":
        return e.text, "-"
    return e.inst, db.inst_row(e.inst)["ref_cell"]


def _table(db, k, start, path, stages, counts, out):
    """The table of one path: a row per element it reaches."""
    layers = []
    for _, _, _, by in stages:
        layers += [n for n in by if n not in layers]
    order = {n: i for i, n in enumerate(db.layer_names())}
    layers.sort(key=lambda n: order.get(n, len(order)))
    head = ["#", "Cell", "Ref name", "Route (um)", "Total (um)"] + \
        [f"{n} (um)" for n in layers] + [f"Total {n} (um)" for n in layers]
    rows, total, by_total, missing = [], 0.0, {n: 0.0 for n in layers}, 0
    for n, (e, net, um, by) in enumerate(stages, start=1):
        cell, ref = _cell(db, e)
        if um is None:
            missing += 1
            route = "not routed" if not net or not db.net_wire_rows(net) else "not joined"
            rows.append([str(n), cell, ref, route, _num(total) + "*"] + ["-"] * len(layers)
                        + [_num(by_total[x]) + "*" for x in layers])
            continue
        total += um
        for x in layers:
            by_total[x] += by.get(x, 0.0)
        rows.append([str(n), cell, ref, _num(um), _num(total)]
                    + [_num(by.get(x, 0.0)) for x in layers]
                    + [_num(by_total[x]) for x in layers])
    width = [max(len(r[c]) for r in [head] + rows) for c in range(len(head))]
    right = set(range(3, len(head)))
    line = lambda r: "  " + "  ".join(  # noqa: E731
        r[c].rjust(width[c]) if c in right else r[c].ljust(width[c]) for c in range(len(r)))
    b, i, o = counts
    info(f"path {k}: {start.text} -> {path[-1].text}", out)
    info(line(head), out)
    info("  " + "  ".join("-" * w for w in width), out)
    for r in rows:
        info(line(r), out)
    info(f"  number of buffers: {b}  number of inverters: {i}"
         + (f"  other cells: {o}" if o else "")
         + ("  (polarity inverted)" if i % 2 else ""), out)
    if missing:
        info(f"  * {missing} net(s) of the path without a route from their driver to the "
             f"pin: not in the totals", out)
    return total if not missing else None


def run(session, argv):
    opts, _ = parse_options(NAME, argv, OPTIONS)
    db, out = session.db, session.out
    if "-from" not in opts:
        raise HtreeError(1, f"{NAME}: -from is required. Usage: {USAGE}")
    rpt = opts.get("-file")
    if opts["-overwrite"] and rpt is None:
        raise HtreeError(1, f"{NAME}: -overwrite needs -file. Usage: {USAGE}")
    if rpt is not None and os.path.exists(rpt) and not opts["-overwrite"]:
        raise HtreeError(EXISTS, f"{NAME}: '{rpt}' exists; use -overwrite to replace it")
    start = _one(session, opts["-from"], "-from")
    if not start.drives:
        raise HtreeError(1, f"{NAME}: -from {start.text} drives nothing: give an input port "
                         f"or an output pin")
    end = _one(session, opts["-to"], "-to") if "-to" in opts else None
    found = paths(db, start, end)
    if not found:
        raise HtreeError(NO_PATH, f"{NAME}: no path from {start.text}"
                         + (f" to {end.text}" if end else "") + " in the netlist")
    num = 1
    if "-num_paths" in opts:
        try:
            num = int(opts["-num_paths"])
        except ValueError:
            num = 0
        if num < 1:
            raise HtreeError(1, f"{NAME}: -num_paths must be a whole number >= 1. "
                             f"Usage: {USAGE}")
    term, out = out, (io.StringIO() if rpt is not None else out)
    totals, kinds, lengths, routed = [], db.cell_kinds(), Lengths(db), []
    for k, path in enumerate(found, start=1):
        insts, *counts = count(db, path, kinds)
        totals.append(tuple(counts))
        stages = lengths.stages(path)
        if k <= num:
            routed.append(_table(db, k, start, path, stages, counts, out))
        else:
            routed.append(None if any(um is None for _, _, um, _ in stages)
                          else sum(um for _, _, um, _ in stages))
    if len(found) > 1:
        _summary(db, found, totals, routed, insts_of=lambda p: count(db, p, kinds)[0], out=out)
        info(f"{len(found)} path(s); buffers {min(t[0] for t in totals)} .. "
             f"{max(t[0] for t in totals)}, inverters {min(t[1] for t in totals)} .. "
             f"{max(t[1] for t in totals)}"
             + (f"; tables for the first {min(num, len(found))} (-num_paths <n> for more)"
                if num < len(found) else ""), out)
    if len(found) >= MOST:
        info(f"  (the first {MOST} paths only)", out)
    if rpt is not None:
        text = out.getvalue()
        try:
            with open(rpt, "w") as f:
                f.write(text)
        except OSError as e:
            raise HtreeError(NO_WRITE, f"{NAME}: cannot write '{rpt}': {e.strerror}")
        last = text.rstrip("\n").splitlines()[-1]
        info(last, term)
        info(f"{NAME}: {min(num, len(found))} path table(s)"
             + (" and the All paths table" if len(found) > 1 else "")
             + f" written to {rpt}", term)
    if opts["-cell_list"]:               # the cells between -from and the end, in order
        lists = [count(db, path, kinds)[0] for path in found[:num]]
        if num == 1:
            return tuple(lists[0])
        return tuple(tuple(cells) for cells in lists)
    # per path: its end, its buffers, its inverters
    return tuple(f"{{{path[-1].text}}} {b} {i}" for path, (b, i, _) in zip(found, totals))


def _summary(db, found, totals, routed, insts_of, out):
    """One line per path: its end, cells, buffers, inverters, routed length."""
    head = ["#", "End", "Cells", "Buffers", "Inverters", "Route (um)"]
    rows = [[str(k), path[-1].text, str(len(insts_of(path))), str(b), str(i)
             + (" (inverted)" if i % 2 else ""), "-" if um is None else _num(um)]
            for k, (path, (b, i, _), um) in enumerate(zip(found, totals, routed), start=1)]
    width = [max(len(r[c]) for r in [head] + rows) for c in range(len(head))]
    line = lambda r: "  " + "  ".join(  # noqa: E731
        r[c].ljust(width[c]) if c in (1, 4) else r[c].rjust(width[c]) for c in range(len(r)))
    info("All paths:", out)
    info(line(head), out)
    info("  " + "  ".join("-" * w for w in width), out)
    for r in rows:
        info(line(r), out)
