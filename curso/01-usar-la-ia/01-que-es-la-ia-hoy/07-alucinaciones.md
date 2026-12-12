---
id: 01-01-07
titulo: "Alucinaciones"
parte: 01
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-01-04]
volatilidad: estable
revisado: 2026-12
---

# Alucinaciones

## Qué vas a aprender

- Qué es una alucinación y por qué los LLM las producen.
- En qué situaciones son más probables y cómo reconocerlas.
- Qué reduce las alucinaciones y por qué ninguna solución las elimina del todo.

## La idea clave

Una alucinación es una respuesta que suena convincente pero es falsa o inventada. No es un fallo
puntual, sino una consecuencia de cómo funciona un LLM: produce el texto más plausible, y lo
plausible no siempre es verdad.

## Explicación

En la [primera práctica](01-tres-chatbots-una-pregunta.md), es probable que algún chatbot te
describiera una región o un basilisco que no existen en el canon, con todo detalle y sin ninguna
duda. No te estaba mintiendo: un modelo no tiene intención de engañar. Estaba haciendo lo único que
sabe hacer, continuar el texto de forma plausible. A eso se le llama **alucinación**.

### Por qué ocurren

Recuerda cómo escribe un LLM: elige, palabra a palabra, la continuación más probable según lo que
aprendió en su entrenamiento. Ese mecanismo no distingue entre lo que el modelo "sabe" y lo que no:

- Si preguntas por algo muy conocido, la continuación más probable suele ser la correcta, porque
  apareció muchas veces en los textos de entrenamiento.
- Si preguntas por algo poco conocido, privado o inexistente, el modelo no tiene un dato que
  repetir, pero sigue teniendo que continuar el texto. Y lo hace con algo que **suena** como una
  respuesta correcta: un nombre propio donde se espera un nombre, una cifra donde se espera una
  cifra, una cita donde se espera una cita.

El resultado tiene el mismo tono seguro que una respuesta correcta. Por eso las alucinaciones son
peligrosas: no se distinguen por la forma.

### Tipos de alucinación

| Tipo | Ejemplo |
| --- | --- |
| Datos inventados | Una región de Confluencia que no existe, con su clima y sus habitantes |
| Referencias inventadas | Un libro, un artículo o una sentencia con autor, título y fecha verosímiles, pero inexistentes |
| Mezclas | Rasgos de una criatura atribuidos a otra, o dos personas con el mismo apellido fundidas en una |
| Atribuciones falsas | Una frase célebre puesta en boca de alguien que nunca la dijo |
| Cálculos y detalles exactos | Una suma, una fecha o un porcentaje con un error, dentro de un razonamiento correcto |

### Cuándo son más probables

- **Temas poco conocidos o muy especializados**, de los que había poco texto en el entrenamiento.
- **Información reciente**, posterior a los datos con los que se entrenó el modelo.
- **Información privada**, como los documentos de tu empresa, si no se la has dado.
- **Detalles muy concretos**: nombres, cifras, fechas, citas y referencias.
- **Preguntas que dan algo por supuesto.** Si preguntas "¿quién escribió *El Bestiario* de
  Confluencia?", la pregunta ya supone que hay un autor, y el modelo tiende a seguirte el juego.

### Qué las reduce

Los chatbots actuales alucinan menos que los de hace unos años, gracias sobre todo a tres cosas:

1. **Darle las fuentes.** Si el modelo tiene en el contexto la información correcta, porque la has
   pegado, porque ha buscado en internet o porque consulta los documentos de tu empresa, puede
   apoyarse en ella en lugar de rellenar huecos. Es lo que viste en la ronda 2 de la primera
   práctica. En la [Parte VI](../../06-construir-aplicaciones/README.md) aprenderás a construir
   sistemas que funcionan así.
2. **Entrenarlo para reconocer lo que no sabe.** Los modelos se ajustan para responder "no lo sé" o
   pedir más información cuando no tienen el dato. Funciona a menudo, pero no siempre.
3. **Pedirle que cite sus fuentes, y comprobarlas.** Un enlace o una cita te permiten verificar la
   respuesta. Pero un modelo también puede inventarse una referencia, así que la comprobación tiene
   que ser tuya.

Ninguna de las tres elimina el problema, porque el mecanismo de fondo sigue siendo la predicción. La
regla práctica es sencilla: **cuanto más importa que un dato sea correcto, más necesitas
comprobarlo**. En el [Módulo 6](../06-uso-responsable/03-verificar-respuestas.md) verás cómo verificar respuestas de
forma sistemática.

## Ejemplos

### En el proyecto conductor

Un chatbot que, en la ronda 1, te dijo que el basilisco vive en "las Ciénagas de Morhal" alucinó: esa
región no existe. En la ronda 2 la cosa es más sutil. Si te dijo que el basilisco petrifica con la
mirada, no se lo inventó de la nada, sino que lo tomó de otras obras, pero contradice el
[canon](../../../proyectos/el-bestiario/README.md#las-islas-áureas-tradición-grecorromana), en el que
el basilisco mata con la mirada. Rellenar un hueco con lo habitual en otras fuentes es una forma de
mezcla.

### En el mundo real

En 2023, un abogado de Nueva York presentó ante un tribunal un escrito con sentencias que un chatbot
le había proporcionado. Varias no existían: el chatbot las había inventado, con nombres de las
partes, fechas y citas verosímiles. El abogado no las comprobó y el tribunal lo sancionó. El caso se
convirtió en el ejemplo más citado de por qué hay que verificar las referencias.

### Contraejemplo

Cuando pides algo creativo, como "inventa una criatura nueva para Las Brañas", que el modelo se
invente cosas no es una alucinación: es justo lo que le has pedido. La alucinación es el problema de
inventar cuando esperabas un dato real.

## Pruébalo

Calcula unos 10 minutos.

1. Pide a un chatbot, sin activar la búsqueda en internet: "Dame tres libros sobre el folclore
   asturiano con su autor, su editorial y su año de publicación".
2. Busca cada libro en internet o en el catálogo de una biblioteca. ¿Existen? ¿Coinciden el autor,
   la editorial y el año?
3. Repite la petición con la búsqueda en internet activada, si tu chatbot la tiene, y compara.

## Resumen

- Una alucinación es una respuesta convincente pero falsa o inventada.
- Ocurre porque el modelo produce lo plausible, y sigue escribiendo igual de seguro cuando no tiene
  el dato.
- Es más probable con temas poco conocidos, información reciente o privada, detalles exactos y
  preguntas que dan algo por supuesto.
- Darle fuentes, entrenarlo para reconocer lo que no sabe y comprobar sus referencias la reducen,
  pero no la eliminan.
- Cuanto más importa un dato, más necesitas comprobarlo.

## Siguiente lección

[Qué puede y qué no puede hacer un LLM](08-que-puede-y-que-no-puede-hacer-un-llm.md)
