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
| Acción (Spark) | *Action* | En Spark, operación que pide un resultado, como contar, mostrar o escribir, y hace que se ejecuten todas las transformaciones pendientes. |
| Agente | *Agent* | Sistema de IA que, para cumplir un encargo, decide por su cuenta varios pasos seguidos, cada uno a partir del resultado del anterior. |
| Agente de código | *Coding agent* | Agente que escribe un programa, lo ejecuta, lee los errores y lo corrige hasta que funciona. |
| Agente de navegador | *Browser agent* | Agente que usa páginas web como una persona: las abre, hace clic, escribe en los formularios y navega entre ellas. |
| Agente de uso del ordenador | *Computer-use agent* | Agente que trabaja con un ordenador completo, en la nube o el tuyo: maneja archivos y programas y puede ver la pantalla y usar el ratón y el teclado. |
| Alucinación | *Hallucination* | Respuesta de un modelo que suena convincente pero es falsa o inventada. Ocurre porque el modelo produce texto plausible aunque no tenga el dato. |
| Análisis de archivos | *File analysis* | Función de un *chatbot* que lee los documentos, imágenes u hojas de cálculo que le adjuntas y trabaja con ellos. Con los datos, los mejores ejecutan un programa para calcular. |
| Ancho de banda | *Bandwidth* | Cantidad de datos que una memoria o una conexión puede entregar por segundo. En un LLM, el ancho de banda de la memoria pone un techo a los *tokens* por segundo. |
| API | *Application programming interface* | Conjunto de órdenes que un programa puede enviar a otro, a menudo a través de internet, para usar sus servicios; por ejemplo, para pedir una respuesta a un LLM. |
| Aprendizaje automático | *Machine learning* | Enfoque de la IA en el que la máquina aprende patrones a partir de ejemplos, en lugar de seguir reglas escritas por personas. |
| Aprendizaje profundo | *Deep learning* | Tipo de aprendizaje automático que usa redes neuronales de muchas capas. |
| Artefacto | *Artifact* | Nombre que dan algunos *chatbots* a su espacio de edición: un panel junto a la conversación con un documento, un programa o una aplicación que se puede editar y ver funcionar. |
| Automatización | *Automation* | Conjunto de pasos fijos que una plataforma ejecuta por ti cada vez que salta un disparador. A diferencia de un agente, no decide sus pasos. |

### B

| Término | En inglés | Definición |
| --- | --- | --- |
| Base de datos | *Database* | Programa que guarda datos organizados, normalmente en tablas, y responde a consultas sobre ellos. Las de las aplicaciones leen y escriben registros sueltos; las de análisis resumen muchas filas. |
| Biblioteca | *Library* | Código escrito por otros, listo para usarlo en tus programas sin escribirlo tú, como NumPy o el SDK de un proveedor. |
| Biblioteca de *prompts* | *Prompt library* | Colección ordenada de plantillas de *prompt* que ya sabes que funcionan, guardadas con su propósito y un ejemplo de resultado. |
| Big Data | *Big Data* | Datos que, por su volumen, su velocidad o su variedad, ya no se pueden procesar en un equipo en un tiempo razonable. |
| *Broker* | *Broker* | Cada uno de los servidores de un clúster de Kafka. Guarda las particiones de los *topics*, recibe los mensajes de los productores y los entrega a los consumidores. |
| Bucle externo | *Outer loop* | Ciclo de alto nivel de un agente: planifica, revisa el resultado contra el encargo y decide si lo da por bueno o vuelve a trabajar. |
| Bucle interno | *Inner loop* | Ciclo que un agente repite en cada paso: observa lo que tiene, razona qué hacer y actúa con una herramienta. |
| Búsqueda web | *Web search* | Función de un *chatbot* que consulta páginas de internet y responde apoyándose en ellas, con enlaces a las fuentes. |

### C

