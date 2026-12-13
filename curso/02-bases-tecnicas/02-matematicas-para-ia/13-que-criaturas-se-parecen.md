---
id: 02-02-13
titulo: "Qué criaturas se parecen"
parte: 02
modulo: 02
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [02-02-04, 02-02-05, 02-02-06]
volatilidad: estable
revisado: 2026-12
---

# Qué criaturas se parecen

## Qué vas a aprender

- Cómo encontrar los elementos más parecidos de una colección representándolos como vectores.
- Cómo encadenar en un programa lo que has visto en el módulo: vectores, escalado, matrices y similitud
  del coseno.
- Cómo comprobar si el parecido que encuentran los números coincide con lo que sabes de los datos.

## La idea clave

Para saber qué criaturas se parecen, conviertes cada una en un vector con sus atributos, estandarizas
las columnas para que todas cuenten igual y calculas la similitud del coseno entre todas a la vez, con
una multiplicación de matrices. El resultado es una lista de parecidos según los **atributos**. Después
la contrastas con la **tradición**: el parecido numérico solo mide lo que pusiste en el vector.

## Explicación

### El plan

El programa
[`similar_creatures.py`](../../../codigo/02-bases-tecnicas/02-matematicas-para-ia/13-que-criaturas-se-parecen/similar_creatures.py)
hace cinco pasos, uno por cada lección del módulo que usa:

1. **Vectores.** Lee las fichas y construye la matriz de 22 × 5 con los atributos de juego, como en la
   lección [Matrices: muchas criaturas a la vez](05-matrices-muchas-criaturas-a-la-vez.md).
2. **Escalado.** Estandariza cada columna, como en
   [Escalar los datos antes de comparar](06-escalar-los-datos-antes-de-comparar.md). Sin este paso,
   todos los cosenos saldrían altos y casi iguales.
3. **Similitud.** Calcula la similitud del coseno de cada criatura con todas las demás.
4. **Vecinos.** Para cada criatura, ordena las demás de más a menos parecida y se queda con las tres
   primeras.
5. **Contraste.** Comprueba si la más parecida comparte con ella el tipo, la región o el comportamiento
   de la tradición.

### Todas las similitudes de una vez

El paso 3 es una sola función:

```python
def cosine_matrix(matrix: np.ndarray) -> np.ndarray:
    """La similitud del coseno entre todas las filas, en una matriz cuadrada."""
    unit = matrix / np.linalg.norm(matrix, axis=1, keepdims=True)
    return unit @ unit.T
```

La primera línea divide cada fila por su longitud, de modo que todas las flechas miden 1. `axis=1`
calcula una longitud por fila, y `keepdims=True` la deja como una columna de 22 × 1, para que el
*broadcasting* divida cada fila por la suya. Con todas las longitudes a 1, la fórmula del coseno se
reduce al producto escalar, y `unit @ unit.T` hace los 484 productos escalares de golpe: el número de la
fila $i$ y la columna $j$ es la similitud entre las criaturas $i$ y $j$.

### Los vecinos

```python
def most_similar(ids: list[str], similarities: np.ndarray, creature: str, k: int = 3) -> list[tuple[str, float]]:
    """Las k criaturas más parecidas a una, de más a menos, sin contarse a sí misma."""
    row = similarities[ids.index(creature)]
    order = [i for i in np.argsort(row)[::-1] if ids[i] != creature]
    return [(ids[i], float(row[i])) for i in order[:k]]
```

`np.argsort` devuelve las posiciones que ordenarían la fila de menor a mayor, y `[::-1]` le da la
vuelta. La comprensión de listas quita a la propia criatura, que siempre tiene similitud 1 consigo
misma.

## Ejemplos

### En el proyecto conductor

Ejecutado desde `codigo/` con tres criaturas:

```text
hidra       -> troles (0.89), ojancanu (0.88), lindworm (0.85)   | con troles: nada en común
cuelebre    -> draugr (0.94), zmey (0.84), lindworm (0.84)   | con draugr: comportamiento
trasgu      -> harpias (0.85), rusalkas (0.77), puca (0.76)   | con harpias: nada en común

La más parecida comparte tipo, región o comportamiento en 1 de 3 casos
```

Los parecidos tienen sentido como perfiles de juego: la hidra se parece a otras criaturas fuertes,
resistentes y poco astutas, y el trasgu, a criaturas ágiles y débiles. Pero la tradición cuenta otra
historia: la hidra, una serpiente de las Islas Áureas, se parece más a los troles, gigantes de los
Fiordos Grises. Con las 22 criaturas, la más parecida comparte algo de la tradición en 10 casos, y
**nunca** la región.

### En el mundo real

