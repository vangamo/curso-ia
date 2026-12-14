---
id: 03-03-12
titulo: "Características y alertas en tiempo real"
parte: 03
modulo: 03
nivel: intermedio
tipo: practica
esencial: pendiente
prerrequisitos: [03-03-04, 03-03-08, 03-03-09, 03-03-11]
volatilidad: estable
revisado: 2026-12
---

# Características y alertas en tiempo real

## Qué vas a aprender

- A mantener al día las características de cada grupo de jugadores con un consumidor en Python, y a
  publicarlas en un *topic* compactado.
- A vigilar el equilibrio de cada criatura con Spark Structured Streaming y a publicar alertas en Kafka.
- A comprobar que el flujo da lo mismo que un lote sobre los mismos eventos.

## La idea clave

Un día de partidas llega a Kafka como si se jugara en directo. Dos programas lo leen a la vez, cada uno
con su grupo de consumidores: uno mantiene las características de cada grupo para el recomendador, y
otro avisa si una criatura se ha desequilibrado. Al final, una comprobación calcula lo mismo por lotes y
lo compara: si el flujo está bien hecho, coinciden.

## Explicación

### Lo que construye

```mermaid
flowchart LR
    P["Productor<br/>comun.flujo"] --> T["partidas<br/>6 particiones"]
    T --> C["Consumidor de características<br/>Python"]
    T --> S["Alertas de equilibrio<br/>Spark"]
    H["historial_grupos.parquet<br/>Módulo 2"] --> S
    C --> F["caracteristicas-grupos<br/>compactado"]
    S --> A["alertas"]
    F & A --> K["comprueba.py"]
```

**El productor** envía el día por defecto al *topic* `partidas`, con la clave `grupo_id`, al ritmo que
le pidas. Con `--parche` simula un cambio de equilibrio mal hecho: desde las 18:00, el 60 % de las
victorias contra el basilisco pasan a ser derrotas. Además envía repetidos y eventos desordenados, como
en las lecciones 07 y 08.

**El consumidor de características**,
[`caracteristicas_en_vivo.py`](../../../codigo/03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real/caracteristicas_en_vivo.py),
lee `partidas` y, con cada evento nuevo, publica las características de su grupo en
`caracteristicas-grupos`, con el grupo como clave:

```json
{"grupo_id": "G000035", "encuentros": 9, "victorias": 1, "derrotas": 7, "huidas": 1,
 "racha_victorias": 0, "racha_derrotas": 3, "encuentros_ultima_hora": 6,
 "ultima_criatura": "nue", "ultima_region": "islas-del-alba", "ultimo_ts": "2026-07-18T21:51:00"}
```

Es el último mensaje del grupo G000035 en el día por defecto, sin parche: lleva tres derrotas seguidas,
así que el recomendador le propondría una criatura fácil.

El cálculo está en `codigo/comun/caracteristicas.py`, el mismo que usará la comprobación por lotes. Usa
lo que has visto en el módulo: quita los repetidos por `evento_id`, ordena los eventos desordenados con
una marca de agua por partición y 10 minutos de margen, y descarta los tardíos. Como el *topic* es
compactado, Kafka acaba guardando solo la última versión de cada grupo: es la tabla de características
en línea de la lección 11, y quien la lea de principio a fin tiene el estado actual de todos los grupos.

**Las alertas de equilibrio**,
[`alertas.py`](../../../codigo/03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real/alertas.py),
son una consulta de Spark Structured Streaming. Cuenta, por criatura y hora de juego, los encuentros y
las victorias, con marca de agua y sin repetidos, como en la lección 09. Después lo compara con la tasa
de victorias habitual de cada criatura, que lee del historial de grupos del Módulo 2:

```python
hourly.join(F.broadcast(rates), "criatura_id")
    .withColumn("z", (F.col("victorias") - n * p) / F.sqrt(n * p * (1 - p)))
    .where(F.col("z") <= ALERT_Z)
```

