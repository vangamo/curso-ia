# Tareas

Las tareas marcadas con **(autor)** las hace el autor del curso. El resto las prepara Claude y las
revisa el autor. Las tareas del autor se desglosan en `manual-tasks.md` según la decisión 13 del
diseño.

**Qué incluye cada tarea de lección**, salvo que diga otra cosa:

- redacta la lección con la plantilla, con su `tipo` y su `volatilidad` según la decisión 1 del
  diseño;
- añade sus términos al glosario y enlaza los que ya existen en su primera aparición del módulo;
- rellena su ficha en `piloto.md`;
- verifica sus `prerrequisitos` conceptuales, que pueden ser lecciones de la Parte II;
- verifica que no repite lo que la Parte II ya explicó, enlazándolo.

**Si la lección tiene código**, además:

- el programa y sus pruebas van en `codigo/03-datos/01-ingenieria-de-datos/`, con la ruta de la
  lección;
- las salidas que muestra la lección son de una ejecución real;
- `uv run pytest` pasa desde `codigo/`;
- la fila "Código y pruebas" de la ficha está rellena.

**Si la lección es de herramientas (07, 10, 11 y 13)**, además, según la decisión 3:

- sigue la estructura de seis partes;
- comprueba cada herramienta en su fuente oficial y anota la fecha y las fuentes en "Datos de producto
  comprobados";
- aplica el criterio de la decisión 3 para elegir la herramienta que explica a fondo, y anota en la
  ficha las fuentes de demanda y su fecha;
- verifica los escenarios "Panorama de herramientas", "Código abierto en local", "Código abierto y
  licencias", "Criterio de elección de las herramientas" y, si la lección tiene una herramienta
  empresarial guiada, "Herramienta empresarial gratuita";
- si supera la longitud máxima, se divide según la decisión 3 y se actualiza la delta de la spec.

## 1. Base del código y preparación

- [x] 1.1 Añadir PyArrow, DuckDB, Prefect y dbt-duckdb a `codigo/pyproject.toml` según la decisión 10.
  Verificar que `uv lock` resuelve, que `uv run pytest` sigue pasando entero y que la imagen del curso
  se construye; anotar en `piloto.md` las versiones y cuánto crece la imagen.
- [x] 1.2 Elegir a mano el identificador de Wikidata de cada una de las 22 criaturas, según la
  decisión 6, y guardarlos en el fichero de fuentes de la lección 14. Descargar sus datos con la API de
  entidades y guardar la copia en JSON. Verificar que cada identificador corresponde a la criatura de
  la tradición correcta, o que el campo queda vacío con su motivo anotado en la ficha de la 14.
- [x] 1.3 Escribir el *pipeline* de la práctica 14 (extraer, transformar, validar y cargar) según la
  decisión 7, con sus pruebas:
  - cada paso con datos pequeños;
  - una validación que falla con datos malos;
  - el *pipeline* completo en una carpeta temporal da el mismo catálogo que el guardado.

  Verificar que `uv run pytest` pasa sin red y que ninguna ficha de `proyectos/el-bestiario/criaturas/`
  cambia (`git status`).
- [x] 1.4 Generar el catálogo en `proyectos/el-bestiario/datos/` y escribir su `README.md` según la
  decisión 9. Añadir la base de DuckDB y las salidas de dbt al `.gitignore`. Verificar que
  ejecutar el *pipeline* dos veces no cambia `catalogo.parquet` ni `catalogo.csv`, y que
  `git check-ignore` excluye la base.
- [x] 1.5 Preparar la prueba en local de la lección 07: un proyecto de dbt con el adaptador de DuckDB
  que transforma el catálogo con modelos SQL. Verificar que `dbt run` y `dbt test` terminan bien
  desde la carpeta del proyecto de dbt con `uv run --group dbt`, y que una prueba de pytest comprueba el resultado. Si dbt no se
  instala, cambiar a dlt según el riesgo del diseño y anotarlo.
- [x] 1.6 Preparar la prueba en local de la lección 10: un `compose.yaml` con la imagen oficial de
  PostgreSQL, con la versión fijada y un volumen, y un programa que carga el catálogo y lo consulta con
  SQL desde Python, con sus pruebas. Elegir el cliente de Python según la decisión 10 y comprobar
  `uv lock`. Verificar que arranca, que la consulta devuelve las 22 criaturas, que los datos siguen tras
  `docker compose down` y `up`, y medir la memoria con `docker stats`.
