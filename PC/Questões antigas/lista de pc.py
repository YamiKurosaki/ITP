# Entrada
Quantidade_itens = int(input("Quantos itens serão analisados/calculados? "))

Total_compra = 0

# Listagem dos itens
for i in range(1, Quantidade_itens + 1):
    Valor_itens = float(input(f"Qual o valor do item {i}: "))
    Quantidade = int(input(f"Qual a quantidade do item {i}: "))
    # Cálculo parcial da compra
    Total_compra += Valor_itens * Quantidade

# Saída
print(f"O valor total da sua compra ficou em {Total_compra:.2f}")
