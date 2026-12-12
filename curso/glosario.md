# Glosario

Este glosario reúne los términos técnicos que aparecen en las lecciones del curso, con una
definición única y coherente para todo el curso. Si una lección usa un término que no está aquí, se
añade en la misma revisión.

## Cómo se organiza

- Los términos están en orden alfabético, agrupados por su letra inicial.
- Cada término indica su forma en castellano, su forma habitual en inglés y una definición breve.
- Si el sector usa el término en inglés (por ejemplo, *prompt* o *embedding*), la columna
  "Término" recoge esa forma en cursiva y la columna "En inglés" la repite.
- Si existe una traducción asentada (por ejemplo, "aprendizaje por refuerzo"), el término se
  ordena por la forma en castellano.
- La definición cabe en una o dos frases. El desarrollo completo está en la lección donde se
  explica el término.

<!--
Formato de cada letra. Añade la sección cuando aparezca el primer término que empiece por esa
letra, en orden alfabético con las demás:

### A

| Término | En inglés | Definición |
| --- | --- | --- |
| Aprendizaje por refuerzo | *Reinforcement learning* | Forma de aprendizaje en la que un agente aprende a actuar a partir de las recompensas que recibe del entorno. |
-->

## Términos

### A

| Término | En inglés | Definición |
| --- | --- | --- |
| Acción | *Action* | Paso de un flujo que deja algo hecho fuera de la plataforma, como añadir una fila a una hoja de cálculo o enviar un correo. |
| Agente | *Agent* | Sistema de IA que, para cumplir un encargo, decide por su cuenta varios pasos seguidos, cada uno a partir del resultado del anterior. |
| Agente de código | *Coding agent* | Agente que escribe un programa, lo ejecuta, lee los errores y lo corrige hasta que funciona. |
| Agente de navegador | *Browser agent* | Agente que usa páginas web como una persona: las abre, hace clic, escribe en los formularios y navega entre ellas. |
| Agente de uso del ordenador | *Computer-use agent* | Agente que trabaja con un ordenador completo, en la nube o el tuyo: maneja archivos y programas y puede ver la pantalla y usar el ratón y el teclado. |
| Alucinación | *Hallucination* | Respuesta de un modelo que suena convincente pero es falsa o inventada. Ocurre porque el modelo produce texto plausible aunque no tenga el dato. |
| Análisis de archivos | *File analysis* | Función de un *chatbot* que lee los documentos, imágenes u hojas de cálculo que le adjuntas y trabaja con ellos. Con los datos, los mejores ejecutan un programa para calcular. |
| Aprendizaje automático | *Machine learning* | Enfoque de la IA en el que la máquina aprende patrones a partir de ejemplos, en lugar de seguir reglas escritas por personas. |
| Aprendizaje profundo | *Deep learning* | Tipo de aprendizaje automático que usa redes neuronales de muchas capas. |
| Artefacto | *Artifact* | Nombre que dan algunos *chatbots* a su espacio de edición: un panel junto a la conversación con un documento, un programa o una aplicación que se puede editar y ver funcionar. |
| Automatización | *Automation* | Conjunto de pasos fijos que una plataforma ejecuta por ti cada vez que salta un disparador. A diferencia de un agente, no decide sus pasos. |

### B

| Término | En inglés | Definición |
| --- | --- | --- |
| Biblioteca de *prompts* | *Prompt library* | Colección ordenada de plantillas de *prompt* que ya sabes que funcionan, guardadas con su propósito y un ejemplo de resultado. |
| Bucle externo | *Outer loop* | Ciclo de alto nivel de un agente: planifica, revisa el resultado contra el encargo y decide si lo da por bueno o vuelve a trabajar. |
| Bucle interno | *Inner loop* | Ciclo que un agente repite en cada paso: observa lo que tiene, razona qué hacer y actúa con una herramienta. |
| Búsqueda web | *Web search* | Función de un *chatbot* que consulta páginas de internet y responde apoyándose en ellas, con enlaces a las fuentes. |

### C

| Término | En inglés | Definición |
| --- | --- | --- |
| Cadena de pensamiento | *Chain of thought* | Técnica que pide al modelo escribir su razonamiento paso a paso antes de dar la respuesta. Los modelos de razonamiento lo hacen por su cuenta. |
| *Chatbot* | *Chatbot* | Programa con el que conversas por escrito o por voz. Los actuales funcionan con un LLM. |
| Conector | *Connector* | Pieza de una plataforma de flujos que le permite trabajar con una aplicación concreta, con sus disparadores y acciones. |
| Contexto | *Context* | Información que recibe el modelo junto a tu pregunta, como la conversación anterior o un documento que has pegado, y en la que se apoya para responder. |
| Conversación temporal | *Temporary chat* | Conversación que no se guarda en el historial ni crea recuerdos en la memoria del *chatbot*. Algunos productos la llaman de incógnito. |

### D

