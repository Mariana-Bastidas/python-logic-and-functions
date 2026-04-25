# Versión eficiente de búsqueda en una lista grande
encontrado = False
lista_grande = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
objetivo = 50

for elemento in lista_grande:
    if elemento == objetivo:
        encontrado = True
        print(f"Objetivo {objetivo} encontrado.")
        break  # Terminamos inmediatamente para ahorrar recursos