# Tareas

Las tareas marcadas con **(autor)** las hace el autor del curso. El resto las prepara Claude y las
revisa el autor. Las tareas del autor se desglosan en `manual-tasks.md` según la decisión 14 del
diseño.

**Qué incluye cada tarea de lección**, salvo que diga otra cosa:

- redacta la lección con la plantilla, con su `tipo` y su `volatilidad` según la decisión 1 del
  diseño;
- añade sus términos al glosario y enlaza los que ya existen en su primera aparición del módulo;
- rellena su ficha en `piloto.md`;
- verifica sus `prerrequisitos` conceptuales, que pueden ser lecciones del Módulo 1 o de la Parte II;
- verifica que no repite lo que el Módulo 1 o la Parte II ya explicaron, enlazándolo.

**Si la lección tiene código**, además:

- el programa y sus pruebas van en `codigo/03-datos/02-big-data-hadoop-y-spark/`, con la ruta de la
  lección;
- las salidas que muestra la lección son de una ejecución real;
- `uv run pytest` pasa desde `codigo/`, y las pruebas de Spark pasan dentro del contenedor según la
  decisión 3;
- la fila "Código y pruebas" de la ficha está rellena.

**Si la lección es de herramientas (05 y 10)**, además, según la decisión 4:

- comprueba cada producto en su fuente oficial y anota la fecha y las fuentes en "Datos de producto
  comprobados";
- aplica el criterio de elección y anota en la ficha las fuentes de demanda y su fecha;
- verifica los escenarios "Concepto y herramienta" y "Criterio de elección de las herramientas" y, en
  la 10, "Panorama de plataformas" y "Herramienta empresarial gratuita".

## 1. Base del código y preparación

- [x] 1.1 Comprobar en las fuentes oficiales la versión estable de Spark, sus requisitos de Java y de
  Python, y la etiqueta de la imagen oficial con Python, según la decisión 3. Escribir el `Dockerfile`
  y el `compose.yaml` en la carpeta de la lección 05, con el servicio `spark`, la interfaz web en
  `SPARK_UI_PORT` y el perfil `cluster`. Verificar que la imagen se construye, que
  `docker compose exec spark pyspark` abre una sesión y que la interfaz web responde. Anotar en
  `piloto.md` la versión, la etiqueta, el tamaño de la imagen y la versión de Python que trae.
- [x] 1.2 Escribir el generador de partidas en `codigo/comun/` según la decisión 5, con sus pruebas:
  - la misma semilla y escala dan los mismos bytes;
  - los identificadores de grupo son sintéticos;
  - hay estacionalidad semanal y anual medible en una escala pequeña;
  - aparecen líneas duplicadas y cortadas en la fracción fijada.

  Verificar que `uv run pytest` pasa y que el generador funciona también con la versión de Python de la
  imagen de Spark, ejecutándolo en el contenedor.
- [x] 1.3 Fijar la escala por defecto midiendo en este equipo, según los límites de la decisión 5:
  tiempo de generación, tamaño en disco, número de eventos y memoria del contenedor de Spark al leerlos
  todos. Fijar el límite de memoria del contenedor y la del *driver*. Añadir
  `proyectos/el-bestiario/datos/registros/` y las salidas de Spark al `.gitignore`. Verificar con
  `docker stats` y `git check-ignore`, y anotar las medidas en `piloto.md`.
- [x] 1.4 Medir el clúster opcional (perfil `cluster`): que el *master* ve los dos *workers*, que un
  programa se ejecuta en él y cuánta memoria suma todo. Verificar que cabe en 8 GB con el navegador
  abierto; si no cabe, retirarlo según el riesgo del diseño y anotarlo en `piloto.md`.
- [x] 1.5 Elegir los textos del corpus según la decisión 6, al menos uno por tradición, y comprobar
  para cada uno las fechas de muerte del autor y del traductor y la fecha de la edición. Escribir el
  programa de descarga (direcciones fijas, SHA-256, `User-Agent` genérico, sin cabecera ni licencia
  del Proyecto Gutenberg), descargar el corpus en `proyectos/el-bestiario/corpus/` y escribir su
  `README.md`. Verificar que cada texto cumple la regla de dominio público con sus fuentes anotadas,
  que el corpus pesa menos de 20 MB y que ejecutar de nuevo el programa no cambia ningún fichero.
- [x] 1.6 Escribir el MapReduce en Python de la lección 03 según la decisión 2, con sus pruebas sobre un
  texto pequeño. Verificar que `uv run pytest` pasa y que su recuento de palabras coincide con el de
  la práctica 09 en Spark.
