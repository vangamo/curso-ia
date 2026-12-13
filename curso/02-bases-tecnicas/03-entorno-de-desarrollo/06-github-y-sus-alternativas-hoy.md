---
id: 02-03-06
titulo: "GitHub y sus alternativas hoy"
parte: 02
modulo: 03
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [02-03-05]
volatilidad: volatil
revisado: 2026-12
---

# GitHub y sus alternativas hoy

## Qué vas a aprender

- Cómo crear una cuenta y un repositorio en GitHub, y subir a él un proyecto local.
- Cómo abrir, revisar y fusionar una *pull request*, en la web y con la CLI `gh`.
- Qué ofrecen GitLab y Codeberg, y cómo elegir plataforma.

## La idea clave

Una **plataforma de repositorios** aloja tus remotos y añade lo que Git no tiene: una web para ver el
código, *pull requests* con revisión, gestión de tareas y ejecución automática de pruebas. **GitHub** es
la más usada, y por eso la de los ejemplos, pero el flujo de la lección anterior es el mismo en
**GitLab** o en **Codeberg**. Lo que cambia son los nombres de los botones, los planes y quién aloja tu
código.

## Explicación

### Las plataformas, comparadas

Datos comprobados en diciembre de 2026. Los planes y sus límites cambian: consulta la página de precios
de cada plataforma antes de decidir.

