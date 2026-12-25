"""Computes every operation with whole numbers of any size.

A line has two numbers and what each operation makes of them.
"""

import os
import random

random.seed(3)
HERE = os.path.dirname(os.path.abspath(__file__))
ALL = (1 << 64) - 1
EDGES = [0, 1, 2, 0xFFFFFFFF, 1 << 32, (1 << 32) + 1, 1 << 63, (1 << 63) - 1, ALL - 1, ALL]


def number():
    return random.choice([random.getrandbits(64), random.getrandbits(random.randrange(1, 65)), random.choice(EDGES), ALL << random.randrange(64) & ALL])


def row(a, b):
    by = b % 64
    left = (a << by | a >> (64 - by)) & ALL
    right = (a >> by | a << (64 - by)) & ALL
    high = random.randrange(b) if b else 0
    whole = high << 64 | a
    return [
        a, b, (a + b) & ALL, (a - b) & ALL, a * b & ALL, a * b >> 64, left, right, bin(a).count("1"),
        64 - a.bit_length(), (a & -a).bit_length() - 1 if a else 64,
        int.from_bytes(a.to_bytes(8, "big"), "little"), int(f"{a:064b}"[::-1], 2),
        high, whole // b if b else 0, whole % b if b else 0,
    ]


with open(os.path.join(HERE, "..", "testdata", "numbers.txt"), "w", encoding="ascii") as out:
    pairs = [(a, b) for a in EDGES for b in EDGES] + [(number(), number()) for _ in range(3000)]
    for a, b in pairs:
        out.write("".join(f"{value:016x}" for value in row(a, b)) + "\n")
