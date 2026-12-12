---
id: 01-06-02
titulo: 'Los controles de privacidad en los chatbots de hoy'
parte: 01
modulo: 06
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [01-06-01]
volatilidad: volatil
revisado: 2026-12
---

# Los controles de privacidad en los chatbots de hoy

## Qué vas a aprender

- Dónde se desactiva en ChatGPT, Claude, Gemini y Vibe el uso de tus conversaciones para entrenar.
- Cuánto tiempo guardan tus conversaciones y cómo se borran y se exportan.
- Qué cambia en los planes de empresa.

## La idea clave

En ChatGPT, Gemini y Vibe, el uso de tus conversaciones para entrenar viene activado en los planes
personales, y lo desactivas tú en los ajustes. Desactivarlo no borra lo que ya has compartido ni impide
que se guarde un tiempo. En los planes de empresa, la política la fija quien administra la cuenta, y en
ChatGPT, Claude y Vibe, por defecto, tus datos no se usan para entrenar.

## Explicación

Esta lección es de tipo herramienta: los menús, los plazos y las condiciones cambian a menudo. Los datos
están comprobados en la ayuda oficial de cada producto en la fecha de `revisado`, y si algo no coincide con
lo que ves, manda la ayuda oficial. Los nombres de los menús están tomados de la ayuda en inglés. Qué
información no compartir lo tienes en [Qué no compartir con un asistente](01-que-no-compartir-con-un-asistente.md),
y la memoria y las conversaciones que no dejan recuerdos, en
[La memoria en los chatbots de hoy](../02-chatbots-y-asistentes/06-la-memoria-en-los-chatbots-de-hoy.md).

### El uso para entrenar

| *Chatbot* | Por defecto, en los planes personales | Dónde se desactiva |
| --- | --- | --- |
| ChatGPT (OpenAI, Estados Unidos) | Activado en Free, Plus y Pro | "Settings" > "Data controls" > "Improve the model for everyone" |
| Claude (Anthropic, Estados Unidos) | La ayuda consultada no lo dice | "Settings" > "Privacy" > "Help improve our AI models" |
| Gemini (Google, Estados Unidos) | Activado para mayores de 18 años | "Settings" > "Gemini History": desmarca el contenido de las conversaciones ("Chat content including text & uploads") y pulsa "Turn off" |
| Vibe (Mistral AI, Francia) | Activado | En la web, en el panel de administración de tu cuenta: "Vibe" > "Privacy" > "Allow your interactions to be used to train our models". En el móvil: "Settings" > "Data & Account Controls" > "Enable data sharing" |

![Esquema de los ajustes de ChatGPT con la sección Data controls abierta, el interruptor Improve the model for everyone destacado y debajo la opción Export data](img/02-controles-de-datos-chatgpt.svg)

*Esquema de la interfaz de ChatGPT, diciembre de 2026*

Dos matices que la ayuda de cada producto aclara:

- **Desactivarlo afecta a lo que viene.** En ChatGPT y en Claude, el ajuste se aplica a las
  conversaciones futuras. En Claude, lo que ya se usó para entrenar sigue en los modelos ya entrenados.
- **Las valoraciones cuentan aparte.** En ChatGPT, si valoras una respuesta con el pulgar, toda esa
  conversación puede usarse para entrenar aunque hayas desactivado el ajuste. Claude guarda las
  valoraciones cinco años.

### Cuánto se guarda y cómo se borra

- **ChatGPT.** Las conversaciones se quedan en tu historial hasta que las borras. Las conversaciones
  temporales no aparecen en el historial, pero pueden guardarse hasta 30 días por seguridad.
- **Claude.** Una conversación borrada desaparece del historial al momento y de sus servidores en 30 días.
  Si tienes activado el uso para entrenar, guarda datos desidentificados hasta cinco años. Las
  conversaciones marcadas por incumplir sus normas se guardan más tiempo.
- **Gemini.** El historial se borra solo a los 18 meses, y puedes elegir 3, 18 o 36 meses, o no borrarlo.
  Con el historial desactivado, guarda las conversaciones unos dos meses para dar el servicio. Su ayuda
  dice que **personas revisan una parte de las conversaciones**, y las revisadas se guardan hasta tres
  años, aunque las borres.
- **Vibe.** Su ayuda dice que guarda los datos mientras se tratan para el servicio, sin un plazo fijo
  para las conversaciones borradas.

### Exportar tus datos

