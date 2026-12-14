---
id: 03-03-05
titulo: "Productores"
parte: 03
modulo: 03
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-03-03, 03-03-04]
volatilidad: estable
revisado: 2026-12
---

# Productores

## Qué vas a aprender

- Cómo convierte un productor un evento en un mensaje de Kafka, con su clave y su valor.
- Cómo elige la clave la partición, y qué pasa si no hay clave.
- Qué cambian las confirmaciones (`acks`), los lotes y el productor idempotente, medido en tu equipo.

## La idea clave

Un productor escribe mensajes en un *topic*. Tres decisiones lo definen: la
**clave**, que elige la partición y con ella el orden; las **confirmaciones**, que dicen cuántas copias
debe tener un mensaje antes de darlo por escrito; y los **lotes**, que juntan mensajes para enviarlos de
una vez. Las tres cambian algo que importa: el orden de los eventos, el riesgo de perderlos y la
velocidad.

## Explicación

### De evento a mensaje

Un mensaje de Kafka tiene un **valor** (los datos), una **clave** opcional, una marca de tiempo y, si
quieres, cabeceras. Kafka no entiende de JSON ni de tablas: la clave y el valor son bytes. Convertir un
evento en bytes es **serializar**. En este módulo, cada evento se serializa como JSON:

```python
value = json.dumps(event, separators=(",", ":")).encode()  # JSON compacto, en bytes
key = event["grupo_id"].encode()
producer.produce(topic, value=value, key=key, on_delivery=delivered)
```

El fragmento es del programa de la lección,
[`productores.py`](../../../codigo/03-datos/03-streaming-con-kafka/05-productores/productores.py).
`produce` no envía nada en el momento: deja el mensaje en una cola interna del productor, que lo envía
en segundo plano. Cuando Kafka responde, el productor llama a la función `delivered` con el resultado: la
partición y el *offset*, o el error. Por eso el programa llama a `poll` de vez en cuando (para atender
esas respuestas) y a `flush` al final (para esperar a que se envíe todo).

JSON es cómodo para aprender, porque se lee a simple vista. En producción es frecuente un formato
binario con esquema, como Avro o Protobuf, que ocupa menos y obliga a que productor y consumidor estén
de acuerdo en la forma de los datos. El esquema se guarda en un registro de esquemas, un servicio aparte.

### La clave elige la partición

El productor calcula un número a partir de la clave y elige la partición con él: la misma clave, la
misma partición, siempre que el *topic* no cambie de número de particiones. El programa envía los
38.552 eventos del día dos veces, con la clave `grupo_id` y sin clave, y mira dónde cae cada grupo:

```bash
uv run python 03-datos/03-streaming-con-kafka/05-productores/productores.py
```

```text
38.552 envíos del día por defecto, a un topic de 6 particiones

Con la clave grupo_id:
  mensajes por partición: 5.614, 6.785, 6.452, 6.815, 6.385, 6.501
  G000976 está en las particiones [3]
  G015192 está en las particiones [2]
  G015704 está en las particiones [2]
  grupos repartidos en más de una partición: 0 de 4.412

Sin clave:
  mensajes por partición: 3.409, 8.731, 4.296, 4.943, 9.324, 7.849
  G000976 está en las particiones [0, 1, 2, 3, 4, 5]
  G015192 está en las particiones [1, 3, 4, 5]
  G015704 está en las particiones [0, 1, 2, 3, 4, 5]
  grupos repartidos en más de una partición: 4.294 de 4.412
```

Con clave, cada grupo vive en una sola partición, y el reparto es parejo porque hay miles de grupos.
Sin clave, el productor llena un lote y lo manda entero a una partición, luego otro lote a otra: los
eventos de un mismo grupo acaban en varias, y quien los lea no los recibirá en orden. El reparto,
además, sale desigual.

La clave tiene una trampa: si casi todo el tráfico es de una clave, su partición se satura mientras las
demás están vacías. Es una **clave caliente**. Un país que concentra la mitad de los pedidos, o un
cliente enorme, la producen. La solución suele ser una clave más fina (el pedido en lugar del país).

### Las confirmaciones: `acks`

Cuando el productor envía un mensaje, ¿cuándo lo da por escrito? Lo decide la opción `acks`:

- **`acks=0`:** no espera respuesta. Lo da por escrito en cuanto lo envía. Es lo más rápido, y si el
  *broker* no lo guarda, nadie se entera.
- **`acks=1`:** espera a que el líder de la partición lo guarde. Si el líder cae antes de que las
  seguidoras lo copien, se pierde.
- **`acks=all`:** espera a que lo tengan todas las réplicas sincronizadas (el ISR de la lección 03), al
  menos tantas como diga `min.insync.replicas`. Es lo más seguro, y el valor por defecto.

El programa mide cuánto tarda en enviar el día entero con cada opción, y si llegan todos los mensajes a
un *topic* recién creado:

