---
id: 03-01-06
titulo: "ETL y ELT"
parte: 03
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [03-01-01, 03-01-04]
volatilidad: estable
revisado: 2026-12
---

# ETL y ELT

## Qué vas a aprender

- Qué son ETL y ELT, y en qué se diferencian: dónde y cuándo se transforman los datos.
- Por qué el sector ha pasado en buena parte de ETL a ELT.
- Cómo elegir entre los dos para un caso concreto.

## La idea clave

Todo *pipeline* extrae, transforma y carga, pero no siempre en ese orden. En **ETL** transformas los
datos antes de cargarlos: al destino solo llegan datos limpios. En **ELT** cargas primero los datos tal
como vienen y los transformas después, dentro del destino, normalmente con SQL. ETL protege el destino;
ELT conserva los datos originales y aprovecha la potencia del almacén.

## Explicación

### Tres letras en dos órdenes

En la lección 01 viste los pasos de un *pipeline*. Las siglas que usa el sector solo cambian el orden
de dos de ellos:

- **[ETL](../../glosario.md#e)** (*Extract, Transform, Load*): extraer, transformar y cargar. Un
  programa aparte lee las fuentes, limpia y une los datos en su propia memoria, y escribe el resultado
  en el destino.
- **[ELT](../../glosario.md#e)** (*Extract, Load, Transform*): extraer, cargar y transformar. Los datos
  se copian al destino tal como vienen, en unas tablas de datos en bruto, y las transformaciones se
  ejecutan después dentro del propio destino, casi siempre como consultas SQL que crean tablas nuevas.

```mermaid
flowchart TB
    subgraph etl ["ETL: transformar antes de cargar"]
        direction LR
        e1["Fuentes"] --> e2["Extraer"] --> e3["Transformar<br/>(en un programa aparte)"] --> e4[("Destino:<br/>solo datos limpios")]
    end
    subgraph elt ["ELT: cargar y transformar dentro"]
        direction LR
        l1["Fuentes"] --> l2["Extraer"] --> l3[("Destino: datos en bruto")]
        l3 --> l4["Transformar con SQL<br/>(dentro del destino)"] --> l5[("Destino:<br/>tablas limpias")]
    end
```

### Por qué el sector pasó de ETL a ELT

Durante décadas, lo normal fue ETL. Guardar y procesar datos en una base de datos para análisis era
caro, así que solo se guardaba lo necesario, ya limpio. La transformación se hacía en servidores
aparte, con herramientas especializadas.

Con los almacenes de datos en la nube, que verás en las lecciones 09 a 11, guardar se volvió barato y
consultar millones de filas, rápido. Entonces tuvo sentido cambiar el orden:

- **Se conservan los datos originales.** Si mañana descubres un error en una transformación, la
  corriges y la vuelves a ejecutar sobre los datos en bruto, sin volver a extraer de las fuentes, que a
  lo mejor ya no los tienen.
- **Las transformaciones son SQL.** Las escribe cualquiera que sepa SQL, no solo quien programa, y se
  guardan en ficheros, en Git, con revisiones y pruebas, como el código.
- **El trabajo pesado lo hace el almacén**, que está hecho para eso, en lugar de un servidor aparte.

### Lo que ETL sigue haciendo mejor

ELT no ha sustituido a ETL. Transformar antes de cargar sigue siendo mejor en tres casos:

- **Datos que no deben llegar al destino.** Si una fuente trae datos personales que el almacén no
  necesita, lo seguro es quitarlos o seudonimizarlos antes de cargar. Lo verás en el
  [Módulo 6](../06-privacidad-legislacion-y-propiedad-intelectual/README.md).
- **Transformaciones que SQL no hace bien**, como leer ficheros YAML, llamar a una API o calcular con
  un modelo. Esas van en Python.
- **Destinos que no saben transformar**, como una carpeta de ficheros o una aplicación que solo recibe
  datos ya preparados.

En la práctica, muchos *pipelines* mezclan los dos: una pequeña transformación antes de cargar, para
quitar lo que no debe entrar o arreglar el formato, y el resto dentro del almacén.

### Las capas de datos

En ELT es habitual organizar el almacén en capas, cada una creada a partir de la anterior:

1. **En bruto:** los datos como llegaron, sin tocar. Nadie los consulta directamente.
2. **Limpios:** con nombres y tipos uniformes, sin duplicados ni errores.
3. **Preparados:** tablas pensadas para un uso concreto, como el resumen de ventas por tienda o la
   tabla de entrenamiento de un modelo.

Cada empresa les pone su nombre. Unas usan *staging* e *intermediate*; otras, bronce, plata y oro. La
idea es la misma: no mezclar lo que llegó con lo que se usa.

### Y si los datos no paran de llegar

ETL y ELT, tal como los has visto, trabajan **[por lotes](../../glosario.md#p)**: se ejecutan cada cierto tiempo, cada noche o
cada hora, sobre los datos acumulados. Si necesitas los datos al momento, como en la detección de
fraude, se procesan en ***streaming***: cada evento se transforma en cuanto llega. Lo verás en el
[Módulo 3, *Streaming* con Kafka](../03-streaming-con-kafka/README.md).

### Las herramientas

Puedes escribir un ETL o un ELT con Python y SQL, como harás en la práctica, o con herramientas hechas
para eso: unas extraen y cargan con conectores ya hechos, otras organizan las transformaciones SQL,
otras te dejan dibujar el proceso. Las verás, con su licencia y cómo se usan, en la lección siguiente,
[Las herramientas de ETL y ELT hoy](07-las-herramientas-de-etl-y-elt-hoy.md).

## Ejemplos

### En el proyecto conductor

El *pipeline* de la práctica es un **ETL**: un programa de Python lee las fichas y la copia de
Wikidata, las une y las comprueba en su memoria, y escribe el catálogo ya limpio. Tiene sentido, porque
las fuentes son ficheros YAML y JSON, que SQL no lee bien, y el destino es una carpeta de ficheros.

En la lección siguiente harás un **ELT** sobre el mismo catálogo: lo das por cargado en DuckDB y
escribes en SQL una tabla limpia y un resumen por región, que se crean dentro de la base.

### En el mundo real

Una tienda en línea copia cada hora a su almacén de datos los pedidos, los clientes y las visitas de la
web, tal como vienen (ELT). El equipo de datos escribe en SQL las tablas limpias y, sobre ellas, las que
usa cada departamento: ventas por día para dirección, productos más vistos para marketing. Cuando
marketing pide un dato nuevo del histórico, basta con escribir otra consulta sobre los datos en bruto.

Un hospital, en cambio, envía a su almacén de investigación los datos de pacientes ya seudonimizados por
un programa aparte (ETL): los nombres y los documentos de identidad no deben llegar nunca al destino.

### Contraejemplo o caso límite

Un equipo adopta ELT y carga todo en bruto en su almacén "por si acaso", incluidos los correos y los
teléfonos de sus clientes, que ningún análisis necesita. Ahora tiene datos personales copiados en un
sitio más, con más personas con acceso, y tiene que protegerlos y borrarlos cuando un cliente lo pida.
ELT no significa cargarlo todo: lo que no debe entrar se filtra antes.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa ELT cuando el destino es un almacén de datos capaz de transformar con SQL y quieres conservar
  los datos originales.
- Usa ETL cuando hay datos que no deben llegar al destino, cuando la transformación necesita Python o
  cuando el destino no sabe transformar.
- Combínalos: una limpieza mínima antes de cargar y el resto dentro.

**Cuándo no:**

- No cargues en bruto datos personales que nadie necesita.
- No escribas transformaciones complejas en SQL si son mucho más claras en Python, ni al revés.

## Resumen

- ETL transforma antes de cargar; ELT carga en bruto y transforma dentro del destino, con SQL.
- ELT se extendió con los almacenes en la nube: conserva los originales y las transformaciones son SQL
  versionado.
- ETL sigue siendo mejor para filtrar datos sensibles, para transformaciones en Python y para destinos
  que no transforman.
- En ELT, el almacén se organiza en capas: datos en bruto, limpios y preparados.
- Si los datos tienen que procesarse al llegar, no por lotes, se usa *streaming*.

## Siguiente lección

[Las herramientas de ETL y ELT hoy](07-las-herramientas-de-etl-y-elt-hoy.md)
