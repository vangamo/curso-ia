---
id: 02-04-11
titulo: "Tu entorno del curso con un LLM local"
parte: 02
modulo: 04
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [02-04-08, 02-04-09, 02-04-10, 02-01-22]
volatilidad: volatil
revisado: 2026-12
---

# Tu entorno del curso con un LLM local

## Qué vas a aprender

- A levantar con Docker Compose el entorno del curso: el proyecto de Python en un contenedor y un LLM
  local en otro.
- A consultar el modelo local desde Python con el código común del curso, y a comparar sus respuestas con
  las de un proveedor en la nube.
- A ejecutar las pruebas dentro del contenedor, en un entorno igual para todo el mundo.

**Tiempo estimado:** entre una hora y una hora y media, más las descargas: unos 10 GB la primera vez.

**Qué necesitas:** Docker instalado, como en la lección
[Docker y sus alternativas hoy](03-docker-y-sus-alternativas-hoy.md); **8 GB de RAM** como mínimo; y unos
12 GB libres en disco. No hace falta GPU ni clave de ningún proveedor, aunque con una clave podrás
comparar.

## La idea clave

El entorno del curso son dos ficheros que ya están en `codigo/`: el
[`Dockerfile`](../../../codigo/Dockerfile), que construye la imagen con Python y todas las dependencias,
y el [`compose.yaml`](../../../codigo/compose.yaml), que la arranca junto a Ollama. En esta práctica los
pones en marcha, descargas un modelo pequeño que funciona en CPU, lo consultas desde Python y repites la
práctica del Módulo 1 en local. A partir de aquí, puedes usar este entorno en el resto del curso.

## Explicación

Todas las órdenes se ejecutan desde la carpeta `codigo/`. Las salidas son las del equipo de pruebas, un
portátil con Windows y sin GPU utilizable, en el que Docker disponía de 7,7 GB de RAM.

### Paso 1: el servicio de Python

Lee el `Dockerfile` del curso. Reconocerás las siete prácticas de la lección
[Buenas prácticas de Dockerfile](05-buenas-practicas-de-dockerfile.md): imagen *slim*, versiones fijas,
dos etapas, dependencias antes que el código, un usuario sin privilegios y ningún secreto, gracias al
`.dockerignore`. Construye la imagen:

```bash
docker compose build
```

La primera vez tarda unos minutos, porque descarga la imagen de Python e instala todas las dependencias
del curso. La imagen resultante ocupa alrededor de 1 GB. Si cambias `pyproject.toml` o `uv.lock`, por
ejemplo al añadir una dependencia en una parte posterior del curso, vuelve a construirla.

### Paso 2: el servicio del LLM local

El servicio `ollama` usa la imagen oficial de Ollama, que ocupa unos 8,5 GB en disco porque incluye las
bibliotecas para las GPU de NVIDIA y AMD. Arranca los dos servicios:

```bash
docker compose up -d
docker compose ps
```

Si `up` falla con `ports are not available` en el puerto 11434, es que ya tienes Ollama instalado en tu
equipo, como le pasó al equipo de pruebas. Escribe `OLLAMA_PORT=11435` en tu `.env` y repite. Lo
explica la lección [Redes y puertos](07-redes-y-puertos.md).

Si tienes una GPU de NVIDIA compatible, en Linux o en Windows, puedes arrancar con
`docker compose -f compose.yaml -f compose.gpu.yaml up -d`, como en la lección
[La GPU desde un contenedor](09-la-gpu-desde-un-contenedor.md).

### Paso 3: descargar un modelo pequeño

El modelo del curso es **LFM3 de 1.700 millones de parámetros**, de Liquid AI, en la versión de la
biblioteca de Ollama `lfm3:1.7b`. Se eligió porque ocupa 1,1 GB, funciona en CPU con 8 GB de RAM y sabe
usar herramientas, que es lo que necesita el agente del Módulo 1. Descárgalo dentro del contenedor:

```bash
docker compose exec ollama ollama pull lfm3:1.7b
docker compose exec ollama ollama list
```

El modelo se guarda en el volumen `modelos`, así que solo se descarga una vez.

