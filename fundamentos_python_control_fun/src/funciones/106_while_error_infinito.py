# EJEMPLO DE CUIDADO: Bucle infinito (comentado para evitar que se bloquee tu PC)
# contador = 1
# while contador <= 5:
#     print(contador)
#     # Error: Olvidamos incrementar el contador, la condición siempre será True

# Versión corregida:
contador = 1
while contador <= 5:
    print(f"Contador corregido: {contador}")
    contador += 1