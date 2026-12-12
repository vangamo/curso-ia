---
id: 01-03-09
titulo: 'Crea tu biblioteca de prompts'
parte: 01
modulo: 03
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [01-03-01, 01-03-02, 01-03-03, 01-03-04, 01-03-05, 01-03-06, 01-03-08]
volatilidad: estable
revisado: 2026-12
---

# Crea tu biblioteca de prompts

## Qué vas a aprender

- Cómo construir, con las cinco piezas, un *prompt* que genera fichas de criaturas de _El Bestiario_.
- Cómo comprobar un *prompt* comparando su resultado con una referencia conocida.
- Cómo usarlo para ampliar el canon sin aceptar rasgos inventados, y cómo empezar tu biblioteca con
  *prompts* de tu trabajo.

## La idea clave

Un *prompt* reutilizable se construye con las cinco piezas, se comprueba contra un resultado que ya
sabes que es correcto y solo entonces se usa con casos nuevos. En esta práctica lo harás con las fichas
de criatura: primero con una criatura del canon, cuya ficha ya existe, y después con una criatura nueva.

## Explicación

Cada criatura de _El Bestiario_ tiene una ficha con una estructura fija, descrita en la
[plantilla de ficha](../../../proyectos/el-bestiario/criaturas/_plantilla.md). La ficha tiene dos
partes:

- **`tradicion`**: el origen, las fuentes, el tipo, el tamaño, el hábitat, el comportamiento y los
  rasgos. Todo tiene que salir de las fuentes.
- **`juego`**: unas puntuaciones y el nivel de desafío, que son decisiones de diseño. La plantilla da
  una fórmula para calcular el nivel.

Generar una ficha es una buena prueba para un *prompt*: necesita un rol, una tarea concreta, contexto
(la plantilla y sus valores admitidos), un ejemplo y un formato estricto. Y tiene una trampa: un
*chatbot* sabe mucho de mitología, pero mezcla tradiciones, versiones modernas y obras de ficción. Si el
*prompt* no se lo impide, la ficha tendrá rasgos que no están en ninguna fuente antigua.

La práctica tiene cuatro pasos:

1. Escribir la plantilla de *prompt* para generar fichas.
2. Comprobarla con una criatura del canon y mejorarla hasta que la parte `tradicion` coincida.
3. Usarla con una criatura nueva y comprobar sus fuentes.
4. Guardarla en tu biblioteca junto a dos *prompts* de tu trabajo.

## Ejemplos

### En el mundo real

Un equipo de catálogo de una tienda en línea escribe un *prompt* para generar fichas de producto a
partir de la información del proveedor. Antes de usarlo con productos nuevos, lo prueba con diez
productos que ya tienen una ficha revisada a mano y compara campo por campo. Descubre que el *prompt*
inventa medidas cuando el proveedor no las da, y añade la regla "si falta un dato, deja el campo vacío".
Solo entonces lo usa con el catálogo nuevo.

## Pruébalo

Calcula entre 45 y 60 minutos para los cuatro pasos. Funciona con el plan gratuito de cualquier
*chatbot*. Para comprobar fuentes en el paso 3 te vendrá bien un *chatbot* con búsqueda web o un
buscador.

> **Si trabajas con tu propio mundo...**
> Esta práctica usa criaturas y datos concretos del canon. Tendrás que adaptarla a tu versión.

### Paso 1: la plantilla de *prompt*

Abre la [plantilla de ficha](../../../proyectos/el-bestiario/criaturas/_plantilla.md) y la
[ficha del basilisco](../../../proyectos/el-bestiario/criaturas/basilisco.md). Las necesitarás para
rellenar el *prompt*. Parte de este y ajústalo:

```text
Eres el redactor de las fichas de criatura de El Bestiario, un mundo de fantasía basado en mitologías
y folclore de dominio público.

Rellena la ficha de la criatura [NOMBRE DE LA CRIATURA], de la tradición [TRADICIÓN], siguiendo la
plantilla que está entre las etiquetas <plantilla>. Usa la ficha de <ejemplo> como modelo de estilo y
de nivel de detalle, no de contenido.

Reglas:
1. En la parte "tradicion" y en la descripción, usa solo lo que dicen las fuentes antiguas o el
   folclore de esa tradición. No uses versiones modernas, juegos ni películas.
2. En los campos cerrados, usa solo los valores que admite la plantilla.
3. Calcula el nivel de desafío con la fórmula de la plantilla.
4. Si no conoces una fuente con seguridad, no la inventes: escribe "fuente sin comprobar".

Devuelve solo la ficha rellena, sin introducción. Después de la ficha, añade una sección "Dudas" con
los campos que no has podido decidir con las fuentes y por qué.

<plantilla>
[PEGA AQUÍ EL TEXTO COMPLETO DE LA PLANTILLA DE FICHA, CON SUS INSTRUCCIONES]
</plantilla>

<ejemplo>
[PEGA AQUÍ LA FICHA DEL BASILISCO]
</ejemplo>
```

