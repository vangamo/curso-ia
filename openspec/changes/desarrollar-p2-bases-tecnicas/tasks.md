# Tareas

Las tareas marcadas con **(autor)** las hace el autor del curso. El resto las prepara Claude y las
revisa el autor. Las tareas del autor se desglosan en `manual-tasks.md`: una por lección y lector,
una por ilustración y una por esquema.

**Qué incluye cada tarea de lección**, salvo que diga otra cosa:

- redacta la lección con la plantilla, con su `tipo` y su `volatilidad` según las decisiones 2, 4, 5,
  10, 12 y 14 del diseño;
- añade sus términos al glosario;
- rellena su ficha en `piloto.md`;
- verifica sus `prerrequisitos` conceptuales;
- verifica el escenario "Sin repetir la Parte I".

**Si la lección tiene código**, además:

- el programa y sus pruebas van en `codigo/`, con la ruta de la lección;
- `uv run pytest` pasa desde `codigo/`;
- la fila "Código y pruebas" de la ficha está rellena.

**Si la lección adelanta un tema del Módulo 3**, la fila "Adelantos del Módulo 3" de la ficha lo
anota (decisión 11).

## 1. Base del código y preparación

- [x] 1.1 Crear el proyecto de uv en `codigo/` según la decisión 8:
  - `pyproject.toml` con el paquete `comun`, las dependencias de la Parte II, el grupo de desarrollo y
    la configuración de pytest con la marca `real` y `--import-mode=importlib`;
  - `.python-version` y `uv.lock`.

  Verificar que `uv sync` termina sin errores y que `uv run pytest` se ejecuta desde `codigo/`.
- [x] 1.2 Comprobar en la documentación oficial los planes gratuitos de API, la llamada a herramientas
  y los modelos de Google, Mistral AI, Anthropic, OpenAI y Ollama. Elegir el proveedor
  predeterminado con el criterio de la decisión 7 y anotar las fuentes con la fecha en la sección
  "Datos de producto" de `piloto.md`. Verificar que la pregunta abierta del diseño queda resuelta y
  anotada.
- [x] 1.3 Escribir `codigo/comun/llm.py` con `ask()`, `chat()`, `Reply`, los cinco adaptadores y el
  proveedor `fake`, según la decisión 7, y sus pruebas:
  - pruebas del proveedor falso y de la conversión de mensajes y herramientas de cada adaptador, sin
    red;
  - una prueba `real` por proveedor.

  Verificar que `uv run pytest` pasa sin claves y que `uv run pytest -m real` omite las pruebas de
  los proveedores sin clave y pasa con al menos el proveedor predeterminado.
- [x] 1.4 Crear `codigo/.env.example` con los nombres de las variables y sin valores, y añadir al
  `.gitignore` raíz `.env`, `.venv/`, `__pycache__/`, `.pytest_cache/` y `.ipynb_checkpoints/`.
  Verificar con `git check-ignore codigo/.env` y que `git status` no muestra el entorno virtual.
- [x] 1.5 Actualizar la guía de estilo ("Convenciones de código" y "Neutralidad de proveedores") y
  `codigo/README.md` con el proyecto único, `comun/`, cómo ejecutar un programa y las pruebas.
  Verificar que cada orden documentada funciona tal como está escrita y que se cumplen los
  escenarios de `estilo-editorial` y `estructura-curso` de este change.
- [x] 1.6 Crear `piloto.md` según la decisión 18:
  - la ficha con las filas nuevas;
  - las reglas de decisión con las tres nuevas;
  - el formulario con sus dos preguntas nuevas;
  - los Lectores A y E con los módulos que lee cada uno;
  - una sección por módulo para las fichas, las fichas de ilustraciones y esquemas, los formularios
    y la revisión final;
  - "Para el siguiente change".

  Verificar que no tiene revisión temprana.
- [x] 1.7 Añadir a `manual-tasks.md` la sección de la Parte II con el identificador `02-MM-LL`:
  entrega y recogida por lección y lector (el Lector E solo en los Módulos 1 y 2), revisión del
  autor por lección, una tarea por ilustración y por esquema, y la ejecución de las pruebas `real`
  con dos proveedores. Verificar que el número de tareas de lectores coincide con las lecciones de
  cada módulo.

