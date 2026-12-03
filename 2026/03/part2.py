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

    ans = 0
    # find all potential top right
    for rr in range(r, h):
        for cc in range(c + 1, w):
            if m[rr][cc] != "#":
                continue

            # find delta
            dr = rr - r
            dc = cc - c

            # check bottom left
            nr = r + dc
            nc = c - dr
            if nr >= h or nc < 0 or m[nr][nc] != "#":
                continue

            # check bottom right
            nr += dr
            nc += dc
            if nr >= h or nc >= w or m[nr][nc] != "#":
                continue

            ans += 1

    return ans


ans = 0
for r in range(h):
    for c in range(w):
        ans += count_square_from_top_left(r, c)

print(ans)
