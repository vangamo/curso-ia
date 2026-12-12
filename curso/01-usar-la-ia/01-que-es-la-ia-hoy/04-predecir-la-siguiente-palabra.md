---
id: 01-01-04
titulo: 'Predecir la siguiente palabra'
parte: 01
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: []
volatilidad: estable
revisado: 2026-12
---

# Predecir la siguiente palabra

## Qué vas a aprender

- Qué hace un modelo de lenguaje cada vez que te responde.
- Por qué sus respuestas suenan bien aunque no siempre sean ciertas.
- Por qué la misma pregunta puede dar respuestas distintas.

## La idea clave

Un modelo de lenguaje escribe su respuesta prediciendo, una y otra vez, qué palabra es probable que
venga a continuación, según los textos con los que se entrenó. No consulta los hechos: produce el
texto más plausible.

## Explicación

Detrás de cada chatbot hay un **LLM**, siglas del inglés _large language model_: un modelo de
lenguaje de gran tamaño, entrenado con cantidades enormes de texto. En castellano no hay una
traducción asentada, y verás "modelo de lenguaje grande", "gran modelo de lenguaje" o "modelo
extenso de lenguaje", así que en este curso usamos las siglas, como hace el sector. Para usarlo bien no necesitas saber cómo está construido por dentro, pero
sí entender qué hace. Y lo que hace es, en el fondo, sorprendentemente sencillo de describir.

### Un autocompletar muy potente

Seguro que has visto cómo el teclado del móvil te sugiere la siguiente palabra mientras escribes. Si
escribes "nos vemos", te propone "mañana", "luego" o "pronto". El teclado ha aprendido qué palabras
suelen seguir a otras.

Un LLM hace lo mismo, a una escala enormemente mayor. Recibe un texto y calcula, para cada palabra
posible, la probabilidad de que sea la siguiente. Por ejemplo, ante el texto "El basilisco petrifica
con su...", podría calcular algo así:

| Siguiente palabra      | Probabilidad |
| ---------------------- | ------------ |
| mirada                 | 74 %         |
| aliento                | 9 %          |
| veneno                 | 6 %          |
| canto                  | 1 %          |
| (el resto de palabras) | 10 %         |

Las cifras son ilustrativas: cada modelo calcula las suyas. Lo importante es la idea: el modelo no
"sabe" qué hace el basilisco, sino qué palabras suelen aparecer detrás de esa frase en los textos que
ha visto.

### Palabra a palabra

Para escribir una respuesta completa, el modelo repite el proceso:

1. Recibe el texto: "El basilisco petrifica con su".
2. Elige una palabra probable: "mirada".
3. La añade al texto: "El basilisco petrifica con su mirada".
4. Vuelve al paso 1 con el texto ampliado, y así hasta que decide que la respuesta ha terminado.

Cada palabra nueva se convierte en parte de lo que el modelo lee para elegir la siguiente. Por eso
una respuesta larga se va construyendo sobre sí misma, como una frase que alguien improvisa en voz
alta.

### De dónde salen las probabilidades

