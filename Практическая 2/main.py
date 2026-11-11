def f(x):
    return pow(x, 5) + pow(x, 4) - 10

def met_b(a, b):
    return f(a) * f(b) < 0

a = 1
b = 2
e = pow(10, -6)
n = 0

while (b - a) / 2 > e:
    print(f"Шаг {n}: a = {a}, b = {b}") 
    print(f"f(a): {f(a)}")
    print(f"f(b): {f(x=b)}")

    c = (a + b) / 2
    if met_b(a, c):
        b = c
    else:
        a = c

    print(f"Погрешность: {(b - a) / 2 * pow(10, 6)}") 
    print(f"c = {c}\n") 
    n += 1