## 2. Módulo 1: Python para IA

- [x] 2.1 Escribir primero el código de la práctica 22 (`22-programa-tu-bucle-agentico/`): las
  herramientas, el bucle y sus pruebas con el proveedor falso, según la decisión 3. Verificar que
  `uv run pytest` pasa y que una ejecución real con el proveedor predeterminado responde una
  pregunta del canon. Si la capa de la tarea 1.3 necesita cambios, hacerlos ahora y repetir sus
  pruebas.
- [x] 2.2 Redactar `01-que-es-programar-y-por-que-python.md`
- [x] 2.3 Redactar `02-instalar-python-y-ejecutar-tu-primer-programa.md` (`herramienta`) con los
  pasos para Windows, macOS y Linux y los recuadros de adelanto de la terminal y el editor. Verificar
  los pasos en al menos un sistema y anotar en la ficha cuáles quedan sin probar.
- [x] 2.4 Redactar `03-valores-tipos-y-variables.md`
- [x] 2.5 Redactar `04-tu-primera-llamada-a-un-llm.md` (`practica`) con su código y el recuadro de la
  clave. Verificar el escenario "Primera llamada antes de las estructuras de datos".
- [x] 2.6 Redactar `05-listas-y-diccionarios.md`
- [x] 2.7 Redactar `06-condiciones-y-bucles.md`
- [x] 2.8 Redactar `07-funciones.md`
- [x] 2.9 Redactar `08-leer-y-escribir-ficheros.md` con un programa que lee todas las fichas del
  canon e ignora la plantilla. Verificar el escenario "Datos de las prácticas".
- [x] 2.10 Redactar `09-errores-y-excepciones.md`
- [x] 2.11 Redactar `10-modulos-y-paquetes.md`
- [x] 2.12 Redactar `11-entornos-virtuales-y-dependencias.md`
- [x] 2.13 Redactar `12-gestionar-dependencias-con-uv.md` (`herramienta`). Verificar el escenario
  "Concepto y herramienta en el entorno y en las API".
- [x] 2.14 Redactar `13-clases-y-objetos.md`
- [x] 2.15 Redactar `14-como-funciona-una-api-de-llm.md` con su diagrama en Mermaid. Enlazar
  01-01-05 y 01-01-06 sin repetirlas.
- [x] 2.16 Redactar `15-las-api-de-llm-de-hoy.md` (`herramienta`) con los datos de la tarea 1.2.
  Verificar el escenario "Proveedores de la lección de herramienta".
- [x] 2.17 Redactar `16-una-conversacion-desde-python.md` con su código. Enlazar la Parte V, Módulo 4,
  y la Parte VI, Módulo 2.
- [x] 2.18 Redactar `17-herramientas-el-modelo-pide-tu-codigo-ejecuta.md` con su diagrama en Mermaid.
  Verificar el escenario "Herramientas desde el código".
- [x] 2.19 Redactar `18-comprobar-tu-codigo-con-pruebas.md`. Verificar el escenario "Pruebas sin
  coste".
- [x] 2.20 Redactar `19-numpy-calculos-con-arrays.md`
- [x] 2.21 Redactar `20-pandas-tablas-de-datos.md`
- [x] 2.22 Redactar `21-aprender-python-con-un-asistente-de-ia.md`. Verificar el escenario "Aprender
  sin perder práctica".
- [x] 2.23 Redactar `22-programa-tu-bucle-agentico.md` (`practica`) sobre el código de la tarea 2.1:
  - los cinco pasos;
  - "En tu empresa, esto es...";
  - el aviso "Si trabajas con tu propio mundo...";
  - el tiempo de actividad estimado en la ficha.

  Verificar los escenarios "Gancho práctico" y "Bucle agéntico de la práctica".
- [x] 2.24 Redactar `00-prueba-de-nivel.md` (`practica`) con ejercicios sobre los temas de 03 a 13, las
  soluciones al final, el criterio y el itinerario rápido. Verificar los escenarios "Prueba de
  nivel autocorregible" e "Itinerario rápido".
- [x] 2.25 Redactar `23-repaso.md` con al menos una pregunta por lección de la 01 a la 22. Verificar que
  todas tienen pregunta.
