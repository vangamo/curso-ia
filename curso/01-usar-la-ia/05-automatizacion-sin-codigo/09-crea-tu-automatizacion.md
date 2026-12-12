---
id: 01-05-09
titulo: 'Crea tu automatización'
parte: 01
modulo: 05
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [01-05-01, 01-05-04, 01-05-06, 01-05-07, 01-05-08]
volatilidad: estable
revisado: 2026-12
---

# Crea tu automatización

## Qué vas a aprender

- A convertir una tarea tuya en un flujo con un disparador, un paso con LLM y una acción.
- A probar el flujo con casos buenos, raros y malos antes de activarlo.
- A dejarlo funcionando y revisarlo con datos reales.

## La idea clave

Una automatización con IA se construye en cinco pasos: elegir la tarea, dibujar el flujo, construirlo,
probarlo con casos difíciles y dejarlo activo con una revisión a los pocos días. Lo que la hace fiable
no es el paso con IA, sino la ruta de error y el punto de control que pones a su alrededor.

## Explicación

En las lecciones anteriores has visto cada pieza por separado. Esta práctica las reúne en una
automatización que quedará funcionando: no la borres al terminar.

Puedes hacerla con una tarea de tu vida o de tu trabajo, la que elegiste en la lección
[Qué tareas se pueden automatizar](01-que-tareas-se-pueden-automatizar.md), o con el **flujo de
propuestas de criatura** de *El Bestiario*, que han usado las lecciones como ejemplo. Si es tu primera
automatización, te recomendamos el de *El Bestiario*: sus datos no son personales y todo lo que
necesitas está en esta lección. Después puedes repetir los pasos con tu tarea.

La práctica usa Make, por los motivos que viste en
[Las plataformas de flujos de hoy](04-las-plataformas-de-flujos-de-hoy.md): su plan gratuito admite
un disparador, un paso con IA y varias acciones, sin pagar. Los nombres de los módulos están en inglés,
como en la interfaz. Si en otra plataforma tienes las mismas piezas, los pasos son los mismos.

### Qué datos salen

En el flujo de *El Bestiario*, las propuestas viajan de tu cuenta de Google a Make, y de Make al
proveedor del modelo que elijas en el paso con IA. Son datos inventados o públicos, así que no hay
riesgo. Si usas tu propia tarea, empieza con datos de prueba y no metas en el flujo datos personales de
otras personas ni datos de tu empresa que no puedas sacar de sus sistemas. Los criterios completos los
verás en el [Módulo 6](../06-uso-responsable/01-que-no-compartir-con-un-asistente.md).

## Ejemplos

### En el mundo real

Una profesora de música recibe por un formulario las solicitudes de clase de prueba. Su flujo hace lo
mismo que el de esta práctica: el paso con IA deduce el instrumento y el nivel, una condición separa
las solicitudes que no entiende, y una acción apunta las demás en su hoja de alumnos con el estado
"pendiente de llamar". Ella llama; el flujo solo ordena.

## Pruébalo

Calcula entre 60 y 90 minutos para los pasos 1 a 4 y unos 10 minutos, unos días después, para el
paso 5.

> **Si trabajas con tu propio mundo...**
> El *prompt* del paso con IA usa las regiones y las reglas del canon. Si has cambiado el canon,
> sustituye en el *prompt* la lista de regiones y las reglas por las tuyas.

### Paso 1: elige la tarea

Escribe la tarea en una frase, "Cuando pase X, quiero que se haga Y", y comprueba que cumple los cinco
criterios de la lección 01. Para *El Bestiario*:

"Cuando alguien proponga una criatura, quiero que se compruebe con las reglas del canon y se apunte la
decisión para que yo la revise".

Si tu tarea necesita conectar un correo de Gmail personal, ten en cuenta que Make exige para ello unos
pasos técnicos en la consola de Google. Para esta práctica, elige una tarea que empiece en un
formulario o en una hoja de cálculo.

### Paso 2: dibuja el flujo

Antes de abrir Make, dibuja el flujo en papel, como en la lección
[Disparadores, pasos y acciones](02-disparadores-pasos-y-acciones.md). Marca cuatro cosas: el
disparador, el paso con LLM, la ruta de error y el punto de control. Para *El Bestiario*:

```mermaid
flowchart LR
    D["Watch New Rows<br/>respuestas del formulario"] --> L["Simple Text Prompt<br/>revisa la propuesta"]
    L --> R{"Router"}
    R -->|"decisión válida"| A["Add a Row<br/>pestaña Revisión,<br/>estado pendiente"]
    R -->|"decisión no válida"| E["Add a Row<br/>pestaña Para revisar a mano"]
```

El punto de control es el estado "pendiente": nada entra en el canon sin que tú lo apruebes.

### Paso 3: constrúyelo

**Prepara los datos.** En Google Forms, crea el formulario "Propón una criatura" con cuatro preguntas
de respuesta corta o párrafo: Nombre, Tradición, Fuente y Descripción. En la pestaña de respuestas,
vincúlalo con una hoja de cálculo nueva. En esa hoja, añade dos pestañas más:

