"""16. Calculadora de descuentos
Solicita el precio de un producto y aplica descuentos según el monto:
○ Menos de $50: sin descuento
○ Entre $50 y $100: 5%
○ Más de $100: 10%
"""

precio = float(input("Ingresa el Precio del producto: $"))

if precio < 50:
    descuento = 0
elif precio <= 100:
    descuento = 0.05
else:
    descuento = 0.10
    
print(f"Descuento Aplicacdo: {descuento * 100}%")
print(F"Precio final: %{precio: .2f}")
