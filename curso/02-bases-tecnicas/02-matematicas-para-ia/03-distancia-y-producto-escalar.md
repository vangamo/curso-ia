---
id: 02-02-03
titulo: "Distancia y producto escalar"
parte: 02
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-02-02]
volatilidad: estable
revisado: 2026-12
---

# Distancia y producto escalar

## Qué vas a aprender

- Cómo se mide la longitud de un vector y la distancia entre dos vectores.
- Qué es el producto escalar y qué mide.
- Por qué la fórmula del nivel de desafío de las fichas es, en realidad, un producto escalar.

## La idea clave

Para saber si dos criaturas se parecen, hay dos preguntas posibles. **¿Están cerca?** La distancia
mide cuánto hay que andar de la punta de una flecha a la de la otra. **¿Apuntan hacia el mismo
sitio?** El producto escalar multiplica los vectores componente a componente y suma: sale grande
cuando los dos son altos en los mismos atributos. Las dos medidas se usan en la IA, y cada una se
equivoca en casos distintos.

## Explicación

### La longitud de un vector

En la lección anterior viste que la flecha de la hidra, con solo fuerza y agilidad, `[9, 4]`, mide unas
9,8 unidades. Sale del teorema de Pitágoras: la flecha es la hipotenusa de un triángulo rectángulo
cuyos catetos miden 9 y 4. Con más dimensiones, la idea es la misma: se elevan al cuadrado todas las
componentes, se suman y se hace la raíz cuadrada.

$$
\|\mathbf{a}\| = \sqrt{a_1^2 + a_2^2 + \dots + a_n^2}
$$

Las dos barras a cada lado, $\|\mathbf{a}\|$, se leen "la longitud de $\mathbf{a}$", o su **norma**.
Para la hidra entera, `[9, 4, 3, 10, 5]`, es $\sqrt{81 + 16 + 9 + 100 + 25} = \sqrt{231} \approx 15{,}2$.

### La distancia entre dos vectores

La **distancia euclídea** entre dos criaturas es la longitud de la flecha que va de una a otra, es
decir, la longitud de su resta:

$$
d(\mathbf{a}, \mathbf{b}) = \|\mathbf{a} - \mathbf{b}\| = \sqrt{(a_1 - b_1)^2 + \dots + (a_n - b_n)^2}
$$

Se lee: resta las dos criaturas atributo a atributo, eleva cada diferencia al cuadrado para que no
importe el signo, súmalas y haz la raíz. Cuanto más pequeña, más se parecen. Si es 0, son idénticas.

La hidra y el [cuélebre](../../../proyectos/el-bestiario/criaturas/cuelebre.md) (`[9, 5, 5, 9, 5]`) se
diferencian en `[0, -1, -2, 1, 0]`, así que su distancia es $\sqrt{0 + 1 + 4 + 1 + 0} = \sqrt{6}
\approx 2{,}45$. La hidra y el [trasgu](../../../proyectos/el-bestiario/criaturas/trasgu.md)
(`[2, 8, 6, 3, 5]`) están a 11,09: mucho más lejos, como cabía esperar de un espíritu pequeño y ágil
frente a una serpiente enorme.

### El producto escalar

