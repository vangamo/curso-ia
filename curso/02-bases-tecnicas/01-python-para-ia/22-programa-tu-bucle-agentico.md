---
id: 02-01-22
titulo: "Programa tu bucle agéntico"
parte: 02
modulo: 01
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [02-01-08, 02-01-17, 02-01-18]
volatilidad: volatil
revisado: 2026-12
---

# Programa tu bucle agéntico

## Qué vas a aprender

- Cómo se programa un agente mínimo: un bucle que llama al LLM, ejecuta las herramientas que pide y
  repite hasta que responde.
- Cómo limitar el bucle para que no dé vueltas sin fin, y cómo probarlo sin clave.
- Cómo ampliar el agente con una herramienta nueva, con su prueba.

## La idea clave

Un agente es la ronda de herramienta de la lección 17 metida en un bucle: mientras el modelo pida
herramientas, tu programa las ejecuta y le devuelve los resultados; cuando responde con texto, se
acaba. Con un límite de vueltas, dos funciones que leen las fichas y unas treinta líneas de bucle,
tienes un agente que responde preguntas sobre el canon con datos reales.

## Explicación

### Del bucle interno a tu programa

En la Parte I viste el [bucle interno](../../glosario.md#b) de los agentes desde fuera: observar,
razonar y actuar, en la lección
[El bucle interno](../../01-usar-la-ia/04-agentes-desde-el-usuario/02-el-bucle-interno-observar-razonar-actuar.md),
y por qué necesita un límite, en [Cuando el bucle falla](../../01-usar-la-ia/04-agentes-desde-el-usuario/13-cuando-el-bucle-falla.md).
En este módulo has aprendido todas las piezas para programarlo:

| Pieza | Lección |
| --- | --- |
| Leer las fichas del canon | [Leer y escribir ficheros](08-leer-y-escribir-ficheros.md) |
| El historial que se reenvía en cada llamada | [Cómo funciona una API de LLM](14-como-funciona-una-api-de-llm.md) |
| Describir herramientas y devolver sus resultados | [Herramientas: el modelo pide, tu código ejecuta](17-herramientas-el-modelo-pide-tu-codigo-ejecuta.md) |
| Probar con el proveedor falso | [Comprobar tu código con pruebas](18-comprobar-tu-codigo-con-pruebas.md) |

Esta práctica las junta. El programa completo está en
[`codigo/02-bases-tecnicas/01-python-para-ia/22-programa-tu-bucle-agentico/`](../../../codigo/02-bases-tecnicas/01-python-para-ia/22-programa-tu-bucle-agentico/agent.py),
con sus pruebas. En "Pruébalo" lo recorrerás en cinco pasos, lo ejecutarás y lo ampliarás.

### El corazón: el bucle

Todo el agente está en esta función:

```python
def run_agent(question: str, provider: Provider | None = None, max_steps: int = MAX_STEPS) -> str:
    """Responde la pregunta usando las herramientas tantas veces como haga falta."""
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": question},
    ]
    for step in range(max_steps):
        reply = chat(messages, tools=TOOLS, provider=provider)
        if not reply.tool_calls:
            return reply.text  # el modelo ya tiene la respuesta
        messages.append(reply.as_message())
        for call in reply.tool_calls:
            print(f"  [paso {step + 1}] {call.name}({call.arguments})", file=sys.stderr)
            messages.append(tool_result(call, run_tool(call.name, call.arguments)))
    return f"No he llegado a una respuesta en {max_steps} pasos."
```

Compárala con la ronda única de la lección 17. Hay tres cambios:

- **Un `for` con `range(max_steps)`** en lugar de una sola llamada. Cada vuelta es una vuelta del bucle
  interno: el modelo observa el historial, decide y pide una acción. Si en lugar de pedir una
  herramienta responde con texto, `return` sale del bucle.
- **Un límite.** Si el modelo sigue pidiendo herramientas después de `MAX_STEPS` vueltas (6 en el
  programa), el bucle termina y lo dice. Es lo que, desde fuera, viste como un agente atascado: aquí
  eres tú quien pone el freno. Se usa un `for` y no un `while` precisamente para que el límite sea
  imposible de olvidar.
- **Varias peticiones por vuelta.** El modelo puede pedir varias herramientas a la vez, por ejemplo la
  ficha de tres criaturas; el `for` interior las ejecuta todas antes de volver a llamar.

El `print` de cada paso va a `sys.stderr`, la salida de errores de la terminal, y no a la normal. Así
ves el rastro de acciones del agente mientras trabaja, como en los productos de la Parte I, pero la
respuesta final queda limpia en la salida normal.

### Las herramientas y su despacho

El agente tiene dos herramientas, funciones normales de Python que leen las fichas:

- `list_creatures(region)` devuelve el identificador, el nombre, la región y el comportamiento de cada
  criatura, de una región o de todas.
- `get_creature(creature_id)` devuelve la ficha completa de una criatura, o un diccionario con un error
  si no existe.

Su descripción para el modelo está en la lista `TOOLS`. La de `list_creatures` usa una novedad del
esquema JSON, `"enum"`, que da la lista de valores permitidos: así el modelo sabe que las regiones se
escriben `fiordos-grises` y no "Fiordos Grises".

Cuando el modelo pide una herramienta, `run_tool` busca la función por su nombre en un diccionario,
`TOOL_FUNCTIONS`, y la llama:

```python
def run_tool(name: str, arguments: dict[str, Any]) -> Any:
    """Ejecuta la herramienta que pide el modelo y devuelve su resultado."""
    function = TOOL_FUNCTIONS.get(name)
    if function is None:
        return {"error": f"La herramienta '{name}' no existe"}
    try:
        return function(**arguments)
    except TypeError as error:  # argumentos que la función no admite
        return {"error": f"Argumentos no válidos para '{name}': {error}"}
```

Un diccionario puede guardar funciones como valores, igual que números o textos. Fíjate en que
`run_tool` no lanza excepciones cuando el modelo se equivoca: devuelve el error como resultado, para
que el modelo lo lea en la vuelta siguiente y se corrija.

## Ejemplos

### En el proyecto conductor

Con la pregunta "¿Qué criaturas de los Fiordos Grises son hostiles?", el agente hizo una sola vuelta
con herramienta y respondió:

```text
  [paso 1] list_creatures({'region': 'fiordos-grises'})
Según los registros de El Bestiario, entre las criaturas de los Fiordos Grises, la única clasificada
con comportamiento hostil es el Lindworm. Las otras criaturas registradas en esta región, como el
Draugr y los Troles, están clasificadas como territoriales.
```

Es correcto: compruébalo con las fichas del [lindworm](../../../proyectos/el-bestiario/criaturas/lindworm.md),
el [draugr](../../../proyectos/el-bestiario/criaturas/draugr.md) y los
[troles](../../../proyectos/el-bestiario/criaturas/troles.md). El modelo eligió la herramienta, tradujo
"Fiordos Grises" al identificador de la lista `enum` y leyó el comportamiento de cada criatura en el
resultado. La misma pregunta, sin herramientas, la respondería de memoria, y el canon de *El
Bestiario* no está en su memoria.

### En el mundo real

El asistente interno de una empresa de logística tiene tres herramientas: buscar un envío, consultar
el historial del cliente y abrir una incidencia. Ante "el cliente 2231 dice que su paquete no ha
llegado", el bucle busca los envíos del cliente, consulta el último, ve que está retenido en aduanas y
responde con el estado y el siguiente paso, sin que nadie haya programado esa secuencia. Es el mismo
bucle que el tuyo, con más herramientas y más controles alrededor.

### Contraejemplo o caso límite

Sin `MAX_STEPS`, un modelo que no encuentra lo que busca puede pedir `list_creatures()` una y otra vez.
Cada vuelta reenvía el historial, que crece con cada resultado, así que cada vuelta es más lenta y más
cara que la anterior. La prueba `test_agent_stops_at_the_step_limit` simula exactamente ese caso con el
proveedor falso: un modelo que pide siempre la misma herramienta.

## Pruébalo

Tardarás entre 60 y 90 minutos. Funciona con el plan gratuito del proveedor predeterminado, o con
cualquier otro proveedor de la capa del curso.

**1. Lee las herramientas.** Abre
[`agent.py`](../../../codigo/02-bases-tecnicas/01-python-para-ia/22-programa-tu-bucle-agentico/agent.py)
y lee `read_card`, `list_creatures` y `get_creature`. Comprueba que entiendes cada línea: todo lo que
usan está en las lecciones 05 a 08. Después lee la lista `TOOLS` y compara cada descripción con la
función que describe.

**2. Lee el bucle.** Lee `run_tool` y `run_agent`, y explica en voz alta, o por escrito, qué pasa en
cada vuelta si el modelo pide una herramienta y qué pasa si responde con texto.

**3. Ejecuta las pruebas.** Desde `codigo/`:

```bash
uv run pytest 02-bases-tecnicas/01-python-para-ia/22-programa-tu-bucle-agentico
```

Deben pasar seis pruebas, sin clave y en menos de un segundo. Lee
`test_agent_calls_the_tool_and_returns_the_final_answer`: el guion del proveedor falso pide la ficha de
la hidra y después responde, y la prueba comprueba que el resultado de la herramienta llegó al modelo
en la segunda llamada.

**4. Ejecútalo de verdad.** Con tu clave en `.env`:

```bash
uv run python 02-bases-tecnicas/01-python-para-ia/22-programa-tu-bucle-agentico/agent.py "¿Qué criaturas de los Fiordos Grises son hostiles?"
```

Verás los pasos del agente y la respuesta. Comprueba la respuesta con las fichas. Después haz dos o tres
preguntas tuyas, como "¿Cuál es la criatura con más magia de las Islas del Alba?" o "¿En qué fuentes
aparece el zmey?", y fíjate en qué herramientas usa en cada caso y cuántas vueltas da. Si quieres,
ejecuta también la prueba real con `uv run pytest -m real 02-bases-tecnicas/01-python-para-ia/22-programa-tu-bucle-agentico`.

**5. Añade una herramienta.** Escribe una herramienta `find_by_trait(trait)` que devuelva el
identificador y el nombre de las criaturas que tienen un rasgo, como `veneno` o `vuelo`. Necesitas
tres cambios en `agent.py`:

- la función, parecida a `list_creatures`, que mire la lista `rasgos` de la parte de tradición;
- su descripción en `TOOLS`, con un ejemplo del formato de los rasgos en la descripción del
  parámetro;
- su entrada en `TOOL_FUNCTIONS`.

Y una prueba en `test_agent.py` que compruebe, sin modelo, que `find_by_trait("veneno")` devuelve la
hidra. Ejecuta las pruebas y, después, pregunta al agente "¿Qué criaturas del canon tienen veneno y en
qué región viven?". Si lo has hecho bien, el primer paso será tu herramienta. Al probar la práctica,
el agente la usó y, a continuación, pidió la ficha de la hidra para saber su región: dos herramientas
encadenadas sin que nadie programara ese orden.

Si te atascas, vuelve a la lección
[Aprender Python con un asistente de IA](21-aprender-python-con-un-asistente-de-ia.md) y pide pistas,
no la solución.

**Con otro proveedor.** Cambia `LLM_PROVIDER` en `.env` y repite el paso 4: el código no cambia. Con un
modelo local pequeño de Ollama, es posible que no use bien las herramientas o que se quede sin pasos;
lo comprobarás en la práctica del Módulo 4.

> **En tu empresa, esto es...**
> Un asistente que responde preguntas consultando el catálogo de productos o la base de incidencias de
> soporte con herramientas, en lugar de responder de memoria. Las herramientas son funciones que leen
> tus datos; el bucle y el límite de pasos son los mismos.

> **Si trabajas con tu propio mundo...**
> Esta práctica usa criaturas y datos concretos del canon. Tendrás que adaptarla a tu versión.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa un bucle agéntico cuando la respuesta necesita varias consultas cuyo orden depende de lo que se
  va encontrando.
- Ponle siempre un límite de vueltas y prueba el bucle con un proveedor falso.

**Cuándo no:**

- Si la pregunta siempre necesita la misma consulta, haz la consulta en tu código y pasa el resultado
  en el *prompt*: es más rápido, más barato y más fiable que dejar que el modelo decida.
- No des al agente herramientas que modifican datos sin una comprobación en tu código: este agente
  solo lee.

## Resumen

- Un agente mínimo es un bucle: llamar al modelo, ejecutar las herramientas que pide, añadir los
  resultados al historial y repetir hasta que responda con texto.
- El límite de vueltas evita que el bucle dé vueltas sin fin y gaste sin control.
- Las herramientas son funciones normales; un diccionario relaciona cada nombre con su función, y los
  errores vuelven al modelo como resultado.
- El proveedor falso prueba el bucle sin clave; la ejecución real comprueba que el modelo usa bien las
  herramientas.

## Siguiente lección

[Repaso: Python para IA](23-repaso.md)
