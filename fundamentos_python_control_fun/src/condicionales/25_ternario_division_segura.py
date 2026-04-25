# Ejemplo de ternario para evitar error de división por cero
dividendo = 10
divisor = 0
resultado = dividendo / divisor if divisor != 0 else "División por cero no permitida"
print(resultado)