| Término | En inglés | Definición |
| --- | --- | --- |
| Caché de claves y valores | *KV cache* | Memoria en la que un modelo de lenguaje guarda, de cada *token* ya procesado, los vectores que necesita para generar los siguientes. Crece con el contexto y con cada conversación simultánea. |
| Cadena de pensamiento | *Chain of thought* | Técnica que pide al modelo escribir su razonamiento paso a paso antes de dar la respuesta. Los modelos de razonamiento lo hacen por su cuenta. |
| Calidad del dato | *Data quality* | Grado en que unos datos sirven para su uso: están completos, son válidos, no se repiten, son coherentes entre sí y están al día. Se comprueba con reglas en el *pipeline*. |
| Característica | *Feature* | Dato ya calculado sobre aquello que un modelo predice, como la racha de derrotas de un grupo, que el modelo recibe como entrada. Se calcula igual para entrenar y en producción. |
| *Chatbot* | *Chatbot* | Programa con el que conversas por escrito o por voz. Los actuales funcionan con un LLM. |
| Clase | *Class* | Molde que define qué datos (atributos) y qué operaciones (métodos) tienen los objetos de un tipo, como una criatura o un pedido. |
| Clúster | *Cluster* | Grupo de máquinas conectadas que trabajan juntas como un solo sistema. Cada máquina es un nodo. |
| Código abierto | *Open source* | Software cuya licencia permite usarlo, estudiarlo, modificarlo y redistribuirlo para cualquier fin, también comercial, como Apache 2.0 o MIT. No lo es el código visible con restricciones de uso. |
| Código de estado | *Status code* | Número de tres cifras con el que un servidor HTTP indica el resultado de una petición: 2xx si fue bien, 4xx si el error está en la petición y 5xx si está en el servidor. |
| Cola | *Queue* | Lista de trabajos pendientes, en orden de llegada, de la que los *workers* van sacando trabajos. Desacopla a quien pide un trabajo de quien lo hace. |
| Cola de mensajes | *Message queue* | Servicio que guarda mensajes hasta que un consumidor los procesa y los confirma; entonces desaparecen. Reparte trabajos entre *workers*, con reintentos y prioridades. RabbitMQ es la más usada. |
| *Commit* | *Commit* | Instantánea del estado de un proyecto guardada en el historial de Git, con un mensaje, una autoría, una fecha y un identificador único. |
| Conector | *Connector* | Pieza de una plataforma de flujos que le permite trabajar con una aplicación concreta, con sus disparadores y acciones. |
| Conflicto | *Merge conflict* | Situación en la que dos ramas cambiaron las mismas líneas y Git no puede decidir solo cuál conservar. Se resuelve editando el fichero. |
| Consumidor | *Consumer* | Programa que lee mensajes de uno o varios *topics* de Kafka y confirma por qué *offset* va en cada partición. |
| Contenedor | *Container* | Programa en ejecución aislado del resto del equipo, creado a partir de una imagen, con sus propios ficheros, red y procesos. Comparte el núcleo del sistema del anfitrión. |
| Contexto | *Context* | Información que recibe el modelo junto a tu pregunta, como la conversación anterior o un documento que has pegado, y en la que se apoya para responder. |
| Control de versiones | *Version control* | Forma de guardar el historial de un proyecto como una serie de versiones, para ver qué cambió, volver atrás y trabajar en paralelo. Git es la herramienta más usada. |
| Controlador | *Driver* | Programa del sistema operativo que sabe comunicarse con un dispositivo concreto, como una GPU. Cada versión soporta unos dispositivos y unas versiones del software que va encima. |
| Conversación temporal | *Temporary chat* | Conversación que no se guarda en el historial ni crea recuerdos en la memoria del *chatbot*. Algunos productos la llaman de incógnito. |
| Corpus | *Corpus* | Colección de textos reunida para analizarlos, normalmente con datos de cada texto, como su fuente o su idioma. |
| Correlación | *Correlation* | Número entre -1 y 1 que mide si dos columnas de datos suben y bajan juntas (cerca de 1), en sentidos opuestos (cerca de -1) o sin relación lineal (cerca de 0). No indica que una cause la otra. |
| CPU | *Central processing unit* | Procesador principal de un ordenador. Tiene pocos núcleos, muy rápidos y versátiles, y ejecuta cualquier tarea, una detrás de otra. |
| CSV | *Comma-separated values* | Formato de texto para tablas: una línea por fila, con los valores separados por comas. No guarda tipos ni listas. |
| Cuantización | *Quantization* | Conversión de los pesos de un modelo ya entrenado a un formato con menos bits, normalmente enteros, para que ocupe menos memoria y vaya más rápido, con poca pérdida de calidad. |
| CUDA | *CUDA* | Plataforma de NVIDIA para usar sus GPU en cálculos generales, no solo gráficos. Casi todo el software de IA se ha construido sobre ella. |

### D

