# Siempre devuelve una lista (vacía en caso de error) para evitar fallos de tipo
def filtrar_positivos(numeros):
    if not isinstance(numeros, list):
        return []  # Lista vacía en lugar de None o Error

    return [num for num in numeros if num > 0]

print(filtrar_positivos([10, -5, 20]))
print(filtrar_positivos("no soy una lista")) # No rompe el programa