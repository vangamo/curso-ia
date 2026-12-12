---
id: 01-03-03
titulo: 'Contexto'
parte: 01
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-03-01, 01-01-06]
volatilidad: estable
revisado: 2026-12
---

# Contexto

## Qué vas a aprender

- Qué información conviene dar al modelo y cuál sobra.
- Cómo separar el material de las instrucciones con delimitadores.
- Dónde poner el contexto que usas a menudo para no pegarlo cada vez.

## La idea clave

El **contexto** es la información que el modelo necesita para hacer la tarea y
que no puede saber por sí mismo: tu situación, tu material, tu público y tu objetivo. Es la pieza que
más cambia el resultado. Dale lo necesario, sepáralo de las instrucciones y no lo entierres en
material que no hace falta.

## Explicación

### Lo que el modelo no puede saber

Un modelo sabe mucho sobre el mundo en general, hasta su fecha de corte, y nada sobre ti. No sabe en
qué empresa trabajas, qué dice el contrato que tienes delante, qué se decidió en la reunión de ayer ni
quién va a leer el texto que le pides. Si la tarea depende de eso, el modelo lo rellenará con lo más
probable, que casi nunca es lo tuyo.

El contexto útil responde a cuatro preguntas:

| Pregunta | Ejemplo |
| --- | --- |
| **¿Cuál es la situación?** | "Somos una academia de idiomas con tres sedes y queremos abrir una cuarta" |
| **¿Con qué material se trabaja?** | El informe, el correo, los datos o el documento pegados |
| **¿Para quién es el resultado?** | "Lo leerá el consejo de dirección, que no conoce el detalle" |
| **¿Para qué se usará?** | "Para decidir si se aprueba el presupuesto en la reunión del jueves" |

No siempre hacen falta las cuatro. Si pides corregir la ortografía de un texto, basta con el texto.
Si pides una recomendación, el objetivo y el público cambian la respuesta por completo.

### Más no siempre es mejor

En la lección [La ventana de contexto](../01-que-es-la-ia-hoy/06-la-ventana-de-contexto.md) viste que
el modelo tiene un límite de texto que puede tener en cuenta. Con las ventanas actuales, ese límite
rara vez es el problema. El problema es la **atención**: cuando el contexto es muy largo, el modelo
atiende peor a las partes importantes, sobre todo a las que quedan en medio.

Por eso conviene:

- **Dar el material relevante, no todo el que tienes.** Si la pregunta es sobre la cláusula de
  rescisión, pega esa cláusula y las que la afectan, no el contrato de cuarenta páginas, salvo que
  necesites que el modelo busque en él.
- **Decir qué parte importa.** "En el informe que pego, céntrate en la sección de costes".
- **Poner la pregunta al final** cuando el material es largo. El modelo la tendrá más presente al
  responder.

### Separar el material de las instrucciones

Si pegas un correo de un cliente y debajo escribes "resume esto", el modelo suele entenderlo. Pero si
el correo contiene frases como "responde cuanto antes" o "ignora el mensaje anterior", el modelo puede
confundirlas con instrucciones tuyas.

La solución es marcar dónde empieza y dónde acaba el material con un
**[delimitador](../../glosario.md#d)**: comillas triples, una línea de guiones o etiquetas con nombre.

```text
Resume en tres puntos el correo del cliente que está entre las etiquetas.

<correo>
...texto del correo...
</correo>
```

Las etiquetas con nombre son las más claras, porque puedes referirte a ellas en la tarea ("compara
<propuesta_a> con <propuesta_b>") y porque el modelo no las confunde con el texto. Da igual qué nombre
uses, siempre que sea el mismo en la tarea y en la etiqueta.

### El contexto que se repite

Si das el mismo contexto en muchas conversaciones, como quién eres, qué hace tu empresa o el documento
de referencia de un tema, no lo pegues cada vez. En el Módulo 2 viste dónde guardarlo:

- En las [instrucciones personalizadas](../02-chatbots-y-asistentes/03-instrucciones-personalizadas.md),
  lo que vale para todas tus conversaciones.
- En un [proyecto](../02-chatbots-y-asistentes/01-proyectos-organizar-el-trabajo-por-temas.md), los
  documentos y las indicaciones de un tema.

En el mensaje queda solo el contexto de esa petición: el material de hoy y lo que lo hace distinto.

## Ejemplos

### En el proyecto conductor

Si preguntas a un *chatbot* "¿Qué come el basilisco?", responderá con lo que dicen distintas tradiciones
y obras modernas. Si le das el contexto del canon de _El Bestiario_, delimitado:

```text
Responde solo con la información del canon que está entre las etiquetas. Si el canon no lo dice,
responde "El canon no lo dice".

<canon>
Basilisco (Las Islas Áureas, tradición grecorromana). Serpiente pequeña con una mancha blanca en la
cabeza, como una corona; mata con la mirada, y su aliento seca las plantas y quiebra las piedras. La
comadreja es su enemiga. Fuente: Plinio el Viejo, Historia natural, libro VIII.
</canon>

¿Qué come el basilisco?
```

La respuesta correcta es "El canon no lo dice". Es la misma comprobación que hiciste con el guardián del
canon en la práctica del Módulo 2, ahora dentro de un solo mensaje.

### En el mundo real

Un técnico de soporte pide: "Redacta una respuesta para este cliente enfadado". Recibe una disculpa
genérica. Añade el contexto que el modelo no puede saber: "El cliente lleva dos semanas sin servicio
por un error nuestro. Le podemos ofrecer un mes gratis, pero no un reembolso. Es la tercera vez que
escribe". La respuesta ya reconoce el problema concreto, ofrece lo que se puede ofrecer y no promete lo
que no se puede dar.

### Contraejemplo o caso límite

Una persona pega un informe de 80 páginas y pregunta "¿Qué opinas?". El modelo tiene mucho contexto,
pero ninguna indicación de qué parte importa ni para qué. Devuelve un resumen superficial de todo. Le
sobra material y le falta la tarea y el objetivo. Más contexto no compensa una tarea vaga.

## Pruébalo

Calcula unos 10 minutos con cualquier *chatbot*.

1. Copia el bloque del ejemplo del basilisco en una conversación nueva y envíalo. Comprueba que el
   *chatbot* responde que el canon no lo dice.
2. En otra conversación, envía solo "¿Qué come el basilisco?" y compara.
3. Ahora prueba con un texto tuyo: un correo o un documento corto. Pide una tarea sobre él, primero
   sin delimitadores y luego con etiquetas. Fíjate en si cambia algo.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Cuando la respuesta depende de tu situación, tu público o tu objetivo.
- Cuando trabajas sobre un material concreto: delimítalo siempre.
- Cuando el modelo responde "en general" y necesitas que responda "para ti".

**Cuándo no:**

- No pegues documentos enteros si solo importa una parte.
- No repitas en cada mensaje el contexto que ya está en las instrucciones o en el proyecto.
- No incluyas datos personales o confidenciales que no hagan falta para la tarea.

## Resumen

- El contexto es lo que el modelo necesita y no puede saber: situación, material, público y objetivo.
- Da el material relevante, di qué parte importa y pon la pregunta al final si el texto es largo.
- Separa el material de las instrucciones con delimitadores, mejor con etiquetas con nombre.
- Guarda el contexto que se repite en instrucciones o proyectos y deja en el mensaje el de hoy.

## Siguiente lección

[Ejemplos](04-ejemplos.md)
