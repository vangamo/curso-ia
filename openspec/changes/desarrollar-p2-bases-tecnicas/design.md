# Diseño: desarrollar la Parte II, "Bases técnicas"

## Contexto

La motivación está en `proposal.md`, en la sección "Por qué". El punto de partida es este:

- **Parte I.** Está redactada. Sus changes de los Módulos 2 a 6 siguen abiertos con tareas del autor,
  anotadas en `manual-tasks.md`: esquemas de pantalla, formularios de lectores y revisiones finales.
  Este change no depende de ellas. El piloto del Módulo 6 resume lo que la Parte II debe saber:
  - El alumno ya conoce, como usuario, *tokens*, ventana de contexto, alucinaciones, agentes,
    herramientas, subagentes y flujos con un paso de LLM.
  - El glosario ya tiene esos términos.
  - *El Bestiario* tiene una guía del mundo (Módulo 4) y un flujo de propuestas de criatura (Módulo 5).
- **Promesas de la Parte I.** La lección 01-04-10 dice que el alumno usará los agentes de código "a
  partir de la Parte II", y la 01-04-09, que aprenderá a leer código. Las dos enlazan el `README.md`
  de la Parte II.
- **Código.** `codigo/` solo tiene la estructura replicada, con carpetas vacías y `.gitkeep`. No hay
  `pyproject.toml`, ni pruebas, ni `.env`, ni reglas sobre dependencias. El `.gitignore` raíz solo
  excluye los PDF.
- **Datos del canon.** Las 22 fichas de `proyectos/el-bestiario/criaturas/` tienen un *frontmatter*
  YAML con datos de la tradición (`tipo`, `tamano`, `habitat`, `comportamiento`, `rasgos`) y cinco
  atributos de juego numéricos más `nivel_desafio`, que la plantilla calcula con una fórmula
  orientativa: la suma de los atributos por 0,3, más ajustes por tamaño, rasgos peligrosos y
  comportamiento. La plantilla empieza por `_` para que los programas la ignoren. Son datos perfectos
  para leer ficheros (Módulo 1), formar vectores (Módulo 2) y ajustar pesos con un gradiente.
- **Partes posteriores** con las que hay que marcar límites:
  - Parte III: ingeniería de datos (Módulo 1) y nube (Módulo 4).
  - Parte IV: *Deep Learning* (Módulo 5) y *embeddings* (Módulo 9).
  - Parte V: decodificación (Módulo 2), *prompting* programático y salidas estructuradas (Módulo 4) y
    modelos locales y cuantización (Módulo 8).
  - Parte VI: agentes (Módulo 10) y seguridad (Módulo 13).
  - Parte VII: MLOps y CI/CD (Módulo 1), despliegue y Kubernetes (Módulo 2) y rendimiento y coste
    (Módulo 4).
- **Decisiones del autor para este change:**
  - un solo change para los cinco módulos;
  - una capa de proveedores propia;
  - uv para entornos y dependencias;
  - pytest con un proveedor falso y una prueba real opcional.

## Objetivos / Fuera de alcance

**Objetivos:**
- Redactar las 77 lecciones de la parte, con la primera llamada a un LLM en la cuarta lección de
  Python.
- Fijar las reglas del código del curso (proyecto, dependencias, proveedores y pruebas), que usarán
  las Partes III a VII.
- Dejar al alumno un entorno reproducible, con un LLM local, que sirva para el resto del curso.
- Medir la parte con el piloto ligero, con métricas nuevas para el código.

**Fuera de alcance:**
- Lo que el apartado "Fuera de alcance" de `proposal.md` asigna a las Partes III a VII.
- Un curso completo de Python: el Módulo 1 llega a nivel operativo, no a un nivel avanzado.
  Los decoradores, los generadores, la concurrencia y el tipado avanzado quedan fuera.
- La integración continua del repositorio del curso: las pruebas se ejecutan en local.

## Decisiones

### 1. Un change para la parte, redactado módulo a módulo

El autor eligió un solo change. Para que no pierda las ventajas de ir módulo a módulo:

- Las tareas están agrupadas por módulo y se redactan en orden, del 1 al 5, porque cada módulo usa el
  código de los anteriores.
- Antes de redactar, se monta la base del código (decisiones 7 a 9) y se prueba con la práctica del
  Módulo 1. Así, las reglas del código se prueban antes de aplicarlas en los Módulos 2 a 5.
- Al terminar cada módulo hay un punto de control con el autor: revisa una lección de concepto, una
  de herramienta y la práctica antes de seguir. Lo que cambie se aplica a ese módulo y a los
  siguientes.
- Las tareas de entrega a los lectores se pueden hacer por módulo, sin esperar al final de la parte.

*Alternativa descartada:* un change por módulo, como en la Parte I. Es la que recomendaba Claude, pero
el autor prefiere diseñar las reglas del código y el entorno de una vez para toda la parte.

### 2. Módulo 1: Python para IA (24 lecciones)

