---
id: 02-04-12
titulo: "Repaso: Docker y entornos reproducibles"
parte: 02
modulo: 04
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [02-04-01, 02-04-02, 02-04-03, 02-04-04, 02-04-05, 02-04-06, 02-04-07, 02-04-08, 02-04-09, 02-04-10, 02-04-11]
volatilidad: estable
revisado: 2026-12
---

# Repaso: Docker y entornos reproducibles

## Qué vas a repasar

- [Funciona en mi máquina: el problema de los entornos](01-funciona-en-mi-maquina-el-problema-de-los-entornos.md):
  las capas de un entorno y qué fija cada herramienta.
- [Imágenes y contenedores](02-imagenes-y-contenedores.md): imagen, contenedor, capas, registros y las
  primeras órdenes.
- [Docker y sus alternativas hoy](03-docker-y-sus-alternativas-hoy.md): Docker Desktop, Docker Engine,
  Podman y la licencia.
- [Escribir un Dockerfile](04-escribir-un-dockerfile.md): las instrucciones básicas y la caché de capas.
- [Buenas prácticas de Dockerfile](05-buenas-practicas-de-dockerfile.md): siete prácticas para imágenes
  rápidas, pequeñas y seguras.
- [Volúmenes](06-volumenes.md): montajes del anfitrión y volúmenes con nombre.
- [Redes y puertos](07-redes-y-puertos.md): publicar puertos y comunicar contenedores por su nombre.
- [Docker Compose](08-docker-compose.md): varios contenedores en un fichero.
- [La GPU desde un contenedor](09-la-gpu-desde-un-contenedor.md): NVIDIA, AMD, Mac y qué hacer sin GPU.
- [Reproducibilidad: versiones, semillas y determinismo](10-reproducibilidad-versiones-semillas-y-determinismo.md):
  qué fijar y por qué un LLM no es determinista.
- [Tu entorno del curso con un LLM local](11-tu-entorno-del-curso-con-un-llm-local.md): el entorno del
  curso con Ollama.

## La idea clave

Un programa depende de su entorno. Los contenedores fijan el código, las dependencias y el sistema, y
se describen en ficheros de texto que viven en el repositorio: el Dockerfile y el `compose.yaml`. Con
ellos, el mismo entorno funciona en cualquier equipo. Lo que no fijan, el hardware, el azar de los
modelos y las versiones de los servicios externos, se controla aparte o se asume.

## Pruébalo

