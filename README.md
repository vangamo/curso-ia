# De qué va este curso de inteligencia artificial

De usar la IA a construir, desplegar y gobernar sistemas de IA.

Este curso te lleva desde tu primera conversación con un chatbot hasta poner en producción un
sistema agéntico evaluado, seguro y con su caso de negocio. Avanza con dificultad progresiva, y en
cada módulo te llevas algo que puedes empezar a usar ese mismo día: un asistente configurado, un
programa que llama a un modelo, un _pipeline_ de datos, un RAG con citas o un agente desplegado.

## A quién va dirigido

- **Si nunca has programado**, empiezas por la Parte I, que se completa sin escribir código, y
  después aprendes Python desde cero en la Parte II.
- **Si ya programas**, el módulo de Python tiene una prueba de nivel con un itinerario rápido
  centrado en lo específico de IA.
- **Si tienes perfil técnico o de datos**, las Partes IV a VII te dan los fundamentos de los
  modelos y el criterio para construir y llevar a producción aplicaciones de IA.
- **Si tu papel es de negocio o de gestión**, la Parte I y los módulos de ética, gestión de
  proyectos y estrategia te ayudan a decidir qué hacer con la IA en tu organización.

## Cómo se organiza

El curso se divide en **partes**, cada parte en **módulos** temáticos y cada módulo en **lecciones**
cortas, de 5 a 15 minutos de lectura, con un solo concepto por lección.

- Cada módulo tiene un objetivo claro, una práctica y una lección de repaso final con preguntas de
  autoevaluación y sus soluciones.
- Las lecciones siguen siempre la misma estructura: qué vas a aprender, la idea clave, la
  explicación, varios ejemplos, una actividad para probarlo, cuándo usarlo y cuándo no, y un
  resumen.
- El orden sigue una espiral: primero **usas** la IA, después la **programas**, luego la
  **orquestas** y, al final, **diseñas** sistemas completos. Los conceptos clave reaparecen en cada
  vuelta con más profundidad. Por ejemplo, en la Parte I ves cómo funciona un agente y sus bucles
  interno y externo, en la Parte II programas tu propio bucle agéntico mínimo y en la Parte VI
  aplicas técnicas avanzadas para construir agentes dentro de soluciones complejas.
- Las explicaciones separan los conceptos, que duran, de las herramientas concretas, que cambian
  cada pocos meses y se revisan con más frecuencia.

## Mapa del curso

| Parte                                                                   | Qué aprendes                                                                                                                            | Proyecto conductor |
| ----------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- | ------------------ |
| [I. Usar la IA](curso/01-usar-la-ia/README.md)                          | Chatbots y asistentes, _prompting_, cómo funciona un agente (bucles interno y externo), subagentes y automatización sin código          | _El Bestiario_     |
| [II. Bases técnicas](curso/02-bases-tecnicas/README.md)                 | Python, matemáticas para IA, entorno de desarrollo, Docker y hardware                                                                   | _El Bestiario_     |
| [III. Datos](curso/03-datos/README.md)                                  | Ingeniería de datos, Big Data con Hadoop y Spark, _streaming_ con Kafka, cloud, gobierno del dato y legislación                         | _El Bestiario_     |
| [IV. Fundamentos de ML](curso/04-fundamentos-ml/README.md)              | Machine Learning, Deep Learning, visión, NLP, _embeddings_ y la arquitectura Transformer                                                | _El Bestiario_     |
| [V. IA generativa por dentro](curso/05-ia-generativa/README.md)         | Cómo se entrena y se comporta un LLM, selección de modelos, _prompting_ desde código, multimodalidad, _fine-tuning_ y modelos locales   | _El Detective_     |
| [VI. Construir aplicaciones](curso/06-construir-aplicaciones/README.md) | Diseño conversacional, contexto y memoria, _guardrails_, evaluación, RAG, grafos de conocimiento, agentes, MCP, multiagente y seguridad | _El Detective_     |
| [VII. Producción y negocio](curso/07-produccion-negocio/README.md)      | MLOps y LLMOps, despliegue, observabilidad, coste, ética y cumplimiento, gestión de proyectos y estrategia                              | _El Detective_     |
| [Proyecto final](curso/08-proyecto-final/README.md)                     | Un sistema de IA de principio a fin sobre tu propio caso, construido por hitos durante las Partes VI y VII                              | Tu caso            |

## Proyectos conductores

Las prácticas no son ejercicios sueltos: se apoyan en dos proyectos que crecen contigo a lo largo
del curso.

- **El Bestiario** (Partes I a IV): el compendio de criaturas de Confluencia, un mundo de rol de
  fantasía construido a partir de varias mitologías de dominio público, con criaturas, atributos,
  partidas y combates. Te da datos tabulares, volumen y eventos con los que practicar datos y
  Machine Learning.
- **El Detective** (Partes V a VII): el universo de Sherlock Holmes, con los relatos completos de
  Arthur Conan Doyle. Te da texto y razonamiento con los que construir un asistente con RAG, un
  grafo de conocimiento y agentes que investigan casos.

Cada práctica incluye un recuadro "En tu empresa, esto es..." que traduce el ejercicio a un caso
profesional equivalente. Por ejemplo, clasificar criaturas es lo mismo que clasificar los productos
de un catálogo.

Los materiales comunes de cada proyecto están en la carpeta [`proyectos/`](proyectos/). Por
ejemplo, el mundo canónico de _El Bestiario_ está en
[`proyectos/el-bestiario/`](proyectos/el-bestiario/README.md). Las lecciones de `curso/` enlazan
estos materiales en lugar de copiarlos. El material que solo usa una práctica concreta está en
`codigo/`, junto al resto del código de esa lección.

## Hilos transversales

Cuatro temas recorren el curso y se retoman en varias partes hasta consolidarse en la Parte VII:

- **Evaluación:** medir la calidad de un sistema antes y después de cada cambio.
- **Coste y latencia:** saber cuánto cuesta cada respuesta y cuánto tarda.
- **Seguridad:** proteger el sistema y sus datos frente a usos maliciosos.
- **Ética y cumplimiento:** usar la IA de forma responsable y conforme a la ley.

## Recursos

- [Glosario](curso/glosario.md): los términos técnicos del curso, con su forma en inglés y su
  definición.
- [Código de las prácticas](codigo/README.md): los programas completos, con la misma estructura
  que las lecciones.
- [Materiales de los proyectos conductores](proyectos/el-bestiario/README.md): por ahora, el mundo
  canónico de _El Bestiario_.
- [Guía de estilo para redactores](editorial/guia-de-estilo.md), con las plantillas de
  [lección](editorial/plantilla-leccion.md) y de [repaso](editorial/plantilla-repaso.md).

## Licencias y atribución

_El Bestiario_ se basa en mitologías y tradiciones folclóricas de dominio público, a partir de
textos antiguos y de fuentes abiertas como [Wikidata](https://www.wikidata.org/) (CC0). No usa
traducciones, ilustraciones ni adaptaciones modernas protegidas, ni criaturas de franquicias.

_El Detective_ se basa en las obras de Arthur Conan Doyle, que están en dominio público.
