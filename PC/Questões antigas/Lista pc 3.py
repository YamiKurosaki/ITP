#Entrada#
Números= []

print("Digite 10 números:")

# Coleta de dados#
for i in range(10):
    numero = float(input())
    Números.append(numero)

#Calculos#
Média = sum(Números) / len(Números)
print(f"A média é: {Média:.1f}")

Acima_media = [num for num in Números if num > Média]

#Saída#
print("Os números acima da média são:")
for num in Acima_media:
    print(num)