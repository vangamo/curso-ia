---
id: 03-03-11
titulo: "El streaming en los sistemas de IA"
parte: 03
modulo: 03
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-03-07, 03-03-08]
volatilidad: estable
revisado: 2026-12
---

# El streaming en los sistemas de IA

## Qué vas a aprender

- Para qué usan el *streaming* los sistemas de IA: características en vivo, inferencia sobre eventos,
  vigilancia de los datos e índices que se mantienen al día.
- Por qué el *streaming* de datos no es lo mismo que el *streaming* de las respuestas de un LLM.
- Cómo decidir entre un flujo, un lote frecuente y un lote diario, midiendo cuánto cambian las
  decisiones con datos viejos.

## La idea clave

Un modelo decide con las [características](../../glosario.md#c) (*features*) que recibe: datos ya
calculados sobre lo que se predice, como la racha de derrotas de un grupo. Si se calculan por lotes,
llevan el retraso del lote; si se calculan en flujo, están al día. El *streaming* vale la pena cuando
ese retraso cambia muchas decisiones y cada decisión importa. Si no, un lote es más barato y más
sencillo.

## Explicación

### Cuatro usos del *streaming* en la IA

**1. Características en vivo.** El modelo se entrena con características calculadas por lotes sobre el
historial, pero en producción las necesita en el momento de decidir. Un sistema de fraude no sirve de
nada si sabe cuántas compras hizo la tarjeta hasta ayer: necesita las de los últimos cinco minutos. Lo
habitual es tener dos copias de las características: una **fuera de línea**, en el almacén de datos,
para entrenar; y otra **en línea**, en una base de datos rápida o en un *topic* compactado, que un
consumidor mantiene al día con los eventos. Los productos que gestionan las dos se llaman almacenes de
características (*feature stores*). Lo delicado es que las dos se calculen igual: si el lote y el flujo
dan cosas distintas, el modelo ve en producción datos que no vio al entrenar. En la práctica de la
lección siguiente comprobarás que coinciden.

**2. Inferencia sobre eventos.** El modelo no espera a que alguien le pregunte: se ejecuta con cada
evento que llega. Un consumidor lee los pagos, llama al modelo de fraude y escribe el resultado en otro
*topic*, del que leen quienes bloquean la tarjeta o avisan al cliente. El modelo puede estar dentro del
consumidor o detrás de un servicio, como verás en la
[Parte VII](../../07-produccion-negocio/02-despliegue-e-infraestructura/README.md).

**3. Vigilar los datos y el modelo.** Los mismos eventos sirven para comprobar, en ventanas, que el
mundo no ha cambiado: que la tasa de victorias de una criatura sigue en su sitio, que no llegan valores
raros, que las predicciones del modelo no se han desviado. Es la alerta de equilibrio de la práctica, y
la base de la detección de deriva que verás en
[Observabilidad](../../07-produccion-negocio/03-observabilidad/README.md).

**4. Índices al día.** Un sistema de RAG responde con los documentos de su índice. Si los documentos
cambian a menudo (precios, incidencias, normas), cada cambio puede ser un evento que un consumidor usa
para recalcular su *embedding* y actualizar el índice en segundos, en lugar de reconstruirlo cada
noche. Lo verás en la [Parte VI](../../06-construir-aplicaciones/05-rag-ingesta-y-recuperacion/README.md).

### No confundir: el *streaming* de las respuestas de un LLM

Cuando un chat escribe su respuesta palabra a palabra, también se dice que hace *streaming*. Es otra
cosa: el servidor del modelo envía los *tokens* según los genera, por la misma conexión, para que la
persona no espere a la respuesta entera. Lo viste en
[Cómo funciona una API de LLM](../../02-bases-tecnicas/01-python-para-ia/14-como-funciona-una-api-de-llm.md).
No hay eventos guardados, ni particiones, ni grupos de consumidores: es una respuesta que llega por
trozos. Este módulo trata del *streaming* de datos. Los dos pueden convivir: un asistente que
responde *token* a *token* con características de usuario que un flujo mantiene al día.

### ¿Cuánto importa que las características estén frescas?

Antes de cada encuentro, el recomendador de criaturas que construirás en la
[Parte IV](../../04-fundamentos-ml/03-sistemas-de-recomendacion/README.md) elegirá la dificultad según
las características del grupo. El programa de la lección,
[`frescura.py`](../../../codigo/03-datos/03-streaming-con-kafka/11-el-streaming-en-los-sistemas-de-ia/frescura.py),
lo representa con una regla:

```python
def difficulty(features: dict | None) -> str:
    if features is None:
        return "normal"  # sin datos del grupo, lo que se propone a cualquiera
    if features["racha_derrotas"] >= 2:
        return "fácil"
    if features["racha_victorias"] >= 3:
        return "difícil"
    return "normal"
```

Para cada uno de los 27.290 encuentros del día, compara la decisión tomada con las características al
día con la que se tomaría si se calcularan por lotes, cada hora o cada 15 minutos. No necesita Kafka:
es un cálculo sobre el día. Desde `codigo/`:

```bash
uv run python 03-datos/03-streaming-con-kafka/11-el-streaming-en-los-sistemas-de-ia/frescura.py
```

```text
27.290 encuentros del día por defecto. Con las características al día: difícil 19 %, fácil 17 %, normal 64 %

Si las características se calculan por lotes:
  cada hora: retraso medio 29,6 minutos de juego (máximo 59); cambian 5.291 decisiones (19,4 %), 827 de ellas porque el grupo aún no tenía datos
  cada 15 minutos: retraso medio 7,0 minutos de juego (máximo 14); cambian 2.028 decisiones (7,4 %), 16 de ellas porque el grupo aún no tenía datos
  en flujo: el retraso es lo que tarda el evento en llegar y procesarse; con --latencia lo mides
```

Con un lote cada hora, una de cada cinco decisiones es distinta: el grupo que acaba de perder dos veces
recibe una criatura normal porque el lote aún no lo sabe. Con un lote cada 15 minutos, cambian 7 de cada
100. Con `--latencia`, el programa mide el flujo de verdad en tu equipo, desde que el productor envía un
evento hasta que el consumidor tiene las características del grupo:

```text
Latencia real del flujo en tu equipo (38.160 eventos, velocidad 240):
  mediana 33 ms, percentil 99 45 ms, máximo 625 ms
```

Unas decenas de milisegundos: en la práctica, al día.

### Flujo, lote frecuente o lote diario

El ejemplo da la pregunta que hay que hacerse: **¿cuántas decisiones cambian con datos de hace X
minutos, y cuánto cuesta cada decisión equivocada?** Unas reglas:

| Si... | Entonces |
| --- | --- |
| La decisión se toma en segundos y depende de lo que acaba de pasar (fraude, una partida en curso, un precio dinámico) | Flujo |
| Un retraso de minutos cambia pocas decisiones, o una decisión equivocada cuesta poco | Lote frecuente, cada 5 a 15 minutos, con el orquestador del Módulo 1 |
| La decisión se toma una vez al día o menos (un informe, reentrenar el modelo, una campaña) | Lote diario |

Y dos que se olvidan a menudo:

- **El flujo cuesta más de operar.** Un consumidor que corre todo el día, su estado, sus reinicios, el
  retraso que hay que vigilar, los repetidos. Un lote que falla se relanza; un flujo que falla a las tres
  de la madrugada se queda atrás hasta que alguien lo mire.
- **El volumen no decide.** Mucho volumen no obliga a un flujo: Spark procesa por lotes muchos más
  datos. Lo que decide es la latencia que necesita la decisión.

Lo habitual es combinar: el flujo para las pocas características que deben estar al día (la racha de
ahora), y el lote para las que cambian despacio (la tasa de victorias de los últimos tres meses).

## Ejemplos

### En el proyecto conductor

La práctica de la lección 12 hace los usos 1 y 3: un consumidor mantiene las características de cada
grupo en un *topic* compactado, para el recomendador, y Spark vigila el equilibrio de cada criatura por
horas. La tasa habitual con la que compara sale del historial por lotes del Módulo 2.

### En el mundo real

Una plataforma de vídeo actualiza en flujo qué ha visto cada persona en la sesión actual, para que la
siguiente recomendación tenga en cuenta el vídeo que acaba de abandonar. Las preferencias de fondo, que
salen de meses de historial, se recalculan cada noche. El modelo recibe las dos.

### Contraejemplo o caso límite

Un equipo monta Kafka y Flink para calcular cada segundo la probabilidad de que un cliente se dé de
baja, aunque el equipo de retención lo revisa una vez por semana y llama a los clientes en la lista. La
latencia de la decisión es de una semana: un lote semanal, o diario, daría el mismo resultado sin
operar un flujo.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa un flujo para las características que cambian decisiones en minutos y cuyos errores cuestan.
- Usa un flujo para vigilar datos y modelos cuando avisar tarde cueste más que mantenerlo.
- Comprueba que las características en línea y fuera de línea se calculan igual.

**Cuándo no:**

- No montes un flujo si la decisión se toma cada hora o cada día: un lote basta.
- No confundas el *streaming* de *tokens* de un LLM con un sistema de *streaming* de datos.
- No pases a flujo una característica sin medir cuántas decisiones cambia su retraso.

## Resumen

- La IA usa el *streaming* para características en vivo, inferencia sobre eventos, vigilancia de datos
  y modelos, e índices al día.
- Las características se calculan dos veces, en línea y fuera de línea, y deben coincidir.
- El *streaming* de las respuestas de un LLM es otra cosa: una respuesta que llega por trozos.
- En el ejemplo, un lote cada hora cambia una de cada cinco decisiones; el flujo tarda unos 33 ms.
- Decide la latencia que necesita la decisión, y el coste de operar el flujo; no el volumen.

## Siguiente lección

[Características y alertas en tiempo real](12-caracteristicas-y-alertas-en-tiempo-real.md)
