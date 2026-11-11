import math
import numpy as np
import matplotlib.pyplot as plt

x_vals = [0, 1, 2, 3]
y_vals = [5, 8, 17, 38]
target_x = float(input("Введите желанный x: "))


def newton_forward(x, y, x_find):
    n = len(x)
    h = x[1] - x[0]
    q = (x_find - x[0]) / h

    diff_table = [y.copy()]
    for level in range(1, n):
        prev_row = diff_table[level - 1]
        curr_row = [prev_row[i + 1] - prev_row[i] for i in range(len(prev_row) - 1)]
        diff_table.append(curr_row)

    result = diff_table[0][0]
    q_term = 1.0
    for k in range(1, n):
        q_term *= q - (k - 1)
        result += (q_term / math.factorial(k)) * diff_table[k][0]

    return result, diff_table


ans, table = newton_forward(x_vals, y_vals, target_x)

print("Конечные разности (верхняя диагональ):", [row[0] for row in table])
print(f"Значение функции при x = {target_x}: {ans}")

x_smooth = np.linspace(0, 3, 100)
y_smooth = [newton_forward(x_vals, y_vals, val)[0] for val in x_smooth]
plt.plot(x_smooth, y_smooth, label="Кривая Ньютона", color="blue")
plt.scatter(x_vals, y_vals, color="black", label="Исходные точки таблицы")
plt.scatter(
    [target_x],
    [ans],
    color="red",
    zorder=5,
    label=f"Найденная точка ({target_x}, {ans:.3f})",
)

plt.grid(True)
plt.legend()
plt.show()
