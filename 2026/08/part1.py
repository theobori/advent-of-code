#!/usr/bin/env python

import os

with os.fdopen(0) as f:
    lines = [line for line in f.read().splitlines() if len(line) > 0]

assert len(lines) == 3

s = lines[0].replace("Seed: ", "")
start_index = int(lines[1].replace("Password start: ", ""))
length = int(lines[2].replace("Password length: ", ""))

size = 1
i = 0
while len(s) <= start_index:
    s += s[i:i+size][::-1]
    i += 1
    size += 1

ans = s[start_index-1:start_index-1+length]
print(ans)
