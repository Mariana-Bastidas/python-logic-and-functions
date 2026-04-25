# Recibir una cantidad indeterminada de nombres (diccionario)
def mostrar_informacion(**datos):
    for clave, valor in datos.items():
        print(f"{clave}: {valor}")

mostrar_informacion(nombre="Python", creador="Guido", año=1991)