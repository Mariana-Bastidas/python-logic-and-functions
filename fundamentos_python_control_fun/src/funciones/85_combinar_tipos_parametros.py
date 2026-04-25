# Mezcla de posicionales, predeterminados y por nombre
def calcular_pago(horas, tarifa=15, moneda="EUR"):
    total = horas * tarifa
    return f"{total} {moneda}"

print(calcular_pago(40))
print(pago3 := calcular_pago(30, moneda="USD"))