Las probabilidades no las escribe nadie a mano. El modelo las aprende durante el **[entrenamiento](../../glosario.md#e)**:
se le muestran cantidades gigantescas de texto, como libros, artículos y páginas web, y se ajusta una
y otra vez para predecir mejor la siguiente palabra de esos textos.

Para predecir bien, el modelo tiene que captar muchas cosas: la gramática, el estilo de cada tipo de
texto, qué datos suelen aparecer juntos e incluso patrones de razonamiento. Por eso un objetivo tan
simple da lugar a modelos que resumen, traducen, programan o explican conceptos. En la
[Parte V](../../05-ia-generativa/README.md) verás con detalle cómo se entrena un LLM.

### Y la conversación, ¿dónde queda?

Cuando chateas, el chatbot convierte toda la conversación en un único texto: tus mensajes, sus
respuestas anteriores y tu última pregunta. El modelo continúa ese texto escribiendo la respuesta
del asistente. Además de con textos generales, se entrena con ejemplos de conversaciones para que
sus continuaciones tengan la forma de una respuesta útil y no de cualquier texto.

### Las dos consecuencias que más importan

**Plausible no es lo mismo que verdadero.** El modelo elige lo que encaja con lo que ha leído, no lo
que ha comprobado. Casi siempre coincide, porque los textos con los que aprendió contienen mucha
información correcta. Pero cuando no tiene el dato, sigue escribiendo igual de seguro, con lo que
parezca más plausible.

Los chatbots actuales se equivocan menos por este motivo que los de hace unos años, sobre todo por
dos cambios: muchos buscan en internet o en tus documentos antes de responder, y se entrenan para
reconocer cuándo no saben algo. Pero el mecanismo de fondo sigue siendo la predicción, así que el
riesgo se reduce, no desaparece. Lo verás con detalle en la lección
[Alucinaciones](07-alucinaciones.md).

**La misma pregunta puede dar respuestas distintas.** El modelo no siempre elige la palabra más
probable: elige al azar entre las candidatas, dando más oportunidades a las más probables. Así las
respuestas suenan más naturales y variadas. Por eso, si repites la misma pregunta, la respuesta
puede cambiar, y una palabra distinta al principio puede llevar a una respuesta muy diferente.

Hay una simplificación en esta lección: el modelo no trabaja exactamente con palabras, sino con
trozos de palabras. Lo verás en la lección siguiente.

## Ejemplos

### En el proyecto conductor

Vuelve a la tabla del basilisco. La palabra más probable es "mirada", y casi todos los modelos
escribirían "El basilisco petrifica con su mirada". Sin embargo, en el
[canon de _El Bestiario_](../../../proyectos/el-bestiario/README.md#las-islas-áureas-tradición-grecorromana),
que sigue a Plinio el Viejo, el basilisco no petrifica: **mata** con la mirada. La idea de que
convierte en piedra se ha difundido mucho en obras más recientes, y por eso es la continuación que el
modelo ha visto más veces.

Si en la [primera lección](01-tres-chatbots-una-pregunta.md) algún chatbot te dijo que el basilisco
petrifica, ya sabes de dónde salió.

### En el mundo real

Si escribes a un asistente "Quedo a la espera de su", la continuación "respuesta" es tan probable
que casi siempre la elegirá. En textos con fórmulas muy repetidas, como los correos formales, los
modelos aciertan casi siempre, porque han visto esas fórmulas millones de veces.

### Contraejemplo: cuando no hay respuesta

Pide a un chatbot que complete "El autor del compendio _El Bestiario_ de Confluencia es...". No hay
ningún autor: el canon no lo dice. Pero detrás de "El autor de... es" lo más probable es un nombre
propio, así que el modelo puede escribir uno con toda naturalidad. La predicción funciona igual
cuando el dato existe y cuando no existe. Esto tiene nombre, [alucinación](../../glosario.md#a), y lo verás en su propia
lección.

## Pruébalo

Calcula unos 5 minutos.

1. **Con el teclado del móvil.** Abre una nota y escribe "El basilisco". Después, pulsa diez veces
   seguidas la sugerencia central del teclado.

   Obtendrás una frase que suena a castellano, pero que probablemente no dice nada con sentido. El
   teclado predice solo a partir de las últimas palabras y con muy poco entrenamiento. Un LLM hace
   lo mismo, pero teniendo en cuenta todo el texto anterior y con un entrenamiento enormemente
   mayor. La diferencia de escala es lo que convierte un juguete en una herramienta.

2. **Con un chatbot.** Un chatbot no te muestra sus probabilidades, pero puedes pedirle que complete
   una frase. Abre una conversación nueva y escribe:

   ```text
   Completa cada frase con la continuación que te parezca más natural, sin explicaciones:
   1. Quedo a la espera de su
   2. El basilisco petrifica con su
   3. El autor del compendio El Bestiario de Confluencia es
   ```

   Fíjate en las dos primeras: son las continuaciones más frecuentes. En la tercera, comprueba si se
   inventa un nombre o si te dice que no lo sabe. Si repites la petición en otra conversación nueva,
   puede que la tercera respuesta cambie.

## Resumen

- Un LLM genera texto prediciendo una y otra vez la siguiente palabra, a partir de todo el texto
  anterior.
- Las probabilidades las aprende durante el entrenamiento, con cantidades enormes de texto.
- En un chatbot, el modelo continúa el texto de la conversación con la respuesta del asistente.
- El modelo produce lo plausible, no lo comprobado: suele acertar, pero cuando le falta el dato
  sigue escribiendo igual de seguro.
- Elige con algo de azar entre las palabras probables, y por eso la misma pregunta puede dar
  respuestas distintas.

## Siguiente lección

[Tokens: cómo lee un LLM](05-tokens-como-lee-un-llm.md)
