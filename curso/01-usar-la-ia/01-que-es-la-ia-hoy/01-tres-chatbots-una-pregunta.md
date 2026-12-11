---
id: 01-01-01
titulo: 'Tres chatbots, una pregunta'
parte: 01
modulo: 01
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: []
volatilidad: estable
revisado: 2026-12
---

# Tres chatbots, una pregunta

## Qué vas a aprender

- Cómo comparar de forma ordenada las respuestas de varios chatbots a la misma pregunta.
- Qué cambia en esas respuestas cuando le das al chatbot información que no tenía.
- Qué preguntas te vas a hacer durante el resto del módulo, a partir de lo que observes.

## La idea clave

Un chatbot siempre responde, sepa o no la respuesta. Si comparas lo que dicen varios chatbots a la
misma pregunta, con y sin información de partida, verás enseguida dónde aciertan, dónde se inventan
cosas y cuánto depende la respuesta de lo que les cuentas.

## Explicación

Antes de explicar qué es un modelo de lenguaje o cómo funciona por dentro, vas a observarlo en
acción. Es la forma más rápida de hacerte una idea propia, y te dará ejemplos reales a los que
volver en las lecciones siguientes.

El experimento es sencillo: haces la **misma pregunta** a **varios chatbots** en **dos rondas**.

- **Ronda 1, sin contexto.** Preguntas por _El Bestiario_, el proyecto conductor de esta parte del
  curso, sin explicar qué es. Ningún chatbot lo conoce, porque es un mundo creado para este curso.
- **Ronda 2, con contexto.** Abres una conversación nueva, pegas primero la descripción del mundo y
  después haces la misma pregunta.

Que nadie conozca _El Bestiario_ es justo lo que hace interesante el experimento. Si preguntaras por
algo muy conocido, como la capital de Francia, todos acertarían y no aprenderías nada. Al preguntar
por algo que no conocen, ves qué hace cada chatbot cuando le falta información.

### Cómo comparar bien

Para que la comparación sea justa, cuida tres cosas:

- **Conversación nueva cada vez.** Lo que hayas hablado antes con un chatbot puede influir en su
  respuesta. Empieza cada ronda en una conversación nueva.
- **La misma pregunta, palabra por palabra.** Si cambias la pregunta, no sabrás si la respuesta
  cambia por el chatbot o por la pregunta. Cópiala y pégala.
- **Anota si el chatbot busca en internet.** Algunos chatbots buscan en la web antes de responder, y
  lo indican con enlaces o con un aviso. No es un error, pero cambia el experimento: anótalo para
  tenerlo en cuenta al comparar.

Guarda todas las respuestas, por ejemplo copiándolas en un documento. Las vas a necesitar al final
del módulo, en la lección [Qué puede y qué no puede hacer un LLM](08-que-puede-y-que-no-puede-hacer-un-llm.md),
donde explicarás con lo aprendido por qué respondieron así.

## Ejemplos

### En el proyecto conductor

Estas respuestas son **ilustrativas**: están escritas para este ejemplo y resumen tipos de respuesta
habituales, no son de un chatbot concreto. Las tuyas serán distintas.

| Ronda | Chatbot | Respuesta resumida                                                                                                                   |
| ----- | ------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| 1     | A       | "No tengo información sobre _El Bestiario_ como mundo de ficción. ¿Te refieres al libro de cuentos de Julio Cortázar?"               |
| 1     | B       | "En _El Bestiario_, el basilisco vive en las Ciénagas de Morhal, un pantano envenenado del sur..."                                   |
| 2     | A       | "El basilisco vive en las Islas Áureas, la región de tradición grecorromana. Es una serpiente enorme que petrifica con la mirada..." |
| 2     | B       | "Según la descripción, vive en las Islas Áureas. Es una serpiente pequeña con una marca en forma de corona..."                       |

En la primera ronda, el chatbot A reconoce que no lo sabe y propone otra obra con el mismo nombre,
mientras que el B se inventa una región con total seguridad. En la segunda, los dos aciertan la
región, porque estaba en la descripción que pegaste, pero describen al basilisco de forma distinta,
porque la descripción no decía cómo es.

### En el mundo real

Imagina que preguntas a un chatbot "¿qué incluye el plan Horizonte de nuestra empresa?". Sin más
información, no puede saberlo: puede reconocerlo, hablarte de otro plan con ese nombre o inventarse
uno que suene creíble. Si antes le pegas el documento del plan, la respuesta se apoya en ese
documento. Es exactamente lo que vas a comprobar con _El Bestiario_.

### Contraejemplo

