"""ECO: the form that puts an inverter on a routed net (right click on a wire
or a net > ECO...). No command of its own: Run runs create_inst, connect_pin,
legalize_placement, route_pin and route_net as if typed (each echoed in the
terminal), and cuts the net's wires at the inverter between route_pin and
route_net (core/eco_inverter.py).

  Net        the selected net
  Location   {x y}: typed, or Pick and click on the layout. The inverter goes
             on the route point nearest to it.
  Loads      the input pins on the net, in order along the route from the
             driver; those past the point are checked. The checked ones go
             onto the inverter's output. The first checked is the receiver.
  Rule from  driver or receiver: the route_pin spec (when Pin spec is
             'copy') and the route rule / shield of the inverter's net come
             from the driver (its net) or the receiver (the net it drives).
  Pin spec   copy (from Rule from), or a spec read with read_pin_spec.
  Ref cell   the receiver's and the driver's cells, or one typed.
  Name       <receiver>_eco_<n>, the first free n; can be changed.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QComboBox, QDockWidget, QFormLayout, QHBoxLayout, QLabel,
                               QLineEdit, QListWidget, QListWidgetItem, QPushButton,
                               QVBoxLayout, QWidget)

from core import eco_inverter as eco
from core.messages import HtreeError

COPY = "copy (from Rule from)"


def _num(v):
    return f"{v:.4f}".rstrip("0").rstrip(".")


class EcoForm(QDockWidget):
    def __init__(self, window):
        super().__init__("ECO: insert inverter", window)
        self.setObjectName("eco_form_panel")
        self.setFeatures(QDockWidget.DockWidgetMovable | QDockWidget.DockWidgetFloatable)
        self.win, self.session, self.canvas = window, window.session, window.canvas
        self.a = None                        # eco.analyse of the net and location
        self.auto_name = ""                  # the name filled in, until the user edits it
        self.listed_ref = None               # the ref cell picked from the list

        panel = QWidget()
        vbox = QVBoxLayout(panel)
        form = QFormLayout()
        self.net_edit = QLineEdit()
        self.net_edit.setPlaceholderText("net name")
        self.net_edit.editingFinished.connect(self.refresh)
        form.addRow("Net", self.net_edit)
        row = QHBoxLayout()
        self.loc_edit = QLineEdit()
        self.loc_edit.setPlaceholderText("x y")
        self.loc_edit.editingFinished.connect(self.refresh)
        self.pick_button = QPushButton("Pick")
        self.pick_button.setCheckable(True)
        self.pick_button.setFocusPolicy(Qt.NoFocus)
        self.pick_button.setToolTip("On: click on the layout to give the location")
        self.pick_button.toggled.connect(self.set_picking)
        row.addWidget(self.loc_edit, 1)
        row.addWidget(self.pick_button)
        form.addRow("Location", row)
        self.cut_label = QLabel("")
        self.cut_label.setStyleSheet("color: #888;")
        form.addRow("", self.cut_label)
        self.load_list = QListWidget()
        self.load_list.setToolTip("Checked: onto the inverter's output. Those past the "
                                  "point are checked; the first checked is the receiver.")
        self.load_list.itemChanged.connect(lambda _: self.update_receiver())
        form.addRow("Loads", self.load_list)
        self.rule_box = QComboBox()
        self.rule_box.addItems(["driver", "receiver"])
        self.rule_box.setToolTip("Where the pin spec (when copied) and the route rule and "
                                 "shields of the inverter's net come from")
        self.rule_box.currentTextChanged.connect(lambda _: self.update_note())
        form.addRow("Rule from", self.rule_box)
        self.spec_box = QComboBox()
        self.spec_box.currentTextChanged.connect(lambda _: self.update_note())
        form.addRow("Pin spec", self.spec_box)
        self.ref_box = QComboBox()
        self.ref_box.setEditable(True)
        self.ref_box.setToolTip("The receiver's and the driver's cell, or type another")
        form.addRow("Ref cell", self.ref_box)
        self.name_edit = QLineEdit()
        form.addRow("Name", self.name_edit)
        vbox.addLayout(form)
        buttons = QHBoxLayout()
        self.run_button = QPushButton("Run")
        self.run_button.clicked.connect(self.on_run)
        self.close_button = QPushButton("Close")
        self.close_button.clicked.connect(self.hide)
        buttons.addWidget(self.run_button)
        buttons.addWidget(self.close_button)
        vbox.addLayout(buttons)
        self.note_label = QLabel("")
        self.note_label.setWordWrap(True)
        self.note_label.setStyleSheet("color: #888;")
        vbox.addWidget(self.note_label)
        vbox.addStretch(1)
        self.setWidget(panel)

    # -- the form -------------------------------------------------------------------
    def open(self, net=None):
        if net:
            self.net_edit.setText(eco.net_name(net))
        db = self.session.db
        current = self.spec_box.currentText()
        self.spec_box.blockSignals(True)
        self.spec_box.clear()
        self.spec_box.addItems([COPY] + db.pin_spec_def_names())
        if current:
            self.spec_box.setCurrentText(current)
        self.spec_box.blockSignals(False)
        self.refresh()
        self.show()
        self.raise_()

    def hideEvent(self, ev):
        self.pick_button.setChecked(False)
        super().hideEvent(ev)

    def location(self):
        try:
            x, y = (float(v) for v in self.loc_edit.text().replace("{", " ")
                    .replace("}", " ").replace(",", " ").split())
            return x, y
        except ValueError:
            return None

    def refresh(self):
        """Work the point and the loads out again from the net and location."""
        self.a = None
        self.load_list.blockSignals(True)
        self.load_list.clear()
        self.load_list.blockSignals(False)
        self.cut_label.setText("")
        net, point = self.net_edit.text().strip(), self.location()
        if not net:
            return self.note("Give the net.", error=True)
        if point is None:
            return self.note("Give the location {x y}, or Pick it on the layout.")
        try:
            self.a = eco.analyse(self.session.db, net, point)
        except HtreeError as exc:
            return self.note(exc.formatted(), error=True)
        a = self.a
        self.cut_label.setText(f"on the route at {{{_num(a.cut[0])} {_num(a.cut[1])}}} "
                               f"({a.line.row['layer']})")
        self.load_list.blockSignals(True)
        for e in a.loads:
            item = QListWidgetItem(e.text)
            item.setFlags(item.flags() | Qt.ItemIsUserCheckable)
            item.setCheckState(Qt.Checked if e.text in a.past else Qt.Unchecked)
            self.load_list.addItem(item)
        self.load_list.blockSignals(False)
        self.update_receiver()

    def picked(self):
        return [self.load_list.item(i).text() for i in range(self.load_list.count())
                if self.load_list.item(i).checkState() == Qt.Checked]

    def receiver(self):
        got = self.picked()
        return got[0].partition("/")[0] if got else None

    def driver_inst(self):
        return self.a.driver.inst if self.a and self.a.driver.kind == "pin" else None

    def update_receiver(self):
        """The ref cells and the name follow the first checked load."""
        db = self.session.db
        refs = []
        for inst in (self.receiver(), self.driver_inst()):
            row = db.inst_row(inst) if inst else None
            if row is not None and row["ref_cell"] not in refs:
                refs.append(row["ref_cell"])
        typed = self.ref_box.currentText().strip()
        self.ref_box.blockSignals(True)
        self.ref_box.clear()
        self.ref_box.addItems(refs)
        if typed and typed not in refs and typed != self.listed_ref:
            self.ref_box.setCurrentText(typed)    # one the user typed: kept
        self.ref_box.blockSignals(False)
        self.listed_ref = self.ref_box.currentText() if self.ref_box.currentText() in refs \
            else None
        recv = self.receiver()
        if recv and self.ref_box.currentText() and \
                self.name_edit.text().strip() in ("", self.auto_name):
            from core.commands.write_def import cell_pin
            pin_out = cell_pin(db, self.ref_box.currentText(), "out") or "Y"
            self.auto_name = eco.free_name(db, recv, pin_out)
            self.name_edit.setText(self.auto_name)
        self.update_note()

    def spec_name(self):
        """The -spec_name for route_pin, or None (built-in spec)."""
        if self.spec_box.currentText() != COPY:
            return self.spec_box.currentText() or None
        inst = self.receiver() if self.rule_box.currentText() == "receiver" else \
            self.driver_inst()
        return eco.spec_of(self.session.db, inst)

    def update_note(self):
        if self.a is None:
            return
        if not self.picked():
            return self.note("Check at least one load.", error=True)
        spec = self.spec_name()
        self.note(f"route_pin spec: {spec or 'built-in (none to copy)'}; route rule of the "
                  f"inverter's net from the {self.rule_box.currentText()}.")

    def note(self, text, error=False):
        self.note_label.setText(text)
        self.note_label.setStyleSheet("color: #e57373;" if error else "color: #888;")
        if error:
            self.win.statusBar().showMessage(f"ECO: {text}", 8000)

    # -- Pick: the canvas's click tool ----------------------------------------------
    def set_picking(self, on):
        if on:
            self.win.manual_route.draw_button.setChecked(False)   # one click tool at a time
            self.win.act_ruler.setChecked(False)
            self.win.act_tool_select.setChecked(True)
            self.canvas.click_tool = self
            self.canvas.viewport().setCursor(Qt.CrossCursor)
            self.note("Click the location on the layout.")
        elif self.canvas.click_tool is self:
            self.canvas.click_tool = None
            self.canvas.viewport().unsetCursor()

    def click(self, p):
        if self.canvas.ruler["snap"]:
            p = self.canvas.snap(p) or p
        self.loc_edit.setText(f"{_num(p[0])} {_num(p[1])}")
        self.pick_button.setChecked(False)
        self.refresh()

    def move(self, p):
        pass

    def cancel(self):
        self.pick_button.setChecked(False)

    # -- Run --------------------------------------------------------------------------
    def on_run(self):
        self.refresh_keep_checks()
        if self.a is None:
            return
        picked, ref, name = self.picked(), self.ref_box.currentText().strip(), \
            self.name_edit.text().strip()
        if not picked:
            return self.note("Check at least one load.", error=True)
        if not ref or not name:
            return self.note("Give the ref cell and the name.", error=True)
        self.run(picked, ref, name, self.spec_name(), self.rule_box.currentText())

    def refresh_keep_checks(self):
        """refresh(), the user's checks kept (the db may have changed)."""
        checks = {self.load_list.item(i).text(): self.load_list.item(i).checkState()
                  for i in range(self.load_list.count())}
        name = self.name_edit.text()
        self.refresh()
        for i in range(self.load_list.count()):
            item = self.load_list.item(i)
            if item.text() in checks:
                item.setCheckState(checks[item.text()])
        self.name_edit.setText(name)

    def run(self, picked, ref, name, spec, rule_from):
        """The commands, the cut and route_net; stops at the first that fails.
        True when all ran."""
        db, a = self.session.db, self.a
        try:
            before, after, new_net = eco.commands(db, a, ref, name, picked, spec, rule_from)
        except HtreeError as exc:
            return self.note(exc.formatted(), error=True) or False
        if None in after:
            return self.note("no route rule known for the nets (create_route_rule)",
                             error=True) or False
        for cmd in before:
            ok, text = self.win.run_command(cmd)
            if not ok:
                return self.note(f"stopped: {cmd} failed (the steps before it are done)",
                                 error=True) or False
        out, self.session.out = self.session.out, __import__("io").StringIO()
        try:
            held = eco.cut(self.session, a, name, new_net, picked)
            ok = True
        except Exception as exc:              # noqa: BLE001  (said, then stop)
            held, ok = [], False
            self.session.out.write(f"ECO: the wire cut failed: {exc}\n")
        finally:
            text, self.session.out = self.session.out.getvalue(), out
        self.session.notify(f"# ECO wire cut (no command; core/eco_inverter.py)\n"
                            f"{text.rstrip()}")
        if not ok:
            return self.note("stopped: the wire cut failed", error=True) or False
        try:
            for cmd in after:
                ok, _ = self.win.run_command(cmd)
                if not ok:
                    break
        finally:
            eco.release(db, held)
            self.win.refresh()                # the pieces drawn free again
        self.note(f"Done: {name} on {a.net}, driving {new_net}." if ok else
                  "route_net failed: see the terminal", error=not ok)
        self.a = None
        return ok
