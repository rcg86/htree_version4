NAME
    history - print the commands run before in this session

SYNOPSIS
    history [-limit <n>]

DESCRIPTION
    Prints the commands run before this one in the session, numbered
    from 1, oldest first. With -limit, only the last n of them.

    The commands are those run at the top level, as log/htree.cmd keeps
    them: each command (or multi-line script) typed at the prompt, each
    command the GUI runs (a menu, a drag, the terminal), and
    `source <file>` for the -init script. The commands inside a sourced
    file are not listed one by one. A multi-line script is one entry; its
    other lines are indented under it. The history command being run is
    not listed; earlier history commands are.

    The history is kept in the session (it starts empty with each run of
    the tool) and also with -no_log. log/htree.cmd keeps the same
    commands in a file.

OPTIONS
    -limit <n>
        Print only the last n commands (n a whole number above 0).
        Default: every command.
    -help
        Print the definition, usage, options and an example of the command.

RETURN VALUE
    Nothing; the commands are printed.

EXAMPLES
    htree> read_db test.db
    htree> route_net -net sp_L1_inv1_Y -rule r
    htree> check_drc -signal
    htree> history
    1  read_db test.db
    2  route_net -net sp_L1_inv1_Y -rule r
    3  check_drc -signal
    htree> history -limit 2
    3  check_drc -signal
    4  history

ERRORS
    HT4-001  -limit is not a whole number above 0

SEE ALSO
    source, help
