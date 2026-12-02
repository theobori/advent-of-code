#!/usr/bin/env pypy

import os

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

prev = colors["r"]
ans = 0
for color in program:
    curr = colors[color]
    if curr > prev:
        ans += curr - prev
    else:
        ans += 6 - (prev - curr)

    prev = curr

print(ans)
