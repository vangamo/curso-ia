# Guía de estilo para redactores

Esta guía resume cómo se escribe el curso. Es la versión práctica de las specs
`estilo-editorial` y `estructura-curso` de OpenSpec: si hay discrepancia, mandan las specs.

Recursos relacionados:

- [Plantilla de lección](plantilla-leccion.md)
- [Plantilla de la lección de repaso](plantilla-repaso.md)
- [Glosario del curso](../curso/glosario.md)

## Lista rápida antes de dar una lección por terminada

- [ ] El *frontmatter* tiene todos los campos y `esencial` vale `pendiente` mientras no se decida.
- [ ] La lección trata un solo concepto y se lee en 5 a 15 minutos.
- [ ] Trata al alumno de tú, en castellano de España.
- [ ] Explica el porqué antes que el cómo.
- [ ] Los términos ingleses van en cursiva y explicados la primera vez.
- [ ] Los términos nuevos están en el glosario, y su primera aparición en el módulo lo enlaza.
- [ ] Las fórmulas van precedidas de la intuición y seguidas de su lectura en palabras.
- [ ] El código usa identificadores en inglés y comentarios en castellano, y el programa completo está en `codigo/`. Si el módulo no tiene código, su `README.md` lo dice en la sección "Código".
- [ ] Si se ilustra un servicio comercial, se mencionan al menos dos alternativas.
- [ ] Hay una sección "Cuándo sí / cuándo no" si se presenta una técnica, arquitectura o herramienta.
- [ ] Tiene las secciones de la plantilla y "Pruébalo" si es de tipo `practica`.
- [ ] Hay varios ejemplos: del proyecto conductor, del mundo real y, si ayuda, un contraejemplo.
- [ ] Las prácticas de proyecto conductor incluyen el recuadro "En tu empresa, esto es...".
- [ ] Desde el Módulo 3 de la Parte I, las prácticas que usan contenido concreto del canon incluyen el aviso "Si trabajas con tu propio mundo...".
- [ ] Las imágenes están en `img/`, llevan texto alternativo y son editables.
- [ ] No hay capturas de pantalla de productos. Si hay un esquema de pantalla, la lección es `herramienta` y `volatil`, tiene uno como máximo y lleva debajo el producto y el mes y año de la interfaz, no posterior a `revisado`.
- [ ] Si una práctica necesita un plan de pago, "Pruébalo" lo avisa al principio y ofrece una alternativa gratuita. Si una función solo existe en planes de pago, la lección lo indica y su "Pruébalo" es opcional.
- [ ] Todo el material externo tiene licencia limpia y su atribución.

## Tratamiento y variante lingüística

Escribe en castellano de España y trata al alumno de tú, con un tono cercano y directo. Las
instrucciones y preguntas van en segunda persona del singular.

- Sí: "Prueba a cambiar la temperatura y fíjate en qué pasa con las respuestas."
- No: "El alumno deberá modificar la temperatura." / "Prueben a cambiar la temperatura."

Prefiere formulaciones que no marquen género ("si ya programas", "quien empieza") a las que sí lo
hacen ("si eres un programador experimentado").

## Registro divulgativo-técnico

Sé riguroso sin ser académico. Antes de explicar cómo funciona una técnica, explica qué problema
resuelve.

- Sí: "Un modelo no puede leer un libro entero de una vez. RAG resuelve esto buscando primero los
  fragmentos relevantes y dándoselos al modelo junto a la pregunta."
- No: "RAG (*Retrieval-Augmented Generation*) es una arquitectura que combina un componente de
  recuperación con un componente generativo."

## Terminología de la industria

Si el término inglés es el habitual en el sector (*prompt*, *embedding*, RAG, *fine-tuning*),
mantenlo en inglés. La primera vez que aparece en cada lección va en cursiva y se explica en
castellano en la misma frase o en la siguiente. No fuerces traducciones que el sector no usa.

Si existe una traducción de uso común ("aprendizaje por refuerzo", "ventana de contexto"), usa la
traducción y pon el término inglés entre paréntesis la primera vez: "aprendizaje por refuerzo
(*reinforcement learning*)".

Las siglas (RAG, LLM, MCP) no van en cursiva.

## Glosario común

