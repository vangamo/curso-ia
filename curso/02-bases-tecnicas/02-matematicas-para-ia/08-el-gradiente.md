---
id: 02-02-08
titulo: "El gradiente"
parte: 02
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-02-07]
volatilidad: estable
revisado: 2026-12
---

# El gradiente

## Qué vas a aprender

- Qué es el gradiente de una función de varias variables y cómo se calcula.
- Por qué el gradiente apunta en la dirección en la que la función sube más deprisa.
- Cómo usar el gradiente para saber qué pesos cambiar, y cuánto, para que un modelo se equivoque menos.

## La idea clave

Cuando una función depende de varios números, cada uno tiene su propia derivada: cuánto cambia la
función si mueves solo ese número. El **gradiente** es el vector que reúne todas esas derivadas. Como
flecha, apunta hacia donde la función **sube más deprisa**, así que la dirección contraria es la
bajada más rápida. Un modelo con millones de pesos aprende siguiendo, una y otra vez, la flecha
contraria al gradiente de su error.

## Explicación

### Una fórmula con dos pesos

En la lección anterior, la fórmula del nivel tenía un solo peso, 0,3, para todos los atributos. Ahora
dale dos: uno para los atributos físicos, la fuerza y la resistencia, y otro para los demás, la
agilidad, la astucia y la magia. Con los dos pesos a 0,3 da lo mismo que antes. Pero quizá los
atributos físicos deberían contar más.

El error vuelve a ser la media de las diferencias al cuadrado entre el nivel calculado y el de la
ficha, pero ahora depende de **dos** números. Su gráfica ya no es una curva, sino una superficie: un
paisaje con un valle, en el que cada punto del suelo es una pareja de pesos y la altura es el error.

### Derivadas parciales

En la lección anterior medías la pendiente dando un paso pequeño. Con dos pesos, puedes dar el paso en
la dirección de cada uno por separado, dejando el otro quieto. Cada una de esas pendientes es una
**derivada parcial**: cuánto cambia el error si mueves solo ese peso.

Desde el punto (0,3, 0,3):

- Si subes un poco el peso de los atributos físicos, el error baja a un ritmo de 61,7.
- Si subes un poco el peso de los demás, baja a un ritmo de 55,7.

Las dos pendientes son negativas: subir cualquiera de los dos pesos reduce el error, y el físico lo
reduce un poco más.

### El gradiente es un vector

El **gradiente** reúne las derivadas parciales en un vector:

$$
\nabla f = \left[ \frac{\partial f}{\partial w_1},\ \frac{\partial f}{\partial w_2},\ \dots,\ \frac{\partial f}{\partial w_n} \right]
$$

Se lee así: $\nabla f$, "nabla de f", es el gradiente de la función $f$. Cada componente,
$\frac{\partial f}{\partial w_1}$, es la derivada parcial de $f$ respecto al peso $w_1$: cuánto cambia
$f$ al mover solo $w_1$. La $\partial$, una d redondeada, indica que es una derivada parcial. Hay una
componente por cada peso, así que el gradiente tiene la misma dimensión que el vector de pesos.

En el punto (0,3, 0,3), el gradiente del error es `[-61,7, -55,7]`.

### Hacia dónde apunta

El gradiente, visto como flecha, tiene una propiedad que lo hace útil: apunta en la dirección en la que
la función **sube más deprisa**. Y la flecha contraria, el gradiente cambiado de signo, apunta a la
**bajada más rápida**. Si el error es un paisaje y estás en una ladera con niebla, sin ver el fondo del
valle, el gradiente es lo que notas bajo los pies: hacia dónde es más empinado.

![Un paisaje visto desde arriba, como un mapa con curvas de nivel: anillos ovalados alrededor del fondo de un valle, marcado con una cruz como "error mínimo". El eje horizontal es el peso de los atributos físicos y el vertical, el peso de los demás. En un punto de la ladera, (0,3, 0,3), salen dos flechas: una corta en gris, el gradiente, que apunta hacia fuera del valle, cuesta arriba, y otra en violeta, el gradiente cambiado de signo, que apunta hacia dentro, cuesta abajo. Una línea de puntos baja desde ese punto hasta el fondo en pasos cada vez más cortos.](img/08-gradiente.svg)

En el ejemplo, el gradiente cambiado de signo es `[61,7, 55,7]`: sube los dos pesos, el físico algo
más. Cada componente dice cuánto contribuye su peso al error en ese punto, y por tanto cuánto conviene
corregirlo.