- [x] 1.7 Escribir los programas de PySpark de las lecciones 05 a 09, con sus pruebas, según las
  decisiones 3 y 7: la primera sesión, las operaciones con DataFrames, las consultas con Spark SQL,
  los ejemplos de particiones, `explain` y caché, y el procesamiento del corpus. Verificar que las
  pruebas pasan dentro del contenedor, que con `uv run pytest` se saltan, y guardar las salidas reales
  para las lecciones.
- [x] 1.8 Escribir la medida de la lección 11 según la decisión 8: la misma agregación en DuckDB, desde
  el proyecto de uv, y en Spark, en el contenedor, sobre los registros por defecto. Verificar que los
  dos dan el mismo resultado, y anotar el tiempo, la memoria y el equipo en `piloto.md`.
- [x] 1.9 Escribir el módulo de funciones de la práctica 12 y el programa del camino A según la
  decisión 9, con sus pruebas en una escala diminuta y el fichero de referencia. Ejecutarlo con la
  escala por defecto y escribir las tablas de la decisión 10 en `proyectos/el-bestiario/datos/`, con su
  descripción en el `README.md` de los datos. Verificar que:
  - las pruebas pasan en el contenedor;
  - el resultado coincide con la referencia;
  - ejecutarlo dos veces deja los mismos bytes en las dos tablas (`sha256sum`);
  - `catalogo.parquet` y `catalogo.csv` no cambian;
  - las tablas pesan pocos MB.
- [ ] 1.10 Preparar el camino B de la práctica 12 según la decisión 9: comprobar en la documentación
  oficial que Databricks Free Edition sigue sin pedir tarjeta, sus límites y sus condiciones de uso, y
  hacer el camino completo: crear la cuenta, importar el código, generar los registros en un *volume*,
  ejecutar las funciones, comparar con la referencia y borrarlo todo. Verificar que cada paso funciona
  tal como estará escrito y que el resultado coincide con la referencia; si la cuota no alcanza, fijar
  la escala del camino B y añadir su referencia. Anotar la fecha, los límites y los nombres de menú en
  "Datos de producto comprobados". Si la Free Edition ya no cumple el criterio, retirar el camino según
  el riesgo del diseño. **Usa una cuenta: pedir al autor cuál antes de crear nada.**
- [x] 1.11 Comprobar `uv lock` y `uv run pytest` desde `codigo/`, y anotar en `piloto.md` si hizo falta
  alguna dependencia nueva según la decisión 11. Verificar que no se añadió PySpark al proyecto.
- [x] 1.12 Crear `piloto.md` según la decisión 14:
  - la ficha;
  - las reglas de decisión con las tres nuevas;
  - el formulario con sus preguntas nuevas;
  - el Lector A;
  - la ficha de la ilustración y las de los esquemas;
  - las secciones de revisión final y "Para el siguiente change".

  Verificar que no tiene revisión temprana.
- [x] 1.13 Añadir a `manual-tasks.md` la sección del módulo, con el identificador `03-02-LL`, según la
  decisión 14, respetando el final de línea del fichero. Verificar que hay una tarea por lección para
  el Lector A y otra para el autor, la de hacer los dos caminos de la 12 y la de revisar la tabla de
  plataformas.

## 2. El problema y su historia

- [x] 2.1 Redactar `01-el-problema-del-big-data.md` con su diagrama en Mermaid y las cifras de los
  registros de partidas medidas en la tarea 1.3.
- [x] 2.2 Redactar `02-procesamiento-distribuido.md`. Enlazar 02-05-09.
- [x] 2.3 Redactar `03-hadoop-hdfs-mapreduce-y-por-que-existio.md` según la decisión 2, con el
  MapReduce en Python, su salida real y su diagrama en Mermaid. Enlazar el Módulo 4. Verificar el
  escenario "Hadoop como contexto".

## 3. Spark

- [x] 3.1 Redactar `04-la-arquitectura-de-spark.md` con la ficha de la ilustración de la decisión 12.
  Verificar la parte del escenario "Reparto del trabajo visible" que le toca, con el clúster opcional
  si sigue en el diseño.
- [x] 3.2 Redactar `05-spark-en-tu-equipo.md` (`herramienta`) según las decisiones 3 y 4, con la
  instalación con Docker guiada, la instalación en local explicada, la primera sesión, la interfaz web
  y la generación de los registros, todo con salidas reales. Verificar el escenario "Spark sin instalar
  Java" y "Registros de partidas reproducibles".
- [x] 3.3 Redactar `06-dataframes-con-pyspark.md` con las salidas de la tarea 1.7. Enlazar 02-01-20 y
  03-01-03 sin repetirlas.
- [x] 3.4 Redactar `07-spark-sql.md` con las salidas de la tarea 1.7. Enlazar 03-01-04 sin repetirla.
- [x] 3.5 Redactar `08-particiones-shuffle-y-rendimiento.md` con su diagrama en Mermaid, `explain` y la
  interfaz web. Verificar el escenario "Reparto del trabajo visible" y el escenario "Concepto y
  herramienta" en las lecciones 04 a 08.

