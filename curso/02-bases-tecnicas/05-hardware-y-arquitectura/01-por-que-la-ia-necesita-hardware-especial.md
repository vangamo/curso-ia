---
id: 02-05-01
titulo: "Por qué la IA necesita hardware especial"
parte: 02
modulo: 05
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-02-05]
volatilidad: estable
revisado: 2026-12
---

# Por qué la IA necesita hardware especial

## Qué vas a aprender

- Qué cálculo hace un modelo de IA la mayor parte del tiempo.
- Por qué ese cálculo se puede repartir entre miles de unidades que trabajan a la vez.
- Por qué, además de calcular deprisa, hay que mover los datos deprisa.

## La idea clave

Un modelo de IA pasa casi todo su tiempo multiplicando [matrices](../../glosario.md#m). Esas
multiplicaciones son millones de operaciones pequeñas e independientes, que se pueden hacer **en
paralelo**: todas a la vez, en lugar de una detrás de otra. El hardware de IA es hardware pensado para
eso, con miles de unidades de cálculo sencillas y una memoria capaz de alimentarlas. Un procesador
normal también sabe multiplicar matrices, pero lo hace con pocas unidades, y se queda corto en cuanto el
modelo crece.

## Explicación

### Lo que hace un modelo: multiplicar matrices

En la lección [Matrices: muchas criaturas a la vez](../02-matematicas-para-ia/05-matrices-muchas-criaturas-a-la-vez.md)
viste que una capa de una red neuronal recibe un vector, lo multiplica por una matriz de pesos y
devuelve otro vector. Los números de esas matrices son los **[parámetros](../../glosario.md#p)** del
modelo.

Cuando un LLM genera un [*token*](../../glosario.md#t), el trozo de texto que viste en
[*Tokens*: cómo lee un LLM](../../01-usar-la-ia/01-que-es-la-ia-hoy/05-tokens-como-lee-un-llm.md), el vector del texto atraviesa todas las capas
del modelo, una detrás de otra, y en cada capa se multiplica por sus matrices de pesos. En la práctica,
cada parámetro interviene en una multiplicación y una suma por cada *token*. Un modelo de 7.000
millones de parámetros hace unas 14.000 millones de operaciones para generar **un solo** *token*. Una
respuesta de 300 *tokens* son del orden de 4 billones de operaciones.

### Las operaciones son independientes

Cada elemento del resultado de una multiplicación de matrices es el producto escalar de una fila por una
columna. Calcular uno no necesita el resultado de ningún otro: los puedes calcular en cualquier orden, o
todos a la vez si tienes con qué.

Eso es lo que aprovecha el hardware de IA. En lugar de un procesador que hace las operaciones una tras
otra muy deprisa, usa miles de unidades más simples que hacen cada una un trozo del trabajo al mismo
tiempo. Es la diferencia entre una persona que corrige 1.000 exámenes y 100 personas que corrigen 10
cada una.

No todo se puede paralelizar. Las capas van en orden, porque cada una necesita la salida de la anterior,
y los *tokens* también, porque cada *token* nuevo depende de los anteriores. El paralelismo está
**dentro** de cada multiplicación, y ahí hay de sobra.

### Una prueba en tu equipo

El programa
[`matrix_speed.py`](../../../codigo/02-bases-tecnicas/05-hardware-y-arquitectura/01-por-que-la-ia-necesita-hardware-especial/matrix_speed.py)
multiplica dos matrices de 200 × 200 de dos formas: con bucles de Python, una operación detrás de otra,
y con NumPy, que usa una biblioteca optimizada y reparte el trabajo entre los núcleos del procesador.
Desde `codigo/`:

```bash
uv run python 02-bases-tecnicas/05-hardware-y-arquitectura/01-por-que-la-ia-necesita-hardware-especial/matrix_speed.py
```

En el portátil de pruebas del curso, con un procesador de 4 núcleos:

```text
Bucles de Python: 1.29 s
NumPy:            2.92 ms
NumPy es 443 veces más rápido, y el resultado es el mismo: True
```

Es la misma operación con el mismo resultado. La diferencia está en cómo se hace: NumPy aprovecha las
instrucciones del procesador que operan con varios números a la vez y usa todos sus núcleos. Una
**[GPU](../../glosario.md#g)** lleva esa idea mucho más lejos, con miles de unidades de cálculo en lugar
de unos pocos núcleos.

### Calcular no basta: hay que mover los datos

Para multiplicar por una matriz de pesos, el procesador tiene que leerla de la memoria. En un LLM, generar
cada *token* obliga a leer **todos** los pesos del modelo: miles de millones de números. Si la memoria no
los entrega a tiempo, las unidades de cálculo esperan sin hacer nada.

Por eso el hardware de IA tiene dos rasgos, no uno:

- **Mucho cálculo en paralelo**, para hacer las operaciones.
- **Memoria rápida y grande junto al cálculo**, para que los pesos lleguen a tiempo y quepan.

El segundo rasgo es, a menudo, el que decide si un modelo funciona en un equipo. Lo verás en
[Memoria y VRAM](03-memoria-y-vram.md).

## Ejemplos

### En el proyecto conductor

En el Módulo 4 ejecutaste un modelo de 1.700 millones de parámetros en la CPU de tu equipo, dentro de un
contenedor. Cada *token* le exigía unas 3.400 millones de operaciones y leer más de 1 GB de pesos. En el
equipo de pruebas generaba unos 9 *tokens* por segundo: una respuesta corta de 100 *tokens* tardaba más
de 10 segundos, sin contar la carga del modelo. El mismo modelo en una GPU de consumo genera del orden de
cientos de *tokens* por segundo; las GPU concretas están en [El hardware de IA hoy](07-el-hardware-de-ia-hoy.md).

### En el mundo real

Una tienda online quiere que su buscador entienda frases como "zapatillas para correr por montaña". Para
cada búsqueda, un modelo convierte la frase en un vector multiplicando matrices. Con cientos de búsquedas
por segundo, la CPU del servidor no da abasto, y una GPU hace el mismo trabajo para muchas búsquedas a la
vez. La decisión de comprar o alquilar una GPU sale de esta cuenta: cuántas operaciones por segundo hacen
falta.

### Contraejemplo o caso límite

No todo lo que hace un programa de IA necesita hardware especial. En el bucle agéntico del Módulo 1, la
mayor parte del código lee ficheros, llama a una API y decide qué herramienta ejecutar. Nada de eso son
multiplicaciones de matrices, y una GPU no lo acelera. Si el modelo corre en los servidores del
proveedor, tu programa no necesita ninguna GPU.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Piensa en hardware especial cuando ejecutes tú el modelo, para entrenarlo o para usarlo, y cuando el
  modelo tenga cientos de millones de parámetros o más.
- Piensa en él cuando un mismo cálculo se repite para muchos datos a la vez.

**Cuándo no:**

- No hace falta si usas el modelo a través de la API de un proveedor: el hardware lo pone él.
- No acelera la parte del programa que no son operaciones con matrices, como leer ficheros, esperar a la
  red o tomar decisiones.

## Resumen

- Un modelo de IA pasa casi todo el tiempo multiplicando matrices.
- Cada parámetro interviene en un par de operaciones por *token*: un modelo de 7.000 millones de
  parámetros hace unas 14.000 millones por *token*.
- Esas operaciones son independientes y se pueden hacer en paralelo.
- El hardware de IA tiene miles de unidades de cálculo y memoria rápida junto a ellas, porque cada
  *token* obliga a leer todos los pesos.
- Si el modelo corre en los servidores de un proveedor, el hardware no es asunto tuyo.

## Siguiente lección

[CPU, GPU, TPU y NPU](02-cpu-gpu-tpu-y-npu.md)
