---
id: 02-01-16
titulo: "Una conversación desde Python"
parte: 02
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-08, 02-01-14]
volatilidad: estable
revisado: 2026-12
---

# Una conversación desde Python

## Qué vas a aprender

- Cómo programar una conversación con un LLM en la terminal, guardando el historial como lista de
  mensajes.
- Cuándo y cómo recortar el historial para que no crezca sin límite.
- Cómo pedir al modelo una respuesta en JSON y convertirla en un diccionario de Python.

## La idea clave

Una conversación es una lista de mensajes que tu programa va alargando: añade la pregunta, envía la
lista entera, añade la respuesta y repite. Como la lista no puede crecer para siempre, el programa
decide qué conservar. Y si pides la respuesta en JSON, el texto del modelo se convierte en datos que el
resto del programa puede usar.

## Explicación

### El historial como lista de mensajes

En la lección [Cómo funciona una API de LLM](14-como-funciona-una-api-de-llm.md) viste que la API no
recuerda nada. Para conversar, el programa guarda los mensajes en una lista, la que conociste en
[Listas y diccionarios](05-listas-y-diccionarios.md), y la envía completa en cada turno. Con un bucle
`while` y la función `input()`, que espera a que escribas una línea en la terminal y la devuelve como
texto, ya tienes un *chatbot* mínimo:

```python
def run_chat(provider: Provider | None = None) -> None:
    """Conversa por la terminal hasta que el usuario escribe "salir"."""
    messages: list[dict[str, Any]] = [{"role": "system", "content": SYSTEM_PROMPT}]
    while True:
        question = input("Tú: ").strip()
        if question.lower() == "salir":
            break
        if not question:
            continue
        messages.append({"role": "user", "content": question})
        messages = trim_history(messages)
        reply = chat(messages, provider=provider)
        messages.append({"role": "assistant", "content": reply.text})
        print(f"Bibliotecario: {reply.text}\n")
```

`while True` repite para siempre, y el `break` de dentro es la única salida: cuando escribes "salir".
Es un uso legítimo de un bucle sin límite de vueltas, porque cada vuelta espera a una persona, que
decide cuándo parar. `strip()` quita los espacios y saltos de línea de los extremos, y `continue` se
salta las líneas vacías sin llamar al modelo.

La función `chat()` del código común recibe la lista de mensajes y devuelve un objeto `Reply` con el
texto en `reply.text`. Es la hermana mayor de `ask()`, que solo admite una pregunta suelta.

### Recortar el historial

Cada turno reenvía todos los anteriores. En una conversación larga eso tiene tres problemas: el coste
crece en cada turno, las respuestas tardan más, y al final el historial no cabe en la
ventana de contexto del modelo y la API devuelve un error.

La solución más sencilla es una **ventana deslizante**: conservar el *prompt* de sistema y solo los
últimos mensajes.

```python
def trim_history(messages: list[dict[str, Any]], max_messages: int = MAX_MESSAGES) -> list[dict[str, Any]]:
    """Conserva el prompt de sistema y solo los últimos max_messages mensajes de la conversación."""
    system = [m for m in messages if m["role"] == "system"]
    rest = [m for m in messages if m["role"] != "system"]
    recent = rest[-max_messages:]
    # La conversación recortada debe empezar con una pregunta, no con una respuesta suelta
    while recent and recent[0]["role"] != "user":
        recent = recent[1:]
    return system + recent
```

`rest[-max_messages:]` toma los últimos elementos de la lista: los índices negativos cuentan desde el
final. El `while` quita una respuesta que haya quedado sin su pregunta al cortar, porque algunos
proveedores rechazan un historial que empieza con un mensaje del modelo.

El precio de este recorte es que el modelo olvida el principio de la conversación. Hay estrategias
mejores, como resumir los turnos antiguos con el propio modelo o guardar los datos importantes aparte;
las verás en la Parte VI, Módulo 2,
[Contexto y memoria](../../06-construir-aplicaciones/02-contexto-y-memoria/README.md). Para un asistente sencillo,
la ventana deslizante basta.

### Pedir datos, no prosa

Hasta ahora, el modelo respondía con texto para leerlo una persona. Muchas veces lo que quieres es que
responda con datos que use tu programa: una ficha de criatura que guardar, una clasificación que
contar, una lista que recorrer. Para eso, le pides la respuesta en JSON y la conviertes con
`json.loads`, como en la lección [Leer y escribir ficheros](08-leer-y-escribir-ficheros.md).

El *prompt* tiene que decir exactamente qué estructura quieres: las claves, el tipo de cada valor y los
valores permitidos. Y pedir solo el JSON, sin texto alrededor:

```python
CARD_PROMPT = """Inventa una criatura de fantasía a partir de esta idea: {idea}.
Responde solo con un objeto JSON, sin texto antes ni después, con estas claves:
"nombre" (texto), "region" (texto), "comportamiento" (uno de: hostil, territorial, embaucador,
travieso, neutral, protector), "rasgos" (lista de textos) y "fuerza" (número entero del 1 al 10)."""
```