| Lección | Tipo | Contenido |
| --- | --- | --- |
| 00 Prueba de nivel | `practica` | Ejercicios cortos de lectura y escritura sobre los temas de 03 a 13, con soluciones al final. Criterio: si resuelves bien casi todos sin ayuda, sigue el itinerario rápido. El itinerario rápido son las lecciones 02, 04, 12, 14 a 20, 22 y 23 |
| 01 Qué es programar y por qué Python | `teoria` | Qué es un programa, el intérprete, el script frente a la consola interactiva y por qué Python domina en IA (su ecosistema). Enlaza 01-04-09 |
| 02 Instalar Python y ejecutar tu primer programa | `herramienta` | Instalar uv, que instala Python. Abrir la terminal con lo imprescindible, que el Módulo 3 explica a fondo. Descargar el proyecto del curso, ejecutar `uv run` y elegir un editor, que se explica en 02-03-08 |
| 03 Valores, tipos y variables | `teoria` | Números, texto, booleanos, `None`, *f-strings* y una primera nota de anotaciones de tipos. Ejemplo: los datos de una criatura |
| 04 Tu primera llamada a un LLM | `practica` | Crear la clave en un proveedor con plan gratuito, guardarla en `.env` (lo mínimo: no compartir ese fichero, con un enlace a 02-03-12) y llamar a `ask()` del código común. Sin explicar aún cómo funciona por dentro. Alternativa local, enlazando la práctica del Módulo 4 |
| 05 Listas y diccionarios | `teoria` | Más tuplas y conjuntos en una tabla breve. Una ficha de criatura como diccionario |
| 06 Condiciones y bucles | `teoria` | `if`, `for` y `while`, y las comprensiones de listas en una frase |
| 07 Funciones | `teoria` | Parámetros, valores por defecto, `return`, anotaciones de tipos y *docstrings* |
| 08 Leer y escribir ficheros | `teoria` | Rutas con `pathlib`, texto, JSON y el *frontmatter* YAML de las fichas. Leer todas las fichas del canon |
| 09 Errores y excepciones | `teoria` | Leer una traza, `try`/`except` y `raise`. Los errores típicos de una API: clave mala, límite de uso y reintento |
| 10 Módulos y paquetes | `teoria` | `import`, la biblioteca estándar, tus propios módulos y `if __name__ == "__main__"`. Cómo está organizado `codigo/` y por qué se importa `comun` |
| 11 Entornos virtuales y dependencias | `teoria` | El problema de las versiones, qué es un entorno virtual, un fichero de dependencias y un fichero de bloqueo. Reconocer venv, pip y `requirements.txt` |
| 12 Gestionar dependencias con uv | `herramienta` | `uv add`, `uv lock`, `uv sync` y `uv run`, y la versión de Python fijada. Equivalencias con pip |
| 13 Clases y objetos | `teoria` | Clases, atributos, métodos y *dataclasses*. Una clase `Creature`. Por qué los SDK devuelven objetos |
| 14 Cómo funciona una API de LLM | `teoria` | Una petición con mensajes y roles, el *prompt* de sistema, parámetros como el máximo de *tokens*, la respuesta, el uso de *tokens* y el coste. La API no recuerda nada: el historial se envía entero en cada petición. Enlaza 01-01-05 y 01-01-06 sin repetirlas. Diagrama en Mermaid |
| 15 Las API de LLM de hoy | `herramienta` | Tabla de proveedores: plan gratuito, cómo obtener la clave, el SDK y el nombre en el código común. Leer `comun/llm.py` por encima y cambiar de proveedor con la variable de entorno |
| 16 Una conversación desde Python | `teoria` | El historial como lista de mensajes, un bucle con `input()` y cuándo recortar el historial, enlazando la Parte VI, Módulo 2. Pedir una ficha en JSON y convertirla en diccionario. La validación seria es de la Parte V, Módulo 4 |
| 17 Herramientas: el modelo pide, tu código ejecuta | `teoria` | Describir una herramienta con un esquema JSON, la petición de uso que devuelve el modelo, ejecutar la función y devolver el resultado. Enlaza 01-04-02 y la Parte VI, Módulo 10. Diagrama en Mermaid |
| 18 Comprobar tu código con pruebas | `teoria` | pytest, `assert`, el proveedor falso del código común y la prueba marcada `real`. Por qué una prueba que llama al LLM no puede exigir un texto exacto |
| 19 NumPy: cálculos con arrays | `teoria` | El array y las operaciones vectorizadas frente a los bucles. Los atributos de juego como matriz. Prepara el Módulo 2 |
| 20 pandas: tablas de datos | `teoria` | `DataFrame` a partir de las fichas, filtrar, agrupar por región y calcular medias. La Parte III lo amplía |
| 21 Aprender Python con un asistente de IA | `teoria` | Pedir explicaciones y no soluciones, entender un error y revisar el código propuesto. Cuándo pedir la solución. Enlaza 01-06-05 y 01-04-09 |
| 22 Programa tu bucle agéntico | `practica` | Ver la decisión 3 |
| 23 Repaso | `practica` | Con `editorial/plantilla-repaso.md` |

- *Alternativa descartada:* poner la primera llamada después de las funciones (07). La spec pide la
  llamada "dentro de las primeras lecciones", y con `ask()` basta saber qué es una variable.
- *Alternativa descartada:* que el alumno escriba la capa de proveedores. Para quien empieza a
  programar es demasiado. La lee en la 15, y la práctica final le hace escribir su propio bucle.
