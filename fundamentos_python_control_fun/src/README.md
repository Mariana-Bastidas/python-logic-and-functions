# Enciclopedia Práctica de Python: Lecciones 5, 6 y 7

Este documento detalla el propósito y funcionamiento de cada uno de los 110 archivos creados en este proyecto, organizados por lección y concepto.

---

## Lección 5: Estructuras Condicionales (01-31)

* **01-10:** Ejercicios de comparación simple (mayor que, menor que, igualdad) aplicados a edades, precios y nombres.
* **11:** Uso de `else` para manejar el camino contrario a una condición.
* **12-15:** Implementación de `elif` para múltiples opciones (ej. categorías de peso o niveles de usuario).
* **16-20:** Ejemplos de validación de contraseñas y sistemas de login básicos.
* **21:** Operador `and` - Ambas condiciones deben ser verdaderas.
* **22:** Operador `or` - Al menos una condición debe ser verdadera.
* **23:** Operador `not` - Invierte el valor de una condición.
* **24-25:** Combinación de operadores lógicos en problemas de membresías y descuentos.
* **26-28:** IF Anidados - Decisiones jerárquicas (ej. verificar edad y luego licencia).
* **29-31:** Match-Case - Estructura moderna para menús de selección múltiple.

---

## Lección 6: Estructuras Iterativas (32-73, 106, 108)

* **32:** Recorrido básico de una lista de nombres.
* **33:** Iteración sobre una cadena de texto para contar caracteres.
* **34:** Recorrido de un diccionario imprimiendo claves.
* **35:** Recorrido de un diccionario imprimiendo valores.
* **36:** Uso de `.items()` para obtener clave y valor simultáneamente.
* **37-40:** Uso de `range()` con uno, dos y tres parámetros (pasos).
* **41:** `enumerate()` para mostrar el índice de cada elemento.
* **42-45:** Comprensión de listas - Creación de listas eficientes en una línea.
* **46:** Bucles anidados para crear tablas de multiplicar o coordenadas.
* **47:** Procesamiento de temperaturas semanales y cálculo de promedios.
* **48:** Contador básico `while` del 1 al 5.
* **49:** Validación de entrada - Pide datos hasta que sean válidos.
* **50:** Juego de adivinanza con intentos limitados y números aleatorios.
* **51:** Gestión de saldo bancario dinámico.
* **52:** Bucle infinito controlado con comando de salida.
* **53:** Cálculo de factorial mediante decrementos.
* **54:** Algoritmo de aproximación para raíces cuadradas.
* **55:** Validación de rango numérico con manejo de errores.
* **56:** Dibujo de patrones visuales (triángulos) con asteriscos.
* **57:** Comparativa técnica de un mismo problema en `for` vs `while`.
* **58:** `break` básico para detener un conteo.
* **59:** `break` en búsqueda de elementos en una lista.
* **60:** `continue` para saltar números pares.
* **61:** `continue` para filtrar datos negativos.
* **62:** Combinación de `break` y `continue` con límites de suma.
* **63:** Control de flujo en bucles anidados complejos.
* **64:** Uso de banderas (flags) para romper múltiples niveles de bucles.
* **65:** Validador de contraseñas con criterios múltiples de seguridad.
* **66:** `pass` como marcador de posición para desarrollo futuro.
* **67:** `else` en `for` para detectar ausencia de números primos.
* **68:** `else` en `while` para confirmar finalización exitosa.
* **69:** Sistema integral de validación de formularios.
* **70:** Salida de programa mediante palabra clave 'salir'.
* **71:** División segura omitiendo ceros con `continue`.
* **72:** Limpieza de datos no numéricos en listas mixtas.
* **73:** Procesamiento de transacciones bancarias según su estado.
* **106:** Demostración de bucle infinito y su corrección.
* **108:** Optimización de búsqueda eficiente en listas de gran tamaño.

---

## Lección 7: Funciones y Documentación (74-105, 107, 109, 110)

* **74:** Definición de función básica `saludar()`.
* **75:** Cálculo de área con parámetros y retorno.
* **76:** Funciones booleanas y convertidores de temperatura básicos.
* **77:** Asignación de funciones a variables (First-class citizens).
* **78:** Demostración del ámbito (Scope) de las variables locales.
* **79:** Diferencia entre definición (parámetros) y ejecución (argumentos).
* **80:** Parámetros posicionales basados en el orden.
* **81:** Parámetros predeterminados con valores de respaldo.
* **82:** Regla de orden: los predeterminados siempre al final.
* **83:** Argumentos por nombre (Keyword arguments) para mayor flexibilidad.
* **84:** Creación de diccionarios de usuario con argumentos nombrados.
* **85:** Combinación de todos los tipos de parámetros en una función.
* **86:** Validación de tipos con `isinstance` y errores personalizados.
* **87:** `*args` para recibir una cantidad ilimitada de argumentos posicionales.
* **88:** `**kwargs` para recibir argumentos nombrados variables.
* **89:** Caso práctico: Formateador de texto con prefijos y sufijos.
* **90:** Funcionamiento del `return` para extraer datos de la función.
* **91:** Demostración de funciones que devuelven `None`.
* **92:** Retorno de múltiples valores empaquetados en tuplas.
* **93:** Técnica de "Return Anticipado" para limpiar el código.
* **94:** Patrones de transformación de datos y validación de correos.
* **95:** Retorno de estructuras generadas (listas y diccionarios).
* **96:** Buenas prácticas sobre coherencia en los tipos de retorno.
* **97:** Convertidor universal de temperatura (C, F, K) con lógica completa.
* **98:** Uso de `__doc__` y `help()` para leer documentación.
* **99:** Comparación de estilos de documentación (Google vs reST).
* **100:** `doctest` - Inserción de pruebas dentro de la documentación.
* **101:** Reglas de redacción técnica para funciones.
* **102:** Documentación completa con parámetros, retornos y excepciones.
* **103:** Estilo NumPy para documentación de datos estructurados.
* **104:** Implementación de coherencia de tipos para robustez.
* **105:** Generador documentado de contraseñas aleatorias seguras.
* **107:** Formateo de nombres con ejemplos de uso integrados.
* **109:** Paso de funciones como argumentos a otras funciones.
* **110:** Prevención de errores al mezclar argumentos posicionales y nombrados.