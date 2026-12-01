#!/usr/bin/env python3
"""One-line tech roast for make.fun.

Writes one original roast line to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR (the grader's /output), and prints it.
No arguments, no network, no clock, no randomness: same bytes every run.
"""
import os

ROAST = "Autocorrect changed 'deploy' to 'destroy', and honestly, production couldn't tell the difference."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ROAST + "\n")
    print(ROAST)

if __name__ == "__main__":
    main()
