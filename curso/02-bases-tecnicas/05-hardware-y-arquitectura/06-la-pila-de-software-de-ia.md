---
id: 02-05-06
titulo: "La pila de software de IA"
parte: 02
modulo: 05
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-05-02, 02-04-09]
volatilidad: estable
revisado: 2026-12
---

# La pila de software de IA

## Qué vas a aprender

- Qué capas de software hay entre tu programa y la GPU.
- Qué hace cada una: controlador, plataforma de cálculo, *framework* y motor de inferencia.
- Dónde encaja Ollama y por qué una GPU puede no servir aunque esté instalada.

## La idea clave

Tu programa no habla directamente con la GPU. Entre los dos hay una **pila** de capas de software, cada
una construida sobre la de debajo: el controlador, la plataforma de cálculo del fabricante, los
*frameworks* y los motores de inferencia. Para que un modelo use la GPU, todas las capas tienen que
encajar entre sí. Cuando algo falla, casi siempre es porque una capa no es compatible con la de al lado.

## Explicación

### Las capas

De abajo arriba:

```mermaid
flowchart BT
    hw["Hardware: CPU, GPU"]
    drv["Controlador de la GPU"]
    plat["Plataforma de cálculo: CUDA, ROCm, Metal"]
    fw["Frameworks: PyTorch, JAX"]
    eng["Motores de inferencia: llama.cpp, vLLM"]
    app["Servidor y API: Ollama"]
    prog["Tu programa: comun/llm.py"]
    hw --> drv --> plat --> fw --> eng --> app --> prog
```