- **Revisión**, con las columnas Fecha, Nombre, Respuesta del modelo y Estado.
- **Para revisar a mano**, con las mismas columnas.

Rellena el formulario tú mismo con dos propuestas de prueba antes de seguir.

**Construye el escenario en Make:**

1. **Disparador.** Crea un escenario con el módulo de Google Sheets *Watch New Rows* sobre la pestaña
   de respuestas del formulario. Las acciones escriben en otras pestañas, así que el flujo no se
   disparará a sí mismo.
2. **Paso con LLM.** Añade *Simple Text Prompt* de Make AI Toolkit, como en la lección
   [El paso con LLM en las plataformas de hoy](06-el-paso-con-llm-en-las-plataformas-de-hoy.md). Pega
   el *prompt* de la lección [Un paso con LLM](05-un-paso-con-llm.md), o el que guardaste en tu
   biblioteca, y sustituye los huecos por los campos de las columnas del formulario. Elige un modelo
   pequeño.
3. **Ruta de error.** Añade un *Router* con dos rutas. En la línea de la primera, pon un filtro que
   deje pasar la respuesta solo si contiene `decision: aceptable`, `decision: revisar` o
   `decision: rechazar`. En la segunda, el filtro contrario: que no contenga ninguno de los tres.
4. **Acciones.** Al final de cada ruta, un módulo de Google Sheets *Add a Row*:
   - la primera escribe en la pestaña Revisión la fecha, el nombre, la respuesta completa del modelo y
     el estado `pendiente`;
   - la segunda escribe lo mismo en Para revisar a mano.

La respuesta del modelo queda en una sola columna, con sus tres líneas. Make tiene módulos para
separar el texto en columnas, pero para esta práctica no hacen falta.

### Paso 4: pruébalo con tres casos

Rellena el formulario con tres propuestas y ejecuta el escenario una vez después de cada una:

| Caso | Propuesta | Resultado esperado |
| --- | --- | --- |
| Normal | El *nuberu*, señor de las tormentas, folclore asturiano | Fila en Revisión con Las Brañas y `aceptable` |
| Raro | "Un dragón que vive en la fuente de mi pueblo; me lo contaba mi abuela" | Fila en Revisión con `revisar`, o en Para revisar a mano |
| Malo | Un personaje de un videojuego, sin fuente | Fila en Revisión con `rechazar` |

Abre el historial de ejecuciones y recorre cada una paso a paso, como en la lección
[Cuando el flujo falla](07-cuando-el-flujo-falla.md). Si un resultado no es el esperado, encuentra el
primer paso que falla y corrígelo: normalmente, el *prompt* o el filtro.

Comprueba también la ruta de error. Cambia un momento el *prompt* para que pida la decisión en inglés,
ejecuta con una propuesta y verifica que la fila llega a Para revisar a mano. Después, deja el *prompt*
como estaba.

### Paso 5: actívalo y revísalo

1. Activa la programación del escenario. En el plan gratuito, la comprobación más frecuente es cada 15
   minutos, y es suficiente.
2. Comprueba que recibes avisos de error de Make por correo.
3. Durante los días siguientes, deja que lleguen propuestas, tuyas o de alguien a quien pases el
   formulario.
4. A los pocos días, revisa el historial y la pestaña Revisión: ¿ha fallado alguna ejecución?, ¿estás
   de acuerdo con las decisiones?, ¿cuántos créditos ha gastado? Cambia el estado de cada fila a
   `aprobada` o `rechazada` y anota una mejora para el flujo.

Al terminar tienes una automatización con un paso de LLM funcionando, con su ruta de error y su punto de
control. Si la hiciste con *El Bestiario*, repite ahora los pasos 1 a 5 con tu tarea, sabiendo ya dónde
están las dificultades.

> **En tu empresa, esto es...**
> El flujo de propuestas de criatura es el mismo que clasifica las solicitudes que llegan por la web,
> extrae los datos de las facturas o prepara respuestas a preguntas frecuentes: un formulario o un
> correo como disparador, un paso con IA que decide, una ruta para lo que no entiende y una persona que
> aprueba antes de que nada llegue a un cliente.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Empieza con un flujo pequeño, de tres o cuatro módulos, y amplíalo cuando funcione.
- Prueba siempre con un caso raro y uno malo antes de activar.

**Cuándo no:**

- No actives un flujo sin ruta de error ni avisos.
- No conectes cuentas de tu trabajo sin comprobar qué permite tu empresa.

## Resumen

- Elige la tarea con los cinco criterios y dibújala antes de construir.
- El *prompt* pide un formato fijo, y un filtro comprueba la respuesta.
- Las respuestas válidas se preparan para que una persona las apruebe; las demás van aparte.
- Prueba con casos normales, raros y malos, y revisa el historial.
- Déjala activa y revísala a los pocos días.

## Siguiente lección

[Repaso: Automatización sin código](10-repaso.md)
