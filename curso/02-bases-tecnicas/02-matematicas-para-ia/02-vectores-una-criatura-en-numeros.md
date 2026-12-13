---
id: 02-02-02
titulo: "Vectores: una criatura en números"
parte: 02
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-02-01]
volatilidad: estable
revisado: 2026-12
---

# Vectores: una criatura en números

## Qué vas a aprender

- Qué es un vector y las dos formas de verlo: una lista de números y una flecha.
- Qué es la dimensión de un vector.
- Cómo se suman vectores y cómo se multiplican por un número, y qué significa cada operación.

## La idea clave

Un **vector** es una lista ordenada de números en la que cada posición mide una cosa. La hidra, con
sus cinco atributos de juego, es un vector de cinco números. Esa misma lista se puede ver como una
flecha que sale del origen y llega a un punto: así, comparar criaturas se convierte en comparar
flechas, y eso es lo que hacen los sistemas de IA para saber qué se parece a qué.

## Explicación

### Un vector como lista de números

Los atributos de juego de la [hidra](../../../proyectos/el-bestiario/criaturas/hidra.md), en el orden
de las fichas (fuerza, agilidad, astucia, resistencia, magia), son:

```text
hidra = [9, 4, 3, 10, 5]
```

Esto es un **vector**. Lo importante es el **orden**: la primera posición es
siempre la fuerza, y la cuarta, la resistencia. Si mezclaras el orden de una criatura a otra,
compararlas no tendría sentido. Cada número se llama **componente** del vector.

El número de componentes es la **dimensión**. Los vectores de las criaturas tienen dimensión 5. En la
IA son habituales los vectores de cientos o miles de dimensiones: un *embedding*, el vector con el que
un modelo representa el significado de un texto, puede tener 768 o 3.072 componentes. Las operaciones
son las mismas que con cinco.

### Un vector como flecha

Con cinco dimensiones no se puede dibujar nada, pero con dos sí. Quédate solo con la fuerza y la
agilidad: la hidra es `[9, 4]` y el [trasgu](../../../proyectos/el-bestiario/criaturas/trasgu.md),
`[2, 8]`. En un plano con la fuerza en el eje horizontal y la agilidad en el vertical, cada criatura es
una flecha que sale del origen, el punto `[0, 0]`, y termina en sus coordenadas.

![Plano con la fuerza en el eje horizontal y la agilidad en el vertical, los dos de 0 a 10. Dos flechas salen del origen: la de la hidra llega al punto 9, 4, larga y tumbada hacia la derecha; la del trasgu llega al punto 2, 8, más corta y casi vertical. Las dos flechas apuntan en direcciones muy distintas, igual que son distintas las dos criaturas: una fuerte y torpe, otra débil y ágil.](img/02-vectores.svg)

La flecha tiene dos propiedades que usarás en las próximas lecciones:

- **Dirección**: hacia dónde apunta. La hidra apunta hacia la fuerza; el trasgu, hacia la agilidad. La
  dirección dice el **perfil** de la criatura.
- **Longitud**: cuánto mide. La flecha de la hidra mide unas 9,8 unidades y la del trasgu, unas 8,2.
  La longitud dice el **tamaño** total de sus atributos.

En cinco dimensiones no se puede dibujar, pero las dos propiedades siguen existiendo y se calculan
igual.

### Sumar vectores

Dos vectores de la misma dimensión se suman **componente a componente**:

$$
\mathbf{a} + \mathbf{b} = [a_1 + b_1,\ a_2 + b_2,\ \dots,\ a_n + b_n]
$$

Se lee así: el vector suma tiene, en cada posición, la suma de las componentes de esa posición. $a_1$
es la primera componente de $\mathbf{a}$, y $n$ es la dimensión. La negrita indica que es un vector y no
un solo número.

¿Qué significa en *El Bestiario*? Si la hidra y el
[cuélebre](../../../proyectos/el-bestiario/criaturas/cuelebre.md) (`[9, 5, 5, 9, 5]`) se enfrentan
juntos a un grupo de jugadores, la suma da los atributos del equipo: `[18, 9, 8, 19, 10]`.