| Término | En inglés | Definición |
| --- | --- | --- |
| Dato personal | *Personal data* | Cualquier información sobre una persona identificada o que se puede identificar, como su nombre, su teléfono, una foto o una combinación de datos que permite saber quién es. |
| *Deepfake* | *Deepfake* | Imagen, audio o vídeo generado o manipulado con IA para que parezca real, por ejemplo una persona diciendo algo que nunca dijo. |
| Delimitador | *Delimiter* | Marca, como unas etiquetas o comillas triples, que separa en un *prompt* el material de las instrucciones. |
| Disparador | *Trigger* | Suceso o momento que pone en marcha un flujo, como un formulario recibido o una hora fijada. |
| Dominio público | *Public domain* | Situación de una obra cuyos derechos de autor han caducado, de modo que cualquiera puede usarla. Las traducciones y ediciones modernas pueden tener derechos propios. |

### E

| Término | En inglés | Definición |
| --- | --- | --- |
| Ejecución | *Run*, *execution* | Cada vez que un flujo se pone en marcha y recorre sus pasos. La plataforma guarda un historial de ejecuciones. |
| Entrenamiento | *Training* | Proceso en el que un modelo ajusta su funcionamiento a partir de muchos ejemplos. Un LLM se entrena para predecir la siguiente palabra de enormes cantidades de texto. |
| Espacio de edición | *Canvas*, *artifacts* | Panel junto a la conversación donde vive el resultado que haces con el *chatbot*, como un documento o un programa, y que se edita en lugar de repetirse en cada respuesta. |

### F

| Término | En inglés | Definición |
| --- | --- | --- |
| Fecha de corte | *Knowledge cutoff* | Fecha hasta la que llegan los datos con los que se entrenó un modelo. El modelo no conoce lo ocurrido después, salvo que se lo des o lo busque. |
| *Few-shot* | *Few-shot* | Técnica que incluye en el *prompt* varios ejemplos del resultado esperado. Con un ejemplo se llama *one-shot*, y sin ninguno, *zero-shot*. |
| Flujo | *Workflow* | Descripción de una tarea en piezas que una plataforma puede ejecutar: un disparador, unos pasos y unas acciones. |
| Formato de salida | *Output format* | Forma que se pide a la respuesta del modelo: tipo de texto, longitud, tono y estructura. |

### G

| Término | En inglés | Definición |
| --- | --- | --- |
| Generación de imágenes | *Image generation* | Creación de una imagen nueva a partir de una descripción en texto, o modificación de una existente, por un modelo de IA. |

### H

| Término | En inglés | Definición |
| --- | --- | --- |
| Herramienta | *Tool* | Función externa que un chatbot o un agente puede usar para ampliar lo que hace el modelo, como buscar en internet, leer documentos o ejecutar código. |

### I

| Término | En inglés | Definición |
| --- | --- | --- |
| IA específica | *Narrow AI* | IA que hace bien una tarea o una familia de tareas concreta. Toda la IA que existe hoy es de este tipo. |
| IA general | *Artificial general intelligence (AGI)* | IA hipotética que igualaría a una persona en cualquier tarea intelectual. Hoy es un objetivo y un tema de debate, no una realidad. |
| IA generativa | *Generative AI* | Sistemas de IA que crean contenido nuevo, como texto, imágenes, música o código. |
| IA simbólica | *Symbolic AI* | Enfoque de la IA basado en reglas y símbolos escritos por personas. Dominó desde los años 50 hasta los 80. |
| Instrucciones personalizadas | *Custom instructions* | Texto fijo que un *chatbot* tiene en cuenta en todas tus conversaciones, o en las de un proyecto, para no repetir quién eres ni cómo quieres las respuestas. No cambian el modelo. |
| Inteligencia artificial (IA) | *Artificial intelligence (AI)* | Campo que busca que las máquinas hagan tareas que asociamos a la inteligencia humana. |
| Investigación profunda | *Deep research* | Función de un *chatbot* que, durante varios minutos, planifica, busca y lee muchas fuentes y entrega un informe con citas. Funciona como un agente. |
| Invierno de la IA | *AI winter* | Periodo de desencanto y menor financiación de la investigación en IA, tras unas expectativas que no se cumplieron. |
| Inyección de *prompt* | *Prompt injection* | Ataque que esconde instrucciones en un texto que va a leer un modelo, como una página web o un correo, para que las tome como órdenes. |

### L

| Término | En inglés | Definición |
| --- | --- | --- |
| Lectura lateral | *Lateral reading* | Técnica de verificación que consiste en salir de una página o de una respuesta y consultar otras fuentes sobre ese dato y sobre quien lo publica. |
| Lienzo | *Canvas* | Nombre que dan algunos *chatbots* a su espacio de edición. |
| LLM | *Large language model* | Modelo de lenguaje de gran tamaño, entrenado con cantidades enormes de texto. En castellano no hay una traducción asentada. Es el tipo de modelo que hay detrás de los *chatbots* actuales. |

