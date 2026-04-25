# Ejemplo de alternativa más clara a la anidación compleja
a = 5
b = 10
c = 15
mayor = a

if b > mayor:
    mayor = b

if c > mayor:
    mayor = c

print(f'El número mayor es {mayor}.')