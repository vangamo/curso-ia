# Módulo 5. Hardware y arquitectura de sistemas de IA

[Parte II. Bases técnicas](../README.md)

## Qué vas a conseguir

Al terminar este módulo, sabes estimar los recursos que necesita un modelo para entrenarse o servirse.

## Temas

En este módulo verás CPU, GPU, TPU y NPU; memoria y VRAM como restricción; precisión numérica (FP32, FP16, BF16, INT8); entrenamiento frente a inferencia; la pila de software de IA (drivers, frameworks, runtimes de inferencia); patrones arquitectónicos (batch frente a tiempo real, colas y workers) y la decisión entre local y cloud.

## Términos clave

Estos son algunos de los términos más importantes del módulo. Los tienes todos en el
[glosario](../../glosario.md).

- [CPU](../../glosario.md#c), [GPU](../../glosario.md#g), [TPU](../../glosario.md#t) y [NPU](../../glosario.md#n)
- [VRAM](../../glosario.md#v), [memoria unificada](../../glosario.md#m) y [ancho de banda](../../glosario.md#a)
- [Caché de claves y valores](../../glosario.md#c)
- [Precisión numérica](../../glosario.md#p) y [cuantización](../../glosario.md#c)
- [Inferencia](../../glosario.md#i) y [entrenamiento](../../glosario.md#e)
- [Controlador](../../glosario.md#c), [CUDA](../../glosario.md#c), [*framework*](../../glosario.md#f) y [motor de inferencia](../../glosario.md#m)
- [Latencia](../../glosario.md#l) y [procesamiento por lotes](../../glosario.md#p)
- [Cola](../../glosario.md#c) y [*worker*](../../glosario.md#w)

## Práctica

Al completar la práctica del módulo, calculas si un modelo de un tamaño dado cabe en tu equipo y con qué precisión numérica. Escribes una calculadora que estima la memoria de un modelo a partir de sus parámetros, su precisión y la longitud de contexto, la compara con la RAM y la VRAM de tu equipo, recomienda la precisión más alta que cabe y contrasta la estimación con lo que ocupa de verdad el modelo local del Módulo 4. La práctica está en la lección 11.

## Lecciones

### El hardware

1. [Por qué la IA necesita hardware especial](01-por-que-la-ia-necesita-hardware-especial.md)
2. [CPU, GPU, TPU y NPU](02-cpu-gpu-tpu-y-npu.md)
3. [Memoria y VRAM](03-memoria-y-vram.md)
4. [Precisión numérica](04-precision-numerica.md)
5. [Entrenar frente a inferir](05-entrenar-frente-a-inferir.md)
6. [La pila de software de IA](06-la-pila-de-software-de-ia.md)
7. [El hardware de IA hoy](07-el-hardware-de-ia-hoy.md)

### La arquitectura del sistema

8. [Batch frente a tiempo real](08-batch-frente-a-tiempo-real.md)
9. [Colas y workers](09-colas-y-workers.md)
10. [Local o en la nube](10-local-o-en-la-nube.md)

### Práctica y repaso

11. [¿Cabe este modelo en tu equipo?](11-cabe-este-modelo-en-tu-equipo.md)
12. [Repaso](12-repaso.md)

## Después de este módulo

Este módulo da los criterios generales. Los formatos de cuantización y los motores para ejecutar modelos en local se ven en la Parte V, en [Modelos abiertos, locales y pequeños](../../05-ia-generativa/08-modelos-abiertos-locales-y-pequenos/README.md); las instancias y servicios de la nube, en la Parte III, en [Cloud para IA](../../03-datos/04-cloud-para-ia/README.md); y la optimización del coste en producción, en la Parte VII, en [Rendimiento y coste](../../07-produccion-negocio/04-rendimiento-y-coste/README.md).

## Código

El código del módulo está en [`codigo/02-bases-tecnicas/05-hardware-y-arquitectura/`](../../../codigo/02-bases-tecnicas/05-hardware-y-arquitectura/):

- [`01-por-que-la-ia-necesita-hardware-especial/`](../../../codigo/02-bases-tecnicas/05-hardware-y-arquitectura/01-por-que-la-ia-necesita-hardware-especial/): la misma multiplicación de matrices con bucles de Python y con NumPy.
- [`04-precision-numerica/`](../../../codigo/02-bases-tecnicas/05-hardware-y-arquitectura/04-precision-numerica/): un número en FP32, FP16 y BF16, y una cuantización a INT8.
- [`09-colas-y-workers/`](../../../codigo/02-bases-tecnicas/05-hardware-y-arquitectura/09-colas-y-workers/): una cola con varios *workers* y reintentos.
- [`11-cabe-este-modelo-en-tu-equipo/`](../../../codigo/02-bases-tecnicas/05-hardware-y-arquitectura/11-cabe-este-modelo-en-tu-equipo/): la calculadora de memoria de la práctica. Sus pruebas no necesitan Docker, Ollama ni GPU.

Cómo ejecutar los programas y las pruebas está en el [`README.md` de `codigo/`](../../../codigo/README.md).

---

Anterior: [Módulo 4. Docker y entornos reproducibles](../04-docker-y-entornos-reproducibles/README.md) · Fin de la parte: [volver a la Parte II. Bases técnicas](../README.md)