Cada término técnico se define una sola vez, de forma coherente, en el
[glosario](../curso/glosario.md). Si tu lección introduce un término que no está, añádelo en la
misma revisión. Si ya está, usa la misma definición y no la contradigas.

- **Enlaces desde las lecciones.** Enlaza al glosario la primera aparición de cada término en el
  módulo, en orden de lectura, y no las siguientes. El enlace apunta a la sección de su letra, por
  ejemplo `../../glosario.md#t` para *token*. Si el término va en negrita o en cursiva, el énfasis
  queda fuera del enlace: `**[ventana de contexto](../../glosario.md#v)**`.
- **Términos clave del módulo.** El `README.md` de cada módulo tiene una sección "Términos clave"
  con una lista breve, no completa, de los términos más importantes del módulo, enlazados al
  glosario.

## Intuición antes que fórmula

Las matemáticas se presentan primero de forma intuitiva. La fórmula aparece solo si aporta, y
siempre va seguida de una lectura en palabras de cada término.

1. Intuición: "Dos vectores se parecen si apuntan en la misma dirección, aunque uno sea más largo."
2. Fórmula: $\cos(\theta) = \frac{a \cdot b}{\|a\|\,\|b\|}$
3. Lectura: "Multiplicamos los vectores término a término y sumamos (el numerador), y dividimos
   entre el producto de sus longitudes para que el tamaño no influya."

## Convenciones de código

El código de ejemplo es Python, con identificadores en inglés y comentarios y explicaciones en
castellano.

```python
def cosine_similarity(a: list[float], b: list[float]) -> float:
    # Producto escalar: cuánto apuntan los dos vectores en la misma dirección
    dot = sum(x * y for x, y in zip(a, b))
    # Normalizamos por las longitudes para que el tamaño no influya
    norm_a = sum(x * x for x in a) ** 0.5
    norm_b = sum(y * y for y in b) ** 0.5
    return dot / (norm_a * norm_b)
```

La lección muestra solo los fragmentos necesarios. El programa completo va en `codigo/`, con la
misma ruta que la lección, y la lección lo enlaza. Consulta [`codigo/README.md`](../codigo/README.md).

**Un solo proyecto para todo el curso.** `codigo/` es un proyecto de uv con un `pyproject.toml`, que
declara la versión de Python y las dependencias de todas las prácticas, y un `uv.lock`, que fija sus
versiones. Una práctica que necesita una dependencia nueva la añade a ese proyecto con `uv add`; si
es muy pesada, como PyTorch, en un grupo opcional. Los programas se ejecutan desde `codigo/` con
`uv run python <ruta>`.

**Programas completos.** Usan anotaciones de tipos en los parámetros y en lo que devuelven de cada
función y no contienen claves ni otros secretos: las claves se leen del entorno o de `codigo/.env`,
que nunca se sube al repositorio.

**Llamadas a un LLM.** Pasan por la capa de proveedores del curso, `codigo/comun/llm.py`, que elige
el proveedor con la variable de entorno `LLM_PROVIDER`. La excepción son las lecciones que enseñan
precisamente a usar el SDK o la API de un proveedor.

```python
from comun.llm import ask

# El proveedor sale de LLM_PROVIDER; el programa no cambia si el alumno cambia de proveedor
answer = ask("¿Dónde vive el cuélebre?")
```

**Pruebas.** Cada programa de `codigo/` tiene al menos una prueba con pytest en su carpeta
(`test_<programa>.py`), que se ejecuta sin clave ni coste:

- Si el programa llama a un LLM, la prueba usa el proveedor falso de la capa (`FakeProvider`) y
  comprueba lo que hace el programa (qué herramienta llama, cuándo se detiene), no el texto exacto
  del modelo.
- Una prueba que llama a un proveedor real se marca con `@pytest.mark.real` y se omite si falta la
  clave. `uv run pytest` no ejecuta esas pruebas; `uv run pytest -m real` ejecuta solo esas.
- Las prácticas que dependen del equipo del alumno, como Docker o la memoria disponible, prueban su
  lógica, no la máquina.

**Prácticas sin código.** Si ninguna práctica de un módulo necesita programas ni datos propios, como
las que se hacen en el propio *chatbot*, la práctica no usa `codigo/`. La sección "Código" del
`README.md` del módulo dice entonces "Este módulo no tiene código: sus prácticas se hacen en el
propio *chatbot*", en lugar de enlazar una carpeta vacía. La carpeta de `codigo/`
con su `.gitkeep` se mantiene, porque forma parte de la estructura replicada.

