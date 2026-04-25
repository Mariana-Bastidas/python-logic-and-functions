# Devolver listas y diccionarios generados
def crear_lista_pares(maximo):
    return [num for num in range(2, maximo + 1, 2)]

def crear_diccionario_cuadrados(numeros):
    return {num: num ** 2 for num in numeros}

print(crear_lista_pares(10))
print(crear_diccionario_cuadrados([1, 2, 3]))