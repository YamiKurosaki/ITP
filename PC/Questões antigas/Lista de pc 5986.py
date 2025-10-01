#Entrada#
# Lista dos meses#
Meses = [
    "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
    "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"
]

Numero = int(input("Qual o número do mês? "))

#Saída#
if 1 <= Numero <= 12:
    print(f"O mês é {Meses[Numero - 1]}")
else:
    print(f"Erro: não existe mês de número {Numero}! Por favor, digite um número entre 1 e 12.")