## Neutralidad de proveedores

Presenta varias alternativas de proveedores, modelos y herramientas. En una lección conceptual que
necesite un servicio comercial, menciona al menos dos alternativas o explica el concepto de forma
independiente del proveedor.

La excepción son las lecciones de tipo `herramienta` dedicadas a un producto concreto, que además
llevan `volatilidad: volatil`. Explica los conceptos y las herramientas en lecciones distintas: el
concepto con `volatilidad: estable` y la herramienta con `volatilidad: volatil`, para poder
actualizar la herramienta sin tocar el concepto.

**Herramientas asentadas.** Python, la línea de comandos, Git y las órdenes básicas de Docker no
cambian en años: se explican en lecciones de concepto con `volatilidad: estable`, que pueden mostrar
sus órdenes. La instalación, las interfaces gráficas, los planes y los precios de lo que las rodea
(uv, GitHub, VS Code, Docker Desktop) van en lecciones de herramienta.

**En el código.** Una práctica que llama a un LLM funciona sin cambiar el código con cualquiera de
los proveedores de la capa del curso: entre ellos hay uno con plan gratuito de API, que es el
predeterminado, uno europeo y uno local (Ollama). La lección dice cómo cambiar de proveedor.

## Criterio de decisión

Acompaña cada técnica, arquitectura o herramienta con criterios explícitos de cuándo usarla y cuándo
no, en la sección "Cuándo sí / cuándo no". Es lo que distingue este curso de un catálogo de
herramientas.

- Sí: "Usa *fine-tuning* cuando necesites cambiar el estilo o el formato de forma consistente. Si lo
  que falta es conocimiento actualizado, prueba antes con RAG, que es más barato de mantener."
- No: "El *fine-tuning* es una técnica muy potente."

## Plantilla de lección

Toda lección sigue la [plantilla de lección](plantilla-leccion.md), con estas secciones en orden:

1. Título.
2. Qué vas a aprender.
3. La idea clave.
4. Explicación.
5. Ejemplos.
6. Pruébalo: obligatoria en las lecciones de tipo `practica`, opcional en las demás.
7. Cuándo sí / cuándo no: cuando aplique.
8. Resumen.
9. Siguiente lección.

Cada módulo termina con una lección de repaso que sigue la
[plantilla de repaso](plantilla-repaso.md), con las soluciones al final del fichero.

Además:

- **Una lección, un concepto.** Si necesitas desarrollar una segunda idea principal, divide la
  lección en dos.
- **Extensión.** Entre 5 y 15 minutos de lectura. A la velocidad de referencia de 150 palabras por
  minuto, entre 750 y 2.250 palabras, sin contar el *frontmatter* ni los comentarios. El tiempo de
  las actividades de "Pruébalo" va aparte y se indica en la propia actividad.
- **Ruta.** `curso/NN-parte/NN-modulo/NN-leccion.md`, con *slugs* en castellano, en minúsculas, sin
  tildes y separados por guiones.
- **Markdown o MDX.** Las lecciones son `.md`. Usa `.mdx` solo si la lección necesita un componente
  interactivo que Markdown no puede expresar, y mantén la misma ruta, número y *slug* que tendría
  como `.md`.
- **Identificador.** `PP-MM-LL`, el mismo que la ruta. Los prerrequisitos se indican con estos
  identificadores.

### Prerrequisitos conceptuales

El campo `prerrequisitos` recoge las lecciones que explican conceptos que hay que conocer antes de
leer la tuya, no las que simplemente la preceden. Así los itinerarios que se generen a partir de los
metadatos pueden saltarse lecciones sin romper la comprensión.

- Si tu lección usa un concepto que se explica en otra lección y no lo vuelve a explicar, incluye esa
  lección en `prerrequisitos`.
- Si otra lección solo va antes en el orden de lectura y su concepto no hace falta para entender la
  tuya, no la incluyas.
- Una glosa breve, de una o dos frases, cuenta como volver a explicar el concepto si basta para
  seguir tu lección. Si tu lección necesita el concepto a fondo, por ejemplo para comparar o calcular
  con él, incluye la lección aunque lo glose.

