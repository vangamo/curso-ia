# Curso de inteligencia artificial avanzada

## Resumen de decisiones hasta ahora

### Marco general

- **Título y posicionamiento:** curso de IA generativa aplicada.
- **Formato:** online, en castellano, un curso académico, 750 horas totales, equivalente a 60 ECTS.
- **Reparto de dedicación:** aproximadamente 40 % de clase online (síncrona y asíncrona) y 60 % de trabajo autónomo del alumno.
- **Estructura:** 10 módulos más Trabajo Final del curso, que queda fuera de esa numeración (110 h previstas).
- **Perfil de entrada:** titulados con conocimientos informáticos, sin exigir programación ni cloud previos. De aquí sale la decisión pendiente más importante del programa.

### Tono y enfoque

- **Orientación profesional y práctica**, en línea con el estilo de un máster universitario: casos reales, herramientas de mercado, profesorado en activo.
- **Nomenclatura en castellano con el término técnico en inglés entre paréntesis o en cursiva** la primera vez que aparece.
- **Criterio de decisión por encima del catálogo de herramientas:** en cada bloque, el alumno no solo aprende a usar algo, sino a justificar cuándo usarlo y cuándo no (prompting frente a RAG frente a fine-tuning, framework frente a código propio, vectorial frente a grafo, multiagente frente a flujo simple).

### Decisiones estructurales tomadas

1. **Los fundamentos del Transformer se trasladan al cierre del Módulo 3**, como culminación natural del NLP. Esto desbloquea el Módulo 4 (multimodal) sin tener que reordenar la numeración de tu jefa, y convierte el Módulo 5 en IA generativa aplicada en lugar de un módulo mixto de teoría y práctica.
2. **La ética se desdobla:** marco legal y gobierno del dato en el Módulo 2; ética aplicada, auditoría de sesgos y cumplimiento del AI Act en el Módulo 10, sobre sistemas que el alumno ya ha construido.
3. **El Módulo 6 se mantiene antes de agentes**, retirando mi objeción inicial: su contenido real (contexto, memoria, guardrails, evaluación de prompts) es prerrequisito directo del Módulo 9, no complemento. Se renombra a _Diseño conversacional, contexto y control_ y se le añade una unidad de UX conversacional.
4. **Se añaden tres huecos críticos** sin romper los 10 módulos: fundamentos de ML clásico y explicabilidad al inicio del Módulo 3; evaluación de RAG al Módulo 7; seguridad de sistemas agénticos al Módulo 9.
5. **Se excluyen Hadoop y Spark** del Módulo 2 por solaparse con el otro máster, sustituidos por Kafka y arquitecturas de streaming.
6. **Se propone un Módulo 0 de nivelación** (~25 h, previo al inicio, fuera de las 750 h) con test de exención.

### Principio pedagógico adoptado

Diseño **en espiral**: cada concepto se introduce una vez y se reencuentra al menos dos veces en contextos distintos. Cuatro hilos recorren el programa a partir del Módulo 5 como bloque breve y evaluable dentro de cada módulo, y se consolidan en el 10: **evaluación, coste y latencia, seguridad, y ética y cumplimiento**. El objetivo es que el Módulo 10 sea consolidación y no contenido nuevo.

Hay además continuidad material entre módulos: el entorno contenedorizado del Módulo 1 se usa durante todo el curso, la práctica multimodal del Módulo 4 alimenta el proyecto RAG del Módulo 7, y los hitos del trabajo final se entrelazan con los Módulos 7, 9 y 10 para evitar la concentración final.

---

## Índice de contenidos (10 módulos)

**Reparto horario** (750 h; ~40 % clase online síncrona/asíncrona, ~60 % trabajo autónomo)

| Módulo                                                       | Horas |
| ------------------------------------------------------------ | ----- |
| 1. Arquitectura hardware, software y entornos reproducibles  | 45    |
| 2. Ingeniería de datos, Cloud Computing y Gobierno           | 60    |
| 3. Fundamentos de ML, Deep Learning, Computer Vision y NLP   | 90    |
| 4. IA Multimodal                                             | 50    |
| 5. IA Generativa, Prompt Engineering y adaptación de modelos | 75    |
| 6. Diseño conversacional, contexto y control                 | 50    |
| 7. RAG y frameworks                                          | 70    |
| 8. Sistemas con conocimiento                                 | 40    |
| 9. Agentes IA y automatización inteligente                   | 70    |
| 10. Productivización, gobierno aplicado y valor de negocio   | 90    |
| Trabajo Final de curso                                       | 110   |

