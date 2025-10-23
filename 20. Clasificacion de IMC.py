"""Clasificacion de IMC"""

peso = float(input("Introduce tu peso en kg:"))
altura = float(input("Introduce tu altura en metros:"))

imc = peso / (altura ** 2)

print("Su IMC es:", round(imc, 2))

if imc < 18.5:
    print("Bajo peso")
elif imc >= 25:
    print("Peso normal")   
elif imc >= 30:
    print("Sobrepeso")
else:
    print("Obesidad")
