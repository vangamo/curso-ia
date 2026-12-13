---
id: 02-01-15
titulo: "Las API de LLM de hoy"
parte: 02
modulo: 01
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [02-01-04, 02-01-13, 02-01-14]
volatilidad: volatil
revisado: 2026-12
---

# Las API de LLM de hoy

## Qué vas a aprender

- Qué proveedores de API de LLM puedes usar en el curso, cuáles tienen plan gratuito y cómo conseguir
  la clave de cada uno.
- Cómo elegir el proveedor y el modelo en `codigo/.env`, sin tocar el código.
- Cómo está hecha por dentro la capa de proveedores del curso, `comun/llm.py`.

## La idea clave

Todos los proveedores ofrecen lo mismo, una API que recibe mensajes y devuelve una respuesta, pero
cada uno con su SDK, sus nombres y sus condiciones. La capa del curso los traduce a una sola forma, y
tú eliges proveedor con una línea de `.env`. Lo que cambia de verdad entre ellos es el precio, el plan
gratuito, la calidad de cada modelo y qué hacen con tus datos.

## Explicación

### Los proveedores del curso

La tabla recoge los cinco proveedores que admite el código común. Los datos se comprobaron en la
documentación oficial de cada uno, y con una llamada real cuando se indica, en diciembre de 2026.
Cambian a menudo: antes de decidir, mira la página de precios del proveedor.

