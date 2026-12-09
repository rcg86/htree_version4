"""history [-limit <n>]: the commands run before this one in the session,
numbered, oldest first; with -limit, the last n of them.

    history
    history -limit 10

The commands are those run at the top level, as log/htree.cmd keeps them:
each line (or multi-line script) typed at the prompt, each command the GUI
runs, and `source <file>` for the -init script (not the commands inside a
sourced file). The history is kept in the session, also with -no_log.
"""

from core.messages import HtreeError, info
from core.options import parse_options

NAME = "history"
SUMMARY = "Print the commands run before in this session (-limit n: the last n)"
# Options and their kind (value | flag), also used by <tab> completion.
OPTIONS = {"-limit": "value"}

USAGE = 1


def run(session, argv):
    opts, _ = parse_options(NAME, argv, OPTIONS)
    entries = list(enumerate(session.history, 1))
    if entries and _is_history(entries[-1][1]):       # this command itself
        entries.pop()
    if "-limit" in opts:
        try:
            limit = int(opts["-limit"])
        except ValueError:
            limit = 0
        if limit < 1:
            raise HtreeError(USAGE, f"{NAME}: -limit must be a whole number of commands "
                             f"above 0, got '{opts['-limit']}'")
        entries = entries[-limit:]
    if not entries:
        info(f"{NAME}: no command run before in this session", session.out)
        return None
    width = len(str(entries[-1][0]))
    for k, text in entries:
        lines = text.split("\n")
        info(f"{k:>{width}}  {lines[0]}", session.out)
        for line in lines[1:]:                         # a multi-line script, indented
            info(f"{'':>{width}}  {line}", session.out)
    return None


def _is_history(text):
    words = text.split()
    return bool(words) and words[0] == NAME and "\n" not in text.strip()