- [x] 2.26 Actualizar el `README.md` del módulo:
  - la lista de las 24 lecciones;
  - "Si ya programas", con el itinerario rápido;
  - los términos clave;
  - "Código", con la carpeta y `comun/`.

  Verificar el escenario "Lecciones del módulo" y que la sección "Código" no enlaza una carpeta vacía.
- [x] 2.27 Revisar en el módulo:
  - el glosario: el orden alfabético, el inglés, una sola definición por término y un solo enlace en
    el módulo;
  - los `prerrequisitos`: que no hay ciclos ni identificadores inexistentes.

  Verificar que `uv run pytest` pasa con todo el código del módulo.
- [ ] 2.28 **(autor)** Punto de control: revisar 02-01-14, 02-01-15 y 02-01-22 y decidir los cambios
  que se aplican al resto de la parte. Verificar que las decisiones quedan anotadas en `piloto.md`.

## 3. Módulo 2: Matemáticas para IA

Cada lección sigue el escenario "Intuición, fórmula y código". Si tiene ilustración, se añade su ficha
a `piloto.md` para que el autor la dibuje.

- [x] 3.1 Redactar `01-las-matematicas-que-usa-la-ia.md`
- [x] 3.2 Redactar `02-vectores-una-criatura-en-numeros.md` con la ficha de su ilustración
- [x] 3.3 Redactar `03-distancia-y-producto-escalar.md`
- [x] 3.4 Redactar `04-similitud-del-coseno.md` con la ficha de su ilustración. Enlazar la Parte IV,
  Módulo 9.
- [x] 3.5 Redactar `05-matrices-muchas-criaturas-a-la-vez.md`
- [x] 3.6 Redactar `06-escalar-los-datos-antes-de-comparar.md`
- [x] 3.7 Redactar `07-derivadas-cuanto-cambia-una-funcion.md`
- [x] 3.8 Redactar `08-el-gradiente.md` con la ficha de su ilustración
- [x] 3.9 Redactar `09-descenso-de-gradiente-aprender-bajando-la-pendiente.md` con su código sobre el
  nivel de desafío. Verificar el escenario "Gradiente con datos del canon" y que el resultado se
  compara con la fórmula de la plantilla.
- [x] 3.10 Redactar `10-probabilidad-la-incertidumbre-en-numeros.md`
- [x] 3.11 Redactar `11-de-puntuaciones-a-probabilidades-softmax.md`. Enlazar 01-01-04 y la Parte V,
  Módulo 2.
- [x] 3.12 Redactar `12-describir-datos-media-dispersion-y-correlacion.md`
- [x] 3.13 Redactar `13-que-criaturas-se-parecen.md` (`practica`) con su código, el contraejemplo, "En
  tu empresa, esto es...", el aviso "Si trabajas con tu propio mundo..." y el tiempo de actividad
  estimado. Verificar los escenarios "Gancho práctico" y "Similitud en la práctica".
- [x] 3.14 Redactar `14-repaso.md` con al menos una pregunta por lección de la 01 a la 13
- [x] 3.15 Actualizar el `README.md` del módulo con la lista, los términos clave y la sección "Código".
  Revisar el glosario y los `prerrequisitos` como en la tarea 2.27. Verificar los escenarios
  "Lecciones del módulo" y "Límites con las Partes IV y V".
- [ ] 3.16 **(autor)** Punto de control: revisar 02-02-04, 02-02-09 y 02-02-13. Verificar que las
  decisiones quedan anotadas en `piloto.md`.

## 4. Módulo 3: Entorno de desarrollo

- [x] 4.1 Redactar `01-la-linea-de-comandos.md` con las órdenes en PowerShell y en bash
- [x] 4.2 Redactar `02-control-de-versiones-con-git.md`
- [x] 4.3 Redactar `03-commits-e-historial.md`
- [x] 4.4 Redactar `04-ramas-y-fusiones.md` con su diagrama `gitGraph`
- [x] 4.5 Redactar `05-repositorios-remotos-y-pull-requests.md` sin depender de una plataforma
- [x] 4.6 Redactar `06-github-y-sus-alternativas-hoy.md` (`herramienta`) con la tabla y la ficha del
  esquema de pantalla. Verificar el escenario "Plataforma de repositorios neutral".