---

## Desglose de los contenidos de los módulos

### Módulo 0 — Curso puente de nivelación

Python (tipos, estructuras, funciones, clases, entornos), línea de comandos, Git básico, notebooks, HTTP/JSON y consumo de APIs, álgebra lineal y probabilidad mínimas. Con test de nivel de acceso: quien lo supera queda exento.

---

### Módulo 1 — Arquitectura hardware, software y entornos reproducibles (45 h)

**1.1. Arquitecturas hardware especializadas para IA**
CPU, GPU, TPU y NPU: qué resuelve cada una. Memoria y VRAM como restricción real. Ancho de banda y cuellos de botella. Precisión numérica (FP32, FP16, BF16, INT8) y sus implicaciones. Entrenamiento frente a inferencia. On-premise frente a cloud: criterios de coste y soberanía del dato.

**1.2. Arquitecturas software enfocadas en IA**
La pila: drivers y CUDA, frameworks (PyTorch), runtimes de inferencia (ONNX, vLLM). Patrones arquitectónicos: batch frente a tiempo real, monolito frente a servicios, colas y workers. Anatomía de una aplicación de IA.

**1.3. Python y estructura de proyecto para IA**
Nivel operativo de Python para el curso. Gestión de dependencias y entornos virtuales. Estructura de un proyecto reproducible. Git y GitHub: ramas, _pull requests_, colaboración.

**1.4. Docker y entornos reproducibles**
Imágenes, contenedores, capas, volúmenes y redes. Dockerfile y buenas prácticas. Docker Compose. Acceso a GPU desde contenedor. Reproducibilidad: fijado de versiones, semillas y determinismo.

**1.5. Entornos de desarrollo y productividad**
VSCode y depuración. Notebooks frente a scripts: cuándo cada uno. APIs REST y JSON. SDKs y clientes. Gestión de secretos y variables de entorno. Asistentes de código y desarrollo asistido por IA.

_Práctica: entorno de trabajo contenedorizado y reproducible que se usará durante todo el curso._

---

### Módulo 2 — Ingeniería de datos, Cloud Computing y Gobierno (60 h)

**2.1. Cloud Computing para IA**
IaaS, PaaS y SaaS. Cómputo bajo demanda e instancias GPU. Almacenamiento de objetos. Redes y seguridad básica. IAM y gestión de identidades. Control y previsión de costes. Comparativa AWS / Azure / GCP orientada a cargas de IA.

**2.2. Ingeniería de datos y arquitecturas escalables**
Procesamiento batch frente a streaming. Kafka: _topics_, productores y consumidores, casos de uso en IA. ETL y ELT. Formatos columnares y de intercambio. Data lake, data warehouse y lakehouse. Orquestación de pipelines (Airflow, Prefect). _Se excluyen Hadoop y Spark por solaparse con el máster de Data Science._

**2.3. Gobierno del dato, linaje y catalogación**
Metadatos y catálogos de datos. _Data lineage_ y trazabilidad. Calidad del dato y contratos de datos. Ciclo de vida y retención. Roles: _data owner_ y _data steward_.

**2.4. Seguridad y legislación**
RGPD aplicado a proyectos de IA. Datos personales, anonimización y pseudonimización. Detección y tratamiento de PII. Reglamento Europeo de IA: ámbito, categorías de riesgo y obligaciones. Propiedad intelectual y datos de entrenamiento. Seguridad de la información en proyectos de IA.

**2.5. Introducción a la ética de la IA y los sesgos algorítmicos**
Origen de los sesgos: datos, diseño y despliegue. Nociones de equidad. Impacto social y casos documentados. _Marco conceptual; el tratamiento técnico y la auditoría se retoman en el módulo 10._

---

### Módulo 3 — Fundamentos de ML, Deep Learning, Computer Vision y NLP (90 h)

**3.1. Fundamentos de Machine Learning**
Aprendizaje supervisado, no supervisado y por refuerzo. Partición train / validation / test. Sobreajuste, subajuste y compromiso sesgo-varianza. Métricas de clasificación y regresión. Validación cruzada. _Feature engineering_: selección, transformación y codificación. Algoritmos clásicos: árboles de decisión, _random forest_, _boosting_, clustering. Optimización y búsqueda de hiperparámetros.

