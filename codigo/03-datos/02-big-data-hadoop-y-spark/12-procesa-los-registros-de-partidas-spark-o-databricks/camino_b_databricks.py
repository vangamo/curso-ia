# Databricks notebook source
# MAGIC %md
# MAGIC # Práctica 12, camino B: los registros de partidas en Databricks Free Edition
# MAGIC
# MAGIC Este cuaderno hace lo mismo que el camino A, con las mismas funciones (`registros.py`), en
# MAGIC Databricks:
# MAGIC
# MAGIC 1. Crea un esquema y un *volume* de Unity Catalog para la práctica.
# MAGIC 2. Genera los registros de partidas en el *volume*, con la misma semilla que en tu equipo.
# MAGIC 3. Los limpia, guarda los eventos limpios en Parquet y calcula las dos tablas.
# MAGIC 4. Compara los totales con la referencia (`referencia.json`).
# MAGIC
# MAGIC Antes de ejecutarlo, sigue los pasos de la lección 12 para subir el código al *volume*. Ejecuta
# MAGIC las celdas en orden, de una en una. Al terminar, ejecuta la última celda para borrarlo todo.

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1. El esquema y el *volume*
# MAGIC
# MAGIC El catálogo `workspace` lo crea Databricks con tu cuenta. Dentro, la práctica usa un esquema,
# MAGIC `bestiario`, y un *volume*, `archivos`: una carpeta de ficheros gestionada por Unity Catalog.

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS workspace.bestiario;
# MAGIC CREATE VOLUME IF NOT EXISTS workspace.bestiario.archivos;

# COMMAND ----------

# MAGIC %md
# MAGIC Ahora sube los ficheros al *volume*, como explica la lección: `registros.py`, la carpeta `comun`
# MAGIC (con `__init__.py`, `formato.py` y `partidas.py`), `catalogo.parquet` y `referencia.json`. Después,
# MAGIC ejecuta la celda siguiente: comprueba que están todos.

# COMMAND ----------

from pathlib import Path

VOLUME = Path("/Volumes/workspace/bestiario/archivos")
CODE_DIR = VOLUME / "codigo"
NEEDED = ["codigo/registros.py", "codigo/comun/__init__.py", "codigo/comun/formato.py",
          "codigo/comun/partidas.py", "catalogo.parquet", "referencia.json"]

missing = [name for name in NEEDED if not (VOLUME / name).exists()]
print("Faltan: " + ", ".join(missing) if missing else "Están todos los ficheros.")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 2. Generar los registros
# MAGIC
# MAGIC La escala por defecto, 1, genera unos 17 millones de líneas en 1.096 ficheros. Si la cuota diaria
# MAGIC de la Free Edition no alcanza, usa la escala 0.1: la referencia tiene las dos.

# COMMAND ----------

dbutils.widgets.dropdown("escala", "1", ["1", "0.1"], "Escala")
SCALE = dbutils.widgets.get("escala")

# COMMAND ----------

import sys
import time

sys.path.insert(0, str(CODE_DIR))  # para importar registros y comun desde el volume

from comun.partidas import load_creatures, write_logs

LOGS_DIR = VOLUME / "registros"
start = time.perf_counter()
lines = write_logs(LOGS_DIR, scale=float(SCALE), creatures=load_creatures(VOLUME / "catalogo.parquet"))
print(f"{lines:,} líneas en {LOGS_DIR}, en {time.perf_counter() - start:.0f} s".replace(",", "."))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 3. Limpiar, guardar y calcular
# MAGIC
# MAGIC Las mismas funciones que en el camino A. En Databricks, la sesión de Spark ya existe: es la
# MAGIC variable `spark`.

# COMMAND ----------

from registros import clean, daily_activity, group_history, read_raw, reference_totals, write_events

start = time.perf_counter()
events, report = clean(read_raw(spark, str(LOGS_DIR)))
print(report)

EVENTS_DIR = VOLUME / "eventos"
write_events(events, str(EVENTS_DIR))
print(f"Eventos limpios en Parquet: {EVENTS_DIR} ({time.perf_counter() - start:.0f} s)")

# COMMAND ----------

clean_events = spark.read.parquet(str(EVENTS_DIR))
activity, history = daily_activity(clean_events), group_history(clean_events)
display(activity)

# COMMAND ----------

display(history)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 4. Comparar con la referencia

# COMMAND ----------

import json

from registros import differences

totals = reference_totals(report, activity, history)
reference = json.loads((VOLUME / "referencia.json").read_text(encoding="utf-8"))["escalas"].get(SCALE)
problems = differences(totals, reference, SCALE)
print("Coincide con la referencia." if not problems else "No coincide con la referencia:\n  " + "\n  ".join(problems))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 5. Borrarlo todo
# MAGIC
# MAGIC Borra el esquema, con el *volume* y todos sus ficheros: el código, los registros, el Parquet y la
# MAGIC referencia. Después, borra este cuaderno desde el espacio de trabajo.

# COMMAND ----------

# MAGIC %sql
# MAGIC DROP SCHEMA IF EXISTS workspace.bestiario CASCADE;
