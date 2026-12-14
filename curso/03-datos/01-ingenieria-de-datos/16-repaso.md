---
id: 03-01-16
titulo: "Repaso: Ingeniería de datos"
parte: 03
modulo: 01
nivel: intermedio
tipo: practica
esencial: pendiente
prerrequisitos: [03-01-01, 03-01-02, 03-01-03, 03-01-04, 03-01-05, 03-01-06, 03-01-07, 03-01-08, 03-01-09, 03-01-10, 03-01-11, 03-01-12, 03-01-13, 03-01-14, 03-01-15]
volatilidad: estable
revisado: 2026-12
---

# Repaso: Ingeniería de datos

## Qué vas a repasar

- [Los datos de un sistema de IA](01-los-datos-de-un-sistema-de-ia.md): la ingeniería de datos y el
  *pipeline* como idea.
- [Formatos de texto: CSV, JSON, YAML y TOML](02-formatos-de-texto-csv-json-yaml-y-toml.md): qué formato
  para qué, y las trampas de YAML.
- [Formatos columnares: Parquet](03-formatos-columnares-parquet.md): filas frente a columnas.
- [SQL para consultar datos](04-sql-para-consultar-datos.md): `SELECT`, `WHERE`, `GROUP BY` y `JOIN`
  con DuckDB.
- [Extraer datos de fuentes abiertas](05-extraer-datos-de-fuentes-abiertas.md): licencias, límites,
  identificadores fijos y copia guardada.
- [ETL y ELT](06-etl-y-elt.md): dónde y cuándo se transforma.
- [Las herramientas de ETL y ELT hoy](07-las-herramientas-de-etl-y-elt-hoy.md): tipos, licencias y dbt.
- [Calidad del dato](08-calidad-del-dato.md): cinco dimensiones, errores y avisos.
- [Data lake, data warehouse y lakehouse](09-data-lake-data-warehouse-y-lakehouse.md): qué guarda cada
  uno y para quién.
- [Los data warehouses hoy](10-los-data-warehouses-hoy.md): el mercado y PostgreSQL en tu equipo.
- [Un warehouse columnar: ClickHouse o BigQuery](11-un-warehouse-columnar-clickhouse-o-bigquery.md):
  cuánto cambia guardar por columnas.
- [Pipelines y orquestación](12-pipelines-y-orquestacion.md): DAG, programación, reintentos e
  idempotencia.
- [Los orquestadores de hoy](13-los-orquestadores-de-hoy.md): Airflow, Prefect, Dagster y cómo elegir.
- [Construye el pipeline del catálogo](14-construye-el-pipeline-del-catalogo.md): extraer, transformar,
  validar y cargar.
- [Orquesta tu pipeline: Prefect o Airflow](15-orquesta-tu-pipeline-prefect-o-airflow.md): el mismo
  *pipeline*, como tareas de un orquestador.

## La idea clave

Los datos llegan repartidos, en formatos distintos y con errores. La ingeniería de datos construye el
camino que los lleva hasta quien los usa: los extrae respetando la licencia y los límites de la fuente,
los transforma antes o después de cargarlos, comprueba su calidad y los guarda en el formato y el almacén
adecuados a su volumen y a quien los consulta. Un orquestador ejecuta ese camino solo, en orden, con
reintentos y registro, y cada paso se puede repetir sin causar daño.

## Pruébalo

Responde a estas preguntas sin mirar las lecciones. Después comprueba tus respuestas en la sección
[Soluciones](#soluciones), al final de esta lección.

1. Te piden analizar una sola vez un CSV de ventas que te ha pasado un compañero. ¿Escribirías un
   *pipeline* con sus pruebas? ¿Y si el mismo CSV llegara cada lunes y alimentara un informe para
   dirección?
2. En el `compose.yaml` de un compañero pone `image: postgres` y, más abajo, `version: 3.10` y
   `pais: no`, sin comillas. ¿Qué problemas ves?
3. Lees con pandas dos de las cinco columnas de un CSV de un millón de filas, y tarda lo mismo que leerlo
   entero. Con Parquet, tarda menos. ¿Por qué?
4. Escribe una consulta SQL que diga cuántas criaturas de cada tipo hay en el catálogo, de más a menos.
5. Quieres completar tu lista de 300 libros con su año de publicación, que está en Wikidata. Tu primer
   programa busca cada libro por su título. ¿Qué puede salir mal y cómo lo arreglas?
6. Un hospital quiere un almacén de datos para investigación con los datos de sus pacientes. ¿ETL o ELT?
   - a) ELT: así se conservan todos los datos originales en el almacén.
   - b) ETL, al menos para quitar o seudonimizar los datos que identifican a los pacientes antes de
     cargar.
   - c) Da igual: los dos cargan los mismos datos.
7. Una herramienta tiene su código en GitHub con la licencia Elastic License 2.0. ¿Es de código
   abierto? ¿Puedes usarla dentro de tu empresa? ¿Y ofrecerla como servicio a tus clientes?
