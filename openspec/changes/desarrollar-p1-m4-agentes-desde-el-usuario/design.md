# Diseño: desarrollar el Módulo 4 de la Parte I, "Agentes desde el usuario"

## Contexto

La motivación está en `proposal.md`, en la sección "Por qué". El punto de partida es este:

- Los Módulos 1 a 3 están redactados. Los changes de los Módulos 2 y 3 siguen abiertos con tareas del
  autor (esquemas de pantalla y formularios de los lectores), anotadas en `manual-tasks.md`. Este
  change no depende de ellas, pero sí de las reglas que ya están en la guía de estilo: servicios de
  pago, esquemas de pantalla, prácticas sin código y fichas de criatura.
- El borrador de "Para el siguiente change" del piloto del Módulo 3 estima entre 12 y 16 lecciones,
  dice que el módulo necesita pares de concepto y herramienta, como el Módulo 2, y pide partir de la
  biblioteca de *prompts* (01-03-08), de la práctica que amplía el canon (01-03-09) y de la plantilla
  de ficha, sin volver a explicarlas.
- El glosario ya tiene "Agente" y "Herramienta". La lección de herramientas del Módulo 1 (01-01-08),
  la investigación profunda (01-02-11) y las tareas programadas (01-02-19) presentan el agente y
  enlazan este módulo.
- La Parte VI retoma los bucles interno y externo "sin repetirlos" (Módulo 10, Agentes) y trata MCP
  (Módulo 11), los patrones multiagente (Módulo 12) y la seguridad (Módulo 13). Este módulo es la base
  de esa continuidad, y no puede adelantar su contenido técnico.
- El canon de *El Bestiario* tiene 7 regiones y 22 fichas de criatura con datos de `tradicion` y de
  `juego`. Su `README.md` ya anuncia que en el Módulo 4 el alumno usa un agente para escribir la
  guía del mundo.
- Los productos de agentes cambian deprisa. Lo que este diseño cita como ejemplo se comprueba al
  redactar cada lección de herramienta.

## Objetivos / Fuera de alcance

**Objetivos:**
- Redactar las 17 lecciones del módulo, con los bucles interno y externo como eje.
- Fijar la plantilla de la guía del mundo y una práctica con subagentes que pueda hacerse gratis.
- Medir el módulo con el piloto ligero, sin frenar la redacción.

**Fuera de alcance:**
- Construir agentes con código, que es la Parte VI.
- Las automatizaciones con disparadores (Módulo 5) y los riesgos de privacidad y de uso (Módulo 6).
- Una guía del mundo de referencia en el repositorio.

## Decisiones

### 1. Diecisiete lecciones en cuatro bloques

