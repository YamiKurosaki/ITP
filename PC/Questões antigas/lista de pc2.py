#Entrada#
largura_lote_1 = float(input("Qual é a largura do lote 1?"))
comprimento_lote_1 = float(input("Qual é o comprimento do lote 1?"))
largura_lote_2 = float(input("Qual é a largura do lote 2?"))
comprimento_lote_2 = float(input("Qual é o comprimento do lote 2?"))
largura_lote_3 = float(input("Qual é a largura do lote 3?"))
comprimento_lote_3 = float(input("Qual é o comprimento do lote 3?"))
largura_lote_4 = float(input("Qual é a largura do lote 4?"))
comprimento_lote_4 = float(input("Qual é o comprimento do lote 4?"))

#Cálculos#
Area_1 = largura_lote_1*comprimento_lote_1
Area_2 = largura_lote_2*comprimento_lote_2
Area_3 = largura_lote_3*comprimento_lote_3
Area_4 = largura_lote_4*comprimento_lote_4
Area_TOTAL = (Area_1)+ (Area_2)+ (Area_3) + (Area_4)

#Saída#
print (f"A área total do terreno é {Area_TOTAL:.2f}m2")