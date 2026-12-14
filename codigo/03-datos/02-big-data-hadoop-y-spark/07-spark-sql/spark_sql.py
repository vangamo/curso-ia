"""Spark SQL sobre los registros de partidas (Parte III, Módulo 2, lección 07).

Lee los eventos limpios que guardó en Parquet el programa de la lección 06: ejecútalo antes. Hace la
misma consulta con SQL y con DataFrames y comprueba que Spark las convierte en el mismo plan.
Después usa dos funciones de ventana: las criaturas más frecuentes de cada región y el acumulado de
partidas por día.

Dentro del contenedor de Spark (lección 05), desde la carpeta de la lección 05:

    docker compose exec spark python 03-datos/02-big-data-hadoop-y-spark/07-spark-sql/spark_sql.py
"""

import argparse
from datetime import date

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F

from comun.eventos_spark import read_catalog, read_clean_events

GAMES_BY_REGION_SQL = """
SELECT region, COUNT(*) AS partidas, ROUND(AVG(jugadores), 2) AS jugadores_medios
FROM eventos
WHERE tipo_evento = 'inicio_partida'
GROUP BY region
ORDER BY partidas DESC
"""

TOP_CREATURES_SQL = """
WITH por_criatura AS (
    SELECT e.region, c.nombre, COUNT(*) AS encuentros
    FROM eventos AS e
    JOIN catalogo AS c ON c.id = e.criatura_id
    WHERE e.tipo_evento = 'encuentro'
    GROUP BY e.region, c.nombre
)
SELECT region, nombre, encuentros, puesto
FROM (
    SELECT *, RANK() OVER (PARTITION BY region ORDER BY encuentros DESC) AS puesto
    FROM por_criatura
)
WHERE puesto <= 3
ORDER BY region, puesto
"""

DAILY_RUNNING_TOTAL_SQL = """
SELECT fecha, COUNT(*) AS partidas,
       SUM(COUNT(*)) OVER (ORDER BY fecha) AS acumulado
FROM eventos
WHERE tipo_evento = 'inicio_partida'
GROUP BY fecha
ORDER BY fecha
"""


def games_by_region(events: DataFrame) -> DataFrame:
    """La primera consulta, escrita con DataFrames en lugar de SQL."""
    return (
        events.where(F.col("tipo_evento") == "inicio_partida")
        .groupBy("region")
        .agg(F.count("*").alias("partidas"), F.round(F.avg("jugadores"), 2).alias("jugadores_medios"))
        .orderBy(F.desc("partidas"))
    )


def register_views(spark: SparkSession, events: DataFrame, catalog: DataFrame) -> None:
    """Da nombre a los DataFrames para usarlos desde SQL. Las vistas solo existen en esta sesión."""
    events.createOrReplaceTempView("eventos")
    catalog.createOrReplaceTempView("catalogo")


def main() -> None:
    parser = argparse.ArgumentParser(description="Spark SQL sobre los registros de partidas.")
    parser.add_argument("--desde", type=date.fromisoformat, default=date(2024, 7, 1))
    parser.add_argument("--hasta", type=date.fromisoformat, default=date(2024, 7, 31))
    args = parser.parse_args()

    spark = SparkSession.builder.appName("spark-sql").getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")
    events = read_clean_events(spark, start=args.desde, end=args.hasta)
    register_views(spark, events, read_catalog(spark))

    with_sql = spark.sql(GAMES_BY_REGION_SQL)
    with_dataframes = games_by_region(events)
    print("Partidas por región, con SQL:")
    with_sql.show()
    print("¿El mismo plan con SQL y con DataFrames?", with_sql.sameSemantics(with_dataframes))
    print("Plan físico de la consulta en SQL:")
    with_sql.explain()

    print("Las tres criaturas con más encuentros de cada región (RANK):")
    spark.sql(TOP_CREATURES_SQL).show(30, truncate=False)

    print("Partidas por día y acumulado (SUM ... OVER):")
    spark.sql(DAILY_RUNNING_TOTAL_SQL).show(7)

    spark.stop()


if __name__ == "__main__":
    main()
