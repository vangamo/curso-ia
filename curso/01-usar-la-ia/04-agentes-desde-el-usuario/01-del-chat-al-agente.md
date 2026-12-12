---
id: 01-04-01
titulo: 'Del chat al agente'
parte: 01
modulo: 04
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-01-08]
volatilidad: estable
revisado: 2026-12
---

# Del chat al agente

## Qué vas a aprender

- En qué se diferencia un agente de un *chatbot* que responde a tus preguntas.
- Dónde has visto ya agentes en los módulos anteriores, aunque no los llamaras así.
- Cómo reconocer, ante una tarea, si te basta con un chat o necesitas un agente.

## La idea clave

Un chat te da una respuesta por cada mensaje que escribes. Un **[agente](../../glosario.md#a)**
recibe un encargo y da varios pasos seguidos por su cuenta, cada uno a partir del resultado del
anterior, hasta que cree que ha terminado. La diferencia no es el modelo, sino quién decide el
siguiente paso: en el chat, tú; en el agente, él.

## Explicación

### Un chat responde; un agente trabaja

Piensa en dos formas de pedir ayuda a un compañero. En la primera, le haces una pregunta, te contesta,
lees la respuesta y decides qué preguntarle después. En la segunda, le dices "prepárame una comparativa
de los tres proveedores para el lunes" y te olvidas. Él busca la información, la ordena, se da cuenta de
que le falta un precio, vuelve a buscarlo y te entrega el documento.

La primera forma es un chat. La segunda es un agente. En el chat, cada paso depende de ti: el modelo
responde y se para. En el agente, el modelo decide qué hacer a continuación, lo hace, mira lo que ha
conseguido y vuelve a decidir. Tú solo intervienes al principio, con el encargo, y al final, con la
revisión, o cuando el agente te pregunta algo por el camino.

### Del chat al agente, en tres escalones

No hay un salto brusco entre un chat y un agente, sino tres escalones:

| Escalón | Qué hace | Quién decide el siguiente paso | Ejemplo |
| --- | --- | --- | --- |
| **Chat** | Responde con lo que sabe y con lo que le das en el contexto | Tú, en cada mensaje | Pedir que reescriba un párrafo |
| **Chat con herramientas** | Antes de responder, usa una herramienta, como buscar en internet, y responde con el resultado | El modelo decide si usa una herramienta, pero solo para esa respuesta | Preguntar el horario de un museo |
| **Agente** | Encadena muchas acciones con herramientas, revisa lo que consigue y sigue hasta cumplir el encargo | El modelo, durante toda la tarea | Preparar un informe a partir de veinte fuentes |

El segundo escalón ya lo conoces. En la lección
[Qué puede y qué no puede hacer un LLM](../01-que-es-la-ia-hoy/08-que-puede-y-que-no-puede-hacer-un-llm.md)
viste que el *chatbot* añade **[herramientas](../../glosario.md#h)** al modelo: buscar en internet,
leer documentos, ejecutar código. Una herramienta es lo que permite al modelo actuar fuera del texto.
El agente es lo que ocurre cuando el modelo usa esas herramientas una y otra vez, por su cuenta, para
un mismo objetivo.

### Ya has usado agentes

En el Módulo 2 viste dos funciones que funcionan como agentes:

- La **[investigación profunda](../02-chatbots-y-asistentes/11-investigacion-profunda.md)** hace un
  plan, lanza muchas búsquedas, decide qué buscar después según lo que encuentra y entrega un
  informe. Es un agente especializado en investigar.
- Las **[tareas programadas](../02-chatbots-y-asistentes/19-tareas-programadas.md)** ejecutan un
  encargo a una hora fijada, sin que estés delante. Cuando ese encargo necesita varios pasos, quien
  lo ejecuta es un agente.

Este módulo generaliza esas dos ideas: un agente puede trabajar en el navegador, en un ordenador o con
programas, puede repartir el trabajo entre varios agentes y puede tardar horas. Pero siempre funciona
igual por dentro, con dos bucles que verás en las dos lecciones siguientes.

### Qué cambia para ti

Pasar del chat al agente cambia tu papel:

- **Escribes encargos, no preguntas.** Un buen encargo dice qué quieres conseguir, con qué
  información y cómo sabrás que está bien hecho. Las piezas de un *prompt* del
  [Módulo 3](../03-prompting-de-usuario/01-anatomia-de-un-buen-prompt.md) siguen valiendo, y la tarea
  pesa más que nunca.
- **Revisas el resultado, no cada respuesta.** No ves cada paso con la misma atención. Por eso
  necesitas saber qué mirar al final y cuándo interrumpir.
- **Delegas acciones, no solo texto.** Un agente puede rellenar un formulario, mover un archivo o
  enviar un mensaje. Eso es muy útil y también arriesgado: lo verás en la lección
  [Autonomía y control](04-autonomia-y-control.md).
- **Esperas.** Un agente tarda minutos u horas. Mientras trabaja, puedes hacer otra cosa.

## Ejemplos

### En el proyecto conductor

En el Módulo 3 generaste fichas de criatura de una en una: escribías el *prompt*, leías la ficha, la
comparabas con el canon y corregías. Eso es un chat, y tú hacías de director. Si le pidieras a un agente
"genera las fichas de tres criaturas del folclore finlandés, comprueba cada rasgo en una fuente y
descarta las que no tengan fuente", sería él quien buscaría las candidatas, generaría cada ficha,
comprobaría las fuentes y repetiría con otra criatura si una no pasa el filtro. En la práctica de este
módulo harás algo parecido a lo grande: la guía completa del mundo de *El Bestiario*.

### En el mundo real

Una responsable de compras tiene que renovar el contrato de limpieza de la oficina. Con un chat, le
pregunta qué cláusulas revisar, después le pide un correo modelo y después un cuadro comparativo, y
copia y pega entre unas respuestas y otras. Con un agente, le da los tres presupuestos y el contrato
actual y le encarga: "Compara los tres presupuestos con el contrato actual, señala las diferencias de
precio y de servicio y prepara un borrador de correo para el proveedor elegido". El agente lee los
documentos, hace los cálculos, prepara el cuadro y redacta el correo. Ella revisa el resultado y envía
el correo cuando lo ha comprobado.

### Contraejemplo o caso límite

Alguien pide a un agente que le traduzca un párrafo. El agente abre un plan, busca un glosario en
internet, traduce, revisa la traducción y la entrega cinco minutos después. Un chat lo habría hecho en
cinco segundos, con el mismo resultado y gastando mucha menos cuota de uso. Que una tarea se pueda dar a
un agente no significa que convenga: si cabe en una respuesta, el chat es mejor.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Cuando la tarea necesita varios pasos y cada uno depende del anterior: buscar, leer, comparar,
  escribir.
- Cuando el agente tiene que usar herramientas muchas veces, como consultar varias fuentes o rellenar
  varios formularios.
- Cuando puedes describir bien cómo será el resultado final y comprobarlo al terminar.

**Cuándo no:**

- Cuando la tarea cabe en una respuesta: una pregunta, una reescritura, una traducción.
- Cuando quieres decidir tú cada paso, porque el resultado depende de tu criterio en cada momento.
- Cuando no sabrías comprobar el resultado. Un agente puede trabajar mucho y equivocarse al principio.

## Resumen

- Un chat responde una vez por mensaje; un agente da varios pasos por su cuenta para cumplir un
  encargo.
- Entre los dos está el chat con herramientas, que usa una herramienta para una sola respuesta.
- La investigación profunda y las tareas programadas del Módulo 2 ya funcionan como agentes.
- Con un agente escribes encargos, revisas resultados, delegas acciones y esperas.

## Siguiente lección

[El bucle interno: observar, razonar, actuar](02-el-bucle-interno-observar-razonar-actuar.md)
