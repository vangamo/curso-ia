---
id: 02-02-07
titulo: "Derivadas: cuánto cambia una función"
parte: 02
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-02-05]
volatilidad: estable
revisado: 2026-12
---

# Derivadas: cuánto cambia una función

## Qué vas a aprender

- Qué es una derivada: el ritmo al que cambia una función, o la pendiente de su gráfica.
- Cómo calcular una derivada con Python sin saber ninguna regla, de forma numérica.
- Qué dice el signo de la derivada y por qué es lo que necesita un modelo para aprender.

## La idea clave

La **derivada** de una función en un punto dice cuánto cambia el resultado si mueves un poco la
entrada. Es la pendiente de la gráfica en ese punto: positiva si sube, negativa si baja y cero en el
fondo de un valle. Para calcularla basta con mover la entrada un poquito, ver cuánto cambia la salida y
dividir. Si la función es el error de un modelo, la derivada dice hacia dónde mover el peso para
equivocarse menos.

## Explicación

### Una función que queremos hacer pequeña

La fórmula de las fichas calcula el nivel base de una criatura como la suma de sus atributos por 0,3.
¿Es 0,3 un buen peso? Una forma de saberlo es medir cuánto se equivoca: para cada criatura, comparas el
nivel que da la fórmula con el nivel real de su ficha, elevas la diferencia al cuadrado para que no
importe el signo y haces la media de las 22. A ese número lo llamaremos el **error**.

El error depende del peso. Si lo calculas para varios pesos, obtienes una función:

| Peso | 0 | 0,1 | 0,2 | 0,3 | 0,4 | 0,5 |
| --- | --- | --- | --- | --- | --- | --- |
| Error | 126,45 | 68,40 | 28,85 | 7,81 | 5,27 | 21,24 |

El error baja al subir el peso, toca fondo en algún punto entre 0,3 y 0,4, y vuelve a subir. Su gráfica
es un valle. El mejor peso está en el fondo de ese valle. La pregunta de esta lección es: estando en
0,3, ¿cómo sabes hacia dónde está el fondo sin calcular la tabla entera?

### La pendiente

Imagina que la gráfica del error es una ladera y estás en el punto 0,3. Lo que te interesa es la
**pendiente** bajo tus pies: si el terreno baja hacia la derecha, el fondo está a la derecha. Eso es la
**derivada**: el ritmo al que cambia la función, cuánto sube o baja la salida
por cada unidad que avanzas en la entrada.

Para medirla, da un paso muy pequeño y mira cuánto has bajado:

$$
f'(x) \approx \frac{f(x + h) - f(x)}{h}
$$

Se lee: $f'(x)$, "f prima de x", es la derivada de la función $f$ en el punto $x$. $h$ es un paso muy
pequeño. Arriba, cuánto cambia la función al avanzar ese paso; abajo, el tamaño del paso. El cociente
es el cambio por unidad. El símbolo $\approx$ significa "aproximadamente": cuanto más pequeño es $h$,
más se acerca el resultado a la derivada exacta.

### Qué dice la derivada

- **Negativa**: la función baja al aumentar la entrada. Para reducirla, aumenta la entrada.
- **Positiva**: la función sube al aumentar la entrada. Para reducirla, disminúyela.
- **Cero**: estás en un punto plano, como el fondo del valle.
- **Su tamaño** dice cuánto de empinado es: una derivada de -118 es una cuesta muy pronunciada; una de
  -0,1, casi llano.

### En Python

No necesitas ninguna regla de derivación: la fórmula del paso pequeño se programa directamente. Con la
matriz del canon de la lección anterior:

```python
import numpy as np

from comun.canon import challenge_levels, load_canon

ids, matrix, cards = load_canon()
sums = matrix.sum(axis=1)              # la suma de atributos de cada criatura
levels = challenge_levels(cards)       # el nivel de cada ficha


def error(w):
    """La media de las diferencias al cuadrado entre el nivel calculado y el real."""
    return ((w * sums - levels) ** 2).mean()
```

