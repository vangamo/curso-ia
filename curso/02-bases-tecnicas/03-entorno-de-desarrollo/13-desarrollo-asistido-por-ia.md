---
id: 02-03-13
titulo: "Desarrollo asistido por IA"
parte: 02
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-03-05, 02-03-12, 01-04-09]
volatilidad: estable
revisado: 2026-12
---

# Desarrollo asistido por IA

## Qué vas a aprender

- Las tres formas de programar con IA: el autocompletado, el chat y el agente, y qué controlas en cada
  una.
- Un flujo de trabajo que usa todo lo del módulo: rama, cambio pequeño, diff, pruebas y commit.
- Los riesgos propios del código generado, y cómo los frenan las herramientas que ya conoces.

## La idea clave

Un asistente de IA escribe código muy deprisa, pero no sabe si ese código es correcto para tu proyecto:
eso lo decides tú. Las herramientas de este módulo son las que te permiten decidirlo: una **rama** para
probar sin riesgo, el **diff** para ver exactamente qué ha cambiado, las **pruebas** para comprobar que
funciona y el **commit** para guardar solo lo que has entendido. Con ellas, el asistente acelera tu
trabajo; sin ellas, acumula código que nadie ha revisado.

## Explicación

### Tres formas de trabajar

En la Parte I viste los agentes de código desde el punto de vista de quien no programa, en la lección
[Agentes de código](../../01-usar-la-ia/04-agentes-desde-el-usuario/09-agentes-de-codigo.md): describir,
probar y pedir cambios. Ahora que sabes programar, puedes usar tres niveles de ayuda, de menos a más
autonomía:

| | Autocompletado | Chat | Agente |
| --- | --- | --- | --- |
| Qué hace | Propone el resto de la línea o de la función mientras escribes | Responde preguntas y propone código que tú copias o aplicas | Lee el proyecto, edita varios ficheros, ejecuta órdenes y pruebas |
| Tamaño de cada cambio | Unas líneas | Una función o un fichero | Lo que haga falta |
| Qué controlas | Cada propuesta, antes de aceptarla con Tab | Lo que decides copiar | El resultado, en el diff, y las órdenes que le dejas ejecutar |
| Para qué va bien | Código repetitivo que ya sabes escribir | Entender un error, explorar opciones, aprender una biblioteca | Tareas acotadas con pruebas que comprueban el resultado |

Las tres formas conviven en los editores actuales, y en las herramientas de la terminal que viste en la
lección [Los agentes de código de hoy](../../01-usar-la-ia/04-agentes-desde-el-usuario/10-los-agentes-de-codigo-de-hoy.md).
Cuanta más autonomía tiene el asistente, más importante es revisar lo que hace.

### Un flujo de trabajo

Este flujo vale para cualquier cambio que no sea trivial:

1. **Parte de un estado limpio.** `git status` sin cambios pendientes y las pruebas pasando. Si algo
   sale mal, sabrás que lo ha roto el cambio nuevo.
2. **Crea una rama** con `git switch -c` y un nombre que describa la tarea.
3. **Describe la tarea con precisión.** Qué debe hacer, con qué datos, qué no debe tocar y cómo se
   comprueba. "Añade a `similar_creatures.py` una opción para limitar la búsqueda a una región; no
   cambies las funciones que ya existen; añade una prueba" funciona mucho mejor que "mejora el
   programa".
4. **Pide cambios pequeños.** Una cosa cada vez. Un cambio de diez líneas se revisa; uno de quinientas,
   no.
5. **Lee el diff.** `git diff`, o el panel de control de código del editor. Cada línea: qué hace y por
   qué está ahí. Si no lo entiendes, pregúntale al asistente, o usa el depurador para verlo en marcha.
6. **Ejecuta las pruebas**, las que había y las nuevas. Si el asistente ha escrito las pruebas, léelas
   también: una prueba que comprueba lo que el código hace, en lugar de lo que debería hacer, siempre
   pasa.
7. **Haz el commit** con un mensaje tuyo, que explique el cambio. Si no puedes escribir ese mensaje, no
   has entendido el cambio.
8. **Fusiona**, directamente o con una *pull request* que revisas como la de otra persona.

Si en cualquier paso el resultado no te convence, vuelves atrás: `git restore .` descarta los cambios
sin guardar, y `git switch main` con `git branch -D` y el nombre de la rama tira la rama entera.

### Riesgos propios del código generado

