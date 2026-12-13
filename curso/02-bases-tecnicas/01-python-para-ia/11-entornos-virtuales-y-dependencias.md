---
id: 02-01-11
titulo: "Entornos virtuales y dependencias"
parte: 02
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-10]
volatilidad: estable
revisado: 2026-12
---

# Entornos virtuales y dependencias

## Qué vas a aprender

- Por qué dos proyectos de Python en el mismo equipo pueden estorbarse, y qué es un entorno virtual.
- Qué son las dependencias de un proyecto y por qué se fijan sus versiones con un fichero de bloqueo.
- Cómo reconocer las herramientas clásicas, `venv`, `pip` y `requirements.txt`, cuando las encuentres.

## La idea clave

Cada proyecto necesita sus bibliotecas en sus versiones. Un **[entorno virtual](../../glosario.md#e)**
es una instalación de Python aislada para un solo proyecto, y un **[fichero de
bloqueo](../../glosario.md#f)** apunta la versión exacta de cada biblioteca. Con los dos, el proyecto
funciona igual en tu equipo, en el de un compañero y dentro de un año.

## Explicación

### El problema: una biblioteca, dos versiones

Imagina dos proyectos en tu equipo. El primero se escribió hace dos años con la versión 1 de una
biblioteca de datos. El segundo, nuevo, necesita la versión 3, que cambió el nombre de varias
funciones. Si las bibliotecas se instalan en un único sitio para todo el equipo, solo puede haber una
versión: instalar la 3 para el proyecto nuevo rompe el antiguo, y volver a la 1 rompe el nuevo.

Hay un segundo problema. El proyecto funciona en tu equipo, se lo pasas a un compañero, instala las
bibliotecas y no funciona. Entre tanto ha salido una versión nueva de una de ellas, y él ha instalado
esa. Nadie ha tocado el código, pero el programa ya no es el mismo. Es el clásico "en mi máquina
funciona".

### Dependencias

Las bibliotecas de terceros que necesita un proyecto son sus **[dependencias](../../glosario.md#d)**.
El proyecto del curso depende, por ejemplo, de PyYAML para leer las fichas y de los SDK de los
proveedores para llamar a los LLM.

Pero las dependencias tienen a su vez dependencias. El SDK de un proveedor usa una biblioteca para las
peticiones HTTP, que usa otra para los certificados de seguridad, que usa otra... Al final, las diez
dependencias que declaras tú arrastran cincuenta o cien. Son las **dependencias transitivas**, y
cualquiera de ellas puede cambiar de versión y romper tu programa.

Por eso un proyecto bien gestionado distingue dos listas:

1. **Las dependencias directas**, las que tú pides, con un margen de versiones aceptable: "PyYAML 6.0 o
   posterior". Las escribes tú, en un fichero de proyecto.
2. **El bloqueo**: la versión exacta de **todas** las bibliotecas, directas y transitivas, que se
   instalaron cuando se comprobó que el proyecto funcionaba. Lo genera la herramienta, no se edita a
   mano.

Quien instala el proyecto a partir del fichero de bloqueo obtiene exactamente las mismas versiones que
tú, aunque hayan salido otras nuevas. Para actualizar, se pide a la herramienta que busque versiones
nuevas dentro de los márgenes, se prueba el proyecto y se guarda el bloqueo nuevo.

### Entornos virtuales: un Python por proyecto

Un **entorno virtual** es una carpeta con su propio intérprete de Python, o un enlace a él, y su propio
espacio para bibliotecas. Las que instalas en un entorno no se ven desde otro. El proyecto antiguo
tiene su entorno con la versión 1, el nuevo tiene el suyo con la 3, y no se estorban.

```mermaid
flowchart TB
    S["Python del sistema<br/>(no se toca)"]
    subgraph A["Proyecto antiguo"]
        A1[".venv<br/>biblioteca v1"]
    end
    subgraph B["Proyecto del curso"]
        B1[".venv<br/>PyYAML, NumPy, SDK..."]
    end
    S -.-> A1
    S -.-> B1
```

El entorno virtual suele estar en una carpeta llamada `.venv` dentro del proyecto. No se comparte ni se
sube al repositorio: es desechable. Si se estropea, se borra y se vuelve a crear a partir del fichero
de proyecto y el bloqueo. Lo que se comparte son esos dos ficheros.

Cuando ejecutas un programa, lo importante es qué intérprete lo ejecuta, porque decide qué bibliotecas
ve. El programa de prueba de la lección
[Instalar Python y ejecutar tu primer programa](02-instalar-python-y-ejecutar-tu-primer-programa.md)
mostraba la ruta del intérprete precisamente para comprobar que era el de `.venv`.

### Las herramientas clásicas

Estas ideas llevan muchos años en Python, y hay varias herramientas que las aplican. Las que más vas a
encontrar en proyectos ajenos y en tutoriales son las que vienen con el propio Python:

| Herramienta | Qué hace | Ejemplo |
| --- | --- | --- |
| `venv` | Crea un entorno virtual | `python -m venv .venv` |
| Activar el entorno | Hace que la terminal use el Python del entorno | `source .venv/bin/activate` (macOS y Linux) o `.venv\Scripts\activate` (Windows) |
| `pip` | Instala bibliotecas en el entorno activo | `pip install pyyaml` |
| `requirements.txt` | Lista de dependencias, una por línea, a veces con versión exacta | `pyyaml==6.0.2` |

Con estas herramientas, el flujo clásico es: crear el entorno, activarlo, instalar con
`pip install -r requirements.txt` y ejecutar con `python programa.py`. Funciona, pero cada paso es
manual, es fácil olvidar activar el entorno e instalar en el Python del sistema, y un
`requirements.txt` escrito a mano no suele recoger las dependencias transitivas.

El estándar moderno es un fichero **`pyproject.toml`**, que describe el proyecto: su nombre, la versión
de Python que necesita y sus dependencias directas. Lo leen casi todas las herramientas actuales. Junto
a él, cada herramienta genera su propio fichero de bloqueo.

El curso usa uv, que hace todos estos pasos con una sola orden y genera el bloqueo automáticamente. Lo
verás en la siguiente lección, [Gestionar dependencias con uv](12-gestionar-dependencias-con-uv.md),
junto con sus equivalencias con `pip`.

## Ejemplos

### En el proyecto conductor

El proyecto `codigo/` del curso declara sus dependencias directas en `pyproject.toml`: unas pocas
líneas como `pyyaml>=6.0` o `numpy>=2.5`. Su fichero de bloqueo, `uv.lock`, tiene en cambio miles de
líneas, porque fija la versión exacta de más de cien bibliotecas, con una huella de cada fichero para
comprobar que no se ha alterado. Cuando el autor del curso comprobó las prácticas, lo hizo con esas
versiones, y son las mismas que tú instalaste con `uv sync`.

### En el mundo real

Un equipo publica un servicio que clasifica incidencias con un LLM. Funciona durante meses hasta que,
en un despliegue rutinario, falla al arrancar. Nadie había tocado el código: el servidor instaló una
versión nueva del SDK del proveedor, que había cambiado el nombre de un parámetro. Con un fichero de
bloqueo, el despliegue habría instalado la versión probada, y la actualización del SDK habría sido una
decisión consciente, con sus pruebas.

### Contraejemplo o caso límite

Bloquear versiones no es "no actualizar nunca". Un bloqueo que nadie revisa en dos años deja el
proyecto con bibliotecas que tienen fallos de seguridad conocidos y que ya no funcionan con las API
actuales. El bloqueo da control sobre cuándo se actualiza, no permiso para no hacerlo.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Crea un entorno virtual para cada proyecto, por pequeño que sea.
- Guarda un fichero de bloqueo en todo proyecto que vaya a ejecutar otra persona u otra máquina.
- Actualiza las dependencias a propósito, de vez en cuando, y prueba el proyecto después.

**Cuándo no:**

- No instales bibliotecas en el Python del sistema.
- No compartas ni subas la carpeta del entorno virtual: se reconstruye desde el proyecto y el bloqueo.
- No edites a mano el fichero de bloqueo: lo genera la herramienta.

## Resumen

- Las dependencias son las bibliotecas que necesita el proyecto; arrastran otras, las transitivas.
- Un entorno virtual aísla las bibliotecas de cada proyecto en su propia carpeta, normalmente `.venv`.
- El fichero de proyecto declara las dependencias directas; el de bloqueo fija la versión exacta de
  todas.
- `venv`, `pip` y `requirements.txt` son las herramientas clásicas; `pyproject.toml` es el estándar
  moderno para describir el proyecto.

## Siguiente lección

[Gestionar dependencias con uv](12-gestionar-dependencias-con-uv.md)
