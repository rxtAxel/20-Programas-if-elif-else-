"""Conversion de calificaciones"""

calificacion = float(input("Introduce tu calificacion de 0 a 100: "))

if calificacion >= 90 and calificacion <= 100:
    letra = "A"
elif calificacion >= 80:
    letra = "B"
elif calificacion >= 70:
    letra = "C"
elif calificacion >= 60:
    letra = "D"
elif calificacion >= 0:
    letra = "F"
else: 
    letra = "Mala Calificacion"