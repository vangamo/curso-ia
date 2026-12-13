---
id: 02-05-04
titulo: "Precisión numérica"
parte: 02
modulo: 05
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-05-03]
volatilidad: estable
revisado: 2026-12
---

# Precisión numérica

## Qué vas a aprender

- Qué son FP32, FP16, BF16 e INT8, y cuántos bytes ocupa un parámetro en cada uno.
- La diferencia entre el rango de un formato y su precisión.
- Qué es la cuantización y cuánta calidad se pierde al usarla.

## La idea clave

Cada parámetro de un modelo es un número, y un número se puede guardar con más o menos bits. Con más
bits, el número es más exacto y ocupa más; con menos, ocupa menos y se pierde algo de exactitud. Bajar de
4 bytes por parámetro a 2, a 1 o a medio byte divide la memoria del modelo por 2, por 4 o por 8, y lo
hace más rápido. La pregunta es cuánta calidad se pierde por el camino: en los modelos de lenguaje,
sorprendentemente poca hasta unos 4 bits por parámetro.

## Explicación

### Los formatos

La **[precisión numérica](../../glosario.md#p)** es el formato con el que se guarda cada número. Los
cuatro que verás en todas partes:

| Formato | Bytes por parámetro | Qué es | Uso típico |
| --- | --- | --- | --- |
| FP32 | 4 | Número decimal de 32 bits, el estándar de siempre | Cálculos delicados del entrenamiento |
| FP16 | 2 | Número decimal de 16 bits | Ejecutar modelos en GPU |
| BF16 | 2 | Número decimal de 16 bits, con el rango de FP32 | Entrenar y publicar modelos |
| INT8 | 1 | Número entero entre -128 y 127 | Modelos cuantizados |

*FP* viene de *floating point*, coma flotante: la forma en que los ordenadores guardan números con
decimales. *INT* viene de *integer*, entero. El número es la cantidad de bits.

La memoria de los pesos es parámetros × bytes por parámetro. Un modelo de 7.000 millones de parámetros
ocupa 28 GB en FP32, 14 GB en FP16 o BF16, 7 GB en INT8 y 3,5 GB con 4 bits, medio byte por parámetro.

### Rango frente a precisión

Un número en coma flotante tiene dos partes: unas cifras significativas y un exponente que dice dónde va
la coma. Con los bits del exponente se decide el **rango**, lo grande o pequeño que puede ser el número.
Con los bits de las cifras se decide la **precisión**, cuántas cifras exactas tiene.

FP16 y BF16 ocupan lo mismo, pero reparten los bits al revés:

- **FP16** dedica más bits a las cifras: es más preciso, pero su número máximo es 65.504.
- **BF16** dedica al exponente los mismos bits que FP32: llega hasta números enormes, pero con menos
  cifras exactas.

El programa
[`precision.py`](../../../codigo/02-bases-tecnicas/05-hardware-y-arquitectura/04-precision-numerica/precision.py)
guarda dos números en cada formato. Desde `codigo/`:

```bash
uv run python 02-bases-tecnicas/05-hardware-y-arquitectura/04-precision-numerica/precision.py
```

La primera parte de la salida:

```text
El número 0,1 en cada precisión:
  FP32: 0.100000001490
  FP16: 0.099975585938
  BF16: 0.100097656250

El número 70.000 en cada precisión:
  FP32: 70000.0
  FP16: inf   (el máximo de FP16 es 65504)
  BF16: 70144.0
```

Ninguno guarda 0,1 exacto, pero FP32 se acerca mucho más. Con 70.000, FP16 se desborda y da `inf`,
infinito: el número no le cabe. BF16 lo guarda, aunque redondeado. Durante el entrenamiento aparecen a
veces números muy grandes o muy pequeños, y un desbordamiento lo estropea todo. Por eso BF16 se ha
impuesto para entrenar: pierde algo de precisión, pero no se desborda.

### La cuantización

**[Cuantizar](../../glosario.md#c)** un modelo es convertir sus pesos a un formato con menos bits,
normalmente enteros, después de entrenarlo. La idea más sencilla: buscas el peso más grande en valor
absoluto, haces que corresponda al entero 127 y conviertes los demás en proporción. Guardas los enteros y
un solo número decimal, la escala, para deshacer la conversión.

La segunda parte de la salida de `precision.py` cuantiza cinco pesos a INT8:

```text
Cinco pesos cuantizados a INT8:
  pesos:       [ 0.42 -1.37  0.05  2.1  -0.88]
  INT8:        [ 25 -83   3 127 -53]
  recuperados: [ 0.4134 -1.3724  0.0496  2.1    -0.8764]
  error máximo: 0.0066
```

Cada peso ocupa ahora 1 byte en lugar de 4, y al recuperarlo el error es de milésimas. Los formatos reales
son más ingeniosos: usan una escala por cada grupo pequeño de pesos, y bajan hasta 4 bits, o menos,
guardando con más cuidado los pesos que más importan.

### Cuánta calidad se pierde

La regla práctica para los modelos de lenguaje:

- **16 bits** (FP16 o BF16): la calidad del modelo publicado. Es el formato en que se publican casi todos.
- **8 bits**: una pérdida difícil de notar.
- **4 bits**: una pérdida pequeña para la mayoría de usos, a cambio de ocupar la cuarta parte que en 16
  bits. Es el formato más usado para ejecutar modelos en local.
- **Menos de 4 bits**: la calidad cae de forma visible, sobre todo en tareas de razonamiento, código y
  cálculo.

En general, un modelo más grande cuantizado a 4 bits rinde mejor que uno más pequeño en 16 bits que ocupe
lo mismo. Los formatos de cuantización concretos y cómo elegir entre ellos se ven en la Parte V, en el
módulo [Modelos abiertos, locales y pequeños](../../05-ia-generativa/08-modelos-abiertos-locales-y-pequenos/README.md).

## Ejemplos

### En el proyecto conductor

El modelo de *El Bestiario* en el Módulo 4 se publicó en BF16, donde sus 1.700 millones de parámetros
ocupan unos 3,5 GB. El fichero que descargaste estaba cuantizado a algo más de 4 bits por parámetro, y
pesaba 1,1 GB. Las respuestas que te dio, incluidos sus errores, son las de un modelo pequeño, no las de
la cuantización.

### En el mundo real

Un banco quiere un asistente interno que responda sobre su normativa sin enviar los datos fuera. El
modelo que eligen, en 16 bits, necesita dos GPU de centro de datos. Cuantizado a 8 bits, cabe en una sola,
con una pérdida de calidad que sus pruebas no detectan. Cuantizar les ahorra la mitad del hardware.

### Contraejemplo o caso límite

Cuantizar no ayuda a entrenar desde cero. Los pequeños ajustes que hace el
[descenso de gradiente](../02-matematicas-para-ia/09-descenso-de-gradiente-aprender-bajando-la-pendiente.md)
en cada paso se perderían en el redondeo de un entero de 8 bits. Los modelos se entrenan en BF16 o FP32,
y se cuantizan después, para usarlos.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa un modelo cuantizado a 4 u 8 bits para ejecutarlo en tu equipo o abaratar un servidor.
- Elige BF16 para entrenar o ajustar un modelo.

**Cuándo no:**

- No bajes de 4 bits sin comprobar la calidad en tus propias tareas.
- No compares modelos de distinto tamaño sin tener en cuenta su precisión: un modelo de 4 bits ocupa la
  cuarta parte que el mismo en 16.

## Resumen

- FP32 ocupa 4 bytes por parámetro, FP16 y BF16 ocupan 2, INT8 ocupa 1, y los formatos de 4 bits, medio.
- El rango dice lo grande que puede ser un número; la precisión, cuántas cifras exactas tiene.
- FP16 es más preciso y BF16 tiene más rango: BF16 se ha impuesto para entrenar.
- Cuantizar es pasar los pesos a menos bits, con una escala para recuperarlos.
- Hasta unos 4 bits por parámetro, un modelo de lenguaje pierde poca calidad.

## Siguiente lección

[Entrenar frente a inferir](05-entrenar-frente-a-inferir.md)
