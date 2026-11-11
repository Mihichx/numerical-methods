#include <stdio.h>
#include <math.h>

int main(void) {
    double B = 5.42;
    double x = 0.85;

    double y = B * pow(x, 3) * cos(x);
    printf("y = %.14f\n", y);

    double hB = 0.01 / 2;
    double pB = (hB / fabs(B)) * 100;
    printf("hB = %.4f and pB = %.4f%%\n", hB, pB);

    double hx = 0.01 / 2;
    double px = hx / fabs(x);
    double px3 = 3 * px;
    px = px * 100;
    px3 = px3 * 100;
    printf("px = %.4f%%, px^3 = %.4f%%, hx = %.4f\n", px, px3, hx);

    double p_cos = fabs(x * tan(x)) * px;
    double py = pB + px3 + p_cos;
    double hy = (py / 100) * y;
    printf("p_cos = %.4f%%, py = %.4f%%, hy = %.4f\n", p_cos, py, hy);

    printf("y = %.4f +- %.4f\n", y, hy);

    return 0;
}
