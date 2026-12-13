---
id: 02-03-14
titulo: "Publica tu Bestiario en GitHub"
parte: 02
modulo: 03
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [02-03-06, 02-03-12, 02-03-13, 02-02-13]
volatilidad: estable
revisado: 2026-12
---

# Publica tu Bestiario en GitHub

## Qué vas a aprender

- A crear desde cero un repositorio propio, con tu código, sus pruebas y su `.gitignore`, y a
  publicarlo en una plataforma.
- A añadir una función nueva con un asistente de código siguiendo el flujo completo: rama, diff,
  pruebas, *pull request* y fusión.
- A comprobar que ninguna clave ha llegado al historial.

**Tiempo estimado:** entre una hora y una hora y media.

## La idea clave

Hasta ahora has trabajado dentro de la carpeta del curso. En esta práctica sacas tus programas a **un
repositorio tuyo**, con su propio proyecto de uv, y lo publicas. Después añades una función con ayuda de
un asistente, pero sin saltarte nada: rama, diff leído, pruebas en verde, *pull request* revisada y
fusión. Al final, compruebas que tu clave no está en ningún commit. Es el flujo de un equipo de
desarrollo, en pequeño.

## Explicación

La práctica tiene cuatro pasos. Los ejemplos usan GitHub; en GitLab o Codeberg los pasos son los mismos,
como viste en la lección [GitHub y sus alternativas hoy](06-github-y-sus-alternativas-hoy.md).

### Paso 1: un repositorio con tus prácticas

Crea una carpeta **fuera** de la del curso, por ejemplo junto a ella, y prepara el proyecto:

```bash
mkdir mi-bestiario
cd mi-bestiario
uv init --name mi-bestiario
```

`uv init` crea `pyproject.toml`, `README.md`, `.python-version`, un `.gitignore` para Python, un
`main.py` de ejemplo, que puedes borrar, y además el repositorio de Git. Copia después, desde la carpeta
`codigo/` del curso:

| Desde el curso | A tu repositorio |
| --- | --- |
| `comun/__init__.py`, `comun/llm.py` y `comun/canon.py` | `comun/` |
| Tu práctica del Módulo 1, `agent.py` y `test_agent.py` | `agente/` |
| Tu práctica del Módulo 2, `similar_creatures.py` y su prueba | `parecidas/` |
| Las fichas de `proyectos/el-bestiario/criaturas/` | `criaturas/` |
| `.env.example` y `.python-version` | la raíz |

Como las fichas han cambiado de sitio, cambia una línea en `comun/canon.py` y otra en `agente/agent.py`
para que las busquen en la carpeta nueva:

```python
CANON_DIR = Path(__file__).resolve().parents[1] / "criaturas"
```

En `pyproject.toml`, deja que `comun` se instale como paquete, como en el curso, y dile a pytest dónde
están los programas:

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["comun"]

