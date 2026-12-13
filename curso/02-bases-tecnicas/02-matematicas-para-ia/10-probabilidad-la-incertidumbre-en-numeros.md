---
id: 02-02-10
titulo: "Probabilidad: la incertidumbre en números"
parte: 02
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-02-01, 02-01-20]
volatilidad: estable
revisado: 2026-12
---

# Probabilidad: la incertidumbre en números

## Qué vas a aprender

- Qué es una probabilidad y qué es una distribución de probabilidad.
- Cómo se calcula una probabilidad condicionada y por qué no es simétrica.
- Cómo calcular probabilidades a partir de una tabla de datos con pandas.

## La idea clave

Una **probabilidad** es un número entre 0 y 1 que mide cuánto de seguro es algo: 0 es imposible y 1,
seguro. Una **distribución** reparte la probabilidad entre todos los resultados posibles, y siempre
suma 1. La **probabilidad condicionada** responde a "¿y si ya sé esto?": la probabilidad de que una
criatura sea hostil cambia si sabes que es enorme. Los modelos de IA no dan certezas, dan
probabilidades, y casi siempre condicionadas a lo que reciben.

## Explicación

### Probabilidad como proporción

Si eliges al azar una ficha del canon, ¿qué probabilidad hay de que la criatura sea hostil? Hay 22
fichas y 10 son de criaturas hostiles, así que la probabilidad es:

$$
P(\text{hostil}) = \frac{10}{22} \approx 0{,}455
$$

Se lee: $P(\text{hostil})$, "la probabilidad de hostil", es el número de casos en los que ocurre el
**suceso** dividido entre el número total de casos. A menudo se expresa en porcentaje: un 45,5 %.

Contar casos funciona cuando todos son igual de probables, como elegir una ficha al azar. En general,
la probabilidad se estima a partir de datos: la proporción de veces que algo ocurrió.

### Distribuciones

