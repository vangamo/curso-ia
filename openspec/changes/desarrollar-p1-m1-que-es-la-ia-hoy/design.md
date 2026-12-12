# Diseño: desarrollar el Módulo 1 de la Parte I, "Qué es la IA hoy"

## Contexto

La motivación está en `proposal.md`, en la sección "Por qué". El punto de partida es este:

- Existen la estructura de carpetas, las plantillas de lección y de repaso, la guía de estilo y un glosario vacío, pero ninguna lección. El `README.md` del módulo dice que sus lecciones "se definirán al desarrollar la parte".
- El curso se publicará con Astro, que admite Markdown, MDX y *plugins* para interpretar otros tipos de contenido. Las colecciones de contenido de Astro pueden validar el *frontmatter* con un esquema, lo que en el futuro resuelve la validación automática de metadatos que dejó abierta el change anterior.
- *El Bestiario* solo existe como descripción, y la práctica inicial del módulo necesita ya su premisa.

## Objetivos / Fuera de alcance

**Objetivos:**
- Redactar las 14 lecciones del módulo y crear el canon mínimo de *El Bestiario*, de forma que cumplan las specs modificadas por este change.
- Medir el piloto con datos comparables para que la revisión final decida con criterios fijados de antemano, y no por impresiones.
- Fijar los formatos visuales del curso con un caso real antes de que los usen los demás módulos.

**Fuera de alcance:**
- Construir el sitio en Astro, sus *plugins* o el esquema de validación del *frontmatter*. Este change produce contenido compatible, no la plataforma.
- Componentes MDX interactivos. El piloto solo mide si alguna lección los pediría.
- Capturas de pantalla de productos: el Módulo 1 no las usa, y su política se decide en el change del Módulo 2.

## Decisiones

### 1. Un change por módulo con revisión al final
Cada módulo se desglosa, se redacta y se revisa en su propio change. La revisión de este piloto se hace sobre fichas de medición y reglas de decisión fijadas antes de escribir (decisiones 2 y 3). Lo que se convierte en regla se incorpora a las specs transversales y a la guía en este mismo change, y se aplica también a las lecciones del módulo. Al archivar, el change del Módulo 2 parte ya de las reglas ajustadas.

- *Alternativa descartada:* desglosar toda la Parte I en un change. Obligaría a escribir unas 58 lecciones antes de validar la plantilla, con riesgo de rehacerlas.
- *Alternativa descartada:* solo el mapa de lecciones, sin redactar. No probaría ni el tamaño ni la plantilla, que es el objetivo del piloto.

### 2. Ficha de medición por lección
Al terminar cada lección se rellena una ficha en `piloto.md`, dentro de la carpeta de este change:

| Métrica | Cómo se obtiene |
| --- | --- |
| Palabras y minutos de lectura | Recuento sin *frontmatter* ni comentarios, a 150 palabras por minuto |
| Minutos de actividad (solo prácticas) | Estimación al hacer la actividad, aparte del tiempo de lectura |
| ¿Un solo concepto? | Sí, o qué segunda idea apareció |
| Secciones forzadas | Las que se rellenaron por cumplir la plantilla |
| Ejemplos que cupieron | Proyecto conductor, mundo real, contraejemplo |
| Dudas de metadatos | Qué campo y por qué |
| Fugas de volatilidad | Nombres o cifras que caducan dentro de una lección `estable` |
| ¿Pedía movimiento o interacción? | Sí o no, y por qué |
| Términos nuevos del glosario | Recuento |
| Rondas de revisión con el autor | Recuento |
| Tiempo medido por los lectores | Media de los tiempos de lectura y de actividad que anotan los lectores (decisión 4) |
| Dificultades de los lectores | Puntos donde se perdieron y términos que no entendieron (decisión 4) |

Con 150 palabras por minuto, el límite de 5 a 15 minutos de lectura equivale a entre 750 y 2.250 palabras. El tiempo de actividad de las prácticas no cuenta en ese límite, pero se mide para decidir si las lecciones deben mostrar ambos tiempos. La estimación inicial era de 200 palabras por minuto. La revisión temprana la comparó con el tiempo medido por los lectores, que leyeron a unas 140 palabras por minuto, y la bajó a 150 de forma provisional. La revisión final la confirma o la vuelve a corregir.

