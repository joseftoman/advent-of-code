#!/usr/bin/env python

from collections import Counter
import sys

waypoints = 'roygbv'
instructions = dict(Counter(next(sys.stdin).rstrip()))
pos = 0
distance = 0


while instructions:
    if waypoints[pos] in instructions:
        distance += len(waypoints) * instructions.pop(waypoints[pos])

    for shift in range(1, 6):
        next_pos = (pos - shift) % len(waypoints)
        letter = waypoints[next_pos]

        if letter in instructions:
            distance += -shift + len(waypoints)
            instructions[letter] -= 1
            pos = next_pos
            break

print(distance)
