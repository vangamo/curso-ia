# Piloto del Módulo 2 de la Parte I: medición y revisión

Este fichero recoge los datos del piloto del Módulo 2: una ficha de medición por lección, las fichas
de los esquemas de pantalla, los formularios de los lectores, las revisiones temprana y final, los
formularios pendientes del Módulo 1 y la sección "Para el siguiente change". El método es el del
piloto del Módulo 1 (`openspec/changes/archive/2026-12-12-desarrollar-p1-m1-que-es-la-ia-hoy/piloto.md`),
con los cambios de la decisión 7 de `design.md`.

## Cómo se usa

1. Al terminar de redactar una lección, copia la [plantilla de ficha](#plantilla-de-ficha) en
   [Fichas por lección](#fichas-por-lección) y rellena todo salvo los campos de los lectores.
2. Si la lección de herramienta tiene esquema de pantalla, copia la
   [plantilla de ficha del esquema](#plantilla-de-ficha-del-esquema-de-pantalla) en
   [Fichas de los esquemas de pantalla](#fichas-de-los-esquemas-de-pantalla). El autor anota el
   tiempo de dibujo al terminarlo.
3. Cuando un lector termine una lección, copia el [formulario](#formulario-del-lector) en
   [Formularios recibidos](#formularios-recibidos).
4. En cada revisión, pasa a la ficha la media de los tiempos y las dificultades de los formularios,
   aplica las [reglas de decisión](#reglas-de-decisión) y anota lo decidido en la sección de esa
   revisión.

## Lectores

Los lectores se identifican con una letra y su perfil, **nunca con su nombre**, porque este fichero
queda en el repositorio y en el archivo del change.

| Lector   | Perfil                                                                 | Lee en la revisión temprana | Lee el módulo completo |
| -------- | ---------------------------------------------------------------------- | --------------------------- | ---------------------- |
| Autor    | Técnico                                                                | Sí (01 a 04)                | Sí                     |
| Lector E | No técnico: maneja ofimática y ha usado _chatbots_ de forma esporádica | Sí (01 a 04)                | Sí                     |
| Lector A | Técnico júnior: poca experiencia con IA, agentes y programación        | Si tiene tiempo             | Sí                     |

## Plantilla de ficha

Recuento de palabras sin _frontmatter_ ni comentarios. Minutos de lectura = palabras / 150
(velocidad de referencia provisional del Módulo 1). Las dos últimas filas antes de las de los
lectores son nuevas en este piloto: "Datos de producto comprobados" solo aplica a las lecciones de
herramienta y "Tiempo del esquema de pantalla", a las que tienen esquema.

```markdown
### LL. Título de la lección

| Métrica                               | Valor                                               |
| ------------------------------------- | --------------------------------------------------- |
| Palabras y minutos de lectura         |                                                     |
| Minutos de actividad (solo prácticas) |                                                     |
| ¿Un solo concepto?                    | Sí / No: segunda idea que apareció                  |
| Secciones forzadas                    | Ninguna / cuáles                                    |
| Ejemplos que cupieron                 | Proyecto conductor / mundo real / contraejemplo     |
| Dudas de metadatos                    | Ninguna / campo y motivo                            |
| Fugas de volatilidad                  | Ninguna / nombres o cifras que caducan              |
| ¿Pedía movimiento o interacción?      | No / Sí: por qué                                    |
| Solapes con otros módulos             | Ninguno / módulo y cómo se resuelve                 |
| Datos de producto comprobados         | No aplica / fecha y fuentes                         |
| Tiempo del esquema de pantalla        | No aplica / sin esquema / minutos de dibujo (autor) |
| Términos nuevos del glosario          |                                                     |
| Rondas de revisión con el autor       |                                                     |
| Tiempo medido por los lectores        | Lectura: media / Actividad: media                   |
| Dificultades de los lectores          |                                                     |
```

## Plantilla de ficha del esquema de pantalla

Claude la prepara a partir de la interfaz comprobada al redactar. El autor dibuja el esquema con
ella, siguiendo la guía de estilo, y anota el tiempo.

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

Las del piloto del Módulo 1, con dos añadidas para lo nuevo de este módulo. Una regla solo se
activa con señales que se repiten o son claras, porque la muestra de lectores es pequeña.

| Señal                                                                                      | Decisión en la revisión                                             |
| ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------- |
| Más de 2.250 palabras o dos ideas principales                                              | Dividir la lección                                                  |
| Menos de 750 palabras                                                                      | Fusionar la lección o revisar el mínimo de 5 minutos                |
| Sección forzada en la mitad o más de las lecciones de un tipo                              | Hacerla opcional para ese tipo en la plantilla                      |
| Fuga de volatilidad                                                                        | Mover el contenido a la lección de herramienta                      |
| La misma duda de metadatos repetida                                                        | Aclarar la regla en la guía de estilo                               |
| Un término aparece como "no entendido" en dos o más lecciones                              | Explicarlo antes o en otro lugar del módulo                         |
| El tiempo medido por los lectores difiere claramente de la estimación                      | Corregir la velocidad de lectura de referencia                      |
| Un esquema de pantalla no aporta frente a la tabla, según los lectores o el autor          | Quitar ese esquema y valorar si se reducen los del resto del módulo |
| Una lección de herramienta repite su lección de concepto o la de concepto nombra productos | Mover el contenido a la lección que le corresponde                  |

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

<!-- Una ficha por lección, en orden. -->

### 01. Proyectos: organizar el trabajo por temas

| Métrica                               | Valor                                                                                                                                   |
| ------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 1.288 palabras, 8,6 minutos a 150 ppm                                                                                                   |
| Minutos de actividad (solo prácticas) | No aplica (`teoria`; "Pruébalo" en papel de unos 5 minutos)                                                                             |
| ¿Un solo concepto?                    | Sí: agrupar conversaciones con material e instrucciones comunes                                                                         |
| Secciones forzadas                    | Ninguna                                                                                                                                 |
| Ejemplos que cupieron                 | Proyecto conductor (el canon como documento), mundo real (dudas de la plantilla en RR. HH.) y contraejemplo (cuarenta informes anuales) |
| Dudas de metadatos                    | `prerrequisitos: []`: la ventana de contexto se glosa en una frase y se enlaza la lección 01-01-06, sin hacer falta a fondo             |
| Fugas de volatilidad                  | Ninguna: no nombra productos                                                                                                            |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                      |
| Solapes con otros módulos             | Módulo 6, solo un aviso en "Cuándo no" sobre datos confidenciales                                                                       |
| Datos de producto comprobados         | No aplica                                                                                                                               |
| Tiempo del esquema de pantalla        | No aplica                                                                                                                               |
| Términos nuevos del glosario          | 1 (proyecto). Primeras apariciones del módulo enlazadas: _chatbot_, contexto y ventana de contexto                                      |
| Rondas de revisión con el autor       | Pendiente                                                                                                                               |
| Tiempo medido por los lectores        | Pendiente                                                                                                                               |
| Dificultades de los lectores          | Pendiente                                                                                                                               |

### 02. Proyectos en los chatbots de hoy

| Métrica                               | Valor                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 1.373 palabras, 9,2 minutos a 150 ppm                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Minutos de actividad (solo prácticas) | No aplica (`herramienta`; "Pruébalo" de unos 10 minutos)                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| ¿Un solo concepto?                    | Sí                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Secciones forzadas                    | Ninguna. La ayuda oficial va en un apartado propio al final de "Explicación", porque la plantilla no tiene sección de enlaces                                                                                                                                                                                                                                                                                                                                                                           |
| Ejemplos que cupieron                 | Proyecto conductor, mundo real y contraejemplo                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| Dudas de metadatos                    | Ninguna                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Fugas de volatilidad                  | No aplica: es `volatil` a propósito                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Solapes con otros módulos             | Módulo 6, enlazado en "Cuándo no" para los documentos confidenciales                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Datos de producto comprobados         | Ayuda oficial consultada el 12 de diciembre de 2026: OpenAI (Projects in ChatGPT), Anthropic (How can I create and manage projects?, y página de precios), Mistral AI (Group tasks with Projects) y Google (entrada del blog sobre los cuadernos de abril de 2026 y página de planes). Las etiquetas de la tabla y del esquema se comprobaron en inglés, no en la interfaz en castellano. El límite de fuentes del plan gratuito de Gemini (50) solo aparece en fuentes secundarias y no se ha incluido |
| Tiempo del esquema de pantalla        | Pendiente (autor)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Términos nuevos del glosario          | 0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Dificultades de los lectores          | Pendiente                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

### 03. Instrucciones personalizadas

| Métrica                               | Valor                                                                                                                                                                                                              |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Palabras y minutos de lectura         | 1.093 palabras, 7,3 minutos a 150 ppm                                                                                                                                                                              |
| Minutos de actividad (solo prácticas) | No aplica (`teoria`; "Pruébalo" en papel de unos 5 minutos)                                                                                                                                                        |
| ¿Un solo concepto?                    | Sí. Los asistentes personalizados se mencionan como variante y se remiten a la 04                                                                                                                                  |
| Secciones forzadas                    | Ninguna                                                                                                                                                                                                            |
| Ejemplos que cupieron                 | Proyecto conductor (instrucciones del guardián del canon), mundo real (abogado laboralista) y contraejemplo (formato de correo en la cuenta)                                                                       |
| Dudas de metadatos                    | `prerrequisitos: [01-02-01]`: compara a fondo las instrucciones de cuenta y de proyecto                                                                                                                            |
| Fugas de volatilidad                  | Ninguna: no nombra productos                                                                                                                                                                                       |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                                                                                 |
| Solapes con otros módulos             | Módulo 3 (_prompting_ de usuario): la lección se limita a tres preguntas y enlaza el módulo para las técnicas de redacción. Se evita la palabra "memoria" para que su primera aparición enlazada sea la lección 05 |
| Datos de producto comprobados         | No aplica                                                                                                                                                                                                          |
| Tiempo del esquema de pantalla        | No aplica                                                                                                                                                                                                          |
| Términos nuevos del glosario          | 1 (instrucciones personalizadas)                                                                                                                                                                                   |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                                                                                          |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                                                                          |
| Dificultades de los lectores          | Pendiente                                                                                                                                                                                                          |

### 04. Instrucciones personalizadas en los chatbots de hoy

| Métrica                               | Valor                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| ------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 1.278 palabras, 8,5 minutos a 150 ppm                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Minutos de actividad (solo prácticas) | No aplica (`herramienta`; "Pruébalo" de unos 10 minutos)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ¿Un solo concepto?                    | Sí                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Secciones forzadas                    | Ninguna                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| Ejemplos que cupieron                 | Proyecto conductor, mundo real y contraejemplo                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Dudas de metadatos                    | Ninguna                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| Fugas de volatilidad                  | No aplica: es `volatil` a propósito                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Solapes con otros módulos             | Ninguno                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| Datos de producto comprobados         | Ayuda oficial consultada el 12 de diciembre de 2026: OpenAI (Custom instructions for ChatGPT, Projects in ChatGPT, GPTs in ChatGPT y Custom GPT retirement and migration FAQ), Anthropic (Understanding Claude's personalization features), Mistral AI (Set custom instructions) y Google (Use Gems in Gemini Apps y About the transition from Gems to skills). Gemini no entra en la tabla: no se encontró una página oficial sobre sus instrucciones de cuenta. Hallazgo durante la redacción: ChatGPT retiró los GPT personalizados el 11 de diciembre de 2026, la víspera de redactar, y los Gems de Gemini desaparecen el 17 de diciembre. Conviene volver a comprobar esta lección en la revisión temprana |
| Tiempo del esquema de pantalla        | Sin esquema: la función es un único cuadro de texto en los ajustes, y la columna "Dónde está" basta. Se valida en la revisión temprana                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Términos nuevos del glosario          | 0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Dificultades de los lectores          | Pendiente                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |

### 05. Memoria entre conversaciones

| Métrica                               | Valor                                                                                                                                                                                                                    |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Palabras y minutos de lectura         | 1.159 palabras, 7,7 minutos a 150 ppm                                                                                                                                                                                    |
| Minutos de actividad (solo prácticas) | No aplica (`teoria`; "Pruébalo" en papel de unos 5 minutos)                                                                                                                                                              |
| ¿Un solo concepto?                    | Sí: el producto guarda notas y las añade al contexto                                                                                                                                                                     |
| Secciones forzadas                    | Ninguna                                                                                                                                                                                                                  |
| Ejemplos que cupieron                 | Proyecto conductor (el basilisco "asturiano" que mezcla memoria y canon), mundo real (autónomo y su régimen fiscal) y contraejemplo (el regalo sorpresa)                                                                 |
| Dudas de metadatos                    | `prerrequisitos: [01-01-06, 01-02-03]`: compara a fondo la memoria con la ventana de contexto y con las instrucciones                                                                                                    |
| Fugas de volatilidad                  | Ninguna: no nombra productos                                                                                                                                                                                             |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                                                                                       |
| Solapes con otros módulos             | Módulo 6, en el apartado de privacidad, que enlaza sin adelantar su contenido                                                                                                                                            |
| Datos de producto comprobados         | No aplica                                                                                                                                                                                                                |
| Tiempo del esquema de pantalla        | No aplica                                                                                                                                                                                                                |
| Términos nuevos del glosario          | 1 (conversación temporal). Enlaza "Memoria", que ya existía: su definición del glosario coincide con la lección y no se cambia. Para que esta sea su primera aparición enlazada, las lecciones 01 y 02 evitan la palabra |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                                                                                                |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                                                                                |
| Dificultades de los lectores          | Pendiente                                                                                                                                                                                                                |

### 06. La memoria en los chatbots de hoy

| Métrica                               | Valor                                                                                                                                                                                                                                                                                                                                                                                      |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Palabras y minutos de lectura         | 1.112 palabras, 7,4 minutos a 150 ppm                                                                                                                                                                                                                                                                                                                                                      |
| Minutos de actividad (solo prácticas) | No aplica (`herramienta`; "Pruébalo" de unos 10 minutos)                                                                                                                                                                                                                                                                                                                                   |
| ¿Un solo concepto?                    | Sí                                                                                                                                                                                                                                                                                                                                                                                         |
| Secciones forzadas                    | Ninguna                                                                                                                                                                                                                                                                                                                                                                                    |
| Ejemplos que cupieron                 | Proyecto conductor, mundo real y contraejemplo                                                                                                                                                                                                                                                                                                                                             |
| Dudas de metadatos                    | Ninguna                                                                                                                                                                                                                                                                                                                                                                                    |
| Fugas de volatilidad                  | No aplica: es `volatil` a propósito                                                                                                                                                                                                                                                                                                                                                        |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                                                                                                                                                                                                                                                         |
| Solapes con otros módulos             | Ninguno                                                                                                                                                                                                                                                                                                                                                                                    |
| Datos de producto comprobados         | Ayuda oficial consultada el 12 de diciembre de 2026: OpenAI (Memory in ChatGPT), Anthropic (Use Claude's chat search and memory), Google (memoria de conversaciones pasadas; lo que guardas e instrucciones) y Mistral AI (Memories, del modo antiguo). En Gemini no se encontró una conversación temporal en la ayuda consultada, y en Vibe la memoria es del modo antiguo, que se retira |
| Tiempo del esquema de pantalla        | Sin esquema: la función se controla desde un menú o un interruptor y la columna "Dónde está" basta (revisión temprana)                                                                                                                                                                                                                                                                     |
| Términos nuevos del glosario          | 0                                                                                                                                                                                                                                                                                                                                                                                          |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                                                                                                                                                                                                                                                                  |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                                                                                                                                                                                                                                                  |
| Dificultades de los lectores          | Pendiente                                                                                                                                                                                                                                                                                                                                                                                  |

### 07. Búsqueda web

| Métrica                               | Valor                                                                                                                                                      |
| ------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 1.017 palabras, 6,8 minutos a 150 ppm                                                                                                                      |
| Minutos de actividad (solo prácticas) | No aplica (`teoria`; "Pruébalo" de unos 5 minutos)                                                                                                         |
| ¿Un solo concepto?                    | Sí                                                                                                                                                         |
| Secciones forzadas                    | Ninguna                                                                                                                                                    |
| Ejemplos que cupieron                 | Proyecto conductor (el basilisco en fuentes antiguas frente al canon), mundo real (requisitos de un viaje) y contraejemplo (cifras de paro de hace un año) |
| Dudas de metadatos                    | `prerrequisitos: [01-01-07]`: razona a fondo con las alucinaciones. "Qué puede y qué no puede hacer un LLM" se enlaza con una glosa breve                  |
| Fugas de volatilidad                  | Ninguna: no nombra productos                                                                                                                               |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                         |
| Solapes con otros módulos             | Parte VI (cómo se hace por dentro), mencionada sin explicar el mecanismo                                                                                   |
| Datos de producto comprobados         | No aplica                                                                                                                                                  |
| Tiempo del esquema de pantalla        | No aplica                                                                                                                                                  |
| Términos nuevos del glosario          | 1 (búsqueda web). Enlaza "fecha de corte", ya existente                                                                                                    |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                                  |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                  |
| Dificultades de los lectores          | Pendiente                                                                                                                                                  |

### 08. La búsqueda web en los chatbots de hoy

| Métrica                               | Valor                                                                                                                                                                                                                                                                         |
| ------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 1.001 palabras, 6,7 minutos a 150 ppm                                                                                                                                                                                                                                         |
| Minutos de actividad (solo prácticas) | No aplica (`herramienta`; "Pruébalo" de unos 10 minutos)                                                                                                                                                                                                                      |
| ¿Un solo concepto?                    | Sí                                                                                                                                                                                                                                                                            |
| Secciones forzadas                    | Ninguna                                                                                                                                                                                                                                                                       |
| Ejemplos que cupieron                 | Proyecto conductor, mundo real y contraejemplo                                                                                                                                                                                                                                |
| Dudas de metadatos                    | Ninguna                                                                                                                                                                                                                                                                       |
| Fugas de volatilidad                  | No aplica: es `volatil` a propósito                                                                                                                                                                                                                                           |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                                                                                                                                            |
| Solapes con otros módulos             | Ninguno                                                                                                                                                                                                                                                                       |
| Datos de producto comprobados         | Ayuda oficial consultada el 12 de diciembre de 2026: OpenAI (Searching the web with ChatGPT), Anthropic (Enable and use web search) y Mistral AI (Web search and open URL). Gemini no entra en la tabla: no se encontró una página oficial sobre la activación de su búsqueda |
| Tiempo del esquema de pantalla        | Sin esquema: la función se controla desde un menú o un interruptor y la columna "Dónde está" basta (revisión temprana)                                                                                                                                                        |
| Términos nuevos del glosario          | 0                                                                                                                                                                                                                                                                             |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                                                                                                                                                     |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                                                                                                                                     |
| Dificultades de los lectores          | Pendiente                                                                                                                                                                                                                                                                     |

### 09. Análisis de archivos

| Métrica                               | Valor                                                                                                                                  |
| ------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 1.130 palabras, 7,5 minutos a 150 ppm                                                                                                  |
| Minutos de actividad (solo prácticas) | No aplica (`teoria`; "Pruébalo" de unos 10 minutos)                                                                                    |
| ¿Un solo concepto?                    | Sí: qué hace el _chatbot_ con cada tipo de archivo                                                                                     |
| Secciones forzadas                    | Ninguna                                                                                                                                |
| Ejemplos que cupieron                 | Proyecto conductor (tabla de criaturas del canon), mundo real (ventas de una tienda) y contraejemplo (extracto bancario fotografiado)  |
| Dudas de metadatos                    | `prerrequisitos: []`: la ventana de contexto y lo básico de adjuntar se glosan y se enlazan                                            |
| Fugas de volatilidad                  | Ninguna: no nombra productos                                                                                                           |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                     |
| Solapes con otros módulos             | Módulo 6: aviso de privacidad de lo que se sube, con enlace y sin adelantar su contenido. Módulo 1, lección 00, para adjuntar archivos |
| Datos de producto comprobados         | No aplica                                                                                                                              |
| Tiempo del esquema de pantalla        | No aplica                                                                                                                              |
| Términos nuevos del glosario          | 1 (análisis de archivos)                                                                                                               |
| Rondas de revisión con el autor       | Pendiente                                                                                                                              |
| Tiempo medido por los lectores        | Pendiente                                                                                                                              |
| Dificultades de los lectores          | Pendiente                                                                                                                              |

### 10. El análisis de archivos en los chatbots de hoy

| Métrica                               | Valor                                                                                                                                                                                                                                                                                                                                                                    |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Palabras y minutos de lectura         | 1.048 palabras, 7,0 minutos a 150 ppm                                                                                                                                                                                                                                                                                                                                    |
| Minutos de actividad (solo prácticas) | No aplica (`herramienta`; "Pruébalo" de unos 10 minutos)                                                                                                                                                                                                                                                                                                                 |
| ¿Un solo concepto?                    | Sí                                                                                                                                                                                                                                                                                                                                                                       |
| Secciones forzadas                    | Ninguna                                                                                                                                                                                                                                                                                                                                                                  |
| Ejemplos que cupieron                 | Proyecto conductor, mundo real y contraejemplo                                                                                                                                                                                                                                                                                                                           |
| Dudas de metadatos                    | Ninguna                                                                                                                                                                                                                                                                                                                                                                  |
| Fugas de volatilidad                  | No aplica: es `volatil` a propósito                                                                                                                                                                                                                                                                                                                                      |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                                                                                                                                                                                                                                       |
| Solapes con otros módulos             | Módulo 6, en "Cuándo no"                                                                                                                                                                                                                                                                                                                                                 |
| Datos de producto comprobados         | Ayuda oficial consultada el 12 de diciembre de 2026: OpenAI (Uploading files, Data analysis with ChatGPT y Free tier FAQ), Anthropic (Upload files to Claude), Google (subir archivos y límites de Gemini) y Mistral AI (Files and Canvas). El plan del intérprete de código de Vibe sale de su documentación, que lo describe como de pago; la página propia no se leyó |
| Tiempo del esquema de pantalla        | Sin esquema: la función se controla desde un menú o un interruptor y la columna "Dónde está" basta (revisión temprana)                                                                                                                                                                                                                                                   |
| Términos nuevos del glosario          | 0                                                                                                                                                                                                                                                                                                                                                                        |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                                                                                                                                                                                                                                                |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                                                                                                                                                                                                                                |
| Dificultades de los lectores          | Pendiente                                                                                                                                                                                                                                                                                                                                                                |

### 11. Investigación profunda

| Métrica                               | Valor                                                                                                                                             |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 9.81 palabras, 6,5 minutos a 150 ppm                                                                                                              |
| Minutos de actividad (solo prácticas) | No aplica (`teoria`; "Pruébalo" en papel de unos 5 minutos)                                                                                       |
| ¿Un solo concepto?                    | Sí                                                                                                                                                |
| Secciones forzadas                    | Ninguna                                                                                                                                           |
| Ejemplos que cupieron                 | Proyecto conductor (criaturas balcánicas para ampliar el canon), mundo real (ayudas al turismo rural) y contraejemplo (la capital de Australia)   |
| Dudas de metadatos                    | `prerrequisitos: [01-02-07]`: la compara a fondo con la búsqueda web                                                                              |
| Fugas de volatilidad                  | Ninguna: no nombra productos                                                                                                                      |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                |
| Solapes con otros módulos             | Módulo 4: presenta el agente con una frase y enlaza el módulo, sin adelantar cómo funcionan                                                       |
| Datos de producto comprobados         | No aplica                                                                                                                                         |
| Tiempo del esquema de pantalla        | No aplica                                                                                                                                         |
| Términos nuevos del glosario          | 2 (investigación profunda, agente). "Agente" se añade aquí porque es su primera aparición en el curso; el Módulo 4 debe partir de esta definición |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                         |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                         |
| Dificultades de los lectores          | Pendiente                                                                                                                                         |

### 12. La investigación profunda en los chatbots de hoy

| Métrica                               | Valor                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 1.000 palabras, 6,7 minutos a 150 ppm                                                                                                                                                                                                                                                                                                                                                                                                         |
| Minutos de actividad (solo prácticas) | No aplica (`herramienta`; "Pruébalo" de unos 10 minutos)                                                                                                                                                                                                                                                                                                                                                                                      |
| ¿Un solo concepto?                    | Sí                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Secciones forzadas                    | Ninguna                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Ejemplos que cupieron                 | Proyecto conductor, mundo real y contraejemplo                                                                                                                                                                                                                                                                                                                                                                                                |
| Dudas de metadatos                    | Ninguna                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Fugas de volatilidad                  | No aplica: es `volatil` a propósito                                                                                                                                                                                                                                                                                                                                                                                                           |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Solapes con otros módulos             | Módulo 4, a través de la lección 11                                                                                                                                                                                                                                                                                                                                                                                                           |
| Datos de producto comprobados         | Ayuda oficial consultada el 12 de diciembre de 2026: OpenAI (Deep research in ChatGPT), Anthropic (Use Research on Claude), Google (Deep Research y límites de Gemini) y Mistral AI (Deep Research, del modo antiguo). No se encontraron cifras de cuotas por plan en ninguna ayuda oficial. Regla de servicios de pago aplicada: en Claude es solo de pago, y "Pruébalo" usa el plan gratuito de Gemini y avisa de que en Claude es opcional |
| Tiempo del esquema de pantalla        | Sin esquema: la función se controla desde un menú o un interruptor y la columna "Dónde está" basta (revisión temprana)                                                                                                                                                                                                                                                                                                                        |
| Términos nuevos del glosario          | 0                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Dificultades de los lectores          | Pendiente                                                                                                                                                                                                                                                                                                                                                                                                                                     |

### 13. Espacios de edición

| Métrica                               | Valor                                                                                                                           |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 1.044 palabras, 7,0 minutos a 150 ppm                                                                                           |
| Minutos de actividad (solo prácticas) | No aplica (`teoria`; "Pruébalo" de unos 5 minutos)                                                                              |
| ¿Un solo concepto?                    | Sí                                                                                                                              |
| Secciones forzadas                    | Ninguna                                                                                                                         |
| Ejemplos que cupieron                 | Proyecto conductor (cuestionario de regiones), mundo real (nota de prensa) y contraejemplo (calculadora de nóminas sin revisar) |
| Dudas de metadatos                    | `prerrequisitos: []`                                                                                                            |
| Fugas de volatilidad                  | Ninguna: no nombra productos                                                                                                    |
| ¿Pedía movimiento o interacción?      | No                                                                                                                              |
| Solapes con otros módulos             | Ninguno. La lección 00 del Módulo 1 enlaza ahora esta lección donde menciona los espacios de edición                            |
| Datos de producto comprobados         | No aplica                                                                                                                       |
| Tiempo del esquema de pantalla        | No aplica                                                                                                                       |
| Términos nuevos del glosario          | 3 (espacio de edición, artefacto, lienzo)                                                                                       |
| Rondas de revisión con el autor       | Pendiente                                                                                                                       |
| Tiempo medido por los lectores        | Pendiente                                                                                                                       |
| Dificultades de los lectores          | Pendiente                                                                                                                       |

### 14. Los espacios de edición en los chatbots de hoy

| Métrica                               | Valor                                                                                                                                                                                                                                                                                                                                                                           |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 1.209 palabras, 8,1 minutos a 150 ppm                                                                                                                                                                                                                                                                                                                                           |
| Minutos de actividad (solo prácticas) | No aplica (`herramienta`; "Pruébalo" de unos 10 minutos)                                                                                                                                                                                                                                                                                                                        |
| ¿Un solo concepto?                    | Sí                                                                                                                                                                                                                                                                                                                                                                              |
| Secciones forzadas                    | Ninguna                                                                                                                                                                                                                                                                                                                                                                         |
| Ejemplos que cupieron                 | Proyecto conductor, mundo real y contraejemplo                                                                                                                                                                                                                                                                                                                                  |
| Dudas de metadatos                    | Ninguna                                                                                                                                                                                                                                                                                                                                                                         |
| Fugas de volatilidad                  | No aplica: es `volatil` a propósito                                                                                                                                                                                                                                                                                                                                             |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                                                                                                                                                                                                                                              |
| Solapes con otros módulos             | Ninguno                                                                                                                                                                                                                                                                                                                                                                         |
| Datos de producto comprobados         | Ayuda oficial consultada el 12 de diciembre de 2026: OpenAI (Working with writing blocks and code blocks), Anthropic (What are artifacts), Google (Canvas en Gemini y límites) y Mistral AI (Files and Canvas). Hallazgo: la ayuda de ChatGPT ya no describe Canvas, sino bloques de texto y de código con editor. No se leyó la página de Anthropic sobre compartir artefactos |
| Tiempo del esquema de pantalla        | Pendiente (autor). Ver la ficha del esquema de la lección 14                                                                                                                                                                                                                                                                                                                    |
| Términos nuevos del glosario          | 0                                                                                                                                                                                                                                                                                                                                                                               |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                                                                                                                                                                                                                                                       |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                                                                                                                                                                                                                                       |
| Dificultades de los lectores          | Pendiente                                                                                                                                                                                                                                                                                                                                                                       |

### 15. Generación de imágenes

| Métrica                               | Valor                                                                                                                                |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| Palabras y minutos de lectura         | 1.025 palabras, 6,8 minutos a 150 ppm                                                                                                |
| Minutos de actividad (solo prácticas) | No aplica (`teoria`; "Pruébalo" de unos 10 minutos)                                                                                  |
| ¿Un solo concepto?                    | Sí                                                                                                                                   |
| Secciones forzadas                    | Ninguna                                                                                                                              |
| Ejemplos que cupieron                 | Proyecto conductor (el trasgu del canon), mundo real (lámina del ciclo del agua) y contraejemplo (foto de un equipo que no existe)   |
| Dudas de metadatos                    | `prerrequisitos: []`                                                                                                                 |
| Fugas de volatilidad                  | Ninguna: no nombra productos                                                                                                         |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                   |
| Solapes con otros módulos             | Parte V para cómo funciona por dentro (no explica los modelos de difusión). Módulo 6 para la propiedad intelectual y los _deepfakes_ |
| Datos de producto comprobados         | No aplica                                                                                                                            |
| Tiempo del esquema de pantalla        | No aplica                                                                                                                            |
| Términos nuevos del glosario          | 2 (generación de imágenes, marca de agua). Enlaza _deepfake_, ya existente                                                           |
| Rondas de revisión con el autor       | Pendiente                                                                                                                            |
| Tiempo medido por los lectores        | Pendiente                                                                                                                            |
| Dificultades de los lectores          | Pendiente                                                                                                                            |

### 16. La generación de imágenes en los chatbots de hoy

| Métrica                               | Valor                                                                                                                                                                                                                                                                                                                                                           |
| ------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 1.043 palabras, 7,0 minutos a 150 ppm                                                                                                                                                                                                                                                                                                                           |
| Minutos de actividad (solo prácticas) | No aplica (`herramienta`; "Pruébalo" de unos 10 minutos)                                                                                                                                                                                                                                                                                                        |
| ¿Un solo concepto?                    | Sí                                                                                                                                                                                                                                                                                                                                                              |
| Secciones forzadas                    | Ninguna                                                                                                                                                                                                                                                                                                                                                         |
| Ejemplos que cupieron                 | Proyecto conductor, mundo real y contraejemplo                                                                                                                                                                                                                                                                                                                  |
| Dudas de metadatos                    | Ninguna                                                                                                                                                                                                                                                                                                                                                         |
| Fugas de volatilidad                  | No aplica: es `volatil` a propósito                                                                                                                                                                                                                                                                                                                             |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                                                                                                                                                                                                                              |
| Solapes con otros módulos             | Módulo 6, a través de la lección 15                                                                                                                                                                                                                                                                                                                             |
| Datos de producto comprobados         | Ayuda oficial consultada el 12 de diciembre de 2026: OpenAI (Images in ChatGPT y Free tier FAQ), Anthropic (Can Claude produce images?), Google (generar y editar imágenes, límites, comprobar imágenes de IA) y Mistral AI (Image generation y Content Credentials). No se encontraron cifras de límites gratuitos ni información de marcas de agua de ChatGPT |
| Tiempo del esquema de pantalla        | Sin esquema: la función se controla desde un menú o un interruptor y la columna "Dónde está" basta (revisión temprana)                                                                                                                                                                                                                                          |
| Términos nuevos del glosario          | 0                                                                                                                                                                                                                                                                                                                                                               |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                                                                                                                                                                                                                                       |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                                                                                                                                                                                                                       |
| Dificultades de los lectores          | Pendiente                                                                                                                                                                                                                                                                                                                                                       |

### 17. Voz e imagen: conversar más allá del texto

| Métrica                               | Valor                                                                                                                                    |
| ------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 1.007 palabras, 6,7 minutos a 150 ppm                                                                                                    |
| Minutos de actividad (solo prácticas) | No aplica (`teoria`; "Pruébalo" de unos 10 minutos)                                                                                      |
| ¿Un solo concepto?                    | Sí: entradas y salidas distintas del texto en la misma conversación                                                                      |
| Secciones forzadas                    | Ninguna                                                                                                                                  |
| Ejemplos que cupieron                 | Proyecto conductor (improvisar una criatura por voz), mundo real (código de error de una caldera) y contraejemplo (identificar una seta) |
| Dudas de metadatos                    | `prerrequisitos: []`: "modelo multimodal" se glosa en una frase y se enlaza la lección "Familias de modelos"                             |
| Fugas de volatilidad                  | Ninguna: no nombra productos                                                                                                             |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                       |
| Solapes con otros módulos             | Parte V (comprensión multimodal), enlazada sin explicar el mecanismo                                                                     |
| Datos de producto comprobados         | No aplica                                                                                                                                |
| Tiempo del esquema de pantalla        | No aplica                                                                                                                                |
| Términos nuevos del glosario          | 1 (modo de voz). Enlaza "modelo multimodal", ya existente                                                                                |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                |
| Dificultades de los lectores          | Pendiente                                                                                                                                |

### 18. Voz e imagen en los chatbots de hoy

| Métrica                               | Valor                                                                                                                                                                                                                                                                                                                                                      |
| ------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 1.077 palabras, 7,2 minutos a 150 ppm                                                                                                                                                                                                                                                                                                                      |
| Minutos de actividad (solo prácticas) | No aplica (`herramienta`; "Pruébalo" de unos 10 minutos)                                                                                                                                                                                                                                                                                                   |
| ¿Un solo concepto?                    | Sí                                                                                                                                                                                                                                                                                                                                                         |
| Secciones forzadas                    | Ninguna                                                                                                                                                                                                                                                                                                                                                    |
| Ejemplos que cupieron                 | Proyecto conductor, mundo real y contraejemplo                                                                                                                                                                                                                                                                                                             |
| Dudas de metadatos                    | Ninguna                                                                                                                                                                                                                                                                                                                                                    |
| Fugas de volatilidad                  | No aplica: es `volatil` a propósito                                                                                                                                                                                                                                                                                                                        |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                                                                                                                                                                                                                         |
| Solapes con otros módulos             | Ninguno                                                                                                                                                                                                                                                                                                                                                    |
| Datos de producto comprobados         | Ayuda oficial consultada el 12 de diciembre de 2026: OpenAI (ChatGPT Voice), Anthropic (Use voice mode), Google (Gemini Live, página de Android) y Mistral AI (Voice mode). Hallazgo: ChatGPT retiró sus modos de voz estándar y avanzado el 11 de diciembre de 2026. No se encontraron los planes de Gemini Live ni la cámara en directo de Claude y Vibe |
| Tiempo del esquema de pantalla        | Sin esquema: la función se controla desde un menú o un interruptor y la columna "Dónde está" basta (revisión temprana)                                                                                                                                                                                                                                     |
| Términos nuevos del glosario          | 0                                                                                                                                                                                                                                                                                                                                                          |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                                                                                                                                                                                                                                  |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                                                                                                                                                                                                                  |
| Dificultades de los lectores          | Pendiente                                                                                                                                                                                                                                                                                                                                                  |

### 19. Tareas programadas

| Métrica                               | Valor                                                                                                                                                                      |
| ------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 1.007 palabras, 6,7 minutos a 150 ppm                                                                                                                                      |
| Minutos de actividad (solo prácticas) | No aplica (`teoria`; "Pruébalo" en papel de unos 5 minutos)                                                                                                                |
| ¿Un solo concepto?                    | Sí                                                                                                                                                                         |
| Secciones forzadas                    | Ninguna                                                                                                                                                                    |
| Ejemplos que cupieron                 | Proyecto conductor (criatura semanal para la partida), mundo real (resumen de noticias del sector) y contraejemplo (responder a quejas por correo)                         |
| Dudas de metadatos                    | `prerrequisitos: []`                                                                                                                                                       |
| Fugas de volatilidad                  | Ninguna: no nombra productos                                                                                                                                               |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                                         |
| Solapes con otros módulos             | Módulo 5 (automatización con disparadores y varios pasos) y Módulo 4 (agentes), enlazados sin adelantar su contenido. La lección 00 del Módulo 1 enlaza ahora esta lección |
| Datos de producto comprobados         | No aplica                                                                                                                                                                  |
| Tiempo del esquema de pantalla        | No aplica                                                                                                                                                                  |
| Términos nuevos del glosario          | 1 (tarea programada)                                                                                                                                                       |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                                                  |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                                  |
| Dificultades de los lectores          | Pendiente                                                                                                                                                                  |

### 20. Las tareas programadas en los chatbots de hoy

| Métrica                               | Valor                                                                                                                                                                                                                                                                                                                                         |
| ------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 1.049 palabras, 7,0 minutos a 150 ppm                                                                                                                                                                                                                                                                                                         |
| Minutos de actividad (solo prácticas) | No aplica (`herramienta`; "Pruébalo" de unos 10 minutos)                                                                                                                                                                                                                                                                                      |
| ¿Un solo concepto?                    | Sí                                                                                                                                                                                                                                                                                                                                            |
| Secciones forzadas                    | Ninguna                                                                                                                                                                                                                                                                                                                                       |
| Ejemplos que cupieron                 | Proyecto conductor, mundo real y contraejemplo                                                                                                                                                                                                                                                                                                |
| Dudas de metadatos                    | Ninguna                                                                                                                                                                                                                                                                                                                                       |
| Fugas de volatilidad                  | No aplica: es `volatil` a propósito                                                                                                                                                                                                                                                                                                           |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                                                                                                                                                                                                            |
| Solapes con otros módulos             | Módulo 5, en las tareas por sucesos de ChatGPT                                                                                                                                                                                                                                                                                                |
| Datos de producto comprobados         | Ayuda oficial consultada el 12 de diciembre de 2026: OpenAI (Scheduled tasks in ChatGPT), Google (programaciones en Gemini) y Mistral AI (Schedule tasks, en prueba pública). Claude no tiene tareas programadas en su ayuda (se revisaron las colecciones de funciones, escritorio y móvil). No se pudo leer el reparto por planes de Gemini |
| Tiempo del esquema de pantalla        | Pendiente (autor). Ver la ficha del esquema de la lección 20                                                                                                                                                                                                                                                                                  |
| Términos nuevos del glosario          | 0                                                                                                                                                                                                                                                                                                                                             |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                                                                                                                                                                                                                     |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                                                                                                                                                                                                     |
| Dificultades de los lectores          | Pendiente                                                                                                                                                                                                                                                                                                                                     |

### 21. Elegir el asistente y la función

| Métrica                               | Valor                                                                                                                               |
| ------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 1.107 palabras, 7,4 minutos a 150 ppm                                                                                               |
| Minutos de actividad (solo prácticas) | No aplica (`teoria`; "Pruébalo" en papel de unos 10 minutos)                                                                        |
| ¿Un solo concepto?                    | Sí: un criterio de decisión en dos pasos                                                                                            |
| Secciones forzadas                    | Ninguna                                                                                                                             |
| Ejemplos que cupieron                 | Proyecto conductor (preparar una aventura), mundo real (informe de una abogada) y contraejemplo (plan caro para reescribir correos) |
| Dudas de metadatos                    | `prerrequisitos`: las diez lecciones de concepto, porque reúne sus criterios                                                        |
| Fugas de volatilidad                  | Ninguna: no nombra productos                                                                                                        |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                  |
| Solapes con otros módulos             | Módulo 6, en la pregunta sobre los datos                                                                                            |
| Datos de producto comprobados         | No aplica                                                                                                                           |
| Tiempo del esquema de pantalla        | No aplica                                                                                                                           |
| Términos nuevos del glosario          | 0. Primer diagrama Mermaid del curso (flujo de decisión); la guía ya lo prevé para estructura y flujo                               |
| Rondas de revisión con el autor       | Pendiente                                                                                                                           |
| Tiempo medido por los lectores        | Pendiente                                                                                                                           |
| Dificultades de los lectores          | Pendiente                                                                                                                           |

### 22. Configura tu asistente

El canon es un único documento corto, así que no hace falta trocearlo: la lección lo enlaza y no lo copia. Usa la pregunta de la práctica del Módulo 1 y tres preguntas de límites comprobadas contra el canon (qué come el basilisco, que el canon no dice; si hay dragones, con varias criaturas dragontinas pero ninguna llamada así; y las criaturas de Las Brañas).

| Métrica                               | Valor                                                                                                                                                                           |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 1.239 palabras, 8,3 minutos a 150 ppm                                                                                                                                           |
| Minutos de actividad (solo prácticas) | Estimación: entre 30 y 40 minutos para los dos pasos                                                                                                                            |
| ¿Un solo concepto?                    | Sí: combinar proyecto, documentos e instrucciones                                                                                                                               |
| Secciones forzadas                    | "Ejemplos", como en la práctica del Módulo 1: para no adelantar los resultados, solo lleva mundo real y contraejemplo, y el proyecto conductor está en "Pruébalo"               |
| Ejemplos que cupieron                 | Mundo real y contraejemplo                                                                                                                                                      |
| Dudas de metadatos                    | `volatilidad: estable` aunque se hace en un producto: remite a la lección 02 para los menús                                                                                     |
| Fugas de volatilidad                  | Ninguna: no nombra productos                                                                                                                                                    |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                                              |
| Solapes con otros módulos             | Módulo 3 (redactar las instrucciones) y Parte VI (sistemas que buscan en grandes volúmenes), solo mencionados                                                                   |
| Datos de producto comprobados         | No aplica. Regla de servicios de pago: los proyectos con documentos e instrucciones están en el plan gratuito de los cuatro _chatbots_ de la lección 02, así que no lleva aviso |
| Tiempo del esquema de pantalla        | No aplica                                                                                                                                                                       |
| Términos nuevos del glosario          | 0                                                                                                                                                                               |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                                                       |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                                       |
| Dificultades de los lectores          | Pendiente                                                                                                                                                                       |

### 23. Repaso: Chatbots y asistentes

Una pregunta por cada lección de concepto (01, 03, 05, 07, 09, 11, 13, 15, 17, 19 y 21) y otra por la práctica (22), con un reto final que amplía el guardián del canon.

| Métrica                               | Valor                                                                                                                                                              |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Palabras y minutos de lectura         | 1.386 palabras, 9,2 minutos a 150 ppm                                                                                                                              |
| Minutos de actividad (solo prácticas) | Estimación: unos 30 minutos para las 12 preguntas y el reto                                                                                                        |
| ¿Un solo concepto?                    | Sí: repaso del módulo                                                                                                                                              |
| Secciones forzadas                    | Ninguna                                                                                                                                                            |
| Ejemplos que cupieron                 | No aplica                                                                                                                                                          |
| Dudas de metadatos                    | `prerrequisitos`: las lecciones de concepto y la práctica, no las de herramienta, porque las preguntas no dependen de productos. Así el repaso puede ser `estable` |
| Fugas de volatilidad                  | Ninguna                                                                                                                                                            |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                                 |
| Solapes con otros módulos             | Ninguno                                                                                                                                                            |
| Datos de producto comprobados         | No aplica                                                                                                                                                          |
| Tiempo del esquema de pantalla        | No aplica                                                                                                                                                          |
| Términos nuevos del glosario          | 0                                                                                                                                                                  |
| Rondas de revisión con el autor       | Pendiente                                                                                                                                                          |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                          |
| Dificultades de los lectores          | Pendiente                                                                                                                                                          |

## Fichas de los esquemas de pantalla

<!-- Una ficha por esquema, en orden de lección. -->

### Esquema de la lección 02

- **Fichero:** `img/02-proyectos-chatgpt.excalidraw` e `img/02-proyectos-chatgpt.svg`
- **Producto y fecha de referencia:** ChatGPT, diciembre de 2026, según la ayuda oficial
  "Projects in ChatGPT" consultada el 12 de diciembre de 2026
- **Pie:** "Esquema de la interfaz de _ChatGPT_, diciembre de 2026" (ya está en la lección)
- **Qué muestra:** la página de un proyecto abierta, con la barra lateral a la izquierda
- **Elementos:**
  1. Barra lateral (gris), con una caja "Projects" y un botón "+" (violeta) y, debajo, dos proyectos
     de ejemplo: "El Bestiario" (naranja, seleccionado) y "Informe trimestral" (gris).
  2. Cabecera del proyecto (gris): el nombre "El Bestiario" y, a la derecha, el botón "•••" (violeta)
     con una caja desplegada "Project settings" que contiene el campo "Instructions" (violeta).
  3. Cuadro para escribir (azul), con el texto de ejemplo "¿Dónde vive el basilisco?".
  4. Lista de conversaciones del proyecto (gris), con dos conversaciones de ejemplo.
  5. Fuentes del proyecto (violeta), con un documento "canon-el-bestiario.md" (naranja) y el botón
     "Add sources".
- **Etiquetas:** "Projects", "+", "New project" (como texto del botón, si cabe), "•••", "Project
  settings", "Instructions", "Add sources". Sin logotipos ni iconos de la marca
- **Función destacada (violeta):** las tres piezas que distinguen un proyecto: el acceso a los
  proyectos de la barra lateral, las instrucciones ("Project settings") y las fuentes ("Add sources")
- **Texto alternativo:** el de la lección, que describe la barra lateral, el cuadro para escribir,
  la lista de conversaciones, el menú "•••" con "Project settings" y las fuentes con "Add sources"
- **Coincide con la tabla de la lección:** Sí: barra lateral, "Projects", "+" o "New project", menú
  "•••" y "Project settings" para las instrucciones, y "Add sources" para los documentos
- **Pendiente de comprobar al dibujar (autor):** la disposición exacta de las conversaciones y las
  fuentes en la página, que la ayuda no describe, y los textos de los botones si se usa la
  interfaz en castellano. Si se dibuja en castellano, hay que cambiar también la tabla y el texto
  alternativo de la lección
- **Tiempo de dibujo (autor):** 83 minutos

### Esquema de la lección 14

- **Fichero:** `img/14-lienzo-gemini.excalidraw` e `img/14-lienzo-gemini.svg`
- **Producto y fecha de referencia:** Gemini, diciembre de 2026, según la ayuda oficial "Canvas"
  (support.google.com/gemini/answer/16047321) consultada el 12 de diciembre de 2026
- **Pie:** "Esquema de la interfaz de _Gemini_, diciembre de 2026" (ya está en la lección)
- **Qué muestra:** la pantalla de Gemini con el lienzo abierto junto a la conversación
- **Elementos:**
  1. Columna izquierda, conversación (gris): un mensaje del usuario (azul), "Escribe una carta para
     pedir un día libre", y una respuesta breve del asistente (verde).
  2. Bajo la conversación, el cuadro de texto (gris) con el botón "Add files" y la opción "Canvas"
     (violeta).
  3. Columna derecha, panel del lienzo (violeta, el elemento principal), con un documento de tres
     párrafos en cajas grises.
  4. Barra superior del lienzo (gris) con los botones "Code" y "Share & export".
  5. Uno de los párrafos seleccionado (violeta) con la opción "Select & ask" flotando sobre él.
- **Etiquetas:** "Add files", "Canvas", "Share & export", "Code", "Select & ask". Sin logotipos ni
  iconos de la marca
- **Función destacada (violeta):** el panel del lienzo y "Select & ask", que son lo que distingue un
  espacio de edición de una respuesta normal
- **Texto alternativo:** el de la lección
- **Coincide con la tabla de la lección:** Sí: "Add files" > "Canvas" y "Share & export"
- **Pendiente de comprobar al dibujar (autor):** la posición exacta de "Code" y "Share & export" en la
  barra, y los textos si se usa la interfaz en castellano
- **Tiempo de dibujo (autor):**

### Esquema de la lección 20

- **Fichero:** `img/20-tareas-programadas-chatgpt.excalidraw` e
  `img/20-tareas-programadas-chatgpt.svg`
- **Producto y fecha de referencia:** ChatGPT, diciembre de 2026, según la ayuda oficial "Scheduled
  tasks in ChatGPT" consultada el 12 de diciembre de 2026
- **Pie:** "Esquema de la interfaz de _ChatGPT_, diciembre de 2026" (ya está en la lección)
- **Qué muestra:** la página de tareas programadas
- **Elementos:**
  1. Barra lateral (gris) con la entrada "Scheduled" seleccionada (violeta).
  2. Cabecera de la página (gris) con el botón "New task" (violeta).
  3. Lista de dos tareas (gris), cada una con su nombre, por ejemplo "Resumen de noticias del sector"
     y "Criatura de la semana" (esta en naranja, por _El Bestiario_), su frecuencia (violeta) y un
     menú "•••" con pausar, editar y borrar.
- **Etiquetas:** "Scheduled", "New task" y "•••". La frecuencia se escribe como la muestre el
  producto
- **Función destacada (violeta):** "Scheduled", "New task" y la frecuencia de cada tarea
- **Texto alternativo:** el de la lección
- **Coincide con la tabla de la lección:** Sí: barra lateral > "Scheduled" > "New task"
- **Pendiente de comprobar al dibujar (autor):** cómo muestra el producto la frecuencia y las
  opciones del menú de cada tarea, que la ayuda no detalla
- **Tiempo de dibujo (autor):**

## Formularios recibidos

<!-- Formularios de los lectores sobre las lecciones del Módulo 2, agrupados por lección. -->

## Formularios pendientes del Módulo 1

El change del Módulo 1 se archivó sin los formularios de los Lectores A y E sobre el módulo
completo. Cuando lleguen, se copian aquí, porque el change archivado no se edita. Después se
completan las fichas del Módulo 1 que quedaron pendientes, se compara la velocidad de referencia de
150 palabras por minuto con los tiempos medidos y se evalúan las reglas de "término no entendido" y
"tiempo medido distinto de la estimación".

Queda pendiente también la ronda de revisión del autor de las lecciones 03 y 05 a 13 del Módulo 1 y
de los dibujos 03 y 06 en la página publicada.

### Formularios recibidos del Módulo 1

<!-- Formato del formulario del lector, agrupados por lección de la 00 a la 13. -->

### Fichas del Módulo 1 completadas

<!-- Tiempo medido y dificultades de cada lección, con la referencia a su ficha del piloto archivado. -->

### Velocidad de lectura y reglas del Módulo 1

<!-- Comparación con 150 ppm y reglas activadas, con su decisión y dónde se aplica. -->

## Revisión temprana (lecciones 01 a 04)

Valida lo nuevo de este módulo: los dos primeros pares de concepto y herramienta y el primer
esquema de pantalla. Presta atención especial a la regla de menos de 750 palabras en las lecciones
02 y 04 y a si el esquema aporta frente a la tabla.

**Revisión parcial, sin formularios.** El 12 de diciembre de 2026 el autor entregó las lecciones
01 a 04 a los lectores, pero decidió no esperar a sus formularios para seguir redactando. Esta
revisión aplica las reglas que no dependen de los lectores. Las que sí dependen ("término no
entendido", "tiempo medido distinto de la estimación" y "el esquema no aporta") pasan a la revisión
final, junto con los formularios de las lecciones 01 a 04 cuando lleguen.

### Reglas activadas

Ninguna de las reglas evaluables se activa:

| Regla                                               | Señal observada                                                                                                           | Resultado    |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- | ------------ |
| Menos de 750 palabras                               | Las lecciones de herramienta 02 y 04 tienen 1.373 y 1.278 palabras. Las de concepto, 1.288 y 1.093                        | No se activa |
| Más de 2.250 palabras o dos ideas                   | La más larga, la 02, tiene 1.373 palabras. Cada lección trata una función                                                 | No se activa |
| Sección forzada                                     | Ninguna en las cuatro                                                                                                     | No se activa |
| Fuga de volatilidad / concepto que nombra productos | Las lecciones 01 y 03 no nombran productos. La 03 describe los asistentes personalizados sin nombres y los remite a la 04 | No se activa |
| Duda de metadatos repetida                          | Una duda por lección como mucho, distintas entre sí                                                                       | No se activa |
| El esquema no aporta frente a la tabla              | Sin datos: el esquema de la 02 no está dibujado y no hay formularios                                                      | Pendiente    |

### Otras decisiones

| Origen                                                                                                                                     | Decisión                                                                                                                                                                                            | Dónde se aplica                                     |
| ------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------- |
| Las lecciones de herramienta salen de 1.278 a 1.373 palabras, lejos del mínimo                                                             | Se mantiene un par de lecciones por función. La fusión que temía el diseño no hace falta                                                                                                            | Resto del módulo                                    |
| Los productos cambian mientras se redacta: ChatGPT retiró los GPT personalizados el 11 de diciembre de 2026 y Gemini retira los Gems el 17 | Las lecciones de herramienta citan los cambios anunciados con su fecha y enlazan la página oficial que los anuncia. La revisión final vuelve a comprobarlos                                         | Lección 04 y resto de lecciones de herramienta      |
| La ayuda oficial no siempre da el plan o el límite de una función                                                                          | La tabla lo dice ("La ayuda no distingue entre planes", "Sin límite publicado") en lugar de rellenarlo con fuentes secundarias. Un dato de fuente secundaria solo entra si se indica que lo es      | Tablas de las lecciones de herramienta              |
| Las etiquetas de la interfaz se comprueban en la ayuda en inglés                                                                           | Las tablas dan las etiquetas en inglés y avisan de que en castellano aparecen traducidas. Se confirma con los lectores en la revisión final                                                         | Todas las lecciones de herramienta                  |
| Funciones cuya interfaz es un cuadro de texto o un interruptor en los ajustes                                                              | Sin esquema de pantalla: la columna "Dónde está" basta. Solo llevan esquema las funciones con un espacio propio en la interfaz, para no sobrecargar al autor antes de saber si los esquemas aportan | Lecciones 04, 06, 08, 10, 12, 16 y 18 (sin esquema) |
| La plantilla no tiene una sección para los enlaces a la ayuda oficial                                                                      | Apartado "Ayuda oficial" al final de "Explicación". No se cambia la plantilla hasta ver si se repite en otros módulos                                                                               | Lecciones de herramienta                            |

### Pendiente para la revisión final

- Pasar los formularios de las lecciones 01 a 04 y evaluar con ellos las reglas que dependen de los
  lectores, sobre todo si el esquema de la 02 aporta frente a la tabla.
- Confirmar con los lectores si las etiquetas en inglés de las tablas les sirven con la interfaz en
  castellano.
- Volver a comprobar la lección 04 por la retirada de los GPT personalizados y de los Gems.

## Revisión final del módulo

### Cobertura

<!-- Las diez funciones del requisito, la lección de síntesis, la práctica y el repaso. -->

### Distribución de tamaños

<!-- Por separado para las lecciones de concepto y las de herramienta. -->

### Solapes con los Módulos 1, 4, 5 y 6 y la Parte V

### Esfuerzo total

<!-- Redacción, rondas de revisión, comprobación de datos de producto y dibujo de los esquemas. -->

### Velocidad de lectura

### Datos de producto

<!-- Lecciones de herramienta redactadas hace más de un mes, nueva comprobación y cambios. -->

### Reglas activadas y decisiones

## Para el siguiente change

**Borrador del 12 de diciembre de 2026**, escrito antes de la revisión final para que el change del
Módulo 3 pueda empezar ya. Se completa en la revisión final con lo que digan los formularios.

### Lo que deja este módulo

- **El patrón de pares funciona sin quedarse corto.** Las 10 lecciones de herramienta salieron de
  1.000 a 1.385 palabras, y las 11 de concepto, de 981 a 1.291. Ninguna se acerca al mínimo de 750
  ni al máximo de 2.250.
- **Redactar una lección de herramienta cuesta más en comprobación que en escritura.** Cada una
  necesitó leer de 3 a 8 páginas de ayuda oficial. Durante la redacción, tres funciones cambiaron o
  desaparecieron: los GPT personalizados de ChatGPT (11 de diciembre de 2026), los Gems de Gemini (17
  de diciembre de 2026) y los modos de voz estándar y avanzado de ChatGPT (11 de diciembre de 2026).
  Además, la ayuda de ChatGPT ya no describe Canvas.
- **Esquemas de pantalla.** Solo tres (lecciones 02, 14 y 20). El resto de funciones se controla
  desde un menú o un interruptor y la tabla basta. Queda por medir el tiempo de dibujo y si los
  lectores los encuentran útiles.

### Estimaciones para los Módulos 3 a 6

| Módulo                       | Temas del `README.md` | Lecciones estimadas | Observaciones                                                                                                                                                                                                                                                                |
| ---------------------------- | --------------------- | ------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 3. _Prompting_ de usuario    | 5                     | 8 a 9               | Casi todo `estable`: no necesita pares de herramienta. Fija el formato de la ficha de criatura. Primer módulo con el aviso "Si trabajas con tu propio mundo...". Parte de las tres preguntas de la lección 01-02-03 y de las instrucciones del guardián del canon (01-02-22) |
| 4. Agentes desde el usuario  | 9                     | 12 a 16             | Parte de la definición de agente del glosario (lección 01-02-11). Puede necesitar pares de concepto y herramienta para los agentes de navegador, de ordenador y de código, que son productos muy volátiles. Mermaid para los bucles                                          |
| 5. Automatización sin código | 5                     | 8 a 10              | Parte del límite de las tareas programadas (01-02-19 y 01-02-20). Las plataformas son volátiles: un par de concepto y herramienta para las plataformas. Comprobar la regla de servicios de pago, porque muchas plataformas limitan mucho el plan gratuito                    |
| 6. Uso responsable           | 5                     | 7 a 8               | Recibe los enlaces de 01-01-07, 01-01-11, 01-01-12 y, de este módulo, 01-02-05, 01-02-09, 01-02-15 y 01-02-21 (privacidad, propiedad intelectual, _deepfakes_). Casi todo `estable`                                                                                          |

Total previsto: entre 35 y 43 lecciones más para terminar la Parte I.

### Solapes que deben tener en cuenta otros changes

- **Módulo 3.** La lección 01-02-03 da tres preguntas para escribir instrucciones y la 01-02-22, un
  ejemplo de instrucciones de un asistente. El Módulo 3 debe ampliarlas, no repetirlas.
- **Módulo 4.** La 01-02-11 define "agente" con una frase y presenta la investigación profunda como
  un agente visto desde fuera; la 01-02-19 menciona los agentes al hablar de los límites de las tareas.
- **Módulo 5.** Las 01-02-19 y 01-02-20 separan las tareas programadas (por hora, un encargo) de las
  automatizaciones (por suceso, varios pasos), y la 01-02-20 cita las tareas por suceso de ChatGPT.
- **Módulo 6.** Avisos de privacidad en 01-02-01, 01-02-05, 01-02-09 y 01-02-21; propiedad intelectual
  y _deepfakes_ en 01-02-15; marcas de agua en 01-02-15 y 01-02-16.
- **Parte V.** Las 01-02-15 y 01-02-17 enlazan los módulos de multimodalidad sin explicar cómo
  funcionan los modelos.
- **Parte VI.** Las 01-02-07 y 01-02-22 mencionan, sin explicarlos, los sistemas que buscan en
  grandes volúmenes de documentos.

### Temas aplazados

Fuera de alcance de la propuesta, y siguen pendientes:

- El formato de la ficha de criatura (Módulo 3).
- Las tareas programadas como automatización completa, con disparadores y varios pasos (Módulo 5).
- La privacidad de los datos que se suben a un asistente, más allá de un aviso y un enlace (Módulo 6).
- Cómo funcionan por dentro la búsqueda, el análisis de archivos y la generación de imágenes, como
  RAG o los modelos de difusión (Partes V y VI).

Aparecidos durante el módulo:

- **Sección de ayuda oficial en las lecciones de herramienta.** Se resolvió con un apartado al final
  de "Explicación". Si los Módulos 4 y 5 lo repiten, conviene añadirlo a la plantilla.
- **Etiquetas de la interfaz en inglés.** Las tablas usan las de la ayuda en inglés. Hay que confirmar
  con los lectores que les sirven con la interfaz en castellano.
- **Revisión periódica de las lecciones de herramienta.** Con productos que cambian cada semana,
  conviene decidir cada cuánto se revisan las lecciones `volatil` después de publicar el curso.

### Formularios y revisiones pendientes

Las tareas del autor están, una por lección y lector, en `manual-tasks.md`, en la raíz del
repositorio:

- Formularios de los Lectores A y E del Módulo 1 completo (lecciones 00 a 13).
- Formularios de los Lectores A y E del Módulo 2 (lecciones 01 a 23).
- Revisión del autor de las lecciones 03 y 05 a 13 del Módulo 1 y de las 23 del Módulo 2.
- Los tres esquemas de pantalla del Módulo 2.
