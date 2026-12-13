---
id: 02-04-03
titulo: "Docker y sus alternativas hoy"
parte: 02
modulo: 04
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [02-04-02]
volatilidad: volatil
revisado: 2026-12
---

# Docker y sus alternativas hoy

## Qué vas a aprender

- Qué opciones hay para ejecutar contenedores en Windows, macOS y Linux, y cuál conviene en cada caso.
- Cómo instalar Docker en los tres sistemas y comprobar que funciona.
- Cuándo Docker Desktop es de pago y qué alternativas gratuitas tienes.

## La idea clave

Los contenedores de Linux necesitan un núcleo Linux. En Linux, Docker se instala directamente, como
**Docker Engine**. En Windows y macOS, una aplicación crea una pequeña máquina virtual con Linux y
ejecuta ahí los contenedores: la más usada es **Docker Desktop**, que es gratuita para uso personal y
empresas pequeñas, y de pago para las grandes. **Podman** es la alternativa libre más extendida. Las
órdenes y los ficheros del curso funcionan con cualquiera de ellas, con pocas diferencias.

## Explicación

### Las opciones, comparadas

Datos comprobados en diciembre de 2026. Las condiciones de las licencias y los requisitos cambian:
consulta las páginas oficiales antes de instalar en una empresa.

| | Docker Desktop | Docker Engine | Podman y Podman Desktop |
| --- | --- | --- | --- |
| Sistemas | Windows, macOS y Linux | Linux | Windows, macOS y Linux |
| Qué es | Aplicación con interfaz gráfica, el motor y Compose, dentro de una máquina virtual en Windows y macOS | El motor de Docker y su línea de órdenes, sin interfaz | Otro motor de contenedores, sin un proceso central y sin necesitar privilegios de administrador, con una aplicación gráfica aparte |
| Licencia | Gratuita para uso personal, educación, proyectos de código abierto y empresas de menos de 250 personas **y** menos de 10 millones de dólares de ingresos anuales. De pago, por persona, para las demás | Libre | Libre (Apache 2.0), sin límites por tamaño de empresa |
| Compose | Incluido | Se instala como complemento | Compatible con la mayoría de ficheros `compose.yaml`, con algunas diferencias |
| Documentación | [docs.docker.com/desktop](https://docs.docker.com/desktop/) | [docs.docker.com/engine](https://docs.docker.com/engine/) | [podman.io](https://podman.io/) y [podman-desktop.io](https://podman-desktop.io/) |

**Cómo elegir.** Para seguir el curso en tu propio equipo, Docker Desktop es lo más sencillo en Windows y
macOS, y Docker Engine en Linux. Si trabajas en una empresa que supera cualquiera de los dos límites de
la licencia, comprueba si tiene suscripción; si no, usa Podman. Las dos condiciones son
independientes: una empresa de 300 personas necesita suscripción aunque facture menos de 10 millones.

### Instalar Docker en Windows

Docker Desktop en Windows usa **WSL 2**, el subsistema de Windows para Linux, que ejecuta un núcleo Linux
real dentro de Windows. Los requisitos principales:

- Windows 10 u 11 de 64 bits, versión 21H2 o posterior, también en la edición Home.
- **8 GB de RAM** como mínimo.
- La virtualización activada en la BIOS o UEFI del equipo. Suele estarlo; si no, el instalador avisa.

Pasos:

1. Instala o actualiza WSL desde PowerShell, como administrador: `wsl --install`, o `wsl --update` si
   ya lo tenías. Reinicia si lo pide.
2. Descarga el instalador desde [docs.docker.com/desktop](https://docs.docker.com/desktop/) y ejecútalo
   con las opciones por defecto, que usan WSL 2. Otra forma: `winget install --id Docker.DockerDesktop`.
3. Abre Docker Desktop. La primera vez pide aceptar la licencia y, opcionalmente, iniciar sesión, que no
   es necesario para el curso.

### Instalar Docker en macOS

1. Descarga Docker Desktop desde [docs.docker.com/desktop](https://docs.docker.com/desktop/). Hay
   instaladores distintos para los Mac con chip de Apple y para los Mac con Intel: elige el de tu
   equipo, que ves en el menú Apple > "Acerca de este Mac".
2. Arrastra Docker a Aplicaciones y ábrelo.

En un Mac, los contenedores tampoco pueden usar la GPU del equipo; lo verás en la lección
[La GPU desde un contenedor](09-la-gpu-desde-un-contenedor.md).

### Instalar Docker en Linux

En Linux, instala Docker Engine desde el repositorio oficial de Docker, siguiendo las instrucciones de tu
distribución en [docs.docker.com/engine/install](https://docs.docker.com/engine/install/). El paquete de
Compose, `docker-compose-plugin`, se instala en el mismo paso. Después, para usar Docker sin `sudo`,
añade tu usuario al grupo `docker` y vuelve a iniciar sesión:

```bash
sudo usermod -aG docker $USER
```

Hazlo solo en tu equipo personal: pertenecer al grupo `docker` equivale, en la práctica, a tener
permisos de administrador.

### Comprobar que funciona

En cualquier sistema, con Docker en marcha:

```bash
docker version
docker compose version
docker run --rm hello-world
```

Las dos primeras órdenes muestran la versión del cliente y del motor, y la de Compose. La tercera
descarga una imagen mínima y ejecuta un contenedor que imprime un mensaje de bienvenida. Si `docker
version` muestra el cliente pero da un error al conectar con el motor, Docker Desktop no está abierto:
ábrelo y espera a que termine de arrancar.

### La memoria de la máquina virtual

En Windows y macOS, los contenedores comparten la memoria de la máquina virtual de Docker Desktop, que
toma una parte de la RAM del equipo. En Windows, WSL reserva por defecto la mitad de la RAM: en el
equipo de pruebas del curso, con 17 GB, Docker disponía de 7,7 GB. En un equipo de 8 GB tendrás unos
4 GB, suficientes para la práctica del módulo, en la que el contenedor del LLM usó como mucho 2,4 GB; si
Docker va justo, cierra otras aplicaciones. En macOS, el límite se ajusta en la configuración de
Docker Desktop, en "Resources"; en Windows, lo gestiona WSL.

## Ejemplos

### En el proyecto conductor

Toda la práctica del módulo, el entorno del curso con el proyecto de Python y un LLM local, se prepara con
Docker Desktop en Windows y macOS o con Docker Engine en Linux. Si usas Podman, las órdenes `docker`
se sustituyen por `podman`, y `docker compose` por `podman compose`; el `Dockerfile` y el
`compose.yaml` del curso no cambian.

### En el mundo real

Una empresa de 400 personas descubre en una auditoría que sus equipos usan Docker Desktop sin
suscripción. Tiene dos caminos: contratar las licencias o pasar a una alternativa gratuita como Podman
Desktop. Elige la segunda para la mayoría de la plantilla, tras comprobar que sus ficheros
`compose.yaml` funcionan, y mantiene unas pocas licencias para quien necesita funciones concretas de
Docker Desktop.

### Contraejemplo o caso límite

Un equipo antiguo, con 4 GB de RAM o sin virtualización, puede no ejecutar Docker Desktop, o hacerlo tan
despacio que no sirve. En ese caso no fuerces: puedes seguir el curso con uv en local y, para el LLM de la
práctica, instalar Ollama directamente en el equipo. La práctica describe esa alternativa. Pierdes la
reproducibilidad del contenedor, pero no las lecciones.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Instala Docker Desktop en Windows y macOS para uso personal o en una empresa pequeña.
- Usa Docker Engine en Linux, o Podman si tu empresa no tiene licencias de Docker Desktop.

**Cuándo no:**

- No uses Docker Desktop en una empresa grande sin comprobar si tiene suscripción.
- No añadas usuarios al grupo `docker` en servidores compartidos.

## Resumen

- En Linux, Docker Engine se instala directamente; en Windows y macOS, Docker Desktop usa una máquina
  virtual con Linux, WSL 2 en Windows.
- Docker Desktop es de pago en empresas de 250 personas o más, o de 10 millones de dólares o más de
  ingresos anuales.
- Podman es una alternativa libre, compatible con la mayoría de ficheros del curso.
- `docker version`, `docker compose version` y `docker run --rm hello-world` comprueban la instalación.
- La práctica necesita 8 GB de RAM en el equipo.

## Siguiente lección

[Escribir un Dockerfile](04-escribir-un-dockerfile.md)