| Lección | Tipo | Contenido |
| --- | --- | --- |
| **Qué es un agente** | | |
| 01 Del chat al agente | `teoria` | Un chat responde una vez; un agente da varios pasos seguidos, cada uno a partir del resultado del anterior. Recoge lo que ya vio el alumno (herramientas, investigación profunda, tareas programadas) y lo enlaza. Un espectro: chat, chat con herramientas, agente |
| 02 El bucle interno: observar, razonar, actuar | `teoria` | El ciclo de cada paso: mira lo que tiene, decide qué herramienta usar, la usa y mira el resultado. Cómo se ve desde fuera (las acciones que muestra el producto). Diagrama en Mermaid |
| 03 El bucle externo: planificar, revisar, repetir | `teoria` | El plan, la revisión del resultado contra el encargo y la decisión de repetir o terminar. Cómo distinguir una acción de una iteración. Diagrama con los dos bucles anidados |
| 04 Autonomía y control | `teoria` | Niveles de autonomía, confirmaciones, permisos y puntos de control. Qué delegar y qué no. Los riesgos de dejar a un agente actuar con tus cuentas, incluida la inyección de *prompt* desde el punto de vista del usuario, con enlaces al Módulo 6 y a la Parte VI, Módulo 13 |
| **Tipos de agente** | | |
| 05 Agentes de navegador | `teoria` | Un agente que lee y maneja páginas web: buscar, rellenar formularios, comparar. Para qué sirve y qué riesgos tiene |
| 06 Los agentes de navegador de hoy | `herramienta` | Productos: navegadores con agente y extensiones con agente |
| 07 Agentes de uso del ordenador | `teoria` | Un agente que ve la pantalla y usa el ratón y el teclado, en tu ordenador o en uno virtual. El "modo agente" de los *chatbots* como caso más común |
| 08 Los agentes de uso del ordenador de hoy | `herramienta` | Productos: modos agente de los *chatbots* y agentes de escritorio |
| 09 Agentes de código | `teoria` | Un agente que escribe, ejecuta y corrige programas para cumplir un encargo, visto por alguien que no programa: pedir una herramienta pequeña y comprobar que funciona |
| 10 Los agentes de código de hoy | `herramienta` | Productos: agentes de código en la web, en el terminal y en el editor, con el foco en los que no exigen programar |
| **Varios agentes y tareas largas** | | |
| 11 Orquestación y subagentes | `teoria` | Un orquestador reparte el encargo en partes, las encarga a subagentes con su propio contexto y reúne los resultados. Cuándo compensa y cuándo no. Diagrama en Mermaid |
| 12 Los subagentes en los agentes de hoy | `herramienta` | Productos que reparten el trabajo en subagentes o en tareas en paralelo |
| 13 Cuando el bucle falla | `teoria` | Señales de un agente atascado (repite acciones, gira sobre el mismo error, se desvía del encargo, da por terminada una tarea que no lo está) y qué hacer en cada caso. Es el objetivo del módulo |
| 14 Tareas largas | `teoria` | Tareas de horas: dividir en etapas, dejar el plan y el estado por escrito, revisar a mitad, retomar después y vigilar el coste y los límites del plan |
| **Cierre** | | |
| 15 Crea la guía de El Bestiario | `practica` | Ver la decisión 3 |
| 16 Sin plan de pago: haz tú de orquestador | `practica` | Opcional. La alternativa gratuita de la práctica: ver la decisión 3 |
| 17 Repaso | `practica` | Con `editorial/plantilla-repaso.md` |

- *Alternativa descartada:* un par de concepto y herramienta también para el "modo agente" general.
  Se solapa con los agentes de navegador y de uso del ordenador, porque los modos agente de los
  *chatbots* son, por dentro, uno de esos dos tipos. Se trata como caso dentro del par 07 y 08.
- *Alternativa descartada:* una lección "Elegir el agente", como la 21 del Módulo 2. El criterio de
  decisión va en cada lección de concepto y en la 04. Con ella el módulo pasaría a 18 lecciones,
  por encima del máximo estimado.

### 2. Pares de concepto y herramienta en las lecciones 05 a 12

Se aplica la decisión 1 del diseño del Módulo 2:

- **Concepto (impar):** qué hace ese tipo de agente, cómo funciona visto desde fuera, cuándo usarlo y
  cuándo no, y sus riesgos. No nombra productos.
- **Herramienta (par):** al menos dos productos de proveedores distintos y, cuando exista, uno que no
  sea de Estados Unidos. Tiene una tabla comparativa con estas columnas: producto, dónde se usa
  (web, navegador, escritorio, terminal), plan gratuito o de pago y límites principales. Además, un
  esquema de pantalla como máximo, un "Pruébalo" corto y enlaces a la ayuda oficial. Su único
  prerrequisito obligatorio es la lección de concepto.

**Productos candidatos**, que se comprueban al redactar con búsqueda web y quedan con la fecha en
`revisado`:

| Par | Candidatos |
| --- | --- |
| 05 y 06, navegador | Navegadores con agente y extensiones de navegador de varios proveedores, incluido al menos uno europeo si sigue disponible |
| 07 y 08, uso del ordenador | Los modos agente de los principales *chatbots*, que trabajan en un ordenador virtual, y algún agente generalista de fuera de Estados Unidos |
| 09 y 10, código | Agentes de código en la web y en el terminal de al menos dos proveedores, y uno de fuera de Estados Unidos si lo hay |
| 11 y 12, subagentes | Productos que lanzan subagentes o tareas en paralelo desde la interfaz, sin programar |

Si un producto obliga a usar el terminal, la lección lo dice, y el "Pruébalo" ofrece la opción que
funciona en la web. Si una función solo es de pago en todos los productos, se aplica la regla de
servicios de pago: la lección lo indica y su "Pruébalo" es opcional.

### 3. Práctica al final: la guía del mundo con subagentes

