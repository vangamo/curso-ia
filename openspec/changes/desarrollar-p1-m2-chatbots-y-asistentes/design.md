# Diseño: desarrollar el Módulo 2 de la Parte I, "Chatbots y asistentes"

## Contexto

La motivación está en `proposal.md`, en la sección "Por qué". El punto de partida es este:

- El Módulo 1 está redactado y archivado con su piloto (`openspec/changes/archive/2026-12-12-desarrollar-p1-m1-que-es-la-ia-hoy/piloto.md`). Sus reglas ya están en las specs principales y en la guía de estilo: velocidad de referencia de 150 palabras por minuto (provisional), prerrequisitos conceptuales con la regla de la glosa breve, enlaces al glosario en la primera aparición de cada término en el módulo, sección "Términos clave" en el `README.md` del módulo y dibujos de Excalidraw con su fuente `.excalidraw` y un `.svg` sin escena.
- Quedan pendientes de ese piloto los formularios de los Lectores A y E sobre el módulo completo, y la ronda de revisión del autor de las lecciones 03 y 05 a 13.
- La lección 00 del Módulo 1 menciona por encima proyectos, espacios de edición, memoria, voz y tareas programadas, y remite al Módulo 2 para verlos con calma.
- El canon de *El Bestiario* es un único `proyectos/el-bestiario/README.md` de unas 1.500 palabras, con la premisa corta, siete regiones y sus criaturas.
- La carpeta `codigo/01-usar-la-ia/02-chatbots-y-asistentes/` existe solo con un `.gitkeep`.
- Los productos cambian deprisa. En diciembre de 2026, por ejemplo, Le Chat ya se llama Vibe y Meta sustituyó Llama por Muse. Cada dato de producto hay que comprobarlo al redactar.

## Objetivos / Fuera de alcance

**Objetivos:**
- Redactar las 23 lecciones del módulo con pares de concepto y herramienta que aguanten los cambios de los productos: las lecciones de concepto no caducan y las de herramienta se pueden revisar por separado.
- Probar los esquemas de pantalla y la política de servicios de pago antes de que los usen los Módulos 4 y 5.
- Cerrar el piloto del Módulo 1 con sus formularios pendientes, si llegan durante este change.

**Fuera de alcance:**
- Una lección por producto. Las lecciones de herramienta comparan varios *chatbots* en cada función; no hay lecciones dedicadas a un solo producto.
- Instrucciones paso a paso de cada menú. Las lecciones de herramienta dicen dónde está la función y qué se puede hacer con ella, y enlazan la ayuda oficial para el detalle.

## Decisiones

### 1. Un par de lecciones por función
Cada una de las diez funciones tiene una lección de concepto (impar, `teoria`, `estable`) y una de herramienta (par, `herramienta`, `volatil`). Lo decidió el autor y aplica el requisito "Separación entre concepto y herramienta" de `estructura-curso`.

- **Lección de concepto:** qué problema resuelve la función, cómo funciona vista desde fuera, cuándo usarla y cuándo no, y ejemplos. No nombra productos. Puede llevar ilustraciones conceptuales.
- **Lección de herramienta:** la función en al menos dos *chatbots*, con al menos uno que no sea de Estados Unidos cuando la función exista fuera de allí. Tiene una tabla comparativa con estas columnas: *chatbot*, nombre de la función, dónde está, plan gratuito o de pago y límites principales. Además: un esquema de pantalla como máximo, un "Pruébalo" corto y enlaces a la ayuda oficial de cada producto. Su único prerrequisito obligatorio es la lección de concepto.

- *Alternativa descartada:* una lección de concepto por función y una sola lección de herramienta con la tabla de todas las funciones. Daba 13 lecciones y menos revisión, pero el autor prefirió que cada función tuviera su parte práctica junto al concepto.
- *Alternativa descartada:* solo lecciones de herramienta. Habría que revisar el módulo entero cada vez que cambian los productos.

