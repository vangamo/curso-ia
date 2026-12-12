---
id: 01-01-05
titulo: "Tokens: cómo lee un LLM"
parte: 01
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-01-04]
volatilidad: estable
revisado: 2026-12
---

# Tokens: cómo lee un LLM

## Qué vas a aprender

- Qué es un *token* y por qué un LLM no lee palabras, sino trozos de palabras.
- Por qué los límites y los precios de los modelos se miden en *tokens*.
- Qué errores curiosos de los chatbots se explican por los *tokens*.

## La idea clave

Un LLM no lee letras ni palabras completas: lee *[tokens](../../glosario.md#t)*, trozos de texto que pueden ser una palabra
entera, parte de una palabra o un signo. Todo lo que el modelo lee y escribe, y todo lo que cuesta o
limita su uso, se cuenta en *tokens*.

## Explicación

En la lección anterior viste que un LLM escribe prediciendo la siguiente palabra. Era una
simplificación: en realidad predice el siguiente ***token***. Entender qué es un *token* te ayudará a
interpretar los límites de los chatbots, sus precios y algunos de sus fallos.

### Por qué no palabras

Un modelo necesita una lista cerrada de piezas con las que trabajar: su **[vocabulario](../../glosario.md#v)**. Si esas
piezas fueran palabras completas, la lista tendría que incluir todas las palabras de todos los
idiomas, con todas sus formas ("petrifica", "petrificaba", "petrificarían"...), además de nombres
propios, erratas y palabras inventadas. Sería inmensa y, aun así, siempre faltaría alguna.

Si las piezas fueran letras sueltas, la lista sería muy corta, pero cada texto se convertiría en una
secuencia larguísima, y el modelo tendría que trabajar mucho más para captar el sentido.

Los *tokens* son el término medio. Las palabras frecuentes son un solo *token*, y las palabras raras
se parten en trozos más pequeños que sí están en el vocabulario. Así, con unas decenas de miles de
piezas, el modelo puede leer y escribir cualquier texto, incluso palabras que nunca ha visto.

### Cómo se parte un texto

La forma exacta de partir el texto depende de cada modelo, pero el resultado se parece a esto. Cada
recuadro es un *token*:

`El` · ` bas` · `il` · `isco` · ` pet` · `rifica` · ` con` · ` su` · ` mir` · `ada`

Fíjate en tres cosas:

- **Los espacios forman parte del *token*.** " con" (con el espacio delante) y "con" son *tokens*
  distintos.
- **Las palabras comunes suelen ser un solo *token*,** como "El", "con" o "su".
- **Las palabras menos frecuentes se trocean.** Y los nombres raros se trocean todavía más: un
  nombre como "Ojáncanu" o "mušḫuššu" puede ocupar cinco o seis *tokens*.

Como regla aproximada, en inglés un *token* equivale a unas tres cuartas partes de una palabra. En
castellano la proporción es algo peor, porque la mayoría de los modelos se entrenan con más texto en
inglés y sus vocabularios están mejor adaptados a ese idioma: el mismo texto suele ocupar más
*tokens* en castellano.

### Por qué te importa

**Los límites se miden en *tokens*.** Lo que un modelo puede leer de una vez, incluida toda la
conversación, tiene un tamaño máximo en *tokens*. Lo verás en la lección siguiente.

**Los precios se miden en *tokens*.** Cuando una empresa usa un modelo desde sus programas, paga por
cada *token* que el modelo lee y por cada *token* que escribe, normalmente con una tarifa por cada
millón de *tokens*. Escribir suele ser más caro que leer. Los límites de uso de los planes de los
chatbots, como el número de mensajes al día, también dependen en el fondo de cuántos *tokens*
consumes. Lo trabajarás con detalle en la [Parte VII](../../07-produccion-negocio/README.md), en el
módulo de rendimiento y coste.

**Algunos fallos se explican por los *tokens*.** Si preguntas a un modelo cuántas letras "r" tiene
una palabra, puede equivocarse: no ve las letras, sino *tokens* que agrupan varias letras. Es como si
tuvieras que contar las letras de una palabra que solo has oído, nunca leído. Los chatbots actuales
fallan menos en estas tareas, porque se entrenan para ellas o usan [herramientas](../../glosario.md#h), pero la causa de
fondo sigue ahí.

## Ejemplos

### En el proyecto conductor

La [premisa corta de *El Bestiario*](../../../proyectos/el-bestiario/README.md#premisa-corta) tiene
unas 150 palabras. Con nombres como "each-uisge", "bean sídhe" o "mušḫuššu", que se parten en muchos
trozos, ocupa bastantes más *tokens* que un texto corriente de la misma longitud. Si algún día pegas
en un chatbot el bestiario completo, con cientos de criaturas, esos nombres raros pesarán en el
límite de lo que el modelo puede leer.

### En el mundo real

Una empresa que usa un modelo para resumir los correos de su servicio de atención al cliente paga
por *tokens*. Si cada correo tiene unos 500 *tokens* y el resumen otros 100, puede calcular cuánto le
cuesta procesar mil correos al día y comparar modelos con precios distintos.

### Contraejemplo

El número de *tokens* no mide lo difícil que es una pregunta. "¿Cuánto es 2 + 2?" y "¿Cuál es el
sentido de la vida?" ocupan pocos *tokens* los dos, y la respuesta a la segunda puede ser mucho más
larga y costosa. Los *tokens* miden la cantidad de texto, no el esfuerzo de pensar.

## Pruébalo

Calcula unos 5 minutos.

Abre una herramienta gratuita que muestre cómo se parte un texto en *tokens*, por ejemplo el
[Tokenizer de OpenAI](https://platform.openai.com/tokenizer), [Tiktokenizer](https://tiktokenizer.vercel.app/)
o el [Tokenizer Playground de Hugging Face](https://huggingface.co/spaces/Xenova/the-tokenizer-playground).
Cada una muestra los *tokens* de modelos concretos, y los resultados varían entre modelos.

1. Escribe "El basilisco petrifica con su mirada" y cuenta los *tokens*.
2. Escribe la misma frase en inglés, "The basilisk petrifies with its gaze", y compara.
3. Pega la [premisa corta de *El Bestiario*](../../../proyectos/el-bestiario/README.md#premisa-corta)
   y busca qué nombres de criaturas se parten en más trozos.

## Resumen

- Un LLM lee y escribe *tokens*: palabras enteras, trozos de palabras o signos.
- Las palabras frecuentes son un solo *token*; las raras y los nombres poco comunes se trocean.
- El mismo texto suele ocupar más *tokens* en castellano que en inglés.
- Los límites de lo que un modelo puede leer y los precios de su uso se miden en *tokens*.
- Algunos fallos, como contar letras, se deben a que el modelo no ve letras, sino *tokens*.

## Siguiente lección

[La ventana de contexto](06-la-ventana-de-contexto.md)
