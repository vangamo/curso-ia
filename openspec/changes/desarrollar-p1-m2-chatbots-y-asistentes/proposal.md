# Propuesta: desarrollar el Módulo 2 de la Parte I, "Chatbots y asistentes"

## Por qué

El Módulo 1 dejó al alumno con un modelo mental de qué es un LLM y le prometió, en la lección 00, que
en el Módulo 2 vería con calma las funciones de los *chatbots*. Es también el primer módulo dominado
por productos que cambian cada pocos meses, así que tiene que poner a prueba la separación entre
concepto y herramienta, la política de capturas y la de servicios de pago, que el piloto del Módulo 1
dejó aplazadas para este change.

## Qué cambia

- El módulo "Chatbots y asistentes" pasa a tener **23 lecciones en un orden fijo**, del 01 al 23.
  Cada una de las diez funciones tiene **dos lecciones**: una de concepto (`teoria`, `estable`), que
  explica para qué sirve y cuándo usarla sin nombrar productos, y otra de herramienta
  (`herramienta`, `volatil`), que muestra cómo se usa hoy en varios *chatbots*. Las cierran una
  lección de síntesis para elegir el asistente y la función, la práctica del módulo y el repaso.
- Se añaden dos temas a la spec del módulo: los **espacios de edición** junto a la conversación
  (artefactos o lienzos) y las **tareas programadas**, que la lección 00 del Módulo 1 ya anuncia.
  Las tareas programadas se tratan desde el usuario y enlazan el Módulo 5 para la automatización.
- La práctica del módulo configura un asistente en dos pasos: primero uno para *El Bestiario*, con
  los documentos del canon e instrucciones propias, y después el equivalente para el trabajo del
  alumno.
- **Esquemas de pantalla en lugar de capturas.** Las lecciones no usan capturas de pantalla de los
  productos. Las lecciones `herramienta` y `volatil` pueden incluir un esquema de la interfaz,
  dibujado con Excalidraw, con la fecha en que se tomó como referencia y texto alternativo. Se
  revisa con la fecha `revisado` de la lección.
- **Servicios de pago en las prácticas.** Una práctica puede exigir un plan de pago solo si lo avisa
  al principio y ofrece una alternativa, aunque sea más limitada, con un plan gratuito.
- **Prácticas sin código.** Una práctica que no necesita programas no usa `codigo/`, y el `README.md`
  del módulo lo indica en su sección "Código". Se aplica también al Módulo 1.
- Se incorporan los **formularios pendientes del Módulo 1** cuando lleguen: se completan sus fichas,
  se confirma la velocidad de lectura de 150 palabras por minuto, se evalúan las dos reglas de
  decisión que dependen de los lectores y se aplican al Módulo 1 las reglas nuevas que salgan.
- Se mide el módulo con el mismo método del piloto: una ficha por lección, lectores reales, una
  revisión temprana y una final, y una sección "Para el siguiente change".

## Capacidades

### Nuevas capacidades

Ninguna.

### Capacidades modificadas

- `parte-1-usar-la-ia`: el requisito "Módulo Chatbots y asistentes" pasa a nivel de lección, con la
  lista ordenada, los pares de concepto y herramienta, los dos temas nuevos y la práctica en dos
  pasos.
- `estructura-curso`: el requisito "Imágenes y diagramas" añade los esquemas de pantalla y prohíbe
  las capturas de productos; el requisito "Código de prácticas en carpeta paralela" añade el caso de
  la práctica sin código.
- `estilo-editorial`: nuevo requisito "Servicios de pago en las prácticas".

## Impacto

- `curso/01-usar-la-ia/02-chatbots-y-asistentes/`: las 23 lecciones, el `README.md` del módulo con
  su lista y sus términos clave, e `img/` con los esquemas de pantalla y, si hacen falta, las
  ilustraciones conceptuales.
- `curso/01-usar-la-ia/01-que-es-la-ia-hoy/`: el `README.md`, por la regla de prácticas sin código,
  y las lecciones afectadas por las reglas que salgan de los formularios pendientes.
- `curso/glosario.md`: los términos nuevos del módulo.
- `piloto.md`, en la carpeta de este change: las fichas de medición, los formularios de los lectores
  de los dos módulos, las revisiones y la sección "Para el siguiente change".
- `editorial/guia-de-estilo.md` y las plantillas: los esquemas de pantalla, los servicios de pago,
  las prácticas sin código y los ajustes que salgan de las revisiones.

**Fuera de alcance:**

- Los Módulos 3 a 6 de la Parte I, cada uno en su propio change.
- El formato de la ficha de criatura (Módulo 3).
- Las tareas programadas como automatización completa, con disparadores y varios pasos (Módulo 5).
- La privacidad de los datos que se suben a un asistente, más allá de un aviso y un enlace (Módulo 6).
- Cómo funcionan por dentro la búsqueda, el análisis de archivos o la generación de imágenes, como
  RAG o los modelos de difusión (Partes V y VI).
