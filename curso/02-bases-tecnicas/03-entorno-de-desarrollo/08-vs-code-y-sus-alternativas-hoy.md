---
id: 02-03-08
titulo: "VS Code y sus alternativas hoy"
parte: 02
modulo: 03
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [02-03-07]
volatilidad: volatil
revisado: 2026-12
---

# VS Code y sus alternativas hoy

## Qué vas a aprender

- Cómo preparar Visual Studio Code para los programas del curso, con el Python del entorno de uv.
- Cómo usar su depurador para encontrar el error de `region_levels.py`.
- Qué otros editores puedes usar, y en qué se diferencian.

## La idea clave

**Visual Studio Code**, VS Code, es el editor más usado para Python. Necesita una extensión para
entender Python y saber qué intérprete usar: el de `codigo/.venv`, que uv creó para el curso. Con eso,
el depurador funciona con un clic. Si prefieres otro editor, como PyCharm o Zed, los conceptos de la
lección anterior son los mismos: solo cambian los menús.

## Explicación

### Los editores, comparados

Datos comprobados en diciembre de 2026.

| | VS Code | PyCharm | Zed | VSCodium |
| --- | --- | --- | --- | --- |
| Quién lo hace | Microsoft | JetBrains | Zed Industries | Comunidad de voluntarios |
| Precio | Gratis | Funciones básicas gratis; la versión Pro, de pago, con un mes de prueba | Gratis | Gratis |
| Python y depurador | Con la extensión de Python, que instala también la del depurador | Incluidos: es un editor solo para Python | Incluidos, con el mismo motor de depuración de Python, debugpy | Como VS Code, con las extensiones de su tienda |
| Para qué destaca | Extensiones para casi todo y el más documentado | Análisis de código muy completo y herramientas integradas | Muy rápido | Es VS Code sin la telemetría de Microsoft |
| Web | [code.visualstudio.com](https://code.visualstudio.com/) | [jetbrains.com/pycharm](https://www.jetbrains.com/pycharm/) | [zed.dev](https://zed.dev/) | [vscodium.com](https://vscodium.com/) |

**PyCharm** tenía una edición gratuita, Community, y otra de pago, Professional. Desde la versión
2025.3 son un solo producto: tras el periodo de prueba de la parte Pro, las funciones básicas siguen
siendo gratuitas, y las avanzadas necesitan suscripción. **VSCodium** usa una tienda de extensiones
distinta de la de Microsoft, y algunas extensiones de Microsoft no están en ella: comprueba que están
las que necesitas.

Hay también editores basados en VS Code con un asistente de IA integrado. Los viste en la lección
[Los agentes de código de hoy](../../01-usar-la-ia/04-agentes-desde-el-usuario/10-los-agentes-de-codigo-de-hoy.md),
y cómo usarlos al programar lo verás en
[Desarrollo asistido por IA](13-desarrollo-asistido-por-ia.md). Lo de esta lección vale para ellos
casi sin cambios.

### Preparar VS Code para el curso

1. **Instálalo** desde [code.visualstudio.com](https://code.visualstudio.com/), o con
   `winget install --id Microsoft.VisualStudioCode` en Windows y `brew install --cask visual-studio-code`
   en macOS.
2. **Instala la extensión de Python**, de Microsoft, desde el panel de extensiones, el icono de los
   cuatro cuadrados de la barra lateral. Busca "Python". Al instalarla se instala también "Python
   Debugger".
3. **Abre la carpeta `codigo/`** con "File" > "Open Folder". Abre la carpeta, no un fichero suelto: el
   editor busca el entorno virtual en la carpeta abierta.
4. **Elige el intérprete.** La extensión suele encontrar sola el entorno `.venv` de uv. Compruébalo
   abriendo un fichero `.py`: en la barra de estado, abajo a la derecha, aparece la versión de Python
   con el nombre del entorno. Si no es el de `.venv`, abre la paleta de órdenes con Ctrl + Mayús + P
   (Cmd + Mayús + P en macOS), escribe "Python: Select Interpreter" y elige el que está dentro de
   `.venv`. Si no aparece, ejecuta antes `uv sync` en la terminal.

Para comprobar que todo está bien, abre
[`challenge.py`](../../../codigo/02-bases-tecnicas/01-python-para-ia/07-funciones/challenge.py): si
`import` no aparece subrayado y al pasar el ratón por una función ves su documentación, el editor usa el
entorno correcto.

La terminal de VS Code, en "Terminal" > "New Terminal", se abre en la carpeta del proyecto. Puedes
ejecutar ahí todas las órdenes del curso.

### Depurar con VS Code

Abre
[`region_levels.py`](../../../codigo/02-bases-tecnicas/03-entorno-de-desarrollo/07-el-editor-y-la-depuracion/region_levels.py),
el programa con el error de la lección anterior.

1. **Pon un punto de ruptura** en la línea `count += 1`: haz clic a la izquierda de su número de línea, o
   coloca el cursor en ella y pulsa F9. Aparece un punto rojo.
2. **Lanza el depurador** con F5, o desde el panel "Run and Debug" de la barra lateral. La primera vez,
   elige "Python Debugger" y "Python File": depura el fichero abierto.
3. **Inspecciona.** El programa se detiene en la línea marcada. En el panel "Variables", a la izquierda,
   ves `card`, `total`, `count` y `region`. Despliega `card` para ver la ficha entera.
4. **Avanza.** La barra de depuración, arriba, tiene los botones de continuar (F5), paso a paso por
   encima (F10), paso a paso por dentro (F11) y detener. Pulsa F5 varias veces y mira cómo cambia
   `count` aunque la criatura no sea de las Brañas.
5. **Pregunta lo que quieras.** En el panel "Debug Console", abajo, escribe una expresión, como
   `card["region"] == region`, y pulsa Intro.

![Esquema de VS Code depurando region_levels.py. A la izquierda, el panel "Variables" con card, count, region y total, y count destacado. En el centro, el código con un punto rojo junto a la línea "count += 1", resaltada porque el programa está detenido en ella. Arriba, la barra de depuración con los botones de continuar, paso a paso por encima, paso a paso por dentro y detener. Abajo, el panel "Debug Console" con una expresión escrita y su resultado.](img/08-depurador-vscode.svg)

*Esquema de la interfaz de VS Code, diciembre de 2026.*

Cuando encuentres el error, corrígelo, quita la línea `@pytest.mark.xfail` de la prueba
`test_region_levels.py`, en la misma carpeta, y ejecuta las pruebas: debe pasar.

### Las pruebas en el editor

La extensión de Python también ejecuta pytest. En el panel "Testing", el icono del matraz, pulsa
"Configure Python Tests", elige "pytest" y la carpeta raíz. Aparecen todas las pruebas del curso en un
árbol, con un botón para ejecutar cada una y otro para depurarla: si una prueba falla, puedes ponerle
un punto de ruptura y ver por qué.

## Ejemplos

### En el proyecto conductor

En la práctica de este módulo trabajarás en tu propio repositorio de *El Bestiario*. Abre su carpeta en
VS Code y verás, en el panel "Source Control", los ficheros cambiados desde el último commit, con su
diff. Antes de cada commit, mira ahí qué has cambiado: es la revisión rápida de la lección
[Commits e historial](03-commits-e-historial.md), sin salir del editor.

### En el mundo real

En un equipo, el repositorio incluye a menudo una carpeta `.vscode` con la configuración compartida: el
intérprete, las opciones de las pruebas y las extensiones recomendadas. Quien entra nuevo abre la
carpeta y el editor le propone instalar todo lo necesario. Lo personal, como el tema de colores, se
queda en la configuración de cada persona.

### Contraejemplo o caso límite

Si abres un fichero suelto, en lugar de la carpeta `codigo/`, el editor no encuentra el entorno virtual:
marca `import yaml` como error, el autocompletado no conoce las bibliotecas y el depurador usa otro
Python, que falla con `ModuleNotFoundError`. El código está bien; lo que falla es la configuración. Es
el mismo problema que ejecutar `python` sin `uv run` en la terminal.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa VS Code si no tienes un editor preferido: es gratuito, funciona en los tres sistemas y es el que
  sigue esta lección.
- Usa PyCharm si vas a trabajar sobre todo en Python y quieres las herramientas integradas.

**Cuándo no:**

- No cambies de editor a mitad del curso solo por probar: los conceptos son los mismos y perderás tiempo
  en configuración.
- No instales extensiones de origen desconocido: tienen acceso a tus ficheros y a tu terminal.

## Resumen

- VS Code necesita la extensión de Python, que incluye el depurador, y abrir la carpeta `codigo/`.
- El intérprete debe ser el de `.venv`; si no lo encuentra, "Python: Select Interpreter".
- F9 pone un punto de ruptura, F5 lanza o continúa, F10 avanza por encima y F11 entra.
- El panel "Testing" ejecuta y depura las pruebas de pytest.
- PyCharm, Zed y VSCodium son alternativas con las mismas ideas.

## Siguiente lección

[Notebooks frente a scripts](09-notebooks-frente-a-scripts.md)
