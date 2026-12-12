# Piloto del Módulo 4 de la Parte I: medición y revisión

Este fichero recoge los datos del piloto ligero del Módulo 4 (decisión 6 de `design.md`): una ficha
por lección, los datos de producto comprobados, las fichas de los esquemas de pantalla, los
formularios de los lectores, la revisión final y la sección "Para el siguiente change". No hay
revisión temprana: el módulo se redacta completo y se revisa al final.

## Cómo se usa

1. Al terminar de redactar una lección, copia la [plantilla de ficha](#plantilla-de-ficha) en
   [Fichas por lección](#fichas-por-lección) y rellena todo salvo los campos de los lectores.
2. Si la lección de herramienta tiene esquema, copia la
   [plantilla de ficha del esquema](#plantilla-de-ficha-del-esquema-de-pantalla) en
   [Fichas de los esquemas de pantalla](#fichas-de-los-esquemas-de-pantalla). El autor lo dibuja.
3. Cuando un lector termine una lección, copia el [formulario](#formulario-del-lector) en
   [Formularios recibidos](#formularios-recibidos). Las tareas de entrega y recogida están en
   `manual-tasks.md`, en la raíz del repositorio.
4. En la revisión final, pasa a cada ficha la media de los tiempos y las dificultades, aplica las
   [reglas de decisión](#reglas-de-decisión) y anota lo decidido.

## Lectores

Los lectores se identifican con una letra y su perfil, **nunca con su nombre**.

| Lector   | Perfil                                                                 | Lee el módulo completo |
| -------- | ---------------------------------------------------------------------- | ---------------------- |
| Autor    | Técnico                                                                | Sí                     |
| Lector E | No técnico: maneja ofimática y ha usado _chatbots_ de forma esporádica | Sí                     |
| Lector A | Técnico júnior: poca experiencia con IA, agentes y programación        | Sí                     |

La lección 16 es opcional: solo la lee el lector que no tenga un plan de pago con subagentes.

## Plantilla de ficha

Recuento de palabras sin _frontmatter_, sin bloques de código y sin las URL de los enlaces. Minutos
de lectura = palabras / 150. "Datos de producto comprobados" solo aplica a las lecciones de
herramienta y "Tiempo del esquema de pantalla", a las que tienen esquema.

```markdown
### LL. Título de la lección

| Métrica                               | Valor                                                     |
| ------------------------------------- | --------------------------------------------------------- |
| Palabras y minutos de lectura         |                                                           |
| Minutos de actividad (solo prácticas) |                                                           |
| ¿Un solo concepto?                    | Sí / No: segunda idea que apareció                        |
| Secciones forzadas                    | Ninguna / cuáles                                          |
| Ejemplos que cupieron                 | Proyecto conductor / mundo real / contraejemplo           |
| Dudas de metadatos                    | Ninguna / campo y motivo                                  |
| Fugas de volatilidad                  | Ninguna / nombres o cifras que caducan                    |
| ¿Pedía movimiento o interacción?      | No / Sí: por qué                                          |
| Solapes con otros módulos             | Ninguno / módulo y cómo se resuelve                       |
| Datos de producto comprobados         | No aplica / fecha y fuentes                               |
| Tiempo del esquema de pantalla        | No aplica / sin esquema / minutos de dibujo (autor)       |
| Términos nuevos del glosario          |                                                           |
| Rondas de revisión con el autor       |                                                           |
| Tiempo medido por los lectores        | Lectura: media / Actividad: media                         |
| Dificultades de los lectores          |                                                           |
```

## Plantilla de ficha del esquema de pantalla

Claude la prepara a partir de la ayuda oficial consultada al redactar. El autor dibuja el esquema
con ella, siguiendo la guía de estilo, y anota el tiempo.

```markdown
### Esquema de la lección LL

- **Fichero:** `img/LL-slug.excalidraw` e `img/LL-slug.svg`
- **Producto y fecha de referencia:** _Producto_, mes de año
- **Pie:** "Esquema de la interfaz de _Producto_, mes de año"
- **Qué muestra:** la parte de la interfaz que importa
- **Elementos:** cajas, de arriba abajo o de izquierda a derecha, con su color
- **Etiquetas:** textos de botones y menús tal como aparecen
- **Función destacada (violeta):**
- **Texto alternativo:**
- **Coincide con la tabla de la lección:** Sí / No: qué difiere
- **Tiempo de dibujo (autor):**
```

## Reglas de decisión

Las del piloto del Módulo 2. Una regla solo se activa con señales que se repiten o son claras, porque
la muestra de lectores es pequeña.

| Señal                                                                                      | Decisión en la revisión                                              |
| ------------------------------------------------------------------------------------------ | -------------------------------------------------------------------- |
| Más de 2.250 palabras o dos ideas principales                                              | Dividir la lección                                                   |
| Menos de 750 palabras                                                                      | Fusionar la lección o revisar el mínimo de 5 minutos                 |
| Sección forzada en la mitad o más de las lecciones de un tipo                              | Hacerla opcional para ese tipo en la plantilla                       |
| Fuga de volatilidad                                                                        | Mover el contenido a la lección de herramienta                       |
| La misma duda de metadatos repetida                                                        | Aclarar la regla en la guía de estilo                                |
| Un término aparece como "no entendido" en dos o más lecciones                              | Explicarlo antes o en otro lugar del módulo                          |
| El tiempo medido por los lectores difiere claramente de la estimación                      | Corregir la velocidad de lectura de referencia                       |
| Un esquema de pantalla no aporta frente a la tabla, según los lectores o el autor          | Quitar ese esquema y valorar si se reducen los del resto del módulo  |
| Una lección de herramienta repite su lección de concepto o la de concepto nombra productos | Mover el contenido a la lección que le corresponde                   |
| Ningún lector distingue el bucle interno del externo en la práctica                        | Revisar las lecciones 02 y 03 y el paso 3 de la práctica             |

## Formulario del lector

```markdown
#### Lección LL, Lector X

- **Tiempo de lectura (minutos):**
- **Tiempo de actividad (minutos, solo prácticas o "Pruébalo"):**
- **Dónde me perdí:**
- **Términos que no entendí:**
- **Qué me sobró o se me hizo largo:**
- **El esquema de pantalla, ¿me ayudó a encontrar la función? (solo si lo hay):**
```

## Fichas por lección

Recuento sin *frontmatter*, sin bloques de código y sin las URL de los enlaces. Términos nuevos del
glosario en el módulo: 9 (agente de código, agente de navegador, agente de uso del ordenador, bucle
externo, bucle interno, inyección de *prompt*, orquestador, punto de control humano y subagente).

### 01. Del chat al agente

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1146 palabras, 7.6 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Prerrequisito 01-01-08: la lección parte de las herramientas sin volver a explicarlas |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M1 01-01-08 y M2 01-02-11 y 01-02-19: enlazados, no repetidos. Resuelve los enlaces "verás en el Módulo 4" de esas lecciones |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | Ninguno (agente y herramienta ya existían; se enlazan en su primera aparición del módulo) |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 02. El bucle interno: observar, razonar, actuar

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1093 palabras, 7.3 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | Parte VI, Módulo 10: enlazado para el diseño de herramientas, sin nombrar ReAct |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | bucle interno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 03. El bucle externo: planificar, revisar, repetir

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1084 palabras, 7.2 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M2 01-02-11 (plan revisable) y M3 01-03-02 (criterios de éxito): enlazados |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | bucle externo |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 04. Autonomía y control

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1059 palabras, 7.1 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | No: la inyección de *prompt* es una segunda idea, tratada como riesgo de la autonomía |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M6 (privacidad) y Parte VI, Módulo 13 (seguridad): enlazados sin explicarlos |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | punto de control humano, inyección de *prompt* |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 05. Agentes de navegador

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1018 palabras, 6.8 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M2 01-02-07 (búsqueda web): enlazado |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | agente de navegador |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 06. Los agentes de navegador de hoy

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1257 palabras, 8.4 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Todas las de la tabla, como corresponde a una lección `volatil` |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | Ninguno |
| Datos de producto comprobados         | Ayuda oficial consultada el 12 de diciembre de 2026: Anthropic (claude.com/chrome y Using Claude in Chrome safely), Google (auto browse, answer/16821166, y regiones, answer/17140089), OpenAI (ChatGPT Work and Codex, 11752874, y Using cloud browser, 20001280), Perplexity (What is Computer?, How credits work y Managing Comet Assistant permissions) y Opera (operaneon.com y su página de planes). No confirmado: el país de los proveedores (se da por conocido), las etiquetas para lanzar una tarea en Claude in Chrome, Comet y Opera Neon, y cuándo piden confirmación Comet y Opera Neon. Microsoft se cita sin tabla: su página dice que "Browse with Copilot" terminó como prueba y pasó a Copilot Cowork, para Microsoft 365 Premium en Estados Unidos. ChatGPT Atlas no se incluye: fuentes secundarias dicen que se retiró y la ayuda de OpenAI ya no lo describe |
| Tiempo del esquema de pantalla        | Pendiente (autor). Ver la ficha del esquema de la lección 06 |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 07. Agentes de uso del ordenador

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1132 palabras, 7.5 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M2 01-02-09 y 01-02-11: enlazados; Parte III: enlazada para la tabla de fichas |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | agente de uso del ordenador |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 08. Los agentes de uso del ordenador de hoy

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1303 palabras, 8.7 minutos |
| Minutos de actividad (solo prácticas) | 20 minutos ("Pruébalo") |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Todas las de la tabla |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | Ninguno |
| Datos de producto comprobados         | Ayuda oficial consultada el 12 de diciembre de 2026: OpenAI (11752874 y Work, 20001275), Anthropic (Get started with Claude Cowork, 13345190; Cowork en web, escritorio y móvil, 15520349; computer use, 14128542), Google (Tareas en Gemini, 17094507, y límites, 16275805), Manus (consumo de créditos, 11711097, y precios, 11711111) y Moonshot AI (ayuda de Kimi Agent, en chino; traducción propia). Hallazgo: el modo agente de ChatGPT ya no existe y lo sustituye Work. No confirmado: si Work llega al plan Free (la ayuda habla de "planes de pago elegibles"), el país de Manus y su relación con Meta (no se menciona), los planes que incluyen Kimi Agent y si se usa en Europa, y cómo piden confirmación Manus y Kimi. Vibe Work (Mistral AI) no entra: su documentación no describe control del ordenador |
| Tiempo del esquema de pantalla        | Pendiente (autor). Ver la ficha del esquema de la lección 08 |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 09. Agentes de código

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1064 palabras, 7.1 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M3 01-03-06 (ciclo de mejora) y Parte II: enlazados |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | agente de código |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 10. Los agentes de código de hoy

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1255 palabras, 8.4 minutos |
| Minutos de actividad (solo prácticas) | 20 minutos ("Pruébalo") |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Todas las de la tabla |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | Ninguno |
| Datos de producto comprobados         | Ayuda oficial consultada el 12 de diciembre de 2026: Lovable (lovable.dev/pricing), OpenAI (Using Codex with your ChatGPT plan, 11369540; Using Codex Cloud, 20001545), Anthropic (Use Claude Code in the cloud, 12618689, y Use Claude Code with your Pro, Max, or Ultra plan, 11145838), Google (antigravity.google/pricing, solo por el extracto del buscador: la página no se leyó entera) y Mistral AI (docs.mistral.ai/vibe/code). No confirmado en página oficial: el país de Lovable (Suecia) y de Mistral AI (Francia), que se dan por conocidos; los planes de Vibe Code; las aprobaciones de Lovable y Antigravity; los límites exactos de cada plan |
| Tiempo del esquema de pantalla        | Sin esquema: en todos el agente se usa desde un cuadro de texto, y la tabla basta |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 11. Orquestación y subagentes

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1025 palabras, 6.8 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M1 01-01-06 (ventana de contexto): enlazado; Parte VI, Módulo 12: enlazado sin explicar sus patrones |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | orquestador, subagente |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 12. Los subagentes en los agentes de hoy

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1206 palabras, 8.0 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Todas las de la tabla |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | Ninguno |
| Datos de producto comprobados         | Ayuda oficial consultada el 12 de diciembre de 2026: Anthropic (Get started with Claude Cowork: "Sub-agent coordination"), Moonshot AI (Agent Swarm, planes de miembro y cuota de Kimi Agent) y Manus (What is Wide Research, precios y documentación de Wide Research). Dudas: Kimi llama a sus planes Go, Plus, Pro, Max y Ultra en la página de planes (precios en yuanes, para China), pero la página de Agent Swarm aún nombra los antiguos (Moderato, Allegretto y Allegro); la lección usa los actuales. Manus dice 20 subtareas a la vez en la ayuda y "cientos de agentes" en la documentación; la lección usa la ayuda. No confirmado: si Cowork muestra cada subagente por separado. Ver "Productos con subagentes en un plan gratuito" |
| Tiempo del esquema de pantalla        | Pendiente (autor). Ver la ficha del esquema de la lección 12 |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 13. Cuando el bucle falla

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1194 palabras, 8.0 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M3 01-03-06: enlazado para empezar de nuevo con un encargo mejor |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 14. Tareas largas

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1134 palabras, 7.6 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M2 01-02-19 y M5: enlazados sin adelantar las automatizaciones |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 15. Crea la guía de El Bestiario

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1255 palabras, 8.4 minutos |
| Minutos de actividad (solo prácticas) | Entre 60 y 90 minutos, sin medir |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Mundo real (el proyecto conductor es la propia práctica) |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna: los productos se nombran como ejemplos y la lección 12 tiene los datos |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M3 01-03-08 (biblioteca de *prompts*) y la plantilla de la guía: enlazadas |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 16. Sin plan de pago: haz tú de orquestador

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1022 palabras, 6.8 minutos |
| Minutos de actividad (solo prácticas) | Entre 60 y 90 minutos, sin medir |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Mundo real (el proyecto conductor es la propia práctica) |
| Dudas de metadatos                    | Lección opcional: no hay campo en el *frontmatter* para marcarlo; se indica en la primera frase de la explicación y en el `README.md` del módulo |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M2 01-02-01 (proyectos): enlazado |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 17. Repaso: Agentes desde el usuario

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1504 palabras, 10.0 minutos |
| Minutos de actividad (solo prácticas) | Unos 30 minutos para las preguntas y 30 para el reto, sin medir |
| ¿Un solo concepto?                    | No aplica |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | No aplica |
| Dudas de metadatos                    | La lección 16 no está en los `prerrequisitos`, porque es opcional, y ninguna pregunta la exige |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | Ninguno |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

## Fichas de los esquemas de pantalla

### Esquema de la lección 06

- **Fichero:** `img/06-auto-browse-gemini.excalidraw` e `img/06-auto-browse-gemini.svg`
- **Producto y fecha de referencia:** _Gemini en Chrome_, diciembre de 2026
- **Pie:** "Esquema de la interfaz de _Gemini en Chrome_, diciembre de 2026"
- **Qué muestra:** el panel de Gemini en Chrome durante una tarea de navegación automática
- **Elementos:** arriba, la barra de Chrome con el botón "Ask Gemini" (gris). A la derecha, el panel de
  Gemini, de arriba abajo: el encargo escrito por el usuario (azul); el plan que propone Gemini, como
  lista de tres o cuatro pasos (verde); el botón "Start Task" (violeta); y, debajo, una fila con los
  controles "Take over task" y "Stop" (gris). A la izquierda, la página web en cajas grises
- **Etiquetas:** "Ask Gemini", "Submit", "Start Task", "Take over task", "Stop", tal como aparecen en la
  ayuda en inglés
- **Función destacada (violeta):** "Start Task", el paso que convierte el plan en una tarea
- **Texto alternativo:** el de la lección: "Esquema del panel de Gemini en Chrome con el encargo escrito,
  el plan que propone el agente y el botón Start Task destacado; debajo, los controles para tomar el
  control o detener la tarea"
- **Coincide con la tabla de la lección:** Sí. Nota: la función solo está en Estados Unidos y la India;
  si el autor no puede verla, dibuja a partir de la ayuda oficial (answer/16821166), que describe cada
  paso
- **Tiempo de dibujo (autor):** Pendiente

### Esquema de la lección 08

- **Fichero:** `img/08-work-chatgpt.excalidraw` e `img/08-work-chatgpt.svg`
- **Producto y fecha de referencia:** _ChatGPT_, diciembre de 2026
- **Pie:** "Esquema de la interfaz de _ChatGPT_, diciembre de 2026"
- **Qué muestra:** ChatGPT en la web con Work elegido y una petición de aprobación durante la tarea
- **Elementos:** a la izquierda, la barra lateral (gris). En el centro, de arriba abajo: el encargo del
  usuario (azul); la lista de acciones del agente, con tres o cuatro líneas (verde); una petición de
  aprobación con sus botones de aprobar y rechazar (violeta). Abajo, el cuadro de mensaje con el
  selector "Work" elegido (violeta)
- **Etiquetas:** "Work" y "Chat" en el selector. Los textos exactos de los botones de aprobación no están
  en la ayuda consultada: el autor los copia de la interfaz
- **Función destacada (violeta):** el selector "Work" y la petición de aprobación
- **Texto alternativo:** el de la lección: "Esquema de ChatGPT con el selector Work activado en el
  cuadro de mensaje, la lista de acciones del agente y una petición de aprobación con los botones de
  aprobar y rechazar destacada"
- **Coincide con la tabla de la lección:** Sí
- **Tiempo de dibujo (autor):** Pendiente

### Esquema de la lección 12

- **Fichero:** `img/12-cowork-claude.excalidraw` e `img/12-cowork-claude.svg`
- **Producto y fecha de referencia:** _Claude_, diciembre de 2026
- **Pie:** "Esquema de la interfaz de _Claude_, diciembre de 2026"
- **Qué muestra:** una conversación de Claude con una tarea de Cowork en marcha
- **Elementos:** en el centro, el encargo del usuario (azul) y la respuesta con los indicadores de
  progreso (verde). Abajo, el cuadro de mensaje con el selector de modo de aprobación abierto, con
  "Manual", "Auto" y "Skip" (violeta). A la derecha, el panel de progreso de la tarea (verde). El resto,
  en gris
- **Etiquetas:** "Manual", "Auto" y "Skip", tal como aparecen en la ayuda. La forma en que se ven los
  subagentes no está confirmada en la ayuda: si la interfaz los muestra por separado, dibujarlos en el
  panel de progreso y avisar para ajustar la lección
- **Función destacada (violeta):** el selector de modo de aprobación
- **Texto alternativo:** el de la lección: "Esquema de Claude con el cuadro de mensaje, el selector de
  modo de aprobación con las opciones Manual, Auto y Skip destacado, y a la derecha el panel de progreso
  de la tarea"
- **Coincide con la tabla de la lección:** Sí
- **Tiempo de dibujo (autor):** Pendiente

## Productos con subagentes en un plan gratuito

Comprobado el 12 de diciembre de 2026 al redactar la lección 12 (tarea 3.12):

- **Ningún producto confirma subagentes en un plan gratuito.** Claude Cowork y Manus Wide Research son
  solo de pago; Kimi Agent Swarm, desde el plan Plus. Codex está en el plan Free de ChatGPT y tiene
  funciones de varios agentes, pero su ayuda no dice si están en ese plan, y trabaja sobre proyectos de
  código.
- **Decisión:** la práctica 15 lleva el aviso de plan de pago, que enlaza la lección opcional 16, como
  pide el escenario "Práctica con subagentes de pago".
- **Ejemplo principal de la práctica:** ninguno en exclusiva. Los pasos son genéricos y nombran Claude
  Cowork y Kimi Agent Swarm como ejemplos: Cowork porque está disponible en Europa en su plan de pago más
  barato y su ayuda confirma los subagentes, y Kimi porque deja ver cada subagente. Manus Wide Research no
  se recomienda para la práctica, porque decide solo cuándo reparte el trabajo.


## Formularios recibidos

Ninguno todavía.

## Revisión final

Pendiente de los formularios de los lectores.

## Para el siguiente change

**Borrador, sin formularios de los lectores.** Se completará en la revisión final.

### Estimaciones

- **Real del Módulo 4:** 17 lecciones, frente a las 12 a 16 estimadas. La diferencia es la lección
  opcional 16, que decidió el autor para separar la alternativa gratuita de la práctica. Todas quedaron
  entre 1.018 y 1.504 palabras: ninguna regla de tamaño se activa. Las lecciones de herramienta son las
  más largas (de 1.206 a 1.303), por la tabla de cinco productos.
- **Módulo 5 (automatización sin código):** se mantiene la estimación de 8 a 10 lecciones. Vuelve a
  tener productos (plataformas de flujos de varios proveedores) y necesitará pares de concepto y
  herramienta. Conviene comprobar pronto qué plataformas tienen plan gratuito, porque su práctica debe
  dejar una automatización funcionando.
- **Módulo 6 (uso responsable):** se mantiene la estimación de 7 a 8 lecciones, todas de concepto.

### Solapes

- **Módulo 5:** la lección 14 (tareas largas) y las tareas programadas del Módulo 2 enlazan el Módulo 5
  para las automatizaciones con disparadores. El "punto de control humano" ya está en el glosario: el
  Módulo 5 lo enlaza en su primera aparición, sin redefinirlo. La diferencia entre un agente, que decide
  sus pasos, y una automatización, que sigue pasos fijos, debe explicarse en el Módulo 5 enlazando la
  lección 01 de este módulo.
- **Módulo 6:** la lección 04 enlaza el Módulo 6 para los datos que no conviene compartir. La inyección
  de *prompt* ya está explicada desde el punto de vista del usuario; el Módulo 6 puede enlazarla.
- **Parte VI, Módulos 10 a 13:** las lecciones 02, 04 y 11 los enlazan. El Módulo 10 debe partir de los
  dos bucles de las lecciones 02 y 03, como pide su spec, y el 12, de la lección 11.
- **Parte III:** la lección 07 propone, como ejemplo, convertir las fichas en una hoja de cálculo con un
  agente; la Parte III lo hará con código. La guía del mundo no es un dato de la Parte III.

### Temas aplazados

- Construir agentes con código, MCP, los patrones multiagente y la seguridad de los agentes (Parte VI).
- Los conectores de los productos de agentes con otras aplicaciones, que varios productos ya usan. No se
  trataron para no adelantar MCP; el Módulo 5 los toca desde las automatizaciones.
- Una guía del mundo de referencia en el repositorio: se descartó en el diseño.
- Las tareas pendientes de los changes de los Módulos 2 y 3, que siguen en esos changes y en
  `manual-tasks.md`.

### Pendiente de decidir con el autor

- Los tres esquemas de pantalla. El de la lección 06 es de una función que solo está en Estados Unidos y
  la India: si el autor no puede verla, se dibuja desde la ayuda oficial o se quita el esquema.
- Los datos de producto que no se pudieron confirmar en una página oficial, anotados en las fichas de las
  lecciones 06, 08, 10 y 12, sobre todo los nombres de los planes de Kimi y el país de Lovable y de
  Mistral AI.
- La duración real de la práctica 15, que el autor medirá al hacerla.
