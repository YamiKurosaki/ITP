#Entrada#
Num_alunos = int(input("Quantos alunos? "))
print("Digite os nomes dos alunos:")

#Verificação#
alunos = []
for _ in range(Num_alunos):
    nome = input()
    alunos.append(nome)

#Cálculos#
posicoes_pares = [i for i in range(1, Num_alunos+1) if i % 2 == 0]

#Lista 2
nova_lista = alunos.copy()

for i in range(len(posicoes_pares) // 2):
    
    pos1 = posicoes_pares[i] - 1
    pos2 = posicoes_pares[-i-1] - 1
    
    
    nova_lista[pos1], nova_lista[pos2] = nova_lista[pos2], nova_lista[pos1]

#Saída#
print("Nova lista:")
for aluno in nova_lista:
    print(aluno)