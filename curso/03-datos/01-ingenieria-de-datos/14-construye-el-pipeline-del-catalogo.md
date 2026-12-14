---
id: 03-01-14
titulo: "Construye el pipeline del catálogo"
parte: 03
modulo: 01
nivel: intermedio
tipo: practica
esencial: pendiente
prerrequisitos: [03-01-03, 03-01-05, 03-01-06, 03-01-08, 02-01-18]
volatilidad: estable
revisado: 2026-12
---

# Construye el pipeline del catálogo

## Qué vas a aprender

- Cómo se organiza un *pipeline* real en cuatro pasos separados (extraer, transformar, validar y
  cargar), cada uno una función que se puede probar sola.
- Cómo se une el canon de *El Bestiario* con Wikidata y se escribe el catálogo en Parquet, en CSV y en
  una base de DuckDB.
- Cómo se prueba un *pipeline* sin red y cómo se añade una regla de calidad nueva.

## La idea clave

Un buen *pipeline* no es un programa largo que hace todo de una vez: son pasos pequeños, cada uno una
función que recibe datos y devuelve datos, sin estado oculto. Así cada paso se prueba por separado, un
orquestador puede ejecutarlos como tareas y quien lo lee entiende dónde está cada cosa. El del catálogo
lee las fichas y la copia de Wikidata, las une, comprueba la calidad y, solo si no hay errores, escribe
el catálogo que usarán los módulos siguientes.

## Explicación

### Lo que construye

El *pipeline* está en
[`pipeline.py`](../../../codigo/03-datos/01-ingenieria-de-datos/14-construye-el-pipeline-del-catalogo/pipeline.py),
en la carpeta de la lección, junto a sus dos ficheros de entrada: `fuentes.yaml`, con el identificador
de Wikidata de cada criatura, y `wikidata.json`, la copia guardada de lo descargado. Es un ETL, como
viste en la lección 06: transforma en Python y carga el resultado limpio.

```mermaid
flowchart LR
    fichas["Fichas del canon<br/>(YAML)"] --> ext["1. Extraer"]
    fuentes["fuentes.yaml"] --> ext
    copia["wikidata.json"] --> ext
    ext --> tra["2. Transformar"]
    tra --> val{"3. Validar"}
    val -- "errores" --> stop["Se detiene<br/>sin escribir nada"]
    val -- "sin errores" --> car["4. Cargar"]
    car --> out[("proyectos/el-bestiario/datos/<br/>catalogo.parquet, .csv y .duckdb")]
```

El resultado se guarda en
[`proyectos/el-bestiario/datos/`](../../../proyectos/el-bestiario/datos/README.md), no en la carpeta de
la lección, porque es material común del proyecto: lo leerán los Módulos 2 a 6 y la Parte IV. El
Parquet y el CSV se guardan en el repositorio, porque son pequeños y siempre salen iguales; la base de
DuckDB no, porque es binaria, depende de la versión de DuckDB y se regenera en un momento.

### Paso 1: extraer

La función `extract` lee las tres entradas y las devuelve tal cual, sin cambiar nada:

```python
def extract(canon_dir: Path = CANON_DIR, sources_file: Path = SOURCES_FILE,
            snapshot_file: Path = SNAPSHOT_FILE) -> tuple[list[dict[str, Any]], dict[str, str | None], dict[str, Any]]:
    """Paso 1: lee las tres entradas del pipeline: las fichas, las fuentes y la copia de Wikidata."""
    return read_cards(canon_dir), read_sources(sources_file), read_snapshot(snapshot_file)
```

`read_cards` es la misma lectura del *frontmatter* que usaste en la Parte II, saltando la plantilla.
Solo lee: el *pipeline* nunca escribe en las fichas del canon. La copia de Wikidata se lee del disco;
cómo se descarga y se actualiza lo viste en la lección 05.

### Paso 2: transformar

`transform` convierte cada ficha en una fila. **Aplana** el *frontmatter*: los datos de `tradicion` y
`juego`, que están anidados, pasan a ser columnas. Después **une** las dos fuentes por el `id` de la
criatura: busca en `fuentes.yaml` su identificador de Wikidata y, con él, sus datos en la copia.

```python
qid = sources.get(card.get("id"))
element = elements.get(qid, {}) if qid else {}
```