El comportamiento de una criatura puede tomar seis valores en el canon. Si calculas la probabilidad de
cada uno, obtienes una **[distribución de probabilidad](../../glosario.md#d)**:

| Comportamiento | Criaturas | Probabilidad |
| --- | --- | --- |
| hostil | 10 | 0,455 |
| territorial | 4 | 0,182 |
| embaucador | 3 | 0,136 |
| protector | 2 | 0,091 |
| travieso | 2 | 0,091 |
| neutral | 1 | 0,045 |

Una distribución cumple siempre dos reglas: ninguna probabilidad es negativa, y todas juntas suman 1,
porque alguno de los resultados tiene que ocurrir. La tabla de la siguiente palabra de la lección
[Predecir la siguiente palabra](../../01-usar-la-ia/01-que-es-la-ia-hoy/04-predecir-la-siguiente-palabra.md),
con "mirada" al 74 % y "aliento" al 9 %, era también una distribución. En la próxima lección verás cómo
la construye un LLM.

### Probabilidad condicionada

Ahora sabes algo más de la ficha: la criatura es de los Fiordos Grises. ¿Sigue siendo 0,455 la
probabilidad de que sea hostil? No. En los Fiordos hay tres criaturas, el draugr, el lindworm y los
troles, y solo el lindworm es hostil:

$$
P(\text{hostil} \mid \text{fiordos}) = \frac{P(\text{hostil y fiordos})}{P(\text{fiordos})} = \frac{1/22}{3/22} = \frac{1}{3}
$$

Se lee: $P(A \mid B)$, "la probabilidad de A dado B", es la probabilidad de A **sabiendo que** ocurre B.
Se calcula como la probabilidad de que ocurran los dos a la vez, dividida entre la probabilidad de B. En
la práctica, es restringirse a los casos en los que ocurre B y contar en qué proporción ocurre A.

Saber que una criatura es enorme cambia mucho más la cosa: de las ocho criaturas enormes del canon, seis
son hostiles. $P(\text{hostil} \mid \text{enorme}) = 6/8 = 0{,}75$.

### No es simétrica

Cuidado con dar la vuelta a una probabilidad condicionada. $P(\text{hostil} \mid \text{enorme})$ es
0,75: tres de cada cuatro criaturas enormes son hostiles. Pero $P(\text{enorme} \mid \text{hostil})$ es
6/10 = 0,6: de las criaturas hostiles, el 60 % son enormes. Son dos preguntas distintas, con
denominadores distintos, y confundirlas es uno de los errores de razonamiento más comunes. El ejemplo
clásico: casi todas las personas con una enfermedad dan positivo en su prueba, pero eso no significa
que casi todas las personas que dan positivo tengan la enfermedad, si la enfermedad es rara.

### Con pandas

Con una tabla de pandas, una probabilidad es la media de una columna de `True` y `False`, porque
`True` cuenta como 1 y `False` como 0. El programa
[`probability.py`](../../../codigo/02-bases-tecnicas/02-matematicas-para-ia/10-probabilidad-la-incertidumbre-en-numeros/probability.py)
lo usa así:

```python
def probability(event: pd.Series) -> float:
    """La proporción de filas en las que se cumple el suceso."""
    return float(event.mean())


def conditional_probability(event: pd.Series, given: pd.Series) -> float:
    """P(suceso | condición): la proporción del suceso entre las filas que cumplen la condición."""
    return float(event[given].mean())
```

`event[given]` filtra la columna del suceso y deja solo las filas en las que se cumple la condición,
como los filtros de la lección [pandas: tablas de datos](../01-python-para-ia/20-pandas-tablas-de-datos.md).
Ejecutado desde `codigo/`:

```text
Distribución del comportamiento:
comportamiento
hostil         0.455
territorial    0.182
embaucador     0.136
protector      0.091
travieso       0.091
neutral        0.045
P(hostil) = 0.455
P(hostil | fiordos-grises) = 0.333
P(hostil | enorme) = 0.750
P(enorme | hostil) = 0.600
```

La distribución sale de `value_counts(normalize=True)`, que cuenta cada valor y divide entre el total.

## Ejemplos

### En el proyecto conductor

En un juego de *El Bestiario*, el director de la partida podría preparar los encuentros con estas
probabilidades: si el grupo viaja a una zona de criaturas enormes, tres de cada cuatro encuentros serán
hostiles; en las Brumas Verdes, donde ninguna de las tres criaturas es hostil, puede plantear encuentros
de intriga en lugar de combates.

### En el mundo real

Un filtro de correo basura calcula probabilidades condicionadas a partir de millones de correos
anteriores: qué proporción de los correos que contienen "premio" eran basura, qué proporción de los que
vienen de un remitente desconocido lo eran... Combina esas probabilidades para estimar la probabilidad
de que un correo nuevo sea basura, y lo aparta si supera un umbral. El correo nunca es "basura con
seguridad", solo "probablemente basura".

### Contraejemplo o caso límite

Una probabilidad calculada con pocos datos es frágil. $P(\text{hostil} \mid \text{fiordos}) = 1/3$ sale
de solo tres criaturas: si el canon añadiera una más, hostil, pasaría a 2/4 = 0,5. Y que ninguna
criatura de las Brumas Verdes sea hostil no significa que sea imposible encontrar una: solo que ninguna
de las tres que conoces lo es. Cuantos menos casos, menos debes fiarte de la proporción.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Expresa como probabilidad cualquier cosa que no sea segura: la respuesta de un clasificador, la
  siguiente palabra de un LLM, el riesgo de un fallo.
- Usa la probabilidad condicionada para ver cómo cambia una estimación al saber algo más.

**Cuándo no:**

- No des la vuelta a una probabilidad condicionada sin recalcularla: $P(A \mid B)$ y $P(B \mid A)$ son
  distintas.
- No saques conclusiones firmes de proporciones calculadas con muy pocos casos.

## Resumen

- Una probabilidad es un número entre 0 y 1; con datos, se estima como una proporción.
- Una distribución da una probabilidad a cada resultado posible, y suman 1.
- La probabilidad condicionada $P(A \mid B)$ es la proporción de A entre los casos en los que ocurre B.
- $P(A \mid B)$ y $P(B \mid A)$ no son lo mismo.
- En pandas, la probabilidad de un suceso es la media de una columna de `True` y `False`.

## Siguiente lección

[De puntuaciones a probabilidades: softmax](11-de-puntuaciones-a-probabilidades-softmax.md)
