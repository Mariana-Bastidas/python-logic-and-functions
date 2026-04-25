# Funciones de una sola tarea específica
def es_par(numero):
    return numero % 2 == 0

def celsius_a_fahrenheit(celsius):
    return (celsius * 9/5) + 32

print(f"¿Es 4 par?: {es_par(4)}")
print(f"0°C a Fahrenheit: {celsius_a_fahrenheit(0)}")