---
id: 02-01-02
titulo: "Instalar Python y ejecutar tu primer programa"
parte: 02
modulo: 01
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [02-01-01]
volatilidad: volatil
revisado: 2026-12
---

# Instalar Python y ejecutar tu primer programa

## Qué vas a aprender

- Cómo instalar uv, la herramienta que instala Python y las bibliotecas del curso, en Windows, macOS
  o Linux.
- Cómo preparar el proyecto de código del curso con una sola orden.
- Cómo ejecutar un programa de Python y comprobar que todo funciona.

## La idea clave

No instalas Python a mano: instalas uv, y uv instala la versión de Python y las bibliotecas exactas
que necesita el curso. Así tu equipo queda igual que el de cualquier otro alumno, y los programas de
las lecciones funcionan a la primera.

## Explicación

### Por qué no basta con "instalar Python"

Python se puede descargar de su web oficial, y muchos ordenadores ya traen uno. El problema es que
cada equipo acaba con una versión distinta, y cada programa necesita sus propias bibliotecas, en sus
propias versiones. Es la causa más común de "en mi ordenador funcionaba". Lo verás a fondo en la
lección [Entornos virtuales y dependencias](11-entornos-virtuales-y-dependencias.md).

Por eso el curso usa **uv**, una herramienta gratuita y de código abierto que hace tres cosas por
ti: descarga la versión de Python que pide el proyecto, crea un espacio aislado para sus bibliotecas
y las instala en las versiones exactas que fija el curso. La lección
[Gestionar dependencias con uv](12-gestionar-dependencias-con-uv.md) explica cómo funciona y qué
alternativas tiene. Aquí solo lo instalas y lo usas.

> **Primer contacto: la terminal.** Para instalar uv necesitas la **terminal**, una ventana donde
> escribes órdenes en lugar de hacer clic. Para abrirla:
>
> - **En Windows**, pulsa la tecla de Windows, escribe "PowerShell" y abre "Windows PowerShell".
> - **En macOS**, pulsa Cmd + Espacio, escribe "Terminal" y pulsa Intro.
> - **En Linux**, pulsa Ctrl + Alt + T o busca "Terminal" en el menú de aplicaciones.
>
> Escribe cada orden tal cual aparece en la lección y pulsa Intro. La terminal siempre trabaja
> "dentro" de una carpeta: la orden `cd nombre-de-carpeta` entra en una carpeta, y `cd ..` vuelve a
> la anterior. Con esto basta por ahora; la lección
> [La línea de comandos](../03-entorno-de-desarrollo/01-la-linea-de-comandos.md) la explica a fondo.

### Paso 1. Instalar uv

Copia la orden de tu sistema en la terminal y pulsa Intro. Descarga el instalador oficial de uv y lo
ejecuta:

