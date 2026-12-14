"""Procesa el corpus de mitologías con Spark (Parte III, Módulo 2, práctica 09).

1. Lee las obras del corpus en un DataFrame, con su región y su idioma.
2. Las parte en palabras y las cuenta, igual que el MapReduce de la lección 03, para comparar.
3. Quita las palabras vacías de cada idioma y busca las más frecuentes de cada región.
4. Busca en qué obras aparece cada criatura del catálogo, por su nombre y sus variantes, con un join
   contra una tabla pequeña que Spark difunde a todas las tareas.

Dentro del contenedor de Spark (lección 05), desde la carpeta de la lección 05:

    docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/09-procesa-un-corpus-de-texto-con-spark/corpus_spark.py

Con --esperar, la sesión queda abierta hasta que pulses Intro, para mirar la interfaz web en
http://localhost:4040.
"""

import argparse
import time
from pathlib import Path

from pyspark.sql import DataFrame, SparkSession, Window
from pyspark.sql import functions as F

from comun.corpus import CORPUS_DIR, WORD_PATTERN, WORD_PATTERN_JAVA, read_index
from comun.formato import es
from comun.partidas import CATALOG_PATH

# Palabras vacías: las más frecuentes de cada idioma, que no dicen de qué trata un texto. Listas cortas,
# escritas a mano; incluyen formas antiguas que usan las traducciones del corpus: "á" y "ó" con tilde
# en Segalá (1908), "thou" o "unto" en las traducciones inglesas. En inglés, "s" y "t" son lo que queda de
# "king's" o "don't" al partir por los apóstrofos.
STOPWORDS = {
    "es": """
        a á al algo algunos ante antes aquel así como con contra cual cuando de del desde donde durante
        e el él ella ellas ellos en entre era eran es esa ese eso esta está estaba este esto fue ha había
        han hasta hay he la las le les lo los me mi mí mis muy más ni no nos o ó os otra otro otros para
        pero poco por porque pues que qué quien se sea ser si sí sin sino sobre son su sus también tan
        te ti todo todos tu tú un una uno unos y ya yo
    """.split(),
    "en": """
        a about after all also am an and any are as at be been before but by can could did do for from
        had has have he her him his how i if in into is it its may me more my no nor not now o of on one
        or our out s said she shall so some such than that the thee their them then there these they this
        t thou thus thy to unto up upon us was we were what when where which while who whom will with
        would ye you your
    """.split(),
}

# Variantes de los nombres de las criaturas que usan los textos y que no están en el catálogo. Solo
# palabras sueltas: el texto se parte en palabras antes de buscarlas.
EXTRA_VARIANTS = {
    "anzu": ["anzu"],
    "basilisco": ["basilisks", "basiliscos"],
    "bean-sidhe": ["banshees", "benshee"],
    "cuelebre": ["cuélebres"],
    "draugr": ["draugar"],
    "each-uisge": ["kelpie", "kelpies"],
    "harpias": ["harpía", "arpía", "harpy"],
    "hidra": ["hidras", "hydras"],
    "lamassu": ["shedu"],
    "leshy": ["leshies", "lyeshy", "lyeshies", "lesovik"],
    "lindworm": ["lindorm"],
    "musussu": ["sirrush"],
    "ojancanu": ["ojáncano", "ojáncanos"],
    "puca": ["puca", "pooka", "phooka", "pouka"],
    "quimera": ["chimaera", "quimeras"],
    "rusalkas": ["rusalki"],
    "trasgu": ["trasgos", "trasgus"],
    "troles": ["trolls"],
    "zmey": ["zmei", "zmii"],
}


def read_corpus(spark: SparkSession, corpus_dir: Path = CORPUS_DIR) -> DataFrame:
    """Una fila por obra: el fichero, su región, su idioma y el texto entero."""
    works = read_index(corpus_dir)
    index = spark.createDataFrame(
        [(w.file, w.title, w.region, w.language) for w in works], "fichero STRING, titulo STRING, region STRING, idioma STRING"
    )
    # wholetext: cada fichero es una fila, en lugar de una fila por línea
    texts = spark.read.text([str(corpus_dir / w.file) for w in works], wholetext=True).select(
        F.col("_metadata.file_name").alias("fichero"), F.col("value").alias("texto")
    )
    return index.join(texts, "fichero")


def corpus_words(corpus: DataFrame) -> DataFrame:
    """Una fila por palabra de cada obra, en minúsculas: como hace comun.corpus.words en Python."""
    return corpus.select(
        "fichero", "region", "idioma",
        F.explode(F.regexp_extract_all("texto", F.lit(WORD_PATTERN_JAVA), 0)).alias("palabra"),
    ).withColumn("palabra", F.lower("palabra"))


