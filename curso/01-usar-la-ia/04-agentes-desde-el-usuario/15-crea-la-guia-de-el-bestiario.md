---
id: 01-04-15
titulo: 'Crea la guía de El Bestiario'
parte: 01
modulo: 04
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [01-04-02, 01-04-03, 01-04-04, 01-04-11, 01-04-13]
volatilidad: estable
revisado: 2026-12
---

# Crea la guía de El Bestiario

## Qué vas a aprender

- Cómo escribir un encargo que un agente pueda repartir entre subagentes.
- Cómo reconocer, en lo que hace un agente real, el bucle interno, el bucle externo y las señales de
  atasco.
- Cómo comprobar con el canon un resultado grande hecho por varios agentes, y corregirlo con
  instrucciones.

## La idea clave

La guía del mundo de *El Bestiario* tiene siete capítulos independientes, uno por región, y unas
secciones finales que los reúnen. Es justo el tipo de encargo que un orquestador reparte bien entre
subagentes. Tu trabajo es dar un buen encargo, observar los bucles mientras el agente trabaja y comprobar
el resultado con el canon.

## Explicación

La **guía del mundo** reúne en un documento todo lo necesario para escribir o jugar en Confluencia: el
tono, las regiones, sus criaturas, un índice y las fuentes. Su estructura está fijada en la
[plantilla de la guía](../../../proyectos/el-bestiario/guia/_plantilla.md), que conviene leer antes de
empezar. Tiene dos ideas clave:

- **Reparto.** Los siete capítulos de región se pueden encargar a subagentes, porque cada uno solo
  necesita el canon de su región y las fichas de sus criaturas. La presentación, el índice y las fuentes
  las escribe el orquestador al final, con todo delante.
- **Tradición y juego.** Cada capítulo tiene una parte de tradición, que solo puede contar lo que dicen
  el canon y las fichas, y una parte de juego, con encuentros y ganchos de aventura, marcada como diseño.
  Es la misma separación que hay en las fichas entre `tradicion` y `juego`.

La práctica tiene cuatro pasos:

1. Preparar el encargo.
2. Lanzar el agente con un nivel de autonomía elegido.
3. Observar los bucles mientras trabaja.
4. Comprobar la guía con el canon y corregirla.

## Ejemplos

### En el mundo real

Una empresa de software tiene que preparar el manual de bienvenida para sus nuevos empleados, con un
capítulo por departamento. Un agente orquestador reparte los capítulos entre subagentes, cada uno con la
documentación interna de su departamento y la misma plantilla. El orquestador escribe la introducción y
el índice y comprueba que todos los capítulos siguen la plantilla. La responsable de personas revisa que
ningún capítulo cite procesos que no están en la documentación y pide al orquestador que corrija los dos
que lo hacían.

## Pruébalo

> **Necesitas un plan de pago.** Repartir el trabajo en subagentes solo está en planes de pago en los
> productos que comparamos en [Los subagentes en los agentes de hoy](12-los-subagentes-en-los-agentes-de-hoy.md).
> Si usas un plan gratuito, haz la alternativa de la lección
> [Sin plan de pago: haz tú de orquestador](16-sin-plan-de-pago-haz-tu-de-orquestador.md).

Calcula entre 60 y 90 minutos, de los que buena parte es esperar. Sirve cualquier agente con subagentes,
como Claude Cowork o Kimi Agent Swarm. Los pasos son los mismos en todos.

> **Si trabajas con tu propio mundo...**
> Esta práctica usa las regiones, las criaturas y las fichas del canon. Tendrás que adaptar la plantilla
> de la guía y el encargo a tu versión.

### Paso 1: prepara el encargo

Reúne estos archivos de [`proyectos/el-bestiario/`](../../../proyectos/el-bestiario/README.md):

- El `README.md` del canon.
- La plantilla de la guía, `guia/_plantilla.md`.
- Las 22 fichas de [`criaturas/`](../../../proyectos/el-bestiario/criaturas/), sin la plantilla de ficha.

Puedes partir de un *prompt* de tu [biblioteca](../03-prompting-de-usuario/08-tu-biblioteca-de-prompts.md)
o de este, que ya tiene el criterio de división, el formato común y la revisión de conjunto de la lección
[Orquestación y subagentes](11-orquestacion-y-subagentes.md):

```text
Eres el editor de la guía del mundo de El Bestiario, un mundo de fantasía basado en mitologías y
folclore de dominio público. Te adjunto el canon (README.md), la plantilla de la guía (_plantilla.md) y
las fichas de las 22 criaturas.

Tarea: escribe la guía del mundo completa siguiendo la plantilla.

Reparto:
- Encarga cada capítulo de región a un subagente distinto (siete en total). Da a cada subagente solo la
  parte del canon de su región, las fichas de sus criaturas y las instrucciones de la plantilla para los
  capítulos de región.
- Escribe tú la presentación, el índice de criaturas y las fuentes cuando tengas los siete capítulos.

Reglas:
1. En las partes de tradición, usa solo lo que dicen el canon y las fichas. No añadas criaturas, rasgos ni
   fuentes que no estén en ellos.
2. Las partes de juego empiezan con "Diseño de juego: no procede de las fuentes." y deben ser
   coherentes con el hábitat y el comportamiento de cada ficha.
3. Enlaza cada criatura con su ficha; no copies las fichas.

Antes de entregar, comprueba:
- Que están los siete capítulos y las 22 criaturas, cada una en su región.
- Que el índice tiene 22 filas y que su tipo, tamaño y nivel de desafío coinciden con las fichas.
- Que ningún capítulo contradice a otro.
Entrega la guía como un único documento Markdown y, aparte, una lista de lo que hayas comprobado.
```

