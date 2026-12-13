---
id: 02-01-18
titulo: "Comprobar tu código con pruebas"
parte: 02
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-07, 02-01-09, 02-01-10, 02-01-17]
volatilidad: estable
revisado: 2026-12
---

# Comprobar tu código con pruebas

## Qué vas a aprender

- Cómo escribir y ejecutar pruebas automáticas con pytest.
- Cómo probar un programa que llama a un LLM sin clave y sin coste, con el proveedor falso.
- Cuándo ejecutar una prueba contra el proveedor real y por qué no puede exigir un texto exacto.

## La idea clave

Una **[prueba automática](../../glosario.md#p)** es una función que ejecuta un trozo de tu programa y
comprueba que el resultado es el esperado. Con pruebas, sabes en segundos si un cambio ha roto algo.
Para los programas con LLM, la clave es separar lo que hace **tu código**, que se prueba siempre y
gratis con un proveedor falso, de lo que responde **el modelo**, que se prueba aparte y de vez en
cuando.

## Explicación

### Por qué probar

Hasta ahora comprobabas tus programas ejecutándolos y mirando la salida. Funciona con un programa,
pero no escala. Cuando cambias una función que usan otras tres, tendrías que volver a ejecutar y mirar
todo. Y si alguien, o un asistente de IA, cambia tu código, ¿cómo sabes que sigue funcionando?

Las pruebas automáticas convierten esa comprobación en código. Las escribes una vez y las ejecutas
siempre que quieras, con una orden. Además, documentan qué se espera de cada función: una prueba es
un ejemplo de uso que no puede quedarse desactualizado, porque si lo estuviera, fallaría.

### `assert` y pytest

La base es la instrucción `assert`, que comprueba una condición y lanza un `AssertionError` si es
falsa:

```python
assert clamp(25) == 20   # no pasa nada: es cierto
assert clamp(25) == 25   # AssertionError
```

**pytest** es la biblioteca de pruebas más usada en Python, y ya está instalada en el proyecto. Su
regla es sencilla: busca ficheros que empiecen por `test_` y, dentro, funciones que empiecen por
`test_`, y las ejecuta. Una prueba pasa si termina sin errores. Esta es una de las pruebas de la
función del nivel de desafío de la lección [Funciones](07-funciones.md):

```python
from challenge import estimate_challenge_level

HYDRA_GAME = {"fuerza": 9, "agilidad": 4, "astucia": 3, "resistencia": 10, "magia": 5}


def test_hydra_matches_the_formula():
    traits = ["varias-cabezas", "regeneracion", "veneno"]
    assert estimate_challenge_level(HYDRA_GAME, "enorme", traits, "hostil") == 15
```

La prueba importa la función del programa, como en [Módulos y paquetes](10-modulos-y-paquetes.md), la
llama con datos conocidos y compara el resultado con el que calculaste a mano. Para ejecutarla, desde
`codigo/`:

```text
$ uv run pytest 02-bases-tecnicas/01-python-para-ia/07-funciones
collected 3 items

02-bases-tecnicas\01-python-para-ia\07-funciones\test_challenge.py ...   [100%]

============================== 3 passed in 0.21s ==============================
```

Cada punto es una prueba que pasa. Si una falla, pytest muestra una F y, debajo, qué valor esperabas y
cuál obtuvo. Sin ruta, `uv run pytest` ejecuta todas las pruebas del curso.

Una buena prueba comprueba **una cosa**, con un nombre que dice cuál
(`test_summary_groups_by_region`), y cubre también los casos límite: la lista vacía, el fichero que no
existe, el valor fuera de rango. Para comprobar que una función lanza una excepción, pytest tiene
`with pytest.raises(ValueError):`, que verás en las pruebas de
[Errores y excepciones](09-errores-y-excepciones.md).

### El problema de probar con un LLM

Probar `estimate_challenge_level` es fácil: con los mismos datos, devuelve siempre lo mismo. Un
programa que llama a un LLM tiene tres problemas:

- **No es determinista.** La misma pregunta da respuestas distintas, así que no puedes escribir
  `assert answer == "El lindworm"`.
- **Cuesta dinero y tiempo.** Cada prueba sería una llamada de pago, de varios segundos, y con un plan
  gratuito agotarías los límites ejecutando las pruebas.
- **Depende de algo externo.** Si el proveedor está saturado, tu prueba falla aunque tu código esté
  bien.

La solución es darse cuenta de que casi todo lo que puede fallar está en **tu código**, no en el
modelo: ¿envía el historial completo?, ¿ejecuta la herramienta que pide el modelo?, ¿se detiene en el
límite de pasos?, ¿convierte bien el JSON? Para comprobar eso no hace falta un modelo de verdad.

### El proveedor falso

El código común incluye `FakeProvider`: un proveedor que no llama a nadie y devuelve, en orden, las
respuestas que tú le das. Además, guarda en `calls` los mensajes que recibió en cada llamada, para que
compruebes qué envió tu programa. Esta es una prueba del programa de la lección
[Herramientas: el modelo pide, tu código ejecuta](17-herramientas-el-modelo-pide-tu-codigo-ejecuta.md):

```python
def test_runs_the_requested_tool_and_sends_back_the_result():
    call = ToolCall("call-1", "get_creature", {"creature_id": "cuelebre"})
    fake = FakeProvider([Reply(tool_calls=[call]), "El cuélebre tiene nivel 13."])

    answer = answer_with_tool("¿Qué nivel tiene el cuélebre?", provider=fake)

    assert answer == "El cuélebre tiene nivel 13."
    second_request = fake.calls[1]
    assert [m["role"] for m in second_request] == ["user", "assistant", "tool"]
    result = json.loads(second_request[-1]["content"])
    assert result["id"] == "cuelebre"
```

El guion dice: "primero, el modelo pide `get_creature`; después, responde con un texto". La prueba no
comprueba si el modelo es listo, sino si **tu programa** hace lo correcto con cada respuesta: que en la
segunda llamada envía la pregunta, la petición y el resultado, y que el resultado es la ficha del
cuélebre. Pasa en milisegundos, sin clave y sin coste.

Para que esto funcione, las funciones del programa aceptan un parámetro `provider`. En el uso normal
vale `None` y se usa el de `.env`; en las pruebas se pasa el falso. Diseñar el código para que se pueda
probar así es parte de escribirlo bien.

El proveedor falso también acepta una excepción en el guion, para probar qué hace tu programa cuando
la API falla, como en las pruebas de los reintentos.

### La prueba contra el proveedor real

Las pruebas con el proveedor falso no te dicen si el modelo real usa bien tus herramientas o si tu
*prompt* funciona. Para eso, el curso marca algunas pruebas con `@pytest.mark.real`:

```python
@pytest.mark.real
def test_agent_answers_a_canon_question_with_a_real_provider():
    try:
        provider = get_provider()
    except MissingKeyError:
        pytest.skip("Falta la clave del proveedor elegido")
    answer = run_agent("¿Qué criaturas de los Fiordos Grises son hostiles?", provider=provider)
    assert "lindworm" in answer.lower()
```

Tres detalles:

- **No se ejecutan por defecto.** El proyecto está configurado para que `uv run pytest` las salte. Las
  ejecutas a propósito con `uv run pytest -m real`.
- **Se omiten sin clave.** `pytest.skip` marca la prueba como omitida, no como fallida, si no tienes
  clave del proveedor elegido.
- **No exigen un texto exacto.** Comprueban un dato que tiene que estar en cualquier respuesta correcta:
  si la respuesta no menciona al lindworm, algo ha ido mal. Una comprobación así es más débil que un
  `==`, y aun así puede fallar por mala suerte, un día que el modelo responda raro. Es el precio de
  probar algo no determinista.

Ejecútalas cuando cambies de proveedor o de modelo, o cuando cambies un *prompt* o una herramienta. Cómo
evaluar en serio la calidad de un sistema con LLM, con muchos casos y métricas, es la Parte VI, Módulo
4, [Evaluación de sistemas de IA](../../06-construir-aplicaciones/04-evaluacion-de-sistemas-de-ia/README.md).

## Ejemplos

### En el proyecto conductor

Todos los programas del módulo tienen sus pruebas en la misma carpeta: `read_canon.py` y
`test_read_canon.py`, por ejemplo. Una de ellas comprueba que se leen las 22 fichas y que la plantilla
no cuenta como criatura. Si mañana alguien añade una criatura al canon, esa prueba falla y avisa de
que hay que actualizar el número; si alguien cambia `read_canon` y deja de saltar la plantilla, también.

### En el mundo real

Un equipo mantiene un asistente que clasifica incidencias con un LLM. Sus pruebas con un proveedor
falso comprueban que el programa interpreta bien el JSON del modelo, que reintenta los errores 503 y
que una incidencia sin texto no llega a la API. Se ejecutan en cada cambio, en segundos. Una vez a la
semana, y antes de cambiar de modelo, ejecutan además las pruebas reales con cincuenta incidencias
reales cuya categoría conocen.

### Contraejemplo o caso límite

Una prueba que hace `assert run_agent("...", provider=fake) == "El lindworm."` con un `FakeProvider`
que responde "El lindworm." no prueba nada: comprueba que el proveedor falso devuelve lo que le dijiste
que devolviera. Las pruebas con el proveedor falso tienen que comprobar lo que hace tu código con la
respuesta: qué envía, qué herramienta ejecuta, cuándo para.

## Pruébalo

Desde `codigo/`, ejecuta todas las pruebas del curso con `uv run pytest`. Después, si tienes clave,
ejecuta las reales con `uv run pytest -m real -rs`: la opción `-rs` muestra el motivo de cada prueba
omitida. Por último, rompe algo a propósito: cambia el 0,3 de `challenge.py` por 0,4, vuelve a ejecutar
las pruebas de esa lección y lee el fallo. Deshaz el cambio al terminar.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Escribe pruebas para toda función con lógica propia: cálculos, lectura de datos, decisiones.
- Usa el proveedor falso para probar todo lo que hace tu programa alrededor del LLM.
- Ejecuta las pruebas reales al cambiar de proveedor, modelo, *prompt* o herramientas.

**Cuándo no:**

- No compares el texto exacto de un modelo real: comprueba datos que cualquier respuesta correcta
  debe contener.
- No ejecutes las pruebas reales en cada cambio pequeño: cuestan dinero y son lentas.
- No escribas pruebas que solo comprueban lo que tú mismo has puesto en el guion del proveedor falso.

## Resumen

- pytest ejecuta las funciones `test_` de los ficheros `test_`; cada una comprueba algo con `assert`.
- El proveedor falso devuelve respuestas guionizadas y guarda lo que recibe: así se prueba tu código
  sin clave ni coste.
- Las pruebas `real` llaman al proveedor de verdad, se ejecutan aparte con `-m real` y se omiten sin
  clave.
- Con un LLM real, se comprueban datos que deben aparecer, nunca un texto exacto.

## Siguiente lección

[NumPy: cálculos con arrays](19-numpy-calculos-con-arrays.md)
