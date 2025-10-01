#Entrada
#Entrada#
gastos = []

print("Informe os gastos no dia (digite 0 para encerrar):")

while True:
    valor = float(input())
    if valor == 0:
        break
    if valor > 0:
        gastos.append(valor)

#Verificção/Saída
if not gastos:
    print("Você não teve gastos hoje.")
else:
    maior_gasto = max(gastos)
    print(f"O seu maior gasto hoje foi R${maior_gasto:.2f}")