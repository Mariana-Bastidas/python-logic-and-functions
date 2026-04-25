# Uso de nombres para mejorar la claridad en funciones largas
def crear_usuario(nombre, apellido, edad, email, activo=True):
    return {"nombre": nombre, "email": email, "activo": activo}

usuario = crear_usuario(
    nombre="Juan",
    apellido="Pérez",
    edad=28,
    email="juan@ejemplo.com",
    activo=False
)
print(usuario)