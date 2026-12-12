---
id: 01-01-03
titulo: "Tipos de IA"
parte: 01
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: []
volatilidad: estable
revisado: 2026-12
---

# Tipos de IA

## Qué vas a aprender

- Cómo encajan unos dentro de otros los términos inteligencia artificial, aprendizaje automático,
  aprendizaje profundo, IA generativa y LLM.
- Qué tipo de IA hay detrás de herramientas que ya usas a diario.
- Por qué "IA" no significa lo mismo en todas las conversaciones.

## La idea clave

Los tipos de IA no son alternativas, sino círculos que encajan unos dentro de otros: cada uno es un
caso más concreto del anterior. Un chatbot es un [LLM](../../glosario.md#l), que es un tipo de IA generativa, que se
construye con aprendizaje profundo, que es una forma de aprendizaje automático, que es una forma de
inteligencia artificial.

## Explicación

Cuando alguien dice "esto usa IA", puede referirse a cosas muy distintas: un filtro de correo, el
desbloqueo con la cara del móvil o un chatbot. Todas son IA, pero no del mismo tipo. Si conoces la
jerarquía, entenderás mejor qué puede hacer cada herramienta y qué no.

### Cinco círculos, uno dentro de otro

![Cinco elipses anidadas. De fuera a dentro: inteligencia artificial, aprendizaje automático, aprendizaje profundo, IA generativa y LLM. Cada nivel es un tipo más específico del anterior.](img/03-tipos-de-ia.excalidraw.svg)

**Inteligencia artificial (IA).** Es el círculo más grande: cualquier sistema que hace tareas que
asociamos a la inteligencia humana, como razonar, reconocer, decidir o conversar. Incluye sistemas
muy antiguos que siguen reglas escritas por personas, como los programas de ajedrez clásicos o los
sistemas expertos que ayudaban a diagnosticar. El término se acuñó en los años 50.

**Aprendizaje automático** (*machine learning*, ML). Dentro de la IA están los sistemas que no
siguen reglas escritas a mano, sino que **aprenden patrones a partir de ejemplos**. Al resultado de
ese aprendizaje se le llama **modelo**. Un filtro de correo no deseado o el sistema que te recomienda
series son ejemplos de aprendizaje automático, que se popularizó en los años 90.

**Aprendizaje profundo** (*deep learning*, DL). Dentro del aprendizaje automático, el aprendizaje
profundo usa **redes neuronales de muchas capas**: millones de unidades sencillas conectadas que
ajustan sus conexiones a partir de los ejemplos. Es lo que permite reconocer caras en una foto o
transcribir lo que dices al móvil. Despegó en 2012.

**IA generativa.** La mayoría de los sistemas anteriores **reconocen o clasifican**: dicen si un
correo es *spam* o qué persona aparece en una foto. La IA generativa, en cambio, **crea contenido
nuevo**: textos, imágenes, música, vídeo o código. Se popularizó en 2022.

**LLM** (*large language model*). Es el círculo más pequeño: los modelos de lenguaje de gran tamaño,
la IA generativa especializada en texto. Son los que hay detrás de los chatbots. Cuando un chatbot
te describe un basilisco, quien escribe la descripción es un LLM.

| Nivel | Qué es | Ejemplo | Se populariza |
| --- | --- | --- | --- |
| Inteligencia artificial | Máquinas que hacen tareas que asociamos a la inteligencia | Reglas, sistemas expertos, ajedrez | Años 50 |
| Aprendizaje automático | Aprende patrones a partir de datos | Filtro de *spam*, recomendaciones | Años 90 |
| Aprendizaje profundo | Redes neuronales de muchas capas | Reconocer caras, transcribir voz | 2012 |
| IA generativa | Crea contenido nuevo | Imágenes, música, texto | 2022 |
| LLM | Modelos de lenguaje: los chatbots | Describe un basilisco | — |

### Una simplificación útil

El dibujo es una simplificación habitual, no una clasificación exacta. Hay sistemas que generan
contenido sin usar aprendizaje profundo, como los programas sencillos que inventan nombres de
fantasía combinando sílabas al azar. Pero casi toda la IA generativa que usas hoy se construye con
aprendizaje profundo, así que el dibujo te sirve como mapa general.

### Otra forma de clasificar: qué sabe hacer

Además de por cómo funciona, la IA se clasifica a veces por lo amplia que es:

- **[IA específica](../../glosario.md#i)** (*narrow AI*): hace bien una tarea o una familia de tareas concreta, como
  reconocer caras o traducir. Toda la IA que existe hoy es de este tipo, aunque los LLM abarcan
  tantas tareas de lenguaje que a veces lo parezca menos.
- **[IA general](../../glosario.md#i)** (*artificial general intelligence*, AGI): una IA que igualaría a una persona en
  cualquier tarea intelectual. Hoy es un objetivo y un tema de debate, no una realidad, y no hay
  acuerdo sobre cuándo se alcanzaría ni sobre cómo saber que se ha alcanzado.

Cuando leas noticias sobre IA, fíjate en de qué tipo hablan. "La IA ya diagnostica cáncer" suele
referirse a un modelo de aprendizaje profundo entrenado para una sola tarea, no a un chatbot.

## Ejemplos

### En el proyecto conductor

Cada tarea sobre *El Bestiario* encaja en un círculo distinto:

| Tarea | Tipo de IA |
| --- | --- |
| Una regla que asigna la región según la tradición: "si es griega, va a las Islas Áureas" | IA basada en reglas |
| Predecir el nivel de peligro de una criatura a partir de su tamaño y sus rasgos | Aprendizaje automático |
| Reconocer qué criatura aparece en una ilustración | Aprendizaje profundo |
| Dibujar una ilustración nueva del cuélebre | IA generativa de imágenes |
| Escribir la descripción de una criatura nueva para Las Brañas | LLM |

### En el mundo real

Un móvil corriente reúne casi todos los círculos: el corrector ortográfico básico sigue reglas, el
filtro de llamadas no deseadas aprende de los avisos de los usuarios, el desbloqueo facial usa
aprendizaje profundo y el asistente con el que conversas funciona con un LLM.

### Contraejemplo

Un producto que anuncia "con IA" puede no usar nada de aprendizaje: a veces es solo un conjunto de
reglas fijas, como "si el cliente lleva tres meses sin comprar, envíale un descuento". No está mal,
porque las reglas son IA en el sentido amplio, pero conviene saberlo: un sistema de reglas no
aprende ni mejora con los datos, y no escribirá textos nuevos.

## Resumen

- La IA es el círculo más amplio; el aprendizaje automático, el aprendizaje profundo, la IA
  generativa y los LLM son círculos cada vez más concretos dentro de él.
- El aprendizaje automático aprende de ejemplos en lugar de seguir reglas escritas a mano.
- El aprendizaje profundo usa redes neuronales de muchas capas.
- La IA generativa crea contenido nuevo, y los LLM son la IA generativa de texto que hay detrás de
  los chatbots.
- Toda la IA actual es específica: la IA general es un objetivo, no una realidad.

## Siguiente lección

[Predecir la siguiente palabra](04-predecir-la-siguiente-palabra.md)
