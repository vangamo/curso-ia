---
id: 01-01-08
titulo: "Qué puede y qué no puede hacer un LLM"
parte: 01
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-01-01, 01-01-04, 01-01-05, 01-01-06, 01-01-07]
volatilidad: estable
revisado: 2026-12
---

# Qué puede y qué no puede hacer un LLM

## Qué vas a aprender

- Qué tareas hace bien un LLM y en cuáles falla, y por qué.
- Qué cambia cuando el chatbot añade herramientas al modelo, como buscar en internet.
- Cómo explicar las respuestas que obtuviste en la primera práctica con lo que has aprendido.

## La idea clave

Un LLM es excelente trabajando **con** el lenguaje: redactar, resumir, reformular, traducir,
explicar o extraer información de un texto. Es poco fiable como **fuente** de datos exactos, porque
produce lo plausible, no lo comprobado. Úsalo para transformar información, y dale o comprueba tú la
información que importa.

## Explicación

A lo largo del módulo has visto cuatro piezas: un LLM predice la siguiente palabra, lee y escribe
*tokens*, solo ve lo que hay en su ventana de contexto y, cuando le falta un dato, puede alucinar.
Con esas cuatro piezas puedes construir un modelo mental de qué esperar de él.

### Lo que hace bien

Un LLM ha aprendido de enormes cantidades de texto cómo funciona el lenguaje. Por eso brilla en las
tareas en las que la información ya está en el contexto, o en las que lo importante es la forma:

| Tarea | Ejemplo |
| --- | --- |
| Redactar | Un correo, un informe a partir de notas, una descripción de producto |
| Resumir | Un documento largo en cinco puntos |
| Reformular | Un texto técnico en lenguaje sencillo, o un tono informal en uno formal |
| Traducir | Un texto a otro idioma, respetando el registro |
| Extraer y ordenar | Los datos de una factura en una tabla, los acuerdos de un acta |
| Explicar | Un concepto nuevo con ejemplos adaptados a tu nivel |
| Proponer ideas | Diez nombres para una criatura, cinco enfoques para una presentación |
| Programar | Una fórmula de hoja de cálculo o un programa sencillo |

### Lo que no hace bien por sí solo

Los límites salen directamente de cómo funciona:

| Límite | Por qué | Lección |
| --- | --- | --- |
| Datos exactos sin fuentes | Produce lo plausible, no lo comprobado | [Alucinaciones](07-alucinaciones.md) |
| Hechos recientes | Solo sabe lo que había en sus datos de entrenamiento, hasta una **[fecha de corte](../../glosario.md#f)** | [Predecir la siguiente palabra](04-predecir-la-siguiente-palabra.md) |
| Información privada | Tus documentos o los de tu empresa no estaban en su entrenamiento | [La ventana de contexto](06-la-ventana-de-contexto.md) |
| Recordar entre conversaciones | Cada conversación empieza con el contexto vacío | [La ventana de contexto](06-la-ventana-de-contexto.md) |
| Contar letras o hacer cálculos largos exactos | Ve *tokens*, no letras, y predice dígitos en lugar de calcular | [Tokens](05-tokens-como-lee-un-llm.md) |
| Saber con certeza que no sabe | Se entrena para reconocerlo, pero no es fiable | [Alucinaciones](07-alucinaciones.md) |
| Dar siempre la misma respuesta | Elige con algo de azar entre las continuaciones probables | [Predecir la siguiente palabra](04-predecir-la-siguiente-palabra.md) |

### El modelo y el chatbot no son lo mismo

Muchos de esos límites se suavizan cuando el chatbot añade **herramientas** al modelo:

- **Búsqueda en internet:** el chatbot busca, mete los resultados en el contexto y el modelo
  responde a partir de ellos. Así puede hablar de hechos posteriores a su fecha de corte.
- **Documentos adjuntos:** lo que adjuntas entra en el contexto, y el modelo puede trabajar con
  información privada.
- **Ejecución de código:** para un cálculo exacto, el modelo escribe un pequeño programa, el chatbot
  lo ejecuta y el modelo usa el resultado.
- **Memoria:** el chatbot guarda datos sobre ti y los añade al contexto de cada conversación nueva.

Por eso, cuando un chatbot hace bien algo que un LLM "no puede hacer", casi siempre hay una
herramienta detrás. El modelo sigue siendo el mismo: lo que cambia es la información que recibe. En
el [Módulo 4](../04-agentes-desde-el-usuario/README.md) verás cómo los agentes llevan esta idea mucho
más lejos.

### Vuelve a tus respuestas

Recupera las respuestas que guardaste en la [primera práctica](01-tres-chatbots-una-pregunta.md) y
tu tabla de análisis. Ahora puedes explicar lo que viste:

| Lo que observaste | Explicación |
| --- | --- |
| En la ronda 1, un chatbot se inventó una región | Alucinación: no tenía el dato y continuó con algo plausible |
| En la ronda 1, un chatbot habló de *Bestiario* de Cortázar o de los bestiarios medievales | Predicción: "bestiario" aparece en sus textos de entrenamiento sobre todo en esos contextos |
| En la ronda 1, un chatbot admitió que no lo sabía | Entrenamiento para reconocer lo que no sabe; funciona a menudo, no siempre |
| En la ronda 2, todos acertaron la región | Contexto: la premisa estaba en la ventana y el modelo la leyó |
| En la ronda 2, añadieron rasgos que la premisa no decía, como que petrifica | Predicción: rellenaron el hueco con lo más habitual en otras obras, aunque contradiga el canon |
| Un chatbot buscó en internet y otro no | Herramientas: la búsqueda cambia lo que hay en el contexto |
| Chatbots distintos dieron respuestas distintas | Modelos distintos, entrenados con datos y ajustes distintos, y algo de azar al elegir cada palabra. Lo verás en la lección siguiente |

## Ejemplos

### En el proyecto conductor

Para ampliar *El Bestiario*, un LLM es una gran ayuda si lo usas bien: pídele que **redacte** la
ficha de una criatura a partir de la fuente que tú le das, que **proponga** nombres para una región
nueva o que **reformule** una descripción con otro tono. No lo uses como **fuente** de qué dice el
folclore asturiano sobre el cuélebre sin comprobarlo: ahí es donde alucina.

### En el mundo real

Una persona de recursos humanos pega la política de teletrabajo de su empresa y pide un resumen de
una página para el personal nuevo. Es una tarea ideal: la información está en el contexto, y el
modelo solo tiene que transformarla. Si en cambio preguntara "¿cuántos días de teletrabajo permite
la ley en España?" sin búsqueda en internet, la respuesta podría estar desactualizada o ser
inventada.

### Contraejemplo

Que un LLM falle en algo no significa que no sirva para nada relacionado. No es fiable para
calcular de memoria el total de una factura de cien líneas, pero puede escribirte en segundos la
fórmula de hoja de cálculo que lo calcula sin errores.

## Pruébalo

Calcula unos 15 minutos.

1. Recupera tus respuestas y tu tabla de la primera práctica.
2. Para cada respuesta, escribe una frase que explique por qué el chatbot respondió así, usando la
   tabla "Vuelve a tus respuestas".
3. Escribe una pregunta sobre *El Bestiario* que, en tu opinión, haría alucinar a un chatbot incluso
   con la premisa en el contexto. Pruébala y comprueba si acertaste.

## Resumen

- Un LLM es excelente transformando lenguaje y poco fiable como fuente de datos exactos.
- Sus límites salen de cómo funciona: predicción, *tokens*, ventana de contexto y fecha de corte.
- Las herramientas del chatbot, como la búsqueda, los documentos o la ejecución de código, suavizan
  esos límites cambiando lo que el modelo recibe.
- Las diferencias que viste en la primera práctica se explican con los conceptos del módulo.
- Regla práctica: dale tú la información que importa, o comprueba la que te da.

## Siguiente lección

[Familias de modelos](09-familias-de-modelos.md)
