#Entrada
Quantidade_itens = int(input("Quantos itens serão analisados/calculados?"))

Total_compra = 0

#Listagem
for i in range(1, Quantidade_itens + 1):
    Valor_itens = float(input(f"Qual o valor do item {i}:"))
    Quantidade = int(input(f"Qual a quantidade do item {i}:"))
# valor da compra
    Total_compra += Valor_itens * Quantidade

#Saída
print(f"O valor total da sua compra ficou em R${Total_compra:.2f}") 