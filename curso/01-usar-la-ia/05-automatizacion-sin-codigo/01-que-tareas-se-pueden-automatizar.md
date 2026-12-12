---
id: 01-05-01
titulo: 'Qué tareas se pueden automatizar'
parte: 01
modulo: 05
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-02-19, 01-04-01]
volatilidad: estable
revisado: 2026-12
---

# Qué tareas se pueden automatizar

## Qué vas a aprender

- Con qué cinco criterios reconoces una tarea que se puede automatizar con IA.
- Qué parte de una tarea pone la IA y qué parte resuelve una automatización sin ella.
- En qué se diferencia una automatización de una tarea programada y de un agente.

## La idea clave

Una tarea se puede automatizar cuando se repite, empieza con un suceso que se reconoce, sigue pasos que
puedes escribir, trabaja con datos digitales y tolera un error que alguien revisa. La IA añade algo
nuevo: los pasos en los que antes había que leer y decidir, como clasificar un mensaje o resumir un
documento.

## Explicación

Todos tenemos tareas que hacemos sin pensar: copiar los datos de un correo a una hoja de cálculo,
avisar a alguien cuando llega un documento, ordenar las facturas del mes. Una
**[automatización](../../glosario.md#a)** es un conjunto de pasos fijos que un programa hace por ti
cada vez que ocurre algo. No tienes que programarla: en este módulo la construirás en una plataforma
visual, arrastrando piezas.

Antes de construir nada, hay que elegir bien qué automatizar. Una automatización mal elegida cuesta
más tiempo del que ahorra.

### Los cinco criterios

1. **Se repite.** Una tarea que haces una vez al año no compensa el tiempo de montar y vigilar la
   automatización. Una que haces varias veces por semana, sí.
2. **Empieza con un suceso que se reconoce.** Llega un correo de cierta dirección, alguien rellena un
   formulario, aparece un fichero en una carpeta, es lunes a las nueve. Si no sabes decir qué la pone
   en marcha, no se puede automatizar.
3. **Sus pasos se pueden escribir.** Si puedes explicárselos a alguien en una lista, una plataforma
   también puede seguirlos. Si cada vez haces algo distinto según tu intuición, todavía no.
4. **Trabaja con datos digitales.** Correos, formularios, hojas de cálculo, documentos, mensajes. Un
   papel en tu mesa no entra en una automatización hasta que alguien lo escanea.
5. **Tolera un error que alguien revisa.** Toda automatización falla alguna vez, y más si lleva IA. La
   pregunta es qué pasa si se equivoca: si alguien lo nota y lo corrige a tiempo, adelante; si el
   error llega directamente a un cliente o no se puede deshacer, necesitas un punto de revisión, como
   verás en [El punto de control humano en un flujo](08-el-punto-de-control-humano-en-un-flujo.md).

Para decidir, escribe la tarea en una frase con esta forma: **"Cuando pase X, quiero que se haga
Y"**. Si no te sale la frase, falla el criterio 2 o el 3.

### Qué pone la IA

Las automatizaciones existen desde hace décadas, pero solo servían para pasos mecánicos: copiar un
dato, mover un fichero, enviar un aviso. En cuanto un paso exigía leer y decidir, había que hacerlo a
mano. "Si el correo es una queja, pásalo a atención al cliente" no se podía automatizar, porque un
programa no sabía reconocer una queja.

Un modelo de lenguaje sí puede hacer esos pasos dentro de un **[flujo](../../glosario.md#f)**, la
secuencia de pasos de una automatización:

- **Clasificar:** ¿es una queja, una pregunta o un pedido?
- **Extraer datos:** el importe y la fecha de una factura, el nombre y el teléfono de un mensaje.
- **Resumir:** un informe largo en cinco líneas.
- **Redactar un borrador:** la respuesta a una pregunta frecuente, que alguien revisa antes de enviar.

Por eso el criterio 5 importa más con IA: el modelo puede equivocarse al clasificar o inventarse un
dato, como viste en la lección sobre
[alucinaciones](../01-que-es-la-ia-hoy/07-alucinaciones.md).

### Automatización, tarea programada y agente

En los Módulos 2 y 4 has visto dos formas parecidas de delegar trabajo. Conviene no confundirlas:

| | Qué la pone en marcha | Quién decide los pasos | Ejemplo |
| --- | --- | --- | --- |
| [Tarea programada](../02-chatbots-y-asistentes/19-tareas-programadas.md) | Una hora fijada | Tú, en un solo encargo al *chatbot* | "Cada lunes, resúmeme las noticias de mi sector" |
| Automatización | Un suceso o una hora | Tú, de antemano, paso a paso | "Cuando llegue una factura, extrae el importe y apúntalo en la hoja" |
| [Agente](../04-agentes-desde-el-usuario/01-del-chat-al-agente.md) | Tu encargo | El agente, sobre la marcha | "Busca proveedores de embalaje y prepárame una comparativa" |

Una automatización hace siempre lo mismo, en el mismo orden. Esa es su ventaja: es predecible, y si
algo sale mal sabes en qué paso. Un agente se adapta mejor a lo imprevisto, pero es más difícil saber
qué hará. Para una tarea que se repite igual cada vez, una automatización suele ser más barata y más
fiable que un agente.

## Ejemplos

### En el proyecto conductor

En *El Bestiario*, otras personas pueden proponer criaturas nuevas para el canon. Cada propuesta hay
que comprobarla con las reglas de
[Qué no entra en el canon](../../../proyectos/el-bestiario/README.md#qué-no-entra-en-el-canon): que no
sea una figura sagrada de una religión viva, que no venga de una franquicia y que tenga una fuente.
Pasa los cinco criterios:

1. Se repite: llegan propuestas cada semana.
2. Suceso: alguien rellena el formulario "Propón una criatura".
3. Pasos: leer la propuesta, compararla con las reglas, apuntar la decisión.
4. Datos digitales: las respuestas del formulario.
5. Error tolerable: nadie añade una criatura al canon sin que el autor la revise.

La frase queda así: "Cuando alguien proponga una criatura, quiero que se compruebe con las reglas del
canon y se apunte la decisión para que yo la revise". El paso de comparar con las reglas es el que
pone la IA. Este flujo te acompañará en todo el módulo.

### En el mundo real

Una gestoría recibe cada mes cientos de facturas por correo. La tarea pasa los cinco criterios: se
repite, empieza cuando llega un correo con un adjunto, sus pasos son fijos, las facturas son PDF y
un error en un importe lo detecta la revisión mensual. La IA extrae el proveedor, la fecha y el
importe; la automatización los apunta en la hoja del cliente.

### Contraejemplo o caso límite

Una directora quiere automatizar "responder a los correos importantes". Falla el criterio 3: no sabe
escribir qué hace que un correo sea importante ni qué respuesta merece cada uno. Y falla el 5: una
respuesta equivocada llega directamente a otra persona. Aquí la automatización puede hacer una parte
más pequeña: marcar los correos de ciertos remitentes y preparar borradores que ella revisa.

## Pruébalo

Haz una lista de cinco tareas que repitas en tu vida o en tu trabajo. Para cada una, escribe la frase
"Cuando pase X, quiero que se haga Y" y marca qué criterios cumple. Quédate con la que cumpla los
cinco y tenga un paso de leer y decidir: es buena candidata para la práctica del módulo. Calcula unos
10 minutos.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Tareas frecuentes, con un inicio claro y pasos que puedes escribir.
- Pasos de leer y decidir que hoy haces a mano y que alguien puede revisar.

**Cuándo no:**

- Tareas que haces pocas veces, o cada vez de una forma distinta.
- Tareas en las que un error llega a otra persona o no se puede deshacer, salvo con un punto de
  revisión.
- Tareas que piden adaptarse sobre la marcha: ahí encaja mejor un agente.

## Resumen

- Una automatización es un conjunto de pasos fijos que se ejecuta cada vez que ocurre algo.
- Cinco criterios: se repite, empieza con un suceso, sus pasos se pueden escribir, usa datos
  digitales y tolera un error que alguien revisa.
- La IA permite automatizar los pasos de leer y decidir: clasificar, extraer, resumir y redactar.
- Una tarea programada repite un encargo a una hora; un agente decide sus pasos; una automatización
  sigue los pasos que fijaste.

## Siguiente lección

[Disparadores, pasos y acciones](02-disparadores-pasos-y-acciones.md)
