#Entrada#
def Inverter_numero(numero):
    num_str = str(numero)
    if num_str[0] == "-":
        Inverso = "-" + num_str[:0:-1]
    else:
        Inverso = num_str[::-1]
    return int(Inverso)

#Verificação#
numero = int(input("Digite um número: "))

#Saída#
Inverso = Inverter_numero(numero)
print(f"O inverso de {numero} é: {Inverso}")