- [x] 1.7 Preparar el camino A de la lección 11 según la decisión 4: un `compose.yaml` con la imagen
  oficial de ClickHouse, con la versión fijada y un volumen, y un programa que carga
  `catalogo.parquet`, hace las consultas comunes y consulta desde Python con clickhouse-connect, con sus
  pruebas, y la medida con un fichero generado más grande. Verificar que arranca, que la consulta
  devuelve las 22 criaturas y medir la memoria con `docker stats`.
- [ ] 1.8 Preparar el camino B de la lección 11 según la decisión 4: comprobar en la documentación
  oficial que el *sandbox* de BigQuery sigue sin pedir tarjeta y sus límites, y hacer el camino
  completo: crear el conjunto de datos, subir el catálogo, hacer las mismas consultas que en el camino
  A, consultar desde Python y borrarlo todo. Verificar que cada paso funciona tal como estará escrito
  y que los resultados coinciden con los de ClickHouse, y anotar la fecha y los límites en "Datos de
  producto comprobados". Si el *sandbox* ya no cumple el criterio, anotarlo y retirar el camino según
  el riesgo del diseño. **Usa una cuenta de Google: pedir al autor cuál antes de crear nada.**
- [x] 1.9 Comprobar, en un proyecto aparte, las órdenes de instalación y arranque de Airflow, Prefect y
  Dagster que dará la lección 13, y las de dlt que dará la 07. Verificar que cada orden funciona tal
  como estará escrita y anotar las versiones en `piloto.md`.
- [x] 1.10 Escribir el flujo de Prefect de la práctica 15 (camino A) según la decisión 8. Verificar que
  se ejecuta con `uv run` en el equipo y dentro del contenedor del curso, que reintenta la extracción
  cuando falla, y que la importación del código de la 14 funciona en sus pruebas.
- [x] 1.11 Escribir el DAG de Airflow y su `compose.yaml` con `Dockerfile` (camino B) según la
  decisión 8. Verificar que el contenedor arranca, que el DAG aparece en la interfaz y termina bien, y
  medir la memoria con `docker stats`. Anotar la versión de Airflow y la memoria en `piloto.md`.
- [x] 1.12 Crear `piloto.md` según la decisión 13:
  - la ficha;
  - las reglas de decisión con las tres nuevas;
  - el formulario con sus preguntas nuevas;
  - el Lector A;
  - las fichas de la ilustración y de los esquemas;
  - las secciones de revisión final y "Para el siguiente change".

  Verificar que no tiene revisión temprana.
- [x] 1.13 Añadir a `manual-tasks.md` la sección del módulo, con el identificador `03-01-LL`, según la
  decisión 13. Verificar que hay una tarea por lección para el Lector A y otra para el autor, y la de
  revisar las tablas de herramientas.

## 2. Los datos y sus formatos

- [x] 2.1 Redactar `01-los-datos-de-un-sistema-de-ia.md` con su diagrama en Mermaid.
- [x] 2.2 Redactar `02-formatos-de-texto-csv-json-yaml-y-toml.md` según la decisión 2, con la lectura de
  YAML y TOML desde Python y su salida real. Enlazar 02-01-08 sin repetirla. Verificar el escenario
  "Formatos de configuración".
- [x] 2.3 Redactar `03-formatos-columnares-parquet.md`, con la medida de tamaño y tiempo frente a CSV y
  la ficha de la ilustración de filas frente a columnas.
- [x] 2.4 Redactar `04-sql-para-consultar-datos.md` con DuckDB sobre las fichas. Verificar el escenario
  "SQL sin servidor".

## 3. Mover y limpiar datos

- [x] 3.1 Redactar `05-extraer-datos-de-fuentes-abiertas.md`. Enlazar 02-03-10 y el Módulo 6. Verificar
  la parte de la lección del escenario "Fuente abierta y reproducible": la licencia, los
  identificadores fijos, la copia guardada y cómo actualizarla.
- [x] 3.2 Redactar `06-etl-y-elt.md` con su diagrama en Mermaid. Enlazar el Módulo 3 y la lección 07.
- [x] 3.3 Redactar `07-las-herramientas-de-etl-y-elt-hoy.md` (`herramienta`), con la prueba de dbt con
  DuckDB y la explicación completa de código abierto frente a empresarial. Verificar el escenario
  "Concepto y herramienta" en la lección 06.
- [x] 3.4 Redactar `08-calidad-del-dato.md`. Usar como ejemplo los avisos reales del informe de calidad
  del catálogo. Enlazar el Módulo 5.

## 4. Dónde se guardan

- [x] 4.1 Redactar `09-data-lake-data-warehouse-y-lakehouse.md` con su diagrama en Mermaid.
- [x] 4.2 Redactar `10-los-data-warehouses-hoy.md` (`herramienta`), con la prueba de PostgreSQL en
  Docker para todos. Verificar el escenario "Concepto y herramienta" en las lecciones 04, 08 y 09.
