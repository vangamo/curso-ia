---
id: 02-04-08
titulo: "Docker Compose"
parte: 02
modulo: 04
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-04-07]
volatilidad: estable
revisado: 2026-12
---

# Docker Compose

## Qué vas a aprender

- Qué es Docker Compose y qué problema resuelve frente a varias órdenes `docker run`.
- Cómo se escribe un `compose.yaml`: servicios, imágenes, volúmenes, puertos y variables de entorno.
- Las órdenes del día a día: `up`, `ps`, `exec`, `logs` y `down`.

## La idea clave

Un programa real suele necesitar varios contenedores: el tuyo, una base de datos, un LLM local. Lanzarlos
con `docker run` exige recordar una orden larga para cada uno, con sus volúmenes, puertos y variables.
**[Docker Compose](../../glosario.md#d)** los describe todos en un fichero, `compose.yaml`, y los levanta
juntos con `docker compose up`. El fichero se guarda en el repositorio: cualquiera que lo clone arranca
el mismo entorno con la misma orden.

## Explicación

### Un fichero en lugar de muchas órdenes

Sin Compose, el entorno del curso serían dos órdenes así, más la creación de la red:

```bash
docker network create curso-red
docker run -d --name ollama --network curso-red -v modelos:/root/.ollama -p 127.0.0.1:11434:11434 ollama/ollama:0.40.22
docker run -d --name curso --network curso-red -v "$(pwd)/..:/curso" --env-file .env -e OLLAMA_HOST=http://ollama:11434 curso-ia-avanzada:local
```

Difícil de recordar, fácil de equivocarse y sin forma de compartirlo, salvo copiando las órdenes. Con
Compose, todo eso va en [`codigo/compose.yaml`](../../../codigo/compose.yaml):

```yaml
services:
  curso:
    build: .
    image: curso-ia-avanzada:local
    volumes:
      - ..:/curso
    env_file:
      - path: .env
        required: false
    environment:
      OLLAMA_HOST: http://ollama:11434
    depends_on:
      - ollama

  ollama:
    image: ollama/ollama:0.40.22
    volumes:
      - modelos:/root/.ollama
    ports:
      - "127.0.0.1:${OLLAMA_PORT:-11434}:11434"

volumes:
  modelos:
```

El fichero del curso lleva además comentarios que explican cada línea.

### Las partes del fichero

- **`services`** lista los contenedores. Cada servicio tiene un nombre, `curso` y `ollama`, que es también
  su nombre en la red: por eso `curso` llega a Ollama en `http://ollama:11434`.
- **`build`** dice dónde está el Dockerfile para construir la imagen; **`image`**, qué imagen usar o qué
  nombre darle a la construida.
- **`volumes`**, dentro de un servicio, monta carpetas del anfitrión o volúmenes. La ruta `..` es relativa
  a la carpeta del `compose.yaml`: el repositorio entero. Al final del fichero, **`volumes`** declara los
  volúmenes con nombre.
- **`ports`** publica puertos, como `-p`.
- **`env_file`** carga variables desde un fichero, y **`environment`** las define directamente. Si una
  variable está en los dos, gana `environment`. Con `required: false`, el servicio arranca aunque no
  tengas `.env`.
- **`depends_on`** hace que `ollama` arranque antes que `curso`.

`${OLLAMA_PORT:-11434}` es una **interpolación**: Compose sustituye la variable `OLLAMA_PORT` por su
valor, o por 11434 si no existe o está vacía. La busca en tu terminal y en el fichero `.env` de la
carpeta del proyecto, así que puedes fijarla una vez en `.env`, como explica `.env.example`.

### Las órdenes

Desde la carpeta del `compose.yaml`, `codigo/` en el curso:

```bash
docker compose up -d
```

```text
 Network codigo_default Creating
 Network codigo_default Created
 Container codigo-ollama-1 Creating
 Container codigo-ollama-1 Created
 Container codigo-curso-1 Creating
 Container codigo-curso-1 Created
 Container codigo-ollama-1 Starting
 Container codigo-ollama-1 Started
 Container codigo-curso-1 Starting
 Container codigo-curso-1 Started
```

`up` construye las imágenes que falten, crea la red y arranca los servicios, en el orden de
`depends_on`; `-d` los deja en segundo plano. Los nombres llevan delante el del proyecto, `codigo`, que es
el de la carpeta. Para ver cómo están:

```bash
docker compose ps
```

```text
SERVICE   IMAGE                     STATUS                  PORTS
curso     curso-ia-avanzada:local   Up Less than a second
ollama    ollama/ollama:0.40.22     Up 1 second             127.0.0.1:11435->11434/tcp
```

Esta salida es del equipo de pruebas, con `OLLAMA_PORT=11435`. Para ejecutar algo dentro de un servicio
en marcha, `exec`, con el nombre del servicio y la orden:

```bash
docker compose exec curso uv run pytest
docker compose exec ollama ollama list
```

`docker compose logs ollama` muestra lo que ha escrito Ollama, con `-f` para seguirlo en directo.
Y para pararlo todo:

```bash
docker compose down
```

`down` para y borra los contenedores y la red, pero **no** los volúmenes: los modelos descargados siguen
ahí la próxima vez. `docker compose down -v` borra también los volúmenes. Si cambias el Dockerfile o las
dependencias, `docker compose up -d --build` reconstruye la imagen antes de arrancar.

## Ejemplos

### En el proyecto conductor

En la práctica del módulo, todo el entorno del curso se maneja con estas órdenes: `up` para empezar a
trabajar, `exec` para ejecutar los programas y las pruebas de *El Bestiario*, y `down` al terminar.
Cualquier persona que clone el repositorio del curso tiene el mismo `compose.yaml` y, por tanto, el mismo
entorno.

### En el mundo real

En muchos equipos, el `README.md` de un proyecto empieza con "ejecuta `docker compose up`". El
`compose.yaml` levanta la aplicación, su base de datos, una caché y un servicio de correo falso para
pruebas. Una persona nueva tiene el entorno completo en minutos, sin instalar ninguno de esos
programas en su equipo.

### Contraejemplo o caso límite

`depends_on` solo espera a que el otro contenedor **arranque**, no a que esté **listo**. Ollama tarda un
momento en empezar a escuchar, y si el programa de `curso` lo consultara justo al arrancar, podría
fallar. En el entorno del curso no ocurre, porque los programas se lanzan después, a mano. Cuando hace
falta, Compose permite definir una comprobación de salud (`healthcheck`) y esperar a que pase. Y Compose
está pensado para un solo equipo: para varios servidores, con reinicios automáticos y escalado, se usan
orquestadores, que verás en la Parte VII:
[Despliegue e infraestructura](../../07-produccion-negocio/02-despliegue-e-infraestructura/README.md).

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa Compose en cuanto tengas más de un contenedor, o un solo contenedor con varias opciones.
- Guarda el `compose.yaml` en el repositorio, junto al Dockerfile.

**Cuándo no:**

- No pongas claves en el `compose.yaml`: usa `env_file` con un `.env` fuera de Git.
- No uses Compose para producción en varios servidores: para eso hay orquestadores.

## Resumen

- Compose describe varios contenedores, con sus volúmenes, puertos y variables, en `compose.yaml`.
- Cada servicio tiene un nombre, que es también su nombre en la red.
- `env_file` carga variables de un fichero; `environment` las define y tiene prioridad.
- `up -d` arranca, `ps` muestra el estado, `exec` ejecuta dentro, `logs` muestra la salida y `down` para y
  borra.
- `down` conserva los volúmenes; `down -v` los borra.

## Siguiente lección

[La GPU desde un contenedor](09-la-gpu-desde-un-contenedor.md)
