"""Comparación de tres longitudes"""

lado1 = float(input("Introduce la primera longitud: "))
lado2 = float(input("Introduce la segunda longitud: "))
lado3 = float(input("Introduce la tercera longitud: "))

if (lado1 + lado2 > lado3) and (lado2 + lado3 > lado1 ) and (lado1 + lado3 > lado2):
    print("Estas Longitudes pueden formar un triangulo")
else:
    print("Estas logitudes no pueden formar un triangulo")
    