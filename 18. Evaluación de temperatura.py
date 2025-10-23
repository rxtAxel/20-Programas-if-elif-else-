"""Evaluacion de Temperatura"""

Temperatura = float(input("Digite la temperatura grados celcius: "))

if Temperatura < 0:
    print("Hace mucho frio.")
elif Temperatura <= 10:
    print("Clima Templado.")
elif Temperatura <= 21:
    print("Clima Fresco.")
elif Temperatura <= 30:
    print("Clima Agradable.")
else:
    print("Hace Calor.")