- [x] 4.7 Redactar `07-el-editor-y-la-depuracion.md`
- [x] 4.8 Redactar `08-vs-code-y-sus-alternativas-hoy.md` (`herramienta`) con la ficha del esquema de
  pantalla
- [x] 4.9 Redactar `09-notebooks-frente-a-scripts.md`
- [x] 4.10 Redactar `10-http-rest-y-json.md` con la petición a un LLM hecha con httpx, su prueba
  `real` y su diagrama en Mermaid
- [x] 4.11 Redactar `11-sdks-lo-que-hacen-por-ti.md`
- [x] 4.12 Redactar `12-secretos-y-variables-de-entorno.md`. Enlazar 01-06-01 y la Parte VI,
  Módulo 13.
- [x] 4.13 Redactar `13-desarrollo-asistido-por-ia.md`. Verificar el escenario "Desarrollo asistido sin
  repetir la Parte I".
- [x] 4.14 Redactar `14-publica-tu-bestiario-en-github.md` (`practica`) con los cuatro pasos de la
  decisión 6, "En tu empresa, esto es..." y el aviso "Si trabajas con tu propio mundo...". Hacer la
  práctica en un repositorio de prueba y anotar el tiempo en la ficha. Verificar los escenarios
  "Gancho práctico" y "Ningún secreto en el repositorio".
- [x] 4.15 Redactar `15-repaso.md` con al menos una pregunta por lección de la 01 a la 14
- [x] 4.16 Actualizar el `README.md` del módulo como en la tarea 3.15 y comprobar que los recuadros de
  adelanto del Módulo 1 enlazan las lecciones de este módulo. Verificar los escenarios "Lecciones del
  módulo" y "Primer contacto en el Módulo 1".
- [ ] 4.17 **(autor)** Punto de control: revisar 02-03-06, 02-03-12 y 02-03-14. Verificar que las
  decisiones quedan anotadas en `piloto.md`.

## 5. Módulo 4: Docker y entornos reproducibles

- [x] 5.1 Escribir `codigo/Dockerfile`, `codigo/.dockerignore` y `codigo/compose.yaml` según las
  decisiones 12 y 13, y elegir el modelo local con el criterio de las preguntas abiertas. Verificar
  que `docker compose up` levanta los dos servicios, que `uv run pytest` pasa dentro del contenedor y
  que el programa consulta el modelo local.
- [x] 5.2 Redactar `01-funciona-en-mi-maquina-el-problema-de-los-entornos.md`
- [x] 5.3 Redactar `02-imagenes-y-contenedores.md` con la ficha de su ilustración
- [x] 5.4 Redactar `03-docker-y-sus-alternativas-hoy.md` (`herramienta`) con los pasos para Windows,
  macOS y Linux y la licencia de Docker Desktop
- [x] 5.5 Redactar `04-escribir-un-dockerfile.md`
- [x] 5.6 Redactar `05-buenas-practicas-de-dockerfile.md`. Verificar que el Dockerfile del curso cumple
  todas las prácticas que enseña la lección.
- [x] 5.7 Redactar `06-volumenes.md`
- [x] 5.8 Redactar `07-redes-y-puertos.md`
- [x] 5.9 Redactar `08-docker-compose.md`
- [x] 5.10 Redactar `09-la-gpu-desde-un-contenedor.md` (`herramienta`). Verificar el escenario "Equipo
  sin GPU".
- [x] 5.11 Redactar `10-reproducibilidad-versiones-semillas-y-determinismo.md` con su código de
  semillas. Verificar el escenario "Determinismo de los LLM".
- [x] 5.12 Redactar `11-tu-entorno-del-curso-con-un-llm-local.md` (`practica`) con su código, los cinco
  pasos de la decisión 13, la alternativa sin Docker, "En tu empresa, esto es..." y el tiempo de
  actividad estimado. Verificar los escenarios "Gancho práctico" y "Entorno del curso", y anotar en la
  ficha si la práctica 02-01-22 funcionó con el modelo local.
- [x] 5.13 Redactar `12-repaso.md` con al menos una pregunta por lección de la 01 a la 11
- [x] 5.14 Actualizar el `README.md` del módulo como en la tarea 3.15. Verificar los escenarios
  "Lecciones del módulo" y "Límite con la Parte VII".