Si la descarga falla con `max retries exceeded` o `connection refused`, puede que tu red bloquee el
almacenamiento de Ollama: le pasó al equipo de pruebas. El mismo fichero de pesos, con la misma huella,
está en Hugging Face. Descárgalo de ahí y dale el nombre que usa el curso:

```bash
docker compose exec ollama ollama pull hf.co/LiquidAI/LFM3-1.7B-GGUF:Q4_K_M
docker compose exec ollama ollama cp hf.co/LiquidAI/LFM3-1.7B-GGUF:Q4_K_M lfm3:1.7b
```

### Paso 4: consultar el modelo desde Python

El programa
[`local_llm.py`](../../../codigo/02-bases-tecnicas/04-docker-y-entornos-reproducibles/11-tu-entorno-del-curso-con-un-llm-local/local_llm.py)
comprueba que Ollama responde, lista los modelos y hace la misma pregunta al modelo local y, si le
pasas su nombre, a otro proveedor. Usa la capa del curso, `comun/llm.py`, con el proveedor `ollama`:

```bash
docker compose exec curso uv run python 02-bases-tecnicas/04-docker-y-entornos-reproducibles/11-tu-entorno-del-curso-con-un-llm-local/local_llm.py mistral
```

```text
Ollama 0.40.22 en http://ollama:11434
Modelos: lfm3:1.7b, hf.co/LiquidAI/LFM3-1.7B-GGUF:Q4_K_M

[ollama, 173.4 s] Un cuélebre es un reptil de la familia de serpientes, comúnmente conocido como culebra.

[mistral, 1.0 s] Un cuélebre es un dragón o serpiente alada de la mitología asturiana y cántabra, a menudo asociado a tesoros y cuevas.
```

Dos diferencias saltan a la vista. La **velocidad**: casi tres minutos la primera vez, porque Ollama
carga el modelo en memoria, y 85 segundos la siguiente, frente a un segundo en la nube. Y la
**calidad**: el modelo pequeño confunde el cuélebre con una culebra, sin más, porque sabe poco de
mitología asturiana. Ahora repite la práctica
[Programa tu bucle agéntico](../01-python-para-ia/22-programa-tu-bucle-agentico.md) con el modelo
local, eligiéndolo con `-e LLM_PROVIDER=ollama`:

```bash
docker compose exec -e LLM_PROVIDER=ollama curso uv run python 02-bases-tecnicas/01-python-para-ia/22-programa-tu-bucle-agentico/agent.py "¿Qué criaturas de los Fiordos Grises son hostiles?"
```

```text
  [paso 1] list_creatures({'region': 'fiordos-grises'})
En la región de **Fiordos Grises**, la criatura con comportamiento **hostil** es:

- **ID:** `lindworm`
- **Nombre:** Lindworm
- **Región:** fiordos-grises
- **Comportamiento:** hostil

El resto de las criaturas en esta región (Draugr y Troles) tienen un comportamiento territorial.
```

Con herramientas, el modelo pequeño acierta: no necesita saber de mitología, solo pedir los datos a tu
código y leerlos. Tardó 68 segundos, frente a 5 de Mistral AI con la misma pregunta. Con preguntas que
exigen elegir bien entre varias herramientas, el modelo pequeño falla más.

Para usar el modelo local en todo el curso, escribe `LLM_PROVIDER=ollama` en tu `.env`: el contenedor lo
lee al arrancar, con `docker compose up -d`.

### Paso 5: las pruebas dentro del contenedor

```bash
docker compose exec curso uv run pytest
```

```text
94 passed, 8 deselected, 1 xfailed in 17.87s
```

Son las mismas pruebas que en tu equipo, ahora en Linux, con Python 3.15.3 y las versiones exactas de
`uv.lock`. Las pruebas `real` del modelo local también pasan:

```bash
docker compose exec -e LLM_PROVIDER=ollama curso uv run pytest -m real -k "ollama or agent"
```

Al terminar, `docker compose down`. Los modelos se quedan en el volumen para la próxima vez.

### Sin Docker

