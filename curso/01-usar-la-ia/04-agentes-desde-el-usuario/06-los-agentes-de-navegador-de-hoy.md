---
id: 01-04-06
titulo: 'Los agentes de navegador de hoy'
parte: 01
modulo: 04
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [01-04-05]
volatilidad: volatil
revisado: 2026-12
---

# Los agentes de navegador de hoy

## Qué vas a aprender

- Qué agentes de navegador ofrecen hoy los principales proveedores y dónde trabaja cada uno.
- En qué planes están y qué límites tienen.
- Cómo se lanza una tarea y dónde están los puntos de control en cada uno.

## La idea clave

Hay agentes de navegador en forma de extensión, dentro de un navegador propio y en un navegador remoto.
Casi todos son de pago, y alguno solo está disponible en ciertos países. Todos piden confirmación antes
de las acciones sensibles, como pagar, aunque cada uno lo resuelve a su manera.

## Explicación

Esta lección es de tipo herramienta: los nombres, los menús, los planes y los países cambian cada pocos
meses. Los datos están comprobados en la ayuda oficial de cada producto en la fecha de `revisado`, y si
algo no coincide con lo que ves, manda la ayuda oficial. Qué es un agente de navegador y qué riesgos tiene
lo tienes en la lección [Agentes de navegador](05-agentes-de-navegador.md).

### Cinco agentes de navegador

Los nombres de los botones están tomados de la ayuda oficial en inglés. Si usas el producto en
castellano, pueden aparecer traducidos.

| Producto | Dónde trabaja | Plan | Límites principales | Puntos de control |
| --- | --- | --- | --- | --- |
| Claude in Chrome (Anthropic, Estados Unidos) | Extensión de Chrome, en el panel lateral de tu navegador | Solo planes de pago (Pro, Max, Ultra, Team y Enterprise). En beta | Gasta la cuota de uso de tu plan | Pregunta antes de compras, acciones financieras y lo que no se puede deshacer. Puedes elegir entre aprobar a mano ("Manually approve") o aprobar automáticamente ("Automatically approve") |
| Gemini en Chrome, navegación automática ("auto browse") (Google, Estados Unidos) | Dentro de Chrome, en el ordenador | Planes de pago Google AI Plus, Pro y Ultra | Solo en Estados Unidos y la India, con el dispositivo en inglés | Pide confirmación antes de enviar mensajes, enviar formularios o modificar datos. Para pagar, aceptar condiciones o crear cuentas, te devuelve el control ("Take over task") |
| Navegador en la nube de ChatGPT, dentro de Work (OpenAI, Estados Unidos) | Un navegador remoto, sin tus pestañas ni tus sesiones | Planes de pago, salvo Free y Go, en los países admitidos | Gasta la cuota de Work de tu plan | Pide confirmación antes de acciones difíciles de deshacer. Por defecto pregunta antes de entrar en cada web ("Always ask") |
| Comet, modo "Work" del asistente (Perplexity, Estados Unidos) | Su propio navegador, basado en Chromium | El navegador es gratuito; el modo "Work" es de pago, aunque algunas cuentas gratuitas reciben unos pocos turnos de prueba que no se renuevan | Gasta créditos en el modo "Work"; el modo "Search" no | La ayuda para usuarios particulares no detalla cuándo pide confirmación |
| Opera Neon (Opera, Noruega) | Su propio navegador, para Windows y macOS | El navegador es gratuito; los agentes que actúan en la web están en el plan Standard, de pago | Límites mayores en el plan de pago, sin cifras publicadas | La página del producto no detalla cuándo pide confirmación |

En la tabla falta Microsoft: su función de navegación con agente para particulares terminó como prueba
y se integró en otro producto de pago, por ahora solo en Estados Unidos.

### Cómo se lanza una tarea: el ejemplo de Gemini en Chrome

Gemini en Chrome es el que describe con más detalle cada paso en su ayuda, y por eso sirve de ejemplo,
aunque no esté disponible en todos los países. El recorrido es este:

![Esquema del panel de Gemini en Chrome con el encargo escrito, el plan que propone el agente y el botón Start Task destacado; debajo, los controles para tomar el control o detener la tarea](img/06-auto-browse-gemini.svg)

*Esquema de la interfaz de Gemini en Chrome, diciembre de 2026*

1. Pulsa "Ask Gemini", arriba en Chrome, escribe el encargo y pulsa "Submit".
2. Gemini propone un **plan**. Revísalo: es la revisión del
   [bucle externo](03-el-bucle-externo-planificar-revisar-repetir.md) en la que participas tú.