**3.2. IA explicable**
Predictividad frente a explicatividad: el compromiso y cuándo se puede pagar. Modelos intrínsecamente interpretables. Importancia de variables. SHAP y LIME. Explicabilidad en sectores regulados y su relación con el AI Act.

**3.3. Deep Learning**
Del perceptrón a la red profunda. Funciones de activación y de pérdida. Retropropagación. Optimizadores y tasa de aprendizaje. Regularización: _dropout_, normalización, _early stopping_. Entrenamiento en GPU y gestión de memoria. Transferencia de aprendizaje. PyTorch en la práctica.

**3.4. Visión por computador**
Representación de la imagen. Redes convolucionales. Clasificación. Detección de objetos. Segmentación semántica y de instancias. Arquitecturas de referencia (ResNet, YOLO, SAM). _Vision Transformers_. Aumento de datos.

**3.5. Procesamiento del Lenguaje Natural y la arquitectura Transformer**
Preprocesado y representación del texto. Tokenización y subpalabras. Embeddings estáticos y contextuales. Modelos secuenciales y sus límites. **Mecanismo de atención y arquitectura Transformer.** Encoder, decoder y encoder-decoder: BERT frente a GPT. Preentrenamiento, _fine-tuning_ y el paradigma de modelo fundacional. Tareas clásicas: clasificación, NER, resumen, traducción.

_Este es el módulo bisagra del curso. Todo lo posterior depende de que 3.5 quede sólido._

---

### Módulo 4 — IA Multimodal (50 h)

**4.1. Modelos multimodales: fundamentos**
Qué significa multimodalidad. Espacios de representación compartidos. Aprendizaje contrastivo. Estrategias de fusión de modalidades. Alineamiento entre modalidades.

**4.2. CLIP y representaciones imagen-texto**
Arquitectura y entrenamiento. Clasificación _zero-shot_. Búsqueda semántica de imágenes. Embeddings multimodales y sus usos.

**4.3. Vision Language Models**
Cómo un LLM incorpora visión: encoder visual y proyección. Capacidades: descripción, respuesta a preguntas sobre imágenes, comprensión de gráficos y documentos, lectura de interfaces. Limitaciones y modos de fallo.

**4.4. Audio y texto**
Reconocimiento automático del habla (Whisper y equivalentes). Diarización e identificación de locutor. Síntesis de voz. Modelos de audio a audio y latencia conversacional.

**4.5. Imagen y texto: generación y extracción**
Modelos de difusión: intuición y funcionamiento. Generación y edición de imagen. OCR y _document AI_: extracción estructurada de documentos y facturas. Introducción al vídeo.

_Práctica: sistema de indexación y búsqueda multimodal sobre un corpus documental (base del proyecto RAG del módulo 7)._

---

### Módulo 5 — IA Generativa, Prompt Engineering y adaptación de modelos (75 h)

**5.1. Comportamiento de los LLMs**
Del preentrenamiento al modelo instruido: SFT y alineamiento por preferencias. Decodificación: temperatura, top-p y determinismo. Ventana de contexto y su coste. Alucinación: por qué ocurre y cómo se mitiga. Modelos de razonamiento y cómputo en inferencia. Capacidades emergentes y límites reales.

**5.2. Panorama de modelos y criterios de selección**
Modelos propietarios y abiertos. Licencias y sus implicaciones legales. Benchmarks: qué miden y qué no. Coste por token, latencia y _throughput_. Matriz de decisión para elegir modelo en un proyecto.

**5.3. Prompt Engineering**
Anatomía de un prompt: rol, instrucción, contexto, ejemplos, formato. _Zero-shot_ y _few-shot_. Cadena de pensamiento y descomposición de tareas. Salidas estructuradas y JSON validado. Prompts de sistema y plantillas parametrizadas. Patrones y antipatrones. Versionado de prompts.

**5.4. Adaptación de modelos: fine-tuning**
Cuándo hacer fine-tuning y cuándo no: prompting frente a RAG frente a fine-tuning. Construcción y curado del conjunto de entrenamiento. Datos sintéticos. SFT completo frente a PEFT. LoRA y QLoRA en detalle. Optimización por preferencias (DPO). Evaluación del modelo ajustado y olvido catastrófico.

**5.5. Modelos abiertos y ejecución local**
Ecosistema de modelos abiertos. Cuantización y formatos (GGUF, AWQ). Ollama, llama.cpp y vLLM. Requisitos de hardware según tamaño de modelo. Privacidad, soberanía del dato y casos donde lo local es obligatorio.

