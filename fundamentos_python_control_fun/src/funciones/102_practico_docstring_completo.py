# El ejemplo final del sistema de precios con toda la documentación
def calcular_precio_final(precio_base, descuento=0, impuesto=0.21):
    """
    Calcula el precio final aplicando descuento e impuesto.
    Args:
        precio_base (float): Precio original.
        descuento (float): 0-100.
        impuesto (float): 0-1.
    Returns:
        float: Precio final.
    """
    if precio_base < 0 or descuento < 0 or impuesto < 0:
        raise ValueError("Los valores no pueden ser negativos")
    precio_con_descuento = precio_base * (1 - descuento/100)
    return precio_con_descuento * (1 + impuesto)

print(calcular_precio_final(100, 10, 0.16))