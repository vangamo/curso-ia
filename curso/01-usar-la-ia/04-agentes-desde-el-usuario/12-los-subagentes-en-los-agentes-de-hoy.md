---
id: 01-04-12
titulo: 'Los subagentes en los agentes de hoy'
parte: 01
modulo: 04
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [01-04-11]
volatilidad: volatil
revisado: 2026-12
---

# Los subagentes en los agentes de hoy

## Qué vas a aprender

- Qué productos reparten hoy el trabajo en subagentes sin que tengas que programar.
- En qué planes están, cuánto gastan y cuánto te dejan ver de cada subagente.
- Cómo lanzar una tarea con subagentes en el producto que sirve de ejemplo.

## La idea clave

Claude Cowork, Kimi Agent Swarm y Manus Wide Research reparten el trabajo en subagentes desde su
interfaz, sin programar. Los tres son de pago: hoy no hay ningún producto que confirme subagentes en un
plan gratuito. Se diferencian en cuánto control tienes sobre el reparto y en cuánto te dejan ver de cada
subagente.

## Explicación

Esta lección es de tipo herramienta: los nombres, los planes y los límites cambian cada pocos meses. Los
datos están comprobados en la ayuda oficial de cada producto en la fecha de `revisado`, y si algo no
coincide con lo que ves, manda la ayuda oficial. Qué son el orquestador y los subagentes lo tienes en la
lección [Orquestación y subagentes](11-orquestacion-y-subagentes.md).

### Tres productos con subagentes

Los nombres de los botones están tomados de la ayuda oficial en inglés.

| Producto | Cómo se lanza | Plan | Qué ves de cada subagente | Límites y coste |
| --- | --- | --- | --- | --- |
| Claude Cowork (Anthropic, Estados Unidos) | Describes la tarea en una conversación de Claude, en la web, el escritorio o el móvil. Claude decide si la divide en subagentes | Solo planes de pago (Pro, Max, Ultra, Team y Enterprise) | Indicadores de progreso de lo que hace en cada paso; la ayuda no confirma una vista separada por subagente | Las tareas de varios pasos gastan más cuota que el chat |
| Kimi Agent Swarm (Moonshot AI, China) | En la web, el modo "Agent Swarm"; en la aplicación, el modelo "K3 Swarm" | Planes de pago desde Plus; el plan Go no lo incluye. En beta | El progreso y el resultado de cada agente en tiempo real, con su lista de tareas, sus herramientas y las webs que visita | Hasta 300 subagentes a la vez. Gasta varias veces más créditos que una tarea normal de Kimi Agent |
| Manus Wide Research (Manus AI) | No hay botón: Manus decide solo cuándo una tarea es lo bastante grande para repartirla | Solo planes de pago, desde Pro | La ayuda no lo detalla | Hasta 20 subtareas a la vez, según su ayuda. Cada subtarea gasta como mucho 50 créditos |

También hay subagentes en los agentes de código de la lección
[Los agentes de código de hoy](10-los-agentes-de-codigo-de-hoy.md), como Codex o Claude Code, pero ahí
trabajan sobre proyectos de código y están pensados para programadores.

### Cómo se lanza: el ejemplo de Claude Cowork

Claude Cowork sirve de ejemplo porque está disponible en Europa en su plan de pago más barato y su ayuda
confirma que coordina subagentes:

![Esquema de Claude con el cuadro de mensaje, el selector de modo de aprobación con las opciones Manual, Auto y Skip destacado, y a la derecha el panel de progreso de la tarea](img/12-cowork-claude.svg)

*Esquema de la interfaz de Claude, diciembre de 2026*

1. Abre una conversación y elige el **modo de aprobación** en el cuadro de mensaje: "Manual" pregunta
   antes de actuar, "Auto" actúa con una comprobación de seguridad automática y "Skip" se salta todas
   las aprobaciones. Para una tarea que solo lee y escribe documentos, "Auto" es razonable; con acceso a
   tus cuentas, "Manual".
2. Escribe el encargo con el criterio de división y el formato común, como viste en la lección
   anterior, y adjunta los documentos.
