---
id: 01-01-06
titulo: "La ventana de contexto"
parte: 01
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-01-05]
volatilidad: estable
revisado: 2026-12
---

# La ventana de contexto

## Qué vas a aprender

- Qué ve exactamente un modelo cada vez que le escribes.
- Qué es la ventana de contexto y qué pasa cuando una conversación no cabe en ella.
- Por qué un chatbot "olvida" cosas, y por qué darle información cambia sus respuestas.

## La idea clave

Un modelo no recuerda nada entre mensajes: cada vez que respondes, vuelve a leer la conversación
desde el principio. Lo que puede leer de una vez tiene un límite, medido en *tokens*: la **ventana de
contexto**. Lo que queda fuera de la ventana, para el modelo, no existe.

## Explicación

En la [primera práctica](01-tres-chatbots-una-pregunta.md) viste que, al pegar la premisa de *El
Bestiario* antes de la pregunta, los chatbots acertaban la región del basilisco. La premisa no
cambió el modelo: cambió lo que el modelo tenía delante al responder. Esta lección explica cómo.

### El modelo relee la conversación cada vez

Un modelo de lenguaje no guarda la conversación en una memoria propia. Cada vez que envías un
mensaje, el chatbot junta en un solo texto todo lo que tiene que ver el modelo y se lo entrega
entero:

- las **instrucciones** del propio chatbot, que no ves, sobre cómo debe comportarse;
- **todos los mensajes anteriores**, tuyos y suyos;
- los **documentos** que hayas adjuntado o los resultados de una búsqueda en internet;
- tu **último mensaje**.

El modelo lee ese texto completo y escribe la continuación. En el siguiente mensaje, el chatbot
vuelve a montar el texto, ahora un poco más largo, y el modelo lo vuelve a leer desde el principio.
A todo ese texto se le llama **contexto**: es la única información de la conversación de la que
dispone el modelo, además de lo que aprendió en su entrenamiento.

### La ventana tiene un tamaño fijo

El contexto no puede crecer sin límite. Cada modelo tiene un tamaño máximo de texto que puede leer
de una vez, medido en *tokens*: su **[ventana de contexto](../../glosario.md#v)** (*context window*). Imagínala como un
marco fijo por el que el modelo mira la conversación.

![Tres pasos de una conversación sobre El Bestiario. Una ventana fija muestra los mensajes que el modelo puede leer. Al crecer la conversación, el mensaje más antiguo, la premisa del mundo, queda fuera de la ventana y el modelo deja de verla.](img/06-ventana-de-contexto.excalidraw.svg)

1. **La conversación cabe en la ventana.** Al principio, la premisa, tu primera pregunta y la
   respuesta caben de sobra.
2. **La ventana se llena.** Cada mensaje nuevo ocupa más espacio, y la conversación se acerca al
   límite.
3. **Entra un mensaje nuevo y el más antiguo queda fuera.** Para que quepa lo nuevo, algo tiene que
   salir. Si sale la premisa, el modelo deja de verla, y a partir de ahí responderá como si nunca
   se la hubieras dado.

### Qué hacen los chatbots cuando se llena

Las ventanas de los modelos actuales son mucho mayores que las del dibujo: en muchas caben uno o
varios libros enteros. Aun así, una conversación muy larga, o con documentos extensos, puede
llenarla. Cada chatbot lo resuelve a su manera:

- **Descartar** los mensajes más antiguos, como en el dibujo.
- **Resumir** los mensajes antiguos y conservar solo el resumen. Se pierden detalles, pero no el
  hilo.
- **Avisarte** de que la conversación es demasiado larga y proponerte empezar una nueva.

Además, que algo quepa en la ventana no garantiza que el modelo le preste la misma atención. En
contextos muy largos, los modelos tienden a aprovechar peor la información que queda perdida en
medio de mucho texto.

### Una conversación nueva empieza vacía

Por la misma razón, una conversación nueva empieza con el contexto vacío: el modelo no sabe nada de
lo que hablaste en otra. Algunos chatbots ofrecen funciones de **memoria** que guardan datos sobre ti
entre conversaciones. No es que el modelo recuerde: el chatbot guarda esos datos aparte y los añade
al contexto de cada conversación nueva, igual que si los pegaras tú.

## Ejemplos

### En el proyecto conductor

En la ronda 1 de la primera práctica, el contexto solo contenía tu pregunta: el modelo no tenía
nada sobre Confluencia y tuvo que tirar de su entrenamiento, que no incluye *El Bestiario*. En la
ronda 2, la premisa estaba en el contexto, y el modelo pudo leer que el basilisco vive en Las Islas
Áureas. Lo que la premisa no decía, como el aspecto del basilisco, lo completó con lo aprendido en
su entrenamiento.

### En el mundo real

Una persona pega al principio de una conversación las condiciones de un contrato y, durante una hora,
pregunta sobre distintos apartados. Al final, el chatbot responde algo que contradice el contrato.
Es probable que el contrato, o parte de él, haya quedado fuera de la ventana o resumido. La solución
es sencilla: empezar una conversación nueva y volver a pegar el contrato.

### Contraejemplo

Pegar más información no siempre mejora la respuesta. Si pegas el bestiario completo para preguntar
solo por el basilisco, gastas *tokens*, puedes acercarte al límite y el dato importante queda
enterrado entre cientos de criaturas. A menudo funciona mejor dar al modelo solo lo que necesita.

## Pruébalo

Calcula unos 5 minutos.

1. Abre una conversación nueva en un chatbot y escribe: "Me llamo Basilio y mi criatura favorita es
   el trasgu".
2. En el mensaje siguiente, pregúntale: "¿Cómo me llamo y cuál es mi criatura favorita?". Lo sabrá,
   porque está en el contexto.
3. Abre otra conversación nueva y hazle la misma pregunta. Si no tienes activada la memoria, no lo
   sabrá: el contexto está vacío.

## Resumen

- El modelo no recuerda: en cada mensaje relee todo el contexto, que incluye instrucciones,
  mensajes anteriores, documentos y tu último mensaje.
- La ventana de contexto es el máximo de *tokens* que el modelo puede leer de una vez.
- Cuando la conversación no cabe, el chatbot descarta o resume lo más antiguo, o te avisa.
- Una conversación nueva empieza vacía; la memoria entre conversaciones consiste en añadir datos
  guardados al contexto.
- Dar al modelo la información adecuada en el contexto cambia sus respuestas, pero más no siempre
  es mejor.

## Siguiente lección

[Alucinaciones](07-alucinaciones.md)
