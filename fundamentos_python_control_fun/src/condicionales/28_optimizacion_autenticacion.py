# Ejemplo de optimización de rendimiento con cortocircuito
# Se ubican las condiciones más simples o probables de ser falsas al principio
usuario_esta_autenticado = True
tiene_permiso_avanzado = True

def realizar_operacion_cara():
    print("Ejecutando operación costosa...")
    return True

if usuario_esta_autenticado and tiene_permiso_avanzado and realizar_operacion_cara():
    print("Operación ejecutada con éxito.")