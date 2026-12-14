---
id: 03-02-09
titulo: "Procesa un corpus de texto con Spark"
parte: 03
modulo: 02
nivel: intermedio
tipo: practica
esencial: pendiente
prerrequisitos: [03-02-03, 03-02-05, 03-02-06, 03-02-07, 03-02-08]
volatilidad: estable
revisado: 2026-12
---

# Procesa un corpus de texto con Spark

## Qué vas a aprender

- Cómo leer un conjunto de textos en un DataFrame, una fila por obra, con su región y su idioma.
- Cómo partir los textos en palabras, contarlas y comparar el resultado con el MapReduce de la
  lección 03.
- Cómo quitar las palabras vacías de cada idioma y buscar las palabras más frecuentes de cada región.
- Cómo buscar las criaturas del catálogo en los textos con un *join* contra una tabla pequeña.

## La idea clave

Procesar texto con Spark es convertir cada obra en filas de palabras y trabajar con ellas como con
cualquier tabla: contar, filtrar, unir. El [corpus](../../glosario.md#c) de *El Bestiario* cabe de
sobra en un equipo, y Spark lo procesa en segundos. Lo que aprendes es la técnica, que es la misma
con millones de documentos: partir, contar, quitar lo que no aporta y unir con tablas pequeñas que
Spark manda a todas las tareas.

## Explicación

### Lo que construye

El corpus son nueve obras de dominio público de las siete tradiciones del canon, en castellano y en
inglés: Homero en la traducción de Luis Segalá, la *Edda poética*, leyendas irlandesas, el folclore
asturiano de Aurelio de Llano, cuentos rusos, japoneses y la epopeya de Gilgamesh. Están en
[`proyectos/el-bestiario/corpus/`](../../../proyectos/el-bestiario/corpus/README.md), cuyo `README.md`
explica de dónde sale cada obra y por qué es de dominio público.

El programa,
[`corpus_spark.py`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/09-procesa-un-corpus-de-texto-con-spark/corpus_spark.py),
hace cuatro pasos, cada uno una función que recibe y devuelve DataFrames.

### Paso 1: leer las obras

```python
texts = spark.read.text([str(corpus_dir / w.file) for w in works], wholetext=True).select(
    F.col("_metadata.file_name").alias("fichero"), F.col("value").alias("texto")
)
return index.join(texts, "fichero")
```

`spark.read.text` lee una fila por línea; con `wholetext=True`, una fila por fichero, con el texto
entero. La columna oculta `_metadata.file_name` dice de qué fichero viene cada fila, y el *join* con el
índice del corpus (`indice.csv`) añade la región y el idioma de cada obra.

### Paso 2: partir en palabras y contar

```python
corpus.select(
    "fichero", "region", "idioma",
    F.explode(F.regexp_extract_all("texto", F.lit(WORD_PATTERN_JAVA), 0)).alias("palabra"),
).withColumn("palabra", F.lower("palabra"))
```

`regexp_extract_all` saca del texto todas las palabras, como una lista, y `explode` convierte cada
elemento de la lista en una fila. Una palabra es una secuencia de letras de cualquier alfabeto: la
expresión es `\p{L}+` en Java, que es lo que usa Spark, y `[^\W\d_]+` en Python, que es lo que usa el
MapReduce de la lección 03. Las dos están en
[`comun/corpus.py`](../../../codigo/comun/corpus.py), para que los dos programas partan igual.

Contar es agrupar por palabra. El resultado:

```text
918.114 palabras, 49.420 distintas, en 6,6 s
Las diez más frecuentes (compáralas con las del MapReduce de la lección 03):
+-------+-----+
|palabra|veces|
+-------+-----+
|    the|38222|
|     de|22344|
|      y|17790|
|    and|17022|
|     of|16987|
|     la|13662|
|      á|13412|
|     to|13084|
|      a|12517|
|    que|12023|
+-------+-----+
```

Las mismas 918.114 palabras y las mismas diez que dio el MapReduce. Una prueba lo comprueba con el
corpus entero, palabra por palabra.

### Paso 3: quitar las palabras vacías

Las palabras más frecuentes no dicen nada de los textos. Las
[palabras vacías](../../glosario.md#p) son esas: artículos, preposiciones, conjunciones. El programa
tiene una lista corta para cada idioma, escrita a mano, con formas antiguas que usan estas
traducciones, como "á" y "ó" con tilde o "thou" y "unto". Quitarlas es un *anti-join*: quedarse con las
palabras que **no** están en la lista de su idioma.

```python
words.join(F.broadcast(stopwords), ["idioma", "palabra"], "left_anti")
```

`F.broadcast` le dice a Spark que la tabla de palabras vacías es pequeña y que la mande entera a cada
tarea: así cada partición se filtra sin *shuffle*. Después, una función de ventana se queda con las
cinco palabras más frecuentes de cada región:

```text
|bosques-de-abedul|story    |407  |1     |
|bosques-de-abedul|old      |399  |2     |
|branas           |concejo  |250  |1     |
|branas           |años     |156  |2     |
|fiordos-grises   |stanza   |1191 |1     |
|fiordos-grises   |line     |705  |2     |
|fiordos-grises   |spake    |632  |3     |
|fiordos-grises   |cf       |627  |4     |
|islas-aureas     |ulises   |1879 |1     |
|islas-aureas     |hijo     |1354 |2     |
|islas-aureas     |júpiter  |1039 |3     |
|tierra-entre-rios|enkidu   |323  |1     |
|tierra-entre-rios|tablet   |271  |2     |
```

Hay sorpresas que enseñan. En los Fiordos Grises, las palabras más frecuentes no son de los poemas:
"stanza", "line" y "cf." son de las notas del traductor, que comentan los poemas estrofa a estrofa. En
las Brañas, "concejo" sale de cómo anota Llano de dónde viene cada leyenda: "concejo de Colunga". Y en las Islas Áureas, Ulises
y Júpiter: Segalá traduce los nombres de los dioses griegos por los romanos.

### Paso 4: buscar las criaturas

Cada criatura del catálogo tiene varias formas de nombrarla: su nombre en el canon, en Wikidata en
castellano y en inglés, y algunas variantes que usan los textos, como *pooka* o *phooka* para la
púca. El programa las junta en una tabla pequeña, una fila por forma, y la une con las palabras:

```python
words.join(F.broadcast(variants), "palabra")
    .groupBy("nombre", "region_criatura", "fichero", "region")
    .agg(F.count("*").alias("menciones"), F.array_sort(F.collect_set("palabra")).alias("formas"))
```

```text
+----------+-----------------+-------------------------------+-----------------+---------+------------------------+------------+
|nombre    |region_criatura  |fichero                        |region           |menciones|formas                  |misma_region|
+----------+-----------------+-------------------------------+-----------------+---------+------------------------+------------+
|Cuélebre  |branas           |folklore-asturiano.txt         |branas           |40       |[cuélebre, cuélebres]   |true        |
|Bean sídhe|brumas-verdes    |leyendas-del-sur-de-irlanda.txt|brumas-verdes    |21       |[banshee]               |true        |
|Trasgu    |branas           |folklore-asturiano.txt         |branas           |20       |[trasgos, trasgu]       |true        |
|Leshy     |bosques-de-abedul|cuentos-rusos.txt              |bosques-de-abedul|14       |[leshy, lisovik, lyeshy]|true        |
|Troles    |fiordos-grises   |cuentos-rusos.txt              |bosques-de-abedul|12       |[troll, trolls]         |false       |
|Púca      |brumas-verdes    |leyendas-del-sur-de-irlanda.txt|brumas-verdes    |9        |[phooka]                |true        |
...
+----------+-----------------+-------------------------------+-----------------+---------+------------------------+------------+

Criaturas sin ninguna mención: Draugr, Each-uisge, Kappa, Lamassu, Lindworm, Mušḫuššu, Nue, Ojáncanu, Tsuchigumo
```

Casi todas las menciones están en la región de la criatura. La excepción son los troles en los cuentos
rusos: Ralston compara a menudo los seres de los cuentos rusos con los de otros pueblos, como "the
Norse Trolls". Nueve criaturas no aparecen: el corpus es pequeño y no recoge todas las fuentes de cada
tradición.

### Las pruebas

[`test_corpus_spark.py`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/09-procesa-un-corpus-de-texto-con-spark/test_corpus_spark.py)
prueba cada paso con un corpus de dos frases escrito en la propia prueba, y una prueba más compara el
recuento de Spark con el de Python sobre el corpus entero. Se ejecutan dentro del contenedor.

## Ejemplos

### En el proyecto conductor

La tabla de menciones dice qué criaturas del canon tienen más presencia en las fuentes, y cuáles no
tienen ninguna en el corpus. Es un dato para la ficha de cada criatura y para decidir qué textos añadir.

### En el mundo real

Una aseguradora recibe cada año cientos de miles de partes de siniestro escritos por sus clientes. Un
trabajo de Spark los parte en palabras, quita las palabras vacías y busca una lista de términos (modelos
de coche, calles, tipos de daño) para clasificarlos y detectar patrones, antes de que un equipo los
lea.

### Contraejemplo o caso límite

Un equipo busca menciones de su marca en las reseñas de sus productos contando la palabra "Apolo", el
nombre de su producto, y obtiene miles: la mayoría son de reseñas de un libro de mitología. Buscar
palabras sueltas no entiende el contexto. Para eso hacen falta las técnicas de
[procesamiento del lenguaje natural](../../04-fundamentos-ml/08-procesamiento-del-lenguaje-natural/README.md)
de la Parte IV.

## Pruébalo

Tiempo estimado: unos 45 minutos.

> **Si trabajas con tu propio mundo...**
> Puedes construir tu propio corpus con textos de tu mundo o de las tradiciones en que se inspira.
> Comprueba que cada texto es de dominio público o tiene una licencia que permita copiarlo, apunta su
> fuente en un `README.md` y ajusta el índice del corpus y las variantes de los nombres.

**1. Ejecuta el programa.** Con el contenedor de la lección 05 encendido, desde su carpeta:

```bash
docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/09-procesa-un-corpus-de-texto-con-spark/corpus_spark.py --esperar
```

Tarda unos 30 segundos y espera a que pulses Intro. Antes, abre la interfaz web en
[http://localhost:4040](http://localhost:4040). En *Jobs*, cuenta los trabajos: uno por cada acción,
como `count()` o `show()`. En *Stages*, busca una etapa con 9 tareas: una por obra.

**2. Compara con el MapReduce.** Ejecuta el MapReduce de la lección 03 y comprueba que las cifras
coinciden. Después, compara los tiempos: ¿por qué Spark tarda más con un corpus de 5 MB?

**3. Ejecuta las pruebas:**

```bash
docker compose exec spark python -m pytest 03-datos/02-big-data-hadoop-y-spark/09-procesa-un-corpus-de-texto-con-spark
```

Deben pasar las 6.

**4. Añade una variante ambigua.** En `EXTRA_VARIANTS`, añade `"dragon"` a la lista del *zmey*, el
dragón eslavo, y ejecuta el programa. El *zmey* pasa a tener menciones en casi todas las obras en
inglés: 76 en los cuentos japoneses y 21 en la *Edda*, todas fuera de su región. Una palabra general
no identifica a una criatura concreta. Deshaz el cambio.

**5. Mejora la lista de palabras vacías.** En los Bosques de Abedul y en las Islas del Alba, "old",
"man" y "went" ocupan los primeros puestos. Decide si son palabras vacías para tu análisis, añádelas a
la lista del inglés y mira qué palabras suben.

> **En tu empresa, esto es...**
> El análisis de las incidencias de un servicio de atención al cliente: cada mensaje se parte en
> palabras, se quitan las vacías y se cuentan los términos por producto y por mes, y se buscan los
> nombres de los productos y de las averías conocidas con una tabla de sinónimos. Con millones de
> mensajes, el mismo programa se ejecuta en un clúster.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa Spark con texto cuando hay muchos documentos, del orden de millones, o cuando el texto ya está en
  tu plataforma de datos.
- Difunde (`F.broadcast`) las tablas pequeñas con las que unes, como listas de palabras o variantes.
- Comprueba el recuento contra otra herramienta con una muestra, como aquí con Python.

**Cuándo no:**

- No uses Spark para unos pocos megabytes de texto: Python lo hace en menos tiempo, como el MapReduce
  de la lección 03.
- No confíes en las palabras sueltas para entender un texto: no distinguen contextos ni significados.

## Resumen

- `spark.read.text(..., wholetext=True)` lee una fila por documento; `regexp_extract_all` y `explode`
  lo parten en una fila por palabra.
- Contar palabras es agrupar; el resultado coincide con el del MapReduce en Python.
- Las palabras vacías se quitan con un *anti-join* contra una lista corta por idioma.
- Las menciones de criaturas salen de un *join* con una tabla de variantes difundida a todas las
  tareas.
- El corpus cabe en un equipo; la técnica es la misma con millones de documentos.

## Siguiente lección

[Las plataformas de Big Data hoy](10-las-plataformas-de-big-data-hoy.md)
