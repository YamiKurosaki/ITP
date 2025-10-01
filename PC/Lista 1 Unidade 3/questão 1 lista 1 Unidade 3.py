#Entrada#
Valor_compra = float(input("Qual o valor da compra?"))
Forma_pagamento = input("Como gostaria de pagar à vista(V) ou à prazo (P)?").strip().upper()

#Verificação/Saída#
if Forma_pagamento == "V":
    Valor_final = Valor_compra*0.95 
    print(f"Valor que precisa pagar: R${Valor_final:.1f}")
elif Forma_pagamento == "P":
    Valor_final = Valor_compra*1.08 
    Parcela = Valor_final/3
    print(f"Valor que precisa pagar: R${Valor_final:.1f}")
    print(f"Parcela 1: R${Parcela:.1f}")
    print(f"Parcela 2: R${Parcela:.1f}")
    print(f"Parcela 3: R${Parcela:.1f}")
else:
    print("Opção Inválida. Digite 'V' para pagar à vista ou 'P' para pagar à prazo.")