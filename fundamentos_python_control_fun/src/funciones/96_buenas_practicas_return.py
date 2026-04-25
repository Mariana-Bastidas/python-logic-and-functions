# Evitar efectos secundarios y mantener coherencia de tipos
def calcular_promedio(numeros):
    return sum(numeros) / len(numeros)

def obtener_calificacion(puntuacion):
    if puntuacion < 0 or puntuacion > 100: return "Inválida"
    if puntuacion >= 90: return "Sobresaliente"
    return "Insuficiente"

print(obtener_calificacion(95))