Responde a estas preguntas sin mirar las lecciones. Después comprueba tus respuestas en la sección
[Soluciones](#soluciones), al final de esta lección.

1. Un programa funciona en tu Windows y falla en el servidor Linux de la empresa porque llama a un
   programa del sistema que el servidor no tiene. ¿Qué capa del entorno es distinta? ¿Lo resolvería uv?
   ¿Y un contenedor?
2. Arrancas un contenedor, creas un fichero dentro y lo borras con `docker rm`. Arrancas otro de la misma
   imagen. ¿Está el fichero? ¿Por qué?
3. Trabajas en una empresa de 120 personas que factura 15 millones de dólares al año. ¿Puedes usar Docker
   Desktop gratis? ¿Qué alternativa tienes?
4. ¿Qué diferencia hay entre `RUN` y `CMD` en un Dockerfile?
5. Tu Dockerfile hace `COPY . .` y después `RUN uv sync --locked`. Cambias un comentario en un programa y
   reconstruyes. ¿Qué pasa con las dependencias, y cómo lo evitarías?
6. Un Dockerfile hace `COPY .env .` y, en la línea siguiente, `RUN rm .env`. ¿Está a salvo la clave?
7. Quieres guardar los modelos de Ollama para no descargarlos cada vez, y quieres editar tu código en el
   editor y ejecutarlo en el contenedor. ¿Qué usas para cada cosa: un volumen o un montaje del anfitrión?
8. Desde el contenedor `curso`, un programa intenta conectar con `http://localhost:11434` y recibe
   `Connection refused`, aunque Ollama está en marcha en el servicio `ollama`. ¿Por qué? ¿Qué dirección
   debe usar?
9. En el `compose.yaml` del curso, `.env` define `OLLAMA_HOST=http://localhost:11434` y `environment`
   define `OLLAMA_HOST: http://ollama:11434`. ¿Qué valor ve el contenedor? ¿Qué orden borra los modelos
   descargados?
10. Tienes un Mac con chip de Apple. ¿Usará la GPU el Ollama de un contenedor? ¿Qué harías para que la
    use?
11. Fijas la semilla de NumPy y el programa da el mismo resultado cada vez. Actualizas NumPy a una
    versión con un algoritmo nuevo. ¿Está garantizado el mismo resultado? ¿Y si preguntas lo mismo a un
    LLM con la temperatura a cero?
12. En la práctica, el modelo local acertó qué criaturas de los Fiordos Grises son hostiles, pero
    describió mal el cuélebre. ¿Qué explica la diferencia?

**Reto final.** Escribe un Dockerfile para tu repositorio `mi-bestiario` de la práctica del Módulo 3 que
cumpla las siete buenas prácticas, y un `compose.yaml` con dos servicios: tu proyecto y Ollama. Haz que
tu agente responda con el modelo local dentro del contenedor. Después, comprueba con
`docker run --rm <imagen> ls -a` que `.env` no está en la imagen.

## Resumen

- Un entorno tiene cuatro capas: código, dependencias, sistema y hardware; un contenedor fija las tres
  primeras.
- Las imágenes se construyen con un Dockerfile, en capas que la caché reutiliza.
- Las buenas prácticas hacen las imágenes rápidas, pequeñas y sin secretos.
- Volúmenes, puertos y redes conectan los contenedores con los datos, con tu equipo y entre sí; Compose
  lo describe todo en un fichero.
- La reproducibilidad exige fijar versiones, semillas y modelos, y asumir que un LLM no es determinista.

## Siguiente lección

[Módulo 5. Hardware y arquitectura de sistemas de IA](../05-hardware-y-arquitectura/README.md)

## Soluciones

**1.** La capa del sistema. uv no lo resolvería, porque solo fija las dependencias de Python. Un
contenedor sí, porque incluye los programas del sistema que necesites, instalados en su imagen. Lección 01.

**2.** No. El fichero estaba en la capa de escritura del primer contenedor, que se borró con él. El
contenedor nuevo parte de la imagen, que no cambió. Lecciones 02 y 06.

**3.** No: las dos condiciones son independientes, y superar los 10 millones de ingresos basta para
necesitar suscripción. La alternativa gratuita es Podman, con Podman Desktop. Lección 03.

**4.** `RUN` se ejecuta al construir la imagen, una sola vez, y su resultado queda en ella. `CMD` dice qué
ejecutar al arrancar cada contenedor. Lección 04.

**5.** `COPY . .` copia también el programa cambiado, así que su capa se rehace, y con ella todas las
siguientes: se vuelven a instalar todas las dependencias. Se evita copiando primero solo
`pyproject.toml`, `uv.lock` y `.python-version`, instalando las dependencias, y copiando el resto
después. Lecciones 04 y 05.

**6.** No. La capa del `COPY` sigue en la imagen con la clave dentro, aunque el contenedor ya no vea el
fichero. La clave no debe entrar nunca: `.env` en el `.dockerignore`, y las claves al arrancar. Si
entró, hay que revocarla. Lección 05.

**7.** Un volumen para los modelos, que solo usa el contenedor y deben sobrevivir a él. Un montaje del
anfitrión para el código, que editas en tu equipo. Lección 06.

**8.** Porque dentro de un contenedor, `localhost` es el propio contenedor, y en `curso` no hay nada
escuchando en el 11434. Debe usar el nombre del servicio: `http://ollama:11434`. Lección 07.

**9.** `http://ollama:11434`, porque `environment` tiene prioridad sobre `env_file`. Los modelos se
borran con `docker compose down -v`, que elimina también los volúmenes; `docker compose down` los
conserva. Lección 08.

**10.** No: los contenedores en un Mac no tienen acceso a la GPU. Instalaría Ollama directamente en
macOS y haría que el servicio de Python del contenedor lo usara con
`OLLAMA_HOST=http://host.docker.internal:11434`. Lección 09.

**11.** No: una semilla solo garantiza la misma secuencia con la misma versión del algoritmo; por eso
semillas y versiones fijas van juntas. Con un LLM tampoco está garantizado, ni con temperatura cero:
pequeñas diferencias numéricas en los servidores del proveedor pueden cambiar un *token* y, con él, el
resto de la respuesta. Lección 10.

**12.** Con herramientas, el modelo no necesita saber nada del canon: pide los datos a tu código y los
lee. Sin herramientas, depende de lo que aprendió, y un modelo de 1.700 millones de parámetros sabe poco
de mitología asturiana, así que inventa. Lección 11.

**Reto final.** No hay una única solución. Comprueba que tu Dockerfile tiene una imagen *slim* con
versión fija, copia las dependencias antes que el código, usa `USER` con un usuario creado por ti y tiene
un `.dockerignore` con `.env`. En el `compose.yaml`, el servicio de tu proyecto necesita
`OLLAMA_HOST: http://ollama:11434` y la carpeta de las fichas, montada o copiada en la imagen.