```text
Tiempo de enviar el día entero (con clave, a un topic que ya existe):
  acks=0, sin lotes              1,20 s
  acks=1, sin lotes              1,91 s
  acks=all, sin lotes            1,71 s
  acks=all, lotes de 20 ms       0,79 s
  idempotente, lotes de 20 ms    0,85 s

¿Llegan todos a un topic recién creado?
  acks=0  : el productor da por enviados 38.552; en el topic hay 38.254
  acks=all: el productor da por enviados 38.552; en el topic hay 38.552
```

Fíjate en la última parte. Con `acks=0`, el productor da por enviados los 38.552 mensajes, pero en el
*topic* hay 298 menos: el *topic* recién creado aún no estaba listo del todo, el *broker* rechazó
algunas escrituras y cerró la conexión, y como nadie esperaba respuesta, nadie lo supo. En cuatro
pruebas se perdieron entre 298 y 1.078 mensajes. Con `acks=all`, el productor reintentó lo rechazado y
llegaron todos.

Los tiempos varían de una ejecución a otra, y con un solo *broker* la diferencia entre `acks=1` y
`acks=all` es pequeña, porque no hay réplicas que esperar. En un clúster real, `acks=all` añade la
espera de la copia más lenta: unos milisegundos más por lote.

### Los lotes: `linger.ms`

Enviar cada mensaje por separado es caro: cada envío es un viaje por la red con su respuesta. El
productor junta en un lote los mensajes que van a la misma partición. Con `linger.ms`, le dices cuánto
puede esperar a que se llene el lote antes de enviarlo. Con 20 ms, el día entero se envía en 0,79 s en
lugar de 1,71 s: el doble de rápido, a cambio de hasta 20 ms más de latencia por mensaje. Los lotes,
además, se comprimen mejor si activas la compresión (`compression.type`).

### El productor idempotente

Hay un caso que `acks=all` no resuelve. El productor envía un lote, el *broker* lo guarda, pero la
respuesta se pierde por la red. El productor, sin respuesta, reintenta, y el lote queda escrito dos
veces. Con `enable.idempotence=True`, el productor numera sus lotes, y el *broker* descarta los que ya
tiene. Así un reintento no duplica nada ni cambia el orden. Cuesta poco, como muestra la medida (0,85 s
frente a 0,79 s), y por eso el cliente de Java de Kafka lo activa por defecto. En el cliente de Python
que usa el curso hay que pedirlo. Ojo: evita los duplicados que causa el productor al reintentar, no
los que cause tu programa al enviar dos veces el mismo evento. De esos se ocupa la lección 08.

## Ejemplos

### En el proyecto conductor

El productor de partidas del módulo (`codigo/comun/flujo.py`) usa la clave `grupo_id`, para que las
rachas de cada grupo se calculen en orden, y lotes de 20 ms. Con la velocidad 0 envía el día entero en
menos de un segundo; con 240, a lo largo de unos cuatro minutos, como lo haría un juego en marcha.

### En el mundo real

Un sistema de pagos produce cada operación con la clave del número de tarjeta, `acks=all` y el productor
idempotente: no puede perder un pago ni duplicarlo, y el sistema de fraude necesita ver las operaciones
de cada tarjeta en orden. Un sistema que envía las métricas de miles de servidores cada segundo, en
cambio, usa lotes más grandes y a veces `acks=1`: perder una medida de un segundo no importa, y el
volumen sí.

### Contraejemplo o caso límite

Un equipo tiene productores en Java y en Python que escriben en el mismo *topic* con la misma clave, y
descubre que los eventos de un cliente caen en particiones distintas según quién los escriba. No es un
fallo de Kafka: cada cliente usa su propia función para calcular la partición a partir de la clave, y no
coinciden por defecto. Si mezclas lenguajes, configura en todos la misma (en el cliente de Python,
`partitioner=murmur2_random`, que es la del de Java).

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa una clave cuando necesites los eventos de algo (un grupo, un cliente) en orden y juntos.
- Usa `acks=all` y el productor idempotente para todo lo que no se pueda perder ni duplicar.
- Usa lotes de unos milisegundos (`linger.ms`) cuando el volumen sea alto: multiplican el caudal.

**Cuándo no:**

- No uses una clave con pocos valores muy desiguales: crea particiones calientes.
- No uses `acks=0` salvo para datos que no importa perder; el productor ni siquiera sabrá que se perdieron.
- No subas `linger.ms` si cada mensaje tiene que llegar en el acto: cada milisegundo de espera se suma a
  la latencia.

## Resumen

- Un productor serializa cada evento en bytes y lo envía a un *topic*, en segundo plano.
- La clave elige la partición: con clave, cada grupo en una partición y en orden; sin clave, repartido.
- `acks` decide cuántas copias hacen falta para darlo por escrito: con `acks=0` se pierden mensajes sin
  aviso.
- Los lotes (`linger.ms`) multiplican la velocidad a cambio de unos milisegundos de espera.
- El productor idempotente evita que un reintento duplique mensajes.

## Siguiente lección

[Consumidores y grupos de consumidores](06-consumidores-y-grupos-de-consumidores.md)
