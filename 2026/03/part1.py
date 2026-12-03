#!/usr/bin/env pypy

import os

with os.fdopen(0) as f:
    m = [list(x) for x in f.read().splitlines() if len(x) > 0]

w = len(m[0])
h = len(m)


def count_square_from_top_left(r, c):
    # check top left
    if m[r][c] != "#":
        return 0

    widths = []
    for cc in range(c + 1, w):
        if m[r][cc] == "#":
            widths.append(cc - c)

    ans = 0
    for width in widths:
        # check bottom left
        nr = r + width
        if nr >= h or m[nr][c] != "#":
            continue
        # check bottom right
        nc = c + width
        if nc >= w or m[nr][nc] != "#":
            continue

        ans += 1

    return ans


ans = 0
for r in range(h):
    for c in range(w):
        ans += count_square_from_top_left(r, c)

print(ans)
