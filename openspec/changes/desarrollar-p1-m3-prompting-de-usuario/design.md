# Diseño: desarrollar el Módulo 3 de la Parte I, "Prompting de usuario"

## Contexto

La motivación está en `proposal.md`, en la sección "Por qué". El punto de partida es este:

- Los Módulos 1 y 2 están redactados. El change del Módulo 2 sigue abierto con tareas del autor
  (esquemas de pantalla y formularios de los lectores), anotadas en `manual-tasks.md`. Este change no
  depende de ellas, pero sí de sus reglas, que ya están en la guía de estilo: servicios de pago,
  esquemas de pantalla y prácticas sin código.
- El borrador de "Para el siguiente change" del piloto del Módulo 2 estima entre 8 y 9 lecciones,
  todas `estable`, y pide partir de las tres preguntas para escribir instrucciones de la lección
  01-02-03 y de las instrucciones del guardián del canon de la práctica 01-02-22, sin repetirlas.
- El canon de *El Bestiario* tiene 22 criaturas en 7 regiones, cada una con "Cómo es" y "Fuentes".
  Su `README.md` dice que el formato de la ficha se define en el Módulo 3 y que los atributos que
  faltan son el tipo, el tamaño, el hábitat, el nivel de desafío y los rasgos.
- La Parte IV predice el nivel de desafío de una criatura a partir de sus atributos, y la Parte III
  construye el catálogo de criaturas a partir de fuentes abiertas.
- El autor quiere llegar pronto a las Partes II y III, y ha elegido un piloto ligero.

## Objetivos / Fuera de alcance

**Objetivos:**
- Redactar las 10 lecciones del módulo.
- Fijar la ficha de criatura con datos que sirvan a las Partes III y IV, y crear las 22 fichas del
  canon.
- Medir el módulo sin frenar la redacción.

**Fuera de alcance:**
- Lecciones de herramienta. Las técnicas de este módulo funcionan igual en cualquier *chatbot*; dónde
  guardar un *prompt* en cada producto ya está en el Módulo 2.
- El *prompt engineering* programático (Parte V) y el conjunto de datos completo (Parte III).

## Decisiones

### 1. Diez lecciones, una por pieza del *prompt*

| Lección | Tipo | Contenido |
| --- | --- | --- |
| 01 Anatomía de un buen prompt | `teoria` | Las cinco piezas y por qué cada una cambia la respuesta. Un *prompt* pobre y su versión completa |
| 02 Rol y tarea | `teoria` | Para quién habla el modelo y qué tiene que hacer, con verbos concretos y criterios de éxito. Rol y tarea van juntos porque por separado no llegan al mínimo de palabras |
| 03 Contexto | `teoria` | Qué información dar, cuánta y cómo delimitarla. Enlaza la ventana de contexto (01-01-06) y los proyectos (01-02-01) |
| 04 Ejemplos | `teoria` | Dar uno o varios ejemplos (*few-shot*), cuándo ayudan y cuándo hacen que el modelo copie |
| 05 Formato de salida | `teoria` | Pedir tablas, listas, longitud, tono y estructuras fijas, como una ficha |
| 06 Iterar sobre las respuestas | `teoria` | Mejorar un *prompt* de forma sistemática: diagnosticar qué pieza falla, cambiar una cosa cada vez y comparar. Es el objetivo del módulo |
| 07 Errores comunes | `teoria` | Ambigüedad, peticiones contradictorias, demasiadas tareas a la vez, dar por hecho lo que el modelo no sabe, preguntas que inducen la respuesta |
| 08 Tu biblioteca de prompts | `teoria` | Convertir un *prompt* que funciona en una plantilla con huecos, guardarla, nombrarla y mantenerla. Enlaza las funciones del Módulo 2 donde se pueden guardar |
| 09 Crea tu biblioteca de prompts | `practica` | Ver la decisión 2 |
| 10 Repaso | `practica` | Con `editorial/plantilla-repaso.md` |

La "petición de formatos de salida" del requisito tiene su lección (05). La anatomía se reparte entre
la visión de conjunto (01) y una lección por pieza (02 a 05), porque cada pieza tiene sus propios
criterios de uso y sus errores.

- *Alternativa descartada:* una sola lección de anatomía. Superaría las 2.250 palabras o se quedaría
  en una lista sin criterios.
- *Alternativa descartada:* una lección sobre pedir al modelo que razone paso a paso. Con los modelos
  de razonamiento que ya hacen ese trabajo solos, se trata como un caso dentro de la 06 y se enlaza
  "Familias de modelos" (01-01-09).

### 2. Práctica al final: la biblioteca y la ficha de criatura

Como en el Módulo 2, la práctica va al final, porque necesita las piezas. Sus `prerrequisitos` son
las lecciones 01 a 06 y la 08. Tiene tres pasos:

1. **Plantilla de ficha de criatura.** El alumno escribe un *prompt* con las cinco piezas que genere
   una ficha con el formato de la plantilla del canon, usando una ficha del canon como ejemplo.
2. **Comprobar con el canon.** La prueba con una criatura que ya tiene ficha (por ejemplo, el
   kappa) y compara el resultado con la ficha del canon. Itera hasta que coincidan los campos de la
   tradición.
3. **Criatura nueva.** La usa para una criatura de una tradición sin región, siguiendo los pasos de
   "Amplía el canon o crea tu propio mundo": pide candidatas con su fuente y comprueba la fuente antes
   de aceptar la ficha.

Después guarda la plantilla en su biblioteca junto a dos *prompts* de su trabajo, con el recuadro "En
tu empresa, esto es...". Es la primera práctica con el aviso "Si trabajas con tu propio mundo...",
porque usa fichas concretas del canon. Funciona con el plan gratuito de cualquier *chatbot*, así que no
lleva aviso de pago.

