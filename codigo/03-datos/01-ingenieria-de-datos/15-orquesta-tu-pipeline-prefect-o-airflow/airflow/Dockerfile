# Airflow para el camino B de la lección 15 (Parte III, Módulo 1): la imagen oficial "slim" (solo el
# núcleo de Airflow, sin proveedores para otros servicios), con las
# bibliotecas que usa el pipeline de la lección 14.
FROM apache/airflow:slim-3.4.1-python3.14

# La documentación de Airflow pide instalar también apache-airflow con su versión exacta, para que
# pip no la cambie al resolver las demás.
RUN pip install --no-cache-dir \
    "apache-airflow==3.4.1" \
    "pandas>=3.1" "pyarrow>=26.0" "duckdb>=2.0" "httpx>=0.28" "pyyaml>=6.0"