Los cuatro permiten descargar una copia de tus datos, útil antes de cambiar de servicio o de borrar la
cuenta:

| *Chatbot* | Cómo se exporta |
| --- | --- |
| ChatGPT | "Settings" > "Data controls" > "Export data". Llega un enlace por correo que caduca a las 24 horas |
| Claude | "Settings" > "Privacy" > "Export data", en la web o el escritorio, no en el móvil. El enlace caduca a las 24 horas |
| Gemini | Con Google Takeout, la herramienta para descargar los datos de tu cuenta de Google |
| Vibe | Con el botón "Export" del panel de administración de tu cuenta |

### Los planes de empresa

ChatGPT Business, Enterprise y Edu, Claude Team y Enterprise, y Vibe Enterprise no usan por defecto tus
datos para entrenar. En las cuentas de trabajo o de centro educativo de Gemini, los ajustes los controla
el administrador. En todos, quien administra la cuenta decide cuánto tiempo se guardan las conversaciones,
y a veces tú no puedes cambiarlo ni exportar tus datos. Si usas un asistente con tu cuenta de trabajo, la
política que manda es la de tu empresa.

### Ayuda oficial

- [Data Controls FAQ](https://help.openai.com/en/articles/7730893) y
  [How do I export my ChatGPT history](https://help.openai.com/en/articles/7260999), de OpenAI.
- [Model improvement privacy settings](https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-settings)
  y [How long do you store my data](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data),
  de Anthropic.
- [Gemini Apps Privacy Hub](https://support.google.com/gemini/answer/13594961) y
  [Gemini History](https://support.google.com/gemini/answer/13278892), de Google.
- [Opt out of training](https://help.mistral.ai/en/articles/455207-can-i-opt-out-of-my-input-or-output-data-being-used-for-training)
  y [Export your data from Vibe](https://help.mistral.ai/en/articles/347623-how-do-i-export-my-data-from-vibe),
  de Mistral AI.

## Ejemplos

### En el proyecto conductor

Antes de pedir ayuda a Gemini con la guía del mundo de *El Bestiario*, no te preocupa que se use para
entrenar: es un mundo de fantasía con fuentes públicas. Pero vas a pegar también las notas de una partida
con comentarios de tus amigos. Desactivas el historial de Gemini para esa sesión o, mejor, quitas los
comentarios. Recuerda que, aun con el historial desactivado, Gemini guarda la conversación unos dos meses.

### En el mundo real

Una abogada usa Claude con su cuenta personal para mejorar la redacción de sus artículos de divulgación.
Desactiva el uso para entrenar y no pega nunca escritos de casos reales. Para los casos, su despacho ha
contratado un plan de empresa con condiciones revisadas, en el que el administrador fija cuánto se guardan
las conversaciones.

### Contraejemplo o caso límite

Un usuario desactiva el uso para entrenar en ChatGPT y, convencido de que ya nada sale de su cuenta, pega
el informe médico de su padre. El ajuste solo dice que no se usará para entrenar: la conversación se
guarda en su historial, y sigue estando en los servidores de otra empresa. Los ajustes reducen el riesgo,
pero no convierten un *chatbot* personal en un sitio adecuado para datos de salud.

## Pruébalo

Abre los ajustes del *chatbot* que más usas y comprueba tres cosas: si el uso para entrenar está activado,
cuánto tiempo se guarda tu historial y cómo se exportan tus datos. Decide qué ajuste quieres y cámbialo si
hace falta. Calcula unos 10 minutos.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Desactiva el uso para entrenar si compartes trabajo propio que no quieres que alimente un modelo.
- Exporta tus datos antes de cambiar de servicio o de borrar tu cuenta.

**Cuándo no:**

- No uses estos ajustes como permiso para compartir datos sensibles o de terceros.
- No cambies los ajustes de una cuenta de trabajo por tu cuenta: sigue la política de tu empresa.

## Resumen

- ChatGPT, Gemini y Vibe usan tus conversaciones para entrenar si no lo desactivas.
- Desactivarlo afecta a lo que viene, no borra lo compartido ni impide que se guarde un tiempo.
- En Gemini, personas revisan una parte de las conversaciones y las guardan hasta tres años.
- Los cuatro permiten exportar tus datos.
- En los planes de empresa decide el administrador, y la política de la empresa manda.

## Siguiente lección

[Verificar respuestas](03-verificar-respuestas.md)
