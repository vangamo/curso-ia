# Propuesta: desarrollar la Parte II, "Bases técnicas"

## Por qué

La Parte I está redactada: el alumno ya usa *chatbots*, agentes y flujos sin escribir código. La
Parte II es donde empieza a programar, y sus cinco módulos solo están descritos por temas. Además,
es la primera parte con código en `codigo/`, y el curso todavía no tiene reglas para él: con qué
proveedor se llama a un LLM sin romper la neutralidad ni el plan gratuito, cómo se instalan las
dependencias y cómo se comprueba que un programa sigue funcionando cuando cambian las API. Esas
reglas las usarán las Partes III a VII, así que conviene fijarlas ahora, con el primer código real.

El autor ha elegido desarrollar la parte completa en un solo change, en lugar de uno por módulo como
en la Parte I. Así las reglas del código y el entorno se diseñan una vez para los cinco módulos, que
dependen mucho unos de otros: Python usa el entorno, las matemáticas usan Python y Docker empaqueta
el proyecto de los módulos anteriores.

## Qué cambia

- **Los cinco módulos pasan a nivel de lección**, cada uno con su lista ordenada, su práctica y su
  repaso:
  - Módulo 1, Python para IA: 24 lecciones (00 a 23), con una prueba de nivel al principio, la
    primera llamada a un LLM en la lección 04 y un bucle agéntico mínimo como práctica.
  - Módulo 2, Matemáticas para IA: 14 lecciones, con las criaturas de *El Bestiario* como vectores
    de atributos de juego desde la primera lección.
  - Módulo 3, Entorno de desarrollo: 15 lecciones, con la publicación del proyecto en GitHub como
    práctica.
  - Módulo 4, Docker y entornos reproducibles: 12 lecciones, cuya práctica monta el entorno del curso
    con un LLM local.
  - Módulo 5, Hardware y arquitectura: 12 lecciones, con una calculadora de memoria como práctica.
- **Capa de proveedores propia.** El curso ofrece un módulo pequeño y legible, `codigo/comun/`, que
  llama a varios proveedores de LLM con la misma interfaz. El proveedor se elige con una variable de
  entorno. El predeterminado tiene plan gratuito de API, y hay alternativas comerciales, una europea
  y una local (Ollama). Incluye un proveedor falso para las pruebas.
- **Un solo proyecto de Python para todo el curso**, gestionado con uv, en `codigo/`, con
  `pyproject.toml` y `uv.lock`. Las lecciones enseñan uv y explican venv y pip para que el alumno los
  reconozca.
- **Pruebas con pytest.** Cada programa de `codigo/` tiene pruebas que sustituyen el LLM por el
  proveedor falso, así que se ejecutan gratis y sin clave. Además, una prueba opcional, marcada,
  llama de verdad al proveedor si hay una clave en el entorno. El Módulo 1 enseña a escribirlas. Es
  un tema nuevo respecto a la spec del módulo.
- **Herramientas asentadas.** Python, la línea de comandos, Git y los comandos básicos de Docker se
  explican en lecciones de concepto estables. Las interfaces y los productos que cambian (uv, GitHub,
  VS Code, los SDK y los planes de los proveedores, el hardware del mercado) van en lecciones de
  herramienta volátiles.
- **Piloto ligero adaptado al código**: fichas por lección con filas nuevas para el código, el Lector A
  en toda la parte, el Lector E en los Módulos 1 y 2, y reglas de decisión nuevas sobre programas que
  no se ejecutan siguiendo solo el texto.
- **El canon de *El Bestiario* no cambia.** Las prácticas leen las fichas de
  `proyectos/el-bestiario/criaturas/`, incluidos sus atributos de juego.

## Capacidades

### Nuevas capacidades

Ninguna.

### Capacidades modificadas

- `parte-2-bases-tecnicas`: los cinco requisitos de módulo pasan a nivel de lección, con su lista
  ordenada, sus prácticas y sus límites con las Partes I, III, IV, V, VI y VII. El Módulo 1 añade las
  pruebas con pytest y fija el itinerario rápido de la prueba de nivel. El requisito "Valor práctico
  temprano en las bases técnicas" concreta en qué lección se hace la primera llamada a un LLM.
- `estructura-curso`: el requisito "Código de prácticas en carpeta paralela" añade el código común de
  `codigo/comun/`, el proyecto único de uv y las pruebas junto a cada programa. El requisito
  "Separación entre concepto y herramienta" añade el caso de las herramientas asentadas.
- `estilo-editorial`: el requisito "Convenciones de código" añade la capa de proveedores, la versión
  de Python, las anotaciones de tipos y las pruebas. El requisito "Neutralidad de proveedores" dice
  cómo se cumple en el código.

## Impacto

- `curso/02-bases-tecnicas/`: las 77 lecciones, los `README.md` de los cinco módulos con su lista y sus
  términos clave, el `README.md` de la parte y las imágenes de `img/` que hagan falta.
- `codigo/`: el `pyproject.toml`, el `uv.lock` y el `.python-version` del curso; `codigo/comun/` con la
  capa de proveedores y sus pruebas; el código y las pruebas de las lecciones que lo necesitan, en la
  ruta de cada lección; el `Dockerfile` y el `compose.yaml` del entorno del curso (Módulo 4); un
  `.env.example`; y `codigo/README.md` actualizado.
- `.gitignore` raíz: `.env`, el entorno virtual y las cachés de Python.
- `editorial/guia-de-estilo.md`: las secciones "Convenciones de código" y "Neutralidad de proveedores",
  con las reglas nuevas.
- `curso/glosario.md`: los términos nuevos de la parte. Los de la Parte I (*token*, ventana de
  contexto, agente, herramienta...) se enlazan sin redefinirlos.
- `piloto.md`, en la carpeta de este change, y `manual-tasks.md`, en la raíz, con las tareas del autor
  de la Parte II.
- Dependencias de Python nuevas: los SDK de los proveedores, python-dotenv, PyYAML, NumPy, pandas,
  httpx, pytest y Jupyter. Las imágenes de Docker de Python, uv y Ollama.

**Fuera de alcance:**

- La ingeniería de datos y los formatos columnares (Parte III, Módulo 1) y la nube (Parte III,
  Módulo 4).
- Los *embeddings* reales y sus métricas de similitud (Parte IV, Módulo 9); el descenso de gradiente
  en redes neuronales y PyTorch (Parte IV, Módulo 5).
- La temperatura y la decodificación (Parte V, Módulo 2); los formatos de cuantización y los motores de
  ejecución local (Parte V, Módulo 8); las salidas estructuradas con validación (Parte V, Módulo 4).
- El *tool calling* a fondo, ReAct y el diseño de herramientas (Parte VI, Módulo 10); la seguridad de
  las credenciales en sistemas de agentes (Parte VI, Módulo 13).
- Kubernetes, CI/CD y el *serving* de modelos (Parte VII, Módulos 1 y 2); la medición de latencia y
  coste en producción (Parte VII, Módulo 4).
- Las tareas pendientes de los changes de la Parte I, que siguen en esos changes y en
  `manual-tasks.md`.
