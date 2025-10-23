"""Clasificacion de Angulos"""

angulo = float(input("Introduce el grado del angulo: "))

if angulo < 90:
    print("el angulo es agudo")
elif angulo == 90:
    print("el angulo es recto")
elif angulo > 90 and angulo < 180:
    print("el angulo es obtuso")
elif angulo == 180:
    print("el angulo es llano")
else:
    print("No es un angulo")