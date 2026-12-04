#!/usr/bin/env pypy

import os

with os.fdopen(0) as f:
    barcodes = [x for x in f.read().splitlines() if len(x) > 0]


def solve(barcode):
    n = len(barcode)
    ans = float("inf")
    for r in range(1, n + 1):
        pattern = list(barcode[0:r])
        m = len(pattern)

        for i in range(n):
            pi = i % m
            if pattern[pi] == "?":
                if barcode[i] != "?":
                    pattern[pi] = barcode[i]

            if barcode[i] == "?":
                continue

            if barcode[i] != pattern[pi]:
                break
        else:
            ans = len(pattern)
            break

    return ans


ans = 0
for barcode in barcodes:
    ans += solve(barcode)

print(ans)
