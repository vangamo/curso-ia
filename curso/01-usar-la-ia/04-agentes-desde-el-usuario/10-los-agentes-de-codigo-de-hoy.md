---
id: 01-04-10
titulo: 'Los agentes de código de hoy'
parte: 01
modulo: 04
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [01-04-09]
volatilidad: volatil
revisado: 2026-12
---

# Los agentes de código de hoy

## Qué vas a aprender

- Qué agentes de código ofrecen hoy varios proveedores y cuáles no exigen programar.
- Dónde trabaja cada uno, en qué planes está y qué aprobaciones pide.
- Por dónde empezar si no programas.

## La idea clave

Para quien no programa, la puerta de entrada son las webs que construyen aplicaciones, como Lovable, que
tiene un plan gratuito. Los agentes de código de los grandes proveedores (Codex, Claude Code, Antigravity
y Vibe) están pensados sobre todo para programadores: trabajan en el terminal, en el editor o sobre un
proyecto guardado en internet.

## Explicación

Esta lección es de tipo herramienta: los nombres, los planes y los límites cambian cada pocos meses. Los
datos están comprobados en la ayuda oficial de cada producto en la fecha de `revisado`, y si algo no
coincide con lo que ves, manda la ayuda oficial. Qué es un agente de código y cómo usarlo sin programar lo
tienes en la lección [Agentes de código](09-agentes-de-codigo.md).

### Cinco agentes de código

| Producto | Dónde trabaja | ¿Exige programar? | Plan | Aprobaciones |
| --- | --- | --- | --- | --- |
| Lovable (Lovable, Suecia) | En su web: describes la aplicación y la ves funcionando | No | Plan gratuito con 5 créditos de construcción al día (como mucho 30 al mes) y 20 créditos al mes para alojar la aplicación; planes de pago Pro y Business | La ayuda consultada no las describe |
| Codex (OpenAI, Estados Unidos) | En la aplicación de escritorio de ChatGPT, en el terminal, en el editor y en la nube ("Codex Cloud") | En la nube y el terminal, sí: trabaja sobre un proyecto de código | Incluido en todos los planes de ChatGPT, también Free y Go, para usarlo en tu ordenador. Codex Cloud solo en planes de pago, desde Plus | Pide aprobación antes de las acciones sensibles; en el escritorio puedes delegar la revisión ("Approve for me") |
| Claude Code (Anthropic, Estados Unidos) | En el terminal, en el editor, en la aplicación de escritorio y en la web (claude.ai/code), donde trabaja en la nube sobre un proyecto de GitHub | Sí: trabaja sobre un proyecto de código | Planes de pago Pro, Max y Ultra; Team y Enterprise, con sus propias condiciones | En la nube, entrega los cambios en una rama nueva para que los revises antes de aceptarlos. Límite de uso cada 5 horas y semanal |
| Antigravity (Google, Estados Unidos) | Un editor de código de escritorio, con agentes, y su versión para el terminal | Sí | Plan individual gratuito con límites semanales; planes de pago con más uso | La página de precios no las describe |
| Vibe Code (Mistral AI, Francia) | En el terminal, en el editor, en la aplicación de escritorio y en la web, sobre un proyecto de GitHub | Sí | La documentación consultada no detalla los planes | Pide aprobación antes de órdenes sensibles; por defecto, aplica los cambios en los archivos sin preguntar, salvo que elijas que también te pregunte |

No hay esquema de pantalla: en todos, el agente se usa desde un cuadro de texto como el de un *chatbot*,
y lo que cambia es dónde se ve el resultado, que la tabla ya explica.

### Si no programas: empieza por la web

Para seguir este curso sin programar, la opción más directa es Lovable:

1. Entras en su web y describes la aplicación, con ejemplos de lo que debe hacer.
2. El agente construye la aplicación y te la enseña funcionando en la misma página.
3. La pruebas y pides cambios de uno en uno.
4. Cuando te convence, puedes publicarla con un enlace.

Cada mensaje que construye gasta créditos, así que el plan gratuito da para una herramienta pequeña o
para unos cuantos cambios al día, no para un proyecto grande.

Si ya pagas ChatGPT, Codex en la aplicación de escritorio es otra puerta de entrada: le pides el programa
en lenguaje natural y trabaja en una carpeta de tu ordenador. Antes, decide qué carpeta le das y deja
activadas las aprobaciones.

