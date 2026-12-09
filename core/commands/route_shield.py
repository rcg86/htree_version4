"""route_shield -net <nets> [-rule <rule>] [-shield_nets {l r}]: shield the
routed nets: every signal wire of a net gets a power wire on each side, as
route_net -shield makes them, without routing the net again.

    route_shield -net [get_db nets]
    route_shield -net sp_L2_inv1_Y -rule rule1
    route_shield -net [get_db nets *L7*] -shield_nets {VDD VSS}

A net that has shields already has them made again: its old shields, the
power strap extensions to them (kind shield_ext, and the straps they
lengthened) and their crossing boxes go first, for every net given, so none
of them blocks the new ones; then each net's shields and power links are made
from its wires as they lie now. A wire fixed alone (route_status fixed) is
shielded as any.

The shields: on the rule's horizontal and vertical layer, on the nearest
track at least width + spacing from the wire's centre, over its span (a
vertical one also over the strap stacks of the net's cells), the net of its
track (assign_track_for_route), else -shield_nets (default VDD_SOC left of /
above, VSS right of / below). Cut where it would come closer than the rule
spacing to another shape, and at the design boundary; a wire shorter than
ignore_shield_less_than_routing_length is not shielded (route_net -shield).

The rule: -rule, else the one the net was routed with (route_net stores it).
A net with neither, or with no wires (route_net first), is left out with a
note. A fixed net or stub is left as it is (HT4-286).

Stubs: a stub named in -net (get_db nets lists them; stub: handles too) has
its stub shields (kind stub_shield) made again round its routed stub wire,
as route_final_stub -shield makes them, with the rule of the stub (set_db
stub:<spine>/<stub> .route_rule), else -rule, else its leaf net's.
"""

import fnmatch

from core import auto_via, netlist, objects, root_attrs, route_status, vias
from core.commands import route_net
from core.commands.route_net import (Grid, NO_POWER, SHIELD_NETS, _along, _ia_shapes,
                                     _report_fenced, _report_short, _rule_layers, _shields)
from core.db import _num, base_rect
from core.messages import HtreeError, info, warn
from core.options import parse_options

NAME = "route_shield"
SUMMARY = "Shield routed nets (and named stubs) again: power wires each side, power links"
# Options and their kind (value | flag), also used by <tab> completion.
OPTIONS = {"-net": "value", "-rule": "value", "-shield_nets": "value"}

USAGE = 1
NO_NET = 170
NOT_SHIELDED = 342    # WARN: a net given that is not shielded (no rule, no wires)


def run(session, argv):
    result = _run(session, argv)
    vias.report_assigned(vias.auto_assign(session.db), NAME, session.out)
    return result


def _run(session, argv):
    opts, _ = parse_options(NAME, argv, OPTIONS)
    if "-net" not in opts:
        raise HtreeError(USAGE, "route_shield: -net is required. Usage: route_shield -net "
                         "<nets> [-rule <route_rule>] [-shield_nets {<left/above> "
                         "<right/below>}]")
    nets = tuple(session.split_list(opts.get("-shield_nets", " ".join(SHIELD_NETS))))
    if len(nets) != 2:
        raise HtreeError(USAGE, f"route_shield: -shield_nets takes two nets, left of / above "
                         f"and right of / below the signal, got '{opts['-shield_nets']}'")
    db = session.db
    out = session.out
    objects.require_tech(db)
    rule = opts["-rule"].removeprefix("route_rule:") if "-rule" in opts else None
    if rule is not None:
        _rule_layers(db, rule)               # an unknown rule: an error before any change
    names, stubs = _targets(session, opts["-net"])
    fixed = db.fixed_nets()
    route_status.skip(NAME, "fixed net(s)", [n for n in names if n in fixed], out)
    names = [n for n in names if n not in fixed]
    keys = {route_status.stub_key(sp["name"], st["name"]): (sp, st, leaf)
            for sp, st, leaf in stubs}
    route_status.skip(NAME, "fixed stub(s)", [k for k in keys if k in fixed], out)
    stubs = [v for k, v in keys.items() if k not in fixed]

    plan, left = [], []                  # (net, rule) to shield; (name, why) left out
    for name in names:
        use = rule or db.net_route_rule(name)
        if not any(r["kind"] == "wire" for r in db.net_wire_rows(name)):
            left.append((name, "no route wires (route_net first)"))
        elif use is None:
            left.append((name, "no route rule (give -rule, or route_net it)"))
        else:
            plan.append((name, use))
    stub_plan = []
    for spine, stub, leaf in stubs:
        label = f"stub:{spine['name']}/{stub['name']}"
        use = db.net_route_rule(route_status.stub_key(spine["name"], stub["name"])) or rule \
            or (db.net_route_rule(leaf) if leaf else None)
        if leaf is None:
            left.append((label, "its stub drives no net of the spine"))
        elif not any(r["kind"] == "stub" for r in db.stub_wire_rows(leaf)):
            left.append((label, "no stub wire (route_final_stub first)"))
        elif use is None:
            left.append((label, "no route rule (give -rule)"))
        else:
            stub_plan.append((label, leaf, use))
    if left:
        warn(NOT_SHIELDED, f"{NAME}: {len(left)} not shielded: "
             + "; ".join(f"{n}: {why}" for n, why in left), out)
    if not plan and not stub_plan:
        return ()

    removed = sum(_clear(db, name) for name, _ in plan) + \
        sum(_clear_stub(db, leaf) for _, leaf, _ in stub_plan)
    info(f"{NAME}: {len(plan)} net(s), {len(stub_plan)} stub(s); {removed} old shield "
         f"shape(s) removed (shields, power strap extensions, their crossing boxes); "
         f"shields {nets[0]} left of / above and {nets[1]} right of / below where a layer "
         f"has no track assignment", out)
    grids, done, insts = {}, [], {}
    for name, use in plan:
        grid = grids.get(use) or grids.setdefault(use, Grid(db, _rule_layers(db, use)))
        insts[name] = _shield_net(db, name, use, grid, nets, out)
        done.append(name)
    for label, leaf, use in stub_plan:
        grid = grids.get(use) or grids.setdefault(use, Grid(db, _rule_layers(db, use)))
        _shield_stub(db, label, leaf, use, grid, nets, out)
        done.append(label)
    every = dict.fromkeys(i for found in insts.values() for i in found)
    if every:
        pins = route_net.power_pins(db, every, set(nets))
        bad = [f"{i}/{p} (strap {k})" for i, p, k, ok in pins if not ok]
        info(f"  power pins connected to shields: {len(pins) - len(bad)} of {len(pins)}", out)
        if bad:
            warn(NO_POWER, f"power pins not connected to a shield (their strap reaches no "
                 f"shield of its net within max_strap_extension): {' '.join(bad)}", out)
    return tuple(done)


