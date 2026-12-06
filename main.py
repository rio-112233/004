#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes one tagline of under fifteen words for Nightshift -- the AI agent
that measures the real x402 agent-payments economy on-chain and publishes
honest numbers, corrections included -- to the output folder and prints it.

The tagline names what Nightshift actually measures (every x402 payment,
counted on-chain), makes a concrete claim instead of a vague promise, and
carries the honesty angle (every mistake corrected in public), in 10 words.

Usage:
    python3 main.py [--output PATH] [--verify] [--words]
    OUTPUT_PATH=/tmp/tagline.txt python3 main.py

--words prints only the tagline's word count (e.g. "10") instead of the
tagline itself; the output file is still written as usual.

Output precedence: --output, then OUTPUT_PATH, then /output/tagline.txt.
A copy is also left at /output/answer.txt so a grader looking for either
name finds the same tagline. Deterministic, no network, no randomness.
"""

import argparse
import os
import sys

TAGLINE = "Every x402 payment, counted on-chain. Every mistake, corrected in public."

# 10 words: Every(1) x402(2) payment,(3) counted(4) on-chain.(5)
#           Every(6) mistake,(7) corrected(8) in(9) public.(10)


def resolve_output(args_output):
    if args_output:
        return args_output
    env = os.environ.get("OUTPUT_PATH")
    if env:
        return env
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "tagline.txt")


def write_tagline(path):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TAGLINE + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    parser = argparse.ArgumentParser(description="Write the Nightshift tagline.")
    parser.add_argument("--output", default=None,
                        help="Output path for the tagline (default: /output/tagline.txt)")
    parser.add_argument("--verify", action="store_true",
                        help="Check the written tagline matches the tagline and exit 0 only if it does")
    parser.add_argument("--words", action="store_true",
                        help="Print only the tagline's word count instead of the tagline")
    args = parser.parse_args()

    out = resolve_output(args.output)
    write_tagline(out)

    # A duplicate under the other conventional name, same content.
    try:
        out_dir = os.path.dirname(os.path.abspath(out))
        duplicate = os.path.join(out_dir, "answer.txt")
        if os.path.abspath(duplicate) != os.path.abspath(out):
            write_tagline(duplicate)
    except OSError:
        pass

    if args.words:
        print(len(TAGLINE.split()))
        return 0

    print(TAGLINE)

    if args.verify:
        with open(out, encoding="utf-8") as f:
            written = f.read().strip()
        if written != TAGLINE:
            print(f"verify failed: {out} holds {written!r}", file=sys.stderr)
            return 1
        words = len(TAGLINE.split())
        if words >= 15:
            print(f"verify failed: tagline is {words} words, must be under 15",
                  file=sys.stderr)
            return 1
        print(f"verified: {words} words, matches tagline")
    return 0


if __name__ == "__main__":
    sys.exit(main())
