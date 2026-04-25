# Finalizar la función antes si se cumple una condición
def dividir_seguro(a, b):
    if b == 0:
        print("Error: División por cero")
        return None
    return a / b

print(dividir_seguro(10, 0))