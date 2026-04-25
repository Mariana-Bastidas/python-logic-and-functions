# Filtrar elementos usando una condición en la comprensión
pares = [x for x in range(10) if x % 2 == 0]
print(pares)  # [0, 2, 4, 6, 8]