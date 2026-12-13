---
id: 02-01-03
titulo: "Valores, tipos y variables"
parte: 02
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-01]
volatilidad: estable
revisado: 2026-12
---

# Valores, tipos y variables

## Qué vas a aprender

- Qué tipos de valores básicos maneja Python: números, texto, verdadero o falso y "nada".
- Cómo guardar un valor con un nombre para usarlo después.
- Cómo combinar valores y texto con las *f-strings* y cómo anotar el tipo de una variable.

## La idea clave

Un programa trabaja con **valores**, como `9`, `"Hidra"` o `True`, y cada valor tiene un **tipo** que
decide qué puedes hacer con él. Una **variable** es un nombre que apunta a un valor para que puedas
usarlo más adelante.

## Explicación

### Por qué importa el tipo

Para una persona, "9" y 9 son lo mismo. Para Python no: el primero es un texto de un carácter y el
segundo es un número. Con el número puedes calcular; con el texto, no.

```text
>>> 9 + 1
10
>>> "9" + "1"
'91'
>>> "9" + 1
TypeError: can only concatenate str (not "int") to str
```

La suma de dos textos los pega; la suma de un texto y un número no tiene sentido, y Python se niega
con un error de tipo (`TypeError`). Saber de qué tipo es cada valor te evita la mayoría de esos
errores, y te ayuda a leerlos cuando aparecen. Puedes probar estos ejemplos en la consola interactiva,
con `uv run python` desde la carpeta `codigo/`.

### Los tipos básicos

| Tipo | Qué guarda | Ejemplos |
| --- | --- | --- |
| `int` | Números enteros | `9`, `-3`, `0` |
| `float` | Números con decimales, escritos con punto | `0.3`, `2.7`, `-1.5` |
| `str` | Texto, entre comillas simples o dobles | `"Hidra"`, `'ciénaga'` |
| `bool` | Verdadero o falso | `True`, `False` |
| `None` | La ausencia de valor | `None` |

Algunas observaciones:

- **Los decimales van con punto**, no con coma: `0.3`, no `0,3`. La coma separa cosas, como verás en
  la próxima lección.
- **Los `float` no son exactos.** `0.1 + 0.2` da `0.30000000000000004`, porque el ordenador guarda
  los decimales en binario. Para casi todo da igual; para importes de dinero hay tipos específicos.
- **`True` y `False` van con mayúscula.** Salen de comparar valores: `9 > 5` vale `True`.
- **`None` no es cero ni texto vacío.** Significa "aquí no hay nada", por ejemplo una criatura de la
  que todavía no conoces el hábitat.

Puedes preguntar a Python el tipo de un valor con `type()`:

```text
>>> type(0.3)
<class 'float'>
>>> type("Hidra")
<class 'str'>
```

### Las variables: un nombre para un valor