A nivel de módulo, la revisión comprueba además la cobertura (cada tema de la spec tiene lección, cada lección contribuye al objetivo y el repaso tiene al menos una pregunta por lección), la distribución de tamaños, los solapes con el Módulo 6, la Parte V y la Parte VII, y el esfuerzo total, para estimar los Módulos 2 a 6.

### 3. Reglas de decisión fijadas de antemano

| Señal | Decisión en la revisión |
| --- | --- |
| Más de 2.250 palabras o dos ideas principales | Dividir la lección |
| Menos de 750 palabras | Fusionar la lección o revisar el mínimo de 5 minutos |
| Sección forzada en la mitad o más de las lecciones de un tipo | Hacerla opcional para ese tipo en la plantilla |
| Fuga de volatilidad | Mover el contenido a la lección de herramienta |
| La misma duda de metadatos repetida | Aclarar la regla en la guía de estilo |
| Un término aparece como "no entendido" en dos o más lecciones | Explicarlo antes o en otro lugar del módulo |
| El tiempo medido por los lectores difiere claramente de la estimación | Corregir la velocidad de lectura de referencia |

Hay una revisión temprana tras las lecciones 01, 02 y 04, que representan tres formas distintas (práctica, relato histórico y concepto central). Si sus fichas activan alguna regla, se ajusta la plantilla antes de seguir.

La revisión final termina con una sección "Para el siguiente change" en `piloto.md`, con las estimaciones, los solapes encontrados y los temas aplazados. La propuesta del change del Módulo 2 parte de esa sección. Un registro acumulado en `editorial/` solo se creará si, tras varios módulos, las estimaciones resultan útiles para planificar.

### 4. Lectura con lectores reales
El autor y varias personas sin perfil técnico leen las lecciones, anotan cuánto tiempo les ha llevado y señalan sus dificultades. Esta lectura sustituye a la lectura simulada por una IA, que como mucho sirve de complemento.

- **Formulario común**, en `piloto.md`, para que las respuestas sean comparables: lección, lector, tiempo de lectura, tiempo de actividad, dónde se perdió, términos que no entendió y qué le sobró o se le hizo largo.
- **Anonimato.** En `piloto.md` los lectores se identifican como "Lector A, B, C..." con su perfil (técnico o no técnico), sin nombres, porque el fichero queda en el repositorio y en el archivo del change.
- **Momentos de lectura.** Las lecciones 01, 02 y 04 se entregan a los lectores en la revisión temprana, y el módulo completo antes de la revisión final. Así las dificultades de las primeras lecciones corrigen las siguientes.

- *Alternativa descartada:* solo la lectura del autor y de una IA. El autor ya conoce los conceptos y no percibe los saltos que sufre quien los lee por primera vez, y la IA es una señal débil.

### 5. Prerrequisitos conceptuales
El campo `prerrequisitos` recoge las lecciones que explican los conceptos que hay que conocer antes de leer una lección, no las que simplemente la preceden (spec `estructura-curso`, requisito "Identificador estable de lección"). Así los itinerarios derivados de los metadatos pueden saltarse lecciones sin romper la comprensión. En este módulo, por ejemplo, "La ventana de contexto" depende de "Tokens: cómo lee un LLM", pero "Tipos de IA" no depende de "De los sistemas simbólicos a la IA generativa".

- *Alternativa descartada:* usar como prerrequisito la lección anterior. Convertiría cada módulo en una cadena obligatoria y anularía los itinerarios.

### 6. Cada formato visual para lo suyo
Este reparto empezó siendo **provisional** y se confirmó en la revisión final (tarea 8.5), a partir de la experiencia de producir los dibujos de este módulo. La revisión cambió el tipo de fichero de las ilustraciones: el fuente `.excalidraw` se guarda en el control de versiones y la lección enlaza un `.svg` exportado sin la escena.

Los requisitos están en la spec `estructura-curso`, requisito "Imágenes y diagramas". El reparto es este:

