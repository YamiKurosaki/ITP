#Inicio
entrada = int(input("Digite a quantidade de jogadores: "))
total_Saques = total_Bloqueios = total_Ataques = 0
total_Saques_1 = total_Bloqueios_1 = total_Ataques_1 = 0

for i in range(entrada):
    dados = input(f"Digite os dados do jogador {i+1}: ").split()
    Saques = int(dados[1])
    Bloqueios = int(dados[2])
    Ataques = int(dados[3])
    Saques_1 = int(dados[4])
    Bloqueios_1 = int(dados[5])
    Ataques_1 = int(dados[6])

    total_Saques += Saques
    total_Bloqueios += Bloqueios
    total_Ataques += Ataques
    total_Saques_1 += Saques_1
    total_Bloqueios_1 += Bloqueios_1
    total_Ataques_1 += Ataques_1

percentual_S = (total_Saques_1 / total_Saques) * 100 if total_Saques > 0 else 0
percentual_B = (total_Bloqueios_1 / total_Bloqueios) * 100 if total_Bloqueios > 0 else 0
percentual_A = (total_Ataques_1 / total_Ataques) * 100 if total_Ataques > 0 else 0
#Saída#
print("As estatísticas dos jogadores são:")
print(f"Pontos de Saque: {percentual_S:.2f}%.") 
print(f"Pontos de Bloqueio: {percentual_B:.2f}%.") 
print(f"Pontos de Ataque: {percentual_A:.2f}%.")