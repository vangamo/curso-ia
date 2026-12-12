# Piloto del Módulo 5 de la Parte I: medición y revisión

Este fichero recoge los datos del piloto ligero del Módulo 5 (decisión 6 de `design.md`): una ficha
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

La lección 09 es una práctica: cada lector la hace con su propia tarea o con el flujo de propuestas de
criatura, y anota qué eligió.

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

Las del piloto del Módulo 4, con la última fila cambiada para este módulo. Una regla solo se activa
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
| Ningún lector consigue dejar la automatización activa con el plan gratuito                 | Revisar la plataforma de la práctica y la lección 06                 |

## Formulario del lector

```markdown
#### Lección LL, Lector X

- **Tiempo de lectura (minutos):**
- **Tiempo de actividad (minutos, solo prácticas o "Pruébalo"):**
- **Dónde me perdí:**
- **Términos que no entendí:**
- **Qué me sobró o se me hizo largo:**
- **El esquema de pantalla, ¿me ayudó a encontrar la función? (solo si lo hay):**
- **Práctica: ¿qué tarea automatizaste y sigue activa una semana después? (solo la lección 09):**
```

## Fichas por lección

Recuento sin *frontmatter*, sin bloques de código y sin las URL de los enlaces. Términos nuevos del
glosario en el módulo: 6 (acción, automatización, conector, disparador, ejecución y flujo). "Punto de
control humano" ya existía y se enlaza en la lección 08.

### 01. Qué tareas se pueden automatizar

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1244 palabras, 8.3 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M2 01-02-19 y M4 01-04-01: enlazados en la tabla de automatización, tarea programada y agente; M1 01-01-07 (alucinaciones): enlazado |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | automatización, flujo |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 02. Disparadores, pasos y acciones

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1019 palabras, 6.8 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | Ninguno |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | disparador, acción |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 03. Plataformas de flujos

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1042 palabras, 6.9 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M6: enlazado para los criterios de privacidad, sin adelantarlos; M2 01-02-19: enlazado en "Cuándo no" |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | conector, ejecución |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 04. Las plataformas de flujos de hoy

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1253 palabras, 8.4 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Todas las de la tabla, como corresponde a una lección `volatil` |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M2 01-02-20 (tareas con disparador de ChatGPT): enlazado sin repetirlo |
| Datos de producto comprobados         | Páginas oficiales consultadas el 12 de diciembre de 2026: Make (make.com/en/pricing y help.make.com/credits), Zapier (zapier.com/pricing), n8n (n8n.io/pricing, prueba de n8n Cloud y aviso legal, que da Berlín), Microsoft (Power Automate licensing types y deep dive) e IFTTT (ifttt.ai/plans). No confirmado en página oficial: el país de Make (el pie de su web dice "Celonis, Inc."; que nació en Praga y es de Celonis se da por conocido), si las funciones de IA de IFTTT entran en su plan gratuito, la frecuencia de comprobación de IFTTT gratis, si las licencias de Microsoft 365 para particulares incluyen Power Automate y si los precios de Make mostrados son con pago mensual o anual. Las etiquetas de Make del "Pruébalo" (*Watch New Rows*) salen de la ayuda y de su comunidad |
| Tiempo del esquema de pantalla        | Pendiente (autor). Ver la ficha del esquema de la lección 04 |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 05. Un paso con LLM

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1034 palabras, 6.9 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M3 01-03-01, 01-03-05 y 01-03-08: enlazados sin repetirlos |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 06. El paso con LLM en las plataformas de hoy

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1332 palabras, 8.9 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Todas las de la tabla |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M4 01-04-01 y Parte VI, Módulos 12 y 13: enlazados sin explicarlos |
| Datos de producto comprobados         | Páginas oficiales consultadas el 12 de diciembre de 2026: Make (help.make.com/credits; página de Make AI Agents, que lo da en beta y en todos los planes), Zapier (pricing y "AI by Zapier model tier pricing", actualizada el 10 de diciembre de 2026: en el plan gratuito no se puede publicar un flujo con ese paso), n8n (gateway credits y pricing), Microsoft (licencias: AI Builder no incluido en la licencia gratuita) e IFTTT (plans). Por el extracto del buscador, sin leer la página: el nombre *Simple Text Prompt* y el límite semanal de 200.000 tokens de entrada en el plan gratuito de Make (apps.make.com/ai-tools y blog de Make). No confirmado: las etiquetas exactas del panel del módulo y el cambio de tarifas de IA de Make del 10 de diciembre de 2026, que su ayuda anunciaba |
| Tiempo del esquema de pantalla        | Pendiente (autor). Ver la ficha del esquema de la lección 06 |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 07. Cuando el flujo falla

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1024 palabras, 6.8 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | Ninguno |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 08. El punto de control humano en un flujo

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 922 palabras, 6.1 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M4 01-04-04 y el término del glosario: enlazados sin redefinirlos. La definición del glosario ya cita las automatizaciones |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | Ninguno (punto de control humano ya existía) |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 09. Crea tu automatización

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1433 palabras, 9.6 minutos |
| Minutos de actividad (solo prácticas) | Entre 60 y 90 minutos, más unos 10 al cabo de unos días, sin medir |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Mundo real (el proyecto conductor es la propia práctica) |
| Dudas de metadatos                    | `volatilidad: estable`, como pide el escenario "Lecciones de concepto sin producto", aunque los pasos 3 y 5 usan las etiquetas de Make |
| Fugas de volatilidad                  | Los nombres de los módulos de Make (*Watch New Rows*, *Simple Text Prompt*, *Router*, *Add a Row*) y el intervalo de 15 minutos del plan gratuito. Si Make cambia, hay que revisar esta práctica además de la lección 06 |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M6: enlazado para los datos que salen del flujo |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 10. Repaso: Automatización sin código

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1400 palabras, 9.3 minutos |
| Minutos de actividad (solo prácticas) | Unos 30 minutos para las preguntas y 30 para el reto, sin medir |
| ¿Un solo concepto?                    | No aplica |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | No aplica |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | La pregunta 6 depende de los planes de Zapier y n8n |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | Ninguno |
| Datos de producto comprobados         | No aplica |
| Tiempo del esquema de pantalla        | No aplica |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

