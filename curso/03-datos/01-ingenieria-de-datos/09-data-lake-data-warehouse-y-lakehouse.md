---
id: 03-01-09
titulo: "Data lake, data warehouse y lakehouse"
parte: 03
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [03-01-03, 03-01-04, 03-01-06]
volatilidad: estable
revisado: 2026-12
---

# Data lake, data warehouse y lakehouse

## Qué vas a aprender

- Por qué los datos para analizar no se guardan en la misma base de datos que usa una aplicación.
- Qué guardan un *data warehouse*, un *data lake* y un *lakehouse*, para quién y con qué formato.
- Cómo elegir entre ellos según los datos y quién los usa.

## La idea clave

La base de datos de una aplicación está hecha para leer y escribir registros sueltos, rápido. Para
analizar millones de filas hace falta otro sitio. Un ***data warehouse*** guarda tablas limpias y con
esquema, listas para consultar con SQL. Un ***data lake*** guarda ficheros de cualquier tipo, tal como
llegan, a bajo coste. Un ***lakehouse*** guarda los datos en ficheros abiertos, como un lago, y les
añade encima lo que hace falta para tratarlos como las tablas de un almacén.

## Explicación

### Dos trabajos distintos

Una tienda en línea usa su base de datos para atender a cada cliente: crear un pedido, cambiar una
dirección, consultar el estado de un envío. Son miles de operaciones pequeñas por segundo, cada una
sobre unos pocos registros, y no pueden fallar a medias. Es una **base de datos transaccional**, y
guarda los datos por filas, como viste en la lección 03.

El equipo de análisis quiere otra cosa: las ventas de los últimos tres años por categoría y mes. Es una
sola consulta, pero recorre millones de filas y solo unas pocas columnas. Si se lanza contra la base de
datos de la aplicación, la ralentiza para los clientes, y además los datos de otras fuentes, como la web
o el CRM, no están ahí.

Por eso los datos para analizar se copian, con un *pipeline*, a un sitio aparte pensado para eso. Hay
tres modelos.

```mermaid
flowchart LR
    src["Fuentes:<br/>aplicaciones, API,<br/>ficheros, registros"]
    src --> lake[("Data lake<br/>ficheros tal como llegan:<br/>Parquet, JSON, imágenes")]
    src --> dw[("Data warehouse<br/>tablas limpias,<br/>con esquema y SQL")]
    lake -. "un pipeline los limpia<br/>y los carga" .-> dw
    subgraph lh ["Lakehouse"]
        files[("Ficheros abiertos<br/>en un almacenamiento barato")]
        fmt["Formato de tabla:<br/>esquema, cambios, versiones"]
        files --- fmt
    end
    src --> lh
    dw --> uso["Informes y análisis"]
    lh --> uso
    lake --> ml["Ciencia de datos<br/>y entrenamiento de modelos"]
    lh --> ml
```

### *Data warehouse*: tablas limpias para analizar

