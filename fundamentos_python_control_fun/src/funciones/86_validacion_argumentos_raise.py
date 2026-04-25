# Validación manual de tipos y valores
def calcular_descuento(precio, porcentaje):
    if not isinstance(precio, (int, float)) or precio < 0:
        raise ValueError("El precio debe ser un número positivo")
    if not isinstance(porcentaje, (int, float)) or not (0 <= porcentaje <= 100):
        raise ValueError("El porcentaje debe ser un número entre 0 y 100")
    return precio - (precio * porcentaje / 100)

try:
    print(calcular_descuento(100, 15))
    # calcular_descuento(-50, 10) # Lanzaría error
except ValueError as e:
    print(f"Error: {e}")