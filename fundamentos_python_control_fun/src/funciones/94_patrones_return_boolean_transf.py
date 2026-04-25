# Predicados y transformaciones
def es_correo_valido(email):
    return "@" in email and "." in email

def formato_nombre(nombre, apellido):
    return f"{apellido.upper()}, {nombre.capitalize()}"

print(es_correo_valido("test@mail.com"))
print(formato_nombre("ana", "garcía"))