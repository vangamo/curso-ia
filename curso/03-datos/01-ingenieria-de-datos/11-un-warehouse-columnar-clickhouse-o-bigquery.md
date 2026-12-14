---
id: 03-01-11
titulo: "Un warehouse columnar: ClickHouse o BigQuery"
parte: 03
modulo: 01
nivel: intermedio
tipo: herramienta
esencial: pendiente
prerrequisitos: [03-01-03, 03-01-10]
volatilidad: volatil
revisado: 2026-12
---

# Un warehouse columnar: ClickHouse o BigQuery

## Qué vas a aprender

- Cómo se trabaja con un almacén columnar, en tu equipo o en la nube, eligiendo uno de dos caminos.
- Qué necesita cada camino, qué límites tiene el uso gratuito de BigQuery y cómo borrar lo que crees.
- Cuánto cambia guardar por columnas frente a PostgreSQL, medido con millones de filas.

## La idea clave

Un almacén columnar guarda y lee cada columna por separado, como Parquet, y por eso resume millones
de filas en milisegundos. Lo pruebas por uno de dos caminos, a elegir: **ClickHouse**, de código
abierto, en tu equipo con Docker y sin cuenta; o el ***sandbox* de BigQuery**, el almacén de Google,
en la nube, gratis y sin tarjeta, con una cuenta de Google. Los dos cargan el mismo catálogo y
responden las mismas consultas que PostgreSQL en la lección anterior.

## Explicación

Los datos de esta lección se comprobaron en diciembre de 2026 en las documentaciones oficiales de
ClickHouse y de BigQuery. Las condiciones del *sandbox* pueden cambiar: revísalas antes de empezar.

### Elige tu camino

| | Camino A: ClickHouse | Camino B: *sandbox* de BigQuery |
| --- | --- | --- |
| Dónde se ejecuta | En tu equipo, con Docker | En la nube de Google |
| Licencia o plan | Apache 2.0; la empresa que lo mantiene vende una versión gestionada | Producto empresarial; el *sandbox* es gratuito y no pide tarjeta |
| Qué necesitas | Docker y unos 1,2 GB de disco para la imagen | Una cuenta de Google, el navegador y la CLI de Google Cloud |
| Memoria en tu equipo | Unos 120 MiB al arrancar, unos 350 MiB tras la medida | Ninguna: se ejecuta en la nube |
| Sin conexión | Funciona, una vez descargada la imagen | No funciona |
| Cómo se consulta | Desde Python o desde su consola web local | Desde Python o desde la consola web de Google Cloud |
| Medida con millones de filas | Sí | No: gastaría cuota del *sandbox* |

**Si no quieres crear una cuenta, o tu conexión no es estable, elige el camino A.** Elige el B si
quieres ver cómo se trabaja con un almacén gestionado de los que piden las empresas. Puedes hacer los
dos, pero no hace falta: el repaso del módulo no lo pide.

### Camino A: ClickHouse en tu equipo

ClickHouse es un almacén columnar de código abierto, pensado para resumir miles de millones de filas.
La carpeta de la lección,
[`codigo/03-datos/01-ingenieria-de-datos/11-un-warehouse-columnar-clickhouse-o-bigquery/`](../../../codigo/03-datos/01-ingenieria-de-datos/11-un-warehouse-columnar-clickhouse-o-bigquery/),
tiene su `compose.yaml`, con la imagen oficial en su versión de soporte largo, fijada. Se parece al de
PostgreSQL, con dos diferencias: las imágenes recientes no dejan entrar sin contraseña, así que crea un
usuario, y sube el límite de ficheros abiertos, como recomienda su documentación.

**1. Arranca ClickHouse.** Desde la carpeta de la lección:

```bash
docker compose up -d
```

La imagen ocupa 1,2 GB; descargarla y arrancar llevó unos 40 segundos. Si el puerto 8123 está ocupado,
elige otro con la variable `CLICKHOUSE_PORT`.

**2. Carga el catálogo y consúltalo.** Desde `codigo/`:

```bash
uv run python 03-datos/01-ingenieria-de-datos/11-un-warehouse-columnar-clickhouse-o-bigquery/warehouse_clickhouse.py
```

