# OBJETIVO: Sumar los números del 1 al 10

# Versión A: Usando bucle WHILE
suma_while = 0
i = 1
while i <= 10:
    suma_while += i
    i += 1
print(f"Suma (usando while): {suma_while}")

# Versión B: Usando bucle FOR (Equivalente)
suma_for = 0
for i in range(1, 11):
    suma_for += i
print(f"Suma (usando for): {suma_for}")