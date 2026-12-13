---
id: 02-03-03
titulo: "Commits e historial"
parte: 02
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-03-02]
volatilidad: estable
revisado: 2026-12
---

# Commits e historial

## Qué vas a aprender

- Las órdenes del día a día de Git: `init`, `status`, `add`, `commit`, `log` y `diff`.
- Cómo usar `.gitignore` para que Git no vea ciertos ficheros.
- Qué hace que un commit sea bueno: un solo cambio, completo, con un mensaje que explica el porqué.

## La idea clave

El ciclo de Git es siempre el mismo: cambias ficheros, miras qué ha cambiado con `status` y `diff`,
eliges qué guardar con `add` y lo guardas con `commit`, con un mensaje. Un buen commit hace **una sola
cosa** y la explica, de modo que el historial se lee como un diario del proyecto. Y `.gitignore` le dice
a Git qué ficheros no debe guardar nunca, como el de las claves.

## Explicación

### Crear un repositorio

Dentro de la carpeta del proyecto, `git init` crea el repositorio, es decir, la carpeta oculta `.git`.
Los ejemplos de esta lección son de un proyecto de notas sobre el canon, con un `README.md` y un
fichero `notas.md`:

```bash
mkdir mi-bestiario
cd mi-bestiario
git init
```

Git está en inglés en la mayoría de los equipos, y sus mensajes también. Las salidas de esta lección
son reales; tus *hashes* serán distintos.

### `status`: qué ha cambiado

`git status` es la orden que más vas a usar. Dice en qué rama estás y qué ficheros han cambiado, en qué
zona está cada uno:

```text
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	.gitignore
	README.md
	notas.md

nothing added to commit but untracked files present (use "git add" to track)
```

"Untracked" significa que Git ve los ficheros, pero no los sigue: todavía no forman parte de ningún
commit. Fíjate en que no aparece `.env`, que también está en la carpeta. Lo explica `.gitignore`, más
abajo.

### `add` y `commit`: preparar y guardar

`git add` pasa cambios al área de preparación, y `git commit` los guarda con un mensaje:

```bash
git add README.md notas.md .gitignore
git commit -m "Añade el README y las primeras notas"
```

```text
[main (root-commit) c7dfd0c] Añade el README y las primeras notas
 3 files changed, 5 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 README.md
 create mode 100644 notas.md
```

`git add .` prepara todos los cambios de la carpeta de una vez. Es cómodo, pero añade también lo que
no querías; mira antes `git status`. `git commit -am "mensaje"` prepara y guarda de una vez todos los
cambios de ficheros que Git **ya sigue**, pero no añade ficheros nuevos.

### `diff`: qué ha cambiado exactamente

Después de añadir una línea a `notas.md`, `git diff` muestra el cambio antes de guardarlo:

```text
diff --git a/notas.md b/notas.md
index bbe8df2..e2b2fb1 100644
--- a/notas.md
+++ b/notas.md
@@ -1 +1,2 @@
 Hidra: islas-aureas, nivel 16
+Cuélebre: branas, nivel 13
```

Las líneas que empiezan por `+` se han añadido, y las que empiezan por `-`, borrado. Las demás son
contexto. La línea `@@` dice en qué parte del fichero está el cambio. Este formato, el ***[diff](../../glosario.md#d)***, es el
que leerás para revisar cualquier cambio, también los que haga un asistente de IA. `git diff` muestra
lo que aún no has preparado; `git diff --staged`, lo que ya está preparado para el commit.

### `log`: el historial

`git log` muestra los commits, del más reciente al más antiguo. Con `--oneline`, uno por línea:

```text
8db66f5 Añade el cuélebre a las notas
c7dfd0c Añade el README y las primeras notas
```

`git log -p` muestra además el diff de cada commit, y `git show 8db66f5`, el de uno solo.

### `.gitignore`: lo que Git no debe ver

`.gitignore` es un fichero de texto, en la raíz del repositorio, con un patrón por línea. Git ignora
los ficheros que coinciden: no aparecen en `status` y `git add .` no los añade. En el ejemplo contiene
una sola línea, `.env`, y por eso el fichero de las claves no aparecía.

Un `.gitignore` típico de un proyecto de Python como el del curso:

```text
# Secretos
.env

# Entorno virtual y cachés de Python
.venv/
__pycache__/
.pytest_cache/

# Ficheros que generan los programas
summary.json
```

Las líneas que empiezan por `#` son comentarios, y una barra al final indica una carpeta. `.gitignore`
solo afecta a ficheros que Git no sigue todavía: si ya guardaste un fichero en un commit, añadirlo
después a `.gitignore` no lo borra del historial.

### Qué es un buen commit

- **Un solo cambio lógico.** "Añade el kappa" en un commit, "Corrige el nivel del cuélebre" en otro.
  Si el mensaje necesita un "y además", probablemente son dos commits.
- **Completo.** Después del commit, el proyecto funciona y las pruebas pasan.
- **Con un mensaje que explica el porqué.** El diff ya dice qué cambió; el mensaje dice para qué. La
  convención habitual es una primera línea corta, de unos 50 caracteres, en imperativo o en presente:
  "Añade", "Corrige", "Quita". Si hace falta, una línea en blanco y una explicación más larga.

Compara "cambios" o "arreglos varios" con "Corrige el nivel del cuélebre: faltaba el ajuste por
tamaño enorme". El segundo se entiende dentro de un año.

## Ejemplos

### En el proyecto conductor

El curso entero está en un repositorio de Git. Su `.gitignore` incluye `.env`, y por eso el
[`README.md` de `codigo/`](../../../codigo/README.md) puede decir que tu clave nunca se subirá con el
proyecto. En la práctica de este módulo crearás tu propio repositorio con tus programas de *El
Bestiario*, con su `.gitignore`.

### En el mundo real

Una persona revisa por qué una función de una aplicación hace algo extraño. Con `git log -p` sobre ese
fichero encuentra el commit que la cambió, hace dos años, con el mensaje "Redondea hacia abajo los
descuentos: lo exige el contrato con el proveedor". Sin ese mensaje, habría "corregido" el redondeo y
roto el contrato.

### Contraejemplo o caso límite

Un commit gigante, "Avances de la semana", con 40 ficheros cambiados, es casi inútil. Si introduce un
error, no puedes deshacer solo la parte que falla sin perder todo lo demás, y nadie puede revisarlo con
atención. Es el problema típico de aceptar de una vez todos los cambios de un asistente de IA: guárdalos
en commits pequeños, uno por cada cosa que pediste.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Haz un commit cada vez que completas un paso que funciona, aunque sea pequeño.
- Mira siempre `git status` y `git diff` antes de hacer un commit.

**Cuándo no:**

- No hagas commits de código que no funciona en la rama principal: si quieres guardar un trabajo a
  medias, hazlo en una rama, como verás en la próxima lección.
- No uses `git add .` sin mirar antes `git status`: es la forma más común de subir algo que no debías.

## Resumen

- `git init` crea un repositorio; `git status` dice qué ha cambiado y dónde está cada cambio.
- `git add` prepara cambios y `git commit -m` los guarda con un mensaje.
- `git diff` muestra los cambios línea a línea, y `git log`, el historial.
- `.gitignore` lista los ficheros que Git no debe seguir, empezando por `.env`.
- Un buen commit hace una sola cosa, deja el proyecto funcionando y explica el porqué.

## Siguiente lección

[Ramas y fusiones](04-ramas-y-fusiones.md)
