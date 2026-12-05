#!/usr/bin/env python

from collections import Counter
from functools import reduce
import sys

print(reduce(lambda x, y: x * y[0], Counter(int(_) for _ in sys.stdin).most_common()[:-4:-1], 1))