**En Windows** (PowerShell):

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**En macOS y Linux:**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Si prefieres un gestor de paquetes, también sirven `winget install --id=astral-sh.uv -e` en Windows y
`brew install uv` en macOS. Las instrucciones oficiales están en la
[documentación de uv](https://docs.astral.sh/uv/getting-started/installation/).

Cuando termine, **cierra la terminal y abre una nueva**, para que encuentre la orden recién
instalada. Comprueba que funciona:

```bash
uv --version
```

Debe responder con una línea que empieza por `uv` seguida de un número de versión. El número cambia
con el tiempo; lo que importa es que no dé error. Si responde que no reconoce la orden, es que la terminal no se ha reiniciado o que el
instalador no pudo añadir uv a la ruta de tu sistema: el propio instalador indica al final qué hacer.

### Paso 2. Descargar el proyecto del curso

El código de todas las prácticas está en la carpeta `codigo/` del material del curso. Descarga el
material como fichero ZIP desde la página del curso y descomprímelo en una carpeta tuya, por ejemplo
`Documentos/curso-ia`. Si ya usas Git, puedes clonar el repositorio; lo aprenderás en el
[Módulo 3](../03-entorno-de-desarrollo/README.md).

Después, entra en la carpeta `codigo/` desde la terminal. Por ejemplo, en Windows:

```powershell
cd $HOME\Documents\curso-ia\codigo
```

Y en macOS o Linux:

```bash
cd ~/Documentos/curso-ia/codigo
```

Ajusta la ruta a donde hayas descomprimido el material.

### Paso 3. Preparar el proyecto

Dentro de `codigo/`, escribe:

```bash
uv sync
```

Esta orden lee el fichero `.python-version`, descarga esa versión de Python si no la tienes, crea la
carpeta `.venv` con el entorno del proyecto e instala todas las bibliotecas del curso. La primera vez
tarda uno o dos minutos y muestra una lista de paquetes instalados. Las siguientes veces es casi
instantánea.

### Paso 4. Ejecutar tu primer programa

El curso incluye un programa de prueba. Ejecútalo con `uv run`, que usa el Python del proyecto:

```bash
uv run python 02-bases-tecnicas/01-python-para-ia/02-instalar-python-y-ejecutar-tu-primer-programa/hello.py
```

En Windows puedes escribir la ruta con `/` o con `\`: las dos funcionan. Verás algo así:

```text
¡Hola, Bestiario! Python 3.15.2 funciona en Windows.
Intérprete: C:\Users\tu-usuario\Documents\curso-ia\codigo\.venv\Scripts\python.exe
```

La segunda línea es la importante: dice que el programa lo ha ejecutado el Python de la carpeta
`.venv` del proyecto, no otro que tuvieras instalado. Este es el programa entero:

```python
import platform
import sys


def greeting() -> str:
    """Devuelve el saludo con la versión de Python y el sistema operativo."""
    version = platform.python_version()
    system = platform.system()
    return f"¡Hola, Bestiario! Python {version} funciona en {system}."


if __name__ == "__main__":
    print(greeting())
    # sys.executable dice qué intérprete ejecuta el programa: debe estar dentro de codigo/.venv
    print("Intérprete:", sys.executable)
```

Todavía no hace falta que lo entiendas. Al final del módulo podrás leer cada línea. Está en
[`codigo/02-bases-tecnicas/01-python-para-ia/02-instalar-python-y-ejecutar-tu-primer-programa/`](../../../codigo/02-bases-tecnicas/01-python-para-ia/02-instalar-python-y-ejecutar-tu-primer-programa/).

Para abrir la consola interactiva de la lección anterior, escribe `uv run python`, sin fichero. Sal
con `exit()`.

### Paso 5. Elegir un editor

Para escribir programas necesitas un editor de código: un programa como un procesador de textos, pero
pensado para código. Colorea las palabras del lenguaje, avisa de errores mientras escribes y te
deja ejecutar el programa sin salir de él.

> **Primer contacto: el editor.** Si no tienes ninguno, instala
> [Visual Studio Code](https://code.visualstudio.com/), gratuito y disponible en los tres sistemas.
> Abre con él la carpeta `codigo/` (menú "File" > "Open Folder") y ya puedes leer y editar los
> programas del curso. Otras opciones gratuitas son [PyCharm](https://www.jetbrains.com/pycharm/) y
> [Zed](https://zed.dev/). Cómo configurar el editor y usar su depurador lo verás en el Módulo 3, en
> [El editor y la depuración](../03-entorno-de-desarrollo/07-el-editor-y-la-depuracion.md) y
> [VS Code y sus alternativas hoy](../03-entorno-de-desarrollo/08-vs-code-y-sus-alternativas-hoy.md).

Un consejo: no uses el Bloc de notas ni un procesador de textos como Word. Cambian las comillas por
comillas tipográficas y Python no las entiende.

## Ejemplos

### En el proyecto conductor

La primera línea del programa de prueba saluda a *El Bestiario*. A partir de aquí, cada programa del
módulo trabaja con las fichas de criatura del canon, que están fuera de `codigo/`, en
[`proyectos/el-bestiario/criaturas/`](../../../proyectos/el-bestiario/criaturas/hidra.md). Si moviste
la carpeta `codigo/` fuera del material descomprimido, vuelve a ponerla en su sitio: los programas
buscan las fichas en esa ruta relativa.

### En el mundo real

Un equipo de datos con diez personas usa la misma técnica. El proyecto fija la versión de Python y la
lista exacta de bibliotecas, y quien se incorpora al equipo solo tiene que descargar el repositorio y
ejecutar `uv sync`. En lugar de una tarde configurando su equipo, tarda dos minutos, y su entorno es
idéntico al de sus compañeros.

### Contraejemplo o caso límite

Ejecutas `python hello.py` en lugar de `uv run python hello.py` y obtienes un error, o una versión de
Python distinta. Sin `uv run`, la terminal usa el Python que encuentre primero en tu sistema, que
puede no tener las bibliotecas del curso o, en Windows, abrir la tienda de Microsoft. En todo el curso,
ejecuta los programas con `uv run` desde la carpeta `codigo/`.

## Pruébalo

Sigue los cinco pasos de la lección. Tardarás entre 10 y 20 minutos. Al terminar, deberías poder
hacer estas tres comprobaciones:

1. `uv --version` responde con un número de versión.
2. El programa de prueba saluda y la ruta del intérprete contiene `.venv`.
3. Abres la carpeta `codigo/` en tu editor y ves el fichero `hello.py`.

Después, cambia "¡Hola, Bestiario!" por tu nombre en `hello.py`, guarda y vuelve a ejecutarlo. Si ves
tu nombre, ya has editado y ejecutado tu primer programa.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa uv para el proyecto del curso y para cualquier proyecto nuevo de Python: instala Python y las
  bibliotecas en una sola orden.
- Ejecuta siempre con `uv run` dentro del proyecto, para que el programa use su entorno.

**Cuándo no:**

- No instales bibliotecas en el Python de tu sistema: mezclas versiones entre proyectos y puedes
  estropear programas del propio sistema operativo.
- Si en tu empresa ya hay un gestor de entornos establecido, como conda o Poetry, sigue el del equipo:
  los conceptos de este módulo son los mismos.

## Resumen

- uv instala Python y las bibliotecas del proyecto, en las versiones exactas que fija el curso.
- Se instala con una orden en la terminal, distinta en Windows que en macOS y Linux.
- `uv sync`, dentro de `codigo/`, prepara el proyecto; `uv run python <ruta>` ejecuta un programa.
- Necesitas un editor de código, como VS Code, PyCharm o Zed; nunca un procesador de textos.

## Siguiente lección

[Valores, tipos y variables](03-valores-tipos-y-variables.md)
