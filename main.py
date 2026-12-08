"""Carry the diary line from entry.txt to /output/entry.txt.

The line itself is the entry; this script only moves it, unchanged.
"""

import pathlib
import sys


def source_path():
    return pathlib.Path(__file__).resolve().parent / "entry.txt"


def destination_path():
    return pathlib.Path("/output/entry.txt")


def main():
    payload = source_path().read_bytes()
    target = destination_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        print("diary line did not survive the copy", file=sys.stderr)
        return 1
    print("diary line written: %d bytes" % len(payload))
    return 0


if __name__ == "__main__":
    sys.exit(main())