### M

| Término | En inglés | Definición |
| --- | --- | --- |
| Marca de agua | *Watermark* | Señal, visible o invisible, que se añade a un contenido generado por IA para poder identificar su origen. |
| Memoria | *Memory* | Función de algunos chatbots que guarda datos sobre ti y los añade al contexto de cada conversación nueva. El modelo, por sí solo, no recuerda nada entre conversaciones. |
| Modelo | *Model* | Resultado del entrenamiento de un sistema de aprendizaje automático: el programa, con sus parámetros ajustados, que hace la tarea aprendida. |
| Modelo abierto | *Open-weight model* | Modelo cuyos parámetros publica la empresa que lo desarrolla, de forma que cualquiera puede descargarlo y ejecutarlo en sus propios equipos. |
| Modelo cerrado | *Closed model* | Modelo cuyos parámetros no se publican, y que solo puede usarse a través de los servicios de la empresa que lo desarrolla. |
| Modelo de lenguaje | *Language model* | Modelo que calcula qué palabra es probable que venga a continuación de un texto y lo usa para generar texto, palabra a palabra. |
| Modelo de razonamiento | *Reasoning model* | Modelo entrenado para escribir un razonamiento paso a paso antes de responder. Rinde mejor en problemas complejos, pero es más lento y caro. |
| Modelo multimodal | *Multimodal model* | Modelo que entiende o genera más de un tipo de contenido, como texto, imágenes, audio o vídeo. |
| Modo de voz | *Voice mode* | Forma de usar un *chatbot* conversando en voz alta, con respuestas habladas, en lugar de escribir. |

### O

| Término | En inglés | Definición |
| --- | --- | --- |
| Orquestador | *Orchestrator* | Agente que divide un encargo en partes, las encarga a subagentes y reúne y revisa sus resultados. |

### P

| Término | En inglés | Definición |
| --- | --- | --- |
| Parámetro | *Parameter* | Cada uno de los números que un modelo ajusta durante el entrenamiento. El tamaño de un modelo se mide por su número de parámetros. |
| Plantilla de *prompt* | *Prompt template* | *Prompt* reutilizable con partes fijas y huecos con nombre para lo que cambia en cada uso. |
| *Prompt* | *Prompt* | Texto con el que se le pide algo a un modelo. Incluye el mensaje y todo lo que el modelo recibe con él, como la conversación anterior, los documentos o las instrucciones guardadas. |
| Proyecto | *Project* | Espacio de un *chatbot* que agrupa las conversaciones de un tema y les da a todas los mismos documentos e instrucciones. Algunos productos lo llaman de otra forma, como cuaderno. |
| Punto de control humano | *Human-in-the-loop checkpoint* | Momento en que un agente o una automatización se detiene y espera a que una persona revise o confirme antes de seguir. |

### R

| Término | En inglés | Definición |
| --- | --- | --- |
| Red neuronal | *Neural network* | Modelo formado por muchas unidades sencillas conectadas en capas, que ajustan sus conexiones a partir de ejemplos. Se inspira de forma libre en el cerebro. |
| Rol | *Role* | Punto de vista o perfil desde el que se pide al modelo que responda, como "editor de una revista" o "técnico de soporte". |

### S

| Término | En inglés | Definición |
| --- | --- | --- |
| Sesgo | *Bias* | Tendencia sistemática de un modelo a favorecer o perjudicar a ciertos grupos o puntos de vista, normalmente aprendida de sus datos de entrenamiento. |
| Sesgo de automatización | *Automation bias* | Tendencia a dar por buena la respuesta de una máquina, incluso cuando los propios datos o la experiencia dicen otra cosa. |
| Sistema experto | *Expert system* | Programa de IA simbólica que aplica cientos o miles de reglas escritas por especialistas para resolver tareas acotadas, como un diagnóstico. |
| Subagente | *Subagent* | Agente al que un orquestador encarga una parte de una tarea, con su propio contexto, y que le devuelve un resultado resumido. |

### T

| Término | En inglés | Definición |
| --- | --- | --- |
| Tarea programada | *Scheduled task* | Petición que un *chatbot* ejecuta solo a una hora fijada, una vez o de forma periódica, y cuyo resultado te notifica. |
| *Token* | *Token* | Trozo de texto con el que trabaja un LLM: una palabra, parte de una palabra o un signo. Los límites y los precios de los modelos se miden en *tokens*. |
| *Transformer* | *Transformer* | Arquitectura de red neuronal presentada en 2017, muy eficaz con texto, sobre la que se construyen los LLM. |

### V

| Término | En inglés | Definición |
| --- | --- | --- |
| Ventana de contexto | *Context window* | Cantidad máxima de texto, medida en *tokens*, que un modelo puede leer de una vez, incluida toda la conversación. |
| Vocabulario | *Vocabulary* | Lista cerrada de *tokens* que conoce un modelo y con la que representa cualquier texto. |

---

[Índice del curso](../README.md)
