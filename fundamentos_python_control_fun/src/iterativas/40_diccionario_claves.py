# Por defecto, al iterar un diccionario se recorren sus claves
usuario = {"nombre": "Laura", "edad": 28, "ciudad": "Madrid"}

for clave in usuario:
    print(f"Clave: {clave}, Valor: {usuario[clave]}")