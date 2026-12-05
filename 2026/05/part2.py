#!/usr/bin/env python

import os

from collections import deque

with os.fdopen(0) as f:
    buttons = [button[1:-1] for button in f.read().strip().split()]

n = len(buttons)
funcs = [None] * n


def press_button(x, button):
    ans = None
    match button[0]:
        case "/":
            ans = x // int(button[1:])
        case "*":
            ans = x * int(button[1:])
        case "o":
            ans = int(oct(x)[2:])
        case "b":
            ans = x // 10
        case _:
            splitted_button = button.split("->")
            match len(splitted_button):
                case 1:
                    ans = int(str(x) + button)
                case 2:
                    a, b = splitted_button
                    ans = int(str(x).replace(a, b))
                case _:
                    raise ValueError("Invalid button")

    if len(str(ans)) > 4:
        return x

    return ans


A = set()
D = deque([0])
while D:
    curr = D.popleft()
    if curr in A:
        continue

    A.add(curr)

    for button in buttons:
        D.append(press_button(curr, button))

print(sum(A))
