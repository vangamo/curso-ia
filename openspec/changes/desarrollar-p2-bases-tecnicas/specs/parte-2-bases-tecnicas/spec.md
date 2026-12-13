# Spec Delta

## MODIFIED Requirements

### Requirement: Valor práctico temprano en las bases técnicas
La Parte II SHALL conectar cada base técnica con un uso de IA desde las primeras lecciones, de modo que el alumno no aprenda herramientas sin aplicación visible. Sus prácticas SHALL usar el proyecto conductor *El Bestiario*.

#### Scenario: Primera semana de programación
- **WHEN** el alumno empieza a programar en la Parte II
- **THEN** realiza una llamada a la API de un LLM dentro de las primeras lecciones del módulo de Python

#### Scenario: Primera llamada antes de las estructuras de datos
- **WHEN** el alumno sigue el Módulo 1 en orden
- **THEN** hace su primera llamada a un LLM en la lección 04, después de instalar Python y de conocer los valores y las variables, y antes de las listas, los diccionarios y las funciones, usando el código común del curso sin necesidad de entenderlo por dentro

#### Scenario: Datos de las prácticas
- **WHEN** una práctica de la Parte II necesita datos
- **THEN** usa las fichas de criatura de `proyectos/el-bestiario/criaturas/`, incluidos sus atributos de juego, sin copiarlas en `codigo/`

#### Scenario: Sin repetir la Parte I
- **WHEN** una lección de la Parte II usa un concepto que la Parte I ya explicó desde el usuario, como *token*, ventana de contexto, alucinación, agente, herramienta o agente de código
- **THEN** enlaza la lección de la Parte I y el término del glosario, y explica solo lo nuevo: cómo funciona o cómo se programa

### Requirement: Módulo Python para IA
El módulo SHALL cubrir Python desde cero hasta nivel operativo: tipos, estructuras, control de flujo, funciones, clases, módulos, ficheros, errores, entornos virtuales y dependencias, consumo de APIs de LLM, pruebas automáticas, introducción a NumPy y pandas, y aprendizaje de Python con asistentes de IA. SHALL ofrecer una prueba de nivel con itinerario rápido para quien ya programa.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** escribe programas en Python que procesan ficheros y llaman a APIs de LLM

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha programado un bucle agéntico mínimo propio: llamar al LLM, ejecutar una herramienta y repetir

#### Scenario: Alumno que ya programa
- **WHEN** un alumno supera la prueba de nivel
- **THEN** puede seguir un itinerario rápido centrado en las lecciones específicas de IA del módulo

#### Scenario: Lecciones del módulo
- **WHEN** se consulta el contenido del módulo
- **THEN** consta de estas lecciones, en este orden: 00 "Prueba de nivel" (`practica`), 01 "Qué es programar y por qué Python", 02 "Instalar Python y ejecutar tu primer programa" (`herramienta`), 03 "Valores, tipos y variables", 04 "Tu primera llamada a un LLM" (`practica`), 05 "Listas y diccionarios", 06 "Condiciones y bucles", 07 "Funciones", 08 "Leer y escribir ficheros", 09 "Errores y excepciones", 10 "Módulos y paquetes", 11 "Entornos virtuales y dependencias", 12 "Gestionar dependencias con uv" (`herramienta`), 13 "Clases y objetos", 14 "Cómo funciona una API de LLM", 15 "Las API de LLM de hoy" (`herramienta`), 16 "Una conversación desde Python", 17 "Herramientas: el modelo pide, tu código ejecuta", 18 "Comprobar tu código con pruebas", 19 "NumPy: cálculos con arrays", 20 "pandas: tablas de datos", 21 "Aprender Python con un asistente de IA", 22 "Programa tu bucle agéntico" (`practica`) y 23 "Repaso"

#### Scenario: Itinerario rápido
- **WHEN** un alumno supera la prueba de nivel de la lección 00
- **THEN** la lección le indica que siga las lecciones 02, 04, 12, 14, 15, 16, 17, 18, 19, 20, 22 y 23, en ese orden, y el `README.md` del módulo repite esa lista en la sección "Si ya programas"

