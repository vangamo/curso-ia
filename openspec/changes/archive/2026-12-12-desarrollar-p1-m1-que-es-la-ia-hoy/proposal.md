# Propuesta: desarrollar el Módulo 1 de la Parte I, "Qué es la IA hoy"

## Por qué

La estructura del curso está fijada, pero todavía no existe ninguna lección, así que la plantilla, la extensión orientativa y las reglas editoriales no se han probado con contenido real. El Módulo 1 de la Parte I es el primer contacto del alumno con el curso y sirve de piloto: se desglosa en lecciones, se redacta entero y se revisa antes de desarrollar el resto de módulos, cada uno en su propio change. Además, su práctica inicial necesita que exista ya el mundo canónico de *El Bestiario*, que hasta ahora solo estaba descrito.

## Qué cambia

- El módulo "Qué es la IA hoy" pasa a tener **14 lecciones en un orden fijo**, numeradas del 00 al 13. La lección 00, "Si nunca has usado un chatbot...", es una introducción de herramienta para quien nunca ha usado uno. Hay además dos temas nuevos respecto a la spec actual: "Qué puede y qué no puede hacer un LLM", que cierra la práctica inicial, y "Familias de modelos", separada de la lección de herramienta "Quién es quién hoy". El impacto de la IA se divide en dos lecciones, trabajo y sociedad, y la de sociedad se limita a describir, sin profundizar en implicaciones filosóficas ni sociológicas.
- La práctica inicial del módulo se hace **en dos rondas**: la misma pregunta sobre *El Bestiario* a varios chatbots, primero sin contexto y después con la premisa del canon.
- Se crea la carpeta raíz **`proyectos/`** para los materiales comunes de los proyectos conductores, empezando por `proyectos/el-bestiario/` con el mundo canónico mínimo e indicaciones para ampliarlo o crear un mundo propio con IA.
- **BREAKING** *El Bestiario* pasa a basarse exclusivamente en **varias mitologías de dominio público**, y el SRD de rol sale del curso, con su atribución y sus restricciones de marca.
- Todas las prácticas funcionan con el canon. Si el alumno amplía el canon o lo sustituye por su propio mundo, es responsable de adaptar las prácticas. Las prácticas muy ligadas al canon incluyen un aviso breve a partir del Módulo 3 de la Parte I, donde el alumno aprende a ampliar el canon; las abiertas, ninguno.
- Se fijan **de forma provisional los formatos visuales** del curso: imágenes en `img/` con texto alternativo, Mermaid para los diagramas de estructura y flujo, Excalidraw (`.excalidraw.svg`) para las ilustraciones conceptuales, y lecciones en `.md` salvo que necesiten un componente interactivo (`.mdx`). El tipo de fichero definitivo se decide en la revisión final de este change, a partir de lo aprendido con los dibujos del módulo.
- Los **prerrequisitos** de una lección pasan a ser las lecciones que explican los conceptos que hay que conocer antes de leerla, no las que simplemente la preceden.
- El change termina con una **revisión del piloto** (alcance, objetivos, tamaño real de las lecciones y adecuación de la plantilla), basada en fichas de medición por lección y en la lectura de personas sin perfil técnico, que anotan su tiempo y sus dificultades. Lo que se convierta en regla se incorpora a las specs transversales y a la guía de estilo en este mismo change, y se aplica también a las lecciones del módulo, para que el siguiente change parta de las reglas ya ajustadas.

## Capacidades

### Nuevas capacidades

Ninguna.

### Capacidades modificadas

- `parte-1-usar-la-ia`: el requisito "Módulo Qué es la IA hoy" pasa a nivel de lección, con la lista ordenada (incluida la lección 00 de introducción a los chatbots), los temas nuevos, el límite de la lección de impacto en la sociedad y la práctica inicial en dos rondas con su cierre.
- `estructura-curso`: nuevo requisito "Materiales de los proyectos conductores", que define la carpeta `proyectos/` y su relación con `curso/` y `codigo/`; nuevo requisito "Imágenes y diagramas", que fija la carpeta `img/`, el texto alternativo y los formatos editables (Mermaid y Excalidraw); el requisito "Nomenclatura de carpetas y ficheros" admite `.mdx` cuando una lección necesita un componente interactivo; y el requisito "Identificador estable de lección" precisa que los prerrequisitos son las lecciones que explican los conceptos necesarios, no las que simplemente preceden.
- `estilo-editorial`: el requisito "Proyectos conductores" incorpora el canon mínimo, la regla de compatibilidad de las prácticas y el aviso; el requisito "Licencia limpia de los materiales" elimina el SRD y añade las reglas sobre versiones modernas de los mitos y criaturas de franquicias.

## Impacto

- `curso/01-usar-la-ia/01-que-es-la-ia-hoy/`: las 14 lecciones, el `README.md` del módulo con su lista y `img/` con los dibujos de las lecciones 03 y 06.
- `piloto.md`, en la carpeta de este change: las fichas de medición, los formularios de los lectores y la sección "Para el siguiente change".
- `proyectos/el-bestiario/README.md`: nuevo, con la premisa corta, la descripción ampliada y la guía para ampliar el canon o crear un mundo propio.
- `curso/glosario.md`: primeros términos del curso.
- `README.md` raíz: la sección de licencias y atribución y la descripción de *El Bestiario* dejan de mencionar el SRD.
- `README.md` de las Partes I a IV: la descripción del proyecto conductor deja de mencionar el SRD.
- `editorial/guia-de-estilo.md` y las plantillas: la guía, sin la sección del SRD y con el formato del aviso para prácticas ligadas al canon, las convenciones de imágenes y la regla de prerrequisitos; la plantilla de lección, con el criterio conceptual en el comentario del campo `prerrequisitos`; y ambas, con los ajustes que salgan de la revisión del piloto.

**Fuera de alcance**, para los changes de los módulos siguientes:

- Los Módulos 2 a 6 de la Parte I, cada uno en su propio change.
- Si alguna práctica puede exigir una suscripción de pago o debe tener siempre una alternativa gratuita (Módulos 2, 4 y 5).
- Cómo combinar lecciones de concepto y de proveedor sin multiplicarlas (Módulo 2).
- El formato de la ficha de criatura y su relación con los datos de las Partes III y IV (Módulo 3).
- La posible división del Módulo 2 por tamaño.
- La política de capturas de pantalla de productos (Módulo 2).