- *Alternativa descartada:* las pruebas en el Módulo 3. La práctica de este módulo ya las necesita,
  y escribir pruebas es Python, no entorno.

### 3. Práctica del Módulo 1: tu bucle agéntico

En `codigo/02-bases-tecnicas/01-python-para-ia/22-programa-tu-bucle-agentico/`. Cinco pasos:

1. **Las herramientas.** Dos funciones que leen el canon: `list_creatures(region)` y
   `get_creature(creature_id)`. Usan la lectura de ficheros de la lección 08.
2. **El bucle.** Llamar al LLM con la pregunta y la descripción de las herramientas. Si pide una
   herramienta, ejecutarla, añadir el resultado al historial y repetir. Si responde con texto,
   terminar. Con un máximo de iteraciones, como en 01-04-13 ("Cuando el bucle falla").
3. **Las pruebas.** Con el proveedor falso, que devuelve una petición de herramienta y después una
   respuesta, el bucle llama a la herramienta correcta y se detiene en el límite.
4. **La ejecución real.** Con el proveedor que elija el alumno, preguntar, por ejemplo, "¿qué
   criaturas de los Fiordos Grises son hostiles?" y comprobar la respuesta con las fichas.
5. **Una herramienta más**, que añade el alumno, con su prueba.

Lleva "En tu empresa, esto es..." (un asistente que consulta el catálogo de productos o la base de
incidencias) y el aviso "Si trabajas con tu propio mundo...".

### 4. Módulo 2: Matemáticas para IA (14 lecciones)

Todas son `teoria` y `estable`, salvo la práctica y el repaso. Cada lección sigue el orden de la spec:
intuición con *El Bestiario*, fórmula y NumPy.

| Lección | Contenido |
| --- | --- |
| 01 Las matemáticas que usa la IA | El mapa del módulo: los datos son vectores, un modelo es una función, aprender es optimizar y la salida de un LLM es una probabilidad. Cuánta matemática hace falta para el curso |
| 02 Vectores: una criatura en números | Un vector como lista de atributos y como flecha; dimensión; suma y producto por un número. Ilustración en Excalidraw |
| 03 Distancia y producto escalar | Distancia euclídea; el producto escalar como "cuánto apuntan en la misma dirección" |
| 04 Similitud del coseno | El ángulo, no el tamaño. Por qué la usan los *embeddings*, con un enlace a la Parte IV, Módulo 9. Ilustración en Excalidraw |
| 05 Matrices: muchas criaturas a la vez | Una matriz como tabla; forma; multiplicar una matriz por un vector como sumas ponderadas; por qué la IA es, sobre todo, multiplicar matrices (enlaza 02-05-01) |
| 06 Escalar los datos antes de comparar | Atributos con escalas distintas (1-10 frente a 1-20), normalización mín-máx y estandarización |
| 07 Derivadas: cuánto cambia una función | La pendiente como ritmo de cambio, calculada de forma numérica en Python. Sin reglas de derivación más allá de un ejemplo |
| 08 El gradiente | Varias variables: el vector de pendientes y la dirección de máxima subida. Ilustración en Excalidraw |
| 09 Descenso de gradiente: aprender bajando la pendiente | Función de pérdida, paso y tasa de aprendizaje. Ajustar los pesos del nivel de desafío a partir de los atributos de las fichas y comparar con el 0,3 de la plantilla. Contraejemplo: una tasa demasiado grande que diverge. Enlaza la Parte IV, Módulo 5 |
| 10 Probabilidad: la incertidumbre en números | Distribución, suma 1, probabilidad condicionada con las fichas ("¿qué probabilidad hay de que una criatura sea hostil si es de los Fiordos?") |
| 11 De puntuaciones a probabilidades: softmax | De puntuaciones a una distribución; la siguiente palabra (enlaza 01-01-04) y elegir una muestra. La temperatura en una frase, con enlace a la Parte V, Módulo 2 |
| 12 Describir datos: media, dispersión y correlación | Media, mediana, desviación típica y correlación con pandas sobre el canon. Correlación no es causalidad |
| 13 Qué criaturas se parecen | `practica`: ver la spec. Contraejemplo: dos criaturas parecidas en atributos y de tradiciones sin relación. Pregunta final: ¿qué atributos habría que añadir? Enlaza la Parte IV, Módulo 9 |
| 14 Repaso | |

- *Alternativa descartada:* una lección por regla de derivación. La spec pide "de forma intuitiva", y
  la derivada numérica basta para entender el gradiente.
- *Alternativa descartada:* gráficas generadas con una biblioteca de gráficos. Añade una dependencia y
  una lección de herramienta. Las ilustraciones van en Excalidraw, según la spec de imágenes.

### 5. Módulo 3: Entorno de desarrollo (15 lecciones)