| Recurso | Formato | En este módulo |
| --- | --- | --- |
| Estructura y flujo | Mermaid, con estilo "dibujado a mano" donde el tipo de diagrama lo admita | No se usa; se estrena en el Módulo 4 |
| Ilustración conceptual | Excalidraw: fuente `.excalidraw` e imagen `.svg` exportada sin la escena | Lecciones 03 y 06 |
| Datos y gráficas | Generadas desde código | No se usa; Partes II a IV |
| Tabla o texto | Markdown | Lecciones 02, 04 y 05 |
| Interacción | Componente MDX | Solo si el piloto lo pide |

Mermaid es mantenible y se edita como texto, pero no sirve para metáforas espaciales como círculos anidados o una ventana que se desliza; Excalidraw cubre ese hueco. Al principio se eligió el formato `.excalidraw.svg` con la escena incluida, para no guardar un fichero fuente aparte. Pero el autor dibuja con la extensión de Excalidraw para VS Code, que guarda el fuente `.excalidraw`, y decidió conservarlo en el control de versiones. Con el fuente guardado, la escena dentro del SVG sobraba, así que el SVG se exporta sin ella y pesa menos. Astro lo muestra como cualquier imagen.

- *Alternativa descartada:* solo Mermaid. No cubre las ilustraciones conceptuales de las Partes I, II y IV.
- *Alternativa descartada:* PNG. No escala sin perder calidad y no se puede editar sin el fuente.
- *Alternativa descartada:* `.excalidraw.svg` con la escena incluida y sin fuente aparte. Era la opción inicial. Se descartó en la revisión final porque el autor trabaja con el fuente `.excalidraw`, y mantener la escena en los dos ficheros la duplica.
- *Alternativa descartada:* animaciones. Su coste de producción y mantenimiento no se justifica en la Parte I: las secuencias de viñetas y las herramientas interactivas externas, como las de tokenización, cubren la necesidad. El piloto mide si alguna lección la pediría.

**Reparto del trabajo.** Claude prepara un boceto y una ficha de cada dibujo y, cuando el texto de la lección está cerrado, un borrador en JSON importable. El autor lo dibuja o lo pule en Excalidraw y lo exporta.

### 7. Convenciones de los dibujos de Excalidraw

- **Colores por función**, con la paleta por defecto de Excalidraw: violeta para el concepto principal, azul para la entrada o el usuario, verde para la salida o el modelo, naranja para *El Bestiario* y gris para lo descartado o lo que queda fuera.
- **Todo el texto dentro de formas con relleno.** El relleno pastel se lee igual sobre fondo claro y oscuro, mientras que un texto suelto sobre fondo transparente desaparece en modo oscuro.
- **Tipografía.** Excalifont para títulos y una tipografía legible para las frases largas. Poco grado de trazo a mano en las formas.
- **Exportación.** Fondo transparente y sin incluir la escena, como `img/LL-slug.svg` dentro de la carpeta del módulo, junto a su fuente `img/LL-slug.excalidraw`.
- Las fechas y los ejemplos de un dibujo coinciden con el texto de la lección. Si la lección cambia, el dibujo también.

### 8. Fichas de los dibujos del módulo

**Lección 03, "Tipos de IA"** (`img/03-tipos-de-ia.svg`). Cinco elipses anidadas, de fuera a dentro:

| Nivel | Descripción | Ejemplo | Se populariza |
| --- | --- | --- | --- |
| Inteligencia artificial | Máquinas que hacen tareas que asociamos a la inteligencia | Reglas, sistemas expertos, ajedrez | Años 50 |
| Aprendizaje automático (ML) | Aprende patrones a partir de datos | Filtro de *spam*, recomendaciones | Años 90 |
| Aprendizaje profundo (DL) | Redes neuronales de muchas capas | Reconocer caras, transcribir voz | 2012 |
| IA generativa | Crea contenido nuevo | Imágenes, música, texto | 2022 |
| LLM | Modelos de lenguaje: los chatbots | Describe un basilisco | — |