#### Scenario: Prueba de nivel autocorregible
- **WHEN** el alumno hace la prueba de nivel
- **THEN** resuelve ejercicios cortos de lectura y escritura de Python sobre los temas de las lecciones 03 a 13, compara sus respuestas con las soluciones del final de la lección y aplica un criterio explícito para decidir si sigue el itinerario rápido o el completo

#### Scenario: Concepto y herramienta en el entorno y en las API
- **WHEN** el módulo trata los entornos virtuales o las API de LLM
- **THEN** la lección de concepto (11 o 14) es `volatilidad: estable` y no depende de un producto, y la lección de herramienta que la sigue (12 o 15) es `tipo: herramienta`, `volatilidad: volatil` y tiene la de concepto en sus `prerrequisitos`

#### Scenario: Proveedores de la lección de herramienta
- **WHEN** el alumno llega a "Las API de LLM de hoy"
- **THEN** encuentra una tabla con al menos tres proveedores de API de LLM, uno de ellos europeo, más una opción local, con su plan gratuito, cómo obtener la clave y cómo elegirlos en el código común del curso, comprobada en la documentación oficial con la fecha en `revisado`

#### Scenario: Herramientas desde el código
- **WHEN** el alumno llega a "Herramientas: el modelo pide, tu código ejecuta"
- **THEN** encuentra cómo se describe una herramienta al modelo, cómo el modelo devuelve una petición de uso, cómo la ejecuta su código y cómo devuelve el resultado, con un enlace a las lecciones del bucle interno de la Parte I y a la Parte VI, Módulo 10, para el diseño de herramientas a fondo

#### Scenario: Pruebas sin coste
- **WHEN** el alumno llega a "Comprobar tu código con pruebas"
- **THEN** aprende a escribir pruebas con pytest, a sustituir la llamada al LLM por un proveedor falso para que las pruebas se ejecuten gratis y sin clave, y a ejecutar aparte una prueba marcada que llama al proveedor real

#### Scenario: Bucle agéntico de la práctica
- **WHEN** el alumno hace "Programa tu bucle agéntico"
- **THEN** escribe un programa que responde preguntas sobre el canon de *El Bestiario* usando al menos una herramienta que lee las fichas de criatura, con un límite de iteraciones, pruebas con el proveedor falso que pasan sin clave y una ejecución real con el proveedor que elija

#### Scenario: Aprender sin perder práctica
- **WHEN** el alumno llega a "Aprender Python con un asistente de IA"
- **THEN** encuentra formas de usar un asistente para entender código y errores en lugar de copiarlo, con criterios de cuándo pedir la solución y cuándo no, y un enlace a la lección "Delegar sin perder práctica" de la Parte I en lugar de repetirla

### Requirement: Módulo Matemáticas para IA
El módulo SHALL cubrir de forma intuitiva el álgebra lineal (vectores, matrices, producto escalar, similitud), el cálculo (derivadas, gradiente, optimización) y la probabilidad y estadística necesarias para entender ML y LLM.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** entiende qué es un gradiente y qué mide la similitud entre dos vectores

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** calcula qué criaturas de *El Bestiario* se parecen más representándolas como vectores

#### Scenario: Lecciones del módulo
- **WHEN** se consulta el contenido del módulo
- **THEN** consta de estas lecciones, en este orden: 01 "Las matemáticas que usa la IA", 02 "Vectores: una criatura en números", 03 "Distancia y producto escalar", 04 "Similitud del coseno", 05 "Matrices: muchas criaturas a la vez", 06 "Escalar los datos antes de comparar", 07 "Derivadas: cuánto cambia una función", 08 "El gradiente", 09 "Descenso de gradiente: aprender bajando la pendiente", 10 "Probabilidad: la incertidumbre en números", 11 "De puntuaciones a probabilidades: softmax", 12 "Describir datos: media, dispersión y correlación", 13 "Qué criaturas se parecen" (`practica`) y 14 "Repaso"

#### Scenario: Intuición, fórmula y código
- **WHEN** una lección del módulo presenta una operación matemática
- **THEN** da primero la intuición, con un ejemplo de *El Bestiario*, después la fórmula con la lectura de cada término y, por último, su cálculo en NumPy

