---
id: 03-03-06
titulo: "Consumidores y grupos de consumidores"
parte: 03
modulo: 03
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-03-03, 03-03-05]
volatilidad: estable
revisado: 2026-12
---

# Consumidores y grupos de consumidores

## Qué vas a aprender

- Cómo lee un consumidor un *topic* y cómo recuerda por dónde va: el *offset* confirmado.
- Cómo se reparten las particiones los consumidores de un mismo grupo, y qué pasa cuando uno llega o se va.
- Qué es el retraso de un grupo y por qué es la cifra que más se vigila en un sistema de *streaming*.

## La idea clave

Un consumidor pide mensajes en bucle y, de vez en cuando, **confirma** a Kafka
el *offset* por el que va. Los consumidores con el mismo nombre de grupo forman un
grupo de consumidores y se reparten las particiones: cada partición la lee un
solo consumidor del grupo. Cuando uno entra o sale, el grupo se reparte de nuevo, en un
[reequilibrio](../../glosario.md#r). Lo que al grupo le falta por leer es su
[retraso](../../glosario.md#r) (*lag*).

## Explicación

### El bucle del consumidor

Un consumidor no recibe mensajes: los pide. Su programa es un bucle:

```python
consumer = Consumer(config(**{"group.id": "recomendador", "auto.offset.reset": "earliest",
                              "enable.auto.commit": False}))
consumer.subscribe(["partidas"])
while True:
    message = consumer.poll(1.0)        # espera hasta un segundo a que haya algo
    if message is None or message.error():
        continue
    process(message)                     # lo que haga tu programa con el evento
    consumer.commit(asynchronous=False)  # "he procesado hasta aquí"
```

Cada mensaje que devuelve `poll` trae su valor, su clave, su partición y su *offset*. Por dentro, el
cliente pide a los *brokers* lotes de mensajes de sus particiones y los va entregando de uno en uno.

### Recordar por dónde va: confirmar el *offset*

Si el consumidor se para y vuelve a arrancar, ¿por dónde sigue? Por el último *offset* que
**confirmó** (*commit*) en cada partición. Kafka guarda esas confirmaciones de cada grupo en un *topic*
interno, `__consumer_offsets`. Leer no cambia nada en el *topic*; confirmar es lo que mueve la posición
del grupo.

Hay dos formas de confirmar:

- **Automática** (`enable.auto.commit`, la opción por defecto): el cliente confirma cada pocos
  segundos lo que ya te ha entregado. Es cómoda, pero confirma lo entregado, no lo procesado: si tu
  programa cae entre una cosa y otra, puede saltarse mensajes o repetirlos.
- **Manual:** tu programa llama a `commit` cuando ha terminado de procesar. Es lo que hacen los
  programas del módulo. Confirmar cada mensaje es seguro pero lento; lo normal es confirmar cada cierto
  número de mensajes o cada pocos segundos, y aceptar que, si el programa cae, repetirá lo procesado
  desde la última confirmación. La lección 08 trata justo eso.

¿Y si el grupo nunca ha confirmado nada? Lo decide `auto.offset.reset`: `earliest` empieza por el
principio del *topic*, y `latest` (el valor por defecto), solo por los mensajes que lleguen a partir
de ahora.

### Grupos de consumidores

Un grupo es un programa lógico: el recomendador, el informe, la vigilancia del equilibrio. Puede
tener varias copias en marcha, y Kafka les reparte las particiones del *topic*:

```mermaid
flowchart LR
    subgraph T["Topic partidas"]
        direction TB
        P0["Partición 0"]
        P1["Partición 1"]
        P2["Partición 2"]
        P3["Partición 3"]
        P4["Partición 4"]
        P5["Partición 5"]
    end
    subgraph R["Grupo recomendador"]
        C1["Consumidor 1"]
        C2["Consumidor 2"]
        C3["Consumidor 3"]
    end
    subgraph I["Grupo informe"]
        D1["Consumidor único"]
    end
    P0 & P1 --> C1
    P2 & P3 --> C2
    P4 & P5 --> C3
    P0 & P1 & P2 & P3 & P4 & P5 -.-> D1
```

Las reglas son dos:

- **Dentro de un grupo, cada partición la lee un solo consumidor.** Así cada evento se procesa una vez
  en el grupo, y los eventos de cada partición, en orden. Un consumidor puede tener varias particiones.
- **Cada grupo lee todos los mensajes**, con sus propias posiciones. El recomendador y el informe no se
  estorban: es el registro de la lección 02.

De ahí sale el límite del paralelismo: un grupo no puede tener más consumidores trabajando que
particiones tiene el *topic*. Con 6 particiones, un séptimo consumidor se quedaría parado, esperando a
que otro se vaya. Por eso el número de particiones se elige pensando en cuántos consumidores harán
falta el día de más tráfico.

### El reequilibrio

Cuando un consumidor entra en el grupo o sale de él, el grupo se reparte de nuevo las particiones:
es el reequilibrio. El programa de la lección lo muestra. Arranca tres consumidores del mismo grupo,
de uno en uno, que leen el *topic* `partidas` despacio, a 200 mensajes por segundo cada uno, y a los
nueve segundos para el tercero. Antes, envía el día al *topic* con `uv run python -m comun.flujo
--velocidad 0`. Desde `codigo/`:

```bash
uv run python 03-datos/03-streaming-con-kafka/06-consumidores-y-grupos-de-consumidores/grupo.py
```

```text
[  0,0 s] Grupo grupo-be0703: tres consumidores leen partidas
[  0,1 s] consumidor-1 recibe las particiones [0, 1, 2, 3, 4, 5]
[  3,1 s] consumidor-1 devuelve las particiones [0, 1, 2, 3, 4, 5]
[  3,2 s] consumidor-1 recibe las particiones [2, 3]
[  3,2 s] consumidor-2 recibe las particiones [4, 5]
[  3,2 s] consumidor-3 recibe las particiones [0, 1]
[  9,0 s] consumidor-3 se va
[  9,0 s] consumidor-3 devuelve las particiones [0, 1]
[  9,0 s] consumidor-3 se va del grupo tras procesar 1.022 mensajes
[  9,3 s] consumidor-1 devuelve las particiones [2, 3]
[  9,3 s] consumidor-2 devuelve las particiones [4, 5]
[  9,3 s] consumidor-1 recibe las particiones [0, 1, 2]
[  9,3 s] consumidor-2 recibe las particiones [3, 4, 5]
...
```

El primero recibe las seis particiones. Cuando llegan los otros dos, **todos devuelven todo** y el
grupo se reparte de nuevo, dos particiones para cada uno. Al irse el tercero, lo mismo: todos
devuelven todo y se quedan con tres cada uno. Mientras dura el reparto, nadie lee. Es el protocolo
clásico, el de siempre.

Desde Kafka 4.0 hay un protocolo nuevo (el KIP-848, por la propuesta que lo definió): el reparto lo
decide el *broker*, y solo se mueven las particiones que tienen que cambiar de dueño. Se activa con
`group.protocol=consumer`, y es el que te sugiere el consumidor de consola de la lección 04:

```bash
uv run python 03-datos/03-streaming-con-kafka/06-consumidores-y-grupos-de-consumidores/grupo.py --protocolo consumer
```

```text
[  0,1 s] consumidor-1 recibe las particiones [0, 1, 2, 3, 4, 5]
[  5,1 s] consumidor-1 devuelve las particiones [2, 3, 4, 5]
[  6,1 s] consumidor-2 recibe las particiones [2, 3]
[  7,1 s] consumidor-3 recibe las particiones [4, 5]
[  9,0 s] consumidor-3 devuelve las particiones [4, 5]
[ 10,1 s] consumidor-1 recibe las particiones [5]
[ 11,1 s] consumidor-2 recibe las particiones [4]
```

El consumidor 1 conserva las particiones 0 y 1 todo el tiempo y no deja de leerlas. Solo cambian de
manos las que hacen falta. En un grupo con decenas de consumidores, la diferencia es grande: con el
protocolo clásico, cada despliegue para a todo el grupo varios segundos.

### El retraso

Al terminar, el programa compara, para cada partición, lo que el grupo ha confirmado con el último
*offset* del *topic*:

```text
Retraso por partición (lo que le falta al grupo por leer):
  partición 0: confirmado hasta      0 de  5.614; retraso  5.614
  partición 1: confirmado hasta  1.022 de  6.785; retraso  5.763
  partición 2: confirmado hasta    986 de  6.452; retraso  5.466
  partición 3: confirmado hasta  1.054 de  6.815; retraso  5.761
  partición 4: confirmado hasta    928 de  6.385; retraso  5.457
  partición 5: confirmado hasta  1.609 de  6.501; retraso  4.892
```

Esa diferencia es el retraso del grupo, la cifra que más se vigila en un sistema de *streaming*. Si se
mantiene baja, el grupo va al día. Si crece sin parar, el grupo procesa más despacio de lo que llegan
los eventos, y cada vez decide con datos más viejos: hay que añadir consumidores, si hay particiones
para ellos, o hacer más rápido el procesamiento. El retraso se puede medir en mensajes o, más útil, en
tiempo: cuántos segundos de eventos le faltan.

Un detalle de esta salida: la partición 0 tiene el retraso entero. Pasó por dos consumidores, pero
ninguno llegó a leer de ella: el cliente pide lotes grandes de cada partición, y a 200 mensajes por
segundo no les dio tiempo de terminar con las otras. Las herramientas que miden el retraso solo lo ven en
las particiones donde el grupo ha confirmado algo, así que un grupo nuevo puede parecer al día sin
estarlo.

## Ejemplos

### En el proyecto conductor

En la práctica de la lección 12, el consumidor de características forma su propio grupo. Lee las 6
particiones de `partidas` y mantiene el estado de cada grupo de jugadores. Como cada grupo de jugadores
está en una sola partición, si un día hiciera falta repartir el trabajo entre seis copias del
programa, cada una tendría sus grupos completos y en orden.

### En el mundo real

Un servicio de reparto tiene un grupo de consumidores que calcula el tiempo estimado de cada pedido. Los
viernes por la noche el retraso del grupo empieza a crecer; una alarma lo detecta y el sistema arranca
más copias del consumidor, hasta tantas como particiones tiene el *topic*. El lunes, con menos
tráfico, se quitan.

### Contraejemplo o caso límite

Un equipo confirma los *offsets* antes de procesar cada mensaje, "para no repetir nada". Cuando el
programa falla a mitad de un mensaje, al reiniciar sigue por el siguiente: ese mensaje no se procesa
nunca. Confirmar antes de procesar convierte un fallo en una pérdida silenciosa.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Confirma los *offsets* después de procesar, y cada cierto número de mensajes, no en cada uno.
- Usa varias copias en un grupo cuando un consumidor no da abasto, hasta tantas como particiones.
- Prueba el protocolo `consumer` en grupos grandes o que se despliegan a menudo.

**Cuándo no:**

- No pongas más consumidores en un grupo que particiones tiene el *topic*: sobran.
- No confíes en la confirmación automática si perder o repetir un mensaje te importa.
- No des por bueno un retraso de cero sin comprobar en qué particiones ha confirmado el grupo.

## Resumen

- Un consumidor pide mensajes en bucle y confirma el *offset* por el que va en cada partición.
- Dentro de un grupo, cada partición la lee un solo consumidor; cada grupo lee todos los mensajes.
- Al entrar o salir un consumidor, el grupo se reequilibra; con el protocolo nuevo, solo se mueve lo
  necesario.
- El retraso es lo que al grupo le falta por leer: si crece sin parar, el grupo no da abasto.

## Siguiente lección

[El tiempo, las ventanas y el estado](07-el-tiempo-las-ventanas-y-el-estado.md)
