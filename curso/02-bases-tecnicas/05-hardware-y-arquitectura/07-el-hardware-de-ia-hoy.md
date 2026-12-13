---
id: 02-05-07
titulo: "El hardware de IA hoy"
parte: 02
modulo: 05
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [02-05-04]
volatilidad: volatil
revisado: 2026-12
---

# El hardware de IA hoy

## Qué vas a aprender

- Cuánta memoria y ancho de banda tienen las GPU de consumo y de centro de datos actuales.
- Qué ofrecen los ordenadores con memoria unificada y las NPU de los portátiles.
- Qué cuesta, en órdenes de magnitud, alquilar una GPU en la nube.
- Cómo saber qué tiene tu equipo.

## La idea clave

Esta lección es la foto del hardware de IA en diciembre de 2026. Las lecciones anteriores explican los
conceptos con órdenes de magnitud; aquí están los productos concretos. Al comparar cualquier equipo,
mira tres cifras, en este orden: **la memoria** a la que llega el procesador que va a calcular, **el
ancho de banda** de esa memoria y **el software** que lo soporta. Los modelos y las cifras de esta
lección cambian cada pocos meses; los criterios, no.

## Explicación

Todos los datos están comprobados en diciembre de 2026 en las páginas de los fabricantes, salvo los
precios de la nube, que se dan como órdenes de magnitud.

### GPU de consumo

Las GPU de sobremesa de la serie GeForce RTX 50 de NVIDIA:

| GPU | Memoria | Ancho de banda |
| --- | --- | --- |
| RTX 5060 | 8 GB | — |
| RTX 5060 Ti | 8 o 16 GB | — |
| RTX 5070 | 12 GB | 672 GB/s |
| RTX 5070 Ti | 16 GB | 896 GB/s |
| RTX 5080 | 16 GB | 960 GB/s |
| RTX 5090 | 32 GB | 1.792 GB/s |

Las versiones para portátil del mismo nombre llevan, en general, menos memoria: la RTX 5090 para
portátil tiene 24 GB. Comprueba siempre la ficha del modelo concreto que vas a comprar.

Con las reglas de este módulo: en 8 GB caben modelos de unos 7.000 a 8.000 millones de parámetros
cuantizados a 4 bits, con un contexto moderado; en 16 GB, de unos 14.000 millones; en 32 GB, de unos
30.000 millones. AMD vende también GPU de consumo con 16 GB o más, que llama.cpp y Ollama soportan.

### GPU y aceleradores de centro de datos

| Acelerador | Fabricante | Memoria por chip | Ancho de banda |
| --- | --- | --- | --- |
| B200 | NVIDIA | 192 GB | — |
| B300 | NVIDIA | 288 GB | 8 TB/s |
| Instinct MI355X | AMD | 288 GB | 8 TB/s |
| TPU7x (Ironwood) | Google | 192 GiB | 7,4 TB/s |

La memoria de estos chips es HBM, una memoria apilada junto al procesador, mucho más rápida que la de las
GPU de consumo. Se montan en servidores de 8 chips, o en armarios con decenas de ellos conectados entre
sí. Las TPU solo se alquilan en Google Cloud. Ni unas ni otras se compran sueltas para una oficina: las
compran los grandes proveedores y se alquilan por horas.

### Memoria unificada

Los ordenadores de Apple con chips propios comparten una sola memoria entre CPU y GPU. En diciembre de
2026, el que más memoria admite es el Mac Studio:

- **Con M5 Max**, hasta 128 GB.
- **Con M5 Ultra**, 96, 256 o 512 GB, con un ancho de banda de unos 1,2 TB/s. Empieza en 5.499 dólares
  en Estados Unidos, con 96 GB.

Con 512 GB caben modelos de cientos de miles de millones de parámetros cuantizados, algo que ninguna GPU
de consumo puede cargar. Otros fabricantes venden también equipos con memoria unificada de 64 o 128 GB.

Docker en macOS no da acceso a la GPU de Apple a los contenedores: para aprovecharla, el programa que
ejecuta el modelo tiene que funcionar directamente en macOS, como Ollama instalado en el sistema.

### NPU de portátil

La potencia de una NPU se mide en **TOPS**, billones de operaciones por segundo, normalmente con enteros
de 8 bits. Microsoft exige a los portátiles *Copilot+ PC* una NPU de al menos 40 TOPS, 16 GB de RAM y
256 GB de almacenamiento. La cumplen los chips Ryzen AI 300 y 400 de AMD (la serie 400, de 50 a 60
TOPS), los Core Ultra 200V y siguientes de Intel (hasta unos 50 TOPS) y los Snapdragon X de Qualcomm
(hasta 80 TOPS los X2 Elite).

