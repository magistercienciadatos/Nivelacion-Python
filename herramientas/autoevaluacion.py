"""Corrección de la autoevaluación de entrada (no es necesario abrir este archivo)."""

import hashlib

PREGUNTAS = {
    1: ("fundamentos", "fbc0d13a88e7bb25"),
    2: ("fundamentos", "f42173169d929add"),
    3: ("fundamentos", "dc0397556099f123"),
    4: ("control", "a387b7318359be43"),
    5: ("control", "8b8edf421a2b4c6e"),
    6: ("colecciones", "eb28c06938b98927"),
    7: ("colecciones", "5c58c6afe93abe2c"),
    8: ("colecciones", "78193f3b7d655b7a"),
    9: ("funciones", "73cf4802fa5bee64"),
    10: ("funciones", "f33e80bae9dd4c39"),
    11: ("texto_errores", "bf796904c063ebef"),
    12: ("texto_errores", "54b834c7f3aa0ef6"),
    13: ("poo", "e44d7ff7a9d4501e"),
    14: ("modulos", "c4e7289d802402b4"),
    15: ("poo", "c72759d9818e01f3"),
    16: ("colecciones", "0a2bc99acb390667"),
}

BLOQUES = {
    "fundamentos": ("Variables, tipos y operadores", "01_primeros_pasos"),
    "control": ("Decisiones y ciclos", "02_control_de_flujo"),
    "colecciones": ("Listas, diccionarios y conjuntos", "03_colecciones"),
    "funciones": ("Funciones", "04_funciones"),
    "texto_errores": ("Texto, archivos y errores", "05_texto_y_archivos y 06_errores_y_pruebas"),
    "poo": ("Programación orientada a objetos", "07_programacion_orientada_a_objetos"),
    "modulos": ("Módulos y entornos", "08_modulos_y_entornos"),
}


def _huella(n, letra):
    return hashlib.sha256(f"nivelacion-{n}-{str(letra).strip().lower()}".encode()).hexdigest()[:16]


def _probar_contar_mayores(funcion):
    try:
        return (funcion([1, 5, 8, 3, 10], 4) == 3 and funcion([], 4) == 0
                and funcion([4, 4], 4) == 0 and funcion([2.5, 7.1], 2) == 2)
    except Exception:
        return False


def _probar_contar_palabras(funcion):
    try:
        return (funcion("hola mundo hola") == {"hola": 2, "mundo": 1}
                and funcion("") == {}
                and funcion("Sol sol SOL") == {"sol": 3})
    except Exception:
        return False


def evaluar(respuestas: dict, contar_mayores=None, contar_palabras=None) -> None:
    aciertos = {b: [0, 0] for b in BLOQUES}
    sin_responder = []
    for n, (bloque, clave) in PREGUNTAS.items():
        aciertos[bloque][1] += 1
        r = respuestas.get(n, "")
        if not str(r).strip():
            sin_responder.append(n)
        elif _huella(n, r) == clave:
            aciertos[bloque][0] += 1
    ok1 = _probar_contar_mayores(contar_mayores) if contar_mayores else False
    ok2 = _probar_contar_palabras(contar_palabras) if contar_palabras else False
    for bloque in ("control", "funciones"):
        aciertos[bloque][1] += 1
        aciertos[bloque][0] += ok1
    for bloque in ("colecciones", "texto_errores"):
        aciertos[bloque][1] += 1
        aciertos[bloque][0] += ok2

    total = sum(a for a, _ in aciertos.values())
    maximo = sum(m for _, m in aciertos.values())
    print(f"Resultado: {total} de {maximo} ({total / maximo:.0%})\n")
    repasar = []
    for bloque, (a, m) in aciertos.items():
        nombre, cuaderno = BLOQUES[bloque]
        marca = "✅" if a == m else ("⚠️" if a >= m / 2 else "❌")
        print(f"{marca} {nombre}: {a}/{m}")
        if a < m:
            repasar.append(cuaderno)
    if sin_responder:
        print("\nPreguntas sin responder:", sin_responder)
    print()
    proporcion = total / maximo
    if proporcion >= 0.85:
        print("🟢 Tienes una buena base. Repasa solo los temas marcados y resuelve los desafíos de cada notebook.")
    elif proporcion >= 0.6:
        print("🟡 Base parcial. Trabaja los notebooks de los temas marcados en orden y luego sus desafíos.")
    else:
        print("🔴 Te recomendamos recorrer todos los notebooks en orden, desde el 01. ¡Con unas horas por semana llegarás preparado!")
    if repasar:
        print("Notebooks sugeridos:", ", ".join(dict.fromkeys(repasar)))
