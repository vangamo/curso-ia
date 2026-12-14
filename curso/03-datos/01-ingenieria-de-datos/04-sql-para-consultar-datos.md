---
id: 03-01-04
titulo: "SQL para consultar datos"
parte: 03
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-20]
volatilidad: estable
revisado: 2026-12
---

# SQL para consultar datos

## Qué vas a aprender

- Qué es SQL y por qué es el idioma común de las bases de datos y los almacenes de datos.
- Cómo filtrar, ordenar, agrupar y unir tablas con `SELECT`, `WHERE`, `ORDER BY`, `GROUP BY` y `JOIN`.
- Cómo consultar con SQL las fichas de *El Bestiario* desde Python, con DuckDB, sin instalar ningún
  servidor.

## La idea clave

**SQL** es un lenguaje para pedir datos a una tabla diciendo **qué** quieres, no **cómo** conseguirlo:
"las criaturas hostiles, de más a menos peligrosa". El motor decide cómo leer los datos. Lo entienden
casi todas las bases de datos y almacenes de datos, desde un fichero en tu portátil hasta un servicio en
la nube con miles de millones de filas, así que lo que aprendes aquí lo usarás en todo el módulo y en tu
trabajo.

## Explicación

### Por qué SQL

En [pandas: tablas de datos](../../02-bases-tecnicas/01-python-para-ia/20-pandas-tablas-de-datos.md)
filtraste y agrupaste las fichas con Python. Funciona, pero solo dentro de Python y con datos que caben
en la memoria. Una **base de datos** es un programa que guarda datos
organizados en tablas y responde a consultas sobre ellos. Casi todas hablan el mismo lenguaje:
**SQL** (*Structured Query Language*), que existe desde los años setenta y sigue
siendo la habilidad más pedida en las ofertas de datos.

SQL es **declarativo**: describes el resultado y el motor elige cómo calcularlo. Con pandas dices los
pasos; con SQL dices lo que quieres. Eso permite al motor usar índices, leer solo las columnas
necesarias o repartir el trabajo entre varios equipos sin que cambies la consulta.

### DuckDB: SQL sin servidor

Muchas bases de datos funcionan como un servidor: un programa que instalas, arrancas y administras, y
al que tu código se conecta. Para aprender SQL y para analizar ficheros no hace falta. **DuckDB** es un
motor de SQL que funciona dentro de tu programa de Python, como una biblioteca más, y está pensado para
analizar: lee directamente CSV, Parquet y *DataFrames* de pandas. Ya está en el proyecto del curso.

El programa
[`sql_cards.py`](../../../codigo/03-datos/01-ingenieria-de-datos/04-sql-para-consultar-datos/sql_cards.py)
lee las fichas en un *DataFrame*, como en la Parte II, y las consulta con SQL. Desde `codigo/`:

```bash
uv run python 03-datos/01-ingenieria-de-datos/04-sql-para-consultar-datos/sql_cards.py
```

La parte que conecta Python con DuckDB son tres líneas:

```python
connection = duckdb.connect()                 # una base en memoria: sin servidor ni fichero
connection.register("criaturas", criaturas)   # el DataFrame pasa a ser la tabla "criaturas"
result = connection.execute(sql).df()         # el resultado vuelve como DataFrame
```

### Filtrar y ordenar: `SELECT`, `WHERE` y `ORDER BY`

Una consulta empieza por las columnas que quieres (`SELECT`) y la tabla de la que salen (`FROM`):

```sql
SELECT nombre, region, nivel_desafio
FROM criaturas
WHERE comportamiento = 'hostil'
ORDER BY nivel_desafio DESC, nombre
LIMIT 5
```

`WHERE` se queda con las filas que cumplen la condición; `ORDER BY` las ordena, aquí de mayor a menor
nivel (`DESC`) y, si empatan, por nombre; y `LIMIT` se queda con las cinco primeras:

```text
    nombre            region  nivel_desafio
     Hidra      islas-aureas             16
      Zmey bosques-de-abedul             15
      Anzû tierra-entre-rios             14
   Quimera      islas-aureas             14
Tsuchigumo    islas-del-alba             13
```

Las condiciones se combinan con `AND` y `OR`, y los textos van entre comillas simples.

### Resumir: `GROUP BY`

`GROUP BY` junta las filas que tienen el mismo valor en una columna, y las funciones de agregación,
como `count`, `avg`, `min`, `max` o `sum`, calculan un valor por grupo:

```sql
SELECT region, count(*) AS criaturas, round(avg(nivel_desafio), 1) AS nivel_medio
FROM criaturas
GROUP BY region
ORDER BY nivel_medio DESC, region
```

```text
           region  criaturas  nivel_medio
     islas-aureas          4         12.3
bosques-de-abedul          3         12.0
tierra-entre-rios          3         12.0
           branas          3         10.3
   fiordos-grises          3         10.3
   islas-del-alba          3          9.7
    brumas-verdes          3          9.3
```

`AS` da nombre a la columna calculada. Es la misma tabla que obtuviste con `groupby` de pandas en la
Parte II.

