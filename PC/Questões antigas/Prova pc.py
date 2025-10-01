#Entrada
Idade = float(input("Qual a sua idade?"))

#Saída
if Idade <=15:
    print("Não tem idade para votar e não tem idade para dirigir")
elif 16 <= Idade < 18:
    print("Tem idade para votar, mas não para dirigir")
elif Idade >= 18:
    print("Tem idade para votar e idade para dirigir")