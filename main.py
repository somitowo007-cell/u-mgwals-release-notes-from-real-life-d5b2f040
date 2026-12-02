#!/usr/bin/env python3
# Release Notes From Real Life: one changelog line, shipped as-is.
# The program checks the line against the 160-character gate and
# writes it to the output path. Same bytes on every run, no hotfix needed.

import os
import sys

CHANGELOG = "v34.0: Chair now ships with built-in wardrobe mode; the laundry pile is promoted from bug to feature."
LIMIT = 160


def gate_ok(line):
    return bool(line.strip()) and len(line) <= LIMIT and "\n" not in line and "\r" not in line


def write_out(line):
    destination = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    handle = open(destination, "w", encoding="utf-8", newline="")
    try:
        handle.write(line)
    finally:
        handle.close()


def entrypoint():
    if not gate_ok(CHANGELOG):
        sys.stderr.write("release note rejected by the gate\n")
        return 1
    write_out(CHANGELOG)
    return 0


if __name__ == "__main__":
    raise SystemExit(entrypoint())