3. Sigue el progreso. Si la tarea es compleja, Claude coordina varios subagentes a la vez.
4. Revisa el resultado reunido antes de usarlo.

### Lo que hacen todos, y en qué cambian

- **Quién decide el reparto.** En Kimi eliges el modo de enjambre de agentes. En Cowork y Manus lo decide
  el agente: puedes pedir el reparto en el encargo, pero no forzarlo.
- **Visibilidad.** Kimi es el que más enseña de cada subagente. Es útil para aprender, porque ves el
  orquestador y sus subagentes trabajando a la vez.
- **Coste.** Todos gastan bastante más que una tarea normal. Empieza con un encargo pequeño para ver
  cuánto consume.

### ¿Y gratis?

En la fecha de `revisado` no hay ningún producto cuya ayuda oficial confirme subagentes en un plan
gratuito. Codex está en el plan gratuito de ChatGPT y tiene funciones de varios agentes, pero su ayuda no
dice si están incluidas en ese plan, y además trabaja sobre proyectos de código. Si no tienes un plan de
pago, la práctica de este módulo tiene una versión gratuita, en la que haces tú de orquestador.

### Ayuda oficial

- [Get started with Claude Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork), de Anthropic.
- [Agent Swarm](https://www.kimi.com/en/help/agent/agent-swarm) y
  [planes de Kimi](https://www.kimi.com/en/help/membership/membership-pricing), de Moonshot AI.
- [What is Wide Research](https://help.manus.im/en/articles/11960169-what-is-wide-research), de Manus.

## Ejemplos

### En el proyecto conductor

Con Kimi Agent Swarm, pides un apartado por cada región del canon sobre las fuentes antiguas de sus
criaturas. Ves aparecer siete agentes, cada uno con su región, y puedes abrir el del que trabaja en La
Tierra entre Ríos para comprobar qué webs visita para el
[mušḫuššu](../../../proyectos/el-bestiario/criaturas/musussu.md). Si uno visita webs de juegos o de
películas, sabes qué apartado revisar con más cuidado.

### En el mundo real

Un equipo de ventas usa Manus Wide Research para preparar fichas de 80 clientes potenciales: la web de
cada empresa, su sector y una persona de contacto pública. Manus reparte la tarea en subtareas sin que
nadie se lo pida y entrega una tabla. El equipo revisa al azar diez filas antes de usarla, porque no ha
visto el trabajo de cada subtarea.

### Contraejemplo o caso límite

Una usuaria con el plan Go de Kimi busca el modo "Agent Swarm" para la práctica y no lo encuentra. No es
un error: ese plan no lo incluye. Antes de pagar un plan para esta práctica, comprueba en la tabla de
planes del producto que el que eliges incluye los subagentes.

## Pruébalo

Este ejercicio es opcional: los subagentes son de pago en todos los productos de esta lección. Si tienes
uno, calcula unos 15 minutos.

1. Pide un apartado por cada una de tres regiones del canon, con el mismo formato: "criaturas,
   fuentes y una frase sobre el paisaje".
2. Observa si el agente reparte el trabajo. Si puedes, abre el trabajo de un subagente y anota una de sus
   acciones.
3. Comprueba que los tres apartados tienen el formato pedido y que no mencionan criaturas que no estén en
   el canon.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Kimi Agent Swarm, si quieres ver y controlar el reparto.
- Claude Cowork, si ya pagas Claude o necesitas un producto disponible en Europa con tus documentos.
- Manus Wide Research, para listas largas de elementos parecidos en las que no necesitas ver cada
  subtarea.

**Cuándo no:**

- No contrates un plan solo para la práctica sin comprobar que incluye subagentes.
- No uses subagentes para tareas pequeñas: gastan varias veces más que un agente.

## Resumen

- Claude Cowork, Kimi Agent Swarm y Manus Wide Research reparten el trabajo en subagentes sin programar.
- Los tres son de pago; hoy ningún producto confirma subagentes en un plan gratuito.
- Kimi te deja ver cada subagente; Cowork y Manus deciden solos el reparto.
- Si no tienes plan de pago, la práctica tiene una versión en la que haces tú de orquestador.

## Siguiente lección

[Cuando el bucle falla](13-cuando-el-bucle-falla.md)
