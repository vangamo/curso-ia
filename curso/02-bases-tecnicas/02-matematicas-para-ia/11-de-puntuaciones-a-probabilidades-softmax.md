---
id: 02-02-11
titulo: "De puntuaciones a probabilidades: softmax"
parte: 02
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-02-10]
volatilidad: estable
revisado: 2026-12
---

# De puntuaciones a probabilidades: softmax

## Qué vas a aprender

- Cómo convierte un modelo unas puntuaciones cualesquiera en una distribución de probabilidad.
- Qué hace la función softmax, paso a paso, y por qué usa la exponencial.
- Cómo elige un LLM la siguiente palabra a partir de esas probabilidades, y qué cambia la temperatura.

## La idea clave

La última capa de un modelo no da probabilidades, sino **puntuaciones**: números cualesquiera, positivos
o negativos, uno por cada respuesta posible. **Softmax** los convierte en una distribución: aplica la
exponencial a cada puntuación, para que todas sean positivas y las diferencias se agranden, y divide
cada una entre la suma de todas, para que sumen 1. Un LLM hace esto con cada palabra que escribe, y
después elige una al azar según esas probabilidades.

## Explicación

### Puntuaciones, no probabilidades

En la lección
[Predecir la siguiente palabra](../../01-usar-la-ia/01-que-es-la-ia-hoy/04-predecir-la-siguiente-palabra.md)
viste que, ante "El basilisco petrifica con su...", un LLM da a "mirada" un 74 % de probabilidad, a
"aliento" un 9 % y a "veneno" un 6 %. Pero la red neuronal no calcula esos porcentajes directamente.
Su última capa, como cualquier capa, es una multiplicación de matrices, y devuelve un vector de
**puntuaciones**, una por cada *token* del
[vocabulario](../../glosario.md#v). Las puntuaciones pueden ser cualquier número, también negativo, y
no suman nada en particular. Por ejemplo:

| Siguiente palabra | Puntuación |
| --- | --- |
| mirada | 5,0 |
| aliento | 2,9 |
| veneno | 2,5 |
| canto | 0,7 |
| (el resto de palabras) | 3,0 |

Para elegir una palabra, el modelo necesita una distribución de probabilidad: números positivos que
sumen 1, como los de la lección anterior.

### Softmax, paso a paso

La función **[softmax](../../glosario.md#s)** hace la conversión en dos pasos:

1. **Exponencial.** Calcula $e^{z}$ para cada puntuación $z$. El número $e$ vale aproximadamente 2,718,
   y $e^{z}$ es siempre positivo: $e^{-3}$ es 0,05; $e^{0}$, 1; $e^{5}$, 148. Además, agranda las
   diferencias: dos puntos más de puntuación multiplican el resultado por más de 7.
2. **Normalizar.** Divide cada exponencial entre la suma de todas, para que el total sea 1.

$$
\text{softmax}(\mathbf{z})_i = \frac{e^{z_i}}{\sum_{j} e^{z_j}}
$$

Se lee: la probabilidad de la opción $i$ es la exponencial de su puntuación, $z_i$, dividida entre la
suma de las exponenciales de todas las puntuaciones. El nombre viene de que es una versión "suave" de
elegir el máximo: la opción con más puntuación se lleva la mayor parte de la probabilidad, pero no
toda.

Con las puntuaciones de la tabla, "mirada" tiene $e^{5{,}0} \approx 148{,}4$, y la suma de las cinco
exponenciales es 200,9. Su probabilidad es $148{,}4 / 200{,}8 \approx 0{,}74$.

Dos propiedades útiles: el orden se mantiene, porque la palabra con más puntuación es siempre la más
probable; y sumar el mismo número a todas las puntuaciones no cambia el resultado, porque solo importan
las diferencias entre ellas.

### Elegir la siguiente palabra

Con la distribución, el LLM no se queda siempre con la palabra más probable: **elige una muestra**, es
decir, una palabra al azar en la que cada una tiene su probabilidad de salir. "Mirada" saldrá unas 74
veces de cada 100, y "aliento", unas 9. Por eso el mismo LLM no responde dos veces igual a la misma
pregunta.

Antes de softmax, muchos sistemas dividen las puntuaciones por un número llamado **temperatura**: con
una temperatura baja, las diferencias se agrandan y casi siempre sale la palabra más probable; con una
alta, se igualan y las respuestas son más variadas. Lo verás a fondo en la
[Parte V, Módulo 2](../../05-ia-generativa/02-comportamiento-y-decodificacion/README.md).

### En NumPy

El programa
[`softmax.py`](../../../codigo/02-bases-tecnicas/02-matematicas-para-ia/11-de-puntuaciones-a-probabilidades-softmax/softmax.py)
escribe la fórmula en tres líneas:

```python
def softmax(scores: np.ndarray, temperature: float = 1.0) -> np.ndarray:
    """Convierte puntuaciones en probabilidades positivas que suman 1."""
    scaled = scores / temperature
    # Restar el máximo no cambia el resultado y evita desbordar exp() con puntuaciones grandes
    exps = np.exp(scaled - scaled.max())
    return exps / exps.sum()
```

Restar el máximo aprovecha la segunda propiedad: no cambia las probabilidades, pero evita que
$e^{1000}$ desborde el ordenador. Para elegir la muestra, usa `rng.choice(words, p=probabilities)`, del
generador de números aleatorios de NumPy. Ejecutado desde `codigo/`:

```text
mirada       puntuación  5.0  probabilidad  73.9%
aliento      puntuación  2.9  probabilidad   9.0%
veneno       puntuación  2.5  probabilidad   6.1%
canto        puntuación  0.7  probabilidad   1.0%
(el resto)   puntuación  3.0  probabilidad  10.0%
Diez muestras: mirada, (el resto), mirada, aliento, veneno, mirada, mirada, mirada, mirada, mirada
Temperatura 0.5: mirada 96%
Temperatura 1.0: mirada 74%
Temperatura 2.0: mirada 47%
```

En diez muestras, "mirada" sale siete veces, cerca de su 74 %. Si cambias la semilla del generador, la
`seed` del programa, saldrán otras diez. Con temperatura 0,5, "mirada" se lleva el 96 %; con 2, menos de
la mitad.

## Ejemplos

### En el proyecto conductor

Imagina un generador de encuentros para *El Bestiario* que puntúa cada criatura según el terreno, la
hora y el nivel del grupo. En lugar de elegir siempre la de más puntuación, aplica softmax y elige una
muestra: los encuentros más adecuados salen más a menudo, pero de vez en cuando aparece una sorpresa, y
la partida no se repite.

### En el mundo real

Un clasificador de imágenes que distingue entre perro, gato y conejo termina con tres puntuaciones y un
softmax. Devuelve, por ejemplo, perro 0,92, gato 0,07 y conejo 0,01. La aplicación muestra "perro" y,
si la probabilidad más alta no llega a un umbral, como 0,6, puede pedir otra foto en lugar de
arriesgarse.

### Contraejemplo o caso límite

¿Por qué no dividir cada puntuación entre la suma, sin exponencial? Porque las puntuaciones pueden ser
negativas. Con las puntuaciones 2, -1 y -0,5, la suma es 0,5, y dividir daría 4, -2 y -1: una
"probabilidad" de 4 y otras negativas, que no tienen sentido. La exponencial convierte cualquier
puntuación en un número positivo antes de normalizar. Y recuerda la lección 01: una probabilidad del
74 % para "mirada" no hace que sea verdad que el basilisco petrifica.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa softmax cuando un modelo tiene que elegir entre varias opciones excluyentes y necesitas una
  probabilidad para cada una.
- Elige una muestra en lugar del máximo cuando quieras variedad, como en la generación de texto.

**Cuándo no:**

- No uses softmax si las opciones no son excluyentes, por ejemplo etiquetas que pueden darse a la vez,
  como "hostil" y "voladora": cada una necesita su propia probabilidad.
- No interpretes una probabilidad alta como una garantía de que la respuesta es correcta.

## Resumen

- Un modelo produce puntuaciones; softmax las convierte en una distribución de probabilidad.
- Softmax aplica la exponencial, que hace todo positivo y agranda las diferencias, y divide por la suma.
- El orden se mantiene, y sumar lo mismo a todas las puntuaciones no cambia nada.
- Un LLM elige la siguiente palabra como una muestra de esa distribución, y por eso varía.
- La temperatura divide las puntuaciones: baja, respuestas más previsibles; alta, más variadas.

## Siguiente lección

[Describir datos: media, dispersión y correlación](12-describir-datos-media-dispersion-y-correlacion.md)