El programa,
[`warehouse_clickhouse.py`](../../../codigo/03-datos/01-ingenieria-de-datos/11-un-warehouse-columnar-clickhouse-o-bigquery/warehouse_clickhouse.py),
crea la tabla y le envía el Parquet en formato Arrow, columna a columna, con `insert_arrow`. La tabla
se define con los tipos de ClickHouse y con su motor:

```sql
CREATE TABLE catalogo (
    id String,
    rasgos Array(String),          -- una lista de textos
    nivel_desafio UInt8,           -- un entero sin signo de 8 bits
    wikidata_id Nullable(String),  -- admite huecos
    ...
)
ENGINE = MergeTree
ORDER BY id
```

`MergeTree` es su motor de tablas principal, y `ORDER BY` dice en qué orden guarda las filas dentro de
cada columna, lo que acelera las consultas que filtran por esas columnas. La salida:

```text
ClickHouse 26.8.64.6
Filas cargadas: 22

Criaturas y nivel medio por región:
           region  criaturas  nivel_medio
     islas-aureas          4         12.2
bosques-de-abedul          3         12.0
...
Criaturas que vuelan:
  nombre
    Anzû
Cuélebre
 Harpías
```

Fíjate en la primera fila: PostgreSQL y DuckDB dieron 12,3 y ClickHouse da 12,2. El nivel medio de las
Islas Áureas es exactamente 12,25, y la función `round` de ClickHouse redondea los empates de los
números decimales al par más cercano, mientras que los otros dos redondean hacia arriba. Ningún motor se
equivoca: siguen reglas distintas. Es un buen recordatorio de que el mismo SQL no siempre da el mismo
resultado en motores distintos. Para buscar en una lista, ClickHouse usa su propia función:
`has(rasgos, 'vuelo')`.

**3. Consulta en el navegador.** ClickHouse trae una consola web sencilla. Abre
`http://localhost:8123/play`, escribe el usuario y la contraseña, `bestiario`, y ejecuta, por ejemplo:

```sql
SELECT tipo, count() AS criaturas FROM bestiario.catalogo GROUP BY tipo ORDER BY criaturas DESC
```

**4. Mide la diferencia.** Con 22 criaturas no se nota ninguna. El programa
[`benchmark.py`](../../../codigo/03-datos/01-ingenieria-de-datos/11-un-warehouse-columnar-clickhouse-o-bigquery/benchmark.py)
genera cinco millones de avistamientos inventados, como en la lección 03, los carga en PostgreSQL y en
ClickHouse y mide la misma consulta, el peligro medio por región, con el mejor de tres intentos.
Necesita los dos en marcha: arranca también el PostgreSQL de la lección 10. Desde `codigo/`:

```bash
uv run python 03-datos/01-ingenieria-de-datos/11-un-warehouse-columnar-clickhouse-o-bigquery/benchmark.py
```

En un portátil con Windows, con los dos contenedores, tardó 45 segundos en total:

```text
Generando 5.000.000 avistamientos...
                 carga    consulta    en disco
PostgreSQL       22.9s      0.789s      308 MB
ClickHouse        8.4s      0.052s       33 MB

La consulta, 15 veces más rápida en ClickHouse
```

ClickHouse carga casi tres veces más rápido, la tabla ocupa nueve veces menos y la consulta es quince
veces más rápida. Es lo que viste con Parquet: la consulta solo lee dos columnas de las cinco, y cada
columna está comprimida. Tus cifras serán otras, pero la proporción se mantiene.

**5. Para o borra.** Desde la carpeta de cada lección:

```bash
docker compose down -v    # para el contenedor y borra sus datos
```

Las pruebas `test_warehouse_clickhouse.py` siguen el mismo esquema que las de la lección 10: las que
no necesitan ClickHouse se ejecutan siempre, y la que carga y consulta, con `uv run pytest -m servicio`.

### Camino B: el *sandbox* de BigQuery

BigQuery es el almacén gestionado de Google Cloud y uno de los más pedidos en las ofertas de empleo.
Normalmente se paga por los datos que lee cada consulta y por lo que guardas, pero tiene un
***sandbox***: un modo de uso gratuito que no pide tarjeta ni cuenta de facturación.