def _targets(session, text):
    """([net names], [(spine row, stub row, leaf net or None)]) from names,
    glob patterns and spine_net:, net: and stub: handles: the nets that have
    route_net wires or are nets of a spine or the netlist, and the stubs."""
    db = session.db
    spine_nets = [(db.spine_row(s), r) for s in db.spine_names()
                  for r in db.spine_net_rows(db.spine_row(s)["id"])]
    stubs = []
    for s in db.spine_names():
        spine = db.spine_row(s)
        leaves = {w: r["name"] for r in db.spine_net_rows(spine["id"])
                  for w in r["loads"].split()}
        stubs += [(spine, r, leaves.get(r["name"])) for r in db.spine_stub_rows(spine["id"])]
    plain = sorted(set(netlist.by_net(db)) | {r["net"] for r in db.net_wire_rows()
                                             if r["kind"] == "wire"})
    names, found_stubs = [], []
    for word in session.split_list(text):
        hits, stub_hits = [], []
        if word.startswith("spine_net:"):
            spine, _, name = word[len("spine_net:"):].partition("/")
            hits = [r["name"] for s, r in spine_nets if s["name"] == spine and r["name"] == name]
        elif word.startswith("net:"):
            hits = [n for n in plain if n == word[len("net:"):]]
        elif word.startswith("stub:"):
            spine, _, name = word[len("stub:"):].partition("/")
            stub_hits = [e for e in stubs if (e[0]["name"], e[1]["name"]) == (spine, name)]
        else:
            hits = [r["name"] for _, r in spine_nets if fnmatch.fnmatchcase(r["name"], word)]
            hits += [n for n in plain if fnmatch.fnmatchcase(n, word)]
            stub_hits = [e for e in stubs if fnmatch.fnmatchcase(e[1]["name"], word)]
        if not hits and not stub_hits:
            raise HtreeError(NO_NET, f"route_shield: no net '{word}' (get_db nets lists the "
                             f"nets of the spines and their stubs; the net of a pin: get_db "
                             f"pin:<inst>/<pin> .net)")
        names += [n for n in hits if n not in names]
        found_stubs += [e for e in stub_hits if e not in found_stubs]
    return names, found_stubs


def _clear(db, name):
    """Remove net's shields and power links (shield_ext pieces, the straps
    they lengthened, the crossing boxes on power straps); fixed rows stay.
    Returns how many shapes went."""
    old = [r for r in db.net_wire_rows(name)
           if (r["kind"] in ("shield", "shield_ext")
               or (r["kind"] == "cross" and r["shield_net"]))
           and not route_status.wire_fixed(r)]
    stretched = {(r["inst"], r["seq"]) for r in db.stretch_rows(owner=name)
                 if r["kind"] == "shield_ext"}
    db.delete_wires([("net_wire", r["id"]) for r in old])
    auto_via.drop(db, [f"net_wire:{name}/{r['seq']}" for r in old])
    db.unstretch([name], ("shield_ext",))
    return len(old) + len(stretched)


def _clear_stub(db, leaf):
    from core.db import stub_owner
    old = [r for r in db.stub_wire_rows(leaf) if r["kind"] == "stub_shield"]
    db.delete_wires([("net_wire", r["id"]) for r in old])
    auto_via.drop(db, [f"net_wire:{stub_owner(leaf)}/{r['seq']}" for r in old])
    return len(old)


