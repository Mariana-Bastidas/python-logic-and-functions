def ejemplo_error(a, b, c=3):
    return a + b + c

# Esto funcionará:
print(ejemplo_error(1, 2, c=10))

# Esto daría SyntaxError: positional argument follows keyword argument
# print(ejemplo_error(a=1, 2, 3)) 
# print("Python no permite argumentos posicionales después de uno por nombre")