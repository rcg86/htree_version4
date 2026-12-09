"""connect_spine -to <port>: where the port's buffer goes (room from the
design boundary, so its pins reach a signal track inside it)."""

import pytest

from core.commands import connect_spine


class _Db:
    """The one query _room makes."""

    def __init__(self, row):
        self.conn = self
        self.row = row

    def execute(self, sql):
        assert "route_rule" in sql
        return self

    def fetchone(self):
        return self.row


def test_room_is_two_pitches_and_half_a_wire_of_the_widest_rule_layer():
    assert connect_spine._room(_Db((1.44, 0.72))) == pytest.approx(2 * 1.44 + 0.36)
    assert connect_spine._room(_Db((None, None))) == 0.0      # no route rule


def test_the_buffer_may_come_back_toward_the_stub_by_half_a_micron():
    assert connect_spine._backs(5) == [5, 4.5, 4.0, 3.5, 3.0, 2.5, 2.0, 1.5, 1.0, 0.5, 0.0]
    assert connect_spine._backs(0.2) == [0.2, 0.0]
