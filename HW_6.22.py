import numpy as np
from scipy.optimize import linprog

# Shortest Path Problem
#
# Variables
# x12 x13 x23 x24 x34 x25 x45 x56 x64 x47 x37 x76

# 1. Objective Function
# Minimize total distance

c = [5, 3, 1, 5, 7, 2, 3, 1, 1, 3, 12, 4]

# 2. Equality Constraints (Flow Balance)

Aeq = [

# x12 x13 x23 x24 x34 x25 x45 x56 x64 x47 x37 x76

# Node 1 (source)
[ 1,  1,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],

# Node 2
[-1,  0,  1,  1,  0,  1,  0,  0,  0,  0,  0,  0],

# Node 3
[ 0, -1, -1,  0,  1,  0,  0,  0,  0,  0,  1,  0],

# Node 4
[ 0,  0,  0, -1, -1,  0,  1,  0, -1,  1,  0,  0],

# Node 5
[ 0,  0,  0,  0,  0, -1, -1,  1,  0,  0,  0,  0],

# Node 6
[ 0,  0,  0,  0,  0,  0,  0, -1,  1,  0,  0, -1],

# Node 7 (sink)
[ 0,  0,  0,  0,  0,  0,  0,  0,  0, -1, -1,  1]

]

beq = [1, 0, 0, 0, 0, 0, -1]

# 3. Bounds
bounds = [(0, None)] * 12

# 4. Solve

res = linprog(
    c,
    A_eq=Aeq,
    b_eq=beq,
    bounds=bounds,
    method='highs'
)

# 5. Display Results

if res.success:

    print("Optimization successful!")

    print(f"x12 = {res.x[0]:.0f}")
    print(f"x13 = {res.x[1]:.0f}")
    print(f"x23 = {res.x[2]:.0f}")
    print(f"x24 = {res.x[3]:.0f}")
    print(f"x34 = {res.x[4]:.0f}")
    print(f"x25 = {res.x[5]:.0f}")
    print(f"x45 = {res.x[6]:.0f}")
    print(f"x56 = {res.x[7]:.0f}")
    print(f"x64 = {res.x[8]:.0f}")
    print(f"x47 = {res.x[9]:.0f}")
    print(f"x37 = {res.x[10]:.0f}")
    print(f"x76 = {res.x[11]:.0f}")

    print(f"\nShortest distance = {res.fun:.0f}")

else:
    print("Optimization failed:", res.message)