Si tu equipo no puede ejecutar Docker, sigue el curso con uv en local, como hasta ahora, e instala
Ollama directamente desde [ollama.com](https://ollama.com/). Después, `ollama pull lfm3:1.7b` en tu
terminal y `LLM_PROVIDER=ollama` en tu `.env`: los programas del curso encontrarán Ollama en
`http://localhost:11434`. Funciona igual, pero pierdes la reproducibilidad: tu entorno es el de tu
sistema, no el del contenedor. En un Mac, esta es además la forma de que el modelo use la GPU.

> **En tu empresa, esto es...** el entorno de desarrollo compartido de un equipo: un `compose.yaml` en el
> repositorio que levanta la aplicación con todos sus servicios, igual para todo el mundo. Y un LLM local
> es la opción cuando los datos no pueden salir de la empresa: más lento y menos capaz, pero nada sale
> de tus equipos.

> **Si trabajas con tu propio mundo...** cambia la pregunta de `local_llm.py` por una sobre una criatura
> tuya: el modelo local no la conocerá, y sin herramientas se la inventará.
> Esta práctica usa criaturas y datos concretos del canon. Tendrás que adaptarla a tu versión.

## Ejemplos

### En el proyecto conductor

Desde ahora, puedes ejecutar cualquier programa de *El Bestiario* dentro del entorno, con
`docker compose exec curso uv run python <ruta>`, y elegir entre un proveedor en la nube y el modelo
local cambiando una variable. Las partes siguientes del curso añadirán dependencias a `pyproject.toml`:
cuando lo hagan, reconstruye la imagen con `docker compose up -d --build`.

### En el mundo real

Una asesoría quiere resumir documentos de clientes con un LLM, pero no puede enviarlos a un proveedor
externo. Monta un entorno como este en un servidor con GPU, con un modelo abierto de tamaño medio. Los
resúmenes son algo peores que los de los mejores modelos en la nube, pero los datos no salen de su red.
Cómo elegir modelo y motor para esto lo verás en la Parte V:
[Modelos abiertos, locales y pequeños](../../05-ia-generativa/08-modelos-abiertos-locales-y-pequenos/README.md).

### Contraejemplo o caso límite

Un modelo de 1.700 millones de parámetros no sustituye a uno grande. Sin herramientas, inventa: al
preguntarle qué es un cuélebre, respondió que es "una palabra antigua que designa a alguien o algo
liberado de la esclavitud". Úsalo para aprender, para probar sin coste y para datos que no pueden salir
de tu equipo, y comprueba siempre sus respuestas.

## Pruébalo

1. Haz los cinco pasos y comprueba: `docker compose ps` muestra los dos servicios en marcha;
   `local_llm.py` lista el modelo y responde; el agente del Módulo 1 responde con el modelo local; y
   `uv run pytest` pasa dentro del contenedor.
2. Ejecuta `docker compose down` y `docker compose up -d`, y comprueba con `ollama list` que el modelo
   sigue ahí.
3. Mide tú los tiempos: ejecuta `local_llm.py` dos veces seguidas y anota cuánto tarda el modelo local
   la primera vez y la segunda. Mientras responde, mira el consumo de memoria con `docker stats`.
4. Haz al agente local tres preguntas sobre el canon y compara sus respuestas con las del proveedor que
   usaste en el Módulo 1. ¿En cuáles acierta? ¿Qué tienen en común las que falla?

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa este entorno para seguir el curso con las mismas versiones que el resto, en cualquier sistema.
- Usa el modelo local para aprender y probar sin coste, o cuando los datos no deban salir de tu equipo.

**Cuándo no:**

- No esperes del modelo local la calidad ni la velocidad de uno grande en la nube.
- No uses Docker si tu equipo no llega a 8 GB de RAM: sigue con uv en local.

## Resumen

- `docker compose build` y `docker compose up -d` levantan el proyecto de Python y Ollama.
- El modelo del curso, `lfm3:1.7b`, ocupa 1,1 GB y funciona en CPU con 8 GB de RAM.
- Desde el contenedor `curso`, la capa del curso consulta el modelo con `LLM_PROVIDER=ollama`.
- Con herramientas, el modelo pequeño acierta preguntas sobre el canon; sin ellas, inventa.
- Las pruebas pasan dentro del contenedor, con el mismo entorno para todo el mundo.

## Siguiente lección

[Repaso](12-repaso.md)
