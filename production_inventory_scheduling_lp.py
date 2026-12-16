"""
Multi-Period Production & Inventory Scheduling LP (Problem 2-52)

Models monthly production and inventory carryover for Products A and B over
June, July, and August to satisfy demand at minimum production and holding cost
subject to monthly production hour limits.
"""

import numpy as np
from scipy.optimize import linprog

c = [30, 30, 30, 28, 28, 28, 0.9, 0.9, 0.9, 0.75, 0.75, 0.75]

Aeq = [
    # A1 - I1 = 500
    [1, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0],

    # I1 + A2 - I2 = 5000
    [0, 1, 0, 0, 0, 0, 1, -1, 0, 0, 0, 0],

    # I2 + A3 - I3 = 750
    [0, 0, 1, 0, 0, 0, 0, 1, -1, 0, 0, 0],

    # B1 - I4 = 1000
    [0, 0, 0, 1, 0, 0, 0, 0, 0, -1, 0, 0],

    # I4 + B2 - I5 = 1200
    [0, 0, 0, 0, 1, 0, 0, 0, 0, 1, -1, 0],
    
    # I5 + B3 - I6 = 1200
    [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, -1],
]

Beq = [500, 5000, 750, 1000, 1200, 1200]


Aub = [

    [4 / 3, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],

    [0, 4 / 3, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],

    [0, 0, 4 / 3, 0, 0, 1, 0, 0, 0, 0, 0, 0],
]

Bub = [3000, 3500, 3000]

res = linprog(c, A_ub=Aub, b_ub=Bub, A_eq=Aeq, b_eq=Beq, method="highs")

if res.success:
    print("Optimization successful!")
    print(f"Optimal production for A (June, July, Aug): {res.x[0]:.1f}, {res.x[1]:.1f}, {res.x[2]:.1f}")
    print(f"Optimal production for B (June, July, Aug): {res.x[3]:.1f}, {res.x[4]:.1f}, {res.x[5]:.1f}")
    print(f"Ending inventory for A (June, July, Aug): {res.x[6]:.1f}, {res.x[7]:.1f}, {res.x[8]:.1f}")
    print(f"Ending inventory for B (June, July, Aug): {res.x[9]:.1f}, {res.x[10]:.1f}, {res.x[11]:.1f}")
    print(f"Minimum total cost: ${res.fun:.2f}")
else:
    print("Optimization failed:", res.message)