| Lección | Tipo | Contenido |
| --- | --- | --- |
| 01 La línea de comandos | `teoria` | La terminal, la ruta actual, rutas relativas y absolutas, órdenes básicas, PowerShell frente a bash y las variables de entorno en una frase |
| 02 Control de versiones con Git | `teoria` | Por qué, cómo piensa Git (instantáneas, historial, área de preparación) e instalar Git |
| 03 Commits e historial | `teoria` | `init`, `status`, `add`, `commit`, `log` y `diff`, y `.gitignore`. Qué es un buen *commit* |
| 04 Ramas y fusiones | `teoria` | Ramas, `switch`, `merge` y resolver un conflicto. Diagrama `gitGraph` en Mermaid |
| 05 Repositorios remotos y *pull requests* | `teoria` | `remote`, `push` y `pull`, la *pull request* y la revisión de código, sin depender de una plataforma |
| 06 GitHub y sus alternativas hoy | `herramienta` | Cuenta, repositorio, *pull request* en la web, la CLI `gh` y una tabla con GitLab y Codeberg. Un esquema de pantalla de la *pull request* |
| 07 El editor y la depuración | `teoria` | Qué aporta un editor de código; depurar con puntos de ruptura, paso a paso y la inspección de variables, frente a llenar el código de `print` |
| 08 VS Code y sus alternativas hoy | `herramienta` | Instalar y configurar Python con el entorno de uv y lanzar el depurador. Tabla con PyCharm y otras opciones. Un esquema de pantalla del depurador |
| 09 Notebooks frente a scripts | `teoria` | Jupyter, celdas y estado oculto; cuándo explorar en un *notebook* y cuándo pasar a un script con pruebas |
| 10 HTTP, REST y JSON | `teoria` | Petición y respuesta, métodos, códigos de estado, cabeceras y JSON. Hacer con httpx la petición a un LLM que hacía `ask()`. Diagrama en Mermaid |
| 11 SDKs: lo que hacen por ti | `teoria` | Autenticación, reintentos, tipos y errores. Cuándo usar el SDK, la API directa o una capa propia, como la del curso |
| 12 Secretos y variables de entorno | `teoria` | Variables de entorno, `.env` y `.env.example`, `.gitignore`, qué hacer si se filtra una clave (revocarla) y la detección de secretos. Enlaza 01-06-01 y la Parte VI, Módulo 13 |
| 13 Desarrollo asistido por IA | `teoria` | Autocompletado, chat y agente en el editor. Un flujo de trabajo: describir, cambios pequeños, leer el diff, pruebas y *commit*. Riesgos: secretos, licencias y perder práctica. Enlaza 01-04-09, 01-04-10 y 01-06-05 |
| 14 Publica tu Bestiario en GitHub | `practica` | Ver la decisión 6 |
| 15 Repaso | `practica` | |

Git, la línea de comandos y HTTP son herramientas asentadas (decisión 10): lecciones de concepto
`estable`. Las interfaces de GitHub y de VS Code van en lecciones de herramienta.

### 6. Práctica del Módulo 3: publica tu Bestiario en GitHub

El alumno crea su propio repositorio, no un *fork* del curso:

1. **Un repositorio nuevo** con su práctica del Módulo 1 y su práctica del Módulo 2, `README.md`,
   `.gitignore`, `.env.example` y el proyecto de uv.
2. **Una función nueva con un asistente de código**, en una rama: por ejemplo, una orden
   `bestiario buscar <texto>` que busca en las fichas. Con las pruebas.
3. **Una *pull request*** que el propio alumno revisa leyendo el diff, siguiendo la 02-03-13, y fusiona.
4. **Comprobar que no hay secretos** en el historial, con `git log -p` o con la detección de secretos
   de la plataforma.

Funciona con el plan gratuito de GitHub o de las alternativas. Lleva "En tu empresa, esto es..." (el
flujo de ramas y revisión de un equipo) y el aviso "Si trabajas con tu propio mundo...".

### 7. Código común: la capa de proveedores

En `codigo/comun/llm.py`, pequeño (unas 400 líneas con los comentarios) y legible, porque el alumno lo lee en 02-01-15:

```python
from comun.llm import ask, chat

answer = ask("¿Dónde vive el cuélebre?")          # devuelve texto
reply = chat(messages, tools=[get_creature_tool])  # devuelve texto o peticiones de herramienta
```

- **Interfaz.** `ask(prompt) -> str` para la lección 04; `chat(messages, tools=None) -> Reply` para el
  resto. `Reply` es una *dataclass* con el texto, las peticiones de herramienta y el uso de *tokens*.
  Las herramientas se describen con un diccionario: nombre, descripción y esquema JSON de los
  parámetros, como en la lección 17.
- **Proveedores.** Uno por adaptador, con el SDK oficial de cada uno:
  - Google (Gemini) y Mistral AI (el europeo), los candidatos a predeterminado porque tienen plan
    gratuito de API;
  - Anthropic y OpenAI;
  - Ollama, en local;
  - `fake`, el proveedor falso, que devuelve respuestas guionizadas para las pruebas.
- **Elección.** La variable de entorno `LLM_PROVIDER` elige el proveedor, y `LLM_MODEL`, el modelo,
  si no se quiere el predeterminado de cada proveedor. El predeterminado es el que tenga, al
  redactar, un plan gratuito de API sin tarjeta y llamada a herramientas. Se comprueba en la tarea
  1.2 y se anota en la ficha de 02-01-15.
