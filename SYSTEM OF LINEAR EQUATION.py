from sympy import *

x, y, z = symbols("x, y, z")

A = Matrix([
    [1, 5, 3],
    [2, 4, 6],
    [1, 1, 1]
])

B = Matrix([
    [6],
    [-12],
    [3]
])

Solution = linsolve((A, B), [x, y, z])
print("Solution:", Solution)

if Solution == EmptySet:
    print("System is INCONSISTENT (No solution)")
elif Solution.free_symbols:
    print("System is CONSISTENT (Infinitely many solutions)")
else:
    print("System is CONSISTENT (Unique solution)")
