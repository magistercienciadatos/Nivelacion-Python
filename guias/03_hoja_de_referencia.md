# Guía 3. Hoja de referencia rápida

Tenla abierta mientras programas. Cada bloque remite al notebook donde se explica.

## Python básico (01 a 04)

```python
x = 10; y = 3.5; nombre = "Ana"; activo = True; vacio = None
7 / 2, 7 // 2, 7 % 2, 2 ** 3          # 3.5, 3, 1, 8
int("4"), float("3.5"), str(10), round(3.456, 2)
f"{nombre} tiene {y:.1f} y {0.183:.1%}"

if x > 5:            # decisiones
    ...
elif x == 5:
    ...
else:
    ...

for i in range(5): ...                     # 0 a 4
for i, v in enumerate(lista): ...          # posición y valor
for a, b in zip(lista1, lista2): ...       # en paralelo
while condicion: ...

def funcion(a: float, b: float = 1.0) -> float:
    """Qué hace."""
    if b == 0:
        raise ValueError("b no puede ser 0")
    return a / b
```

## Colecciones (03)

```python
lista = [3, 1, 2];  lista.append(4);  lista[0];  lista[-1];  lista[1:3];  sorted(lista)
tupla = (1, 2);  a, b = tupla
dic = {"a": 1};  dic["b"] = 2;  dic.get("c", 0);  dic.items();  "a" in dic
conjunto = {1, 2};  set(lista)
[x * 2 for x in lista if x > 1]          # comprensión de lista
{k: v for k, v in zip(claves, valores)}  # comprensión de diccionario
conteo[c] = conteo.get(c, 0) + 1         # contar por categoría
```

## Texto y archivos (05)

```python
" Hola ".strip().lower().replace("o", "0");  "a;b".split(";");  " - ".join(["a", "b"])
from pathlib import Path
ruta = Path("datos") / "archivo.csv"
with open(ruta, encoding="utf-8") as f:
    texto = f.read()
import json;  datos = json.loads(texto);  json.dumps(datos, ensure_ascii=False, indent=2)
```

## Errores y pruebas (06)

```python
try:
    valor = float(texto)
except ValueError:
    valor = None
assert len(df) > 0, "La tabla está vacía"
# test_modulo.py →  def test_caso(): assert funcion(2) == 4    (ejecutar: pytest)
```

## Clases (07)

```python
from abc import ABC, abstractmethod

class Base(ABC):
    @abstractmethod
    def transformar(self, datos): ...

class Paso(Base):
    def __init__(self, factor):
        self._factor = factor          # atributo interno
    @property
    def factor(self):                  # lectura sin asignación
        return self._factor
    def transformar(self, datos):
        return [d * self._factor for d in datos]
```

## Terminal y entorno (08 y guías)

```bash
python -m venv .venv
.venv\Scripts\activate            # Windows
source .venv/bin/activate         # macOS / Linux
pip install -r requirements.txt
pip freeze > requirements.txt
git status / git add . / git commit -m "mensaje" / git push
```
