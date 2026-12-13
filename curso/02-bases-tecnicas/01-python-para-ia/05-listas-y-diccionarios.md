---
id: 02-01-05
titulo: "Listas y diccionarios"
parte: 02
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-03]
volatilidad: estable
revisado: 2026-12
---

# Listas y diccionarios

## Qué vas a aprender

- Cómo guardar muchos valores en orden con una lista.
- Cómo guardar datos con nombre, como los de una ficha, con un diccionario.
- Para qué sirven las tuplas y los conjuntos, y cuándo elegir cada estructura.

## La idea clave

Una **lista** guarda varios valores en orden, y los recuperas por su posición. Un **diccionario**
guarda valores con un nombre, la clave, y los recuperas por ese nombre. Con las dos juntas puedes
representar casi cualquier dato, también la ficha de una criatura o una conversación con un LLM.

## Explicación

### El problema: muchos datos, muchas variables

Con lo que sabes, para guardar los hábitats de una criatura necesitarías una variable por hábitat, y
para guardar las 22 criaturas del canon, 22 variables. No sabrías de antemano cuántas hacen falta, y
no podrías recorrerlas una a una. Las **estructuras de datos** resuelven esto: son valores que
contienen otros valores.

### Listas: valores en orden

Una **lista** se escribe entre corchetes, con los elementos separados por comas:

```python
regions = ["islas-aureas", "fiordos-grises", "brumas-verdes"]
strengths = [9, 7, 3]
```

Cada elemento tiene una posición, su **índice**, que empieza a contar en 0, no en 1:

```text
>>> regions[0]
'islas-aureas'
>>> regions[2]
'brumas-verdes'
>>> regions[-1]
'brumas-verdes'
```

El índice `-1` es el último elemento, `-2` el penúltimo, y así. Si pides una posición que no existe,
como `regions[3]`, Python da un error de índice (`IndexError`).

Las listas se pueden cambiar después de crearlas:

```python
regions.append("branas")       # añade al final
regions[0] = "islas-del-alba"  # sustituye el primer elemento
len(regions)                   # cuántos elementos tiene: 4
"branas" in regions            # ¿está este valor? True
```

También puedes sacar un trozo con `regions[0:2]`, que devuelve los elementos de las posiciones 0 y 1:
el final no se incluye. Una lista puede contener valores de cualquier tipo, incluso otras listas.

### Diccionarios: valores con nombre

Una lista va bien cuando el orden importa y todos los elementos son del mismo tipo de cosa. Pero una
ficha de criatura no es así: tiene un nombre, una región, un comportamiento... Si la guardaras en una
lista, tendrías que recordar que la región está en la posición 1. Un **diccionario** guarda cada valor
con un nombre, su **clave**:

```python
hydra = {
    "id": "hidra",
    "nombre": "Hidra",
    "region": "islas-aureas",
    "comportamiento": "hostil",
    "habitat": ["cienaga"],
}
```

Se escribe entre llaves, con pares `clave: valor` separados por comas. Para leer un valor, usas su
clave entre corchetes:

```text
>>> hydra["region"]
'islas-aureas'
>>> hydra["habitat"][0]
'cienaga'
```

La segunda línea combina las dos estructuras: `hydra["habitat"]` es una lista, y `[0]` toma su primer
elemento. Las claves suelen ser textos; los valores pueden ser de cualquier tipo.

Si pides una clave que no existe, Python da un error de clave (`KeyError`). Cuando no sabes si la
clave está, usa `get()`, que devuelve `None`, o el valor que le digas, en lugar de fallar:

```python
hydra.get("tamano")             # None: la clave no está
hydra.get("tamano", "desconocido")  # "desconocido"
```

Para añadir o cambiar un valor, asigna a la clave: `hydra["tamano"] = "enorme"`. Para recorrer las
claves o los valores tienes `hydra.keys()`, `hydra.values()` y `hydra.items()`, que verás en acción con
los bucles de la próxima lección.

### Estructuras dentro de estructuras

Los datos reales suelen anidar listas y diccionarios. La ficha completa de una criatura separa los
datos de la tradición y los de juego en dos diccionarios dentro del principal, y el canon entero es
una lista de fichas:

```python
hydra = {
    "nombre": "Hidra",
    "tradicion": {"tipo": "serpiente", "rasgos": ["varias-cabezas", "regeneracion", "veneno"]},
    "juego": {"fuerza": 9, "agilidad": 4, "nivel_desafio": 16},
}
canon = [hydra]   # una lista de diccionarios

print(canon[0]["juego"]["fuerza"])   # 9
```

La última línea se lee de izquierda a derecha: la primera ficha del canon, su parte de juego, su
fuerza. Esta forma de anidar es la de **[JSON](../../glosario.md#j)**, el formato en el que se intercambian datos casi todas las
API, incluidas las de los LLM. Cuando leas las fichas desde los ficheros, en la lección
[Leer y escribir ficheros](08-leer-y-escribir-ficheros.md), obtendrás exactamente este tipo de
diccionario.

### Tuplas y conjuntos

Hay otras dos estructuras que verás a menudo:

| Estructura | Se escribe | Para qué | Ejemplo |
| --- | --- | --- | --- |
| Lista | `[a, b, c]` | Valores en orden que pueden cambiar | Las criaturas de una región |
| Diccionario | `{"clave": valor}` | Valores con nombre | Una ficha de criatura |
| Tupla | `(a, b)` | Valores en orden que no cambian | Unas coordenadas, `(40.4, -3.7)` |
| Conjunto | `{a, b, c}` | Valores sin repetir y sin orden | Todos los hábitats distintos del canon |

Una **tupla** es como una lista que no se puede modificar después de crearla. Un **conjunto** descarta
los repetidos y responde muy rápido a la pregunta "¿está este valor?". Si conviertes una lista con
repetidos en un conjunto, `set(["mar", "rio", "mar"])`, obtienes `{"mar", "rio"}`.

## Ejemplos

### En el proyecto conductor

Las tres criaturas de los Fiordos Grises, como lista de diccionarios con lo mínimo:

```python
fjords = [
    {"id": "draugr", "comportamiento": "territorial"},
    {"id": "troles", "comportamiento": "territorial"},
    {"id": "lindworm", "comportamiento": "hostil"},
]
print(len(fjords))                    # 3
print(fjords[2]["id"])                # lindworm
```

Con un bucle, en la próxima lección, podrás preguntar cuáles son hostiles sin mirar a mano cada una.
Compruébalo con las fichas del [draugr](../../../proyectos/el-bestiario/criaturas/draugr.md), los
[troles](../../../proyectos/el-bestiario/criaturas/troles.md) y el
[lindworm](../../../proyectos/el-bestiario/criaturas/lindworm.md).

### En el mundo real

Una conversación con un LLM, cuando la envías por la API, es una lista de diccionarios: cada mensaje
tiene un rol y un contenido.

```python
messages = [
    {"role": "user", "content": "¿Dónde vive la hidra?"},
    {"role": "assistant", "content": "En una ciénaga de las Islas Áureas."},
]
```

Lo usarás en la lección [Una conversación desde Python](16-una-conversacion-desde-python.md). Del
mismo modo, un pedido de una tienda en línea es un diccionario con el cliente y la fecha, y dentro una
lista de líneas, cada una otro diccionario con el producto, las unidades y el precio.

### Contraejemplo o caso límite

Guardar una ficha como lista, `["Hidra", "islas-aureas", "hostil"]`, funciona hasta que alguien añade
un campo nuevo en medio: a partir de ese día, `card[2]` ya no es el comportamiento, y el programa da
resultados equivocados sin ningún error. Cuando los datos tienen nombre, usa un diccionario.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa una lista para una colección de cosas del mismo tipo cuyo orden importa o que vas a recorrer.
- Usa un diccionario para los datos de una sola cosa, cada uno con su nombre.
- Usa un conjunto para quitar repetidos o comprobar muy deprisa si un valor está.

**Cuándo no:**

- No uses una lista para datos con nombre: depender de posiciones produce errores silenciosos.
- No uses una tupla si vas a necesitar cambiar sus valores.

## Resumen

- Una lista guarda valores en orden; se accede por índice, empezando en 0.
- Un diccionario guarda valores por clave; `get()` evita el error si la clave no existe.
- Las estructuras se anidan: el canon es una lista de diccionarios, igual que una conversación con un
  LLM.
- Las tuplas son listas que no cambian, y los conjuntos guardan valores sin repetir.

## Siguiente lección

[Condiciones y bucles](06-condiciones-y-bucles.md)
