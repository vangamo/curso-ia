---
id: 03-01-02
titulo: "Formatos de texto: CSV, JSON, YAML y TOML"
parte: 03
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-08]
volatilidad: estable
revisado: 2026-12
---

# Formatos de texto: CSV, JSON, YAML y TOML

## Qué vas a aprender

- Para qué sirve cada formato de texto: CSV para tablas, JSON y JSON Lines para datos con estructura,
  y YAML y TOML para configuración.
- Qué pierde cada formato por el camino, como los tipos en CSV, y qué trampas tiene YAML.
- Cómo se leen YAML y TOML desde Python.

## La idea clave

Un formato de texto se abre con cualquier editor y lo entiende cualquier programa, y por eso los datos
viajan en texto. Pero cada formato sirve para una cosa: **CSV** para tablas sencillas, **JSON** para
datos anidados y para las API, y **YAML** y **TOML** para que una persona escriba la configuración de un
programa. Elegir mal el formato es perder tipos, estructura o legibilidad.

## Explicación

En [Leer y escribir ficheros](../../02-bases-tecnicas/01-python-para-ia/08-leer-y-escribir-ficheros.md)
aprendiste a abrir ficheros y a leer CSV y JSON con Python. Aquí no repetimos cómo: vemos qué ofrece
cada formato y cuándo usarlo. El programa
[`text_formats.py`](../../../codigo/03-datos/01-ingenieria-de-datos/02-formatos-de-texto-csv-json-yaml-y-toml/text_formats.py)
lee los cuatro formatos con ficheros del curso. Desde `codigo/`:

```bash
uv run python 03-datos/01-ingenieria-de-datos/02-formatos-de-texto-csv-json-yaml-y-toml/text_formats.py
```

### CSV: una tabla en texto

Un fichero **CSV** (*comma-separated values*) es una tabla: una línea por fila, con los valores
separados por comas y, normalmente, una primera línea con los nombres de las columnas. Lo abre una hoja
de cálculo, lo exporta casi cualquier programa y se lee en una línea con pandas. Por eso es el formato
de intercambio más extendido.

Su sencillez tiene un precio:

- **No guarda tipos.** Todo es texto. Quien lee decide si `13` es un número y si `2025-09-22` es una
  fecha, y a veces se equivoca: un código postal como `08001` pierde el cero.
- **No admite estructura.** Una celda guarda un valor, no una lista. La salida del programa muestra la
  solución habitual, juntar la lista en un texto con otro separador:

  ```text
  id,nombre,rasgos,nivel_desafio
  cuelebre,Cuélebre,vuelo;guarda-tesoros,13
  ```

  Quien lea el fichero tiene que saber que `;` separa los rasgos.
- **No tiene un estándar estricto.** Hay ficheros con punto y coma en lugar de comas, con la coma
  decimal española, con otra codificación de caracteres o con comillas a medias.

### JSON y JSON Lines: datos con estructura

**JSON** guarda listas y diccionarios anidados, con tipos básicos: texto,
números, verdadero o falso y nulo. Es el formato de las API, como viste en
[HTTP, REST y JSON](../../02-bases-tecnicas/03-entorno-de-desarrollo/10-http-rest-y-json.md), y el
más cómodo para registros que no son una tabla plana, como una criatura con su lista de rasgos.

