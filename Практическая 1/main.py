import math

B = 5.42
x = 0.85

y = B * math.pow(x, 3) * math.cos(x)
print(f"Первоначальный ответ: {y}\n")

hB = 0.01 / 2
pB = hB / abs(B)
pB = pB * 100
print(f"Результат абсолютная погрешность hB = {hB} и относительная погрешность pB = {pB}\n")

hx = 0.01 / 2
px = hx / abs(x)
px3 = 3 * px
px = px * 100
px3 = px3 * 100
print(f"Относительная погрешность px = {px}")
print(f"Относительная погрешность px^3 = {px3}")
print(f"Результат абсолютная погрешность hx = {hx}\n")

p_cos = abs(x * math.tan(x)) * px 
print(f"Относительная погрешность p_cos = {p_cos}")
py = pB + px3 + p_cos
print(f"Относительная погрешность py = {py}")
hy = (py / 100) * y
print(f"Абсолютная погрешность hy = {hy}\n")

print(f"Ответ y = {y:.3f} +- {hy:.3f}")
