# Las variables internas no existen fuera de la función
def calcular_descuento(precio, porcentaje=10):
    descuento = precio * (porcentaje / 100)
    precio_final = precio - descuento
    return precio_final

print(f"Precio final: {calcular_descuento(100)}")
# print(descuento)  # Esto daría error (NameError)