Por ejemplo, "La ventana de contexto" depende de "Tokens: cómo lee un LLM", porque mide la ventana en
*tokens*. En cambio, "Tipos de IA" no depende de "De los sistemas simbólicos a la IA generativa",
aunque vaya después.

## Imágenes y diagramas

Usa una imagen solo cuando una tabla, una lista o un texto marcado no basten. Una línea temporal, una
comparación o un ejemplo troceado se resuelven con Markdown.

Este reparto se confirmó en la revisión del Módulo 1 de la Parte I, a partir de los dibujos de ese
módulo.

| Recurso | Formato |
| --- | --- |
| Estructura y flujo: cajas, flechas o pasos | Mermaid, escrito dentro de la propia lección |
| Ilustración conceptual, como una metáfora espacial | Excalidraw: fuente `img/LL-slug.excalidraw` e imagen `img/LL-slug.svg` |
| Datos y gráficas | Generadas desde código |
| Tabla o texto | Markdown |
| Interacción | Componente MDX, en una lección `.mdx` |
| Interfaz de un producto | Esquema de pantalla con Excalidraw, nunca una captura: ver [Esquemas de pantalla](#esquemas-de-pantalla) |

- **Ubicación.** Las imágenes van en la carpeta `img/` del módulo. `LL` es el número de la lección
  que usa la imagen.
- **Texto alternativo.** Toda imagen lleva un texto alternativo que describe lo que muestra y la idea
  que transmite, no solo su título.
- **Formatos editables.** Todo dibujo o diagrama se puede editar: Mermaid es texto, y cada dibujo de
  Excalidraw tiene su fichero fuente. No uses PNG para dibujos ni diagramas.
- **Ficheros fuente de Excalidraw.** El fichero fuente `img/LL-slug.excalidraw` se queda en el
  proyecto y se sube al control de versiones. Es el fichero que se edita. La lección enlaza la imagen
  `img/LL-slug.svg`, exportada de ese fuente. Tras cada cambio, vuelve a exportar el `.svg` para que
  los dos sigan coincidiendo.

### Convenciones de los dibujos de Excalidraw

- **Colores por función**, con la paleta por defecto de Excalidraw: violeta para el concepto
  principal, azul para la entrada o el usuario, verde para la salida o el modelo, naranja para *El
  Bestiario* y gris para lo descartado o lo que queda fuera.
- **Todo el texto dentro de formas con relleno.** El relleno pastel se lee igual en fondo claro y en
  fondo oscuro, mientras que un texto suelto sobre fondo transparente desaparece en modo oscuro.
- **Tipografía.** Excalifont para los títulos y una tipografía legible para las frases largas. Poco
  trazo a mano en las formas.
- **Exportación.** Como SVG, con fondo transparente y sin incluir la escena, porque la escena ya está
  en el fichero fuente.
- **Coherencia con el texto.** Las fechas y los ejemplos del dibujo coinciden con los de la lección.
  Si la lección cambia, el dibujo también.

### Esquemas de pantalla

Las lecciones **no usan capturas de pantalla** de los productos: caducan con cada cambio visual,
muestran marcas de terceros y no se pueden editar. Si una lección necesita mostrar dónde está una
función en la interfaz de un producto, usa un esquema de la interfaz dibujado con Excalidraw.

- **Solo en lecciones de herramienta.** Un esquema de pantalla solo aparece en lecciones de tipo
  `herramienta` con `volatilidad: volatil`, porque envejece con el producto.
- **Uno como máximo por lección**, del producto que sirve de ejemplo principal. Los demás productos
  se describen en la tabla de la lección. Si la función no tiene una interfaz propia, no hay esquema.
- **Qué muestra.** Solo la parte de la interfaz que importa. El resto, en cajas grises. Las
  etiquetas son los textos de los botones y los menús tal como aparecen, sin logotipos ni iconos de
  la marca.
- **Colores.** Los de las convenciones de arriba: la función que se explica, en violeta; lo que
  escribe o elige el usuario, en azul; lo que devuelve el asistente, en verde; el resto de la
  interfaz, en gris.
- **Pie.** Bajo el esquema, en cursiva, el producto y el mes y año de la interfaz en que se basa:
  "Esquema de la interfaz de *Producto*, *mes de año*". Esa fecha no puede ser posterior a la fecha
  `revisado` de la lección, y el esquema se revisa con ella.
- **Ficheros y texto alternativo.** Los mismos que una ilustración conceptual:
  `img/LL-slug.excalidraw` e `img/LL-slug.svg`, exportado con fondo transparente y sin la escena. El
  texto alternativo describe qué parte de la interfaz se ve y dónde está la función.

## Servicios de pago en las prácticas

Toda práctica tiene que poder hacerse de alguna forma con un plan gratuito.

- **Práctica que funciona gratis.** Si funciona con el plan gratuito de al menos un servicio, la
  lección no lleva ningún aviso sobre pagos.
- **Práctica que exige un plan de pago.** Si la forma principal de hacerla necesita un plan de pago,
  "Pruébalo" empieza con un aviso que lo dice, describe una alternativa con un plan gratuito, aunque
  sea más limitada, y explica qué se pierde con ella.
- **Alternativa con pasos propios.** Si la alternativa gratuita tiene tantos pasos que mezclarla con
  la práctica principal la haría difícil de seguir, va en una lección de práctica opcional, justo
  después de la principal. El aviso de la práctica principal enlaza esa lección en lugar de describir
  la alternativa, y la lección opcional explica qué se pierde. El repaso del módulo no exige haberla
  hecho.
- **Función solo de pago en una lección que no es práctica.** Si una lección de concepto o de
  herramienta presenta una función que solo existe en planes de pago, lo indica, y su "Pruébalo",
  si lo tiene, es opcional y lo dice.

Las lecciones de herramienta indican el plan de cada función en su tabla comparativa, comprobado al
redactar, con la fecha en `revisado`.

```markdown
> **Necesitas un plan de pago.** La investigación profunda solo está en los planes de pago de los
> *chatbots* que comparamos. Si usas un plan gratuito, haz la alternativa: ...
```

## Varios ejemplos por lección

Cada lección tiene al menos un ejemplo, y procura incluir varios:

- Uno del proyecto conductor.
- Uno del mundo real o profesional.
- Un contraejemplo o caso límite, cuando ayude a ver dónde falla el concepto.

Ejemplo para una lección sobre clasificación:

- Proyecto conductor: clasificar criaturas de *El Bestiario* por tipo a partir de sus atributos.
- Mundo real: clasificar incidencias de soporte por urgencia.
- Contraejemplo: una criatura con atributos de dos tipos, donde el modelo duda con razón.

## Proyectos conductores

Las prácticas se apoyan en dos proyectos conductores:

| Proyecto | Partes | Base | Aporta |
| --- | --- | --- | --- |
| *El Bestiario* | I a IV | Confluencia, un mundo de rol de fantasía construido a partir de varias mitologías de dominio público | Datos tabulares, volumen y eventos para datos y Machine Learning |
| *El Detective* | V a VII | Las obras de Sherlock Holmes de Arthur Conan Doyle, en dominio público | Texto completo y razonamiento para RAG, grafos y agentes |

Usa el proyecto de la parte en la que escribes: una práctica de la Parte III usa datos de *El
Bestiario*, y una práctica de la Parte VI que construye un RAG o un agente trabaja sobre *El
Detective*.

### El canon de *El Bestiario*

*El Bestiario* tiene un mundo canónico mínimo, fijado por el curso, en
[`proyectos/el-bestiario/`](../proyectos/el-bestiario/README.md). Allí están la premisa corta, las
regiones con sus criaturas y las indicaciones para que el alumno amplíe el canon o cree su propio
mundo con IA.

- **Fichas de criatura.** Cada criatura del canon tiene una ficha en
  [`proyectos/el-bestiario/criaturas/`](../proyectos/el-bestiario/criaturas/_plantilla.md), con los
  datos de la tradición (`tradicion`) separados de los datos de juego (`juego`). Si una lección
  necesita los datos de una criatura, enlaza su ficha. Si añades una criatura al canon, crea su ficha
  con la plantilla: los datos de `tradicion` tienen que poder comprobarse en las fuentes que cita, y
  los de `juego` no se presentan nunca como datos de la tradición.
- **Enlaza el canon, no lo copies.** Si una lección necesita la premisa o una criatura, enlaza el
  material de `proyectos/el-bestiario/`. Si tu lección necesita material nuevo que usarán otras
  lecciones, añádelo a esa carpeta y actualiza su `README.md`. El material de una sola práctica va
  en `codigo/`.
- **Todas las prácticas funcionan con el canon.** Escribe cada práctica para el canon. Si el alumno
  lo amplía o lo sustituye por un mundo propio, adaptar la práctica es responsabilidad suya, y el
  curso no ofrece versiones alternativas de ninguna práctica.
- **Aviso en las prácticas ligadas al canon.** A partir del Módulo 3 de la Parte I, donde el alumno
  aprende a ampliar el canon, si una práctica usa contenido concreto del canon, como nombres, fichas
  o datos de criaturas, incluye dentro de "Pruébalo" este recuadro, con el mismo formato que "En tu
  empresa, esto es...":

  ```markdown
  > **Si trabajas con tu propio mundo...**
  > Esta práctica usa criaturas y datos concretos del canon. Tendrás que adaptarla a tu versión.
  ```

  Si la práctica funciona con cualquier mundo de fantasía, o es de los Módulos 1 o 2 de la Parte I,
  no lleva ningún aviso.

## Licencia limpia de los materiales

Todo material externo debe permitir uso comercial. **Ante la duda, el material no se incorpora.**

**Mitologías y folclore.** *El Bestiario* se basa solo en mitologías y tradiciones folclóricas de
dominio público y en fuentes abiertas. No incorpores contenido de reglamentos ni documentos de
referencia de juegos de rol, aunque tengan una licencia abierta.

- **Versiones modernas.** Los mitos son de dominio público, pero no lo son necesariamente sus
  versiones modernas: traducciones, recopilaciones, ilustraciones o adaptaciones recientes pueden
  estar protegidas. Básate en fuentes antiguas o abiertas.
- **Criaturas de franquicias.** Si una criatura procede de un juego, una película o una saga moderna,
  y no de la tradición mitológica o folclórica, no entra en el canon.
- **Religiones vivas.** Las criaturas y los seres del canon proceden del folclore o de mitologías
  históricas. No presentes como criaturas o monstruos figuras sagradas de religiones vivas.

**Sherlock Holmes.** Las obras de Arthur Conan Doyle están en dominio público. No lo están las
adaptaciones modernas (series, películas, novelas de otros autores) ni sus elementos propios. Las
traducciones al castellano también tienen derechos propios: usa los textos originales en inglés o
traducciones que estén en dominio público. Las ilustraciones originales de época, como las de
Sidney Paget, están en dominio público.

**Fuentes abiertas.** Puedes usar datos de fuentes como Wikidata (CC0) y otros conjuntos de datos
cuya licencia permita uso comercial. Indica siempre la fuente y la licencia.

**Nunca uses** texto protegido ni marcas registradas de terceros, aunque sea en un ejemplo breve.
Por eso el curso no se basa en sagas como *El Señor de los Anillos* o *Harry Potter*, y el módulo
de propiedad intelectual de la Parte III usa esta decisión como caso práctico.

## Transferencia al ámbito profesional: "En tu empresa, esto es..."

Cada práctica basada en un proyecto conductor incluye, dentro de "Pruébalo", un recuadro que traduce
el ejercicio a un caso profesional equivalente. Así el tono friki no resta seriedad y el alumno ve
para qué le sirve en su trabajo.

```markdown
> **En tu empresa, esto es...**
> Clasificar criaturas del bestiario por tipo es lo mismo que clasificar los productos de un
> catálogo por categoría a partir de su descripción y sus atributos.
```

Más ejemplos:

| Práctica del proyecto conductor | En tu empresa, esto es... |
| --- | --- |
| Predecir el nivel de desafío de una criatura | Estimar el riesgo de impago de un cliente a partir de su perfil |
| Procesar con Spark millones de registros de partidas | Procesar el histórico de transacciones o los *logs* de una plataforma |
| Recomendar criaturas para una partida | Recomendar productos según el historial de compra |
| Recuperar pasajes de los relatos que responden a una pregunta | Responder preguntas sobre la documentación interna con citas a la fuente |
| Un agente que investiga un caso con varias herramientas | Un agente que resuelve una incidencia consultando el CRM, la base de conocimiento y el historial |
