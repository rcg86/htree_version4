"""history [-limit n]: the commands run before in the session."""

import io

import pytest
import tkinter

from core.htree_builder import Session


@pytest.fixture
def s():
    return Session(out=io.StringIO())


def run(s, text):
    """Run text as the prompt or the GUI does: kept, then evaluated."""
    s.log_command(text)
    s.eval(text)
    return out_of(s)


def out_of(s):
    text = s.out.getvalue()
    s.out.seek(0)
    s.out.truncate()
    return text


def test_empty(s):
    assert "history: no command run before in this session" in run(s, "history")


def test_all_numbered_without_itself(s):
    run(s, "set a 1")
    run(s, "set b 2\nset c 3")                 # a multi-line script: one entry
    run(s, "puts hello")
    assert run(s, "history").splitlines() == \
        ["1  set a 1", "2  set b 2", "   set c 3", "3  puts hello"]
    # the earlier history is listed by the next one
    assert run(s, "history").splitlines()[-1] == "4  history"


def test_limit(s):
    for k in range(12):
        run(s, f"set v{k} {k}")
    got = run(s, "history -limit 10").splitlines()
    assert len(got) == 10
    assert got[0] == " 3  set v2 2" and got[-1] == "12  set v11 11"
    assert run(s, "history -limit 100").splitlines()[0] == " 1  set v0 0"


@pytest.mark.parametrize("bad", ["0", "-3", "ten", "2.5"])
def test_bad_limit(s, bad):
    s.log_command(f"history -limit {bad}")
    with pytest.raises(tkinter.TclError) as exc:
        s.eval(f"history -limit {bad}")
    assert "HT4-001" in str(exc.value) and "-limit must be a whole number" in str(exc.value)


def test_kept_without_a_log(s):
    assert s.log is None
    s.log_command("set a 1")
    s.log_command("   ")                       # blank: not kept
    assert s.history == ["set a 1"]