Las elipses van en un degradado de violeta, de claro (fuera) a intenso (dentro); el LLM, en naranja. Las fechas indican cuándo se populariza cada nivel y deben coincidir con la lección 02. La lección aclara que situar la IA generativa dentro del aprendizaje profundo es una simplificación habitual.

Texto alternativo: "Cinco elipses anidadas. De fuera a dentro: inteligencia artificial, aprendizaje automático, aprendizaje profundo, IA generativa y LLM. Cada nivel es un tipo más específico del anterior."

**Lección 06, "La ventana de contexto"** (`img/06-ventana-de-contexto.svg`). Tres viñetas en una sola escena, una debajo de otra:

1. "La conversación cabe en la ventana": premisa, pregunta 1 y respuesta 1 dentro del marco.
2. "La ventana se llena": se añaden la pregunta 2 y la respuesta 2.
3. "Entra un mensaje nuevo y el más antiguo queda fuera": entra la pregunta 3 y la premisa, en gris, queda fuera del marco con la nota "fuera: el modelo ya no la ve".

Cada mensaje es un rectángulo redondeado: la premisa en naranja, las preguntas en azul y las respuestas en verde. La ventana es un rectángulo sin relleno, con trazo grueso y discontinuo, que no se mueve: lo que se desplaza son los mensajes. Bajo cada viñeta, la marca "ventana: N tokens". La premisa es la misma de la segunda ronda del gancho, lo que conecta el dibujo con lo que el alumno puede haber visto y con la lección 07. La lección aclara que las ventanas actuales son mucho mayores y que algunas aplicaciones resumen los mensajes antiguos en lugar de descartarlos.

Texto alternativo: "Tres pasos de una conversación sobre El Bestiario. Una ventana fija muestra los mensajes que el modelo puede leer. Al crecer la conversación, el mensaje más antiguo, la premisa del mundo, queda fuera de la ventana y el modelo deja de verla."

Candidato a dibujo si el piloto lo pide: en la lección 04, la frase "El basilisco petrifica con su..." con barras de probabilidad para las siguientes palabras posibles. Por defecto se resuelve con una tabla.

### 9. Pautas del canon de *El Bestiario*
Las reglas de licencia y de respeto cultural están en la spec `estilo-editorial`. Las decisiones de diseño del canon son estas:

- **Regiones por tradición.** Cada región del mundo se inspira en una tradición mitológica o folclórica (por ejemplo, grecorromana, nórdica, celta, folclore ibérico, eslava, japonesa o mesopotámica). Da coherencia al mundo y convierte la región en una variable categórica útil para los datos de las Partes III y IV.
- **Atributos propios.** El curso define los atributos de las criaturas (tipo, tamaño, región, hábitat, nivel de desafío y rasgos). Este change no los fija: el formato de ficha es del Módulo 3 y los datos se generan en la Parte III.
- **Fuentes.** Textos antiguos y fuentes abiertas como Wikidata (CC0).
- **Material del canon en este change.** `proyectos/el-bestiario/README.md` con una premisa corta, pensada para pegarla en un chatbot; una descripción ampliada; y una sección breve para ampliar el canon o crear un mundo propio con IA, que remite a los Módulos 3 y 4 para hacerlo con más técnica.
- **Nombre del mundo.** Lo propone Claude, comprobando que no coincide con obras o marcas conocidas, y lo aprueba el autor.
- **Aviso en prácticas ligadas al canon.** Recuadro con el mismo formato que "En tu empresa, esto es...", dentro de "Pruébalo": "**Si trabajas con tu propio mundo...** Esta práctica usa criaturas y datos concretos del canon. Tendrás que adaptarla a tu versión." Solo se usa cuando la práctica depende de contenido concreto del canon (nombres, fichas o datos), y a partir del Módulo 3 de la Parte I, donde el alumno aprende a ampliar el canon; antes no tiene sentido, porque nadie trabaja todavía con un mundo propio. Las prácticas abiertas no lo llevan.

- *Alternativa descartada:* una sola mitología. Da un mundo más homogéneo, pero menos criaturas y menos volumen de datos para las Partes III y IV.

