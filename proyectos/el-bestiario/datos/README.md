# Datos de El Bestiario

Esta carpeta guarda las tablas de *El Bestiario* que usan los módulos del curso: el catálogo de
criaturas (Parte III, Módulo 1) y las tablas de los registros de partidas (Parte III, Módulo 2).

## El catálogo de criaturas

El catálogo reúne en una sola tabla las 22 criaturas del canon, con una fila por criatura. Lo
construye el *pipeline* de la práctica
[Construye el pipeline del catálogo](../../../curso/03-datos/01-ingenieria-de-datos/14-construye-el-pipeline-del-catalogo.md)
(Parte III, Módulo 1) a partir de dos fuentes: las fichas del canon y Wikidata.

Lo usan los módulos siguientes de la Parte III y la Parte IV, así que se guarda en el repositorio:
puedes usarlo sin ejecutar el *pipeline*.

### Ficheros

| Fichero | Qué es | ¿Está en el repositorio? |
| --- | --- | --- |
| `catalogo.parquet` | El catálogo en Parquet. Las columnas de listas son listas | Sí |
| `catalogo.csv` | El mismo catálogo en CSV. Las listas son texto separado por `;` | Sí |
| `catalogo.duckdb` | Una base de datos de DuckDB con la tabla `catalogo` | No: se regenera con el *pipeline* |

La base de DuckDB no se guarda porque es un fichero binario, que depende de la versión de DuckDB y
que el *pipeline* vuelve a crear en un momento.

### Columnas

Las columnas que vienen del canon siguen los valores de la
[plantilla de ficha](../criaturas/_plantilla.md). Las que vienen de Wikidata terminan en `_wikidata`,
salvo `articulo_wikipedia_es`, y pueden estar vacías.

| Columna | Tipo | Origen | Qué contiene |
| --- | --- | --- | --- |
| `id` | texto | Canon | El identificador de la criatura, único y estable |
| `nombre` | texto | Canon | El nombre que se muestra, con tildes |
| `region` | texto | Canon | Una de las siete regiones de Confluencia |
| `origen` | texto | Canon | La tradición mitológica o folclórica |
| `fuentes` | lista de textos | Canon | Los textos antiguos o el folclore donde aparece |
| `tipo` | texto | Canon | Valor cerrado: `dragon`, `espiritu`, `hibrido`... |
| `tamano` | texto | Canon | De `diminuto` a `enorme` |
| `habitat` | lista de textos | Canon | Valores cerrados: `cueva`, `rio-lago`... |
| `comportamiento` | texto | Canon | De `hostil` a `protector` |
| `rasgos` | lista de textos | Canon | Valores cerrados: `vuelo`, `veneno`... Puede estar vacía |
| `fuerza`, `agilidad`, `astucia`, `resistencia`, `magia` | entero, de 1 a 10 | Canon (juego) | Atributos de juego: diseño del curso, no tradición |
| `nivel_desafio` | entero, de 1 a 20 | Canon (juego) | Calculado con la fórmula de la plantilla, con un ajuste a mano de 2 puntos como mucho |
| `wikidata_id` | texto | Fichero de fuentes | El elemento de Wikidata de la criatura (`Q...`), elegido a mano |
| `nombre_es_wikidata` | texto | Wikidata | Su nombre en castellano en Wikidata. Puede no coincidir con `nombre` |
| `nombre_en_wikidata` | texto | Wikidata | Su nombre en inglés en Wikidata |
| `descripcion_es_wikidata` | texto | Wikidata | Su descripción corta en castellano |
| `parte_de_wikidata` | lista de textos | Wikidata | De qué es parte según Wikidata (la propiedad P361). Suele ser su mitología, pero no siempre |
| `articulo_wikipedia_es` | texto | Wikidata | El título de su artículo en la Wikipedia en castellano |

### Fuentes y licencias

- **Las fichas del canon**, en [`../criaturas/`](../criaturas/). Las escribió el autor del curso a
  partir de tradiciones de dominio público. La licencia del canon es la del contenido del curso,
  **pendiente de decidir**.
- **Wikidata**, el 13-12-2026. Sus datos tienen licencia
  [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/deed.es): se pueden usar sin pedir
  permiso ni citar la fuente, aunque aquí se cita. No se usa ningún texto de la Wikipedia, que tiene
  otra licencia: de ella solo se guarda el título del artículo.

### Calidad conocida

Al construirlo, el *pipeline* comprueba la calidad de los datos. Los errores lo detienen; los avisos
no. Con la copia de Wikidata del 13-12-2026 hay 0 errores y 9 avisos:

