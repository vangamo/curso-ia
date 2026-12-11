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
| Lector E | Administrativo | Sí                          |                        |
| Lector A | Junior         | Sí                          |                        |

## Plantilla de ficha

Recuento de palabras sin _frontmatter_ ni comentarios. Minutos de lectura = palabras / 200.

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
| Más de 3.000 palabras o dos ideas principales                         | Dividir la lección                                   |
| Menos de 1.000 palabras                                               | Fusionar la lección o revisar el mínimo de 5 minutos |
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

### 01. Tres chatbots, una pregunta

| Métrica                               | Valor                                                                                                                                                                                   |
| ------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Palabras y minutos de lectura         | 1.220 palabras, 6,1 minutos                                                                                                                                                             |
| Minutos de actividad (solo prácticas) | Unos 20 minutos (estimación: dos rondas con tres chatbots y la tabla de análisis)                                                                                                       |
| ¿Un solo concepto?                    | Sí: comparar respuestas con y sin contexto                                                                                                                                              |
| Secciones forzadas                    | "Ejemplos": en una práctica, las respuestas ilustrativas adelantan lo que el alumno va a descubrir. "Cuándo sí / cuándo no" se ha omitido porque no presenta una técnica                |
| Ejemplos que cupieron                 | Proyecto conductor, mundo real y contraejemplo                                                                                                                                          |
| Dudas de metadatos                    | `tipo: practica` sin código: la carpeta de `codigo/` del módulo no se usa. No está claro si la plantilla debe decir algo para prácticas sin código                                      |
| Fugas de volatilidad                  | Sí: nombres de _chatbots_ concretos en "Pruébalo" ("en el momento de escribir esto"), mitigados con un enlace a la lección 10. Sin nombres, un principiante no sabría por dónde empezar |
| ¿Pedía movimiento o interacción?      | No                                                                                                                                                                                      |
| Términos nuevos del glosario          | 2 (_chatbot_, contexto)                                                                                                                                                                 |
| Rondas de revisión con el autor       | 0 (pendiente)                                                                                                                                                                           |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                                               |
| Dificultades de los lectores          | Pendiente                                                                                                                                                                               |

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
| Palabras y minutos de lectura         | 1.302 palabras, 6,5 minutos                                                                                                                                                                                 |
| Minutos de actividad (solo prácticas) | No aplica                                                                                                                                                                                                   |
| ¿Un solo concepto?                    | Sí: el paso de escribir reglas a aprender de datos. La línea temporal presenta aprendizaje automático, aprendizaje profundo e IA generativa, que la lección 03 ordena como tipos: hay que vigilar el solape |
| Secciones forzadas                    | Ninguna. Se han omitido "Pruébalo" y "Cuándo sí / cuándo no"                                                                                                                                                |
| Ejemplos que cupieron                 | Proyecto conductor (reconocer criaturas en cada etapa), mundo real (traducción automática) y contraejemplo (las reglas siguen siendo útiles)                                                                |
| Dudas de metadatos                    | Ninguna                                                                                                                                                                                                     |
| Fugas de volatilidad                  | Ninguna: ChatGPT aparece como hito histórico de 2022, que no caduca                                                                                                                                         |
| ¿Pedía movimiento o interacción?      | No: la línea temporal se resuelve con una tabla                                                                                                                                                             |
| Términos nuevos del glosario          | 9                                                                                                                                                                                                           |
| Rondas de revisión con el autor       | 0 (pendiente)                                                                                                                                                                                               |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                                                                   |
| Dificultades de los lectores          | Pendiente                                                                                                                                                                                                   |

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
| Palabras y minutos de lectura         | 1.088 palabras, 5,4 minutos (cerca del mínimo)                                                                                                                                                                       |
| Minutos de actividad (solo prácticas) | No aplica (el "Pruébalo" opcional lleva un par de minutos)                                                                                                                                                           |
| ¿Un solo concepto?                    | Sí: generar texto prediciendo la siguiente palabra                                                                                                                                                                   |
| Secciones forzadas                    | Ninguna. Se ha omitido "Cuándo sí / cuándo no"                                                                                                                                                                       |
| Ejemplos que cupieron                 | Proyecto conductor (el basilisco que petrifica frente al canon), mundo real (fórmulas de correo) y contraejemplo (el autor inexistente de _El Bestiario_)                                                            |
| Dudas de metadatos                    | `prerrequisitos`: la lección usa "LLM", que la lección 03 sitúa en la jerarquía de tipos. Se ha optado por definirlo de pasada y dejar `prerrequisitos` vacío                                                        |
| Fugas de volatilidad                  | Ninguna                                                                                                                                                                                                              |
| ¿Pedía movimiento o interacción?      | Quizá: la generación palabra a palabra y las barras de probabilidad se entenderían mejor con un dibujo o una animación (es el dibujo candidato del diseño). Por ahora se resuelve con una tabla y una lista numerada |
| Términos nuevos del glosario          | 3 (entrenamiento, LLM, modelo de lenguaje)                                                                                                                                                                           |
| Rondas de revisión con el autor       | 0 (pendiente)                                                                                                                                                                                                        |
| Tiempo medido por los lectores        | Pendiente                                                                                                                                                                                                            |
| Dificultades de los lectores          | Pendiente                                                                                                                                                                                                            |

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

<!-- Los formularios de los lectores, agrupados por lección. -->

## Revisión temprana (lecciones 01, 02 y 04)

<!-- Reglas activadas, decisiones tomadas y cambios en la plantilla, la guía o las lecciones. -->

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
