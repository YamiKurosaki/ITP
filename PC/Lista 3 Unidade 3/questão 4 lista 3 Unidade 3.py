#Entrada#
Alunos = int(input("Quantos nomes? "))

# Verificação/leitura da lista#
nomes = []
print("Digite os nomes dos alunos:")
for _ in range(Alunos):
    nome = input()
    nomes.append(nome)

#Reverso da lista 1#
nomes.reverse()

#Saída#
print("A lista inversa fica:", ' '.join(nomes))