La `z` dice cuántas desviaciones típicas se aleja la hora de lo habitual: si los grupos ganan como
siempre, está cerca de cero. La alerta salta con `z` de -4 o menos y al menos 30 encuentros en la hora.
El umbral se eligió con los datos: sin el parche, en tres días distintos, la `z` más baja fue -2,83.
Solo mira hacia abajo, porque los grupos mejoran con el tiempo, y en julio de 2026 ganan más que la media
del historial: una alerta hacia arriba saltaría sin que nada fuera mal. Cada alerta se escribe en el
*topic* `alertas` y se muestra en pantalla.

**La comprobación**,
[`comprueba.py`](../../../codigo/03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real/comprueba.py),
lee los dos *topics* hasta el final. Calcula las características por lotes sobre el día "verdadero" (el
que el productor guarda sin repetidos ni desorden) y las compara grupo a grupo con las del flujo.
Comprueba que las alertas solo nombran al basilisco desde las 18:00, y compara los totales con
`referencia.json`.

### Los dos caminos

| | Camino A: todo en tu equipo | Camino B: Kafka en Aiven |
| --- | --- | --- |
| Kafka | El de la lección 04 | El plan gratuito de Aiven, en la nube |
| Qué se ejecuta | Productor, características, alertas y comprobación | Productor, características y comprobación; las alertas no |
| Particiones | 6 | 2, el máximo del plan gratuito |
| Memoria | Kafka y Spark, unos 2,1 GB entre los dos | Ninguna para Kafka |
| Tiempo | Unos 5 minutos de ejecución a velocidad 240 | Unos 8 minutos a velocidad 120 |
| Cuenta | Ninguna | Una cuenta de Aiven, sin tarjeta |

El camino B usa el plan gratuito de Aiven que viste en la
[lección 10](10-las-plataformas-de-streaming-hoy.md). Sus límites (5 *topics*, 2 particiones y 250
KiB/s) dan para el productor y las características a velocidad 120, unos 45 KiB/s de media. Las alertas
se quedan en el camino A: Spark tendría que salir a internet desde el contenedor con los certificados
del servicio, y la práctica no lo necesita para enseñar lo mismo.

### Las pruebas

Con Kafka encendido, desde `codigo/`, las del consumidor de características:

```bash
uv run pytest -m servicio 03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real
```

Y las de las alertas, dentro del contenedor de Spark, desde la carpeta de la lección 04:

```bash
docker compose exec spark python -m pytest -m servicio 03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real
```

Usan *topics* propios, con pocos eventos, y no tocan los de la práctica.

## Ejemplos

### En el proyecto conductor

El *topic* `caracteristicas-grupos` es lo que leerá el recomendador de criaturas de la Parte IV antes de
cada encuentro, y las alertas avisarían al equipo de diseño de que el parche del basilisco salió mal,
horas antes que el informe diario.

### En el mundo real

Un banco tiene la misma forma: un consumidor mantiene, por tarjeta, cuántas compras lleva en la última
hora y en qué países, para el modelo de fraude; y un trabajo de Spark vigila por comercio la tasa de
operaciones rechazadas, comparada con la habitual, para avisar si un comercio empieza a fallar.

### Contraejemplo o caso límite

A las 22:00, el basilisco sigue desequilibrado y la alerta no salta: solo hubo 46 encuentros con él, y
con tan pocos la `z` se queda en -3,6. No hay pruebas suficientes para distinguirlo del azar. Es lo que
pasa con cualquier alerta estadística: un umbral exigente da menos falsas alarmas, a cambio de callar
cuando hay pocos datos.

## Pruébalo

Tiempo estimado: unos 60 minutos, unos 10 de ellos de ejecución. Necesitarás tres terminales.

> **Si trabajas con tu propio mundo...**
> Con tu propio catálogo, el día de partidas es otro y la referencia ya no vale. Elige una criatura de
> tu catálogo con muchos encuentros y pásala con `--criatura <id>` al productor y a `comprueba.py`.
> Cuando las características coincidan y las alertas sean solo de tu criatura, guarda tus totales con
> `comprueba.py --criatura <id> --escribir-referencia`, y lo mismo sin el parche con `--sin-parche`.
> Si tu criatura tiene pocos encuentros por hora, puede que la alerta no salte: con menos de 30, no
> mira.

