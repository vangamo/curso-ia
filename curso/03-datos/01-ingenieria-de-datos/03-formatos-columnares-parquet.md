---
id: 03-01-03
titulo: "Formatos columnares: Parquet"
parte: 03
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [03-01-02, 02-01-20]
volatilidad: estable
revisado: 2026-12
---

# Formatos columnares: Parquet

## Qué vas a aprender

- Qué diferencia hay entre guardar una tabla por filas y guardarla por columnas.
- Por qué Parquet ocupa menos que CSV, conserva los tipos y permite leer solo las columnas que necesitas.
- Cuándo conviene Parquet y cuándo sigue siendo mejor un formato de texto.

## La idea clave

CSV guarda una tabla fila a fila, como se escribe a mano. Pero quien analiza datos casi nunca quiere
filas enteras: quiere una o dos columnas de millones de filas. Un **formato columnar** como **Parquet**
guarda juntos los valores de cada columna. Así comprime mucho mejor, guarda el tipo de cada columna y
deja leer solo las columnas que hacen falta.

## Explicación

### Filas o columnas

Imagina la tabla de avistamientos de criaturas, con millones de filas y cinco columnas: fecha,
criatura, región, peligro y testigos. Hay dos formas de escribirla en un fichero:

- **Por filas:** todos los datos del primer avistamiento, después todos los del segundo, y así hasta el
  final. Es lo que hace CSV.
- **Por columnas:** todas las fechas, después todas las criaturas, después todas las regiones, y así
  con cada columna.

![Dos ficheros con la misma tabla de avistamientos. Arriba, por filas: cada bloque es un avistamiento completo, con su fecha, criatura, región, peligro y testigos. Abajo, por columnas: un bloque con todas las fechas, otro con todas las regiones, otro con todos los peligros. Una consulta que calcula el peligro medio por región lee en el primero todos los bloques y en el segundo solo los de región y peligro, destacados.](img/03-filas-y-columnas.svg)

Las dos guardan lo mismo, pero sirven para cosas distintas:

| Tarea | Por filas | Por columnas |
| --- | --- | --- |
| Leer o añadir un registro completo, como un pedido | Rápido: está todo junto | Lento: hay que ir a cada columna |
| Calcular el peligro medio por región de todos los avistamientos | Lento: hay que leerlo todo | Rápido: solo dos columnas |
| Comprimir | Regular: los valores vecinos son de tipos distintos | Muy bien: los valores vecinos se parecen |

Las aplicaciones, que leen y escriben registros sueltos, prefieren las filas. El análisis de datos y el
entrenamiento de modelos, que leen pocas columnas de muchas filas, prefieren las columnas. Es la misma
diferencia que verás entre las bases de datos de las aplicaciones y los almacenes de datos para
análisis, en las lecciones 09 a 11.

### Parquet