def word_counts(words: DataFrame) -> DataFrame:
    """Cuántas veces aparece cada palabra en todo el corpus: lo mismo que el MapReduce de la lección 03."""
    return words.groupBy("palabra").agg(F.count("*").alias("veces"))


def without_stopwords(spark: SparkSession, words: DataFrame) -> DataFrame:
    """Quita las palabras vacías de cada idioma, con un anti-join contra una tabla pequeña."""
    stopwords = spark.createDataFrame(
        [(language, word) for language, words_ in STOPWORDS.items() for word in words_], "idioma STRING, palabra STRING"
    )
    return words.join(F.broadcast(stopwords), ["idioma", "palabra"], "left_anti")


def top_words_by_region(words: DataFrame, n: int = 5) -> DataFrame:
    """Las n palabras más frecuentes de cada región, con una función de ventana."""
    counts = words.groupBy("region", "palabra").agg(F.count("*").alias("veces"))
    rank = F.row_number().over(Window.partitionBy("region").orderBy(F.desc("veces"), "palabra"))
    return counts.withColumn("puesto", rank).where(F.col("puesto") <= n).orderBy("region", "puesto")


def creature_variants(spark: SparkSession, catalog_path: Path = CATALOG_PATH) -> DataFrame:
    """Una fila por cada forma de nombrar a cada criatura: su nombre en el catálogo, en Wikidata y las variantes."""
    catalog = spark.read.parquet(str(catalog_path)).collect()
    rows = set()
    for creature in catalog:
        names = [creature["nombre"], creature["nombre_es_wikidata"], creature["nombre_en_wikidata"]]
        names += EXTRA_VARIANTS.get(creature["id"], [])
        for name in names:
            if name and WORD_PATTERN.fullmatch(name):  # solo nombres de una palabra
                rows.add((creature["id"], creature["nombre"], creature["region"], name.lower()))
    return spark.createDataFrame(sorted(rows), "criatura_id STRING, nombre STRING, region_criatura STRING, palabra STRING")


def creature_mentions(words: DataFrame, variants: DataFrame) -> DataFrame:
    """Cuántas veces aparece cada criatura en cada obra. La tabla de variantes es pequeña: se difunde."""
    return (
        words.join(F.broadcast(variants), "palabra")
        .groupBy("nombre", "region_criatura", "fichero", "region")
        .agg(F.count("*").alias("menciones"), F.array_sort(F.collect_set("palabra")).alias("formas"))
        .withColumn("misma_region", F.col("region") == F.col("region_criatura"))
        .orderBy(F.desc("menciones"), "nombre")
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Procesa el corpus de mitologías con Spark.")
    parser.add_argument("--esperar", action="store_true", help="no cerrar la sesión hasta pulsar Intro")
    args = parser.parse_args()

    spark = SparkSession.builder.appName("corpus").getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")

    start = time.perf_counter()
    corpus = read_corpus(spark).cache()
    print(f"{corpus.count()} obras leídas en {es(time.perf_counter() - start, 1)} s, en {corpus.rdd.getNumPartitions()} particiones")
    words = corpus_words(corpus).cache()

    start = time.perf_counter()
    counts = word_counts(words).cache()
    total = counts.agg(F.sum("veces")).first()[0]
    print(f"\n{es(total)} palabras, {es(counts.count())} distintas, en {es(time.perf_counter() - start, 1)} s")
    print("Las diez más frecuentes (compáralas con las del MapReduce de la lección 03):")
    counts.orderBy(F.desc("veces"), F.desc("palabra")).show(10)

    meaningful = without_stopwords(spark, words)
    print("Las cinco palabras más frecuentes de cada región, sin palabras vacías:")
    top_words_by_region(meaningful).show(35, truncate=False)

    start = time.perf_counter()
    mentions = creature_mentions(words, creature_variants(spark)).cache()
    print(f"Menciones de las criaturas del catálogo ({es(time.perf_counter() - start, 1)} s):")
    mentions.show(40, truncate=False)
    found = {row["nombre"] for row in mentions.select("nombre").distinct().collect()}
    all_names = {row["nombre"] for row in spark.read.parquet(str(CATALOG_PATH)).select("nombre").collect()}
    print(f"Criaturas sin ninguna mención: {', '.join(sorted(all_names - found)) or 'ninguna'}")

    if args.esperar:
        print("\nInterfaz web: http://localhost:4040. Pulsa Intro para terminar.")
        input()
    spark.stop()


if __name__ == "__main__":
    main()
