---
id: 02-01-00
titulo: "Prueba de nivel"
parte: 02
modulo: 01
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: []
volatilidad: estable
revisado: 2026-12
---

# Prueba de nivel

## Qué vas a aprender

- Si ya sabes la parte de Python general de este módulo: valores, estructuras, control de flujo,
  funciones, ficheros, errores, módulos, entornos y clases.
- Qué itinerario te conviene: el completo, desde la lección 01, o el rápido, centrado en usar LLM desde
  Python.

## La idea clave

Si ya programas, no tienes por qué repasar desde cero qué es una variable. Esta prueba tiene doce
ejercicios cortos sobre los temas de las lecciones 03 a 13. Hazlos sin ayuda, corrígelos con las
soluciones del final y aplica el criterio: si los resuelves casi todos, sigue el itinerario rápido.

## Explicación

### Cómo hacer la prueba

- **Sin ayuda.** Ni asistente de IA, ni buscador, ni documentación. La prueba mide lo que sabes, no lo
  que puedes encontrar. Puedes usar la consola interactiva de Python para comprobar cosas, si ya la
  tienes instalada.
- **Por escrito.** Anota tus respuestas antes de mirar las soluciones. En los ejercicios de escribir
  código, escríbelo completo, aunque sea en papel.
- **Con tiempo limitado.** Unos 30 minutos. Si un ejercicio te lleva más de cinco, déjalo y sigue.

Hay dos tipos de ejercicio: de **lectura**, en los que dices qué muestra o qué hace un fragmento, y de
**escritura**, en los que escribes unas líneas de código.

### El criterio

Cada ejercicio vale un punto si tu respuesta coincide con la solución en lo esencial. En los de
escritura, vale si tu código haría lo mismo, aunque esté escrito de otra forma.

| Puntos | Qué hacer |
| --- | --- |
| 11 o 12 | Sigue el **itinerario rápido** |
| 9 o 10 | Sigue el itinerario rápido, pero lee antes las lecciones de los temas que fallaste |
| 8 o menos | Sigue el **itinerario completo**, desde la lección 01 |

En los dos itinerarios, si una lección te resulta evidente, léela en diagonal y pasa a la siguiente.

### El itinerario rápido

Son las lecciones específicas de este módulo para usar LLM desde Python, más lo que el curso hace
distinto de lo habitual, como uv o el código común:

1. [Instalar Python y ejecutar tu primer programa](02-instalar-python-y-ejecutar-tu-primer-programa.md)
2. [Tu primera llamada a un LLM](04-tu-primera-llamada-a-un-llm.md)
3. [Gestionar dependencias con uv](12-gestionar-dependencias-con-uv.md)
4. [Cómo funciona una API de LLM](14-como-funciona-una-api-de-llm.md)
5. [Las API de LLM de hoy](15-las-api-de-llm-de-hoy.md)
6. [Una conversación desde Python](16-una-conversacion-desde-python.md)
7. [Herramientas: el modelo pide, tu código ejecuta](17-herramientas-el-modelo-pide-tu-codigo-ejecuta.md)
8. [Comprobar tu código con pruebas](18-comprobar-tu-codigo-con-pruebas.md)
9. [NumPy: cálculos con arrays](19-numpy-calculos-con-arrays.md)
10. [pandas: tablas de datos](20-pandas-tablas-de-datos.md)
11. [Programa tu bucle agéntico](22-programa-tu-bucle-agentico.md)
12. [Repaso: Python para IA](23-repaso.md)

Si ya usas NumPy y pandas a diario, puedes leer en diagonal la 19 y la 20, pero no te las saltes: el
Módulo 2 usa sus ejemplos.

## Ejemplos

### En el proyecto conductor

Los ejercicios usan datos de las fichas de criatura de *El Bestiario*, el proyecto conductor del curso.
Cada ficha tiene una parte de tradición y una de juego, con atributos numéricos. No necesitas
conocerlas: los ejercicios dan los datos que usan. Puedes ver un ejemplo en la
[ficha de la hidra](../../../proyectos/el-bestiario/criaturas/hidra.md).

### En el mundo real

