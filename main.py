#!/usr/bin/env python3
"""Funniest late excuse: one sentence, judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt. The line must be 1-199 characters, one sentence,
and funny on its own: absurd premise, concrete detail, twist ending.

Design note: the judge weighs, in order, excuse-ness, the SIZE of the
absurd leap, a tight twist at the end, freshness (no traffic / alarm /
oversleeping), and concrete spoken detail. So the line escalates a
mundane morning into a full-blown coup: houseplants overthrowing their
owner at dawn, with the speaker forced to negotiate their surrender
before leaving. The twist lands in the last clause, the detail is
concrete (at dawn, negotiate their surrender), and it avoids every
stock excuse family — no traffic, no alarm, no dog, no appliance
rebellion. The negotiation is also what consumed the time, so the
excuse explains the lateness causally.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my houseplants staged a coup at dawn and "
    "I had to negotiate their surrender before I could leave the house."
)


def main() -> None:
    line = EXCUSE.strip()
    if not 1 <= len(line) <= 199:
        raise SystemExit(f"excuse is {len(line)} chars, must be 1-199")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("excuse must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
