---
id: 02-01-14
titulo: "Cómo funciona una API de LLM"
parte: 02
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-01-05, 01-01-06, 02-01-04, 02-01-05]
volatilidad: estable
revisado: 2026-12
---

# Cómo funciona una API de LLM

## Qué vas a aprender

- Qué viaja en una petición a un LLM: los mensajes con sus roles, el *prompt* de sistema y los
  parámetros.
- Qué devuelve la respuesta, cómo se cuentan los *tokens* y cómo se calcula el coste.
- Por qué la API no recuerda nada y tu programa tiene que enviar el historial entero en cada petición.

## La idea clave

Una llamada a un LLM es una pregunta y una respuesta, sin memoria: tu programa envía la conversación
completa, con un rol en cada mensaje, y el proveedor devuelve el siguiente mensaje y cuántos *tokens*
ha procesado. Todo lo que el modelo "sabe" de la conversación es lo que va en esa petición.

## Explicación

### De `ask()` a lo que pasa por debajo

En [Tu primera llamada a un LLM](04-tu-primera-llamada-a-un-llm.md), `ask()` enviaba una pregunta y
devolvía un texto. Por debajo, tu programa construye una petición, la envía por internet al servidor
del proveedor y espera su respuesta:

```mermaid
sequenceDiagram
    participant P as Tu programa
    participant A as API del proveedor
    participant M as Modelo
    P->>A: Petición: clave, modelo, mensajes y parámetros
    A->>A: Comprueba la clave y los límites del plan
    A->>M: Convierte los mensajes en tokens
    M->>A: Genera la respuesta, token a token
    A->>P: Respuesta: mensaje nuevo y tokens usados
```

> **Primer contacto: HTTP.** La petición y la respuesta viajan con HTTP, el mismo protocolo que usa
> tu navegador para pedir una página web. Basta con saber que cada petición va a una dirección del
> proveedor, lleva tu clave y unos datos en formato JSON, y vuelve con un código de estado (los de la
> lección [Errores y excepciones](09-errores-y-excepciones.md)) y otro JSON. La lección
> [HTTP, REST y JSON](../03-entorno-de-desarrollo/10-http-rest-y-json.md) lo explica a fondo y hace
> esta misma petición a mano.

### La petición: mensajes con roles

El centro de la petición es una lista de **mensajes**. Cada uno es un diccionario con un **rol**, que
dice quién habla, y un contenido:

| Rol | Quién habla | Para qué |
| --- | --- | --- |
| `system` | Quien programa la aplicación | Instrucciones generales: personalidad, tono, límites, formato |
| `user` | La persona que usa la aplicación | Sus preguntas y peticiones |
| `assistant` | El modelo | Sus respuestas anteriores en la conversación |

