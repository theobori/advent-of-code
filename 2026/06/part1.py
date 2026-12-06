#!/usr/bin/env pypy

import os

from collections import defaultdict, deque

with os.fdopen(0) as f:
    lines = [line for line in f.read().splitlines() if len(line) > 0]

g = defaultdict(set)
for line in lines:
    l, r = line.split("-")
    neighbors = r.split(",")

    for neighbor in neighbors:
        g[l].add(neighbor)
        g[neighbor].add(l)


def distances_sum(node):
    q = deque([(node, 0)])
    seen = {node}
    ans = 0

    while q:
        node, depth = q.popleft()

        ans += depth

        for neighbor in g[node]:
            if neighbor not in seen:
                seen.add(neighbor)
                q.append((neighbor, depth + 1))

    return ans


ans = ""
best = float("inf")

for node in g.keys():
    s = distances_sum(node)
    if s < best:
        ans = node
        best = s

print(ans)
