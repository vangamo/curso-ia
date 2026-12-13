---
id: 02-04-01
titulo: "Funciona en mi máquina: el problema de los entornos"
parte: 02
modulo: 04
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-12, 02-03-01]
volatilidad: estable
revisado: 2026-12
---

# Funciona en mi máquina: el problema de los entornos

## Qué vas a aprender

- Por qué un programa que funciona en un equipo falla en otro.
- Las cuatro capas de un entorno: código, dependencias, sistema y hardware.
- Qué capa fija cada herramienta: el entorno virtual, el contenedor y la máquina virtual.

## La idea clave

Un programa no se ejecuta solo: depende de un **entorno**, todo lo que hay a su alrededor. Ese entorno
tiene cuatro capas: el **código**, las **dependencias**, el **sistema** y el **hardware**. "Funciona en
mi máquina" quiere decir que alguna de esas capas es distinta en la otra máquina. Cada herramienta fija
unas capas: uv fija las dependencias de Python; un **contenedor** fija también el sistema; y una
**[máquina virtual](../../glosario.md#m)** simula incluso el ordenador entero.

## Explicación

### El síntoma

Una persona del equipo termina un programa, lo prueba, funciona y lo sube al repositorio. Otra lo
descarga y le falla con un error que la primera nunca vio. Las dos tienen el mismo código, así que la
diferencia está en otra parte. Las causas más comunes:

- Una biblioteca en otra versión, que cambió el nombre de una función.
- Otra versión de Python, sin una función que el código usa.
- Otro sistema operativo, con rutas escritas de otra forma o sin un programa que el código llama.
- Una variable de entorno que existe en un equipo y no en el otro.
- Otro hardware: una GPU en un equipo y no en el otro, o menos memoria.

### Las cuatro capas de un entorno

| Capa | Qué incluye | Ejemplo en el curso |
| --- | --- | --- |
| **Código** | Tus ficheros | Los programas de `codigo/` |
| **Dependencias** | Las bibliotecas y sus versiones, y el propio Python | NumPy, pandas, los SDK de los proveedores |
| **Sistema** | El sistema operativo, sus programas y bibliotecas, la configuración y las variables de entorno | Windows, macOS o Linux; las variables de `.env` |
| **Hardware** | El procesador, la memoria, la GPU | Los 8 GB de RAM de un portátil, o una GPU de NVIDIA |

Git fija la primera capa: todo el equipo tiene exactamente el mismo código. Las demás necesitan otras
herramientas.

### Qué fija cada herramienta

**El entorno virtual de uv** fija las dependencias de Python. Con `uv.lock`, todo el mundo instala las
mismas versiones exactas, y con `.python-version`, la misma versión de Python. Lo hiciste en la lección
[Gestionar dependencias con uv](../01-python-para-ia/12-gestionar-dependencias-con-uv.md). Pero el
entorno virtual vive dentro de tu sistema: si una biblioteca necesita un programa del sistema que no
tienes, o se comporta distinto en Windows y en Linux, uv no puede evitarlo.

**Un contenedor** fija además el sistema. Empaqueta el programa con sus dependencias y con los ficheros
de un sistema operativo mínimo, normalmente Linux, y lo ejecuta aislado del resto del equipo. El mismo
contenedor funciona igual en tu portátil con Windows, en el Mac de otra persona y en un servidor. No
simula un ordenador: comparte el núcleo del sistema del anfitrión, y por eso arranca en segundos y ocupa
poco. **Docker** es la herramienta de contenedores más extendida; la verás a lo largo del módulo.

**Una máquina virtual** simula un ordenador completo, con su propio sistema operativo entero. Aísla más
que un contenedor y puede ejecutar cualquier sistema, pero arranca en minutos, ocupa gigabytes y
reserva memoria y procesador aunque no los use.

```mermaid
flowchart TB
    subgraph VM["Máquina virtual"]
        direction TB
        V1["Código"] --- V2["Dependencias"] --- V3["Sistema operativo completo"] --- V4["Hardware simulado"]
    end
    subgraph C["Contenedor"]
        direction TB
        C1["Código"] --- C2["Dependencias"] --- C3["Ficheros del sistema"]
    end
    subgraph E["Entorno virtual de uv"]
        direction TB
        E1["Código"] --- E2["Dependencias de Python"]
    end
```

Ninguna fija el hardware real. Si tu programa necesita una GPU y el equipo no la tiene, ninguna
herramienta se la da; lo verás en la lección
[La GPU desde un contenedor](09-la-gpu-desde-un-contenedor.md).

### Por qué importa en IA

Los proyectos de IA son especialmente sensibles al entorno. Las bibliotecas de cálculo dependen de
bibliotecas del sistema y de controladores de la GPU, con versiones que tienen que encajar entre sí. Un
modelo que se entrena con una versión de una biblioteca puede dar resultados ligeramente distintos con
otra. Y los modelos locales, como el que usarás en la práctica del módulo, son programas grandes que
conviene ejecutar aislados, sin instalar nada en tu equipo.

## Ejemplos

### En el proyecto conductor

Hasta ahora, cada alumno ha ejecutado los programas de *El Bestiario* en su sistema: Windows, macOS o
Linux. uv ha bastado porque las bibliotecas del curso funcionan igual en los tres. En la práctica de
este módulo montarás un entorno con dos contenedores, uno con el proyecto de Python del curso y otro con
un LLM local, que funcionará igual en todos los equipos. Lo usarás en el resto del curso.

### En el mundo real

Un equipo de análisis de datos tarda dos días en preparar el portátil de cada persona que se incorpora:
instalar Python, la base de datos, las bibliotecas y unos controladores concretos, siguiendo un documento
que nadie actualiza. Desde que el proyecto tiene un contenedor, una persona nueva clona el repositorio,
ejecuta una orden y en media hora está trabajando, con exactamente el mismo entorno que el resto.

### Contraejemplo o caso límite

Un contenedor no resuelve diferencias de hardware ni de servicios externos. Si tu programa llama a la API
de un proveedor de LLM, el contenedor garantiza que el código y las bibliotecas son los mismos, pero no
que el modelo del proveedor responda igual hoy que mañana: el proveedor puede cambiarlo. Lo verás en la
lección [Reproducibilidad: versiones, semillas y determinismo](10-reproducibilidad-versiones-semillas-y-determinismo.md).

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa un contenedor cuando el programa depende de piezas del sistema, cuando varias personas o un
  servidor deben ejecutarlo igual, o cuando quieres usar una herramienta sin instalarla en tu equipo.
- Usa una máquina virtual cuando necesitas otro sistema operativo entero o un aislamiento fuerte.

**Cuándo no:**

- Para un programa de Python con dependencias normales que solo usas tú, uv basta: un contenedor añade
  una herramienta más sin ganar nada.
- No esperes que un contenedor arregle una falta de memoria o de GPU: el hardware es el del anfitrión.

## Resumen

- "Funciona en mi máquina" significa que alguna capa del entorno es distinta en la otra.
- Las capas son el código, las dependencias, el sistema y el hardware.
- Git fija el código; uv, las dependencias de Python; un contenedor, también el sistema.
- Un contenedor comparte el núcleo del anfitrión y arranca en segundos; una máquina virtual simula un
  ordenador entero.
- Ninguna herramienta fija el hardware real.

## Siguiente lección

[Imágenes y contenedores](02-imagenes-y-contenedores.md)
