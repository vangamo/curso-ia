---
id: 02-04-09
titulo: "La GPU desde un contenedor"
parte: 02
modulo: 04
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [02-04-08]
volatilidad: volatil
revisado: 2026-12
---

# La GPU desde un contenedor

## Qué vas a aprender

- Por qué un contenedor no ve la GPU del equipo si no se le da acceso.
- Cómo dar una GPU de NVIDIA a un contenedor en Linux y en Windows, y qué pasa con AMD y con los Mac.
- Qué hacer si tu equipo no tiene una GPU compatible, y qué cambia frente a usarla.

## La idea clave

Una **[GPU](../../glosario.md#g)** acelera mucho los modelos de IA, pero un contenedor, aislado del
hardware, no la ve por defecto. Con una GPU de NVIDIA, en Linux o en Windows con WSL 2, se le da acceso
con una opción al arrancarlo. Con AMD hay una imagen específica, solo en Linux. En un Mac, los
contenedores no pueden usar la GPU. Y sin GPU compatible, todo funciona en la CPU, solo que más despacio:
es la situación de muchos portátiles, y la práctica del módulo está pensada para ella.

## Explicación

### Por qué el contenedor no la ve

El contenedor comparte el núcleo del anfitrión, pero solo ve los dispositivos que Docker le deja ver.
Para usar una GPU de NVIDIA, además, el programa necesita el **controlador** de la GPU, que está instalado
en el anfitrión, no en la imagen. Una herramienta de NVIDIA se encarga de las dos cosas al arrancar el
contenedor: le da acceso al dispositivo y le monta las bibliotecas del controlador.

Por qué las GPU son tan importantes para la IA, y cuánta memoria necesita un modelo, lo verás en el
próximo módulo, [Hardware y arquitectura](../05-hardware-y-arquitectura/README.md).

### NVIDIA en Linux

Datos comprobados en diciembre de 2026, en la documentación de NVIDIA, Docker y Ollama.

1. Instala el controlador de NVIDIA de tu distribución. Comprueba que funciona con `nvidia-smi`, que
   lista las GPU.
2. Instala el **NVIDIA Container Toolkit** siguiendo la guía de
   [docs.nvidia.com/datacenter/cloud-native/container-toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html),
   y configura Docker para usarlo con `sudo nvidia-ctk runtime configure --runtime=docker` y reiniciando
   Docker.
3. Arranca el contenedor con `--gpus all`.

### NVIDIA en Windows

Docker Desktop con WSL 2 ya incluye el soporte: basta con tener el controlador de NVIDIA para Windows
actualizado. No se instala nada dentro de WSL. Es la configuración del equipo de pruebas del curso. Sin
`--gpus`, el contenedor no encuentra ni la orden `nvidia-smi`; con ella, ve la GPU:

```bash
docker run --rm --gpus all --entrypoint nvidia-smi ollama/ollama:0.40.22 --query-gpu=name,memory.total,driver_version --format=csv
```

```text
name, memory.total [MiB], driver_version
NVIDIA GeForce MX250, 2048 MiB, 512.89
```

### En Compose

En un `compose.yaml`, la GPU se pide en el servicio con `deploy.resources.reservations.devices`. El curso
lo tiene en un fichero aparte,
[`codigo/compose.gpu.yaml`](../../../codigo/compose.gpu.yaml), para no obligar a nadie a tener una GPU:

```yaml
services:
  ollama:
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: all
              capabilities: [gpu]
```

Se combina con el principal al arrancar:

```bash
docker compose -f compose.yaml -f compose.gpu.yaml up -d
```

Compose une los dos ficheros: el segundo añade la GPU al servicio `ollama` del primero.

### Que el contenedor vea la GPU no basta

Con ese fichero, el contenedor de Ollama del equipo de pruebas veía la MX250, pero Ollama la descartó y
siguió usando la CPU: su registro decía `inference compute id=cpu`. La documentación de Ollama da el
motivo: admite GPU de NVIDIA con capacidad de cómputo 5.0 o superior, pero las de capacidad 5.0 a 6.2,
como la MX250, que es la 6.1, necesitan un controlador 570 o posterior, y el del equipo era el 512.

Cada programa tiene sus requisitos: una versión mínima del controlador, una generación de GPU y bastante
memoria de vídeo. Una GPU de 2 GB, además, apenas tiene sitio para un modelo pequeño. Comprueba siempre
el registro del programa, no solo que el contenedor vea la GPU. En Ollama, `ollama ps` muestra en la
columna `PROCESSOR` si el modelo está en la GPU o en la CPU.

### AMD

Ollama publica una imagen específica para GPU de AMD, con la etiqueta `rocm`. Solo funciona en Linux, y
en lugar de `--gpus` se le pasan dos dispositivos del sistema:

```bash
docker run -d --device /dev/kfd --device /dev/dri -v modelos:/root/.ollama ollama/ollama:rocm
```

Comprueba en la documentación de Ollama si tu modelo de GPU está admitido.

### Mac

En un Mac, la GPU de los chips de Apple se usa a través de **Metal**, la interfaz gráfica de Apple, y la
máquina virtual de Docker no tiene acceso a ella: un contenedor en un Mac funciona siempre en CPU. Si
quieres que el LLM use la GPU, instala Ollama directamente en macOS, fuera de Docker, y deja en el
contenedor solo el servicio de Python, que llega a él con `OLLAMA_HOST=http://host.docker.internal:11434`.
Docker Desktop ofrece además su propio sistema para ejecutar modelos en el Mac fuera de los contenedores,
que no usa el curso.

### Sin GPU

La práctica del módulo funciona en CPU con un modelo pequeño. En el equipo de pruebas, un portátil sin
GPU utilizable en el que Docker disponía de 7,7 GB de RAM:

- El modelo de 1,7 miles de millones de parámetros ocupa 1,1 GB en disco, y el contenedor de Ollama
  usaba entre 1,4 y 2,4 GB de RAM con él cargado.
- La primera respuesta, que incluye cargar el modelo en memoria, tardó casi tres minutos; las siguientes,
  entre 40 y 90 segundos.

Con una GPU compatible, el mismo modelo responde en pocos segundos. Lo que cambia es la **velocidad**, no
el resultado: el modelo es el mismo. Por eso, en un equipo sin GPU, los modelos grandes no son una opción
práctica; los verás en la Parte V, Módulo 8,
[Modelos abiertos, locales y pequeños](../../05-ia-generativa/08-modelos-abiertos-locales-y-pequenos/README.md).

## Ejemplos

### En el proyecto conductor

En la práctica, si tienes una GPU de NVIDIA compatible y Docker en Linux o en Windows, arrancas el entorno
del curso con `compose.gpu.yaml` y el agente de *El Bestiario* responde en segundos. Si no la tienes,
arrancas solo con `compose.yaml` y obtienes las mismas respuestas, con más paciencia. En un Mac,
instalas Ollama fuera de Docker.

### En el mundo real

Un equipo de investigación comparte un servidor con cuatro GPU. Cada persona arranca sus contenedores
pidiendo solo una, con `--gpus '"device=2"'` o el campo `device_ids` de Compose, para no interferir con
las demás. La imagen de cada proyecto lleva las bibliotecas de cálculo, y el servidor solo necesita el
controlador y el NVIDIA Container Toolkit.

### Contraejemplo o caso límite

Tener una GPU de NVIDIA no garantiza poder usarla. En el equipo de pruebas había una, el contenedor la
veía, y aun así el modelo se ejecutó en CPU por la versión del controlador. Actualizar el controlador
podría resolverlo, pero con 2 GB de memoria de vídeo la ganancia sería pequeña. Antes de dedicar una tarde
a configurar una GPU, comprueba si cumple los requisitos y si tiene memoria suficiente para el modelo.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Da la GPU a un contenedor cuando la tengas, sea compatible y el modelo quepa en su memoria.
- Comprueba con `ollama ps`, o con el registro del programa, que de verdad se usa.

**Cuándo no:**

- En un Mac, no intentes dar la GPU a un contenedor: ejecuta el modelo fuera de Docker.
- No uses la GPU en servidores compartidos sin limitar a cuál accede cada contenedor.

## Resumen

- Un contenedor no ve la GPU salvo que se le dé acceso, y el controlador vive en el anfitrión.
- Con NVIDIA: NVIDIA Container Toolkit en Linux, o Docker Desktop con WSL 2 en Windows, y `--gpus all`.
- En Compose, la GPU se pide en `deploy.resources.reservations.devices`; el curso lo tiene en
  `compose.gpu.yaml`.
- AMD usa la imagen `rocm` de Ollama en Linux; en un Mac, los contenedores no usan la GPU.
- Sin GPU, todo funciona en CPU, más despacio: en la práctica, de 40 a 90 segundos por
  respuesta.

## Siguiente lección

[Reproducibilidad: versiones, semillas y determinismo](10-reproducibilidad-versiones-semillas-y-determinismo.md)