| Término | En inglés | Definición |
| --- | --- | --- |
| DAG | *Directed acyclic graph* | Grafo dirigido y sin ciclos: un conjunto de tareas unidas por flechas que indican qué debe terminar antes de empezar otra. Es la forma en que un orquestador describe un *pipeline*. |
| *Data lake* | *Data lake* | Almacenamiento barato en el que se guardan datos de cualquier tipo tal como llegan, en ficheros, para usarlos después: tablas en Parquet, JSON, imágenes o textos. |
| *Data warehouse* | *Data warehouse* | Almacén de datos para análisis: guarda tablas limpias y con esquema, normalmente por columnas, y responde con SQL a consultas sobre muchas filas. |
| *DataFrame* | *DataFrame* | Tabla de datos con columnas con nombre y tipo. En pandas está en la memoria de un proceso; en Spark está repartida en particiones y se calcula de forma perezosa. |
| Dato personal | *Personal data* | Cualquier información sobre una persona identificada o que se puede identificar, como su nombre, su teléfono, una foto o una combinación de datos que permite saber quién es. |
| *Deepfake* | *Deepfake* | Imagen, audio o vídeo generado o manipulado con IA para que parezca real, por ejemplo una persona diciendo algo que nunca dijo. |
| Delimitador | *Delimiter* | Marca, como unas etiquetas o comillas triples, que separa en un *prompt* el material de las instrucciones. |
| Dependencia | *Dependency* | Biblioteca de terceros que necesita un proyecto para funcionar. Puede tener a su vez sus propias dependencias. |
| Depurador | *Debugger* | Herramienta que ejecuta un programa bajo control para detenerlo, avanzar línea a línea e inspeccionar el valor de las variables. |
| Derivada | *Derivative* | Ritmo al que cambia una función cuando cambia su entrada: la pendiente de su gráfica en un punto. Su signo indica si la función sube o baja. |
| Descenso de gradiente | *Gradient descent* | Método para ajustar los parámetros de un modelo que, paso a paso, los mueve un poco en la dirección contraria al gradiente de la función de pérdida. Es la base del entrenamiento de casi todos los modelos actuales. |
| Desviación típica | *Standard deviation* | Medida de cuánto se separan los valores de una columna de su media, en las mismas unidades que los datos. |
| *Diff* | *Diff* | Formato que muestra las diferencias entre dos versiones de un texto, línea a línea: lo añadido, con un más, y lo borrado, con un menos. |
| Disparador | *Trigger* | Suceso o momento que pone en marcha un flujo, como un formulario recibido o una hora fijada. |
| Distribución de probabilidad | *Probability distribution* | Reparto de la probabilidad entre todos los resultados posibles de algo. Las probabilidades son positivas y suman 1. |
| Docker Compose | *Docker Compose* | Herramienta que describe varios contenedores, con sus volúmenes, puertos y variables, en un fichero `compose.yaml`, y los arranca juntos. |
| Dockerfile | *Dockerfile* | Fichero de texto con las instrucciones para construir una imagen, una por línea. |
| Dominio público | *Public domain* | Situación de una obra cuyos derechos de autor han caducado, de modo que cualquiera puede usarla. Las traducciones y ediciones modernas pueden tener derechos propios. |
| *Driver* | *Driver* | En Spark, el proceso que ejecuta tu programa, construye el plan y reparte las tareas entre los ejecutores. |

### E

| Término | En inglés | Definición |
| --- | --- | --- |
| Ejecución | *Run*, *execution* | Cada vez que un flujo se pone en marcha y recorre sus pasos. La plataforma guarda un historial de ejecuciones. |
| Ejecutor | *Executor* | En Spark, proceso que ejecuta sobre sus particiones las tareas que le manda el *driver*, y puede guardar datos en memoria. |
| ELT | *Extract, Load, Transform* | Forma de *pipeline* que carga los datos tal como vienen y los transforma después dentro del destino, normalmente con SQL. |
| Entorno virtual | *Virtual environment* | Instalación de Python aislada para un solo proyecto, con sus propias bibliotecas, que no interfiere con otros proyectos ni con el sistema. |
| Entrenamiento | *Training* | Proceso en el que un modelo ajusta su funcionamiento a partir de muchos ejemplos. Un LLM se entrena para predecir la siguiente palabra de enormes cantidades de texto. |
| Escalado horizontal | *Horizontal scaling* | Aumentar la capacidad de un sistema añadiendo más máquinas que trabajan juntas. |
| Escalado vertical | *Vertical scaling* | Aumentar la capacidad de un sistema con una máquina más grande: más memoria, más núcleos o más disco. |
| Espacio de edición | *Canvas*, *artifacts* | Panel junto a la conversación donde vive el resultado que haces con el *chatbot*, como un documento o un programa, y que se edita en lugar de repetirse en cada respuesta. |
| Esquema de datos | *Data schema* | Lista de las columnas de una tabla o un fichero, con el tipo de cada una. No confundir con el esquema JSON, que describe la forma de un documento JSON. |
| Esquema JSON | *JSON Schema* | Descripción estándar de la forma que deben tener unos datos JSON: qué propiedades tienen, de qué tipo y cuáles son obligatorias. Se usa, por ejemplo, para describir los parámetros de una herramienta a un LLM. |
| Estandarización | *Standardization* | Forma de escalar una columna de datos restándole su media y dividiéndola por su desviación típica. El resultado dice cuántas desviaciones típicas se aleja cada valor de la media. |
| ETL | *Extract, Transform, Load* | Forma de *pipeline* que transforma los datos en un programa aparte antes de cargarlos, de modo que al destino solo llegan datos limpios. |
| Evaluación perezosa | *Lazy evaluation* | Forma de trabajar en la que las operaciones se anotan en un plan y no se calculan hasta que se pide un resultado. |
| Evento | *Event* | Registro de algo que ha ocurrido, con su hora y sus datos, como el final de un encuentro. No se modifica: si algo cambia, se publica otro evento. |
| Excepción | *Exception* | Aviso que lanza un programa cuando algo sale mal, con el tipo de error y el punto donde ocurrió. Si nadie la captura, el programa se detiene. |

### F