---

### Módulo 6 — Diseño conversacional, contexto y control (50 h)

**6.1. Diseño de conversaciones**
Del árbol de diálogo al asistente basado en LLM. Flujos, turnos e intenciones. Gestión de la ambigüedad y de la petición fuera de alcance. Estrategias de _fallback_ y recuperación del error. UX de la incertidumbre: cómo comunicar lo que el sistema no sabe. Accesibilidad y canal (texto, voz, interfaz gráfica).

**6.2. Gestión del contexto**
Qué entra en la ventana y con qué prioridad. Estrategias de compresión y resumen progresivo. Degradación del rendimiento en contextos largos. Historial de conversación: truncado, resumen y recuperación selectiva. Ingeniería de contexto como disciplina.

**6.3. Memoria y personalidad**
Memoria de trabajo, episódica y semántica. Perfiles de usuario y preferencias persistentes. Almacenamiento, actualización y caducidad de la memoria. Definición de persona, tono y estilo. Consistencia del comportamiento entre sesiones.

**6.4. Guardrails y control del comportamiento**
Filtros de entrada y de salida. Moderación de contenido. Validación estructural de respuestas. Políticas de negocio y restricciones de alcance. Introducción a la inyección de prompt y a los _jailbreaks_. Diseño de la escalada a humano.

**6.5. Evaluación de prompts y conversaciones**
Construcción de conjuntos de evaluación (_golden sets_). Evaluación automática y LLM como juez. Tests de regresión al cambiar prompt o modelo. Métricas conversacionales y de producto: resolución, abandono, satisfacción. Anotación humana y protocolos de revisión.

---

### Módulo 7 — RAG y frameworks (70 h)

**7.1. Ingesta y preparación del corpus**
Extracción desde PDF, HTML, ofimática y documentos escaneados. Limpieza y normalización. Estrategias de _chunking_: tamaño, solapamiento, segmentación semántica y jerárquica. Metadatos y su papel en el filtrado. Calidad del corpus como factor determinante.

**7.2. Embeddings y recuperación semántica**
Modelos de embedding y criterios de elección. Métricas de similitud. Búsqueda densa, léxica (BM25) e híbrida. _Reranking_ con cross-encoders. Expansión y reescritura de consultas.

**7.3. Bases de datos vectoriales**
Índices aproximados (HNSW, IVF). Filtrado por metadatos. Comparativa de soluciones y extensiones vectoriales sobre bases relacionales. Actualización incremental y reindexado.

**7.4. Arquitecturas RAG**
RAG básico y su anatomía. Patrones avanzados: descomposición de consultas, recuperación iterativa, RAG jerárquico, _self-querying_. Citación y trazabilidad de la respuesta. Introducción a GraphRAG. RAG multimodal.

**7.5. Frameworks de orquestación**
LangChain: componentes y cadenas. LangGraph: grafos de estado y control de flujo. LlamaIndex: indexación y consulta. Cuándo usar framework y cuándo no.

**7.6. Evaluación de sistemas RAG**
Evaluación separada de recuperación y generación. _Recall_ y precisión del recuperador. Fidelidad al contexto y relevancia de la respuesta. Detección de alucinación. Herramientas (RAGAS y similares). Construcción del conjunto de evaluación a partir del corpus.

---

### Módulo 8 — Sistemas con conocimiento (40 h)

**8.1. Representación del conocimiento**
Taxonomías, tesauros y ontologías. Modelado conceptual. RDF, OWL y SKOS. Modelos de dominio y vocabularios estándar.

**8.2. Knowledge Graphs**
Nodos, aristas y propiedades. Diseño del esquema. Neo4j y Cypher. SPARQL. Consultas de recorrido y razonamiento sobre grafo.

**8.3. Bases de conocimiento y construcción asistida por LLM**
Extracción de entidades y relaciones desde texto. Poblado automático del grafo. Resolución de entidades y desambiguación. Mantenimiento, versionado y calidad del conocimiento.

**8.4. Sistemas híbridos**
GraphRAG completo: recuperación sobre grafo y sobre vectores. Texto a SQL y capas semánticas sobre datos estructurados. Combinación de reglas y modelos. Enfoque neurosimbólico: cuándo el conocimiento explícito supera al implícito. Criterios de decisión entre RAG vectorial, grafo y consulta estructurada.

---

### Módulo 9 — Agentes IA y automatización inteligente (70 h)

