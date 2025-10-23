"""Conversion de horas a turnos"""

hora = int(input("Ingrese la Hora (0-23): "))

if hora >= 0 and hora <= 5:
    print("Madrugada")
elif hora >= 6 and hora <= 11:
    print("Mañana")
elif hora >= 18 and hora <= 23:
    print("Noche")
else:
    print("Debe ser entre 0 y 23")