La resta funciona igual, y responde a otra pregunta: ¿en qué se diferencian? La hidra menos el cuélebre
da `[0, -1, -2, 1, 0]`: la misma fuerza, un punto menos de agilidad, dos menos de astucia y uno más de
resistencia. La usarás en la próxima lección para medir distancias.

Como flecha, sumar es encadenar: pones la segunda flecha a continuación de la primera, y la suma es la
flecha que va del origen a la punta de la segunda.

### Multiplicar por un número

Multiplicar un vector por un número, que en este contexto se llama **escalar**, multiplica cada
componente:

$$
c \cdot \mathbf{a} = [c \cdot a_1,\ c \cdot a_2,\ \dots,\ c \cdot a_n]
$$

Un trasgu el doble de poderoso, con todos sus atributos multiplicados por 2, es `[4, 16, 12, 6, 10]`.
Como flecha, **la dirección no cambia**: sigue siendo una criatura más ágil que fuerte, con el mismo
perfil. Solo cambia la longitud, que se duplica. Si el número es negativo, la flecha se da la vuelta.

Esta idea, que la dirección es el perfil y la longitud es el tamaño, es la base de la similitud del
coseno, en la lección 04.

### Vectores en NumPy

Un vector es, en NumPy, un *array* de una dimensión, como los de la lección
[NumPy: cálculos con arrays](../01-python-para-ia/19-numpy-calculos-con-arrays.md). Las operaciones
elemento a elemento que viste allí son justo las operaciones con vectores:

```python
import numpy as np

hydra = np.array([9, 4, 3, 10, 5])
cuelebre = np.array([9, 5, 5, 9, 5])
trasgu = np.array([2, 8, 6, 3, 5])
```

```text
>>> hydra + cuelebre
array([18,  9,  8, 19, 10])
>>> hydra - cuelebre
array([ 0, -1, -2,  1,  0])
>>> trasgu * 2
array([ 4, 16, 12,  6, 10])
>>> len(hydra)
5
>>> np.linalg.norm(hydra[:2])
np.float64(9.848857801796104)
```

`len` da la dimensión, y `np.linalg.norm` calcula la longitud de la flecha: aquí, la de la hidra con
solo fuerza y agilidad. Cómo se calcula esa longitud lo verás en la próxima lección.

## Ejemplos

### En el proyecto conductor

En la práctica del módulo, cada una de las 22 criaturas del canon será un vector de dimensión 5. Para
la hidra, el vector es `[9, 4, 3, 10, 5]`; para el trasgu, `[2, 8, 6, 3, 5]`. Comparar esos vectores
dirá qué criaturas tienen un perfil parecido, aunque vengan de tradiciones distintas.

### En el mundo real

Una tienda en línea describe a cada cliente con un vector: cuánto ha gastado en libros, en música, en
ropa y en electrónica el último año. Dos clientes con vectores que apuntan en la misma dirección tienen
gustos parecidos, aunque uno gaste diez veces más que el otro. La tienda recomienda a cada uno lo que
compró el otro.

### Contraejemplo o caso límite

No toda lista de números es un vector útil. Si al vector de una criatura le añadieras su número de
página en el libro, la operación de sumar seguiría funcionando, pero el resultado no significaría nada:
"página 12 más página 30" no es una criatura más poderosa. Para que un vector sirva, cada componente
tiene que medir algo comparable entre criaturas, y en el mismo orden en todas.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Representa como vector cualquier cosa que quieras comparar o pasar a un modelo: criaturas, clientes,
  textos, imágenes.
- Usa la idea de dirección (el perfil) y longitud (el tamaño) para razonar sobre parecidos.

**Cuándo no:**

- No metas en un vector datos que no son medidas, como identificadores o códigos, aunque sean números.
- No mezcles vectores con un orden distinto de componentes: compararlos da resultados sin sentido.

## Resumen

- Un vector es una lista ordenada de números; cada número es una componente y su número es la
  dimensión.
- Visto como flecha, su dirección es el perfil y su longitud es el tamaño.
- Los vectores se suman componente a componente, y la resta mide en qué se diferencian.
- Multiplicar por un número cambia la longitud, no la dirección.
- En NumPy, un vector es un *array* de una dimensión, y estas operaciones se escriben con `+`, `-` y `*`.

## Siguiente lección

[Distancia y producto escalar](03-distancia-y-producto-escalar.md)