Las triples comillas permiten un texto de varias líneas, y `{idea}` es un hueco que rellena
`CARD_PROMPT.format(idea="un dragón de los Andes")`.

Aun así, los modelos tienden a envolver el JSON entre marcas de código, ```` ```json ```` y ```` ``` ````,
como hacen en los *chatbots*. La función `extract_json` las quita antes de convertir:

```python
def extract_json(text: str) -> dict[str, Any]:
    """Convierte en diccionario el JSON de una respuesta, aunque venga entre marcas de código ```."""
    text = text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1]        # quita la primera línea: ``` o ```json
        text = text.rsplit("```", 1)[0]      # quita las marcas del final
    return json.loads(text)
```

Si el modelo responde con prosa, `json.loads` lanza un `JSONDecodeError`, y tu programa sabe que algo
ha ido mal. Pero que la respuesta sea JSON válido no significa que sea correcta: puede faltar una
clave, o la fuerza puede ser 15 o el texto "mucha". Comprobar la estructura y los valores, y pedir al
proveedor que garantice el formato con las salidas estructuradas, es el tema de la Parte V, Módulo 4,
[Prompt engineering programático](../../05-ia-generativa/04-prompt-engineering-programatico/README.md).

## Ejemplos

### En el proyecto conductor

El programa [`conversation.py`](../../../codigo/02-bases-tecnicas/01-python-para-ia/16-una-conversacion-desde-python/conversation.py)
tiene los dos modos. Sin opciones, conversa con el bibliotecario de *El Bestiario*. Con `--ficha`, pide
una criatura en JSON:

```bash
uv run python 02-bases-tecnicas/01-python-para-ia/16-una-conversacion-desde-python/conversation.py --ficha "un dragón de los Andes"
```

```text
{
  "nombre": "Apu-Amaru",
  "region": "Cordillera Blanca de los Andes",
  "comportamiento": "protector",
  "rasgos": [
    "Alas emplumadas con la envergadura y tonalidad de un cóndor andino gigante",
    [...]
  ],
  "fuerza": 9
}

Apu-Amaru tiene fuerza 9.
```

La última línea la escribe tu programa leyendo `card['fuerza']`: el texto del modelo ya es un
diccionario. Compara la ficha con las del canon: los rasgos son frases, no los identificadores cortos
de la [plantilla](../../../proyectos/el-bestiario/criaturas/_plantilla.md), porque el *prompt* no lo
pedía. Si lo necesitas, hay que decirlo en el *prompt*, igual que en la Parte I.

### En el mundo real

Un equipo de atención al cliente recibe cientos de correos al día. Un programa pide a un LLM, para cada
correo, un JSON con la categoría, la urgencia y el producto mencionado, lo convierte en diccionario y
lo guarda en la base de datos de incidencias. El modelo hace la parte de entender el lenguaje, y el
resto del sistema trabaja con datos, como si los hubiera rellenado una persona en un formulario.

### Contraejemplo o caso límite

En una conversación sobre el [trasgu](../../../proyectos/el-bestiario/criaturas/trasgu.md), el
bibliotecario explica con seguridad cómo espantarlo: "con un saco lleno de basura o ruidos fuertes".
La ficha del canon no dice nada de eso, así que no puedes comprobarlo con el canon, y el *prompt* de
sistema no le impide responder de memoria. Una conversación programada tiene las mismas
[alucinaciones](../../01-usar-la-ia/01-que-es-la-ia-hoy/07-alucinaciones.md) que un *chatbot*. Para que
responda solo con datos del canon, hay que dárselos, que es lo que harás con herramientas en la
próxima lección.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Guarda el historial en una lista y recórtalo con una ventana deslizante en asistentes sencillos.
- Pide JSON cuando el programa va a usar la respuesta, no solo mostrarla.

**Cuándo no:**

- No recortes el historial si la conversación necesita recordar algo del principio, como los datos
  que dio el usuario: guárdalos aparte o resume.
- No te fíes de un JSON solo porque `json.loads` no falla: comprueba las claves y los valores antes de
  usarlos.

## Resumen

- Una conversación es una lista de mensajes que el programa alarga y reenvía en cada turno.
- La ventana deslizante conserva el *prompt* de sistema y los últimos mensajes; a cambio, el modelo
  olvida el principio.
- Para que el modelo responda con datos, pide JSON con una estructura exacta y conviértelo con
  `json.loads`, quitando antes las marcas de código.
- Un JSON válido no es un JSON correcto: la validación seria llega en la Parte V.

## Siguiente lección

[Herramientas: el modelo pide, tu código ejecuta](17-herramientas-el-modelo-pide-tu-codigo-ejecuta.md)
