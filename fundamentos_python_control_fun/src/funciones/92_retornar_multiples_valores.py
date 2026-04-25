# Retorno de tuplas y desempaquetado
def estadisticas(numeros):
    return sum(numeros), sum(numeros)/len(numeros), min(numeros), max(numeros)

datos = [4, 8, 15, 16, 23, 42]
suma, media, menor, mayor = estadisticas(datos)
print(f"Suma: {suma}, Promedio: {media}")