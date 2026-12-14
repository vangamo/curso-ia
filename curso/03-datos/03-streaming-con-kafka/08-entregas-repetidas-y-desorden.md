---
id: 03-03-08
titulo: "Entregas repetidas y desorden"
parte: 03
modulo: 03
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-03-06, 03-03-07, 03-01-12]
volatilidad: estable
revisado: 2026-12
---

# Entregas repetidas y desorden

## Qué vas a aprender

- Qué garantías de entrega existen: como mucho una vez, al menos una vez y exactamente una vez.
- Por qué un consumidor que se reinicia procesa dos veces algunos mensajes, y cómo evitar que cuenten doble.
- Qué hacer con los eventos que llegan más tarde que el margen.

## La idea clave

En un sistema distribuido, un mensaje puede perderse o llegar dos veces, y hay que elegir cuál de los
dos riesgos aceptar. Lo habitual es entregar **al menos una vez** y hacer que procesar dos veces no
cambie el resultado: quitando los repetidos por su identificador o, mejor, escribiendo cada resultado
con una operación [idempotente](../../glosario.md#i). Así se consigue el efecto de "exactamente una
vez" sin pedírselo a la red.

## Explicación

### Por qué un mensaje llega dos veces

Hay dos causas, y las dos son normales:

- **El productor reintenta.** Envía un evento, la respuesta se pierde y lo envía otra vez. El productor
  idempotente de la lección 05 evita esto dentro de Kafka, pero no si es tu programa el que reintenta,
  por ejemplo porque el juego reenvía un evento al recuperar la conexión. El productor del módulo imita
  esto: envía 392 eventos del día dos veces.
- **El consumidor se reinicia.** Procesa mensajes, se cae antes de confirmar el *offset* y, al volver,
  sigue desde la última confirmación: repite lo que había procesado después de ella.

### Las tres garantías

Según cuándo confirme el consumidor, el sistema da una de estas
[garantías de entrega](../../glosario.md#g):

- **Como mucho una vez** (*at-most-once*): confirmas antes de procesar. Si te caes a mitad, ese mensaje
  no se procesa nunca. No hay repetidos, pero puede haber pérdidas. Sirve para datos que no importa
  perder, como métricas de cada segundo.
- **Al menos una vez** (*at-least-once*): confirmas después de procesar. Si te caes, repites lo
  procesado desde la última confirmación. No se pierde nada, pero hay repetidos. Es lo habitual.
- **Exactamente una vez** (*exactly-once*): cada mensaje afecta al resultado una vez, ni más ni menos.
  Kafka la ofrece dentro de Kafka, con transacciones: un programa que lee de un *topic* y escribe en
  otro puede confirmar su lectura y su escritura juntas, de modo que o pasan las dos o ninguna. En
  cuanto el resultado sale de Kafka (a una base de datos, a un correo), la garantía depende de ese
  destino.

En la práctica, "exactamente una vez" casi siempre se construye así: **al menos una vez, más un
resultado que no cambia si se procesa dos veces**.

### Tres maneras de contar

El programa de la lección,
[`repetidos.py`](../../../codigo/03-datos/03-streaming-con-kafka/08-entregas-repetidas-y-desorden/repetidos.py),
envía el día a Kafka y lo lee con un consumidor que confirma cada 1.000 mensajes. Tras 15.500 mensajes,
el consumidor se cae sin confirmar los últimos 500; al volver, sigue desde lo confirmado. Después cuenta
los encuentros del día de tres maneras. Desde `codigo/`:

```bash
uv run python 03-datos/03-streaming-con-kafka/08-entregas-repetidas-y-desorden/repetidos.py
```

```text
Encuentros del día: 27.290. El productor envió 392 eventos dos veces.

El consumidor lee 15.500 mensajes y se cae: había confirmado 15.000
Al volver, sigue desde lo confirmado: en total recibe 39.052 mensajes

Encuentros contados:
  1. sumando uno por mensaje:         27.921  (631 de más)
  2. quitando los repetidos:          27.573  (recordando como mucho 793 identificadores)
  3. con una escritura idempotente:   27.290
  la verdad:                          27.290
```

Llegan 39.052 mensajes para 38.160 eventos: los 392 que repitió el productor y los 500 que el consumidor
releyó. Veamos cada manera.

**1. Sumar uno por mensaje.** Es lo que haría un consumidor ingenuo: cada mensaje de encuentro suma
uno. Sale con 631 de más: todo lo repetido cuenta.

**2. Quitar los repetidos por su identificador.** Cada evento tiene su `evento_id`; si ya lo viste, lo
saltas. El problema es la memoria: no puedes recordar para siempre todos los identificadores. Como un
repetido del productor llega, como mucho, unos minutos después, basta con recordar los de los últimos
10 minutos de juego, el mismo margen de la marca de agua. Se recuerdan por partición, porque un evento
repetido lleva la misma clave y llega a la misma partición:

```python
def is_new(self, event: dict, partition: int = 0) -> bool:
    seen = self.seen.setdefault(partition, {})
    if event["evento_id"] in seen:
        return False
    minute = minute_of(event)
    seen[event["evento_id"]] = minute
    if minute > self.max_minute.get(partition, -1):
        self.max_minute[partition] = minute
        # Un repetido llega, como mucho, dentro del margen: lo anterior ya se puede olvidar
        self.seen[partition] = {k: m for k, m in seen.items() if m >= minute - self.margin}
    return True
```

Así nunca recuerda más de 793 identificadores, pero se le escapan 283 encuentros. Son relecturas tras
la caída: el consumidor iba leyendo un atraso, Kafka le daba cada partición en tandas grandes, y lo que
releyó al volver era de más de diez minutos de juego atrás. Ya lo había olvidado. Las repeticiones del
productor sí las quita todas. La lección: la memoria de la deduplicación tiene que cubrir **todas** las
causas de repetición, y la del consumidor depende de cada cuánto confirma, no de la hora del juego.

**3. Escribir de forma idempotente.** En lugar de sumar, el programa guarda cada encuentro en una tabla
de SQLite cuya clave primaria es el `evento_id`, con `INSERT OR REPLACE`: si el encuentro ya está, lo
sustituye por sí mismo. Escribirlo dos veces deja la tabla igual. Al final, el recuento de la tabla es
exacto, 27.290, sin memoria acotada ni márgenes. Es la misma idea que viste en
[Pipelines y orquestación](../01-ingenieria-de-datos/12-pipelines-y-orquestacion.md) para reintentar
un paso sin miedo: si el destino es idempotente, repetir no hace daño.

La tabla usa SQLite, y no DuckDB, porque aquí se escribe fila a fila: SQLite guarda el día en menos de
un segundo, y DuckDB, pensado para leer y agregar mucho de una vez, tardaba unos 100.

### El desorden y los eventos tardíos

El otro problema de la entrega es el orden. Dentro de una partición, Kafka respeta el orden en que se
escribió; pero los eventos pueden escribirse desordenados, porque vienen de muchos móviles con redes
distintas. El productor del módulo desordena un 5 % de los eventos hasta 5 minutos. Para eso está la
marca de agua de la lección 07: con 10 minutos de margen, esos eventos se ordenan antes de cerrar nada.

¿Y los que llegan más tarde que el margen? El productor puede enviar algunos con una hora de retraso
(`--muy-tardios`). Con 20 encuentros así, el calculador de características de la práctica los marca
como tardíos y no los cuenta: 27.270 encuentros en lugar de 27.290, y 20 grupos con datos
incompletos. Hay tres salidas, y se elige según lo que cueste el error:

- **Descartarlos**, como hace Spark por defecto. Lo razonable si son pocos y el resultado es
  aproximado de todas formas.
- **Apartarlos** en otro *topic* para revisarlos, y medir cuántos hay. Si crecen, el margen es corto.
- **Corregir después con un lote.** El flujo da el resultado rápido; un lote nocturno, con todos los
  eventos ya llegados, da el exacto y sustituye al del flujo. Es lo que se ha llamado arquitectura
  *lambda*, y es más común de lo que parece.

## Ejemplos

### En el proyecto conductor

En la práctica 12, el consumidor de características reconoce los repetidos por su `evento_id`, y
publica las características de cada grupo con el grupo como clave en un *topic* compactado. Si las
publica dos veces, el *topic* se queda con la última, igual que la tabla de SQLite: es una escritura
idempotente. Por eso dos ejecuciones a velocidades distintas dan el mismo resultado.

### En el mundo real

Una tienda en línea manda un correo de confirmación por cada pedido. El consumidor que los envía
guarda en una tabla el identificador de cada pedido confirmado, y antes de enviar mira si ya está. Si
se reinicia y relee pedidos, no manda el correo dos veces. Sin esa tabla, algún cliente recibiría dos
confirmaciones cada vez que se reinicia el servicio.

### Contraejemplo o caso límite

Un sistema de puntos de fidelidad suma puntos por cada compra que lee de un *topic*, con un
consumidor que confirma automáticamente cada cinco segundos. Tras una caída, relee unas compras y
suma sus puntos dos veces; otro día, con la confirmación por delante del procesamiento, pierde otras.
Nadie lo nota hasta que un cliente reclama. Sumar no es idempotente: había que guardar cada compra por
su identificador.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Diseña para "al menos una vez" y haz idempotente el destino: es lo más robusto.
- Deduplica por identificador cuando el destino no pueda ser idempotente, con una memoria que cubra
  todas las causas de repetición.
- Mide cuántos eventos llegan tarde, aunque los descartes.

**Cuándo no:**

- No confíes en que la red o Kafka eviten todos los repetidos: tu programa también reintenta.
- No uses "como mucho una vez" para nada que importe: perderás datos sin aviso.
- No pidas "exactamente una vez" a un destino que no lo admite: haz idempotente la escritura.

## Resumen

- Un mensaje llega dos veces si el productor reintenta o el consumidor relee tras una caída.
- Como mucho una vez pierde datos; al menos una vez los repite; exactamente una vez se construye.
- Quitar repetidos con memoria acotada funciona si la memoria cubre todas las causas de repetición.
- Una escritura idempotente, con el identificador del evento como clave, da el resultado exacto.
- Los eventos más tardíos que el margen se descartan, se apartan o se corrigen con un lote.

## Siguiente lección

[Spark Structured Streaming](09-spark-structured-streaming.md)