**9.1. Fundamentos de agentes**
Definición y frontera con el flujo determinista. Bucle observación-razonamiento-acción. Patrón ReAct. Planificación y descomposición de objetivos. Criterios de terminación y control de bucles.

**9.2. APIs y Tool Calling**
Mecánica del _function calling_. Diseño de herramientas: nomenclatura, esquemas, descripciones y errores. Herramientas de lectura frente a herramientas de acción. Ejecución de código y entornos aislados.

**9.3. Model Context Protocol (MCP)**
Motivación y arquitectura. Servidores, clientes y transporte. Recursos, herramientas y _prompts_. Construcción de un servidor MCP propio. Integración con sistemas corporativos.

**9.4. Arquitecturas de agentes**
Estado y memoria del agente. Grafos de control con LangGraph. Supervisión humana e intervención (_human-in-the-loop_). Reintentos, _timeouts_ y degradación controlada. Trazabilidad de las decisiones.

**9.5. Sistemas multiagente**
Patrones: orquestador-trabajadores, especialización, revisión cruzada, debate. Protocolos de comunicación. Coordinación y estado compartido. Coste, latencia y acumulación de error: cuándo el multiagente no compensa.

**9.6. Automatización inteligente**
Integración con procesos de negocio. RPA asistida por IA. Plataformas de flujos (n8n y equivalentes). Disparadores, colas y ejecuciones programadas. Diseño del punto de control humano.

**9.7. Seguridad de sistemas agénticos**
Inyección de prompt directa e indirecta. Exfiltración de datos a través de herramientas. Principio de mínimo privilegio y gestión de credenciales. _Sandboxing_. OWASP Top 10 para aplicaciones LLM. Auditoría de acciones.

---

### Módulo 10 — Productivización, gobierno aplicado y valor de negocio (90 h)

**10.1. MLOps y LLMOps**
Ciclo de vida del sistema de IA. Versionado de datos, modelos y prompts. Registro de modelos y experimentos. CI/CD aplicado a IA. Entornos de desarrollo, preproducción y producción. Estrategias de despliegue: canario, azul-verde, A/B.

**10.2. Infraestructura de despliegue**
Docker avanzado: multi-stage, optimización de imágenes, seguridad. Kubernetes: pods, servicios, despliegues, escalado. Orquestación de cargas con GPU. Servidores de inferencia y _serving_ de modelos. Alta disponibilidad.

**10.3. Evaluación y observabilidad de LLMs en producción**
Trazas y _spans_ de ejecución. Registro de conversaciones y de llamadas a herramientas. Evaluación continua y evaluación en línea. Detección de deriva de datos y de comportamiento. Feedback de usuario y su incorporación al ciclo. Alertas y umbrales. Herramientas del ecosistema.

**10.4. Rendimiento y coste**
Medición de latencia y _throughput_. Caching semántico y de prompts. Enrutado entre modelos según complejidad. _Batching_ y streaming. Cuantización en producción. FinOps aplicado a IA: modelo de coste unitario y control presupuestario.

**10.5. Gestión de proyectos de IA**
Ciclo de vida y fases: descubrimiento, prueba de concepto, piloto, producción. Composición del equipo y roles. _Build_ frente a _buy_. Estimación e incertidumbre. Riesgos específicos y criterios de cancelación. Agile aplicado a proyectos con componente probabilística. Gestión del cambio y adopción.

**10.6. Gobierno aplicado y cumplimiento**
Auditoría de sesgos y métricas de equidad sobre sistemas construidos. Documentación técnica: _model cards_, _system cards_, fichas de conjunto de datos. Evaluación de conformidad con el AI Act según categoría de riesgo. Registro de riesgos e incidentes. Red teaming. Políticas internas de uso de IA. _Retoma y cierra el módulo 2._

**10.7. Estrategia empresarial y comunicación del valor**
Identificación y priorización de casos de uso. Cálculo de ROI y métricas de impacto. Monetización del dato y modelos de negocio basados en IA. Visualización de datos con Plotly. _Data storytelling_: cómo presentar resultados a comité de dirección. Defensa del proyecto ante negocio.

---

### Trabajo Final de curso (110 h)

Proyecto integrador individual o en pareja: sistema de IA end-to-end sobre un caso real, con corpus propio, arquitectura justificada, evaluación medida, despliegue funcional y documentación de gobierno. Hitos parciales entrelazados con los módulos 7, 9 y 10 para evitar la concentración final.
