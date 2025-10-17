import os
import argparse
import pdb
import sys
import numpy
import random
import math

# print(random.randint(1,10) for i in range(1000))
# print(random.choice([1, 2, 3]))

# get inputs from user
a = float(input("a = "))
b = float(input("b = "))
c = float(input("c = "))
eq1 = -b + math.sqrt (b**2) - (4 * a * c) / 2 * a
eq2 = -b - math.sqrt (b**2) - (4 * a * c) / 2 * a

print(eq1)
print(eq2)