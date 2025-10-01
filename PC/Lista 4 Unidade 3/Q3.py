#Entrada#
def validar_numero(n):
    return n > 0

def imprimir_padrao(n):
    for i in range(1, n + 1):
        linha = ' '.join([str(i)] * i)
        print(linha)
#Saída#
N = int(input("Digite o valor de N: "))
if validar_numero(N):
    imprimir_padrao(N)
else:
    print("Valor invalido!")