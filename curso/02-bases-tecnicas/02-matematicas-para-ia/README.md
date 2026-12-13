# Módulo 2. Matemáticas para IA

[Parte II. Bases técnicas](../README.md)

## Qué vas a conseguir

Al terminar este módulo, entiendes qué es un gradiente y qué mide la similitud entre dos vectores.

## Temas

En este módulo verás de forma intuitiva el álgebra lineal (vectores, matrices, producto escalar, similitud), el cálculo (derivadas, gradiente, optimización) y la probabilidad y estadística necesarias para entender ML y LLM.

Cada operación se explica siempre en el mismo orden: primero la intuición, con un ejemplo de *El Bestiario*; después la fórmula, con la lectura de cada término en palabras; y por último su cálculo en NumPy. No hace falta calcular nada a mano. El módulo da solo la base matemática: los *embeddings* se tratan a fondo en la [Parte IV, Módulo 9](../../04-fundamentos-ml/09-embeddings/README.md); el entrenamiento de redes neuronales, en la [Parte IV, Módulo 5](../../04-fundamentos-ml/05-deep-learning/README.md); y la temperatura de un LLM, en la [Parte V, Módulo 2](../../05-ia-generativa/02-comportamiento-y-decodificacion/README.md).

## Términos clave

Estos son algunos de los términos más importantes del módulo. Los tienes todos en el
[glosario](../../glosario.md).

- [Vector](../../glosario.md#v) y [matriz](../../glosario.md#m)
- [Producto escalar](../../glosario.md#p) y [similitud del coseno](../../glosario.md#s)
- [Estandarización](../../glosario.md#e)
- [Derivada](../../glosario.md#d) y [gradiente](../../glosario.md#g)
- [Función de pérdida](../../glosario.md#f), [descenso de gradiente](../../glosario.md#d) y [tasa de aprendizaje](../../glosario.md#t)
- [Distribución de probabilidad](../../glosario.md#d) y [softmax](../../glosario.md#s)
- [Desviación típica](../../glosario.md#d) y [correlación](../../glosario.md#c)

## Práctica

Al completar la práctica del módulo, calculas qué criaturas de *El Bestiario* se parecen más representándolas como vectores. Estandarizas sus atributos de juego, calculas la similitud del coseno entre todas y comparas el resultado con la tradición de cada criatura. La práctica está en la lección 13, porque usa los vectores, las matrices, el escalado y la similitud. No necesita ninguna clave ni conexión.

## Lecciones

### Álgebra lineal

1. [Las matemáticas que usa la IA](01-las-matematicas-que-usa-la-ia.md)
2. [Vectores: una criatura en números](02-vectores-una-criatura-en-numeros.md)
3. [Distancia y producto escalar](03-distancia-y-producto-escalar.md)
4. [Similitud del coseno](04-similitud-del-coseno.md)
5. [Matrices: muchas criaturas a la vez](05-matrices-muchas-criaturas-a-la-vez.md)
6. [Escalar los datos antes de comparar](06-escalar-los-datos-antes-de-comparar.md)

### Cálculo

7. [Derivadas: cuánto cambia una función](07-derivadas-cuanto-cambia-una-funcion.md)
8. [El gradiente](08-el-gradiente.md)
9. [Descenso de gradiente: aprender bajando la pendiente](09-descenso-de-gradiente-aprender-bajando-la-pendiente.md)

### Probabilidad y estadística

10. [Probabilidad: la incertidumbre en números](10-probabilidad-la-incertidumbre-en-numeros.md)
11. [De puntuaciones a probabilidades: softmax](11-de-puntuaciones-a-probabilidades-softmax.md)
12. [Describir datos: media, dispersión y correlación](12-describir-datos-media-dispersion-y-correlacion.md)

### Cierre

13. [Qué criaturas se parecen](13-que-criaturas-se-parecen.md) (práctica)
14. [Repaso: Matemáticas para IA](14-repaso.md)

## Código

El código de las lecciones está en [`codigo/02-bases-tecnicas/02-matematicas-para-ia/`](../../../codigo/02-bases-tecnicas/02-matematicas-para-ia/): una carpeta por lección con programa, cada una con sus pruebas. La práctica está en [`13-que-criaturas-se-parecen/`](../../../codigo/02-bases-tecnicas/02-matematicas-para-ia/13-que-criaturas-se-parecen/). Ningún programa del módulo llama a un LLM.

Los programas leen las fichas con [`codigo/comun/canon.py`](../../../codigo/comun/canon.py), que reúne lo que escribiste en las lecciones 08 y 19 del Módulo 1. Cómo ejecutar los programas y las pruebas está en el [`README.md` de `codigo/`](../../../codigo/README.md).

---

Anterior: [Módulo 1. Python para IA](../01-python-para-ia/README.md) · Siguiente: [Módulo 3. Entorno de desarrollo](../03-entorno-de-desarrollo/README.md)
