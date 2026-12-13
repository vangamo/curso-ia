---
id: 02-01-06
titulo: "Condiciones y bucles"
parte: 02
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-03, 02-01-05]
volatilidad: estable
revisado: 2026-12
---

# Condiciones y bucles

## Qué vas a aprender

- Cómo hacer que un programa decida qué hacer según los datos, con `if`.
- Cómo repetir una acción para cada elemento de una lista, con `for`.
- Cómo repetir mientras se cumpla una condición, con `while`, y cómo evitar que no termine nunca.

## La idea clave

Hasta ahora tus programas ejecutaban todas sus líneas, una vez, de arriba abajo. Las **condiciones**
deciden qué líneas se ejecutan, y los **bucles** repiten líneas. Con las dos, un programa de pocas
líneas trata cualquier cantidad de datos y reacciona a lo que encuentra.

## Explicación

### Decidir: `if`, `elif` y `else`

Una condición es una expresión que vale `True` o `False`. La instrucción `if` ejecuta un bloque solo si
la condición es verdadera:

```python
behavior = "hostil"

if behavior == "hostil":
    print("¡Cuidado! Ataca sin provocación.")
elif behavior == "territorial":
    print("Ataca si invades su territorio.")
else:
    print("No suele atacar.")
```

Fíjate en tres cosas, porque son la fuente de muchos errores al empezar:

- **Los dos puntos** al final de las líneas `if`, `elif` y `else`.
- **La sangría.** Las líneas que dependen de la condición van desplazadas cuatro espacios a la
  derecha. En Python, la sangría no es estética: es lo que dice qué líneas forman el bloque. El editor
  la pone por ti al pulsar Intro después de los dos puntos.
- **`==` compara; `=` asigna.** `behavior == "hostil"` pregunta; `behavior = "hostil"` guarda.

`elif` ("si no, si...") permite encadenar casos, y `else` recoge todo lo que no cumplió ninguno. Los
dos son opcionales. Python revisa las condiciones en orden y ejecuta solo el primer bloque que se
cumple.

Para escribir condiciones tienes los comparadores `==`, `!=` (distinto), `<`, `>`, `<=` y `>=`,
el operador `in` ("¿está en esta lista?") y tres palabras para combinarlas: `and`, `or` y `not`.

```python
if strength >= 8 and behavior == "hostil":
    print("Enemigo de alto nivel")
if "veneno" in traits:
    print("Lleva antídoto")
```

### Repetir para cada elemento: `for`

La instrucción `for` recorre una lista, o cualquier colección, y ejecuta su bloque una vez por
elemento. En cada vuelta, la variable que escribes después de `for` toma el valor del elemento
siguiente:

```python
traits = ["varias-cabezas", "regeneracion", "veneno"]

for trait in traits:
    print(f"Rasgo: {trait}")
```

```text
Rasgo: varias-cabezas
Rasgo: regeneracion
Rasgo: veneno
```

Con un diccionario, `for` recorre las claves; con `.items()`, recorre las parejas de clave y valor:

```python
game = {"fuerza": 9, "agilidad": 4, "astucia": 3}
for attribute, value in game.items():
    print(f"{attribute}: {value}")
```

Para repetir un número fijo de veces, `range(n)` genera los números de 0 a n - 1: `for step in
range(5):` da cinco vueltas, con `step` valiendo 0, 1, 2, 3 y 4.

Un patrón muy común es **acumular** dentro del bucle: empiezas con una variable vacía, o a cero, y la
vas completando en cada vuelta.

```python
total = 0
for value in game.values():
    total = total + value     # también se escribe total += value
print(total)                  # 16
```

### Repetir mientras: `while`

A veces no sabes cuántas vueltas harán falta, solo cuándo parar. `while` repite su bloque mientras la
condición sea verdadera:

```python
attempts = 0
answered = False

while not answered and attempts < 3:
    attempts += 1
    print(f"Intento {attempts}")
    # ... aquí iría una llamada que puede fallar; si funciona, answered = True
```

El peligro de `while` es el **bucle infinito**: si nada dentro del bloque hace falsa la condición, el
programa no termina nunca. Por eso este ejemplo tiene un límite, `attempts < 3`. Si te pasa, detén el
programa con Ctrl + C en la terminal.

