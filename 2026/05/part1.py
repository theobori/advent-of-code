#!/usr/bin/env python

import os

from collections import deque

with os.fdopen(0) as f:
    buttons = [button[1:-1] for button in f.read().strip().split()]

n = len(buttons)
funcs = [None] * n


def press_button(x, button):
    match button[0]:
        case "/":
            return x // int(button[1:])
        case "*":
            return x * int(button[1:])
        case "o":
            return int(oct(x)[2:])
        case "b":
            return x // 10
        case _:
            splitted_button = button.split("->")
            match len(splitted_button):
                case 1:
                    return int(str(x) + button)
                case 2:
                    a, b = splitted_button
                    return int(str(x).replace(a, b))
                case _:
                    raise ValueError("Invalid button")


A = set()
D = deque([(0, 3)])
while D:
    curr, depth = D.popleft()
    if curr in A:
        continue

    A.add(curr)

    if depth == 0:
        continue

    for button in buttons:
        D.append((press_button(curr, button), depth - 1))

print(sum(A))
