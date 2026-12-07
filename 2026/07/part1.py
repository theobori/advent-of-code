#!/usr/bin/env python

import os

with os.fdopen(0) as f:
    lines = [line for line in f.read().splitlines() if len(line) > 0]

g = {}

for line in lines:
    l, r = line.split(" is ")

    if "at" in r:
        r = r.replace("at ", "").split(",")
        g[l] = ("at", int(r[0]), int(r[1]))
    elif "from" in r:
        r = r.split(" from ")
        _from = r[1]
        a, b = list(map(int, r[0].split(",")))
        g[l] = ("from", _from, a, b)
    elif "between" in r:
        a, b = r.replace("between ", "").split(" and ")
        g[l] = ("between", a, b)


def e(node):
    r = g[node]

    match r[0]:
        case "at":
            return r[1], r[2]
        case "from":
            a1, b1 = e(r[1])
            a2, b2 = r[2], r[3]
            return a1 + a2, b1 + b2
        case "between":
            a1, b1 = e(r[1])
            a2, b2 = e(r[2])
            return (a1 + a2) / 2, (b1 + b2) / 2
        case _:
            raise ValueError()


a, b = e("SHOVEL")
print(f"{int(a)},{int(b)}")

# part2 could be done with z3