| Término | En inglés | Definición |
| --- | --- | --- |
| Fecha de corte | *Knowledge cutoff* | Fecha hasta la que llegan los datos con los que se entrenó un modelo. El modelo no conoce lo ocurrido después, salvo que se lo des o lo busque. |
| *Few-shot* | *Few-shot* | Técnica que incluye en el *prompt* varios ejemplos del resultado esperado. Con un ejemplo se llama *one-shot*, y sin ninguno, *zero-shot*. |
| Fichero de bloqueo | *Lockfile* | Fichero que fija la versión exacta de todas las dependencias de un proyecto, para que se instalen siempre las mismas. |
| Flujo | *Workflow* | Descripción de una tarea en piezas que una plataforma puede ejecutar: un disparador, unos pasos y unas acciones. |
| Formato columnar | *Columnar format* | Forma de guardar una tabla en la que los valores de cada columna van juntos. Comprime mejor y permite leer solo las columnas necesarias, lo que conviene al análisis. |
| Formato de salida | *Output format* | Forma que se pide a la respuesta del modelo: tipo de texto, longitud, tono y estructura. |
| *Framework* | *Framework* | Biblioteca que da la estructura para construir algo. Un *framework* de IA, como PyTorch, ofrece las operaciones y capas para construir, entrenar y ejecutar modelos, en CPU o GPU. |
| Función | *Function* | Trozo de programa con nombre que recibe unos datos, hace un trabajo y devuelve un resultado; se escribe una vez y se usa tantas veces como haga falta. |
| Función de pérdida | *Loss function* | Función que mide cuánto se equivoca un modelo con unos datos. Entrenar un modelo es ajustar sus parámetros para hacerla lo más pequeña posible. |
| Fusión | *Merge* | Operación que lleva los cambios de una rama a otra. Si las dos cambiaron las mismas líneas, se produce un conflicto. |

### G

| Término | En inglés | Definición |
| --- | --- | --- |
| Garantía de entrega | *Delivery guarantee* | Lo que promete un sistema sobre cuántas veces se procesa cada mensaje: como mucho una vez (puede perder), al menos una vez (puede repetir) o exactamente una vez. |
| Generación de imágenes | *Image generation* | Creación de una imagen nueva a partir de una descripción en texto, o modificación de una existente, por un modelo de IA. |
| GPU | *Graphics processing unit* | Procesador con miles de núcleos sencillos que hacen cálculos en paralelo. Nació para los gráficos y es la pieza clave para entrenar y ejecutar modelos de IA. |
| Gradiente | *Gradient* | Vector con las derivadas de una función respecto a cada una de sus variables. Apunta en la dirección en la que la función sube más deprisa. |
| Grupo de consumidores | *Consumer group* | Consumidores de Kafka con el mismo nombre de grupo, que se reparten las particiones de un *topic*: cada partición la lee uno solo. Cada grupo lleva su propia posición. |

### H

| Término | En inglés | Definición |
| --- | --- | --- |
| Hadoop | *Hadoop* | Conjunto de herramientas de código abierto para guardar y procesar datos en clústeres de máquinas baratas: HDFS, MapReduce y YARN. |
| HDFS | *Hadoop Distributed File System* | Sistema de ficheros de Hadoop. Parte cada fichero en bloques y guarda varias copias de cada bloque en máquinas distintas. |
| Herramienta | *Tool* | Función externa que un chatbot o un agente puede usar para ampliar lo que hace el modelo, como buscar en internet, leer documentos o ejecutar código. |
| HTTP | *Hypertext Transfer Protocol* | Protocolo con el que un cliente envía peticiones a un servidor y recibe respuestas. Lo usan la web y las API. |

### I

| Término | En inglés | Definición |
| --- | --- | --- |
| IA específica | *Narrow AI* | IA que hace bien una tarea o una familia de tareas concreta. Toda la IA que existe hoy es de este tipo. |
| IA general | *Artificial general intelligence (AGI)* | IA hipotética que igualaría a una persona en cualquier tarea intelectual. Hoy es un objetivo y un tema de debate, no una realidad. |
| IA generativa | *Generative AI* | Sistemas de IA que crean contenido nuevo, como texto, imágenes, música o código. |
| IA simbólica | *Symbolic AI* | Enfoque de la IA basado en reglas y símbolos escritos por personas. Dominó desde los años 50 hasta los 80. |
| Idempotencia | *Idempotency* | Propiedad de una operación que, ejecutada varias veces con los mismos datos, deja el mismo resultado que ejecutada una vez. Permite reintentar un paso sin miedo. |
| Imagen | *Image* | Plantilla de solo lectura con los ficheros de un sistema mínimo, las bibliotecas y el programa, a partir de la cual se crean contenedores. Se construye en capas. |
| Inferencia | *Inference* | Uso de un modelo ya entrenado para obtener una respuesta o una predicción. Cada vez que escribes a un chatbot, el modelo hace inferencia. |
| Instrucciones personalizadas | *Custom instructions* | Texto fijo que un *chatbot* tiene en cuenta en todas tus conversaciones, o en las de un proyecto, para no repetir quién eres ni cómo quieres las respuestas. No cambian el modelo. |
| Inteligencia artificial (IA) | *Artificial intelligence (AI)* | Campo que busca que las máquinas hagan tareas que asociamos a la inteligencia humana. |
| Intérprete | *Interpreter* | Programa que lee el código escrito en un lenguaje como Python y lo ejecuta instrucción a instrucción. |
| Investigación profunda | *Deep research* | Función de un *chatbot* que, durante varios minutos, planifica, busca y lee muchas fuentes y entrega un informe con citas. Funciona como un agente. |
| Invierno de la IA | *AI winter* | Periodo de desencanto y menor financiación de la investigación en IA, tras unas expectativas que no se cumplieron. |
| Inyección de *prompt* | *Prompt injection* | Ataque que esconde instrucciones en un texto que va a leer un modelo, como una página web o un correo, para que las tome como órdenes. |

