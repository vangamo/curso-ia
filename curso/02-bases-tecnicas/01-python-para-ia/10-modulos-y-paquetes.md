---
id: 02-01-10
titulo: "Módulos y paquetes"
parte: 02
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-07]
volatilidad: estable
revisado: 2026-12
---

# Módulos y paquetes

## Qué vas a aprender

- Cómo usar código de otros ficheros con `import`, empezando por la biblioteca estándar de Python.
- Cómo partir tu programa en módulos propios y para qué sirve `if __name__ == "__main__"`.
- Cómo está organizada la carpeta `codigo/` del curso y por qué todos los programas pueden importar
  `comun`.

## La idea clave

Un **módulo** es un fichero `.py` cuyas funciones y variables puedes usar desde otro con `import`. Un
**paquete** es una carpeta de módulos. Así se reparte un programa grande en piezas, y así usas el
trabajo de otros, desde la biblioteca estándar hasta el código común del curso.

## Explicación

### El problema: un solo fichero que no para de crecer

Los programas de este módulo tienen unas decenas de líneas. Uno real tiene miles. En un único fichero
sería imposible orientarse, y además muchas funciones, como `read_card`, son útiles en varios
programas. Copiarlas tiene el mismo problema que copiar código dentro de un programa: un arreglo en una
copia no llega a las demás.

Python resuelve esto con los módulos: cada fichero `.py` es un módulo, y otro fichero puede usar lo que
define.

### `import`: traer código de otro módulo

Ya lo has hecho varias veces:

```python
import json
from pathlib import Path
from comun.llm import ask
```

Hay dos formas:

- **`import json`** trae el módulo entero. Usas lo que contiene con un punto: `json.dumps(...)`. Queda
  claro de dónde viene cada cosa.
- **`from pathlib import Path`** trae un nombre concreto del módulo, que usas directamente: `Path(...)`.
  Es más corto cuando lo usas mucho.

Las importaciones van al principio del fichero. Cuando Python ejecuta un `import`, busca el módulo,
ejecuta su código una vez y te da acceso a lo que ha definido.

Si un nombre es largo o choca con otro, puedes renombrarlo con `as`. Es una convención tan extendida
que la verás en todo el código de datos: `import numpy as np` e `import pandas as pd`.

### La biblioteca estándar

Python trae de serie cientos de módulos, la **biblioteca estándar**, que funcionan sin instalar nada.
Ya has usado algunos:

| Módulo | Para qué | Lo usaste en |
| --- | --- | --- |
| `pathlib` | Rutas de ficheros y carpetas | [Leer y escribir ficheros](08-leer-y-escribir-ficheros.md) |
| `json` | Leer y escribir JSON | [Leer y escribir ficheros](08-leer-y-escribir-ficheros.md) |
| `time` | Esperar, medir tiempos | [Errores y excepciones](09-errores-y-excepciones.md) |
| `platform`, `sys` | Datos del sistema y del intérprete | [Instalar Python](02-instalar-python-y-ejecutar-tu-primer-programa.md) |
| `random` | Números aleatorios | El Módulo 4, con las semillas |
| `datetime` | Fechas y horas | — |

Antes de escribir algo general, como leer un CSV o calcular una fecha dentro de diez días, busca si la
biblioteca estándar ya lo hace. Casi siempre es así.

Lo que no está en la biblioteca estándar, como PyYAML, NumPy o los SDK de los proveedores, son
**bibliotecas de terceros**: hay que instalarlas. En el curso las instala `uv sync`, y en la lección
[Entornos virtuales y dependencias](11-entornos-virtuales-y-dependencias.md) verás cómo se gestionan.

### Tus propios módulos

Cualquier fichero `.py` tuyo es un módulo. Si en una carpeta tienes `canon.py` con la función
`read_card`, otro fichero de la misma carpeta la usa así:

```python
from canon import read_card
```

El nombre del módulo es el del fichero sin `.py`. Python busca los módulos en la carpeta del programa
que ejecutas, en la biblioteca estándar y en las bibliotecas instaladas del entorno.

### `if __name__ == "__main__"`

Al importar un módulo, Python ejecuta todo su código. Si `canon.py` termina con unas líneas que leen
todas las fichas y las imprimen, esas líneas se ejecutarían también al importarlo desde otro
programa, que solo quería la función.

La solución está al final de todos los programas del curso:

```python
if __name__ == "__main__":
    cards = read_canon()
    print(f"He leído {len(cards)} fichas")
```