Un **[*data warehouse*](../../glosario.md#d)**, o almacén de datos, es una base de datos hecha para
analizar:

- **Guarda tablas con esquema**: cada columna con su tipo. Los datos entran limpios, por ETL, o se
  limpian dentro, por ELT, como viste en la lección 06.
- **Guarda por columnas**, para leer pocas columnas de muchas filas, y comprime mucho.
- **Responde con SQL**, así que lo usan analistas, herramientas de informes y *pipelines*.
- **Separa a menudo el almacenamiento del cálculo**: en los almacenes de la nube, pagas por lo que
  guardas y, aparte, por lo que consultas.

Es la opción natural cuando los datos son tablas y quienes los usan saben SQL. Sus límites: no está
pensado para imágenes, audio o textos largos, y guardar en él datos que nadie consulta cuesta dinero.

### *Data lake*: ficheros de todo tipo, tal como llegan

Un **[*data lake*](../../glosario.md#d)**, o lago de datos, es un almacenamiento de ficheros barato y casi
ilimitado, normalmente en la nube, donde se guarda todo tal como llega: exportaciones en Parquet,
respuestas de API en JSON, registros de aplicaciones, imágenes, documentos. No hace falta decidir el
esquema al guardar; se decide al leer.

Es útil para lo que no cabe en un almacén: datos no tabulares, datos en bruto que se quieren conservar
por si acaso y conjuntos enormes para entrenar modelos. Su riesgo tiene nombre en el sector, el
**pantano de datos**: miles de ficheros sin documentar, sin saber cuál es la versión buena ni quién los
puso ahí. Y los ficheros no se pueden cambiar de uno en uno: para corregir una fila, hay que reescribir
el fichero.

### *Lakehouse*: lo mejor de los dos

Durante años, muchas empresas tuvieron las dos cosas: un lago con todo y un almacén con una copia
limpia de lo que se analizaba, con dos sitios que mantener y sincronizar. El
**[*lakehouse*](../../glosario.md#l)** intenta unirlos: guarda los datos en ficheros abiertos, en
Parquet, sobre el almacenamiento barato del lago, y añade una capa encima, un **formato de tabla
abierto**, que lleva un registro de qué ficheros forman cada tabla y en qué versión. Con esa capa se
puede:

- definir y hacer cumplir el esquema de cada tabla;
- cambiar y borrar filas, y que quien lee nunca vea un cambio a medias;
- consultar la tabla tal como estaba en una fecha anterior;
- leer la misma tabla con distintos motores, porque el formato es abierto.

Los dos formatos de tabla más extendidos son **Delta Lake** y **Apache Iceberg**, los dos de código
abierto. Los motores de Big Data del Módulo 2 y muchos almacenes de la nube los leen. Aquí basta con la
idea; las tablas en sí se ven al trabajar con grandes volúmenes.

### Comparación

| | *Data warehouse* | *Data lake* | *Lakehouse* |
| --- | --- | --- | --- |
| Qué guarda | Tablas limpias | Ficheros de cualquier tipo, en bruto | Tablas sobre ficheros abiertos, y también ficheros |
| Esquema | Al escribir | Al leer | Al escribir, en el formato de tabla |
| Formato | Interno del producto | Abierto: Parquet, JSON, CSV, imágenes | Abierto: Parquet y un formato de tabla |
| Quién lo usa | Analistas e informes, con SQL | Ingeniería y ciencia de datos, con código | Los dos |
| Coste de guardar | Más alto | Muy bajo | Muy bajo |
| Riesgo | Coste y dependencia de un producto | Convertirse en un pantano de datos | Más piezas que montar y entender |

Los productos concretos de cada tipo, de código abierto y empresariales, están en las dos lecciones
siguientes: [Los data warehouses hoy](10-los-data-warehouses-hoy.md), con PostgreSQL en tu equipo, y
[Un warehouse columnar: ClickHouse o BigQuery](11-un-warehouse-columnar-clickhouse-o-bigquery.md).

## Ejemplos

### En el proyecto conductor

*El Bestiario* es pequeño, y su carpeta `proyectos/el-bestiario/datos/` funciona como un lago en
miniatura: ficheros abiertos, en Parquet y CSV, que cualquier herramienta lee. La base de DuckDB que
genera el *pipeline* es un almacén en miniatura: la misma tabla, consultable con SQL. En las lecciones
10 y 11 cargarás el catálogo en almacenes de verdad. Y cuando el Módulo 2 genere millones de registros
de partidas, guardarlos como ficheros Parquet con un formato de tabla será, en pequeño, un *lakehouse*.

### En el mundo real

Un banco guarda en su lago todos los documentos escaneados, las grabaciones del servicio de atención y
los registros de su aplicación móvil, por obligación legal y para entrenar modelos. Su almacén de datos
tiene las tablas de clientes, cuentas y movimientos, limpias, de las que salen los informes para
dirección y para el regulador. Al crecer, empieza a mover las tablas grandes a un *lakehouse*, para no
pagar dos veces por guardar los mismos datos.

### Contraejemplo o caso límite

Una empresa de cuarenta personas monta un lago, un almacén y un *lakehouse* porque es "la arquitectura
moderna". Sus datos son tres tablas que caben en una hoja de cálculo grande. Mantener las tres piezas le
lleva más tiempo que analizar los datos. Para volúmenes pequeños, una base de datos como la de la
lección 10 hace de almacén de sobra.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa un *data warehouse* cuando los datos son tablas y los usan personas con SQL y herramientas de
  informes.
- Usa un *data lake* para guardar barato datos en bruto o no tabulares, como imágenes, textos o
  registros, sobre todo para entrenar modelos.
- Considera un *lakehouse* cuando tienes mucho volumen, quieres formatos abiertos y no quieres
  mantener a la vez un lago y un almacén.

**Cuándo no:**

- No analices sobre la base de datos de una aplicación en producción: la ralentizas.
- No metas datos en un lago sin documentar qué son, de dónde vienen y quién los mantiene.
- No montes las tres piezas para volúmenes que caben en una base de datos.

## Resumen

- Las aplicaciones usan bases de datos transaccionales, por filas; el análisis necesita un sitio aparte.
- Un *data warehouse* guarda tablas limpias, por columnas, y responde con SQL.
- Un *data lake* guarda ficheros de cualquier tipo, en bruto y barato, con el riesgo del pantano de
  datos.
- Un *lakehouse* añade a los ficheros abiertos un formato de tabla, como Delta Lake o Apache Iceberg,
  con esquema, cambios y versiones.
- Elige por el tipo de datos, el volumen y quién los usa.

## Siguiente lección

[Los data warehouses hoy](10-los-data-warehouses-hoy.md)
