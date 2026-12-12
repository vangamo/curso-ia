# Piloto del Módulo 3 de la Parte I: medición y revisión

Este fichero recoge los datos del piloto ligero del Módulo 3 (decisión 4 de `design.md`): una ficha
por lección, las notas de las fichas de criatura, los formularios de los lectores, la revisión final
y la sección "Para el siguiente change". No hay revisión temprana: el módulo se redacta completo y se
revisa al final.

## Cómo se usa

1. Al terminar de redactar una lección, copia la [plantilla de ficha](#plantilla-de-ficha) en
   [Fichas por lección](#fichas-por-lección) y rellena todo salvo los campos de los lectores.
2. Cuando un lector termine una lección, copia el [formulario](#formulario-del-lector) en
   [Formularios recibidos](#formularios-recibidos). Las tareas de entrega y recogida están en
   `manual-tasks.md`, en la raíz del repositorio.
3. En la revisión final, pasa a cada ficha la media de los tiempos y las dificultades, aplica las
   [reglas de decisión](#reglas-de-decisión) y anota lo decidido.

## Lectores

Los lectores se identifican con una letra y su perfil, **nunca con su nombre**.

| Lector   | Perfil                                                                 | Lee el módulo completo |
| -------- | ---------------------------------------------------------------------- | ---------------------- |
| Autor    | Técnico                                                                | Sí                     |
| Lector E | No técnico: maneja ofimática y ha usado _chatbots_ de forma esporádica | Sí                     |
| Lector A | Técnico júnior: poca experiencia con IA, agentes y programación        | Sí                     |

## Plantilla de ficha

Recuento de palabras sin _frontmatter_ ni comentarios. Minutos de lectura = palabras / 150.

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
| Solapes con otros módulos             | Ninguno / módulo y cómo se resuelve             |
| Términos nuevos del glosario          |                                                 |
| Rondas de revisión con el autor       |                                                 |
| Tiempo medido por los lectores        | Lectura: media / Actividad: media               |
| Dificultades de los lectores          |                                                 |
```

## Reglas de decisión

| Señal                                                                 | Decisión en la revisión                              |
| --------------------------------------------------------------------- | ---------------------------------------------------- |
| Más de 2.250 palabras o dos ideas principales                         | Dividir la lección                                   |
| Menos de 750 palabras                                                 | Fusionar la lección o revisar el mínimo de 5 minutos |
| Sección forzada en la mitad o más de las lecciones de un tipo         | Hacerla opcional para ese tipo en la plantilla       |
| Fuga de volatilidad                                                   | Mover el contenido a una lección de herramienta      |
| La misma duda de metadatos repetida                                   | Aclarar la regla en la guía de estilo                |
| Un término aparece como "no entendido" en dos o más lecciones         | Explicarlo antes o en otro lugar del módulo          |
| El tiempo medido por los lectores difiere claramente de la estimación | Corregir la velocidad de lectura de referencia       |
| Un campo de la ficha de criatura no encaja en varias criaturas        | Revisar sus valores admitidos en la plantilla        |

## Formulario del lector

```markdown
#### Lección LL, Lector X

- **Tiempo de lectura (minutos):**
- **Tiempo de actividad (minutos, solo prácticas o "Pruébalo"):**
- **Dónde me perdí:**
- **Términos que no entendí:**
- **Qué me sobró o se me hizo largo:**
```

## Fichas por lección

Recuento sin *frontmatter*, sin bloques de código y sin las URL de los enlaces. Términos nuevos del
glosario en el módulo: 8.

### 01. Anatomía de un buen prompt

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1140 palabras, 7.6 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M2 01-02-03 (instrucciones): se enlaza al explicar que el *prompt* incluye lo guardado |
| Términos nuevos del glosario          | *prompt*, rol; contexto (ya existía) se enlaza en su primera aparición del módulo |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 02. Rol y tarea

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1125 palabras, 7.5 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | No: rol y tarea son dos piezas, juntas por decisión del diseño |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M2 01-02-03: se enlaza para el rol estable en las instrucciones |
| Términos nuevos del glosario          | Ninguno (rol se enlaza en la 01) |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 03. Contexto

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1039 palabras, 6.9 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Prerrequisito 01-01-06: la lección amplía la ventana de contexto sin volver a explicarla |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M1 01-01-06 y M2 01-02-01 y 01-02-03: enlazados, no repetidos |
| Términos nuevos del glosario          | delimitador |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 04. Ejemplos

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 977 palabras, 6.5 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | Ninguno |
| Términos nuevos del glosario          | *few-shot* |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 05. Formato de salida

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 982 palabras, 6.5 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | Parte V, Módulo 4 (salidas estructuradas): se enlaza sin explicar |
| Términos nuevos del glosario          | formato de salida |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 06. Iterar sobre las respuestas

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1113 palabras, 7.4 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Casi: la cadena de pensamiento es una segunda técnica, breve, que el diseño situó aquí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | 01-01-09 no es prerrequisito: los modelos de razonamiento se glosan en una frase |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No (el ciclo va en Mermaid) |
| Solapes con otros módulos             | M1 01-01-09: enlazado |
| Términos nuevos del glosario          | cadena de pensamiento |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 07. Errores comunes

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1112 palabras, 7.4 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí (una lista de errores bajo un mismo concepto) |
| Secciones forzadas                    | "Cuándo sí / cuándo no" algo forzada: la lección no presenta una técnica |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M1 01-01-07 (alucinaciones): enlazado |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 08. Tu biblioteca de prompts

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1022 palabras, 6.8 minutos |
| Minutos de actividad (solo prácticas) | No aplica |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | Los tres |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna: los asistentes guardados se citan sin nombre de producto y se enlaza la lección de herramienta del M2 |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M2 01-02-01, 01-02-03 y 01-02-04; Parte V, Módulo 4 |
| Términos nuevos del glosario          | plantilla de *prompt*, biblioteca de *prompts* |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 09. Crea tu biblioteca de prompts

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1145 palabras, 7.6 minutos |
| Minutos de actividad (solo prácticas) | 45 a 60 (estimado) |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | "Ejemplos" solo con el del mundo real, como la práctica del M2 |
| Ejemplos que cupieron                 | Mundo real (el proyecto conductor es la propia práctica) |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | M2 01-02-22 (guardián del canon): se cita en la plantilla de la biblioteca de la 08 |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

### 10. Repaso: Prompting de usuario

| Métrica                               | Valor |
| ------------------------------------- | ----- |
| Palabras y minutos de lectura         | 1253 palabras, 8.4 minutos |
| Minutos de actividad (solo prácticas) | 20 a 30 (estimado, con el reto) |
| ¿Un solo concepto?                    | Sí |
| Secciones forzadas                    | Ninguna |
| Ejemplos que cupieron                 | No aplica |
| Dudas de metadatos                    | Ninguna |
| Fugas de volatilidad                  | Ninguna |
| ¿Pedía movimiento o interacción?      | No |
| Solapes con otros módulos             | Ninguno |
| Términos nuevos del glosario          | Ninguno |
| Rondas de revisión con el autor       | Pendiente |
| Tiempo medido por los lectores        | Pendiente |
| Dificultades de los lectores          | Pendiente |

## Fichas de criatura

Redactadas el 12 de diciembre de 2026: 22 fichas, una por criatura del canon, más la plantilla
`_plantilla.md`. Las descripciones parten de la tabla "Cómo es" del canon. Solo se han añadido
episodios conocidos de las fuentes que la ficha ya cita (Heracles y la hidra, Fineo y las harpías,
Belerofonte y la quimera, Grettir y Glámr, el *Cantar de Heike* y el nue, Anzû y la Tablilla de los
Destinos).

### Valores de la plantilla

Los valores cerrados se fijaron a partir de las 22 criaturas, así que ninguno se añadió después.
Hubo que crear `aracnido` para el tsuchigumo y `embaucador` para el each-uisge, el leshy y las
rusalkas, que engañan o atraen a sus víctimas sin ser simplemente hostiles.

### Nivel de desafío: fórmula y ajuste

| Criatura | Fórmula | Ajuste | Nivel | Motivo del ajuste |
| --- | --- | --- | --- | --- |
| Hidra | 15 | +1 | 16 | Matarla exige quemar las heridas; la fórmula no refleja la regeneración |
| Basilisco | 9 | +2 | 11 | Mata con solo mirar, a pesar de su tamaño |
| Troles | 9 | -1 | 8 | Su debilidad ante el sol los hace fáciles de evitar |
| Bean sídhe | 8 | -2 | 6 | Anuncia la muerte, pero no la causa |
| Cuélebre | 12 | +1 | 13 | Guarda tesoros: se le enfrenta en su propia cueva |
| Rusalkas | 8 | +1 | 9 | Atraen a sus víctimas, que se acercan sin defenderse |
| Lamassu | 12 | -1 | 11 | Es un guardián: solo es peligroso para quien fuerza la puerta |

El resto de criaturas tiene el nivel de la fórmula, entre 6 y 15.

### Dudas de fuente

En todos los casos se eligió el valor más prudente. Conviene revisarlos con el autor:

- **Basilisco, `habitat: [desierto]`.** Plinio lo sitúa en la Cirenaica, una región desértica, pero
  la región del canon, las Islas Áureas, no tiene desiertos. Se respeta la fuente. Si el autor
  prefiere ser coherente con la región, la alternativa es añadir desiertos a la descripción de las
  Islas Áureas.
- **Habitats no explícitos en el canon:** lindworm (`bosque`), bean sídhe (`hogar`, por su vínculo
  con las familias), púca (`llanura`), cuélebre (`cueva` y `rio-lago`, por las fuentes que guarda),
  ojáncanu (`montana` y `bosque`), zmey (`montana` y `cueva`), lamassu y mušḫuššu (`ciudad`, por estar
  en las puertas).
- **Comportamientos deducidos:** draugr, troles, cuélebre y kappa como `territorial`; nue como
  `hostil`, porque en el *Cantar de Heike* enferma al emperador.
- **Lamassu sin `vuelo`.** Tiene alas, pero las fuentes no lo muestran volando, así que el rasgo no
  se incluye.
- **Lindworm sin rasgos.** El canon solo lo describe; el veneno que le atribuyen algunas versiones
  modernas no está en una fuente concreta del canon.

## Formularios recibidos

<!-- Formularios de los lectores, agrupados por lección. -->

## Revisión final del módulo

### Cobertura

### Distribución de tamaños

### Solapes con los Módulos 2, 4 y 6 y la Parte V

### Esfuerzo total

### Velocidad de lectura

### Reglas activadas y decisiones

## Para el siguiente change

**Borrador, sin formularios de los lectores.** Se completará en la revisión final.

### Estimaciones

- **Real del Módulo 3:** 10 lecciones, frente a las 8 o 9 estimadas en el piloto del Módulo 2. La
  diferencia viene de dar una lección a cada pieza del *prompt*. Todas quedaron entre 977 y 1.253
  palabras, en la parte baja del intervalo: ninguna regla de tamaño se activa.
- **Módulos 4 a 6:** se mantienen las estimaciones del piloto del Módulo 2 (Módulo 4, de 12 a 16
  lecciones; Módulo 5, de 8 a 10; Módulo 6, de 7 a 8). El Módulo 4 vuelve a tener productos y
  necesitará pares de concepto y herramienta, como el Módulo 2.

### Solapes

- **Módulo 4 (agentes desde el usuario):** la biblioteca de *prompts* (01-03-08) y la ampliación del
  canon (01-03-09) son el punto de partida de la "biblia" del mundo que escribe un agente. El Módulo 4
  debe enlazarlas y partir de la plantilla de ficha, sin volver a explicarlas.
- **Parte V, Módulo 4 (*prompt engineering* programático):** las lecciones 05 y 08 lo enlazan para
  las salidas estructuradas, las versiones y la evaluación. Ese módulo puede partir de las cinco piezas
  y del ciclo de mejora de este módulo.
- **Partes III y IV:** las 22 fichas del canon y la fórmula del nivel de desafío son los datos de
  partida. La Parte III tiene que convertir las fichas en una tabla y ampliarlas con fuentes abiertas
  con la misma plantilla; la Parte IV, predecir `nivel_desafio` a partir de los demás campos.

### Temas aplazados

- El *prompt engineering* programático: API, plantillas en código, salidas estructuradas garantizadas
  y evaluación automática (Parte V).
- Las técnicas ligadas a un producto, como los asistentes guardados: siguen en el Módulo 2.
- El conjunto de datos completo de *El Bestiario* (Parte III).
- Las tareas pendientes del change del Módulo 2, que siguen en ese change y en `manual-tasks.md`.

### Pendiente de decidir con el autor

- Las dudas de fuente de las fichas, en [Fichas de criatura](#fichas-de-criatura), sobre todo el
  hábitat del basilisco.
- Los atributos de juego y los ajustes del nivel de desafío.
