def validar_formulario(datos):
    campos_requeridos = ["nombre", "email", "edad"]
    errores = []

    for campo in campos_requeridos:
        if campo not in datos:
            errores.append(f"Falta el campo requerido: {campo}")
            break
        elif not datos[campo]:
            errores.append(f"El campo {campo} no puede estar vacío")
            break
    else:
        if "@" not in datos["email"]:
            errores.append("Email inválido")
        try:
            edad = int(datos["edad"])
            if edad < 18 or edad > 120:
                errores.append("La edad debe estar entre 18 y 120")
        except ValueError:
            errores.append("La edad debe ser un número")

    if errores:
        return {"valido": False, "errores": errores}
    else:
        return {"valido": True}

form1 = {"nombre": "Ana García", "email": "ana@ejemplo.com", "edad": "28"}
print(validar_formulario(form1))