#### Scenario: Similitud en la práctica
- **WHEN** el alumno hace "Qué criaturas se parecen"
- **THEN** representa cada criatura del canon con sus atributos de juego como un vector, escala los atributos, calcula la similitud del coseno entre todas, obtiene las más parecidas a cada una y compara el resultado con los datos de la tradición, como el tipo o la región

#### Scenario: Gradiente con datos del canon
- **WHEN** el alumno llega a "Descenso de gradiente: aprender bajando la pendiente"
- **THEN** ve el descenso de gradiente ajustar los pesos de una fórmula sencilla sobre los datos de las fichas, como el nivel de desafío a partir de los atributos, y el efecto de la tasa de aprendizaje

#### Scenario: Límites con las Partes IV y V
- **WHEN** una lección del módulo toca los *embeddings*, el entrenamiento de redes neuronales o la temperatura de un LLM
- **THEN** da solo la base matemática y enlaza la Parte IV, Módulo 9 (*embeddings*), la Parte IV, Módulo 5 (*Deep Learning*) o la Parte V, Módulo 2 (decodificación)

### Requirement: Módulo Entorno de desarrollo
El módulo SHALL cubrir la línea de comandos, Git y GitHub (ramas, *pull requests*, colaboración), el editor (por ejemplo, VS Code) y la depuración, notebooks frente a scripts, HTTP, REST y JSON, SDKs, gestión de secretos y variables de entorno, y el desarrollo asistido por IA.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** trabaja con un flujo profesional de control de versiones y gestiona credenciales sin exponerlas

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha publicado en GitHub su proyecto de *El Bestiario*, desarrollado con ayuda de un asistente de código

#### Scenario: Lecciones del módulo
- **WHEN** se consulta el contenido del módulo
- **THEN** consta de estas lecciones, en este orden: 01 "La línea de comandos", 02 "Control de versiones con Git", 03 "Commits e historial", 04 "Ramas y fusiones", 05 "Repositorios remotos y *pull requests*", 06 "GitHub y sus alternativas hoy" (`herramienta`), 07 "El editor y la depuración", 08 "VS Code y sus alternativas hoy" (`herramienta`), 09 "Notebooks frente a scripts", 10 "HTTP, REST y JSON", 11 "SDKs: lo que hacen por ti", 12 "Secretos y variables de entorno", 13 "Desarrollo asistido por IA", 14 "Publica tu Bestiario en GitHub" (`practica`) y 15 "Repaso"

#### Scenario: Plataforma de repositorios neutral
- **WHEN** el módulo explica los repositorios remotos y las *pull requests*
- **THEN** la lección de concepto no depende de una plataforma, y la lección de herramienta presenta GitHub junto con al menos una alternativa, como GitLab o Codeberg

#### Scenario: Ningún secreto en el repositorio
- **WHEN** el alumno hace "Publica tu Bestiario en GitHub"
- **THEN** su repositorio tiene un `.gitignore` que excluye el fichero de secretos, un fichero de ejemplo sin valores reales, al menos una rama fusionada mediante una *pull request* y las pruebas en verde, y el alumno comprueba que ninguna clave aparece en el historial

#### Scenario: Desarrollo asistido sin repetir la Parte I
- **WHEN** el alumno llega a "Desarrollo asistido por IA"
- **THEN** encuentra cómo encaja un asistente o agente de código en el flujo de trabajo (cambios pequeños, revisión del diff, pruebas antes del *commit*) y enlaza las lecciones de agentes de código de la Parte I en lugar de volver a presentar las herramientas

#### Scenario: Primer contacto en el Módulo 1
- **WHEN** el Módulo 1 necesita la terminal, el editor o una clave de API antes de este módulo
- **THEN** da solo lo imprescindible para seguir y enlaza la lección de este módulo que lo explica a fondo

### Requirement: Módulo Docker y entornos reproducibles
El módulo SHALL cubrir imágenes, contenedores, capas, volúmenes y redes, Dockerfile y buenas prácticas, Docker Compose, acceso a GPU desde contenedor y reproducibilidad (fijado de versiones, semillas y determinismo). El entorno resultante SHALL usarse durante el resto del curso.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** dispone de un entorno contenedorizado y reproducible para el resto del curso

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ejecuta un LLM local dentro de un contenedor y lo consulta desde Python