Las empresas que forman a sus equipos en IA suelen tener perfiles muy distintos en el mismo curso:
personas de negocio que nunca han programado y desarrolladores con años de experiencia. Una prueba de
nivel autocorregible evita que los segundos se aburran y que los primeros se sientan fuera de lugar.

### Contraejemplo o caso límite

Aprobar la prueba con ayuda de un asistente te lleva al itinerario rápido sin la base que da por
supuesta, y te encontrarás atascado en la lección 17 sin saber por qué. La prueba solo sirve si la
haces sin ayuda.

## Pruébalo

Unos 30 minutos.

**1. Valores y tipos (lectura).** ¿Qué muestra este fragmento?

```python
strength = "9"
print(strength * 2, int(strength) * 2)
```

**2. *f-strings* (escritura).** Con `name = "Hidra"` y `level = 15.3`, escribe una línea que muestre
`Hidra: nivel 15` usando una *f-string*, sin cambiar las variables.

**3. Listas (lectura).** ¿Qué muestra este fragmento?

```python
regions = ["islas-aureas", "fiordos-grises", "branas"]
regions.append("islas-del-alba")
print(regions[-1], len(regions), regions[1:3])
```

**4. Diccionarios anidados (escritura).** Con este diccionario, escribe una expresión que devuelva el
segundo rasgo, y otra que devuelva el tamaño o el texto `"desconocido"` si no existe la clave, sin
provocar un error.

```python
card = {"id": "hidra", "tradicion": {"rasgos": ["varias-cabezas", "regeneracion", "veneno"]}}
```

**5. Bucles y condiciones (escritura).** Con la lista `creatures` de diccionarios como
`{"id": "draugr", "comportamiento": "territorial"}`, escribe un bucle que construya una lista con los
`id` de las criaturas cuyo comportamiento sea `"hostil"`. Escríbelo después como comprensión de listas.

**6. `while` (lectura).** ¿Cuántas veces se muestra "Intento" y por qué?

```python
attempts = 0
while attempts < 3:
    print("Intento")
    if attempts == 1:
        break
    attempts += 1
```

**7. Funciones (lectura).** ¿Qué muestra este fragmento? ¿Por qué?

```python
def clamp(value, low=1, high=20):
    if value < low:
        print(low)
    return min(value, high)

a = clamp(25)
b = clamp(-3)
print(a, b)
```

**8. Ficheros y JSON (escritura).** Escribe las líneas necesarias para leer el fichero `summary.json`,
que está en la misma carpeta que tu programa y contiene un diccionario de regiones con listas de
criaturas, y mostrar cuántas criaturas hay en la región `"branas"`. Usa `pathlib` y el módulo `json`.

**9. Excepciones (escritura).** Escribe una función `parse_level(text: str) -> int | None` que convierta
el texto en número entero y devuelva `None` si el texto no es un número, sin que el programa se
detenga.

**10. Módulos (lectura).** Tienes un fichero `canon.py` que termina así. ¿Qué pasa al ejecutar
`python canon.py`? ¿Y al escribir `from canon import read_canon` en otro programa?

```python
if __name__ == "__main__":
    print(len(read_canon()))
```

**11. Entornos y dependencias (comprensión).** Explica en dos o tres frases para qué sirve un fichero
de bloqueo, como `uv.lock` o un `requirements.txt` con todas las versiones exactas, y por qué no basta
con poner `pyyaml>=6.0` en la lista de dependencias.

**12. Clases (escritura).** Escribe una *dataclass* `Creature` con los atributos `name` (texto) y
`challenge_level` (entero), y un método `is_dangerous` que devuelva `True` si el nivel es 12 o más.

> **En tu empresa, esto es...**
> Como una entrevista técnica corta con autoevaluación: sirve para decidir por dónde empezar, no para
> aprobar o suspender. Lo que importa es ser honesto con el resultado.

## Resumen

- La prueba tiene doce ejercicios de lectura y escritura sobre los temas de las lecciones 03 a 13.
- Hazla sin ayuda y en unos 30 minutos, y corrígela con las soluciones.
- Con 11 o 12 puntos, sigue el itinerario rápido; con 9 o 10, también, repasando antes lo que fallaste;
  con 8 o menos, el completo.

## Siguiente lección