La práctica va al final, porque necesita los bucles, la autonomía, los subagentes y los fallos. Sus
`prerrequisitos` son las lecciones 02, 03, 04, 11 y 13. Tiene cuatro pasos:

1. **Prepara el encargo.** El alumno reúne el canon (`proyectos/el-bestiario/README.md`), las fichas
   de criatura y la plantilla de la guía, y escribe el encargo con las piezas del Módulo 3. Puede
   partir de un *prompt* de su biblioteca (01-03-08).
2. **Lanza el agente.** Pide al agente que reparta el trabajo en un subagente por región y que reúna
   los capítulos al final. Fija el nivel de autonomía antes de empezar (lección 04).
3. **Observa los bucles.** Mientras trabaja, anota al menos una acción del bucle interno y una
   iteración del bucle externo, y cualquier señal de las de la lección 13. Si aparece una, actúa como
   indica esa lección.
4. **Comprueba con el canon.** Compara la guía con el canon y las fichas: no puede haber criaturas
   nuevas ni datos de `tradicion` cambiados. Corrige con una instrucción más al orquestador, no
   editando a mano.

Después, el recuadro "En tu empresa, esto es...": un manual de bienvenida o la documentación de un
producto, repartidos por áreas entre subagentes. Lleva el aviso "Si trabajas con tu propio mundo...",
porque usa el canon concreto.

**Servicios de pago.** Lo decidió el autor: la práctica se explica con un producto con subagentes,
aunque sea de pago, porque es lo que el alumno usará en su trabajo y lo que el módulo enseña. Mezclar
dentro de la misma práctica un segundo camino, con otros pasos, la haría más difícil de seguir.

- **Práctica principal (15).** Los cuatro pasos de arriba con un agente que tiene subagentes. Si al
  redactar ningún producto los ofrece en un plan gratuito, "Pruébalo" empieza con el aviso de plan de
  pago, que enlaza la lección 16 en lugar de describir la alternativa.
- **Alternativa gratuita (16, opcional).** El alumno abre una conversación por región en un proyecto
  (lección 01-02-01), le pasa el mismo encargo y el capítulo de su región, y reúne los capítulos en
  otra conversación que revisa la coherencia. El alumno hace de orquestador. La lección explica qué
  se pierde (el reparto automático y el trabajo en paralelo) y qué se gana (ver con claridad qué hace
  cada parte del sistema). Tiene los mismos `prerrequisitos` que la 15 y termina con el mismo paso 4
  de comprobación con el canon. Lleva `opcional` en su título y su ficha.
- **Guía de estilo.** La regla de servicios de pago dice que el aviso "describe una alternativa".
  Se añade a la sección "Servicios de pago en las prácticas" de `editorial/guia-de-estilo.md` que,
  cuando la alternativa tiene pasos propios suficientes para una lección, puede ir en una lección
  opcional de práctica que el aviso enlaza.

### 4. Plantilla de la guía del mundo

Un fichero `proyectos/el-bestiario/guia/_plantilla.md`, junto a la plantilla de ficha. Define las
secciones de la guía y lo que va en cada una:

- **Presentación del mundo.** El tono y qué es y qué no es el mundo. Enlaza "Qué no entra en el
  canon".
- **Un capítulo por región**, con dos partes: la **tradición** (el ambiente y la tradición de origen,
  y sus criaturas con un enlace a cada ficha, todo sacado del canon y de las fichas) y el **juego**
  (encuentros, relaciones entre criaturas y ganchos de aventura, marcados como diseño). Es la misma
  separación que la ficha entre `tradicion` y `juego`.
- **Índice de criaturas**, ordenado por región y por nivel de desafío.
- **Fuentes**, que reúne las de las fichas.

La plantilla dice qué secciones puede repartir el orquestador entre subagentes (los capítulos de
región) y cuáles debe escribir él al final (la presentación, el índice y las fuentes). El `README.md`
del canon enlaza la plantilla en el párrafo que anuncia la guía.

- *Alternativa descartada:* una guía completa de referencia en el repositorio. Copiaría el canon,
  contra la regla "Enlaza el canon, no lo copies", y habría que mantenerla con cada cambio de las
  fichas. Para la Parte III bastan las fichas.
