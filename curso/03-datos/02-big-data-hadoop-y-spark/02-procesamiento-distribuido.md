---
id: 03-02-02
titulo: "Procesamiento distribuido"
parte: 03
modulo: 02
nivel: intermedio
tipo: teoria
esencial: pendiente
prerrequisitos: [03-02-01, 02-05-09]
volatilidad: estable
revisado: 2026-12
---

# Procesamiento distribuido

## Qué vas a aprender

- Cómo se reparte un trabajo de datos entre varias máquinas: dividir los datos, llevar el cálculo a
  donde están y juntar los resultados.
- Por qué algunas operaciones se reparten bien y otras obligan a mover datos entre máquinas.
- Cómo sobrevive un trabajo a que falle una máquina.
- Qué cuesta repartir, y por qué diez máquinas no hacen el trabajo diez veces más rápido.

## La idea clave

Para procesar datos que no caben en un equipo, los partes en trozos, das cada trozo a una máquina y
juntas los resultados. Eso es el [procesamiento distribuido](../../glosario.md#p). Funciona muy bien
cuando cada trozo se puede procesar por separado, como al contar o sumar. Se complica cuando el
resultado depende de datos que están en máquinas distintas, porque entonces hay que mover datos por la
red, y eso es lo más caro de todo.

## Explicación

### Dividir: las particiones

El primer paso es partir los datos en trozos independientes, las
[particiones](../../glosario.md#p). Los registros de partidas de *El Bestiario* ya vienen partidos: un
fichero por día, 1.096 ficheros en tres años. Cada día se puede leer, limpiar y contar sin mirar los
demás.

Un buen reparto tiene trozos parecidos en tamaño y suficientes para que haya trabajo para todas las
máquinas. Con tres particiones y diez máquinas, siete se quedan mirando. Con un millón de particiones
diminutas, se pierde más tiempo en organizarlas que en procesarlas.

### Repartir: el clúster

Un clúster es un grupo de máquinas que trabajan juntas en el mismo trabajo. A
cada máquina se la llama nodo. Uno de ellos coordina: divide el trabajo en
tareas, una por partición, y se las asigna a los demás, que las ejecutan y le avisan al terminar.

Se parece a la [cola](../../glosario.md#c) con [*workers*](../../glosario.md#w) de
[Colas y *workers*](../../02-bases-tecnicas/05-hardware-y-arquitectura/09-colas-y-workers.md): hay
trabajos pendientes y procesos que los van haciendo. Las diferencias:

- Con una cola, cada trabajo es independiente: resumir un documento no tiene nada que ver con resumir
  otro. Aquí, todas las tareas son partes de **un mismo trabajo**, y el resultado final necesita las de
  todas.
- Con una cola, el trabajo llega con sus datos. Aquí, los datos ya están repartidos entre las máquinas,
  y el coordinador intenta mandar cada tarea a la máquina que ya tiene su partición.

### Llevar el cálculo a los datos

Esto último tiene nombre: **llevar el cálculo a los datos**. El programa que cuenta los eventos de un
día ocupa unos pocos kilobytes; los eventos de ese día, cientos. Es mucho más barato mandar el programa
a la máquina que guarda el fichero que traer el fichero a otra máquina.

Con un día no importa. Con un año de registros de un juego real, de muchos terabytes, la diferencia es
de horas: la red de un centro de datos mueve del orden de un gigabyte por segundo entre dos máquinas,
mientras que leer del disco local de cada máquina ocurre en paralelo en todas.

### Juntar: lo que se reparte bien y lo que no

Contar cuántas partidas hubo en tres años se reparte de maravilla:

1. Cada nodo cuenta las partidas de sus días.
2. Cada uno manda al coordinador un solo número.
3. El coordinador suma esos números.

Por la red viajan unos pocos números, no los datos. Lo mismo ocurre con la suma, el máximo, el mínimo
o la media (si cada nodo manda su suma y su recuento). Son operaciones que se pueden calcular por
partes y combinar después.

Otras no se pueden. Contar las partidas **de cada región** ya obliga a algo más: los eventos de una
región están repartidos entre todos los días, y por tanto entre todos los nodos. Hay dos caminos:

- Que cada nodo cuente por región en sus días y mande siete números, uno por región. Funciona, porque
  contar se combina.
- Si la operación no se combina, como la mediana de la duración de las partidas de cada región, hay que
  **juntar en un mismo nodo todos los datos de cada región**. Cada nodo manda sus eventos de las Brañas
  al nodo que se ocupa de las Brañas, sus eventos de los Fiordos Grises al de los Fiordos Grises, y así.

Ese reparto de datos entre todos los nodos, según una clave, se llama **mezcla** o
[*shuffle*](../../glosario.md#s). Cada nodo escribe sus datos, los manda por la red a todos los demás y
espera a recibir los suyos. Es el paso más lento de casi cualquier trabajo distribuido, y gran parte
del arte de escribir estos trabajos consiste en evitarlo o en hacerlo más pequeño.

```mermaid
flowchart LR
    subgraph N1[Nodo 1]
        D1[Días 1 a 365]
    end
    subgraph N2[Nodo 2]
        D2[Días 366 a 730]
    end
    subgraph N3[Nodo 3]
        D3[Días 731 a 1.096]
    end
    D1 -- "eventos de las Brañas" --> R1[Nodo de las Brañas]
    D2 -- "eventos de las Brañas" --> R1
    D3 -- "eventos de las Brañas" --> R1
    D1 -- "eventos de los Fiordos" --> R2[Nodo de los Fiordos Grises]
    D2 -- "eventos de los Fiordos" --> R2
    D3 -- "eventos de los Fiordos" --> R2
```

*La mezcla: cada nodo manda a cada otro los eventos de la región de la que se ocupa. Con siete regiones,
cada nodo habla con siete destinos.*

### Cuando falla una máquina

Con un equipo, un fallo es raro. Con mil máquinas, alguna falla cada día: un disco, una fuente de
alimentación, un proceso que se queda sin memoria. Un trabajo de seis horas sobre mil máquinas
fallaría casi siempre si un solo fallo lo echara a perder.

La solución es que cada tarea sea **repetible**: misma partición de entrada, mismo resultado. Si el
nodo que procesaba los días de marzo cae, el coordinador manda esa tarea a otro nodo, que vuelve a leer
la partición (de otra copia, porque los datos se guardan repetidos en varias máquinas) y la procesa de
nuevo. Las demás tareas no se repiten. Es la misma idea que los reintentos de la cola de trabajos,
aplicada a cada trozo del trabajo.

### Lo que cuesta repartir

Repartir no sale gratis. Además de la mezcla, hay:

- **Coordinación:** arrancar el trabajo, planificar las tareas, vigilar los nodos. Son segundos que se
  pagan aunque los datos sean pequeños.
- **La red:** todo lo que se mueve entre nodos va más despacio que lo que se lee del disco propio.
- **La parte que no se reparte:** si al final un solo nodo tiene que juntar o escribir el resultado,
  ese paso tarda lo mismo con dos máquinas que con mil.

Por eso diez máquinas no hacen un trabajo diez veces más rápido. Si el 10 % del tiempo es una parte que
no se reparte, por muchas máquinas que añadas el trabajo nunca será más de diez veces más rápido. Y
con datos pequeños, la coordinación puede costar más que el propio cálculo: la lección
[Cuándo no usar Spark](11-cuando-no-usar-spark.md) lo mide.

## Ejemplos

### En el proyecto conductor

La práctica del módulo calcula la actividad diaria de cada región: partidas, grupos activos y
encuentros, por día y región. Cada día es una partición. Cada tarea lee un día, descarta las líneas
rotas y cuenta por región. Como la clave incluye el día, cada tarea hace casi todo el trabajo con su
propia partición, y la mezcla solo mueve recuentos pequeños. La mezcla grande es otra: la que quita los
eventos repetidos, que hay que buscar por su identificador en todos los días.

### En el mundo real

Un buscador recorre la web y guarda miles de millones de páginas repartidas entre miles de máquinas.
Para construir su índice (qué páginas contienen cada palabra), cada máquina procesa sus páginas y
produce pares "palabra, página". Después, una mezcla junta en una misma máquina todos los pares de cada
palabra. Este problema, a principios de los años 2000, dio origen al modelo que verás en la siguiente
lección.

### Contraejemplo o caso límite

Un analista reparte entre cuatro máquinas un fichero de 200 MB para contar sus filas. El trabajo tarda
40 segundos: 35 en arrancar y coordinar, cinco en contar. En su portátil, el mismo recuento tarda dos
segundos. Repartir solo compensa cuando el trabajo de cada parte es mucho mayor que el coste de
organizarlo.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Cuando los datos no caben en un equipo, o tardarían demasiado en procesarse en uno solo.
- Cuando el trabajo se puede partir en trozos que se procesan por separado.
- Cuando hay mezclas, pero son pocas y se pueden reducir agregando antes en cada nodo.

**Cuándo no:**

- Cuando los datos caben en un equipo y el trabajo tarda poco: la coordinación costará más que el
  cálculo.
- Cuando cada paso necesita todos los datos juntos: la mezcla anulará la ventaja de repartir.
- Cuando el trabajo es una cadena de pasos que dependen uno del anterior, y no un mismo cálculo sobre
  muchos trozos.

## Resumen

- El procesamiento distribuido parte los datos en particiones, reparte las tareas entre los nodos de
  un clúster y junta los resultados.
- Llevar el programa a los datos es más barato que llevar los datos al programa.
- Las operaciones que se combinan por partes, como contar o sumar, se reparten bien; las que necesitan
  todos los datos de una clave obligan a una mezcla, que es el paso más caro.
- Cada tarea es repetible: si un nodo falla, solo se repite su tarea, con otra copia de los datos.
- Repartir cuesta coordinación, red y una parte que no se reparte; con datos pequeños, no compensa.

## Siguiente lección

[Hadoop: HDFS, MapReduce y por qué existió](03-hadoop-hdfs-mapreduce-y-por-que-existio.md)