El primer mensaje suele ser el **[*prompt* de sistema](../../glosario.md#p)**: las instrucciones que
la aplicación da al modelo y que la persona usuaria no ve. Es la versión programada de las
instrucciones personalizadas que configurabas en los *chatbots* de la Parte I. Cómo escribirlo bien
lo verás en la Parte V, Módulo 4,
[Prompt engineering programático](../../05-ia-generativa/04-prompt-engineering-programatico/README.md).

Además de los mensajes, la petición lleva:

- **El modelo**, por su identificador, como `gemini-3.8-flash` o `mistral-small-latest`.
- **Parámetros** que ajustan la generación. Los más comunes son el **máximo de *tokens*** de la
  respuesta, que la corta si se alarga, y la **temperatura**, que regula cuánto varía el modelo al
  elegir cada palabra. Cómo funciona la temperatura por dentro lo verás en la Parte V, Módulo 2,
  [Comportamiento y decodificación](../../05-ia-generativa/02-comportamiento-y-decodificacion/README.md).
- **La clave**, que identifica tu cuenta.

Con pequeñas diferencias de nombres entre proveedores, el cuerpo JSON de una petición se parece a esto:

```json
{
  "model": "nombre-del-modelo",
  "max_tokens": 500,
  "messages": [
    {"role": "system", "content": "Eres el bibliotecario de El Bestiario. Responde en una frase."},
    {"role": "user", "content": "¿Qué es un kappa?"}
  ]
}
```

### La respuesta: el mensaje nuevo y la cuenta

La respuesta trae, también en JSON:

- **El mensaje del modelo**, con rol `assistant`.
- **El motivo de parada**: si terminó porque había acabado, porque llegó al máximo de *tokens* o
  porque quiere usar una herramienta, que verás en
  [Herramientas: el modelo pide, tu código ejecuta](17-herramientas-el-modelo-pide-tu-codigo-ejecuta.md).
- **El uso**: cuántos *tokens* de entrada ha leído y cuántos de salida ha generado.

Los *tokens* son los trozos de texto con los que trabaja el modelo; los viste
en [Tokens: cómo lee un LLM](../../01-usar-la-ia/01-que-es-la-ia-hoy/05-tokens-como-lee-un-llm.md). En
la API importan por dos razones. Los límites del plan se miden en *tokens* por minuto o por día. Y en
los planes de pago se cobran por separado los de entrada y los de salida, con un precio por millón de
*tokens*, más alto para la salida. Con un precio inventado de 1 € por millón de *tokens* de entrada y
4 € por millón de salida, una petición de 2.000 *tokens* de entrada y 500 de salida cuesta 0,002 € +
0,002 € = 0,004 €. Parece poco, pero un programa que hace 100.000 peticiones al día gasta 400 € al día.

El código común del curso guarda ese uso en el objeto `Reply` que devuelve `chat()`, en los atributos
`input_tokens` y `output_tokens`.

### La API no recuerda nada

Esta es la idea más importante de la lección. Un *chatbot* parece recordar la conversación, pero la
API que hay debajo no guarda nada entre una petición y la siguiente: cada petición es independiente.
Si en la segunda pregunta envías solo "¿Y qué le pasa si se le derrama el agua?", el modelo no sabe de
qué criatura hablas.

Para mantener una conversación, tu programa guarda el historial y lo **reenvía entero** en cada
petición: el *prompt* de sistema, la primera pregunta, la primera respuesta, la segunda pregunta... El
*chatbot* hace exactamente eso por ti.

De ahí salen dos consecuencias que ya conoces desde el lado del usuario:

- **El coste crece con la conversación.** Cada turno vuelve a pagar los *tokens* de todos los
  anteriores.
- **La conversación tiene un límite.** Cuando el historial no cabe en la
  **[ventana de contexto](../../glosario.md#v)**, que viste en
  [La ventana de contexto](../../01-usar-la-ia/01-que-es-la-ia-hoy/06-la-ventana-de-contexto.md), hay
  que recortarlo o resumirlo. Lo programarás en
  [Una conversación desde Python](16-una-conversacion-desde-python.md).

## Ejemplos

### En el proyecto conductor

El programa [`stateless.py`](../../../codigo/02-bases-tecnicas/01-python-para-ia/14-como-funciona-una-api-de-llm/stateless.py)
hace dos preguntas sobre el [kappa](../../../proyectos/el-bestiario/criaturas/kappa.md). La segunda
solo tiene sentido si el modelo recuerda la primera, así que el programa añade cada respuesta al
historial y lo reenvía:

```python
messages = [{"role": "system", "content": SYSTEM_PROMPT}]
for question in questions:
    messages.append({"role": "user", "content": question})
    reply = chat(messages)
    # Sin esta línea, en el turno siguiente el modelo no sabría qué respondió
    messages.append({"role": "assistant", "content": reply.text})
```

Ejecutado con el proveedor predeterminado, el programa muestra cuántos mensajes envió en cada turno y
los *tokens* que contó el proveedor:

```text
Turno 1: 2 mensajes enviados, 26 tokens de entrada, 56 de salida
  [...] el kappa figura como un peligroso yokai acuático del folclore japonés [...]
Turno 2: 4 mensajes enviados, 100 tokens de entrada, 47 de salida
  [...] al derramarse el agua de su coronilla, la criatura queda privada al instante de toda su fuerza [...]
```

Los *tokens* de entrada casi se cuadruplican en el segundo turno, aunque la pregunta es corta: incluyen
la primera pregunta y la primera respuesta. Con otro proveedor las cifras cambian, porque cada uno
trocea el texto a su manera, pero crecen igual.

### En el mundo real

Una empresa lanza un asistente de soporte con un *prompt* de sistema de 3.000 *tokens*: la política de
devoluciones, el tono y los productos. Como se reenvía en cada turno, una conversación de diez turnos
paga esos 3.000 *tokens* diez veces, más el historial creciente. Al revisar la factura del primer mes,
el equipo acorta el *prompt* de sistema y limita el historial a los últimos turnos. La factura baja a
menos de la mitad sin que las respuestas empeoren. Varios proveedores ofrecen además un descuento por
reenviar la misma parte inicial de la petición, la caché de *prompts*, que verás en la Parte VII, Módulo 4,
[Rendimiento y coste](../../07-produccion-negocio/04-rendimiento-y-coste/README.md).

### Contraejemplo o caso límite

Un programa guarda el historial pero se olvida de añadir las respuestas del modelo, solo las preguntas.
El modelo recibe varias preguntas seguidas sin respuestas entre medias, y en cada turno responde a
todas otra vez, o mezcla las respuestas. El historial tiene que reflejar la conversación tal como fue,
con los roles en orden.

## Resumen

- Una petición lleva el modelo, los parámetros y una lista de mensajes con rol `system`, `user` o
  `assistant`.
- La respuesta trae el mensaje nuevo, el motivo de parada y los *tokens* de entrada y de salida.
- Los *tokens* marcan los límites del plan y el coste, con la salida más cara que la entrada.
- La API no recuerda nada: el programa reenvía el historial entero en cada petición, y por eso el coste
  crece con la conversación.

## Siguiente lección

[Las API de LLM de hoy](15-las-api-de-llm-de-hoy.md)