- 8 criaturas no tienen descripción en castellano en Wikidata: anzu, draugr, leshy, lindworm,
  musussu, rusalkas, tsuchigumo y zmey.
- tsuchigumo tampoco tiene nombre en castellano en Wikidata, ni artículo en la Wikipedia en
  castellano.

Hay además diferencias que el *pipeline* no avisa, porque no son errores. En Wikidata, el anzû se llama
"Imdugud" y el leshy, "Lisovik", sus otros nombres en castellano. Y 9 criaturas no tienen
`parte_de_wikidata`.

### Cómo regenerarlo

Desde `codigo/`:

```bash
uv run python 03-datos/01-ingenieria-de-datos/14-construye-el-pipeline-del-catalogo/pipeline.py
```

El *pipeline* usa una copia guardada de las respuestas de Wikidata, así que funciona sin red y da
siempre el mismo catálogo. Para descargar antes los datos actuales de Wikidata, añade
`--actualizar-wikidata`. El catálogo puede cambiar entonces, porque Wikidata cambia.

El código está en
[`codigo/03-datos/01-ingenieria-de-datos/14-construye-el-pipeline-del-catalogo/`](../../../codigo/03-datos/01-ingenieria-de-datos/14-construye-el-pipeline-del-catalogo/).

## Los registros de partidas

Los registros de partidas son sintéticos: los genera
[`codigo/comun/partidas.py`](../../../codigo/comun/partidas.py) con una semilla fija, a partir del
catálogo. Ningún jugador es real. Tres años, de 2024 a 2026, con unos 40.000 grupos de jugadores:
17.230.921 eventos en JSON Lines comprimidos con gzip, una carpeta por día. Incluyen a propósito
líneas cortadas y eventos repetidos, para practicar la limpieza.

| Carpeta o fichero | Qué es | ¿Está en el repositorio? |
| --- | --- | --- |
| `registros/` | Los registros en bruto, `fecha=AAAA-MM-DD/eventos.jsonl.gz` (352 MB) | No: se generan con `uv run python -m comun.partidas` (lección 05) |
| `eventos/` | Los eventos limpios en Parquet, `mes=AAAA-MM/` (unos 300 MB) | No: los escriben la lección 06 y la práctica 12 |
| `actividad_diaria.parquet` y `.csv` | Una fila por fecha y región | Sí |
| `historial_grupos.parquet` | Una fila por grupo y criatura con la que se ha encontrado | Sí |
| `historial_grupos.csv` | El mismo historial en CSV (unos 24 MB) | No: pesa demasiado para Git |

Las dos tablas las escribe la práctica
[Procesa los registros de partidas: Spark o Databricks](../../../curso/03-datos/02-big-data-hadoop-y-spark/12-procesa-los-registros-de-partidas-spark-o-databricks.md),
camino A, con Spark. Se escriben ordenadas, con PyArrow y pandas, no con los ficheros de Spark: se
leen sin Spark, y ejecutar de nuevo la práctica deja los mismos bytes. Las usarán el Módulo 3 y la
Parte IV.

### `actividad_diaria`

7.672 filas: 1.096 días por 7 regiones.

| Columna | Tipo | Qué contiene |
| --- | --- | --- |
| `fecha` | fecha | El día |
| `region` | texto | Una de las siete regiones de Confluencia |
| `partidas` | entero | Partidas que empezaron ese día en esa región |
| `grupos_activos` | entero | Grupos distintos con algún evento ese día en esa región |
| `encuentros` | entero | Encuentros con criaturas |
| `victorias`, `derrotas`, `huidas` | entero | Cómo acabaron esos encuentros |

### `historial_grupos`

718.404 filas: 38.831 grupos y unas 18 criaturas por grupo.

| Columna | Tipo | Qué contiene |
| --- | --- | --- |
| `grupo_id` | texto | El identificador del grupo de jugadores, como `G000001` |
| `criatura_id` | texto | El `id` de la criatura en el catálogo |
| `encuentros` | entero | Cuántas veces se ha encontrado el grupo con la criatura en los tres años |
| `victorias`, `derrotas`, `huidas` | entero | Cómo acabaron esos encuentros |
| `ultima_fecha` | fecha | El día del último encuentro |

### Cómo regenerarlas

Con el contenedor de Spark de la lección 05 encendido y los registros generados, desde la carpeta
[`codigo/03-datos/02-big-data-hadoop-y-spark/05-spark-en-tu-equipo/`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/05-spark-en-tu-equipo/):

```bash
docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/12-procesa-los-registros-de-partidas-spark-o-databricks/camino_a.py
```

Tarda unos 9 minutos en el equipo de referencia y compara los totales con la referencia de la práctica.
