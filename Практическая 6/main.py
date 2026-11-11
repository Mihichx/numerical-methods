system = [[5, -1, 2, 8], [2, 6, -1, 11], [-1, 1, 7, 22]]

iter_matrix = [
    [
        (-system[0][1]) / system[0][0],
        (-system[0][2]) / system[0][0],
        (system[0][3]) / system[0][0],
    ],
    [
        (-system[1][0]) / system[1][1],
        (-system[1][2]) / system[1][1],
        (system[1][3]) / system[1][1],
    ],
    [
        (-system[2][0]) / system[2][2],
        (-system[2][1]) / system[2][2],
        (system[2][3]) / system[2][2],
    ],
]

if abs(system[0][0]) <= abs(system[0][1]) + abs(system[0][2]):
    raise ValueError("Условия не выполнены!")
if abs(system[1][1]) <= abs(system[1][0]) + abs(system[1][2]):
    raise ValueError("Условия не выполнены!")
if abs(system[2][2]) <= abs(system[2][0]) + abs(system[2][1]):
    raise ValueError("Условия не выполнены!")


def MPI(eps, x0, y0, z0):
    steps = 0
    while True:
        steps += 1

        x1 = iter_matrix[0][0] * y0 + iter_matrix[0][1] * z0 + iter_matrix[0][2]
        y1 = iter_matrix[1][0] * x0 + iter_matrix[1][1] * z0 + iter_matrix[1][2]
        z1 = iter_matrix[2][0] * x0 + iter_matrix[2][1] * y0 + iter_matrix[2][2]

        if max(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0)) < eps:
            return [x1, y1, z1], steps

        x0, y0, z0 = x1, y1, z1


def Seidel(eps, x0, y0, z0):
    steps = 0
    while True:
        steps += 1

        x1 = iter_matrix[0][0] * y0 + iter_matrix[0][1] * z0 + iter_matrix[0][2]
        y1 = iter_matrix[1][0] * x1 + iter_matrix[1][1] * z0 + iter_matrix[1][2]
        z1 = iter_matrix[2][0] * x1 + iter_matrix[2][1] * y1 + iter_matrix[2][2]

        if max(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0)) < eps:
            return [x1, y1, z1], steps

        x0, y0, z0 = x1, y1, z1


x0 = iter_matrix[0][2]
y0 = iter_matrix[1][2]
z0 = iter_matrix[2][2]
eps = 0.001
 
res_seidel = Seidel(eps, x0, y0, z0)

print(MPI(eps, x0, y0, z0))
print(res_seidel)

x, y, z = res_seidel[0]
for i, row in enumerate(system):
    left_side = row[0] * x + row[1] * y + row[2] * z
    right_side = row[3]
    print(f"Уравнение {i + 1}: {left_side:.4f} ≈ {right_side}")