**Qué ofrece el *sandbox*, y qué no:**

- 1 TiB de consultas al mes, el mismo límite gratuito que el resto de BigQuery. El catálogo ocupa unos
  pocos kilobytes, así que no te acercarás.
- 10 GiB de almacenamiento **en total, para siempre**: borrar datos no devuelve espacio.
- Las tablas caducan solas a los 60 días.
- No admite las órdenes que cambian filas (`INSERT`, `UPDATE`, `DELETE`) ni la carga continua de datos.
  Sí admite los trabajos de carga desde un fichero, que es lo que usa este camino.

Si en algún momento te pide una tarjeta para seguir, detente: este camino no la necesita.

**1. Instala la CLI de Google Cloud.** El cliente de Python la usa para iniciar sesión. Sigue las
instrucciones de su documentación para tu sistema; en Windows, también puedes instalarla con
`winget install --id Google.CloudSDK`. Cierra y abre la terminal, y comprueba que responde con
`gcloud --version`.

**2. Crea el proyecto del *sandbox*.** En el navegador:

1. Entra en `https://console.cloud.google.com/bigquery` con tu cuenta de Google.
2. Elige tu país, acepta las condiciones y continúa.
3. Pulsa "Crear proyecto", ponle un nombre, por ejemplo `bestiario-sandbox`, y deja "Sin
   organización".
4. Verás BigQuery con un aviso de que estás en el *sandbox*. Anota el **ID del proyecto**, que no
   siempre coincide con el nombre.

**3. Inicia sesión para el cliente de Python.** En la terminal:

```bash
gcloud auth application-default login
```

Se abre el navegador; entra con la misma cuenta. Las credenciales quedan guardadas en tu equipo, fuera
del repositorio, y el cliente de Python las encuentra solo.

**4. Carga el catálogo y consúltalo.** El cliente de BigQuery está en un grupo opcional del proyecto
del curso, `bigquery`, que `uv` instala la primera vez. Desde `codigo/`, en macOS y Linux:

```bash
export BIGQUERY_PROJECT=tu-id-de-proyecto
uv run --group bigquery python 03-datos/01-ingenieria-de-datos/11-un-warehouse-columnar-clickhouse-o-bigquery/warehouse_bigquery.py
```

En Windows (PowerShell), la primera línea es `$env:BIGQUERY_PROJECT = "tu-id-de-proyecto"`.

El programa,
[`warehouse_bigquery.py`](../../../codigo/03-datos/01-ingenieria-de-datos/11-un-warehouse-columnar-clickhouse-o-bigquery/warehouse_bigquery.py),
crea un conjunto de datos, `bestiario`, en la región de la Unión Europea, y carga el Parquet con un
trabajo de carga. No hace falta escribir el `CREATE TABLE`: BigQuery lee el esquema del propio Parquet.

```python
parquet_options = bigquery.ParquetOptions()
parquet_options.enable_list_inference = True  # que las listas del Parquet sigan siendo listas
config = bigquery.LoadJobConfig(
    source_format=bigquery.SourceFormat.PARQUET,
    write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,  # sustituye la tabla si existe
    parquet_options=parquet_options,
)
```

Después ejecuta las mismas tres consultas. Deberías ver `Filas cargadas: 22` y los mismos resultados
que en los otros motores; mira qué valor da a las Islas Áureas. Cada consulta dice además cuántos bytes
leyó, porque eso es lo que cuenta para el límite mensual. Para buscar en una lista, BigQuery usa
`'vuelo' IN UNNEST(rasgos)`: `UNNEST` convierte la lista en filas.

**5. Míralo en la consola web.** Recarga BigQuery Studio. En el panel de la izquierda, dentro de tu
proyecto, aparece el conjunto de datos `bestiario` con la tabla `catalogo`. Ábrela para ver su
esquema y una vista previa, y prueba una consulta en un editor nuevo:

```sql
SELECT nombre, rasgos FROM bestiario.catalogo WHERE 'vuelo' IN UNNEST(rasgos)
```

Antes de ejecutarla, el editor te dice cuántos datos va a leer. En un almacén que cobra por datos
leídos, es la primera cifra que hay que mirar.