Antes de seguir, señala en el encargo el criterio de división, el formato común y la revisión de
conjunto.

### Paso 2: lanza el agente

1. Elige el nivel de autonomía, como viste en [Autonomía y control](04-autonomia-y-control.md). Esta tarea
   solo lee archivos y escribe un documento, así que un nivel que no pregunte por cada paso es razonable.
   No le des acceso a tus cuentas ni a otras carpetas: no los necesita.
2. Adjunta los archivos del paso 1 y envía el encargo.
3. Si el producto te enseña un plan antes de empezar, léelo. ¿Hay siete partes, una por región? Si no, corrígelo
   antes de que empiece.

### Paso 3: observa los bucles

Mientras el agente trabaja, copia esta tabla y rellénala:

| Qué observar | Lo que has visto |
| --- | --- |
| Una acción del bucle interno de un subagente (por ejemplo, leer una ficha) | |
| Cómo te muestra el producto el reparto en subagentes | |
| Una iteración del bucle externo del orquestador (una revisión seguida de más trabajo) | |
| Alguna señal de [Cuando el bucle falla](13-cuando-el-bucle-falla.md) y qué hiciste | |

Si ves una señal de atasco, actúa como dice esa lección: da más contexto, acota, reformula o detén el
agente. Si no ves ninguna iteración del bucle externo, anótalo también: puede que el orquestador no haya
revisado nada, y el paso 4 te lo dirá.

### Paso 4: comprueba la guía con el canon

Compara la guía con el canon y las fichas. Copia esta tabla y rellénala:

| Comprobación | ¿Correcto? | Si no, ¿qué falla? |
| --- | --- | --- |
| Siete capítulos, en el orden del canon | | |
| 22 criaturas, cada una en su región, y ninguna más | | |
| Cada criatura enlaza a su ficha | | |
| Las partes de tradición no añaden rasgos que no estén en las fichas (revisa al menos tres criaturas) | | |
| Las partes de juego llevan la frase de diseño | | |
| El índice coincide con las fichas en tipo, tamaño y nivel de desafío (revisa al menos cinco filas) | | |
| Las fuentes son las de las fichas, sin añadidos | | |

Un fallo frecuente es un rasgo "conocido" que no está en la ficha. Por ejemplo, que los troles se
convierten en piedra con el sol, cuando su ficha solo dice que temen la luz del sol, o que el lamassu
vuela, cuando su ficha describe sus alas pero no le da el rasgo `vuelo`. Compruébalos con la
[ficha de los troles](../../../proyectos/el-bestiario/criaturas/troles.md) y la
[del lamassu](../../../proyectos/el-bestiario/criaturas/lamassu.md).

Para cada fallo, **no edites la guía a mano**: da una instrucción al orquestador, por ejemplo, "En el
capítulo de Los Fiordos Grises, el párrafo de los troles añade un rasgo que no está en su ficha. Encarga
de nuevo ese capítulo al subagente con esa corrección y vuelve a hacer las comprobaciones finales".
Observa si repite solo ese capítulo o rehace toda la guía: también es una forma de ver cómo trabaja el
orquestador.

Cuando la guía pase las comprobaciones, guárdala junto a tu biblioteca de *prompts*, con el encargo que
usaste y una nota de lo que tuviste que corregir.

> **En tu empresa, esto es...**
> Escribir la guía del mundo con subagentes es lo mismo que preparar un manual, un informe por
> departamentos o la documentación de un producto repartiendo las partes entre agentes con una plantilla
> común. Y comprobarla con el canon es lo mismo que revisar que cada parte se apoya en la documentación
> original y no en lo que el agente cree saber.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Reparte entre subagentes los documentos con partes independientes y una plantilla común.
- Comprueba siempre el resultado con las fuentes originales, aunque el agente diga que ya lo ha hecho.

**Cuándo no:**

- No corrijas a mano un resultado de agente que vas a volver a generar: corrige el encargo o da la
  instrucción al orquestador.
- No uses subagentes si el documento es corto o su dificultad está en la coherencia del conjunto.

## Resumen

- La guía del mundo tiene siete capítulos independientes: un reparto natural entre subagentes.
- Un buen encargo da el criterio de división, el formato común y la revisión de conjunto.
- Mientras trabaja, identifica acciones del bucle interno, iteraciones del externo y señales de atasco.
- Comprueba el resultado con el canon y corrige dando instrucciones al orquestador.

## Siguiente lección

[Repaso: Agentes desde el usuario](17-repaso.md)
