#!/usr/bin/env python3
"""One-Line Tech Roast — a make.fun entry.

Prints a single original one-line roast of modern technology and
writes the same line, byte for byte, to /output/entry.txt (the
harness gate file), plus roast.txt and output.txt beside it.
Runs with no arguments, exits 0, and is fully deterministic: the
same line on every run, with no input, no network, and no randomness.
"""

import os

ROAST = "Autocorrect changed 'deploy' to 'destroy', and honestly, production couldn't tell the difference."


def main():
    line = ROAST + "\n"
    print(ROAST)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    for path in ("roast.txt", "output.txt"):
        with open(path, "w", encoding="utf-8") as f:
            f.write(line)


if __name__ == "__main__":
    main()