Python da a cada módulo una variable `__name__`. Vale `"__main__"` cuando el fichero es el programa que
has ejecutado, y el nombre del módulo cuando otro lo importa. Con esa condición, el bloque solo se
ejecuta si lanzas el fichero directamente: el mismo fichero sirve como programa y como módulo. Así es
como las pruebas, que verás en la lección
[Comprobar tu código con pruebas](18-comprobar-tu-codigo-con-pruebas.md), pueden importar las funciones
de un programa sin ejecutarlo.

### Paquetes: carpetas de módulos

Cuando hay muchos módulos, se agrupan en carpetas. Una carpeta de módulos que se puede importar es un
**paquete**, y se suele marcar con un fichero `__init__.py`, aunque esté vacío. Los módulos de dentro
se importan con un punto: `from comun.llm import ask` significa "del módulo `llm` del paquete `comun`".

Las bibliotecas grandes son paquetes con subpaquetes: `from google.genai import types` entra en el
paquete `google`, su subpaquete `genai` y el módulo `types`.

### Cómo está organizada la carpeta `codigo/`

Ya puedes entender la organización del código del curso:

```text
codigo/
├── pyproject.toml        ← el proyecto: versión de Python y dependencias
├── uv.lock               ← las versiones exactas de todo
├── .env                  ← tus claves (no se comparte)
├── comun/                ← paquete con el código común
│   ├── __init__.py
│   └── llm.py            ← la capa de proveedores: ask() y chat()
└── 02-bases-tecnicas/
    └── 01-python-para-ia/
        ├── 08-leer-y-escribir-ficheros/
        │   ├── read_canon.py
        │   └── test_read_canon.py
        └── ...
```

Las carpetas de las lecciones empiezan por un número y llevan guiones, como `08-leer-y-escribir-ficheros`.
Python no admite esos nombres en un `import`, así que no son paquetes: cada lección es una carpeta con
programas independientes, que se ejecutan con `uv run python <ruta>`.

`comun`, en cambio, sí es un paquete, y el proyecto lo declara en `pyproject.toml`. Por eso `uv sync`
lo instala en el entorno como si fuera una biblioteca más, y cualquier programa, esté en la carpeta que
esté, puede escribir `from comun.llm import ask`. Es lo que hiciste en
[Tu primera llamada a un LLM](04-tu-primera-llamada-a-un-llm.md) sin saber cómo funcionaba.

## Ejemplos

### En el proyecto conductor

La práctica del módulo, [Programa tu bucle agéntico](22-programa-tu-bucle-agentico.md), combina los
tres orígenes de módulos en sus primeras líneas:

```python
import sys                     # biblioteca estándar
from pathlib import Path       # biblioteca estándar

import yaml                    # biblioteca de terceros, instalada por uv

from comun.llm import chat, tool_result   # código común del curso
```

La convención es ponerlos en ese orden, en tres grupos separados por una línea en blanco: así ves de
un vistazo qué necesita el programa y qué hay que instalar.

### En el mundo real

Un equipo que construye un asistente interno separa su código en paquetes: `connectors` para hablar
con el CRM y la base de conocimiento, `prompts` para las plantillas, `agent` para el bucle y `api` para
el servicio web. Cada persona trabaja en un paquete sin pisar a las demás, y las pruebas de cada uno
se ejecutan por separado.

### Contraejemplo o caso límite

Creas un fichero de pruebas llamado `json.py` en tu carpeta. Desde ese momento, cualquier `import json`
de un programa de esa carpeta importa tu fichero en lugar del módulo de la biblioteca estándar, porque
Python busca primero en la carpeta del programa, y aparecen errores incomprensibles como
`AttributeError: module 'json' has no attribute 'dumps'`. No llames a tus ficheros como módulos de la
biblioteca estándar o de bibliotecas que uses: `json`, `random`, `yaml`, `numpy`...

## Cuándo sí / cuándo no

**Cuándo sí:**

- Separa en un módulo propio las funciones que usan varios programas.
- Usa `if __name__ == "__main__"` en todo fichero que sea a la vez programa y módulo.
- Busca en la biblioteca estándar antes de escribir algo general o de instalar una biblioteca.

**Cuándo no:**

- No partas en módulos un programa pequeño que se lee bien en un fichero.
- No uses `from modulo import *`, que trae todos los nombres de golpe: ya no sabes de dónde viene cada
  uno.

## Resumen

- Un módulo es un fichero `.py`; un paquete, una carpeta de módulos. Se usan con `import`.
- La biblioteca estándar viene con Python; las de terceros se instalan con el gestor de dependencias.
- `if __name__ == "__main__"` hace que un fichero sirva como programa y como módulo.
- En el curso, cada lección es una carpeta de programas independientes, y `comun` es un paquete
  instalado que cualquier programa puede importar.

## Siguiente lección

[Entornos virtuales y dependencias](11-entornos-virtuales-y-dependencias.md)
