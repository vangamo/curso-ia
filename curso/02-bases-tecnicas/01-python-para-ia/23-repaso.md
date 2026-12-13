---
id: 02-01-23
titulo: "Repaso: Python para IA"
parte: 02
modulo: 01
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [02-01-01, 02-01-02, 02-01-03, 02-01-04, 02-01-05, 02-01-06, 02-01-07, 02-01-08, 02-01-09, 02-01-10, 02-01-11, 02-01-12, 02-01-13, 02-01-14, 02-01-15, 02-01-16, 02-01-17, 02-01-18, 02-01-19, 02-01-20, 02-01-21, 02-01-22]
volatilidad: estable
revisado: 2026-12
---

# Repaso: Python para IA

## Qué vas a repasar

- [Qué es programar y por qué Python](01-que-es-programar-y-por-que-python.md): un programa es una
  lista de instrucciones sin ambigüedades, y Python domina en IA por sus bibliotecas.
- [Instalar Python y ejecutar tu primer programa](02-instalar-python-y-ejecutar-tu-primer-programa.md):
  uv instala Python y las bibliotecas; los programas se ejecutan con `uv run`.
- [Valores, tipos y variables](03-valores-tipos-y-variables.md): cada valor tiene un tipo que decide qué
  puedes hacer con él.
- [Tu primera llamada a un LLM](04-tu-primera-llamada-a-un-llm.md): la clave va en `.env`, y `ask()`
  pregunta al modelo.
- [Listas y diccionarios](05-listas-y-diccionarios.md): valores en orden y valores con nombre.
- [Condiciones y bucles](06-condiciones-y-bucles.md): decidir y repetir, siempre con un límite.
- [Funciones](07-funciones.md): código con nombre que recibe datos y devuelve un resultado.
- [Leer y escribir ficheros](08-leer-y-escribir-ficheros.md): rutas con `pathlib`, JSON y el
  *frontmatter* YAML de las fichas.
- [Errores y excepciones](09-errores-y-excepciones.md): leer trazas, capturar lo previsto y reintentar
  solo lo pasajero.
- [Módulos y paquetes](10-modulos-y-paquetes.md): `import`, la biblioteca estándar y
  `if __name__ == "__main__"`.
- [Entornos virtuales y dependencias](11-entornos-virtuales-y-dependencias.md): un entorno por proyecto
  y un bloqueo con las versiones exactas.
- [Gestionar dependencias con uv](12-gestionar-dependencias-con-uv.md): `uv add`, `uv lock`, `uv sync`
  y `uv run`.
- [Clases y objetos](13-clases-y-objetos.md): tus propios tipos, con atributos y métodos.
- [Cómo funciona una API de LLM](14-como-funciona-una-api-de-llm.md): mensajes con roles, *tokens* y
  una API sin memoria.
- [Las API de LLM de hoy](15-las-api-de-llm-de-hoy.md): varios proveedores, una capa común y una
  variable para elegir.
- [Una conversación desde Python](16-una-conversacion-desde-python.md): el historial como lista,
  recortado, y respuestas en JSON.
- [Herramientas: el modelo pide, tu código ejecuta](17-herramientas-el-modelo-pide-tu-codigo-ejecuta.md):
  describir, pedir, ejecutar y devolver.
- [Comprobar tu código con pruebas](18-comprobar-tu-codigo-con-pruebas.md): pytest, el proveedor falso
  y las pruebas `real`.
- [NumPy: cálculos con arrays](19-numpy-calculos-con-arrays.md): operar con todos los números a la vez.
- [pandas: tablas de datos](20-pandas-tablas-de-datos.md): filtrar, agrupar y resumir tablas.
- [Aprender Python con un asistente de IA](21-aprender-python-con-un-asistente-de-ia.md): pedir
  explicaciones, no soluciones.
- [Programa tu bucle agéntico](22-programa-tu-bucle-agentico.md): llamar, ejecutar herramientas y
  repetir, con un límite.

## La idea clave

Un programa de IA es, sobre todo, un programa normal: lee datos, los transforma, decide y repite. El
LLM es una pieza más, a la que se llama con mensajes y herramientas, y todo lo que rodea esa llamada,
desde el historial hasta las pruebas, lo escribes y lo controlas tú.

## Pruébalo