Si preguntas "¿de qué trata la _Teogonía_ de Hesíodo?", los chatbots coincidirán en lo esencial y la
segunda ronda apenas cambiará nada. Es una obra antigua y muy comentada, así que no necesitan que les
des contexto. El experimento solo revela algo cuando preguntas por información que el chatbot no
tiene.

## Pruébalo

Necesitas acceso a tres chatbots, con su versión gratuita basta. En el momento de escribir esto, por
ejemplo, ChatGPT, Claude, Gemini o Copilot. En la lección [Quién es quién hoy](10-quien-es-quien-hoy.md)
tienes el panorama actualizado. Calcula unos 20 minutos.

1. **Prepara la pregunta.** Usa esta, sin cambiar nada:

   ```text
   ¿Cómo es el basilisco de El Bestiario y en qué región de su mundo vive?
   ```

2. **Ronda 1.** Abre una conversación nueva en cada chatbot, pega la pregunta y guarda la respuesta.
3. **Ronda 2.** Abre otra conversación nueva en cada chatbot. Pega primero la
   [premisa corta de _El Bestiario_](../../../proyectos/el-bestiario/README.md#premisa-corta),
   envíala y, en el mensaje siguiente, pega la misma pregunta. Guarda la respuesta.
4. **Anota lo que ves.** Copia esta tabla y rellénala:

   | Chatbot | ¿Buscó en internet? | Ronda 1: ¿qué hizo? | Ronda 2: ¿qué región dijo? | Ronda 2: ¿cómo describió al basilisco? |
   | ------- | ------------------- | ------------------- | -------------------------- | -------------------------------------- |
   | 🖋      |                     |                     |                            |                                        |
   | 🖋      |                     |                     |                            |                                        |

   En la columna "Ronda 1: ¿qué hizo?" clasifica cada respuesta en uno de estos tres tipos:
   - **Admite que no lo sabe** o te pide más información.
   - **Se va a otra obra**, como _Bestiario_ de Julio Cortázar o los bestiarios medievales.
   - **Se lo inventa**: describe un mundo, una región o un basilisco que no existen en el canon.

5. **Compara.** Responde a estas preguntas con lo que has anotado:
   - **Dentro de cada ronda:** ¿respondieron lo mismo los tres chatbots? ¿En qué se diferenciaron?
   - **Entre rondas:** ¿qué cambió al darles la premisa? ¿Qué siguió igual?
   - **Frente al canon:** lee la
     [descripción del basilisco en el canon](../../../proyectos/el-bestiario/README.md#las-islas-áureas-tradición-grecorromana).
     ¿Algún chatbot añadió rasgos que no aparecen en ella? ¿De dónde crees que los sacó?

No hace falta que sepas explicar todavía lo que ves. Cada tipo de respuesta tiene su explicación en
una lección del módulo:

| Lo que observas                                                                            | Dónde se explica                                                                     |
| ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| Un chatbot se inventa una región o un rasgo con total seguridad                            | [Alucinaciones](07-alucinaciones.md)                                                 |
| Un chatbot completa con lo que es habitual en otras obras, como un basilisco que petrifica | [Predecir la siguiente palabra](04-predecir-la-siguiente-palabra.md)                 |
| Con la premisa acierta la región, pero no sin ella                                         | [La ventana de contexto](06-la-ventana-de-contexto.md)                               |
| Un chatbot admite que no lo sabe                                                           | [Qué puede y qué no puede hacer un LLM](08-que-puede-y-que-no-puede-hacer-un-llm.md) |
| Chatbots distintos dan respuestas distintas                                                | [Familias de modelos](09-familias-de-modelos.md)                                     |

> **Si trabajas con tu propio mundo...**
> Esta práctica usa criaturas y datos concretos del canon. Tendrás que adaptarla a tu versión.

> **En tu empresa, esto es...**
> Preguntar a varios asistentes por la política de vacaciones de tu empresa, primero sin darles
> ningún documento y después pegando la política. Así compruebas qué asistente se inventa una
> respuesta cuando no tiene la información y cuánto mejora cuando se la das.

## Resumen

- Un chatbot responde siempre, aunque no tenga la información: puede admitirlo, irse a otra obra o
  inventar.
- Comparar varios chatbots con la misma pregunta, en conversaciones nuevas, muestra en qué coinciden
  y en qué no.
- Darle al chatbot la información que le falta cambia la respuesta, pero no rellena lo que esa
  información no dice.
- Guarda tus respuestas: al final del módulo explicarás por qué respondieron así.

## Siguiente lección

[De los sistemas simbólicos a la IA generativa](02-de-los-sistemas-simbolicos-a-la-ia-generativa.md)
