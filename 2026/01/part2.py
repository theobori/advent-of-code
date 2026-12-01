#!/usr/bin/env pypy

import os

from collections import Counter

with os.fdopen(0) as f:
    numbers = [int(x) for x in f.read().splitlines() if len(x) > 0]

c = [el for el, _ in Counter(numbers).most_common()][-3:]

ans = 1
for el in c:
    ans *= el

print(ans)
