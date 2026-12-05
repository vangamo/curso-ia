# parte-2-bases-tecnicas Specification

## Purpose

Define los módulos y contenidos aproximados de la Parte II, que da al alumno las bases técnicas (programación, matemáticas, herramientas, contenedores y hardware) necesarias para construir sistemas de IA en el resto del curso.

## Requirements

### Requirement: Valor práctico temprano en las bases técnicas
La Parte II SHALL conectar cada base técnica con un uso de IA desde las primeras lecciones, de modo que el alumno no aprenda herramientas sin aplicación visible. Sus prácticas SHALL usar el proyecto conductor *El Bestiario*.

#### Scenario: Primera semana de programación
- **WHEN** el alumno empieza a programar en la Parte II
- **THEN** realiza una llamada a la API de un LLM dentro de las primeras lecciones del módulo de Python

### Requirement: Módulo Python para IA
El módulo SHALL cubrir Python desde cero hasta nivel operativo: tipos, estructuras, control de flujo, funciones, clases, módulos, ficheros, errores, entornos virtuales y dependencias, consumo de APIs de LLM, introducción a NumPy y pandas, y aprendizaje de Python con asistentes de IA. SHALL ofrecer una prueba de nivel con itinerario rápido para quien ya programa.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** escribe programas en Python que procesan ficheros y llaman a APIs de LLM

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha programado un bucle agéntico mínimo propio: llamar al LLM, ejecutar una herramienta y repetir

#### Scenario: Alumno que ya programa
- **WHEN** un alumno supera la prueba de nivel
- **THEN** puede seguir un itinerario rápido centrado en las lecciones específicas de IA del módulo

### Requirement: Módulo Matemáticas para IA
El módulo SHALL cubrir de forma intuitiva el álgebra lineal (vectores, matrices, producto escalar, similitud), el cálculo (derivadas, gradiente, optimización) y la probabilidad y estadística necesarias para entender ML y LLM.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** entiende qué es un gradiente y qué mide la similitud entre dos vectores

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** calcula qué criaturas de *El Bestiario* se parecen más representándolas como vectores

### Requirement: Módulo Entorno de desarrollo
El módulo SHALL cubrir la línea de comandos, Git y GitHub (ramas, *pull requests*, colaboración), el editor (por ejemplo, VS Code) y la depuración, notebooks frente a scripts, HTTP, REST y JSON, SDKs, gestión de secretos y variables de entorno, y el desarrollo asistido por IA.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** trabaja con un flujo profesional de control de versiones y gestiona credenciales sin exponerlas

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ha publicado en GitHub su proyecto de *El Bestiario*, desarrollado con ayuda de un asistente de código

### Requirement: Módulo Docker y entornos reproducibles
El módulo SHALL cubrir imágenes, contenedores, capas, volúmenes y redes, Dockerfile y buenas prácticas, Docker Compose, acceso a GPU desde contenedor y reproducibilidad (fijado de versiones, semillas y determinismo). El entorno resultante SHALL usarse durante el resto del curso.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** dispone de un entorno contenedorizado y reproducible para el resto del curso

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** ejecuta un LLM local dentro de un contenedor y lo consulta desde Python

### Requirement: Módulo Hardware y arquitectura de sistemas de IA
El módulo SHALL cubrir CPU, GPU, TPU y NPU; memoria y VRAM como restricción; precisión numérica (FP32, FP16, BF16, INT8); entrenamiento frente a inferencia; la pila de software de IA (drivers, frameworks, runtimes de inferencia); patrones arquitectónicos (batch frente a tiempo real, colas y workers) y la decisión entre local y cloud.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** sabe estimar los recursos que necesita un modelo para entrenarse o servirse

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** calcula si un modelo de un tamaño dado cabe en su equipo y con qué precisión numérica
