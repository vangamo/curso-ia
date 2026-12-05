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
- [ ] Los términos nuevos están en el glosario.
- [ ] Las fórmulas van precedidas de la intuición y seguidas de su lectura en palabras.
- [ ] El código usa identificadores en inglés y comentarios en castellano, y el programa completo está en `codigo/`.
- [ ] Si se ilustra un servicio comercial, se mencionan al menos dos alternativas.
- [ ] Hay una sección "Cuándo sí / cuándo no" si se presenta una técnica, arquitectura o herramienta.
- [ ] Tiene las secciones de la plantilla y "Pruébalo" si es de tipo `practica`.
- [ ] Hay varios ejemplos: del proyecto conductor, del mundo real y, si ayuda, un contraejemplo.
- [ ] Las prácticas de proyecto conductor incluyen el recuadro "En tu empresa, esto es...".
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

## Neutralidad de proveedores

Presenta varias alternativas de proveedores, modelos y herramientas. En una lección conceptual que
necesite un servicio comercial, menciona al menos dos alternativas o explica el concepto de forma
independiente del proveedor.

La excepción son las lecciones de tipo `herramienta` dedicadas a un producto concreto, que además
llevan `volatilidad: volatil`. Explica los conceptos y las herramientas en lecciones distintas: el
concepto con `volatilidad: estable` y la herramienta con `volatilidad: volatil`, para poder
actualizar la herramienta sin tocar el concepto.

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
- **Extensión.** Entre 5 y 15 minutos de lectura.
- **Ruta.** `curso/NN-parte/NN-modulo/NN-leccion.md`, con *slugs* en castellano, en minúsculas, sin
  tildes y separados por guiones.
- **Identificador.** `PP-MM-LL`, el mismo que la ruta. Los prerrequisitos se indican con estos
  identificadores.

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
| *El Bestiario* | I a IV | Un mundo de rol de fantasía construido con el SRD de rol (CC BY 4.0) y con mitologías de dominio público | Datos tabulares, volumen y eventos para datos y Machine Learning |
| *El Detective* | V a VII | Las obras de Sherlock Holmes de Arthur Conan Doyle, en dominio público | Texto completo y razonamiento para RAG, grafos y agentes |

Usa el proyecto de la parte en la que escribes: una práctica de la Parte III usa datos de *El
Bestiario*, y una práctica de la Parte VI que construye un RAG o un agente trabaja sobre *El
Detective*.

## Licencia limpia de los materiales

Todo material externo debe permitir uso comercial. **Ante la duda, el material no se incorpora.**

**SRD de rol (CC BY 4.0).**

- Toda lección que use contenido del SRD incluye su atribución.
- Usa solo lo que está en el SRD. Algunas criaturas y nombres emblemáticos del juego original no
  están en el SRD y no pueden usarse.
- No uses la marca comercial del juego original ni sugieras que su editor respalda el curso. La
  atribución nombra al titular de los derechos, como exige la licencia, y nada más.
- La versión de referencia (5.1 o 5.2) se decide al desarrollar la Parte III. Usa el texto de
  atribución de esa versión tal como figura en el propio documento. Verifícalo en la fuente antes de
  publicar:
  - SRD 5.1: *This work includes material taken from the System Reference Document 5.1 ("SRD 5.1")
    by Wizards of the Coast LLC and available at
    https://dnd.wizards.com/resources/systems-reference-document. The SRD 5.1 is licensed under the
    Creative Commons Attribution 4.0 International License available at
    https://creativecommons.org/licenses/by/4.0/legalcode.*
  - SRD 5.2: *This work includes material from the System Reference Document 5.2 ("SRD 5.2") by
    Wizards of the Coast LLC, available at https://www.dndbeyond.com/srd. The SRD 5.2 is licensed
    under the Creative Commons Attribution 4.0 International License, available at
    https://creativecommons.org/licenses/by/4.0/legalcode.*

**Mitologías.** Los mitos son de dominio público, pero no lo son necesariamente sus versiones
modernas: traducciones, recopilaciones, ilustraciones o adaptaciones recientes pueden estar
protegidas. Usa fuentes antiguas o abiertas.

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