Para guardar muchos registros, un solo documento JSON tiene un problema: para añadir uno hay que
reescribir el fichero entero, y para leer uno hay que cargarlos todos. **[JSON
Lines](../../glosario.md#j)** lo resuelve con una regla sencilla: un registro JSON completo por línea.

```text
{"id": "cuelebre", "nombre": "Cuélebre", "rasgos": ["vuelo", "guarda-tesoros"], "nivel_desafio": 13}
```

Se añaden registros al final sin tocar lo anterior y se leen de uno en uno, así que es habitual en
ficheros de registro y en conjuntos de datos para entrenar modelos. Sus ficheros suelen acabar en
`.jsonl`.

### YAML y TOML: configuración para personas

Ya has usado estos dos formatos sin que nadie te los explicara: el *frontmatter* de las fichas y los
`compose.yaml` de Docker son **[YAML](../../glosario.md#y)**, y `pyproject.toml` es
**[TOML](../../glosario.md#t)**. Los dos están pensados para que una persona los escriba y los lea, con
comentarios y sin llaves ni comillas por todas partes. Por eso se usan para **configurar** programas,
no para guardar datos.

**YAML** marca la estructura con la sangría, siempre con espacios:

```yaml
juego:            # un diccionario dentro de otro
  fuerza: 9
  rasgos: [vuelo, guarda-tesoros]   # una lista en una línea
  habitat:                          # una lista en varias líneas
    - cueva
    - rio-lago
```

Su comodidad tiene trampas: YAML convierte solo los valores sin comillas en el tipo que le parece. Esto
devuelve PyYAML, la biblioteca que usa el curso:

```text
YAML sin comillas:
  python: 3.1
  pais: False
  hora: 750
  codigo: 493
```

La versión `3.10` se lee como el número 3,1; `no` (el código de Noruega, por ejemplo) se lee como falso;
`12:30` se lee como minutos en base 60, y `0755`, como un número en octal. La regla práctica: **pon
entre comillas cualquier texto que pueda parecer otra cosa**. Las versiones de las imágenes de Docker,
por ejemplo, siempre van entre comillas.

**TOML** organiza la configuración en secciones, entre corchetes, con claves y valores de tipo claro:
el texto siempre va entre comillas, así que no hay sorpresas. Este es un extracto simplificado del
`pyproject.toml` del curso:

```toml
[project]
name = "curso-ia-avanzada"
requires-python = ">=3.12"
dependencies = ["pandas>=3.1", "pyyaml>=6.0"]

[dependency-groups]
dbt = ["dbt-duckdb>=1.11"]
```

Es más verboso que YAML para estructuras muy anidadas, y por eso cada formato tiene su terreno: TOML
domina en la configuración de proyectos de Python y de Rust; YAML, en Docker, Kubernetes, las
herramientas de integración continua y casi todas las herramientas de datos de este módulo.

### Leerlos desde Python

Python trae `tomllib` en su biblioteca estándar, y PyYAML ya está en el proyecto del curso:

```python
import tomllib
import yaml

with open(path, "rb") as file:    # tomllib pide el fichero en modo binario
    project = tomllib.load(file)

card = yaml.safe_load(frontmatter)  # safe_load: nunca yaml.load con ficheros de otros
```

`yaml.safe_load` solo crea listas, diccionarios y valores básicos. La función `yaml.load`, sin
`safe_`, puede crear objetos de Python arbitrarios, y con un fichero malicioso eso es ejecutar código
ajeno. El programa da esto:

```text
YAML (frontmatter de la ficha del cuélebre):
  rasgos: ['vuelo', 'guarda-tesoros'] -> list
  fuerza: 9 -> int

TOML (codigo/pyproject.toml):
  nombre: curso-ia-avanzada
  Python: >=3.12
  dependencias: 16
  grupos opcionales: ['bigquery', 'dbt', 'dev']
```

`tomllib` solo lee. Para escribir TOML hace falta una biblioteca aparte, aunque casi nunca lo
necesitarás: la configuración la escriben las personas.

## Ejemplos

### En el proyecto conductor

*El Bestiario* usa los cuatro formatos, cada uno en su sitio:

- **YAML** en las fichas, que escribe una persona, y en `fuentes.yaml`, la configuración del *pipeline*
  de la práctica, que dice qué elemento de Wikidata corresponde a cada criatura.
- **JSON** en las respuestas de la API de Wikidata y en la copia que guarda el *pipeline*.
- **CSV** en el catálogo final, para quien quiera abrirlo en una hoja de cálculo.
- **TOML** en el `pyproject.toml` del proyecto de código.

El catálogo también se guarda en un formato que no es de texto, [Parquet](../../glosario.md#p), por las razones de la lección
siguiente.

### En el mundo real

Una empresa de reparto recibe los pedidos de sus clientes por una API, en JSON, y los guarda tal cual
en ficheros JSON Lines, uno por día. Cada mañana exporta a CSV el resumen del día anterior para el
departamento de finanzas, que lo abre en una hoja de cálculo. Y la dirección de la base de datos, el
horario del proceso y las alertas están en un fichero YAML que el equipo cambia sin tocar el código.

### Contraejemplo o caso límite

Un equipo guarda la lista de sus 40.000 clientes en un YAML, porque así "se lee bien". Ahora el
fichero tarda en cargarse, nadie lo lee a mano y un cliente de Noruega aparece con el país `False`.
YAML y TOML no están hechos para miles de registros: para eso están CSV, JSON Lines o una base de
datos.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa CSV para tablas planas que otras personas abrirán en una hoja de cálculo.
- Usa JSON para datos anidados y para hablar con API, y JSON Lines para muchos registros que se
  añaden con el tiempo.
- Usa YAML o TOML para la configuración que escribe una persona. En proyectos de Python, TOML.

**Cuándo no:**

- No uses CSV si necesitas conservar tipos o listas sin ambigüedad: usa Parquet (lección 03) o JSON.
- No guardes datos en YAML o TOML: son para configuración.
- No leas YAML de otros con `yaml.load`: usa siempre `yaml.safe_load`.

## Resumen

- CSV guarda tablas en texto: universal, pero sin tipos ni listas y sin un estándar estricto.
- JSON guarda datos anidados con tipos básicos; JSON Lines pone un registro por línea, para añadir y
  leer de uno en uno.
- YAML y TOML son formatos de configuración, hechos para que los escriba una persona.
- YAML convierte solos los valores sin comillas: pon entre comillas lo que pueda parecer otra cosa.
- En Python, `tomllib` lee TOML y `yaml.safe_load` lee YAML de forma segura.

## Siguiente lección

[Formatos columnares: Parquet](03-formatos-columnares-parquet.md)