El **[producto escalar](../../glosario.md#p)** de dos vectores multiplica sus componentes posición a
posición y suma los resultados:

$$
\mathbf{a} \cdot \mathbf{b} = a_1 b_1 + a_2 b_2 + \dots + a_n b_n
$$

El punto entre los dos vectores es el símbolo del producto escalar. El resultado no es un vector, sino
un solo número.

La intuición: cada término $a_i b_i$ es grande cuando **las dos** criaturas son altas en el atributo
$i$. La suma es grande cuando coinciden en sus puntos fuertes, es decir, cuando sus flechas **apuntan
en direcciones parecidas**. Si una es fuerte y la otra ágil, los atributos altos de una se multiplican
por los bajos de la otra, y el resultado es menor.

Para la hidra y el cuélebre, $9 \cdot 9 + 4 \cdot 5 + 3 \cdot 5 + 10 \cdot 9 + 5 \cdot 5 = 231$. Para
la hidra y el trasgu, $18 + 32 + 18 + 30 + 25 = 123$. La hidra se parece más al cuélebre.

### La fórmula del nivel es un producto escalar

El producto escalar también sirve para **ponderar**: multiplicar cada dato por un peso y sumar. La
parte principal de la fórmula del nivel de desafío, la suma de los atributos por 0,3, es el producto
escalar de la criatura con un vector de pesos:

$$
\text{nivel base} = [9, 4, 3, 10, 5] \cdot [0{,}3,\ 0{,}3,\ 0{,}3,\ 0{,}3,\ 0{,}3] = 9{,}3
$$

Si el diseño del juego quisiera que la fuerza contara el doble, bastaría con cambiar el primer peso a
0,6. Así es como funciona una neurona de una [red neuronal](../../glosario.md#r): un producto escalar
entre los datos de entrada y sus pesos. Un modelo grande hace miles de millones de productos escalares.

### En NumPy

```python
import numpy as np

hydra = np.array([9, 4, 3, 10, 5])
cuelebre = np.array([9, 5, 5, 9, 5])
trasgu = np.array([2, 8, 6, 3, 5])
```

```text
>>> np.linalg.norm(hydra)
np.float64(15.198684153570664)
>>> np.linalg.norm(hydra - cuelebre)
np.float64(2.449489742783178)
>>> hydra @ cuelebre
np.int64(231)
>>> hydra @ trasgu
np.int64(123)
>>> hydra @ np.full(5, 0.3)
np.float64(9.299999999999999)
```

`np.linalg.norm` calcula la longitud, y la distancia es la longitud de la resta. El operador `@` hace el
producto escalar; `np.dot(hydra, cuelebre)` da lo mismo. `np.full(5, 0.3)` crea un vector de cinco
componentes que valen 0,3. El último resultado no es exactamente 9,3 por cómo guarda el ordenador los
decimales, como viste en la lección
[Valores, tipos y variables](../01-python-para-ia/03-valores-tipos-y-variables.md).

## Ejemplos

### En el proyecto conductor

El programa
[`similarity.py`](../../../codigo/02-bases-tecnicas/02-matematicas-para-ia/04-similitud-del-coseno/similarity.py),
que completarás en la próxima lección, compara la hidra con el cuélebre y con el trasgu. Ejecutado
desde `codigo/`, empieza así:

```text
hidra y cuelebre: distancia 2.45, producto escalar 231, coseno 0.987
hidra y trasgu: distancia 11.09, producto escalar 123, coseno 0.689
```

Las dos medidas coinciden: el cuélebre se parece mucho más a la hidra que el trasgu. El coseno, la
tercera medida, lo verás en la próxima lección.

### En el mundo real

Un sistema de puntuación de crédito calcula el riesgo de un préstamo como un producto escalar: los datos
de quien lo pide (ingresos, deudas, años en el trabajo) multiplicados por unos pesos y sumados. Un peso
negativo hace que un dato reste: más deudas, menos puntuación. Los pesos se aprenden de préstamos
anteriores, con el método que verás en la lección 09.

### Contraejemplo o caso límite

La distancia y el producto escalar dependen del tamaño, no solo del perfil. Imagina un trasgu el doble
de poderoso, `[4, 16, 12, 6, 10]`. Tiene exactamente el mismo perfil que el trasgu: ágil, astuto y poco
fuerte. Sin embargo, su distancia al trasgu es 11,75, **mayor** que la distancia entre la hidra y el
trasgu, que no se parecen en nada. Y el producto escalar crece solo por hacer los vectores más largos.
Si lo que te interesa es el perfil, necesitas una medida que no dependa del tamaño: la similitud del
coseno, en la próxima lección.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa la distancia cuando el tamaño importa: dos criaturas con atributos parecidos en valor absoluto.
- Usa el producto escalar para ponderar datos con pesos, como en la fórmula del nivel.

**Cuándo no:**

- No uses la distancia ni el producto escalar para comparar perfiles cuando los tamaños son muy
  distintos: usa la similitud del coseno.
- No compares distancias entre vectores cuyos atributos tienen escalas distintas sin escalarlos antes:
  lo verás en la lección 06.

## Resumen

- La longitud de un vector es la raíz de la suma de los cuadrados de sus componentes.
- La distancia euclídea es la longitud de la resta: pequeña si se parecen, 0 si son iguales.
- El producto escalar multiplica posición a posición y suma; es grande cuando los dos vectores son altos
  en los mismos atributos.
- Ponderar con pesos es un producto escalar: la fórmula del nivel y cada neurona de una red lo son.
- En NumPy: `np.linalg.norm` para la longitud y `@` para el producto escalar.

## Siguiente lección

[Similitud del coseno](04-similitud-del-coseno.md)
