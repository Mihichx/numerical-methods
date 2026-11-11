import math

def phi(x):
    return math.sqrt(2 / (x + 2))

middle = 0.5
eps = 0.0001

n = 0
x_current = middle

while True:
    n += 1
    x_next = phi(x_current)
    diff = abs(x_next - x_current)

    if diff <= eps:
        break

    x_current = x_next

print(f"Корень найден на {n}-м шаге с точностью {eps}: x ≈ {x_next:.4f}")
