"""Netlist tab: the netlist around an instance, opened a stage at a time.

view_schematic (or Open schematic on an instance's right-click menu) draws
the instance with its signal pins, the driver of each input net and the
loads of each output net. Stages run left to right: drivers in the column
to the left, loads to the right. Double-click a pin to open the next stage
from it (an input: its net's driver; an output: its net's loads), and a
"+N more" box to draw the next loads of a net with many. A cell already
drawn is not drawn again: the wire goes to it. A net with no driver or
more than one, and a pin on no net, are red. A click on a cell selects it
(the Layout tab shows it). Right-click a cell or a pin: Trace fan-in with a
number of stages (1 by default) opens that many stages back from it at once
(trace_fanin), Trace fan-out that many stages forward (trace_fanout), to see
where a chain goes. F fits the view, the wheel zooms; the window's Fit,
Zoom In, Zoom Out and Zoom Selected act on this tab while it is the one
shown.

What was opened is kept as a list of steps, so after the database changes
the tab is drawn again from it (reload).
"""

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QBrush, QColor, QFont, QPainter, QPainterPath, QPen, QPolygonF
from PySide6.QtWidgets import (QGraphicsPathItem, QGraphicsPolygonItem, QGraphicsRectItem,
                               QGraphicsScene, QGraphicsSimpleTextItem, QGraphicsView,
                               QHBoxLayout, QLabel, QMenu, QPushButton, QSpinBox, QWidget,
                               QWidgetAction)

from core import netlist_view

COL_W = 420.0              # scene units between columns
CELL_W = 150.0             # the narrowest cell box; wider for a long name
LANE = 9.0                 # between the vertical wires of two nets in one gap
PIN_GAP = 22.0
HEAD = 34.0                # room for the names at the top of a cell
GAP = 26.0                 # between nodes of a column
PIN = 8.0                  # pin square
BATCH = 20                 # loads drawn per batch; the rest in a "+N more" box
BG = "#101418"
CELL = "#1d2731"
CELL_EDGE = "#26c6da"
PORT = "#ffd54f"
STUB = "#b388ff"
OK = "#7bd88f"
BAD = "#ff5c5c"
TEXT = "#d0d0d0"
DIM = "#8a939b"
OPENED = "#ffffff"

KEY = 0                    # item data: the node key
PIN_KEY = 1                # item data: the pin name of a pin item


def _text(parent, text, x, y, color=TEXT, bold=False, size=8, right=False):
    item = QGraphicsSimpleTextItem(text, parent)
    font = QFont()
    font.setPointSize(size)
    font.setBold(bold)
    item.setFont(font)
    item.setBrush(QColor(color))
    w = item.boundingRect().width()
    item.setPos(x - w if right else x, y)
    return item


def _width(text, bold=False, size=8):
    """The width of a label as _text draws it."""
    item = QGraphicsSimpleTextItem(text)
    font = QFont()
    font.setPointSize(size)
    font.setBold(bold)
    item.setFont(font)
    return item.boundingRect().width()


def _pen(color, width=1.5, style=Qt.SolidLine):
    pen = QPen(QColor(color), width, style)
    pen.setCosmetic(True)
    return pen


class Node:
    """A drawn box: a cell, a port, a stub or a "+N more" box. pins: {name:
    (direction, net, QPointF on the scene, item)}."""

    def __init__(self, key, col, item, height):
        self.key, self.col, self.item, self.height = key, col, item, height
        self.pins = {}