### J

| Término | En inglés | Definición |
| --- | --- | --- |
| JSON | *JavaScript Object Notation* | Formato de texto para guardar e intercambiar datos estructurados, con listas y pares de clave y valor. Es el formato habitual de las API. |
| JSON Lines | *JSON Lines* | Formato de texto con un registro JSON completo en cada línea. Permite añadir registros al final y leerlos de uno en uno. |

### K

| Término | En inglés | Definición |
| --- | --- | --- |
| Kafka | *Apache Kafka* | Plataforma de código abierto que guarda flujos de eventos en registros de solo anexado, repartidos en particiones y replicados en un clúster, para que muchos programas los escriban y los lean. |
| KRaft | *Kafka Raft* | Forma en que Kafka guarda los datos de su propio clúster (*topics*, particiones, líderes) con un grupo de controladores, sin ZooKeeper. Es la única desde Kafka 4.0. |

### L

| Término | En inglés | Definición |
| --- | --- | --- |
| *Lakehouse* | *Lakehouse* | Arquitectura que guarda los datos en ficheros abiertos, como en un *data lake*, y añade encima un formato de tabla que permite tratarlos con SQL, cambios y versiones, como en un *data warehouse*. |
| Latencia | *Latency* | Tiempo que pasa desde que se pide algo hasta que llega la respuesta. En un LLM se distingue la latencia hasta el primer *token* y hasta la respuesta completa. |
| Lectura lateral | *Lateral reading* | Técnica de verificación que consiste en salir de una página o de una respuesta y consultar otras fuentes sobre ese dato y sobre quien lo publica. |
| Líder | *Leader* | Réplica de una partición de Kafka que recibe las escrituras y las lecturas. Las demás réplicas la copian, y si su *broker* cae, una de ellas pasa a ser la líder. |
| Lienzo | *Canvas* | Nombre que dan algunos *chatbots* a su espacio de edición. |
| LLM | *Large language model* | Modelo de lenguaje de gran tamaño, entrenado con cantidades enormes de texto. En castellano no hay una traducción asentada. Es el tipo de modelo que hay detrás de los *chatbots* actuales. |

### M

| Término | En inglés | Definición |
| --- | --- | --- |
| MapReduce | *MapReduce* | Modelo de procesamiento distribuido en tres fases: mapeo de cada trozo de los datos, mezcla de los resultados por clave y reducción de cada clave. |
| Máquina virtual | *Virtual machine* | Ordenador simulado por software, con su propio sistema operativo completo, que se ejecuta dentro de otro. |
| Marca de agua | *Watermark* | Señal, visible o invisible, que se añade a un contenido generado por IA para poder identificar su origen. |
| Marca de agua (*streaming*) | *Watermark* | En un flujo, la hora de evento hasta la que se da por hecho que ya han llegado todos los eventos: la más alta vista menos un margen. Decide cuándo se cierra una ventana. |
| Matriz | *Matrix* | Tabla de números con filas y columnas. Multiplicar una matriz por un vector calcula el producto escalar de cada fila con el vector; las capas de una red neuronal funcionan así. |
| Memoria | *Memory* | Función de algunos chatbots que guarda datos sobre ti y los añade al contexto de cada conversación nueva. El modelo, por sí solo, no recuerda nada entre conversaciones. |
| Memoria unificada | *Unified memory* | Memoria única que comparten la CPU y la GPU de un equipo, sin VRAM separada. Permite que la GPU use casi toda la memoria del equipo. |
| Modelo | *Model* | Resultado del entrenamiento de un sistema de aprendizaje automático: el programa, con sus parámetros ajustados, que hace la tarea aprendida. |
| Modelo abierto | *Open-weight model* | Modelo cuyos parámetros publica la empresa que lo desarrolla, de forma que cualquiera puede descargarlo y ejecutarlo en sus propios equipos. |
| Modelo cerrado | *Closed model* | Modelo cuyos parámetros no se publican, y que solo puede usarse a través de los servicios de la empresa que lo desarrolla. |
| Modelo de lenguaje | *Language model* | Modelo que calcula qué palabra es probable que venga a continuación de un texto y lo usa para generar texto, palabra a palabra. |
| Modelo de razonamiento | *Reasoning model* | Modelo entrenado para escribir un razonamiento paso a paso antes de responder. Rinde mejor en problemas complejos, pero es más lento y caro. |
| Modelo multimodal | *Multimodal model* | Modelo que entiende o genera más de un tipo de contenido, como texto, imágenes, audio o vídeo. |
| Modo de voz | *Voice mode* | Forma de usar un *chatbot* conversando en voz alta, con respuestas habladas, en lugar de escribir. |
| Motor de inferencia | *Inference engine* | Programa especializado en ejecutar modelos ya entrenados lo más deprisa posible, como llama.cpp o vLLM. No sirve para entrenar. |

