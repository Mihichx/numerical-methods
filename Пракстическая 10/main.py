h = 0.2
x0 = 0
y0 = 1
n = 0
    
def y1(x, y):
    return x**2 + y
    
def f1(x0, y0, h, n):
    while x0 <= 6:
        n += 1
        temp = y1(x0, y0)
        x0 += h
        y0 += temp * h
        print(x0, y0)
    print(n)

def f2(x0, y0, h, n):
    while x0 <= 6:
        n += 1
        k1 = y1(x0, y0)
        y = y0 + h * k1
        x0 += h
        k2 = y1(x0, y)
        y0 = y0 + h * ((k1 + k2) / 2)
        print(x0, y0)
    print(n)

print("Метод Эйлера")
f1(x0, y0, h, n)
print("Уточнённый метод Эйлера")
f2(x0, y0, h, n)