- *Alternativa descartada:* añadir la plantilla como requisito de `proyecto-el-bestiario`. Esa
  capacidad la crea el change del Módulo 3, que aún no está archivado, y una delta sobre ella haría
  depender este change del orden de archivo. El requisito va en el escenario "Guía del mundo en la
  práctica" de `parte-1-usar-la-ia`. Si hace falta, se mueve cuando ambos changes estén archivados.

### 5. Diagramas y esquemas

- **Diagramas en Mermaid**, que escribe Claude sin trabajo del autor: el bucle interno (02), los dos
  bucles anidados (03), el orquestador con sus subagentes (11) y, si ayuda, las señales de fallo
  (13).
- **Esquemas de pantalla**, uno como máximo por lección de herramienta (06, 08, 10 y 12), con las
  reglas de la guía de estilo. Claude prepara la ficha de cada esquema en `piloto.md` y el autor lo
  dibuja. Si una función no tiene interfaz propia que importe, no hay esquema.

### 6. Piloto ligero

Lo eligió el autor en el Módulo 3 y se repite:

- **Ficha por lección** en `piloto.md`, con la plantilla del Módulo 2, que sí tiene las filas "Datos
  de producto comprobados" y "Tiempo del esquema de pantalla", porque este módulo vuelve a tener
  lecciones de herramienta.
- **Sin revisión temprana.** Se redacta el módulo completo. Los formularios de los Lectores A y E se
  copian en `piloto.md` cuando lleguen.
- **Revisión final** con las reglas de decisión del Módulo 2.
- **Tareas del autor** en `manual-tasks.md`, con el identificador `01-04-LL`: una por lección y
  lector para entregar y recoger formularios, una por lección para su revisión y una por esquema de
  pantalla.

### 7. Términos del glosario previstos

Bucle interno, bucle externo, orquestador, subagente, agente de navegador, agente de uso del
ordenador, agente de código, inyección de *prompt* y punto de control humano, entre otros. "Agente" y
"Herramienta" ya existen: la lección 01 los enlaza en su primera aparición del módulo y amplía su
definición solo si se queda corta, sin contradecirla. El Módulo 5 usará "punto de control humano": si
lo define este módulo, el Módulo 5 lo enlaza.

### 8. Sin código

Como los Módulos 2 y 3, el módulo no tiene programas. La práctica usa productos, y el agente de
código de las lecciones 09 y 10 escribe programas que el alumno no necesita leer. La sección
"Código" del `README.md` del módulo dice que no tiene código.

## Riesgos / Compromisos

- [Productos que cambian o desaparecen al redactar] → Las lecciones de herramienta son `volatil` y
  llevan la fecha en `revisado`. Los candidatos de la decisión 2 no son un compromiso: se eligen los
  que existan al redactar.
- [Subagentes solo en planes de pago] → La lección opcional 16 cumple la regla de servicios de pago
  sin meter ruido en la práctica principal, y además enseña la orquestación.
- [Adelantar la Parte VI] → Las lecciones 02, 03, 04, 11 y 13 hablan de lo que ve el usuario y
  enlazan la Parte VI. No nombran ReAct, *tool calling* ni MCP salvo para enlazarlos.
- [Agentes que actúan con las cuentas del alumno] → Ningún "Pruébalo" pide iniciar sesión en cuentas
  personales ni pagar. La lección 04 explica los riesgos antes de los tipos de agente.
- [Guías inventadas] → El paso 4 de la práctica compara con el canon y las fichas, y la plantilla
  separa tradición y juego.
- [Piloto sin revisión temprana con lecciones de herramienta] → Las lecciones de herramienta repiten
  la plantilla del Módulo 2, que ya se ha usado en diez pares. Un problema de esquema se corrige en
  los cuatro a la vez en la revisión final.
- [17 lecciones, una más que el máximo estimado] → Si alguna lección baja de 750 palabras, se aplica la regla de
  fusión en la revisión final. La más expuesta es la 14.

## Plan de migración

1. Crear `piloto.md` y la sección del Módulo 4 en `manual-tasks.md`; cambiar la sección "Código" del
   `README.md` del módulo.
2. Crear la plantilla de la guía y enlazarla desde el `README.md` del canon.
3. Redactar las lecciones 01 a 17, con las fichas de los esquemas, el `README.md` del módulo y los
   términos del glosario.
4. Revisión final cuando lleguen los formularios y "Para el siguiente change".
5. Archivar el change, después del change del Módulo 3 si sigue abierto.
