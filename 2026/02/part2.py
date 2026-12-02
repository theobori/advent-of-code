#!/usr/bin/env pypy

import os

from collections import Counter

with os.fdopen(0) as f:
    program = f.read().strip()

colors = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

counts = Counter(program)
best_program = ""
for color in "vbgyor":
    best_program += color * counts[color]

prev = colors["r"]
ans = 1
for color in best_program:
    curr = colors[color]
    if curr > prev:
        ans += curr - prev
    else:
        ans += 6 - (prev - curr)

    prev = curr

print(ans)
