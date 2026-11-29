# Guía 1. Preparar tu entorno de trabajo

Tienes dos caminos. **Si es tu primera vez con Python, empieza por la opción A**: no necesitas instalar nada. Antes de iniciar el Magíster conviene que también completes la opción B, porque en el módulo trabajarás en tu propio computador.

---

## Opción A. Google Colab (sin instalar nada)

1. Abre el `README.md` del repositorio en GitHub.
2. Haz clic en el botón **Open in Colab** del notebook que quieras trabajar.
3. Inicia sesión con tu cuenta de Google.
4. Ejecuta la primera celda del notebook (`Shift + Enter`): descarga automáticamente los datos y el corrector.
5. Para guardar tus avances: **Archivo → Guardar una copia en Drive**. Si no lo haces, los cambios se pierden al cerrar.

---

## Opción B. En tu computador (recomendada para el Magíster)

### Paso 1. Instalar Python

| Sistema | Instrucción |
|---|---|
| Windows | Descarga Python 3.12 o 3.13 desde [python.org/downloads](https://www.python.org/downloads/). En la primera pantalla del instalador **marca "Add python.exe to PATH"**. |
| macOS | Descarga el instalador desde [python.org/downloads](https://www.python.org/downloads/) o usa `brew install python@3.13`. |
| Linux | Normalmente ya viene instalado. Verifica con `python3 --version`. |

Verifica en una terminal (en Windows, *PowerShell*; en macOS, *Terminal*):

```bash
python --version        # en macOS / Linux: python3 --version
```

### Paso 2. Instalar un editor

Recomendamos **Visual Studio Code** ([code.visualstudio.com](https://code.visualstudio.com/)) con las extensiones **Python** y **Jupyter** (búscalas en el ícono de extensiones de la barra lateral).

### Paso 3. Descargar el material

- **Con Git** (ver la guía 2): `git clone https://github.com/magistercienciadatos/Nivelacion_Python.git`
- **Sin Git:** en GitHub, botón verde **Code → Download ZIP**, y descomprime la carpeta.

### Paso 4. Crear el entorno virtual e instalar las bibliotecas

Abre una terminal **dentro de la carpeta `Nivelacion_Python`** y ejecuta:

| Paso | Windows (PowerShell) | macOS / Linux |
|---|---|---|
| Crear el entorno | `python -m venv .venv` | `python3 -m venv .venv` |
| Activarlo | `.venv\Scripts\activate` | `source .venv/bin/activate` |
| Instalar bibliotecas | `pip install -r requirements.txt` | `pip install -r requirements.txt` |
| Abrir Jupyter | `jupyter lab` | `jupyter lab` |

Cuando el entorno está activo, la terminal muestra `(.venv)` al inicio de la línea. En VS Code, al abrir un notebook, elige el kernel **.venv** (arriba a la derecha).

> En Windows, si aparece un error de "ejecución de scripts deshabilitada" al activar el entorno, ejecuta una vez
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y vuelve a intentarlo.

---

## Lo básico de Jupyter

| Acción | Atajo |
|---|---|
| Ejecutar la celda y pasar a la siguiente | `Shift + Enter` |
| Ejecutar todo desde cero | menú *Kernel* → *Restart Kernel and Run All Cells* |
| Celda nueva abajo / arriba | `B` / `A` (en modo comando, con `Esc`) |
| Cambiar a celda de texto / de código | `M` / `Y` |
| Ver la ayuda de una función | `help(funcion)` o `Shift + Tab` |

**Regla de oro:** un notebook debe funcionar al ejecutarlo de arriba hacia abajo con el kernel reiniciado. Si una celda depende de otra que borraste o ejecutaste fuera de orden, aparecerán errores como `NameError`.

---

## Problemas frecuentes

| Síntoma | Causa probable | Solución |
|---|---|---|
| `python` no se reconoce como comando | No se marcó "Add to PATH" | Reinstala marcando la opción, o usa `py` en Windows |
| `ModuleNotFoundError: No module named 'pytest'` | El notebook usa otro kernel | Activa `.venv`, ejecuta `pip install -r requirements.txt` y elige el kernel `.venv` |
| `FileNotFoundError` al ejecutar la primera celda | El notebook se abrió fuera de la carpeta del curso | Abre Jupyter desde la carpeta `Nivelacion_Python` |
| Caracteres raros como `Ã±` | Archivo leído sin UTF-8 | Usa `encoding="utf-8"` al abrir archivos |
| El notebook "no hace nada" | Una celda quedó ejecutándose (`[*]`) | Botón ■ (detener) y revisa ciclos `while` |
