---
id: 02-03-02
titulo: "Control de versiones con Git"
parte: 02
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-03-01]
volatilidad: estable
revisado: 2026-12
---

# Control de versiones con Git

## Qué vas a aprender

- Qué problema resuelve el control de versiones y por qué es imprescindible al programar, también con
  IA.
- Cómo piensa Git: instantáneas, historial y área de preparación.
- Cómo instalar Git y configurarlo por primera vez.

## La idea clave

El **[control de versiones](../../glosario.md#c)** guarda el historial de un proyecto como una serie de **instantáneas**:
fotos del estado de todos sus ficheros en un momento, cada una con un mensaje que explica qué cambió y
por qué. Con ese historial puedes ver qué hiciste, volver a cualquier versión anterior y trabajar en
paralelo con otras personas sin pisaros. **Git** es la herramienta de control de versiones que usa
casi todo el sector.

## Explicación

### El problema: `notas-final-v2-BUENA.md`

Sin control de versiones, la forma habitual de guardar versiones es copiar el fichero con otro nombre:
`bestiario.md`, `bestiario-v2.md`, `bestiario-final.md`, `bestiario-final-de-verdad.md`. Al cabo de
una semana nadie sabe qué cambió entre una y otra, cuál es la buena ni qué se perdió por el camino. Si
dos personas editan a la vez, una acaba sobrescribiendo el trabajo de la otra.

Con código es peor: un cambio en un fichero puede romper otro, y sin historial es difícil saber qué
cambio introdujo un error. Y con un asistente de IA que modifica varios ficheros de una vez, poder ver
exactamente qué ha cambiado, y deshacerlo, deja de ser una comodidad para convertirse en una necesidad.
Lo verás en la lección [Desarrollo asistido por IA](13-desarrollo-asistido-por-ia.md).

### Cómo piensa Git: instantáneas

Git no guarda cada fichero por separado, sino el proyecto entero. Cada vez que le dices "guarda este
estado", hace un **[commit](../../glosario.md#c)**: una instantánea de todos los ficheros del proyecto,
con un mensaje, la autoría, la fecha y una referencia al commit anterior. La cadena de commits es el
**historial**. Para no ocupar espacio sin sentido, los ficheros que no cambian no se copian: el commit
apunta a la versión que ya tenía guardada.

Cada commit tiene un identificador único, un ***hash***, una cadena como `8db66f5c2a...`, que suele
mostrarse abreviada a sus primeros siete caracteres. Con él puedes volver a ese estado exacto en
cualquier momento.

Todo esto vive en una carpeta oculta, `.git`, dentro del proyecto. La carpeta del proyecto con su
historial es un **[repositorio](../../glosario.md#r)**. No necesitas ningún servidor: Git funciona
entero en tu ordenador, sin conexión.

### Las tres zonas

Git distingue tres sitios donde puede estar un cambio:

1. **El directorio de trabajo.** Los ficheros tal como los ves y los editas.
2. **El área de preparación** (en inglés, *staging area* o *index*). Los cambios que has elegido para
   el próximo commit.
3. **El repositorio.** Los commits ya guardados en el historial.

```mermaid
flowchart LR
    A["Directorio de trabajo<br/>(editas)"] -- "git add" --> B["Área de preparación<br/>(eliges)"]
    B -- "git commit" --> C["Repositorio<br/>(guardas)"]
```

El área de preparación parece un paso de más, pero tiene sentido: te deja elegir qué entra en cada
commit. Si has corregido un error y, de paso, has empezado otra cosa, puedes guardar solo la corrección
en un commit con su propio mensaje, y dejar lo demás para después. Cada commit cuenta una sola historia.

### Instalar Git

- **Windows.** Descarga el instalador desde [git-scm.com](https://git-scm.com/), o usa
  `winget install --id Git.Git -e`. Las opciones por defecto del instalador sirven.
- **macOS.** Escribe `git --version` en la terminal: si no está instalado, el sistema ofrece instalar
  las herramientas de desarrollo de Apple, que lo incluyen. También vale `brew install git`.
- **Linux.** Usa el gestor de paquetes de tu distribución, como `sudo apt install git`.

Comprueba que funciona con `git --version`. Después, dile a Git quién eres. Se hace una vez por equipo,
y el nombre y el correo aparecerán en cada commit:

```bash
git config --global user.name "Tu nombre"
git config --global user.email "tu-correo@example.com"
git config --global init.defaultBranch main
```

La tercera línea hace que la rama principal de los repositorios nuevos se llame `main`, el nombre
habitual hoy. Qué es una rama lo verás en la lección [Ramas y fusiones](04-ramas-y-fusiones.md).

Si vas a publicar tus repositorios, piensa qué correo pones: será visible en el historial. Las
plataformas de repositorios ofrecen una dirección anónima para esto; lo verás en la lección
[GitHub y sus alternativas hoy](06-github-y-sus-alternativas-hoy.md).

## Ejemplos

### En el proyecto conductor

Imagina que mantienes tus propias notas sobre las criaturas del canon. El lunes apuntas la hidra; el
martes, el cuélebre; el miércoles cambias el nivel del cuélebre y te das cuenta de que te has
equivocado. Con Git, cada día es un commit con su mensaje, como "Añade el cuélebre a las notas". El
jueves puedes ver qué cambió el miércoles, línea a línea, y deshacerlo sin tocar lo demás.

### En el mundo real

Un equipo de cinco personas mantiene la aplicación de una tienda. Un viernes, la página de pago deja de
funcionar. Con el historial de Git ven los commits de la semana, encuentran el que cambió el cálculo de
los gastos de envío y lo deshacen en minutos. Después, con calma, corrigen el error y lo vuelven a
publicar. Sin historial, habrían tenido que buscar a ciegas en miles de líneas.

### Contraejemplo o caso límite

Git está pensado para ficheros de texto, como código, Markdown o configuración, en los que puede
mostrar qué líneas cambiaron. Con ficheros binarios grandes, como vídeos, modelos de IA de varios
gigabytes o bases de datos, solo puede decir "ha cambiado", y cada versión ocupa el fichero entero: el
repositorio crece sin control. Para esos ficheros hay herramientas específicas, y los datos y modelos se
guardan aparte, como verás en la Parte III.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Pon bajo control de versiones cualquier proyecto de código desde el primer día, aunque trabajes sin
  equipo.
- Úsalo también para textos que evolucionan, como documentación, configuración o las fichas de un mundo
  de ficción.

**Cuándo no:**

- No guardes en Git ficheros binarios grandes ni datos que se regeneran, como entornos virtuales o
  resultados de un programa.
- No guardes nunca claves ni contraseñas: lo que entra en el historial se queda ahí. Lo verás en
  [Secretos y variables de entorno](12-secretos-y-variables-de-entorno.md).

## Resumen

- El control de versiones guarda el historial de un proyecto como una cadena de instantáneas, los
  commits.
- Cada commit tiene un mensaje, una autoría, una fecha y un *hash* que lo identifica.
- Un cambio pasa por tres zonas: el directorio de trabajo, el área de preparación y el repositorio.
- Git funciona entero en tu equipo, sin servidor; el historial vive en la carpeta `.git`.
- Tras instalarlo, configura tu nombre, tu correo y `main` como rama principal.

## Siguiente lección

[Commits e historial](03-commits-e-historial.md)