Responde a estas preguntas sin mirar las lecciones. Después comprueba tus respuestas en la sección
[Soluciones](#soluciones), al final de esta lección.

1. ¿Por qué tiene sentido combinar un programa y un LLM, en lugar de pedirle todo al LLM? Pon un
   ejemplo con las fichas del canon.
2. Ejecutas `python hello.py` en lugar de `uv run python hello.py` y aparece
   `ModuleNotFoundError: No module named 'yaml'`. ¿Qué ha pasado?
3. ¿Qué vale `"9" == 9`, y en qué situación de un programa con LLM puede darte un problema?
4. ¿Por qué la clave de API va en `codigo/.env` y no en el propio programa?
5. Tienes que guardar los datos de una criatura: nombre, región y nivel. ¿Lista o diccionario? ¿Por
   qué?
6. ¿Qué tiene de peligroso este bucle si dentro hay una llamada a un LLM, y cómo lo arreglarías?

   ```python
   answered = False
   while not answered:
       answer = ask(question)
   ```

7. Una función calcula el nivel de una criatura y lo muestra con `print`, pero `level = estimate(...)`
   guarda `None`. ¿Qué falta?
8. Un programa encuentra las fichas si lo ejecutas desde su carpeta, pero no desde `codigo/`. ¿Por qué,
   y cómo se evita?
9. ¿Cuáles de estos errores de una API merece la pena reintentar: 401, 429, 402, 503? ¿Por qué?
10. ¿Para qué sirve `if __name__ == "__main__":` al final de un programa que también tiene pruebas?
11. ¿Qué diferencia hay entre `pyproject.toml` y `uv.lock`? ¿Cuál editarías tú?
12. Un compañero instala una biblioteca en el proyecto del curso con `uv pip install`, y al día
    siguiente ha desaparecido. ¿Qué ha pasado y qué debería haber hecho?
13. ¿Qué ventaja tiene convertir las fichas en objetos `Creature` frente a usarlas como diccionarios?
    ¿Cuándo no compensa?
14. En una conversación de diez turnos, ¿por qué cada turno cuesta más que el anterior, aunque las
    preguntas sean igual de cortas?
15. Quieres probar la práctica con otro proveedor de la capa del curso. ¿Qué cambias en el código?
    ¿Qué tienes que comprobar después?
16. El modelo responde a tu petición de una ficha en JSON y `json.loads` no da error. ¿Ya puedes usar
    `card["fuerza"]` sin miedo? ¿Por qué?
17. Ordena los pasos de una ronda de herramienta: (a) tu código ejecuta la función; (b) el modelo
    devuelve una petición de uso; (c) envías la pregunta y la descripción de las herramientas; (d)
    añades el resultado al historial y vuelves a llamar.
18. ¿Por qué una prueba con el proveedor falso no puede comprobar si el modelo es bueno, y qué
    comprueba entonces?
19. ¿Qué devuelve `matrix.sum(axis=1)` si `matrix` tiene forma `(22, 5)`, una fila por criatura y una
    columna por atributo?
20. Escribe la línea de pandas que calcula el nivel de desafío medio por región de la tabla `table`.
21. ¿En qué situaciones tiene sentido pedir a un asistente la solución completa de un problema de
    programación, mientras aprendes?
22. ¿Qué pasaría si quitaras el límite `max_steps` del bucle agéntico? ¿Cómo lo comprueba su prueba?
23. ¿Cuál de estas es la mejor forma de evitar que un programa se detenga si una ficha no tiene el
    atributo `magia`?
    - a) Envolver todo el programa en `try: ... except Exception: pass`.
    - b) Usar `card["juego"].get("magia", 0)` si un 0 tiene sentido para el cálculo, o avisar de la
      ficha incompleta si no lo tiene.
    - c) Añadir a mano el atributo a la ficha cada vez que falle.

**Reto final.** Amplía tu bucle agéntico de la práctica con una herramienta `compare_creatures(a, b)`
que devuelva los atributos de juego de dos criaturas y la diferencia de cada uno. Escribe su prueba
con datos del canon y otra prueba con el proveedor falso en la que el modelo pida esa herramienta.
Después pregunta al agente: "¿Quién tiene más fuerza, la hidra o el zmey, y por cuánto?".

## Resumen

- Python te da las piezas: valores, estructuras, control de flujo, funciones, ficheros, errores,
  módulos y clases.
- Un proyecto reproducible necesita un entorno aislado y un bloqueo de dependencias; en el curso, uv.
- Una API de LLM recibe mensajes con roles y no recuerda nada: el historial lo gestiona tu programa.
- Con herramientas, el modelo pide y tu código ejecuta; repetido con un límite, es un agente.
- Las pruebas con un proveedor falso comprueban tu código gratis; las `real`, que el modelo responde
  bien.

## Siguiente lección

[Módulo 2. Matemáticas para IA](../02-matematicas-para-ia/README.md)

## Soluciones

**1.** Porque cada uno hace bien una cosa: el programa es exacto y repetible, y el LLM entiende el
lenguaje. Contar las criaturas hostiles del canon es trabajo del programa, que no se equivoca al contar
y sigue funcionando con 200 fichas; describir una criatura con estilo es trabajo del modelo. Lección 01.

**2.** Sin `uv run`, la terminal ha usado otro Python, el del sistema, que no tiene las bibliotecas del
proyecto. `uv run` ejecuta con el Python de `codigo/.venv`, donde está PyYAML. Lección 02.

**3.** Vale `False`: un texto y un número no son iguales aunque se lean igual. Es un problema cuando un
número llega como texto, por ejemplo en la respuesta de un LLM o en un fichero, y lo comparas o lo
sumas sin convertirlo con `int()` o `float()`. Lección 03.

**4.** Porque el código acaba compartido o publicado, y quien tiene la clave puede usar tu cuenta. En
`.env` se queda en tu equipo, y el proyecto está preparado para que nunca se suba a un repositorio.
Lección 04.

