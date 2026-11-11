def lagrange_interpolation(x_pts, y_pts, x):
    n = len(x_pts)
    result = 0.0
    for i in range(n):
        term = y_pts[i]
        for j in range(n):
            if i != j:
                term *= (x - x_pts[j]) / (x_pts[i] - x_pts[j])
        result += term
    return result

x_data = [1.0, 2.0, 3.0]
y_data = [2.0, 5.0, 10.0]

points_to_find = [1.54, 2.5]

for x_val in points_to_find:
    y_val = lagrange_interpolation(x_data, y_data, x_val)
    print(f"При x = {x_val} значение y = {y_val}")