- [ ] 5.15 **(autor)** Punto de control: revisar 02-04-05, 02-04-10 y 02-04-11 y probar la práctica en
  su equipo. Verificar que las decisiones quedan anotadas en `piloto.md`.

## 6. Módulo 5: Hardware y arquitectura

- [x] 6.1 Redactar `01-por-que-la-ia-necesita-hardware-especial.md`
- [x] 6.2 Redactar `02-cpu-gpu-tpu-y-npu.md`
- [x] 6.3 Redactar `03-memoria-y-vram.md`
- [x] 6.4 Redactar `04-precision-numerica.md`. Enlazar la Parte V, Módulo 8.
- [x] 6.5 Redactar `05-entrenar-frente-a-inferir.md`
- [x] 6.6 Redactar `06-la-pila-de-software-de-ia.md`
- [x] 6.7 Redactar `07-el-hardware-de-ia-hoy.md` (`herramienta`), con los datos comprobados en fuentes
  oficiales y la fecha en la ficha. Verificar el escenario "Cifras que caducan" en las lecciones 01 a
  06 y 08 a 10.
- [x] 6.8 Redactar `08-batch-frente-a-tiempo-real.md`
- [x] 6.9 Redactar `09-colas-y-workers.md` con su diagrama en Mermaid
- [x] 6.10 Redactar `10-local-o-en-la-nube.md`
- [x] 6.11 Redactar `11-cabe-este-modelo-en-tu-equipo.md` (`practica`) con su código, los cinco pasos
  de la decisión 15, "En tu empresa, esto es..." y el tiempo de actividad estimado. Verificar los
  escenarios "Gancho práctico" y "Calculadora de memoria", y que las pruebas de la fórmula pasan.
- [x] 6.12 Redactar `12-repaso.md` con al menos una pregunta por lección de la 01 a la 11
- [x] 6.13 Actualizar el `README.md` del módulo como en la tarea 3.15. Verificar los escenarios
  "Lecciones del módulo" y "Límites con las Partes III, V y VII".
- [ ] 6.14 **(autor)** Punto de control: revisar 02-05-04, 02-05-07 y 02-05-11. Verificar que las
  decisiones quedan anotadas en `piloto.md`.

## 7. Cierre de la parte

- [x] 7.1 Actualizar el `README.md` de la Parte II si cambia algo de su presentación, y cambiar en
  01-04-10 el enlace a la Parte II por 02-03-13, según la decisión 20, respetando el final de línea
  del fichero. Verificar el escenario "Sin repetir la Parte I" y que 01-04-09 sigue enlazando el
  `README.md` de la parte.
- [x] 7.2 Comprobación de integración:
  - `openspec validate desarrollar-p2-bases-tecnicas` sin errores;
  - ningún enlace ni ancla rota en `curso/`, `codigo/`, `proyectos/` y el `README.md` raíz, salvo los
    SVG pendientes del autor, que se listan;
  - `uv run pytest` pasa desde `codigo/`;
  - el recuento de términos del glosario coincide con la suma de las fichas.

## 8. Revisión final

- [ ] 8.1 **(autor)** Dibujar las ilustraciones y los esquemas, ejecutar las pruebas `real` con dos
  proveedores y entregar los módulos a los lectores, pasando sus formularios a `piloto.md`, según
  `manual-tasks.md`. Verificar que cada lección tiene sus formularios o que se anota cuáles faltan.
- [ ] 8.2 Completar las fichas con los tiempos y las dificultades, aplicar las reglas de decisión y
  registrar cada señal activada con su decisión. Si una decisión cambia una lista de lecciones,
  actualizar la delta de `parte-2-bases-tecnicas`. Verificar que cada señal activada tiene su
  decisión.
- [ ] 8.3 Escribir "Para el siguiente change" en `piloto.md`: lo que la Parte III debe saber del código
  y del entorno, y lo pendiente de la Parte II. Verificar que incluye los temas fuera de alcance de la
  propuesta.

## Seguimiento del flujo

- Revisar el piloto con el autor antes de archivar.
- Archivar el change según el paso 7 del plan de migración del diseño, para consolidar las deltas de
  `parte-2-bases-tecnicas`, `estructura-curso` y `estilo-editorial` en `openspec/specs/`.
- Siguiente change sugerido: la Parte III, que añade sus dependencias al proyecto de `codigo/`.
