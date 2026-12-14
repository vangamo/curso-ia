---
id: 03-03-13
titulo: "Repaso: Streaming con Kafka"
parte: 03
modulo: 03
nivel: intermedio
tipo: practica
esencial: pendiente
prerrequisitos: [03-03-01, 03-03-02, 03-03-03, 03-03-04, 03-03-05, 03-03-06, 03-03-07, 03-03-08, 03-03-09, 03-03-10, 03-03-11, 03-03-12]
volatilidad: estable
revisado: 2026-12
---

# Repaso: Streaming con Kafka

## Qué vas a repasar

- [Lotes y flujos](01-lotes-y-flujos.md): lote, microlote y flujo, y la latencia que necesita la
  decisión.
- [Eventos y el registro de solo anexado](02-eventos-y-el-registro-de-solo-anexado.md): eventos,
  *offsets*, y la diferencia entre una cola y un registro.
- [La arquitectura de Kafka](03-la-arquitectura-de-kafka.md): *brokers*, *topics*, particiones, claves,
  réplicas, KRaft y retención.
- [Kafka en tu equipo](04-kafka-en-tu-equipo.md): el contenedor, la consola y el cliente de Python.
- [Productores](05-productores.md): la clave, las confirmaciones, los lotes y la idempotencia.
- [Consumidores y grupos de consumidores](06-consumidores-y-grupos-de-consumidores.md): confirmar,
  repartir particiones, reequilibrios y retraso.
- [El tiempo, las ventanas y el estado](07-el-tiempo-las-ventanas-y-el-estado.md): tiempo de evento,
  ventanas y marca de agua.
- [Entregas repetidas y desorden](08-entregas-repetidas-y-desorden.md): las tres garantías, quitar
  repetidos y escribir de forma idempotente.
- [Spark Structured Streaming](09-spark-structured-streaming.md): el flujo como una tabla que crece.
- [Las plataformas de streaming hoy](10-las-plataformas-de-streaming-hoy.md): mensajería, motores,
  servicios gestionados y RabbitMQ.
- [El streaming en los sistemas de IA](11-el-streaming-en-los-sistemas-de-ia.md): características en
  vivo y cuándo compensa un flujo.
- [Características y alertas en tiempo real](12-caracteristicas-y-alertas-en-tiempo-real.md): la
  práctica completa, comprobada contra un lote.

## La idea clave

Un flujo procesa los eventos según llegan, en lugar de esperar a tenerlos todos. Kafka los guarda en un
registro partido en particiones, del que cada grupo de consumidores lee a su ritmo. Lo difícil no es
leer, sino que el resultado sea correcto: por tiempo de evento, con una marca de agua que decide cuándo
cerrar, sin contar dos veces lo repetido. Y antes de nada, preguntarse si la decisión necesita de verdad
datos de hace segundos.

## Pruébalo

