# Piloto de la Parte II: medición y revisión

Este fichero recoge los datos del piloto ligero de la Parte II (decisión 18 de `design.md`):

- los datos de producto comprobados;
- una ficha por lección, agrupadas por módulo;
- las fichas de las ilustraciones y de los esquemas de pantalla;
- los formularios de los lectores;
- los puntos de control del autor;
- la revisión final;
- la sección "Para el siguiente change".

No hay revisión temprana: cada módulo se redacta completo, pasa su punto de control con el autor y se
revisa al final con los formularios.

## Cómo se usa

1. Al terminar de redactar una lección, copia la [plantilla de ficha](#plantilla-de-ficha) en la
   sección de su módulo y rellena todo salvo los campos de los lectores.
2. Si la lección tiene una ilustración o un esquema de pantalla, copia su
   [plantilla](#plantilla-de-ficha-de-la-ilustración-o-del-esquema) en
   [Fichas de las ilustraciones y los esquemas](#fichas-de-las-ilustraciones-y-los-esquemas). El autor
   la dibuja.
3. Al terminar un módulo, anota lo que decida el autor en su [punto de control](#puntos-de-control).
4. Cuando un lector termine una lección, copia el [formulario](#formulario-del-lector) en
   [Formularios recibidos](#formularios-recibidos). Las tareas de entrega y recogida están en
   `manual-tasks.md`, en la raíz del repositorio.
5. En la revisión final, pasa a cada ficha la media de los tiempos y las dificultades, aplica las
   [reglas de decisión](#reglas-de-decisión) y anota lo decidido.

## Lectores

Los lectores se identifican con una letra y su perfil, **nunca con su nombre**.

| Lector   | Perfil                                                                 | Qué lee                  |
| -------- | ---------------------------------------------------------------------- | ------------------------ |
| Autor    | Técnico                                                                | Toda la parte            |
| Lector E | No técnico: maneja ofimática y ha usado _chatbots_ de forma esporádica | Módulos 1 y 2            |
| Lector A | Técnico júnior: poca experiencia con IA, agentes y programación        | Toda la parte            |

El Lector E sigue el camino de quien llega de la Parte I sin programar: el Módulo 1 completo, sin
itinerario rápido, y el Módulo 2. Las prácticas se hacen en el equipo de cada lector, que anota su
sistema operativo.

## Plantilla de ficha

Recuento de palabras sin _frontmatter_, sin bloques de código y sin las URL de los enlaces. Minutos
de lectura = palabras / 150. Para las lecciones con código, el recuento de palabras no incluye los
bloques de código, pero la ficha anota cuántos tiene.

- "Datos de producto comprobados" solo aplica a las lecciones de herramienta.
- "Código y pruebas" y "Proveedores probados" solo aplican a las lecciones con código en `codigo/`.
- "Adelantos del Módulo 3" solo aplica a las lecciones del Módulo 1 que adelantan la terminal, el
  editor, la clave o HTTP (decisión 11).

```markdown
### LL. Título de la lección

| Métrica                               | Valor                                                       |
| ------------------------------------- | ----------------------------------------------------------- |
| Palabras y minutos de lectura         |                                                             |
| Bloques de código                     |                                                             |
| Minutos de actividad (solo prácticas) |                                                             |
| ¿Un solo concepto?                    | Sí / No: segunda idea que apareció                          |
| Secciones forzadas                    | Ninguna / cuáles                                            |
| Ejemplos que cupieron                 | Proyecto conductor / mundo real / contraejemplo             |
| Dudas de metadatos                    | Ninguna / campo y motivo                                    |
| Fugas de volatilidad                  | Ninguna / nombres o cifras que caducan                      |
| ¿Pedía movimiento o interacción?      | No / Sí: por qué                                            |
| Solapes con otros módulos             | Ninguno / módulo y cómo se resuelve                         |
| Datos de producto comprobados         | No aplica / fecha y fuentes                                 |
| Código y pruebas                      | No aplica / ruta, número de pruebas y si pasan              |
| Proveedores probados                  | No aplica / proveedores con los que pasó la prueba `real`   |
| Adelantos del Módulo 3                | No aplica / tema y lección que lo explica a fondo           |
| Ilustración o esquema                 | No aplica / fichero y minutos de dibujo (autor)             |
| Términos nuevos del glosario          |                                                             |
| Rondas de revisión con el autor       |                                                             |
| Tiempo medido por los lectores        | Lectura: media / Actividad: media                           |
| Dificultades de los lectores          |                                                             |
```

## Plantilla de ficha de la ilustración o del esquema

Claude la prepara al redactar la lección. El autor dibuja con ella, siguiendo la guía de estilo, y
anota el tiempo. Los esquemas de pantalla llevan además el producto y la fecha de referencia.

```markdown
### Lección MM-LL: ilustración / esquema de pantalla

- **Fichero:** `img/LL-slug.excalidraw` e `img/LL-slug.svg`
- **Producto y fecha de referencia (solo esquemas):** _Producto_, mes de año
- **Pie:**
- **Qué muestra:**
- **Elementos:** formas, de arriba abajo o de izquierda a derecha, con su color
- **Etiquetas:** textos exactos
- **Elemento destacado (violeta):**
- **Texto alternativo:**
- **Coincide con el texto de la lección:** Sí / No: qué difiere
- **Tiempo de dibujo (autor):**
```

## Reglas de decisión

Las del piloto del Módulo 6 de la Parte I, sin la regla de la lista de comprobación y con tres reglas
nuevas para el código, al final. Una regla solo se activa con señales que se repiten o son claras,
porque la muestra de lectores es pequeña.

| Señal                                                                                      | Decisión en la revisión                                                  |
| ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------ |
| Más de 2.250 palabras o dos ideas principales                                              | Dividir la lección                                                       |
| Menos de 750 palabras                                                                      | Fusionar la lección o revisar el mínimo de 5 minutos                     |
| Sección forzada en la mitad o más de las lecciones de un tipo                              | Hacerla opcional para ese tipo en la plantilla                           |
| Fuga de volatilidad                                                                        | Mover el contenido a la lección de herramienta                           |
| La misma duda de metadatos repetida                                                        | Aclarar la regla en la guía de estilo                                    |
| Un término aparece como "no entendido" en dos o más lecciones                              | Explicarlo antes o en otro lugar del módulo                              |
| El tiempo medido por los lectores difiere claramente de la estimación                      | Corregir la velocidad de lectura de referencia                           |
| Un esquema de pantalla no aporta frente a la tabla, según los lectores o el autor          | Quitar ese esquema y valorar si se reducen los del resto de la parte     |
| Una lección de herramienta repite su lección de concepto o la de concepto nombra productos | Mover el contenido a la lección que le corresponde                       |
| Un lector no consigue ejecutar el código de una lección siguiendo solo el texto            | Revisar los pasos de esa lección y del recuadro de adelanto que la precede |
| La instalación (02-01-02, 02-04-03) falla en un sistema operativo                          | Añadir los pasos de ese sistema y probarlos                              |
| El Lector E abandona el Módulo 1 antes de la práctica                                      | Revisar el ritmo de 03 a 13 y valorar dividir lecciones                  |

## Formulario del lector

```markdown
#### Lección MM-LL, Lector X

- **Sistema operativo:**
- **Tiempo de lectura (minutos):**
- **Tiempo de actividad (minutos, solo prácticas o "Pruébalo"):**
- **Dónde me perdí:**
- **Términos que no entendí:**
- **Qué me sobró o se me hizo largo:**
- **¿El código funcionó siguiendo solo el texto? Si no, en qué paso te atascaste (solo si hay código):**
- **La ilustración o el esquema, ¿me ayudó? (solo si lo hay):**
```

## Datos de producto

Comprobaciones de la tarea 1.2, que usan la capa de proveedores (`codigo/comun/llm.py`) y la lección
02-01-15. Consultadas el 12-12-2026 y el 13-12-2026.

| Proveedor | Plan gratuito de API | Modelo predeterminado en la capa | Fuente | Estado |
| --- | --- | --- | --- | --- |
| Google (Gemini) | Sí: la página de precios lista modelos "Free of charge" en el plan gratuito, entre ellos `gemini-3.8-flash` y `gemini-3.6-flash`. En el plan gratuito, el contenido se usa para mejorar los productos de Google. Los límites por modelo se ven en AI Studio; la página no los publica para los modelos de chat | `gemini-3.8-flash` | ai.google.dev/gemini-api/docs/pricing y /docs/rate-limits | Comprobado el 13-12-2026 con una clave del plan gratuito: la prueba `real` pasa (texto, herramienta y segundo turno) y la práctica 22 responde bien en unos 30 s. `gemini-3.6-flash` también pasa, pero dio errores 503 por demanda alta y tardó 5 minutos: por eso el predeterminado es `gemini-3.8-flash`. La prueba reveló un fallo de la capa (Gemini no acepta el rol `tool`; los resultados van en un turno `user`), ya corregido. Falta confirmar si el alta pide tarjeta |
| Mistral AI | Sí: "Free mode", el modo predeterminado de las cuentas nuevas, "intended for evaluation and prototyping". No publica límites ni condiciones de uso de los datos | `mistral-small-latest` (la lista de modelos de la API lo incluye el 13-12-2026, junto a `mistral-small-2603`) | docs.mistral.ai y help.mistral.ai (artículo de límites de uso) | 13-12-2026: la clave se autentica y lista modelos, pero el chat responde 402 `billing_no_api_budget_configured` ("You need a subscription to access this API"). Con el plan Free activado en el espacio de trabajo el error se repite: el plan gratuito no da acceso a la API. Tras cargar 10 € de crédito (sin suscripción), el error pasa a 402 `billing_spend_limit_api_key`: la clave tiene un límite de gasto de 0 USD, que se cambia en AI Studio, en Limits. Con el límite subido, la prueba `real` pasa y la práctica 22 responde bien ("Lindworm", en un paso) en unos 5 s. Consecuencia para la lección 15: Mistral no sirve como opción gratuita de API; hace falta crédito y fijar el límite de gasto de la clave |
| Anthropic | No hay plan gratuito de API en la página de modelos | `claude-haiku-5-5` | platform.claude.com/docs/en/about-claude/models/overview | Pendiente: prueba `real` |
| OpenAI | No hay plan gratuito de API en la página de modelos | `gpt-6-luna` | developers.openai.com/api/docs/models | Pendiente: prueba `real` |
| Ollama (local) | Gratuito, en el equipo del alumno | `lfm3:1.7b` (modelo con herramientas de menos de 4B parámetros en ollama.com/search?c=tools) | ollama.com | 13-12-2026: la capa funciona con Ollama 0.40.11 y `qwen3.5:9b` (prueba `real` y práctica 22, unos 40 s). 13-12-2026: `lfm3:1.7b` probado en el contenedor (tarea 5.1), con la prueba `real` y la práctica 22. Se descargó de Hugging Face por un fallo de red con ollama.com: mismo fichero de pesos |

**Proveedor predeterminado: Gemini, con `gemini-3.8-flash`.** Es el único de los cinco con plan
gratuito de API y llamada a herramientas, confirmado con llamadas reales el 13-12-2026. El plan
gratuito de Mistral AI no incluye la API. La lección 02-01-15 avisa de que, en el plan gratuito de
Gemini, Google usa el contenido para mejorar sus productos: es un caso de 01-06-01. **Riesgo:** Gemini
respondió con errores 503 por alta demanda en varias ejecuciones del 13-12-2026 (tarea 1.2 y lecciones
04 y 17), incluso después de los reintentos de su SDK.

## Fichas por lección

### Módulo 1. Python para IA

#### 01. Qué es programar y por qué Python

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1.407 palabras, 9,4 min |
| Bloques de código                     | 4 (1 de Python, 1 de salida, 1 de consola, 1 Mermaid) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí. La pregunta "¿para qué aprender si la IA programa?" cabe como cierre, con enlace a 01-04-09 |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna: PyTorch, NumPy y pandas se citan como ecosistema, sin versiones |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | 01-01-08 (lo que un LLM hace mal, como contar) y 01-04-09: se enlazan |
| Datos de producto comprobados         | No aplica |
| Código y pruebas                      | No aplica: fragmentos para la consola |
| Proveedores probados                  | No aplica |
| Adelantos del Módulo 3                | Los *notebooks*, en una frase, con enlace a 02-03-09 |
| Ilustración o esquema                 | No aplica: diagrama Mermaid del intérprete |
| Términos nuevos del glosario          | Programa, intérprete, biblioteca, SDK |
| Rondas de revisión con el autor       | |
| Tiempo medido por los lectores        | |
| Dificultades de los lectores          | |

#### 02. Instalar Python y ejecutar tu primer programa

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1.590 palabras, 10,6 min |
| Bloques de código                     | 9 (órdenes por sistema, el programa y su salida) |
| Minutos de actividad (solo prácticas) | No aplica (el "Pruébalo" opcional estima de 10 a 20 min) |
| ¿Un solo concepto?                    | Sí: preparar el entorno y ejecutar un programa |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Proyecto conductor / mundo real / contraejemplo (`python` sin `uv run`) |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Órdenes de instalación de uv y el menú "File > Open Folder" de VS Code: es una lección `volatil` |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | 02-01-11 y 02-01-12 (por qué uv): se enlazan sin explicar |
| Datos de producto comprobados         | 13-12-2026: órdenes de instalación de la documentación de uv |
| Código y pruebas                      | `codigo/02-bases-tecnicas/01-python-para-ia/02-instalar-python-y-ejecutar-tu-primer-programa/`: 1 prueba, pasa |
| Proveedores probados                  | No aplica |
| Adelantos del Módulo 3                | La terminal (02-03-01), el editor (02-03-07 y 02-03-08) y Git, en una frase (Módulo 3) |
| Ilustración o esquema                 | No aplica |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | |
| Tiempo medido por los lectores        | |
| Dificultades de los lectores          | |

Pasos probados: Windows 10 con uv instalado con el instalador de PowerShell; `uv sync`, `uv run python
hello.py` y la prueba. **Sin probar:** macOS y Linux, `winget` y `brew`. **Pendiente del autor:** el
enlace de descarga del material del curso, que la lección describe como "la página del curso".

#### 03. Valores, tipos y variables

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1.181 palabras, 7,9 min |
| Bloques de código                     | 10 (5 de Python, 5 de consola o salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí. Las anotaciones de tipos son una nota breve, como pide el diseño |
| Secciones forzadas                    | Ninguna. Sin "Cuándo sí / cuándo no": no presenta una técnica |
| Ejemplos que cupieron                 | Proyecto conductor (nivel base de la hidra) / mundo real / contraejemplo (`"9" == 9`) |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | Ninguno |
| Datos de producto comprobados         | No aplica |
| Código y pruebas                      | No aplica: fragmentos para la consola. Comprobado que la hidra da 9,3 |
| Proveedores probados                  | No aplica |
| Adelantos del Módulo 3                | No aplica |
| Ilustración o esquema                 | No aplica |
| Términos nuevos del glosario          | Variable |
| Rondas de revisión con el autor       | |
| Tiempo medido por los lectores        | |
| Dificultades de los lectores          | |

#### 04. Tu primera llamada a un LLM

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1.599 palabras, 10,7 min |
| Bloques de código                     | 8 (2 de Python, órdenes, `.env` y salidas) |
| Minutos de actividad (solo prácticas) | 15 min estimados |
| ¿Un solo concepto?                    | Sí: llamar a un LLM desde un programa con una clave |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Proyecto conductor (el cuélebre) / mundo real / contraejemplo (falta la clave) |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Google AI Studio, "Get API key" y el aviso del uso de datos del plan gratuito: es una práctica `volatil` |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | 01-06-01 (qué no compartir) y 01-01-07 (alucinaciones): se enlazan |
| Datos de producto comprobados         | 13-12-2026: plan gratuito de Gemini (ver "Datos de producto") |
| Código y pruebas                      | `codigo/02-bases-tecnicas/01-python-para-ia/04-tu-primera-llamada-a-un-llm/`: 1 prueba con el proveedor falso, pasa, y 1 `real` |
| Proveedores probados                  | Gemini (`gemini-3.8-flash`): la prueba `real` pasa, aunque tardó 84 s por los reintentos ante errores 503. La lección avisa del 503 |
| Adelantos del Módulo 3                | La clave en `.env` (02-03-12) |
| Ilustración o esquema                 | No aplica |
| Términos nuevos del glosario          | API |
| Rondas de revisión con el autor       | |
| Tiempo medido por los lectores        | |
| Dificultades de los lectores          | |

Escenario "Primera llamada antes de las estructuras de datos": se cumple. La lección solo usa
variables, texto y `print`, y la importación se explica en una frase con enlace a 02-01-10.

#### 05. Listas y diccionarios

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.191 palabras, 7,9 min |
| Bloques de código | 9 (7 de Python) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí: estructuras de datos. Tuplas y conjuntos, en una tabla breve, como pide el diseño |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (Fiordos Grises) / mundo real (mensajes de una conversación) / contraejemplo (ficha como lista) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Adelanta el formato de mensajes de 02-01-16, con enlace |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 06. Condiciones y bucles

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.220 palabras, 8,1 min |
| Bloques de código | 10 (9 de Python) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí: control de flujo. Las comprensiones, en un párrafo |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (nivel de desafío completo de la hidra: 15 frente a 16, por el ajuste a mano) / mundo real / contraejemplo (bucle infinito) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | 01-04-13 (límite de vueltas): se enlaza |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica: fragmentos. Comprobado el cálculo de la hidra (15) |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 07. Funciones

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.286 palabras, 8,6 min |
| Bloques de código | 7 (4 de Python) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí. Las variables locales, en un párrafo |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (estimate_challenge_level) / mundo real / contraejemplo (función de una línea) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/01-python-para-ia/07-funciones/`: 3 pruebas, pasan |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Función |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

El programa usa `sum()` con una expresión generadora; la lección la explica por analogía con la comprensión de listas, sin nombrarla.

#### 08. Leer y escribir ficheros

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.399 palabras, 9,3 min |
| Bloques de código | 9 (6 de Python, YAML, órdenes y salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí: persistir datos. JSON y YAML como formatos del mismo concepto |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (leer las 22 fichas) / mundo real / contraejemplo (ruta relativa) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/01-python-para-ia/08-leer-y-escribir-ficheros/`: 4 pruebas, pasan. `summary.json` se ignora con un `.gitignore` en la carpeta |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | JSON |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

Escenario "Datos de las prácticas": se cumple. El programa lee las fichas de `proyectos/` a partir de `__file__`, ignora `_plantilla.md` y no copia nada en `codigo/`.

#### 09. Errores y excepciones

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.540 palabras, 10,3 min |
| Bloques de código | 5 (4 de Python, 1 traza) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí: errores. Los de la API son el caso práctico |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (reintentos de ask) / mundo real / contraejemplo (except que lo atrapa todo) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Los códigos de estado se adelantan en una tabla, con enlace a 02-03-10 |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/01-python-para-ia/09-errores-y-excepciones/`: 7 pruebas, pasan. El proveedor falso de `comun/llm.py` acepta ahora excepciones en el guion (con su prueba) |
| Proveedores probados | Gemini: ejecución real correcta; con una clave inválida, el SDK lanza un 400 que `is_temporary` no reintenta |
| Adelantos del Módulo 3 | HTTP y los códigos de estado, en una tabla (02-03-10) |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Excepción |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

La traza de la lección es real, de un programa de prueba con `card["tamano"]`, con las rutas acortadas. El 402 de la tabla sale de la prueba con Mistral (tarea 1.2).

#### 10. Módulos y paquetes

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.379 palabras, 9,2 min |
| Bloques de código | 5 (4 de Python, 1 árbol de carpetas) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí. La organización de `codigo/` es la aplicación del concepto |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (importaciones de la práctica 22) / mundo real / contraejemplo (un fichero llamado json.py) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 11. Entornos virtuales y dependencias

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.288 palabras, 8,6 min |
| Bloques de código | 1 diagrama Mermaid y una tabla de órdenes |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (`pyproject.toml` frente a `uv.lock`: 131 paquetes) / mundo real (despliegue roto) / contraejemplo (bloqueo sin revisar) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Entorno virtual, dependencia, fichero de bloqueo |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

Escenario "Concepto y herramienta en el entorno y en las API": la 11 es `estable` y no depende de un producto; cita `venv` y `pip`, que vienen con Python, como herramientas asentadas.

#### 12. Gestionar dependencias con uv

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.429 palabras, 9,5 min |
| Bloques de código | 4 (órdenes, salida y `pyproject.toml`) |
| Minutos de actividad (solo prácticas) | No aplica ("Pruébalo" opcional de 10 min) |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo (`uv pip install` en un proyecto) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Órdenes y salida de uv, y la tabla de alternativas: es una lección `volatil` |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | 13-12-2026: `uv init`, `uv add`, `uv remove` y `uv run` probados con uv 0.8.19 en Windows; el resto de órdenes, con `uv help` |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

Escenario "Concepto y herramienta": la 12 es `herramienta`, `volatil` y tiene 02-01-11 en `prerrequisitos`.

#### 13. Clases y objetos

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.334 palabras, 8,9 min |
| Bloques de código | 6 (5 de Python) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí. El decorador se nombra solo para leer `@dataclass`, sin explicarlo |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (`Creature`) / mundo real (`Order`) / contraejemplo (clase innecesaria) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Muestra `Reply` de la capa, que recorre 02-01-15 |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/01-python-para-ia/13-clases-y-objetos/`: 3 pruebas, pasan |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Clase |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 14. Cómo funciona una API de LLM

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.500 palabras, 10 min |
| Bloques de código | 4 (diagrama Mermaid, JSON de la petición, 1 de Python, salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí: la petición y la respuesta. La API sin memoria es su consecuencia principal |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (dos turnos sobre el kappa: 26 frente a 100 tokens de entrada) / mundo real (prompt de sistema largo) / contraejemplo (historial sin respuestas) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna: el JSON es genérico, los precios son inventados y se dice. Los identificadores de modelo aparecen solo como ejemplo de formato |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | 01-01-05 y 01-01-06: se enlazan sin repetir. Temperatura (Parte V, Módulo 2), prompt de sistema (Parte V, Módulo 4) y caché de prompts (Parte VII, Módulo 4): se enlazan |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/01-python-para-ia/14-como-funciona-una-api-de-llm/`: 1 prueba con el proveedor falso, pasa |
| Proveedores probados | Gemini y Mistral AI: ejecución real de `stateless.py`; los tokens de entrada crecen en los dos |
| Adelantos del Módulo 3 | HTTP (02-03-10) |
| Ilustración o esquema | No aplica: diagrama de secuencia en Mermaid |
| Términos nuevos del glosario | *Prompt* de sistema |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

Escenario "Concepto y herramienta": la 14 es `estable` y no depende de un producto.

#### 15. Las API de LLM de hoy

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.734 palabras, 11,6 min |
| Bloques de código | 3 (`.env`, órdenes por sistema y el adaptador de Mistral AI) |
| Minutos de actividad (solo prácticas) | No aplica ("Pruébalo" opcional de 10 min) |
| ¿Un solo concepto? | Sí: elegir proveedor. El recorrido por `llm.py` es la forma de entender la elección |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (práctica 22 con tres proveedores) / mundo real (cambio de proveedor) / contraejemplo (la capa no iguala la calidad) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Toda la tabla de proveedores, planes y modelos: es una lección `volatil` |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | 01-06-01: se enlaza. 02-03-12 (variables de entorno): se enlaza |
| Datos de producto comprobados | 12 y 13-12-2026: ver "Datos de producto". Gemini, Mistral AI y Ollama, con llamada real; Anthropic y OpenAI, solo en su documentación |
| Código y pruebas | No aplica: recorre `comun/llm.py`, cuyas pruebas pasan |
| Proveedores probados | Gemini, Mistral AI y Ollama (`qwen3.5:9b`). Sin probar: Anthropic, OpenAI y el modelo local predeterminado `lfm3:1.7b` |
| Adelantos del Módulo 3 | Variables de entorno en la terminal (02-03-12) |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

Escenario "Proveedores de la lección de herramienta": tabla con cinco proveedores, uno europeo (Mistral AI) y uno local (Ollama), con plan gratuito, clave y nombre en el código común, y fecha en `revisado`. **Decisión del autor pendiente:** la tabla no da URL de las consolas de Mistral AI, Anthropic y OpenAI, sino su documentación, porque no se comprobaron; y avisa de que Gemini da errores 503 con frecuencia (ver la ficha de la 17).

#### 16. Una conversación desde Python

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.476 palabras, 9,8 min |
| Bloques de código | 6 (4 de Python, orden y salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Dudoso: la conversación y el JSON son dos ideas. Caben porque el diseño las junta y las dos son "usar la respuesta"; si los lectores se pierden, dividir |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (ficha en JSON de un dragón andino) / mundo real (clasificar correos) / contraejemplo (el trasgu: alucinación sin herramientas) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte VI, Módulo 2 (memoria) y Parte V, Módulo 4 (salidas estructuradas): se enlazan como límite |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/01-python-para-ia/16-una-conversacion-desde-python/`: 6 pruebas, pasan |
| Proveedores probados | Gemini (`--ficha`) y Mistral AI (conversación de dos turnos) |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 17. Herramientas: el modelo pide, tu código ejecuta

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.473 palabras, 9,8 min |
| Bloques de código | 7 (4 de Python, diagrama Mermaid, `ToolCall` y salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (nivel del cuélebre) / mundo real (estado de un pedido) / contraejemplo (parámetro mal descrito) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | 01-04-02 y 01-04-04: se enlazan. Parte VI, Módulo 10: se enlaza para el diseño a fondo |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/01-python-para-ia/17-herramientas-el-modelo-pide-tu-codigo-ejecuta/`: 3 pruebas, pasan |
| Proveedores probados | Mistral AI: correcto. **Gemini falló dos veces seguidas con 503** el 13-12-2026, después de los reintentos del SDK |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica: diagrama de secuencia en Mermaid |
| Términos nuevos del glosario | Esquema JSON |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

Escenario "Herramientas desde el código": se cumple (describir, pedir, ejecutar, devolver, con enlaces a 01-04-02 y a la Parte VI, Módulo 10). **Para el punto de control:** los 503 de Gemini aparecieron en las lecciones 04, 17 y en la tarea 1.2. Si se repiten en el piloto, valorar Mistral AI como predeterminado o explicar antes los reintentos.

#### 18. Comprobar tu código con pruebas

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.617 palabras, 10,8 min |
| Bloques de código | 5 (4 de Python, salida de pytest) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo (prueba que solo comprueba el guion) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte VI, Módulo 4 (evaluación): se enlaza |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica: usa las pruebas de las lecciones 07, 17 y 22. Al redactarla se corrigió la prueba `real` de la práctica 22, que fallaba con `LLM_PROVIDER` vacío |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Prueba automática |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

Escenario "Pruebas sin coste": se cumple (pytest, proveedor falso, prueba `real` aparte).

#### 19. NumPy: cálculos con arrays

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.312 palabras, 8,7 min |
| Bloques de código | 7 (5 de Python) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (matriz 22 × 5, con el empate en fuerza) / mundo real (embeddings de productos) / contraejemplo (array con texto) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Prepara el Módulo 2 sin explicar vectores ni matrices como conceptos matemáticos |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/01-python-para-ia/19-numpy-calculos-con-arrays/`: 3 pruebas, pasan |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

La medida de velocidad (0,45 s frente a 0,018 s) depende del equipo; la lección lo dice.

#### 20. pandas: tablas de datos

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.171 palabras, 7,8 min |
| Bloques de código | 8 (7 de Python, salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (nivel por región) / mundo real (incidencias) / contraejemplo (datos que no caben en memoria) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | 02-02-12 (describir datos) y la Parte III, Módulo 2 (Spark): se enlazan |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/01-python-para-ia/20-pandas-tablas-de-datos/`: 2 pruebas, pasan |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 21. Aprender Python con un asistente de IA

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.449 palabras, 9,7 min |
| Bloques de código | Ninguno (dos citas de *prompt*) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (pistas para la herramienta nueva de la práctica) / mundo real / contraejemplo (en segunda persona) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | 01-06-05, 01-04-09 y 01-06-01: se enlazan sin repetir. 02-03-13: se enlaza para el flujo de trabajo |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

Escenario "Aprender sin perder práctica": se cumple, con criterios de cuándo pedir la solución.

#### 22. Programa tu bucle agéntico

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.932 palabras, 12,9 min |
| Bloques de código | 5 (2 de Python, órdenes y salida) |
| Minutos de actividad (solo prácticas) | 60 a 90 min estimados |
| ¿Un solo concepto? | Sí: el bucle agéntico |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real (logística) / contraejemplo (sin límite) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna en el texto; la práctica es `volatil` porque depende del proveedor |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/01-python-para-ia/22-programa-tu-bucle-agentico/`: 6 pruebas con el proveedor falso, pasan, y 1 `real` |
| Proveedores probados | Gemini, Mistral AI y Ollama (`qwen3.5:9b`). El paso 5 (`find_by_trait`) se probó en una copia con Mistral AI: el agente usó la herramienta y encadenó `get_creature` |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

Escenarios "Gancho práctico" y "Bucle agéntico de la práctica": se cumplen (herramientas que leen las fichas, límite de pasos, pruebas sin clave y ejecución real con el proveedor elegido). Lleva los cinco pasos, "En tu empresa, esto es..." y el aviso "Si trabajas con tu propio mundo...".

#### 23. Repaso

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 2.232 palabras, 14,9 min (en el límite) |
| Bloques de código | 1 de Python en una pregunta |
| Minutos de actividad (solo prácticas) | 40 a 60 min estimados, más el reto |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | No aplica (repaso) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica. Comprobado con las fichas que la hidra tiene fuerza 9 y el zmey 10 (el reto se cambió del cuélebre, que empataba con la hidra) |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

23 preguntas: al menos una por lección de la 01 a la 22 (la 11 cubre las lecciones 11 y 12, y la 12 vuelve sobre uv), más una de opción múltiple. El enlace "Siguiente lección" apunta al `README.md` del Módulo 2 hasta que exista su lección 01.

#### 00. Prueba de nivel

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.778 palabras, 11,9 min |
| Bloques de código | 10 de Python (ejercicios y soluciones) |
| Minutos de actividad (solo prácticas) | 30 min estimados |
| ¿Un solo concepto? | Sí: decidir el itinerario |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo (hacerla con ayuda) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica. Las respuestas de los ejercicios de lectura se comprobaron ejecutándolos |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

Escenarios "Prueba de nivel autocorregible" e "Itinerario rápido": doce ejercicios sobre los temas de las lecciones 03 a 13, soluciones al final, criterio explícito por puntos y el itinerario 02, 04, 12, 14 a 20, 22 y 23.

#### Revisión del módulo (tarea 2.27)

- **Glosario:** 16 términos nuevos (programa, intérprete, biblioteca, SDK, variable, API, función,
  JSON, excepción, dependencia, entorno virtual, fichero de bloqueo, clase, *prompt* de sistema,
  esquema JSON y prueba automática), en orden alfabético, con su forma en inglés y una
  sola definición. Cada término se enlaza una vez en las lecciones, en su primera aparición, y otra en
  los términos clave del `README.md`, como en la Parte I. Se movieron seis enlaces a la primera
  aparición (JSON, *tokens*, ventana de contexto, agente, herramienta) y se añadieron los de
  *chatbot*, LLM y alucinación, términos de la Parte I.
- **Criterio aplicado:** la prueba de nivel (00) no enlaza términos, porque es una actividad y no
  forma parte del itinerario completo. El orden de lectura para los enlaces empieza en la 01.
- **Para el autor:** el glosario define "Rol" como el perfil que se pide al modelo (Parte I), y la
  lección 14 usa "rol" para el campo `role` de los mensajes de la API, sin enlazarlo. ¿Ampliar la
  definición o añadir "Rol (de un mensaje)"?
- **Prerrequisitos:** todos los identificadores existen, ninguno apunta a una lección posterior del
  módulo y no hay ciclos.
- **Pruebas:** `uv run pytest` pasa con todo el código del módulo (57 pruebas, 7 `real` sin
  seleccionar).
- **Enlaces a lecciones que aún no existen**, que se redactan en este change y se comprueban en la
  tarea 7.2: 02-02-12, 02-03-01, 02-03-07, 02-03-08, 02-03-09, 02-03-10, 02-03-12, 02-03-13 y
  02-04-11.

### Módulo 2. Matemáticas para IA

#### 01. Las matemáticas que usa la IA

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.243 palabras, 8,3 min |
| Bloques de código | Ninguno |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí: el mapa del módulo con las cuatro ideas |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (tabla de las cuatro ideas con el canon) / mundo real (recomendación de música) / contraejemplo (probabilidad alta no es verdad: el basilisco) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | 01-01-04: se enlaza |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Vector, matriz, similitud del coseno (también enlaza derivada, gradiente y tasa de aprendizaje, que se cuentan en la 07, la 08 y la 09) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

Escenario "Intuición, fórmula y código": la lección anuncia el orden y no presenta operaciones.

#### 02. Vectores: una criatura en números

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.303 palabras, 8,7 min |
| Bloques de código | 3 (vector, NumPy y salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real (clientes de una tienda) / contraejemplo (número de página en el vector) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Salidas de NumPy comprobadas ejecutándolas |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | `img/02-vectores.svg`, pendiente de dibujar (autor) |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 03. Distancia y producto escalar

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.282 palabras, 8,5 min |
| Bloques de código | 3 (NumPy, salida y salida de `similarity.py`) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Dudoso: distancia y producto escalar son dos medidas. Caben juntas porque el diseño las agrupa y la segunda prepara el coseno |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (hidra frente a cuélebre y trasgu) / mundo real (puntuación de crédito) / contraejemplo (el trasgu x 2 está más lejos que la hidra) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Usa el programa de la lección 04. Salidas comprobadas |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Producto escalar |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 04. Similitud del coseno

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.171 palabras, 7,8 min |
| Bloques de código | 2 (función y salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (cuélebre y draugr) / mundo real (buscador semántico) / contraejemplo (el tamaño sí importa en combate) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV, Módulo 9 y Parte VI, Módulo 5: se enlazan como límite |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/02-matematicas-para-ia/04-similitud-del-coseno/`: 3 pruebas, pasan |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | `img/04-coseno.svg`, pendiente de dibujar (autor) |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 05. Matrices: muchas criaturas a la vez

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.366 palabras, 9,1 min |
| Bloques de código | 3 (tabla del canon, NumPy y salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (`matrix @ matrix.T`) / mundo real (filtro de blanco y negro) / contraejemplo (el zmey da más producto escalar con la hidra que la propia hidra) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | 02-05-01: se enlaza (aún no existe) |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Salidas comprobadas. Introduce `comun/canon.py` |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 06. Escalar los datos antes de comparar

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.469 palabras, 9,8 min |
| Bloques de código | 2 (funciones y salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí: escalar. El efecto de centrar en el coseno es su consecuencia, y la práctica lo necesita |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real (pisos) / contraejemplo (magia 90 por error con mín-máx) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/02-matematicas-para-ia/06-escalar-los-datos-antes-de-comparar/`: 3 pruebas, pasan |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Estandarización (y enlaza desviación típica, que define la 12) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

**Hallazgo al redactar:** sin escalar, dos de cada tres parejas del canon tienen un coseno por encima de 0,9, porque todos los atributos son positivos. Estandarizados, ocupan casi todo el rango de -1 a 1. Por eso la práctica estandariza, y no usa mín-máx. El diseño decía "1-10 frente a 1-20": la lección lo cuenta con una columna de recompensa (nivel × 10), porque con el nivel tal cual el efecto apenas se nota.

#### 07. Derivadas: cuánto cambia una función

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.275 palabras, 8,5 min |
| Bloques de código | 2 (función de error y salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (el error de la fórmula del nivel) / mundo real (velocímetro) / contraejemplo (paso demasiado pequeño) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Salidas comprobadas, también la del paso de 10^-16 y 10^-17 |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Derivada (enlazada en la 01) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 08. El gradiente

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.395 palabras, 9,3 min |
| Bloques de código | 3 (`numeric_gradient`, error con dos pesos y salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (pesos físicos 0,52 y resto 0,24) / mundo real (gradiente de un LLM y retropropagación) / contraejemplo (mínimos locales) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV, Módulo 5: se enlaza |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Usa `numeric_gradient` del programa de la 09. Salida y punto final comprobados |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | `img/08-gradiente.svg`, pendiente de dibujar (autor) |
| Términos nuevos del glosario | Gradiente (enlazado en la 01), descenso de gradiente |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 09. Descenso de gradiente: aprender bajando la pendiente

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.633 palabras, 10,9 min |
| Bloques de código | 3 (`descend`, salida y orden del "Pruébalo") |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (dos pesos) / mundo real (entrenar un LLM, Adam) / contraejemplo (la divergencia no avisa) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV, Módulo 5: se enlaza |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/02-matematicas-para-ia/09-descenso-de-gradiente-aprender-bajando-la-pendiente/`: 5 pruebas, pasan |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Función de pérdida y tasa de aprendizaje (enlazada en la 01) |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

Escenario "Gradiente con datos del canon": se cumple. El descenso aprende el peso 0,3637 a partir de las 22 fichas, se compara con el 0,3 de la plantilla (pérdida 7,81 frente a 4,05) y se explica la diferencia por los ajustes de tamaño, rasgos y hostilidad. Cuatro tasas: lenta (0,0001), adecuada (0,0005), oscilante (0,001) y divergente (0,0012).

#### 10. Probabilidad: la incertidumbre en números

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.208 palabras, 8,1 min |
| Bloques de código | 2 (funciones y salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (encuentros por zona) / mundo real (filtro de correo basura) / contraejemplo (pocos datos) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/02-matematicas-para-ia/10-probabilidad-la-incertidumbre-en-numeros/`: 3 pruebas, pasan |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Distribución de probabilidad |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 11. De puntuaciones a probabilidades: softmax

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.222 palabras, 8,1 min |
| Bloques de código | 2 (función y salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (generador de encuentros) / mundo real (clasificador de imágenes) / contraejemplo (dividir sin exponencial) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | 01-01-04 y Parte V, Módulo 2: se enlazan. La temperatura, en un párrafo |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/02-matematicas-para-ia/11-de-puntuaciones-a-probabilidades-softmax/`: 5 pruebas, pasan. Las puntuaciones dan la misma tabla que 01-01-04 (74, 9, 6, 1 y 10 %) |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Softmax |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 12. Describir datos: media, dispersión y correlación

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.353 palabras, 9,0 min |
| Bloques de código | 2 (función y salida) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Dudoso: resumir una columna y relacionar dos. Van juntas por el diseño |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (la magia no se correlaciona con el nivel) / mundo real (helados y rescates) / contraejemplo (relación en U) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/02-matematicas-para-ia/12-describir-datos-media-dispersion-y-correlacion/`: 3 pruebas, pasan |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Desviación típica (enlazada en la 06) y correlación |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

Explica por qué pandas y NumPy dan desviaciones típicas distintas (2,77 frente a 2,71): la 06 usa la de NumPy.

#### 13. Qué criaturas se parecen

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.403 palabras, 9,4 min |
| Bloques de código | 5 (2 de Python, salida y órdenes) |
| Minutos de actividad (solo prácticas) | 45 a 60 min estimados |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real (productos similares) / contraejemplo (cuélebre y draugr) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte IV, Módulo 9: se enlaza |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/02-matematicas-para-ia/13-que-criaturas-se-parecen/`: 3 pruebas, pasan |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

Escenarios "Gancho práctico" y "Similitud en la práctica": se cumplen (vectores, estandarización, coseno entre todas, tres vecinos por criatura y contraste con tipo, región y comportamiento). La más parecida comparte algo de la tradición en 10 de 22 casos y nunca la región. El paso 5 (añadir el tamaño) se probó: el cuélebre pasa a parecerse más al zmey. Lleva "En tu empresa, esto es..." y el aviso "Si trabajas con tu propio mundo...".

#### 14. Repaso

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.601 palabras, 10,7 min |
| Bloques de código | Ninguno |
| Minutos de actividad (solo prácticas) | 30 a 45 min estimados, más el reto |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | No aplica (repaso) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Respuestas numéricas comprobadas (distancia del kappa y el nue, probabilidades, pareja más opuesta: púca y troles, -0,98) |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

13 preguntas, una por lección, con una de opción múltiple (la 9). El reto amplía la práctica con codificación *one-hot* de los rasgos, que se presenta en el propio enunciado.

#### Revisión del módulo (tarea 3.15)

- **Glosario:** 14 términos nuevos (vector, matriz, producto escalar, similitud del coseno,
  estandarización, derivada, gradiente, función de pérdida, descenso de gradiente, tasa de aprendizaje,
  distribución de probabilidad, softmax, desviación típica y correlación), en orden alfabético. Cada
  término se enlaza una vez, en su primera aparición. Seis se enlazan en la lección 01, que es el mapa
  del módulo, y se definen con detalle en su propia lección, en negrita y sin enlace.
- **Prerrequisitos:** todos existen, ninguno apunta a una lección posterior y no hay ciclos.
- **Pruebas:** `uv run pytest` pasa con todo el código (84 pruebas, 7 `real` sin seleccionar).
- **Escenario "Límites con las Partes IV y V":** se cumple. Los *embeddings* enlazan la Parte IV,
  Módulo 9 (lecciones 04 y 13 y el `README.md`); el entrenamiento de redes, la Parte IV, Módulo 5
  (08 y 09); y la temperatura, la Parte V, Módulo 2 (11), en un solo párrafo.
- **Escenario "Lecciones del módulo":** las 14 lecciones, en el orden de la spec.
- **Enlaces pendientes:** las tres ilustraciones, que dibuja el autor, y 02-05-01, que se redacta en
  este change.
- **Cambio fuera de las lecciones:** `codigo/comun/canon.py`, con su prueba, para leer las fichas sin
  repetir el código de las lecciones 08 y 19 del Módulo 1 en cada programa. No estaba en el diseño.

### Módulo 3. Entorno de desarrollo

#### 01. La línea de comandos

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.239 palabras, 8,3 min |
| Bloques de código | 3 (órdenes en PowerShell y en bash) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (contar fichas) / mundo real / contraejemplo (`_plantilla.md` en los recuentos) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Sin programa. Recuentos comprobados en PowerShell y en bash: 23 ficheros, 11 coincidencias de "hostil" |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Terminal, ruta |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 02. Control de versiones con Git

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.158 palabras, 7,7 min |
| Bloques de código | 2 (configuración de Git y diagrama Mermaid de las tres zonas) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna (las formas de instalar Git son estables) |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Control de versiones, *commit*, repositorio |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 03. Commits e historial

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.199 palabras, 8,0 min |
| Bloques de código | 7 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Salidas reales de un repositorio de prueba (Git 2.51): `status`, `commit`, `diff` y `log`. Se avisa de que los *hashes* cambian |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | *Diff* |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 04. Ramas y fusiones

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.176 palabras, 7,8 min |
| Bloques de código | 7, con un `gitGraph` de Mermaid |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Conflicto real en la rama `kappa`, resuelto con un commit de fusión; `log --graph` real |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Rama, fusión, conflicto |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 05. Repositorios remotos y *pull requests*

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.189 palabras, 7,9 min |
| Bloques de código | 4 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno. Sin plataforma: escenario "Plataforma de repositorios neutral" |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Remoto local (repositorio *bare*) con `push -u`, `clone` y `pull` de un segundo colaborador: salidas reales |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Repositorio remoto, *pull request* |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 06. GitHub y sus alternativas hoy

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.445 palabras, 9,6 min |
| Bloques de código | 3 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Planes y cupos: se evitan cifras exactas de minutos y usuarios |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | Diciembre de 2026: docs de GitHub (protección de `push` por defecto en repositorios públicos), GitLab (minutos de cómputo), Codeberg (qué es y FAQ: Forgejo, Codeberg e.V., solo software libre). Opciones de `gh repo create`, `gh pr create --fill` y `gh pr merge` comprobadas con `gh` 2.89 |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | `img/06-pull-request-github.svg`: esquema de pantalla, ficha abajo |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 07. El editor y la depuración

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.360 palabras, 9,1 min |
| Bloques de código | 2 (salida del programa y sesión de `pdb`) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/03-entorno-de-desarrollo/07-el-editor-y-la-depuracion/`: `region_levels.py` con un error a propósito (sangría de `count += 1`); 1 prueba marcada `xfail(strict=True)` hasta que el alumno lo corrige. Sesión de `pdb` real |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Depurador, punto de ruptura |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 08. VS Code y sus alternativas hoy

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.357 palabras, 9,0 min |
| Bloques de código | Ninguno |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Menús, atajos y planes de PyCharm |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | Diciembre de 2026: docs de VS Code (entornos de Python y depuración), PyCharm unificado desde 2025.3, depurador de Zed con debugpy. VSCodium: sin fuente reciente; se describe con cautela (tienda de extensiones distinta) |
| Código y pruebas | Usa el programa de la lección 07 |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | `img/08-depurador-vscode.svg`: esquema de pantalla, ficha abajo |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 09. Notebooks frente a scripts

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.153 palabras, 7,7 min |
| Bloques de código | 2 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Ejemplo de estado oculto comprobado: 10 hostiles y 4 tras filtrar las Islas Áureas. `uv run jupyter lab` disponible en el grupo `dev` |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | *Notebook* |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 10. HTTP, REST y JSON

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.329 palabras, 8,9 min |
| Bloques de código | 5, con un diagrama de secuencia en Mermaid |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/03-entorno-de-desarrollo/10-http-rest-y-json/`: `raw_request.py`, 6 pruebas con `httpx.MockTransport`, pasan, y 1 `real` |
| Proveedores probados | Mistral AI (200, prueba `real` pasa) y Gemini (200). Errores reales con clave inventada: 401 en Mistral AI y 400 en Gemini, usados en el contraejemplo |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | HTTP, código de estado |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 11. SDKs: lo que hacen por ti

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.189 palabras, 7,9 min |
| Bloques de código | 2 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | La ruta de importación de Mistral AI (`mistralai.client`, versión 3.11) y los reintentos por defecto (OpenAI y Anthropic: 2; Gemini: ninguno sin `retry_options`) |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte VI, Módulo 7 (frameworks): se enlaza, sin entrar |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Comprobado: `from mistralai import Mistral` falla con la versión fijada; `SDKError` real con clave inventada; clases de error de OpenAI y Anthropic |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 12. Secretos y variables de entorno

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.408 palabras, 9,4 min |
| Bloques de código | 5 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | 01-06-01 y Parte VI, Módulo 13: se enlazan |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Variables comprobadas en PowerShell y bash. Fuga simulada en un repositorio de prueba: `git log -p -S` y `git show` recuperan la clave borrada |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Variable de entorno, secreto |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 13. Desarrollo asistido por IA

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.390 palabras, 9,3 min |
| Bloques de código | Ninguno |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | 01-04-09, 01-04-10 y 01-06-05: se enlazan sin volver a presentar las herramientas (escenario "Desarrollo asistido sin repetir la Parte I") |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 14. Publica tu Bestiario en GitHub

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.632 palabras, 10,9 min |
| Bloques de código | 13 |
| Minutos de actividad (solo prácticas) | 60 a 90 min estimados. La parte local (uv, copia, rutas, `.gitignore`, rama, prueba, fusión y búsqueda de secretos) se hizo en un repositorio de prueba con un remoto local |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor (historial final) / mundo real / contraejemplo (`git add .` antes del `.gitignore`) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No se creó ningún repositorio ni *pull request* reales en GitHub: pendiente de confirmación del autor |
| Código y pruebas | Repositorio de prueba: 13 pruebas pasan, también en un clon nuevo tras `uv sync`. `git log -p --all -S "API_KEY="` solo muestra `.env.example` vacío |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 15. Repaso

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.458 palabras, 9,7 min |
| Bloques de código | Ninguno |
| Minutos de actividad (solo prácticas) | 30 a 45 min estimados, más el reto |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | No aplica (repaso) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### Revisión del módulo (tarea 4.16)

- **Glosario:** 18 términos nuevos (terminal, ruta, control de versiones, *commit*, *diff*,
  repositorio, rama, fusión, conflicto, repositorio remoto, *pull request*, depurador, punto de
  ruptura, *notebook*, HTTP, código de estado, variable de entorno y secreto), en orden alfabético.
  Cada uno se enlaza una vez en las lecciones, en su primera aparición, y otra en el `README.md`.
- **Prerrequisitos:** todos existen, ninguno apunta a una lección posterior y no hay ciclos.
- **Pruebas:** `uv run pytest` pasa con todo el código (90 pruebas, 8 `real` sin seleccionar y 1 fallo
  esperado, el de `region_levels.py`).
- **Escenario "Primer contacto en el Módulo 1":** los recuadros del Módulo 1 enlazan las lecciones 01,
  07, 08, 09, 10, 12 y 13, y todas existen.
- **Escenario "Lecciones del módulo":** las 15 lecciones, en el orden de la spec.
- **Enlaces pendientes:** los dos esquemas de pantalla, que dibuja el autor.
- **Para el autor:**
  - La práctica 14 no se ha hecho contra GitHub: no se creó ningún repositorio real sin confirmación.
    Falta comprobar la web y `gh repo create`, `gh pr create` y `gh pr merge` en una cuenta de prueba.
  - El repositorio del alumno copia las fichas del canon. La lección recomienda un repositorio privado
    y comprobar la licencia de los materiales antes de hacerlo público, porque el curso todavía no
    declara una licencia para su contenido. Codeberg exige licencia libre.
  - La práctica copia `comun/` y las prácticas en carpetas propias del alumno (`agente/`, `parecidas/`,
    `buscar/`) y usa `pythonpath` de pytest en lugar del `conftest.py` del curso: es más simple para
    un proyecto pequeño.

### Módulo 4. Docker y entornos reproducibles

#### 01. Funciona en mi máquina: el problema de los entornos

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.117 palabras, 7,4 min |
| Bloques de código | 1 (diagrama Mermaid de las capas) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Máquina virtual |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 02. Imágenes y contenedores

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.215 palabras, 8,1 min |
| Bloques de código | 8 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Orquestación: se enlaza la Parte VII, Módulo 2 |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Salidas reales de `docker run`, `ps`, `stop`, `ps -a` e `image ls` (Docker 29.10 en Windows con WSL 2) |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | `img/02-imagen-contenedor.svg`: ilustración, ficha abajo |
| Términos nuevos del glosario | Imagen, contenedor, registro de imágenes |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 03. Docker y sus alternativas hoy

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.229 palabras, 8,2 min |
| Bloques de código | 2 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Límites de la licencia de Docker Desktop, requisitos de Windows y versiones |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | Diciembre de 2026: licencia de Docker Desktop (menos de 250 personas y menos de 10 M$, condiciones independientes), requisitos de Windows (8 GB, WSL 2, 21H2), Podman Desktop con licencia Apache 2.0. `winget` y `hello-world` comprobados. Sin precios: las fuentes no coinciden |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 04. Escribir un Dockerfile

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.201 palabras, 8,0 min |
| Bloques de código | 5 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Dockerfile sencillo sobre el repositorio de prueba `mi-bestiario` de la práctica 02-03-14: construcción, ejecución, sustitución de `CMD` y caché, con salidas reales |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Dockerfile |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 05. Buenas prácticas de Dockerfile

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.364 palabras, 9,1 min |
| Bloques de código | 8 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Comprobado en `mi-bestiario`: v1 con `.env` dentro y `root`; v2 con `.dockerignore`, usuario propio, dos etapas, 522 MB frente a 689 MB, contexto de 3 kB frente a 150 MB y dependencias en caché. El `codigo/Dockerfile` cumple las siete prácticas (con pytest y Jupyter, por ser entorno de trabajo) |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 06. Volúmenes

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.058 palabras, 7,1 min |
| Bloques de código | 6 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | El modelo sobrevive a `docker compose down`. El montaje en `/app` tapa el `.venv` de la imagen (error real, usado en el contraejemplo); el montaje de `buscar/` funciona en PowerShell y bash |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Volumen |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 07. Redes y puertos

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.030 palabras, 6,9 min |
| Bloques de código | 5, con un diagrama Mermaid |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Error real de puerto ocupado (Ollama instalado en el equipo) y `localhost` frente a `ollama` desde el contenedor |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Puerto |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 08. Docker Compose

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.081 palabras, 7,2 min |
| Bloques de código | 8 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Orquestadores: Parte VII, Módulo 2 |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Salidas reales de `up -d` y `ps`. Comprobado en un proyecto de prueba: `OLLAMA_PORT` se lee de `.env`, y `up -d` recrea el contenedor al cambiar `.env` |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Docker Compose |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 09. La GPU desde un contenedor

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.377 palabras, 9,2 min |
| Bloques de código | 5 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Requisitos de controlador de Ollama, soporte de AMD y Mac |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | Diciembre de 2026: docs de Ollama (GPU NVIDIA 5.0+, controlador 570+ para 5.0 a 6.2; imagen `rocm` con `/dev/kfd` y `/dev/dri`), Docker (sin GPU Metal en contenedores). Probado en el equipo: `--gpus all` y `compose.gpu.yaml` dan acceso a la MX250, pero Ollama usa CPU (controlador 512) |
| Código y pruebas | `codigo/compose.gpu.yaml` probado |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | GPU |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 10. Reproducibilidad: versiones, semillas y determinismo

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.349 palabras, 9,0 min |
| Bloques de código | 4 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Temperatura: Parte V, Módulo 2, se enlaza (escenario "Determinismo de los LLM") |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `codigo/02-bases-tecnicas/04-docker-y-entornos-reproducibles/10-reproducibilidad-versiones-semillas-y-determinismo/`: `random_encounters.py`, 4 pruebas, pasan |
| Proveedores probados | Mistral AI: tres respuestas a la misma pregunta, dos iguales y una distinta; con una pregunta cerrada, las tres iguales |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Semilla |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 11. Tu entorno del curso con un LLM local

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.851 palabras, 12,3 min |
| Bloques de código | 11 |
| Minutos de actividad (solo prácticas) | 60 a 90 min, más unos 10 GB de descargas. Hecha entera en el equipo de pruebas (Windows, 17 GB de RAM de los que Docker disponía de 7,7, sin GPU utilizable) |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo (el cuélebre inventado) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Versiones de Ollama, del modelo y tamaños de imagen |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | Ollama 0.40.22 (imagen de 8,56 GB). `lfm3:1.7b`: la descarga desde ollama.com falló por red (almacenamiento bloqueado también desde el anfitrión); el mismo fichero de pesos, con la misma huella, se bajó de Hugging Face (`hf.co/LiquidAI/LFM3-1.7B-GGUF:Q4_K_M`) y se renombró con `ollama cp` |
| Código y pruebas | `codigo/02-bases-tecnicas/04-docker-y-entornos-reproducibles/11-tu-entorno-del-curso-con-un-llm-local/`: `local_llm.py`, 3 pruebas, pasan. Dentro del contenedor: 94 pruebas pasan |
| Proveedores probados | Ollama con `lfm3:1.7b` en el contenedor: prueba `real` de la capa y del agente, pasan. Práctica 02-01-22 con el modelo local: acierta la pregunta de los Fiordos Grises (68 s en frío, 44 s después) y falla "¿Qué criatura guarda tesoros?" (también falla Mistral AI: las herramientas no buscan por rasgo). Sin herramientas, inventa qué es un cuélebre |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 12. Repaso

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.312 palabras, 8,7 min |
| Bloques de código | Ninguno |
| Minutos de actividad (solo prácticas) | 30 a 45 min estimados, más el reto |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | No aplica (repaso) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### Revisión del módulo (tarea 5.14)

- **Entorno (tarea 5.1):** `codigo/Dockerfile`, `.dockerignore`, `compose.yaml` y `compose.gpu.yaml`.
  `docker compose up -d` levanta los dos servicios; `uv run pytest` pasa dentro del contenedor (94
  pruebas); el programa consulta el modelo local con la capa del curso. Imagen del curso: 1,02 GB;
  construcción: unos 2 minutos.
- **Cambios frente al diseño:** el servicio `curso` monta el repositorio entero en `/curso`, no solo
  `codigo/`, porque los programas leen las fichas de `proyectos/` (con solo `codigo/` montado, 21
  pruebas fallaban). El puerto publicado es configurable con `OLLAMA_PORT`, documentado en
  `.env.example`, porque el 11434 estaba ocupado por un Ollama instalado en el equipo.
- **Modelo local:** `lfm3:1.7b`, el ya fijado en `comun/llm.py`. Cumple el criterio: 1,1 GB, CPU con
  8 GB de RAM (el contenedor de Ollama usa de 1,4 a 2,4 GB) y llamada a herramientas.
- **Glosario:** 10 términos nuevos (contenedor, imagen, registro de imágenes, Dockerfile, volumen,
  puerto, Docker Compose, GPU, máquina virtual y semilla).
- **Prerrequisitos:** correctos, sin ciclos. `uv run pytest` en el equipo: 97 pruebas pasan.
- **Escenarios:** "Lecciones del módulo" (12, en el orden de la spec), "Equipo sin GPU" (09 y 11:
  memoria mínima, tiempos medidos y qué cambia), "Determinismo de los LLM" (10) y "Límite con la
  Parte VII" (02, 08 y el `README.md` enlazan la Parte VII, Módulos 1 y 2).
- **Enlaces pendientes:** la ilustración de 02-04-02, que dibuja el autor.
- **Para el autor:** probar la práctica en su equipo (tarea 5.15), y en un Mac o Linux si es posible:
  solo se ha probado en Windows con WSL 2. Comprobar si la descarga de `lfm3:1.7b` desde ollama.com
  funciona en otra red.

### Módulo 5. Hardware y arquitectura de sistemas de IA

#### 01. Por qué la IA necesita hardware especial

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.176 palabras, 7,8 min |
| Bloques de código | 2 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `01-por-que-la-ia-necesita-hardware-especial/matrix_speed.py`: bucles frente a NumPy, salida real (1,29 s frente a 2,92 ms, 443 veces). Sin pruebas: es una medida de tiempo |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 02. CPU, GPU, TPU y NPU

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.213 palabras, 8,1 min |
| Bloques de código | Ninguno |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna: cifras en órdenes de magnitud, que Ollama no use la NPU se remite a 07 |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | CPU, TPU, NPU |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 03. Memoria y VRAM

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.367 palabras, 9,1 min |
| Bloques de código | 2 (fórmulas) |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Medido en el equipo de pruebas: `lfm3:1.7b` ocupa 1,2 GB y genera 9,2 *tokens*/s en caliente en CPU (4,8 en frío) |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | VRAM, caché de claves y valores, ancho de banda, memoria unificada |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 04. Precisión numérica

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.213 palabras, 8,1 min |
| Bloques de código | 3 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Formatos de cuantización: Parte V, Módulo 8, se enlaza |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `04-precision-numerica/precision.py`: 0,1 y 70.000 en FP32, FP16 y BF16 (BF16 imitado con bits), cuantización INT8. 4 pruebas, pasan |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Precisión numérica, cuantización |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 05. Entrenar frente a inferir

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.187 palabras, 7,9 min |
| Bloques de código | 1 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ajuste fino: Parte V, Módulo 7, se enlaza |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Inferencia |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 06. La pila de software de IA

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.229 palabras, 8,2 min |
| Bloques de código | 2, con un diagrama Mermaid de las capas |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | Salida real de `ollama ps` con `RUNNER llamacpp` |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Controlador, CUDA, *framework*, motor de inferencia |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 07. El hardware de IA hoy

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.393 palabras, 9,3 min |
| Bloques de código | Ninguno |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Toda la lección (`volatil`) |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | Diciembre de 2026: NVIDIA (RTX 5060 a 5090: memoria y ancho de banda; 5090 portátil 24 GB), B200 192 GB, B300 y MI355X 288 GB y 8 TB/s (AMD), TPU7x 192 GiB y 7,37 TB/s, solo con GKE (docs de Google Cloud), Mac Studio M5 Max hasta 128 GB y M5 Ultra 96/256/512 GB, 1,2 TB/s, desde 5.499 $ (Apple), requisitos de Copilot+ PC (Microsoft), TOPS de Ryzen AI 400, Panther Lake y Snapdragon X2 (notas de prensa), Ollama sin NPU (docs.ollama.com/gpu), Lemonade y FastFlowLM para NPU de AMD. Precios de H100 como órdenes de magnitud (páginas de AWS, Google Cloud y Azure recogidas por comparadores: 7 a 12 $/h en las nubes grandes, 2 a 5 en especializadas). Sin ancho de banda para 5060 y B200: no lo encontré en fuente oficial |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 08. Batch frente a tiempo real

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.112 palabras, 7,4 min |
| Bloques de código | Ninguno |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Optimización de coste: Parte VII, Módulo 4, se enlaza |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Latencia, procesamiento por lotes |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 09. Colas y workers

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.358 palabras, 9,1 min |
| Bloques de código | 3, con el diagrama Mermaid de la cola |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte III, Módulo 3 y Parte VI, Módulo 12, se enlazan |
| Datos de producto comprobados | No aplica |
| Código y pruebas | `09-colas-y-workers/queue_workers.py`: cola, tres *workers*, reintentos y trabajos apartados, con un LLM simulado. 3 pruebas, pasan. Salida real (el orden de las líneas varía entre ejecuciones) |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Cola, *worker* |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 10. Local o en la nube

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.381 palabras, 9,2 min |
| Bloques de código | 1 |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Parte III, Módulo 4; Parte V, Módulo 8; Parte VII, Módulo 4: se enlazan |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 11. ¿Cabe este modelo en tu equipo?

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.821 palabras, 12,1 min |
| Bloques de código | 8 |
| Minutos de actividad (solo prácticas) | 45 a 60 min |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | Arquitecturas de los `config.json` de Hugging Face (diciembre de 2026): LFM3 1.7B, Mistral 7B v0.3 y Qwen3.5 9B. `qwen3.5:9b` está en la biblioteca de Ollama con herramientas |
| Código y pruebas | `11-cabe-este-modelo-en-tu-equipo/memory_calculator.py`: 7 pruebas, pasan. Ejecutado en el equipo y dentro del contenedor del Módulo 4: estimación INT4 1,1 GB, Ollama 1,17 GB, contenedor 1,5 GiB. `docker compose exec ollama ollama run` carga el modelo |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### 12. Repaso

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.315 palabras, 8,8 min |
| Bloques de código | Ninguno |
| Minutos de actividad (solo prácticas) | 30 a 45 min estimados, más el reto |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | No aplica (repaso) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Solapes con otros módulos | Ninguno |
| Datos de producto comprobados | No aplica |
| Código y pruebas | No aplica |
| Proveedores probados | No aplica |
| Adelantos del Módulo 3 | No aplica |
| Ilustración o esquema | No aplica |
| Términos nuevos del glosario | Ninguno |
| Rondas de revisión con el autor |  |
| Tiempo medido por los lectores |  |
| Dificultades de los lectores |  |

#### Revisión del módulo (tarea 6.13)

- **Práctica (tarea 6.11):** los cinco pasos de la decisión 15. La calculadora estima pesos, caché y
  margen; lee RAM con psutil y VRAM con `nvidia-smi`; recomienda la precisión más alta que cabe frente a
  la GPU, la RAM total y la disponible; y lee de Ollama (`/api/ps`) lo que ocupa el modelo cargado. El
  contraste con `lfm3:1.7b` coincide: 1,1 GB estimados frente a 1,17 GB de Ollama.
- **Cambio frente al diseño:** la calculadora compara con la RAM total y con la disponible, porque en el
  equipo de pruebas la diferencia era enorme (17 GB frente a 1 o 2 GB libres). La caché usa las capas de
  atención de cada modelo, porque los modelos recientes son híbridos y contarlas todas la multiplicaría.
- **Código añadido sin tarea:** `matrix_speed.py` (01), `precision.py` con 4 pruebas (04) y
  `queue_workers.py` con 3 pruebas (09), para que las salidas de las lecciones sean reales.
- **Corrección en el Módulo 4:** el equipo de pruebas tiene 17 GB de RAM, no 8; Docker disponía de 7,7.
  Corregido en 02-04-03, 02-04-09, 02-04-11 y su ficha.
- **Glosario:** 18 términos nuevos (ancho de banda, caché de claves y valores, cola, controlador, CPU,
  CUDA, cuantización, *framework*, inferencia, latencia, memoria unificada, motor de inferencia, NPU,
  precisión numérica, procesamiento por lotes, TPU, VRAM y *worker*).
- **Prerrequisitos:** correctos, sin ciclos. `uv run pytest`: 111 pruebas pasan.
- **Escenarios:** "Lecciones del módulo" (12, en el orden de la spec), "Cifras que caducan" (productos,
  memorias y precios solo en 07; 01, 02, 03, 05, 06 y 10 la enlazan), "Calculadora de memoria" (11) y
  "Límites con las Partes III, V y VII" (04, 05, 07, 08, 09, 10 y el `README.md` enlazan).
- **Para el autor (tarea 6.14):** revisar 02-05-04 (BF16 imitado: NumPy no lo tiene), 02-05-07 (cifras
  y fuentes, y si se quiere un esquema de pantalla del Administrador de tareas) y 02-05-11.

## Fichas de las ilustraciones y los esquemas

Previstas en la decisión 17: ilustraciones en 02-02-02, 02-02-04, 02-02-08 y 02-04-02, y esquemas de
pantalla en 02-03-06 y 02-03-08.

### Lección 02-02: ilustración

- **Fichero:** `img/02-vectores.excalidraw` e `img/02-vectores.svg`
- **Pie:** ninguno
- **Qué muestra:** dos criaturas como flechas en un plano de dos atributos.
- **Elementos:** un plano con el eje horizontal "fuerza" y el vertical "agilidad", los dos de 0 a 10, con
  marcas cada 2. Dos flechas desde el origen: la de la hidra hasta (9, 4) y la del trasgu hasta (2, 8).
  Junto a cada punta, una etiqueta en una forma con relleno naranja.
- **Etiquetas:** "fuerza", "agilidad", "hidra [9, 4]", "trasgu [2, 8]". Opcional, junto a cada flecha:
  "longitud 9,8" y "longitud 8,2".
- **Elemento destacado (violeta):** las dos flechas.
- **Texto alternativo:** el de la lección.
- **Coincide con el texto de la lección:** Sí
- **Tiempo de dibujo (autor):**

### Lección 02-04: ilustración

- **Fichero:** `img/04-coseno.excalidraw` e `img/04-coseno.svg`
- **Pie:** ninguno
- **Qué muestra:** que el coseno mide el ángulo y no la longitud.
- **Elementos:** el mismo plano que la ilustración 02, con el eje vertical hasta 16. Tres flechas desde el
  origen: el trasgu hasta (2, 8), el trasgu x 2 hasta (4, 16), superpuesta y más larga, y la hidra hasta
  (9, 4). Un arco pequeño entre el trasgu y la hidra con la etiqueta del ángulo, y una marca de "0°" entre
  las dos flechas del trasgu.
- **Etiquetas:** "trasgu", "trasgu x 2", "hidra", "ángulo 0°: coseno 1", "ángulo grande: coseno bajo".
- **Elemento destacado (violeta):** los dos arcos de ángulo, que son lo que mide el coseno.
- **Texto alternativo:** el de la lección.
- **Coincide con el texto de la lección:** Sí. En dos dimensiones el coseno entre la hidra y el trasgu es
  0,62; la lección solo da el de cinco dimensiones (0,689), así que el dibujo no pone la cifra.
- **Tiempo de dibujo (autor):**

### Lección 02-08: ilustración

- **Fichero:** `img/08-gradiente.excalidraw` e `img/08-gradiente.svg`
- **Pie:** ninguno
- **Qué muestra:** el gradiente como flecha cuesta arriba y su contraria como la bajada más rápida.
- **Elementos:** un mapa de curvas de nivel: cuatro o cinco óvalos concéntricos, gris claro, alrededor de
  una cruz verde, el fondo del valle, en (0,52, 0,24). Ejes: horizontal "peso de fuerza y resistencia" y
  vertical "peso del resto". Un punto azul en (0,3, 0,3). Desde él, una flecha gris corta hacia fuera del
  valle y una violeta hacia dentro. Una línea de puntos desde el punto azul hasta la cruz, con pasos cada
  vez más cortos.
- **Etiquetas:** "error mínimo", "(0,3, 0,3)", "gradiente: cuesta arriba", "menos el gradiente: cuesta
  abajo".
- **Elemento destacado (violeta):** la flecha contraria al gradiente.
- **Texto alternativo:** el de la lección.
- **Coincide con el texto de la lección:** Sí (punto de partida y fondo del valle).
- **Tiempo de dibujo (autor):**

### Lección 03-06: esquema de pantalla

- **Fichero:** `img/06-pull-request-github.excalidraw` e `img/06-pull-request-github.svg`
- **Producto y fecha de referencia (solo esquemas):** _GitHub_, diciembre de 2026
- **Pie:** "Esquema de la interfaz de *GitHub*, *diciembre de 2026*."
- **Qué muestra:** dónde se lee el diff y dónde se fusiona en una *pull request*.
- **Elementos:** de arriba abajo: el título de la *pull request*, con una etiqueta verde "Open"; una
  línea con "quiere fusionar 1 commit en `main` desde `buscar`"; tres pestañas, "Conversation",
  "Commits" y "Files changed"; un bloque gris con la descripción; un bloque con un círculo verde y "All
  checks have passed"; y un botón verde "Merge pull request".
- **Etiquetas:** "Añade la búsqueda de texto en las fichas", "Open", "main", "buscar", "Conversation",
  "Commits", "Files changed", "All checks have passed", "Merge pull request".
- **Elemento destacado (violeta):** la pestaña "Files changed" y el botón "Merge pull request", con dos
  flechas y las notas "aquí lees el diff" y "aquí fusionas".
- **Texto alternativo:** el de la lección.
- **Coincide con el texto de la lección:** Sí. Hay que comprobar los textos de los botones en una cuenta
  real antes de dibujar.
- **Tiempo de dibujo (autor):**

### Lección 03-08: esquema de pantalla

- **Fichero:** `img/08-depurador-vscode.excalidraw` e `img/08-depurador-vscode.svg`
- **Producto y fecha de referencia (solo esquemas):** _VS Code_, diciembre de 2026
- **Pie:** "Esquema de la interfaz de *VS Code*, *diciembre de 2026*."
- **Qué muestra:** el programa detenido en un punto de ruptura y dónde se ven las variables.
- **Elementos:** a la izquierda, el panel "Variables" con `card`, `count = 1`, `region = 'branas'` y
  `total = 0`. En el centro, el código de `mean_level`, con un punto rojo a la izquierda de
  `count += 1` y esa línea resaltada en amarillo. Arriba, la barra de depuración con cuatro iconos.
  Abajo, el panel "Debug Console" con `card["region"] == region` y la respuesta `False`.
- **Etiquetas:** "Variables", "Debug Console", "continuar (F5)", "por encima (F10)", "por dentro (F11)",
  "detener".
- **Elemento destacado (violeta):** `count = 1` en el panel de variables, con la nota "cuenta aunque no
  sea de las Brañas".
- **Texto alternativo:** el de la lección.
- **Coincide con el texto de la lección:** Sí. Valores de la segunda parada (basilisco) de la sesión de
  `pdb` comprobada.
- **Tiempo de dibujo (autor):**

### Lección 04-02: ilustración

- **Fichero:** `img/02-imagen-contenedor.excalidraw` e `img/02-imagen-contenedor.svg`
- **Pie:** ninguno
- **Qué muestra:** que de una imagen salen varios contenedores que comparten sus capas y tienen cada uno
  su capa de escritura.
- **Elementos:** a la izquierda, una pila de cuatro rectángulos grises, de abajo arriba: "sistema base",
  "Python", "bibliotecas" y "código", con el rótulo "Imagen (solo lectura)". Tres flechas hacia la
  derecha, a tres pilas iguales, más pequeñas y con las mismas capas en gris claro, cada una con un
  rectángulo naranja encima, "capa de escritura". Bajo las tres, el rótulo "Contenedores".
- **Etiquetas:** "Imagen (solo lectura)", "sistema base", "Python", "bibliotecas", "código",
  "Contenedores", "capa de escritura" (en cada contenedor), "docker run" sobre las flechas.
- **Elemento destacado (violeta):** las tres capas de escritura, lo único propio de cada contenedor.
- **Texto alternativo:** el de la lección.
- **Coincide con el texto de la lección:** Sí
- **Tiempo de dibujo (autor):**

#### Cierre de la parte (tareas 7.1 y 7.2)

- **01-04-10** enlaza ahora 02-03-13; 01-04-09 sigue enlazando el `README.md` de la Parte II. El
  `README.md` de la parte no cambia: su presentación sigue siendo válida.
- **"Sin repetir la Parte I":** al revisarlo se añadieron enlaces a la Parte I en 02-04-10 (*token*),
  02-05-01 (*token*) y 02-05-03 (ventana de contexto).
- **Enlaces:** ninguno roto en `curso/`, `codigo/`, `proyectos/` y el `README.md` raíz (253 ficheros),
  salvo los SVG pendientes del autor: en la Parte II, 02-02-02, 02-02-04, 02-02-08, 02-03-06,
  02-03-08 y 02-04-02; además siguen pendientes 8 esquemas de la Parte I.
- **Pruebas:** `uv run pytest` desde `codigo/`: 111 pasan, 8 `real` sin seleccionar, 1 `xfail`.
- **Glosario:** 149 términos, 73 antes de la Parte II y 76 nuevos, que coinciden con la suma de las
  fichas. Al comprobarlo se corrigieron cinco fichas a las que les faltaba anotar un término (02-01-01
  SDK, 02-02-01, 02-02-03, 02-02-08 y 02-04-04).

## Puntos de control

Lo que decide el autor al terminar cada módulo (tareas 2.28, 3.16, 4.17, 5.15 y 6.14). Lo que cambia
se aplica a ese módulo y a los siguientes.

### Módulo 1

Pendiente.

### Módulo 2

Pendiente.

### Módulo 3

Pendiente.

### Módulo 4

Pendiente.

### Módulo 5

Pendiente.

## Formularios recibidos

Pendiente.

## Revisión final

Pendiente de los formularios de los lectores.

## Para el siguiente change

Se escribe en la revisión final (tarea 8.3).
