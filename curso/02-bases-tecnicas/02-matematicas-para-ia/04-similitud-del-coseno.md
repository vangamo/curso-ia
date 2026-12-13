---
id: 02-02-04
titulo: "Similitud del coseno"
parte: 02
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-02-03]
volatilidad: estable
revisado: 2026-12
---

# Similitud del coseno

## Qué vas a aprender

- Qué mide la similitud del coseno y por qué no depende del tamaño de los vectores.
- Cómo se calcula a partir del producto escalar y las longitudes, y cómo se leen sus valores.
- Por qué es la medida que usan los buscadores semánticos y los sistemas con *embeddings*.

## La idea clave

Dos vectores se parecen si **apuntan en la misma dirección**, aunque uno sea más largo que el otro. La
**similitud del coseno** mide solo eso: el ángulo entre las dos flechas. Vale 1 si apuntan igual, 0 si
son perpendiculares y -1 si apuntan en sentidos opuestos. Un trasgu y un trasgu el doble de poderoso
tienen similitud 1, porque tienen el mismo perfil.

## Explicación

### El ángulo, no el tamaño

En la lección anterior viste el problema de la distancia: un trasgu el doble de poderoso quedaba más
lejos del trasgu que la hidra, aunque su perfil era idéntico. La distancia mezcla dos cosas, el perfil
y el tamaño, y a menudo solo interesa el perfil.

Recuerda las dos propiedades de una flecha: la **dirección** es el perfil, y la **longitud**, el
tamaño. Si te fijas solo en el **ángulo** que forman dos flechas, el tamaño deja de importar. Dos
flechas superpuestas forman un ángulo de 0 grados, sean de la longitud que sean.

![Plano con la fuerza en el eje horizontal y la agilidad en el vertical. Tres flechas salen del origen. La del trasgu, hasta el punto 2, 8, y la del trasgu el doble de poderoso, hasta el punto 4, 16, están superpuestas: forman un ángulo de 0 grados y su similitud del coseno es 1. La de la hidra, hasta el punto 9, 4, forma un ángulo grande con las otras dos, y su similitud con el trasgu es baja. Lo que cuenta es el ángulo entre las flechas, no su longitud.](img/04-coseno.svg)

Para convertir el ángulo en un número fácil de usar se toma su **coseno**, una función de
trigonometría con una propiedad útil: vale 1 cuando el ángulo es 0, 0 cuando es de 90 grados y -1
cuando es de 180. No necesitas saber más trigonometría que eso.

### La fórmula

La **similitud del coseno** se calcula con lo que ya conoces, el producto
escalar y las longitudes:

$$
\cos(\theta) = \frac{\mathbf{a} \cdot \mathbf{b}}{\|\mathbf{a}\|\,\|\mathbf{b}\|}
$$

Se lee así: $\theta$, la letra griega *theta*, es el ángulo entre los dos vectores. Arriba, el producto
escalar, que mide cuánto coinciden en sus puntos fuertes. Abajo, el producto de sus longitudes. Al
dividir entre las longitudes, el tamaño se cancela: si duplicas un vector, el producto escalar se
duplica, pero su longitud también, y el cociente no cambia.

Para la hidra y el trasgu: el producto escalar es 123, y las longitudes, 15,20 y 11,75. El coseno es
$123 / (15{,}20 \cdot 11{,}75) \approx 0{,}689$.

### Cómo se leen los valores

| Valor | Ángulo | Significado |
| --- | --- | --- |
| 1 | 0° | Mismo perfil, aunque distinto tamaño |
| Cerca de 1 | Pequeño | Perfiles muy parecidos |
| 0 | 90° | Sin relación: lo alto de uno coincide con lo bajo del otro |
| -1 | 180° | Perfiles opuestos |

Con los atributos de las fichas, que son todos positivos, el coseno nunca baja de 0: dos flechas que
apuntan al mismo cuadrante no pueden formar más de 90 grados. Verás que eso es un problema, y cómo se
resuelve, en la lección 06.

