# Tareas

Las tareas marcadas con **(autor)** las hace el autor del curso. El resto las prepara Claude y las
revisa el autor. Las tareas del autor se desglosan en `manual-tasks.md` según la decisión 13 del
diseño.

**Qué incluye cada tarea de lección**, salvo que diga otra cosa:

- redacta la lección con la plantilla, con su `tipo` y su `volatilidad` según la decisión 1 del
  diseño;
- añade sus términos al glosario y enlaza los que ya existen en su primera aparición del módulo;
- rellena su ficha en `piloto.md`;
- verifica sus `prerrequisitos` conceptuales, que pueden ser lecciones de los Módulos 1 y 2 o de la
  Parte II;
- verifica que no repite lo que los Módulos 1 y 2 o la Parte II ya explicaron, enlazándolo.

**Si la lección tiene código**, además:

- el programa y sus pruebas van en `codigo/03-datos/03-streaming-con-kafka/`, con la ruta de la
  lección;
- las salidas que muestra la lección son de una ejecución real;
- `uv run pytest` pasa desde `codigo/`; las pruebas marcadas `servicio` pasan con Kafka encendido, y
  las de Spark, dentro del contenedor;
- la fila "Código y pruebas" de la ficha está rellena.

**Si la lección es de herramientas (04 y 10)**, además, según la decisión 4:

- comprueba cada producto en su fuente oficial y anota la fecha y las fuentes en "Datos de producto
  comprobados";
- aplica el criterio de elección y anota en la ficha las fuentes de demanda y su fecha;
- verifica los escenarios "Concepto y herramienta" y "Criterio de elección de las herramientas" y, en
  la 10, "Panorama de plataformas" y "Camino en la nube condicionado".

## 1. Base del código y preparación

- [x] 1.1 Comprobar en las fuentes oficiales la versión estable de Kafka, sus requisitos de Java, la
  etiqueta de la imagen `apache/kafka` y los paquetes de `confluent-kafka` para Python 3.15 en Windows,
  macOS y Linux, según las decisiones 2 y 3. Añadir el cliente al proyecto de uv o aplicar la
  alternativa de la decisión 3. Verificar que `uv lock` y `uv run pytest` pasan, y anotar en
  `piloto.md` las versiones, la etiqueta y lo decidido.
- [x] 1.2 Escribir el `compose.yaml` de la lección 04 con el servicio `kafka` en modo KRaft, los dos
  *listeners* y el puerto en una variable, según la decisión 2. Verificar que arranca, que se crea,
  escribe y lee un *topic* con la consola, y que un programa en Python del equipo se conecta. Medir la
  memoria con `docker stats` y el tamaño de la imagen, y anotarlos.
- [x] 1.3 Escribir el `Dockerfile` de Spark con el conector de Kafka según la decisión 6 y añadir el
  servicio `spark` al `compose.yaml`. Verificar que la imagen se construye sin red al ejecutar, que un
  trabajo de Spark lee un *topic* de Kafka y que Kafka y Spark caben juntos en un portátil de 8 GB, con
  la memoria medida.
- [x] 1.4 Probar los perfiles opcionales `cluster` y `ui` según la decisión 2: los tres *brokers* ven el
  *topic* replicado y eligen otro líder al parar uno; la interfaz elegida muestra los *topics* y el
  retraso de un grupo. Medir su memoria. Si alguno no cabe o no convence, retirarlo y anotarlo.
- [x] 1.5 Añadir el perfil `rabbitmq` al `compose.yaml` y escribir el programa del "Pruébalo" de la
  10 según la decisión 15, con el cliente de RabbitMQ en el proyecto de uv y sus pruebas marcadas
  `servicio`. Verificar que la cola queda vacía tras el primer consumidor y el *topic* de Kafka no, y
  medir la memoria de RabbitMQ.
- [x] 1.6 Escribir el productor en `codigo/comun/flujo.py` según la decisión 5, con sus pruebas sin
  Kafka:
  - con la misma semilla, el mismo desorden, las mismas repeticiones y el mismo parche;
  - el desorden nunca supera el máximo fijado;
  - el día "verdadero" no tiene repeticiones ni líneas cortadas y lleva el parche;
  - lee el día de `registros/` y, si no está, lo genera.

  Medir cuánto tarda en generar un día suelto, elegir el día por defecto por su número de eventos, y
  anotarlo.
