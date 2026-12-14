# Spark para el Módulo 2 de la Parte III (lección 05): la imagen oficial de Spark con Java 21, más
# un Python moderno y las bibliotecas que usan el generador de partidas y las pruebas. Spark se queda
# en su contenedor: no entra en el proyecto de uv del curso.
FROM spark:4.3.0-scala2.13-java21-python3-ubuntu

USER root

# La imagen trae el Python de Ubuntu 22.04, la versión 3.10, y Spark 4.3 pide la 3.11 o posterior.
# Instalamos Python 3.13 con uv, la misma herramienta que usa el curso, en un entorno propio.
# pandas, por debajo de la 3: PySpark 4.3 avisa de que aún no la admite del todo.
COPY --from=ghcr.io/astral-sh/uv:0.8.19 /uv /usr/local/bin/uv
ENV UV_PYTHON_INSTALL_DIR=/opt/python
RUN uv venv /opt/venv --python 3.13 \
    && uv pip install --no-cache --python /opt/venv/bin/python \
       "numpy>=2.0" "pyarrow>=18.0" "pandas>=2.2,<3" "pytest>=8.0" "pyyaml>=6.0"

# Que Spark y "python" usen ese Python, y que encuentre PySpark (que viene con Spark, en
# /opt/spark/python) y el código común del curso
ENV PATH=/opt/venv/bin:/opt/spark/bin:$PATH \
    PYSPARK_PYTHON=/opt/venv/bin/python \
    PYSPARK_DRIVER_PYTHON=/opt/venv/bin/python \
    PYTHONPATH=/opt/spark/python:/opt/spark/python/lib/py4j-0.10.9.9-src.zip:/curso/codigo

# Configuración de Spark para un portátil: memoria del driver y particiones del shuffle
COPY spark-defaults.conf /opt/spark/conf/spark-defaults.conf

USER spark
WORKDIR /curso/codigo