Responde a estas preguntas sin mirar las lecciones. Después comprueba tus respuestas en la sección
[Soluciones](#soluciones), al final de esta lección.

1. Una tienda quiere dos cosas: un informe de ventas cada mañana y bloquear una tarjeta si hace cinco
   compras en un minuto en países distintos. ¿Cuál necesita un flujo, y por qué la otra no?
2. Cada pedido debe generar un correo, que envían varios *workers*. Además, el equipo de datos quiere
   poder releer los pedidos del último mes. ¿Una cola, un registro o los dos?
3. Un *topic* tiene 3 particiones y la clave es el cliente. Arrancas 5 consumidores en el mismo grupo.
   ¿Cuántos trabajan? ¿Llegan en orden los eventos de cada cliente?
4. En Git Bash, `docker compose exec kafka /opt/kafka/bin/kafka-topics.sh ...` falla con `no such file
   or directory`, aunque el fichero existe. ¿Qué pasa?
5. Un productor envía sin clave los eventos de las partidas. El consumidor de características calcula
   rachas raras. ¿Por qué?
6. En la lección 05, con `acks=0`, el productor dio por enviados 38.552 mensajes y en el *topic* había
   38.254. ¿Por qué no avisó nadie?
7. El retraso de un grupo de consumidores crece sin parar. El *topic* tiene 6 particiones y el grupo, 6
   consumidores. ¿Qué harías?
8. El consumidor que cuenta partidas por hora estuvo caído de 14:00 a 16:00. ¿Qué verás si cuentas por
   tiempo de proceso? ¿Y por tiempo de evento?
9. Con 10 minutos de margen, llega un evento con una hora de retraso. ¿Qué le pasa? ¿Qué opciones hay?
10. En la lección 08, el deduplicador con memoria acotada dejó escapar 283 encuentros, y la tabla de
    SQLite no. ¿Por qué?
11. Escribes en Spark `eventos.where(inicio_partida).withWatermark("ts", "10 minutes")` y la ventana de
    las 20:00 no sale nunca. ¿Qué ha pasado?
12. Tu empresa está en Azure y quiere Kafka sin operar servidores, y poder cambiar de nube algún día sin
    reescribir los programas. ¿Qué mirarías en la lección 10?
13. Con un lote cada hora cambia el 19,4 % de las decisiones del recomendador. ¿En qué caso te quedarías
    con el lote?
14. En la práctica 12, el basilisco seguía desequilibrado a las 22:00 y no saltó la alerta. ¿Es un
    fallo?

### Reto

Añade a la práctica 12 un tercer consumidor, `guarda_alertas.py`, que:

- lea el *topic* `alertas` con su propio grupo de consumidores;
- guarde cada alerta en una tabla de SQLite con la clave primaria `(criatura_id, hora)`, de forma
  idempotente;
- confirme el *offset* después de guardar.

Ejecútalo dos veces, la segunda con otro nombre de grupo para que relea todo, y comprueba que la tabla
sigue teniendo cuatro alertas. Añade una prueba que lo haga con un *topic* propio y dos alertas.

## Resumen

- El flujo compensa cuando la decisión necesita datos de hace segundos; si no, un lote es más sencillo.
- Kafka es un registro partido en particiones: la clave decide la partición y el orden.
- Cada grupo de consumidores lee todo con su propia posición; dentro del grupo, cada partición tiene un
  solo dueño.
- Por tiempo de evento y con marca de agua, el resultado no depende de cuándo llegan los eventos.
- Al menos una vez y un destino idempotente dan el efecto de exactamente una vez.
- Spark hace lo mismo con DataFrames, guardando el estado en sus puntos de control.
- Un flujo bien hecho coincide con un lote sobre los mismos eventos.

## Siguiente lección

[Módulo 4. Cloud para IA](../04-cloud-para-ia/README.md)

## Soluciones

1. El bloqueo necesita un flujo: la decisión se toma en segundos y depende de las compras del último
   minuto. El informe se lee una vez al día: un lote nocturno da lo mismo con mucho menos trabajo de
   operación.

2. Los dos, o un registro que haga de cola. Repartir los correos entre *workers*, con reintentos, es
   trabajo de una cola. Releer el último mes es trabajo de un registro. Con Kafka se puede hacer todo:
   un grupo de consumidores para los correos (o un *share group*, desde Kafka 4.2) y la retención de un
   mes para el equipo de datos.

3. Trabajan 3: cada partición tiene un solo consumidor en el grupo, y los otros 2 esperan por si alguno
   se va. Sí llegan en orden: la clave lleva todos los eventos de un cliente a la misma partición, y
   esa partición la lee un solo consumidor.

4. Git Bash convierte las rutas que empiezan por `/` en rutas de Windows antes de pasárselas a Docker.
   Se arregla con `export MSYS_NO_PATHCONV=1`, o usando PowerShell.

5. Sin clave, los eventos de un grupo se reparten en varias particiones, y el consumidor los recibe
   mezclados en un orden que no es el del juego. Si además hay varios consumidores, cada uno ve solo
   una parte del grupo. Con la clave `grupo_id`, cada grupo va a una partición, en orden.

6. Porque con `acks=0` el productor no espera respuesta: da cada mensaje por escrito al enviarlo. El
   *topic* recién creado rechazó algunas escrituras y nadie se enteró. Con `acks=all`, el productor
   habría reintentado.

7. Más consumidores no ayudan: no hay particiones para ellos. Hay que hacer más rápido el
   procesamiento (lotes, menos trabajo por evento, escrituras agrupadas), o aumentar las particiones
   del *topic*, sabiendo que las claves nuevas cambian de partición y el orden por clave se rompe en
   la transición.

8. Por tiempo de proceso, las 14:00 y las 15:00 a cero, y las 16:00 con tres horas de partidas, como en
   la lección 07. Por tiempo de evento, cada partida cuenta en su hora, como si no hubiera pasado nada.

9. Su ventana ya se cerró: es tardío y se descarta. Se puede apartar en otro *topic* para medir cuántos
   hay, ampliar el margen si son muchos, o corregir después con un lote que sustituya el resultado del
   flujo.

10. El deduplicador olvida los identificadores de más de 10 minutos de juego atrás, y las relecturas
    tras la caída eran más viejas. La tabla no recuerda nada: cada encuentro tiene su `evento_id` como
    clave, y escribirlo dos veces lo deja igual. No depende de cuánto tarden en llegar los repetidos.

11. El optimizador movió el filtro por delante de la marca de agua: la marca de agua solo vio los
    inicios de partida, el último a las 20:59, y nunca pasó de las 21:00 más el margen. Hay que dejar
    que vea todos los eventos: contar con una suma condicional y filtrar después de agrupar.

12. Los servicios que hablan el protocolo de Kafka. En Azure, Event Hubs desde el nivel Standard, o un
    Kafka gestionado como Confluent Cloud o Aiven, que también funcionan en otras nubes. Evitaría los
    que tienen API propia, como Kinesis o Pub/Sub, porque cambiar de nube obligaría a reescribir.

13. Si una decisión equivocada cuesta poco (una criatura algo más fácil o más difícil de lo ideal) y
    mantener el flujo cuesta más que ese error. O, como punto intermedio, un lote cada 15 minutos,
    con el que cambia el 7,4 %.

14. No: con 46 encuentros, la `z` se quedó en -3,6, y el umbral pide -4. Con tan pocos datos, esa
    diferencia puede ser azar. Es el precio de un umbral exigente: menos falsas alarmas, a cambio de
    callar cuando hay pocos datos. La alerta ya había saltado cuatro horas seguidas.

**Reto.** El núcleo del consumidor:

```python
table = sqlite3.connect(path)
table.execute("CREATE TABLE IF NOT EXISTS alertas (criatura_id TEXT, hora TEXT, z REAL, "
              "PRIMARY KEY (criatura_id, hora))")
consumer = Consumer(config(**{"group.id": group, "auto.offset.reset": "earliest",
                              "enable.auto.commit": False}))
consumer.subscribe(["alertas"])
while (message := consumer.poll(5.0)) is not None:  # 5 s sin alertas: ha terminado
    if message.error():
        continue
    alert = json.loads(message.value())
    table.execute("INSERT OR REPLACE INTO alertas VALUES (?, ?, ?)",
                  [alert["criatura_id"], alert["hora"], alert["z"]])
    table.commit()
    consumer.commit(message, asynchronous=False)  # después de guardar: al menos una vez
consumer.close()
```

La segunda ejecución, con otro grupo, relee las cuatro alertas y las escribe otra vez: la clave
primaria hace que la tabla siga con cuatro filas. La prueba crea un *topic* con `recreate_topic`,
publica dos alertas (una repetida), ejecuta la función con una base de datos en `tmp_path` y comprueba
que hay dos filas. Se marca con `@pytest.mark.servicio`, porque necesita Kafka.