### N

| Término | En inglés | Definición |
| --- | --- | --- |
| Nodo | *Node* | Cada una de las máquinas de un clúster. |
| *Notebook* | *Notebook* | Documento que mezcla celdas de código, sus resultados y texto, y en el que las celdas se ejecutan una a una. El formato más extendido es el de Jupyter. |
| NPU | *Neural processing unit* | Procesador de bajo consumo, dentro del chip de portátiles y móviles, hecho para ejecutar modelos de IA pequeños gastando poca energía. |

### O

| Término | En inglés | Definición |
| --- | --- | --- |
| *Offset* | *Offset* | Número de orden de un mensaje dentro de su partición, que empieza en 0. Un consumidor recuerda por dónde va confirmando un *offset*. |
| Orquestador | *Orchestrator* | Agente que divide un encargo en partes, las encarga a subagentes y reúne y revisa sus resultados. |
| Orquestador de *pipelines* | *Workflow orchestrator* | Programa que ejecuta las tareas de un *pipeline* en el orden de su DAG, a la hora programada, con reintentos, avisos y un registro de cada ejecución. |

### P

| Término | En inglés | Definición |
| --- | --- | --- |
| Palabra vacía | *Stop word* | Palabra muy frecuente que no aporta significado al analizar un texto, como un artículo o una preposición. |
| Parámetro | *Parameter* | Cada uno de los números que un modelo ajusta durante el entrenamiento. El tamaño de un modelo se mide por su número de parámetros. |
| Parquet | *Parquet* | Formato de fichero columnar y abierto, el más usado para tablas de datos. Guarda el esquema, comprime por columnas y deja leer solo algunas columnas. |
| Partición | *Partition* | Trozo de un conjunto de datos que se procesa por separado, en una tarea. También, cada carpeta en que se divide una tabla guardada en ficheros. En Kafka, cada uno de los registros de solo anexado en que se divide un *topic*, con su propio orden. |
| *Pipeline* de datos | *Data pipeline* | Secuencia de pasos, escrita como programa, que extrae datos de unas fuentes, los transforma y comprueba, y los carga en un destino. Se puede ejecutar de nuevo y da el mismo resultado. |
| Plantilla de *prompt* | *Prompt template* | *Prompt* reutilizable con partes fijas y huecos con nombre para lo que cambia en cada uso. |
| Precisión numérica | *Numerical precision* | Formato con el que se guarda cada número, como FP32, BF16 o INT8. Decide cuántos bytes ocupa cada parámetro y con cuánta exactitud se guarda. |
| Procesamiento distribuido | *Distributed processing* | Procesar datos repartiendo el trabajo entre varias máquinas, cada una con una parte de los datos, y juntando después los resultados. |
| Procesamiento por lotes | *Batch processing* | Forma de procesar muchos trabajos juntos, cuando nadie espera cada resultado. Aprovecha mejor el hardware y, con las API por lotes de los proveedores, cuesta menos. |
| Producto escalar | *Dot product* | Operación entre dos vectores que multiplica sus componentes posición a posición y suma los resultados. Es grande cuando los dos vectores son altos en las mismas posiciones, y sirve también para ponderar datos con pesos. |
| Productor | *Producer* | Programa que escribe mensajes en un *topic* de Kafka, con una clave opcional que decide su partición. |
| Programa | *Program* | Lista de instrucciones escritas en un lenguaje de programación, sin ambigüedades, que un ordenador sigue al pie de la letra. |
| *Prompt* | *Prompt* | Texto con el que se le pide algo a un modelo. Incluye el mensaje y todo lo que el modelo recibe con él, como la conversación anterior, los documentos o las instrucciones guardadas. |
| *Prompt* de sistema | *System prompt* | Instrucciones que una aplicación da al modelo al principio de cada conversación, con el rol `system`, para fijar su comportamiento, su tono o sus límites. La persona usuaria no las ve. |
| Proyecto | *Project* | Espacio de un *chatbot* que agrupa las conversaciones de un tema y les da a todas los mismos documentos e instrucciones. Algunos productos lo llaman de otra forma, como cuaderno. |
| Prueba automática | *Automated test* | Función que ejecuta una parte de un programa y comprueba que el resultado es el esperado, para detectar errores cada vez que el código cambia. |
| Puerto | *Port* | Número que identifica un servicio de red dentro de un equipo, como el 11434 de Ollama. Dos programas no pueden escuchar en el mismo puerto a la vez. |
| *Pull request* | *Pull request* | Petición para fusionar una rama en otra que permite revisar los cambios antes. Algunas plataformas la llaman *merge request*. |
| Punto de control humano | *Human-in-the-loop checkpoint* | Momento en que un agente o una automatización se detiene y espera a que una persona revise o confirme antes de seguir. |
| Punto de ruptura | *Breakpoint* | Marca en una línea de código en la que el depurador detiene el programa antes de ejecutarla. |

