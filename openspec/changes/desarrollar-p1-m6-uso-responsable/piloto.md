# Piloto del Módulo 6 de la Parte I: medición y revisión

Este fichero recoge los datos del piloto ligero del Módulo 6 (decisión 6 de `design.md`): una ficha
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

La lección 08 es una práctica: cada lector escribe su lista y la aplica a la guía del mundo del
Módulo 4 o a un trabajo propio, y anota qué eligió.

## Plantilla de ficha

Recuento de palabras sin _frontmatter_, sin bloques de código y sin las URL de los enlaces. Minutos
de lectura = palabras / 150. "Datos de producto comprobados" solo aplica a las lecciones de
herramienta, "Fuentes legales comprobadas", a las lecciones 01, 06 y 07, y "Tiempo del esquema de pantalla", a las que tienen esquema.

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
| Fuentes legales comprobadas           | No aplica / fuentes oficiales y fecha                     |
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

Las del piloto del Módulo 5, con la última fila cambiada para este módulo. Una regla solo se activa
con señales que se repiten o son claras, porque la muestra de lectores es pequeña.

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
| Ningún lector aplica su lista a un caso real o la deja de usar en una semana               | Revisar la lista base y el paso 4 de la práctica                     |

## Formulario del lector

```markdown
#### Lección LL, Lector X

- **Tiempo de lectura (minutos):**
- **Tiempo de actividad (minutos, solo prácticas o "Pruébalo"):**
- **Dónde me perdí:**
- **Términos que no entendí:**
- **Qué me sobró o se me hizo largo:**
- **El esquema de pantalla, ¿me ayudó a encontrar la función? (solo si lo hay):**
- **Práctica: ¿a qué caso aplicaste tu lista y la sigues usando una semana después? (solo la lección 08):**
```

## Fichas por lección

Se rellenaron al redactar. Recuento de términos nuevos del glosario: 4.

### 01. Qué no compartir con un asistente

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1141 / 8 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Los tres |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Módulo 2 (memoria), Módulos 4 y 5 (agentes y flujos): se enlazan sin repetirlos |
| Datos de producto comprobados | No aplica |
| Fuentes legales comprobadas | RGPD, art. 4.1 y art. 9.1 (EUR-Lex, versión española) para dato personal y categorías especiales, consultado el 12-12-2026; la lección no cita artículos. La definición del art. 4.1 y la lista del art. 9.1 se tomaron de un resumen de la página, no de la cita literal: el autor la comprueba |
| Tiempo del esquema de pantalla | No aplica |
| Términos nuevos del glosario | Dato personal |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente |
| Dificultades de los lectores | Pendiente |

### 02. Los controles de privacidad en los chatbots de hoy

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1208 / 8 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Los tres |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Todas las rutas, etiquetas y plazos: lección `volatil` |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Módulo 2, lección 06 (memoria y conversaciones temporales): se enlaza sin repetirla |
| Datos de producto comprobados | 12-12-2026. help.openai.com (7730893, 5722486, 7260999, 8914046), openai.com/enterprise-privacy; privacy.claude.com (12109829, 10023548, 9450526, 7996868, 10440198); support.google.com/gemini (13594961, 13278892); help.mistral.ai (682992, 455207, 347628, 347623). Sin confirmar: el valor por defecto del ajuste de Claude, los plazos de Vibe tras borrar, la revisión humana en ChatGPT, Claude y Vibe y el valor por defecto en Gemini para cuentas de trabajo. La lección dice que la ayuda no lo indica o no lo afirma |
| Fuentes legales comprobadas | No aplica |
| Tiempo del esquema de pantalla | Pendiente (autor) |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente |
| Dificultades de los lectores | Pendiente |

### 03. Verificar respuestas

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 910 / 6 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Los tres |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No: el diagrama es Mermaid |
| Solapes con otros módulos | Módulo 1, lección 07 (alucinaciones): se enlaza sin repetirla |
| Datos de producto comprobados | No aplica |
| Fuentes legales comprobadas | No aplica |
| Tiempo del esquema de pantalla | No aplica |
| Términos nuevos del glosario | Lectura lateral |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente |
| Dificultades de los lectores | Pendiente |

### 04. Sesgos visibles

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 960 / 6 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Los tres |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte VII, Módulo 5 (medición y auditoría): se enlaza |
| Datos de producto comprobados | No aplica |
| Fuentes legales comprobadas | No aplica |
| Tiempo del esquema de pantalla | No aplica |
| Términos nuevos del glosario | Ninguno (enlaza "Sesgo") |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente |
| Dificultades de los lectores | Pendiente |

### 05. Delegar sin perder práctica

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 937 / 6 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Los tres |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Módulo 1, lección 11: se enlaza sin repetirla |
| Datos de producto comprobados | No aplica |
| Fuentes legales comprobadas | No aplica |
| Tiempo del esquema de pantalla | No aplica |
| Términos nuevos del glosario | Sesgo de automatización |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente |
| Dificultades de los lectores | Pendiente |

### 06. Propiedad intelectual del contenido generado

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1124 / 7 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Los tres |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Módulo 2, lección 15 y Parte III, Módulo 6: se enlazan; la guía de estilo se resume a través del canon |
| Datos de producto comprobados | No aplica |
| Fuentes legales comprobadas | 12-12-2026. TJUE Infopaq C-5/08 (ap. 37) y Cofemel C-683/17 (ap. 29-30) en EUR-Lex; TRLPI art. 5.1 en el BOE (BOE-A-1996-8930, última actualización vista 30-03-2022). Que la salida pura de la IA no esté protegida es una inferencia, sin sentencia del TJUE: la lección lo dice con "puede no" y "es dudoso". No se encontraron los estudios de 2025 del Parlamento Europeo y la EUIPO |
| Tiempo del esquema de pantalla | No aplica |
| Términos nuevos del glosario | Dominio público |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente |
| Dificultades de los lectores | Pendiente |

