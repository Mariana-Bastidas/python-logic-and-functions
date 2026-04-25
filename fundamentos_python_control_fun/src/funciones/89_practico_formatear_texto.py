# Ejemplo integrador de parámetros flexibles
def formatear_texto(texto, mayusculas=False, prefijo="", sufijo="", separador=" "):
    if mayusculas:
        texto = texto.upper()
    palabras = texto.split()
    palabras_formateadas = [f"{prefijo}{palabra}{sufijo}" for palabra in palabras]
    return separador.join(palabras_formateadas)

original = "python es un lenguaje versátil"
print(formatear_texto(original, mayusculas=True, prefijo="#", sufijo="!", separador="..."))