[Qué es programar y por qué Python](01-que-es-programar-y-por-que-python.md), si sigues el itinerario
completo, o [Instalar Python y ejecutar tu primer programa](02-instalar-python-y-ejecutar-tu-primer-programa.md),
si sigues el rápido.

## Soluciones

**1.** Muestra `99 18`. `strength` es un texto, y multiplicar un texto por 2 lo repite: `"99"`.
`int(strength)` lo convierte en el número 9, y 9 × 2 es 18. Lección
[Valores, tipos y variables](03-valores-tipos-y-variables.md).

**2.** `print(f"{name}: nivel {round(level)}")`, o `print(f"{name}: nivel {level:.0f}")`. Las dos
redondean 15,3 a 15. `int(level)` también vale aquí, aunque trunca en lugar de redondear. Lección
[Valores, tipos y variables](03-valores-tipos-y-variables.md).

**3.** Muestra `islas-del-alba 4 ['fiordos-grises', 'branas']`. `append` añade al final, `-1` es el
último elemento y el trozo `[1:3]` incluye las posiciones 1 y 2, no la 3. Lección
[Listas y diccionarios](05-listas-y-diccionarios.md).

**4.** `card["tradicion"]["rasgos"][1]` devuelve `"regeneracion"`: los índices empiezan en 0.
`card["tradicion"].get("tamano", "desconocido")` devuelve `"desconocido"` sin error. Lección
[Listas y diccionarios](05-listas-y-diccionarios.md).

**5.** Con bucle:

```python
hostile = []
for creature in creatures:
    if creature["comportamiento"] == "hostil":
        hostile.append(creature["id"])
```

Con comprensión: `hostile = [c["id"] for c in creatures if c["comportamiento"] == "hostil"]`. Lección
[Condiciones y bucles](06-condiciones-y-bucles.md).

**6.** Dos veces. En la primera vuelta, `attempts` vale 0: muestra "Intento" y pasa a 1. En la segunda,
vale 1: muestra "Intento" y el `break` sale del bucle antes de llegar a 3. Lección
[Condiciones y bucles](06-condiciones-y-bucles.md).

**7.** Muestra primero `1`, porque en la segunda llamada -3 es menor que `low` y la función imprime
`low`, y después `20 -3`. El `print` de dentro de la función no cambia lo que devuelve: `return`
devuelve `min(-3, 20)`, que es -3. Confundir mostrar con devolver es un error típico. Lección
[Funciones](07-funciones.md).

**8.** Por ejemplo:

```python
import json
from pathlib import Path

path = Path(__file__).parent / "summary.json"
summary = json.loads(path.read_text(encoding="utf-8"))
print(len(summary["branas"]))
```

Vale también una ruta relativa, `Path("summary.json")`, aunque entonces depende de la carpeta desde la
que ejecutes el programa. Lección [Leer y escribir ficheros](08-leer-y-escribir-ficheros.md).

**9.** Por ejemplo:

```python
def parse_level(text: str) -> int | None:
    try:
        return int(text)
    except ValueError:
        return None
```

Lo importante es capturar `ValueError`, la excepción concreta de `int()`, y no todas con
`except Exception`. Lección [Errores y excepciones](09-errores-y-excepciones.md).

**10.** Al ejecutarlo directamente, `__name__` vale `"__main__"` y muestra el número de fichas. Al
importarlo desde otro programa, `__name__` vale `"canon"`, el bloque no se ejecuta y el otro programa
solo obtiene la función. Lección [Módulos y paquetes](10-modulos-y-paquetes.md).

**11.** El fichero de bloqueo fija la versión exacta de todas las dependencias, también de las
transitivas, para que el proyecto se instale igual en cualquier equipo y en cualquier momento.
`pyyaml>=6.0` admite cualquier versión posterior, así que dos instalaciones en fechas distintas pueden
dar versiones distintas, y una de ellas puede romper el programa. Lección
[Entornos virtuales y dependencias](11-entornos-virtuales-y-dependencias.md).

**12.** Por ejemplo:

```python
from dataclasses import dataclass


@dataclass
class Creature:
    name: str
    challenge_level: int

    def is_dangerous(self) -> bool:
        return self.challenge_level >= 12
```

Vale también una clase normal con `__init__`, siempre que los atributos y el método hagan lo mismo.
Lección [Clases y objetos](13-clases-y-objetos.md).