Dos órdenes cambian el curso de cualquier bucle: `break` sale de él inmediatamente, y `continue` salta
al principio de la vuelta siguiente.

Esta misma estructura, "repite hasta que termines, pero nunca más de N veces", es el corazón de un
agente, como viste en [Cuando el bucle falla](../../01-usar-la-ia/04-agentes-desde-el-usuario/13-cuando-el-bucle-falla.md).
En la práctica de este módulo, [Programa tu bucle agéntico](22-programa-tu-bucle-agentico.md), la
programarás tú.

### Una forma corta: las comprensiones de listas

Cuando un bucle solo sirve para construir una lista nueva a partir de otra, Python tiene una forma
compacta, la **comprensión de listas**, que se lee como una frase: "el `id` de cada criatura de
`fjords`, si es hostil".

```python
hostile = [c["id"] for c in fjords if c["comportamiento"] == "hostil"]
```

La verás a menudo en el código de otros. Si te cuesta leerla, escríbela como un `for` normal: hace lo
mismo.

## Ejemplos

### En el proyecto conductor

La plantilla de ficha calcula el nivel de desafío con una fórmula orientativa: la suma de los
atributos por 0,3, un ajuste por tamaño, un punto por cada rasgo peligroso y un punto si la criatura es
hostil. Con condiciones y bucles ya puedes calcularla para la
[hidra](../../../proyectos/el-bestiario/criaturas/hidra.md):

```python
game = {"fuerza": 9, "agilidad": 4, "astucia": 3, "resistencia": 10, "magia": 5}
size = "enorme"
traits = ["varias-cabezas", "regeneracion", "veneno"]
behavior = "hostil"
dangerous = ["varias-cabezas", "regeneracion", "veneno", "mirada-letal", "aliento-toxico",
             "aliento-de-fuego", "fuerza-sobrehumana", "arrastra-al-agua"]

level = 0
for value in game.values():
    level += value
level = level * 0.3

if size == "enorme":
    level += 2
elif size == "grande":
    level += 1
elif size == "pequeno":
    level -= 1
elif size == "diminuto":
    level -= 2

for trait in traits:
    if trait in dangerous:
        level += 1

if behavior == "hostil":
    level += 1

print(round(level))   # 15
```

La ficha dice 16, no 15. No es un error del programa: la plantilla permite ajustar a mano hasta dos
puntos cuando la fórmula no refleja lo peligrosa que es la criatura. Un programa aplica la regla; el
criterio de quien diseñó la ficha queda fuera de la regla.

### En el mundo real

Un programa que revisa los pedidos de la noche hace lo mismo: un `for` recorre los pedidos, un `if`
comprueba si falta la dirección o si el importe supera un límite, y una lista acumula los pedidos que
una persona tiene que revisar. Con un `while`, el mismo programa reintenta tres veces el envío del
informe si el servidor de correo no responde.

### Contraejemplo o caso límite

Este bucle no termina nunca, porque `attempts` no cambia dentro del bloque:

```python
attempts = 0
while attempts < 3:
    print("Reintentando...")
```

El error es fácil de cometer y caro si dentro hay una llamada a un LLM de pago: cada vuelta cuesta
dinero. Antes de ejecutar un `while`, comprueba qué línea del bloque acerca la condición a `False`.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa `for` cuando recorres una colección o repites un número conocido de veces.
- Usa `while` cuando repites hasta que algo cambie, siempre con un límite de vueltas.
- Usa una comprensión para construir una lista sencilla a partir de otra.

**Cuándo no:**

- No uses `while` para recorrer una lista: `for` es más corto y no puede quedarse sin terminar.
- No encadenes comprensiones complicadas: si no se lee de un vistazo, escribe el bucle completo.

## Resumen

- `if`, `elif` y `else` ejecutan un bloque u otro según una condición; la sangría marca el bloque.
- `for` repite un bloque para cada elemento de una colección; `range(n)` da n vueltas.
- `while` repite mientras se cumpla una condición; ponle siempre un límite.
- Acumular en una variable dentro de un bucle es el patrón más común para calcular con muchos datos.
- Las comprensiones de listas son una forma corta de un `for` que construye una lista.

## Siguiente lección

[Funciones](07-funciones.md)
