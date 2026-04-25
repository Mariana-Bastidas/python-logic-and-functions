# Algoritmo de aproximación sucesiva para raíz cuadrada
def calcular_raiz_cuadrada(numero, precision=0.0001):
    aproximacion = numero / 2  # Valor inicial
    while abs(aproximacion**2 - numero) > precision:
        aproximacion = (aproximacion + numero/aproximacion) / 2
    return aproximacion

print(f"Raíz cuadrada de 25: {calcular_raiz_cuadrada(25):.6f}")
print(f"Raíz cuadrada de 7: {calcular_raiz_cuadrada(7):.6f}")