---
id: 02-01-13
titulo: "Clases y objetos"
parte: 02
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-05, 02-01-07]
volatilidad: estable
revisado: 2026-12
---

# Clases y objetos

## Qué vas a aprender

- Qué son una clase y un objeto, y en qué se diferencian de un diccionario.
- Cómo definir una clase con atributos y métodos, y cómo acortarla con `@dataclass`.
- Por qué los SDK de los proveedores de LLM devuelven objetos y cómo leerlos.

## La idea clave

Una **[clase](../../glosario.md#c)** es un molde que describe qué datos tiene un tipo de cosa y qué
se puede hacer con ella. Cada **objeto** creado con ese molde guarda sus propios datos, sus
**atributos**, y sabe hacer sus operaciones, sus **métodos**. Es la forma de crear tus propios tipos,
como `Creature`, igual que `str` o `list`.

## Explicación

### Lo que un diccionario no te da

Hasta ahora, una criatura era un diccionario. Funciona, pero tiene tres limitaciones:

- **Nada garantiza su forma.** Un diccionario puede tener la clave `"nombre"` o `"name"`, o no
  tenerla, y solo lo descubres al leerla, con un `KeyError`.
- **El editor no puede ayudarte.** No sabe qué claves tendrá, así que no te las sugiere ni te avisa si
  escribes mal una.
- **Los datos y las operaciones van por separado.** La función que dice si una criatura es hostil está
  en un sitio y los datos en otro; nada indica que van juntos.

Una clase resuelve las tres: declara qué atributos tiene cada criatura, el editor los conoce, y las
operaciones viajan con los datos.

### Definir una clase

Ya usas objetos todo el rato. `"Hidra"` es un objeto de la clase `str`, y `.upper()` es uno de sus
métodos. Para crear tu propia clase se usa `class`:

```python
class Creature:
    """Una criatura del canon."""

    def __init__(self, name: str, region: str, behavior: str) -> None:
        self.name = name
        self.region = region
        self.behavior = behavior

    def is_hostile(self) -> bool:
        """Dice si la criatura ataca sin provocación."""
        return self.behavior == "hostil"
```

Las funciones definidas dentro de la clase son sus **métodos**. Dos cosas son nuevas:

- **`__init__`** es el método que se ejecuta al crear un objeto. Recibe los datos iniciales y los
  guarda como atributos.
- **`self`** es el propio objeto. Todo método lo recibe como primer parámetro, y `self.name` es el
  atributo `name` de ese objeto concreto. Al llamar al método no lo escribes: Python lo pasa solo.

Los nombres de las clases se escriben con mayúscula inicial y sin guiones bajos (`Creature`,
`ToolCall`), para distinguirlos de las funciones y variables.

### Crear y usar objetos

Para crear un objeto, llamas a la clase como si fuera una función. Cada objeto es una **instancia** de
la clase, con sus propios valores:

```python
hydra = Creature("Hidra", "islas-aureas", "hostil")
kappa = Creature("Kappa", "islas-del-alba", "territorial")

print(hydra.region)        # islas-aureas
print(hydra.is_hostile())  # True
print(kappa.is_hostile())  # False
```

Los atributos se leen con un punto, sin corchetes ni comillas, y el editor te los sugiere al escribir
`hydra.`. Si escribes `hydra.regoin`, el error aparece en el editor antes de ejecutar.

### `@dataclass`: clases de datos sin repetir

Muchas clases existen sobre todo para guardar datos, y su `__init__` solo copia cada parámetro en un
atributo. La biblioteca estándar lo escribe por ti con `@dataclass`. Basta con declarar los atributos
con su tipo:

```python
from dataclasses import dataclass, field


@dataclass
class Creature:
    """Una criatura del canon, con los datos que más se usan de su ficha."""

    id: str
    name: str
    region: str
    behavior: str
    challenge_level: int
    traits: list[str] = field(default_factory=list)

    def is_hostile(self) -> bool:
        """Dice si la criatura ataca sin provocación."""
        return self.behavior == "hostil"
```

La línea `@dataclass` encima de la clase es un **decorador**: modifica la clase para añadirle un
`__init__` con un parámetro por atributo, en el mismo orden. También le añade una forma legible de
mostrarse con `print` y la comparación con `==`. Los métodos se escriben igual que antes.

El último atributo tiene un valor por defecto: una lista vacía si no se indica otra.
`field(default_factory=list)` crea una lista nueva para cada objeto, en lugar de una sola compartida
por todos, que es un error clásico de Python.

### Por qué los SDK devuelven objetos

Cuando llamas a la API de un LLM con el SDK de su proveedor, la respuesta no es un diccionario, sino un
objeto con muchos atributos: el texto, las peticiones de herramientas, los *[tokens](../../glosario.md#t)* consumidos, el
motivo por el que terminó... Cada SDK define sus propias clases. Así el editor te sugiere los atributos
y la documentación dice qué tipo tiene cada uno.

El código común del curso hace lo mismo con dos *dataclasses* pequeñas, que verás en las próximas
lecciones:

```python
@dataclass
class Reply:
    """La respuesta del modelo: texto, peticiones de herramienta o las dos cosas."""

    text: str = ""
    tool_calls: list[ToolCall] = field(default_factory=list)
    input_tokens: int = 0
    output_tokens: int = 0
```

Cada adaptador de la capa traduce el objeto de su SDK, distinto en cada proveedor, a un `Reply`, que
es igual para todos. Por eso tus programas leen siempre `reply.text` y `reply.tool_calls`, sea cual
sea el proveedor. Lo recorrerás en [Las API de LLM de hoy](15-las-api-de-llm-de-hoy.md).

Para explorar un objeto desconocido, por ejemplo la respuesta de un SDK, tienes tres herramientas en
la consola: `type(obj)` dice su clase, `dir(obj)` lista sus atributos y métodos, y `help(obj)` muestra
su documentación.

## Ejemplos

### En el proyecto conductor

El programa [`creature.py`](../../../codigo/02-bases-tecnicas/01-python-para-ia/13-clases-y-objetos/creature.py)
lee el canon como objetos `Creature`. Una función convierte el diccionario de cada ficha en un objeto,
y desde ahí todo el programa trabaja con atributos:

```python
def creature_from_card(card: dict[str, Any]) -> Creature:
    """Convierte el diccionario de una ficha en un objeto Creature."""
    return Creature(
        id=card["id"],
        name=card["nombre"],
        region=card["region"],
        behavior=card["tradicion"]["comportamiento"],
        challenge_level=card["juego"]["nivel_desafio"],
        traits=card["tradicion"].get("rasgos", []),
    )
```

Las claves de la ficha, en castellano y anidadas, solo aparecen en esta función. Si algún día cambia
el formato de las fichas, solo hay que tocarla a ella. Ejecutado desde `codigo/`:

```text
10 de 22 criaturas son hostiles.
La de mayor nivel: Hidra (islas-aureas), nivel 16
Creature(id='hidra', name='Hidra', region='islas-aureas', behavior='hostil', challenge_level=16, traits=['varias-cabezas', 'regeneracion', 'veneno'])
```

La última línea es la forma de mostrarse que añade `@dataclass`.

### En el mundo real

Una tienda en línea define una clase `Order` con el cliente, las líneas y la fecha, y métodos como
`total()` o `is_paid()`. Todo el programa usa `order.total()`, y la regla del cálculo, con sus
descuentos e impuestos, vive en un solo sitio, junto a los datos que usa.

### Contraejemplo o caso límite

No todo necesita una clase. Si solo agrupas unos datos para pasarlos de una función a otra, o lees un
JSON para enviarlo a otra API sin tocarlo, un diccionario es más sencillo. Una clase compensa cuando
el mismo tipo de dato aparece por todo el programa o cuando tiene operaciones propias. Y una clase con
un solo método y ningún dato suele ser una función disfrazada.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa una *dataclass* para un tipo de dato que se repite por el programa, como una criatura o un
  pedido.
- Añade métodos cuando una operación depende solo de los datos del objeto.
- Convierte los datos externos (ficheros, respuestas de API) en objetos en un solo punto del programa.

**Cuándo no:**

- No crees una clase para datos que solo pasan de largo: un diccionario basta.
- No escribas una clase sin datos y con un solo método: es una función.

## Resumen

- Una clase es un molde; cada objeto creado con ella es una instancia con sus propios atributos.
- Los métodos son funciones de la clase; reciben el propio objeto como `self`.
- `@dataclass` genera el `__init__` y otros métodos a partir de los atributos declarados con su tipo.
- Los SDK devuelven objetos, y el código común del curso los traduce a un `Reply` igual para todos los
  proveedores.

## Siguiente lección

[Cómo funciona una API de LLM](14-como-funciona-una-api-de-llm.md)
