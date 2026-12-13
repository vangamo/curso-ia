---
id: 02-03-11
titulo: "SDKs: lo que hacen por ti"
parte: 02
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-03-10, 02-01-15]
volatilidad: estable
revisado: 2026-12
---

# SDKs: lo que hacen por ti

## Qué vas a aprender

- Qué hace un SDK por debajo de una llamada: autenticación, reintentos, tipos y errores.
- Qué cuesta usar un SDK: dependencias, versiones y cambios que rompen tu código.
- Cuándo usar el SDK, la API directamente o una capa propia, como la del curso.

## La idea clave

Un **SDK** es una biblioteca oficial que envuelve las peticiones HTTP de una API. Por debajo hace lo
mismo que tu `raw_request.py`, pero resuelve los detalles que tú tendrías que programar: leer la clave,
reintentar los errores pasajeros, convertir el JSON en objetos con atributos y los códigos de error en
excepciones con nombre. A cambio, añade una dependencia que cambia con el tiempo. Elegir entre SDK, API
directa o una capa propia es elegir qué problemas quieres resolver tú.

## Explicación

### La misma llamada, con y sin SDK

En la lección anterior hiciste la llamada a Mistral AI a mano: construir la dirección, las cabeceras y
el cuerpo, enviar, comprobar el código de estado y buscar el texto dentro del JSON. Con el SDK oficial,
el adaptador de la capa del curso,
[`comun/llm.py`](../../../codigo/comun/llm.py), lo reduce a esto:

```python
from mistralai.client import Mistral

client = Mistral(api_key=key)
response = client.chat.complete(model=model, messages=messages)
text = response.choices[0].message.content
```

No hay ninguna dirección, ninguna cabecera ni ningún código de estado a la vista. El SDK sabe a qué
dirección llamar, cómo poner la clave y dónde está el texto en la respuesta.

### Lo que hace por ti

- **Autenticación.** Pone la clave en la cabecera correcta. Muchos SDK la leen solos de una variable de
  entorno con un nombre fijo, como `OPENAI_API_KEY`, si no se la pasas.
- **Reintentos.** Muchos repiten las peticiones que fallan por motivos pasajeros, como un 429 o un
  503, con esperas crecientes, como hacía tu `ask_with_retry` de la lección
  [Errores y excepciones](../01-python-para-ia/09-errores-y-excepciones.md). Los SDK de OpenAI y de
  Anthropic, por ejemplo, reintentan dos veces por defecto.
- **Tiempos de espera.** Abandona una petición que tarda demasiado, en lugar de esperar para siempre.
- **Tipos.** Convierte el JSON en objetos con atributos: `response.choices[0].message.content` en
  lugar de `data["choices"][0]["message"]["content"]`. El editor los conoce y te los sugiere, como
  viste en la lección [Clases y objetos](../01-python-para-ia/13-clases-y-objetos.md).
- **Errores como excepciones.** Convierte los códigos de estado en excepciones de Python. Algunos SDK
  tienen una por tipo de error, como `AuthenticationError` o `RateLimitError`, que puedes capturar por
  separado.
- **Lo complicado.** Recibir la respuesta a trozos mientras se genera (*streaming*), subir ficheros o
  recorrer resultados que llegan en varias páginas.

### Lo que cuesta

- **Una dependencia más**, con sus propias dependencias. Cada una tiene que instalarse y mantenerse al
  día.
- **Cambios de versión.** Los SDK de IA cambian a menudo, al ritmo de las API. Una versión nueva puede
  cambiar nombres, rutas o formas de llamar, y tu código deja de funcionar al actualizar. Por eso el
  curso fija las versiones con `uv.lock`, como viste en la lección
  [Gestionar dependencias con uv](../01-python-para-ia/12-gestionar-dependencias-con-uv.md).
- **Opacidad.** Cuando algo falla dentro del SDK, ves su traza de error, no la petición HTTP. Saber qué
  hay debajo, como en la lección anterior, te ayuda a entender esos errores.
