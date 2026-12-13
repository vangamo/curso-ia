---
id: 02-04-02
titulo: "Imágenes y contenedores"
parte: 02
modulo: 04
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-04-01]
volatilidad: estable
revisado: 2026-12
---

# Imágenes y contenedores

## Qué vas a aprender

- Qué es una imagen, qué es un contenedor y en qué se diferencian.
- Qué son las capas de una imagen y para qué sirve un registro.
- Las primeras órdenes de Docker: `run`, `ps`, `stop` y `rm`.

## La idea clave

Una **[imagen](../../glosario.md#i)** es una plantilla de solo lectura: los ficheros de un sistema
mínimo, las bibliotecas y el programa, listos para ejecutarse. Un
**[contenedor](../../glosario.md#c)** es una imagen en marcha: un proceso aislado que arranca a partir
de la imagen y tiene su propia capa donde escribir. De una imagen puedes arrancar muchos contenedores,
como de una receta salen muchos platos. Las imágenes se guardan y se comparten en un **[registro](../../glosario.md#r)**.

## Explicación

### Imagen y contenedor

La comparación más útil es la de la programación orientada a objetos que viste en la lección
[Clases y objetos](../01-python-para-ia/13-clases-y-objetos.md): la imagen es la clase y el contenedor,
un objeto creado a partir de ella.

- **La imagen** no cambia. Contiene todo lo necesario para ejecutar un programa: los ficheros de un
  sistema Linux mínimo, Python, las bibliotecas y tu código, y una orden que dice qué ejecutar al
  arrancar.
- **El contenedor** es una ejecución de esa imagen. Docker le añade una capa propia donde escribir:
  si el programa crea o modifica un fichero, el cambio va a esa capa, no a la imagen. Al borrar el
  contenedor, esa capa desaparece con él.

![Una imagen, a la izquierda, como una pila de capas de solo lectura: el sistema base, Python, las bibliotecas y el código. De ella salen tres flechas hacia tres contenedores, a la derecha. Cada contenedor tiene la misma pila de capas, compartida con la imagen, y encima una capa propia de escritura, distinta en cada uno.](img/02-imagen-contenedor.svg)

### Capas

Una imagen no es un bloque único, sino una pila de **capas**. Cada capa contiene los ficheros que
añadió un paso de su construcción: una capa con el sistema base, otra con Python, otra con las
bibliotecas, otra con tu código. Esto tiene dos ventajas:

- **Se comparten.** Si diez imágenes parten del mismo sistema base, esa capa se descarga y se guarda
  una sola vez. Los contenedores de una misma imagen también comparten todas sus capas; solo la capa de
  escritura es de cada uno.
- **Se reutilizan al construir.** Si cambias solo tu código, Docker reconstruye la capa del código y
  reutiliza las demás. Lo verás en la lección [Escribir un Dockerfile](04-escribir-un-dockerfile.md).

### Registros

Un **registro** es un servidor que guarda imágenes para descargarlas, como un repositorio remoto de Git
pero de imágenes. El más usado es Docker Hub, donde están las imágenes oficiales de Python, de Ollama
y de miles de programas más. Hay otros, como el de GitHub, `ghcr.io`, y cada nube tiene el suyo. Las
empresas suelen tener uno privado.

El nombre de una imagen dice de dónde viene y qué versión es:

```text
python:3.15.3-slim-trixie
ghcr.io/astral-sh/uv:0.13.15
```

La parte antes de los dos puntos es el nombre, con el registro delante si no es Docker Hub. La de
después es la **etiqueta**, normalmente la versión. `3.15.3-slim-trixie` es Python 3.15.3 en una versión
reducida (*slim*) de Debian 13, llamada *trixie*. Si no pones etiqueta, Docker usa `latest`, que no es
una versión fija: cambia cada vez que se publica una nueva.

### Las primeras órdenes

Para seguir esta lección necesitas Docker instalado; lo harás en la próxima lección,
[Docker y sus alternativas hoy](03-docker-y-sus-alternativas-hoy.md). Las salidas son reales.

`docker run` arranca un contenedor a partir de una imagen. Si la imagen no está en tu equipo, la
descarga antes. Este contenedor ejecuta una línea de Python y termina:

```bash
docker run --rm python:3.15.3-slim-trixie python -c "import platform; print('Hola desde', platform.system(), platform.release())"
```

```text
Hola desde Linux 6.18.58.1-microsoft-standard-WSL2
```

El programa se ejecutó en Linux aunque el equipo de la prueba es Windows. `--rm` borra el contenedor al
terminar.

Un contenedor puede quedarse en marcha. Con `-d` arranca en segundo plano, y `--name` le da un nombre:

```bash
docker run -d --name prueba python:3.15.3-slim-trixie sleep 600
docker ps
```

```text
CONTAINER ID   IMAGE                       STATUS                  NAMES
6fef4fb37dcc   python:3.15.3-slim-trixie   Up Less than a second   prueba
```

`docker ps` lista los contenedores en marcha. Para pararlo y borrarlo:

```bash
docker stop prueba
docker ps -a
docker rm prueba
```

```text
CONTAINER ID   IMAGE                       STATUS                                NAMES
6fef4fb37dcc   python:3.15.3-slim-trixie   Exited (137) Less than a second ago   prueba
```

`docker ps -a` muestra también los contenedores parados, que siguen ocupando espacio hasta que los
borras con `docker rm`. Y `docker image ls` lista las imágenes descargadas, con su tamaño:

```text
REPOSITORY              TAG                  SIZE
curso-ia-avanzada       local                1.02GB
ollama/ollama           0.40.22              8.56GB
python                  3.15.3-slim-trixie   219MB
```

`docker image rm` borra una imagen que ya no usas.

## Ejemplos

### En el proyecto conductor

En la práctica del módulo usarás dos imágenes: la del proyecto de Python del curso, que construirás
tú, y la oficial de Ollama, que descargarás del registro. De cada una arrancarás un contenedor. Si un día
algo se estropea dentro de un contenedor, lo borras y arrancas otro igual desde la imagen, en segundos.

### En el mundo real

Una tienda en línea recibe diez veces más visitas en el Black Friday. Su aplicación está en una imagen, y
el sistema que la gestiona arranca veinte contenedores de esa imagen en lugar de dos, todos idénticos.
Al terminar la campaña, los para. Gestionar muchos contenedores en varios servidores es la
**orquestación**, que verás en la Parte VII:
[Despliegue e infraestructura](../../07-produccion-negocio/02-despliegue-e-infraestructura/README.md).

### Contraejemplo o caso límite

Los cambios dentro de un contenedor no son permanentes. Si entras en un contenedor, instalas una
biblioteca a mano y guardas unos ficheros, todo eso vive en su capa de escritura: al borrar el
contenedor, desaparece, y un contenedor nuevo de la misma imagen no lo tendrá. Lo que debe estar
siempre va en la imagen, a través del Dockerfile; y los datos que deben sobrevivir, en un volumen, como
verás en la lección [Volúmenes](06-volumenes.md).

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa imágenes oficiales o de fuentes conocidas, con una etiqueta de versión concreta.
- Borra con `--rm` los contenedores que solo ejecutan una orden y terminan.

**Cuándo no:**

- No uses imágenes de origen desconocido: ejecutan código en tu equipo.
- No guardes nada importante solo dentro de un contenedor.

## Resumen

- Una imagen es una plantilla de solo lectura; un contenedor, una ejecución de ella con su capa de
  escritura.
- Las imágenes son pilas de capas que se comparten y se reutilizan.
- Un registro guarda imágenes; su nombre lleva una etiqueta, normalmente la versión.
- `docker run` arranca un contenedor, `docker ps` los lista, `docker stop` los para y `docker rm` los
  borra.
- Lo que cambia dentro de un contenedor se pierde al borrarlo.

## Siguiente lección

[Docker y sus alternativas hoy](03-docker-y-sus-alternativas-hoy.md)
