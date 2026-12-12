---
id: 01-05-10
titulo: 'Repaso: Automatización sin código'
parte: 01
modulo: 05
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [01-05-01, 01-05-02, 01-05-03, 01-05-04, 01-05-05, 01-05-06, 01-05-07, 01-05-08, 01-05-09]
volatilidad: estable
revisado: 2026-12
---

# Repaso: Automatización sin código

## Qué vas a repasar

- [Qué tareas se pueden automatizar](01-que-tareas-se-pueden-automatizar.md): los cinco criterios y la
  diferencia con una tarea programada y un agente.
- [Disparadores, pasos y acciones](02-disparadores-pasos-y-acciones.md): las piezas de un flujo, los
  datos que viajan y las rutas.
- [Plataformas de flujos](03-plataformas-de-flujos.md) y
  [las de hoy](04-las-plataformas-de-flujos-de-hoy.md): conectores, ejecuciones, formas de cobrar y
  planes gratuitos.
- [Un paso con LLM](05-un-paso-con-llm.md) y
  [el de hoy](06-el-paso-con-llm-en-las-plataformas-de-hoy.md): un *prompt* fijo con formato cerrado, con
  la IA incluida o con tu cuenta.
- [Cuando el flujo falla](07-cuando-el-flujo-falla.md): los cuatro fallos, el historial y las rutas de
  error.
- [El punto de control humano en un flujo](08-el-punto-de-control-humano-en-un-flujo.md): antes de lo
  que afecta a otros o no se puede deshacer.
- [Crea tu automatización](09-crea-tu-automatizacion.md): una automatización con un paso de LLM
  funcionando.

## La idea clave

Automatiza las tareas que se repiten, empiezan con un suceso y siguen pasos que puedes escribir. La IA
se ocupa de los pasos de leer y decidir, siempre con un formato fijo, una ruta para lo que no entiende
y una persona antes de lo que no tiene vuelta atrás.

## Pruébalo

Responde a estas preguntas sin mirar las lecciones. Después comprueba tus respuestas en la sección
[Soluciones](#soluciones), al final de esta lección.

1. ¿Cuál de estas tareas automatizarías y cuál no? a) Cada vez que llega una factura por correo,
   apuntar el proveedor y el importe en una hoja. b) Decidir qué regalo de empresa comprar este año.
   Di qué criterio falla en la que no.
2. Quieres que cada mañana un *chatbot* te prepare un resumen de las noticias de tu sector. ¿Necesitas
   una automatización, una tarea programada o un agente?
3. Escribe el disparador, el paso y la acción de esta tarea: "Cuando un cliente rellene el formulario de
   reclamaciones, quiero saber si es urgente y que se cree una tarea para el equipo".
4. Alguien quiere un flujo "cuando llegue un correo de un cliente enfadado". ¿Qué está mal y cómo lo
   resolverías?
5. Un flujo de cuatro pasos se ejecuta 300 veces al mes. ¿Cuánto gasta en una plataforma que cobra por
   paso y en otra que cobra por ejecución?
6. ¿Por qué Zapier no sirve para la práctica de este módulo en su plan gratuito?
   - a) Porque no tiene conectores de hoja de cálculo.
   - b) Porque su plan gratuito solo admite flujos de dos pasos y no deja publicar un paso de IA.
   - c) Porque es una prueba de 14 días.
7. Reescribe este *prompt* de un paso para que su respuesta sirva a una condición: "Lee este mensaje y
   dime qué te parece".
8. El paso con LLM devuelve un día `Aceptable.` en lugar de `aceptable`. ¿Qué pasa en el flujo y qué dos
   defensas lo evitan?
9. Tu empresa ya tiene contrato con un proveedor de modelos. ¿Usarías la IA incluida en la plataforma o
   tu cuenta con una clave? ¿Por qué?
10. Tu flujo no tiene ninguna ejecución en el historial, aunque has rellenado el formulario tres veces.
    ¿Dónde buscas el problema? Di dos causas posibles.
11. Un flujo redacta con IA la respuesta a cada pregunta de un cliente y la envía. ¿Dónde pondrías un
    punto de control y de qué forma?
12. ¿Cuándo no pondrías un punto de control humano?
13. En la práctica, ¿por qué el filtro de la ruta de error comprueba que la respuesta contiene
    `decision: aceptable`, `decision: revisar` o `decision: rechazar`, y no solo que no está vacía?

### Reto

Diseña, sin construirlo, un segundo flujo para *El Bestiario*: cada día, busca en la pestaña Revisión
las propuestas que tú has marcado como `aprobada` y, para cada una, prepara con un paso de IA un
borrador de ficha con la [plantilla de ficha](../../../proyectos/el-bestiario/criaturas/_plantilla.md).
Dibuja el disparador, los pasos, la ruta de error y el punto de control, y escribe el *prompt* del paso
con IA. Piensa qué pasa con la `tradicion` de la ficha si la fuente de la propuesta no es fiable. Si
quieres construirlo, el plan gratuito de Make admite dos escenarios activos.

## Resumen

- Una tarea se automatiza si se repite, empieza con un suceso, sus pasos se pueden escribir, usa datos
  digitales y tolera un error que alguien revisa.
