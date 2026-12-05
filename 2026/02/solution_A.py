#!/usr/bin/env python

import sys

waypoints = {}
base = 0
for index, letter in enumerate('roygbv'):
    waypoints[letter] = index
    base = index

base += 1
color = 0
distance = 0

for letter in next(sys.stdin).rstrip():
    index = waypoints[letter]
    if index > color:
        distance += index - color
    else:
        distance += base + index - color
    color = index

print(distance)