8. Clasifica como error o como aviso, en el *pipeline* de un catálogo de productos: un producto con
   precio negativo; un producto sin foto; dos productos con la misma referencia; la descripción en
   inglés de un producto, que viene de un proveedor externo, vacía.
9. ¿Dónde guardarías cada cosa: un *data warehouse*, un *data lake* o la base de datos de la aplicación?
   Los pedidos que se están creando ahora mismo en una tienda en línea; los informes de ventas por mes
   de los últimos cinco años; dos millones de fotos de productos para entrenar un modelo.
10. Usas PostgreSQL como almacén y tu tabla de visitas ha pasado de un millón a quinientos millones de
    filas. Las consultas que resumen por día tardan minutos. ¿Por qué, y qué harías?
11. En la lección 11, el nivel medio de las Islas Áureas salió 12,3 en PostgreSQL y 12,2 en ClickHouse.
    ¿Está mal alguno de los dos?
12. Una tarea hace `INSERT INTO ventas SELECT * FROM ventas_de_ayer`. Se reintenta tras un fallo justo
    después del `INSERT`. ¿Qué pasa? ¿Cómo la harías idempotente? Y, ¿qué significa `0 6 * * 1`?
13. Un equipo de tres personas que programa en Python quiere orquestar cuatro *pipelines* sencillos y
    no tiene a nadie para mantener servidores. ¿Le recomendarías Airflow instalado por ellos?
14. En el *pipeline* de la práctica, ¿por qué las rutas de entrada y salida son parámetros de las
    funciones? ¿Y por qué `catalogo.duckdb` no se guarda en el repositorio, pero `catalogo.parquet` sí?
15. En el DAG de Airflow de la práctica, la transformación escribe un Parquet intermedio y pasa su ruta
    a las demás tareas, mientras que en Prefect se pasan la tabla directamente. ¿Por qué?

### Reto

Añade un paso a tu *pipeline* orquestado, por el camino que elegiste en la práctica 15: una tarea final,
después de cargar, que calcule el resumen por región de la lección 04 (criaturas, nivel medio y
hostiles) y lo escriba en un fichero `resumen_por_region.csv` **en una carpeta temporal**, no en
`proyectos/`. Debe:

- reutilizar el catálogo que carga la tarea anterior, sin volver a leer las fichas;
- ejecutarse solo si la carga ha ido bien;
- ser idempotente: ejecutar el flujo dos veces deja el mismo fichero.

Ejecuta el flujo, mira la nueva tarea en la interfaz del orquestador y comprueba el fichero.

## Resumen

- Un *pipeline* extrae, transforma, valida y carga, y está escrito como un programa que se puede
  repetir.
- Cada formato sirve para algo: CSV para tablas que leen personas, JSON para datos anidados y API,
  YAML y TOML para configuración, Parquet para tablas que leen programas.
- SQL es el idioma común de las bases de datos y los almacenes, y DuckDB lo trae a Python sin servidor.
- Los almacenes columnares resumen millones de filas en milisegundos; PostgreSQL basta para volúmenes
  pequeños.
- Un orquestador ejecuta el *pipeline* solo, con reintentos y registro; cada paso tiene que ser
  idempotente.

## Siguiente lección

[Módulo 2. Big Data con Hadoop y Spark](../02-big-data-hadoop-y-spark/README.md)

## Soluciones

1. Para un análisis de una sola vez, no: basta con abrirlo con pandas o en un *notebook*; un *pipeline*
   con pruebas costaría más que el análisis. Si llega cada lunes y alimenta un informe, sí: el proceso
   se repite, otras personas dependen del resultado y conviene que sea siempre el mismo, con
   comprobaciones de calidad.

2. `image: postgres` no fija la versión: cada vez que se descargue puede ser otra, y el entorno deja de
   ser reproducible. Además, YAML convierte solos los valores sin comillas: `3.10` se lee como el número
   3,1 y `no` como falso. Pon las versiones con etiqueta concreta y entre comillas cualquier texto que
   pueda parecer otra cosa: `version: "3.10"`, `pais: "no"`.

3. CSV guarda por filas: para encontrar dos columnas hay que leer y separar cada línea entera, así que
   leer menos columnas apenas ahorra trabajo. Parquet guarda cada columna junta, así que el lector va
   directamente a las dos que pides y se salta el resto. Además, cada columna está comprimida y con su
   tipo.

4. Una solución:

   ```sql
   SELECT tipo, count(*) AS criaturas
   FROM catalogo
   GROUP BY tipo
   ORDER BY criaturas DESC, tipo
   ```

   `GROUP BY` junta las filas del mismo tipo y `count(*)` las cuenta. Con las fichas del canon, el
   primero es `espiritu`, con 5 criaturas.

