---
id: 02-03-12
titulo: "Secretos y variables de entorno"
parte: 02
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-03-03, 02-01-15]
volatilidad: estable
revisado: 2026-12
---

# Secretos y variables de entorno

## Qué vas a aprender

- Qué es una variable de entorno y cómo la lee un programa de Python.
- Cómo guardar las claves en `.env`, documentarlas en `.env.example` y mantenerlas fuera de Git.
- Qué hacer si una clave se filtra, y cómo detectar secretos antes de que lleguen al repositorio.

## La idea clave

Un **[secreto](../../glosario.md#s)** es cualquier dato que da acceso a algo: una clave de API, una
contraseña o un *token*. Nunca va escrito en el código, porque el código se copia, se comparte y se sube
a repositorios. El programa lo lee de una **[variable de entorno](../../glosario.md#v)**, un valor que
el sistema entrega al programa al arrancar, y que en desarrollo suele cargarse desde un fichero `.env`
que Git ignora. Si una clave se filtra a pesar de todo, no basta con borrarla del código: hay que
**revocarla**.

## Explicación

### Variables de entorno

Cada programa que se ejecuta recibe del sistema una lista de pares de nombre y valor: las **variables de
entorno**. Algunas las pone el sistema, como `PATH`, la lista de carpetas donde la terminal busca las
órdenes. Otras las pones tú. En Python se leen con `os.environ`:

```python
import os

print(os.environ.get("NIVEL_MINIMO"))
```

Si la variable no existe, `get` devuelve `None`. Para darle un valor, depende de la terminal, como viste
en la lección [La línea de comandos](01-la-linea-de-comandos.md). En PowerShell:

```powershell
$env:NIVEL_MINIMO = "10"
```

En bash y zsh:

```bash
export NIVEL_MINIMO=10
```

Con eso, el programa imprime `10`. La variable dura mientras la terminal esté abierta, y solo la ven los
programas que lanzas desde esa terminal. En bash también puedes darla solo para una orden:
`NIVEL_MINIMO=10 uv run python programa.py`.

Las variables de entorno sirven para todo lo que cambia de un equipo a otro sin cambiar el código: qué
proveedor usar, a qué servidor conectarse y, sobre todo, las claves. El mismo programa funciona en tu
equipo con tu clave y en un servidor con otra, sin tocar una línea.

### `.env` y `.env.example`

Escribir las claves en la terminal cada vez es incómodo. Por eso, en desarrollo, se guardan en un
fichero `.env`, con una variable por línea, y el programa lo carga al arrancar. Es lo que hace la capa
del curso, [`comun/llm.py`](../../../codigo/comun/llm.py), con la biblioteca python-dotenv:

```python
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")
```

`load_dotenv` lee el fichero y añade sus variables a `os.environ`, sin sustituir las que ya existían. A
partir de ahí, el programa lee la clave igual que cualquier otra variable de entorno.

Las dos piezas que completan el sistema:

- **`.gitignore` incluye `.env`.** Git no lo ve, así que no puede acabar en un commit por accidente.
  Lo viste en la lección [Commits e historial](03-commits-e-historial.md).
- **`.env.example` sí va al repositorio.** Tiene los mismos nombres de variables, pero vacíos, con
  comentarios que explican cada una. Quien clona el proyecto lo copia como `.env` y rellena sus valores.
  Es lo que hiciste con el [`.env.example`](../../../codigo/.env.example) del curso.

En un servidor de producción no suele haber fichero `.env`: las variables las pone la plataforma donde
se ejecuta el programa, o un **gestor de secretos**, un servicio que guarda las claves cifradas y las
entrega solo a los programas autorizados. El código no cambia: sigue leyendo `os.environ`.

### Lo que entra en Git se queda en Git

Imagina que subes por error tu `.env` en un commit, te das cuenta y lo borras en el siguiente. El
fichero ya no está en tu carpeta, pero el historial guarda todos los commits:

```text
$ git log -p -S "API_KEY" --oneline
703a29f Quita .env y añade .gitignore
diff --git a/.env b/.env
deleted file mode 100644
...
-MISTRAL_API_KEY=clave-de-ejemplo-123
d27bb99 Primera versión
diff --git a/.env b/.env
new file mode 100644
...
+MISTRAL_API_KEY=clave-de-ejemplo-123
```

`git log -S "texto"` busca los commits en los que aparece o desaparece un texto, y `-p` muestra su diff.
Cualquiera que tenga una copia del repositorio puede hacer esta búsqueda, o directamente
`git show d27bb99:.env`. Si ese repositorio se subió a una plataforma pública, hay programas que
recorren los repositorios buscando claves de forma automática, y las encuentran en minutos.

### Si una clave se filtra

El orden importa:

1. **Revócala ya.** Entra en la consola del proveedor, borra o desactiva la clave y crea una nueva. Es
   lo único que de verdad la inutiliza. Borrarla del repositorio después no sirve de nada si alguien ya
   la copió.
2. **Revisa el uso.** Mira en la consola del proveedor si ha habido consumo que no reconoces.
3. **Pon la nueva clave en `.env`**, no en el código, y comprueba que `.env` está en `.gitignore`.
4. **Limpia el historial solo si hace falta.** Hay herramientas para reescribir el historial de Git y
   eliminar un fichero de todos los commits, pero son delicadas y obligan a todo el equipo a volver a
   clonar. Con la clave ya revocada, lo que queda en el historial no da acceso a nada.

### Detectar secretos antes de que lleguen

- **Mira `git status` y `git diff --staged` antes de cada commit.** Un `.env` o una clave en el diff se
  ven a simple vista.
- **Busca en el historial** con `git log -p -S "API_KEY"` o con el principio típico de las claves de tu
  proveedor.
- **Usa un detector.** Hay herramientas de código abierto que revisan el repositorio o cada commit en
  busca de patrones de claves conocidos, y las plataformas de repositorios lo hacen al recibir un `push`,
  como viste en la lección [GitHub y sus alternativas hoy](06-github-y-sus-alternativas-hoy.md).

## Ejemplos

### En el proyecto conductor

Todos los programas del curso que llaman a un LLM leen la clave a través de `comun/llm.py`, que carga
`codigo/.env`. Si un día quieres probar otro proveedor, cambias `LLM_PROVIDER` en `.env` o en la
terminal, y ningún programa cambia. Y si compartes tu carpeta del curso o la subes a un repositorio, tu
clave no va con ella, porque `.env` está en el `.gitignore`.

### En el mundo real

Una persona sube a un repositorio público un programa de prueba con una clave de un servicio en la nube
escrita en el código. Esa misma noche, alguien la encuentra y la usa para lanzar servidores a su
nombre. La factura llega al final del mes. La lección
[Qué no compartir con un asistente](../../01-usar-la-ia/06-uso-responsable/01-que-no-compartir-con-un-asistente.md)
lo planteaba desde el lado del usuario; aquí la protección es técnica: la clave no debe estar nunca en el
código. La seguridad de los sistemas de IA en producción, secretos incluidos, la verás en la Parte VI,
Módulo 13.

### Contraejemplo o caso límite

Un `.env` protege la clave del repositorio, pero no de todo. Un programa que imprime
`os.environ` entero para depurar, un mensaje de error que incluye las cabeceras de la petición o una
celda de un *notebook* que muestra la clave dejan el secreto en la pantalla, en un fichero de registro
o en el `.ipynb`, desde donde puede acabar en un commit, una captura o un mensaje a un asistente de IA.
Trata la clave como secreta también mientras el programa se ejecuta: no la imprimas nunca.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Lee de variables de entorno cualquier clave y cualquier valor que cambia entre equipos o entornos.
- Mantén un `.env.example` actualizado cada vez que el programa necesite una variable nueva.

**Cuándo no:**

- No escribas nunca una clave en el código, ni siquiera "solo para probar un momento".
- No compartas tu `.env` por correo, chat ni capturas de pantalla: si alguien necesita una clave, que
  cree la suya.

## Resumen

- Las variables de entorno llevan al programa valores que cambian entre equipos; Python las lee con
  `os.environ`.
- En desarrollo, las claves van en `.env`, que carga python-dotenv y que `.gitignore` excluye.
- `.env.example` documenta las variables necesarias, sin valores, y sí va al repositorio.
- Lo que entra en un commit se queda en el historial: una clave filtrada se revoca, no basta con
  borrarla.
- Revisa el diff antes de cada commit y usa detectores de secretos.

## Siguiente lección

[Desarrollo asistido por IA](13-desarrollo-asistido-por-ia.md)
