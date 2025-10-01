#include <stdio.h>
#include <math.h>

int main() {
    float a, b, c, delta, raiz1, raiz2;

    printf("Digite a: ");
    scanf("%f", &a);
    printf("Digite b: ");
    scanf("%f", &b);
    printf("Digite c: ");
    scanf("%f", &c);

    delta = (b * b) - (4 * a * c);

    if (delta < 0) {
        printf("Não existem raízes reais.\n");
    }else if (delta == 0) {
        raiz1 =(-b + sqrt(delta)) / (2 * a);
        printf("Esta equação só tem uma raiz real: %f\n", raiz1);
    } else if (delta > 0) {
        raiz1 = (-b + sqrt(delta)) / (2 * a);
        raiz2 = (-b - sqrt(delta)) / (2 * a);
        printf("Esta equação tem duas raízes reais: %f %f\n", raiz1, raiz2);
    }

    return 0;
}