### 2. Orden por bloques
Las lecciones se agrupan en bloques, que el `README.md` del módulo muestra como subtítulos de la lista:

| Bloque | Lecciones | Funciones |
| --- | --- | --- |
| Organizar y personalizar | 01 a 06 | Proyectos, instrucciones personalizadas, memoria |
| Buscar e investigar | 07 a 12 | Búsqueda web, análisis de archivos, investigación profunda |
| Crear | 13 a 18 | Espacios de edición, generación de imágenes, voz e imagen |
| Delegar | 19 y 20 | Tareas programadas |
| Cierre | 21 a 23 | Elegir el asistente y la función, práctica, repaso |

El módulo es uno solo, porque la spec no limita las lecciones por módulo y dividirlo obligaría a renumerar la Parte I.

### 3. Práctica al final, en dos pasos
A diferencia del Módulo 1, la práctica no es un gancho inicial: configurar un asistente necesita proyectos, instrucciones y archivos (lecciones 01, 03 y 09), y esas son sus `prerrequisitos`. El `README.md` del módulo dice que puede hacerse en cuanto se terminan esas lecciones.

1. **Guardián del canon.** El alumno crea un proyecto para *El Bestiario*, le sube el canon de `proyectos/el-bestiario/README.md` como documento y le da instrucciones para responder solo con el canon y admitir lo que no está. Lo comprueba con preguntas de la práctica del Módulo 1, y así ve que el asistente ya no inventa.
2. **Tu propio asistente.** Repite la configuración para una tarea de su trabajo o de su vida, guiado por el recuadro "En tu empresa, esto es...".

Si una función de la práctica es de pago en todos los *chatbots* gratuitos que se comparan, "Pruébalo" ofrece la alternativa que pide la delta de `estilo-editorial`: instrucciones personalizadas y el documento adjunto al empezar cada conversación. El aviso "Si trabajas con tu propio mundo..." no se usa, porque empieza en el Módulo 3. Si la práctica necesita trocear el canon en varios documentos, se añaden en `proyectos/el-bestiario/` y se enlazan; no se copian.

### 4. Esquemas de pantalla con Excalidraw
Los requisitos están en la delta de `estructura-curso`, requisito "Imágenes y diagramas".

- **Qué muestra.** Solo la parte de la interfaz que importa, con cajas grises para el resto y la función destacada en violeta. Las etiquetas son los textos de los botones y los menús tal como aparecen, sin logotipos ni iconos de la marca.
- **Cuántos.** Como máximo uno por lección de herramienta, del *chatbot* que sirve de ejemplo principal. Los demás *chatbots* se describen en la tabla. Si una función no tiene interfaz propia, como la memoria, el esquema se omite.
- **Pie.** Bajo el esquema, "Esquema de la interfaz de *Producto*, *mes de año*".
- **Ficheros.** Los mismos que una ilustración conceptual: `img/LL-slug.excalidraw` y `img/LL-slug.svg`.
- **Reparto del trabajo.** Claude prepara una ficha de cada esquema, con los elementos, las etiquetas y lo que se destaca, a partir de la interfaz comprobada al redactar. El autor lo dibuja y lo exporta. El piloto mide el tiempo de cada uno.

- *Alternativa descartada:* capturas de pantalla. Caducan con cada cambio visual, muestran marcas de terceros y no se pueden editar.
- *Alternativa descartada:* SVG escrito a mano por Claude. Es texto y no necesita fuente, pero el autor ya trabaja con soltura en Excalidraw y así todas las imágenes del curso comparten estilo.

### 5. Servicios de pago
La regla está en la delta de `estilo-editorial`, requisito "Servicios de pago en las prácticas". En este módulo se aplica así: la tabla de cada lección de herramienta tiene una columna de plan, y los "Pruébalo" de funciones que solo son de pago se marcan como opcionales. Al redactar se comprueba en qué planes está cada función, y la fecha queda en `revisado`.

