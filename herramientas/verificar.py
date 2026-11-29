"""Autocorrección de los ejercicios de nivelación.

Uso en los notebooks:

    from verificar import comprobar, comprobar_valor, resumen

    comprobar(mi_funcion, [((2, 3), 5), ((0, 0), 0)])
    comprobar_valor("total", total, 42)
    resumen()

Cada comprobación muestra ✅ si el resultado es correcto, ❌ si no lo es
(con una pista de lo que se esperaba) y ⏳ si el ejercicio aún no está resuelto.
Nunca detiene el notebook: puedes ejecutar todo aunque falten ejercicios.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

_REGISTRO: dict[str, str] = {}


class Pendiente(Exception):
    """Se lanza cuando un ejercicio todavía no se ha resuelto."""


@dataclass
class Lanza:
    """Indica que se espera una excepción. Ejemplo: Lanza(ValueError)."""

    tipo: type[BaseException]


@dataclass
class Aprox:
    """Indica un número esperado con tolerancia. Ejemplo: Aprox(3.1416, 0.001)."""

    valor: float
    tolerancia: float = 1e-6


@dataclass
class Cumple:
    """Indica una condición que debe cumplir el resultado.

    Ejemplo: Cumple(lambda r: r > 0, "un número positivo")
    """

    condicion: object
    descripcion: str = "la condición indicada"
    extra: dict = field(default_factory=dict)


def _iguales(obtenido, esperado) -> bool:
    if isinstance(esperado, Aprox):
        try:
            return math.isclose(float(obtenido), esperado.valor, abs_tol=esperado.tolerancia)
        except (TypeError, ValueError):
            return False
    if isinstance(esperado, Cumple):
        try:
            return bool(esperado.condicion(obtenido))
        except Exception:
            return False
    # pandas y NumPy, sin exigir que estén instalados
    try:
        import pandas as pd

        if isinstance(esperado, (pd.DataFrame, pd.Series)):
            if type(obtenido) is not type(esperado):
                return False
            try:
                if isinstance(esperado, pd.DataFrame):
                    pd.testing.assert_frame_equal(obtenido, esperado, check_dtype=False)
                else:
                    pd.testing.assert_series_equal(obtenido, esperado, check_dtype=False, check_names=False)
                return True
            except AssertionError:
                return False
    except ImportError:
        pass
    try:
        import numpy as np

        if isinstance(esperado, np.ndarray) or isinstance(obtenido, np.ndarray):
            try:
                return bool(np.allclose(np.asarray(obtenido, dtype=float), np.asarray(esperado, dtype=float), equal_nan=True)) and np.shape(obtenido) == np.shape(esperado)
            except (TypeError, ValueError):
                return bool(np.array_equal(obtenido, esperado))
    except ImportError:
        pass
    if isinstance(esperado, float) and isinstance(obtenido, (int, float)):
        return math.isclose(obtenido, esperado, rel_tol=1e-9, abs_tol=1e-9)
    if type(esperado) is bool:
        return obtenido is esperado
    return obtenido == esperado


def _describir(valor, largo=70) -> str:
    if isinstance(valor, Aprox):
        return f"{valor.valor} (±{valor.tolerancia})"
    if isinstance(valor, Cumple):
        return valor.descripcion
    if isinstance(valor, Lanza):
        return f"que se lance {valor.tipo.__name__}"
    texto = repr(valor)
    return texto if len(texto) <= largo else texto[: largo - 3] + "..."


def _guardar(nombre: str, estado: str) -> None:
    _REGISTRO[nombre] = estado


def comprobar(funcion, casos, nombre: str | None = None) -> None:
    """Prueba una función con varios casos.

    casos: lista de pares (argumentos, esperado). Los argumentos pueden ser
    una tupla (se pasan en orden), un dict (se pasan por nombre) o un valor
    suelto (un solo argumento). El esperado puede ser un valor, Aprox(...),
    Cumple(...) o Lanza(TipoDeError).
    """
    nombre = nombre or getattr(funcion, "__name__", "ejercicio")
    errores = []
    for argumentos, esperado in casos:
        if isinstance(argumentos, tuple):
            args, kwargs = argumentos, {}
        elif isinstance(argumentos, dict):
            args, kwargs = (), argumentos
        else:
            args, kwargs = (argumentos,), {}
        llamada = ", ".join([_describir(a, 30) for a in args] + [f"{k}={_describir(v, 30)}" for k, v in kwargs.items()])
        try:
            obtenido = funcion(*args, **kwargs)
        except (NotImplementedError, Pendiente):
            print(f"⏳ {nombre}: aún no resuelto. Reemplaza la línea con NotImplementedError por tu código.")
            _guardar(nombre, "pendiente")
            return None
        except Exception as error:  # noqa: BLE001
            if isinstance(esperado, Lanza) and isinstance(error, esperado.tipo):
                continue
            errores.append(f"   {nombre}({llamada}) lanzó {type(error).__name__}: {error}")
            continue
        if obtenido is None and not (esperado is None):
            if isinstance(esperado, Lanza):
                errores.append(f"   {nombre}({llamada}) no lanzó {esperado.tipo.__name__}")
                continue
            errores.append(f"   {nombre}({llamada}) devolvió None. ¿Olvidaste el return?")
            continue
        if isinstance(esperado, Lanza):
            errores.append(f"   {nombre}({llamada}) debía lanzar {esperado.tipo.__name__}, pero devolvió {_describir(obtenido)}")
            continue
        if not _iguales(obtenido, esperado):
            errores.append(f"   {nombre}({llamada}) devolvió {_describir(obtenido)}; se esperaba {_describir(esperado)}")
    if errores:
        print(f"❌ {nombre}: {len(errores)} de {len(casos)} casos no coinciden")
        print("\n".join(errores[:4]))
        _guardar(nombre, "incorrecto")
        return None
    print(f"✅ {nombre}: correcto ({len(casos)} casos)")
    _guardar(nombre, "correcto")
    return None


def comprobar_valor(nombre: str, valor, esperado, pista: str = "") -> None:
    """Compara una variable con el valor esperado."""
    if valor is None or valor is Ellipsis:
        print(f"⏳ {nombre}: aún no resuelto. Reemplaza None por tu código.")
        _guardar(nombre, "pendiente")
        return None
    if _iguales(valor, esperado):
        print(f"✅ {nombre}: correcto")
        _guardar(nombre, "correcto")
        return None
    mensaje = f"❌ {nombre}: obtuviste {_describir(valor)}; se esperaba {_describir(esperado)}"
    if pista:
        mensaje += f"\n   Pista: {pista}"
    print(mensaje)
    _guardar(nombre, "incorrecto")
    return None


def resumen() -> None:
    """Muestra el avance del notebook."""
    total = len(_REGISTRO)
    if total == 0:
        print("Todavía no has ejecutado ninguna comprobación.")
        return
    correctos = sum(1 for e in _REGISTRO.values() if e == "correcto")
    pendientes = [n for n, e in _REGISTRO.items() if e == "pendiente"]
    incorrectos = [n for n, e in _REGISTRO.items() if e == "incorrecto"]
    barra = "█" * correctos + "░" * (total - correctos)
    print(f"Avance: {barra} {correctos}/{total} ejercicios correctos")
    if incorrectos:
        print("Revisa:", ", ".join(incorrectos))
    if pendientes:
        print("Pendientes:", ", ".join(pendientes))
    if correctos == total:
        print("🎉 ¡Excelente! Completaste todos los ejercicios de este notebook.")


def todos_correctos() -> bool:
    """True si todas las comprobaciones ejecutadas fueron correctas."""
    return bool(_REGISTRO) and all(e == "correcto" for e in _REGISTRO.values())


def reiniciar() -> None:
    """Borra el registro de avance."""
    _REGISTRO.clear()