- [x] 1.7 Escribir las funciones de características en `codigo/comun/caracteristicas.py` según la
  decisión 8, con sus pruebas sin Kafka: dan lo mismo procesando los eventos en orden, desordenados
  dentro del margen o con repeticiones.
- [x] 1.8 Escribir los programas de las lecciones 04 a 08 según la decisión 7, con sus pruebas: las
  funciones de ventana y deduplicación, sin Kafka; el resto, marcadas `servicio`. Ejecutarlos con Kafka
  encendido y guardar sus salidas para las lecciones.
- [x] 1.9 Escribir los trabajos de Spark Structured Streaming de la lección 09 según la decisión 6, con
  sus pruebas en el contenedor. Verificar que la ventana por tiempo de evento da lo mismo que la de
  Python de la 07, y que un evento más tardío que el margen se descarta.
- [x] 1.10 Escribir la práctica 12 en local según la decisión 8: el consumidor de características, el
  trabajo de alertas, `comprueba.py` y `referencia.json`. Fijar el umbral de la alerta con el día por
  defecto con y sin parche, y con otros dos días. Verificar que:
  - las características del flujo coinciden con las del lote, grupo a grupo;
  - la alerta salta solo para la criatura del parche;
  - dos ejecuciones con velocidades distintas dan el mismo resultado;
  - el resultado coincide con la referencia.
- [x] 1.11 Hacer la medida de frescura de la lección 11 según la decisión 9, y anotar sus cifras y el
  equipo en `piloto.md`.
- [x] 1.12 Comprobar en las fuentes oficiales, según la decisión 4, si Confluent Cloud, Aiven o Redpanda
  se pueden usar gratis y sin tarjeta, con qué límites y condiciones, y si la práctica cabe en ellos.
  Si alguno cumple, preparar el camino B de la 12 y los pasos para que el autor lo pruebe, sin crear
  ninguna cuenta. Si ninguno cumple, anotarlo. Verificar que la decisión queda anotada en `piloto.md`
  con sus fuentes y su fecha.
- [x] 1.13 Crear `piloto.md` según la decisión 13: la ficha, las reglas de decisión con las tres
  nuevas, el formulario con sus preguntas nuevas, el Lector A, la ficha de la ilustración, y las
  secciones de revisión final y "Para el siguiente change". Verificar que no tiene revisión temprana.
- [x] 1.14 Añadir a `manual-tasks.md` la sección del módulo, con el identificador `03-03-LL`, según la
  decisión 13, respetando el final de línea del fichero. Verificar que hay una tarea por lección para
  el Lector A y otra para el autor, la de la práctica 12 (y su camino B, si existe) y la de revisar las
  tablas de la 10.

## 2. El problema

- [x] 2.1 Redactar `01-lotes-y-flujos.md` con su diagrama en Mermaid. Enlazar el Módulo 2.
- [x] 2.2 Redactar `02-eventos-y-el-registro-de-solo-anexado.md` con su diagrama en Mermaid y el
  contraste entre cola y registro de la decisión 15, sin nombrar productos. Enlazar 02-05-09. Verificar
  el escenario "Cola frente a registro".

## 3. Kafka

- [x] 3.1 Redactar `03-la-arquitectura-de-kafka.md` con la ficha de la ilustración de la decisión 11, y
  el perfil `cluster` si sigue en el diseño.
- [x] 3.2 Redactar `04-kafka-en-tu-equipo.md` (`herramienta`) según las decisiones 2 y 4, con la
  instalación con Docker guiada, la instalación sin Docker explicada y la consola, todo con salidas
  reales. Verificar el escenario "Kafka sin instalar Java".
- [x] 3.3 Redactar `05-productores.md` con las salidas de la tarea 1.8.
- [x] 3.4 Redactar `06-consumidores-y-grupos-de-consumidores.md` con su diagrama en Mermaid y las
  salidas de la tarea 1.8. Verificar el escenario "Reparto en particiones visible".

## 4. Procesar el flujo

- [x] 4.1 Redactar `07-el-tiempo-las-ventanas-y-el-estado.md` con su diagrama en Mermaid y las salidas
  de la tarea 1.8.
- [x] 4.2 Redactar `08-entregas-repetidas-y-desorden.md` con las salidas de la tarea 1.8. Enlazar la
  idempotencia de la Parte II. Verificar el escenario "Entregas repetidas y desorden".
- [x] 4.3 Redactar `09-spark-structured-streaming.md` con las salidas de la tarea 1.9. Enlazar el
  Módulo 2 sin repetirlo. Verificar el escenario "Procesar primero a mano".
