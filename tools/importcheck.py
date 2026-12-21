#!/usr/bin/env python3
"""Check that PE files import only from KERNEL32.dll (stdlib only).

The freestanding build links no CRT and adds no second DLL to a proxy that
maps before the game entry point; this check enforces that constraint.

Usage: tools/importcheck.py <pe> ...
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pe import PE


def main(argv):
    if len(argv) < 2:
        sys.stderr.write("usage: tools/importcheck.py <pe> ...\n")
        return 2
    failed = False
    for path in argv[1:]:
        try:
            names = sorted(PE(path).imports())
        except (OSError, ValueError) as exc:
            sys.stderr.write("%s: %s\n" % (path, exc))
            failed = True
            continue
        if {name.lower() for name in names} != {"kernel32.dll"}:
            sys.stderr.write(
                "%s: imports %s; want KERNEL32.dll only\n"
                % (path, ", ".join(names) if names else "(none)")
            )
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
