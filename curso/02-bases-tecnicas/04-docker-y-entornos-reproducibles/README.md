# Módulo 4. Docker y entornos reproducibles

[Parte II. Bases técnicas](../README.md)

## Qué vas a conseguir

Al terminar este módulo, dispones de un entorno contenedorizado y reproducible para el resto del curso.

## Temas

En este módulo verás imágenes, contenedores, capas, volúmenes y redes, Dockerfile y buenas prácticas, Docker Compose, acceso a GPU desde contenedor y reproducibilidad (fijado de versiones, semillas y determinismo). El entorno que construyas se usará durante el resto del curso.

## Términos clave

Estos son algunos de los términos más importantes del módulo. Los tienes todos en el
[glosario](../../glosario.md).

- [Máquina virtual](../../glosario.md#m) y [contenedor](../../glosario.md#c)
- [Imagen](../../glosario.md#i), [registro de imágenes](../../glosario.md#r) y [Dockerfile](../../glosario.md#d)
- [Volumen](../../glosario.md#v) y [puerto](../../glosario.md#p)
- [Docker Compose](../../glosario.md#d)
- [GPU](../../glosario.md#g)
- [Semilla](../../glosario.md#s)

## Práctica

Al completar la práctica del módulo, ejecutas un LLM local dentro de un contenedor y lo consultas desde Python. Levantas con Docker Compose el entorno del curso, con el proyecto de Python en un contenedor y Ollama en otro, descargas un modelo pequeño que funciona en CPU con 8 GB de RAM, repites con él la práctica del Módulo 1 y ejecutas las pruebas dentro del contenedor. La práctica está en la lección 11, y el entorno que construyes sirve para el resto del curso. Si tu equipo no puede ejecutar Docker, la lección explica cómo seguir sin él.

## Lecciones

### Contenedores

1. [Funciona en mi máquina: el problema de los entornos](01-funciona-en-mi-maquina-el-problema-de-los-entornos.md)
2. [Imágenes y contenedores](02-imagenes-y-contenedores.md)
3. [Docker y sus alternativas hoy](03-docker-y-sus-alternativas-hoy.md)

### Construir imágenes

4. [Escribir un Dockerfile](04-escribir-un-dockerfile.md)
5. [Buenas prácticas de Dockerfile](05-buenas-practicas-de-dockerfile.md)

### Varios contenedores

6. [Volúmenes](06-volumenes.md)
7. [Redes y puertos](07-redes-y-puertos.md)
8. [Docker Compose](08-docker-compose.md)
9. [La GPU desde un contenedor](09-la-gpu-desde-un-contenedor.md)

### Reproducibilidad

10. [Reproducibilidad: versiones, semillas y determinismo](10-reproducibilidad-versiones-semillas-y-determinismo.md)
11. [Tu entorno del curso con un LLM local](11-tu-entorno-del-curso-con-un-llm-local.md)
12. [Repaso](12-repaso.md)

## Después de este módulo

Este módulo prepara contenedores para un solo equipo. Llevarlos a servidores, con varios contenedores coordinados, despliegues e integración continua, es tema de la Parte VII: [MLOps y LLMOps](../../07-produccion-negocio/01-mlops-y-llmops/README.md) y [Despliegue e infraestructura](../../07-produccion-negocio/02-despliegue-e-infraestructura/README.md).

## Código

El entorno del curso está en la raíz de [`codigo/`](../../../codigo/): [`Dockerfile`](../../../codigo/Dockerfile), [`.dockerignore`](../../../codigo/.dockerignore), [`compose.yaml`](../../../codigo/compose.yaml) y, para quien tenga una GPU de NVIDIA, [`compose.gpu.yaml`](../../../codigo/compose.gpu.yaml). El código de las lecciones está en [`codigo/02-bases-tecnicas/04-docker-y-entornos-reproducibles/`](../../../codigo/02-bases-tecnicas/04-docker-y-entornos-reproducibles/):

- [`10-reproducibilidad-versiones-semillas-y-determinismo/`](../../../codigo/02-bases-tecnicas/04-docker-y-entornos-reproducibles/10-reproducibilidad-versiones-semillas-y-determinismo/): encuentros al azar con y sin semilla, con `random` y con NumPy.
- [`11-tu-entorno-del-curso-con-un-llm-local/`](../../../codigo/02-bases-tecnicas/04-docker-y-entornos-reproducibles/11-tu-entorno-del-curso-con-un-llm-local/): comprueba el LLM local y lo compara con otro proveedor. Sus pruebas no necesitan Docker ni Ollama.

Cómo ejecutar los programas y las pruebas está en el [`README.md` de `codigo/`](../../../codigo/README.md).

---

Anterior: [Módulo 3. Entorno de desarrollo](../03-entorno-de-desarrollo/README.md) · Siguiente: [Módulo 5. Hardware y arquitectura de sistemas de IA](../05-hardware-y-arquitectura/README.md)
