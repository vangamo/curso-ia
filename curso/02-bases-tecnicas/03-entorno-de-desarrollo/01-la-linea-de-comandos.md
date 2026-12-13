---
id: 02-03-01
titulo: "La línea de comandos"
parte: 02
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-01-02]
volatilidad: estable
revisado: 2026-12
---

# La línea de comandos

## Qué vas a aprender

- Qué es la terminal y por qué la usan a diario quienes programan.
- Cómo moverte por las carpetas, con rutas relativas y absolutas.
- Las órdenes básicas en PowerShell, en Windows, y en bash o zsh, en macOS y Linux.

## La idea clave

La **[terminal](../../glosario.md#t)** es una ventana en la que le das órdenes al ordenador escribiéndolas, en lugar de hacer
clic. Siempre está "dentro" de una carpeta, la **[ruta](../../glosario.md#r) actual**, y cada orden trabaja sobre ella. Con
una docena de órdenes puedes moverte por tus proyectos, ver qué hay, buscar dentro de los ficheros y
lanzar programas. Casi todas las herramientas de desarrollo, de Git a uv, se usan desde ahí.

## Explicación

### Por qué escribir órdenes

En la lección
[Instalar Python y ejecutar tu primer programa](../01-python-para-ia/02-instalar-python-y-ejecutar-tu-primer-programa.md)
abriste la terminal para instalar uv, y desde entonces la has usado para ejecutar cada programa. Aquí
la verás a fondo.

Una interfaz gráfica es cómoda para tareas sueltas; la terminal gana en tres cosas. Es **precisa**:
una orden hace exactamente lo que dice, sin depender de dónde estaba el ratón. Es **repetible**: puedes
copiarla en una lección, en un documento o en un programa, y otra persona obtiene el mismo resultado.
Y es **combinable**: el resultado de una orden puede alimentar a la siguiente. Por eso los agentes de
código que viste en la Parte I trabajan sobre todo con la terminal.

El programa que interpreta las órdenes se llama ***shell***. En Windows, el habitual es
**PowerShell**; en macOS, **zsh**, y en Linux, **bash**. zsh y bash son casi iguales para lo básico, y
este curso los trata como uno solo. PowerShell es distinto, aunque acepta muchas órdenes con el mismo
nombre.

### Anatomía de una orden

```text
uv run python hello.py
```

La primera palabra es el **programa**, `uv`. Lo demás son sus **argumentos**: aquí, una
suborden, `run`, y lo que tiene que ejecutar. Muchos programas aceptan también **opciones**, que
empiezan por uno o dos guiones, como `--version` o `-m`. Casi todos explican sus opciones con `--help`.

Antes del cursor, la terminal muestra el ***prompt***, normalmente con la ruta actual, como
`PS C:\Users\ana>` en PowerShell o `ana@portatil:~$` en bash. No se escribe: indica que la terminal
espera una orden.

### Dónde estás: la ruta actual

La terminal siempre trabaja en una carpeta. `pwd` la muestra, y `cd` la
cambia:

| Para... | PowerShell | bash y zsh |
| --- | --- | --- |
| Ver la carpeta actual | `pwd` | `pwd` |
| Entrar en una carpeta | `cd codigo` | `cd codigo` |
| Subir a la carpeta de arriba | `cd ..` | `cd ..` |
| Ir a tu carpeta personal | `cd ~` | `cd ~` |
| Ver qué hay en la carpeta | `ls` o `dir` | `ls` |
| Ver también los ficheros ocultos | `ls -Force` | `ls -a` |
| Crear una carpeta | `mkdir notas` | `mkdir notas` |
| Ver el contenido de un fichero | `cat hidra.md` | `cat hidra.md` |
| Copiar, mover y borrar | `cp`, `mv`, `rm` | `cp`, `mv`, `rm` |

En PowerShell, `ls`, `cat` o `rm` son alias, nombres cortos para sus órdenes propias, como
`Get-ChildItem`. Las opciones, en cambio, son distintas: `ls -a` falla en PowerShell.

`rm` borra **sin papelera**: lo borrado no se recupera. Antes de usarlo, comprueba dónde estás y qué
vas a borrar.

### Rutas relativas y absolutas

Una **ruta** dice dónde está un fichero. Hay dos formas de escribirla:

- **Absoluta**: desde la raíz del disco. `C:\Users\ana\curso-ia\codigo` en Windows, o
  `/home/ana/curso-ia/codigo` en Linux. Funciona estés donde estés.
- **Relativa**: desde la ruta actual. Si estás en `curso-ia`, la misma carpeta es `codigo`. `..` es la
  carpeta de arriba y `.`, la actual. Así, `../proyectos` significa "sube un nivel y entra en
  `proyectos`".

Windows separa las carpetas con `\` y macOS y Linux con `/`, pero PowerShell acepta las dos. Es lo que
viste en la lección [Leer y escribir ficheros](../01-python-para-ia/08-leer-y-escribir-ficheros.md):
una ruta relativa depende de dónde está la terminal, y por eso los programas del curso se ejecutan desde
`codigo/`.

### Tres trucos que ahorran tiempo

- **Tabulador.** Escribe el principio de un nombre y pulsa Tab: la terminal lo completa. Evita erratas
  en nombres largos.
- **Flechas arriba y abajo.** Recuperan las órdenes anteriores para repetirlas o corregirlas.
- **Ctrl + C.** Detiene la orden que se está ejecutando, por ejemplo un programa que no termina.

### Las variables de entorno, en una frase

Cada terminal tiene unas **variables de entorno**, pares de nombre y valor que los programas pueden
leer, como la carpeta personal o la lista de carpetas donde buscar programas, el `PATH`. Las verás a
fondo en la lección [Secretos y variables de entorno](12-secretos-y-variables-de-entorno.md), porque
son una forma de pasar claves a los programas.

## Ejemplos

### En el proyecto conductor

Desde la carpeta del curso, entra en las fichas de criatura y cuéntalas. En PowerShell:

```powershell
cd proyectos\el-bestiario\criaturas
(Get-ChildItem *.md).Count
Select-String -Path *.md -Pattern "comportamiento: hostil" -List
```

En bash o zsh:

```bash
cd proyectos/el-bestiario/criaturas
ls *.md | wc -l
grep -l "comportamiento: hostil" *.md
```

`*.md` es un **comodín**: todos los ficheros que terminan en `.md`. La segunda orden cuenta los
ficheros; en bash, la barra vertical `|` pasa la salida de `ls` a `wc -l`, que cuenta líneas. La tercera
busca un texto dentro de los ficheros y lista los que lo contienen: `grep` en bash y `Select-String`
en PowerShell.

### En el mundo real

Una persona de análisis de datos recibe cada lunes 50 ficheros CSV de ventas. Con la interfaz gráfica,
tendría que abrirlos uno a uno para buscar los de una tienda. Con la terminal, una orden lista los que
mencionan esa tienda, y otra los copia a una carpeta. Como las órdenes son texto, las guarda en un
fichero y el lunes siguiente las repite sin pensar.

### Contraejemplo o caso límite

Las órdenes del ejemplo del proyecto conductor dan 23 ficheros, no 22, y la búsqueda de hostiles
devuelve once nombres, no diez. El fichero de más es `_plantilla.md`, la plantilla de las fichas, que
contiene el texto de ejemplo `comportamiento: hostil`. La terminal hace exactamente lo que le pides:
"todos los `.md`" incluye la plantilla. Los programas del curso la excluyen porque su nombre empieza por
`_`. Antes de fiarte de un recuento, mira qué ficheros ha contado.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa la terminal para ejecutar programas, instalar herramientas y trabajar con Git: es la forma
  habitual en todo el curso.
- Úsala para tareas repetitivas sobre muchos ficheros, y guarda las órdenes para repetirlas.

**Cuándo no:**

- Para tareas visuales, como revisar imágenes o editar un documento con formato, la interfaz gráfica es
  más cómoda.
- No copies órdenes de una web que no entiendes, sobre todo si usan `rm`, piden permisos de
  administrador o descargan y ejecutan un programa en una sola línea. Lee antes qué hacen.

## Resumen

- La terminal ejecuta órdenes escritas: un programa seguido de sus argumentos y opciones.
- Siempre trabaja en una carpeta, la ruta actual: `pwd` la muestra y `cd` la cambia.
- Una ruta absoluta va desde la raíz; una relativa, desde la carpeta actual, con `..` para subir.
- PowerShell y bash comparten muchos nombres de órdenes, pero no sus opciones.
- Tab completa nombres, las flechas recuperan órdenes y Ctrl + C detiene la que está en marcha.

## Siguiente lección

[Control de versiones con Git](02-control-de-versiones-con-git.md)
