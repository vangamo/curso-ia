---
id: 02-02-09
titulo: "Descenso de gradiente: aprender bajando la pendiente"
parte: 02
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-02-08]
volatilidad: estable
revisado: 2026-12
---

# Descenso de gradiente: aprender bajando la pendiente

## Qué vas a aprender

- Qué es una función de pérdida y por qué aprender consiste en hacerla pequeña.
- Cómo funciona el descenso de gradiente, paso a paso, y qué papel tiene la tasa de aprendizaje.
- Qué pasa cuando la tasa de aprendizaje es demasiado pequeña o demasiado grande.

## La idea clave

Para que un modelo aprenda, se mide cuánto se equivoca con una **función de pérdida** y se repite una
regla sencilla: calcular el gradiente de la pérdida y mover los pesos un poco en la dirección
contraria. El tamaño de ese poco es la **tasa de aprendizaje**. Con una tasa adecuada, la pérdida baja
hasta el fondo del valle; con una demasiado pequeña, tarda muchísimo; con una demasiado grande, se pasa
de largo y se dispara.

## Explicación

### La función de pérdida

En las dos lecciones anteriores llamabas "error" a la media de las diferencias al cuadrado entre el
nivel calculado y el nivel de la ficha. En aprendizaje automático, la función que mide cuánto se
equivoca un modelo se llama **[función de pérdida](../../glosario.md#f)**. La que has usado es la más
común, el **error cuadrático medio**:

$$
L(w) = \frac{1}{n} \sum_{i=1}^{n} (w \cdot s_i - y_i)^2
$$

Se lee así: $L(w)$ es la pérdida con el peso $w$. $s_i$ es la suma de los atributos de la criatura
$i$, y $y_i$, su nivel en la ficha. $w \cdot s_i$ es el nivel que predice la fórmula. La $\Sigma$, la
letra griega *sigma* mayúscula, significa "suma para todas las criaturas, de la 1 a la $n$", y
$\frac{1}{n}$ convierte la suma en una media. Con las 22 fichas, $n = 22$.

Aprender, para un modelo, significa encontrar los pesos que hacen la pérdida lo más pequeña posible.

### La regla del descenso de gradiente

El **descenso de gradiente** encuentra el fondo del valle sin verlo, como quien
baja una montaña con niebla:

1. Empieza con un peso cualquiera, por ejemplo 0.
2. Calcula la derivada de la pérdida en ese peso.
3. Mueve el peso un poco en sentido contrario a la derivada.
4. Repite desde el paso 2 hasta que la pérdida deje de bajar.

El paso 3 es una sola fórmula:

$$
w \leftarrow w - \eta \cdot L'(w)
$$

Se lee: el nuevo peso es el peso actual menos la derivada de la pérdida multiplicada por $\eta$, la
letra griega *eta*. La flecha $\leftarrow$ significa "pasa a valer", como el `=` de Python. Si la
derivada es negativa, el peso sube; si es positiva, baja; cerca del fondo, donde la derivada es casi
cero, apenas se mueve. Con varios pesos es igual, con el gradiente en lugar de la derivada: todos los
pesos se mueven a la vez.

### La tasa de aprendizaje

$\eta$ es la **tasa de aprendizaje**: cuánto se avanza en cada paso. No la
aprende el modelo; la elige quien lo entrena. Es un **hiperparámetro**, un ajuste del proceso de
aprendizaje, no un peso del modelo.

La derivada de la pérdida en 0 es -673: el error baja muy deprisa al subir el peso. Si avanzaras sin
más, el peso pasaría de 0 a 673, mucho más allá del valle. La tasa reduce ese paso a una fracción.

### El programa

El programa
[`gradient_descent.py`](../../../codigo/02-bases-tecnicas/02-matematicas-para-ia/09-descenso-de-gradiente-aprender-bajando-la-pendiente/gradient_descent.py)
aprende el peso de la fórmula del nivel con las 22 fichas. El corazón es esta función:

```python
def descend(
    sums: np.ndarray, levels: np.ndarray, learning_rate: float, steps: int, weight: float = 0.0
) -> list[tuple[float, float]]:
    """Baja por la pendiente de la pérdida y devuelve el peso y la pérdida de cada paso."""
    history = []
    for _ in range(steps):
        history.append((weight, loss(weight, sums, levels)))
        weight = weight - learning_rate * loss_derivative(weight, sums, levels)
    history.append((weight, loss(weight, sums, levels)))
    return history
```

La línea que aprende es la del bucle: la regla del descenso de gradiente tal cual. `loss_derivative`
calcula la derivada exacta de la pérdida, en lugar de la numérica, porque es más rápida y precisa. El
programa prueba cuatro tasas de aprendizaje, con 30 pasos cada una. Ejecutado desde `codigo/`:

```text
Pérdida con el 0,3 de la plantilla: 7.81
Pendiente de la pérdida en 0,3: -117.0 (negativa: subir el peso reduce el error)
Tasa 0.0001: pesos 0.000, 0.067, 0.122, 0.167, 0.203, 0.233...  tras 30 pasos: peso 0.3629, pérdida 4.051
Tasa 0.0005: pesos 0.000, 0.337, 0.362, 0.364, 0.364, 0.364...  tras 30 pasos: peso 0.3637, pérdida 4.05
Tasa 0.001: pesos 0.000, 0.673, 0.101, 0.588, 0.173, 0.526...  tras 30 pasos: peso 0.3609, pérdida 4.058
Tasa 0.0012: pesos 0.000, 0.808, -0.178, 1.025, -0.444, 1.350...  tras 30 pasos: peso -144.1, pérdida 1.931e+07
```

### Cuatro tasas, cuatro comportamientos

- **0,0001, demasiado pequeña.** El peso sube despacio: 0,067, 0,122, 0,167... Llega cerca del fondo,
  pero necesita muchos pasos. Con un modelo grande, cada paso cuesta tiempo y dinero.
- **0,0005, adecuada.** En tres pasos el peso llega a 0,364 y ya no se mueve. La pérdida baja de 126 a
  4,05.
- **0,001, al límite.** El peso salta de un lado al otro del valle: 0,673, 0,101, 0,588... Cada salto es
  algo más corto, y acaba llegando, pero oscilando.
- **0,0012, demasiado grande.** Cada salto cae más lejos que el anterior: 0,808, -0,178, 1,025... El
  peso se aleja del valle y la pérdida se dispara hasta 19 millones. El aprendizaje **diverge**.

### El resultado comparado con la plantilla

El descenso de gradiente encuentra que el mejor peso es 0,3637, no el 0,3 de la plantilla, y con él la
pérdida baja de 7,81 a 4,05. ¿Está mal la plantilla? No: la plantilla suma, además, ajustes por el
tamaño, por cada rasgo peligroso y por ser hostil, que casi siempre suben el nivel. La hidra, enorme,
hostil y con tres rasgos peligrosos, tiene un nivel 6,7 puntos por encima de lo que da la suma por 0,3.
El modelo de un solo peso no conoce esos ajustes, así que sube el peso para compensarlos de media. El
modelo aprende lo que puede con los datos que le das.

## Ejemplos

### En el proyecto conductor

En la lección anterior viste que, con dos pesos, uno para los atributos físicos y otro para los demás,
el fondo del valle está en 0,52 y 0,24. Ese resultado lo da el mismo método, con el gradiente en lugar
de la derivada. Con más pesos, uno por atributo o uno por rasgo peligroso, el modelo podría reproducir
cada vez mejor los niveles de las fichas.

### En el mundo real

Entrenar un LLM es exactamente esto, a una escala enorme: una función de pérdida que mide lo mal que
predice la siguiente palabra de millones de textos, miles de millones de pesos y millones de pasos de
descenso de gradiente. Las variantes que se usan en la práctica, como Adam, ajustan la tasa de
aprendizaje de cada peso sobre la marcha, y calculan cada paso con un lote de ejemplos en lugar de con
todos. La idea es la misma. Lo verás en la
[Parte IV, Módulo 5](../../04-fundamentos-ml/05-deep-learning/README.md).

### Contraejemplo o caso límite

Una tasa de aprendizaje demasiado grande no da un aviso: el programa sigue ejecutándose y devuelve
números, solo que cada vez más absurdos. Con la tasa 0,0012, tras 30 pasos el peso es -144 y la
pérdida, 19 millones. Si no miras cómo evoluciona la pérdida, puedes creer que el modelo ha aprendido.
Por eso, al entrenar cualquier modelo, lo primero es dibujar o imprimir la pérdida en cada paso: si
sube, la tasa es demasiado grande.

## Pruébalo

1. Ejecuta el programa desde `codigo/`:

   ```bash
   uv run python 02-bases-tecnicas/02-matematicas-para-ia/09-descenso-de-gradiente-aprender-bajando-la-pendiente/gradient_descent.py
   ```

2. Cambia la lista de tasas de la última parte del programa por `[0.0003, 0.0008, 0.0011]`. ¿Cuál
   llega antes? ¿Alguna oscila?
3. Con la tasa 0,0001, sube los pasos de 30 a 100. ¿Llega al mismo peso que con 0,0005?
4. Empieza en el peso 0,3 en lugar de 0, con el parámetro `weight` de `descend`. ¿Cambia el resultado
   final? ¿Y el número de pasos que necesita?

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa el descenso de gradiente cuando quieres ajustar los pesos de un modelo a unos datos y la pérdida
  se puede derivar: es el método con el que se entrenan casi todos los modelos de IA actuales.
- Vigila siempre la pérdida durante el entrenamiento para detectar una tasa mal elegida.

**Cuándo no:**

- Para un problema tan pequeño como este, con uno o dos pesos, existen fórmulas que dan el resultado
  exacto de una vez. El descenso de gradiente compensa cuando hay muchos pesos.
- No elijas la tasa de aprendizaje a ciegas: prueba varias y compara cómo baja la pérdida.

## Resumen

- La función de pérdida mide cuánto se equivoca un modelo; aprender es hacerla pequeña.
- El descenso de gradiente repite una regla: mover los pesos un poco en sentido contrario al gradiente.
- La tasa de aprendizaje decide el tamaño del paso: pequeña es lenta, grande oscila o diverge.
- Con las fichas, el mejor peso único es 0,3637, porque compensa los ajustes que la fórmula no incluye.
- Al entrenar, mira siempre cómo evoluciona la pérdida.

## Siguiente lección

[Probabilidad: la incertidumbre en números](10-probabilidad-la-incertidumbre-en-numeros.md)
