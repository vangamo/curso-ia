---
id: 02-03-05
titulo: "Repositorios remotos y pull requests"
parte: 02
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-03-04]
volatilidad: estable
revisado: 2026-12
---

# Repositorios remotos y *pull requests*

## Qué vas a aprender

- Qué es un repositorio remoto y cómo se sincroniza con el tuyo con `clone`, `push` y `pull`.
- Qué es una *pull request* y cómo encaja en el trabajo con ramas.
- Cómo revisar el código de otra persona, o el de un asistente de IA, antes de fusionarlo.

## La idea clave

Un **[repositorio remoto](../../glosario.md#r)** es una copia del repositorio en otro sitio, normalmente un servidor, que
sirve de punto de encuentro. Cada persona trabaja en su copia local y sincroniza con el remoto:
`push` sube sus commits y `pull` baja los de los demás. Una ***pull request*** es una petición para
fusionar una rama en otra, que permite a otra persona **revisar** el cambio antes de que entre en
`main`.

## Explicación

### Del repositorio local al remoto

Hasta ahora, todo tu historial vivía en la carpeta `.git` de tu equipo. Si el disco falla, lo pierdes; y
nadie más puede trabajar contigo. Un **remoto** es otro repositorio con el mismo historial, en un
servidor al que todo el equipo tiene acceso. Git no distingue entre "el original" y "las copias": todos
los repositorios son completos, y el remoto es simplemente el que el equipo acuerda usar como
referencia.

Las plataformas de repositorios, como las que verás en la próxima lección, alojan remotos y añaden
herramientas para colaborar. Pero Git funciona igual con cualquier remoto: los ejemplos de esta lección
usan como remoto una carpeta de otro disco, y las órdenes son las mismas que con un servidor.

### Conectar, subir y bajar

Si ya tienes un repositorio local, le añades un remoto con un nombre, por convención `origin`, y una
dirección:

```bash
git remote add origin https://servidor.example/ana/mi-bestiario.git
git remote -v
```

`git remote -v` lista los remotos. Para subir tus commits:

```bash
git push -u origin main
```

`-u` hace que tu rama `main` recuerde su pareja en el remoto, `origin/main`, y a partir de entonces
basta con `git push`. Si el remoto está vacío, se crea la rama:

```text
branch 'main' set up to track 'origin/main'.
To ../remoto.git
 * [new branch]      main -> main
```

Para empezar desde un repositorio que ya existe en un remoto, lo **clonas**: `git clone <dirección>`
descarga el historial completo y crea la carpeta con los ficheros. El remoto queda configurado como
`origin`.

Cuando otra persona sube commits, los traes con `git pull`. En el ejemplo, Luis añadió el zmey desde
su copia, y Ana lo trae:

```text
Updating 0f1f6f5..957cc07
Fast-forward
 notas.md | 1 +
 1 file changed, 1 insertion(+)
```

`pull` hace dos cosas: descarga los commits nuevos (`git fetch`) y los fusiona con tu rama (`git
merge`). Si tú también tenías commits nuevos, puede haber un conflicto, que se resuelve como en la
lección anterior.

Si intentas hacer `push` y el remoto tiene commits que tú no tienes, Git lo rechaza: primero tienes que
hacer `pull`, integrar esos cambios y volver a intentarlo. Así nadie sobrescribe el trabajo de otra
persona.

### La *pull request*

En un equipo, fusionar una rama en `main` directamente tiene un riesgo: nadie más ha visto el cambio.
La ***[pull request](../../glosario.md#p)*** (en algunas plataformas, *merge request*) resuelve eso. El
flujo es:

1. Creas una rama y haces tus commits, como en la lección anterior.
2. Subes la rama al remoto con `git push -u origin nombre-de-la-rama`.
3. En la plataforma, abres una *pull request*: "quiero fusionar `nombre-de-la-rama` en `main`", con un
   título y una descripción de qué cambia y por qué.
4. Otra persona **revisa** el cambio: lee el diff, comenta líneas concretas, pide cambios o lo aprueba.
5. Si pide cambios, haces más commits en la misma rama y los subes; la *pull request* se actualiza sola.
6. Cuando está aprobada, se fusiona, normalmente con un botón de la plataforma, y la rama se borra.

La *pull request* no es una orden de Git, sino una función de las plataformas, pero todas la ofrecen con
el mismo flujo. Muchas ejecutan además las pruebas automáticamente en cada *pull request*, y no permiten
fusionar si fallan.

### Revisar código

Revisar un cambio no es buscar erratas, sino responder a unas preguntas:

- **¿Hace lo que dice la descripción?** Y nada más: los cambios no relacionados van en otra *pull
  request*.
- **¿Es correcto?** Casos límite, errores no tratados, datos que pueden faltar.
- **¿Se entiende?** Nombres claros, comentarios donde hacen falta, funciones que hacen una cosa.
- **¿Tiene pruebas, y pasan?**
- **¿Hay algo que no debería estar?** Claves, ficheros generados, datos personales.

Los comentarios se dirigen al código, no a la persona: "esta función no trata el caso de una ficha sin
región", no "te has olvidado de...". Y revisar también vale para ti: leer tu propio diff en la
*pull request* antes de fusionarlo detecta muchos errores, sobre todo si el código lo escribió un
asistente de IA.

## Ejemplos

### En el proyecto conductor

En la práctica de este módulo subirás tu proyecto de *El Bestiario* a un remoto, añadirás una función
en una rama y abrirás una *pull request* que revisarás tú, leyendo el diff, antes de fusionarla.
Aunque trabajes sin equipo, el flujo te obliga a mirar el cambio completo una vez más.

### En el mundo real

En un proyecto de código abierto, cualquiera puede proponer una mejora, pero solo unas pocas personas
pueden fusionar. Quien quiere contribuir hace una copia del repositorio, un *fork*, crea una rama,
hace su cambio y abre una *pull request* hacia el original. Las personas que mantienen el proyecto
revisan el cambio, piden ajustes y deciden si entra. Así se construyen proyectos con miles de
contribuciones de personas que no se conocen.

### Contraejemplo o caso límite

Una *pull request* de 3.000 líneas que mezcla una función nueva, una reorganización de carpetas y
cambios de formato no se puede revisar de verdad: quien revisa acaba aprobando sin leer. La revisión
solo funciona con cambios pequeños y de un solo tema. Si un asistente de IA genera un cambio enorme,
divídelo en varias *pull requests* antes de pedir que alguien lo revise.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Sube tus repositorios a un remoto, aunque trabajes sin equipo: es tu copia de seguridad.
- Usa *pull requests* para todo cambio a `main` en un proyecto compartido, y revisa tu propio diff
  aunque no haya nadie más.

**Cuándo no:**

- No hagas `push` de una rama compartida sin haber hecho `pull` antes.
- No apruebes una *pull request* que no has leído, ni pidas revisión de una que no podrías revisar tú.

## Resumen

- Un remoto es otra copia completa del repositorio que el equipo usa como punto de encuentro.
- `git clone` copia un remoto, `git push` sube tus commits y `git pull` baja los de los demás.
- Una *pull request* propone fusionar una rama y permite revisar el cambio antes.
- Revisar es comprobar que el cambio hace lo que dice, es correcto, se entiende, tiene pruebas y no
  incluye nada que no deba.
- Las revisiones funcionan con cambios pequeños y de un solo tema.

## Siguiente lección

[GitHub y sus alternativas hoy](06-github-y-sus-alternativas-hoy.md)
