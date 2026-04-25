# Ejemplo de precaución con efectos secundarios en cortocircuito
acceso_registrado = True
acceso_permitido = False

# acceso_registrado no se evalúa si acceso_permitido es verdadero (en el caso de 'or')
if acceso_permitido or acceso_registrado:
    print("Acceso concedido.")