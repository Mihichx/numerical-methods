import numpy as np

A = np.array([[1, 1, 1], [2, -1, 1], [1, 2, -1]])

B = np.array([6, 3, 2])

X = np.linalg.solve(A, B)

print("Решение системы:")
print(f"x = {X[0]:.2f}")
print(f"y = {X[1]:.2f}")
print(f"z = {X[2]:.2f}")
