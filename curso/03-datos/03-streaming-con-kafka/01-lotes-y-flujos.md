---
id: 03-03-01
titulo: "Lotes y flujos"
parte: 03
modulo: 03
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-01-12]
volatilidad: estable
revisado: 2026-12
---

# Lotes y flujos

## Qué vas a aprender

- Qué diferencia hay entre procesar datos en reposo, por lotes, y datos en movimiento, en flujo.
- Por qué la pregunta que decide es cuánto puede esperar la decisión que usa esos datos.
- Qué son el microlote y el flujo evento a evento, y qué cuesta cada uno.
- Cómo se ve un día de partidas de *El Bestiario* cuando llega como un flujo.

## La idea clave

Un lote procesa datos que ya están guardados, cuando conviene; un
[flujo](../../glosario.md#s) (*streaming*) los procesa según llegan, sin esperar a que acabe el día.
No se elige por moda ni por volumen, sino por la [latencia](../../glosario.md#l) que admite la
decisión: si un resultado de ayer basta, un lote es más sencillo y más barato; si la decisión se toma
ahora, hace falta un flujo.

## Explicación

### Datos en reposo y datos en movimiento

Todo lo que has hecho hasta ahora en esta parte trabaja con datos en reposo. El *pipeline* del catálogo
del Módulo 1 lee unos ficheros, los limpia y los carga; los trabajos de Spark del Módulo 2 leen tres
años de registros de partidas y calculan tablas. Es el
[procesamiento por lotes](../../glosario.md#p) (*batch*): los datos se acumulan, y de vez en cuando
un programa los procesa todos juntos. El resultado está listo cuando el lote termina, y vale hasta el
siguiente.

Pero los datos no nacen en lotes. Cada partida de *El Bestiario* produce un evento cuando empieza,
otro por cada encuentro con una criatura y otro cuando termina. Esos eventos nacen uno a uno, a lo
largo del día. El lote es una decisión nuestra: esperamos a que se acumulen. Un flujo no espera:
procesa cada [evento](../../glosario.md#e) cuando llega, y su resultado se actualiza sin parar.

### La pregunta que decide: ¿cuánto puede esperar la decisión?

Imagina tres usos de los mismos eventos de partidas:

1. **El informe de actividad de cada mes.** Lo lee el equipo del juego una vez al mes. Que tarde un
   día en estar listo no importa.
2. **La recomendación de criatura antes de cada encuentro.** El recomendador de la Parte IV propone
   una criatura según cómo le va al grupo. Si el grupo acaba de perder tres encuentros seguidos, la
   recomendación debería saberlo ya, no mañana.
3. **La alerta de un desequilibrio.** Si una actualización del juego hace que una criatura gane casi
   siempre, el equipo quiere saberlo en la primera hora, antes de que miles de grupos abandonen.

Los tres usan los mismos datos. Lo que cambia es la latencia que admite la decisión: un día, unos
segundos y una hora. Esa latencia, y no el tamaño de los datos, es lo que separa un lote de un flujo.
El Módulo 2 trataba el volumen; este módulo trata la velocidad, la otra "V" que dejamos pendiente en
[El problema del Big Data](../02-big-data-hadoop-y-spark/01-el-problema-del-big-data.md).

### Lote, microlote y flujo

Entre "una vez al día" y "evento a evento" hay un continuo:

```mermaid
flowchart LR
    subgraph L["Lote cada día"]
        direction TB
        L1["Los eventos se acumulan<br/>todo el día"] --> L2["De madrugada,<br/>un trabajo los procesa"] --> L3["Resultado listo<br/>por la mañana"]
    end
    subgraph M["Microlote"]
        direction TB
        M1["Cada pocos segundos,<br/>los eventos nuevos"] --> M2["Un lote pequeño"] --> M3["Resultado con<br/>segundos de retraso"]
    end
    subgraph F["Flujo evento a evento"]
        direction TB
        F1["Cada evento,<br/>al llegar"] --> F2["Se procesa solo"] --> F3["Resultado con<br/>milisegundos de retraso"]
    end
    L --> M --> F
```

- **Lote.** Cada hora, cada día o cada mes. Es lo más sencillo: si un trabajo falla, se vuelve a
  lanzar con los mismos datos. Es lo que ya sabes hacer.
- **Microlote.** El motor junta los eventos que han llegado en los últimos segundos y los procesa
  como un lote pequeño. Así funciona Spark Structured Streaming, que verás en la lección 09: es el
  mismo Spark del Módulo 2, que repite un lote pequeño una y otra vez. La latencia baja a segundos.
- **Flujo evento a evento.** Cada evento se procesa en cuanto llega. La latencia baja a milisegundos,
  pero el programa tiene que estar siempre encendido y recordar lo que necesita entre un evento y el
  siguiente.

Pasar de lote a flujo no es gratis. Un programa de flujo no termina: hay que vigilarlo, reiniciarlo si
falla y decidir qué hacer con los eventos que llegan tarde, desordenados o repetidos. A todo eso se
dedican las lecciones 06 a 08. Por eso la regla es la misma que con Spark: no lo uses si un lote basta.

### Lo que hace falta para procesar un flujo

Un flujo necesita algo que en un lote no hace falta: un lugar donde los eventos esperen hasta que
alguien los procese. Si el programa que calcula las recomendaciones se para un minuto, los eventos de
ese minuto no pueden perderse. Ese lugar es un registro de eventos, y Kafka es el más usado: lo verás
en las lecciones 02 y 03. Quien produce los eventos los escribe en el registro, y quien los procesa los
lee a su ritmo. Los dos no tienen que estar encendidos a la vez ni ir a la misma velocidad.

### Un día de partidas como flujo

En este módulo, *El Bestiario* deja de ser un archivo de registros y pasa a ser un juego en marcha. Un
programa del curso, el productor, reproduce un día real de los registros, el sábado 18 de julio de
2026, enviando cada evento a la hora del juego en que ocurrió:

| Dato | Valor |
| --- | --- |
| Eventos del día | 38.160 |
| Encuentros con criaturas | 27.290 |
| Grupos de jugadores | 4.412 |
| Horas de juego | de 9:00 a 23:30, con el máximo de 18:00 a 21:00 |

Un día entero de juego tarda catorce horas y media. Para no esperar tanto, el productor tiene una
velocidad: con 240, un minuto real son 240 minutos de juego, y el día pasa en unos cuatro minutos. Con
0, lo envía de golpe, como si fuera un lote. Como un flujo real, el productor desordena algunos eventos
y envía otros dos veces: lo aprovecharás en la lección 08.

## Ejemplos

### En el proyecto conductor

La tabla de actividad diaria del Módulo 2 se calcula por lotes: una vez al día basta para ver cómo
evoluciona el juego. Las características de cada grupo que usa el recomendador (cuántos encuentros
lleva, su racha de victorias o derrotas) se calcularán en flujo en la práctica de la lección 12,
porque cambian con cada encuentro y la recomendación se decide antes del siguiente.

### En el mundo real

Un banco procesa por lotes, cada noche, los movimientos del día para la contabilidad y los extractos.
Las mismas operaciones con tarjeta pasan también por un sistema de detección de fraude en flujo, que
decide en menos de un segundo si autoriza un pago: si esperase a la noche, el dinero ya se habría ido.
Los mismos datos, dos latencias, dos sistemas.

### Contraejemplo o caso límite

Una tienda en línea monta un sistema de *streaming* para su panel de ventas, que el equipo comercial
consulta en la reunión de cada lunes. El sistema calcula las ventas al segundo, pero nadie lo mira más
de una vez por semana, y hay que mantener los programas siempre encendidos. Un lote cada noche habría
dado la misma información, con menos piezas que vigilar.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa un flujo cuando la decisión que depende de los datos se toma en segundos o minutos: autorizar un
  pago, recomendar algo ahora, avisar de un fallo.
- Úsalo cuando los mismos eventos alimentan varios usos a la vez y quieres que cada uno los lea a su
  ritmo.
- Prefiere el microlote cuando unos segundos de retraso bastan: es más sencillo y aprovechas lo que
  ya sabes de Spark.

**Cuándo no:**

- No lo uses si un resultado de hace una hora o de ayer sirve igual: un lote es más barato de operar.
- No lo uses porque los datos sean grandes: el volumen se resuelve con lotes repartidos (Módulo 2).
- No lo uses si nadie va a actuar sobre el resultado en el momento: la latencia baja no sirve si la
  decisión no la aprovecha.

## Resumen

- Un lote procesa datos en reposo; un flujo, datos en movimiento, según llegan.
- Lo que decide es la latencia que admite la decisión, no el volumen ni la moda.
- Entre el lote y el flujo evento a evento está el microlote, con segundos de retraso.
- Un flujo cuesta más de operar: no termina, y hay que tratar los eventos tardíos y repetidos.
- En este módulo, un día de partidas de *El Bestiario* llega como un flujo de 38.160 eventos.

## Siguiente lección

[Eventos y el registro de solo anexado](02-eventos-y-el-registro-de-solo-anexado.md)
