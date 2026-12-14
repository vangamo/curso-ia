---
id: 03-01-12
titulo: "Pipelines y orquestación"
parte: 03
modulo: 01
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-01-01, 03-01-08, 02-05-09]
volatilidad: estable
revisado: 2026-12
---

# Pipelines y orquestación

## Qué vas a aprender

- Qué es un DAG y por qué es la forma de describir un *pipeline* con varios pasos.
- Qué hace un orquestador: ejecutar los pasos en orden, programarlos, reintentar y avisar.
- Por qué cada paso tiene que poder repetirse sin causar daño, y cómo se recalculan fechas pasadas.

## La idea clave

Un *pipeline* de verdad no es un programa que alguien ejecuta a mano cuando se acuerda: se ejecuta solo,
cada noche, con pasos que dependen unos de otros y que a veces fallan. Un **orquestador** lo hace
posible. Describes los pasos y sus dependencias como un **DAG**, y él los ejecuta en orden, a la hora
programada, reintenta los que fallan, avisa si algo va mal y guarda un registro de cada ejecución. Para
que reintentar sea seguro, cada paso tiene que ser **idempotente**: repetirlo da el mismo resultado.

## Explicación

### De un programa a un *pipeline* que se ejecuta solo

En la práctica de este módulo escribirás el *pipeline* del catálogo como un programa de Python: extrae,
transforma, valida y carga, y lo ejecutas con una orden. Funciona, pero en una empresa surgen
preguntas que el programa solo no responde:

- ¿Quién lo ejecuta cada noche, y qué pasa si ese equipo está apagado?
- Si falla la descarga de Wikidata, ¿se reintenta, o se pierde la noche?
- Si falla, ¿quién se entera?
- ¿Cuándo fue la última ejecución correcta, y cuánto tardó cada paso?
- Si un paso tarda mucho, ¿pueden adelantarse los que no dependen de él?

