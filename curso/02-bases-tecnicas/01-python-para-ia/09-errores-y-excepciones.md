---
id: 02-01-09
titulo: "Errores y excepciones"
parte: 02
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-06, 02-01-07]
volatilidad: estable
revisado: 2026-12
---

# Errores y excepciones

## Qué vas a aprender

- Cómo leer la traza que muestra Python cuando un programa falla, y encontrar la línea culpable.
- Cómo capturar un error con `try` y `except` para que el programa reaccione en lugar de detenerse.
- Qué errores son típicos al llamar a la API de un LLM y cuáles merecen un reintento.

## La idea clave

Cuando algo sale mal, Python lanza una **[excepción](../../glosario.md#e)**: un aviso con el tipo de
error y el punto exacto donde ocurrió. Si nadie la captura, el programa se detiene y muestra una
**traza**. Leer bien la traza resuelve la mayoría de los errores, y capturar las excepciones previstas
hace que el programa se recupere de las que no dependen de ti, como un servicio saturado.

## Explicación

### Leer una traza

Este programa intenta leer el tamaño de la hidra de su ficha y falla:

```text
Traceback (most recent call last):
  File "C:\curso\sizes.py", line 18, in <module>
    print(creature_size(Path(".../criaturas/hidra.md")))
          ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\curso\sizes.py", line 15, in creature_size
    return card["tamano"]
           ~~~~^^^^^^^^^^
KeyError: 'tamano'
```

La traza (*traceback*) se lee **de abajo arriba**:

1. **La última línea dice qué pasó:** el tipo de excepción, `KeyError`, y un detalle, `'tamano'`. Un
   `KeyError` es una clave que no está en el diccionario.
2. **El bloque de encima dice dónde:** el fichero, la línea 15, la función `creature_size` y la
   instrucción, con unas marcas `^` bajo la parte que falló.
3. **Los bloques superiores dicen cómo se llegó ahí:** la línea 18 llamó a `creature_size`. Es la
   cadena de llamadas, de la más externa, arriba, a la más interna, abajo.

Con eso ya tienes la pista: el diccionario de la ficha no tiene la clave `tamano`. Si miras una ficha,
verás que `tamano` está dentro de `tradicion`: la línea correcta es `card["tradicion"]["tamano"]`.

Cuando la traza es larga, como las que lanzan las bibliotecas, la regla es la misma: la última línea te
dice qué pasó, y el último bloque que apunta a **tu** código, no a ficheros de `.venv`, te dice dónde
buscar.

Algunas excepciones que verás a menudo:

| Excepción | Qué significa | Ejemplo |
| --- | --- | --- |
| `SyntaxError` | Python no entiende cómo está escrito el código | Faltan los dos puntos de un `if` |
| `NameError` | Usas un nombre que no existe | Una variable mal escrita |
| `TypeError` | Operación con un tipo que no la admite | `"9" + 1` |
| `KeyError` | Clave que no está en un diccionario | `card["tamano"]` |
| `IndexError` | Posición que no existe en una lista | `regions[10]` con tres elementos |
| `FileNotFoundError` | El fichero no está en esa ruta | Una ruta relativa desde otra carpeta |

### Capturar una excepción: `try` y `except`

Algunos errores no son fallos del programa, sino situaciones previstas: un fichero que puede no
existir, un dato que el usuario escribe mal, un servicio que no responde. Para esos casos, `try`
ejecuta un bloque, y si dentro se lanza una excepción del tipo indicado, salta al bloque `except` en
lugar de detener el programa:

```python
def read_level(text: str) -> int | None:
    """Convierte en número el nivel que escribe el usuario, o devuelve None si no es un número."""
    try:
        return int(text)
    except ValueError:
        print(f"'{text}' no es un número")
        return None
```

`int("doce")` lanza un `ValueError`; el `except` lo captura, avisa y devuelve `None`. Con `except
ValueError as error:` tienes además el objeto de la excepción en la variable `error`, con su mensaje.

Captura **solo las excepciones que sabes tratar**. Un `except Exception:` que lo atrapa todo y sigue
como si nada esconde los errores de verdad: el programa no se detiene, pero da resultados equivocados
y no sabes por qué.

### Lanzar una excepción: `raise`

Tus funciones también pueden lanzar excepciones cuando reciben algo que no tiene sentido. Es mejor
fallar pronto, con un mensaje claro, que seguir con datos imposibles:

```python
if attempts < 1:
    raise ValueError("attempts tiene que ser al menos 1")
```

Así lo hace el código común del curso: si falta la clave del proveedor, lanza un `MissingKeyError` con
un mensaje en castellano que dice qué variable definir, en lugar del error confuso que daría el SDK
del proveedor.

### Los errores típicos de una API de LLM

Cuando tu programa llama a un LLM, aparecen errores que no dependen de tu código. Cada SDK les da su
propio nombre de excepción, pero casi todos llevan un **código de estado**, un número que la API
devuelve para decir cómo ha ido la petición. Los verás a fondo en
[HTTP, REST y JSON](../03-entorno-de-desarrollo/10-http-rest-y-json.md); por ahora, basta con estos:

| Código | Qué pasa | ¿Reintentar? |
| --- | --- | --- |
| 400 | La petición está mal formada, o la clave no es válida (algunos proveedores) | No: corrige la petición o la clave |
| 401 o 403 | La clave no es válida o no tiene permiso | No: revisa la clave |
| 402 | La cuenta no tiene saldo o ha superado su límite de gasto | No: revisa la facturación |
| 429 | Has superado el límite de peticiones por minuto de tu plan | Sí, después de esperar |
| 500 a 599 | Fallo o saturación del servicio, como el 503 "alta demanda" | Sí, después de esperar |

Los errores de la parte de arriba no se arreglan repitiendo: hay que cambiar algo. Los de abajo son
pasajeros y suelen resolverse solos en unos segundos. Para ellos se usa un **reintento con espera
creciente**: espera 2 segundos y reintenta; si vuelve a fallar, espera 4; después, 8. Duplicar la
espera da tiempo al servicio a recuperarse y evita que miles de programas reintenten a la vez. Siempre
con un número máximo de intentos, como cualquier bucle `while` de la lección
[Condiciones y bucles](06-condiciones-y-bucles.md).

## Ejemplos

### En el proyecto conductor

El programa [`retry.py`](../../../codigo/02-bases-tecnicas/01-python-para-ia/09-errores-y-excepciones/retry.py)
envuelve la llamada `ask()` de la lección [Tu primera llamada a un LLM](04-tu-primera-llamada-a-un-llm.md)
con reintentos:

```python
def ask_with_retry(
    prompt: str, attempts: int = 3, wait: float = 2.0, provider: Provider | None = None
) -> str:
    """Llama a ask() y, si falla por un motivo pasajero, espera y lo vuelve a intentar."""
    for attempt in range(1, attempts + 1):
        try:
            return ask(prompt, provider=provider)
        except MissingKeyError:
            raise  # reintentar no sirve de nada: hay que definir la clave
        except Exception as error:
            if attempt == attempts or not is_temporary(error):
                raise  # dejamos que el error llegue a quien llamó
            print(f"Intento {attempt} fallido ({type(error).__name__}). Reintento en {wait} s...")
            time.sleep(wait)
            wait *= 2
```

Hay tres detalles que conviene leer despacio. Un `raise` sin nada detrás vuelve a lanzar la excepción
que se está tratando, para que llegue a quien llamó. El orden de los `except` importa: Python usa el
primero que encaja, y por eso `MissingKeyError` va antes que el general `Exception`. Y la función
`is_temporary`, que está en el programa completo, mira el código de estado del error y solo deja
reintentar los 429, los 5xx y los fallos de red. Esta vez sí se captura `Exception`, pero no para
esconder el error: si no es pasajero, se vuelve a lanzar.

Prueba a ejecutarlo con una clave equivocada en `.env`: falla en el primer intento, porque una clave
mala no se arregla esperando.

### En el mundo real

Un programa nocturno resume con un LLM las 500 incidencias de soporte del día. Sin reintentos, un 503
pasajero a las tres de la mañana deja el trabajo a medias y el equipo llega sin resumen. Con
reintentos y espera creciente, el programa espera unos segundos y sigue. Y si el error es un 402,
porque se acabó el saldo, el programa se detiene en la primera incidencia y avisa, en lugar de fallar
500 veces.

### Contraejemplo o caso límite

```python
try:
    level = card["juego"]["nivel_desafio"]
except Exception:
    level = 0
```

Si la ficha tiene un error de escritura, el programa no falla: decide que la criatura tiene nivel 0, y
ese 0 aparece después en todas las medias y gráficas. Capturar todo y poner un valor por defecto
convierte un error visible en un error invisible. Si no sabes qué hacer con un error, deja que el
programa se detenga.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Captura una excepción cuando sabes qué hacer con ella: reintentar, pedir otro dato o usar un valor
  alternativo que tiene sentido.
- Reintenta con espera creciente los errores pasajeros de una API: 429, 5xx y fallos de red.
- Lanza tus propias excepciones cuando una función recibe datos imposibles.

**Cuándo no:**

- No captures `Exception` para seguir como si nada: esconde los fallos de verdad.
- No reintentes los errores de clave, permisos, saldo o petición mal formada: repetir no los arregla.
- No reintentes sin límite: cada intento con un LLM de pago cuesta dinero.

## Resumen

- La traza se lee de abajo arriba: qué pasó en la última línea, dónde en el bloque de encima.
- `try` y `except` capturan las excepciones previstas; `raise` lanza una, o relanza la que se trata.
- Captura solo lo que sabes tratar: un `except` que lo atrapa todo esconde errores.
- En las API de LLM, los errores 429 y 5xx son pasajeros y se reintentan con espera creciente; los de
  clave, permisos o saldo, no.

## Siguiente lección

[Módulos y paquetes](10-modulos-y-paquetes.md)