## Fichas de los esquemas de pantalla

### Esquema de la lección 04

- **Fichero:** `img/04-escenario-make.excalidraw` e `img/04-escenario-make.svg`
- **Producto y fecha de referencia:** _Make_, diciembre de 2026
- **Pie:** "Esquema de la interfaz de _Make_, diciembre de 2026"
- **Qué muestra:** el editor de escenarios con un escenario de tres módulos
- **Elementos:** en el centro, tres círculos unidos por líneas de izquierda a derecha: el disparador de
  Google Sheets (azul, con la marca de disparador), el paso de IA (verde) y la acción de Google Sheets
  (verde). Abajo, la barra de herramientas del editor (gris), con el botón para ejecutar una vez y el
  interruptor de programación (violeta). El resto, en gris
- **Etiquetas:** el texto exacto del botón de ejecutar una vez y del interruptor de programación no se
  confirmó en la ayuda: el autor los copia de la interfaz. Los nombres de los módulos, tal como
  aparecen en el editor
- **Función destacada (violeta):** el botón de ejecutar una vez y el interruptor de programación
- **Texto alternativo:** el de la lección: "Esquema del editor de escenarios de Make con tres módulos
  unidos por líneas de izquierda a derecha, el primero marcado como disparador, y abajo la barra con el
  botón para ejecutar una vez y el interruptor de programación destacado"
- **Coincide con la tabla de la lección:** Sí
- **Tiempo de dibujo (autor):** Pendiente

### Esquema de la lección 06

- **Fichero:** `img/06-simple-text-prompt-make.excalidraw` e `img/06-simple-text-prompt-make.svg`
- **Producto y fecha de referencia:** _Make_, diciembre de 2026
- **Pie:** "Esquema de la interfaz de _Make_, diciembre de 2026"
- **Qué muestra:** el panel de configuración del módulo _Simple Text Prompt_ de Make AI Toolkit
- **Elementos:** a la izquierda, el panel del módulo, de arriba abajo: la conexión (gris), el selector
  de modelo (gris) y el cuadro del _prompt_ (azul), con un campo del disparador insertado como una
  pastilla de color. A la derecha, el panel de campos de los módulos anteriores (violeta), con los
  nombres de las columnas de la hoja. Abajo, el botón de guardar (gris)
- **Etiquetas:** los nombres de los campos del panel no se confirmaron en la ayuda oficial: el autor los
  copia de la interfaz. Si el módulo tiene un campo de formato de respuesta, dibujarlo y avisar para
  ajustar la lección
- **Función destacada (violeta):** el panel de campos, del que se insertan los datos del flujo en el
  _prompt_
- **Texto alternativo:** el de la lección: "Esquema del panel de configuración del módulo Simple Text
  Prompt de Make, con el selector de modelo arriba, el cuadro del prompt en el centro con un campo del
  disparador insertado, y a la derecha el panel de campos de los módulos anteriores destacado"
- **Coincide con la tabla de la lección:** Sí
- **Tiempo de dibujo (autor):** Pendiente

## Plataforma de la práctica

Comprobado el 12 de diciembre de 2026 al redactar las lecciones 04 y 06 (tareas 2.4 y 2.6):

