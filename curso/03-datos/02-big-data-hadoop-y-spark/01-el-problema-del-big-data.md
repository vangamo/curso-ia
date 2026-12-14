---
id: 03-02-01
titulo: "El problema del Big Data"
parte: 03
modulo: 02
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-01-03, 03-01-09]
volatilidad: estable
revisado: 2026-12
---

# El problema del Big Data

## Qué vas a aprender

- Qué significa Big Data y qué tienen de útil, y de exagerado, las famosas "V".
- Cuándo unos datos dejan de caber en un equipo: por memoria, por disco o por tiempo.
- Qué es escalar en vertical y en horizontal, y qué cuesta cada opción.
- Cuánto ocupan los registros de partidas de *El Bestiario*, y por qué todavía no son Big Data.

## La idea clave

[Big Data](../../glosario.md#b) no es un tamaño: es el punto en que tus datos ya no se pueden procesar
en un equipo en un tiempo razonable. Hasta ese punto, la mejor herramienta es la más sencilla: pandas,
DuckDB o una base de datos. Cuando lo cruzas, tienes dos salidas, una máquina más grande o varias
máquinas trabajando juntas. Este módulo trata de la segunda, y también de reconocer cuándo no hace falta.

## Explicación

### Las "V"

El término se popularizó a principios de los 2000 con tres "V":

- **Volumen:** hay tantos datos que no caben, o no se procesan a tiempo, en una máquina.
- **Velocidad:** llegan tan deprisa que hay que procesarlos según llegan, no una vez al día.
- **Variedad:** vienen en formatos distintos (tablas, JSON, texto, imágenes) que hay que combinar.

Después se añadieron más, como **veracidad** (¿son fiables?) y **valor** (¿sirven para algo?), hasta
listas de diez o más. Úsalas con medida crítica. Las tres primeras describen problemas técnicos
distintos, con soluciones distintas: el volumen se resuelve repartiendo el trabajo, que es lo que verás
en este módulo; la velocidad, con *streaming*, en el Módulo 3; y la variedad, con los formatos y los
*pipelines* del Módulo 1. La veracidad y el valor importan, pero no son propios del Big Data: los tiene
cualquier hoja de cálculo.

Una advertencia: "Big Data" se usó durante años como etiqueta de marketing. Muchas empresas montaron
clústeres para datos que cabían en un portátil. Lo útil del término es la pregunta que obliga a
hacerse: ¿cabe esto en una máquina?

### Cuándo no cabe en un equipo

Hay tres límites, y se alcanzan en este orden:

1. **Memoria.** pandas carga la tabla entera en la memoria, y además necesita espacio para trabajar:
   una agrupación o una unión pueden pedir dos o tres veces lo que ocupa la tabla. Con 8 GB de RAM,
   y el sistema y el navegador ocupando la mitad, una tabla de 2 GB ya da problemas.
2. **Disco.** Un portátil tiene cientos de gigabytes; un servidor, decenas de terabytes. Pasado eso,
   los datos tienen que estar en muchos discos.
3. **Tiempo.** Aunque quepa, leer un terabyte de un disco a 500 MB/s cuesta más de media hora. Si
   el informe tiene que estar listo cada mañana, o si lo consultas varias veces al día, no llega.

Las herramientas modernas de un solo equipo empujan mucho esos límites. DuckDB y Polars no cargan la
tabla entera: la leen por trozos y por columnas, y usan todos los núcleos. Con ellas, un portátil
procesa decenas o cientos de gigabytes. Lo medirás en la lección 11.

### Escalar en vertical o en horizontal

Cuando un equipo no basta, hay dos salidas:

- **[Escalado vertical](../../glosario.md#e):** una máquina más grande, con más memoria, más núcleos y
  más disco. Es lo más sencillo, porque tu código no cambia. Hoy se alquilan en la nube máquinas con
  cientos de núcleos y varios terabytes de memoria. El límite es el precio, que crece más deprisa que
  la máquina, y que una máquina sola sigue siendo un único punto de fallo.
- **[Escalado horizontal](../../glosario.md#e):** varias máquinas normales que trabajan juntas, un
  [clúster](../../glosario.md#c). Cada máquina del clúster es un [nodo](../../glosario.md#n). Puedes
  añadir nodos casi sin límite, y si uno falla, los demás siguen. A cambio, el trabajo hay que
  repartirlo, y repartir tiene un coste: lo verás en la lección siguiente.

```mermaid
flowchart LR
    subgraph V["Escalado vertical"]
        direction TB
        P1["Un equipo<br/>8 GB, 4 núcleos"] --> P2["Un equipo más grande<br/>512 GB, 64 núcleos"]
    end
    subgraph H["Escalado horizontal"]
        direction TB
        Q1["Un equipo"] --> C["Clúster"]
        C --- N1["Nodo 1"]
        C --- N2["Nodo 2"]
        C --- N3["Nodo 3"]
    end
```

La regla práctica es escalar en vertical mientras se pueda, y en horizontal cuando haga falta. Las
grandes empresas de internet tuvieron que hacerlo en horizontal a principios de los 2000, porque no
había máquinas lo bastante grandes para indexar la web. De ahí salió Hadoop (lección 03) y después
Spark.

### Los registros de partidas de *El Bestiario*

En la lección 05 generarás tres años de registros de partidas: cada inicio y final de partida y cada
encuentro con una criatura, una línea de JSON por evento, comprimidos con gzip y en una carpeta por
día. Estas son sus cifras:

| | Un mes (julio de 2024) | Tres años |
| --- | --- | --- |
| Líneas | 467.990 | 17.230.921 |
| Comprimido con gzip | 9,5 MB | 352 MB |
| Sin comprimir | 115 MB | unos 4,3 GB |
| En una tabla de pandas | 103 MB | unos 3,8 GB |

La última fila es la clave: tres años en pandas ocuparían casi 4 GB, más el espacio para trabajar.
En un portátil de 8 GB, no cabe con holgura. Pero leídos con DuckDB, o guardados en
[Parquet](../../glosario.md#p) y leídos solo por las columnas necesarias, se procesan en un portátil
en segundos. Así que no, los registros de *El Bestiario* no son Big Data. Son del tamaño justo para
aprender: lo bastante grandes para que se note la diferencia entre herramientas, y lo bastante pequeños
para que todo funcione en tu equipo.

El generador tiene una opción de escala: con `--escala 10`, diez veces más grupos de jugadores,
serían unos 3,5 GB comprimidos y unos 43 GB sin comprimir. Ahí empieza a tener sentido repartir.

## Ejemplos

### En el proyecto conductor

Si *El Bestiario* fuera un juego en línea con un millón de jugadores, generaría cientos de millones de
eventos al día. Calcular cada mañana la tabla de actividad diaria, o el historial de cada grupo con
cada criatura que usará la Parte IV, ya no cabría en una máquina. Por eso aprendes Spark con los
registros de ahora, pequeños, y el mismo código serviría con los grandes.

### En el mundo real

Una red de sensores de tráfico de una ciudad envía la velocidad y el número de vehículos de cada
punto cada pocos segundos: millones de lecturas al día, durante años. Para calcular los atascos típicos
de cada calle, cada hora de la semana, con varios años de historia, la empresa reparte el cálculo en un
clúster. Para el panel en directo de la última hora, en cambio, le basta una base de datos.

### Contraejemplo o caso límite

Un equipo de marketing tiene 5 GB de datos de clientes y monta un clúster de Hadoop "porque es Big
Data". Tarda semanas en configurarlo, cada consulta tarda minutos en arrancar, y nadie más del equipo
sabe usarlo. Con DuckDB en un portátil, las mismas consultas habrían tardado segundos.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Piensa en Big Data cuando los datos no caben en la memoria de una máquina grande, o cuando el cálculo
  no termina a tiempo en una.
- Escala en horizontal cuando escalar en vertical sea más caro o ya no sea posible.
- Mide antes de decidir: cuánto ocupan los datos, cuánta memoria pide el cálculo y cuánto tarda.

**Cuándo no:**

- No uses un clúster para datos que caben en un equipo: será más lento y más complicado.
- No te fíes del tamaño en disco: los datos comprimidos pueden ocupar diez veces más en memoria.
- No tomes las "V" como una lista de comprobación: son tres problemas distintos.

## Resumen

- Big Data es el punto en que los datos ya no se procesan en un equipo en un tiempo razonable.
- Volumen, velocidad y variedad son tres problemas distintos; este módulo trata del volumen.
- Un equipo se queda corto por memoria, por disco o por tiempo, en ese orden.
- Escalar en vertical es más sencillo; en horizontal no tiene límite, pero repartir cuesta.
- Los registros de partidas de *El Bestiario* caben en un portátil: son del tamaño justo para aprender.

## Siguiente lección

[Procesamiento distribuido](02-procesamiento-distribuido.md)
