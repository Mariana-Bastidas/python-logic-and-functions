# Los predeterminados siempre van al final
def crear_perfil(nombre, edad, ciudad="Madrid"):
    return f"Perfil: {nombre}, {edad} años, {ciudad}"

print(crear_perfil("Juan", 25))