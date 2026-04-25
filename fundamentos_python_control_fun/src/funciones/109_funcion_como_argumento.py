def aplicar_operacion(funcion, numero):
    """Aplica una función recibida como argumento a un número."""
    return funcion(numero)

def doble(n):
    return n * 2

def cuadrado(n):
    return n ** 2

print(f"El doble de 5 es: {aplicar_operacion(doble, 5)}")
print(f"El cuadrado de 5 es: {aplicar_operacion(cuadrado, 5)}")