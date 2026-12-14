---
id: 03-01-10
titulo: "Los data warehouses hoy"
parte: 03
modulo: 01
nivel: intermedio
tipo: herramienta
esencial: pendiente
prerrequisitos: [03-01-04, 03-01-07, 03-01-09, 02-04-08]
volatilidad: volatil
revisado: 2026-12
---

# Los data warehouses hoy

## Qué vas a aprender

- Qué tipos de almacén de datos hay y qué productos, de código abierto y empresariales, se usan hoy,
  con su licencia y su forma de pago.
- Cómo se contratan y cómo se trabaja con los almacenes empresariales de la nube.
- Cómo instalar PostgreSQL en tu equipo con Docker, cargar en él el catálogo de *El Bestiario* y
  consultarlo con SQL desde la terminal y desde Python.

## La idea clave

Los almacenes de datos más pedidos en las ofertas de empleo son servicios empresariales de la nube, como
Snowflake, Databricks, BigQuery o Redshift. Entre los de código abierto, el punto de partida es
**PostgreSQL**: no es un almacén columnar, pero es la base de datos abierta más extendida y, para
volúmenes pequeños, hace de almacén de sobra. Empiezas por él, en tu equipo, y en la lección siguiente
lo comparas con un almacén columnar.

## Explicación

Los datos de esta lección se comprobaron en diciembre de 2026 en las páginas oficiales de cada
producto. Los planes y los precios cambian a menudo: antes de decidir, revisa la fuente.

### Tipos de almacén

Viste en la lección anterior qué es un *data warehouse*. En la práctica hay cuatro tipos de producto:

| Tipo | Cómo se monta | Ejemplos |
| --- | --- | --- |
| Base de datos general usada como almacén | Un servidor que instalas tú; guarda por filas | PostgreSQL |
| Almacén columnar que instalas tú | Uno o varios servidores tuyos o en tu nube | ClickHouse, Apache Doris, StarRocks |
| Motor de consultas sobre ficheros | Lee Parquet o formatos de tabla de un lago, sin guardar nada propio | DuckDB, Trino |
| Almacén gestionado en la nube | Un servicio: no instalas nada y pagas por uso | Snowflake, BigQuery, Redshift, Databricks SQL, Microsoft Fabric |

En todos se trabaja igual: creas tablas, las cargas con un *pipeline* y las consultas con SQL, desde
una consola, desde Python o desde una herramienta de informes. Lo que cambia es quién mantiene el
servidor, cuánto volumen aguanta y cómo se paga.

### Las licencias, en resumen

En [Las herramientas de ETL y ELT hoy](07-las-herramientas-de-etl-y-elt-hoy.md) viste la diferencia
entre código abierto, código visible, *open core* y servicio gestionado. Aquí la mayoría de los
productos instalables son de código abierto de verdad, con licencias permisivas, y casi todos tienen
también una versión gestionada de pago de la empresa que los mantiene.

### Los productos

**De código abierto:**

| Producto | Tipo | Licencia | Cómo se instala | Cómo se usa |
| --- | --- | --- | --- | --- |
| PostgreSQL | Base de datos general, por filas | PostgreSQL License (permisiva, como MIT) | Imagen oficial de Docker o instalador del sistema | SQL con `psql`, desde Python (psycopg) o con herramientas gráficas |
| ClickHouse | Almacén columnar | Apache 2.0 | Imagen oficial de Docker o un solo ejecutable | SQL por HTTP o con su cliente; desde Python (clickhouse-connect) |
| Apache Doris | Almacén columnar | Apache 2.0 | Varios procesos; pide más memoria | SQL compatible con MySQL |
| StarRocks | Almacén columnar | Apache 2.0 | Varios procesos; pide más memoria | SQL compatible con MySQL |
| DuckDB | Motor de análisis dentro de tu programa | MIT | `uv add duckdb` | SQL desde Python, sobre ficheros y *DataFrames* |
| Trino | Motor de consultas distribuido sobre lagos | Apache 2.0 | Varios servidores | SQL sobre Parquet, Iceberg y otras fuentes |

**Empresariales, en la nube:**

| Producto | Cómo se paga | Prueba gratuita | Cómo se usa |
| --- | --- | --- | --- |
| Snowflake | Por cómputo (créditos por segundo de uso) y por almacenamiento | 30 días o 400 $ de crédito. El alta dice que no pide tarjeta, pero la documentación la pide para reactivar la cuenta | Consola web, SQL, conectores y SDK de Python |
| Google BigQuery | Por datos leídos en cada consulta o por capacidad reservada, y por almacenamiento | *Sandbox* sin tarjeta, con límites, y nivel gratuito mensual | Consola web, SQL y biblioteca de Python |
| Amazon Redshift | Por capacidad de cómputo por hora (Serverless) o por servidores | 300 $ de crédito para Serverless, a gastar en 90 días, para cuentas nuevas de AWS | Consola de AWS, SQL y SDK |
| Databricks SQL | Por unidades de cómputo (DBU) | Free Edition gratuita, sin uso comercial | Consola web, SQL y *notebooks*; se basa en Spark |
| Microsoft Fabric | Por capacidad contratada | Prueba de 60 días | Portal web, SQL e informes de Power BI |

