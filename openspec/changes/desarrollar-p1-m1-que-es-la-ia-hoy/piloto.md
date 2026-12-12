# Piloto del Módulo 1 de la Parte I: medición y revisión

Este fichero recoge los datos del piloto: una ficha de medición por lección, los formularios de los
lectores, las revisiones temprana y final y la sección "Para el siguiente change". Las métricas, las
reglas de decisión y el método de lectura están explicados en `design.md`, en las decisiones 2, 3 y 4.

## Cómo se usa

1. Al terminar de redactar una lección, copia la [plantilla de ficha](#plantilla-de-ficha) en
   [Fichas por lección](#fichas-por-lección) y rellena todo salvo los campos de los lectores.
2. Cuando un lector termine una lección, copia el [formulario](#formulario-del-lector) en
   [Formularios recibidos](#formularios-recibidos).
3. En cada revisión, pasa a la ficha la media de los tiempos y las dificultades de los formularios,
   aplica las [reglas de decisión](#reglas-de-decisión) y anota lo decidido en la sección de esa
   revisión.

## Lectores

Los lectores se identifican con una letra y su perfil, **nunca con su nombre**, porque este fichero
queda en el repositorio y en el archivo del change.

| Lector   | Perfil         | Lee en la revisión temprana | Lee el módulo completo |
| -------- | -------------- | --------------------------- | ---------------------- |
| Autor    | Técnico        | Sí                          | Sí                     |
| Lector E | No técnico: maneja ofimática y ha usado *chatbots* de forma esporádica | Sí (01, 02 y 04) | |
| Lector A | Técnico júnior: poca experiencia con IA, agentes y programación | Solo la 01 | |

## Plantilla de ficha

Recuento de palabras sin _frontmatter_ ni comentarios. Minutos de lectura = palabras / 150 (velocidad de referencia corregida en la revisión temprana; antes, 200).

```markdown
### LL. Título de la lección

| Métrica                               | Valor                                           |
| ------------------------------------- | ----------------------------------------------- |
| Palabras y minutos de lectura         |                                                 |
| Minutos de actividad (solo prácticas) |                                                 |
| ¿Un solo concepto?                    | Sí / No: segunda idea que apareció              |
| Secciones forzadas                    | Ninguna / cuáles                                |
| Ejemplos que cupieron                 | Proyecto conductor / mundo real / contraejemplo |
| Dudas de metadatos                    | Ninguna / campo y motivo                        |
| Fugas de volatilidad                  | Ninguna / nombres o cifras que caducan          |
| ¿Pedía movimiento o interacción?      | No / Sí: por qué                                |
| Términos nuevos del glosario          |                                                 |
| Rondas de revisión con el autor       |                                                 |
| Tiempo medido por los lectores        | Lectura: media / Actividad: media               |
| Dificultades de los lectores          |                                                 |
```

## Reglas de decisión

Fijadas antes de escribir las lecciones. Una regla solo se activa con señales que se repiten o son
claras, porque la muestra de lectores es pequeña.

| Señal                                                                 | Decisión en la revisión                              |
| --------------------------------------------------------------------- | ---------------------------------------------------- |
| Más de 2.250 palabras o dos ideas principales | Dividir la lección                                   |
| Menos de 750 palabras | Fusionar la lección o revisar el mínimo de 5 minutos |
| Sección forzada en la mitad o más de las lecciones de un tipo         | Hacerla opcional para ese tipo en la plantilla       |
| Fuga de volatilidad                                                   | Mover el contenido a la lección de herramienta       |
| La misma duda de metadatos repetida                                   | Aclarar la regla en la guía de estilo                |
| Un término aparece como "no entendido" en dos o más lecciones         | Explicarlo antes o en otro lugar del módulo          |
| El tiempo medido por los lectores difiere claramente de la estimación | Corregir la velocidad de lectura de referencia       |

## Formulario del lector

```markdown
#### Lección LL, Lector X

- **Tiempo de lectura (minutos):**
- **Tiempo de actividad (minutos, solo prácticas):**
- **Dónde me perdí:**
- **Términos que no entendí:**
- **Qué me sobró o se me hizo largo:**
```

## Fichas por lección

<!-- Una ficha por lección, en orden. -->

### 00. Si nunca has usado un chatbot...

Lección añadida en la revisión temprana (decisión 11 del diseño).

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.360 palabras, 9,1 minutos a 150 ppm |
| Minutos de actividad (solo prácticas) | No aplica (`herramienta`; "Pruébalo" de unos 10 minutos) |
| ¿Un solo concepto? | Sí: empezar a usar un *chatbot* |
| Secciones forzadas | Ninguna. "Cuándo sí / cuándo no" encaja de forma natural en una lección de herramienta |
| Ejemplos que cupieron | Proyecto conductor (criaturas del folclore asturiano, sin tocar la pregunta de la práctica 01), mundo real (acta de una reunión) y contraejemplo (datos personales de un cliente) |
| Dudas de metadatos | Numeración: se usa `00` para no renumerar el módulo. Habrá que confirmar en la revisión final que `00` encaja en el sitio y en los itinerarios |
| Fugas de volatilidad | No aplica: es `volatil` a propósito. Verificado en diciembre de 2026 que Le Chat, de Mistral AI, se llama ahora Vibe |
| ¿Pedía movimiento o interacción? | No |
| Términos nuevos del glosario | 0 (*chatbot* ya estaba) |
| Rondas de revisión con el autor | 1 (aprobada por el autor sin cambios) |
| Tiempo medido por los lectores | Pendiente (se lee con el módulo completo) |
| Dificultades de los lectores | Pendiente |

### 01. Tres chatbots, una pregunta

| Métrica                               | Valor                                                                                                                                                                                   |
| ------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura | Versión leída: 1.220 palabras. Tras la revisión temprana: 1.336 palabras, 8,9 minutos a 150 ppm |
| Minutos de actividad (solo prácticas) | Estimación inicial de 20 minutos; medida de 23. La lección indica ahora "entre 20 y 30 minutos" |
| ¿Un solo concepto?                    | Sí: comparar respuestas con y sin contexto                                                                                                                                              |
| Secciones forzadas                    | "Ejemplos": en una práctica, las respuestas ilustrativas adelantan lo que el alumno va a descubrir. "Cuándo sí / cuándo no" se ha omitido porque no presenta una técnica                |
| Ejemplos que cupieron                 | Proyecto conductor, mundo real y contraejemplo                                                                                                                                          |
| Dudas de metadatos                    | `tipo: practica` sin código: la carpeta de `codigo/` del módulo no se usa. No está claro si la plantilla debe decir algo para prácticas sin código                                      |
| Fugas de volatilidad | Sí, en la versión leída: nombres de *chatbots* concretos en "Pruébalo". Resuelta en la revisión temprana: los nombres pasan a la lección 00, de tipo `herramienta` y `volatil` |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                                                      |
| Términos nuevos del glosario          | 2 (_chatbot_, contexto)                                                                                                                                                                 |
| Rondas de revisión con el autor | 2 (revisión temprana y aprobación de los cambios) |
| Tiempo medido por los lectores | Lectura: 8,7 min de media (autor 8, E 8, A 10) / Actividad: 23,3 min (autor 18, E 22, A 30) |
| Dificultades de los lectores | Los tres coinciden: no queda claro qué es *El Bestiario* (E no sabía si existe o es inventado), qué es "el canon" (A) ni que se pregunta por una criatura concreta, el basilisco (autor). El autor echa en falta una introducción a los *chatbots* y considera prematuro el aviso "Si trabajas con tu propio mundo..." |

#### Lección 01, Autor

- **Tiempo de lectura (minutos):** 8 minutos
- **Tiempo de actividad (minutos, solo prácticas):** 18 minutos
- **Dónde me perdí:** En el epígrafe "explicación", croe que habría que explicar que se pregunta a los chatbots por el "basilisco de el bestiario" porque no me parece buena idea que no quede explícito, por ejemplo, poniendo: "Si preguntas por un integrante del bestiario, como el basilisco".
- **Términos que no entendí:** En el epígrafe de "Pruébalo", creo que habría que añadir un enlace a una lección o artículo de "Cómo funciona un chatbot". Quizá habría que preparar una lección previa (o escribo un artículo en el blog) sobre "Qué son los chatbots" donde se explique qué son, que opciones y empresas hay, cómo funcionan , como usarlo desde el navegador (alta, uso) y alguna característica como proyectos, artefactos o tareas programadas.
- **Qué me sobró o se me hizo largo:** Creo que en esta lección es pronto para poner en el ejercicio la sección de "Si trabajas con tu propio mundo...", o quizá es buena idea indicar que si en futuras lecciones se trabaja con su propia versión del bestiario, tendrá que adaptar las preguntas.

#### Lección 01, Lector E

- **Tiempo de lectura (minutos):** 8 minutos
- **Tiempo de actividad (minutos, solo prácticas):** 22 minutos
- **Dónde me perdí:** No sabe en qué consiste el Bestiario, no sabe si ya existe o no existe o es algo aleatorio.
- **Términos que no entendí:** Ha entendido todos los términos
- **Qué me sobró o se me hizo largo:** Nada

#### Lección 01, Lector A

- **Tiempo de lectura (minutos):** 10 minutos
- **Tiempo de actividad (minutos, solo prácticas):** 30 minutos
- **Dónde me perdí:** Ha entendido todo
- **Términos que no entendí:** Dice que no entendió qué es el "canon"
- **Qué me sobró o se me hizo largo:** No se le ha hecho largo

### 02. De los sistemas simbólicos a la IA generativa

| Métrica                               | Valor                                                                                                                                                                                                       |
| ------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura | Versión leída: 1.302 palabras. Tras la revisión temprana: 1.554 palabras, 10,4 minutos a 150 ppm |
| Minutos de actividad (solo prácticas) | No aplica                                                                                                                                                                                                   |
| ¿Un solo concepto?                    | Sí: el paso de escribir reglas a aprender de datos. La línea temporal presenta aprendizaje automático, aprendizaje profundo e IA generativa, que la lección 03 ordena como tipos: hay que vigilar el solape |
| Secciones forzadas                    | Ninguna. Se han omitido "Pruébalo" y "Cuándo sí / cuándo no"                                                                                                                                                |
| Ejemplos que cupieron                 | Proyecto conductor (reconocer criaturas en cada etapa), mundo real (traducción automática) y contraejemplo (las reglas siguen siendo útiles)                                                                |
| Dudas de metadatos                    | Ninguna                                                                                                                                                                                                     |
| Fugas de volatilidad                  | Ninguna: ChatGPT aparece como hito histórico de 2022, que no caduca                                                                                                                                         |
| ¿Pedía movimiento o interacción?      | No: la línea temporal se resuelve con una tabla                                                                                                                                                             |
| Términos nuevos del glosario          | 9                                                                                                                                                                                                           |
| Rondas de revisión con el autor | 2 (revisión temprana y aprobación de los cambios) |
| Tiempo medido por los lectores | Lectura: 10 min de media (autor 12, E 8) / Actividad: no aplica |
| Dificultades de los lectores | Ninguna. El autor pide enlaces para ampliar (prueba de Turing, la red de 2012) y ejemplos cercanos de sistemas basados en reglas (Akinator, aventuras de los 80) |

#### Lección 02, Autor

- **Tiempo de lectura (minutos):** 12 minutos
- **Tiempo de actividad (minutos, solo prácticas):** 0 minutos
- **Dónde me perdí:** Nada
- **Términos que no entendí:** Nada
- **Qué me sobró o se me hizo largo:** Nada
- **Aspectos que se pueden mejorar:** En el epígrafe "Primera etapa: las reglas (años 50 a 80)", habría que añadir un enlace sobre la máquina de Turing, aunque sea a un sito externo, para ampliar conocimientos. Se pueden poner como ejemplos de sistemas expertos la página de Akinator o una aventura gráfica de las que se estilaban en los años 80. En el epígrafe "Tercera etapa: el aprendizaje profundo (2012)", estaría genial añadir el nombre o los autores y un enlace, aunque sea a un sitio externo, que permita ampliar la información de la red que ganó el concurso de reconocimiento de imágenes.

#### Lección 02, Lector E

- **Tiempo de lectura (minutos):** 8 minutos
- **Tiempo de actividad (minutos, solo prácticas):** 0 minutos
- **Dónde me perdí:** Lo ha entendido todo
- **Términos que no entendí:** Ha entendido todos los términos
- **Qué me sobró o se me hizo largo:** No indica ninguno

### 03. Tipos de IA

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.014 palabras, 6,8 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí: la jerarquía de tipos. El apartado sobre IA específica e IA general es otra forma de clasificar; breve, pero puede leerse como segunda idea |
| Secciones forzadas | Ninguna. Se han omitido "Pruébalo" y "Cuándo sí / cuándo no" |
| Ejemplos que cupieron | Proyecto conductor (una tarea del bestiario por círculo), mundo real (el móvil) y contraejemplo (productos "con IA" que solo usan reglas) |
| Dudas de metadatos | `prerrequisitos` vacío: repite de forma breve los tipos que la 02 presenta como etapas, para poder leerse sin ella. Solape con la 02 que hay que vigilar |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | Sí: es la primera ilustración conceptual del módulo (`img/03-tipos-de-ia.excalidraw.svg`, pendiente de dibujar). La tabla repite su contenido como texto |
| Términos nuevos del glosario | 3 (modelo, IA específica, IA general) |
| Rondas de revisión con el autor | 0 (pendiente) |
| Tiempo medido por los lectores | Pendiente (se lee con el módulo completo) |
| Dificultades de los lectores | Pendiente |

### 04. Predecir la siguiente palabra

| Métrica                               | Valor                                                                                                                                                                                                                |
| ------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura | Versión leída: 1.088 palabras. Tras la revisión temprana: 1.304 palabras, 8,7 minutos a 150 ppm |
| Minutos de actividad (solo prácticas) | No aplica ("Pruébalo" opcional: unos 5 minutos tras añadir el paso con un *chatbot*) |
| ¿Un solo concepto?                    | Sí: generar texto prediciendo la siguiente palabra                                                                                                                                                                   |
| Secciones forzadas                    | Ninguna. Se ha omitido "Cuándo sí / cuándo no"                                                                                                                                                                       |
| Ejemplos que cupieron                 | Proyecto conductor (el basilisco que petrifica frente al canon), mundo real (fórmulas de correo) y contraejemplo (el autor inexistente de _El Bestiario_)                                                            |
| Dudas de metadatos                    | `prerrequisitos`: la lección usa "LLM", que la lección 03 sitúa en la jerarquía de tipos. Se ha optado por definirlo de pasada y dejar `prerrequisitos` vacío                                                        |
| Fugas de volatilidad                  | Ninguna                                                                                                                                                                                                              |
| ¿Pedía movimiento o interacción?      | Quizá: la generación palabra a palabra y las barras de probabilidad se entenderían mejor con un dibujo o una animación (es el dibujo candidato del diseño). Por ahora se resuelve con una tabla y una lista numerada |
| Términos nuevos del glosario          | 3 (entrenamiento, LLM, modelo de lenguaje)                                                                                                                                                                           |
| Rondas de revisión con el autor | 2 (revisión temprana y aprobación de los cambios) |
| Tiempo medido por los lectores | Lectura: 7,5 min de media (autor 9, E 6) / Actividad: 2 min |
| Dificultades de los lectores | E, ninguna. El autor no sabe cómo probar los ejemplos con un *chatbot*, no reconoce "modelo de lenguaje grande" como término en castellano y echa en falta que se diga que los *chatbots* actuales se equivocan menos |

#### Lección 04, Autor

- **Tiempo de lectura (minutos):** 9 minutos
- **Tiempo de actividad (minutos, solo prácticas):** 2 minutos
- **Dónde me perdí:** ¿Cómo se pueden probar los ejemplos de "En el mundo real" o "Contraejemplo: cuando no hay respuesta"? ¿Cómo se puede hacer para que un chatbot o un modelo autocomplete una frase?
- **Términos que no entendí:** Nunca he visto el término "modelo de lenguaje grande" en español. Creo que dentro del epígrafe "Las dos consecuencias que más importan" habría que añadir una reflexión que indique que actualmente los chatbots fallan menos por datos inventados o alucinaciones porque han evolucionado a ser agentes con guardarrailes.
- **Qué me sobró o se me hizo largo:** Nada

#### Lección 04, Lector E

- **Tiempo de lectura (minutos):** 6 minutos
- **Tiempo de actividad (minutos, solo prácticas):** 2 minutos
- **Dónde me perdí:** Lo ha entendido todo
- **Términos que no entendí:** Ha entendido todos los términos
- **Qué me sobró o se me hizo largo:** No indica ninguno

### 05. Tokens: cómo lee un LLM

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.009 palabras, 6,7 minutos |
| Minutos de actividad (solo prácticas) | No aplica ("Pruébalo" opcional de unos 5 minutos) |
| ¿Un solo concepto? | Sí: el *token* como unidad de lectura |
| Secciones forzadas | Ninguna. Se ha omitido "Cuándo sí / cuándo no" |
| Ejemplos que cupieron | Los tres (premisa con nombres raros, coste de resumir correos, los *tokens* no miden la dificultad) |
| Dudas de metadatos | Ninguna: `prerrequisitos` incluye la 04 porque precisa su idea de "palabra" sin volver a explicarla |
| Fugas de volatilidad | Leve: enlaces a tres herramientas externas de tokenización, que pueden desaparecer. La lección no depende de ninguna en concreto |
| ¿Pedía movimiento o interacción? | Sí, y se resuelve con herramientas externas interactivas, como preveía el diseño |
| Términos nuevos del glosario | 2 (*token*, vocabulario) |
| Rondas de revisión con el autor | 0 (pendiente) |
| Tiempo medido por los lectores | Pendiente (se lee con el módulo completo) |
| Dificultades de los lectores | Pendiente |

### 06. La ventana de contexto

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.012 palabras, 6,7 minutos |
| Minutos de actividad (solo prácticas) | No aplica ("Pruébalo" opcional de unos 5 minutos) |
| ¿Un solo concepto? | Sí: el modelo solo ve lo que cabe en su ventana |
| Secciones forzadas | Ninguna. Se ha omitido "Cuándo sí / cuándo no" |
| Ejemplos que cupieron | Los tres (rondas 1 y 2 de la práctica, contrato en una conversación larga, pegar demasiado) |
| Dudas de metadatos | `prerrequisitos`: incluye la 05 (tamaño en *tokens*). Vuelve a explicar de forma breve que la conversación es un texto, idea de la 04, así que no la incluye |
| Fugas de volatilidad | Ninguna: no da tamaños de ventana concretos ("en muchas caben uno o varios libros enteros") |
| ¿Pedía movimiento o interacción? | Sí: el dibujo de tres viñetas (`img/06-ventana-de-contexto.excalidraw.svg`, pendiente de dibujar). Una animación de la ventana deslizándose sería aún más clara |
| Términos nuevos del glosario | 2 (ventana de contexto, memoria) |
| Rondas de revisión con el autor | 0 (pendiente) |
| Tiempo medido por los lectores | Pendiente (se lee con el módulo completo) |
| Dificultades de los lectores | Pendiente |

### 07. Alucinaciones

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.017 palabras, 6,8 minutos |
| Minutos de actividad (solo prácticas) | No aplica ("Pruébalo" opcional de unos 10 minutos) |
| ¿Un solo concepto? | Sí |
| Secciones forzadas | Ninguna. Se ha omitido "Cuándo sí / cuándo no" |
| Ejemplos que cupieron | Los tres (región inventada y basilisco que petrifica, el abogado de Nueva York en 2023, la escritura creativa) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna: el caso de 2023 es histórico |
| ¿Pedía movimiento o interacción? | No |
| Términos nuevos del glosario | 1 (alucinación) |
| Rondas de revisión con el autor | 0 (pendiente) |
| Tiempo medido por los lectores | Pendiente (se lee con el módulo completo) |
| Dificultades de los lectores | Pendiente |

### 08. Qué puede y qué no puede hacer un LLM

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.139 palabras, 7,6 minutos |
| Minutos de actividad (solo prácticas) | Unos 15 minutos de cierre de la práctica inicial ("Pruébalo"), aunque la lección es de tipo `teoria` |
| ¿Un solo concepto? | Sí: el modelo mental de capacidades y límites. Sintetiza el módulo y cierra la práctica |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Los tres (ampliar el bestiario, resumir una política, la fórmula en lugar del cálculo) |
| Dudas de metadatos | `tipo`: es `teoria`, pero incluye una actividad obligatoria de cierre que encajaría con `practica`. `prerrequisitos`: cinco lecciones, porque sintetiza el módulo |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Términos nuevos del glosario | 2 (fecha de corte, herramienta) |
| Rondas de revisión con el autor | 0 (pendiente) |
| Tiempo medido por los lectores | Pendiente (se lee con el módulo completo) |
| Dificultades de los lectores | Pendiente |

### 09. Familias de modelos

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.000 palabras, 6,7 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí: los ejes con los que se clasifican los modelos |
| Secciones forzadas | Ninguna. "Cuándo sí / cuándo no" encaja de forma natural |
| Ejemplos que cupieron | Los tres (tareas del bestiario por familia, hospital con modelo abierto, el modelo grande para clasificar correos) |
| Dudas de metadatos | `prerrequisitos`: en la revisión del conjunto (tarea 7.3) se vio que usaba *tokens* sin explicarlos. Se ha añadido una glosa breve en lugar de incluir la 05 |
| Fugas de volatilidad | Ninguna: no nombra ningún modelo ni empresa |
| ¿Pedía movimiento o interacción? | No |
| Términos nuevos del glosario | 5 (parámetro, modelo abierto, modelo cerrado, modelo de razonamiento, modelo multimodal) |
| Rondas de revisión con el autor | 0 (pendiente) |
| Tiempo medido por los lectores | Pendiente (se lee con el módulo completo) |
| Dificultades de los lectores | Pendiente |

### 10. Quién es quién hoy

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.181 palabras, 7,9 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí: el panorama de proveedores |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Los tres (generar fichas: chatbot o modelo abierto, consultora con datos en Europa, perseguir la comparativa de la semana) |
| Dudas de metadatos | `prerrequisitos`: en la revisión del conjunto (tarea 7.3) se añadió la 05, porque compara precios por *token*. La fecha de corte, que explica la 08, se glosa de pasada para no depender de ella |
| Fugas de volatilidad | No aplica: es `volatil` a propósito. Comprobado en diciembre de 2026: Meta sustituyó Llama por Muse y Le Chat se llama Vibe. Para que dure más, nombra familias de modelos y no números de versión, y enseña dónde consultar la versión actual |
| ¿Pedía movimiento o interacción? | No |
| Términos nuevos del glosario | 0 |
| Rondas de revisión con el autor | 0 (pendiente) |
| Tiempo medido por los lectores | Pendiente (se lee con el módulo completo) |
| Dificultades de los lectores | Pendiente |

### 11. Impacto en el trabajo

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.036 palabras, 6,9 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí: la IA cambia tareas, no empleos completos |
| Secciones forzadas | Ninguna. "Cuándo sí / cuándo no" se usa para decidir qué tareas delegar |
| Ejemplos que cupieron | Los tres (quien dirige partidas, atención al cliente, la fontanera) |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna: no da cifras de estudios concretos, solo sus conclusiones generales |
| ¿Pedía movimiento o interacción? | No |
| Términos nuevos del glosario | 0 |
| Rondas de revisión con el autor | 0 (pendiente) |
| Tiempo medido por los lectores | Pendiente (se lee con el módulo completo) |
| Dificultades de los lectores | Pendiente |

**Solapes detectados.** Con el [Módulo 6 de la Parte I](../../../curso/01-usar-la-ia/06-uso-responsable/README.md): la pérdida de práctica por delegar siempre, que la lección solo menciona y enlaza. Con el módulo de ética aplicada y cumplimiento de la Parte VII, cuyo temario incluye el "impacto social y laboral": la lección se queda en el nivel de usuario (tareas, automatizar o ayudar, habilidades) y enlaza la Parte VII para el análisis en una organización. Al desarrollar ese módulo, conviene no repetir la introducción.

### 12. Impacto en la sociedad

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.278 palabras, 8,5 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto? | Sí: un mapa descriptivo de efectos sociales, con un enlace por tema |
| Secciones forzadas | Ninguna. Se ha omitido "Cuándo sí / cuándo no" |
| Ejemplos que cupieron | Los tres (*El Bestiario* como respuesta a la propiedad intelectual, el ayuntamiento con chatbot, lo que la IA amplifica frente a lo que crea) |
| Dudas de metadatos | `prerrequisitos`: en la revisión del conjunto (tarea 7.3) se añadió la 09, porque usa los modelos abiertos y pequeños sin volver a explicarlos |
| Fugas de volatilidad | Leve: el Reglamento europeo de IA se aplica de forma progresiva; si cambia el calendario, la lección no da fechas concretas salvo 2024 |
| ¿Pedía movimiento o interacción? | No |
| Términos nuevos del glosario | 2 (*deepfake*, sesgo) |
| Rondas de revisión con el autor | 0 (pendiente) |
| Tiempo medido por los lectores | Pendiente (se lee con el módulo completo) |
| Dificultades de los lectores | Pendiente |

**Excepción.** El apartado "Energía y recursos" no enlaza a ningún módulo, porque el tema no está en el temario. El autor decidió dejarlo sin enlace y anotarlo en "Para el siguiente change".

### 13. Repaso: Qué es la IA hoy

| Métrica | Valor |
| --- | --- |
| Palabras y minutos de lectura | 1.316 palabras, 8,8 minutos |
| Minutos de actividad (solo prácticas) | Unos 30 minutos (13 preguntas y el reto final, estimación) |
| ¿Un solo concepto? | No aplica: repasa el módulo |
| Secciones forzadas | Ninguna |
| Ejemplos que cupieron | Reto final con el proyecto conductor y recuadro "En tu empresa, esto es..." |
| Dudas de metadatos | Ninguna |
| Fugas de volatilidad | Ninguna |
| ¿Pedía movimiento o interacción? | No |
| Términos nuevos del glosario | 0 |
| Rondas de revisión con el autor | 0 (pendiente) |
| Tiempo medido por los lectores | Pendiente (se lee con el módulo completo) |
| Dificultades de los lectores | Pendiente |

## Formularios recibidos

### 01. Tres chatbots, una pregunta

#### Lección 01, Autor

- **Tiempo de lectura (minutos):** 8 minutos
- **Tiempo de actividad (minutos, solo prácticas):** 18 minutos
- **Dónde me perdí:** En el epígrafe "explicación", croe que habría que explicar que se pregunta a los chatbots por el "basilisco de el bestiario" porque no me parece buena idea que no quede explícito, por ejemplo, poniendo: "Si preguntas por un integrante del bestiario, como el basilisco".
- **Términos que no entendí:** En el epígrafe de "Pruébalo", creo que habría que añadir un enlace a una lección o artículo de "Cómo funciona un chatbot". Quizá habría que preparar una lección previa (o escribo un artículo en el blog) sobre "Qué son los chatbots" donde se explique qué son, que opciones y empresas hay, cómo funcionan , como usarlo desde el navegador (alta, uso) y alguna característica como proyectos, artefactos o tareas programadas.
- **Qué me sobró o se me hizo largo:** Creo que en esta lección es pronto para poner en el ejercicio la sección de "Si trabajas con tu propio mundo...", o quizá es buena idea indicar que si en futuras lecciones se trabaja con su propia versión del bestiario, tendrá que adaptar las preguntas.

#### Lección 01, Lector E

- **Tiempo de lectura (minutos):** 8 minutos
- **Tiempo de actividad (minutos, solo prácticas):** 22 minutos
- **Dónde me perdí:** No sabe en qué consiste el Bestiario, no sabe si ya existe o no existe o es algo aleatorio.
- **Términos que no entendí:** Ha entendido todos los términos
- **Qué me sobró o se me hizo largo:** Nada

#### Lección 01, Lector A

- **Tiempo de lectura (minutos):** 10 minutos
- **Tiempo de actividad (minutos, solo prácticas):** 30 minutos
- **Dónde me perdí:** Ha entendido todo
- **Términos que no entendí:** Dice que no entendió qué es el "canon"
- **Qué me sobró o se me hizo largo:** No se le ha hecho largo

### 02. De los sistemas simbólicos a la IA generativa

#### Lección 02, Autor

- **Tiempo de lectura (minutos):** 12 minutos
- **Tiempo de actividad (minutos, solo prácticas):** 0 minutos
- **Dónde me perdí:** Nada
- **Términos que no entendí:** Nada
- **Qué me sobró o se me hizo largo:** Nada
- **Aspectos que se pueden mejorar:** En el epígrafe "Primera etapa: las reglas (años 50 a 80)", habría que añadir un enlace sobre la máquina de Turing, aunque sea a un sito externo, para ampliar conocimientos. Se pueden poner como ejemplos de sistemas expertos la página de Akinator o una aventura gráfica de las que se estilaban en los años 80. En el epígrafe "Tercera etapa: el aprendizaje profundo (2012)", estaría genial añadir el nombre o los autores y un enlace, aunque sea a un sitio externo, que permita ampliar la información de la red que ganó el concurso de reconocimiento de imágenes.

#### Lección 02, Lector E

- **Tiempo de lectura (minutos):** 8 minutos
- **Tiempo de actividad (minutos, solo prácticas):** 0 minutos
- **Dónde me perdí:** Lo ha entendido todo
- **Términos que no entendí:** Ha entendido todos los términos
- **Qué me sobró o se me hizo largo:** No indica ninguno

### 04. Predecir la siguiente palabra

#### Lección 04, Autor

- **Tiempo de lectura (minutos):** 9 minutos
- **Tiempo de actividad (minutos, solo prácticas):** 2 minutos
- **Dónde me perdí:** ¿Cómo se pueden probar los ejemplos de "En el mundo real" o "Contraejemplo: cuando no hay respuesta"? ¿Cómo se puede hacer para que un chatbot o un modelo autocomplete una frase?
- **Términos que no entendí:** Nunca he visto el término "modelo de lenguaje grande" en español. Creo que dentro del epígrafe "Las dos consecuencias que más importan" habría que añadir una reflexión que indique que actualmente los chatbots fallan menos por datos inventados o alucinaciones porque han evolucionado a ser agentes con guardarrailes.
- **Qué me sobró o se me hizo largo:** Nada

#### Lección 04, Lector E

- **Tiempo de lectura (minutos):** 6 minutos
- **Tiempo de actividad (minutos, solo prácticas):** 2 minutos
- **Dónde me perdí:** Lo ha entendido todo
- **Términos que no entendí:** Ha entendido todos los términos
- **Qué me sobró o se me hizo largo:** No indica ninguno

## Revisión temprana (lecciones 01, 02 y 04)

Lectores: el autor, el Lector E (no técnico) en las tres lecciones y el Lector A (técnico júnior)
solo en la 01.

### Reglas activadas

| Regla | Señal | Decisión |
| --- | --- | --- |
| Tiempo medido distinto de la estimación | Los 7 tiempos de lectura superan la estimación a 200 ppm: entre un 11 % y un 85 % cada uno, y entre un 38 % y un 54 % la media de cada lección. Velocidad real media: unas 140 ppm (unas 155 sin el autor, que lee revisando) | La velocidad de referencia baja a **150 ppm** de forma provisional, hasta la revisión final. El rango de 5 a 15 minutos pasa a ser de 750 a 2.250 palabras (diseño, decisiones 2 y 3, y guía de estilo) |
| Fuga de volatilidad | Nombres de *chatbots* concretos en la lección 01, de tipo `estable` | Se crea la lección 00, "Si nunca has usado un chatbot...", de tipo `herramienta` y `volatil`, con los *chatbots* y las empresas. La lección 01 la enlaza y deja de nombrar productos (diseño, decisión 11) |

No se activan las demás reglas: ninguna lección supera el máximo ni mezcla dos ideas, ninguna
sección queda forzada en la mitad de las lecciones de un tipo, las dudas de metadatos no se repiten
y ningún término aparece como "no entendido" en dos lecciones.

### Otras decisiones

| Origen | Decisión | Dónde se aplica |
| --- | --- | --- |
| Los tres lectores de la 01 no entienden qué es *El Bestiario* ni el canon | Nuevo apartado "Qué es *El Bestiario*" al principio de la explicación, que dice que es un mundo inventado para el curso, qué es el canon y que se pregunta por el basilisco | Lección 01 |
| El autor ve prematuro el aviso "Si trabajas con tu propio mundo..." en el Módulo 1 | El aviso empieza en el Módulo 3 de la Parte I, donde el alumno aprende a ampliar el canon. Antes no se usa | Delta de `estilo-editorial`, propuesta, diseño (decisión 9), guía de estilo, canon y lección 01 |
| Tiempo de actividad medido en la 01: 23 minutos de media | La lección indica "entre 20 y 30 minutos" | Lección 01 |
| El autor pide enlaces y ejemplos cercanos en la 02 | Enlaces en el texto a la prueba de Turing, ELIZA, Akinator, las aventuras conversacionales, Zork, Aventuras AD y AlexNet, con sus autores; ELIZA se añade a la línea temporal | Lección 02 |
| El autor no sabe cómo probar los ejemplos de la 04 | Segundo paso en "Pruébalo": pedir a un *chatbot* que complete las frases de los ejemplos | Lección 04 |
| "Modelo de lenguaje grande" no le suena al autor | Se usa LLM, con su forma inglesa y una glosa, y se indica que en castellano no hay una traducción asentada | Lección 04 y glosario |
| El autor echa en falta que los *chatbots* actuales se equivocan menos | Párrafo que lo atribuye a la búsqueda en internet o en documentos y al entrenamiento para admitir dudas, y remite a "Alucinaciones". No se atribuye a los *guardrails*, que filtran contenido dañino pero no evitan las invenciones | Lección 04 |

### Pendiente para la revisión final

- Confirmar la velocidad de 150 ppm con la lectura del módulo completo.
- El piloto se cierra con los Lectores A y E, porque el autor no encuentra más lectores con tiempo. Ambos leerán el módulo completo. Si más adelante aparecen otros lectores, sus comentarios se incorporarán fuera del piloto.
- Confirmar que el número `00` encaja en la publicación y en los itinerarios.

## Revisión final del módulo

### Cobertura

<!-- Cada tema de la spec tiene lección, cada lección contribuye al objetivo del módulo y el repaso
tiene al menos una pregunta por lección. -->

### Distribución de tamaños

### Solapes con el Módulo 6, la Parte V y la Parte VII

### Esfuerzo total

### Velocidad de lectura

<!-- Comparación de la estimación de 200 palabras por minuto con el tiempo medido por los lectores. -->

### Reglas activadas y decisiones

- **Enlaces al glosario** (tarea 7.2). Ninguna norma pedía enlazar el glosario desde las lecciones.
  El autor decidió enlazar la primera aparición de cada término en el módulo, en orden de lectura, y
  añadir al `README.md` del módulo una sección "Términos clave" con una lista breve. Se enlazan los 31
  términos, cada uno a la sección de su letra, porque el glosario no tiene anclas por término. La
  primera aparición se ha buscado en el cuerpo de las lecciones, sin contar los títulos ni "Qué vas a
  aprender", y con el sentido del glosario: "herramienta" se enlaza en la 05 y no en la 00, donde
  significa el tipo de lección. Queda anotado en la guía de estilo.

### Formato definitivo de los diagramas

<!-- Experiencia de producir y publicar los dibujos de las lecciones 03 y 06, y decisión final. -->

**Experiencia de producción** (anotada al terminar los dibujos, antes de la decisión final):

| Dibujo | Tiempo | Observaciones |
| --- | --- | --- |
| `03-tipos-de-ia.excalidraw.svg` | 16 minutos | El autor lo dibujó directamente a partir de la ficha del diseño, sin el borrador en JSON. Colores según las convenciones. No incluye las fechas de popularización, que sí están en la tabla de la lección |
| `06-ventana-de-contexto.excalidraw.svg` | 30 minutos | Dibujado también sin borrador. Se exportó primero con fondo blanco y se corrigió tras la revisión: el fondo transparente es fácil de olvidar al exportar |

- El autor se siente **muy cómodo trabajando con Excalidraw**. Lo ha usado desde VS Code, con la extensión de Excalidraw.
- El borrador en JSON que preveía el diseño no hizo falta: con la ficha del dibujo bastó.
- Aspectos que el autor revisará en la página publicada antes de cambiarlos: textos sin forma con relleno (la guía pide texto dentro de formas rellenas para el modo oscuro), la premisa larga en Excalifont en lugar de una tipografía más legible y el rótulo "ventana: N tokens" sin cifras.
- Junto a cada `.excalidraw.svg` hay un `.excalidraw` con la misma escena. El autor decidió conservar los ficheros fuente en el proyecto y en el control de versiones, al contrario de lo que suponía el diseño. Queda anotado en la guía de estilo.

## Para el siguiente change

<!-- Estimaciones para los Módulos 2 a 6, solapes encontrados y temas aplazados. El change del
Módulo 2 parte de esta sección. -->

- **Consumo de energía sin módulo en el temario.** La lección 12 describe el consumo de energía y
  agua de la IA, pero ningún módulo del curso lo desarrolla, así que esa parte queda sin enlace,
  aunque el escenario "Límite del impacto en la sociedad" pide enlazar cada fenómeno. El autor
  decidió dejarlo así y proponer, en un change posterior, añadir la sostenibilidad al temario de un
  módulo de la Parte VII, por ejemplo rendimiento y coste o ética aplicada y cumplimiento. Cuando
  exista, hay que enlazarlo desde la lección 12.

- **Solape con el Módulo 2.** La lección 00 presenta los *chatbots* y menciona por encima proyectos,
  espacios de edición, memoria, voz y tareas programadas. El Módulo 2 debe desarrollar esas funciones
  sin repetir la introducción, y enlazar la lección 00 para lo básico.