- Un flujo tiene disparador, pasos y acciones; las plataformas solo cambian los nombres y la forma de
  cobrar.
- Un paso con LLM es un *prompt* fijo con formato cerrado, y el flujo comprueba su respuesta.
- Avisos, reintentos y rutas de error para los fallos; un punto de control antes de lo irreversible.

## Siguiente lección

[Módulo 6. Uso responsable](../06-uso-responsable/README.md)

## Soluciones

1. **La a, sí; la b, no.** La a cumple los cinco criterios: se repite, empieza cuando llega el correo,
   sus pasos se pueden escribir, la factura es digital y un error lo detecta la revisión mensual. La b
   falla el primero (se hace una vez al año) y el tercero (no hay pasos que escribir: es una decisión de
   criterio). Lo explica [Qué tareas se pueden automatizar](01-que-tareas-se-pueden-automatizar.md).
2. **Una tarea programada.** Es un solo encargo al *chatbot* que se repite a una hora fija. Una
   automatización haría falta si hubiera que unir varias aplicaciones con pasos fijos, y un agente si el
   encargo exigiera decidir los pasos sobre la marcha. Lo explica
   [Qué tareas se pueden automatizar](01-que-tareas-se-pueden-automatizar.md).
3. **Disparador:** una respuesta nueva en el formulario de reclamaciones. **Paso:** un paso con LLM que
   devuelve la urgencia, de una lista cerrada. **Acción:** crear una tarea para el equipo, con la urgencia
   y la reclamación. Lo explica [Disparadores, pasos y acciones](02-disparadores-pasos-y-acciones.md).
4. **"Enfadado" no puede ser un disparador**, porque la plataforma no sabe reconocerlo. El disparador es
   "un correo nuevo de un cliente", y un paso con LLM decide si el cliente está enfadado. Lo explica
   [Disparadores, pasos y acciones](02-disparadores-pasos-y-acciones.md).
5. **1.200 unidades en la que cobra por paso** (4 × 300) **y 300 en la que cobra por ejecución.** Por eso
   el mismo flujo puede caber en un plan gratuito y no en otro. Lo explica
   [Plataformas de flujos](03-plataformas-de-flujos.md).
6. **La b.** La a es falsa: Zapier tiene conectores de hojas de cálculo. La c describe la prueba de n8n,
   no a Zapier, cuyo plan gratuito no caduca. Lo explican
   [Las plataformas de flujos de hoy](04-las-plataformas-de-flujos-de-hoy.md) y
   [El paso con LLM en las plataformas de hoy](06-el-paso-con-llm-en-las-plataformas-de-hoy.md).
7. Una posible respuesta: "Clasifica este mensaje. Responde solo con una palabra: `consulta`, `queja`,
   `pedido` u `otro`. Si no estás seguro, responde `otro`. Mensaje: {texto}". Lo importante es la lista
   cerrada de valores y la salida para la duda. Lo explica [Un paso con LLM](05-un-paso-con-llm.md).
8. **La condición que esperaba `aceptable` no se cumple**, y la propuesta sigue por otra ruta o se
   pierde. Las defensas: pedir en el *prompt* los valores exactos, en minúsculas y sin puntos, y
   comprobar la respuesta con una condición que mande lo que no está en la lista a una ruta de error.
   Lo explican [Un paso con LLM](05-un-paso-con-llm.md) y
   [Cuando el flujo falla](07-cuando-el-flujo-falla.md).
9. **Tu cuenta con una clave.** Los datos van al proveedor con el que la empresa tiene un contrato y unas
   condiciones revisadas, y el uso del modelo se paga en una sola factura. La IA incluida es más sencilla
   para aprender y para flujos personales. Lo explica
   [El paso con LLM en las plataformas de hoy](06-el-paso-con-llm-en-las-plataformas-de-hoy.md).
10. **En el disparador**, porque si no hay ninguna ejecución, el flujo nunca se puso en marcha. Causas
    posibles: el flujo no está activado, vigila otra hoja o pestaña, la conexión con tu cuenta ha
    caducado o las respuestas no están donde mira el disparador. Lo explica
    [Cuando el flujo falla](07-cuando-el-flujo-falla.md).
11. **Antes de enviar**, porque la respuesta llega a otra persona y no se puede recuperar. La forma más
    sencilla: que el flujo deje la respuesta como borrador para que alguien la revise y la envíe. Lo
    explica [El punto de control humano en un flujo](08-el-punto-de-control-humano-en-un-flujo.md).
12. **En acciones que solo te afectan a ti y se pueden deshacer**, como apuntar algo en tu propia hoja, o
    cuando hay tantos casos que nadie los revisaría de verdad: entonces es mejor una hoja de revisión o
    una muestra. Lo explica
    [El punto de control humano en un flujo](08-el-punto-de-control-humano-en-un-flujo.md).
13. **Porque el modelo puede responder algo con texto pero fuera del formato**, como
    `decision: depende de la fuente`. Una respuesta no vacía no garantiza que la decisión sea uno de los
    tres valores que entiende el resto del flujo. Lo explica el paso 3 de la
    [práctica](09-crea-tu-automatizacion.md).