### 6. Prácticas sin código
Ni el Módulo 1 ni el Módulo 2 tienen programas. La sección "Código" de sus `README.md` dirá "Este módulo no tiene código: sus prácticas se hacen en el propio *chatbot*" en lugar de enlazar una carpeta vacía. Las carpetas de `codigo/` con `.gitkeep` se mantienen, porque forman parte de la estructura replicada; la plantilla no cambia. Resuelve la duda de metadatos de la ficha 01 del piloto anterior.

### 7. Medición con el método del piloto
Se repite el método del Módulo 1 (decisiones 2 a 4 de su diseño), con su ficha, sus reglas de decisión y su formulario, en un `piloto.md` dentro de este change. Hay dos cambios:

- **Más métricas en la ficha.** Se añaden dos filas: "Datos de producto comprobados", con la fecha y la fuente, y "Tiempo del esquema de pantalla".
- **Revisión temprana tras las lecciones 01 a 04.** Son los dos primeros pares y el primer esquema de pantalla: lo nuevo que hay que validar. Si una lección de herramienta queda por debajo de 750 palabras, la regla de fusión se evalúa allí, antes de redactar las demás.

Leen los Lectores A y E. Los formularios del Módulo 1 que lleguen se copian en una sección propia de este `piloto.md`, porque el change anterior está archivado y no se edita.

### 8. Términos del glosario previstos
Proyecto, instrucciones personalizadas, búsqueda web, investigación profunda, espacio de edición, artefacto, generación de imágenes, tarea programada y modo de voz, entre otros. "Memoria" ya existe: la lección 05 la enlaza en su primera aparición y amplía su definición solo si se queda corta, sin contradecirla.

## Riesgos / Compromisos

- [Las lecciones de herramienta pueden quedarse por debajo de 750 palabras] → Se mide en la revisión temprana con las lecciones 02 y 04. Si se repite, se decide allí entre fusionarlas o revisar el mínimo para las lecciones de herramienta.
- [Los productos cambian mientras se redacta el módulo] → Cada lección de herramienta comprueba sus datos en el momento de redactarla y anota la fecha en `revisado` y en la ficha. La revisión final vuelve a comprobar las lecciones redactadas hace más de un mes.
- [Diez esquemas de pantalla son mucho trabajo de dibujo para el autor] → Como máximo uno por lección, y ninguno donde no hay interfaz propia. Si la revisión temprana muestra que un esquema no aporta frente a la tabla, se reducen.
- [Las funciones de pago dejan sin práctica a quien no paga] → La regla de la alternativa gratuita y los "Pruébalo" opcionales.
- [Solapes con el Módulo 4, en investigación profunda y tareas programadas, que son agentes; con el Módulo 5, en las tareas programadas; y con el Módulo 6, en la privacidad de lo que se sube] → Las lecciones explican la función desde el usuario y enlazan esos módulos, sin adelantar su contenido. La ficha anota los solapes.
- [Los formularios del Módulo 1 pueden no llegar] → No bloquean nada. Si no llegan antes de la revisión final, la tarea pasa al change siguiente y queda anotada en "Para el siguiente change".

## Plan de migración

1. Crear `piloto.md` con la ficha ampliada y aplicar la regla de prácticas sin código a los `README.md` de los Módulos 1 y 2.
2. Redactar las lecciones 01 a 04 y la ficha del primer esquema de pantalla, entregarlas a los lectores y hacer la revisión temprana.
3. Redactar el resto de lecciones, la práctica, el repaso y las fichas de los esquemas, y actualizar el `README.md` del módulo y el glosario.
4. Incorporar los formularios del Módulo 1 cuando lleguen.
5. Lectura del módulo completo y revisión final: aplicar las reglas de decisión, incorporar las reglas nuevas a las specs, a la guía y a las plantillas, y escribir "Para el siguiente change".
6. Archivar el change.
