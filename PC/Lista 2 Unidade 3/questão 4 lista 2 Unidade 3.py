#Entrada
Casos = int(input())
for _ in range(Casos):
    populacao_A, populacao_B, crescimento_A, crescimento_B = map(float, input().split())
    populacao_A = int(populacao_A)
    populacao_B = int(populacao_B)
    anos = 0
# Verificação
    while populacao_A <= populacao_B and anos <= 100:
        populacao_A += int(populacao_A * crescimento_A / 100)
        populacao_B += int(populacao_B * crescimento_B / 100)
        anos += 1

    if anos <= 100:
        print(f"{anos} anos.")
    else:
        print("Mais de 1 século!!.")
#Saída