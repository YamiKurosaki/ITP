#include <stdio.h>
#include <stdlib.h>

int main() {
    float metros, centimetros;
    printf("Digite a medida em metros: ");
    scanf("%f", &metros);
    centimetros = metros * 100;
    printf("A medida em centimetros é: %.2f\n", centimetros);
    return 0;
}
// Programa simples para converter metros em centímetros
// Autor: Diogo Roger