El límite está en el software. Ollama y llama.cpp no usan la NPU: ejecutan los modelos en la CPU o la
GPU. En los chips Ryzen AI recientes, la NPU se puede usar para LLM con programas de AMD como Lemonade.
Antes de pagar más por una NPU, comprueba que los programas que vas a usar la aprovechan.

### GPU en la nube

Alquilar una GPU de centro de datos se paga por hora. Para una NVIDIA H100, una generación anterior a las
de la tabla y todavía muy usada:

- En las nubes grandes (AWS, Google Cloud, Azure), bajo demanda, **del orden de 7 a 12 dólares por GPU y
  hora**, según el proveedor y la región. Se alquilan normalmente en máquinas de 8 GPU.
- En proveedores especializados en GPU, **del orden de 2 a 5 dólares por GPU y hora**.
- Reservándolas por meses o años, o con instancias que el proveedor puede interrumpir, bastante menos.

Los precios cambian a menudo, y suben con la demanda. Consulta la página de precios del proveedor antes
de hacer cuentas. Cómo elegir una nube para IA se ve en la Parte III, en el módulo
[Cloud para IA](../../03-datos/04-cloud-para-ia/README.md).

### Qué tiene tu equipo

- **Windows:** en el Administrador de tareas, pestaña "Rendimiento", aparecen la memoria, la GPU con su
  "Memoria de GPU dedicada" y, si la hay, la NPU.
- **macOS:** en el menú Apple, "Acerca de este Mac", aparecen el chip y la memoria.
- **Linux, o cualquier sistema con GPU de NVIDIA:** `nvidia-smi` muestra la GPU, su memoria y la versión
  del controlador.

La práctica del módulo, [¿Cabe este modelo en tu equipo?](11-cabe-este-modelo-en-tu-equipo.md), lo lee
desde Python.

## Ejemplos

### En el proyecto conductor

El portátil de pruebas del curso tiene una NVIDIA GeForce MX250 con 2 GB, una GPU de portátil de gama
baja de hace varias generaciones, y una CPU de 4 núcleos. No llega a ninguna fila de las tablas anteriores:
por eso el modelo de *El Bestiario* es tan pequeño, y por eso corre en la CPU. Con una RTX 5060 de 8 GB,
el mismo equipo podría ejecutar en la GPU modelos cuatro veces mayores, y mucho más deprisa.

### En el mundo real

Una agencia de diseño quiere ejecutar en local un modelo de unos 30.000 millones de parámetros, porque
trabaja con material confidencial de sus clientes. Compara tres opciones: una RTX 5090 con 32 GB, muy
rápida pero justa de memoria; un Mac Studio con 128 GB, más lento pero con memoria de sobra para modelos
mayores; o alquilar GPU en la nube solo las horas que la usan. Las tres cifras que compara son memoria,
ancho de banda y coste, y la decisión la toma con los criterios de [Local o en la nube](10-local-o-en-la-nube.md).

### Contraejemplo o caso límite

Los TOPS de una NPU no se comparan con la velocidad de una GPU para un LLM. Un LLM está limitado por el
ancho de banda de la memoria, no por las operaciones por segundo, y la NPU de un portátil comparte la RAM
del equipo, mucho más lenta que la VRAM de una GPU dedicada. Una NPU de 80 TOPS no hará que un modelo
grande vaya rápido.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa estas tablas para hacerte una idea de qué hardware necesitas, y comprueba la ficha del fabricante
  antes de comprar.
- Vuelve a esta lección cuando una lección de concepto te remita a cifras concretas.

**Cuándo no:**

- No tomes estas cifras como actuales si lees la lección meses después de diciembre de 2026.
- No compares equipos por una sola cifra: memoria, ancho de banda y software, juntos.

## Resumen

- Las GPU de consumo actuales van de 8 a 32 GB de VRAM; las de centro de datos, de 192 a 288 GB por chip.
- La memoria unificada llega a 512 GB en el Mac Studio con M5 Ultra, con menos ancho de banda que una
  GPU de gama alta.
- Las NPU de portátil superan los 40 TOPS, pero pocos programas para LLM las usan.
- Una H100 en la nube cuesta del orden de 2 a 12 dólares por hora, según el proveedor.
- Compara equipos por su memoria, su ancho de banda y el software que los soporta.

## Siguiente lección

[Batch frente a tiempo real](08-batch-frente-a-tiempo-real.md)