Si una criatura no tuviera identificador, `element` sería un diccionario vacío y sus columnas de
Wikidata quedarían vacías, sin romper nada. Al final **fija los tipos**: los atributos pasan a `Int64`,
el tipo entero de pandas que admite huecos, y las filas se ordenan por `id` para que el resultado sea
siempre el mismo. El catálogo tiene 22 filas y 22 columnas, descritas en el
[`README.md` de los datos](../../../proyectos/el-bestiario/datos/README.md).

### Paso 3: validar

`validate` aplica las reglas de la lección 08 y devuelve un informe con errores y avisos. No lanza
excepciones ni escribe nada: solo informa. Quien decide qué hacer es la función que ejecuta el
*pipeline* completo.

### Paso 4: cargar

`load` escribe el catálogo en tres formatos:

- **Parquet**, con las listas como listas y los tipos guardados;
- **CSV**, con las listas convertidas en texto separado por `;` y finales de línea fijos, para que el
  fichero sea igual en Windows y en Linux;
- **DuckDB**, con una tabla `catalogo` creada a partir del Parquet.

Cada carga **sobrescribe** el resultado anterior (`CREATE OR REPLACE TABLE`, en DuckDB), así que el paso
es idempotente: repetirlo deja lo mismo.

### El *pipeline* completo

`run` encadena los cuatro pasos y es la única que decide detenerse:

```python
def run(canon_dir: Path = CANON_DIR, sources_file: Path = SOURCES_FILE,
        snapshot_file: Path = SNAPSHOT_FILE, output_dir: Path = OUTPUT_DIR) -> tuple[pd.DataFrame, QualityReport]:
    """Ejecuta los cuatro pasos en orden. Si la validación encuentra errores, no carga nada."""
    cards, sources, wikidata = extract(canon_dir, sources_file, snapshot_file)
    table = transform(cards, sources, wikidata)
    report = validate(table)
    if report.errors:
        raise DataQualityError("\n".join(report.errors))
    load(table, output_dir)
    return table, report
```

Todas las rutas son parámetros con un valor por defecto. Por eso las pruebas pueden ejecutar el
*pipeline* entero escribiendo en una carpeta temporal, sin tocar el catálogo de verdad.

### Las pruebas

`test_pipeline.py` tiene 11 pruebas, que se ejecutan sin red. Comprueban, entre otras cosas:

- cada paso con datos pequeños, como una ficha que se aplana y se une con Wikidata;
- que la validación encuentra los errores de unos datos estropeados a propósito;
- que, con errores, el *pipeline* no escribe nada;
- que el *pipeline* completo, en una carpeta temporal, da exactamente el catálogo guardado en el
  repositorio y deja las fichas del canon sin cambios;
- que la descarga de Wikidata, simulada con un servidor falso, se queda solo con lo necesario y espera
  si la API responde 429.

## Ejemplos

### En el proyecto conductor

Esta práctica es el proyecto conductor: el catálogo que construyes es el conjunto de datos de *El
Bestiario* para el resto de la Parte III y para la Parte IV, donde entrenarás modelos que predicen el
nivel de desafío a partir de los atributos.

### En el mundo real

En una empresa, este mismo trabajo lo harían las herramientas de la lección 07: un conector o dlt para
extraer de las fuentes, modelos de dbt para transformar y validar dentro del almacén, y un orquestador
para ejecutarlo cada noche. La estructura sería la misma: pasos separados, una barrera de calidad antes
de cargar y pruebas.

### Contraejemplo o caso límite

La primera idea para un *pipeline* suele ser un solo programa que lee, limpia y escribe en un bucle, y
que imprime algo si ve un problema. Funciona el primer día. El día que algo falla, ha escrito la mitad
del catálogo, nadie sabe qué paso falló y no hay forma de probar una parte sin ejecutarlo todo.

## Pruébalo

Tiempo estimado: unos 60 minutos.

> **Si trabajas con tu propio mundo...**
> Esta práctica usa criaturas y datos concretos del canon. Tendrás que adaptarla a tu versión.

**1. Ejecuta el *pipeline*.** Desde `codigo/`:

```bash
uv run python 03-datos/01-ingenieria-de-datos/14-construye-el-pipeline-del-catalogo/pipeline.py
```

