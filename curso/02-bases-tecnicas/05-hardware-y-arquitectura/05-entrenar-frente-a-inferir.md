---
id: 02-05-05
titulo: "Entrenar frente a inferir"
parte: 02
modulo: 05
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-05-04, 02-02-09]
volatilidad: estable
revisado: 2026-12
---

# Entrenar frente a inferir

## Qué vas a aprender

- La diferencia entre entrenar un modelo y usarlo, desde el punto de vista del hardware.
- Por qué entrenar necesita varias veces la memoria de los pesos.
- Cómo estimar la memoria de un entrenamiento y por qué casi nadie entrena un LLM desde cero.

## La idea clave

**Inferir** es usar un modelo ya entrenado: entra un texto y sale una respuesta. Solo hacen falta los
pesos y la caché. **Entrenar** es ajustar los pesos con el descenso de gradiente, y para eso, además de
los pesos, hay que guardar el gradiente de cada uno, el estado del optimizador y los resultados
intermedios de cada capa. Todo junto ocupa del orden de **8 veces** la memoria que necesitas para usar el
mismo modelo, y el cálculo se repite sobre miles de millones de ejemplos. Por eso usar un modelo cabe en
un portátil y entrenarlo necesita un centro de datos.

## Explicación

### Dos trabajos distintos