**Parquet** es el **[formato columnar](../../glosario.md#f)** más usado para
guardar datos en ficheros. Es abierto, de la fundación Apache, y lo leen y escriben pandas, DuckDB,
Spark, los almacenes de datos de las nubes y casi cualquier herramienta de datos. Tiene cuatro
propiedades que importan:

1. **Guarda el esquema.** El **[esquema de datos](../../glosario.md#e)** es la lista de columnas con
   el tipo de cada una. Parquet lo guarda dentro del fichero, así que una fecha vuelve como fecha y un
   número pequeño, como número pequeño, sin que quien lee tenga que adivinarlo. Admite también listas
   y estructuras anidadas.
2. **Comprime por columnas.** Los valores de una columna se parecen: la región solo tiene siete valores
   posibles. Parquet aprovecha esa repetición, por ejemplo guardando cada texto distinto una sola vez y
   un número pequeño en cada fila, y después comprime el resultado.
3. **Deja leer solo algunas columnas.** Como cada columna está en su sitio, quien lee puede saltarse las
   que no necesita.
4. **Deja saltar trozos de filas.** Parquet divide el fichero en grupos de filas y guarda el mínimo y el
   máximo de cada columna en cada grupo. Si buscas los avistamientos de 2025 y un grupo solo tiene
   fechas de 2021, el lector ni lo abre.

A cambio, Parquet no se puede abrir con un editor de texto y no está pensado para cambiar una fila: si
algo cambia, se escribe el fichero de nuevo.

### La medida

El programa
[`parquet_vs_csv.py`](../../../codigo/03-datos/01-ingenieria-de-datos/03-formatos-columnares-parquet/parquet_vs_csv.py)
genera un millón de avistamientos inventados de las criaturas del canon, siempre los mismos gracias a
una semilla, y los guarda en CSV y en Parquet en una carpeta temporal. Después mide cuánto ocupa cada
fichero y cuánto se tarda en leerlo entero y en leer solo dos columnas, con el mejor de tres intentos.
Desde `codigo/`:

```bash
uv run python 03-datos/01-ingenieria-de-datos/03-formatos-columnares-parquet/parquet_vs_csv.py
```

En un portátil con Windows, el resultado fue este:

```text
            MB  todo (s)  2 columnas (s)
CSV      38.83      0.10            0.14
Parquet   3.80      0.07            0.05

Tipos al leer el CSV:     {'fecha': 'str', 'criatura': 'str', 'region': 'str', 'peligro': 'int64', 'testigos': 'int64'}
Tipos al leer el Parquet: {'fecha': 'datetime64[us]', 'criatura': 'str', 'region': 'str', 'peligro': 'int16', 'testigos': 'int16'}
```

Tres cosas que leer en esa salida:

- **El tamaño.** El Parquet ocupa diez veces menos. En la nube, donde pagas por lo que guardas y por lo
  que lees, eso es dinero.
- **Los tipos.** Del CSV, la fecha vuelve como texto y los números pequeños como números de 64 bits, que
  ocupan cuatro veces más en memoria. Del Parquet, todo vuelve como se guardó.
- **Los tiempos.** Con cinco columnas y un millón de filas, los dos formatos se leen en una décima de
  segundo, porque pandas lee CSV muy deprisa. Fíjate en que leer dos columnas del CSV no es más rápido
  que leerlo entero: hay que recorrer cada línea para encontrarlas. En Parquet, sí lo es. La diferencia
  crece con el tamaño: con tablas de decenas de columnas y miles de millones de filas, leer solo lo
  necesario es lo que hace posible el análisis.

Tus cifras serán distintas, según tu equipo, pero las proporciones se mantienen.

### Otros formatos columnares

Parquet no es el único. **ORC** es parecido y se usa sobre todo con Hadoop, que verás en el Módulo 2.
**Arrow** es columnar en memoria: es la forma en que pandas, DuckDB y otras herramientas se pasan datos
sin copiarlos, y PyArrow es la biblioteca que usa pandas para leer y escribir Parquet. Y sobre ficheros
Parquet se construyen los formatos de tabla, como Delta Lake o Apache Iceberg, que añaden cambios y
versiones; los verás como idea en la lección 09.

## Ejemplos

### En el proyecto conductor

El catálogo de *El Bestiario* que construyes en la práctica se guarda en dos formatos:
`catalogo.parquet`, para los programas, y `catalogo.csv`, para abrirlo en una hoja de cálculo. El
Parquet guarda los rasgos y el hábitat como listas de verdad y los atributos como números. El CSV tiene
que juntar las listas con `;` y pierde los tipos. Los módulos siguientes leerán el Parquet.

### En el mundo real

Una aplicación de transporte guarda cada viaje en su base de datos, fila a fila, porque necesita
consultar y actualizar viajes sueltos. Cada noche, un proceso copia los viajes del día a ficheros
Parquet, uno por día, en un almacenamiento en la nube. El equipo de análisis calcula con ellos la
duración media por barrio y por hora sin tocar la base de datos de la aplicación, leyendo solo tres
columnas de cientos de millones de viajes.

### Contraejemplo o caso límite

Una pequeña asociación comparte cada mes la lista de sus socios con la gestoría, que la abre en una
hoja de cálculo. Pasarla a Parquet sería un error: son 300 filas, nadie la analiza con código y la
gestoría no podría abrirla. Para tablas pequeñas que leen personas, CSV sigue siendo la mejor opción.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa Parquet para guardar tablas que leerán programas: análisis, entrenamiento de modelos, otros
  *pipelines*.
- Úsalo cuando la tabla es grande, cuando importan los tipos o cuando tiene listas o estructuras.
- Úsalo para pasar datos entre herramientas de datos, que casi todas lo leen.

**Cuándo no:**

- Para tablas pequeñas que abrirá una persona en una hoja de cálculo, usa CSV.
- Para registros que se cambian uno a uno, usa una base de datos.
- Para configuración, usa YAML o TOML.

## Resumen

- Por filas, cada registro está junto; por columnas, cada columna está junta.
- El análisis lee pocas columnas de muchas filas, y por eso prefiere los formatos columnares.
- Parquet guarda el esquema, comprime por columnas, deja leer solo algunas columnas y saltar grupos de
  filas.
- Con un millón de avistamientos, el Parquet ocupó diez veces menos que el CSV y conservó los tipos.
- Parquet no se lee a mano ni se cambia fila a fila: es para programas.

## Siguiente lección

[SQL para consultar datos](04-sql-para-consultar-datos.md)