class NetlistSchematic(QGraphicsView):
    def __init__(self, session, parent=None, on_select=None, on_message=None):
        super().__init__(parent)
        self.session = session
        self.on_select = on_select or (lambda handles: None)
        self.on_message = on_message or (lambda text: None)
        self.setScene(QGraphicsScene(self))
        self.setBackgroundBrush(QColor(BG))
        self.setRenderHint(QPainter.Antialiasing)
        self.setDragMode(QGraphicsView.ScrollHandDrag)
        self.setTransformationAnchor(QGraphicsView.AnchorUnderMouse)
        self.root = None
        self.steps = []             # what was opened: ("pin", key, pin), ("more", key)
        self._press = None
        self.fanin_stages = 1       # the last number of stages Trace fan-in was given
        self.fanout_stages = 1      # and Trace fan-out
        self._clear()

    # -- state -----------------------------------------------------------------------
    def _clear(self):
        self.scene().clear()
        self.nodes = {}             # key -> Node
        self.bottom = {}            # column -> next free y
        self.edges = set()          # (driver key, pin, load key, pin)
        self.opened = set()         # (key, pin) already traced
        self.more = {}              # key of a "+N more" box -> (net, [ends left], col, from)
        self.labels = set()         # nets whose name is drawn
        self.lanes = {}             # (column, net) -> the x of its vertical wire

    @property
    def db(self):
        return self.session.db

    def open(self, inst):
        """Draw the instance with one stage each side (view_schematic)."""
        self.root, self.steps = inst, []
        self._redraw()
        self.fit()

    def reload(self):
        """Draw again from the database, replaying what was opened; steps
        whose node is gone are dropped."""
        if self.root is None:
            return
        if self.db.inst_row(self.root) is None:
            self._clear()
            self.root = None
            self.on_message("view_schematic: the instance of the Netlist tab is gone")
            return
        self._redraw()

    def _redraw(self):
        self._clear()
        root = self._add_cell(self.root, 0, 0.0)
        for pin in list(root.pins):
            self._trace(root.key, pin)
        kept = []
        for step in self.steps:
            if step[0] == "pin" and step[1] in self.nodes and step[2] in self.nodes[step[1]].pins:
                self._trace(step[1], step[2])
                kept.append(step)
            elif step[0] == "more" and step[1] in self.more:
                self._more(step[1])
                kept.append(step)
        self.steps = kept
        rect = self.scene().itemsBoundingRect()
        self.scene().setSceneRect(rect.adjusted(-400, -400, 400, 400))

    # -- nodes -----------------------------------------------------------------------
    def _place(self, col, near, height):
        y = max(self.bottom.get(col, near), near)
        self.bottom[col] = y + height + GAP
        return y

    def _add_cell(self, inst, col, near):
        key = f"inst:{inst}"
        if key in self.nodes:
            return self.nodes[key]
        c = netlist_view.cell(self.db, inst)
        rows = max(len(c.inputs), len(c.outputs), 1)
        height = HEAD + rows * PIN_GAP
        width = max(CELL_W, _width(inst, bold=True) + 10, _width(c.ref, size=7) + 10)
        y = self._place(col, near, height)
        x = col * COL_W
        box = QGraphicsRectItem(QRectF(0, 0, width, height))
        box.setPos(x, y)
        box.setBrush(QBrush(QColor(CELL)))
        box.setPen(_pen(CELL_EDGE, 2 if col == 0 and inst == self.root else 1.2))
        box.setData(KEY, key)
        box.setToolTip(f"{inst}\n{c.ref}\nclick: select it in the layout")
        box.setZValue(2)
        self.scene().addItem(box)
        _text(box, inst, 4, 3, bold=True)
        _text(box, c.ref, 4, 16, color=DIM, size=7)
        node = Node(key, col, box, height)
        for side, pins in (("in", c.inputs), ("out", c.outputs)):
            top = HEAD + (rows - len(pins)) * PIN_GAP / 2
            for k, p in enumerate(pins):
                py = top + k * PIN_GAP + PIN_GAP / 2
                px = 0.0 if side == "in" else width
                self._pin(node, p.name, side, p.net, px, py)
                _text(box, p.name, px + (PIN if side == "in" else -PIN), py - 7,
                      right=side == "out")
        self.nodes[key] = node
        return node

    def _pin(self, node, name, direction, net, px, py):
        """A pin square on node at (px, py) of its box."""
        bad = net is None
        item = QGraphicsRectItem(QRectF(px - PIN / 2, py - PIN / 2, PIN, PIN), node.item)
        item.setBrush(QBrush(QColor(BAD if bad else OK)))
        item.setPen(_pen(BAD if bad else OK, 1))
        item.setData(KEY, node.key)
        item.setData(PIN_KEY, name)
        item.setZValue(3)
        trace = "its net's driver" if direction == "in" else "its net's loads"
        item.setToolTip(f"{name}: " + (f"net {net}\ndouble-click: open {trace}" if net
                                       else "on no net"))
        at = node.item.pos() + QPointF(px, py)
        node.pins[name] = (direction, net, at, item)

    def _add_port(self, port, direction, col, near):
        """An input port (drives a net: its pin on the right) or an output
        port (a load: its pin on the left), drawn as a flag."""
        key = f"port:{port}"
        if key in self.nodes:
            return self.nodes[key]
        from core import netlist
        net = netlist.port_net(self.db, port)
        h = 26.0
        w = max(120.0, _width(port) + 24)
        y = self._place(col, near, h)
        x = col * COL_W + (CELL_W - w if direction == "in" else 0)
        tip = 14.0
        if direction == "in":                 # points right, at its net
            pts = [(0, 0), (w - tip, 0), (w, h / 2), (w - tip, h), (0, h)]
        else:
            pts = [(tip, 0), (w, 0), (w, h), (tip, h), (0, h / 2)]
        item = QGraphicsPolygonItem(QPolygonF([QPointF(a, b) for a, b in pts]))
        item.setPos(x, y)
        item.setBrush(QBrush(QColor(CELL)))
        item.setPen(_pen(PORT, 1.5))
        item.setData(KEY, key)
        item.setToolTip(f"port {port} ({'input' if direction == 'in' else 'output'})")
        item.setZValue(2)
        self.scene().addItem(item)
        _text(item, port, tip + 2 if direction == "out" else 4, 6, color=PORT)
        node = Node(key, col, item, h)
        self._pin(node, port, "out" if direction == "in" else "in", net,
                  w if direction == "in" else 0.0, h / 2)
        self.nodes[key] = node
        return node

    def _add_stub(self, stub, col, near, net):
        key = stub
        if key in self.nodes:
            return self.nodes[key]
        h = 20.0
        w = max(140.0, _width(stub.replace("stub:", "stub ")) + 16)
        y = self._place(col, near, h)
        item = QGraphicsRectItem(QRectF(0, 0, w, h))
        item.setPos(col * COL_W, y)
        item.setBrush(QBrush(QColor(CELL)))
        item.setPen(_pen(STUB, 2.5))
        item.setData(KEY, key)
        item.setToolTip(f"{stub} (a stub: the end of the leaf's net)")
        item.setZValue(2)
        self.scene().addItem(item)
        _text(item, stub.replace("stub:", "stub "), 8, 3, color=STUB)
        node = Node(key, col, item, h)
        self._pin(node, "tap", "in", net, 0.0, h / 2)
        self.nodes[key] = node
        return node

    # -- tracing ---------------------------------------------------------------------
    def expand(self, key, pin):
        """Double-click on a pin: open the next stage from it, kept in steps."""
        node = self.nodes.get(key)
        if node is None or pin not in node.pins:
            return
        if (key, pin) in self.opened:
            self.on_message(f"{key}/{pin}: already open")
            return
        if node.pins[pin][1] is None:
            self.on_message(f"{key}/{pin} is on no net: nothing to trace")
            return
        self._trace(key, pin)
        self.steps.append(("pin", key, pin))
        rect = self.scene().itemsBoundingRect()
        self.scene().setSceneRect(rect.adjusted(-400, -400, 400, 400))

    def _trace(self, key, pin):
        node = self.nodes[key]
        direction, name, at, _ = node.pins[pin]
        self.opened.add((key, pin))
        node.pins[pin][3].setPen(_pen(OPENED, 1.5))     # traced: a white edge
        if name is None:
            return
        n = netlist_view.net(self.db, name)
        bad = n.problem is not None
        if direction == "in":                 # its driver(s), a column to the left
            for d in n.drivers:
                other = self._end_node(d, node.col - 1, at.y())
                self._wire(other, d.pin, node, pin, n, bad)
            if not n.drivers:
                self._dangling(node, pin, n)
            return
        ends = [("end", e) for e in n.loads] + [("stub", s) for s in n.stubs]
        self._loads(node, pin, n, ends, node.col + 1, at.y())

    def _loads(self, node, pin, n, ends, col, near):
        bad = n.problem is not None
        for kind, e in ends[:BATCH]:
            if kind == "stub":
                other = self._add_stub(e, col, near, n.name)
                self._wire(node, pin, other, "tap", n, bad)
            else:
                other = self._end_node(e, col, near)
                self._wire(node, pin, other, e.pin, n, bad)
        rest = ends[BATCH:]
        if rest:
            key = f"more:{n.name}:{node.key}"
            h = 24.0
            y = self._place(col, near, h)
            item = QGraphicsRectItem(QRectF(0, 0, CELL_W, h))
            item.setPos(col * COL_W, y)
            item.setBrush(QBrush(QColor(CELL)))
            item.setPen(_pen(DIM, 1, Qt.DashLine))
            item.setData(KEY, key)
            item.setToolTip(f"{len(rest)} more load(s) of {n.name}\ndouble-click: draw "
                            f"the next {min(BATCH, len(rest))}")
            item.setZValue(2)
            self.scene().addItem(item)
            _text(item, f"+{len(rest)} more", 8, 4, color=DIM)
            more = Node(key, col, item, h)
            self._pin(more, "more", "in", n.name, 0.0, h / 2)
            self.nodes[key] = more
            self._wire(node, pin, more, "more", n, bad)
            self.more[key] = (n, rest, col, node.key, pin)

    def _more(self, key):
        """Draw the next batch of a "+N more" box, in its place."""
        n, rest, col, src, pin = self.more.pop(key)
        node = self.nodes.pop(key)
        self.scene().removeItem(node.item)
        self.edges = {e for e in self.edges if e[2] != key}
        for item in [i for i in self.scene().items() if i.data(KEY) == f"wire:{key}"]:
            self.scene().removeItem(item)
        self._loads(self.nodes[src], pin, n, rest, col, node.item.pos().y())

    def _end_node(self, end, col, near):
        if end.kind == "port":
            return self._add_port(end.pin, end.direction, col, near)
        return self._add_cell(end.inst, col, near)

    def _wire(self, a, apin, b, bpin, n, bad):
        """The wire of net n from a's pin (the driver) to b's (a load)."""
        edge = (a.key, apin, b.key, bpin)
        if edge in self.edges:
            return
        self.edges.add(edge)
        p, q = a.pins[apin][2], b.pins[bpin][2]
        path = QPainterPath(p)
        if q.x() > p.x() + PIN:               # left to right: a dog-leg, on the net's lane
            mid = self._lane(a.col, n.name, p.x(), q.x())
            path.lineTo(mid, p.y())
            path.lineTo(mid, q.y())
        else:                                 # back to a cell on the left: round it
            out = p.x() + 30
            back = q.x() - 30
            low = max(p.y(), q.y()) + 40
            path.lineTo(out, p.y())
            path.lineTo(out, low)
            path.lineTo(back, low)
            path.lineTo(back, q.y())
        path.lineTo(q)
        item = QGraphicsPathItem(path)
        item.setPen(_pen(BAD if bad else OK, 1.5))
        item.setData(KEY, f"wire:{b.key}")
        item.setToolTip(self._net_tip(n))
        item.setZValue(1)
        self.scene().addItem(item)
        if n.name not in self.labels:
            self.labels.add(n.name)
            label = _text(None, n.name + (f"  ({n.problem})" if bad else ""), p.x() + 10,
                          p.y() - 15, color=BAD if bad else "#9fdcaa", size=7)
            label.setToolTip(item.toolTip())
            label.setZValue(4)
            self.scene().addItem(label)

    def _lane(self, col, name, x1, x2):
        """The x of the vertical wire of net name in the gap right of column
        col: one lane per net, so two nets never share a vertical."""
        if (col, name) not in self.lanes:
            k = sum(1 for c, _ in self.lanes if c == col)
            room = max(x2 - x1 - 30, LANE)
            self.lanes[col, name] = x1 + 15 + (k * LANE) % room
        return self.lanes[col, name]

    def _dangling(self, node, pin, n):
        """An input net with no driver: a red stub wire to the left."""
        at = node.pins[pin][2]
        path = QPainterPath(at)
        path.lineTo(at.x() - 60, at.y())
        item = QGraphicsPathItem(path)
        item.setPen(_pen(BAD, 1.5, Qt.DashLine))
        item.setToolTip(self._net_tip(n))
        self.scene().addItem(item)
        label = _text(None, f"{n.name} (no driver)", 0, 0, color=BAD, size=7)
        label.setPos(at.x() - 70 - label.boundingRect().width(), at.y() - 7)
        self.scene().addItem(label)

    @staticmethod
    def _net_tip(n):
        drivers = ", ".join(d.text for d in n.drivers) or "none"
        tip = f"net {n.name}\ndriver: {drivers}\nloads: {n.fanout}"
        return tip + (f"\nproblem: {n.problem}" if n.problem else "")

    # -- fan-in ----------------------------------------------------------------------
    def _fanin_pins(self, key, pin=None):
        """[(key, pin)] to trace back from: the input pin given, else every
        input pin of the node (an input port has none)."""
        node = self.nodes.get(key)
        if node is None:
            return []
        if pin is not None and node.pins.get(pin, ("out",))[0] == "in":
            return [(key, pin)]
        return [(key, p) for p, (d, *_rest) in node.pins.items() if d == "in"]

    def trace_fanin(self, key, pin=None, stages=1):
        """Open stages stages back from a node's input pin (or all its input
        pins): each stage draws the drivers of the nets reached, then goes on
        from their inputs. Stops early at ports, undriven nets and loops.
        Returns the number of stages traced."""
        stages = max(1, int(stages))
        frontier, seen, done = self._fanin_pins(key, pin), set(), 0
        for _ in range(stages):
            frontier = [f for f in frontier if f not in seen]
            if not frontier:
                break
            seen.update(frontier)
            nxt = []
            for k, p in frontier:
                if (k, p) not in self.opened:
                    self._trace(k, p)
                    self.steps.append(("pin", k, p))
                net = self.nodes[k].pins[p][1]
                if net is None:
                    continue
                for d in netlist_view.net(self.db, net).drivers:
                    dk = f"inst:{d.inst}" if d.kind == "pin" else f"port:{d.pin}"
                    nxt += self._fanin_pins(dk)
            done += 1
            frontier = list(dict.fromkeys(nxt))
        rect = self.scene().itemsBoundingRect()
        self.scene().setSceneRect(rect.adjusted(-400, -400, 400, 400))
        where = f"{key}/{pin}" if pin else key
        end = "" if done == stages else \
            " (no driver further back: a port, an undriven net or a loop)"
        self.on_message(f"fan-in of {where}: {done} of {stages} stage(s) traced{end}")
        return done

    # -- fan-out ---------------------------------------------------------------------
    def _fanout_pins(self, key, pin=None):
        """[(key, pin)] to trace forward from: the output pin given, else every
        output pin of the node (an output port and a stub have none)."""
        node = self.nodes.get(key)
        if node is None or key.startswith(("more:", "stub:")):
            return []
        if pin is not None and node.pins.get(pin, ("in",))[0] == "out":
            return [(key, pin)]
        return [(key, p) for p, (d, *_rest) in node.pins.items() if d == "out"]

    def trace_fanout(self, key, pin=None, stages=1):
        """Open stages stages forward from a node's output pin (or all its
        output pins): each stage draws the loads of the nets reached, then
        goes on from their outputs. Stops early at ports, stubs, nets with no
        load and loops; loads still in a "+N more" box are not followed.
        Returns the number of stages traced."""
        stages = max(1, int(stages))
        frontier, seen, done = self._fanout_pins(key, pin), set(), 0
        for _ in range(stages):
            frontier = [f for f in frontier if f not in seen]
            if not frontier:
                break
            seen.update(frontier)
            nxt = []
            for k, p in frontier:
                if (k, p) not in self.opened:
                    self._trace(k, p)
                    self.steps.append(("pin", k, p))
                net = self.nodes[k].pins[p][1]
                if net is None:
                    continue
                for e in netlist_view.net(self.db, net).loads:
                    if e.kind == "pin":
                        nxt += self._fanout_pins(f"inst:{e.inst}")
            done += 1
            frontier = list(dict.fromkeys(nxt))
        rect = self.scene().itemsBoundingRect()
        self.scene().setSceneRect(rect.adjusted(-400, -400, 400, 400))
        where = f"{key}/{pin}" if pin else key
        end = "" if done == stages else \
            " (no load further on: a port, a stub, a net with no load or a loop)"
        self.on_message(f"fan-out of {where}: {done} of {stages} stage(s) traced{end}")
        return done

    def _stage_row(self, menu, label, tip, value, text):
        box = QWidget(menu)
        row = QHBoxLayout(box)
        row.setContentsMargins(8, 2, 8, 2)
        row.addWidget(QLabel(label, box))
        spin = QSpinBox(box)
        spin.setRange(1, 999)
        spin.setValue(value)
        spin.setToolTip(tip)
        row.addWidget(spin)
        button = QPushButton(text, box)
        row.addWidget(button)
        act = QWidgetAction(menu)
        act.setDefaultWidget(box)
        menu.addAction(act)
        return spin, button

    def context_menu(self, key, pin=None):
        """The right-click menu of a node (or its pin): Fan-in stages (a
        number, 1 by default, then the last one given) and Trace fan-in, when
        it has an input pin; Fan-out stages and Trace fan-out, when it has an
        output pin. None for no node or one with neither."""
        if key is None or key.startswith("more:"):
            return None
        fanin, fanout = self._fanin_pins(key, pin), self._fanout_pins(key, pin)
        if not fanin and not fanout:
            return None
        menu = QMenu(self)
        title = menu.addAction(f"{key}/{pin}" if pin else key)
        title.setEnabled(False)
        menu.addSeparator()
        menu.spin = menu.button = menu.out_spin = menu.out_button = None   # for the tests
        if fanin:
            spin, button = self._stage_row(menu, "Fan-in stages", "How many cells back to "
                                           "trace (1: the driver only)", self.fanin_stages,
                                           "Trace fan-in")

            def go_in():
                self.fanin_stages = spin.value()
                menu.close()
                self.trace_fanin(key, pin, spin.value())

            button.clicked.connect(go_in)
            spin.lineEdit().returnPressed.connect(go_in)
            menu.spin, menu.button = spin, button
        if fanout:
            out_spin, out_button = self._stage_row(
                menu, "Fan-out stages", "How many cells forward to trace (1: the loads "
                "only)", self.fanout_stages, "Trace fan-out")

            def go_out():
                self.fanout_stages = out_spin.value()
                menu.close()
                self.trace_fanout(key, pin, out_spin.value())

            out_button.clicked.connect(go_out)
            out_spin.lineEdit().returnPressed.connect(go_out)
            menu.out_spin, menu.out_button = out_spin, out_button
        return menu

    def contextMenuEvent(self, ev):
        key, pin = self._hit(ev.pos())
        menu = self.context_menu(key, pin)
        if menu is None:
            return
        first = menu.spin or menu.out_spin
        first.setFocus()
        first.selectAll()
        menu.exec(ev.globalPos())

    # -- view and mouse --------------------------------------------------------------
    def zoom(self, factor):
        """Zoom In / Zoom Out of the window (about the cursor when it is over
        the tab)."""
        self.scale(factor, factor)

    def zoom_selected(self):
        """Zoom to the selected instances drawn here; False when none is."""
        boxes = [self.nodes[h].item.sceneBoundingRect() for h in self.db.selection
                 if h in self.nodes]
        if not boxes:
            return False
        rect = boxes[0]
        for b in boxes[1:]:
            rect = rect.united(b)
        self.fitInView(rect.adjusted(-80, -80, 80, 80), Qt.KeepAspectRatio)
        return True

    def fit(self):
        rect = self.scene().itemsBoundingRect()
        if rect.isValid() and not rect.isEmpty():
            self.fitInView(rect.adjusted(-40, -40, 40, 40), Qt.KeepAspectRatio)

    def _hit(self, pos):
        """(node key, pin name or None) of the item at a view position."""
        for item in self.items(pos):
            key = item.data(KEY)
            if key is not None and not str(key).startswith("wire:"):
                return key, item.data(PIN_KEY)
        return None, None

    def mouseDoubleClickEvent(self, ev):
        key, pin = self._hit(ev.position().toPoint())
        if key is not None and key.startswith("more:") and key in self.more:
            self._more(key)
            self.steps.append(("more", key))
            return
        if key is not None and pin is not None:
            self.expand(key, pin)
            return
        super().mouseDoubleClickEvent(ev)

    def mousePressEvent(self, ev):
        self._press = ev.position()
        super().mousePressEvent(ev)

    def mouseReleaseEvent(self, ev):
        super().mouseReleaseEvent(ev)
        if self._press is None or ev.button() != Qt.LeftButton:
            return
        moved = (ev.position() - self._press).manhattanLength()
        self._press = None
        if moved > 4:                         # a drag pans the view
            return
        key, pin = self._hit(ev.position().toPoint())
        if key is not None and key.startswith("inst:") and pin is None:
            self.on_select([key])

    def wheelEvent(self, ev):
        factor = 1.25 if ev.angleDelta().y() > 0 else 0.8
        self.scale(factor, factor)

    def keyPressEvent(self, ev):
        if ev.key() == Qt.Key_F:
            self.fit()
            return
        super().keyPressEvent(ev)