| Proveedor | Plan gratuito de API | Cómo conseguir la clave | SDK de Python | En `.env` |
| --- | --- | --- | --- | --- |
| Google (Gemini) | Sí, con límites por modelo. En el plan gratuito, Google usa lo que envías para mejorar sus productos | [Google AI Studio](https://aistudio.google.com/), con una cuenta de Google, en "Get API key" | `google-genai` | `LLM_PROVIDER=gemini` y `GEMINI_API_KEY` |
| Mistral AI (Francia) | No para la API: el plan gratuito de la consola no la incluye. Hay que cargar crédito y subir el límite de gasto de la clave, que empieza en 0 | Consola de Mistral AI, enlazada desde su [documentación](https://docs.mistral.ai/) | `mistralai` | `LLM_PROVIDER=mistral` y `MISTRAL_API_KEY` |
| Anthropic (Claude) | No: pago por uso | Consola de Anthropic, enlazada desde su [documentación](https://platform.claude.com/docs/) | `anthropic` | `LLM_PROVIDER=anthropic` y `ANTHROPIC_API_KEY` |
| OpenAI | No: pago por uso | Plataforma de OpenAI, enlazada desde su [documentación](https://developers.openai.com/api/docs/) | `openai` | `LLM_PROVIDER=openai` y `OPENAI_API_KEY` |
| Ollama (en tu equipo) | Gratis: el modelo se ejecuta en tu ordenador. Sin cuenta ni clave, y tus datos no salen del equipo | No necesita clave. Se instala desde [ollama.com](https://ollama.com/) | `ollama` | `LLM_PROVIDER=ollama` |

Algunas observaciones:

- **Gemini es el predeterminado del curso** porque es el único con plan gratuito de API y llamada a
  herramientas. En diciembre de 2026, el modelo `gemini-3.8-flash` respondía bien, y algún otro modelo
  del plan gratuito daba a menudo errores 503 por saturación.
- **Mistral AI es la opción europea**, con sede en Francia, lo que puede importar por la protección de
  datos. Para probarla en el curso basta con una carga pequeña de crédito: las prácticas del Módulo 1
  gastan céntimos. Al crear la clave, revisa su límite de gasto, porque si es 0, la API responde con
  un error 402.
- **Anthropic y OpenAI** no tienen plan gratuito de API, aunque sus *chatbots* sí lo tengan: son
  productos distintos, con facturación distinta.
- **Ollama** es la alternativa gratuita y privada. El precio es que necesitas un equipo con memoria
  suficiente, y que los modelos que caben en un portátil responden peor y más despacio. Lo montarás en
  el Módulo 4, en [Tu entorno del curso con un LLM local](../04-docker-y-entornos-reproducibles/11-tu-entorno-del-curso-con-un-llm-local.md).

Hay muchos más proveedores, y la mayoría de los modelos abiertos se ofrecen también a través de
plataformas que alojan modelos de varias empresas. La capa del curso se limita a cinco para que su
código siga siendo legible.

Antes de enviar nada con un plan gratuito, recuerda la lección
[Qué no compartir con un asistente](../../01-usar-la-ia/06-uso-responsable/01-que-no-compartir-con-un-asistente.md):
si el proveedor usa tus datos para mejorar sus productos, no envíes datos personales ni de tu trabajo.

### Elegir proveedor y modelo

El fichero `codigo/.env` decide qué proveedor usan todos los programas. Por ejemplo, para pasar de
Gemini a Mistral AI:

```text
LLM_PROVIDER=mistral
MISTRAL_API_KEY=tu-clave-de-mistral
```

Si dejas `LLM_PROVIDER` vacío, se usa Gemini. Cada proveedor tiene un modelo predeterminado, pequeño y
barato, que puedes cambiar con `LLM_MODEL`:

| Proveedor | Modelo predeterminado en la capa |
| --- | --- |
| `gemini` | `gemini-3.8-flash` |
| `mistral` | `mistral-small-latest` |
| `anthropic` | `claude-haiku-5-5` |
| `openai` | `gpt-6-luna` |
| `ollama` | `lfm3:1.7b` |

Para probar un proveedor sin cambiar `.env`, define la variable solo para una orden. En macOS y
Linux:

```bash
LLM_PROVIDER=mistral uv run python 02-bases-tecnicas/01-python-para-ia/04-tu-primera-llamada-a-un-llm/first_call.py
```

En Windows (PowerShell), la variable queda definida hasta que cierres la terminal:

```powershell
$env:LLM_PROVIDER = "mistral"
uv run python 02-bases-tecnicas/01-python-para-ia/04-tu-primera-llamada-a-un-llm/first_call.py
```

Las variables definidas en la terminal mandan sobre las de `.env`. Las verás a fondo en
[Secretos y variables de entorno](../03-entorno-de-desarrollo/12-secretos-y-variables-de-entorno.md).

### Por dentro de `comun/llm.py`

Abre [`codigo/comun/llm.py`](../../../codigo/comun/llm.py) en tu editor. Tiene unas 400 líneas, y ya
puedes leerlas casi todas. Está organizado en cinco partes:

1. **La configuración**, al principio: `DEFAULT_PROVIDER`, el diccionario `DEFAULT_MODELS` y
   `API_KEY_VARS`, con el nombre de la variable de la clave de cada proveedor. La primera línea de
   código, `load_dotenv(...)`, lee tu fichero `.env`.
2. **Los tipos comunes**: las *dataclasses* `ToolCall` y `Reply` de la lección
   [Clases y objetos](13-clases-y-objetos.md), y `Provider`, que describe lo único que debe saber hacer
   un proveedor: un método `chat(messages, tools)` que devuelve un `Reply`.
3. **Los adaptadores**, una clase por proveedor. Cada una crea el cliente de su SDK con la clave y, en
   su método `chat`, traduce los mensajes al formato de ese proveedor, hace la petición y traduce la
   respuesta a un `Reply`. Este es el de Mistral AI:

   ```python
   class MistralProvider:
       def __init__(self, model: str) -> None:
           from mistralai.client import Mistral

           self.client = Mistral(api_key=_require_key("mistral"))
           self.model = model

       def chat(self, messages, tools):
           kwargs = {"model": self.model, "messages": _to_openai_messages(messages, args_as_text=True)}
           if tools:
               kwargs["tools"] = _to_openai_tools(tools)
           response = self.client.chat.complete(**kwargs)
           message = response.choices[0].message
           calls = [
               ToolCall(c.id, c.function.name, _parse_arguments(c.function.arguments))
               for c in (message.tool_calls or [])
           ]
           usage = response.usage
           return Reply(message.content or "", calls, usage.prompt_tokens, usage.completion_tokens)
   ```

   `**kwargs` pasa el diccionario `kwargs` a la función como argumentos con nombre. Compara este
   adaptador con el de Gemini, más abajo: el formato de los mensajes, los nombres de los atributos e
   incluso los roles cambian, pero los dos devuelven el mismo `Reply`.
4. **El proveedor falso**, `FakeProvider`, que devuelve respuestas escritas de antemano. Es el que usan
   las pruebas, en la lección [Comprobar tu código con pruebas](18-comprobar-tu-codigo-con-pruebas.md).
5. **La interfaz pública**: `get_provider()`, que crea el adaptador según `LLM_PROVIDER`, y las
   funciones `chat()` y `ask()` que usan tus programas.

El patrón tiene nombre: es un **adaptador**. Tu programa habla con una interfaz estable, y cada
adaptador se encarga de un proveedor. Si mañana un proveedor cambia su SDK, solo hay que corregir su
adaptador, y si quieres añadir uno nuevo, escribes una clase más.

## Ejemplos

### En el proyecto conductor

La práctica del módulo, [Programa tu bucle agéntico](22-programa-tu-bucle-agentico.md), se probó con
tres proveedores sin cambiar una línea de su código, solo `LLM_PROVIDER`. Ante la pregunta "¿Qué
criaturas de los Fiordos Grises son hostiles?", los tres consultaron las fichas con una herramienta y
respondieron "el lindworm". Mistral AI tardó unos 5 segundos, Gemini unos 30, y Ollama con un modelo
de unos 10.000 millones de parámetros en un servidor propio, unos 40.

### En el mundo real

Una empresa construye su asistente interno con un proveedor y, seis meses después, otro ofrece un
modelo igual de bueno a la mitad de precio, o el departamento legal exige que los datos no salgan de
la Unión Europea. Si el código llama al SDK del primer proveedor desde cien sitios, cambiar es un
proyecto. Si pasa por una capa como la del curso, es un adaptador nuevo y una variable de entorno.

### Contraejemplo o caso límite

La capa iguala la forma de las llamadas, no la calidad de las respuestas. Un modelo pequeño puede no
usar bien las herramientas, inventar más o ignorar el *prompt* de sistema. Cambiar de proveedor sin
volver a probar tu programa es confiar en que todos los modelos se comportan igual, y no lo hacen.
Por eso el curso tiene pruebas marcadas como `real`, que llaman al proveedor de verdad.

## Pruébalo

Opcional, unos 10 minutos. Si tienes clave de un segundo proveedor, o Ollama instalado, ejecuta
[`first_call.py`](../../../codigo/02-bases-tecnicas/01-python-para-ia/04-tu-primera-llamada-a-un-llm/first_call.py)
con los dos y compara las respuestas sobre el cuélebre con su
[ficha](../../../proyectos/el-bestiario/criaturas/cuelebre.md): longitud, tono y detalles inventados.
Si solo tienes la de Gemini, cambia de modelo con `LLM_MODEL` por otro de la lista de modelos
gratuitos de su página de precios.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa Gemini, con su plan gratuito, para seguir el curso sin gastar dinero y con datos que no sean
  sensibles.
- Usa Mistral AI si prefieres un proveedor europeo. Antes de enviarle datos de trabajo, revisa en sus
  condiciones qué hace con ellos.
- Usa Ollama si no quieres que tus datos salgan del equipo o no quieres crear cuentas, aceptando
  respuestas peores y más lentas.

**Cuándo no:**

- No elijas proveedor solo por el precio de la tabla: prueba tu programa con él, sobre todo si usa
  herramientas.
- No uses un plan gratuito que entrena con tus datos para información de tu empresa o de otras
  personas.

## Resumen

- Gemini (predeterminado, con plan gratuito), Mistral AI (europeo, con crédito), Anthropic y OpenAI (de
  pago) y Ollama (local y gratuito) funcionan con el mismo código del curso.
- `LLM_PROVIDER` elige el proveedor, `LLM_MODEL` el modelo, y cada proveedor lee su clave de su
  variable en `.env`.
- `comun/llm.py` tiene un adaptador por proveedor que traduce mensajes y respuestas a un `Reply` común.
- Cambiar de proveedor es fácil; comprobar que tu programa sigue funcionando con él es imprescindible.

## Siguiente lección

[Una conversación desde Python](16-una-conversacion-desde-python.md)