- **Qué plataformas admiten gratis un disparador, un paso con LLM y una acción sin instalar nada:**
  - **Make:** sí. Tiene 1.000 créditos al mes y 2 escenarios activos, y la IA incluida (*Make's AI
    Provider*) está en todos los planes.
  - **Zapier:** no. Su plan gratuito admite flujos de dos pasos y no deja publicar un paso de *AI by
    Zapier*.
  - **n8n:** solo durante la prueba de 14 días.
  - **Power Automate:** sin IA en la licencia gratuita.
  - **IFTTT:** no confirmado.
- **Decisión:** la práctica se hace en Make. No hace falta el aviso de plan de pago.
- **Clave de API:** no hace falta. *Simple Text Prompt* usa la IA incluida de Make, sin cuentas en
  proveedores de modelos. Por eso no se añade ninguna regla a la guía de estilo (tarea 2.10). La
  duda sobre si el nivel gratuito de la API de Gemini se puede usar desde la Unión Europea queda sin
  resolver, porque la práctica no lo necesita.
- **Conexiones de Google:**
  - Make exige un cliente OAuth propio, creado en la consola de Google, para conectar un Gmail
    personal. Lo dice su ayuda, y la comunidad describe fallos con ese camino. Por eso la práctica no
    usa Gmail: el punto de control es el estado "pendiente" en la hoja de revisión.
  - La conexión de Google Sheets no tiene esa restricción en lo consultado. El autor lo comprueba al
    hacer la práctica.
- **Separar la respuesta en columnas:** la práctica deja la respuesta del modelo en una sola columna y
  comprueba el formato con un filtro que busca el texto. Separarla en columnas exigiría expresiones
  regulares o un módulo de JSON, que quedan fuera de un módulo sin código.

## Formularios recibidos

Ninguno todavía.

## Revisión final

Pendiente de los formularios de los lectores.

## Para el siguiente change

**Borrador, sin formularios de los lectores.** Se completará en la revisión final.

### Estimaciones

- **Real del Módulo 5:** 10 lecciones, en el máximo de las 8 a 10 estimadas.
  - Todas quedaron entre 922 y 1.433 palabras, así que no se activa ninguna regla de tamaño.
  - La más corta es la 08 (punto de control humano); la más larga, la práctica.
  - Las de herramienta (1.253 y 1.332) siguen siendo de las más largas, por la tabla de cinco
    plataformas.
- **Módulo 6 (uso responsable):** se mantiene la estimación de 7 a 8 lecciones de contenido, más la
  práctica y el repaso.
  - Las lecciones anteriores le dejan promesas concretas: qué no compartir con un asistente (01-01-00,
    01-02-02, 01-02-05, 01-02-09 y 01-02-21), verificar respuestas de forma sistemática (01-01-07),
    la pérdida de práctica al delegar (01-01-11), los sesgos visibles, la propiedad intelectual de las
    imágenes "al estilo de" (01-02-15) y la transparencia sobre el propio uso de la IA (01-01-12).
  - Los controles de privacidad de los *chatbots* son de producto y piden un par de concepto y
    herramienta. Es la única excepción a "todas de concepto".

### Solapes

- **Módulo 6:**
  - Las lecciones 03 y 09 enlazan el Módulo 6 para los datos que salen de un flujo hacia la
    plataforma y el proveedor del modelo. Puede usar el flujo de propuestas de criatura como ejemplo
    de datos no sensibles.
  - La lección 06 avisa de no pegar claves de API en un *chatbot*. El Módulo 6 lo puede incluir en
    "qué no compartir".
- **Parte VI:**
  - La lección 06 nombra los pasos de agente de Make, Zapier y n8n y enlaza el Módulo 12.
  - Las claves de API enlazan el Módulo 13.
  - El Módulo 12 debe partir de los conceptos de este módulo (disparador, paso con LLM, ruta de error
    y punto de control humano) sin volver a explicarlos.
- **Parte II:** las claves de API se nombran como "una contraseña para programas", sin explicar qué es
  una API.

### Temas aplazados

- Separar la respuesta del modelo en columnas (JSON, expresiones regulares) y los *webhooks*: quedan
  fuera de un módulo sin código.
- Las automatizaciones con Gmail personal en Make, por la restricción de Google.
- Los pasos de agente dentro de un flujo (Parte VI, Módulo 12).
- Las tareas pendientes de los changes de los Módulos 2 a 4, que siguen en esos changes y en
  `manual-tasks.md`.

### Pendiente de decidir con el autor

- Los dos esquemas de pantalla de Make, con las etiquetas que no se pudieron confirmar en la ayuda.
- La práctica, que el autor hace en Make para comprobar las etiquetas, el tiempo y el gasto de
  créditos. Si la conexión de Google Sheets o el filtro por texto dan problemas, se revisan los pasos
  3 y 4.
- Los datos no confirmados de las fichas de las lecciones 04 y 06: el país de Make, la IA de IFTTT
  en su plan gratuito y las etiquetas del módulo *Simple Text Prompt*.
