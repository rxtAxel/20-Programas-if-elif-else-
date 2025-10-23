"""Calificar 3 numeros"""

numero1 = float(input("Introduce el primero:"))
numero2 = float(input("introduce el segundo numero: "))
numero3 = float(input("introduce el tercer numero: "))

if numero1 > 0 and numero2 > 0 and numero3 > 0:
    print("todos los numeros son positivos")
elif numero1 < 0 and numero2 < 0 and numero3 < 0:
    print("todos los numero son negativos")
elif numero1 == 0 or numero2 == 0 or numero3 == 0:
    print("Hay Un cero")
else:
    print("los numeros son mixtos")
    
    