- [ ] 4.3 Redactar `11-un-warehouse-columnar-clickhouse-o-bigquery.md` (`herramienta`), con los dos
  caminos de la decisión 4, guiados de principio a fin, lo que necesita cada uno, la recomendación de
  ClickHouse a quien no quiera crear una cuenta, y la comparación con PostgreSQL. Verificar los
  escenarios "Caminos de data warehouse" y "Herramienta empresarial gratuita"

## 5. Pipelines, práctica y repaso

- [x] 5.1 Redactar `12-pipelines-y-orquestacion.md` con el DAG del catálogo en Mermaid. Enlazar
  02-05-09.
- [x] 5.2 Redactar `13-los-orquestadores-de-hoy.md` (`herramienta`), con las órdenes de instalación y
  arranque comprobadas en la tarea 1.9, y enlazar la práctica 15 para el uso completo. Verificar el
  escenario "Concepto y herramienta" en la lección 12.
- [x] 5.3 Redactar `14-construye-el-pipeline-del-catalogo.md` (`practica`), con:
  - los pasos de la decisión 7;
  - "En tu empresa, esto es..." y "Si trabajas con tu propio mundo...";
  - el tiempo de actividad estimado.

  Verificar los escenarios "Pipeline comprobable", "Fuente abierta y reproducible", "Catálogo como
  material común" y "Canon intacto".
- [x] 5.4 Redactar `15-orquesta-tu-pipeline-prefect-o-airflow.md` (`practica`), con los dos caminos de la
  decisión 8, guiados de principio a fin, y lo que necesita cada uno. Verificar los escenarios "Dos
  caminos de orquestación" y "Gancho práctico".
- [x] 5.5 Redactar `16-repaso.md` con al menos una pregunta por lección de la 01 a la 15, un reto y las
  soluciones al final. Verificar que cada lección tiene su pregunta.

## 6. Cierre del módulo

- [x] 6.1 Actualizar el `README.md` del módulo con la lista de las 16 lecciones en sus cuatro bloques,
  los términos clave, la práctica y la sección "Código". Verificar los escenarios "Lecciones del
  módulo" y "Límites con el resto de la Parte III y la Parte VII".
- [x] 6.2 Enlazar `proyectos/el-bestiario/datos/` desde el `README.md` de `proyectos/el-bestiario/`,
  actualizar `codigo/README.md` si hace falta, y cambiar en 01-04-07 el enlace a la Parte III por
  03-01-14, según la decisión 15, respetando el final de línea del fichero. Verificar que solo cambia
  el destino del enlace (`git diff`).
- [x] 6.3 Comprobación de integración:
  - `openspec validate desarrollar-p3-m1-ingenieria-de-datos --strict` sin errores;
  - ningún enlace ni ancla rota en `curso/`, `codigo/`, `proyectos/` y el `README.md` raíz, salvo los
    SVG pendientes del autor, que se listan;
  - ningún término enlazado dos veces en el módulo, salvo en el `README.md`;
  - `uv run pytest` pasa desde `codigo/`;
  - el recuento de términos nuevos del glosario coincide con la suma de las fichas.
- [ ] 6.4 **(autor)** Punto de control: revisar 03-01-04, 03-01-07, 03-01-10, 03-01-11, 03-01-13,
  03-01-14 y 03-01-15, y hacer los dos caminos de la 11 y los dos de la 15 en su equipo. Verificar que las decisiones quedan
  anotadas en `piloto.md`.

## 7. Revisión final

- [ ] 7.1 **(autor)** Dibujar la ilustración, y los esquemas si los hay, y entregar el módulo al
  Lector A, pasando sus formularios a `piloto.md` según `manual-tasks.md`. Verificar que cada lección
  tiene su formulario o que se anota cuáles faltan.
- [ ] 7.2 Completar las fichas con los tiempos y las dificultades, aplicar las reglas de decisión y
  registrar cada señal activada con su decisión. Verificar que cada señal activada tiene su decisión.
- [x] 7.3 Escribir "Para el siguiente change" en `piloto.md`: qué hay en el catálogo y qué falta para el
  Módulo 2, qué dependencias y contenedores se añadieron y lo pendiente de este módulo. Verificar que
  incluye los temas fuera de alcance de la propuesta.

## Seguimiento del flujo

- Revisar el piloto con el autor antes de archivar.
- Archivar el change para consolidar la delta de `parte-3-datos` en `openspec/specs/`. No depende del
  archivo del change de la Parte II.
- Siguiente change sugerido: la Parte III, Módulo 2, "Big Data con Hadoop y Spark", que genera los
  registros de partidas.
