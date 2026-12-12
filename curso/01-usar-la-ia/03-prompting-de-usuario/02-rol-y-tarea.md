---
id: 01-03-02
titulo: 'Rol y tarea'
parte: 01
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-03-01]
volatilidad: estable
revisado: 2026-12
---

# Rol y tarea

## Qué vas a aprender

- Qué aporta darle un rol al modelo y cuándo no aporta nada.
- Cómo escribir una tarea concreta, con un verbo claro y un criterio de éxito.
- Por qué conviene pedir una sola tarea en cada mensaje.

## La idea clave

El **rol** dice desde qué punto de vista tiene que responder el modelo, y la
**tarea**, qué tiene que hacer exactamente. Un rol ayuda cuando la tarea admite muchos enfoques. Una
tarea bien escrita lleva un verbo concreto, un resultado que se pueda reconocer y, si importa, para
quién es.

## Explicación

### El rol: elegir un punto de vista

Un modelo ha aprendido de textos escritos por médicos, abogados, profesores, vendedores y adolescentes.
Si no le das un rol, responde con una voz media de todos ellos: correcta, neutra y genérica. El rol
le indica qué parte de lo que sabe tiene que usar y con qué tono.

"Actúa como profesor de primaria" no da al modelo conocimientos que no tenga. Lo que cambia es la
selección: qué ejemplos elige, qué palabras evita, qué da por sabido y qué explica.

Un rol útil tiene tres características:

- **Es concreto.** "Eres un experto" no orienta casi nada. "Eres un técnico de prevención de riesgos
  laborales que revisa la documentación de obras pequeñas" sí.
- **Encaja con la tarea.** Si pides una revisión legal, el rol de abogado ayuda. Si pides una lista de
  la compra, sobra.
- **Puede ser el del lector, no el del autor.** A veces es más útil decir para quién es la respuesta
  que quién la escribe: "Explícalo para alguien que nunca ha usado una hoja de cálculo".

El rol no es una garantía. "Eres un médico" no convierte la respuesta en un diagnóstico fiable, y
puede dar a un error un tono de autoridad que no merece. Lo que viste sobre
[alucinaciones](../01-que-es-la-ia-hoy/07-alucinaciones.md) sigue valiendo con cualquier rol.

### La tarea: qué hacer y cuándo está bien hecho

La tarea es la única pieza que no puede faltar. Una tarea bien escrita tiene:

1. **Un verbo concreto.** "Resume", "clasifica", "corrige la ortografía", "propón tres títulos",
   "compara". Evita los verbos vagos, como "ayúdame con", "mira" o "haz algo con".
2. **El objeto sobre el que se trabaja.** "Este informe", "los comentarios de clientes que pego
   abajo", "el kappa".
3. **Un criterio de éxito**, cuando importa: qué tiene que conseguir el resultado. "Que un cliente sin
   formación técnica entienda por qué ha subido la factura" es un criterio. "Que quede bien" no lo es.

Compara dos tareas:

| Vaga | Concreta |
| --- | --- |
| Ayúdame con este correo | Reescribe este correo para que sea más breve y mantenga las tres fechas que cita |
| Dame ideas para la reunión | Propón cinco temas para la reunión de equipo del lunes, ordenados por urgencia |
| Revisa este texto | Señala las frases de este texto que un lector no técnico no entendería, sin corregirlas |

### Una tarea por mensaje

Si en un mismo mensaje pides resumir un informe, traducirlo, sacar las cifras clave y proponer un
título, el modelo hará las cuatro cosas, pero cada una peor que si la pidieras sola. Además, si una
sale mal, no sabrás cuál de las instrucciones ha fallado.

Cuando una tarea tiene varias partes, tienes dos opciones:

- **Pedirlas en mensajes seguidos**, dentro de la misma conversación, revisando cada resultado antes
  de pasar al siguiente.
- **Numerarlas en un solo mensaje**, si son cortas y no dependen unas de otras: "Haz estas tres cosas:
  1…, 2…, 3…". La numeración ayuda al modelo a no saltarse ninguna.

### Rol y tarea en las instrucciones guardadas

En la lección [Instrucciones personalizadas](../02-chatbots-y-asistentes/03-instrucciones-personalizadas.md)
viste que en las instrucciones de tu cuenta va lo que vale siempre. Un rol estable, como "soy abogado
laboralista", puede ir ahí o en un proyecto. La tarea, casi nunca: cambia en cada conversación y va en
el mensaje.

## Ejemplos

### En el proyecto conductor

Para _El Bestiario_ no es lo mismo el rol de "redactor del bestiario" que el de "director de juego que
prepara una partida". Con el mismo contexto sobre el cuélebre, el primero escribe una descripción fiel
a la tradición; el segundo propone cómo usarlo en una aventura, dónde esconder su tesoro y cómo
podrían vencerlo los jugadores. Los dos son útiles, pero para tareas distintas. Si no eliges el rol, el
modelo mezcla los dos enfoques.

La tarea también cambia el resultado. "Háblame del cuélebre" da un texto largo y disperso. "Escribe la
descripción del cuélebre para el bestiario, usando solo los rasgos del folclore asturiano" da un párrafo
que se puede usar.

### En el mundo real

Un jefe de proyecto pide: "Mira este acta y dime qué piensas". Recibe un comentario general. Lo
reescribe así: "Eres el responsable de calidad de la empresa. Revisa esta acta y lista los acuerdos
que no tienen un responsable o una fecha asignados". El rol orienta la revisión, el verbo es concreto y
el criterio de éxito está claro: una lista de acuerdos incompletos que puede reenviar.

### Contraejemplo o caso límite

Una persona escribe: "Eres el mejor redactor del mundo, con veinte años de experiencia y varios premios.
Escribe un buen texto sobre nuestra empresa". El rol es largo y no aporta nada concreto, y la tarea es
vaga: no dice qué texto, para quién ni con qué fin. Los elogios al modelo no mejoran el resultado; una
tarea concreta, sí.

## Pruébalo

Calcula unos 5 minutos con cualquier *chatbot*.

1. Pide "Explícame qué es la inflación" en una conversación nueva.
2. En otra conversación, pide lo mismo con un rol de lector: "Explícame qué es la inflación como si se
   lo contaras a un niño de diez años".
3. En una tercera, añade una tarea concreta: "Explica qué es la inflación en tres frases, con un
   ejemplo sobre el precio del pan, para un niño de diez años".
4. Compara las tres respuestas. ¿Qué ha cambiado con el rol y qué con la tarea concreta?

## Cuándo sí / cuándo no

**Cuándo sí:**

- Rol: cuando la tarea admite enfoques muy distintos según quién la haga o para quién sea.
- Tarea concreta: siempre. Si no puedes escribirla, aún no sabes qué quieres pedir.
- Separar tareas: cuando son más de dos o dependen unas de otras.

**Cuándo no:**

- Rol: en preguntas de dato o en tareas mecánicas, como traducir o corregir la ortografía.
- No uses el rol para dar autoridad a una respuesta que tienes que comprobar.

## Resumen

- El rol elige un punto de vista y un tono; no da al modelo conocimientos nuevos.
- Un rol útil es concreto, encaja con la tarea y a veces describe al lector, no al autor.
- Una buena tarea tiene un verbo concreto, un objeto y, si importa, un criterio de éxito.
- Pide una tarea por mensaje, o numéralas si son cortas e independientes.

## Siguiente lección

[Contexto](03-contexto.md)
