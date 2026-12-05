# Propuesta: definir la estructura del curso

## Por qué

El índice actual del `README.md` se diseñó para un máster universitario: 750 horas, 60 ECTS, diez módulos cerrados y un reparto horario fijo. Ese marco ya no aplica, porque el curso pasa a ser un producto propio para una plataforma de cursos, y además el orden actual tiene un riesgo alto de abandono: el alumno no usa IA generativa de forma real hasta haber pasado un tercio del curso entre infraestructura, datos y teoría. Antes de desarrollar contenido hace falta fijar una estructura, un tono y un mapa de contenidos que sirvan de contrato para todas las specs posteriores.

## Qué cambia

- **BREAKING** Se abandona el marco académico: desaparecen las referencias a máster, ECTS, horas, reparto síncrono/asíncrono, número fijo de módulos y el Módulo 0 de nivelación.
- El curso se organiza en **siete partes de dificultad progresiva**, divididas en módulos temáticos y estos en lecciones cortas en Markdown (un concepto por lección).
- **Nueva Parte I sin código** (usar la IA: chatbots, prompting de usuario, agentes, orquestación, subagentes, bucles, automatización sin código), situada antes de Python, para que el alumno obtenga valor desde el primer día.
- **Python se consolida como módulo propio** al inicio de la Parte II, y absorbe el antiguo Módulo 0 y la unidad 1.3.
- **Se incorporan Hadoop y Spark** (Hadoop como contexto, Spark como práctica) junto a Kafka, y se elimina la exclusión motivada por otro máster.
- Se añaden temas que faltaban: historia de la IA, matemáticas para IA, aprendizaje por refuerzo, embeddings como concepto propio, series temporales, sistemas de recomendación, destilación y modelos pequeños, *computer use*, voz en tiempo real, vídeo generativo, protocolos entre agentes, ecosistema Hugging Face, interpretabilidad y alineamiento, casos por sector e impacto social.
- Cada lección lleva **metadatos en *frontmatter*** (nivel, tipo, esencial, prerrequisitos, volatilidad, fecha de revisión) para poder derivar itinerarios y planificar revisiones sin reescribir contenido.
- Se fija un **estilo editorial** común: tuteo, castellano de España, registro divulgativo-técnico, terminología de la industria en inglés, intuición antes que fórmula, neutralidad de proveedores, criterio de "cuándo sí y cuándo no" y **varios ejemplos por lección**.
- Se definen **dos proyectos conductores** con licencia limpia: *El Bestiario* (mundo de rol de fantasía basado en el SRD bajo CC BY 4.0 y en mitologías de dominio público) para las Partes I–IV, y *El Detective* (universo de Sherlock Holmes, dominio público) para las Partes V–VII.
- El `README.md` se reescribe como presentación del curso; el razonamiento de diseño pasa a este change.

## Capacidades

### Nuevas capacidades

- `estructura-curso`: jerarquía parte–módulo–lección, nomenclatura de carpetas y ficheros, identificadores, metadatos de lección, ubicación del código de prácticas, autoevaluación e itinerarios derivados.
- `estilo-editorial`: tono, idioma, terminología, tratamiento de matemáticas y código, plantilla de lección, regla de ejemplos múltiples, proyectos conductores y recuadro "En tu empresa, esto es...".
- `parte-1-usar-la-ia`: módulos y contenidos aproximados de la parte sin código.
- `parte-2-bases-tecnicas`: Python, matemáticas, entorno de desarrollo, Docker y hardware.
- `parte-3-datos`: ingeniería de datos, Big Data (Hadoop y Spark), *streaming*, cloud, gobierno del dato, privacidad y legislación.
- `parte-4-fundamentos-ml`: ML clásico, explicabilidad, Deep Learning, visión, NLP, Transformer y temas asociados.
- `parte-5-ia-generativa`: funcionamiento interno de los LLM, selección de modelos, prompting programático, multimodal, adaptación y modelos abiertos.
- `parte-6-construir-aplicaciones`: diseño conversacional, contexto y memoria, guardrails, evaluación, RAG, grafos, agentes, MCP, multiagente y seguridad.
- `parte-7-produccion-negocio`: LLMOps, despliegue, observabilidad, rendimiento y coste, ética aplicada y AI Act, gestión de proyectos y estrategia.

### Capacidades modificadas

Ninguna: no existen specs previas.

## Impacto

- `README.md`: se reescribe por completo como presentación del curso.
- Se crea la carpeta raíz de contenidos del curso con la estructura de partes y módulos (sin lecciones todavía) y la carpeta paralela de código.
- Las specs de cada parte son aproximadas a nivel de módulo; los changes posteriores las refinarán hasta nivel de lección y podrán añadir, mover o fusionar módulos.
- No se escribe contenido de lecciones en este change.
