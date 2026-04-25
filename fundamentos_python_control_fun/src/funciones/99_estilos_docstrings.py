# Demostración de estilo Google y reStructuredText
def validar_email(email):
    """
    Verifica formato de email.
    Args: email (str): El correo.
    Returns: bool: True si es válido.
    """
    return "@" in email

def convertir_a_celsius(fahrenheit):
    """
    :param fahrenheit: Temp en F
    :return: Temp en C
    """
    return (fahrenheit - 32) * 5/9