#### Scenario: Lecciones del módulo
- **WHEN** se consulta el contenido del módulo
- **THEN** consta de estas lecciones, en este orden: 01 "Funciona en mi máquina: el problema de los entornos", 02 "Imágenes y contenedores", 03 "Docker y sus alternativas hoy" (`herramienta`), 04 "Escribir un Dockerfile", 05 "Buenas prácticas de Dockerfile", 06 "Volúmenes", 07 "Redes y puertos", 08 "Docker Compose", 09 "La GPU desde un contenedor" (`herramienta`), 10 "Reproducibilidad: versiones, semillas y determinismo", 11 "Tu entorno del curso con un LLM local" (`practica`) y 12 "Repaso"

#### Scenario: Entorno del curso
- **WHEN** el alumno hace "Tu entorno del curso con un LLM local"
- **THEN** levanta con Docker Compose un servicio con el proyecto de Python del curso y otro con un LLM local, consulta el modelo desde Python con el código común del curso eligiendo el proveedor local y ejecuta las pruebas dentro del contenedor

#### Scenario: Equipo sin GPU
- **WHEN** el equipo del alumno no tiene una GPU compatible
- **THEN** la práctica funciona en CPU con un modelo pequeño, indica la memoria mínima necesaria y explica qué cambia frente a una GPU

#### Scenario: Determinismo de los LLM
- **WHEN** el alumno llega a "Reproducibilidad: versiones, semillas y determinismo"
- **THEN** encuentra por qué fijar las semillas no basta para que un LLM responda siempre igual y cómo fijar la versión del modelo, y la lección enlaza la Parte V, Módulo 2, para la temperatura

#### Scenario: Límite con la Parte VII
- **WHEN** una lección del módulo toca la orquestación de contenedores, el despliegue o la integración continua
- **THEN** lo menciona como paso siguiente y enlaza la Parte VII, Módulos 1 y 2

### Requirement: Módulo Hardware y arquitectura de sistemas de IA
El módulo SHALL cubrir CPU, GPU, TPU y NPU; memoria y VRAM como restricción; precisión numérica (FP32, FP16, BF16, INT8); entrenamiento frente a inferencia; la pila de software de IA (drivers, frameworks, runtimes de inferencia); patrones arquitectónicos (batch frente a tiempo real, colas y workers) y la decisión entre local y cloud.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** sabe estimar los recursos que necesita un modelo para entrenarse o servirse

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** calcula si un modelo de un tamaño dado cabe en su equipo y con qué precisión numérica

#### Scenario: Lecciones del módulo
- **WHEN** se consulta el contenido del módulo
- **THEN** consta de estas lecciones, en este orden: 01 "Por qué la IA necesita hardware especial", 02 "CPU, GPU, TPU y NPU", 03 "Memoria y VRAM", 04 "Precisión numérica", 05 "Entrenar frente a inferir", 06 "La pila de software de IA", 07 "El hardware de IA hoy" (`herramienta`), 08 "Batch frente a tiempo real", 09 "Colas y workers", 10 "Local o en la nube", 11 "¿Cabe este modelo en tu equipo?" (`practica`) y 12 "Repaso"

#### Scenario: Cifras que caducan
- **WHEN** el módulo necesita modelos de procesador, cantidades de memoria de productos concretos o precios
- **THEN** los da en "El hardware de IA hoy", con `volatilidad: volatil`, y las lecciones de concepto usan órdenes de magnitud y enlazan esa lección

#### Scenario: Calculadora de memoria
- **WHEN** el alumno hace "¿Cabe este modelo en tu equipo?"
- **THEN** escribe un programa que estima la memoria de un modelo a partir de su número de parámetros, la precisión numérica y la longitud de contexto, la compara con la memoria de su equipo, recomienda la precisión más alta que cabe y contrasta la estimación con el consumo real del modelo local del Módulo 4

#### Scenario: Límites con las Partes III, V y VII
- **WHEN** una lección del módulo toca los formatos de cuantización, los motores de ejecución local, las instancias en la nube o la optimización del coste en producción
- **THEN** da el criterio general y enlaza la Parte V, Módulo 8, la Parte III, Módulo 4, o la Parte VII, Módulo 4