Antes de seguir, identifica en el *prompt* las cinco piezas: rol, tarea, contexto, ejemplo y formato.

### Paso 2: comprueba con una criatura del canon

1. Rellena los huecos con `kappa` y `japonesa` y envía el *prompt* en una conversación nueva.
2. Abre la [ficha del kappa](../../../proyectos/el-bestiario/criaturas/kappa.md) del canon y compara.
   Copia esta tabla y rellénala:

   | Campo | ¿Coincide con el canon? | Si no coincide, ¿qué ha puesto? |
   | --- | --- | --- |
   | `tipo` | | |
   | `tamano` | | |
   | `habitat` | | |
   | `comportamiento` | | |
   | `rasgos` | | |
   | Descripción | | |
   | ¿Usa solo valores admitidos? | | |
   | ¿El nivel sale de la fórmula? | | |

3. Los atributos de `juego` pueden ser distintos de los del canon: son diseño, no tradición. Lo que
   tiene que coincidir es la parte `tradicion`. Si no coincide, aplica el ciclo de
   [Iterar sobre las respuestas](06-iterar-sobre-las-respuestas.md): di qué falla, decide qué pieza lo
   explica, cambia una sola cosa del *prompt* y vuelve a probar en una conversación nueva.
4. Un fallo frecuente: el *chatbot* añade rasgos de otras versiones del kappa que la ficha del canon
   no recoge, como su afición por los pepinos. No son falsos, pero el canon elige solo los rasgos
   principales. Si quieres que el *prompt* haga esa misma selección, añade una regla como "Incluye
   solo los rasgos que definen a la criatura en todas las versiones tradicionales, como mucho tres".
5. Cuando la parte `tradicion` coincida, prueba el *prompt* con otra criatura del canon de una
   tradición distinta, por ejemplo el [cuélebre](../../../proyectos/el-bestiario/criaturas/cuelebre.md).
   Si también coincide, el *prompt* está listo.

### Paso 3: una criatura nueva

Ahora usa el *prompt* para ampliar el canon, siguiendo los pasos de
[Amplía el canon o crea tu propio mundo](../../../proyectos/el-bestiario/README.md#amplía-el-canon-o-crea-tu-propio-mundo):

1. **Elige una tradición sin región**, por ejemplo la mitología egipcia antigua o el folclore finlandés.
2. **Pide candidatas con su fuente**, en una conversación aparte: "Dame tres criaturas de la
   tradición [TRADICIÓN] y, para cada una, el texto antiguo o la recopilación de folclore donde
   aparece". Elige una.
3. **Genera la ficha** con tu *prompt*.
4. **Comprueba cada rasgo de `tradicion`** en la fuente o en una referencia fiable sobre ella. Marca
   los que no encuentres y quítalos de la ficha. Revisa también la sección "Dudas".
5. **Pasa el filtro del canon**: descarta la criatura si no cumple
   [Qué no entra en el canon](../../../proyectos/el-bestiario/README.md#qué-no-entra-en-el-canon).

Anota cuántos rasgos has tenido que quitar. Es la mejor medida de cuánto inventa un *chatbot* cuando
trabaja fuera de lo que le has dado.

### Paso 4: tu biblioteca

1. Crea un documento para tu biblioteca, como en la lección
   [Tu biblioteca de prompts](08-tu-biblioteca-de-prompts.md).
2. Guarda la plantilla de ficha con su nombre, para qué sirve, la ficha del kappa como ejemplo de
   resultado y una nota con lo que tuviste que corregir en el paso 2.
3. Añade dos plantillas de tu trabajo. Puedes partir del *prompt* que mejoraste en
   [Iterar sobre las respuestas](06-iterar-sobre-las-respuestas.md) y de cualquier tarea que repitas cada
   semana. Para cada una, comprueba al menos una vez que funciona en una conversación nueva.

> **En tu empresa, esto es...**
> Generar fichas de criaturas con una plantilla y comprobarlas con las fichas del canon es lo mismo que
> generar fichas de producto, informes de incidencias o resúmenes de expedientes con un formato fijo, y
> revisarlos con ejemplos que ya sabes que son correctos antes de usar el *prompt* con casos nuevos.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Antes de usar un *prompt* con muchos casos: pruébalo con casos cuya respuesta conoces.
- Cuando el resultado tiene un formato fijo que alguien va a leer con un programa o va a comparar.

**Cuándo no:**

- No aceptes una ficha nueva solo porque tiene el formato correcto: el formato no garantiza que los
  datos sean ciertos.
- No uses el *prompt* para criaturas de franquicias o de religiones vivas: no entran en el canon.

## Resumen

- Un *prompt* para generar fichas necesita las cinco piezas y reglas que impidan inventar.
- Compruébalo con criaturas del canon: la parte `tradicion` tiene que coincidir.
- Con criaturas nuevas, comprueba cada rasgo en las fuentes antes de aceptar la ficha.
- Guarda la plantilla en tu biblioteca con un ejemplo de resultado y notas.

## Siguiente lección

[Repaso: Prompting de usuario](10-repaso.md)