Un **[orquestador de *pipelines*](../../glosario.md#o)** es el programa que responde todo eso. No
transforma datos: decide qué paso se ejecuta, cuándo y qué hacer si falla.

### El DAG: pasos y dependencias

Para orquestar un *pipeline*, el orquestador necesita saber sus pasos, que llama **tareas**, y qué tarea
debe terminar antes de empezar otra. Esa descripción es un **[DAG](../../glosario.md#d)** (*directed
acyclic graph*), un grafo dirigido y acíclico:

- **Grafo:** tareas unidas por flechas.
- **Dirigido:** cada flecha va en un sentido: "esta antes que aquella".
- **Acíclico:** no hay vueltas. Si A depende de B, B no puede depender, ni directa ni indirectamente, de
  A, porque ninguna de las dos podría empezar.

Este es el DAG del *pipeline* del catálogo:

```mermaid
flowchart LR
    act["Actualizar la copia<br/>de Wikidata<br/>(opcional)"] -.-> wd
    fichas["Leer las fichas<br/>del canon"] --> tra["Transformar:<br/>aplanar, unir<br/>y fijar tipos"]
    fuentes["Leer fuentes.yaml"] --> tra
    wd["Leer la copia<br/>de Wikidata"] --> tra
    tra --> val{"Validar"}
    val -- "sin errores" --> par["Cargar<br/>Parquet"]
    val -- "sin errores" --> csv["Cargar<br/>CSV"]
    val -- "sin errores" --> db["Cargar<br/>DuckDB"]
```

Del DAG, el orquestador saca el orden: las tres lecturas no dependen entre sí y pueden ir a la vez;
transformar espera a las tres; las tres cargas esperan a la validación y pueden ir a la vez. Si la
validación encuentra errores, las cargas no se ejecutan, como viste en la lección 08.

### Lo que añade un orquestador

**Programación.** El orquestador lanza cada DAG cuando toca. Lo habitual es una expresión de tipo
**cron**, cinco campos que dicen minuto, hora, día del mes, mes y día de la semana. `0 3 * * *`
significa "a las 3:00, todos los días"; `*/15 * * * *`, "cada 15 minutos". También puede lanzarlo un
suceso, como la llegada de un fichero, o una persona desde su interfaz.

**Reintentos.** Cada tarea puede tener reintentos, con una espera entre uno y otro. Es la misma idea de
los *workers* de [Colas y workers](../../02-bases-tecnicas/05-hardware-y-arquitectura/09-colas-y-workers.md):
los fallos temporales, como un error de red o un 429 de una API, se arreglan solos si esperas. Los
fallos permanentes, como unos datos inválidos, no: no tiene sentido reintentar una validación que ha
encontrado errores.

**Avisos.** Si una tarea falla después de sus reintentos, el orquestador avisa por correo, por un canal
de mensajería o en un panel. Muchos avisan también si una ejecución tarda mucho más de lo normal.

**Registro.** Cada ejecución queda guardada: cuándo empezó, qué tareas se ejecutaron, cuánto tardó cada
una, sus mensajes y si terminó bien. Cuando alguien pregunta "¿por qué el informe de hoy tiene datos de
ayer?", la respuesta está ahí.

**Paralelismo.** Las tareas que no dependen entre sí se ejecutan a la vez, en varios *workers*, como en
la lección de colas.

### Idempotencia: repetir sin miedo

Con reintentos y ejecuciones repetidas, cada tarea puede ejecutarse más de una vez con los mismos datos.
Una operación es **[idempotente](../../glosario.md#i)** si ejecutarla dos veces deja el mismo resultado
que ejecutarla una.

- **No idempotente:** "añade a la tabla de ventas las ventas de ayer". Si la tarea falla justo después
  de añadirlas y se reintenta, las ventas de ayer quedan duplicadas.
- **Idempotente:** "sustituye en la tabla de ventas las ventas de ayer por las de ayer". Si se repite,
  borra las que había y escribe las mismas.

Las formas habituales de conseguirlo: sobrescribir el resultado completo en lugar de añadir; borrar e
insertar los datos de un periodo concreto; o usar una clave única que impida duplicados. El *pipeline*
del catálogo sobrescribe sus tres ficheros en cada ejecución, y por eso ejecutarlo diez veces da
exactamente los mismos bytes que una.

### Relleno de fechas pasadas

Muchos *pipelines* trabajan por periodos: cada noche procesan los datos del día anterior. La fecha es un
parámetro de la ejecución, no "hoy". Eso permite el **relleno** (*backfill*): si cambias una
transformación o descubres que una semana se cargó mal, le pides al orquestador que ejecute el DAG para
cada día de esa semana. Si las tareas son idempotentes, el relleno sustituye los datos malos por los
buenos sin duplicar nada.

### Las herramientas

Los orquestadores de código abierto más usados se instalan en tu equipo o en un servidor, y casi todos
tienen además una versión gestionada de pago. En todos se escribe el DAG con código, normalmente Python,
y se sigue en una interfaz web. Los verás, con su licencia y cómo se instalan, en la lección siguiente,
[Los orquestadores de hoy](13-los-orquestadores-de-hoy.md), y orquestarás tu propio *pipeline* en la
práctica 15. Llevar estos *pipelines* a producción, con despliegues y vigilancia, se ve en la Parte VII,
en [MLOps y LLMOps](../../07-produccion-negocio/01-mlops-y-llmops/README.md).

## Ejemplos

### En el proyecto conductor

El catálogo de *El Bestiario* cambia poco: solo cuando alguien amplía el canon o Wikidata cambia. Un
DAG que lo regenerara cada semana, a las 3:00 del lunes (`0 3 * * 1`), con dos reintentos en la
actualización de Wikidata, bastaría. Como el *pipeline* es idempotente, si un lunes falla, se vuelve a
lanzar sin pensar.

### En el mundo real

Una cadena de gimnasios calcula cada noche la ocupación del día anterior por centro y por hora. Su DAG
tiene una tarea por fuente (los tornos de acceso, las reservas de clases y las altas y bajas), una de
transformación y una de carga, y lo lanza su orquestador a las 4:00. Cuando una noche el sistema de
tornos no responde, la tarea se reintenta tres veces, cada diez minutos, y a la tercera avisa al equipo.
Al día siguiente, lanzan un relleno del día que faltó.

### Contraejemplo o caso límite

Un equipo tiene un *pipeline* sencillo, de un paso, que se ejecuta una vez al día y nunca ha fallado.
Monta un orquestador con su base de datos, su servidor y su interfaz, y ahora mantiene más
infraestructura que *pipeline*. Para un solo paso, una tarea programada del sistema operativo o la
programación de la propia herramienta de datos basta. El orquestador merece la pena cuando hay varios
pasos, dependencias, reintentos y alguien que necesita saber qué pasó.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa un orquestador cuando el *pipeline* tiene varios pasos con dependencias, se ejecuta solo y otros
  dependen de él.
- Pon reintentos en las tareas que fallan por causas temporales, como la red o los límites de una API.
- Diseña todas las tareas para que sean idempotentes.

**Cuándo no:**

- Para un programa de un paso que se ejecuta de vez en cuando, no hace falta orquestador.
- No reintentes las tareas que fallan por datos inválidos: corrige los datos.
- No escribas tareas que añaden datos sin protegerte de los duplicados.

## Resumen

- Un orquestador ejecuta un *pipeline* solo: en orden, a su hora, con reintentos, avisos y registro.
- El DAG describe las tareas y sus dependencias, sin ciclos; las tareas independientes van a la vez.
- La programación se escribe a menudo como una expresión cron, como `0 3 * * *`.
- Una tarea idempotente se puede repetir sin cambiar el resultado, y eso hace seguros los reintentos.
- El relleno ejecuta el DAG para fechas pasadas, para corregir o recalcular.

## Siguiente lección

[Los orquestadores de hoy](13-los-orquestadores-de-hoy.md)