- [x] 4.4 Redactar `10-las-plataformas-de-streaming-hoy.md` (`herramienta`) según las decisiones 4 y
  15, con RabbitMQ en la tabla y el "Pruébalo" opcional con las salidas de la tarea 1.5. Verificar los
  escenarios "Panorama de plataformas", "Camino en la nube condicionado" y "Una cola real como
  contraste".
- [x] 4.5 Redactar `11-el-streaming-en-los-sistemas-de-ia.md` según la decisión 9, con la medida de la
  tarea 1.11. Enlazar la Parte IV y la Parte VII. Verificar el escenario "Cuándo no hace falta
  streaming".

## 5. Práctica y repaso

- [x] 5.1 Redactar `12-caracteristicas-y-alertas-en-tiempo-real.md` (`practica`) según la decisión 8,
  guiada de principio a fin, con su diagrama en Mermaid, la comprobación con la referencia, "En tu
  empresa, esto es...", "Si trabajas con tu propio mundo..." y el tiempo de actividad, y el camino B si
  existe. Verificar los escenarios "Flujo de partidas reproducible", "Características y alertas en
  tiempo real", "Resultados comprobables" y "Gancho práctico".
- [x] 5.2 Redactar `13-repaso.md` con al menos una pregunta por lección de la 01 a la 12, un reto y las
  soluciones al final. Verificar que cada lección tiene su pregunta y que las soluciones con datos se
  comprobaron con una ejecución.

## 6. Cierre del módulo

- [x] 6.1 Actualizar el `README.md` del módulo con la lista de las 13 lecciones en sus cuatro bloques,
  los términos clave, la práctica, "Después de este módulo" y la sección "Código". Verificar los
  escenarios "Lecciones del módulo" y "Límites con el resto del curso".
- [x] 6.2 Actualizar `codigo/README.md` con cómo encender Kafka y ejecutar las pruebas `servicio` del
  módulo, y `.gitignore` según la decisión 10, respetando el final de línea de cada fichero. Verificar
  con `git diff --stat` que solo cambian las líneas previstas.
- [x] 6.3 Comprobación de integración:
  - `openspec validate desarrollar-p3-m3-streaming-con-kafka --strict` sin errores;
  - ningún enlace ni ancla rota en `curso/`, `codigo/`, `proyectos/` y el `README.md` raíz, salvo los
    SVG pendientes del autor, que se listan;
  - ningún término enlazado dos veces en el módulo, salvo en el `README.md`;
  - `uv run pytest` pasa desde `codigo/`; las pruebas `servicio` del módulo pasan con Kafka encendido,
    y las de Spark, en el contenedor;
  - el recuento de términos nuevos del glosario coincide con la suma de las fichas;
  - no queda ningún contenedor del módulo en marcha.
- [ ] 6.4 **(autor)** Punto de control: revisar 03-03-04, 03-03-07, 03-03-08, 03-03-10, 03-03-11 y
  03-03-12, y hacer la práctica 12 en su equipo (y el camino B, si existe). Verificar que las
  decisiones quedan anotadas en `piloto.md`.

## 7. Revisión final

- [ ] 7.1 **(autor)** Dibujar la ilustración, y el esquema si lo hay, y entregar el módulo al Lector A,
  pasando sus formularios a `piloto.md` según `manual-tasks.md`. Verificar que cada lección tiene su
  formulario o que se anota cuáles faltan.
- [ ] 7.2 Completar las fichas con los tiempos y las dificultades, aplicar las reglas de decisión y
  registrar cada señal activada con su decisión. Verificar que cada señal activada tiene su decisión.
- [x] 7.3 Escribir "Para el siguiente change" en `piloto.md`: qué deja el módulo en `codigo/comun/`
  (el productor y las características) para la Parte IV, qué contenedores se añadieron, lo pendiente
  de este módulo y la práctica con una cola real que queda para la Parte VI (decisión 15). Verificar que incluye los temas fuera de alcance de la propuesta.

## Seguimiento del flujo

- Revisar el piloto con el autor antes de archivar.
- Archivar el change para consolidar la delta de `parte-3-datos` en `openspec/specs/`. No depende del
  archivo de los changes de los Módulos 1 y 2.
- Siguiente change sugerido: la Parte III, Módulo 4, "Cloud para IA", con la práctica guiada en dos
  proveedores, como decidió el autor.