### 3. Formato de la ficha de criatura

Un fichero Markdown por criatura en `proyectos/el-bestiario/criaturas/<id>.md`, con los datos
estructurados en un bloque YAML al principio (*frontmatter*) y la descripción en prosa debajo. Es el
mismo formato que las lecciones, se lee bien en el repositorio y un programa de la Parte III lo
convierte en una tabla sin interpretar texto. La plantilla está en
`proyectos/el-bestiario/criaturas/_plantilla.md`.

```yaml
id: basilisco
nombre: Basilisco
region: islas-aureas          # una de las 7 regiones del canon
tradicion:                    # datos que proceden de las fuentes
  origen: Grecorromana
  fuentes:
    - "Plinio el Viejo, Historia natural, libro VIII"
  tipo: serpiente             # bestia | serpiente | dragon | ave | hibrido | humanoide | gigante | espiritu | no-muerto
  tamano: pequeno             # diminuto | pequeno | mediano | grande | enorme
  habitat: [desierto]         # lista cerrada que fija la plantilla
  comportamiento: hostil      # hostil | territorial | travieso | neutral | protector
  rasgos: [mirada-letal, aliento-toxico]   # lista cerrada que fija la plantilla
juego:                        # decisiones de diseño del curso
  fuerza: 2                   # 1 a 10
  agilidad: 5
  astucia: 4
  resistencia: 3
  magia: 8
  nivel_desafio: 12           # 1 a 20
```

- **Separar `tradicion` y `juego`** cumple el requisito de fidelidad: todo lo que está bajo
  `tradicion` sale de las fuentes, y todo lo que está bajo `juego` es diseño del curso.
- **Valores cerrados.** La plantilla lista los valores admitidos de `tipo`, `tamano`, `habitat`,
  `comportamiento` y `rasgos`. Si una criatura del canon no encaja, se añade el valor a la plantilla y
  se anota en `piloto.md`.
- **Nivel de desafío.** La plantilla da una fórmula orientativa a partir de los atributos, el tamaño
  y el número de rasgos peligrosos, y el valor final se ajusta a mano como mucho en 2 puntos. Así la
  Parte IV tiene una relación aprendible pero no exacta, y el ajuste es la parte que un modelo no
  puede adivinar.
- **Descripción en prosa:** un párrafo fiel a las fuentes y una sección "Fuentes" con las referencias
  completas.

- *Alternativa descartada:* un único CSV con todas las criaturas. Es cómodo para la Parte III, pero
  difícil de leer y de revisar en el repositorio, y deja la descripción fuera. La Parte III lo generará
  a partir de las fichas.
- *Alternativa descartada:* atributos provisionales. El autor prefirió fijarlos ya para no rehacer las
  prácticas de las Partes III y IV.

Claude redacta las 22 fichas a partir del canon y de sus fuentes. La tabla "Cómo es" del `README.md`
del canon se mantiene como resumen y enlaza cada ficha. Se quita la frase que dice que los atributos
no están fijados.

### 4. Piloto ligero

Lo eligió el autor para no frenar la redacción:

- **Ficha por lección** en `piloto.md`, con la plantilla del Módulo 2 sin las filas de productos y
  de esquemas, que este módulo no usa.
- **Sin revisión temprana.** Se redacta el módulo completo. Los formularios de los Lectores A y E se
  copian en `piloto.md` cuando lleguen.
- **Revisión final** con las reglas de decisión del Módulo 2. Si los formularios no llegan antes de
  archivar, quedan anotados en "Para el siguiente change" y en `manual-tasks.md`.
- **Tareas del autor** en `manual-tasks.md`, una por lección y lector, como en el Módulo 2.

### 5. Términos del glosario previstos

*Prompt* (que el glosario aún no tiene, aunque los Módulos 1 y 2 lo usan), rol, ejemplos (*few-shot*),
formato de salida, plantilla de *prompt* y biblioteca de *prompts*, entre otros. La lección 01 enlaza
*prompt* en su primera aparición del módulo.

### 6. Sin código

El módulo no tiene programas: las fichas de criatura son material del proyecto conductor y viven en
`proyectos/`, no en `codigo/`. La sección "Código" del `README.md` del módulo dice que no tiene
código.

## Riesgos / Compromisos

- [Lecciones por pieza demasiado cortas] → Cada lección lleva criterios, errores y los tres tipos de
  ejemplo. Si alguna baja de 750 palabras, se aplica la regla de fusión en la revisión final.
- [Repetir lo que ya dijo el Módulo 2 sobre instrucciones] → Las lecciones 02 y 08 enlazan 01-02-03 y
  01-02-22 y parten de ellas.
- [Atributos de juego arbitrarios] → La fórmula orientativa y el límite de ajuste los hacen
  coherentes. La separación `tradicion` / `juego` evita presentarlos como datos de la tradición.
- [Fichas con rasgos inventados] → Cada rasgo sale de la tabla del canon o de las fuentes que ya cita.
  Si una fuente no permite decidir un campo de `tradicion`, se elige el valor más prudente y se anota en
  `piloto.md`.
- [Piloto sin revisión temprana] → Un problema de plantilla puede repetirse en las 10 lecciones. Se
  acepta porque las lecciones son del mismo tipo que las de concepto del Módulo 2, que no activaron
  ninguna regla.

## Plan de migración

1. Crear `piloto.md` y la sección del Módulo 3 en `manual-tasks.md`.
2. Fijar la plantilla de ficha y redactar las 22 fichas del canon; actualizar el `README.md` del canon
   y la guía de estilo.
3. Redactar las lecciones 01 a 10, el `README.md` del módulo y los términos del glosario.
4. Revisión final cuando lleguen los formularios y "Para el siguiente change".
5. Archivar el change.