[tool.pytest.ini_options]
addopts = "-m 'not real'"
markers = ["real: llama a un proveedor de LLM real; se ejecuta con `uv run pytest -m real`"]
pythonpath = ["agente", "parecidas"]
```

Añade las dependencias, solo las que usan tus programas, y comprueba que todo funciona:

```bash
uv add anthropic google-genai mistralai ollama openai httpx python-dotenv pyyaml numpy
uv add --dev pytest
uv run pytest
```

Ahora, lo más importante: añade al final de `.gitignore` el fichero de secretos y crea tu `.env` a
partir de `.env.example`:

```text
# Secretos
.env
```

Mira `git status` antes de nada. Deben aparecer `.env.example`, `.gitignore` y tus carpetas, pero **no**
`.env`. Si aparece, no sigas: revisa el `.gitignore`. Escribe en el `README.md` qué hay en el
repositorio y cómo se usa, y haz el primer commit:

```bash
git add .
git commit -m "Añade mis prácticas de los módulos 1 y 2"
```

Para publicarlo, crea en GitHub un repositorio **privado** y vacío, y súbelo, como en la lección 06:

```bash
gh repo create mi-bestiario --private --source=. --push
```

O, desde la web, crea el repositorio y usa `git remote add origin` y `git push -u origin main`. Te
recomendamos privado porque el repositorio contiene una copia de las fichas del curso; si quieres
hacerlo público, comprueba antes la licencia de los materiales del curso.

### Paso 2: una función nueva con un asistente de código

La función: buscar un texto en todas las fichas, sin distinguir mayúsculas ni tildes, y mostrar las
líneas donde aparece. Sigue el flujo de la lección
[Desarrollo asistido por IA](13-desarrollo-asistido-por-ia.md):

1. `git status` limpio y `uv run pytest` en verde.
2. Crea la rama: `git switch -c buscar`.
3. Pide la tarea al asistente, con precisión. Por ejemplo: "Crea `buscar/search.py` con una función
   `search(text, folder)` que devuelva una lista de pares (criatura, línea) con las líneas de las fichas
   de `criaturas/` que contienen el texto, sin distinguir mayúsculas ni tildes, y saltándose
   `_plantilla.md`. Que se pueda usar desde la terminal. Añade sus pruebas en `buscar/test_search.py`,
   incluida una con una carpeta temporal. Añade `buscar` a `pythonpath` en `pyproject.toml`. No cambies
   nada más."
4. Lee el diff entero con `git status` y `git diff`, y los ficheros nuevos. Si hay algo que no
   entiendes, pregúntalo o míralo con el depurador.
5. Ejecuta las pruebas y prueba la orden:

```text
$ uv run python buscar/search.py tesoro
cuelebre: rasgos: [vuelo, guarda-tesoros]
cuelebre: Gran serpiente alada que guarda tesoros en cuevas y fuentes.
2 coincidencias
```

Tu salida puede variar si tu asistente ha escrito la función de otra forma. Lo que importa es que
cumpla lo que pediste y que las pruebas lo comprueben.

6. Haz el commit con tu propio mensaje y sube la rama: `git push -u origin buscar`.

### Paso 3: la *pull request*

Abre la *pull request* de `buscar` a `main`, en la web o con `gh pr create --fill`. Escribe en la
descripción qué hace la función y cómo la has probado. Después revísala como si fuera de otra persona,
en la pestaña "Files changed": ¿hace lo que dice, y nada más? ¿Las pruebas comprueban de verdad el
comportamiento? ¿Hay algo que no debería estar? Cuando estés conforme, fusiónala y borra la rama.
Vuelve a `main` en tu equipo y tráete la fusión:

```bash
git switch main
git pull
```

### Paso 4: ningún secreto en el historial

Busca en todo el historial cualquier línea con una clave:

```bash
git log -p --all -S "API_KEY=" --oneline
```

Solo debe aparecer el commit que añadió `.env.example`, con los valores vacíos:

```text
f05e6f9 Añade mis prácticas de los módulos 1 y 2
...
+GEMINI_API_KEY=
+MISTRAL_API_KEY=
+ANTHROPIC_API_KEY=
+OPENAI_API_KEY=
``` Busca también el principio de
tu clave real, los primeros caracteres que la consola del proveedor muestra: no debe aparecer nada. Si
la plataforma tiene detección de secretos y la activaste, no habrá avisado de nada. Si algo aparece,
sigue los pasos de la lección
[Secretos y variables de entorno](12-secretos-y-variables-de-entorno.md): primero, revoca la clave.

> **En tu empresa, esto es...** el día a día de un equipo de desarrollo: nadie escribe directamente en
> `main`; cada tarea es una rama, cada rama una *pull request* que otra persona revisa, y las pruebas se
> ejecutan solas antes de fusionar. Con asistentes de código, el flujo no cambia; lo que cambia es que
> revisar con atención se vuelve aún más importante.

> **Si trabajas con tu propio mundo...** copia tus propias fichas a `criaturas/` en lugar de las del
> canon, y busca en ellas un texto que sepas que aparece.
> Esta práctica usa criaturas y datos concretos del canon. Tendrás que adaptarla a tu versión.

## Ejemplos

### En el proyecto conductor

Al terminar, tu repositorio tiene dos commits tuyos y uno de fusión:

```text
*   07eebf8 Fusiona la rama buscar: búsqueda de texto
|\
| * ef90775 Añade la búsqueda de texto en las fichas
|/
* f05e6f9 Añade mis prácticas de los módulos 1 y 2
```

Tus *hashes* y tus mensajes serán distintos. Si fusionaste desde la web de GitHub, el mensaje de la
fusión será el que la plataforma pone por defecto.

### En el mundo real

Muchas empresas piden en sus procesos de selección un repositorio con un proyecto propio. Lo que se
mira no es solo el código: un `README.md` que explica cómo usarlo, un `.gitignore` sin claves dentro,
pruebas que pasan e historial con mensajes claros dicen mucho de cómo trabaja una persona.

### Contraejemplo o caso límite

Si haces `git add .` **antes** de añadir `.env` al `.gitignore`, el fichero de claves entra en el
commit. Añadirlo al `.gitignore` después no lo saca del historial, como viste en la lección 12. Por eso
el orden del paso 1 importa: primero el `.gitignore`, después `git status`, y solo entonces el primer
commit.

## Pruébalo

1. Sigue los cuatro pasos y comprueba, al final, que se cumple todo esto: `.gitignore` excluye `.env`;
   `.env.example` no tiene ningún valor real; hay al menos una rama fusionada mediante una *pull
   request*; `uv run pytest` pasa; y `git log -p --all -S "API_KEY="` no muestra ninguna clave.
2. Clona tu repositorio en otra carpeta con `git clone`, ejecuta `uv sync` y `uv run pytest`. Si falla,
   te falta algo en el repositorio: un fichero que no subiste o una dependencia que no añadiste.
3. Pide al asistente una segunda función, en otra rama, y esta vez rechaza la *pull request* si encuentras
   algo que no te convence: pide el cambio, súbelo a la misma rama y comprueba que la *pull request* se
   actualiza.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa este mismo esquema, repositorio propio, `.gitignore` primero y ramas con *pull request*, para
  cualquier proyecto que empieces.
- Publica tus proyectos de aprendizaje: son tu copia de seguridad y tu portafolio.

**Cuándo no:**

- No hagas público un repositorio sin comprobar que puedes publicar todo lo que contiene, datos y textos
  incluidos.
- No fusiones una *pull request* tuya sin haberla leído, aunque nadie más vaya a revisarla.

## Resumen

- Tu repositorio tiene su proyecto de uv, tus programas, sus pruebas, un `README.md`, `.env.example` y un
  `.gitignore` que excluye `.env`.
- El `.gitignore` va antes del primer commit, y `git status` se comprueba antes de cada uno.
- La función nueva se hace en una rama, con el asistente, leyendo el diff y con pruebas.
- La *pull request* se revisa como si fuera de otra persona antes de fusionarla.
- `git log -p --all -S` confirma que ninguna clave ha llegado al historial.

## Siguiente lección

[Repaso](15-repaso.md)
