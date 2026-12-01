n = 4
a = 0
b = 2
h = (b - a) / n
x = 0
y_list = []

while True:
    y_list.append(1 / (1 + x ** 2))
    if x == b:
        break
    x += h

y = tuple(y_list)

Il = h * (y[0] + y[1] + y[2] + y[3])
Ir =  h * (y[1] + y[2] + y[3] + y[4])
Ilr = (Il + Ir) / 2
Itrap = ((b - a) / (2 * n)) * (y[0] + 2 * y[1] + 2 * y[2] + 2 * y[3] + y[4])
Isim = ((b - a) / (3 * n)) * (y[0] + 4 * y[1] + 2 * y[2] + 4 * y[3] + y[4])
print(Il, Ir, Ilr, Itrap, Isim)