Tarda un par de segundos y termina así, seguido de los 9 avisos que viste en la lección 08:

```text
Catálogo escrito en ...\proyectos\el-bestiario\datos: 22 criaturas, 22 columnas
Informe de calidad: 0 errores, 9 avisos
  aviso: anzu: Wikidata no tiene su descripción en castellano
```

**2. Comprueba que es reproducible.** Ejecuta `git status`. El Parquet y el CSV que acabas de escribir
son idénticos, byte a byte, a los del repositorio, así que Git no ve ningún cambio; la base de DuckDB no
aparece, porque está en el `.gitignore`. Tampoco ha cambiado ninguna ficha del canon.

**3. Mira el resultado.** Consulta la base que acabas de crear con lo que aprendiste en la lección 04.
Desde `codigo/`:

```bash
uv run python -c "import duckdb; print(duckdb.connect('../proyectos/el-bestiario/datos/catalogo.duckdb').sql('SELECT nombre, nombre_es_wikidata, parte_de_wikidata FROM catalogo LIMIT 5'))"
```

Abre también `catalogo.csv` en una hoja de cálculo y compara cómo se ven las listas en cada formato.

**4. Ejecuta las pruebas:**

```bash
uv run pytest 03-datos/01-ingenieria-de-datos/14-construye-el-pipeline-del-catalogo
```

Deben pasar las 11.

**5. Añade una regla de calidad.** Seis criaturas, entre ellas el trasgu y el lindworm, no tienen
ningún rasgo: su lista está vacía. No es un error, pero quien prepara una partida querría saberlo. Añade a `validate` un aviso para las criaturas
sin rasgos, con el mismo estilo que los demás:

```python
if len(row["rasgos"]) == 0:
    report.warnings.append(f"{name}: no tiene ningún rasgo")
```

Ejecuta el *pipeline*: ahora debe dar 15 avisos, 6 de ellos nuevos. Después escribe una prueba para tu regla en
`test_pipeline.py`, siguiendo el ejemplo de `test_warnings_do_not_stop_but_are_reported`, y comprueba
que falla si quitas la regla y pasa si la pones. Cuando termines, puedes dejar la regla o deshacer el
cambio con `git checkout` sobre los dos ficheros.

**6. Opcional: actualiza la copia de Wikidata.** Necesita conexión:

```bash
uv run python 03-datos/01-ingenieria-de-datos/14-construye-el-pipeline-del-catalogo/pipeline.py --actualizar-wikidata
```

Revisa con `git diff` qué ha cambiado en `wikidata.json` y en el catálogo. Si alguien ha añadido en
Wikidata alguna de las descripciones que faltaban, verás desaparecer su aviso. Si no quieres conservar
los cambios, deshazlos con `git checkout`.

> **En tu empresa, esto es...**
> El *pipeline* que carga cada noche el catálogo de productos de una tienda: lee los productos del
> programa de gestión y los completa con datos de un proveedor externo, comprueba que no hay precios
> negativos ni referencias repetidas, y solo entonces publica el catálogo que usan la web y el
> buscador. Si algo está mal, la web sigue con el catálogo de ayer y el equipo recibe el informe.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Separa el *pipeline* en funciones pequeñas que reciben y devuelven datos.
- Pon las rutas como parámetros, para probar el *pipeline* completo en una carpeta temporal.
- Deja que una sola función decida detenerse, después de validar y antes de cargar.

**Cuándo no:**

- No escribas en las fuentes: un *pipeline* lee de ellas y escribe en su destino.
- No dependas de la red en las pruebas: usa la copia guardada y servidores simulados.

## Resumen

- El *pipeline* del catálogo tiene cuatro pasos, cada uno una función: extraer, transformar, validar y
  cargar.
- Une el canon con Wikidata por el `id` de la criatura, mediante el identificador fijo de
  `fuentes.yaml`.
- Si la validación encuentra errores, no carga nada; los avisos van al informe.
- Escribe el catálogo en Parquet, CSV y DuckDB, siempre igual, en `proyectos/el-bestiario/datos/`.
- Sus 11 pruebas se ejecutan sin red y comprueban que el resultado coincide con el catálogo guardado.

## Siguiente lección

[Orquesta tu pipeline: Prefect o Airflow](15-orquesta-tu-pipeline-prefect-o-airflow.md)