3. Pulsa "Start Task". El agente empieza a navegar y puedes seguirlo ("Check your task").
4. En cualquier momento puedes tomar el control ("Take over task"), devolvérselo ("Give back task") o
   pararlo ("Stop").

En los demás productos los nombres cambian, pero el recorrido es parecido: encargo, plan o primeras
acciones, trabajo con puntos de control y resultado.

### Lo que hacen todos, y en qué cambian

- **Dónde trabajan.** Claude in Chrome y Gemini en Chrome usan tu navegador, con tus sesiones. ChatGPT
  usa uno remoto, separado de tus cuentas. Comet y Opera Neon son navegadores enteros que instalas.
- **Confirmaciones.** Todos dejan los pagos para ti. Claude in Chrome y ChatGPT te dejan elegir cuánto
  preguntan; Gemini te devuelve el control en los pasos más delicados.
- **Precio.** En todos, la capacidad de actuar en la web es de pago, salvo los turnos de prueba de
  Comet en algunas cuentas.

### Ayuda oficial

- [Claude in Chrome](https://claude.com/chrome) y
  [Using Claude in Chrome safely](https://support.claude.com/en/articles/12902428-using-claude-for-chrome-safely), de Anthropic.
- [Auto browse en Gemini en Chrome](https://support.google.com/gemini/answer/16821166?hl=en), de Google.
- [Using cloud browser in ChatGPT](https://help.openai.com/en/articles/20001280) y
  [ChatGPT Work and Codex](https://help.openai.com/en/articles/11752874), de OpenAI.
- [What is Computer?](https://www.perplexity.ai/help-center/en/articles/13837784-what-is-computer) y
  [How credits work](https://www.perplexity.ai/help-center/en/articles/13838041-how-credits-work-on-perplexity), de Perplexity.
- [Planes de Opera Neon](https://www.operaneon.com/subscription), de Opera.

## Ejemplos

### En el proyecto conductor

Con Claude in Chrome y una cuenta de pago, abres una biblioteca digital y pides: "Busca en esta web las
ediciones del *Cantar de Heike* y anota en una tabla el título, el año, el traductor y la licencia de
cada una". Lo dejas en aprobación manual la primera vez, para ver cada paso. Cuando la tabla te convenza,
compárala con las fuentes de la [ficha del nue](../../../proyectos/el-bestiario/criaturas/nue.md).

### En el mundo real

Una agencia de viajes de Barcelona usa el navegador remoto de ChatGPT para comparar los horarios y
precios de los trenes de varias compañías. Como el navegador no tiene ninguna sesión de la agencia,
puede consultar webs desconocidas sin exponer sus cuentas. La reserva final la hace una persona.

### Contraejemplo o caso límite

Una usuaria en España lee que Gemini en Chrome hace tareas por ella y busca el botón "Start Task". No lo
encuentra, porque la navegación automática solo está en Estados Unidos y la India. No es un fallo de su
navegador. Antes de elegir un agente, comprueba en su ayuda en qué países funciona.

## Pruébalo

Este ejercicio es opcional: los agentes de navegador de esta lección son de pago. Si tienes uno, calcula
unos 15 minutos.

1. Elige una tarea de solo lectura en webs públicas, por ejemplo: "Compara el horario y el precio de la
   entrada de tres museos de mi ciudad en sus webs oficiales y dámelo en una tabla".
2. Lánzala con la aprobación manual, si el producto la tiene, o en un navegador sin tus sesiones.
3. Mientras trabaja, anota tres acciones de la lista de pasos y comprueba en la tabla final que los
   datos salen de las webs oficiales.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Si ya pagas un plan que lo incluye, para tareas web repetitivas de solo lectura o con un último paso
  que confirmas tú.
- Un navegador remoto, como el de ChatGPT, cuando la tarea no necesita tus cuentas.

**Cuándo no:**

- No contrates un plan solo por esta función sin comprobar que está disponible en tu país.
- No uses la aprobación automática en tu navegador principal con tus cuentas importantes abiertas.

## Resumen

- Hay agentes de navegador en extensiones, en navegadores propios y en navegadores remotos.
- Actuar en la web es una función de pago en todos los productos comparados.
- Gemini en Chrome solo funciona en Estados Unidos y la India; comprueba siempre el país.
- Todos dejan para ti los pagos y las acciones sensibles, con controles distintos.

## Siguiente lección

[Agentes de uso del ordenador](07-agentes-de-uso-del-ordenador.md)
