# Uso de docstrings y acceso con __doc__ o help()
def sumar(a, b):
    """Suma dos números y devuelve el resultado."""
    return a + b

print(sumar.__doc__)
# help(sumar)