| | GitHub | GitLab | Codeberg |
| --- | --- | --- | --- |
| Quién la gestiona | Una empresa, propiedad de Microsoft | Una empresa | Una asociación sin ánimo de lucro con sede en Berlín |
| Plan gratuito | Repositorios públicos y privados ilimitados | Sí, con límites de usuarios en grupos privados y de minutos de ejecución | Todo gratis, financiado con donaciones y cuotas de socios |
| *Pull requests* | *Pull requests* | *Merge requests*: lo mismo con otro nombre | *Pull requests* |
| Ejecutar pruebas automáticamente | GitHub Actions, con un cupo mensual gratuito | GitLab CI/CD, con un cupo mensual gratuito | Disponible para proyectos de software libre |
| Restricciones | Ninguna especial | También se puede instalar en un servidor propio | Solo proyectos de software libre: no ofrece alojamiento privado como servicio |
| Documentación | [docs.github.com](https://docs.github.com/) | [docs.gitlab.com](https://docs.gitlab.com/) | [docs.codeberg.org](https://docs.codeberg.org/) |

Codeberg funciona con **Forgejo**, un programa libre que cualquiera puede instalar en su propio
servidor, igual que GitLab. Muchas empresas e instituciones alojan su propio GitLab o Forgejo para que
el código no salga de sus equipos.

**Cómo elegir.** Para la práctica del módulo sirve cualquiera de las tres. GitHub es la opción por
defecto si no tienes preferencias: es donde está la mayor parte del código abierto y donde lo buscarán
otras personas. GitLab encaja si tu empresa ya lo usa. Codeberg, si quieres una plataforma europea y sin
ánimo de lucro, y tu proyecto es de software libre, con una licencia libre.

### Crear la cuenta y el repositorio en GitHub

1. Crea una cuenta en [github.com](https://github.com/). El nombre de usuario aparecerá en la dirección
   de tus repositorios.
2. **Protege tu correo.** En "Settings" > "Emails", activa la opción para mantener privado tu correo.
   GitHub te da una dirección del tipo `12345+usuario@users.noreply.github.com`: configúrala en Git con
   `git config --global user.email` y será la que aparezca en tus commits públicos.
3. **Activa la verificación en dos pasos** en "Settings" > "Password and authentication". Tu cuenta
   tendrá código y, a veces, acceso a otros servicios.

Para crear el repositorio, usa el botón "New" de la página principal, o el "+" de la esquina superior.
Elige un nombre, si será público o privado, y **no** marques las opciones de crear un `README.md` ni un
`.gitignore` si ya tienes un proyecto local: el repositorio debe nacer vacío para subirle tu historial.
GitHub te muestra entonces las órdenes para conectarlo:

```bash
git remote add origin https://github.com/usuario/mi-bestiario.git
git push -u origin main
```

La primera vez que hagas `push`, Git te pedirá identificarte. En Windows y macOS, el gestor de
credenciales que se instala con Git abre el navegador para que inicies sesión en GitHub. No se usa tu
contraseña de GitHub directamente.

### La CLI `gh`

GitHub tiene además una herramienta para la terminal, `gh`, que hace desde la línea de comandos lo que
harías en la web. Se instala desde [cli.github.com](https://cli.github.com/), con
`winget install --id GitHub.cli` en Windows o `brew install gh` en macOS. Después:

```bash
gh auth login                                        # inicia sesión, con el navegador
gh repo create mi-bestiario --private --source=. --push   # crea el remoto y sube el proyecto
```

La segunda orden crea el repositorio en GitHub, lo añade como `origin` y sube tus commits, todo de una
vez. GitLab tiene una herramienta parecida, `glab`.

### Una *pull request* en GitHub

Después de subir una rama con `git push -u origin nombre-de-la-rama`, GitHub muestra en la página del
repositorio un aviso con el botón "Compare & pull request". También puedes ir a la pestaña "Pull
requests" y pulsar "New pull request".

1. **Crea la *pull request*.** Comprueba que la rama base es `main` y la de comparación, la tuya.
   Escribe un título y una descripción: qué cambia, por qué y cómo lo has probado.
2. **Revisa el diff** en la pestaña "Files changed". Puedes comentar una línea concreta pulsando el
   "+" que aparece a su izquierda.
3. **Comprueba las pruebas.** Si el repositorio tiene pruebas automáticas, su resultado aparece al final
   de la conversación.
4. **Fusiona** con el botón "Merge pull request" y confirma. GitHub ofrece borrar la rama a
   continuación.

![Esquema de la página de una pull request en GitHub. Arriba, el título, el estado "Open" y la frase que indica que se quiere fusionar la rama de la función en main. Debajo, las pestañas "Conversation", "Commits" y "Files changed", con "Files changed" destacada porque ahí se lee el diff. En la conversación, la descripción y, al final, el resultado de las pruebas automáticas y el botón "Merge pull request", también destacado.](img/06-pull-request-github.svg)

*Esquema de la interfaz de GitHub, diciembre de 2026.*

Con `gh`, el mismo flujo es:

```bash
gh pr create --fill          # crea la pull request con el título y el texto de tus commits
gh pr diff                   # muestra el diff en la terminal
gh pr merge --merge --delete-branch   # fusiona y borra la rama
```

Después de fusionar en la web o con `gh`, vuelve a `main` en tu equipo y tráete el resultado con
`git switch main` y `git pull`.

### La detección de secretos

GitHub revisa lo que subes a los repositorios públicos en busca de claves de servicios conocidos. Si
detecta una, por defecto **bloquea el `push`** y te avisa, antes de que la clave llegue a publicarse.
Es una red de seguridad útil, pero no infalible: no reconoce todos los formatos de clave, y no sustituye
a un buen `.gitignore`. Lo verás en
[Secretos y variables de entorno](12-secretos-y-variables-de-entorno.md).

## Ejemplos

### En el proyecto conductor

En la práctica del módulo publicarás tu proyecto de *El Bestiario* con estos pasos: crear el
repositorio, subirlo, trabajar en una rama, abrir una *pull request*, revisarla y fusionarla. Puedes
hacerla en GitHub, con la web o con `gh`, o en GitLab o Codeberg, con los mismos pasos y otros nombres
de botones. Si eliges Codeberg, tu proyecto necesitará una licencia libre.

### En el mundo real

Una persona que busca trabajo como desarrolladora enlaza en su currículum su perfil de GitHub. Quien
la entrevista ve sus proyectos, el historial de commits y las *pull requests* que ha hecho a proyectos
de otras personas. Un repositorio con un buen `README.md`, commits con mensajes claros y pruebas dice
más de su forma de trabajar que la lista de tecnologías del currículum.

### Contraejemplo o caso límite

Hacer un repositorio privado no lo convierte en un sitio seguro para las claves. Si algún día lo haces
público, o das acceso a otra persona, o la cuenta se ve comprometida, todo el historial queda expuesto,
incluidas las claves de commits antiguos. La detección de secretos tampoco te protege igual en los
repositorios privados. Privado o público, las claves no van en el repositorio.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa una plataforma de repositorios para tener copia de seguridad, colaborar y mostrar tu trabajo.
- Elige la plataforma por quién la usa en tu entorno y por dónde quieres que esté tu código.

**Cuándo no:**

- No uses Codeberg para proyectos que no son de software libre.
- No subas datos personales ni de clientes a un repositorio, aunque sea privado, sin permiso.

## Resumen

- GitHub, GitLab y Codeberg alojan remotos y añaden *pull requests*, revisión y pruebas automáticas.
- GitHub es la más usada; GitLab se puede instalar en servidores propios; Codeberg es europea, sin
  ánimo de lucro y solo para software libre.
- Protege tu correo y activa la verificación en dos pasos al crear la cuenta.
- La CLI `gh` crea repositorios y *pull requests* desde la terminal.
- La detección de secretos de la plataforma es una red de seguridad, no un sustituto de `.gitignore`.

## Siguiente lección

[El editor y la depuración](07-el-editor-y-la-depuracion.md)