### Si programas, o lo harás

Codex, Claude Code, Antigravity y Vibe Code trabajan sobre proyectos de código, a menudo guardados en
GitHub, un servicio para guardar y compartir código. Los usarás a partir de la
[Parte II](../../02-bases-tecnicas/03-entorno-de-desarrollo/13-desarrollo-asistido-por-ia.md), cuando el curso empiece a programar. Cuatro diferencias
para elegir entonces:

- **Precio de entrada.** Codex en local y Antigravity tienen opciones gratuitas; Claude Code es de pago.
- **Nube o local.** Claude Code en la web, Codex Cloud y Vibe Code en la web trabajan en la nube y te
  entregan los cambios para revisar; en local, trabajan en tu ordenador.
- **Aprobaciones.** Vibe Code cambia los archivos sin preguntar por defecto; revisa ese ajuste.
- **Proveedor europeo.** Vibe Code es la opción de Mistral AI, con sede en Francia.

### Ayuda oficial

- [Precios de Lovable](https://lovable.dev/pricing).
- [Using Codex with your ChatGPT plan](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)
  y [Using Codex Cloud](https://help.openai.com/en/articles/20001545-using-codex-cloud), de OpenAI.
- [Use Claude Code in the cloud](https://support.claude.com/en/articles/12618689-use-claude-code-in-the-cloud), de Anthropic.
- [Precios de Antigravity](https://antigravity.google/pricing), de Google.
- [Vibe Code](https://docs.mistral.ai/vibe/code), de Mistral AI.

## Ejemplos

### En el proyecto conductor

Con el plan gratuito de Lovable, pides el buscador de criaturas de la lección anterior y pegas los datos
de cinco fichas: nombre, región y nivel de desafío. Pruebas a buscar "cue" y comprobar que aparece el
[cuélebre](../../../proyectos/el-bestiario/criaturas/cuelebre.md), y "xyz" para ver qué pasa cuando no
hay resultados. Con dos o tres cambios tienes un buscador que funciona, sin haber leído una línea de
código.

### En el mundo real

Un equipo de producto quiere enseñar a dirección cómo sería una herramienta interna para reservar salas.
La diseñadora construye un prototipo con Lovable en una mañana, con datos inventados. Dirección lo prueba,
aprueba la idea y el equipo técnico la construye después con Claude Code sobre el código de la empresa,
revisando cada cambio antes de aceptarlo.

### Contraejemplo o caso límite

Alguien que no programa instala un agente de código en el terminal porque lo ha visto recomendado. Al
primer mensaje le pide aprobar una orden que no entiende, la aprueba sin leerla y el agente reorganiza la
carpeta de documentos que tenía abierta. Ninguna herramienta es mala por sí misma, pero el terminal no es
el punto de partida para quien no programa: empieza por la web, donde el agente no toca tus archivos.

## Pruébalo

Calcula unos 20 minutos. Funciona con el plan gratuito de Lovable.

1. Pide una herramienta pequeña de tu día a día, con un ejemplo de resultado: "Una calculadora de
   propinas: escribo el importe y el número de personas, y me dice cuánto paga cada una con un 10 % de
   propina. Con 50 euros y 4 personas, 13,75 euros".
2. Pruébala con tu ejemplo y con dos casos raros, como 0 personas o un importe con decimales.
3. Pide un cambio por cada fallo que encuentres y anota cuántos créditos has gastado.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Lovable, si no programas y quieres una herramienta pequeña o un prototipo sin pagar.
- Codex en el escritorio, si ya pagas ChatGPT y la tarea trabaja con archivos de una carpeta.
- Los demás, cuando programes o trabajes con un equipo técnico.

**Cuándo no:**

- No empieces por el terminal si no programas.
- No publiques una aplicación con datos personales hecha solo con el plan gratuito y sin revisión
  técnica.

## Resumen

- Lovable construye aplicaciones desde su web y tiene un plan gratuito con créditos diarios.
- Codex está en todos los planes de ChatGPT para usarlo en local; su versión en la nube es de pago.
- Claude Code es de pago; Antigravity tiene un plan individual gratuito; Vibe Code es la opción europea.
- Si no programas, empieza por la web; los demás los usarás cuando programes.

## Siguiente lección

[Orquestación y subagentes](11-orquestacion-y-subagentes.md)
