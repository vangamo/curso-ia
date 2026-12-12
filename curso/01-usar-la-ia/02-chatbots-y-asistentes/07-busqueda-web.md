---
id: 01-02-07
titulo: 'Búsqueda web'
parte: 01
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-01-07]
volatilidad: estable
revisado: 2026-12
---

# Búsqueda web

## Qué vas a aprender

- Qué problema resuelve que un *chatbot* busque en internet antes de responder.
- Cómo se usa vista desde fuera y cómo leer sus fuentes.
- Cuándo conviene pedírsela, cuándo sobra y qué errores no evita.

## La idea clave

Con la **[búsqueda web](../../glosario.md#b)**, el *chatbot* consulta páginas de internet y responde
apoyándose en ellas, con enlaces a las fuentes. No le da saber nuevo al modelo: le pone delante
información actual que puedes comprobar.

## Explicación

### El problema: el modelo sabe lo que sabía cuando lo entrenaron

Un modelo aprende de los textos con los que se entrenó, que llegan hasta una
**[fecha de corte](../../glosario.md#f)**. De lo que pasó después no sabe nada. Y de lo que sí
sabe, no guarda la página de donde lo sacó: guarda patrones. Por eso, cuando le preguntas por algo
reciente, poco conocido o muy preciso, puede contestar con total seguridad algo que suena bien y es
falso, como viste en la lección [Alucinaciones](../01-que-es-la-ia-hoy/07-alucinaciones.md).

La búsqueda web ataca los dos problemas: trae información posterior a la fecha de corte y deja a la
vista de dónde sale cada dato.

### Cómo funciona vista desde fuera

Cómo se hace por dentro es tema de la Parte VI del curso. Desde fuera, el proceso tiene tres pasos:

1. **Decidir si buscar.** El *chatbot* decide si tu pregunta lo necesita, o lo decides tú activando
   la búsqueda. "¿Qué tiempo hace hoy en Bilbao?" la necesita; "explícame qué es un adverbio", no.
2. **Buscar y leer.** Lanza una o varias búsquedas, abre algunas páginas y toma de ellas los
   fragmentos que vienen al caso.
3. **Responder citando.** Escribe la respuesta con esos fragmentos en el contexto y marca de dónde
   sale cada parte, con enlaces o con números que llevan a la lista de fuentes.

Es el mismo mecanismo que ya conoces: dar al modelo la información que le falta. La diferencia es
que esta vez la busca el *chatbot* en lugar de pegarla tú.

### Cómo leer una respuesta con fuentes

Una respuesta con enlaces parece más fiable, pero los enlaces solo ayudan si los miras. Fíjate en
tres cosas:

- **Qué fuentes son.** No es lo mismo el boletín oficial que un foro o una página que copia a otra.
  El *chatbot* no siempre elige las mejores.
- **Si la fuente dice lo que el *chatbot* dice que dice.** El modelo puede resumir mal, mezclar dos
  páginas o añadir un detalle que no está en ninguna. Abre al menos la fuente del dato que más te
  importa.
- **De cuándo es.** Una página antigua puede estar bien posicionada y desactualizada.

Lo que la búsqueda cambia es que ahora **puedes** comprobarlo. Lo que no cambia es que tienes que
hacerlo cuando el dato importa. En la lección
[Qué puede y qué no puede hacer un LLM](../01-que-es-la-ia-hoy/08-que-puede-y-que-no-puede-hacer-un-llm.md)
viste que el modelo sirve para transformar información, no como fuente. Con la búsqueda web, la
fuente es la página, no el *chatbot*.

### Lo que la búsqueda no arregla

- **Preguntas sin respuesta en internet.** Si preguntas por _El Bestiario_, la búsqueda no
  encontrará nada útil, porque es un mundo inventado para este curso. Puede incluso traer páginas
  sobre otros bestiarios y empeorar la respuesta.
- **Información detrás de un registro o de un muro de pago.** El *chatbot* solo lee lo que está
  abierto.
- **Temas donde la red está llena de errores.** Si las páginas más visibles se equivocan, la
  respuesta también.

## Ejemplos

### En el proyecto conductor

Pregúntale a un *chatbot* con la búsqueda activada qué dicen las fuentes antiguas sobre el
basilisco. Encontrará enciclopedias y textos sobre Plinio el Viejo, y la respuesta vendrá con
enlaces. Si después le preguntas por el basilisco "de _El Bestiario_", la búsqueda ya no ayuda: el
canon no está en internet, y la respuesta buena sale de darle el documento, como verás en la
práctica del módulo.

### En el mundo real

Una persona que va a viajar pregunta qué documentación necesita para entrar en un país. El *chatbot*
busca, responde con los requisitos y enlaza la página oficial del ministerio. Ella abre el enlace y
comprueba la fecha de actualización antes de reservar.

### Contraejemplo o caso límite

Alguien pide "las últimas cifras de paro" y el *chatbot* responde con un dato enlazado a un artículo
de prensa de hace un año que estaba muy bien posicionado. La respuesta tiene fuente, pero no es la
última. Pedir "según la fuente oficial más reciente, e indica la fecha del dato" habría evitado el
error.

## Pruébalo

Calcula unos 5 minutos. Funciona con el plan gratuito de casi cualquier *chatbot*.

1. Pregunta algo que haya pasado esta semana, como el resultado de un partido o una noticia.
2. Mira si el *chatbot* ha buscado: ¿hay enlaces o una lista de fuentes?
3. Abre la fuente del dato principal y comprueba que dice lo mismo que la respuesta.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Para información reciente: noticias, precios, horarios, normas que cambian.
- Para datos concretos que vas a usar o a citar, porque podrás comprobar la fuente.
- Para empezar a investigar un tema y reunir enlaces que luego leerás tú.

**Cuándo no:**

- Para tareas que no necesitan datos de fuera, como reescribir un texto o explicar un concepto
  estable: la búsqueda solo añade tiempo y ruido.
- Para preguntas sobre tus propios documentos: dáselos, no los va a encontrar en internet.
- Como sustituto de la fuente original cuando el dato tiene consecuencias legales, médicas o
  económicas: léela tú.

## Resumen

- El modelo solo sabe lo que aprendió hasta su fecha de corte, y no guarda de dónde lo sacó.
- La búsqueda web le da páginas actuales como contexto y deja las fuentes a la vista.
- Las fuentes solo ayudan si compruebas que existen, que son buenas y que dicen lo mismo.
- No arregla preguntas sin respuesta en internet ni temas donde la red se equivoca.

## Siguiente lección

[La búsqueda web en los chatbots de hoy](08-la-busqueda-web-en-los-chatbots-de-hoy.md)
