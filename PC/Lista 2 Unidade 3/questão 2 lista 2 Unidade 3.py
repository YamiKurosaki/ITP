#Entrada#
def gerar_matriz(n):
    matriz = [[0]*n for _ in range(n)]
    
    for camada in range((n+1)//2):
        valor = camada + 1
        for i in range(camada, n - camada):
            for j in range(camada, n - camada):
                matriz[i][j] = valor
    return matriz

#Verificação/Saída
entradas = list(map(int, input("Qual o tamanho da matriz (finalize com 0): ").split()))

for n in entradas:
    if n == 0:
        break
    for i in range(n):
        linha = []
        for j in range(n):
            valor = abs(i - j) + 1
            linha.append(f"{valor:>3}")
        print(' '.join(linha))
    print()
