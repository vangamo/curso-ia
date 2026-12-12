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

### Formato definitivo de los diagramas

<!-- Experiencia de producir y publicar los dibujos de las lecciones 03 y 06, y decisión final. -->

## Para el siguiente change

<!-- Estimaciones para los Módulos 2 a 6, solapes encontrados y temas aplazados. El change del
Módulo 2 parte de esta sección. -->

- **Solape con el Módulo 2.** La lección 00 presenta los *chatbots* y menciona por encima proyectos,
  espacios de edición, memoria, voz y tareas programadas. El Módulo 2 debe desarrollar esas funciones
  sin repetir la introducción, y enlazar la lección 00 para lo básico.
