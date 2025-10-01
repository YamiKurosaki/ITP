#Entrada de casos#
print("Quantos casos você quer analisar?")
n = int(input())

for _ in range(n):
    x, y = map(int, input().split())
    
    #Verificação#
    if x % 2 == 0:
        x += 1
    
    soma = 0
    cont = 0
    atual = x
    
    while cont < y:
        soma += atual
        atual += 2
        cont += 1
#Saída#
    print(soma)