### R

| Término | En inglés | Definición |
| --- | --- | --- |
| RabbitMQ | *RabbitMQ* | Cola de mensajes de código abierto muy extendida, con enrutado de mensajes por tipo, prioridades y reintentos. Desde la versión 3.9 tiene también *streams*, registros que se pueden releer. |
| Rama | *Branch* | Línea de desarrollo independiente dentro de un repositorio, que permite trabajar en un cambio sin tocar la versión principal hasta fusionarlo. |
| Red neuronal | *Neural network* | Modelo formado por muchas unidades sencillas conectadas en capas, que ajustan sus conexiones a partir de ejemplos. Se inspira de forma libre en el cerebro. |
| Reequilibrio | *Rebalance* | Nuevo reparto de las particiones entre los consumidores de un grupo, cuando uno entra o sale. |
| Registro de imágenes | *Container registry* | Servidor que guarda imágenes para compartirlas y descargarlas, como Docker Hub. |
| Registro de solo anexado | *Append-only log* | Secuencia de mensajes en la que solo se añade al final y nada se modifica. Cada mensaje tiene su posición, y cada lector puede leer desde la que quiera. |
| Réplica | *Replica* | Cada copia de una partición de Kafka, en un *broker* distinto. Una es la líder; las demás la copian para que no se pierdan datos si un *broker* cae. |
| Repositorio | *Repository* | Carpeta de un proyecto junto con todo su historial de versiones. |
| Repositorio remoto | *Remote* | Copia de un repositorio en otro sitio, normalmente un servidor, con la que se sincroniza el repositorio local para compartir el trabajo. |
| Retraso del consumidor | *Consumer lag* | Mensajes que a un grupo de consumidores le faltan por leer: la diferencia entre el último *offset* de cada partición y el que ha confirmado. Si crece sin parar, el grupo no da abasto. |
| Rol | *Role* | Punto de vista o perfil desde el que se pide al modelo que responda, como "editor de una revista" o "técnico de soporte". |
| Ruta | *Path* | Dirección de un fichero o una carpeta. Es absoluta si empieza en la raíz del disco, y relativa si parte de la carpeta en la que estás. |

### S

| Término | En inglés | Definición |
| --- | --- | --- |
| SDK | *Software development kit* | Biblioteca oficial que ofrece un servicio para usarlo desde un lenguaje de programación, como el SDK de Python de un proveedor de LLM. |
| Secreto | *Secret* | Dato que da acceso a algo, como una clave de API o una contraseña. Nunca se escribe en el código ni se guarda en el historial de un repositorio. |
| Semilla | *Seed* | Número inicial de un generador de números pseudoaleatorios. Con la misma semilla y la misma versión del generador, se obtiene siempre la misma secuencia. |
| Servicio gestionado | *Managed service* | Forma de usar un programa en la que un proveedor lo instala, lo ejecuta y lo mantiene por ti, normalmente en la nube, a cambio de un pago por uso o por suscripción. |
| Sesgo | *Bias* | Tendencia sistemática de un modelo a favorecer o perjudicar a ciertos grupos o puntos de vista, normalmente aprendida de sus datos de entrenamiento. |
| Sesgo de automatización | *Automation bias* | Tendencia a dar por buena la respuesta de una máquina, incluso cuando los propios datos o la experiencia dicen otra cosa. |
| *Shuffle* | *Shuffle* | Paso de un trabajo distribuido que vuelve a repartir los datos entre las particiones según una clave, moviéndolos entre procesos o máquinas. |
| Similitud del coseno | *Cosine similarity* | Medida del parecido entre dos vectores según el ángulo que forman, sin tener en cuenta su longitud. Vale 1 si apuntan en la misma dirección, 0 si son perpendiculares y -1 si apuntan en sentidos opuestos. |
| Sistema experto | *Expert system* | Programa de IA simbólica que aplica cientos o miles de reglas escritas por especialistas para resolver tareas acotadas, como un diagnóstico. |
| Softmax | *Softmax* | Función que convierte un vector de puntuaciones cualesquiera en una distribución de probabilidad, con la exponencial y una división por la suma. Los LLM la usan para obtener la probabilidad de cada posible *token* siguiente. |
| Spark | *Apache Spark* | Motor de código abierto para procesar grandes volúmenes de datos en un clúster, con *DataFrames*, SQL y *streaming*, que trabaja en memoria. |
| SQL | *Structured Query Language* | Lenguaje declarativo para consultar y modificar tablas de datos: dices qué resultado quieres y el motor decide cómo calcularlo. Lo usan casi todas las bases de datos. |
| *Streaming* | *Streaming* | Forma de procesar los datos según llegan, evento a evento o en microlotes de segundos, en lugar de esperar a tenerlos todos. También se dice procesamiento en flujo. |
| Subagente | *Subagent* | Agente al que un orquestador encarga una parte de una tarea, con su propio contexto, y que le devuelve un resultado resumido. |

