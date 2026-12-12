---
id: 01-04-14
titulo: 'Tareas largas'
parte: 01
modulo: 04
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-04-03, 01-04-13]
volatilidad: estable
revisado: 2026-12
---

# Tareas largas

## Qué vas a aprender

- Qué cambia cuando un agente trabaja durante horas o en varias sesiones.
- Cómo dividir una tarea larga en etapas y dejar el plan y el estado por escrito.
- Cómo revisarla a mitad, retomarla otro día y vigilar lo que gasta.

## La idea clave

Una tarea larga no es una tarea corta que dura más. Durante horas, el contexto del agente se llena, la
cuota de uso se agota y tú no estás mirando. Por eso se trabaja por etapas, con un documento que recoge el
plan y lo hecho hasta el momento, y con revisiones tuyas entre etapa y etapa. Así cualquier agente, o el
mismo otro día, puede seguir donde se quedó.

## Explicación

### Qué cambia con la duración

Algunos productos permiten que un agente trabaje durante horas, mientras haces otra cosa o con el
ordenador apagado. Es muy útil, pero tres problemas crecen con el tiempo:

- **El contexto se llena.** Cada vuelta del [bucle interno](02-el-bucle-interno-observar-razonar-actuar.md)
  añade material. Cuando la [ventana de contexto](../01-que-es-la-ia-hoy/06-la-ventana-de-contexto.md)
  se acerca a su límite, el producto resume o descarta lo más antiguo, y el agente puede olvidar
  decisiones del principio.
- **Los errores se acumulan.** Un error pequeño en la primera hora condiciona todo lo que viene después.
  Las señales de [Cuando el bucle falla](13-cuando-el-bucle-falla.md) son más caras cuanto más tarde las
  detectas.
- **La cuota se agota.** Los productos limitan el uso por periodos, por ejemplo cada pocas horas y cada
  semana. Una tarea larga puede quedarse a medias cuando se acaba la cuota.

### Divide en etapas

La primera defensa es no lanzar la tarea de una vez. Divídela en etapas que acaben en un resultado que
puedas revisar:

1. **Reunir el material.** Las fuentes, los datos, los documentos.
2. **Producir un borrador** de una parte.
3. **Revisar** esa parte y ajustar el encargo.
4. **Producir el resto** con el encargo ajustado.
5. **Revisar el conjunto.**

Cada etapa es un encargo propio. Al terminarla, revisas su resultado antes de lanzar la siguiente. Es un
[bucle externo](03-el-bucle-externo-planificar-revisar-repetir.md) en el que la revisión la haces tú, en
los momentos que tú eliges. Es también un buen sitio para un
[punto de control humano](04-autonomia-y-control.md).

### Deja el plan y el estado por escrito

La segunda defensa es que el agente no dependa de su memoria. Pídele que mantenga un **documento de
estado**, un archivo de texto con tres apartados:

- **Plan:** las etapas y en cuál está.
- **Hecho:** lo terminado, con dónde está cada resultado.
- **Decisiones y pendientes:** lo que ha decidido y por qué, y lo que queda por resolver.

Ese documento tiene tres usos. Te dice de un vistazo cómo va la tarea. Permite al agente recuperar lo
importante cuando su contexto se llena. Y permite retomar la tarea otro día, o con otro agente, dándole el
documento al empezar: "Sigue esta tarea. Lee el documento de estado y continúa por la etapa pendiente".

Muchos productos hacen algo parecido por su cuenta, con listas de tareas o notas internas. Pedirlo en el
encargo te asegura que existe y que puedes leerlo.

### Revisa a mitad

Entre etapa y etapa, y también dentro de una etapa larga, conviene echar un vistazo. No hace falta leer
cada acción. Basta con tres preguntas:

- ¿Sigue en la etapa que debería, o se ha desviado?
- ¿El documento de estado avanza, o lleva tiempo igual?
- ¿Lo que lleva hecho tiene la calidad que esperabas?

Si la respuesta a alguna es no, interviene ya. Corregir a mitad es mucho más barato que rehacer al final.

### Vigila el gasto

Antes de una tarea larga, mira cuánta cuota te queda y cuánto suele gastar una etapa. Si la tarea no cabe
en la cuota de hoy, planifícala para varios días: el documento de estado hace que parar no sea perder el
trabajo. Algunos productos permiten comprar uso adicional cuando se acaba la cuota. Decide antes si
quieres hacerlo, y no a mitad de una tarea que se ha alargado más de lo previsto.

### Tareas largas, tareas programadas y automatizaciones

Una tarea larga es un único encargo grande. Las
[tareas programadas](../02-chatbots-y-asistentes/19-tareas-programadas.md) del Módulo 2 son encargos que
se repiten a una hora fijada. Y las automatizaciones, que se ponen en marcha cuando ocurre algo, como la
llegada de un correo, son el tema del [Módulo 5](../05-automatizacion-sin-codigo/README.md). Una tarea
larga dividida en etapas puede acabar convertida en una tarea programada o en una automatización, si la
repites a menudo.

## Ejemplos

### En el proyecto conductor

Quieres que un agente amplíe el canon con una región nueva, de una tradición que aún no tiene, con tres
criaturas y sus fichas. Lo divides en etapas: buscar candidatas con fuentes, elegir tres contigo, generar
las fichas con tu plantilla del Módulo 3, comprobar cada rasgo y redactar la descripción de la región. El
agente mantiene un documento de estado. El primer día se agota tu cuota tras comprobar dos fichas. Al día
siguiente abres una conversación nueva, le das el documento y sigue por la tercera, sin repetir nada. Al
final, revisas las fichas como la del [leshy](../../../proyectos/el-bestiario/criaturas/leshy.md): con
todos los campos de la plantilla.

### En el mundo real

Una abogada encarga a un agente revisar 200 contratos de alquiler para detectar cláusulas que una ley
nueva ha dejado sin efecto. Lo divide en etapas de 40 contratos. Después de la primera etapa, revisa diez
resultados al azar, descubre que el agente confunde dos tipos de cláusula y añade un ejemplo de cada una al
encargo. Las cuatro etapas siguientes salen bien. Sin la revisión, el error se habría repetido en los 200.

### Contraejemplo o caso límite

Un usuario lanza el viernes por la tarde un encargo de "reorganizar y resumir toda la documentación del
departamento" y lo deja trabajando el fin de semana. El lunes encuentra la cuota agotada el sábado por la
mañana, un resumen de la mitad de las carpetas y ninguna nota de qué falta. No puede retomarlo sin
empezar de cero. Ni etapas, ni documento de estado, ni revisión: la tarea era larga, pero se trató como
una corta.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Divide en etapas cualquier tarea que vaya a durar más de una hora o que no quepa en la cuota de un día.
- Pide un documento de estado en toda tarea que quieras poder retomar.

**Cuándo no:**

- No lances una tarea de horas sin haber probado antes una etapa pequeña.
- No dejes una tarea larga sin revisar hasta el final.

## Resumen

- Con la duración, el contexto se llena, los errores se acumulan y la cuota se agota.
- Divide la tarea en etapas con un resultado que revisas antes de seguir.
- Un documento de estado con el plan, lo hecho y las decisiones permite retomar la tarea.
- Revisa a mitad y planifica la cuota antes de empezar.

## Siguiente lección

[Crea la guía de El Bestiario](15-crea-la-guia-de-el-bestiario.md)