### 07. Transparencia: cuándo decir que usas IA

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1005 / 7 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Los tres |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | "ya se aplican": depende de la fecha de aplicación del art. 50 |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Módulo 1, lección 12, y Parte VII, Módulo 5: se enlazan |
| Datos de producto comprobados | No aplica |
| Fuentes legales comprobadas | 12-12-2026. Reglamento (UE) 2024/1689, art. 50.2 y 50.4 (EUR-Lex); aplicación desde el 2-8-2026 según las páginas de la Comisión (marco regulador y código de buenas prácticas sobre contenido generado); el paquete ómnibus de IA, en vigor desde el 27-7-2026, no retrasa el art. 50 según los resúmenes de la Comisión. Sin leer: el texto del ómnibus en el DOUE ni el art. 113 |
| Tiempo del esquema de pantalla | No aplica |
| Términos nuevos del glosario | Ninguno (enlaza "*Deepfake*" y "Marca de agua") |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente |
| Dificultades de los lectores | Pendiente |

### 08. Crea tu lista de comprobación

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1149 / 8 |
| Minutos de actividad (solo prácticas) | 45 (más unos minutos una semana después) |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | "La idea clave" y "Explicación" cortas, como en las prácticas anteriores |
| Ejemplos que cupieron | Mundo real; el proyecto conductor va en el paso 3 |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Módulos 2, 3, 4 y 5: enlaza la biblioteca de prompts, las instrucciones, la guía y la automatización |
| Datos de producto comprobados | No aplica |
| Fuentes legales comprobadas | No aplica |
| Tiempo del esquema de pantalla | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente |
| Dificultades de los lectores | Pendiente |

### 09. Repaso: Uso responsable

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1339 / 9 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | No aplica (repaso) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna: la pregunta sobre un producto se cambió por una sobre los planes de empresa |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Fuentes legales comprobadas | No aplica |
| Tiempo del esquema de pantalla | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor | Pendiente |
| Tiempo medido por los lectores | Pendiente |
| Dificultades de los lectores | Pendiente |

## Fichas de los esquemas de pantalla

### Esquema de la lección 02

- **Fichero:** `img/02-controles-de-datos-chatgpt.excalidraw` e `img/02-controles-de-datos-chatgpt.svg`
- **Producto y fecha de referencia:** _ChatGPT_, diciembre de 2026
- **Pie:** "Esquema de la interfaz de _ChatGPT_, diciembre de 2026"
- **Qué muestra:** la ventana de ajustes con la sección de controles de datos abierta
- **Elementos:** a la izquierda, la lista de secciones de los ajustes (gris), con "Data controls"
  seleccionada; a la derecha, la lista de opciones de esa sección: arriba el interruptor "Improve the
  model for everyone" y, más abajo, "Export data" (gris). El resto, en gris
- **Etiquetas:** "Settings", "Data controls", "Improve the model for everyone" y "Export data", según la
  ayuda de OpenAI (artículos 7730893 y 7260999); el autor comprueba si la interfaz en español las
  traduce y usa las que vea
- **Función destacada (violeta):** el interruptor "Improve the model for everyone"
- **Texto alternativo:** el de la lección: "Esquema de los ajustes de ChatGPT con la sección Data
  controls abierta, el interruptor Improve the model for everyone destacado y debajo la opción Export
  data"
- **Coincide con la tabla de la lección:** Sí
- **Tiempo de dibujo (autor):** Pendiente

## Formularios recibidos

Ninguno todavía.

## Revisión final

Pendiente de los formularios de los lectores.

## Para el siguiente change

Borrador escrito al redactar. Se completa en la revisión final (tarea 4.3) con lo que digan los
lectores.

**Cierre de la Parte I.** Con este módulo, la Parte I tiene todas sus lecciones redactadas. Queda
pendiente, en `manual-tasks.md`:

- los esquemas de pantalla de los Módulos 2, 4, 5 y 6 (los SVG que faltan son los únicos enlaces rotos
  del curso);
- la entrega y la recogida de formularios de los Lectores A y E de los Módulos 2 a 6, y la revisión final
  de cada piloto, que puede cambiar alguna lista de lecciones;
- las comprobaciones de datos de producto del Módulo 5 y de las afirmaciones legales de las lecciones
  01-06-01, 01-06-06 y 01-06-07.

**Lo que la Parte II debe saber de la Parte I:**

- El alumno ya conoce, como usuario, *tokens*, ventana de contexto, alucinaciones, agentes, herramientas,
  subagentes y flujos con un paso de LLM. La Parte II explica cómo funcionan por dentro, sin repetir el
  uso.
- El glosario ya tiene los términos de la Parte I; la Parte II los enlaza en lugar de redefinirlos.
- *El Bestiario* tiene una guía del mundo (Módulo 4) y un flujo de propuestas de criatura (Módulo 5)
  que pueden servir de datos o ejemplos.

**Fuera de alcance de este change, para módulos posteriores:**

- el detalle del Reglamento General de Protección de Datos y las licencias de datos y modelos (Parte III,
  Módulo 6);
- la medición y auditoría de sesgos y el cumplimiento del Reglamento Europeo de IA (Parte VII, Módulo 5);
- la seguridad de los sistemas de IA (Parte VI, Módulo 13), ya enlazada desde 01-04-04;
- el asesoramiento legal, que el curso no da.
