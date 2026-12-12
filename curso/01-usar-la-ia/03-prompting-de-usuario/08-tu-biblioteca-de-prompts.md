---
id: 01-03-08
titulo: 'Tu biblioteca de prompts'
parte: 01
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-03-01]
volatilidad: estable
revisado: 2026-12
---

# Tu biblioteca de prompts

## Qué vas a aprender

- Cómo convertir un *prompt* que funciona en una plantilla reutilizable.
- Dónde guardar tus plantillas y cómo organizarlas para encontrarlas.
- Cómo mantener la biblioteca para que no se quede vieja.

## La idea clave

Un *prompt* que te ha costado varias vueltas mejorar vale demasiado para perderlo en el historial.
Conviértelo en una **[plantilla de *prompt*](../../glosario.md#p)**, con huecos para lo que cambia
cada vez, y guárdalo en tu **[biblioteca de *prompts*](../../glosario.md#b)**: una colección
ordenada de plantillas que ya sabes que funcionan.

## Explicación

### De *prompt* a plantilla

Un *prompt* que funciona tiene partes fijas, que valen para cualquier caso, y partes que cambian cada
vez. Para convertirlo en plantilla, sustituye las partes que cambian por **huecos** con un nombre claro
entre corchetes:

```text
Eres el responsable de atención al cliente de [EMPRESA]. Redacta una respuesta al correo del cliente
que está entre las etiquetas. El cliente tiene razón en [QUÉ TIENE RAZÓN]. Podemos ofrecerle
[QUÉ PODEMOS OFRECER], pero no [QUÉ NO PODEMOS OFRECER].

Responde de usted, en un máximo de cinco frases, sin promesas de plazos.

<correo>
[CORREO DEL CLIENTE]
</correo>
```

Al usarla, copias la plantilla, rellenas los huecos y la envías. Los huecos te obligan a dar cada vez
el contexto que importa, y las partes fijas mantienen el rol, la tarea y el formato que ya probaste.

Tres consejos:

- **Usa nombres de hueco que expliquen qué va dentro.** `[QUÉ PODEMOS OFRECER]` es más claro que
  `[X]`, y dentro de seis meses lo agradecerás.
- **Deja fuera de los huecos lo que no cambia.** Si el tono es siempre el mismo, no lo conviertas en
  un hueco.
- **Incluye los ejemplos en la plantilla** si los necesita: son parte de lo que la hace funcionar.

### Qué guardar junto a cada plantilla

Una plantilla sola no basta. Guarda con ella:

| Campo | Para qué sirve |
| --- | --- |
| **Nombre** | Encontrarla: "Respuesta a reclamación con compensación" |
| **Para qué sirve** | Saber cuándo usarla, en una frase |
| **La plantilla** | Con sus huecos |
| **Un ejemplo de resultado bueno** | Comprobar que sigue funcionando |
| **Notas** | Con qué modelo la probaste, qué falla a veces, cuándo la revisaste |

El ejemplo de resultado es el más olvidado y el más útil. Los modelos cambian, y una plantilla que
funcionaba puede empezar a dar respuestas distintas. Si tienes un resultado de referencia, lo notarás
enseguida.

### Dónde guardarla

No hace falta ninguna herramienta especial. Lo importante es que puedas encontrar y copiar las
plantillas rápido:

- **Un documento o una aplicación de notas**, con una sección por plantilla. Es lo más sencillo y
  funciona con cualquier *chatbot*.
- **Las [instrucciones](../02-chatbots-y-asistentes/03-instrucciones-personalizadas.md) de un
  [proyecto](../02-chatbots-y-asistentes/01-proyectos-organizar-el-trabajo-por-temas.md)**, cuando
  una plantilla se usa siempre en el mismo tema. Así no tienes ni que copiarla: el proyecto la aplica
  en cada conversación y tú solo escribes lo que va en los huecos.
- **Los asistentes guardados** que ofrecen algunos *chatbots*, si quieres compartir la plantilla con tu
  equipo. Cada producto los llama de una forma; los viste en
  [Instrucciones personalizadas en los chatbots de hoy](../02-chatbots-y-asistentes/04-instrucciones-personalizadas-en-los-chatbots-de-hoy.md).

Cuidado con depender de un solo producto: las funciones de los *chatbots* cambian o desaparecen. Guarda
siempre una copia de tus plantillas en un documento propio.

### Organizar y mantener

Una biblioteca útil es pequeña. Diez plantillas que usas cada semana valen más que cien que no
recuerdas. Algunas pautas:

- **Agrupa por tarea**, no por fecha: correos, resúmenes, revisiones, análisis.
- **Revisa cada plantilla cuando falle**, con el ciclo de la lección
  [Iterar sobre las respuestas](06-iterar-sobre-las-respuestas.md), y anota el cambio.
- **Borra las que no uses.** Si no has usado una plantilla en meses, probablemente no la necesitas.

Cuando una plantilla se usa desde un programa, con miles de entradas, hace falta más: versiones,
pruebas automáticas y medir la calidad de las respuestas. Eso es el
[*prompt engineering* programático](../../05-ia-generativa/04-prompt-engineering-programatico/README.md)
de la Parte V. Para el uso en un *chatbot*, un documento ordenado basta.

## Ejemplos

### En el proyecto conductor

Para _El Bestiario_, una biblioteca podría tener tres plantillas:

- **Ficha de criatura:** genera una ficha con la [plantilla del canon](../../../proyectos/el-bestiario/criaturas/_plantilla.md)
  a partir de `[NOMBRE DE LA CRIATURA]` y `[TRADICIÓN]`. La crearás en la práctica de este módulo.
- **Guardián del canon:** responde preguntas solo con el canon, como el asistente que configuraste en
  el Módulo 2.
- **Encuentro para una partida:** propone una escena con `[CRIATURA]` y `[NIVEL DE LOS JUGADORES]`.

Las tres comparten el rol y la regla de no inventar rasgos fuera de las fuentes. Si cambias esa regla,
cámbiala en las tres.

### En el mundo real

Un equipo de ventas comparte un documento con siete plantillas: primer contacto, seguimiento tras una
demo, respuesta a objeciones de precio, resumen de llamada para el CRM y tres más. Cada una tiene un
ejemplo de resultado. Cuando alguien mejora una, la actualiza y anota la fecha. Los nuevos comerciales
empiezan a trabajar con *prompts* probados desde el primer día.

### Contraejemplo o caso límite

Una persona guarda en su biblioteca todos los *prompts* que le han dado una buena respuesta alguna vez:
más de doscientos, sin nombre ni huecos, copiados tal cual de sus conversaciones. Cuando necesita uno,
no lo encuentra, y cuando lo encuentra, tiene los datos de aquel día mezclados con la parte útil. Una
biblioteca sin plantillas ni orden es un historial con otro nombre.

## Pruébalo

Calcula unos 10 minutos.

1. Toma el *prompt* que mejoraste en el "Pruébalo" de [Iterar sobre las respuestas](06-iterar-sobre-las-respuestas.md),
   o cualquier *prompt* que te haya funcionado.
2. Marca las partes que cambiarían la próxima vez y sustitúyelas por huecos con nombre.
3. Crea un documento para tu biblioteca y guarda la plantilla con su nombre, para qué sirve, un ejemplo
   de resultado y una nota con la fecha.
4. Úsala con un caso nuevo, rellenando los huecos. ¿Ha funcionado sin retocarla?

## Cuándo sí / cuándo no

**Cuándo sí:**

- Cuando repites una tarea al menos una vez por semana.
- Cuando un *prompt* te ha costado varias vueltas de mejora.
- Cuando quieres que tu equipo trabaje con los mismos *prompts*.

**Cuándo no:**

- Para tareas únicas: no merece la pena convertirlas en plantilla.
- No guardes *prompts* con datos personales o confidenciales del caso en que los usaste: convierte esos
  datos en huecos.

## Resumen

- Una plantilla de *prompt* tiene partes fijas y huecos con nombre para lo que cambia.
- Guarda con cada plantilla su nombre, para qué sirve, un ejemplo de resultado y notas.
- Un documento propio es el mejor sitio; los proyectos y asistentes guardados son un complemento.
- Una biblioteca útil es pequeña, está ordenada por tarea y se revisa cuando algo falla.

## Siguiente lección

[Crea tu biblioteca de prompts](09-crea-tu-biblioteca-de-prompts.md)
