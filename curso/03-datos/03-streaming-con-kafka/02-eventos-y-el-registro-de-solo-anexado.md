---
id: 03-03-02
titulo: "Eventos y el registro de solo anexado"
parte: 03
modulo: 03
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-03-01, 02-05-09]
volatilidad: estable
revisado: 2026-12
---

# Eventos y el registro de solo anexado

## Qué vas a aprender

- Qué es un evento y por qué se guarda como un hecho que no cambia.
- Qué es un registro de solo anexado y por qué permite que muchos lean los mismos eventos, cada uno a
  su ritmo.
- En qué se diferencia de la cola que conociste en la Parte II, y cuándo conviene cada una.

## La idea clave

Un evento es un hecho que ya pasó: "el grupo G000976 empezó una partida a las 9:05". Un
[registro de solo anexado](../../glosario.md#r) guarda los eventos en orden, uno detrás de otro, sin
cambiarlos ni borrarlos al leerlos. Cada lector apunta por dónde va. Así, muchos programas leen los
mismos eventos sin molestarse, y cualquiera puede volver atrás y releerlos. Una cola, en cambio,
entrega cada mensaje a un solo lector y lo olvida.

## Explicación

### Qué es un evento

Un evento describe algo que ocurrió, con la hora a la que ocurrió. Este es uno de los 38.160 eventos
del día de partidas que usarás en el módulo:

```json
{"evento_id": "P20260718-02057-01", "tipo_evento": "encuentro", "ts": "2026-07-18T09:11:00",
 "partida_id": "P20260718-02057", "grupo_id": "G015704", "region": "tierra-entre-rios",
 "criatura_id": "musussu", "resultado": "victoria", "rondas": 7, "dano_infligido": 40, "dano_recibido": 58}
```

Tres cosas lo hacen evento:

- **Está en pasado.** No dice "el grupo tiene 12 victorias", que es un estado y cambia; dice "el grupo
  ganó este encuentro", que ya no cambiará.
- **Lleva su hora** (`ts`, la marca de tiempo). Será clave en la lección 07: la hora del evento no es
  la hora a la que lo procesas.
- **Lleva un identificador** (`evento_id`). Si llega dos veces, se puede reconocer: lección 08.

El estado se calcula a partir de los eventos. Las 12 victorias de un grupo son la suma de sus
encuentros ganados. Si guardas los eventos, puedes reconstruir el estado de cualquier momento, y
calcular estados nuevos que hoy no se te ocurren. Si solo guardas el estado, la historia se pierde.

### El registro de solo anexado

La forma más sencilla de guardar eventos es escribirlos al final de un fichero, uno detrás de otro.
Ya lo has visto: los registros de partidas del Módulo 2 son ficheros de
[JSON Lines](../../glosario.md#j) a los que solo se añaden líneas. Un registro de solo anexado
(*append-only log*) es esa idea convertida en sistema:

- **Solo se añade al final.** Nadie modifica ni borra un evento escrito. Escribir al final es muy
  rápido, también en disco.
- **Cada evento tiene una posición**, un número que crece: 0, 1, 2... Se llama
  [*offset*](../../glosario.md#o) (desplazamiento).
- **Leer no borra.** Cada lector recuerda el *offset* por el que va. Leer es pedir "dame lo que haya
  a partir de la posición 41".

```mermaid
flowchart LR
    P["Productor<br/>escribe al final"] --> E7
    subgraph R["Registro de solo anexado"]
        direction LR
        E0["0"] --- E1["1"] --- E2["2"] --- E3["3"] --- E4["4"] --- E5["5"] --- E6["6"] --- E7["7"]
    end
    A["Recomendador<br/>va por el 6"] -.-> E6
    B["Informe por lotes<br/>va por el 2"] -.-> E2
```

En el dibujo, dos programas leen el mismo registro. El recomendador va casi al día; el informe, que
se lanza una vez por hora, va muy atrás. Ninguno estorba al otro, y los eventos siguen ahí para los
dos. Si mañana añades un tercer programa, por ejemplo uno que vigila el equilibrio de las criaturas,
empieza a leer desde el principio y se pone al día solo. Quien escribe no sabe ni le importa cuántos
leen: los dos lados están desacoplados.

El registro no puede crecer para siempre. Se le pone una retención: los eventos se guardan, por
ejemplo, siete días, o hasta ocupar 100 GB, y después se borran los más antiguos. Dentro de ese plazo,
cualquiera puede releerlos.

### Cola frente a registro

En [Colas y *workers*](../../02-bases-tecnicas/05-hardware-y-arquitectura/09-colas-y-workers.md)
viste una [cola](../../glosario.md#c): una lista de trabajos pendientes de la que los
[*workers*](../../glosario.md#w) sacan trabajos. A primera vista se parecen: alguien escribe mensajes
y alguien los lee. La diferencia está en qué pasa con un mensaje cuando se lee:

- **En una cola, el mensaje se entrega a un solo consumidor y desaparece** cuando este confirma que lo
  ha hecho. Si hay tres *workers*, cada trabajo lo hace uno de ellos. Si un *worker* falla sin
  confirmar, el trabajo vuelve a la cola para otro.
- **En un registro, el mensaje se queda.** Cada grupo de lectores lleva su propia posición. Dos grupos
  distintos leen todos los mensajes; dentro de un grupo, los lectores se reparten el trabajo, como
  verás en la lección 06.

| | Cola | Registro |
| --- | --- | --- |
| Al leer un mensaje | Se entrega a uno y se borra al confirmarlo | Se queda; cada grupo apunta su posición |
| Varios programas que quieren todos los mensajes | Hace falta una cola por programa | Leen el mismo registro |
| Releer lo de ayer | No se puede: ya no está | Sí, dentro de la retención |
| Orden | Por llegada, aunque los reintentos lo alteran | Garantizado dentro de cada partición (lección 03) |
| Lo que hace bien | Repartir trabajos: reintentos, prioridades, apartar los que fallan una y otra vez, enviar cada tipo de mensaje a su sitio | Distribuir eventos: varios lectores, historial, reprocesar |

La regla para elegir es preguntarse qué es cada mensaje:

- **Si es un trabajo que alguien tiene que hacer una vez** (generar una imagen, enviar un correo,
  llamar a un LLM), usa una cola. Te da lo que un trabajo necesita: que lo haga uno solo, que se
  reintente si falla, que los urgentes pasen antes y que los que fallan siempre queden apartados para
  revisarlos.
- **Si es un hecho que puede interesar a varios** (un pago, un clic, un encuentro con una criatura),
  usa un registro. Quien lo necesite lo lee, ahora o la semana que viene, y el orden de los eventos de
  cada grupo se conserva.

En la lección 10 verás productos de los dos tipos, y cómo algunos se están acercando: hay registros
que ya ofrecen colas, y colas que ya guardan un registro.

## Ejemplos

### En el proyecto conductor

Los eventos de partidas de *El Bestiario* son hechos que interesan a varios: el recomendador necesita
las características de cada grupo, la vigilancia del equilibrio necesita los resultados por criatura,
y el informe diario necesita todo. Por eso el módulo los escribe en un registro, y cada uno de esos
programas los lee por su cuenta. En cambio, la generación de descripciones de criaturas con un LLM de
la Parte II es un trabajo que se hace una vez: encaja en una cola.

### En el mundo real

Una aplicación de comida a domicilio guarda en un registro la posición de cada repartidor cada pocos
segundos. La lee el mapa que ve el cliente, el sistema que asigna pedidos y el equipo de análisis que
estudia los tiempos de entrega, cada uno a su ritmo. El cobro de cada pedido, en cambio, va a una cola:
lo tiene que hacer un solo proceso, una sola vez, y reintentarlo si el banco no responde.

### Contraejemplo o caso límite

Un equipo usa un registro para repartir trabajos de conversión de vídeo, que tardan minutos cada uno.
Echa en falta lo que una cola da hecho: no puede dar prioridad a un vídeo urgente, y un vídeo que
falla siempre bloquea a los que vienen detrás en su partición. Se trataba de trabajos, no de hechos.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Guarda eventos, no solo estados, cuando el historial pueda servir para cálculos que aún no conoces.
- Usa un registro cuando varios programas necesitan los mismos eventos, o cuando quieres poder releerlos.
- Usa una cola cuando cada mensaje es un trabajo que debe hacer un solo *worker*, con reintentos y
  prioridades.

**Cuándo no:**

- No uses un registro para repartir trabajos largos con prioridades: una cola lo resuelve mejor.
- No uses una cola si mañana otro programa va a necesitar los mismos mensajes: ya no estarán.
- No guardes los eventos para siempre sin pensarlo: decide su retención.

## Resumen

- Un evento es un hecho pasado, con su hora y su identificador; el estado se calcula a partir de ellos.
- Un registro de solo anexado guarda los eventos en orden y no los borra al leerlos.
- Cada lector apunta su posición, el *offset*: leen los mismos eventos sin estorbarse.
- Una cola entrega cada mensaje a uno y lo olvida: sirve para repartir trabajos.
- Pregúntate si cada mensaje es un trabajo o un hecho: trabajo, cola; hecho, registro.

## Siguiente lección

[La arquitectura de Kafka](03-la-arquitectura-de-kafka.md)
