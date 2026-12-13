---
id: 02-03-10
titulo: "HTTP, REST y JSON"
parte: 02
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-14, 02-03-01]
volatilidad: estable
revisado: 2026-12
---

# HTTP, REST y JSON

## Qué vas a aprender

- Cómo funciona una petición HTTP: método, dirección, cabeceras, cuerpo y código de estado.
- Qué significa que una API sea REST y por qué casi todas intercambian JSON.
- Cómo hacer a mano, con httpx, la misma llamada a un LLM que hace `ask()`.

## La idea clave

Cuando tu programa llama a un LLM, envía una **petición [HTTP](../../glosario.md#h)**: un mensaje de texto con un **método**,
como POST; una **dirección**; unas **cabeceras**, que llevan, por ejemplo, la clave; y un **cuerpo** en
JSON con la pregunta. El servidor devuelve una **respuesta** con un **[código de estado](../../glosario.md#c)**, que dice si
todo fue bien, y otro cuerpo en JSON con el texto. Todo lo demás, los SDK y la capa del curso, son
ayudas para construir y leer esos mensajes.

## Explicación

### Petición y respuesta

HTTP es el protocolo de la web: el mismo con el que tu navegador pide una página. Funciona siempre igual:
un **cliente**, tu programa, envía una **petición** a un **servidor**, y el servidor devuelve una
**respuesta**. Cada petición es independiente: el servidor no recuerda las anteriores, como viste con
las API de LLM en la lección
[Cómo funciona una API de LLM](../01-python-para-ia/14-como-funciona-una-api-de-llm.md).

```mermaid
sequenceDiagram
    participant P as Tu programa
    participant S as API del proveedor
    P->>S: POST /v1/chat/completions<br/>Cabeceras: Authorization, Content-Type<br/>Cuerpo JSON: modelo y mensajes
    S-->>P: 200 OK<br/>Cabecera: Content-Type: application/json<br/>Cuerpo JSON: respuesta y tokens
```

### Las partes de una petición

- **Método.** Qué quieres hacer. Los más comunes son **GET**, leer algo; **POST**, enviar datos para
  que el servidor haga algo con ellos, como generar una respuesta; **PUT** o **PATCH**, modificar; y
  **DELETE**, borrar. Las llamadas a un LLM son POST, porque envías la conversación.
- **Dirección**, o URL. A qué servidor y a qué recurso: `https://api.mistral.ai/v1/chat/completions`.
  `https` indica que la comunicación va cifrada.
- **Cabeceras.** Pares de nombre y valor con información sobre la petición. `Content-Type:
  application/json` dice que el cuerpo es JSON. La clave suele ir en una cabecera: `Authorization:
  Bearer <clave>` en Mistral AI y OpenAI, o `x-goog-api-key: <clave>` en Gemini.
- **Cuerpo.** Los datos que envías. En las API de LLM, un objeto JSON con el modelo y los mensajes.

### Las partes de una respuesta

La respuesta tiene cabeceras y cuerpo, y un **código de estado** de tres cifras. La primera cifra dice
el tipo:

| Familia | Significado | Ejemplos |
| --- | --- | --- |
| 2xx | Todo fue bien | 200 OK |
| 4xx | El problema está en tu petición | 400 petición incorrecta, 401 sin autorización, 402 pago necesario, 404 no existe, 429 demasiadas peticiones |
| 5xx | El problema está en el servidor | 500 error interno, 503 servicio no disponible |

Es la distinción que usaste en la lección
[Errores y excepciones](../01-python-para-ia/09-errores-y-excepciones.md) para decidir qué reintentar:
un 4xx no se arregla repitiendo la misma petición, salvo el 429, que pide esperar; un 5xx suele ser
pasajero.

### REST y JSON

Una API **REST** organiza lo que ofrece como **recursos** con su propia dirección, y usa los métodos de
HTTP con su significado: `GET /criaturas` listaría criaturas, `GET /criaturas/hidra` leería una y
`DELETE /criaturas/hidra` la borraría. No es un estándar estricto, sino un estilo, y muchas API se
llaman REST aunque lo sigan solo en parte. Las de los LLM son un ejemplo: casi todo es un POST a una
dirección que hace algo, como generar una respuesta.

Los datos casi siempre viajan en **JSON**, el formato que conoces desde la lección
[Leer y escribir ficheros](../01-python-para-ia/08-leer-y-escribir-ficheros.md): texto que se convierte
en diccionarios y listas de Python con `json.loads` y al revés con `json.dumps`.

### Una llamada a un LLM, a mano

El programa
[`raw_request.py`](../../../codigo/02-bases-tecnicas/03-entorno-de-desarrollo/10-http-rest-y-json/raw_request.py)
hace lo mismo que `ask()`, pero sin SDK, con **httpx**, una biblioteca para hacer peticiones HTTP.
Primero construye la petición. Para Mistral AI:

```python
{
    "method": "POST",
    "url": "https://api.mistral.ai/v1/chat/completions",
    "headers": {"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    "json": {"model": model, "messages": [{"role": "user", "content": prompt}]},
}
```

Después la envía y lee la respuesta:

```python
response = client.request(request["method"], request["url"], headers=request["headers"], json=request["json"])
print(f"Código de estado: {response.status_code}", file=sys.stderr)
response.raise_for_status()
text, tokens_in, tokens_out = parse_response(provider, response.json())
```

El parámetro `json=` convierte el diccionario en texto JSON y pone la cabecera adecuada.
`raise_for_status()` lanza una excepción si el código es 4xx o 5xx, y `response.json()` convierte el
cuerpo de la respuesta en un diccionario. Para Gemini cambian la dirección, la cabecera de la clave y la
forma del JSON, pero no la idea. Con `LLM_PROVIDER=mistral` en `.env`, ejecutado desde `codigo/`:

```text
Código de estado: 200
Tokens: 30 de entrada, 30 de salida
El cuélebre vive en cuevas profundas y bosques oscuros de Asturias y Cantabria, según la mitología asturiana.
```

Y con una clave inventada:

```text
Código de estado: 401
La API respondió con un error 401: {"detail":"Invalid API Key"}
```

El cuerpo de un error suele explicar qué ha pasado: léelo siempre antes de buscar en otro sitio.

## Ejemplos

### En el proyecto conductor

Las pruebas de `raw_request.py` no se conectan a ningún servidor. Usan un **transporte falso** de httpx
que responde lo que la prueba decide, como el proveedor falso de la lección
[Comprobar tu código con pruebas](../01-python-para-ia/18-comprobar-tu-codigo-con-pruebas.md), pero a
nivel de HTTP. Así se comprueba que la petición lleva la clave en la cabecera y la pregunta en el
cuerpo, y que un 401 lanza una excepción, sin gastar nada. La prueba `real`, que se ejecuta con
`uv run pytest -m real`, sí llama al proveedor.

### En el mundo real

Un servicio de envíos ofrece una API REST para consultar paquetes: un `GET` a
`/envios/ES123456789` devuelve un JSON con el estado y la ubicación. Una tienda en línea la usa para
mostrar a cada cliente dónde está su pedido. Ninguna de las dos empresas sabe en qué lenguaje está
programada la otra: les basta con HTTP y JSON.

### Contraejemplo o caso límite

Los códigos de estado son una convención, y no todas las API la siguen igual. Con una clave inventada,
Mistral AI responde con 401, sin autorización, como cabría esperar; pero Gemini responde con 400,
petición incorrecta, y explica en el cuerpo que la clave no es válida. Un programa que solo trata el 401
como "clave mala" no reconocería el error de Gemini. Comprueba en la documentación de cada API qué
códigos devuelve, y lee el cuerpo de los errores.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa HTTP directamente con httpx cuando una API no tiene SDK para Python, o cuando necesitas una
  función nueva que el SDK todavía no incluye.
- Entiende las peticiones aunque uses un SDK: los errores que verás son códigos de estado y cuerpos JSON.

**Cuándo no:**

- Si hay un SDK oficial y bien mantenido, úsalo: te ahorra reintentos, tipos y cambios de formato. Lo
  verás en la próxima lección.
- No escribas la clave en el código ni la imprimas en los mensajes de error.

## Resumen

- Una petición HTTP tiene método, dirección, cabeceras y cuerpo; la respuesta, código de estado,
  cabeceras y cuerpo.
- Los códigos 2xx son éxito, los 4xx errores de tu petición y los 5xx errores del servidor.
- Una API REST organiza sus recursos por direcciones y usa los métodos de HTTP; casi todas usan JSON.
- Las llamadas a un LLM son un POST con la clave en una cabecera y la conversación en el cuerpo.
- httpx hace peticiones desde Python; un transporte falso permite probarlas sin red.

## Siguiente lección

[SDKs: lo que hacen por ti](11-sdks-lo-que-hacen-por-ti.md)