### En Python

Se calcula igual que la derivada numérica, una variable cada vez. El programa de la próxima lección,
[`gradient_descent.py`](../../../codigo/02-bases-tecnicas/02-matematicas-para-ia/09-descenso-de-gradiente-aprender-bajando-la-pendiente/gradient_descent.py),
lo define así:

```python
def numeric_gradient(f: Callable[[np.ndarray], float], point: np.ndarray, h: float = 1e-3) -> np.ndarray:
    """El gradiente: la derivada respecto a cada variable, moviendo una y dejando quietas las demás."""
    gradient = np.zeros(len(point))
    for i in range(len(point)):
        step = np.zeros(len(point))
        step[i] = h
        gradient[i] = (f(point + step) - f(point)) / h
    return gradient
```

`step` es un vector de ceros con $h$ solo en la posición $i$: sumarlo al punto mueve solo un peso. Con
el error de la fórmula de dos pesos:

```python
physical = matrix[:, [0, 3]].sum(axis=1)     # fuerza + resistencia de cada criatura
other = matrix[:, [1, 2, 4]].sum(axis=1)     # agilidad + astucia + magia


def error(weights):
    return ((weights[0] * physical + weights[1] * other - levels) ** 2).mean()
```

```text
>>> numeric_gradient(error, np.array([0.3, 0.3]))
array([-61.66777273, -55.735     ])
```

`matrix[:, [0, 3]]` selecciona las columnas 0 y 3, la fuerza y la resistencia, de todas las filas. El
resultado coincide con las dos derivadas parciales de arriba.

## Ejemplos

### En el proyecto conductor

Si sigues la flecha cuesta abajo, pasito a pasito, llegas al fondo del valle: con los datos del canon,
el peso de los atributos físicos acaba en 0,52 y el de los demás en 0,24. Los atributos físicos cuentan
más del doble. Tiene sentido: en la lección 12 verás que la fuerza y la resistencia son los atributos
que más se relacionan con el nivel de desafío de las fichas. Dar esos pasos de forma ordenada es el
**[descenso de gradiente](../../glosario.md#d)**, el tema de la próxima lección.

### En el mundo real

Un LLM tiene miles de millones de pesos, y su gradiente es un vector con miles de millones de
componentes, una por peso. Durante el entrenamiento, para cada lote de textos, se
calcula ese gradiente y se mueven todos los pesos a la vez un poco en la dirección contraria. Calcularlo
con pasos pequeños, un peso cada vez, sería imposible. Las bibliotecas de *deep learning* usan un método
llamado ***backpropagation***, retropropagación, que calcula el gradiente exacto de todos los pesos con
un coste parecido al de usar el modelo una vez. Lo verás en la
[Parte IV, Módulo 5](../../04-fundamentos-ml/05-deep-learning/README.md).

### Contraejemplo o caso límite

El gradiente dice hacia dónde baja la función **aquí**, no dónde está el fondo. Es información local,
como la pendiente bajo tus pies en la niebla. En un paisaje con varios valles, seguir la bajada más
rápida te lleva al fondo del valle más cercano, que puede no ser el más profundo. La función de error
de la fórmula del nivel es un único valle, así que no tiene este problema. Las de las redes neuronales
tienen muchos, y aun así el método funciona bien en la práctica.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Piensa en el gradiente cuando una función depende de muchos números y quieres saber cuáles cambiar
  para mejorarla, y cuánto.
- Úsalo para leer la documentación del entrenamiento de modelos: casi todo gira en torno a él.

**Cuándo no:**

- No calcules el gradiente de un modelo real con pasos pequeños: es demasiado lento con muchos pesos.
  Las bibliotecas lo calculan de forma exacta.
- No confíes en que el gradiente te lleve al mejor resultado posible: solo garantiza bajar desde donde
  estás.

## Resumen

- Una derivada parcial mide cuánto cambia una función al mover solo una de sus variables.
- El gradiente es el vector de todas las derivadas parciales, una por peso.
- Apunta en la dirección de máxima subida; el gradiente cambiado de signo, en la de máxima bajada.
- Cada componente dice cuánto conviene corregir su peso.
- Las bibliotecas de IA calculan el gradiente exacto con retropropagación.

## Siguiente lección

[Descenso de gradiente: aprender bajando la pendiente](09-descenso-de-gradiente-aprender-bajando-la-pendiente.md)