- **Código plausible pero incorrecto.** El asistente escribe algo con buena pinta que falla en un caso
  límite, como el error de `region_levels.py` de la lección
  [El editor y la depuración](07-el-editor-y-la-depuracion.md), que no lanza ninguna excepción. Solo
  las pruebas y tu lectura lo detectan.
- **Bibliotecas o funciones inventadas.** El asistente usa una función que no existe, o que existía en
  otra versión, como el `import` de Mistral AI de la lección
  [SDKs: lo que hacen por ti](11-sdks-lo-que-hacen-por-ti.md). Peor: sugiere instalar un paquete con un
  nombre parecido al real que alguien ha publicado con malas intenciones. Comprueba cada dependencia
  nueva antes de añadirla con `uv add`.
- **Secretos.** Un agente que lee tu proyecto puede leer tu `.env`, y si escribe código de ejemplo puede
  poner la clave en él. Revisa el diff buscando claves, y configura la herramienta para que no lea los
  ficheros de secretos, si lo permite.
- **Órdenes peligrosas.** Un agente que ejecuta órdenes en tu terminal puede borrar ficheros o subir
  cambios. Revisa los permisos que le das: que pida confirmación antes de ejecutar órdenes que no sean de
  solo lectura.
- **Licencias.** El código generado puede parecerse mucho a código ajeno con una licencia que obliga a
  algo, como publicar tu programa con la misma licencia. Es poco frecuente en fragmentos pequeños, pero
  en trozos largos y muy concretos conviene preguntarse de dónde salen. Algunas herramientas avisan
  cuando una propuesta coincide con código público.
- **Cambios de más.** Al pedir una cosa, el asistente "aprovecha" para reorganizar o reformatear otras.
  El diff crece y la revisión se vuelve imposible. Pide que se limite a la tarea, y descarta lo que no
  pediste.

### Seguir aprendiendo

Que el asistente escriba el código no significa que tú no tengas que entenderlo. La lección
[Delegar sin perder práctica](../../01-usar-la-ia/06-uso-responsable/05-delegar-sin-perder-practica.md)
daba pautas generales; al programar, la más útil es simple: **no hagas commit de nada que no podrías
explicar**. Y escribe tú, de vez en cuando, lo que sabes que el asistente haría en segundos: es la única
forma de seguir sabiendo revisarlo.

## Ejemplos

### En el proyecto conductor

En la práctica que viene, pedirás a un asistente una función nueva para tu proyecto de *El Bestiario*,
en una rama, con su prueba. Leerás el diff, ejecutarás las pruebas, harás el commit con tu mensaje y
abrirás una *pull request* que revisarás antes de fusionarla. Es el flujo de esta lección, de principio
a fin.

### En el mundo real

Una empresa permite a su equipo usar un agente de código, con dos reglas: todo cambio del agente entra
por *pull request*, revisada por una persona distinta de la que lo pidió, y el agente no tiene acceso a
las claves de producción. La velocidad aumenta, y los errores que se cuelan son los mismos que antes,
porque el filtro sigue siendo la revisión humana y las pruebas.

### Contraejemplo o caso límite

Para explorar una idea que vas a tirar, como un prototipo de una tarde para ver si algo es posible, el
flujo completo sobra: puedes dejar que el agente trabaje con más libertad y mirar solo el resultado. El
riesgo aparece cuando ese prototipo, sin revisar y sin pruebas, se convierte poco a poco en el programa
que usa todo el mundo. Si decides quedártelo, revísalo entero y añade pruebas antes de construir sobre
él.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa el asistente para escribir más rápido lo que sabrías escribir y revisar tú, y para entender código
  y errores.
- Trabaja siempre en una rama, con cambios pequeños, leyendo el diff y ejecutando las pruebas.

**Cuándo no:**

- No aceptes un cambio que no entiendes, aunque las pruebas pasen.
- No des a un agente acceso a claves, datos personales o la capacidad de publicar sin tu confirmación.

## Resumen

- Autocompletado, chat y agente ofrecen cada vez más autonomía y exigen cada vez más revisión.
- El flujo: estado limpio, rama, tarea precisa, cambio pequeño, diff, pruebas, commit y fusión.
- Los riesgos propios son el código plausible pero incorrecto, las bibliotecas inventadas, los secretos,
  las órdenes peligrosas, las licencias y los cambios de más.
- Las herramientas de este módulo, Git, el depurador y las pruebas, son las que hacen seguro el código
  generado.
- No hagas commit de nada que no podrías explicar.

## Siguiente lección

[Publica tu Bestiario en GitHub](14-publica-tu-bestiario-en-github.md)
