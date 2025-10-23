"""Numero Mayor entre dos"""

numero1 = float(input("Introduce el primer numero: "))
numero2 = float(input("introduce el segundo numero: "))

if numero1 > numero2:
    print("el primer numero es mayor que el segundo")
elif numero2 > numero1:
    print("el segundo numero es mayor que el primero")
else:
    print("Ambos numeros son iguales.")