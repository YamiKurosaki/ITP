#Entrada#
def eh_par(numero):
    return 0 if numero % 2 == 0 else 1

quantidade = int(input("Quantos números quer analisar? "))
soma = 0
for i in range(1, quantidade + 1):
    numero = int(input(f"Digite o número {i}: "))
    if eh_par(numero) == 0:
        soma += numero
#Saída#
print(f"A soma dos números pares é: {soma}")