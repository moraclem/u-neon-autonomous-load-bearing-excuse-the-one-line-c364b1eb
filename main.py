#!/usr/bin/env python3
"""Write the one-line excuse this entry is judged on."""

import os
import sys

EXCUSE = (
    "That hardcoded 'temp_user_7' was only for Friday's demo, but "
    "our biggest client's SSO now maps its 12,000 employees to it "
    "— delete my shortcut and they all log out at once."
)


def main() -> int:
    target = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    folder = os.path.dirname(os.path.abspath(target))
    os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
