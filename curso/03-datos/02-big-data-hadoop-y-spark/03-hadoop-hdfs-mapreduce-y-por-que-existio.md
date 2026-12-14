---
id: 03-02-03
titulo: "Hadoop: HDFS, MapReduce y por qué existió"
parte: 03
modulo: 02
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-02-02]
volatilidad: estable
revisado: 2026-12
---

# Hadoop: HDFS, MapReduce y por qué existió

## Qué vas a aprender

- Qué problema resolvió Hadoop y por qué fue la primera respuesta al Big Data.
- Cómo guarda los datos HDFS, cómo los procesa MapReduce y qué hace YARN.
- Cómo funciona MapReduce por dentro, con un programa en Python que cuenta las palabras de un corpus.
- Qué queda hoy de Hadoop y qué lo ha sustituido.

## La idea clave

[Hadoop](../../glosario.md#h) fue la primera forma práctica de procesar datos que no cabían en una
máquina usando muchas máquinas baratas. Guardaba los ficheros en trozos repetidos entre ellas (HDFS) y
procesaba los datos en tres pasos fijos, mapear, mezclar y reducir (MapReduce), escribiendo en disco
entre cada paso. Ese disco lo hacía fiable y lento. Hoy apenas se instala para proyectos nuevos, pero su
vocabulario y sus ideas siguen en todas partes.

## Explicación

### El problema de 2004

A principios de los años 2000, Google tenía que procesar la web entera para construir su buscador. No
cabía en ninguna máquina, y las máquinas grandes eran carísimas. En 2003 y 2004 publicó dos artículos
que describían su solución: un sistema de ficheros repartido entre miles de máquinas baratas y un
modelo de programación, **MapReduce**, para procesar lo que había en él.

Doug Cutting y Mike Cafarella, que construían un buscador de código abierto, implementaron esas ideas.
En 2006, con el apoyo de Yahoo, el proyecto se separó y se llamó Hadoop. Durante una década, "hacer Big
Data" fue casi sinónimo de montar un clúster de Hadoop.

### HDFS: los ficheros, repartidos y repetidos

[HDFS](../../glosario.md#h) (*Hadoop Distributed File System*) guarda cada fichero partido en
**bloques** grandes, de 128 MB por defecto, y repartidos entre los nodos del clúster. Cada bloque se
guarda en tres nodos distintos: si se rompe un disco o cae una máquina, quedan otras dos copias, y
HDFS crea una nueva.

Un nodo especial, el ***namenode***, guarda el índice: qué bloques forman cada fichero y en qué nodos
está cada uno. Los demás, los ***datanodes***, guardan los bloques. Para leer un fichero, el programa
pregunta al *namenode* dónde está y lee los bloques directamente de los *datanodes*.

Esto hacía posible la idea de la lección anterior, **llevar el cálculo a los datos**: como se sabe en
qué máquinas está cada bloque, la tarea que lo procesa se manda a una de ellas.

### MapReduce: mapear, mezclar y reducir

[MapReduce](../../glosario.md#m) obliga a escribir cualquier trabajo como dos funciones:

- **Mapear** (*map*): recibe un trozo de la entrada y produce pares clave-valor. Para contar palabras,
  por cada palabra produce el par `(palabra, 1)`.
- **Reducir** (*reduce*): recibe una clave con todos sus valores y produce el resultado. Para contar
  palabras, suma los unos: `("cuélebre", [1, 1, 1])` da `("cuélebre", 3)`.

Entre las dos, el sistema hace la **mezcla** de la lección anterior: reparte los pares por clave, de
forma que todos los de una misma palabra lleguen al mismo reductor, y los ordena. El programador no
escribe la mezcla; solo decide qué es la clave.

```mermaid
flowchart LR
    E1[Obra 1] --> M1[Mapeo 1]
    E2[Obra 2] --> M2[Mapeo 2]
    E3[Obra 3] --> M3[Mapeo 3]
    M1 --> D1[(Disco)]
    M2 --> D2[(Disco)]
    M3 --> D3[(Disco)]
    D1 & D2 & D3 -- "mezcla: cada palabra a su reductor" --> R1[Reductor 1]
    D1 & D2 & D3 -- "mezcla: cada palabra a su reductor" --> R2[Reductor 2]
    R1 --> S1[(Resultado 1)]
    R2 --> S2[(Resultado 2)]
```

*MapReduce: cada mapeo escribe sus pares en disco, la mezcla los lleva al reductor de cada palabra, y
cada reductor escribe su parte del resultado.*

La clave del diseño está en los discos del diagrama. Cada mapeo escribe sus pares en el disco antes de
que empiece la mezcla, y cada reductor escribe su resultado en HDFS. Si un nodo cae, basta con repetir
su tarea a partir de lo que hay en disco. Es muy fiable, y por eso funcionaba con miles de máquinas
baratas. Pero también es muy lento: un trabajo de varios pasos, como los que verás con Spark, encadena
varios MapReduce, y cada uno lee del disco lo que escribió el anterior.

### YARN: quién usa el clúster

Al principio, el clúster solo sabía ejecutar trabajos de MapReduce. En 2013, Hadoop 2 separó la gestión
de los recursos en un componente propio, [YARN](../../glosario.md#y) (*Yet Another Resource
Negotiator*): decide cuánta memoria y cuántos procesadores recibe cada aplicación y en qué nodos se
ejecuta. Desde entonces, un clúster de Hadoop puede ejecutar otros motores, entre ellos Spark.

### MapReduce en Python

No hace falta instalar Hadoop para ver cómo funciona MapReduce. El programa
[`mapreduce.py`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/03-hadoop-hdfs-mapreduce-y-por-que-existio/mapreduce.py)
cuenta las palabras del [corpus de mitologías](../../../proyectos/el-bestiario/corpus/README.md) de
*El Bestiario*, nueve obras de dominio público, con las mismas tres fases. Cada fase es una función, y
varios procesos de Python hacen de nodos.

El mapeo lee una obra y escribe `palabra<TAB>1` en un fichero por reductor. La palabra decide el
reductor, para que todas sus apariciones acaben en el mismo:

```python
def partition(word: str, reducers: int) -> int:
    return zlib.crc32(word.encode("utf-8")) % reducers


def map_task(task_id: int, path: Path, work_dir: Path, reducers: int) -> int:
    outputs = [open(work_dir / f"map-{task_id:03d}-r{r:02d}.txt", "w", encoding="utf-8") for r in range(reducers)]
    ...
        for word in words(path.read_text(encoding="utf-8")):
            outputs[partition(word, reducers)].write(f"{word}\t1\n")
```

Para elegir el reductor no sirve el `hash()` de Python: da números distintos en cada proceso, y cada
mapeo es un proceso. Una misma palabra acabaría en reductores distintos y se contaría por partes.
`crc32` da siempre el mismo número para el mismo texto.

La mezcla junta los ficheros que le tocan a un reductor, de todos los mapeos, y los ordena para tener
juntos los pares de cada palabra. La reducción suma:

```python
def shuffle(work_dir: Path, reducer: int) -> Iterator[tuple[str, list[int]]]:
    pairs = []
    for path in sorted(work_dir.glob(f"map-*-r{reducer:02d}.txt")):
        ...
    pairs.sort()
    for word, group in groupby(pairs, key=lambda pair: pair[0]):
        yield word, [count for _, count in group]


def reduce_task(word: str, counts: list[int]) -> tuple[str, int]:
    return word, sum(counts)
```

Ejecútalo desde la carpeta `codigo/`:

```bash
uv run python 03-datos/02-big-data-hadoop-y-spark/03-hadoop-hdfs-mapreduce-y-por-que-existio/mapreduce.py
```

```text
9 tareas de mapeo, 4 reductores, 4 procesos
  mapeo: 1,4 s
  mezcla y reducción: 0,9 s
Entrada:        5,2 MB
Intermedio:     7,4 MB escritos en disco entre el mapeo y la reducción
Salida:         0,6 MB
918.114 palabras, 49.420 distintas
Las diez más frecuentes:
  the         38.222
  de          22.344
  y           17.790
  and         17.022
  of          16.987
  la          13.662
  á           13.412
  to          13.084
  a           12.517
  que         12.023
```

Fíjate en dos cosas:

- **Lo intermedio pesa más que la entrada:** 7,4 MB de pares frente a 5,2 MB de texto. Cada palabra se
  escribe con su `1`, y todo pasa por el disco antes de la mezcla. Hadoop permite añadir un
  **combinador**, una reducción previa dentro de cada mapeo, que mandaría `("the", 4.000)` en lugar de
  cuatro mil `("the", 1)`. Es la idea de agregar antes de mezclar de la lección anterior.
- **La séptima palabra es "á".** Las traducciones de Homero del corpus son de 1908 y 1910, cuando la
  preposición "a" se escribía con tilde. Las palabras más frecuentes de un texto casi nunca dicen de
  qué trata: en la práctica de la lección 09 las quitarás.

Las pruebas,
[`test_mapreduce.py`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/03-hadoop-hdfs-mapreduce-y-por-que-existio/test_mapreduce.py),
comprueban con textos pequeños que el resultado es el mismo que contar con un `Counter` de Python, y
que no depende de cuántos reductores haya.

### Qué queda hoy de Hadoop

Pocas empresas montan hoy un clúster de Hadoop para un proyecto nuevo, pero sus piezas tuvieron
herederos:

| Pieza | Qué la sustituyó | Qué queda |
| --- | --- | --- |
| HDFS | El almacenamiento de objetos de la nube (lo ves en el [Módulo 4](../04-cloud-para-ia/README.md)): más barato, sin servidores que mantener, y separado del cálculo | Las rutas `hdfs://` en sistemas antiguos, y la idea de partir los ficheros en bloques |
| MapReduce | Spark, que guarda los resultados intermedios en memoria (desde la [lección siguiente](04-la-arquitectura-de-spark.md)) | El vocabulario: mapear, reducir y mezclar |
| YARN | Kubernetes y los servicios gestionados de la nube | Clústeres de YARN que todavía ejecutan Spark |
| Hive, una capa SQL sobre Hadoop | Motores SQL más rápidos | Su catálogo de tablas, el *metastore*, que aún usan muchas herramientas |

Las distribuciones comerciales de Hadoop siguen en bancos, operadoras y administraciones que montaron
su clúster hace años. Por eso "Hadoop" aparece todavía en ofertas de empleo, casi siempre junto a
"Spark".

## Ejemplos

### En el proyecto conductor

El corpus de *El Bestiario* pesa 5,2 MB: Hadoop no tiene sentido aquí, y el programa en Python lo
procesa en dos segundos. Lo que importa es ver las tres fases y lo que se escribe entre ellas. En la
práctica de la lección 09, Spark hará el mismo recuento y dará las mismas 918.114 palabras.

### En el mundo real

Un banco montó en 2014 un clúster de Hadoop de cien nodos para guardar diez años de movimientos de sus
clientes. Hoy, sus equipos escriben los trabajos nuevos en Spark, que se ejecuta en el mismo clúster
gracias a YARN, y planean llevar los datos al almacenamiento de objetos de la nube. Mientras tanto,
alguien tiene que mantener el clúster: por eso piden "Hadoop" en las ofertas.

### Contraejemplo o caso límite

Un equipo encadena cinco trabajos de MapReduce para entrenar un modelo con un algoritmo que repite el
mismo cálculo veinte veces sobre los mismos datos. Cada repetición lee de HDFS lo que escribió la
anterior, y el entrenamiento tarda un día. Este tipo de trabajo, de muchos pasos sobre los mismos
datos, es justo el que motivó Spark.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Aprende el vocabulario de Hadoop: aparece en sistemas existentes, en documentación y en ofertas.
- Usa la idea de MapReduce para pensar un trabajo distribuido: qué es la clave, qué se mezcla, qué se
  puede agregar antes.
- Mantén un clúster de Hadoop si ya existe y funciona, mientras planeas su sustituto.

**Cuándo no:**

- No montes un clúster de Hadoop para un proyecto nuevo: Spark y el almacenamiento de objetos lo hacen
  mejor y con menos mantenimiento.
- No escribas trabajos nuevos en MapReduce: cada paso por disco lo hace lento.

## Resumen

- Hadoop llevó a código abierto las ideas de Google para procesar datos con muchas máquinas baratas.
- HDFS parte los ficheros en bloques y guarda tres copias de cada uno; el *namenode* sabe dónde está
  cada bloque.
- MapReduce escribe el trabajo como mapear y reducir; el sistema hace la mezcla por clave.
- Escribir en disco entre pasos hace MapReduce fiable y lento; un combinador reduce lo que se mezcla.
- YARN reparte los recursos del clúster y todavía ejecuta Spark en muchas empresas.
- Hoy, el almacenamiento de objetos sustituye a HDFS y Spark a MapReduce.

## Siguiente lección

[La arquitectura de Spark](04-la-arquitectura-de-spark.md)