- **Claves.** Se leen del entorno o de `codigo/.env` con python-dotenv. Hay un `codigo/.env.example`
  con los nombres y sin valores.
- **Errores.** Si falta la clave, un mensaje en castellano que dice qué variable definir y enlaza
  02-01-15.

*Alternativa descartada:* el SDK de OpenAI apuntando a proveedores compatibles. Lo descartó el autor.
*Alternativa descartada:* un *framework* de orquestación como LangChain. Lo planteó el autor durante
la redacción del Módulo 1 (13-12-2026) y se descartó por cuatro motivos:

- **Esconde lo que el módulo enseña.** Las lecciones 14, 17 y 22 explican que la API no tiene memoria,
  que el historial es una lista de mensajes con roles y cómo funciona el bucle de herramientas. Con un
  *framework*, el bucle de la práctica serían dos líneas y el alumno no vería el mecanismo.
- **Ya tiene su sitio.** El Módulo 7 de la Parte VI cubre LangChain, LangGraph y LlamaIndex "y el
  criterio para usar un *framework* o código propio". Ese criterio se entiende mejor después de haber
  escrito el bucle propio. Allí conviene rehacer la práctica 02-01-22 con un *framework* y comparar las
  dos versiones (nota para el change de la Parte VI).
- **Volatilidad.** Su interfaz ha cambiado mucho entre versiones. Usarlo haría `volatil` lecciones que
  hoy son `estable`. Los SDK oficiales cambian menos, y el cambio queda encerrado en `llm.py`.
- **Peso.** Muchas dependencias y trazas de error largas, en un módulo para principiantes que enseña a
  leer trazas (02-01-09).

*Alternativa aplazada:* LiteLLM, una biblioteca fina que unifica proveedores con el formato de OpenAI,
sin abstracciones de agente. Podría sustituir los adaptadores y dejar `Reply`, `ToolCall`,
`FakeProvider` y `ask`/`chat` como envoltorio. Se aplaza porque añade una dependencia grande, la
lección 15 perdería el recorrido por un adaptador, y habría que volver a comprobar los casos que ya
dieron problemas (el rol de los resultados en Gemini, su firma de razonamiento y los identificadores de
Ollama). Reconsiderarla si mantener los adaptadores cuesta demasiado.

**Añadido al redactar el Módulo 2:** `codigo/comun/canon.py` lee las fichas y devuelve los
identificadores, la matriz de atributos y los niveles. Reúne lo que el alumno escribe en 02-01-08 y
02-01-19, para que los programas del Módulo 2 se centren en las matemáticas.

### 8. Proyecto de Python único con uv

- `codigo/pyproject.toml` con:
  - `requires-python`;
  - el paquete `comun`;
  - las dependencias de la Parte II: los SDK, python-dotenv, PyYAML, NumPy, pandas, httpx y psutil;
  - un grupo de desarrollo con pytest y Jupyter.
- `codigo/.python-version` con la versión estable de Python más reciente que admitan todas las
  dependencias al redactar, y `codigo/uv.lock`.
- Las Partes III a VII añaden sus dependencias a este mismo proyecto. Las muy pesadas, como PyTorch,
  van en grupos opcionales.
- Las carpetas de las lecciones empiezan por número y llevan guiones, así que no son paquetes
  importables. Cada programa se ejecuta con `uv run python <ruta>` desde `codigo/`, y pytest usa
  `--import-mode=importlib` para admitir ficheros de prueba con el mismo nombre en carpetas
  distintas.
- `.gitignore` raíz: `.env`, `.venv/`, `__pycache__/`, `.pytest_cache/` y `.ipynb_checkpoints/`.

*Alternativa descartada:* un proyecto por lección. Cada práctica tendría su entorno, y el alumno
instalaría lo mismo muchas veces. Además, el entorno del Módulo 4 debe servir para todo el curso.

### 9. Pruebas

- **pytest**, configurado en `pyproject.toml`, con la marca `real`. `uv run pytest` ejecuta todas las
  pruebas salvo las `real`. `uv run pytest -m real` ejecuta solo esas, y cada una se omite si no
  encuentra la clave de su proveedor.
- **Una prueba por programa** al menos, en la carpeta de la lección (`test_<programa>.py`). Las de
  `comun/` cubren el proveedor falso y la conversión de cada adaptador sin llamar a la red.
- **Las pruebas de los programas con LLM** comprueban el comportamiento del programa (llama a la
  herramienta, se detiene, interpreta el JSON), no el texto del modelo.
- **Las prácticas con Docker y con el hardware del alumno** tienen pruebas de su lógica (la fórmula de
  memoria) y no de la máquina.
- Las pruebas se ejecutan en local. La integración continua del repositorio queda fuera de alcance
  (Parte VII, Módulo 1).

### 10. Herramientas asentadas y volatilidad

Se aplica el escenario nuevo "Herramienta asentada" de `estructura-curso`:

- **Concepto, `estable`:** Python y su biblioteca estándar, NumPy y pandas en sus operaciones
  básicas, la línea de comandos, Git, HTTP y las órdenes básicas de Docker.
