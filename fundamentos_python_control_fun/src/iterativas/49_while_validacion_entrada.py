# Uso de while para solicitar entrada hasta que sea un número válido
entrada = ""
while not entrada.isdigit():
    entrada = input("Introduce un número: ")

print(f"Has introducido el número: {entrada}")