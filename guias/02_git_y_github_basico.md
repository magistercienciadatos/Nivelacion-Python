# Guía 2. Git y GitHub en lo básico

En el Magíster entregarás tus proyectos en repositorios de GitHub y se evaluará que tu historial muestre cómo avanzó el trabajo. Esta guía cubre lo mínimo para empezar sin miedo.

## Conceptos en una tabla

| Concepto | Qué es |
|---|---|
| **Git** | Programa que registra la historia de cambios de una carpeta (tu proyecto). |
| **GitHub** | Sitio web donde se publica esa historia para compartirla y colaborar. |
| **Repositorio** | La carpeta del proyecto con toda su historia. |
| **Commit** | Una "foto" de los cambios, con un mensaje que explica qué cambió. |
| **Rama (branch)** | Línea de trabajo paralela, para avanzar sin afectar la versión principal (`main`). |
| **Pull request** | Solicitud para incorporar los cambios de una rama a `main`, que otra persona puede revisar. |

## Instalar y configurar (una sola vez)

1. Instala Git desde [git-scm.com](https://git-scm.com/downloads) (en macOS también con `xcode-select --install`).
2. Crea una cuenta en [github.com](https://github.com/) con tu correo institucional.
3. Configura tu identidad en una terminal (usa el mismo nombre y correo siempre, para que tus aportes se atribuyan correctamente):

```bash
git config --global user.name "Nombre Apellido"
git config --global user.email "tu.correo@uandresbello.edu"
```

## El ciclo diario

```bash
git clone https://github.com/usuario/proyecto.git   # descargar un repositorio (una vez)
cd proyecto

git status                       # ¿qué cambió?
git add notebooks/analisis.ipynb # preparar los archivos que quieres registrar
git commit -m "feat: agrega limpieza de duplicados en ventas"
git push                         # subir los commits a GitHub
git pull                         # traer los cambios de tus compañeros
```

## Trabajar con ramas (como en un equipo)

```bash
git switch -c limpieza-datos     # crear una rama y cambiarse a ella
# ... trabajas y haces commits ...
git push -u origin limpieza-datos
```

Luego, en GitHub, abre un **pull request** desde esa rama hacia `main`, pide revisión y, una vez aprobado, intégralo.

## Buenos mensajes de commit

Un buen mensaje dice **qué** cambió y, si no es obvio, **por qué**. Es frecuente usar un prefijo:

| Prefijo | Uso | Ejemplo |
|---|---|---|
| `feat:` | funcionalidad nueva | `feat: calcula tasa por sucursal con su n` |
| `fix:` | corrección | `fix: excluye tiempos negativos antes de promediar` |
| `docs:` | documentación | `docs: explica la imputación en el README` |
| `test:` | pruebas | `test: casos límite de limpiar()` |

Evita mensajes como `update`, `cambios` o `...`: no permiten reconstruir cómo avanzó el trabajo.

## Qué **no** subir

Crea un archivo `.gitignore` en la raíz con, al menos:

```
.venv/
__pycache__/
.ipynb_checkpoints/
.env
```

Nunca subas contraseñas, claves de acceso ni datos personales de terceros. Si un archivo de datos es muy pesado (sobre 50 MB), documenta en el README cómo descargarlo en vez de subirlo.

## Práctica

1. Crea en GitHub un repositorio llamado `practica-nivelacion` con un `README.md`.
2. Clónalo en tu computador.
3. Copia dentro tu notebook de programación orientada a objetos (`07_programacion_orientada_a_objetos.ipynb`) resuelto.
4. Haz un commit con un mensaje descriptivo y súbelo con `git push`.
5. Crea una rama `mejora-docstring`, mejora el docstring de una de tus clases, haz commit, súbela y abre un pull request hacia `main`.

Si completas estos cinco pasos, ya manejas lo necesario para empezar el módulo.