- **Herramienta, `volatil`:** 02-01-02 (instalar), 02-01-12 (uv), 02-01-15 (API de proveedores),
  02-03-06 (GitHub), 02-03-08 (VS Code), 02-04-03 (Docker y alternativas), 02-04-09 (GPU) y 02-05-07
  (hardware de hoy).
- **Prácticas:** 02-01-04, 02-01-22 y 02-04-11 son `volatil`, porque dependen de proveedores o de
  imágenes concretas. El resto de prácticas y los repasos son `estable` salvo que sus preguntas
  dependan de un producto.

Las lecciones de concepto pueden mostrar órdenes de Git o de Docker. No pueden mostrar menús, planes
ni precios.

### 11. Orden entre módulos: lo imprescindible antes de tiempo

El Módulo 1 necesita la terminal, un editor y una clave antes del Módulo 3. Cada vez que adelanta uno
de esos temas:

- da solo lo necesario para seguir, en un recuadro breve;
- enlaza la lección del Módulo 3 que lo explica a fondo;
- la lección del Módulo 3 no da por sabido nada de ese recuadro.

| Tema | Se adelanta en | Se explica en |
| --- | --- | --- |
| La terminal | 02-01-02 | 02-03-01 |
| El editor | 02-01-02 | 02-03-07 y 02-03-08 |
| La clave en `.env` | 02-01-04 | 02-03-12 |
| HTTP | 02-01-14 | 02-03-10 |

### 12. Módulo 4: Docker y entornos reproducibles (12 lecciones)

| Lección | Tipo | Contenido |
| --- | --- | --- |
| 01 Funciona en mi máquina: el problema de los entornos | `teoria` | Las capas de un entorno (código, dependencias, sistema y hardware) y qué fija cada herramienta: entorno virtual, contenedor o máquina virtual |
| 02 Imágenes y contenedores | `teoria` | Imagen, contenedor, registro y capas. `docker run`, `ps` y `stop`. Ilustración en Excalidraw |
| 03 Docker y sus alternativas hoy | `herramienta` | Docker Desktop (y su licencia en empresas), Docker Engine, Podman y otras opciones. WSL2 en Windows |
| 04 Escribir un Dockerfile | `teoria` | `FROM`, `COPY`, `RUN` y `CMD`; la caché de capas; una imagen con uv y el proyecto del curso |
| 05 Buenas prácticas de Dockerfile | `teoria` | Imagen base pequeña, orden por caché, `.dockerignore`, usuario no *root*, ningún secreto en la imagen, versiones fijas y construcción en varias etapas |
| 06 Volúmenes | `teoria` | Montajes del anfitrión frente a volúmenes. Dónde guardar los modelos descargados para no bajarlos cada vez |
| 07 Redes y puertos | `teoria` | Publicar un puerto y comunicar contenedores por su nombre |
| 08 Docker Compose | `teoria` | `compose.yaml`, servicios, el fichero de entorno y `up` y `down` |
| 09 La GPU desde un contenedor | `herramienta` | NVIDIA Container Toolkit, AMD y el caso del Mac, donde el contenedor no ve la GPU. Qué hacer sin GPU |
| 10 Reproducibilidad: versiones, semillas y determinismo | `teoria` | Fijar dependencias y la imagen (`uv.lock` y *digest*), las semillas en `random` y NumPy, y por qué un LLM no es determinista aunque fijes la semilla. Fijar la versión del modelo. Enlaza la Parte V, Módulo 2 |
| 11 Tu entorno del curso con un LLM local | `practica` | Ver la decisión 13 |
| 12 Repaso | `practica` | |

### 13. Práctica del Módulo 4: el entorno del curso

`codigo/Dockerfile` y `codigo/compose.yaml` son código común, porque son el entorno del resto del
curso. La lección 11 los construye paso a paso, y su carpeta tiene el programa de consulta y sus
pruebas:

1. **El servicio de Python**, con la imagen del Dockerfile y el código montado como volumen.
2. **El servicio del LLM local**, con la imagen de Ollama y un volumen para los modelos.
3. **Descargar un modelo pequeño** que funcione en CPU con 8 GB de RAM. El modelo concreto se elige al
   redactar y se anota en la ficha.
4. **Consultar el modelo desde Python** con `LLM_PROVIDER=ollama` y repetir la práctica del Módulo 1
   en local, comparando el resultado.
5. **Ejecutar las pruebas** dentro del contenedor.

Ollama es la herramienta de la práctica. La lección menciona otros motores locales y enlaza la
Parte V, Módulo 8, que los compara.

### 14. Módulo 5: Hardware y arquitectura (12 lecciones)

