# Autoevaluación de entrada: respuestas comentadas

Revisa estas respuestas **después** de hacer la autoevaluación.

| N.º | Respuesta | Explicación | Notebook |
|---|---|---|---|
| 1 | b | `//` es división entera (3) y `%` es el resto (1). | 01_primeros_pasos |
| 2 | b | Con texto, `+` concatena: el resultado es el texto `"55"`. | 01_primeros_pasos |
| 3 | b | La división `/` siempre entrega `float` (2.0), aunque sea exacta. | 01_primeros_pasos |
| 4 | b | `range(1, 5)` genera 1, 2, 3 y 4 (el 5 no se incluye): 1 + 2 + 3 + 4 = 10. | 02_control_de_flujo |
| 5 | a | Se ejecuta solo el bloque de la primera condición verdadera. | 02_control_de_flujo |
| 6 | b | El slice `[1:3]` toma las posiciones 1 y 2; el final no se incluye. | 03_colecciones |
| 7 | c | `get` devuelve el valor por defecto si la clave no existe, sin error. | 03_colecciones |
| 8 | b | Un conjunto elimina duplicados: quedan {1, 2, 3}. | 03_colecciones |
| 9 | b | La función imprime 6 pero no tiene `return`: devuelve `None`. | 04_funciones |
| 10 | c | `b` toma su valor por defecto (2): 3 × 2 = 6. | 04_funciones |
| 11 | b | `strip` quita los espacios de los extremos y `lower` pasa a minúsculas. | 05_texto_y_archivos y 06_errores_y_pruebas |
| 12 | d | `int` no convierte texto con decimales: primero `float("3.5")`. | 05_texto_y_archivos y 06_errores_y_pruebas |
| 13 | c | Parte en 1 y se incrementa dos veces. | 07_programacion_orientada_a_objetos |
| 14 | b | `from módulo import nombre` trae solo esa función; `import math` traería el módulo completo. | 08_modulos_y_entornos |
| 15 | b | La clase hija redefine el método `sonido`; se usa su versión (polimorfismo). | 07_programacion_orientada_a_objetos |
| 16 | b | Se filtran los pares de 0 a 4 (0, 2, 4) y cada uno se multiplica por 2. | 03_colecciones |

## Parte 2

```python
def contar_mayores(valores, umbral):
    return sum(1 for v in valores if v > umbral)

def contar_palabras(texto):
    conteo = {}
    for palabra in texto.lower().split():
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo
```
