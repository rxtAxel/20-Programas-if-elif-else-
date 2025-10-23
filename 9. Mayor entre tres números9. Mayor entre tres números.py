"""Mayor de tres"""

numero1 = float(input("Introduce el primer numero: "))
numero2 = float(input("introduce el segundo numero: "))
numero3 = float(input("introduce el tercer numero: "))

if numero1 >= numero2 and numero1 >= numero3:
    print("El primer numero es mayor")
elif numero2 >= numero1 and numero2 >= numero3:
    print("el segundo numero es mayor0")
else:
    print("el tercer numero es el mayor")