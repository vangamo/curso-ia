---
id: 01-04-13
titulo: 'Cuando el bucle falla'
parte: 01
modulo: 04
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-04-02, 01-04-03]
volatilidad: estable
revisado: 2026-12
---

# Cuando el bucle falla

## Qué vas a aprender

- Las cuatro señales de que un agente se ha atascado o ha dado por buena una tarea sin terminarla.
- En qué bucle está el problema en cada caso.
- Qué hacer como usuario: reformular, acotar, dar más contexto o detenerlo.

## La idea clave

Un agente atascado sigue trabajando, pero no avanza: repite la misma acción, gira sobre el mismo error,
se aleja del encargo o anuncia que ha terminado cuando no es así. Ninguna de esas señales se arregla
esperando. Se arregla interviniendo, y casi siempre basta con una de cuatro respuestas: reformular,
acotar, dar más contexto o detenerlo.

## Explicación

### Por qué se atasca un agente

Un agente decide cada paso a partir de lo que observa. Si observa mal, razona mal o le falta información,
el error no se corrige solo: el paso siguiente parte de él. En el
[bucle interno](02-el-bucle-interno-observar-razonar-actuar.md), eso produce acciones inútiles. En el
[bucle externo](03-el-bucle-externo-planificar-revisar-repetir.md), revisiones que no detectan el
problema o que lo detectan pero no saben resolverlo.

Los productos ponen límites, como un número máximo de pasos o de tiempo, para que un agente atascado no
gaste toda tu cuota. Pero antes de llegar a ese límite pueden pasar muchos minutos. Reconocer las señales
pronto te ahorra tiempo y cuota.

### Las cuatro señales

**1. Repite la misma acción.** En la lista de acciones aparece varias veces seguidas el mismo paso, con
el mismo resultado: la misma búsqueda, el mismo clic, la misma página. Es el bucle interno girando en
vacío. Suele pasar cuando la acción falla sin dar un error claro, por ejemplo, un botón que no responde o
una búsqueda que no devuelve nada útil.

*Ejemplo:* un agente busca cinco veces "horario biblioteca municipal Teruel" y abre cinco veces la misma
página, que no tiene el horario.

**2. Gira sobre el mismo error.** El agente detecta el problema, prueba un arreglo, falla, prueba otro
arreglo parecido y vuelve a fallar. Cada intento es algo distinto, así que no parece una repetición, pero
el resultado es siempre el mismo error. Es el bucle externo atascado: revisa, decide repetir, pero no
cambia nada importante.

*Ejemplo:* un agente de código intenta abrir un archivo de datos, obtiene un error de formato, cambia
la forma de leerlo, obtiene el mismo error y así seis veces. El archivo estaba vacío.

**3. Se desvía del encargo.** El agente trabaja mucho, pero en otra cosa: amplía el alcance, se entretiene
en un detalle o cambia el objetivo sin decírtelo. El bucle externo ha perdido de vista el encargo, a
menudo porque el contexto se ha llenado de material intermedio.

*Ejemplo:* pides comparar tres proveedores y, a mitad de tarea, el agente está escribiendo una historia
del sector con quince empresas.

**4. Da por terminada una tarea que no lo está.** El agente entrega el resultado y dice que ha cumplido el
encargo, pero falta una parte o no ha hecho la comprobación que pediste. Es la más peligrosa, porque no
parece un fallo. La revisión del bucle externo ha dado por bueno lo que no lo era.

*Ejemplo:* el agente dice "He comprobado las 20 fuentes", pero en su lista de acciones solo aparecen
12 lecturas.

### Qué hacer en cada caso

