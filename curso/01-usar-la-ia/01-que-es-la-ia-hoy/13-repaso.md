---
id: 01-01-13
titulo: "Repaso: Qué es la IA hoy"
parte: 01
modulo: 01
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [01-01-00, 01-01-01, 01-01-02, 01-01-03, 01-01-04, 01-01-05, 01-01-06, 01-01-07, 01-01-08, 01-01-09, 01-01-10, 01-01-11, 01-01-12]
volatilidad: estable
revisado: 2026-12
---

# Repaso: Qué es la IA hoy

## Qué vas a repasar

- [Si nunca has usado un chatbot...](00-si-nunca-has-usado-un-chatbot.md): qué es un chatbot y cómo
  empezar a usarlo.
- [Tres chatbots, una pregunta](01-tres-chatbots-una-pregunta.md): comparar respuestas con y sin
  contexto.
- [De los sistemas simbólicos a la IA generativa](02-de-los-sistemas-simbolicos-a-la-ia-generativa.md):
  de escribir reglas a aprender de datos.
- [Tipos de IA](03-tipos-de-ia.md): cinco círculos, uno dentro de otro.
- [Predecir la siguiente palabra](04-predecir-la-siguiente-palabra.md): lo plausible no es lo
  verdadero.
- [Tokens: cómo lee un LLM](05-tokens-como-lee-un-llm.md): el modelo lee trozos de texto.
- [La ventana de contexto](06-la-ventana-de-contexto.md): lo que queda fuera no existe para el
  modelo.
- [Alucinaciones](07-alucinaciones.md): respuestas convincentes pero inventadas.
- [Qué puede y qué no puede hacer un LLM](08-que-puede-y-que-no-puede-hacer-un-llm.md): úsalo para
  transformar información, no como fuente.
- [Familias de modelos](09-familias-de-modelos.md): abiertos y cerrados, grandes y pequeños, de
  razonamiento y multimodales.
- [Quién es quién hoy](10-quien-es-quien-hoy.md): quién desarrolla los modelos y con qué estrategia.
- [Impacto en el trabajo](11-impacto-en-el-trabajo.md): la IA cambia tareas, no empleos completos.
- [Impacto en la sociedad](12-impacto-en-la-sociedad.md): un mapa de los efectos más allá del
  trabajo.

## La idea clave

Un LLM es un sistema que predice texto plausible a partir de lo que tiene en su ventana de contexto.
Ese único mecanismo explica lo que hace bien, como transformar lenguaje, y lo que hace mal, como dar
datos exactos que no tiene. Con este modelo mental puedes usar cualquier chatbot con criterio.

## Pruébalo

Responde a estas preguntas sin mirar las lecciones. Después comprueba tus respuestas en la sección
[Soluciones](#soluciones), al final de esta lección.

1. Abres una conversación nueva en un chatbot y le preguntas qué te pidió ayer. ¿Qué esperas que
   responda, si no tienes activada ninguna función de memoria, y por qué?
2. En la primera práctica, ¿por qué se pregunta por *El Bestiario* y no por algo conocido, como la
   capital de Francia?
3. ¿Cuál es la gran diferencia entre un sistema experto de los años 80 y un filtro de *spam* basado
   en aprendizaje automático?
4. Ordena de más general a más concreto: IA generativa, aprendizaje automático, LLM, inteligencia
   artificial, aprendizaje profundo.
5. Un chatbot completa "El basilisco petrifica con su..." con "mirada", aunque en el canon de *El
   Bestiario* el basilisco no petrifica. ¿Por qué elige esa palabra?
   - a) Porque ha comprobado la información en una base de datos de criaturas.
   - b) Porque es la continuación más frecuente en los textos con los que se entrenó.
   - c) Porque ha leído el canon de *El Bestiario* durante su entrenamiento.
6. ¿Por qué un LLM puede equivocarse al contar cuántas letras "r" tiene una palabra?
7. Llevas una hora en la misma conversación con un chatbot, comentando un contrato que pegaste al
   principio, y empieza a contradecirlo. ¿Qué crees que ha pasado y qué harías?
8. Un chatbot te da tres libros sobre folclore asturiano con autor, editorial y año. ¿Qué harías
   antes de citarlos en un trabajo?
9. ¿Cuándo **no** usarías un LLM sin herramientas como fuente de información? Da dos casos.
10. Tu empresa quiere clasificar miles de correos al día en "urgente" o "no urgente", y los datos no
    pueden salir de sus servidores. ¿Qué familia de modelo elegirías?
    - a) El modelo cerrado más grande, con razonamiento.
    - b) Un modelo abierto y pequeño, ejecutado en sus propios servidores.
    - c) Un modelo multimodal cerrado.
