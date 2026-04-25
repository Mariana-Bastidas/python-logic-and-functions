# Ejemplo de la función all() con cortocircuito
# Se detiene al encontrar el primer valor falso
condiciones = [True, True, False, True]

if all(condiciones):
    print("Todas las condiciones son verdaderas.")
else:
    print("Al menos una condición es falsa.")