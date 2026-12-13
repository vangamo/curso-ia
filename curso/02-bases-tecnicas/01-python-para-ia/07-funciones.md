---
id: 02-01-07
titulo: "Funciones"
parte: 02
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-05, 02-01-06]
volatilidad: estable
revisado: 2026-12
---

# Funciones

## Qué vas a aprender

- Cómo agrupar unas líneas de código bajo un nombre para usarlas tantas veces como quieras.
- Cómo pasar datos a una función y recibir su resultado con `return`.
- Cómo documentar una función con anotaciones de tipos y un *docstring*.

## La idea clave

Una **[función](../../glosario.md#f)** es un trozo de programa con nombre: recibe unos datos, hace un trabajo y devuelve un
resultado. Escribes la lógica una vez y la usas con cualquier dato, y quien la lee sabe qué hace por
su nombre, sin leer cada línea.

## Explicación

### El problema: copiar y pegar código

En la lección anterior calculaste el nivel de desafío de la hidra con unas veinte líneas. Para
calcular el del cuélebre tendrías que copiarlas y cambiar los datos. Para las 22 criaturas, 22 copias.
Y si la fórmula cambia, tendrías que corregir las 22, con el riesgo de olvidar alguna.

Una función resuelve las dos cosas: el cálculo se escribe una vez, con un nombre, y se usa con los
datos de cada criatura. Ya has usado funciones que vienen con Python, como `print()`, `len()` o
`round()`. Ahora escribirás las tuyas.

### Definir y llamar

Una función se **define** con `def`, su nombre, sus **parámetros** entre paréntesis y dos puntos. El
bloque sangrado es el **cuerpo**, y `return` dice qué valor devuelve:

```python
def clamp(value, low, high):
    return max(low, min(high, value))
```

Definirla no ejecuta nada: solo enseña a Python una orden nueva. Para usarla, la **llamas** con su
nombre y los valores concretos, los **argumentos**:

```text
>>> clamp(25, 1, 20)
20
>>> clamp(7, 1, 20)
7
```

Al llamarla, cada parámetro toma el valor de su argumento, por orden: `value` vale 25, `low` vale 1 y
`high` vale 20. El cuerpo se ejecuta con esos valores y `return` devuelve el resultado al lugar de la
llamada, donde puedes guardarlo en una variable: `level = clamp(25, 1, 20)`.

Cuando Python llega a un `return`, la función termina. Si una función no tiene `return`, devuelve
`None`. Es un error típico: escribir `print(resultado)` dentro de la función en lugar de
`return resultado`, y obtener `None` al intentar guardar el valor.

### Valores por defecto y argumentos con nombre

Un parámetro puede tener un **valor por defecto**, que se usa si no le pasas argumento:

```python
def clamp(value, low=1, high=20):
    return max(low, min(high, value))

clamp(25)            # 20: usa low=1 y high=20
clamp(25, high=30)   # 25: cambia solo high
```

En la segunda llamada, `high=30` es un **argumento con nombre**: dice a qué parámetro va, sin depender
del orden. Hace las llamadas más legibles cuando una función tiene muchos parámetros. Lo verás a
menudo en las bibliotecas: `ask(question, provider=...)`.

### Variables locales

Las variables que creas dentro de una función, incluidos sus parámetros, solo existen mientras se
ejecuta. Se llaman **variables locales**. Si dentro de la función escribes `level = 0`, eso no toca una
variable `level` que tengas fuera. Así cada función es una pieza independiente, que puedes entender y
probar por separado.

### Anotaciones de tipos y *docstrings*

En la lección [Valores, tipos y variables](03-valores-tipos-y-variables.md) viste las anotaciones de
tipos. En las funciones es donde más ayudan, porque dicen qué recibe y qué devuelve:

```python
def clamp(value: int, low: int = 1, high: int = 20) -> int:
    """Limita un número al intervalo entre low y high."""
    return max(low, min(high, value))
```

La flecha `-> int` anota lo que devuelve. El texto entre triples comillas, justo debajo de `def`, es
el ***docstring***: una explicación de qué hace la función. El editor lo muestra al pasar el ratón por
encima de cualquier llamada, y `help(clamp)` lo muestra en la consola.

Todos los programas del curso anotan los tipos y documentan sus funciones. Hay un motivo más allá del
orden: cuando describas una **[herramienta](../../glosario.md#h)** a un LLM, en la lección
[Herramientas: el modelo pide, tu código ejecuta](17-herramientas-el-modelo-pide-tu-codigo-ejecuta.md),
le darás exactamente esto, el nombre de la función, la descripción y el tipo de cada parámetro.

### Cómo partir un programa en funciones

Una buena función hace una sola cosa, y su nombre la dice con un verbo: `read_card`,
`estimate_challenge_level`, `list_creatures`. Si te cuesta ponerle nombre, seguramente hace demasiado.
Un programa bien partido se lee como una lista de pasos con nombre, y cada paso se puede comprobar por
separado, que es lo que harás en la lección
[Comprobar tu código con pruebas](18-comprobar-tu-codigo-con-pruebas.md).

## Ejemplos

### En el proyecto conductor

El cálculo del nivel de desafío de la lección anterior, convertido en función:

```python
SIZE_ADJUSTMENT = {"diminuto": -2, "pequeno": -1, "mediano": 0, "grande": 1, "enorme": 2}
DANGEROUS_TRAITS = {"varias-cabezas", "regeneracion", "veneno", "mirada-letal", ...}


def estimate_challenge_level(
    game: dict[str, int], size: str, traits: list[str], behavior: str
) -> int:
    """Devuelve el nivel de desafío según la fórmula orientativa, sin el ajuste a mano."""
    level = sum(game.values()) * 0.3
    level += SIZE_ADJUSTMENT[size]
    level += sum(1 for trait in traits if trait in DANGEROUS_TRAITS)
    if behavior == "hostil":
        level += 1
    return clamp(round(level))
```

Respecto a la versión con bucles hay tres cambios. Los ajustes por tamaño están en un diccionario, en
lugar de una cadena de `elif`. Los rasgos peligrosos están en un conjunto, que responde rápido a
`in`. Y las sumas usan `sum()`: la línea de los rasgos se lee "suma 1 por cada rasgo que esté entre los
peligrosos", con la misma forma que una comprensión de listas. Las variables en mayúsculas son
**constantes**: valores fijos que el programa no cambia.

Ahora calcular el nivel de otra criatura es una línea. El programa completo, con sus pruebas, está en
[`codigo/02-bases-tecnicas/01-python-para-ia/07-funciones/`](../../../codigo/02-bases-tecnicas/01-python-para-ia/07-funciones/challenge.py).
Ejecútalo desde `codigo/`:

```bash
uv run python 02-bases-tecnicas/01-python-para-ia/07-funciones/challenge.py
```

```text
Hidra: nivel estimado 15 (la ficha dice 16)
```

### En el mundo real

Una tienda calcula el precio final de un pedido en muchos sitios: el carrito, la factura, el correo de
confirmación. Si cada sitio tiene su propia copia del cálculo, un cambio en el IVA obliga a tocarlos
todos, y tarde o temprano dos de ellos dan precios distintos. Con una función `final_price(order)`, el
cálculo está en un solo sitio y todos dan el mismo resultado.

### Contraejemplo o caso límite

No todo merece una función. Una función de una línea que solo se usa una vez, como
`def add_one(x): return x + 1`, obliga a quien lee a saltar a otra parte del fichero sin ganar nada.
Crea una función cuando el código se repite, cuando un bloque hace un paso con sentido propio o cuando
quieres probarlo por separado.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Crea una función cuando vas a usar el mismo código más de una vez.
- Crea una función para un paso con sentido propio, aunque se use una vez, si así el programa se lee
  mejor o se puede probar.

**Cuándo no:**

- No crees funciones de una línea que solo esconden una operación evidente.
- No hagas una función que hace varias cosas sin relación: divídela.

## Resumen

- Una función agrupa código bajo un nombre; se define con `def` y se usa al llamarla.
- Los parámetros reciben los argumentos de la llamada; `return` devuelve el resultado.
- Los valores por defecto y los argumentos con nombre hacen las llamadas más cortas y legibles.
- Las anotaciones de tipos y el *docstring* documentan qué hace, qué recibe y qué devuelve.
- Una buena función hace una sola cosa y su nombre es un verbo que la describe.

## Siguiente lección

[Leer y escribir ficheros](08-leer-y-escribir-ficheros.md)