Una tienda en línea muestra "productos similares" con este mismo método: cada producto es un vector,
con su precio, sus valoraciones y sus características, o un *embedding* de su descripción, y la tienda
busca los vectores más cercanos por el coseno. Con millones de productos no calcula la matriz completa,
sino que usa índices especiales que encuentran los vecinos sin compararlos todos. Lo verás en la
[Parte IV, Módulo 9](../../04-fundamentos-ml/09-embeddings/README.md).

### Contraejemplo o caso límite

El par más parecido del canon es el del
[cuélebre](../../../proyectos/el-bestiario/criaturas/cuelebre.md) y el
[draugr](../../../proyectos/el-bestiario/criaturas/draugr.md), con 0,94. En la tradición no tienen nada
que ver: el cuélebre es una gran serpiente alada del folclore del norte de la península ibérica que
guarda tesoros en cuevas, y el draugr, un muerto de las sagas nórdicas que no descansa y guarda su
túmulo. Se parecen porque las fichas les dan casi los mismos
atributos: fuerza 9, resistencia 9 y poca agilidad. La similitud no ha fallado: ha medido exactamente
lo que le diste, y los atributos de juego no dicen nada del origen de una criatura.

## Pruébalo

Tardarás entre 45 y 60 minutos. Funciona sin clave ni conexión: no usa ningún LLM.

**1. Lee el programa.** Abre `similar_creatures.py` y lee `standardize`, `cosine_matrix`,
`most_similar` y `shared_tradition`. Relaciona cada una con su lección del módulo.

**2. Ejecuta las pruebas.** Desde `codigo/`:

```bash
uv run pytest 02-bases-tecnicas/02-matematicas-para-ia/13-que-criaturas-se-parecen
```

Deben pasar tres pruebas. Una comprueba que el cuélebre y el draugr son, cada uno, el más parecido del
otro.

**3. Ejecútalo con todo el canon.**

```bash
uv run python 02-bases-tecnicas/02-matematicas-para-ia/13-que-criaturas-se-parecen/similar_creatures.py
```

Busca en la salida dos criaturas que te sorprendan como pareja y abre sus fichas para entender por qué
se parecen sus atributos. Puedes pasar identificadores al final de la orden para ver solo algunas, como
en el ejemplo de arriba.

**4. Quita el escalado.** En la última parte del programa, cambia
`cosine_matrix(standardize(matrix))` por `cosine_matrix(matrix)` y vuelve a ejecutarlo. Fíjate en los
valores: ¿cuántos bajan de 0,9? Compara los vecinos de la hidra con los de antes. Deshaz el cambio al
terminar.

**5. Añade el tamaño.** El tamaño es un dato de la tradición que se puede convertir en número, con la
misma escala de la plantilla de las fichas: diminuto -2, pequeño -1, mediano 0, grande 1 y enorme 2.
Añade esa columna a la matriz antes de estandarizar, con `np.column_stack`, y vuelve a ejecutarlo.
Al probar la práctica, con el tamaño el cuélebre pasaba a parecerse más al zmey, otro dragón, que al
draugr.

**6. La pregunta final.** Escribe tu respuesta, en tres o cuatro frases: ¿qué datos habría que añadir
al vector para que el parecido numérico se acercara al parecido de la tradición? Piensa en qué datos
de las fichas se pueden convertir en números, como los rasgos o el comportamiento, y en qué datos no
caben en un número.

> **En tu empresa, esto es...**
> Buscar clientes con hábitos de compra parecidos, incidencias parecidas a una nueva o documentos
> parecidos a uno dado. El método es el mismo: un vector por elemento, columnas escaladas y similitud
> del coseno. Y el mismo riesgo: el parecido solo refleja las columnas que elegiste.

> **Si trabajas con tu propio mundo...**
> Esta práctica usa criaturas y datos concretos del canon. Tendrás que adaptarla a tu versión.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa este método cuando quieras encontrar elementos parecidos y puedas describir cada uno con números
  comparables.
- Contrasta siempre el resultado con lo que sabes de los datos, con unos cuantos casos revisados a mano.

**Cuándo no:**

- No esperes que el parecido refleje datos que no están en el vector, como el origen o la historia.
- Con millones de elementos, no calcules la matriz completa: usa índices de vecinos, que verás con los
  *embeddings*.

## Resumen

- Encontrar parecidos es representar como vectores, escalar, calcular la similitud y ordenar.
- Con las filas a longitud 1, una multiplicación de matrices da todas las similitudes del coseno.
- El cuélebre y el draugr son la pareja más parecida por atributos, y no tienen relación en la tradición.
- El parecido numérico mide solo lo que pones en el vector: elige las columnas según la pregunta.

## Siguiente lección

[Repaso: Matemáticas para IA](14-repaso.md)