El **[entrenamiento](../../glosario.md#e)** ajusta los parámetros de un modelo a partir de ejemplos. La
**[inferencia](../../glosario.md#i)** es usar el modelo ya entrenado para obtener una respuesta. Cada vez
que escribes a un chatbot, el modelo hace inferencia.

| | Inferencia | Entrenamiento |
| --- | --- | --- |
| Qué hace | Calcula una respuesta | Calcula una respuesta, mide el error y corrige los pesos |
| Pasadas por el modelo | Hacia delante | Hacia delante y hacia atrás |
| Memoria | Pesos y caché | Pesos, gradientes, estado del optimizador y activaciones |
| Cuántas veces | Cada vez que alguien lo usa | Una vez, sobre una enorme cantidad de ejemplos |
| Dónde | Del móvil al centro de datos | Centro de datos, salvo modelos pequeños |

### Por qué entrenar necesita tanta memoria

En la lección [Descenso de gradiente](../02-matematicas-para-ia/09-descenso-de-gradiente-aprender-bajando-la-pendiente.md)
viste el paso de entrenamiento: calculas la pérdida, calculas el gradiente y mueves cada parámetro un poco
en contra de él. En un modelo grande, ese paso obliga a tener en memoria, a la vez:

1. **Los pesos**, como en la inferencia.
2. **Los gradientes**: un número por cada parámetro, que dice hacia dónde moverlo. Ocupan tanto como los
   pesos.
3. **El estado del optimizador.** El optimizador más usado, Adam, no mueve los pesos solo con el gradiente
   de este paso: guarda dos medias de los gradientes anteriores, dos números más por parámetro. Además,
   se suele guardar una copia de los pesos en FP32, porque los pequeños ajustes de cada paso se perderían
   en el redondeo de 16 bits.
4. **Las activaciones.** Para calcular los gradientes hay que recorrer el modelo hacia atrás, y para eso
   hacen falta los resultados intermedios de todas las capas para todos los ejemplos del lote. En la
   inferencia se descartaban; aquí se guardan, y crecen con el tamaño del lote y la longitud del texto.

### La cuenta

Con pesos y gradientes en BF16 y el resto en FP32, la cuenta habitual por parámetro es:

```text
pesos (BF16)                 2 bytes
gradientes (BF16)            2 bytes
copia de los pesos (FP32)    4 bytes
dos medias de Adam (FP32)    8 bytes
-----------------------------------
total                       16 bytes por parámetro, sin contar las activaciones
```

Para un modelo de 7.000 millones de parámetros:

- **Inferencia en BF16:** 14 GB de pesos, más la caché.
- **Entrenamiento:** 7.000 millones × 16 bytes = 112 GB, más las activaciones, que pueden sumar decenas
  de GB.

Es unas 8 veces más memoria, antes de contar las activaciones. Ninguna GPU de consumo llega, y una sola
de centro de datos tampoco, como puedes comprobar con las cifras de
[El hardware de IA hoy](07-el-hardware-de-ia-hoy.md): hay que repartir el modelo entre varias GPU, con técnicas que se ocupan de
dividir pesos, gradientes y estado del optimizador.

### Y además, el tiempo

La memoria no es lo único. Un entrenamiento repite el paso sobre billones de *tokens*, y cada paso cuesta
unas tres veces lo que una pasada de inferencia, porque hay que ir hacia delante y volver hacia atrás.
Entrenar un LLM grande desde cero ocupa miles de GPU durante semanas o meses. Por eso casi ninguna
empresa lo hace: usa modelos ya entrenados.

### El término medio: ajustar un modelo

Entre usar un modelo y entrenarlo desde cero está el **ajuste fino** (*fine-tuning*): partir de un modelo
entrenado y seguir entrenándolo con pocos ejemplos propios, para adaptarlo a una tarea o a un estilo. Hay
técnicas que solo entrenan una pequeña parte de los parámetros, y otras que además cuantizan los pesos
del modelo base. Con ellas, ajustar un modelo de 7.000 millones de parámetros cabe en una sola GPU de
consumo. Las verás en la Parte V, en el módulo
[*Fine-tuning* y adaptación](../../05-ia-generativa/07-fine-tuning-y-adaptacion/README.md).

## Ejemplos

### En el proyecto conductor

El modelo de *El Bestiario* tiene 1.700 millones de parámetros. Usarlo, cuantizado, ocupó 1,2 GB en el
Módulo 4. Entrenarlo con la cuenta anterior necesitaría unos 1.700 millones × 16 bytes, unos 28 GB, más
las activaciones: no cabe en el portátil de pruebas ni en una GPU de consumo. Para que el modelo conozca
el canon de Confluencia no hace falta entrenarlo: basta con darle las fichas como contexto, o con las
herramientas que programaste en el Módulo 1.

### En el mundo real

Un hospital quiere un modelo que clasifique informes de radiología. Una opción es entrenar desde cero,
con meses de GPU y millones de informes. Otra, ajustar un modelo abierto con unos miles de informes
etiquetados, en una GPU alquilada durante unas horas. La segunda es la que eligen casi todos, y la
inferencia del modelo ajustado corre después en un solo servidor.

### Contraejemplo o caso límite

No todos los modelos son grandes. El modelo del Módulo 2 que aprendía con el descenso de gradiente
tenía un solo peso, y se entrena en un instante en cualquier CPU. Muchos modelos de
aprendizaje automático clásico, como los de la Parte IV, se entrenan en un portátil en segundos o
minutos. La diferencia entre entrenar e inferir solo se vuelve un problema de hardware con modelos de
millones de parámetros o más.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Calcula unos 16 bytes por parámetro, más las activaciones, antes de plantearte entrenar o ajustar
  todos los parámetros de un modelo.
- Considera el ajuste fino con pocas partes del modelo cuando necesites adaptarlo y tengas poco hardware.

**Cuándo no:**

- No entrenes un LLM desde cero para una empresa: usa uno ya entrenado.
- No ajustes un modelo cuando darle la información en el *prompt* o con herramientas resuelve el
  problema.

## Resumen

- Inferir es usar un modelo; entrenar es ajustar sus pesos con el descenso de gradiente.
- Entrenar guarda pesos, gradientes, estado del optimizador y activaciones: unos 16 bytes por parámetro,
  más las activaciones.
- Eso es unas 8 veces la memoria de usar el modelo en 16 bits, y el cálculo se repite sobre billones de
  *tokens*.
- El ajuste fino adapta un modelo entrenado con mucho menos hardware.
- Casi todas las empresas usan modelos ya entrenados, y como mucho los ajustan.

## Siguiente lección

[La pila de software de IA](06-la-pila-de-software-de-ia.md)
