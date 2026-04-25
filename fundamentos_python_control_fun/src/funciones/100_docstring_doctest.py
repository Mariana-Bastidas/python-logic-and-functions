# Ejemplos en docstring que sirven como pruebas
def area_triangulo(base, altura):
    """
    Calcula el área de un triángulo.
    >>> area_triangulo(4, 3)
    6.0
    """
    return (base * altura) / 2

import doctest
doctest.testmod()