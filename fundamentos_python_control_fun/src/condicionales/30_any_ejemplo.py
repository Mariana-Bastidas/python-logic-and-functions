# Ejemplo de la función any() con cortocircuito
# Se detiene al encontrar el primer valor verdadero
numeros = [0, 0, 1, 0]

if any(numeros):
    print("Al menos un número es no cero.")