## 4. Texto, plataformas y criterio

- [x] 4.1 Redactar `09-procesa-un-corpus-de-texto-con-spark.md` (`practica`) según la decisión 7, con
  "En tu empresa, esto es...", "Si trabajas con tu propio mundo..." y el tiempo de actividad. Enlazar
  la Parte IV. Verificar el escenario "Corpus de dominio público".
- [x] 4.2 Redactar `10-las-plataformas-de-big-data-hoy.md` (`herramienta`) según la decisión 4, con
  Databricks Free Edition presentada a fondo y enlazando el camino B de la 12. Verificar los
  escenarios "Panorama de plataformas" y "Herramienta empresarial gratuita".
- [x] 4.3 Redactar `11-cuando-no-usar-spark.md` según la decisión 8, con la medida de la tarea 1.8 y el
  equipo en que se hizo. Verificar el escenario "Cuándo no usar Spark".

## 5. Práctica y repaso

- [ ] 5.1 Redactar `12-procesa-los-registros-de-partidas-spark-o-databricks.md` (`practica`) con los dos
  caminos de la decisión 9, guiados de principio a fin, la tabla de requisitos, la comprobación con la
  referencia, "En tu empresa, esto es...", "Si trabajas con tu propio mundo..." y el tiempo de
  actividad. Verificar los escenarios "Dos caminos de práctica", "Resultados comprobables", "Registros
  sin datos personales" y "Gancho práctico".
- [x] 5.2 Redactar `13-repaso.md` con al menos una pregunta por lección de la 01 a la 12, un reto y las
  soluciones al final. Verificar que cada lección tiene su pregunta y que las soluciones con datos se
  comprobaron con una ejecución.

## 6. Cierre del módulo

- [x] 6.1 Actualizar el `README.md` del módulo con la lista de las 13 lecciones en sus cuatro bloques,
  los términos clave, la práctica, "Después de este módulo" y la sección "Código". Verificar los
  escenarios "Lecciones del módulo" y "Límites con el resto de la Parte III y las Partes IV y VII".
- [x] 6.2 Enlazar `corpus/` desde el `README.md` de `proyectos/el-bestiario/` y actualizar
  `codigo/README.md` con cómo ejecutar las pruebas de Spark en el contenedor, respetando el final de
  línea de cada fichero. Verificar con `git diff --stat` que solo cambian las líneas previstas.
- [x] 6.3 Comprobación de integración:
  - `openspec validate desarrollar-p3-m2-big-data --strict` sin errores;
  - ningún enlace ni ancla rota en `curso/`, `codigo/`, `proyectos/` y el `README.md` raíz, salvo los
    SVG pendientes del autor, que se listan;
  - ningún término enlazado dos veces en el módulo, salvo en el `README.md`;
  - `uv run pytest` pasa desde `codigo/`, y las pruebas de Spark pasan en el contenedor;
  - el recuento de términos nuevos del glosario coincide con la suma de las fichas;
  - no queda ningún contenedor del módulo en marcha.
- [ ] 6.4 **(autor)** Punto de control: revisar 03-02-03, 03-02-05, 03-02-09, 03-02-10, 03-02-11 y
  03-02-12, y hacer los dos caminos de la 12 en su equipo. Verificar que las decisiones quedan anotadas
  en `piloto.md`.

## 7. Revisión final

- [ ] 7.1 **(autor)** Dibujar la ilustración, y los esquemas si los hay, y entregar el módulo al
  Lector A, pasando sus formularios a `piloto.md` según `manual-tasks.md`. Verificar que cada lección
  tiene su formulario o que se anota cuáles faltan.
- [ ] 7.2 Completar las fichas con los tiempos y las dificultades, aplicar las reglas de decisión y
  registrar cada señal activada con su decisión. Verificar que cada señal activada tiene su decisión.
- [x] 7.3 Escribir "Para el siguiente change" en `piloto.md`: cómo usar el generador para los eventos
  de combate del Módulo 3, qué hay en `proyectos/el-bestiario/datos/` y en `corpus/`, qué contenedores
  se añadieron y lo pendiente de este módulo. Verificar que incluye los temas fuera de alcance de la
  propuesta.

## Seguimiento del flujo

- Revisar el piloto con el autor antes de archivar.
- Archivar el change para consolidar la delta de `parte-3-datos` en `openspec/specs/`. No depende del
  archivo del change del Módulo 1.
- Siguiente change sugerido: la Parte III, Módulo 3, "Streaming con Kafka", que envía por Kafka los
  eventos del generador de partidas.