### T

| Término | En inglés | Definición |
| --- | --- | --- |
| Tarea programada | *Scheduled task* | Petición que un *chatbot* ejecuta solo a una hora fijada, una vez o de forma periódica, y cuyo resultado te notifica. |
| Tasa de aprendizaje | *Learning rate* | Número que decide el tamaño de cada paso del descenso de gradiente. Si es demasiado pequeña, el entrenamiento es lento; si es demasiado grande, oscila o diverge. |
| Terminal | *Terminal* | Programa en el que se escriben órdenes de texto para el ordenador. Dentro funciona una *shell*, como PowerShell o bash, que interpreta esas órdenes. |
| Tiempo de evento | *Event time* | Hora a la que ocurrió un evento, la que lleva el propio evento. Calcular con ella da el mismo resultado aunque los eventos lleguen tarde o se procesen otra vez. |
| Tiempo de proceso | *Processing time* | Hora a la que un programa procesa un evento. Depende de cuándo llega, así que cambia con los retrasos y los reinicios. |
| *Token* | *Token* | Trozo de texto con el que trabaja un LLM: una palabra, parte de una palabra o un signo. Los límites y los precios de los modelos se miden en *tokens*. |
| TOML | *Tom's Obvious Minimal Language* | Formato de texto para ficheros de configuración, con secciones entre corchetes y valores de tipo claro. Es el de `pyproject.toml`. |
| *Topic* | *Topic* | Nombre bajo el que Kafka guarda un flujo de mensajes del mismo tipo, como las partidas, repartido en particiones. |
| *Topic* compactado | *Compacted topic* | *Topic* de Kafka que, en lugar de borrar los mensajes por antigüedad, guarda al menos el último de cada clave. Sirve para guardar el estado actual de cada clave. |
| TPU | *Tensor processing unit* | Procesador de Google diseñado solo para las operaciones de las redes neuronales. Solo se puede usar alquilándolo en la nube de Google. |
| Transformación (Spark) | *Transformation* | En Spark, operación que describe un *DataFrame* nuevo a partir de otro, como filtrar o agrupar, sin calcularlo todavía. |
| *Transformer* | *Transformer* | Arquitectura de red neuronal presentada en 2017, muy eficaz con texto, sobre la que se construyen los LLM. |

### V

| Término | En inglés | Definición |
| --- | --- | --- |
| Variable | *Variable* | Nombre que apunta a un valor en un programa, para poder usarlo más adelante. |
| Variable de entorno | *Environment variable* | Valor con nombre que el sistema entrega a un programa al arrancar. Se usa para la configuración y las claves, que así no van escritas en el código. |
| Vector | *Vector* | Lista ordenada de números en la que cada posición mide una cosa. Se puede ver como una flecha con una dirección, que indica el perfil, y una longitud, que indica el tamaño. La IA representa casi todos sus datos como vectores. |
| Ventana | *Window* | En un flujo, periodo de tiempo de evento en que se agrupan los eventos para calcular, como cada hora. Las hay fijas, deslizantes y de sesión. |
| Ventana de contexto | *Context window* | Cantidad máxima de texto, medida en *tokens*, que un modelo puede leer de una vez, incluida toda la conversación. |
| Vocabulario | *Vocabulary* | Lista cerrada de *tokens* que conoce un modelo y con la que representa cualquier texto. |
| Volumen | *Volume* | Almacenamiento gestionado por Docker que se monta en un contenedor y conserva los datos aunque el contenedor se borre. |
| VRAM | *Video RAM* | Memoria propia de una GPU dedicada, montada junto a ella y mucho más rápida que la RAM del equipo. Un modelo necesita caber en ella para ir a toda velocidad en la GPU. |

### W

| Término | En inglés | Definición |
| --- | --- | --- |
| *Worker* | *Worker* | Programa que saca trabajos de una cola, los hace y guarda el resultado, una y otra vez. Para hacer más trabajo, se arrancan más *workers*. |

### Y

| Término | En inglés | Definición |
| --- | --- | --- |
| YAML | *YAML Ain't Markup Language* | Formato de texto para configuración que marca la estructura con la sangría. Es el de los *frontmatter* y de `compose.yaml`. Convierte solos los valores sin comillas. |
| YARN | *Yet Another Resource Negotiator* | Gestor de recursos de Hadoop: reparte la memoria y los núcleos del clúster entre las aplicaciones. |

---

[Índice del curso](../README.md)