| Lección | Tipo | Contenido |
| --- | --- | --- |
| 01 Por qué la IA necesita hardware especial | `teoria` | Multiplicar matrices (enlaza 02-02-05) y el paralelismo |
| 02 CPU, GPU, TPU y NPU | `teoria` | Para qué está hecho cada uno y dónde se encuentra |
| 03 Memoria y VRAM | `teoria` | Pesos, activaciones y caché de claves y valores. Por qué el ancho de banda de la memoria marca los *tokens* por segundo. La memoria unificada |
| 04 Precisión numérica | `teoria` | FP32, FP16, BF16 e INT8: bytes por parámetro, rango frente a precisión y pérdida de calidad. La cuantización como idea, con un enlace a la Parte V, Módulo 8 |
| 05 Entrenar frente a inferir | `teoria` | Por qué entrenar necesita varias veces la memoria de los pesos (gradientes y estado del optimizador). Enlaza 02-02-09 y la Parte V, Módulo 7 |
| 06 La pila de software de IA | `teoria` | *Drivers*, *frameworks* y motores de inferencia como capas, con ejemplos que llevan años en uso (CUDA, PyTorch). Dónde encaja Ollama |
| 07 El hardware de IA hoy | `herramienta` | Tabla de GPU de consumo y de centro de datos con su memoria, ordenadores con memoria unificada, NPU de portátil e instancias en la nube. Órdenes de magnitud de precio |
| 08 Batch frente a tiempo real | `teoria` | Latencia frente a rendimiento y las API por lotes, más baratas. Enlaza la Parte VII, Módulo 4 |
| 09 Colas y workers | `teoria` | Desacoplar con una cola, *workers* y reintentos. Diagrama en Mermaid. Enlaza la Parte III, Módulo 3, y la Parte VI, Módulo 12 |
| 10 Local o en la nube | `teoria` | Criterios: privacidad, coste, escala, latencia y mantenimiento. API, GPU en la nube o equipo propio. Enlaza la Parte III, Módulo 4, y la Parte V, Módulo 8 |
| 11 ¿Cabe este modelo en tu equipo? | `practica` | Ver la decisión 15 |
| 12 Repaso | `practica` | |

### 15. Práctica del Módulo 5: la calculadora de memoria

En `codigo/02-bases-tecnicas/05-hardware-y-arquitectura/11-cabe-este-modelo-en-tu-equipo/`:

1. **La fórmula.** Pesos (parámetros × bytes por parámetro), más la caché de claves y valores según
   el contexto, más un margen. La lección da los datos de arquitectura necesarios para dos o tres
   modelos abiertos.
2. **La memoria del equipo**, con psutil para la RAM y, si hay una GPU NVIDIA, leyendo `nvidia-smi`.
3. **La recomendación**: la precisión más alta que cabe, o "no cabe".
4. **El contraste** con el modelo del Módulo 4: la estimación frente a lo que consume de verdad.
5. **Las pruebas** de la fórmula con valores conocidos.

Lleva "En tu empresa, esto es..." (dimensionar el servidor de un modelo interno antes de comprarlo).

### 16. Ejemplos de las lecciones

"En el proyecto conductor" usa *El Bestiario* en todas las lecciones:

- **Fichas como datos:** leerlas, calcular con sus atributos y responder preguntas sobre ellas.
- **El repositorio del alumno** (Módulo 3).
- **El entorno con el modelo local** (Módulos 4 y 5).

"En el mundo real" usa casos de trabajo: un catálogo de productos, incidencias de soporte, un equipo
que revisa código o un servidor que hay que dimensionar.

### 17. Diagramas, ilustraciones y esquemas

- **Mermaid:**
  - la petición a una API (02-01-14 y 02-03-10);
  - el bucle de herramientas (02-01-17);
  - las ramas (02-03-04, `gitGraph`);
  - las colas (02-05-09).
- **Excalidraw:**
  - vectores (02-02-02);
  - el coseno (02-02-04);
  - el gradiente (02-02-08);
  - imagen frente a contenedor (02-04-02).

  Claude escribe su ficha y el autor los dibuja, como en la Parte I.
- **Esquemas de pantalla:** dos, en 02-03-06 (la *pull request*) y 02-03-08 (el depurador).
- **Bloques de código:** no son imágenes. Las salidas de la terminal van en bloques `text`.

### 18. Piloto ligero adaptado al código

Se repite el piloto de los Módulos 3 a 6 de la Parte I, en un solo `piloto.md` con una sección por
módulo:

- **Ficha por lección**, con la plantilla del Módulo 6 sin "Fuentes legales comprobadas" y con tres
  filas nuevas:
  - "Código y pruebas": la ruta, el número de pruebas y si pasan;
  - "Proveedores probados": los proveedores con los que se ejecutó la prueba `real`;
  - "Adelantos del Módulo 3": los recuadros de la decisión 11.
- **Lectores.** El Lector A (técnico júnior) lee toda la parte. El Lector E (no técnico) lee los
  Módulos 1 y 2, que son el camino de quien llega de la Parte I sin programar. El formulario añade:
  - "¿El código funcionó siguiendo solo el texto? Si no, en qué paso te atascaste";
  - "Sistema operativo".
- **Reglas de decisión.** Las del Módulo 6, sin la de la lista de comprobación, y con tres nuevas:

  | Señal | Decisión |
  | --- | --- |
  | Un lector no consigue ejecutar el código de una lección siguiendo solo el texto | Revisar los pasos de esa lección y del recuadro de adelanto que la precede |
  | La instalación (02-01-02, 02-04-03) falla en un sistema operativo | Añadir los pasos de ese sistema y probarlos |
  | El Lector E abandona el Módulo 1 antes de la práctica | Revisar el ritmo de 03 a 13 y valorar dividir lecciones |

