---
id: 02-04-06
titulo: "Volúmenes"
parte: 02
modulo: 04
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-04-05]
volatilidad: estable
revisado: 2026-12
---

# Volúmenes

## Qué vas a aprender

- Por qué los datos de un contenedor se pierden y cómo evitarlo.
- La diferencia entre montar una carpeta del anfitrión y usar un volumen de Docker.
- Dónde guardar los modelos descargados para no bajarlos cada vez.

## La idea clave

Lo que un contenedor escribe se queda en su capa de escritura, y desaparece al borrarlo. Para que los
datos sobrevivan, se guardan fuera, montados dentro del contenedor en una ruta. Hay dos formas: un
**montaje del anfitrión**, que conecta una carpeta de tu equipo con una del contenedor y sirve para el
código que editas; y un **[volumen](../../glosario.md#v)**, un espacio que gestiona Docker y sirve para
datos que solo usa el contenedor, como los modelos de un LLM local.

## Explicación

### El problema

Imagina el contenedor de Ollama de la práctica del módulo. Descargas un modelo de 1,1 GB, que Ollama
guarda en `/root/.ollama` dentro del contenedor. Si borras el contenedor para actualizar Ollama, el modelo
se va con él, y tienes que descargarlo otra vez. Con modelos de varios gigabytes, eso son minutos u horas.

La solución es que `/root/.ollama` no esté en la capa del contenedor, sino en un almacenamiento que
sobreviva a él.

### Montajes del anfitrión

Un **montaje del anfitrión** (*bind mount*) hace que una carpeta de tu equipo aparezca dentro del
contenedor. No se copia nada: es la misma carpeta vista desde dos sitios. Lo que cambias en el editor se
ve al momento en el contenedor, y lo que el contenedor escribe aparece en tu equipo.

```bash
docker run --rm -v "$(pwd)/buscar:/app/buscar" mi-bestiario:v2 python buscar/search.py tesoro
```

`-v origen:destino` monta la carpeta `buscar` de tu proyecto en `/app/buscar`, dentro del contenedor de
la imagen `mi-bestiario:v2` de la lección anterior. En PowerShell, `$(pwd)` se escribe `${PWD}`. Si
cambias `search.py` en tu equipo y vuelves a ejecutar la orden, el contenedor usa la versión nueva sin
reconstruir la imagen. Por qué no se monta el proyecto entero en `/app` lo verás en el contraejemplo de
esta lección.

Es lo que necesitas para trabajar: el código en tu equipo, con tu editor y tu Git, y el programa
ejecutándose en el contenedor.

### Volúmenes

Un **volumen** es un almacenamiento con nombre que crea y gestiona Docker, fuera de cualquier contenedor:

```bash
docker run -d --name ollama -v modelos:/root/.ollama ollama/ollama:0.40.22
```

Si el volumen `modelos` no existe, Docker lo crea. Puedes borrar el contenedor, crear otro con el mismo
volumen, y los modelos seguirán ahí. Las órdenes para gestionarlos:

```bash
docker volume ls
docker volume inspect modelos
docker volume rm modelos
```

```text
DRIVER    VOLUME NAME
local     codigo_modelos
```

Esta es la salida real del entorno del curso: el volumen se llama `codigo_modelos` porque Compose le pone
delante el nombre de la carpeta del proyecto. Después de parar y borrar los contenedores con
`docker compose down` y volver a crearlos, el modelo seguía disponible sin descargar nada.

### Cuál usar

| | Montaje del anfitrión | Volumen |
| --- | --- | --- |
| Dónde están los datos | En una carpeta de tu equipo que eliges tú | En un espacio que gestiona Docker |
| Para qué | Código que editas, datos que quieres ver y tocar desde tu equipo | Datos que solo usa el contenedor: modelos, bases de datos, cachés |
| Rendimiento | En Windows y macOS, más lento para muchos ficheros pequeños, porque cruza de tu sistema a la máquina virtual | Rápido: vive dentro de la máquina virtual de Docker |
| Riesgo | El contenedor puede modificar o borrar tus ficheros | Se borra con `docker volume rm`, o con `docker compose down -v` |

En el entorno del curso se usan los dos: el repositorio, montado desde tu equipo, y los modelos de
Ollama, en un volumen.

### Permisos

En Linux, los ficheros de un montaje conservan el usuario de tu equipo, identificado por un número. Si
el usuario del contenedor tiene otro número, puede no tener permiso para escribir. El Dockerfile del curso
crea su usuario con el número 1000, el habitual del primer usuario de un equipo Linux, para que coincidan.
En Windows y macOS, Docker Desktop traduce los permisos y no suele haber problema.

## Ejemplos

### En el proyecto conductor

En el `compose.yaml` del curso, el servicio `curso` monta el repositorio entero en `/curso`: así los
programas encuentran las fichas de `proyectos/el-bestiario/criaturas`, igual que en tu equipo, y lo que
cambias en el editor se ejecuta al momento. El servicio `ollama` guarda los modelos en el volumen
`modelos`, que sobrevive a `docker compose down`.

### En el mundo real

Un equipo ejecuta una base de datos PostgreSQL en un contenedor para desarrollo. Sus datos van en un
volumen: pueden actualizar la imagen de PostgreSQL a una versión nueva, borrar el contenedor y crear
otro, y los datos de prueba siguen ahí. Cuando quieren empezar de cero, borran el volumen.

### Contraejemplo o caso límite

Un montaje del anfitrión **tapa** lo que hubiera en esa ruta dentro de la imagen. La imagen
`mi-bestiario:v2` tiene su entorno virtual en `/app/.venv`. Si montas en `/app` la carpeta entera del
proyecto, el contenedor ve la carpeta `.venv` de tu equipo, que es de otro sistema y no funciona, y el
entorno de la imagen queda oculto:

```text
    from comun.canon import CANON_DIR
ModuleNotFoundError: No module named 'comun'
``` Por eso
el Dockerfile del curso guarda su entorno virtual en `/opt/venv`, fuera de la ruta que se monta.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Monta tu código desde el anfitrión mientras desarrollas.
- Usa volúmenes para modelos, bases de datos y cualquier dato que deba sobrevivir al contenedor.

**Cuándo no:**

- No montes carpetas del sistema ni tu carpeta personal entera: el contenedor podría modificarlas.
- No uses `docker compose down -v` si no quieres borrar los modelos descargados: `-v` borra los
  volúmenes.

## Resumen

- Lo que escribe un contenedor se pierde al borrarlo, salvo que esté en un montaje o un volumen.
- Un montaje del anfitrión conecta una carpeta de tu equipo con el contenedor: ideal para el código.
- Un volumen es un almacenamiento gestionado por Docker: ideal para modelos y bases de datos.
- Un montaje tapa lo que hubiera en esa ruta de la imagen.
- En Linux, el usuario del contenedor y el del equipo deben coincidir para escribir en un montaje.

## Siguiente lección

[Redes y puertos](07-redes-y-puertos.md)
