---
id: 02-01-17
titulo: "Herramientas: el modelo pide, tu código ejecuta"
parte: 02
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-04-02, 02-01-07, 02-01-14, 02-01-16]
volatilidad: estable
revisado: 2026-12
---

# Herramientas: el modelo pide, tu código ejecuta

## Qué vas a aprender

- Cómo se describe una herramienta a un LLM: nombre, descripción y esquema JSON de sus parámetros.
- Qué devuelve el modelo cuando quiere usarla y cómo la ejecuta tu programa.
- Cómo se devuelve el resultado al modelo para que responda con datos reales.

## La idea clave

El modelo nunca ejecuta nada. Cuando le das herramientas, solo puede **pedir** que se use una, con unos
argumentos. Tu programa ejecuta la función de verdad, añade el resultado a la conversación y vuelve a
llamar al modelo, que ahora responde con esos datos. La herramienta es una función normal de Python;
lo nuevo es cómo se la describes al modelo.

## Explicación

### Por qué herramientas

En la lección anterior, el bibliotecario de *El Bestiario* respondía de memoria y se inventaba cómo
espantar a un trasgu. Un modelo solo sabe lo que aprendió al entrenarse y lo que va en el *prompt*. No
puede leer las fichas del canon, ni consultar una base de datos, ni saber qué hora es.

En la Parte I viste la solución desde fuera: los
agentes usan herramientas, y en
[El bucle interno](../../01-usar-la-ia/04-agentes-desde-el-usuario/02-el-bucle-interno-observar-razonar-actuar.md)
cada vuelta terminaba en una acción, como buscar o leer un archivo. Ahora vas a ver cómo se programa
esa acción. El modelo decide **qué** hace falta; tu código decide **cómo** se hace y lo hace.

### Paso 1: describir la herramienta

