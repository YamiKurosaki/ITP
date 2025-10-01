#Entrada
def obter_divisores(num):
    divisores = []
    for i in range(1, num + 1):
        if num % i == 0:
            divisores.append(i)
    return divisores

N = int(input("Qual o valor de N? "))
print("Digite os valores:")
numeros = [int(input()) for _ in range(N)]
#Saída#
print("\nA classificação é:")
for num in numeros:
    divisores = obter_divisores(num)
    if len(divisores) == 2:
        print(f"{num} é primo")
    else:
        print(f"{num} não é primo, os divisores são: {divisores}")