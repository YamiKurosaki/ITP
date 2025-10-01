#Entrada#
Nome = input("Qual o seu nome?")
Nota_1_Unidade = float(input("Qual é a nota da primeira unidade?"))
Nota_2_Unidade = float(input("Qual é a nota da segunda unidade?"))
Nota_3_Unidade = float(input("Qual é a nota da terceira unidade?"))
Peso_1 = 2
Peso_2 = 3
Peso_3 = 4

#Cálculos#
Média = (Nota_1_Unidade*2 +Nota_2_Unidade*3+Nota_3_Unidade*4) / (Peso_1 + Peso_2 + Peso_3)

#Verificação/Saída#
if Média >=7:
    print(f"{Nome} está aprovado")
elif Média <3:
    print (f" {Nome} está reprovado")
else:
    print (f"{Nome} está em prova final")