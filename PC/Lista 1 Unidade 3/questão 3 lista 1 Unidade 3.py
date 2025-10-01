#Entrada#
entrada = input().split()
temperatura = float(entrada[0])
medição = entrada[1].upper()

#Cálculos
if medição == "C":
    celsius = temperatura
    fahrenheit = (temperatura*1.8) + 32
    Kelvin = temperatura + 273
elif medição == "F":
    celsius = (temperatura - 32) /1.8
    fahrenheit = temperatura
    Kelvin = (temperatura - 32)*5/9 + 273
elif medição == "K":
    celsius = temperatura - 273
    fahrenheit = (temperatura - 273)*1.8 + 32
    Kelvin = temperatura
else:
    print("Escala Errada!")
    exit()
# Saída
print(f"Temperatura em Celsius: {celsius:.2f} °C; Temperatura em Fahrenheit: {fahrenheit:.2f} °F ;Temperatura em Kelvin: {Kelvin:.2f} K")