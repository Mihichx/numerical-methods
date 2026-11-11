import math

def f(x):
    return pow(x, 3) + 2 * x - 1

def f1(x):
    return 3 * pow(x, 2) + 2

def f11(x):
    return 6 * x 

def form27(a, b_fix):
    return a - (f(a) / (f(b_fix) - f(a))) * (b_fix - a)

def form28(a, b_fix):
    return b_fix - (f(b_fix) / (f(b_fix) - f(a))) * (b_fix - a)

def form29(a):
    return a - f(a) / f1(a)

def form210(b):
    return b - f(b) / f1(b)

a = 0
b = 1
b_fix = 1
e = 0.001
n = 0

while True:
    if (f1(a) > 0 and f11(a) > 0) or (f1(b) > 0 and f11(b) > 0):
        a = form27(a, b)
        b = form210(b)
        print(f"{a} до {b}")

    elif (f1(a) < 0 and f11(a) < 0) or (f1(b) < 0 and f11(b) < 0):
        a = form27(a, b)
        b = form210(b)
        print(f"{a} до {b}")

    elif (f1(a) > 0 and f11(a) < 0) or (f1(b) > 0 and f11(b) < 0):
        a = form28(a, b)
        b = form29(a)
        print(f"{a} до {b}")

    elif (f1(a) < 0 and f11(a) > 0) or (f1(b) < 0 and f11(b) > 0):
        a = form28(a, b)
        b = form29(a)
        print(f"{a} до {b}")

    print(abs(f(round(a, 3))))
    print((a + b) / 2)
    print(n, "\n")
    n += 1

    if abs(b - a) < e:
        break
