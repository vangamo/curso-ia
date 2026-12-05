# parte-4-fundamentos-ml Specification

## Purpose

Define los módulos y contenidos aproximados de la Parte IV, que construye los fundamentos de Machine Learning y Deep Learning, desde el ML clásico hasta la arquitectura Transformer, base de toda la IA generativa posterior.

## Requirements

### Requirement: Fundamentos con aplicación inmediata
Cada módulo de la Parte IV SHALL incluir una práctica sobre los datos de *El Bestiario* y SHALL relacionar el fundamento con su papel en la IA generativa. La parte SHALL terminar con el módulo Transformer como puente hacia la Parte V.

#### Scenario: Cierre de la parte
- **WHEN** el alumno termina la Parte IV
- **THEN** entiende la arquitectura Transformer y puede seguir la Parte V sin conocimientos adicionales

### Requirement: Módulo Fundamentos de Machine Learning
El módulo SHALL cubrir aprendizaje supervisado, no supervisado y por refuerzo, partición de datos, sobreajuste y subajuste, compromiso sesgo-varianza, métricas de clasificación y regresión, validación cruzada, *feature engineering*, algoritmos clásicos (árboles, *random forest*, *boosting*, *clustering*) y búsqueda de hiperparámetros.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** entrena, evalúa y compara modelos clásicos con métricas adecuadas

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** predice el nivel de desafío de una criatura de *El Bestiario* a partir de sus atributos

### Requirement: Módulo Series temporales
El módulo SHALL cubrir las características de los datos temporales, la descomposición en tendencia y estacionalidad, la validación temporal y modelos de predicción clásicos y basados en ML.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** sabe validar un modelo de predicción sin filtrar información del futuro

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** predice la actividad de partidas de *El Bestiario* a partir de su histórico

### Requirement: Módulo Sistemas de recomendación
El módulo SHALL cubrir el filtrado colaborativo, el filtrado basado en contenido, los enfoques híbridos, el problema del arranque en frío y la evaluación de recomendadores.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** elige el enfoque de recomendación adecuado según los datos disponibles

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** recomienda criaturas para una partida de *El Bestiario* según el historial del grupo de jugadores

### Requirement: Módulo IA explicable
El módulo SHALL cubrir el compromiso entre capacidad predictiva y explicabilidad, los modelos intrínsecamente interpretables, la importancia de variables, SHAP y LIME, y la explicabilidad en sectores regulados y su relación con el Reglamento Europeo de IA.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** explica por qué un modelo ha tomado una decisión concreta

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** explica qué atributos determinan la predicción del nivel de desafío de una criatura

### Requirement: Módulo Deep Learning
El módulo SHALL cubrir del perceptrón a la red profunda, funciones de activación y de pérdida, retropropagación, optimizadores y tasa de aprendizaje, regularización, entrenamiento en GPU, transferencia de aprendizaje y PyTorch en la práctica.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** entrena una red neuronal en PyTorch y diagnostica problemas de entrenamiento

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** compara una red neuronal con el modelo clásico del primer módulo sobre los mismos datos

### Requirement: Módulo Visión por computador
El módulo SHALL cubrir la representación de la imagen, redes convolucionales, clasificación, detección de objetos, segmentación, arquitecturas de referencia, *Vision Transformers* y aumento de datos.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** elige y adapta un modelo de visión para una tarea concreta

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** clasifica ilustraciones de criaturas mitológicas de dominio público mediante transferencia de aprendizaje

### Requirement: Módulo Aprendizaje por refuerzo
El módulo SHALL cubrir agente, entorno, estado, acción y recompensa, exploración frente a explotación, métodos basados en valor y en política explicados de forma intuitiva, y la relación del refuerzo con el alineamiento de LLM y los modelos de razonamiento.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** entiende por qué el refuerzo es clave para alinear y hacer razonar a los LLM

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** entrena un agente que aprende una estrategia de combate en un entorno simplificado de *El Bestiario*

### Requirement: Módulo Procesamiento del lenguaje natural
El módulo SHALL cubrir el preprocesado y la representación del texto, la tokenización por subpalabras, los modelos secuenciales y sus límites, y las tareas clásicas: clasificación, extracción de entidades, resumen y traducción.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** entiende cómo se convierte el texto en algo que un modelo puede procesar

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** extrae entidades de las descripciones de criaturas de *El Bestiario*

### Requirement: Módulo Embeddings
El módulo SHALL cubrir los *embeddings* estáticos y contextuales, los espacios vectoriales, las métricas de similitud, la reducción de dimensionalidad para visualizarlos y sus usos en búsqueda, clasificación y agrupamiento.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** usa *embeddings* para medir la similitud semántica entre textos

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** compara la clasificación de criaturas con *embeddings* frente al modelo clásico del primer módulo

### Requirement: Módulo Arquitectura Transformer
El módulo SHALL cubrir el mecanismo de atención, la arquitectura Transformer, las variantes encoder, decoder y encoder-decoder, la comparación entre BERT y GPT, el preentrenamiento, el ajuste y el paradigma de modelo fundacional.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** explica con sus palabras cómo un Transformer genera texto token a token

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** visualiza los pesos de atención de un modelo pequeño sobre frases de *El Bestiario*
