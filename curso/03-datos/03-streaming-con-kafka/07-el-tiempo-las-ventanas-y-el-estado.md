---
id: 03-03-07
titulo: "El tiempo, las ventanas y el estado"
parte: 03
modulo: 03
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-03-06]
volatilidad: estable
revisado: 2026-12
---

# El tiempo, las ventanas y el estado

## Qué vas a aprender

- Por qué en un flujo hay dos horas, la del evento y la de proceso, y cuál usar.
- Qué son las ventanas fijas y deslizantes, y qué estado necesita un programa para calcularlas.
- Cómo decide la marca de agua cuándo una ventana está completa, programándolo a mano en Python.

## La idea clave

En un lote, "las partidas de las 18:00" son las filas con esa hora. En un flujo, los eventos llegan
desordenados y con retraso, así que hay que decidir cuánto esperar antes de dar una hora por cerrada.
Se cuenta por [tiempo de evento](../../glosario.md#t), la hora que dice cada evento, en
[ventanas](../../glosario.md#v), y la [marca de agua](../../glosario.md#m) dice hasta dónde se puede
dar el flujo por completo: la hora más alta vista menos un margen.

## Explicación

### Dos horas para cada evento

Cada evento de partida trae su hora, el campo `ts`: el momento en que ocurrió en el juego. Es su
**tiempo de evento**. Pero el programa que lo procesa lo recibe un poco después: un segundo, si todo va
bien; diez minutos, si un móvil se quedó sin cobertura; una hora, si el consumidor estuvo caído. La
hora a la que el programa lo procesa es el [tiempo de proceso](../../glosario.md#t).

Si cuentas "partidas por hora" con el tiempo de proceso, el resultado depende de cuándo llegaron los
eventos, no de cuándo se jugó. Si el consumidor se para diez minutos, esas partidas se cuentan en la
hora en que se puso al día. Si vuelves a procesar el mismo día mañana, sale otra cosa. Con el tiempo de
evento, el resultado depende solo de los datos: es el mismo hoy, mañana y en un lote. Casi siempre es
lo que quieres.

### Ventanas

Un flujo no termina, así que "contar las partidas" no tiene sentido sin decir de qué periodo. Para eso
se corta el tiempo en ventanas:

- **Ventanas fijas** (*tumbling*): trozos del mismo tamaño, sin solaparse. "Las partidas de cada hora":
  de 9:00 a 10:00, de 10:00 a 11:00... Cada evento cae en una sola.
- **Ventanas deslizantes** (*sliding*): del mismo tamaño, pero que empiezan cada poco tiempo y se
  solapan. "Las partidas de la última hora, cada 15 minutos": de 9:00 a 10:00, de 9:15 a 10:15...
  Cada evento cae en varias. Sirven para medias móviles.
- **Ventanas de sesión:** se abren con el primer evento de una clave y se cierran tras un rato sin
  eventos de ella. "Cada sesión de juego de un grupo", aunque dure veinte minutos o tres horas.

### El estado

Para contar las partidas de las 18:00 mientras llegan, el programa tiene que recordar cuántas lleva. Eso
es el **estado**: lo que un programa de flujo guarda entre un evento y el siguiente. En un lote no hace
falta pensarlo, porque todos los datos están delante; en un flujo es lo más delicado. Ocupa memoria
mientras la ventana sigue abierta, tiene que sobrevivir a un reinicio (la lección 09 verás cómo lo hace
Spark), y hay que olvidarlo cuando ya no sirve, o crecerá sin fin.

### La marca de agua: cuándo cerrar una ventana

¿Cuándo está completa la ventana de las 9:00? No basta con que llegue un evento de las 10:00: puede
quedar alguno de las 9:58 en camino. Esperar para siempre tampoco sirve: el resultado no saldría nunca,
y el estado no se podría olvidar. La solución es la marca de agua:

> marca de agua = hora más alta vista − margen

Si has visto eventos hasta las 10:12 y el margen es de 10 minutos, la marca de agua está en las 10:02:
das por hecho que ya no llegará nada anterior a esa hora. Una ventana se cierra cuando la marca de agua
pasa su final: la de las 9:00 se cierra cuando la marca de agua llega a las 10:00, es decir, al ver un
evento de las 10:10. Entonces se publica su resultado y se olvida su estado. Un evento que llegue
después para esa ventana llega **tarde** y se descarta.

```mermaid
flowchart LR
    A["Llega uno de las 10:05<br/>marca de agua 9:55"] --> B["Llega uno de las 9:58<br/>desordenado: cuenta en la ventana de las 9:00"]
    B --> C["Llega uno de las 10:12<br/>marca de agua 10:02:<br/>se cierra la de las 9:00"]
    C --> D["Llega uno de las 9:59<br/>su ventana ya está cerrada:<br/>tardío, se descarta"]
```

El margen es un compromiso: más margen, menos eventos descartados, pero cada resultado sale más tarde y
el estado ocupa más. El productor del módulo desordena hasta 5 minutos, así que el margen de 10 minutos
del curso no descarta nada.

Un detalle que importa con Kafka: la marca de agua se lleva **por partición**, y la del flujo es la de
la partición más atrasada. Si un consumidor se pone al día de un atraso, Kafka le entrega una partición
entera antes que otra; con una sola marca de agua para todas, al leer la primera creería que ya son las
23:00, y descartaría como tardíos todos los eventos de las demás. En el equipo de referencia, con una
marca de agua global, un consumidor que leía el día entero de golpe descartaba 32.038 de 38.552
eventos.

### A mano, en Python

El programa de la lección,
[`ventanas.py`](../../../codigo/03-datos/03-streaming-con-kafka/07-el-tiempo-las-ventanas-y-el-estado/ventanas.py),
cuenta las partidas que empiezan en cada hora con una clase de unas 40 líneas, `TumblingWindows`. Su
estado son los recuentos de las ventanas abiertas y la hora más alta de cada partición. Lo esencial:

```python
def add(self, event: dict, partition: int = 0) -> list[tuple[int, int]]:
    minute = minute_of(event)
    start = minute // self.size * self.size          # inicio de su ventana
    if start < self.closed_until:                    # su ventana ya se cerró: tardío
        self.late += 1
        return []
    if event["tipo_evento"] == "inicio_partida":
        self.open[start] += 1
    self.max_by_partition[partition] = max(self.max_by_partition.get(partition, minute), minute)
    # Se cierran las ventanas cuyo final ha pasado la marca de agua
    return self._close(lambda window_start: window_start + self.size <= self.watermark)
```

El programa envía el día a velocidad 720 (un minuto real son doce horas de juego) mientras lo lee, y a
las 17:00 de juego para el consumidor 10 segundos, como si se hubiera caído. Cuenta a la vez por tiempo
de evento y por tiempo de proceso. Desde `codigo/`:

```bash
uv run python 03-datos/03-streaming-con-kafka/07-el-tiempo-las-ventanas-y-el-estado/ventanas.py
```

```text
  ventana de las 15:00 cerrada con la marca de agua en las 16:00: 616 partidas
  ... el consumidor se para 10 segundos ...
  ventana de las 16:00 cerrada con la marca de agua en las 17:00: 647 partidas
  ventana de las 17:00 cerrada con la marca de agua en las 18:00: 736 partidas

Partidas que empiezan en cada hora:
  hora   verdad   tiempo de evento   tiempo de proceso
  09:00      30                 31                  34
  ...
  15:00     610                616                 614
  16:00     642                647                 673
  17:00     729                736                   0
  18:00     668                677                   0
  19:00     551                555               2.073
  20:00   1.172              1.191                 973

Por tiempo de evento sobran 57 partidas: las repetidas, que arregla la lección 08.
Eventos descartados por llegar tarde: 0
```

Por tiempo de proceso, las 17:00 y las 18:00 se quedan a cero, porque el consumidor estaba parado, y
las 19:00 se llevan 2.073 partidas, las que se acumularon en Kafka y llegaron de golpe al volver. Por
tiempo de evento, la pausa no se nota: cada partida cuenta en su hora. Si lo ejecutas otra vez, la
columna de tiempo de proceso cambiará; la de tiempo de evento, no.

La columna de tiempo de evento aún no coincide con la verdad: tiene 57 partidas de más, las que el
productor envió dos veces. Quitarlas es el tema de la lección siguiente.

## Ejemplos

### En el proyecto conductor

La alerta de equilibrio de la práctica 12 calcula, para cada criatura, la tasa de victorias de los
grupos en ventanas fijas de una hora de juego, por tiempo de evento y con 10 minutos de margen. La
ventana de las 18:00 se cierra cuando la marca de agua llega a las 19:00, y solo entonces se compara con
la tasa habitual.

### En el mundo real

Una fábrica mide la vibración de cada máquina cada segundo, y los sensores de una nave envían por una
red que a veces se retrasa un par de minutos. El sistema de mantenimiento calcula la vibración media de
cada máquina en ventanas deslizantes de 5 minutos, cada minuto, por tiempo de evento y con un margen de
3 minutos. Así una lectura retrasada cuenta en su minuto, y no dispara una falsa alarma en otro.

### Contraejemplo o caso límite

Un equipo cuenta los pedidos por hora con el tiempo de proceso, porque es más fácil. Una noche, el
consumidor cae a las 2:00 y lo arrancan a las 7:00: el informe dice que entre las 2:00 y las 7:00 no
hubo pedidos, y que a las 7:00 hubo cinco horas de pedidos de golpe. Quien lo lee al día siguiente
saca conclusiones falsas.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa el tiempo de evento para cualquier cálculo que deba dar lo mismo si se repite o se procesa tarde.
- Elige un margen algo mayor que el desorden habitual de tus datos, y mide cuántos eventos descartas.
- Lleva la marca de agua por partición cuando leas de un *topic* con varias.

**Cuándo no:**

- No uses el tiempo de proceso salvo para medir el propio sistema (cuánto tarda en procesar).
- No pongas un margen enorme "por si acaso": retrasa cada resultado y multiplica el estado.
- No guardes el estado de las ventanas cerradas: olvídalo al publicarlas.

## Resumen

- Cada evento tiene un tiempo de evento, cuando ocurrió, y un tiempo de proceso, cuando se procesa.
- Las ventanas cortan el flujo en periodos: fijas, deslizantes o de sesión.
- El estado es lo que el programa recuerda entre eventos; ocupa memoria y hay que olvidarlo a tiempo.
- La marca de agua, la hora más alta vista menos un margen, decide cuándo se cierra una ventana; lo que
  llega después se descarta.
- Por tiempo de evento, el resultado no depende de cuándo llegaron los eventos.

## Siguiente lección

[Entregas repetidas y desorden](08-entregas-repetidas-y-desorden.md)