### En NumPy

NumPy no tiene una función propia para el coseno, pero se escribe en una línea con lo que ya sabes. El
programa
[`similarity.py`](../../../codigo/02-bases-tecnicas/02-matematicas-para-ia/04-similitud-del-coseno/similarity.py)
la define así:

```python
def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    """El coseno del ángulo entre los dos vectores: 1 si apuntan igual, 0 si son perpendiculares."""
    return dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
```

`dot` es el producto escalar, definido en el mismo programa. Ejecutado desde `codigo/`:

```text
hidra y cuelebre: distancia 2.45, producto escalar 231, coseno 0.987
hidra y trasgu: distancia 11.09, producto escalar 123, coseno 0.689
trasgu y trasgu x 2: distancia 11.75, coseno 1.000
```

La última línea resuelve el contraejemplo de la lección anterior: el trasgu y el trasgu el doble de
poderoso están lejos, pero su coseno es 1. Bibliotecas de aprendizaje automático como scikit-learn
traen la función ya hecha.

## Ejemplos

### En el proyecto conductor

En la práctica del módulo calcularás la similitud del coseno entre todas las criaturas del canon, 22 por
22, y buscarás las más parecidas a cada una. Por ejemplo, encontrarás que el perfil del
[cuélebre](../../../proyectos/el-bestiario/criaturas/cuelebre.md) se parece mucho al del
[draugr](../../../proyectos/el-bestiario/criaturas/draugr.md): los dos son fuertes, resistentes y poco
ágiles.

### En el mundo real

Los buscadores semánticos, que encuentran documentos por su significado y no por sus palabras exactas,
funcionan con similitud del coseno. Un modelo convierte cada documento en un vector de cientos de
números, su *embedding*, y hace lo mismo con la pregunta. Después busca los documentos cuyo vector
forma el ángulo más pequeño con el de la pregunta. Se usa el coseno porque un documento largo y uno
corto sobre el mismo tema tienen vectores con la misma dirección, pero no siempre con la misma
longitud. Los *embeddings* los verás a fondo en la
[Parte IV, Módulo 9](../../04-fundamentos-ml/09-embeddings/README.md), y los usarás para buscar en
documentos en la [Parte VI, Módulo 5](../../06-construir-aplicaciones/05-rag-ingesta-y-recuperacion/README.md).

### Contraejemplo o caso límite

Ignorar el tamaño es una ventaja cuando el tamaño no importa, pero un error cuando sí. Para el coseno,
el trasgu, un espíritu pequeño y travieso, y un trasgu cuatro veces más poderoso, con fuerza 8 y
agilidad 32, son idénticos. Si lo que quieres es saber qué criatura podría sustituir a otra en un
combate equilibrado, el tamaño importa, y la distancia es mejor medida. Elige la medida según la
pregunta.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa la similitud del coseno para comparar perfiles: textos, gustos, criaturas, sin que importe el
  tamaño.
- Es la medida habitual para comparar *embeddings*.

**Cuándo no:**

- Si el tamaño importa, como la fuerza total de dos criaturas, usa la distancia.
- Con datos que son todos positivos, sin centrar antes, los cosenos salen todos parecidos y cerca de 1:
  escala los datos antes, como en la lección 06.

## Resumen

- La similitud del coseno mide el ángulo entre dos vectores e ignora su longitud.
- Se calcula dividiendo el producto escalar entre el producto de las longitudes.
- Vale 1 con el mismo perfil, 0 sin relación y -1 con perfiles opuestos.
- Es la medida que usan los buscadores semánticos para comparar *embeddings*.
- La distancia y el coseno responden a preguntas distintas: elige según la que te interese.

## Siguiente lección

[Matrices: muchas criaturas a la vez](05-matrices-muchas-criaturas-a-la-vez.md)