| Señal | Bucle | Qué hacer |
| --- | --- | --- |
| Repite la misma acción | Interno | **Dar más contexto**: dile lo que no puede ver, como "esa página no tiene el horario; búscalo en la sede electrónica del ayuntamiento". Si no tienes el dato, **detenlo** |
| Gira sobre el mismo error | Externo | **Detenlo** y mira el error tú. A menudo la causa está fuera del alcance del agente, como un archivo vacío o una web caída. Después, **reformula** el encargo con lo que has averiguado |
| Se desvía del encargo | Externo | **Acota**: recuérdale el encargo y el límite, como "solo los tres proveedores de la lista; no añadas más". Si ya ha gastado mucho, detenlo y empieza de nuevo con un encargo más preciso |
| Da por terminada una tarea que no lo está | Externo | **Reformula** la revisión: pide la comprobación concreta, como "lista las 20 fuentes y, junto a cada una, la frase en la que se basa". Comprueba tú lo esencial |

Dos reglas generales:

- **Interviene pronto.** Una corrección en el minuto dos cuesta una frase. En el minuto veinte cuesta
  rehacer la tarea.
- **Si dos intervenciones no lo arreglan, empieza de nuevo.** Un agente cuyo contexto está lleno de
  intentos fallidos se confunde con ellos. Una conversación nueva, con un encargo mejor, suele funcionar
  mejor que la quinta corrección. Es la misma idea que en el
  [ciclo de mejora del Módulo 3](../03-prompting-de-usuario/06-iterar-sobre-las-respuestas.md).

### Cómo prevenirlo en el encargo

La mayoría de los atascos se previenen al escribir el encargo:

- **Da el criterio de terminado**, para que la revisión del bucle externo tenga algo que comprobar.
- **Pon límites**: "si no encuentras el dato en dos fuentes, dímelo y sigue con lo demás".
- **Anticipa los obstáculos que conoces**, como "la web pide registro; usa la versión pública".

## Ejemplos

### En el proyecto conductor

Pides a un agente que compruebe las fuentes de la
[ficha de la tsuchigumo](../../../proyectos/el-bestiario/criaturas/tsuchigumo.md). Busca el
*Tsuchigumo sōshi*, encuentra la página de un museo en japonés, intenta leerla, no lo consigue y vuelve a
buscar lo mismo. A la tercera repetición, intervienes: "Si no puedes leer la página del museo, busca una
descripción del rollo en una fuente académica en inglés y dime cuál has usado". El agente cambia de
camino y termina. Has dado más contexto en el momento justo.

### En el mundo real

Un responsable de calidad pide a un agente que revise 30 contratos y marque los que tienen una cláusula
de penalización. El agente entrega una lista de 9 y dice que ha revisado los 30. En la lista de acciones
solo hay 22 documentos abiertos: los 8 últimos estaban en una subcarpeta que no vio. Reformula: "Lista
los 30 contratos y, junto a cada uno, si tiene la cláusula". La lista nueva deja ver los 8 que faltaban.

### Contraejemplo o caso límite

Una tarea de investigación lleva 25 minutos y el agente sigue abriendo páginas nuevas. Su usuaria piensa
que está atascado y lo detiene. Al revisar la lista de acciones, cada página era distinta y cada una
aportaba un dato nuevo: el agente avanzaba, solo que el encargo era grande. Una tarea larga no es una
señal de fallo. Lo es la repetición sin avance.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Mira la lista de acciones al principio y a mitad de cualquier tarea larga.
- Interviene en cuanto veas una de las cuatro señales, con una sola frase concreta.

**Cuándo no:**

- No detengas un agente solo porque tarda: comprueba antes si repite o si avanza.
- No encadenes más de dos correcciones en la misma conversación: empieza de nuevo con un encargo mejor.

## Resumen

- Un agente atascado trabaja sin avanzar: repite, gira sobre un error, se desvía o da por terminado lo
  que no lo está.
- La primera señal está en el bucle interno; las otras tres, en el externo.
- Las respuestas son reformular, acotar, dar más contexto o detenerlo.
- Interviene pronto y, si dos correcciones no bastan, empieza de nuevo con un encargo mejor.

## Siguiente lección

[Tareas largas](14-tareas-largas.md)
