---
id: 03-02-04
titulo: "La arquitectura de Spark"
parte: 03
modulo: 02
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-02-02, 03-02-03]
volatilidad: estable
revisado: 2026-12
---

# La arquitectura de Spark

## Qué vas a aprender

- Qué piezas tiene una aplicación de Spark: el *driver*, los ejecutores y el gestor del clúster.
- Qué diferencia hay entre una transformación y una acción, y por qué Spark no hace nada hasta la
  acción.
- Cómo convierte Spark tu programa en un plan, y el plan en trabajos, etapas y tareas.
- Por qué Spark sustituyó a MapReduce.

## La idea clave

[Spark](../../glosario.md#s) es un motor de procesamiento distribuido. Tu programa, el
[*driver*](../../glosario.md#d), describe qué hacer con los datos; Spark no hace nada hasta que pides un
resultado. Entonces convierte la descripción en un plan, lo parte en tareas, una por partición, y las
reparte entre los [ejecutores](../../glosario.md#e), que procesan los datos en memoria. Solo escribe en
disco cuando hay que mezclar datos entre ejecutores, y no después de cada paso como MapReduce.

## Explicación

### Las piezas

Una aplicación de Spark tiene tres piezas:

- **El *driver*:** el proceso que ejecuta tu programa en Python. Guarda la descripción de lo que
  quieres hacer, construye el plan, lo divide en tareas y vigila su ejecución. Al final recibe los
  resultados pequeños, como un recuento.
- **Los ejecutores:** procesos que hacen el trabajo. Cada uno recibe tareas, lee su partición, la
  procesa y guarda el resultado en memoria o lo manda a otro ejecutor. Un ejecutor tiene varios
  núcleos y puede hacer varias tareas a la vez, una por núcleo.
- **El gestor del clúster:** reparte las máquinas. Cuando la aplicación arranca, le pide ejecutores con
  tanta memoria y tantos núcleos, y el gestor decide en qué nodos los arranca. Puede ser el gestor
  propio de Spark (*standalone*), YARN, como viste en la lección anterior, o Kubernetes.

![Una aplicación de Spark. A la izquierda, el driver, con el programa en Python y el plan. En el centro, el gestor del clúster. A la derecha, tres ejecutores en dos nodos, cada uno con dos núcleos y dos particiones de los registros de partidas en memoria. Flechas: el driver pide ejecutores al gestor, el gestor los arranca en los nodos, y el driver manda las tareas directamente a los ejecutores, que le devuelven los resultados.](img/04-arquitectura-de-spark.svg)

En tu equipo, con el modo **local**, las tres piezas son un solo proceso: el *driver* hace también de
ejecutor, con un hilo por núcleo del procesador. El programa es el mismo que en un clúster de cien
nodos: lo único que cambia es a qué gestor se conecta. Por eso se puede aprender Spark en un portátil.

### Transformaciones y acciones

Las operaciones de Spark son de dos clases:

- **[Transformaciones](../../glosario.md#t):** filtrar filas, elegir columnas, agrupar, unir dos
  tablas. Devuelven una tabla nueva, pero no calculan nada: solo añaden un paso a la descripción.
- **[Acciones](../../glosario.md#a):** contar, mostrar las primeras filas, traer el resultado al
  programa o escribirlo en disco. Necesitan los datos, y solo entonces Spark ejecuta todos los pasos
  pendientes.

Esto se llama [evaluación perezosa](../../glosario.md#e): Spark espera a saber qué quieres antes de
empezar. Con los registros de partidas se ve así; lo ejecutarás en la lección siguiente, en la consola
de PySpark:

```python
>>> eventos = spark.read.schema(EVENT_SCHEMA).json("/curso/proyectos/el-bestiario/datos/registros")
>>> julio = eventos.where("fecha BETWEEN '2024-07-01' AND '2024-07-31'")
>>> por_region = julio.groupBy("region").count()
>>> por_region.show()
```

Las tres primeras líneas no leen los registros: describen la lectura, el filtro y la agrupación. La
primera sí trabaja un poco, porque lista las carpetas para saber qué fechas hay. Con 1.096 carpetas,
Spark las lista en paralelo, en un trabajo propio; en el equipo de referencia, sobre la carpeta
compartida con Windows, tardó 42 segundos. Las otras dos responden al instante. El cálculo empieza con
`show()`, la acción: Spark lee los 31 ficheros de julio, 9,5 MB, y solo esos, porque antes de ejecutar
ve que el filtro de fecha deja fuera los demás.

Esa es la ventaja de esperar. Con toda la descripción delante, Spark puede reordenar y recortar el
trabajo: aplicar los filtros al leer, leer solo las columnas que se usan o juntar varios pasos en uno.
Con MapReduce, cada paso se ejecutaba tal como estaba escrito.

### El plan: trabajos, etapas y tareas

Cuando llega una acción, Spark construye el **plan físico**: qué operaciones hará, en qué orden y
dónde habrá que mezclar datos. Después lo parte en tres niveles:

- **Trabajo (*job*):** todo lo que hace falta para una acción. Cada `show()` o `count()` es al menos un
  trabajo.
- **Etapa (*stage*):** un tramo del trabajo que se puede hacer sin mover datos entre ejecutores. Cada
  *shuffle* corta el trabajo en dos etapas: la primera escribe los datos
  repartidos por clave, y la segunda los lee.
- **Tarea (*task*):** una etapa aplicada a una partición. Una etapa sobre 8
  particiones son 8 tareas, que se reparten entre los ejecutores.

En el ejemplo, `por_region.show()` tiene dos etapas. En la primera, Spark junta los 31 ficheros
pequeños de julio en 8 particiones, una por núcleo, y cada tarea cuenta por región dentro de la suya.
Después, el *shuffle* manda los recuentos de cada región a una misma tarea. En la segunda etapa, cada
tarea suma los recuentos de sus regiones. En la interfaz web verás que Spark ejecuta cada etapa como un
trabajo distinto: con la ejecución adaptativa, primero hace la primera etapa, mide cuántos datos ha
dejado el *shuffle* y decide después cuántas tareas necesita la segunda. Aquí, con siete regiones, le
basta una. Es la agregación
por partes de la lección [Procesamiento distribuido](02-procesamiento-distribuido.md), y Spark la
decide solo.

La interfaz web de Spark muestra todo esto mientras se ejecuta: los trabajos, sus etapas, cuántas
tareas tiene cada una y cuánto tardó cada tarea en cada ejecutor. La verás en
[Spark en tu equipo](05-spark-en-tu-equipo.md), y la usarás para leer etapas en
[Particiones, *shuffle* y rendimiento](08-particiones-shuffle-y-rendimiento.md).

### Por qué Spark sustituyó a MapReduce

Spark nació en 2009 en un laboratorio de la Universidad de California en Berkeley, justo para el caso
que MapReduce hacía mal: los trabajos de muchos pasos sobre los mismos datos, como entrenar un modelo
que recorre los datos veinte veces o explorar datos con una consulta tras otra.

Su respuesta fue **la memoria**. Entre dos pasos sin mezcla, los datos pasan de una operación a la
siguiente dentro de cada tarea, sin escribirse en ningún sitio. Y si vas a usar una tabla varias veces,
puedes pedir que se quede en la memoria de los ejecutores (la caché, en la lección 08). MapReduce
escribía en disco después de cada paso.

¿Y si un ejecutor cae y pierde lo que tenía en memoria? Spark sabe cómo se calculó cada partición, a
partir de qué partición de entrada y con qué transformaciones. Si se pierde, la vuelve a calcular
desde el principio, solo esa. Es la tarea repetible de la lección 02, sin necesidad de escribir cada
paso en disco.

Además de la velocidad, Spark trajo una forma de programar más cómoda: tablas con columnas y
operaciones parecidas a las de pandas o SQL, en lugar de pares clave-valor. Las verás en las lecciones
06 y 07.

## Ejemplos

### En el proyecto conductor

En la práctica del módulo, tu programa en Python es el *driver*: describe la lectura de los registros,
la limpieza y las dos tablas que calcula. En tu equipo, el modo local usa un hilo por núcleo como si
fueran ejecutores. Si levantas el clúster opcional de la lección 05, con un *master* y dos *workers*
en contenedores, el mismo programa se reparte entre dos ejecutores de verdad, y lo ves en la interfaz
del *master*.

### En el mundo real

Una aplicación de reparto a domicilio guarda cada día los eventos de sus repartidores: posiciones,
recogidas y entregas. Cada noche, un trabajo de Spark en un clúster de veinte nodos calcula los tiempos
medios de entrega por barrio. El *driver* corre en un nodo pequeño; los ejecutores, en los nodos con
más memoria. El mismo código lo prueba antes un ingeniero en su portátil, en modo local, con un día de
datos.

### Contraejemplo o caso límite

Un analista escribe un programa de Spark que filtra, agrupa y une tablas, y se extraña de que tarde
"cero segundos". Después añade un `count()` al final y el programa tarda tres minutos. No es que el
`count()` sea lento: hasta entonces Spark no había hecho nada. Y si después hace `show()` sobre la
misma tabla, Spark vuelve a calcularlo todo, porque nadie le pidió que guardara el resultado.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Piensa en tu programa como una descripción que Spark ejecuta al llegar a una acción.
- Encadena las transformaciones que quieras: Spark las optimiza juntas.
- Usa el modo local para aprender y para probar con pocos datos: el código es el mismo que en un
  clúster.

**Cuándo no:**

- No midas el tiempo de una transformación: mide el de la acción.
- No llames a varias acciones sobre la misma tabla sin pensar: cada una vuelve a calcularla, salvo que
  la guardes en caché.
- No traigas al *driver* una tabla grande con una acción como `collect()`: el *driver* no tiene la
  memoria de todos los ejecutores juntos.

## Resumen

- Una aplicación de Spark tiene un *driver*, que planifica, y ejecutores, que procesan; el gestor del
  clúster les da las máquinas.
- En modo local, todo corre en un proceso, con el mismo código que en un clúster.
- Las transformaciones describen; las acciones ejecutan. Esperar permite a Spark optimizar el plan.
- Cada acción lanza al menos un trabajo, cada *shuffle* separa dos etapas y cada partición es una tarea.
- Spark sustituyó a MapReduce porque mantiene los datos en memoria entre pasos y recalcula lo que se
  pierde en lugar de escribirlo todo en disco.

## Siguiente lección

[Spark en tu equipo](05-spark-en-tu-equipo.md)
