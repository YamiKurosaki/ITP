#Entrada
Coordenadas =input("Qual as coordenadas (a1,b1,a2,b2,Pa,Pb)?").split()
a1, b1, a2, b2, Pa, Pb = map(int,Coordenadas)
#Verificação de Pontos
amin = min(a1, a2)
amax = max(a1, a2)
bmin = min(b1, b2)
bmax = max(b1, b2)
#Cálculos/Saída
if amin <= Pa <= amax and bmin <= Pb <= bmax:
    print("Dentro!!")
else:
    print("Fora!!")