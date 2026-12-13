---
id: 02-05-02
titulo: "CPU, GPU, TPU y NPU"
parte: 02
modulo: 05
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-05-01]
volatilidad: estable
revisado: 2026-12
---

# CPU, GPU, TPU y NPU

## Qué vas a aprender

- Para qué está hecho cada tipo de procesador: CPU, GPU, TPU y NPU.
- Dónde te encuentras cada uno: en tu portátil, en un servidor o en la nube.
- Cuál usa cada tarea de IA y por qué.

## La idea clave

Los cuatro hacen cálculos, pero cada uno está hecho para un tipo de trabajo. La **CPU** hace bien
cualquier cosa, una detrás de otra. La **GPU** hace miles de operaciones iguales a la vez, y es el
caballo de batalla de la IA. La **TPU** es un procesador de Google hecho solo para las operaciones de las
redes neuronales, y solo está en su nube. La **NPU** es un procesador pequeño y de bajo consumo, dentro
de portátiles y móviles, para ejecutar modelos pequeños sin gastar batería.

## Explicación

### CPU: la generalista

La **[CPU](../../glosario.md#c)** (*central processing unit*) es el procesador principal de cualquier
ordenador. Ejecuta el sistema operativo, tu editor, el navegador y tus programas de Python. Tiene pocos
núcleos, del orden de 4 a 16 en un portátil y de decenas en un servidor, pero cada uno es muy rápido y
muy versátil: sabe saltar de una tarea a otra, tomar decisiones y seguir instrucciones complicadas.

Para la IA, la CPU sirve para modelos pequeños y para todo lo que rodea al modelo: preparar los datos,
leer ficheros o llamar a una API. Con un modelo grande se queda corta, como viste en la lección anterior.

### GPU: miles de operaciones a la vez

La **GPU** (*graphics processing unit*) nació para dibujar gráficos: calcular el
color de millones de píxeles, cada uno con la misma fórmula. Ese trabajo es muy parecido a multiplicar
matrices, y por eso la GPU se convirtió en el procesador de la IA.

Tiene miles de núcleos sencillos que hacen la misma operación sobre datos distintos. Cada núcleo es más
lento que uno de CPU y no sabe hacer tantas cosas, pero juntos hacen muchísimas más operaciones por
segundo. Además, una GPU dedicada lleva su propia memoria, muy rápida, pegada a ella.

La encuentras en dos sitios:

- **GPU de consumo**, en ordenadores de sobremesa y portátiles para juegos o diseño, con una memoria del
  orden de 8 a 32 GB. Sirven para ejecutar modelos pequeños y medianos en local.
- **GPU de centro de datos**, en servidores, con una memoria del orden de cien GB o más. Son las que
  entrenan los grandes modelos y las que responden cuando usas un chatbot. Se compran por decenas de
  miles de euros, o se alquilan por horas en la nube.

Muchos portátiles tienen, además, una **GPU integrada**: una GPU pequeña dentro del mismo chip que la
CPU, que comparte con ella la memoria del equipo. Basta para la pantalla y para poco más.

### TPU: hecha a medida en Google

La **[TPU](../../glosario.md#t)** (*tensor processing unit*) es un procesador que diseña Google solo
para las operaciones de las redes neuronales. Como no tiene que dibujar gráficos ni hacer nada más, puede
dedicar todo el chip a multiplicar matrices.

Solo la encuentras en la nube de Google: no se vende para instalarla en tu equipo. Google entrena y
sirve sus propios modelos con ella, y cualquiera puede alquilarla en su nube. Para usarla hacen falta
herramientas preparadas para ella, así que en la práctica la usan equipos que ya trabajan en esa nube.

### NPU: IA de bajo consumo

La **[NPU](../../glosario.md#n)** (*neural processing unit*) es un procesador pequeño dentro del chip de
muchos portátiles y móviles recientes. Está hecho para ejecutar modelos pequeños gastando muy poca
energía: difuminar el fondo de una videollamada, transcribir voz, mejorar una foto o ejecutar un modelo
de lenguaje pequeño sin conexión.

Una NPU calcula mucho menos que una GPU dedicada, pero consume tan poco que puede estar funcionando todo
el rato sin vaciar la batería. Su límite es el software: cada fabricante tiene sus herramientas, y no
pocos programas saben usarla. Los programas para ejecutar LLM en local, como el Ollama del Módulo 4,
usan sobre todo la CPU y la GPU; en [El hardware de IA hoy](07-el-hardware-de-ia-hoy.md) verás cuáles
aprovechan ya la NPU.

### Resumen de los cuatro

| Procesador | Hecho para | Dónde está | Uso típico en IA |
| --- | --- | --- | --- |
| CPU | Cualquier tarea, una detrás de otra | En todos los equipos | Modelos pequeños y todo lo que rodea al modelo |
| GPU | Miles de operaciones iguales a la vez | Equipos de juego y diseño, servidores, nube | Entrenar y ejecutar modelos de cualquier tamaño |
| TPU | Solo las operaciones de las redes neuronales | Solo en la nube de Google | Entrenar y servir modelos grandes en esa nube |
| NPU | Modelos pequeños con muy poco consumo | Portátiles y móviles recientes | Funciones de IA del sistema y de algunas aplicaciones |

Los modelos y cifras concretos de cada uno están en [El hardware de IA hoy](07-el-hardware-de-ia-hoy.md).

## Ejemplos

### En el proyecto conductor

El portátil de pruebas del curso tiene una CPU de 4 núcleos y una pequeña GPU de NVIDIA con 2 GB de
memoria. En el Módulo 4, Ollama ejecutó el modelo de *El Bestiario* en la CPU: la GPU tenía muy poca
memoria y un controlador antiguo. Si tu equipo tiene una GPU con 8 GB o más y un controlador al día,
Ollama la usará y las respuestas llegarán varias veces más rápido.

### En el mundo real

Una aplicación de notas para el móvil transcribe las notas de voz sin conexión. Lo hace en la NPU del
móvil: un modelo pequeño de transcripción, que gasta poca batería y no envía la voz a ningún servidor.
Cuando el usuario pide un resumen largo de todas sus notas, la aplicación lo manda a un modelo grande en
la nube, que corre en GPU de centro de datos.

### Contraejemplo o caso límite

Tener GPU no garantiza poder usarla. La GPU del portátil de pruebas existe y Docker la ve, como
comprobaste en [La GPU desde un contenedor](../04-docker-y-entornos-reproducibles/09-la-gpu-desde-un-contenedor.md),
pero Ollama no la usa: no tiene memoria suficiente y su controlador es demasiado antiguo. Antes de contar
con una GPU, comprueba su memoria y que el programa la soporta.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa la GPU para entrenar modelos y para ejecutar modelos medianos o grandes.
- Usa la CPU para modelos pequeños, para pruebas y cuando no tienes otra cosa.
- Aprovecha la NPU cuando una aplicación la soporte y quieras ahorrar batería.

**Cuándo no:**

- No elijas un portátil por su NPU para ejecutar modelos de lenguaje con Ollama u otros programas
  parecidos: hoy usan sobre todo la GPU y la CPU.
- No busques TPU fuera de la nube de Google.

## Resumen

- La CPU hace cualquier tarea con pocos núcleos muy versátiles.
- La GPU hace miles de operaciones iguales a la vez y lleva su propia memoria rápida: es el procesador
  principal de la IA.
- La TPU es el procesador de IA de Google, y solo está en su nube.
- La NPU ejecuta modelos pequeños con muy poco consumo en portátiles y móviles.
- Que un equipo tenga GPU no basta: hace falta memoria suficiente y software que la use.

## Siguiente lección

[Memoria y VRAM](03-memoria-y-vram.md)