11. ¿Dónde consultarías la versión actual de un modelo y cómo se compara con otros?
12. Una persona traduce manuales técnicos. ¿La IA generativa sustituye su empleo? Razona tu respuesta
    pensando en tareas.
13. ¿Qué obliga a hacer el Reglamento europeo de IA cuando un contenido ha sido generado con IA?

### Reto final

Escribe una pregunta sobre *El Bestiario* que un chatbot responda bien solo si le das la
[premisa corta](../../../proyectos/el-bestiario/README.md#premisa-corta), y otra que, incluso con la
premisa, le haga rellenar huecos con información que no está en el canon. Pruébalas en dos chatbots
distintos y explica los resultados con los conceptos del módulo.

> **En tu empresa, esto es...**
> Diseñar preguntas de prueba para comprobar si un asistente responde con la información de tus
> documentos o se la inventa, antes de ponerlo a disposición de tus compañeros.

## Resumen

- Un LLM predice texto plausible a partir de lo que hay en su ventana de contexto, medida en *tokens*.
- Por eso transforma muy bien el lenguaje, pero puede alucinar cuando le falta un dato.
- Las herramientas del chatbot, como la búsqueda o los documentos, cambian lo que el modelo recibe.
- Elige el modelo por familia y por tu tarea, no por la marca ni por la comparativa de la semana.
- La IA cambia tareas en el trabajo y tiene efectos sociales que se tratan en el resto del curso.

## Siguiente lección

[Módulo 2. Chatbots y asistentes](../02-chatbots-y-asistentes/README.md)

## Soluciones

1. **No sabrá qué le pediste.** Una conversación nueva empieza con el contexto vacío, y el modelo no
   recuerda nada entre conversaciones. Si tuvieras activada la memoria, el chatbot podría añadir al
   contexto datos guardados de conversaciones anteriores.
2. **Porque ningún chatbot conoce *El Bestiario*.** Con una pregunta conocida, todos acertarían y no
   verías qué hace cada uno cuando le falta información: admitirlo, irse a otra obra o inventar.
3. **Quién pone las reglas.** En el sistema experto, las reglas las escriben personas expertas una a
   una. En el aprendizaje automático, el sistema aprende los patrones a partir de muchos ejemplos ya
   clasificados, incluidos algunos que a nadie se le habrían ocurrido.
4. **Inteligencia artificial, aprendizaje automático, aprendizaje profundo, IA generativa y LLM.**
   Cada uno es un caso más concreto del anterior.
5. **b).** El modelo elige la continuación más probable según sus textos de entrenamiento, y en ellos
   el basilisco que petrifica con la mirada es muy frecuente. La a) es falsa: un LLM no consulta
   bases de datos por sí solo. La c) también: *El Bestiario* se creó para este curso y no estaba en
   sus datos de entrenamiento.
6. **Porque no ve letras, sino *tokens*.** Una palabra se parte en trozos de varias letras, y el
   modelo trabaja con esos trozos, no con cada letra por separado.
7. **Es probable que el contrato haya quedado fuera de la ventana de contexto o se haya resumido.**
   Empezaría una conversación nueva y volvería a pegar el contrato, o solo la parte que necesito.
8. **Comprobar que existen**, buscándolos en internet o en el catálogo de una biblioteca, y que
   coinciden el autor, la editorial y el año. Las referencias son uno de los casos más típicos de
   alucinación.
9. Por ejemplo: **para datos exactos** que no puedes comprobar, como cifras, fechas o citas; **para
   hechos recientes**, posteriores a su fecha de corte; y **para información privada** que no le has
   dado. En los tres casos tiende a rellenar el hueco con algo plausible.
10. **b).** Es una tarea sencilla y repetitiva, en la que un modelo pequeño basta, y ejecutarlo en sus
    propios servidores cumple la restricción de privacidad. La a) es cara y lenta para algo tan
    sencillo, y además enviaría los datos fuera. La c) también enviaría los datos fuera, y no
    necesita entender imágenes ni otros tipos de contenido.
11. **En la web de la empresa que lo desarrolla**, para la versión vigente, y **en comparativas
    independientes**, como Artificial Analysis o LMArena, para compararlo. Para los modelos abiertos,
    también en repositorios como Hugging Face.
12. **Cambia sus tareas, más que sustituir su empleo.** La IA puede hacer un primer borrador de la
    traducción, pero sigue haciendo falta revisar la terminología técnica, mantener la coherencia y
    responder de la calidad. Su trabajo se desplaza hacia revisar y decidir, aunque es una de las
    profesiones más expuestas.
13. **Advertir de que el contenido ha sido generado o manipulado con IA.** Forma parte de las
    obligaciones de transparencia del reglamento, que también exige avisar cuando hablas con un
    chatbot.