### Camino A: todo en tu equipo

**1. Arranca Kafka y Spark.** Desde la carpeta de la lección 04, `docker compose up -d` y `docker
compose --profile spark up -d --build`. Cierra las aplicaciones que no uses: Kafka y Spark llegan a
ocupar unos 2,1 GB.

**2. Prepara los *topics*.** Desde `codigo/`, en la terminal 1:

```bash
uv run python 03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real/preparar.py
```

Crea `partidas`, `caracteristicas-grupos` (compactado) y `alertas` vacíos, y borra los puntos de control
de una ejecución anterior. Si algo sale mal en los pasos siguientes, vuelve a empezar desde aquí.

**3. Arranca el consumidor de características**, en la terminal 1:

```bash
uv run python 03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real/caracteristicas_en_vivo.py
```

**4. Arranca las alertas**, en la terminal 2, desde la carpeta de la lección 04:

```bash
docker compose exec spark python 03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real/alertas.py
```

Espera a que diga «Esperando eventos»: Spark tarda unos segundos en arrancar.

**5. Envía el día**, en la terminal 3, desde `codigo/`:

```bash
uv run python -m comun.flujo --parche --escribir-verdad --no-recrear --velocidad 240
```

A velocidad 240, el día de juego dura unos cuatro minutos. Mientras, el consumidor escribe una línea
por cada hora de juego:

```text
Leyendo partidas. Se para tras 60 s sin recibir eventos.
  09:00 de juego: 1 grupos, 1 publicaciones, 0 repetidos, 0 tardíos
  ...
  18:00 de juego: 2.671 grupos, 16.847 publicaciones, 168 repetidos, 0 tardíos
  ...
Hecho: 38.552 eventos leídos (38.160 nuevos, 392 repetidos, 0 tardíos) de 4.412 grupos
```

Y las alertas aparecen cuando la marca de agua cierra cada hora, unos segundos después de que el
productor pase a la siguiente:

```text
ALERTA basilisco, de 18:00 a 19:00: 30 victorias de 168 (18 %), la habitual es 44 %; z = -6,77
ALERTA basilisco, de 19:00 a 20:00: 41 victorias de 151 (27 %), la habitual es 44 %; z = -4,11
ALERTA basilisco, de 20:00 a 21:00: 39 victorias de 178 (22 %), la habitual es 44 %; z = -5,87
ALERTA basilisco, de 21:00 a 22:00: 19 victorias de 145 (13 %), la habitual es 44 %; z = -7,44
```

Los dos programas se paran solos un minuto después de que termine el productor. Si el equipo se
suspende a mitad, vuelve al paso 2: los resultados de una ejecución interrumpida no son fiables.

**6. Comprueba**, desde `codigo/`:

```bash
uv run python 03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real/comprueba.py
```

```text
Características: 4.412 grupos en el topic, 4.412 por lotes
  Coinciden grupo a grupo.
Alertas: 4
  basilisco, 18:00: 30 victorias de 168; z = -6,77
  basilisco, 19:00: 41 victorias de 151; z = -4,11
  basilisco, 20:00: 39 victorias de 178; z = -5,87
  basilisco, 21:00: 19 victorias de 145; z = -7,44
  Solo de basilisco, desde las 18:00.
Coincide con la referencia.
Todo bien.
```

En el equipo de referencia (i7-10510U, 16 GB, Windows 10 con Docker Desktop), el productor tardó 216
segundos y todo, unos 5 minutos. Kafka llegó a 578 MB de memoria y Spark a 1,5 GB.

**7. Sin el parche.** Repite desde el paso 2 sin `--parche` en el productor, y comprueba con
`comprueba.py --sin-parche`. No debe saltar ninguna alerta: es la prueba de que el umbral no da falsas
alarmas en un día normal.

### Camino B: Kafka en Aiven

