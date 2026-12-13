---
id: 02-01-08
titulo: "Leer y escribir ficheros"
parte: 02
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-05, 02-01-06, 02-01-07]
volatilidad: estable
revisado: 2026-12
---

# Leer y escribir ficheros

## Qué vas a aprender

- Cómo indicar dónde está un fichero con `pathlib`, de forma que funcione en cualquier sistema.
- Cómo leer y escribir texto y datos en formato JSON.
- Cómo leer el *frontmatter* YAML de las fichas del canon y recorrer todas a la vez.

## La idea clave

Los datos de un programa desaparecen cuando termina; los ficheros permanecen. Leer un fichero es
convertir su texto en valores de Python, como listas y diccionarios, y escribirlo es lo contrario.
Formatos como JSON y YAML hacen esa conversión automática.

## Explicación

### Por qué ficheros

Hasta ahora, los datos de tus programas estaban escritos en el propio código: la fuerza de la hidra,
sus rasgos. Eso no escala. Los datos reales están en ficheros, bases de datos o servicios, y cambian
sin que cambie el programa. Las 22 fichas del canon son ficheros de texto en
[`proyectos/el-bestiario/criaturas/`](../../../proyectos/el-bestiario/criaturas/hidra.md): si alguien
añade una criatura, un programa que lee la carpeta la incluye sin tocar una línea de código.

### Rutas con `pathlib`

Para abrir un fichero hay que decir dónde está, con su **ruta**. El problema es que Windows separa las
carpetas con `\` y macOS y Linux con `/`. La biblioteca estándar de Python incluye `pathlib`, que
construye rutas válidas en cualquier sistema con el operador `/`:

```python
from pathlib import Path

canon_dir = Path("..") / "proyectos" / "el-bestiario" / "criaturas"
hydra_path = canon_dir / "hidra.md"
```

`Path` tiene métodos para casi todo: `hydra_path.exists()` dice si el fichero existe,
`hydra_path.name` da su nombre (`hidra.md`) y `canon_dir.glob("*.md")` devuelve todos los ficheros de
la carpeta que acaban en `.md`.

Una ruta como la de arriba es **relativa**: se cuenta desde la carpeta en la que está la terminal
cuando ejecutas el programa. Si la ejecutas desde otra carpeta, ya no encuentra el fichero. Para que un
programa encuentre sus datos esté donde esté la terminal, se parte de la ubicación del propio programa,
que Python guarda en la variable especial `__file__`:

```python
# Desde la carpeta del programa, subimos cuatro niveles hasta la raíz del curso
CANON_DIR = Path(__file__).resolve().parents[4] / "proyectos" / "el-bestiario" / "criaturas"
```

`resolve()` convierte la ruta en **absoluta**, la que empieza en la raíz del disco, y `parents[4]` sube
cuatro carpetas: de la de la lección a `01-python-para-ia`, `02-bases-tecnicas`, `codigo` y la raíz del
curso. Es lo que hacen todos los programas de este módulo.

### Leer y escribir texto

Con una ruta, leer un fichero de texto entero es una línea, y escribirlo, otra:

```python
text = hydra_path.read_text(encoding="utf-8")
Path("nota.txt").write_text("La hidra vive en una ciénaga.", encoding="utf-8")
```

Indica siempre `encoding="utf-8"`. La **codificación** dice cómo se guardan los caracteres en bytes, y
sin ella Windows puede usar otra distinta y estropear las tildes y las eñes. Si el fichero ya existe,
`write_text` lo sustituye sin avisar.

Para ficheros muy grandes, que no conviene cargar de golpe, existe `open()` con la instrucción `with`,
que lee línea a línea. La verás en el código de otros; para las fichas del canon no hace falta.

### JSON: datos que otros programas entienden

Un texto es solo una secuencia de caracteres. Para guardar listas y diccionarios y recuperarlos tal
cual, se usa un formato estructurado. El más común es **JSON**, que ya viste en [Listas y diccionarios](05-listas-y-diccionarios.md) y que se escribe
casi igual que los diccionarios y listas de Python, y es el formato en el que hablan las API, también
las de los LLM. La biblioteca estándar lo convierte en los dos sentidos:

```python
import json

summary = {"fiordos-grises": ["draugr", "troles", "lindworm"]}
text = json.dumps(summary, ensure_ascii=False, indent=2)   # de Python a texto JSON
data = json.loads(text)                                      # de texto JSON a Python
```

`dumps` significa "convertir a texto" y `loads`, "cargar desde texto". `ensure_ascii=False` deja las
tildes como están, en lugar de convertirlas en códigos, e `indent=2` añade saltos de línea y sangría
para que una persona pueda leerlo.

### YAML y el *frontmatter* de las fichas

Las fichas del canon empiezan con un bloque de datos entre dos líneas `---`, el ***frontmatter***,
escrito en **YAML**, otro formato de datos pensado para que lo escriban personas:

```yaml
id: hidra
nombre: "Hidra"
region: islas-aureas
tradicion:
  tipo: serpiente
  habitat: [cienaga]
  comportamiento: hostil