¿Por qué el curso no te hace crear una cuenta en uno de estos? La regla del módulo es ofrecer una
herramienta empresarial guiada solo si es de las más pedidas y se puede usar gratis y sin tarjeta, y
siempre junto a una alternativa de código abierto. De las más pedidas, solo el *sandbox* de BigQuery
cumple las dos condiciones. Snowflake caduca a los 30 días y pide tarjeta para seguir; Databricks se
basa en Spark, que verás en el Módulo 2. Por eso la lección siguiente te deja elegir entre BigQuery y
ClickHouse.

### Cómo se contratan y cómo se trabaja con las empresariales

Se contratan desde su web o desde el *marketplace* de tu nube, con una prueba gratuita o con pago por
uso, y las empresas grandes negocian un compromiso de gasto anual a cambio de descuento. No se instala
nada: creas una cuenta, eliges una región donde guardar los datos y, en algunos, el tamaño del cómputo.
Después cargas los datos con un *pipeline* o con conectores, y los consultas con SQL desde la consola
web o desde Python.

Lo que más sorprende al empezar es cómo se paga. En unos, pagas por los datos que lee cada consulta,
así que una consulta mal escrita sobre una tabla enorme puede costar dinero de verdad. En otros, pagas
por el tiempo que el cómputo está encendido, así que conviene que se apague solo cuando nadie lo usa.
Todos tienen alertas y límites de gasto: configúralos el primer día.

### PostgreSQL en tu equipo

PostgreSQL es la base de datos de código abierto que más aparece en las ofertas de empleo, la usan
millones de aplicaciones y funciona en un solo contenedor con muy poca memoria. Montarlo te sirve para
dos cosas: entender cómo se trabaja con una base de datos con servidor, y tener una referencia para
comparar con el almacén columnar de la lección siguiente.

Necesitas Docker, como en el
[Módulo 4 de la Parte II](../../02-bases-tecnicas/04-docker-y-entornos-reproducibles/08-docker-compose.md).
La carpeta de la lección,
[`codigo/03-datos/01-ingenieria-de-datos/10-los-data-warehouses-hoy/`](../../../codigo/03-datos/01-ingenieria-de-datos/10-los-data-warehouses-hoy/),
tiene un `compose.yaml` con la imagen oficial y la versión fijada:

```yaml
services:
  postgres:
    image: postgres:18.7-trixie
    environment:
      POSTGRES_USER: bestiario
      POSTGRES_PASSWORD: bestiario
      POSTGRES_DB: bestiario
    ports:
      - "127.0.0.1:${POSTGRES_PORT:-5432}:5432"
    volumes:
      - datos:/var/lib/postgresql
```

La contraseña es tan sencilla porque el puerto solo se publica en tu equipo, en `127.0.0.1`. Si ya
tienes un PostgreSQL en el puerto 5432, elige otro con la variable `POSTGRES_PORT`. Los datos se guardan
en un volumen, así que sobreviven aunque pares el contenedor.

**1. Arranca PostgreSQL.** Desde la carpeta de la lección:

```bash
docker compose up -d
```

La primera vez descarga la imagen, de unos 680 MB. Arrancado y con el catálogo cargado, el contenedor
usó 53 MiB de memoria.

**2. Carga el catálogo y consúltalo desde Python.** Desde `codigo/`:

```bash
uv run python 03-datos/01-ingenieria-de-datos/10-los-data-warehouses-hoy/warehouse_postgres.py
```

El programa,
[`warehouse_postgres.py`](../../../codigo/03-datos/01-ingenieria-de-datos/10-los-data-warehouses-hoy/warehouse_postgres.py),
hace tres cosas:

- Crea la tabla. PostgreSQL necesita conocer el tipo de cada columna antes de guardar nada: `text` para
  los textos, `smallint` para los números pequeños y `text[]` para las listas.
- Copia las filas del Parquet con `COPY`, la forma rápida de cargar muchas filas en PostgreSQL.
- Ejecuta las consultas de la lección 04 y una más.

```text
PostgreSQL 18.7 (Debian 18.7-1.pgdg13+5)
Filas cargadas: 22

Criaturas y nivel medio por región:
           region  criaturas nivel_medio
     islas-aureas          4        12.3
bosques-de-abedul          3        12.0
...
Criaturas que vuelan:
  nombre
    Anzû
Cuélebre
 Harpías
```

Las dos primeras consultas son el mismo SQL de la lección 04, sin cambiar nada. La tercera busca dentro
de una lista, y aquí PostgreSQL usa su dialecto: `WHERE 'vuelo' = ANY(rasgos)`.

**3. Consulta desde la terminal.** PostgreSQL trae su cliente de línea de órdenes, `psql`, y lo tienes
dentro del contenedor. Desde la carpeta de la lección:

```bash
docker compose exec postgres psql -U bestiario -c "SELECT nombre, rasgos FROM catalogo WHERE region = 'branas';"
```

```text
  nombre  |         rasgos
----------+------------------------
 Cuélebre | {vuelo,guarda-tesoros}
 Ojáncanu | {fuerza-sobrehumana}
 Trasgu   | {}
(3 rows)
```

Sin `-c`, `psql` abre una sesión en la que escribes consultas terminadas en `;`. `\d catalogo` muestra
las columnas y sus tipos, y `\q` sale. Si prefieres una interfaz gráfica, hay clientes gratuitos que se
conectan con los mismos datos: servidor `localhost`, puerto 5432, usuario, contraseña y base
`bestiario`.

**4. Para o borra.** Cuando termines:

```bash
docker compose down       # lo para; los datos siguen en el volumen
docker compose down -v    # lo para y borra también los datos
```

La prueba de la lección, `test_warehouse_postgres.py`, tiene dos partes. La que convierte los datos se
ejecuta siempre con `uv run pytest`. La que carga y consulta necesita PostgreSQL en marcha, así que
está marcada como `servicio` y se ejecuta aparte, con `uv run pytest -m servicio`.

### El límite de PostgreSQL como almacén

PostgreSQL guarda por filas, como las bases de datos de las aplicaciones. Para miles o unos pocos
millones de filas, responde las consultas de análisis en menos de un segundo, y por eso muchas empresas
pequeñas lo usan como almacén. Con cientos de millones de filas, cada consulta que resume una columna
lee la tabla entera, y se nota. Hay extensiones que le añaden almacenamiento por columnas, pero el
paso natural es un almacén columnar. En la lección siguiente cargas el mismo catálogo en uno y lo mides
con millones de filas.

### Cómo elegir

- **Equipo pequeño, pocos millones de filas, ya usa PostgreSQL:** PostgreSQL como almacén, en un
  servidor aparte del de la aplicación.
- **Mucho volumen, equipo capaz de mantener servidores:** un almacén columnar de código abierto, como
  ClickHouse.
- **Mucho volumen, sin ganas de mantener servidores:** un almacén gestionado. Si tu empresa ya usa una
  nube, empieza mirando el de esa nube.
- **Datos en ficheros de un lago:** un motor de consultas, como DuckDB en un equipo o Trino en varios.
- **Siempre:** calcula cuánto costará con el volumen de dentro de un año, no con el de hoy.

## Ejemplos

### En el proyecto conductor

Con 22 criaturas, PostgreSQL responde cualquier consulta al instante, y además asegura cosas que un
fichero no asegura: la clave primaria impide dos criaturas con el mismo `id`, y `NOT NULL` impide una
criatura sin región. Si *El Bestiario* tuviera una aplicación web en la que quien juega registra sus
partidas, esa aplicación usaría una base de datos como esta.

### En el mundo real

Una academia en línea con 20.000 alumnos guarda sus datos en PostgreSQL. Para los informes, copia cada
noche las tablas de matrículas y progreso a un segundo PostgreSQL, el de análisis, donde el equipo de
negocio consulta sin molestar a la aplicación. Cuando los registros de actividad crecen a cientos de
millones de filas, los mueve a un almacén columnar y deja en PostgreSQL el resto.

### Contraejemplo o caso límite

Una empresa de publicidad intenta analizar en PostgreSQL los 2.000 millones de impresiones de anuncios
del último año. Cada informe tarda minutos y los índices ocupan más que los datos. No es un fallo de
PostgreSQL: es una carga para la que no está hecho. Ahí toca un almacén columnar o gestionado.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa PostgreSQL como almacén para volúmenes pequeños y medianos, sobre todo si tu equipo ya lo conoce.
- Usa un almacén columnar o gestionado cuando las consultas de análisis recorren cientos de millones de
  filas.
- Usa un motor como DuckDB cuando los datos ya están en ficheros y los analiza una sola persona o un
  programa.

**Cuándo no:**

- No analices sobre el PostgreSQL de una aplicación en producción: usa una copia.
- No contrates un almacén gestionado sin fijar alertas y límites de gasto.
- No elijas por la marca: elige por el volumen, el equipo y el coste.

## Resumen

- Hay cuatro tipos de almacén: bases de datos generales, almacenes columnares instalables, motores sobre
  ficheros y almacenes gestionados en la nube.
- Los más pedidos en el empleo son gestionados: Snowflake, Databricks, BigQuery y Redshift. Se pagan por
  uso, y conviene vigilar el gasto.
- PostgreSQL es de código abierto, funciona en un contenedor con muy poca memoria y hace de almacén para
  volúmenes pequeños.
- En PostgreSQL defines los tipos al crear la tabla, cargas con `COPY` y consultas con SQL desde `psql`
  o desde Python.
- Guarda por filas: con cientos de millones de filas, conviene un almacén columnar.

## Siguiente lección

[Un warehouse columnar: ClickHouse o BigQuery](11-un-warehouse-columnar-clickhouse-o-bigquery.md)