**1. Crea el servicio** (unos 10 minutos). Crea una cuenta en `console.aiven.io`; no pide tarjeta.
Crea un servicio Apache Kafka con el plan *Free*, en la región más cercana. En *Connection
information*, elige la autenticación con certificado de cliente y descarga los tres ficheros: el
certificado de la autoridad (`ca.pem`), el tuyo (`service.cert`) y tu clave (`service.key`). Guárdalos
fuera del repositorio. Anota el *Service URI*.

**2. Configura el curso.** Añade a `codigo/.env`, que Git ignora:

```text
KAFKA_NUBE_BOOTSTRAP=<Service URI>
KAFKA_NUBE_SECURITY_PROTOCOL=SSL
KAFKA_NUBE_SSL_CA=<carpeta>/ca.pem
KAFKA_NUBE_SSL_CERT=<carpeta>/service.cert
KAFKA_NUBE_SSL_KEY=<carpeta>/service.key
```

Los programas solo usan la nube en la terminal donde actives `KAFKA_USAR_NUBE`: en PowerShell,
`$env:KAFKA_USAR_NUBE = "1"`; en Bash, `export KAFKA_USAR_NUBE=1`. Hazlo en las dos terminales.

**3. Ejecuta**, desde `codigo/`. En la terminal 1, los *topics* con 2 particiones y sin el de alertas, y
después el consumidor:

```bash
uv run python 03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real/preparar.py --particiones 2 --sin-alertas
uv run python 03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real/caracteristicas_en_vivo.py
```

En la terminal 2, el productor a velocidad 120, el día en unos 7 minutos:

```bash
uv run python -m comun.flujo --parche --escribir-verdad --no-recrear --velocidad 120
```

Si el servicio no deja crear `caracteristicas-grupos` compactado, `preparar.py` lo avisa y lo crea
normal: la comprobación sigue valiendo, porque se queda con el último mensaje de cada grupo.

**4. Comprueba**, cuando el consumidor diga «Hecho»:

```bash
uv run python 03-datos/03-streaming-con-kafka/12-caracteristicas-y-alertas-en-tiempo-real/comprueba.py --sin-alertas
```

Debe terminar con «Todo bien». PENDIENTE_B

**5. Al terminar.** Quita la variable (`Remove-Item Env:KAFKA_USAR_NUBE` en PowerShell, `unset
KAFKA_USAR_NUBE` en Bash) para que los programas vuelvan a tu Kafka. El servicio gratuito puede
quedarse: se apaga solo si no se usa. Si quieres borrarlo, en la consola de Aiven, en el servicio,
*Delete service*; y la cuenta, en la configuración de tu usuario.

> **En tu empresa, esto es...**
> La capa en tiempo real de una plataforma de IA: un servicio mantiene las características en línea
> de cada cliente para los modelos, un trabajo de *streaming* vigila las métricas de negocio y avisa
> cuando se salen de lo normal, y un lote nocturno comprueba que el flujo y el historial dicen lo mismo.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Comprueba siempre un flujo contra un lote sobre los mismos eventos: es la forma de saber que está bien.
- Elige el umbral de una alerta con datos de días normales, y anota por qué.
- Publica el estado actual de cada clave en un *topic* compactado cuando otros lo vayan a leer.

**Cuándo no:**

- No des por buena una ejecución interrumpida: el estado puede haber quedado a medias.
- No uses una alerta de dos lados si lo "habitual" está sesgado hacia un lado.
- No lleves a la nube lo que no lo necesita: el camino B deja las alertas en tu equipo.

## Resumen

- Un consumidor en Python mantiene las características de cada grupo y las publica en un *topic*
  compactado, quitando repetidos y ordenando el desorden.
- Spark Structured Streaming vigila el equilibrio por criatura y hora y publica alertas en Kafka.
- La alerta compara cada hora con la tasa habitual del historial, con un umbral elegido con días normales.
- La comprobación por lotes da lo mismo que el flujo, grupo a grupo.
- El camino B lleva el productor y las características al plan gratuito de Aiven.

## Siguiente lección

[Repaso](13-repaso.md)