5. Buscar por título falla con títulos repetidos (varios libros o películas con el mismo nombre), con
   títulos en otro idioma y con títulos que cambian. Hazlo como en el catálogo: elige una vez, a mano o
   con ayuda, el identificador fijo de Wikidata (`Q...`) de cada libro, guárdalo en un fichero de
   fuentes y enlaza por él. Además, pide los libros en bloques, espera si la API responde 429,
   identifícate con el `User-Agent` y guarda una copia de lo descargado.

6. La b. Los datos que identifican a los pacientes no deben llegar al almacén, así que se quitan o se
   seudonimizan antes de cargar: eso es ETL, al menos en esa parte. La a es justo el riesgo: cargar en
   bruto datos personales que la investigación no necesita. La c es falsa: con ETL, al destino solo
   llegan los datos ya transformados.

7. No es de código abierto: la ELv2 es una licencia de código visible, porque restringe un uso. Usarla
   dentro de tu empresa suele estar permitido. Ofrecerla como servicio gestionado a terceros, no: es
   precisamente lo que prohíbe. Lee siempre la licencia de la parte que vas a usar.

8. Precio negativo: error, porque el dato es inválido y publicarlo haría daño. Sin foto: aviso, porque
   el producto puede venderse igual y alguien la añadirá. Referencia repetida: error de unicidad. La
   descripción en inglés vacía de un proveedor externo: aviso, porque no es imprescindible y la fuente no
   está en tus manos; se documenta y se revisa.

9. Los pedidos que se están creando: en la base de datos de la aplicación, que lee y escribe registros
   sueltos. Los informes de ventas por mes: en un *data warehouse*, con tablas limpias y SQL. Las fotos
   para entrenar: en un *data lake*, que guarda ficheros de cualquier tipo de forma barata.

10. PostgreSQL guarda por filas, así que una consulta que resume una o dos columnas lee la tabla entera:
    con quinientos millones de filas, se nota. Movería la tabla de visitas a un almacén columnar, como
    ClickHouse, o a uno gestionado, y dejaría en PostgreSQL las tablas pequeñas.

11. Ninguno está mal. El valor exacto es 12,25, un empate, y cada motor sigue una regla distinta para
    redondearlo: ClickHouse redondea los empates de los números decimales al par más cercano, y
    PostgreSQL hacia arriba. Por eso conviene comprobar los resultados al cambiar de motor, aunque el
    SQL sea el mismo.

12. Las ventas de ayer quedan duplicadas: la tarea las añadió, falló después y el reintento las añadió
    otra vez. Para hacerla idempotente, borra primero las ventas de ese día y después insértalas, en la
    misma transacción, o sobrescribe la partición del día. `0 6 * * 1` significa "a las 6:00 de cada
    lunes".

13. Probablemente no. Airflow pide varios servicios encendidos, casi 2 GB de memoria y alguien que lo
    mantenga. Para un equipo pequeño de Python, Prefect es más ligero; y si no quieren mantener nada, la
    versión gestionada de un orquestador o el de su nube.

14. Para poder probar el *pipeline* completo en una carpeta temporal, sin tocar el catálogo de verdad ni
    depender de dónde está el repositorio. `catalogo.parquet` y `catalogo.csv` son pequeños, salen
    siempre iguales y los usarán los módulos siguientes sin ejecutar el *pipeline*. La base de DuckDB es
    binaria, depende de la versión de DuckDB y se regenera en segundos, así que no merece la pena
    guardarla.

15. En Airflow, cada tarea se ejecuta en un proceso distinto, y lo que se pasan se guarda en su base de
    datos: no cabe una tabla de pandas. Por eso se pasa una referencia, la ruta del Parquet. En Prefect,
    con la configuración de la práctica, las tareas se ejecutan en el mismo proceso y se pueden pasar los
    datos en memoria.

**Reto.** Una solución con Prefect: una tarea nueva que recibe la tabla y la carpeta, y que el flujo
llama después de `load`:

```python
@task
def summarize(table: pd.DataFrame, output_dir: Path) -> None:
    summary = (table.groupby("region")
               .agg(criaturas=("id", "count"), nivel_medio=("nivel_desafio", "mean"),
                    hostiles=("comportamiento", lambda c: (c == "hostil").sum()))
               .round(1).sort_values("nivel_medio", ascending=False))
    summary.to_csv(output_dir / "resumen_por_region.csv", lineterminator="\n")
```

En el flujo, `load(table, output_dir)` y después `summarize(table, Path(tempfile.gettempdir()))`. Si
`load` falla, el flujo se detiene antes de llegar a `summarize`. En Airflow, la tarea recibe la ruta del
Parquet intermedio, lo lee con `pd.read_parquet` y se encadena con `load(staging) >> summarize(staging)`.
En los dos, escribir el fichero completo cada vez, en lugar de añadir filas, hace la tarea idempotente.
Fíjate en el nivel medio de las Islas Áureas en tu fichero: pandas también redondea 12,25 a 12,2,
como ClickHouse en la pregunta 11.
