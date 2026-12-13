---
id: 02-04-10
titulo: "Reproducibilidad: versiones, semillas y determinismo"
parte: 02
modulo: 04
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-04-05, 02-02-11]
volatilidad: estable
revisado: 2026-12
---

# Reproducibilidad: versiones, semillas y determinismo

## Qué vas a aprender

- Qué hay que fijar para que un resultado se pueda repetir: las dependencias, la imagen y el modelo.
- Cómo funcionan las semillas de los números aleatorios en Python y en NumPy.
- Por qué un LLM no responde siempre igual aunque fijes todo lo que está en tu mano.

## La idea clave

Un resultado es **reproducible** si otra persona, o tú dentro de un año, obtiene el mismo resultado con
el mismo código. Para eso hay que fijar todo lo que puede cambiar: las **versiones** de las dependencias
y de la imagen, la **[semilla](../../glosario.md#s)** de los números aleatorios y la **versión del modelo**. Con eso, un
programa normal da siempre lo mismo. Un LLM, no: su respuesta tiene azar que no controlas del todo, así
que lo reproducible es el procedimiento, no el texto exacto.

## Explicación

### Fijar versiones

Has visto tres formas de fijar versiones a lo largo de la parte:

- **Las dependencias de Python**, con `uv.lock`. Cada biblioteca queda en una versión exacta, también las
  dependencias de tus dependencias.
- **La versión de Python**, con `.python-version`.
- **La imagen base**, en el `FROM` del Dockerfile. Una etiqueta como `python:3.15-slim` no es fija: la
  imagen que señala cambia cuando sale una versión nueva de Python 3.15 o de Debian. Para fijarla del
  todo se usa su ***digest***, una huella única del contenido de la imagen:

```dockerfile
FROM python:3.15-slim@sha256:<huella>
```

Con el *digest*, Docker descarga siempre exactamente la misma imagen. A cambio, no recibe las
actualizaciones de seguridad hasta que cambias la huella a mano. Muchos equipos fijan el *digest* y
usan una herramienta que les propone actualizarlo, como una *pull request*, cuando hay una versión nueva.
Lo verás en la lección [Buenas prácticas de Dockerfile](05-buenas-practicas-de-dockerfile.md).

### Semillas

Los números aleatorios de un ordenador son **pseudoaleatorios**: los calcula un generador a partir de un
número inicial, la **semilla**. Con la misma semilla, el generador produce siempre la misma secuencia. Sin
semilla, Python y NumPy toman una distinta en cada ejecución, a partir del reloj o del sistema.

El programa
[`random_encounters.py`](../../../codigo/02-bases-tecnicas/04-docker-y-entornos-reproducibles/10-reproducibilidad-versiones-semillas-y-determinismo/random_encounters.py)
sortea cuatro encuentros con criaturas del canon, con el módulo `random` de Python y con NumPy. Sin
semilla, dos ejecuciones dan resultados distintos:

```text
Semilla: None
random: bean-sidhe, basilisco, kappa, lamassu
NumPy:  anzu, nue, basilisco, hidra
Semilla: None
random: tsuchigumo, kappa, anzu, musussu
NumPy:  tsuchigumo, nue, harpias, trasgu
```

Con `--semilla 42`, las dos ejecuciones dan exactamente lo mismo:

```text
Semilla: 42
random: ojancanu, anzu, harpias, draugr
NumPy:  basilisco, rusalkas, ojancanu, lamassu
```

La semilla se pasa al crear el generador: `random.Random(seed)` en Python y
`np.random.default_rng(seed)` en NumPy, como ya hiciste en la lección
[De puntuaciones a probabilidades: softmax](../02-matematicas-para-ia/11-de-puntuaciones-a-probabilidades-softmax.md).
Fíjate en que los dos generadores dan resultados distintos con la misma semilla: cada uno tiene su
algoritmo. Y una semilla solo garantiza el mismo resultado con la misma versión de la biblioteca: si una
versión nueva cambia el algoritmo, cambia la secuencia. Por eso semillas y versiones fijas van juntas.

Cuando entrenes modelos, en la Parte IV, verás que hay más fuentes de azar: el orden de los datos, los
pesos iniciales y algunas operaciones de la GPU, que pueden dar resultados ligeramente distintos aunque
todas las semillas estén fijadas.

### Un LLM no es determinista

Un LLM genera cada [*token*](../../glosario.md#t) eligiendo una muestra de una distribución de
probabilidad, como viste en la lección de softmax y, desde el uso, en
[Predecir la siguiente palabra](../../01-usar-la-ia/01-que-es-la-ia-hoy/04-predecir-la-siguiente-palabra.md). Si preguntas tres veces lo mismo a Mistral AI desde `ask()`:

```text
1 El cuélebre es una serpiente alada y venenosa de la mitología asturiana.
2 El cuélebre es una serpiente alada gigante de la mitología asturiana, temida por su fuerza y aliento venenoso.
3 El cuélebre es una serpiente alada y venenosa de la mitología asturiana.
```

Dos respuestas coinciden y una no. Con una pregunta más cerrada, como inventar un solo nombre, las tres
pueden salir iguales; con una más abierta, todas distintas. Hay parámetros que reducen la variación, y
los verás en la Parte V, Módulo 2:
[Comportamiento y decodificación](../../05-ia-generativa/02-comportamiento-y-decodificacion/README.md).
La **temperatura** a cero hace que el modelo elija casi siempre el *token* más probable, y algunas API
aceptan una semilla. Pero ni así está garantizado: los proveedores ejecutan el modelo en muchas máquinas,
agrupan peticiones de distintos usuarios y optimizan los cálculos, y pequeñas diferencias numéricas
pueden cambiar un *token*, y a partir de ahí, el resto de la respuesta. Las API que aceptan semilla la
describen como "lo mejor posible", no como una garantía.

### Fijar la versión del modelo

Hay otra fuente de cambio que no depende del azar: **el modelo mismo**. Los nombres como
`mistral-small-latest` apuntan al último modelo de la familia, y el proveedor los actualiza. El programa
que hoy funciona puede responder distinto el mes que viene sin que cambies nada. Para evitarlo:

- **Usa el nombre con versión** que da cada proveedor, con una fecha o un número, en lugar de un alias
  como `latest`. En el código del curso se cambia con la variable `LLM_MODEL`.
- **Anota qué modelo y qué versión** produjeron cada resultado que guardes.
- **En modelos locales**, la etiqueta de Ollama también puede cambiar de contenido: guarda el
  identificador del modelo descargado, que muestra `ollama list`.

Los proveedores retiran los modelos antiguos al cabo de un tiempo, así que fijar la versión no es para
siempre: te da tiempo para probar la nueva antes de cambiar.

## Ejemplos

### En el proyecto conductor

Las pruebas de los programas que usan un LLM, como el agente de la práctica
[Programa tu bucle agéntico](../01-python-para-ia/22-programa-tu-bucle-agentico.md), no comprueban el
texto del modelo, que cambia, sino el comportamiento del programa: que llama a la herramienta, que se
detiene, que interpreta bien la respuesta. Usan un proveedor falso que responde siempre lo mismo. Es la
forma de tener pruebas reproducibles sobre algo que no lo es.

### En el mundo real

Un equipo publica un informe que compara cinco modelos en una tarea de clasificación. Para que otros
puedan repetirlo, publica el código, `uv.lock`, el *digest* de la imagen de Docker, las semillas, el
nombre exacto con versión de cada modelo y la fecha de las llamadas. Aun así, avisa de que las
respuestas de los modelos en la nube pueden variar ligeramente, y repite cada prueba varias veces para
dar la media y la dispersión, en lugar de un solo resultado.

### Contraejemplo o caso límite

Fijar la semilla puede esconder un problema. Si un programa con azar solo funciona bien con la semilla
42, el resultado no es reproducible: es casualidad. Para saber si un resultado es sólido, ejecútalo con
varias semillas y comprueba que se mantiene. La semilla fija sirve para repetir un resultado concreto,
no para demostrar que es bueno.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Fija semilla, versiones y modelo cuando un resultado tenga que poder repetirse: pruebas, informes,
  experimentos y entrenamientos.
- Usa nombres de modelo con versión en cualquier programa que vaya a usar otra persona.

**Cuándo no:**

- No escribas pruebas que comparen el texto exacto de un LLM: fallarán al azar.
- No fijes la semilla en un programa que debe dar resultados distintos cada vez, como un sorteo real.

## Resumen

- Reproducible es obtener el mismo resultado con el mismo código, en otro equipo o más adelante.
- Se fijan las dependencias con `uv.lock`, Python con `.python-version` y la imagen con su *digest*.
- Con la misma semilla y la misma versión de la biblioteca, un generador da la misma secuencia.
- Un LLM no es determinista aunque fijes temperatura y semilla: compruebas el comportamiento, no el
  texto.
- Fija la versión del modelo y anótala, porque los alias como `latest` cambian.

## Siguiente lección

[Tu entorno del curso con un LLM local](11-tu-entorno-del-curso-con-un-llm-local.md)
