# Verbos en presente y documentación de excepciones
def contar_palabras(texto):
    """Cuenta el número de palabras en un texto."""
    return len(texto.split())

def obtener_elemento(lista, indice):
    """
    Obtiene elemento por índice.
    Raises: IndexError: Si el índice no existe.
    """
    return lista[indice]