### Unir tablas: `JOIN`

Los datos suelen estar repartidos en varias tablas para no repetirlos. Las fichas dicen la región de
cada criatura con un identificador, como `branas`; el nombre de la región y su tradición están en otra
tabla, `regiones`, con una fila por región. `JOIN` las une por la columna que comparten:

```sql
SELECT c.nombre, c.tipo, r.nombre_region, r.tradicion
FROM criaturas AS c
JOIN regiones AS r ON c.region = r.region
WHERE c.tipo IN ('dragon', 'serpiente')
ORDER BY c.nombre
```

```text
   nombre      tipo         nombre_region                     tradicion
Basilisco serpiente      Las Islas Áureas                  grecorromana
 Cuélebre    dragon            Las Brañas norte de la península ibérica
    Hidra serpiente      Las Islas Áureas                  grecorromana
 Lindworm    dragon    Los Fiordos Grises                       nórdica
 Mušḫuššu    dragon  La Tierra entre Ríos                  mesopotámica
     Zmey    dragon Los Bosques de Abedul                        eslava
```

`c` y `r` son alias, nombres cortos para no repetir el de cada tabla. Este `JOIN`, el más habitual,
solo devuelve las filas que tienen pareja en las dos tablas. Hay variantes, como `LEFT JOIN`, que
conserva también las filas de la primera tabla sin pareja.

### Consultar un fichero directamente

DuckDB no necesita que cargues los datos antes: basta con poner la ruta del fichero donde iría la
tabla. El programa termina consultando el catálogo en Parquet que construirás en la práctica. Desde
`codigo/`, la ruta es esta:

```sql
SELECT nombre FROM '../proyectos/el-bestiario/datos/catalogo.parquet'
WHERE list_contains(rasgos, 'vuelo') ORDER BY nombre
```

```text
['Anzû', 'Cuélebre', 'Harpías']
```

`list_contains` busca dentro de una columna de listas. Aquí se ve el límite de "un solo SQL": las
consultas básicas son iguales en todos los motores, pero las funciones cambian. PostgreSQL escribe la
misma condición como `'vuelo' = ANY(rasgos)`, y otros motores tienen su propia función. Cada motor
tiene su **dialecto**, y las lecciones 10 y 11 te muestran el de cada uno.

### Alternativas a DuckDB

- **SQLite** viene con Python (`import sqlite3`) y guarda una base entera en un fichero. Es la base de
  datos de muchas aplicaciones, incluidos los móviles, pero está pensada para leer y escribir registros
  sueltos, no para analizar, y no lee Parquet.
- **Las bases de datos con servidor**, como PostgreSQL, son lo que necesitas cuando varios programas
  leen y escriben a la vez. Instalarás una en la lección 10.

## Ejemplos

### En el proyecto conductor

Para preparar una partida, quien dirige el juego quiere saber qué criaturas de nivel 12 o más viven en
cada región y cuántas son hostiles. Es una consulta con `WHERE`, `GROUP BY` y `count`, que se responde
en milisegundos sobre las fichas o sobre el catálogo.

### En el mundo real

Una analista de una cadena de supermercados quiere las ventas del último mes por tienda y por
categoría. Las ventas están en una tabla y las tiendas en otra. Escribe una consulta con `JOIN`, `WHERE`
para la fecha y `GROUP BY` para tienda y categoría. La misma consulta funciona sobre el almacén de datos
de la empresa, con cientos de millones de ventas.

### Contraejemplo o caso límite

SQL no sirve para todo. Si quieres saber qué criaturas se parecen entre sí, como en el Módulo 2 de la
Parte II, necesitas cálculos con vectores, y escribirlos en SQL sería un esfuerzo inútil: usa NumPy o
pandas. SQL brilla en filtrar, agrupar y unir tablas; para cálculos numéricos o modelos, se combina con
Python.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa SQL para filtrar, agrupar y unir tablas, sobre todo si son grandes o están en una base de datos.
- Usa DuckDB para analizar ficheros CSV o Parquet y *DataFrames* desde Python, sin servidor.
- Usa una base de datos con servidor cuando varios programas leen y escriben a la vez.

**Cuándo no:**

- No uses SQL para cálculos numéricos complejos ni para entrenar modelos: usa Python.
- No esperes que una consulta con funciones especiales funcione igual en otro motor: revisa su
  dialecto.

## Resumen

- SQL es un lenguaje declarativo: dices qué quieres y el motor decide cómo calcularlo.
- `SELECT` elige columnas, `WHERE` filtra filas, `ORDER BY` ordena, `GROUP BY` resume y `JOIN` une
  tablas.
- DuckDB ejecuta SQL dentro de Python, sin servidor, sobre *DataFrames* y sobre ficheros CSV y Parquet.
- Lo básico de SQL es igual en todos los motores; las funciones especiales cambian según el dialecto.
- SQLite y las bases de datos con servidor, como PostgreSQL, son alternativas para otros usos.

## Siguiente lección

[Extraer datos de fuentes abiertas](05-extraer-datos-de-fuentes-abiertas.md)
