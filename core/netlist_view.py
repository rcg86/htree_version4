"""The netlist one stage at a time, for view_schematic and its GUI tab.

A cell is an instance with its signal pins (inputs, outputs) and the net of
each (core/netlist.py: the spines, connect_pin, connect_spine and the
buffers of add_buffer_on_net). A net is its drivers (output pins of
instances, input ports of the design), its loads (input pins, output ports)
and, for a leaf's net, the stubs it ends at. A net with no driver or more
than one is a problem; so is a signal pin on no net.
"""

from collections import namedtuple

from core import netlist

Pin = namedtuple("Pin", "name direction net")          # direction: in | out
Cell = namedtuple("Cell", "inst ref inputs outputs")


class Net(namedtuple("Net", "name drivers loads stubs")):
    """drivers, loads: [netlist.End]; stubs: [stub:<spine>/<stub> handles]."""

    @property
    def problem(self):
        """Why the net is wrong, or None."""
        if not self.drivers:
            return "no driver"
        if len(self.drivers) > 1:
            return f"{len(self.drivers)} drivers: " + ", ".join(d.text for d in self.drivers)
        return None

    @property
    def fanout(self):
        return len(self.loads) + len(self.stubs)


def cell(db, inst):
    """The Cell of an instance, or None when there is no such instance. Its
    signal pins in library order; an inout pin is drawn with the inputs, a
    pin without a direction not at all."""
    row = db.inst_row(inst)
    if row is None:
        return None
    lib = db.lib_cell_row(row["ref_cell"])
    inputs, outputs = [], []
    for name in db.lib_pin_names(lib["id"]) if lib is not None else []:
        lp = db.lib_pin_row(lib["name"], name)
        if (lp["use"] or "signal").lower() != "signal":
            continue                     # power and ground: not in the schematic
        direction = (lp["direction"] or "").lower()
        if not direction:
            continue                     # no direction (a well pin without USE): no net
        pin = Pin(name, "out" if direction == "out" else "in", netlist.pin_net(db, inst, name))
        (outputs if pin.direction == "out" else inputs).append(pin)
    return Cell(inst, row["ref_cell"], inputs, outputs)


def net(db, name):
    """The Net of a net name: its drivers, loads and stubs."""
    drivers, loads = [], []
    for end in netlist.ends(db, name):
        (drivers if end.drives else loads).append(end)
    key = lambda e: (e.kind, e.inst, e.pin)
    stubs = []
    rows = netlist.stubs(db, name)
    if rows:
        spine = netlist.net_handle(db, name).partition(":")[2].rpartition("/")[0]
        stubs = [f"stub:{spine}/{r['name']}" for r in rows]
    return Net(name, sorted(drivers, key=key), sorted(loads, key=key), sorted(stubs))


def stage_text(db, inst, listed=8):
    """The lines view_schematic prints: the cell, and per signal pin its net,
    what drives it (an input) or what it drives (an output), and problems."""
    c = cell(db, inst)
    lines = [f"view_schematic: {c.inst} ({c.ref})"]
    for pin in c.inputs + c.outputs:
        head = f"  {pin.direction:<3} {pin.name:<6}"
        if pin.net is None:
            lines.append(f"{head} no net  <-- not connected")
            continue
        n = net(db, pin.net)
        if pin.direction == "in":
            what = "driven by " + (", ".join(d.text for d in n.drivers) or "nothing")
        else:
            loads = [e.text for e in n.loads] + [s.replace("stub:", "stub ") for s in n.stubs]
            shown = ", ".join(loads[:listed]) or "nothing"
            more = f" ... (+{len(loads) - listed} more)" if len(loads) > listed else ""
            what = f"drives {shown}{more}"
        flag = f"  <-- {n.problem}" if n.problem else ""
        lines.append(f"{head} net {pin.net} ({n.fanout} load(s)): {what}{flag}")
    return lines