- **Un SDK por proveedor.** Cada uno tiene su forma de escribir los mensajes y de devolver las
  herramientas. Cambiar de proveedor significa reescribir las llamadas.

### Tres formas de llamar a una API

| Opción | Cuándo conviene | En el curso |
| --- | --- | --- |
| **API directa**, con httpx | No hay SDK, necesitas algo que el SDK no ofrece, o quieres el mínimo de dependencias | `raw_request.py`, para aprender |
| **SDK oficial** | Lo normal: un solo proveedor y un SDK mantenido | Dentro de cada adaptador de `llm.py` |
| **Capa propia** sobre los SDK | Necesitas cambiar de proveedor sin tocar el resto del programa, o probar sin red | `comun/llm.py`, con `ask` y `chat` |

La capa del curso existe por dos motivos que viste en el Módulo 1: elegir proveedor con una variable de
entorno, sin cambiar los programas, y probar con un proveedor falso. A cambio, hay que mantenerla:
cuando un SDK cambia, se cambia su adaptador. Hay bibliotecas de terceros que hacen ese papel para
muchos proveedores, y *frameworks* que añaden mucho más, como cadenas de pasos o agentes completos. Los
verás en la Parte VI, Módulo 7, con el criterio para elegir entre un *framework* y tu propio código.

## Ejemplos

### En el proyecto conductor

Con una clave inventada, `raw_request.py` te muestra el código de estado y el cuerpo, y tú decides qué
hacer. Con `ask()`, el SDK de Mistral AI convierte el mismo 401 en una excepción de Python:

```text
SDKError: API error occurred: Status 401. Body: {"detail":"Invalid API Key"}
```

Fíjate en que no todos los SDK hacen lo mismo. Este, en la versión del curso, usa una excepción genérica,
`SDKError`, para los errores de este tipo; otros, como los de OpenAI y Anthropic, tienen una clase
por tipo de error. Y los reintentos tampoco son iguales: el SDK de Gemini no reintenta salvo que se lo
pidas con una opción. Por eso los programas del Módulo 1 tenían su propia función de reintentos, y por
eso conviene leer qué hace el SDK que usas antes de suponerlo.

### En el mundo real

Una empresa integra un servicio de pagos. Usa su SDK oficial, que firma cada petición, reintenta los
fallos de red sin cobrar dos veces y convierte cada error en una excepción documentada. Programar todo
eso a mano llevaría semanas y sería fácil equivocarse en algo tan delicado como un cobro duplicado.

### Contraejemplo o caso límite

Muchos tutoriales de Mistral AI empiezan con `from mistralai import Mistral`. Con la versión del SDK
que fija el curso, esa línea falla con `ImportError`: el cliente ahora se importa desde
`mistralai.client`. El tutorial no está mal: se escribió para otra versión. Cuando un ejemplo de un SDK
no funciona, comprueba primero qué versión tienes, con `uv pip show mistralai`, y busca la documentación
de esa versión.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa el SDK oficial cuando existe y está mantenido: te ahorra reintentos, tipos y errores.
- Crea una capa propia fina cuando necesites cambiar de proveedor o probar sin red, como la del curso.

**Cuándo no:**

- No añadas un SDK para una sola petición sencilla a una API pequeña: httpx basta.
- No actualices un SDK sin fijar la versión y sin ejecutar las pruebas después.

## Resumen

- Un SDK envuelve las peticiones HTTP de una API en funciones y objetos de tu lenguaje.
- Resuelve la autenticación, los reintentos, los tiempos de espera, los tipos y los errores.
- Cuesta una dependencia que cambia: fija su versión y lee la documentación de esa versión.
- API directa, SDK o capa propia: elige según cuántos proveedores uses y qué quieras controlar.
- La capa del curso existe para cambiar de proveedor con una variable y probar sin red.

## Siguiente lección

[Secretos y variables de entorno](12-secretos-y-variables-de-entorno.md)
