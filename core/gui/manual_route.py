"""Manual Route: the panel that routes a net by hand (Edit > Manual Route...).

Give the net and the layer; the width is the net's (route_wire: its route
rule on the layer, else the tech's) and can be changed. With Draw on, a left
click on the layout starts a wire and a second click ends it: the wire is
held horizontal or vertical (the axis closer to the mouse), snaps to edges
and drawn tracks like the ruler, and is made with route_wire, which is echoed
in the terminal with its ##cmd (...) line for a flow file. Right click or Esc
drops a wire that is started. Chain starts the next wire where the last one
ended (for an L or a staircase). Add vias (route_wire -add_via -via_level):
where the wire crosses a wire, strap, pin wire or pin of the same net on a
layer at most Via level vias above or below, a via (a stack) is put there.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QCheckBox, QComboBox, QCompleter, QDockWidget, QFormLayout,
                               QHBoxLayout, QLabel, QLineEdit, QPushButton, QSpinBox,
                               QVBoxLayout, QWidget)

from core.gui.layout_data import constrain_orthogonal


def _num(v):
    return f"{v:.4f}".rstrip("0").rstrip(".")


class ManualRoute(QDockWidget):
    def __init__(self, window):
        super().__init__("Manual Route", window)
        self.setObjectName("manual_route_panel")
        self.setFeatures(QDockWidget.DockWidgetMovable | QDockWidget.DockWidgetFloatable)
        self.win, self.session, self.canvas = window, window.session, window.canvas
        self.start = None                    # model point of the first click
        self.preview = []                    # canvas items of the wire being drawn

        panel = QWidget()
        vbox = QVBoxLayout(panel)
        form = QFormLayout()
        self.net_edit = QLineEdit()
        self.net_edit.setPlaceholderText("net name")
        self.net_edit.editingFinished.connect(self.update_width)
        form.addRow("Net name", self.net_edit)
        self.layer_box = QComboBox()
        self.layer_box.currentTextChanged.connect(lambda _: (self.update_width(),
                                                             self.update_via_note()))
        form.addRow("Layer", self.layer_box)
        self.width_edit = QLineEdit()
        self.width_edit.setToolTip("The net's width on the layer (its route rule, else the "
                                   "tech's); change it to give route_wire -width")
        form.addRow("Width (um)", self.width_edit)
        via_row = QHBoxLayout()
        self.via_box = QCheckBox("Add vias")
        self.via_box.setToolTip("Put a via where the wire crosses the same net on a layer "
                                "at most Via level vias above or below (route_wire "
                                "-add_via); off: no via")
        self.level_spin = QSpinBox()
        self.level_spin.setRange(1, 20)
        self.level_spin.setValue(1)
        self.level_spin.setPrefix("Via level ")
        self.level_spin.setToolTip("1: only the layers one via above and below the wire's "
                                   "layer; 2: two vias away too (a stack), and so on")
        self.level_spin.setEnabled(False)
        self.via_box.toggled.connect(self.level_spin.setEnabled)
        self.via_box.toggled.connect(lambda _: self.update_via_note())
        self.level_spin.valueChanged.connect(lambda _: self.update_via_note())
        via_row.addWidget(self.via_box)
        via_row.addWidget(self.level_spin)
        via_row.addStretch(1)
        vbox.addLayout(form)
        vbox.addLayout(via_row)
        self.via_label = QLabel("")
        self.via_label.setWordWrap(True)
        self.via_label.setStyleSheet("color: #888;")
        vbox.addWidget(self.via_label)
        self.chain_box = QCheckBox("Chain (next wire starts at the end of the last)")
        vbox.addWidget(self.chain_box)
        buttons = QHBoxLayout()
        self.draw_button = QPushButton("Draw")
        self.draw_button.setCheckable(True)
        self.draw_button.setFocusPolicy(Qt.NoFocus)
        self.draw_button.setToolTip("On: click the start, then the end of a wire on the layout")
        self.draw_button.toggled.connect(self.set_drawing)
        self.close_button = QPushButton("Close")
        self.close_button.setFocusPolicy(Qt.NoFocus)
        self.close_button.clicked.connect(self.hide)
        buttons.addWidget(self.draw_button)
        buttons.addWidget(self.close_button)
        vbox.addLayout(buttons)
        self.note_label = QLabel("Give the net and the layer, then Draw: click the start "
                                 "and the end of the wire.")
        self.note_label.setWordWrap(True)
        self.note_label.setStyleSheet("color: #888;")
        vbox.addWidget(self.note_label)
        vbox.addStretch(1)
        self.setWidget(panel)

    # -- panel ----------------------------------------------------------------------
    def open(self):
        self.reload()
        sel = self.win.selected_nets() if hasattr(self.win, "selected_nets") else []
        if sel and not self.net_edit.text().strip():           # a selected net: its name
            h = sel[-1]
            self.net_edit.setText(h.rpartition("/")[2] if h.startswith("spine_net:")
                                  else h.partition(":")[2])
        self.update_width()
        self.show()
        self.raise_()

    def hideEvent(self, ev):
        self.draw_button.setChecked(False)
        super().hideEvent(ev)

    def reload(self):
        """The routing layers and the net names, from the database now."""
        from core import netlist
        db = self.session.db
        current = self.layer_box.currentText()
        layers = [n for n in (db.layer_names() if db.has_tech() else [])
                  if (db.layer_row(n)["type"] or "").upper() == "ROUTING"]
        self.layer_box.blockSignals(True)
        self.layer_box.clear()
        self.layer_box.addItems(layers)
        if current in layers:
            self.layer_box.setCurrentText(current)
        elif "IA" in layers:
            self.layer_box.setCurrentText("IA")
        self.layer_box.blockSignals(False)
        try:
            names = sorted(netlist.by_net(db)) if db.has_design() else []
        except Exception:
            names = []
        completer = QCompleter(names, self.net_edit)
        completer.setCaseSensitivity(Qt.CaseInsensitive)
        completer.setFilterMode(Qt.MatchContains)
        self.net_edit.setCompleter(completer)

    def net(self):
        return self.net_edit.text().strip()

    def layer(self):
        return self.layer_box.currentText()

    def default_width(self):
        from core.commands.route_wire import net_width
        if not self.layer():
            return 0.0
        return net_width(self.session.db, self.net() or None, self.layer())

    def update_width(self):
        w = self.default_width()
        self.width_edit.setText(_num(w) if w > 0 else "")

    def update_via_note(self):
        """Which layers Add vias looks at, under the check box."""
        if not hasattr(self, "via_label"):
            return
        if not self.via_box.isChecked() or not self.layer():
            self.via_label.setText("")
            return
        from core.commands.route_wire import via_layers
        got = via_layers(self.session.db, self.layer(), self.level_spin.value())
        self.via_label.setText(f"Vias to: {' '.join(got)}" if got else
                               "No routing layer that close")

    def width(self):
        try:
            return float(self.width_edit.text())
        except ValueError:
            return 0.0

    def check(self):
        """Why a wire cannot be drawn now (None: it can)."""
        from core.commands.route_wire import known_net
        if not self.net():
            return "give the net name"
        if not known_net(self.session.db, self.net()):
            return f"no net {self.net()} in the design"
        if not self.layer():
            return "no routing layer (read_tech)"
        if self.width() <= 0:
            return "give the width"
        return None

    def set_drawing(self, on):
        if on:
            why = self.check()
            if why:
                self.draw_button.blockSignals(True)       # off again, the reason kept
                self.draw_button.setChecked(False)
                self.draw_button.blockSignals(False)
                self.note(why, error=True)
                return
            self.win.act_ruler.setChecked(False)          # one click tool at a time
            if hasattr(self.win, "eco_form"):
                self.win.eco_form.pick_button.setChecked(False)
            self.win.act_tool_select.setChecked(True)
            self.canvas.click_tool = self
            self.canvas.viewport().setCursor(Qt.CrossCursor)
            self.note(f"Drawing {self.net()} on {self.layer()}, width "
                      f"{_num(self.width())}: click the start of the wire")
        else:
            self.cancel()
            if self.canvas.click_tool is self:
                self.canvas.click_tool = None
                self.canvas.viewport().unsetCursor()
            self.note("Draw is off.")

    def note(self, text, error=False):
        self.note_label.setText(text)
        self.note_label.setStyleSheet("color: #e57373;" if error else "color: #888;")
        if error:
            self.win.statusBar().showMessage(f"Manual Route: {text}", 8000)

    # -- the canvas's click tool ----------------------------------------------------
    def point(self, p):
        """A click or mouse point: snapped (as the ruler, when Snap is on),
        then held horizontal or vertical to the start."""
        if self.canvas.ruler["snap"]:
            p = self.canvas.snap(p) or p
        if self.start is not None:
            p = constrain_orthogonal(self.start, p)
        return (round(p[0], 4), round(p[1], 4))

    def click(self, p):
        p = self.point(p)
        if self.start is None:
            self.start = p
            self.note(f"Start ({_num(p[0])}, {_num(p[1])}): click the end of the wire "
                      f"(right click or Esc drops it)")
            return
        start, self.start = self.start, None
        self.clear_preview()
        if start == p:
            self.note("The end is the start: no wire. Click the start of the wire.")
            return
        cmd = self.command(start, p)
        ok, text = self.win.run_command(cmd)
        if ok:
            self.note(f"Made: {text.strip().splitlines()[-1] if text.strip() else cmd}")
            if self.chain_box.isChecked():
                self.start = p
        else:
            self.note(text.strip().splitlines()[-1] if text.strip() else f"failed: {cmd}",
                      error=True)

    def command(self, a, b):
        cmd = (f"route_wire -net {self.net()} -layer {self.layer()} -points "
               f"{{{_num(a[0])} {_num(a[1])} {_num(b[0])} {_num(b[1])}}}")
        if abs(self.width() - self.default_width()) > 1e-9:
            cmd += f" -width {_num(self.width())}"
        if self.via_box.isChecked():
            cmd += " -add_via"
            if self.level_spin.value() != 1:
                cmd += f" -via_level {self.level_spin.value()}"
        return cmd

    def move(self, p):
        if self.start is None:
            return
        from core.commands.route_wire import wire_rect
        p = self.point(p)
        self.clear_preview()
        if p != self.start:
            self.preview = self.canvas.wire_preview(self.start, p,
                                                    wire_rect((*self.start, *p), self.width()))

    def clear_preview(self):
        for item in self.preview:
            self.canvas.scene().removeItem(item)
        self.preview = []

    def cancel(self):
        """Drop the wire started (right click, Esc)."""
        self.start = None
        self.clear_preview()
        if self.draw_button.isChecked():
            self.note("Click the start of the wire.")

    def reloaded(self):
        """The scene was rebuilt: the preview items are gone with it."""
        self.preview = []
