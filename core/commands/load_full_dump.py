"""load_full_dump -name <name> -dump_file <file> [-x_shift <um>] [-y_shift <um>]:
read a dump_spine_info file as a new spine: every instance and net renamed,
everything shifted by x_shift and y_shift.

    load_full_dump -name mgt_clk_hor2 -dump_file hor_full_with_driver.dump -y_shift -1313

The file is read as `source` reads it (load_spine_info), with these
differences:
  - the spine is spine <name>;
  - each instance and net (spine nets, the nets of a -with_driver_path dump,
    the root net) has the dumped spine's name replaced by <name> wherever it
    is in its name (mgt_clk_hor1_L1_inv1 -> mgt_clk_hor2_L1_inv1,
    mgt_clk_hor1_fwd_clk_mgt_clk_hor1 -> mgt_clk_hor2_fwd_clk_mgt_clk_hor2);
    one without it gets <name>_ in front (mid_buffer_3 -> mgt_clk_hor2_mid_buffer_3).
    Their wires, stubs (<net>_stub), pin routes, pin-layer pieces, auto vias,
    connections, route rules and status, via assignments and pin specs go
    with them. Stubs keep their names (named within their spine). Power nets,
    SIGNAL and nets outside the dump keep theirs;
  - everything moves by one shift, rounded as move_obj -legal rounds a
    spine move (a whole number of the track-pattern period of the layers of
    its wires), so wires stay on their tracks; then each cell goes to the
    nearest site of its orientation with its pin routes, as move_obj -legal
    puts them. The buffers of the driver path move with the spine, which
    move_obj on the spine would not do.
Then it is checked as a copy: cells on sites, shapes inside the design, cells
over other cells. The input a -with_driver_path dump leaves open is open:
connect it (connect_pin, connect_spine, route_net).
"""

import math
import re

from core.commands import load_spine_info
from core.db import _num
from core.messages import HtreeError, info, warn
from core.options import parse_options

NAME = "load_full_dump"
SUMMARY = "Read a dump_spine_info file as a new spine: names changed, everything shifted"
# Options and their kind (value | flag), also used by <tab> completion.
OPTIONS = {"-name": "value", "-dump_file": "value", "-x_shift": "value", "-y_shift": "value"}

USAGE = 1
BAD_FILE = 343
SNAPPED = 344
TOL = 1e-6

HEAD = re.compile(r"^load_spine_info\s+-version\s+(\S+)\s+-spine\s+(\S+)\s+-data\s+\{\s*$")


def run(session, argv):
    opts, _ = parse_options(NAME, argv, OPTIONS)
    usage = "Usage: load_full_dump -name <name> -dump_file <file> [-x_shift <um>] " \
            "[-y_shift <um>]"
    if "-name" not in opts or "-dump_file" not in opts:
        raise HtreeError(USAGE, f"{NAME}: -name and -dump_file are required. {usage}")
    new = opts["-name"]
    if not new or any(c in new for c in " \t/:{}[]$\"\\*?"):
        raise HtreeError(USAGE, f"{NAME}: -name must be a plain name (no blanks, / : or glob "
                         f"characters), got '{new}'")
    shift = []
    for key in ("-x_shift", "-y_shift"):
        try:
            shift.append(float(opts.get(key, 0)))
        except ValueError:
            raise HtreeError(USAGE, f"{NAME}: {key} must be a number of microns, got "
                             f"'{opts[key]}'") from None
    data, old = read(opts["-dump_file"])
    db = session.db
    if not db.has_tech():
        raise HtreeError(load_spine_info.MISSING, f"{NAME}: no tech read: read_tech, read_lef "
                         f"and read_def of the design first")
    dx, dy = (_snap(db, data, d, axis, key, session.out)
              for axis, (d, key) in enumerate(zip(shift, ("-x_shift", "-y_shift"))))
    if dx or dy:
        info(f"{NAME}: spine {old} of '{opts['-dump_file']}' as spine {new}, moved x "
             f"{_num(dx)}, y {_num(dy)}", session.out)
    return load_spine_info.load(session, data, new, dx, dy, who=NAME,
                                snap_sites=bool(dx or dy))


def read(path):
    """({table: [row dict]}, dumped spine name) of a dump_spine_info file."""
    try:
        with open(path) as f:
            text = f.read()
    except OSError as exc:
        raise HtreeError(BAD_FILE, f"{NAME}: cannot read '{path}': {exc.strerror}") from None
    lines = text.splitlines()
    k = next((i for i, line in enumerate(lines) if line.startswith("load_spine_info")), None)
    m = HEAD.match(lines[k]) if k is not None else None
    end = max((i for i, line in enumerate(lines) if line.strip() == "}"), default=None)
    if m is None or end is None or end <= k:
        raise HtreeError(BAD_FILE, f"{NAME}: '{path}' is not a dump_spine_info file (no "
                         f"'load_spine_info -version .. -spine .. -data {{' line and its "
                         f"closing brace)")
    version, spine = m.group(1), m.group(2)
    if version not in load_spine_info.VERSIONS:
        raise HtreeError(BAD_FILE, f"{NAME}: file version {version} is not known (known: "
                         f"{' '.join(load_spine_info.VERSIONS)}); dump the spine again")
    data = load_spine_info._parse("\n".join(lines[k + 1:end]))
    if not data.get("spine") or data["spine"][0]["name"] != spine:
        raise HtreeError(BAD_FILE, f"{NAME}: the data of '{path}' holds no spine '{spine}'")
    return data, spine


def _snap(db, data, d, axis, what, out):
    """d rounded to the nearest whole number of the legal step of a spine move
    along axis (at least one when d is not 0), as move_obj -legal rounds it:
    the track-pattern period of the layers of the dump's wires. Its cells are
    put on sites after (load_spine_info.load snap_sites)."""
    if not d:
        return 0.0
    unit = db.tech_row()["manufacturing_grid"] or 0.001
    direction = "x" if axis == 0 else "y"
    step = 1
    for layer in sorted({w["layer"] for w in data.get("net_wire", []) if "/" not in w["layer"]}):
        pos = db.track_positions(layer, direction)
        if len(pos) < 2:
            continue
        period = pos[1] - pos[0]
        row = db.track_assignment_row(layer)
        if row is not None and row["direction"] == direction:
            period *= len(row["pattern"].split())
        n = int(round(period / unit))
        step = step * n // math.gcd(step, n)
    step *= unit
    k = max(1, round(abs(d) / step))
    snapped = round(k * step if d > 0 else -k * step, 6)
    if abs(snapped - d) > TOL:
        warn(SNAPPED, f"{NAME}: {what} {_num(d)} rounded to {_num(snapped)}, the nearest whole "
             f"number of the track step {_num(round(step, 6))} (move_obj -legal): signal "
             f"wires on signal tracks, shields on their nets' tracks", out)
    return snapped