juego:
  fuerza: 9
  nivel_desafio: 16
```

La sangría marca qué datos van dentro de cuáles, y las listas van entre corchetes o con guiones. Para
leerlo, el curso usa la biblioteca PyYAML, que ya instalaste con `uv sync`. La función `read_card`
corta el texto por las líneas `---` y convierte el bloque de datos en un diccionario:

```python
import yaml

def read_card(path: Path) -> dict[str, Any]:
    """Lee el frontmatter YAML de una ficha y lo devuelve como diccionario."""
    text = path.read_text(encoding="utf-8")
    # La ficha empieza con "---", el frontmatter y otra línea "---"; después va el texto.
    _, frontmatter, _ = text.split("---", 2)
    return yaml.safe_load(frontmatter)
```

`split("---", 2)` parte el texto en tres trozos como máximo: lo que hay antes del primer `---` (nada),
el *frontmatter* y el resto. El guion bajo `_` es el nombre habitual para un valor que no vas a usar.
`safe_load` convierte el YAML en diccionarios y listas de Python sin ejecutar nada de lo que contenga.
`Any`, que se importa de `typing`, es la anotación para "cualquier tipo".

## Ejemplos

### En el proyecto conductor

Con `read_card`, leer todo el canon es un bucle sobre la carpeta. La plantilla de ficha empieza por
`_` precisamente para que los programas la salten:

```python
def read_canon(folder: Path = CANON_DIR) -> list[dict[str, Any]]:
    """Lee todas las fichas de la carpeta, salvo la plantilla, ordenadas por nombre de fichero."""
    cards = []
    for path in sorted(folder.glob("*.md")):
        if path.name.startswith("_"):  # _plantilla.md no es una criatura
            continue
        cards.append(read_card(path))
    return cards
```

El programa completo,
[`read_canon.py`](../../../codigo/02-bases-tecnicas/01-python-para-ia/08-leer-y-escribir-ficheros/read_canon.py),
lee las fichas, muestra las criaturas hostiles y guarda un resumen por región en `summary.json`. Las
fichas se leen de `proyectos/`, sin copiarlas: si el canon cambia, el programa lo ve. Ejecútalo desde
`codigo/`:

```bash
uv run python 02-bases-tecnicas/01-python-para-ia/08-leer-y-escribir-ficheros/read_canon.py
```

```text
He leído 22 fichas de C:\...\proyectos\el-bestiario\criaturas
- Anzû (tierra-entre-rios) es hostil
- Basilisco (islas-aureas) es hostil
[...]
- Zmey (bosques-de-abedul) es hostil
Resumen por región guardado en summary.json
```

Son diez criaturas hostiles de 22. En la lección [pandas: tablas de datos](20-pandas-tablas-de-datos.md)
harás este tipo de recuentos con una sola línea.

### En el mundo real

Una empresa recibe cada día un fichero JSON con los pedidos de su tienda en línea, que le envía la
plataforma de pago. Un programa lo lee con `json.loads`, comprueba los pedidos y escribe otro JSON con
los que tienen problemas, que lee el programa del equipo de atención al cliente. Los dos programas no
se conocen: solo comparten el formato del fichero.

### Contraejemplo o caso límite

Ejecutas un programa con una ruta relativa desde otra carpeta y obtienes
`FileNotFoundError: [Errno 2] No such file or directory: '../proyectos/...'`. El fichero existe, pero
la ruta se cuenta desde la carpeta de la terminal, no desde la del programa. Construir la ruta a partir
de `__file__` evita el problema.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa JSON para intercambiar datos con otros programas y con las API.
- Usa YAML para ficheros de datos o de configuración que escriben y leen personas.
- Construye las rutas con `pathlib` a partir de `__file__` cuando el programa tiene que encontrar sus
  datos.

**Cuándo no:**

- No escribas tú el JSON pegando textos: usa `json.dumps`, que pone bien las comillas y los caracteres
  especiales.
- Para tablas con miles de filas, un fichero CSV y pandas son más cómodos que JSON; para datos que
  varias personas modifican a la vez, una base de datos.

## Resumen

- `pathlib.Path` construye rutas que funcionan en cualquier sistema; parte de `__file__` para no
  depender de la carpeta de la terminal.
- `read_text` y `write_text`, siempre con `encoding="utf-8"`, leen y escriben texto.
- JSON convierte listas y diccionarios en texto y al revés con `json.dumps` y `json.loads`.
- El *frontmatter* de las fichas es YAML; `yaml.safe_load` lo convierte en un diccionario.

## Siguiente lección

[Errores y excepciones](09-errores-y-excepciones.md)
