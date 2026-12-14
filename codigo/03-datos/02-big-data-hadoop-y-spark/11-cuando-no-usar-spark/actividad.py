"""Lo que comparten las dos medidas de la lección 11 (Parte III, Módulo 2): la consulta y cómo comparar.

La misma consulta SQL, la actividad diaria de cada región, se ejecuta en DuckDB (medida_duckdb.py, en
el proyecto de uv) y en Spark (medida_spark.py, en el contenedor). Los dos leen la tabla "eventos":
primero desde los JSON Lines comprimidos y después desde el Parquet que escribe la lección 06.

COUNT(DISTINCT evento_id) descarta las líneas repetidas, y las cortadas no tienen tipo de evento: así
la consulta no necesita un paso de limpieza aparte.
"""

import hashlib
import os
import sys

from comun.formato import es

DAILY_ACTIVITY_SQL = """
SELECT fecha, region,
       COUNT(DISTINCT evento_id) FILTER (WHERE tipo_evento = 'inicio_partida') AS partidas,
       COUNT(DISTINCT evento_id) FILTER (WHERE tipo_evento = 'encuentro') AS encuentros,
       COUNT(DISTINCT evento_id) FILTER (WHERE resultado = 'victoria') AS victorias,
       COUNT(DISTINCT grupo_id) AS grupos
FROM eventos
WHERE tipo_evento IS NOT NULL
GROUP BY fecha, region
ORDER BY fecha, region
"""

COLUMNS = ("fecha", "region", "partidas", "encuentros", "victorias", "grupos")


def fingerprint(rows) -> str:
    """Un resumen del resultado que no depende del motor: filas, totales y SHA-256 de las filas en texto."""
    lines = [",".join(str(value) for value in row) for row in rows]
    totals = [sum(row[i] for row in rows) for i in range(2, len(COLUMNS))]
    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()[:16]
    return (f"{es(len(rows))} filas; partidas, encuentros, victorias y grupos: {', '.join(es(t) for t in totals)}; "
            f"SHA-256 {digest}")


def machine() -> str:
    """Qué equipo hace la medida: procesadores y sistema."""
    return f"{os.cpu_count()} procesadores lógicos, {sys.platform}, Python {sys.version.split()[0]}"