**El controlador.** El **[controlador](../../glosario.md#c)** (*driver*) es el programa del sistema
operativo que sabe hablar con un dispositivo concreto. El de la GPU lo instala el fabricante, y cada
versión soporta unas GPU y unas versiones de las capas de encima. En
[La GPU desde un contenedor](../04-docker-y-entornos-reproducibles/09-la-gpu-desde-un-contenedor.md)
viste que el controlador se queda en el anfitrión: el contenedor lo toma prestado.

**La plataforma de cálculo.** Encima del controlador, cada fabricante ofrece una plataforma para que los
programas usen la GPU para calcular, no solo para dibujar. La más extendida es
**[CUDA](../../glosario.md#c)**, de NVIDIA, que existe desde 2007 y con la que se ha construido casi todo
el software de IA. AMD tiene ROCm, y Apple, Metal. Cada plataforma incluye bibliotecas con las operaciones
básicas ya optimizadas, como multiplicar matrices.

**Los *frameworks*.** Un **[*framework*](../../glosario.md#f)** de IA es una biblioteca para construir,
entrenar y ejecutar modelos sin escribir el código de la GPU. Ofrece las operaciones con matrices, el
cálculo automático de gradientes y las capas de las redes neuronales, y por debajo llama a CUDA o a la
plataforma que toque. El más usado es PyTorch, publicado en 2016. Es como NumPy, pero capaz de calcular
en la GPU y de calcular los gradientes por ti. Lo usarás en la Parte IV.

**Los motores de inferencia.** Un **[motor de inferencia](../../glosario.md#m)** es un programa
especializado en una sola cosa: ejecutar modelos ya entrenados lo más deprisa posible. No sirve para
entrenar, pero aprovecha mejor la memoria y el hardware para usar un modelo. Algunos están pensados para
un equipo personal, como llama.cpp, que funciona con CPU y GPU de cualquier fabricante; otros, como vLLM,
para servidores que atienden a muchos usuarios a la vez.

**El servidor.** Encima, un programa carga los modelos, los descarga de un registro y ofrece una API
HTTP. Es lo que hace Ollama.

### Dónde encaja Ollama

Ollama no ejecuta los modelos por sí mismo: usa por debajo un motor de inferencia y añade la gestión de
modelos y la API que usaste en el Módulo 4. Con el modelo cargado, `ollama ps` lo dice en la columna
`RUNNER`:

```text
NAME         ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL
lfm3:1.7b    6adbd51f10db    1.2 GB    100% CPU     4096       llamacpp    4 minutes from now
```

El modelo lo ejecuta llama.cpp, en la CPU. Tu programa, a su vez, no sabe nada de todo esto: la capa de
proveedores del curso, [`comun/llm.py`](../../../codigo/comun/llm.py), hace una petición HTTP a Ollama y
recibe el texto. Es la misma petición tanto si debajo hay una GPU de centro de datos como si hay la CPU de
un portátil.

### Por qué las capas tienen que encajar

Cada capa exige versiones concretas de la de debajo:

- Una versión de PyTorch se publica compilada para unas versiones de CUDA.
- Una versión de CUDA necesita un controlador de una versión mínima.
- Un controlador soporta unas generaciones de GPU, y deja de soportar las más antiguas.

Si una pieza no encaja, el programa no falla con un error claro: muchas veces, simplemente, no usa la GPU
y calcula en la CPU, mucho más despacio. Por eso, cuando un modelo va lento, lo primero es comprobar en
qué procesador se está ejecutando.

Esa es otra razón para usar contenedores: la imagen fija las capas de arriba, el *framework* y el motor,
con versiones que encajan entre sí. Solo el controlador queda fuera, en el anfitrión.

### Fuera de NVIDIA

CUDA solo funciona con GPU de NVIDIA, y esa ventaja de software es una de las razones de su dominio. Las
alternativas avanzan: PyTorch funciona con ROCm en GPU de AMD y con Metal en los Mac, y llama.cpp funciona
con GPU de casi cualquier fabricante. Pero muchas herramientas aparecen primero, o solo, para CUDA.

## Ejemplos

### En el proyecto conductor

En el Módulo 4, la GPU del portátil de pruebas era visible dentro del contenedor: `nvidia-smi` la
mostraba. Aun así, Ollama ejecutaba el modelo en la CPU. El fallo estaba en el encaje de dos capas: el
controlador instalado era más antiguo que la versión mínima que exige Ollama para esa generación de GPU.
La GPU, el contenedor y el programa funcionaban; el controlador no encajaba con el motor.

### En el mundo real

Un equipo de datos actualiza PyTorch en su servidor y, desde ese día, los entrenamientos tardan diez veces
más. La versión nueva estaba compilada para una CUDA que el controlador del servidor no soportaba, y
PyTorch calculaba en la CPU sin avisar. Lo detectan comprobando si PyTorch ve la GPU. Desde entonces,
fijan en una imagen las versiones de PyTorch y CUDA, y anotan el controlador mínimo.

### Contraejemplo o caso límite

Si usas un modelo a través de la API de un proveedor, toda esta pila es suya. Tu programa solo ve la capa
de arriba: una petición HTTP y una respuesta. No tienes que instalar controladores ni elegir versiones de
CUDA. Es una de las razones para empezar por una API, como verás en [Local o en la nube](10-local-o-en-la-nube.md).

## Cuándo sí / cuándo no

**Cuándo sí:**

- Comprueba en qué procesador se ejecuta un modelo cuando vaya más lento de lo esperado.
- Usa un motor de inferencia, directamente o a través de un programa como Ollama, para ejecutar modelos
  ya entrenados.
- Usa un *framework* como PyTorch para entrenar o para trabajar con las piezas del modelo.

**Cuándo no:**

- No mezcles versiones de PyTorch y CUDA a mano si puedes partir de una imagen que ya las trae juntas.
- No necesitas nada de esta pila si usas modelos a través de una API.

## Resumen

- Entre tu programa y la GPU hay capas: controlador, plataforma de cálculo, *framework*, motor de
  inferencia y servidor.
- CUDA es la plataforma de NVIDIA, sobre la que se ha construido casi todo el software de IA.
- PyTorch es el *framework* más usado para entrenar; llama.cpp y vLLM son motores de inferencia.
- Ollama es un servidor que usa por debajo el motor llama.cpp.
- Si dos capas no encajan, el modelo suele acabar en la CPU sin avisar.

## Siguiente lección

[El hardware de IA hoy](07-el-hardware-de-ia-hoy.md)
