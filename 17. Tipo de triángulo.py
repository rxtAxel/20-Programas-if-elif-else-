"""Tipo de Triangulo"""

lado1 = float(input("Introduce la longitud: "))
lado2 = float(input("Introduce la longitud: "))
lado3 = float(input("Introduce la longitud: "))

if (lado1 + lado2 > lado3) and (lado1 + lado3 > lado2) and (lado2 + lado3 > lado1):

    if lado1 == lado2 == lado3:
        print("Triangulo Equilátero")
    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("Triangulo Isósceles")
    else:
        print("Triangulo Escaleno")
else:
    print("Las Longitudes no forman un triangulo")
    