**6. Bórralo todo.** Desde `codigo/`:

```bash
uv run --group bigquery python 03-datos/01-ingenieria-de-datos/11-un-warehouse-columnar-clickhouse-o-bigquery/warehouse_bigquery.py --borrar
```

Comprueba en la consola que `bestiario` ha desaparecido. Si no vas a usar más el proyecto, ciérralo
desde la configuración del proyecto en la consola. Las credenciales de tu equipo se borran con
`gcloud auth application-default revoke`.

Las pruebas de `test_warehouse_bigquery.py` no usan la red: comprueban las consultas y que el programa
pide el proyecto. Se ejecutan con `uv run --group bigquery pytest` y se saltan si no tienes el grupo.

### PostgreSQL, ClickHouse y BigQuery

| | PostgreSQL | ClickHouse | BigQuery |
| --- | --- | --- | --- |
| Cómo guarda | Por filas | Por columnas | Por columnas |
| Para qué está hecho | Aplicaciones: leer y escribir registros sueltos | Análisis de muchas filas, en servidores propios | Análisis de muchas filas, sin servidores |
| Qué cuesta | Tu servidor; poca memoria | Tu servidor; algo más de memoria | Pago por datos leídos y guardados, sin servidor |
| Cambiar filas sueltas | Muy bien | Posible, pero lento: no está pensado para eso | Posible, con coste; no en el *sandbox* |
| Cuándo conviene | Volúmenes pequeños o medianos, o si ya lo usas | Mucho volumen y un equipo que mantenga servidores | Mucho volumen, sin mantener servidores, si ya usas Google Cloud |

## Ejemplos

### En el proyecto conductor

El catálogo cabe en cualquiera de los tres, y no notarás diferencia. Los avistamientos inventados, con
cinco millones de filas, ya muestran por qué existe un almacén columnar. Y los registros de partidas del
Módulo 2 serán el caso real de *El Bestiario*: muchas filas, pocas columnas consultadas a la vez y
ningún cambio de filas sueltas.

### En el mundo real

Una plataforma de vídeo guarda cada reproducción en ClickHouse: miles de millones de filas al mes. Sus
paneles muestran en tiempo casi real las reproducciones por país y por vídeo, con consultas de
milisegundos. Otra empresa, que ya usa Google Cloud, carga sus ventas en BigQuery y paga unos pocos
euros al mes, porque sus consultas leen poco y nadie mantiene servidores.

### Contraejemplo o caso límite

Un equipo usa ClickHouse como base de datos de su aplicación de reservas: crear, cambiar y cancelar
reservas una a una. Las actualizaciones van lentas y aparecen filas duplicadas mientras ClickHouse
combina sus ficheros internos. Un almacén columnar es para analizar, no para atender a una aplicación.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa un almacén columnar cuando tus consultas resumen pocas columnas de muchas filas.
- Elige ClickHouse si quieres código abierto y puedes mantener servidores; un almacén gestionado como
  BigQuery si no quieres mantener nada y aceptas pagar por uso.

**Cuándo no:**

- No uses un almacén columnar como base de datos de una aplicación que cambia filas sueltas.
- No subas a un servicio en la nube datos personales o de tu trabajo para practicar: usa datos como los
  del catálogo.
- No dejes datos olvidados en una cuenta en la nube: bórralos al terminar.

## Resumen

- Un almacén columnar resume millones de filas leyendo solo las columnas necesarias.
- Camino A: ClickHouse, de código abierto, en tu equipo con Docker y sin cuenta; con cinco millones de
  filas, la consulta fue 15 veces más rápida que en PostgreSQL y la tabla ocupó 9 veces menos.
- Camino B: el *sandbox* de BigQuery, gratis y sin tarjeta, con 1 TiB de consultas al mes, 10 GiB de
  almacenamiento en total y tablas que caducan a los 60 días.
- El SQL básico es el mismo, pero cada motor tiene su dialecto y hasta su forma de redondear.
- Al terminar, borra lo creado: el volumen de Docker o el conjunto de datos de BigQuery.

## Siguiente lección

[Pipelines y orquestación](12-pipelines-y-orquestacion.md)
