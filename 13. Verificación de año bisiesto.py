"""Verificacion del Año Biciesto"""

año = int(input("Introduce Un Año: "))

if (año % 4 == 0 and año % 100 != 0) or (año % 400 == 0):
    print(f"El año {año} es bisiesto. ") 
else:
    print(f"El año {año} no es bisiesto.")
    