```text
>>> error(0.3)
np.float64(7.805909090909093)
>>> for h in [0.1, 0.01, 0.001]:
...     print(h, (error(0.3 + h) - error(0.3)) / h)
...
0.1 -25.36818181818182
0.01 -108.64681818181845
0.001 -116.97468181818226
>>> (error(0.4 + 0.001) - error(0.4)) / 0.001
np.float64(68.08895454545282)
```

Con un paso de 0,1, el resultado es muy distinto de los demás: el paso es tan grande que te salta parte
de la ladera. Con pasos más pequeños se estabiliza cerca de -117. La derivada exacta en 0,3 es -117,9.

En 0,3 la derivada es negativa: el error baja si subes el peso. En 0,4 es positiva, 68: ya te has
pasado, y el error baja si lo reduces. El fondo está entre los dos, donde la derivada vale cero. Lo
encontrarás en la lección 09: está en 0,3637.

### Una regla, como ejemplo

Las reglas de derivación permiten obtener la derivada exacta con una fórmula. No las necesitas para el
curso, pero una sirve para ver que el método numérico funciona. La derivada de $f(x) = x^2$ es
$f'(x) = 2x$: en $x = 3$, vale 6. Con Python, `((3 + 0.001) ** 2 - 3 ** 2) / 0.001` da 6,001. Las
bibliotecas de IA calculan las derivadas exactas automáticamente, sin pasos pequeños y sin que tengas
que escribir ninguna regla.

## Ejemplos

### En el proyecto conductor

La tabla del error es el punto de partida de la lección 09. Allí, el programa no calculará la tabla
entera, sino que empezará en un peso, calculará la derivada y dará un paso hacia el lado en el que el
error baja. Repitiendo, llegará al fondo del valle y descubrirá el peso que mejor reproduce los niveles
de las 22 fichas.

### En el mundo real

El velocímetro de un coche muestra una derivada: el ritmo al que cambian los kilómetros recorridos con
el tiempo. Si en un minuto recorres 1,5 kilómetros, tu velocidad media es de 1,5 kilómetros por minuto,
90 kilómetros por hora. El velocímetro hace esa cuenta con intervalos muy pequeños, y por eso te da la
velocidad de cada instante y no la media del viaje.

### Contraejemplo o caso límite

Un paso $h$ demasiado pequeño también falla. El ordenador resta dos números casi iguales, y los
errores de redondeo de los decimales, los que viste en la lección
[Valores, tipos y variables](../01-python-para-ia/03-valores-tipos-y-variables.md), pesan cada vez
más. Con $h = 10^{-16}$, la derivada en 0,3 sale -142 en lugar de -117,9. Con $h = 10^{-17}$ sale 0,
porque para el ordenador 0,3 más ese paso sigue siendo 0,3, y parecería que estás en el fondo del
valle. Por eso la derivada numérica usa pasos pequeños pero no diminutos, como 0,001, y las
bibliotecas de IA calculan la derivada exacta en lugar de aproximarla.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Piensa en la derivada cada vez que necesites saber cómo afecta un cambio pequeño en un dato al
  resultado: es la pregunta que se hace un modelo al aprender.
- Usa la derivada numérica para comprobar un cálculo o para entender una función nueva.

**Cuándo no:**

- No calcules derivadas a mano para entrenar modelos: las bibliotecas lo hacen de forma exacta y
  automática.
- No uses un paso grande: mide la pendiente media de un tramo, no la del punto.

## Resumen

- La derivada es el ritmo al que cambia una función: la pendiente de su gráfica en un punto.
- Se aproxima dando un paso pequeño, midiendo cuánto cambia la función y dividiendo por el paso.
- Su signo dice hacia dónde baja la función, y su tamaño, cuánto de empinada es.
- En el fondo de un valle la derivada es cero: ahí está el mejor valor.
- Las bibliotecas de IA calculan las derivadas exactas automáticamente.

## Siguiente lección

[El gradiente](08-el-gradiente.md)
