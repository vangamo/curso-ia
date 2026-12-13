---
id: 02-04-07
titulo: "Redes y puertos"
parte: 02
modulo: 04
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-04-06, 02-03-10]
volatilidad: estable
revisado: 2026-12
---

# Redes y puertos

## Qué vas a aprender

- Qué es un puerto y cómo se publica el de un contenedor para usarlo desde tu equipo.
- Cómo se comunican dos contenedores por su nombre.
- Por qué `localhost` dentro de un contenedor no es tu equipo.

## La idea clave

Un programa que ofrece un servicio por la red, como Ollama, escucha en un **[puerto](../../glosario.md#p)**,
un número que distingue los servicios de un mismo equipo. Cada contenedor tiene su propia red aislada:
para llegar a su puerto desde tu equipo hay que **publicarlo**, y para que dos contenedores se hablen,
basta con que estén en la misma red de Docker, donde se encuentran **por su nombre**. Dentro de un
contenedor, `localhost` es el propio contenedor.

## Explicación

### Puertos

Una dirección como `http://localhost:11434` tiene dos partes: el equipo, `localhost`, que siempre
significa "este mismo equipo", y el **puerto**, 11434. Un equipo tiene miles de puertos, y cada servicio
escucha en uno: los servidores web, en el 80 o el 443; Ollama, en el 11434. Dos programas no pueden
escuchar en el mismo puerto a la vez.

### Publicar un puerto

Un contenedor tiene su propia red. Ollama escucha en el puerto 11434 **del contenedor**, que no es el de
tu equipo. Para usarlo desde fuera, se publica con `-p puerto_del_equipo:puerto_del_contenedor`:

```bash
docker run -d --name ollama -p 127.0.0.1:11434:11434 ollama/ollama:0.40.22
```

Ahora, una petición a `http://localhost:11434` en tu equipo llega a Ollama dentro del contenedor. El
`127.0.0.1:` delante hace que el puerto solo sea accesible desde tu equipo. Sin él, Docker lo publica en
todas las interfaces de red, y cualquiera en tu misma red, como la wifi de una cafetería, podría usar tu
Ollama.

Los dos números no tienen por qué coincidir. Con `-p 127.0.0.1:11435:11434`, Ollama se usa desde tu
equipo en el 11435, y dentro del contenedor sigue en el 11434.

### Cuando el puerto está ocupado

Al montar el entorno del curso en el equipo de pruebas, Docker dio este error:

```text
Error response from daemon: ports are not available: exposing port TCP 127.0.0.1:11434 -> 127.0.0.1:0: listen tcp4 127.0.0.1:11434: bind: Solo se permite un uso de cada dirección de socket (protocolo/dirección de red/puerto)
```

El equipo ya tenía Ollama instalado directamente, escuchando en el 11434. La solución es publicar el del
contenedor en otro puerto del equipo. En el entorno del curso se elige con la variable `OLLAMA_PORT`:

```bash
OLLAMA_PORT=11435 docker compose up -d
```

En PowerShell, primero `$env:OLLAMA_PORT = "11435"` y después `docker compose up -d`.

### Comunicar contenedores

Los contenedores que están en la misma **red** de Docker se ven entre sí, y cada uno se puede encontrar
por su nombre, como si fuera un equipo de la red. Compose crea una red para cada proyecto y mete en ella
todos sus servicios, así que el servicio `curso` llega a Ollama en `http://ollama:11434`. Para eso no hace
falta publicar ningún puerto: publicar solo sirve para llegar desde fuera de Docker.

```mermaid
flowchart LR
    subgraph Equipo["Tu equipo"]
        N["Navegador o programa<br/>localhost:11435"]
        subgraph Red["Red de Docker: codigo_default"]
            C["Contenedor curso<br/>(Python)"]
            O["Contenedor ollama<br/>puerto 11434"]
        end
    end
    C -- "http://ollama:11434" --> O
    N -- "puerto publicado 11435 → 11434" --> O
```

### `localhost` no es tu equipo

El error más común: dentro de un contenedor, `localhost` es **el propio contenedor**. Desde el servicio
`curso` del entorno, con salidas reales:

```text
http://localhost:11434/api/version -> ConnectError [Errno 111] Connection refused
http://ollama:11434/api/version -> {"version":"0.40.22"}
```

En el contenedor `curso` no hay nada escuchando en el 11434: Ollama está en otro contenedor. Por eso el
`compose.yaml` del curso define `OLLAMA_HOST: http://ollama:11434` para el servicio `curso`, y la capa de
proveedores usa esa variable para encontrar el modelo.

Si lo que quieres es llegar desde un contenedor a un servicio de tu equipo, como el Ollama instalado
fuera de Docker, Docker Desktop ofrece el nombre especial `host.docker.internal`.

## Ejemplos

### En el proyecto conductor

En la práctica del módulo, el programa de Python del contenedor `curso` consulta el modelo en
`http://ollama:11434`, por la red interna. El puerto publicado en tu equipo sirve para otra cosa: usar
el mismo Ollama desde programas que ejecutas fuera de Docker, con `OLLAMA_HOST=http://localhost:11434`
en tu `.env`.

### En el mundo real

Una aplicación web de una empresa tiene tres contenedores: la web, una API y una base de datos. Solo la
web publica un puerto, el 443, hacia internet. La API y la base de datos se comunican con ella por la red
interna, por su nombre, y no son accesibles desde fuera. Así, la base de datos no queda expuesta aunque
alguien conozca su puerto.

### Contraejemplo o caso límite

Publicar un puerto sin `127.0.0.1:` delante, como `-p 11434:11434`, es cómodo y aparece en muchos
tutoriales, pero expone el servicio a toda la red local. Con Ollama, cualquiera en tu red podría usar tu
equipo para generar texto o descargar modelos. En un servidor con IP pública, a todo internet. Publica
solo en `127.0.0.1` salvo que de verdad necesites acceso desde otros equipos.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Publica un puerto, en `127.0.0.1`, cuando necesites usar el servicio desde fuera de Docker.
- Usa el nombre del servicio para que los contenedores se comuniquen entre sí.

**Cuándo no:**

- No publiques puertos de servicios que solo usan otros contenedores, como una base de datos.
- No uses `localhost` dentro de un contenedor para llegar a otro contenedor.

## Resumen

- Un puerto distingue los servicios de un equipo; dos programas no pueden usar el mismo.
- `-p 127.0.0.1:equipo:contenedor` publica un puerto solo para tu equipo.
- Los contenedores de una misma red se encuentran por su nombre, sin publicar puertos.
- Dentro de un contenedor, `localhost` es el propio contenedor.
- Si un puerto está ocupado, publica en otro: en el entorno del curso, con `OLLAMA_PORT`.

## Siguiente lección

[Docker Compose](08-docker-compose.md)