**5.** Un diccionario: cada dato tiene nombre (`"nombre"`, `"region"`, `"nivel"`) y no dependes de su
posición. Con una lista, añadir un campo en medio cambiaría el significado de las posiciones sin dar
ningún error. Lección 05.

**6.** No tiene límite ni cambia `answered`, así que no termina nunca, y cada vuelta es una llamada de
pago. Hay que poner un límite y actualizar la condición, por ejemplo con un `for attempt in range(3):`
que sale con `break` cuando hay respuesta. Lección 06.

**7.** Falta `return`. `print` muestra el valor, pero la función devuelve `None` si no tiene `return`.
Lección 07.

**8.** Usa una ruta relativa, que se cuenta desde la carpeta de la terminal, no desde la del programa.
Se evita construyendo la ruta a partir de `Path(__file__)`, la ubicación del propio programa.
Lección 08.

**9.** Solo el 429 (límite de peticiones) y el 503 (servicio saturado), que son pasajeros, y con espera
creciente. El 401 (clave no válida) y el 402 (sin saldo o límite de gasto) no se arreglan repitiendo:
hay que cambiar la clave o la facturación. Lección 09.

**10.** Para que el bloque solo se ejecute al lanzar el programa directamente. Cuando la prueba importa
el programa para usar sus funciones, `__name__` no vale `"__main__"` y el bloque no se ejecuta.
Lección 10.

**11.** `pyproject.toml` declara las dependencias directas con un margen de versiones; `uv.lock` fija la
versión exacta de todas, también de las transitivas. Tú editas `pyproject.toml`, normalmente con
`uv add`; `uv.lock` lo genera uv. Lecciones 11 y 12.

**12.** `uv pip install` instala la biblioteca, pero no la apunta en `pyproject.toml` ni en `uv.lock`.
La siguiente orden `uv sync`, o `uv run`, deja el entorno igual que el bloqueo y la quita. Tenía que
haber usado `uv add`. Lección 12.

**13.** El editor conoce los atributos y avisa de los errores al escribir, las operaciones viajan con
los datos (`creature.is_hostile()`) y el formato de las fichas solo aparece en una función. No compensa
para datos que solo pasan de largo, como un JSON que se reenvía sin tocar. Lección 13.

**14.** Porque la API no recuerda nada y cada turno reenvía el historial entero: el turno diez paga los
*tokens* de los nueve anteriores, preguntas y respuestas. Lección 14.

**15.** Nada en el código: solo `LLM_PROVIDER` en `.env`, y la clave de ese proveedor. Después hay que
comprobar que el programa sigue funcionando con ese modelo, por ejemplo con las pruebas `real`, porque
la capa iguala la forma de las llamadas, no la calidad de las respuestas. Lección 15.

**16.** No. Que sea JSON válido no garantiza que tenga la clave `fuerza`, ni que su valor sea un número
del rango pedido. Hay que comprobar la estructura y los valores antes de usarlos; la validación seria
llega en la Parte V. Lección 16.

**17.** c, b, a, d. El modelo nunca ejecuta nada: pide, y tu código ejecuta. Lección 17.

**18.** Porque las respuestas del proveedor falso las has escrito tú. Lo que comprueba es tu código: qué
envía al modelo, qué herramienta ejecuta con cada petición, si convierte bien el JSON y cuándo se
detiene. Lección 18.

**19.** Un *array* de 22 números: la suma de los cinco atributos de cada criatura. `axis=1` resume cada
fila recorriendo sus columnas. Lección 19.

**20.** `table.groupby("region")["nivel_desafio"].mean()`. Lección 20.

**21.** Cuando ya lo has intentado de verdad y llevas un rato atascado, cuando lo que necesitas no es lo
que estás aprendiendo, o cuando ya sabes hacerlo y solo quieres ahorrar tiempo. Y, si pides la
solución, después la vuelves a escribir tú y la revisas línea a línea. Lección 21.

**22.** Un modelo que no encuentra lo que busca podría pedir herramientas sin fin, y cada vuelta sería
más lenta y más cara, porque el historial crece. La prueba `test_agent_stops_at_the_step_limit` usa un
proveedor falso que siempre pide una herramienta y comprueba que el bucle se detiene en `max_steps`.
Lección 22.

**23.** La b. La a esconde todos los errores, también los que no esperas, y el programa sigue con datos
equivocados sin avisar. La c no escala y no evita el fallo en la próxima ficha incompleta. La b trata
el caso previsto en el punto exacto y obliga a decidir si el valor por defecto tiene sentido. Lecciones
05 y 09.

**Reto final.** No hay una única solución. Comprueba que la función devuelve un diccionario con los
atributos de las dos criaturas y sus diferencias, que devuelve un error si una no existe, que la
describes en `TOOLS` y la registras en `TOOL_FUNCTIONS`, y que `uv run pytest` pasa. Según el canon, la
[hidra](../../../proyectos/el-bestiario/criaturas/hidra.md) tiene fuerza 9 y el
[zmey](../../../proyectos/el-bestiario/criaturas/zmey.md), 10: el agente debe responder que el zmey
tiene un punto más.