### 10. Formato de las lecciones
Las lecciones son `.md` y solo pasan a `.mdx` cuando necesitan un componente interactivo (spec `estructura-curso`, requisito "Nomenclatura de carpetas y ficheros"). Así casi todo el curso sigue siendo Markdown portable, y MDX queda disponible donde aporte.

### 11. Lección 00 de introducción a los chatbots
La revisión temprana mostró que la práctica inicial da por hecho que el alumno sabe usar un chatbot, y que nombrar chatbots concretos dentro de una lección `estable` es una fuga de volatilidad. Se añade una lección previa, "Si nunca has usado un chatbot...", de tipo `herramienta` y `volatil`: qué es un chatbot, qué opciones hay en Estados Unidos, Europa y China, cómo funciona desde el punto de vista del usuario, cómo empezar a usarlo y qué resultados se le pueden pedir. Lleva el número 00 porque es una introducción que puede saltarse quien ya usa chatbots, y así no cambian la numeración, los identificadores ni las referencias de las demás lecciones. "Quién es quién hoy" mantiene el panorama detallado, y las funciones avanzadas de los chatbots (proyectos, memoria, tareas programadas) se desarrollan en el Módulo 2.

- *Alternativa descartada:* renumerar el módulo del 01 al 14. Obligaría a cambiar los identificadores, los nombres de los dibujos y las fichas y formularios ya recogidos en el piloto.
- *Alternativa descartada:* dejar la introducción a un artículo externo. El alumno sin experiencia no podría hacer la primera práctica con el material del curso.

## Riesgos / Compromisos

- [En la ronda 1 del gancho, los chatbots pueden responder sin inventar nada, por ejemplo hablando del *Bestiario* de Cortázar o de los bestiarios medievales] → La lección prevé los tres tipos de respuesta (admite que no lo sabe, se va a otra obra o inventa) y cada uno remite a la lección que lo explica.
- [Las lecciones 09 y 10 dependen de un panorama de modelos que cambia cada pocos meses] → Separación entre concepto y herramienta; solo la 10 es `volatil`, y su fecha `revisado` permite priorizar su actualización.
- [Un piloto de un solo módulo puede no ser representativo de los demás] → Las reglas se ajustan en cada revisión de módulo, no solo en esta.
- [Pocos lectores reales dan una muestra pequeña y variable. El piloto se cierra con dos lectores, uno no técnico y uno técnico júnior, además del autor] → Se usan para detectar dificultades repetidas y desviaciones claras de tiempo, no como medida precisa; las reglas solo se activan con señales que se repiten.
- [Los dibujos y el texto pueden desincronizarse] → El borrador en JSON se genera cuando el texto de la lección está cerrado, y las fechas y los ejemplos se comprueban en la revisión.
- [Sacar el SRD deja sin estadísticas de partida a las prácticas de datos de las Partes III y IV] → Los atributos son propios del curso y los datos se generarán en la Parte III; se decide en el change correspondiente.

## Plan de migración

1. Crear el canon mínimo en `proyectos/el-bestiario/`.
2. Retirar las menciones al SRD del `README.md` raíz, de los `README.md` de las Partes I a IV y de la guía de estilo, y añadir a la guía el formato del aviso para prácticas ligadas al canon, las convenciones de imágenes y la regla de prerrequisitos conceptuales, que también se refleja en el comentario del campo `prerrequisitos` de la plantilla de lección.
3. Redactar las lecciones 01, 02 y 04, con sus fichas, entregarlas a los lectores y hacer la revisión temprana.
4. Redactar el resto de lecciones, el repaso y los dibujos, y actualizar el `README.md` del módulo y el glosario.
5. Lectura del módulo completo por los lectores y revisión final del piloto: aplicar las reglas de decisión, incorporar las reglas nuevas a las specs y a la guía, aplicarlas a las lecciones y escribir "Para el siguiente change", y decidir el tipo de fichero definitivo de los diagramas, actualizando en consecuencia el requisito "Imágenes y diagramas" de la delta de `estructura-curso` y la guía de estilo antes de archivar.
6. Archivar el change.

No hay contenido previo que migrar más allá de las menciones al SRD.