- **Revisión final** por módulo, con "Para el siguiente change" al final de la parte.
- **Tareas del autor** en `manual-tasks.md`, con el identificador `02-MM-LL`:
  - una por lección y lector para entregar y recoger formularios;
  - una por lección para la revisión del autor;
  - una por ilustración y por esquema;
  - una para ejecutar las pruebas `real` con al menos dos proveedores.

### 19. Glosario

Términos previstos: variable, función, clase, excepción, entorno virtual, dependencia, fichero de
bloqueo, API, SDK, esquema JSON, prueba automática, vector, matriz, producto escalar, similitud del
coseno, derivada, gradiente, descenso de gradiente, tasa de aprendizaje, función de pérdida, softmax,
Git, *commit*, rama, *pull request*, variable de entorno, contenedor, imagen, volumen, GPU, VRAM,
precisión numérica, cuantización, inferencia y *worker*, entre otros. "*Token*", "Ventana de
contexto", "Agente", "Herramienta" y "Agente de código" ya existen: se enlazan. "Cuantización" y
"Gradiente" se definen de forma que las Partes IV y V puedan ampliarlas sin contradecirlas.

### 20. Promesas de la Parte I

- 01-04-10: "Los usarás a partir de la Parte II" pasa a enlazar 02-03-13.
- 01-04-09: "Lo aprenderás a partir de la Parte II" sigue enlazando el `README.md` de la parte,
  porque se refiere a toda ella.

Solo cambia el destino del enlace, respetando los finales de línea de cada fichero.

## Riesgos / Compromisos

- [Change muy grande: 77 lecciones y el código] → Tareas por módulo, puntos de control con el autor al
  final de cada módulo y la base del código probada antes de redactar.
- [Las API y los planes gratuitos cambian] → La capa de proveedores aísla el cambio en un adaptador.
  Las lecciones de herramienta llevan la fecha, y las pruebas `real` lo detectan. Si un proveedor
  pierde su plan gratuito, cambia el predeterminado y la lección 15, no el resto.
- [Un modelo local pequeño no sabe usar herramientas] → La práctica de 02-01-22 se escribe para un
  proveedor en la nube con plan gratuito. Con Ollama se elige un modelo con llamada a herramientas,
  y la lección 02-04-11 avisa de que la calidad baja. Se anota en la ficha qué modelo funcionó.
- [El alumno no técnico se pierde en el Módulo 1] → Lecciones de un solo concepto, el Lector E en los
  Módulos 1 y 2, y la regla de decisión nueva.
- [Instalación distinta en Windows, macOS y Linux] → 02-01-02 y 02-04-03 dan los pasos de los tres,
  con pestañas en texto ("En Windows...") y no en capturas. La regla de decisión de la instalación
  lo mide.
- [Docker no funciona en equipos antiguos o con poca memoria] → La práctica del Módulo 4 dice la
  memoria mínima. Sin Docker, el alumno sigue el curso con uv en local y Ollama instalado aparte,
  que la lección describe como alternativa y en la que pierde la reproducibilidad.
- [Docker Desktop es de pago en empresas grandes] → 02-04-03 lo dice y presenta alternativas gratuitas.
- [Adelantar las Partes IV, V y VI] → Escenarios de límites en cada módulo de la spec.
- [La capa de proveedores oculta lo que pasa] → 02-01-14 explica la API sin la capa, 02-03-10 hace la
  petición HTTP a mano y 02-01-15 recorre el código de la capa.

## Plan de migración

1. Base del código:
   - `pyproject.toml`, `.python-version`, `uv.lock`, `.env.example` y `.gitignore`;
   - `comun/llm.py` con sus pruebas;
   - comprobar los planes gratuitos y elegir el proveedor predeterminado.
2. `piloto.md` y la sección de la Parte II en `manual-tasks.md`.
3. Módulo 1: la práctica 22 primero, para probar la capa, y después las lecciones en orden. Punto de
   control.
4. Módulos 2 a 5, cada uno con su punto de control.
5. Los `README.md` de los módulos y de la parte, el glosario, `codigo/README.md`, la guía de estilo y
   los enlaces de la Parte I.
6. Revisión final, cuando lleguen los formularios, y "Para el siguiente change".
7. Archivar el change después del de la Parte I, Módulo 2 (`desarrollar-p1-m2-chatbots-y-asistentes`).
   Los dos modifican el requisito "Código de prácticas en carpeta paralela" de `estructura-curso`.
   La delta de este change ya incluye el escenario "Práctica sin código" de aquel, así que el
   resultado es el mismo en cualquier orden. Aun así, si aquel change cambia ese escenario antes de
   archivarse, hay que copiar el cambio aquí. Las demás deltas tocan requisitos distintos.

## Preguntas abiertas

- Resuelta: el proveedor predeterminado es Gemini con `gemini-3.8-flash`, comprobado con una
  llamada real en la tarea 1.2 (ver "Datos de producto" en `piloto.md`).
- Resuelta: el modelo local de la práctica del Módulo 4 es `lfm3:1.7b`, comprobado en el contenedor
  con 8 GB de RAM y llamada a herramientas (ver la ficha de 02-04-11 en `piloto.md`). El servicio
  `curso` monta el repositorio entero en `/curso`, porque los programas leen las fichas de `proyectos/`.
