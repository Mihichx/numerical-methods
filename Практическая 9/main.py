def f(x):
    return 1 / (1 + x ** 2)

def df1(x):
    eps = 0.01
    return (f(x + eps) - f(x)) / eps

def df2(x):
    eps = 0.01
    return (df1(x + eps) - df1(x)) / eps

def df3(x):
    eps = 0.01
    return (df2(x + eps) - df2(x)) / eps

def df4(x):
    eps = 0.00001
    return (df3(x + eps) - df3(x)) / eps

n = 4
a = 0
b = 2
h = (b - a) / n
x = 0
y_list = []

while True:
    y_list.append(f(x))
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

steps = 1000
dx = (b - a) / steps
m1_list, m2_list, m4_list = [], [], []

for i in range(steps + 1):
    curr_x = a + i * dx
    m1_list.append(abs(df1(curr_x)))
    m2_list.append(abs(df2(curr_x)))
    m4_list.append(abs(df4(curr_x)))

M1 = max(m1_list)
M2 = max(m2_list)
M4 = max(m4_list)

R_rect = ((b - a)**2 / (2 * n)) * M1     
R_trap = ((b - a)**3 / (12 * n**2)) * M2    
R_sim  = ((b - a)**5 / (180 * n**4)) * M4    

print(f"Прямоугольники (M1 = {M1:.2f}):  Rn <= {R_rect:.5f}")
print(f"Трапеции       (M2 = {M2:.2f}):  Rn <= {R_trap:.5f}")
print(f"Симпсон        (M4 = {M4:.2f}): Rn <= {R_sim:.5f}")
