#Inicio
entrada = float(input("Qual o N??".strip()))
print("Digite os valores:")
lista = []
for _ in range(int(entrada)):
    valor = float(input())
    lista.append(valor)

OP = int(input("Qual a OP?"))
A = int(input("Qual o A?"))
B = int(input("Qual o B?"))

#Cálculos
Valor_A = lista[A-1]
Valor_B = lista[B-1]

if OP == 0:
    Resultado = Valor_A + Valor_B
    Operação = "+"
elif OP == 1:
    Resultado = Valor_A * Valor_B
    Operação = "*"
else:
    print("Operação inválida!!")
    exit()
# Saída
print(f"{Valor_A} {Operação} {Valor_B} = {Resultado}")