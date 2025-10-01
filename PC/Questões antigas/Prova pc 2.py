#Entrada
Idade = float(input("Qual a sua idade??"))
Altura_centímetros = float(input("Qual a sua altura em centímetros?"))

#Saída
if Idade < 12 or Altura_centímetros <140:
    print("Não pode entrar na atração!")
elif Idade >= 12 or Altura_centímetros >= 140:
    print("Pode entrar na atração!")