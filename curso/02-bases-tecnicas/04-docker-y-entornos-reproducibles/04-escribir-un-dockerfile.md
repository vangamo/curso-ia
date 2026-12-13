---
id: 02-04-04
titulo: "Escribir un Dockerfile"
parte: 02
modulo: 04
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-04-03]
volatilidad: estable
revisado: 2026-12
---

# Escribir un Dockerfile

## Qué vas a aprender

- Qué es un Dockerfile y las instrucciones básicas: `FROM`, `WORKDIR`, `COPY`, `RUN` y `CMD`.
- Cómo construir una imagen con `docker build` y ejecutarla.
- Cómo funciona la caché de capas y por qué el orden de las instrucciones importa.

## La idea clave

Un **[Dockerfile](../../glosario.md#d)** es la receta de una imagen: un fichero de texto con una
instrucción por línea, que parte de una imagen base y añade lo que tu programa necesita. `docker build`
lo lee y crea una capa por cada instrucción que cambia ficheros. Si una instrucción y todo lo anterior no
han cambiado, Docker reutiliza la capa de la vez anterior: es la **caché de capas**, y bien aprovechada
convierte una construcción de minutos en una de segundos.

## Explicación

### Un Dockerfile para tu Bestiario

En la práctica [Publica tu Bestiario en GitHub](../03-entorno-de-desarrollo/14-publica-tu-bestiario-en-github.md)
creaste el repositorio `mi-bestiario`, con un proyecto de uv y una búsqueda de texto en las fichas. Este
es un primer Dockerfile para él, en un fichero llamado `Dockerfile`, sin extensión, en la raíz del
proyecto:

```dockerfile
FROM python:3.15.3-slim-trixie
COPY --from=ghcr.io/astral-sh/uv:0.13.15 /uv /bin/uv
WORKDIR /app
COPY . .
RUN uv sync --locked
CMD ["uv", "run", "python", "buscar/search.py", "tesoro"]
```

Línea a línea:

- **`FROM`** elige la imagen base, la de Python oficial. Todo Dockerfile empieza con un `FROM`.
- **`COPY --from=`** copia un fichero desde otra imagen: aquí, el programa `uv` desde la imagen
  oficial de uv. Es la forma que recomienda uv para tenerlo en una imagen sin instalarlo.
- **`WORKDIR`** fija la carpeta de trabajo dentro de la imagen, `/app`, y la crea si no existe. Las
  instrucciones siguientes trabajan ahí, como si hubieras hecho `cd`.
- **`COPY . .`** copia la carpeta del proyecto, en tu equipo, a la carpeta de trabajo de la imagen.
- **`RUN`** ejecuta una orden durante la construcción y guarda el resultado en la imagen: aquí, instala
  las dependencias de `uv.lock` con `uv sync --locked`, que falla si el fichero de bloqueo no está al día.
- **`CMD`** dice qué ejecutar al arrancar un contenedor de la imagen. Se escribe como una lista, sin
  pasar por una *shell*.

La diferencia entre `RUN` y `CMD` es clave: `RUN` se ejecuta **al construir** la imagen, una vez; `CMD`,
**al arrancar** cada contenedor.

### Construir y ejecutar

Desde la carpeta del proyecto:

```bash
docker build -t mi-bestiario:v1 .
docker run --rm mi-bestiario:v1
```

`-t` da a la imagen un nombre y una etiqueta, y el punto final indica la carpeta del **contexto**: los
ficheros que Docker puede copiar con `COPY`. La salida de la construcción muestra cada paso:

```text
#6 [stage-0 1/5] FROM docker.io/library/python:3.15.3-slim-trixie@sha256:b70a7fb3...
#7 [stage-0 2/5] COPY --from=ghcr.io/astral-sh/uv:0.13.15 /uv /bin/uv
#8 [stage-0 3/5] WORKDIR /app
#9 [internal] load build context
#9 DONE 54.0s
#10 [stage-0 4/5] COPY . .
#11 [stage-0 5/5] RUN uv sync --locked
#11 DONE 8.0s
```

Y el contenedor ejecuta la búsqueda:

```text
cuelebre: rasgos: [vuelo, guarda-tesoros]
cuelebre: Gran serpiente alada que guarda tesoros en cuevas y fuentes.
2 coincidencias
```

Puedes sustituir la orden de `CMD` al arrancar, escribiéndola después de la imagen:
`docker run --rm mi-bestiario:v1 uv run python buscar/search.py nórdica`.

### La caché de capas

Cada instrucción que cambia ficheros crea una capa. Al volver a construir, Docker recorre las
instrucciones en orden y, para cada una, comprueba si puede reutilizar la capa anterior: la instrucción es
la misma, y en `COPY`, los ficheros copiados no han cambiado. En cuanto una capa cambia, **todas las
siguientes** se reconstruyen.

Con el Dockerfile anterior, si añades una línea al `README.md` y vuelves a construir:

```text
#8 [stage-0 2/5] COPY --from=ghcr.io/astral-sh/uv:0.13.15 /uv /bin/uv
#8 CACHED
#9 [stage-0 3/5] WORKDIR /app
#9 CACHED
#10 [stage-0 4/5] COPY . .
#10 DONE 2.0s
#11 [stage-0 5/5] RUN uv sync --locked
#11 DONE 7.2s
```

Las dos primeras capas salen de la caché (`CACHED`). Pero `COPY . .` copia también el README, que ha
cambiado, así que esa capa se rehace, y con ella la siguiente: **se vuelven a instalar todas las
dependencias** por cambiar una línea de texto. Aquí son 7 segundos; en un proyecto con PyTorch, pueden
ser varios minutos en cada construcción.

La solución es ordenar las instrucciones de lo que menos cambia a lo que más: primero copiar solo los
ficheros que definen las dependencias, instalarlas, y después copiar el resto del código. Es la primera
de las buenas prácticas de la próxima lección.

### Otras instrucciones

- **`ENV`** define variables de entorno dentro de la imagen, como `ENV PYTHONUNBUFFERED=1`.
- **`USER`** cambia el usuario con el que se ejecutan las instrucciones siguientes y el contenedor.
- **`EXPOSE`** documenta qué puerto usa el programa; no lo publica, como verás en la lección
  [Redes y puertos](07-redes-y-puertos.md).
- **`ENTRYPOINT`** fija el programa que se ejecuta siempre; `CMD` le da entonces los argumentos por
  defecto.

## Ejemplos

### En el proyecto conductor

El curso tiene su propio Dockerfile, en
[`codigo/Dockerfile`](../../../codigo/Dockerfile). Es más largo que este, porque aplica todas las
buenas prácticas de la próxima lección, pero usa las mismas instrucciones. Léelo después de la lección 05:
cada línea lleva un comentario que explica por qué está ahí.

### En el mundo real

Un equipo publica una herramienta interna de limpieza de datos como imagen. Quien la necesita no instala
Python ni bibliotecas: ejecuta `docker run` con la imagen y la carpeta de datos. Cuando el equipo
publica una versión nueva, construye la imagen con otra etiqueta, y cada persona decide cuándo
actualizar.

### Contraejemplo o caso límite

La primera construcción de este Dockerfile tardó 54 segundos solo en preparar el contexto, antes de
copiar nada. El motivo: `COPY . .` envía a Docker toda la carpeta, incluido el entorno virtual `.venv`
del equipo, de 150 MB, que dentro del contenedor no sirve para nada porque es de otro sistema operativo.
Y con él viajan otros ficheros que no deberían, como `.env`. La próxima lección lo resuelve con
`.dockerignore`.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Escribe un Dockerfile para cualquier programa que deban ejecutar otras personas o un servidor.
- Construye y prueba la imagen en tu equipo antes de compartirla.

**Cuándo no:**

- No instales nada a mano dentro de un contenedor para "arreglarlo": añádelo al Dockerfile.
- No pongas instrucciones que cambian a menudo antes que las lentas que cambian poco.

## Resumen

- Un Dockerfile es la receta de una imagen, con una instrucción por línea.
- `FROM` elige la base, `WORKDIR` la carpeta, `COPY` copia ficheros, `RUN` ejecuta al construir y `CMD`
  al arrancar.
- `docker build -t nombre:etiqueta .` construye la imagen con la carpeta actual como contexto.
- La caché reutiliza las capas que no cambian, pero al cambiar una se rehacen todas las siguientes.
- Ordena las instrucciones de lo que menos cambia a lo que más.

## Siguiente lección

[Buenas prácticas de Dockerfile](05-buenas-practicas-de-dockerfile.md)