Para que el modelo pueda pedir una herramienta, tiene que saber que existe. Se la describes con un
diccionario con tres partes: el nombre de la función, una descripción de para qué sirve y un
**[esquema JSON](../../glosario.md#e)** de sus parámetros, que dice cómo se llama cada uno, de qué tipo
es y cuáles son obligatorios:

```python
GET_CREATURE_TOOL = {
    "name": "get_creature",
    "description": (
        "Devuelve la ficha de una criatura del canon de El Bestiario: región, tradición, "
        "fuentes y atributos de juego."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "creature_id": {
                "type": "string",
                "description": "Identificador en minúsculas y sin tildes, por ejemplo 'hidra' o 'cuelebre'",
            }
        },
        "required": ["creature_id"],
    },
}
```

El esquema JSON es un estándar para describir la forma de unos datos. Aquí dice: "los argumentos son
un objeto con una propiedad `creature_id`, de tipo texto, obligatoria". Es casi lo mismo que la firma
de la función con sus anotaciones de tipos y su *docstring*, de la lección [Funciones](07-funciones.md),
escrito en un formato que entienden todos los proveedores. También admite listas de valores
permitidos (`"enum"`), números con mínimo y máximo, y más.

La descripción no es un adorno: es lo único que el modelo lee para decidir si usa la herramienta y
cómo. Una descripción vaga produce peticiones equivocadas. Fíjate en que la del parámetro da ejemplos
del formato exacto: sin ellos, el modelo pediría `"Cuélebre"` y la función no encontraría el fichero.

### Paso 2: el modelo pide

Las herramientas viajan en la petición junto a los mensajes. Con el código común:

```python
reply = chat(messages, tools=[GET_CREATURE_TOOL])
```

Si el modelo cree que necesita la herramienta, no responde con texto: devuelve una o varias
**peticiones de uso**, que la capa del curso guarda en `reply.tool_calls`. Cada una es un `ToolCall`
con un identificador, el nombre de la herramienta y los argumentos ya convertidos en diccionario:

```text
ToolCall(id='call-1', name='get_creature', arguments={'creature_id': 'cuelebre'})
```

El motivo de parada de la respuesta, del que hablaba la lección
[Cómo funciona una API de LLM](14-como-funciona-una-api-de-llm.md), indica que el modelo se ha detenido
para usar una herramienta. Si la pregunta no la necesita, por ejemplo un saludo, el modelo responde
con texto normal y `reply.tool_calls` queda vacío.

### Paso 3: tu código ejecuta

Ahora es tu programa quien decide. Lo normal es comprobar que el nombre corresponde a una herramienta
que conoces y llamar a la función con los argumentos:

```python
result = get_creature(**call.arguments)
```

`**call.arguments` desempaqueta el diccionario como argumentos con nombre: equivale a
`get_creature(creature_id="cuelebre")`. Este es el momento de controlar lo que pide el modelo: si una
herramienta borra datos o envía correos, tu código puede pedir confirmación antes, como hacían los
productos de [Autonomía y control](../../01-usar-la-ia/04-agentes-desde-el-usuario/04-autonomia-y-control.md).
Los argumentos los ha escrito un modelo: trátalos como datos que pueden estar mal, no como órdenes
seguras.

### Paso 4: devolver el resultado

El resultado vuelve al modelo como un mensaje más del historial, con rol `tool` y el identificador de
la petición a la que responde. Antes hay que añadir la propia respuesta del modelo, para que el
historial muestre que la pidió:

```python
messages.append(reply.as_message())          # el modelo pidió la herramienta
messages.append(tool_result(call, result))   # y esto es lo que devolvió
final = chat(messages, tools=[GET_CREATURE_TOOL])
```

`tool_result` convierte el resultado en texto JSON y crea el mensaje. En la segunda llamada, el modelo
ve la pregunta, su petición y la ficha, y responde con los datos de la ficha. Todo el recorrido es así:

```mermaid
sequenceDiagram
    participant P as Tu programa
    participant M as Modelo
    P->>M: Pregunta + descripción de las herramientas
    M-->>P: Petición: get_creature(creature_id="cuelebre")
    P->>P: Ejecuta get_creature y lee la ficha
    P->>M: Historial + resultado de la herramienta
    M-->>P: Respuesta en texto, con los datos de la ficha
```

Cada proveedor llama a esto de una forma: *tool use*, *function calling*... y usa sus propios formatos
para las peticiones y los resultados. La capa del curso los traduce, igual que hacía con los mensajes.

Si después de ver el resultado el modelo pide otra herramienta, hay que repetir los pasos 3 y 4. Ese
"repetir hasta que responda con texto" es el bucle agéntico que programarás en la práctica,
[Programa tu bucle agéntico](22-programa-tu-bucle-agentico.md). Cómo diseñar buenas herramientas,
cuántas dar a un agente y cómo protegerlas lo verás a fondo en la Parte VI, Módulo 10,
[Agentes](../../06-construir-aplicaciones/10-agentes/README.md).

## Ejemplos

### En el proyecto conductor

El programa [`one_tool.py`](../../../codigo/02-bases-tecnicas/01-python-para-ia/17-herramientas-el-modelo-pide-tu-codigo-ejecuta/one_tool.py)
hace una sola ronda: pregunta, ejecuta la herramienta si el modelo la pide y vuelve a preguntar. Con la
pregunta "Según El Bestiario, ¿qué nivel de desafío tiene el cuélebre y en qué fuentes aparece?":

```text
  El modelo pide get_creature({'creature_id': 'cuelebre'})
Según El Bestiario, el cuélebre tiene un nivel de desafío de 13 y aparece en la fuente folclórica del
norte de la península ibérica, concretamente en el folclore asturiano.
```

El nivel 13 no lo sabía el modelo: sale de la
[ficha del cuélebre](../../../proyectos/el-bestiario/criaturas/cuelebre.md), que leyó tu función. El
modelo eligió el identificador `cuelebre`, sin tilde, porque la descripción del parámetro le enseñaba
el formato.

### En el mundo real

El asistente de una tienda en línea tiene una herramienta `get_order_status(order_id)`. Cuando un
cliente pregunta "¿dónde está mi pedido 4512?", el modelo pide la herramienta con ese número, el
programa consulta la base de datos de envíos, que el modelo no puede ver, y el modelo redacta la
respuesta con el estado real. El programa, además, comprueba que el pedido pertenece al cliente que
pregunta antes de ejecutar la consulta: esa decisión no se deja al modelo.

### Contraejemplo o caso límite

Le das al modelo la herramienta, pero describes el parámetro solo como `"type": "string"`. Ante "¿qué
nivel tiene el Cuélebre?", pide `get_creature(creature_id="Cuélebre")`, la función no encuentra el
fichero `Cuélebre.md` y devuelve un error. Un buen modelo lo reintenta con otra forma; uno pequeño
responde que la criatura no existe. Por eso `get_creature` devuelve un diccionario con `"error"`, en
lugar de lanzar una excepción: el modelo puede leerlo y corregirse.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Da una herramienta al modelo cuando la respuesta depende de datos que no tiene: tus ficheros, una
  base de datos, un servicio o la fecha de hoy.
- Da una herramienta para acciones que tu programa puede controlar y registrar.

**Cuándo no:**

- Si los datos son pocos y siempre los mismos, ponlos directamente en el *prompt*: es más simple y
  barato que una herramienta.
- No des herramientas que hagan cambios irreversibles sin una comprobación en tu código.

## Resumen

- Una herramienta se describe con su nombre, una descripción y un esquema JSON de sus parámetros.
- El modelo no ejecuta nada: devuelve peticiones de uso, con el nombre y los argumentos.
- Tu código ejecuta la función, añade la petición y el resultado al historial, y vuelve a llamar.
- La descripción guía al modelo; los argumentos que escribe hay que tratarlos como datos que pueden
  estar mal.

## Siguiente lección

[Comprobar tu código con pruebas](18-comprobar-tu-codigo-con-pruebas.md)