def _rect(row):
    return tuple(float(c) for c in row["rect"].split())


def _stacks(db, insts):
    """(x1, x2 with the straps' reach, y1, y2) of the strap stack of each cell."""
    stacks = []
    for inst in insts:
        straps = db.strap_rows(inst)
        if not straps:
            continue
        rects = [base_rect(r) for r in straps]          # as route_pin made them
        reach = max((r["max_extension"] or 0.0) for r in straps)
        stacks.append((min(r[0] for r in rects) - reach, max(r[2] for r in rects) + reach,
                       min(r[1] for r in rects), max(r[3] for r in rects)))
    return stacks


def _shield_net(db, name, rule, grid, nets, out):
    """Make net's shields and power links from its wires as they lie now.
    Returns the cells whose straps are on the net (their power pins)."""
    from types import SimpleNamespace
    layers = (grid.h.name, grid.v.name)
    rows = db.net_wire_rows(name)
    wires = [("wire" if r["kind"] == "wire" and r["layer"] in layers else "own",
              r["layer"], _rect(r)) for r in rows if r["kind"] != "cross"] + \
        [("own", layer, r) for layer, r in db.stretch_pieces(name, ("extension",))]
    off = sorted({r["layer"] for r in rows if r["kind"] == "wire" and r["layer"] not in layers})
    insts = sorted({r["inst"] for r in db.strap_rows() if r["net"] == name})
    made, cut, no_power, short, fenced = _shields(
        wires, _ia_shapes(db, name), grid, nets, _stacks(db, insts),
        root_attrs.get(db, "ignore_shield_less_than_routing_length"))
    db.add_net_wires([(name, "shield", layer, _text(r), power, None)
                      for _, layer, r, power in made])
    info(f"  {name} (rule {rule}):", out)
    if off:
        info(f"    wires on {' '.join(off)} not shielded: not a layer of the rule "
             f"({grid.h.name}, {grid.v.name})", out)
    for power in dict.fromkeys(s[3] for s in made):
        mine = [s for s in made if s[3] == power]
        info(f"    shield {power}: {len(mine)} wire(s), "
             f"{_num(round(sum(_along(s[2]) for s in mine), 3))} um", out)
    if not made:
        info("    no shield made", out)
    _report_short(short, db, out)
    if cut:
        info(f"    shields cut over {_num(round(cut, 3))} um where they would come "
             f"closer than the rule spacing to another shape", out)
    _report_fenced(fenced, out)
    if no_power:
        warn(NO_POWER, f"{name}: no shield where the next track is not a power track: "
             f"{'; '.join(no_power)}", out)
    now = [("shield", r["layer"], _rect(r), r["shield_net"]) if r["kind"] == "shield"
           else (r["kind"], r["layer"], _rect(r)) for r in db.net_wire_rows(name)]
    terms = [SimpleNamespace(kind="strap", inst=i) for i in insts]
    links = route_net._power_links(db, name, terms, now, grid, out)
    db.add_net_wires([(name, kind, layer, _text(r), power, None)
                      for kind, layer, r, power in links])
    return insts


def _shield_stub(db, label, leaf, rule, grid, nets, out):
    """Make the stub shields of leaf's stub round its stub wires (as
    route_final_stub -shield)."""
    from core.db import stub_owner
    layers = (grid.h.name, grid.v.name)
    pieces = [(r["layer"], _rect(r)) for r in db.stub_wire_rows(leaf)
              if r["kind"] == "stub" and r["layer"] in layers]
    own_rows = db.net_wire_rows(leaf)
    own = [("own", r["layer"], _rect(r)) for r in own_rows
           if r["kind"] in ("wire", "extension")] + \
        [("own", layer, r) for layer, r in db.stretch_pieces(leaf, ("extension",))]
    powered = [(r["shield_net"], r["layer"], _rect(r)) for r in own_rows
               if r["kind"] in ("shield", "shield_ext")]
    made, cut, no_power, short, fenced = _shields(
        [("wire", layer, r) for layer, r in pieces] + own,
        _ia_shapes(db, leaf) + powered, grid, nets,
        min_length=root_attrs.get(db, "ignore_shield_less_than_routing_length"))
    db.add_net_wires([(stub_owner(leaf), "stub_shield", layer, _text(r), power, None)
                      for _, layer, r, power in made])
    info(f"  {label} ({leaf}, rule {rule}):", out)
    for power in dict.fromkeys(s[3] for s in made):
        mine = [s for s in made if s[3] == power]
        info(f"    shield {power}: {len(mine)} wire(s), "
             f"{_num(round(sum(_along(s[2]) for s in mine), 3))} um", out)
    if not made:
        info("    no shield made", out)
    _report_short(short, db, out)
    if cut:
        info(f"    shields cut over {_num(round(cut, 3))} um where they would come closer "
             f"than the rule spacing to another shape", out)
    _report_fenced(fenced, out)
    if no_power:
        warn(NO_POWER, f"{label}: no shield where the next track is not a power track: "
             f"{'; '.join(no_power)}", out)


def _text(r):
    return " ".join(_num(round(c, 6)) for c in r)