Una **[variable](../../glosario.md#v)** es un nombre que apunta a un valor. Se crea con el signo `=`,
que en Python no significa "es igual a", sino "guarda en":

```python
name = "Hidra"
strength = 9
agility = 4
is_hostile = True
habitat = None
```

A partir de ahí, cada vez que escribes `strength`, Python usa el valor `9`. Si vuelves a asignar,
la variable apunta al valor nuevo y olvida el anterior:

```python
strength = 9
strength = strength + 1   # ahora vale 10
```

La segunda línea se lee de derecha a izquierda: calcula `strength + 1` con el valor actual y guarda
el resultado en `strength`.

Los nombres de variable siguen unas reglas sencillas: letras, números y guiones bajos, sin empezar
por un número y sin espacios. En el curso los escribimos en inglés y en minúsculas con guiones bajos
(`challenge_level`), como hace casi todo el código de Python que vas a leer. Python distingue
mayúsculas de minúsculas: `name` y `Name` son variables distintas.

### Operaciones con cada tipo

Con los números tienes las operaciones de siempre: `+`, `-`, `*`, `/` y `**` para la potencia. La
división `/` siempre devuelve un `float`, aunque sea exacta: `10 / 2` vale `5.0`. Si quieres la
división entera, usa `//`.

Con el texto puedes pegar (`+`), repetir (`*`) y usar sus **métodos**, que son operaciones propias
del tipo y se escriben con un punto:

```text
>>> "hidra".upper()
'HIDRA'
>>> len("Hidra")
5
```

Y puedes convertir de un tipo a otro cuando tiene sentido: `int("9")` da el número `9`, y `str(9)` da
el texto `"9"`. Si no tiene sentido, como `int("nueve")`, Python da un error.

### Las *f-strings*: texto con valores dentro

Para mostrar un mensaje con varios valores, pegar textos con `+` es incómodo y obliga a convertir los
números. La forma habitual son las ***f-strings***, textos con una `f` delante en los que escribes
expresiones entre llaves:

```python
name = "Hidra"
strength = 9
print(f"{name} tiene fuerza {strength}")
print(f"El doble de su fuerza es {strength * 2}")
```

```text
Hidra tiene fuerza 9
El doble de su fuerza es 18
```

La función `print()` muestra en pantalla lo que le pasas. Las *f-strings* aceptan formatos: `{x:.1f}`
muestra un `float` con un decimal. Las usarás en casi todos los programas del curso, también para
construir los *prompts* que envías a un modelo.

### Anotaciones de tipos: decir qué esperas

Python no te obliga a declarar el tipo de una variable: lo deduce del valor. Pero puedes anotarlo, con
dos puntos después del nombre:

```python
name: str = "Hidra"
strength: int = 9
habitat: str | None = None   # texto, o nada si aún no se conoce
```

Las **anotaciones de tipos** no cambian lo que hace el programa: Python las ignora al ejecutarlo. Sirven
a quien lee el código y al editor, que te avisa si usas un valor del tipo equivocado. La barra
vertical `|` se lee "o". En el curso las verás sobre todo en las funciones, en la lección
[Funciones](07-funciones.md).

## Ejemplos

### En el proyecto conductor

La [ficha de la hidra](../../../proyectos/el-bestiario/criaturas/hidra.md) tiene cinco atributos de
juego. Con variables y operaciones puedes calcular la parte principal de su nivel de desafío, que la
plantilla de ficha define como la suma de los atributos por 0,3:

```python
name = "Hidra"
strength, agility, cunning, endurance, magic = 9, 4, 3, 10, 5
base_level = (strength + agility + cunning + endurance + magic) * 0.3
print(f"{name}: nivel base {base_level:.1f}")
```

```text
Hidra: nivel base 9.3
```

La segunda línea asigna cinco variables a la vez, en orden. La ficha dice 16 porque añade ajustes por
tamaño, rasgos y comportamiento, que calcularás cuando sepas tomar decisiones con `if`.

### En el mundo real

Una tienda guarda el precio de un producto como `float`, sus unidades en almacén como `int`, su
nombre como `str` y si está a la venta como `bool`. Si el precio llega de un formulario web, llega
como texto (`"19.90"`), y el programa tiene que convertirlo con `float()` antes de calcular el IVA.
Olvidarlo es uno de los errores más comunes al empezar.

### Contraejemplo o caso límite

`"9" == 9` vale `False`: el texto y el número no son iguales aunque se lean igual. Cuando leas datos de
un fichero o de la respuesta de un LLM, los números llegarán muchas veces como texto. Si una
comparación falla sin motivo aparente, mira el tipo de los dos valores con `type()`.

## Resumen

- Cada valor tiene un tipo: `int`, `float`, `str`, `bool` o `None`, y el tipo decide qué operaciones
  admite.
- Una variable es un nombre que apunta a un valor; `=` significa "guarda en".
- Las *f-strings* (`f"...{variable}..."`) mezclan texto y valores de forma legible.
- Las anotaciones de tipos (`strength: int`) documentan qué esperas, pero no cambian la ejecución.

## Siguiente lección

[Tu primera llamada a un LLM](04-tu-primera-llamada-a-un-llm.md)
