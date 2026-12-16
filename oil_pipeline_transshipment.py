"""
Oil Pipeline Network Transshipment Model (Problem 5-43)

Models minimum-cost flow of oil (in gallons) across a directed pipeline
network of pumping and receiving stations with node supplies/demands,
flow-conservation constraints, and costs proportional to pipeline distances.
"""

import numpy as np
from scipy.optimize import linprog

# Costs:
# x12, x17, x37, x34, x72, x75, x62, x65, x54
c = [20, 3, 9, 30, 40, 10, 8, 4, 2]

Aeq = [
    # x12 x17 x37 x34 x72 x75 x62 x65 x54

    [1, 1, 0, 0, 0, 0, 0, 0, 0],    # Node 1 supply
    [0, 0, 1, 1, 0, 0, 0, 0, 0],    # Node 3 supply

    [1, 0, 0, 0, 1, 0, 1, 0, 0],    # Node 2 demand
    [0, 0, 0, 1, 0, 0, 0, 0, 1],    # Node 4 demand

    [0, 1, 1, 0, -1, -1, 0, 0, 0],  # Node 7 balance
    [0, 0, 0, 0, 0, 1, 0, 1, -1],   # Node 5 balance
    [0, 0, 0, 0, 0, 0, 1, 1, 0]     # Node 6 balance
]

Beq = [
    50000,   # Node 1 supply
    60000,   # Node 3 supply
    90000,   # Node 2 demand
    20000,   # Node 4 demand
    0,       # Node 7 balance
    0,       # Node 5 balance
    0        # Node 6 balance
]

res = linprog(
    c,
    A_eq=Aeq,
    b_eq=Beq,
    method="highs"
)

if res.success:
    print("Optimization successful!")

    print(f"x12 = {res.x[0]:.0f}")
    print(f"x17 = {res.x[1]:.0f}")
    print(f"x37 = {res.x[2]:.0f}")
    print(f"x34 = {res.x[3]:.0f}")
    print(f"x72 = {res.x[4]:.0f}")
    print(f"x75 = {res.x[5]:.0f}")
    print(f"x62 = {res.x[6]:.0f}")
    print(f"x65 = {res.x[7]:.0f}")
    print(f"x54 = {res.x[8]:.0f}")

    print(f"\nMinimum transportation cost = {res.fun:.0f}")

else:
    print("Optimization failed:", res.message)
