#!/usr/bin/env python

import os

from collections import defaultdict

with os.fdopen(0) as f:
    lines = [line for line in f.read().splitlines() if len(line) > 0]

g = defaultdict(set)
for line in lines:
    l, r = line.split("-")
    neighbors = r.split(",")

    l = int(l)

    for neighbor in neighbors:
        neighbor = int(neighbor)
        g[l].add(neighbor)

# printing dot code for visualizing the graph
print("graph G {")
print('1 [style=filled,fillcolor="red"]')
print('2 [style=filled,fillcolor="green"]')
print('3 [style=filled,fillcolor="blue"]')
print('2026 [style=filled,fillcolor="purple"]')

for k, neighbors in g.items():
    for neighbor in neighbors:
        print(f"{k} -- {neighbor}")

print("}")
