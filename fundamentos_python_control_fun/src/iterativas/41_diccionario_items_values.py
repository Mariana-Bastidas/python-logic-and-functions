usuario = {"nombre": "Laura", "edad": 28, "ciudad": "Madrid"}

# Iterando sobre pares clave-valor con items()
print("Pares clave-valor:")
for clave, valor in usuario.items():
    print(f"{clave}: {valor}")

# Iterando solo sobre valores con values()
print("\nSolo valores:")
for valor in usuario.values():
    print(valor)