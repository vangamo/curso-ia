---
id: 02-03-04
titulo: "Ramas y fusiones"
parte: 02
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-03-03]
volatilidad: estable
revisado: 2026-12
---

# Ramas y fusiones

## Qué vas a aprender

- Qué es una rama y para qué sirve trabajar en una línea de desarrollo aparte.
- Cómo crear ramas, cambiar entre ellas y fusionarlas con `switch` y `merge`.
- Qué es un conflicto y cómo se resuelve.

## La idea clave

Una **rama** es una línea de desarrollo independiente: un nombre que apunta a un commit y avanza con
cada commit nuevo. Trabajas en una rama sin tocar la principal, `main`, y cuando el cambio está listo
lo **[fusionas](../../glosario.md#f)** con ella. Si las dos ramas cambiaron las mismas líneas, Git no puede decidir cuál vale y
te pide que resuelvas el **[conflicto](../../glosario.md#c)** a mano.

## Explicación

### Para qué sirven las ramas

Imagina que tu proyecto funciona y quieres añadir algo que te llevará varios días. Si trabajas
directamente en `main`, el proyecto pasa esos días a medio hacer: si surge un error urgente en otra
parte, no puedes corregirlo y publicarlo sin arrastrar tu trabajo incompleto.

Con una **[rama](../../glosario.md#r)**, `main` sigue intacta mientras trabajas. Puedes tener varias
ramas a la vez, una por tarea, y cambiar de una a otra en un segundo. Cuando una tarea está lista y
probada, la fusionas con `main`. Si sale mal, borras la rama y `main` ni se entera.

Una rama de Git es muy ligera: solo es un nombre que apunta a un commit. Crearla no copia ningún
fichero.

### Crear y cambiar de rama

```bash
git switch -c kappa      # crea la rama kappa y se cambia a ella
git branch               # lista las ramas; la actual, con un asterisco
git switch main          # vuelve a main
```

Al cambiar de rama, Git cambia los ficheros de tu carpeta para que coincidan con el último commit de
esa rama. Por eso conviene tener los cambios guardados en un commit antes de cambiar: si no, Git te
avisará de que los perderías.

En tutoriales antiguos verás `git checkout -b kappa` y `git checkout main`, que hacen lo mismo.
`switch` es la orden moderna, más clara, porque `checkout` hace también otras cosas.

### Fusionar

Para llevar los cambios de una rama a `main`, te colocas en `main` y fusionas:

```bash
git switch main
git merge kappa
```

Pueden pasar dos cosas:

- **Avance rápido** (*fast-forward*). Si `main` no ha cambiado desde que creaste la rama, Git solo
  mueve el nombre `main` hasta el último commit de la rama. No hace falta ningún commit nuevo.
- **Commit de fusión.** Si las dos ramas tienen commits nuevos, Git combina los cambios de las dos y
  crea un commit con dos padres, que une las dos líneas.

Este es el historial del proyecto de notas: en la rama `kappa` se añadió el kappa y el comportamiento
del cuélebre, mientras en `main` se anotaba que el cuélebre guarda tesoros. Después se fusionó:

```mermaid
gitGraph
    commit id: "Añade el README"
    commit id: "Añade el cuélebre"
    branch kappa
    checkout kappa
    commit id: "Añade el kappa"
    checkout main
    commit id: "Cuélebre y tesoros"
    merge kappa id: "Fusiona kappa"
```

En la terminal, `git log --oneline --graph` dibuja lo mismo con caracteres:

```text
*   0f1f6f5 Fusiona la rama kappa
|\
| * 18edbe5 Añade el kappa y el comportamiento del cuélebre
* | 95487a6 Anota que el cuélebre guarda tesoros
|/
* 8db66f5 Añade el cuélebre a las notas
* c7dfd0c Añade el README y las primeras notas
```

### Conflictos

Si las dos ramas cambiaron partes distintas de los ficheros, Git las combina solo. Pero en el ejemplo
las dos cambiaron la misma línea, la del cuélebre, y Git no sabe con cuál quedarse:

```text
Auto-merging notas.md
CONFLICT (content): Merge conflict in notas.md
Automatic merge failed; fix conflicts and then commit the result.
```

Git deja la fusión a medias y marca el conflicto dentro del fichero:

```text
Hidra: islas-aureas, nivel 16
<<<<<<< HEAD
Cuélebre: branas, nivel 13, guarda tesoros
=======
Cuélebre: branas, nivel 13, territorial
Kappa: islas-del-alba, nivel 7
>>>>>>> kappa
```

Entre `<<<<<<< HEAD` y `=======` está la versión de la rama en la que estás, `main`; entre `=======` y
`>>>>>>> kappa`, la de la otra rama. Para resolverlo:

1. Edita el fichero y déjalo como debe quedar, sin las marcas. Aquí, lo correcto es combinar las dos
   cosas: `Cuélebre: branas, nivel 13, territorial, guarda tesoros`, y la línea del kappa.
2. Guarda el fichero y márcalo como resuelto con `git add notas.md`.
3. Termina la fusión con `git commit`.

Si te lías, `git merge --abort` deshace la fusión y deja todo como estaba antes. Los editores de código
muestran los conflictos con colores y botones para elegir una versión, las dos o ninguna, pero la
decisión es tuya: Git no sabe qué es correcto, solo que hay dos versiones.

### Borrar la rama

Una vez fusionada, la rama ya no hace falta:

```bash
git branch -d kappa
```

`-d` solo borra ramas ya fusionadas, así que no puedes perder trabajo por accidente. Los commits no
desaparecen: siguen en el historial de `main`.

## Ejemplos

### En el proyecto conductor

En la práctica de este módulo añadirás una función nueva a tu proyecto de *El Bestiario* en una rama,
con ayuda de un asistente de código. Si el asistente se equivoca o el resultado no te convence, `main`
sigue funcionando y puedes borrar la rama sin más. Si sale bien, la fusionas.

### En el mundo real

En muchos equipos, nadie trabaja directamente en `main`. Cada tarea, como "añadir pago con tarjeta" o
"corregir el cálculo del IVA", tiene su rama, con un nombre que la describe. Varias personas avanzan en
paralelo, cada una en la suya, y `main` contiene siempre una versión que funciona y que se puede
publicar.

### Contraejemplo o caso límite

Una rama que vive mucho tiempo se aleja de `main`. Si pasas tres semanas en una rama mientras el resto
del equipo fusiona decenas de cambios, al final te esperan muchos conflictos, algunos difíciles de
entender. Las ramas funcionan mejor cortas: unos días como mucho. Si una tarea es grande, divídela en
partes que se puedan fusionar por separado, o trae a menudo los cambios de `main` a tu rama con
`git merge main`.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Crea una rama para cada cambio que no sea trivial, y siempre que pruebes algo que no sabes si
  funcionará, como un cambio grande propuesto por un asistente de IA.
- Fusiona las ramas en cuanto el cambio esté listo y probado.

**Cuándo no:**

- No resuelvas un conflicto eligiendo una versión a ciegas: lee las dos y decide qué es correcto.
- No mantengas ramas abiertas durante semanas: cuanto más esperan, más conflictos.

## Resumen

- Una rama es una línea de desarrollo independiente; crearla no copia ficheros.
- `git switch -c` crea una rama, `git switch` cambia de rama y `git merge` fusiona.
- Una fusión es un avance rápido si `main` no cambió, o un commit de fusión si cambiaron las dos.
- Un conflicto aparece cuando las dos ramas cambiaron las mismas líneas: se resuelve editando el
  fichero, con `git add` y `git commit`.
- `git branch -d` borra una rama ya fusionada sin perder sus commits.

## Siguiente lección

[Repositorios remotos y *pull requests*](05-repositorios-remotos-y-pull-requests.md)
