---
id: 02-01-01
titulo: "Qué es programar y por qué Python"
parte: 02
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: []
volatilidad: estable
revisado: 2026-12
---

# Qué es programar y por qué Python

## Qué vas a aprender

- Qué es un programa y qué hace el intérprete de Python con él.
- En qué se diferencian un *script* y la consola interactiva.
- Por qué Python es el lenguaje con el que se construye casi toda la IA actual.

## La idea clave

Programar es escribir instrucciones tan precisas que un ordenador pueda seguirlas sin preguntar
nada. Python es un lenguaje para escribir esas instrucciones de forma legible, y se ha convertido en
el idioma común de la IA porque casi todas sus bibliotecas y servicios se usan desde él.

## Explicación

### Un programa es una receta sin ambigüedades

En la Parte I le pedías cosas a un *[chatbot](../../glosario.md#c)* en lenguaje natural, y el modelo interpretaba lo que
querías decir. Si escribías "resúmeme las criaturas de los Fiordos", entendía que te referías a los
Fiordos Grises y que un resumen eran unas pocas líneas.

Un ordenador sin modelo no interpreta nada. Hace exactamente lo que le dices, en el orden en que se
lo dices. Un **[programa](../../glosario.md#p)** es una lista de instrucciones escritas en un
lenguaje sin ambigüedades: cada instrucción significa una sola cosa.

```python
name = "Hidra"
heads = 9
print(name, "tiene", heads, "cabezas")
```

Este programa guarda dos datos y luego los muestra en pantalla:

```text
Hidra tiene 9 cabezas
```

La ventaja de esa rigidez es que el resultado es siempre el mismo. Un programa que cuenta las
criaturas hostiles de un fichero da el mismo número hoy, mañana y con mil ficheros. Un modelo de
lenguaje, en cambio, puede equivocarse al contar, como viste en la lección
[Qué puede y qué no puede hacer un LLM](../../01-usar-la-ia/01-que-es-la-ia-hoy/08-que-puede-y-que-no-puede-hacer-un-llm.md).
Por eso en este curso los combinarás: el programa hace lo que exige precisión y el modelo lo que
exige entender lenguaje.

### El intérprete: quien lee tus instrucciones

El procesador de un ordenador no entiende Python. Entiende instrucciones mucho más elementales, como
"suma estos dos números" o "copia este dato a esta posición de memoria". Entre tu programa y el
procesador hay otro programa, el **[intérprete](../../glosario.md#i)** de Python, que lee tus
instrucciones una a una y las convierte en esas operaciones elementales.

Cuando "instalas Python", lo que instalas es ese intérprete. Cuando "ejecutas un programa", le pasas
al intérprete un fichero de texto con instrucciones, y él las sigue de arriba abajo:

```mermaid
flowchart LR
    F["Tu fichero<br/>criaturas.py"] --> I["Intérprete<br/>de Python"]
    I --> O["El ordenador<br/>hace el trabajo"]
    O --> R["Resultado<br/>en pantalla o en un fichero"]
```

Si una instrucción tiene un error, el intérprete se detiene en esa línea y te dice qué no ha
entendido. Leer esos mensajes es una habilidad que practicarás en la lección
[Errores y excepciones](09-errores-y-excepciones.md).

### Dos formas de hablar con el intérprete

Puedes darle instrucciones a Python de dos maneras:

- **Un *script*.** Un fichero de texto con extensión `.py` que contiene un programa completo. Lo
  escribes con calma, lo guardas y lo ejecutas tantas veces como quieras. Es la forma de trabajar
  de casi todo el curso.
- **La consola interactiva.** Escribes una instrucción, pulsas Intro y ves el resultado al momento.
  Es útil para probar algo pequeño, como "¿cuánto es 9 por 0,3?", pero lo que escribes se pierde al
  cerrarla.

```text
>>> 9 * 0.3
2.7
>>> "Hidra".upper()
'HIDRA'
```

Los símbolos `>>>` son la forma en que la consola te indica que espera una instrucción. Hay una
tercera forma, los *notebooks*, que mezclan código y texto en celdas; los verás en el Módulo 3, en
la lección [Notebooks frente a scripts](../03-entorno-de-desarrollo/09-notebooks-frente-a-scripts.md).

### Por qué Python

Hay cientos de lenguajes de programación. Python no es el más rápido ni el más moderno, pero es el
que usa casi toda la industria de la IA, por tres razones:

1. **Se lee casi como pseudocódigo.** No tiene llaves ni puntos y coma por todas partes, y usa la
   sangría para agrupar instrucciones. Quien empieza lo entiende antes, y quien revisa código ajeno
   lo lee más rápido.
2. **Su ecosistema.** Las bibliotecas que usarás en el curso existen primero, o solo, en Python:
   NumPy y pandas para datos, PyTorch para redes neuronales, y los
   **[SDK](../../glosario.md#s)** de todos los proveedores de **[LLM](../../glosario.md#l)**, que son las bibliotecas oficiales
   para usar sus servicios. Una **[biblioteca](../../glosario.md#b)** es código que otros han escrito para que lo uses
   en tus programas sin escribirlo tú.
3. **Es el pegamento.** Las partes que tienen que ser rápidas, como multiplicar millones de números
   en una GPU, están escritas en lenguajes más rápidos, como C++ o CUDA. Python las controla desde
   arriba. Así escribes pocas líneas legibles y el trabajo pesado lo hace código optimizado.

Python también tiene inconvenientes: es lento para hacer cálculos con bucles escritos a mano (lo
verás en la lección [NumPy: cálculos con arrays](19-numpy-calculos-con-arrays.md)) y no es el
lenguaje habitual de las aplicaciones web o móviles. Para la IA, sin embargo, no tiene rival.

### Y si la IA ya escribe código, ¿para qué aprender?

En la lección [Agentes de código](../../01-usar-la-ia/04-agentes-desde-el-usuario/09-agentes-de-codigo.md)
viste que un **[agente](../../glosario.md#a)** puede escribir y ejecutar programas por ti. Allí también viste el límite: tienes
que saber leer lo que ha escrito para comprobar que hace lo que pediste. Este módulo te da ese
nivel. No vas a memorizar el lenguaje, sino a entenderlo lo bastante para escribir programas
pequeños, leer los de otros y pedirle a un asistente lo que necesitas sabiendo juzgar lo que te
devuelve. La lección [Aprender Python con un asistente de IA](21-aprender-python-con-un-asistente-de-ia.md)
te enseña a usarlo sin dejar de aprender.

## Ejemplos

### En el proyecto conductor

Las 22 fichas de criatura de *El Bestiario* están en
[`proyectos/el-bestiario/criaturas/`](../../../proyectos/el-bestiario/criaturas/hidra.md). Si
quieres saber cuántas criaturas son hostiles, puedes abrir las 22 fichas y contar a mano, o
pedírselo a un *chatbot* y comprobar después si ha contado bien. Un programa de diez líneas las lee
todas y cuenta sin equivocarse, y sigue funcionando el día que haya 200 fichas. Lo escribirás en la
lección [Leer y escribir ficheros](08-leer-y-escribir-ficheros.md).

### En el mundo real

Una tienda en línea recibe cada noche un fichero con los pedidos del día. Una persona tardaría una
hora en sumar las ventas por categoría y en detectar los pedidos con una dirección incompleta. Un
programa en Python lo hace en segundos, todas las noches, y envía el resumen por correo. Cuando la
tienda quiere además clasificar las reseñas de los clientes por tono, añade al programa una llamada
a un LLM: la parte precisa sigue en el programa, y la parte de lenguaje la hace el modelo.

### Contraejemplo o caso límite

Para una tarea que haces una sola vez, como renombrar cinco ficheros, programar no compensa: tardas
más en escribir el programa que en hacerlo a mano. Programar compensa cuando la tarea se repite,
cuando los datos son muchos o cuando necesitas que el resultado sea exacto y comprobable.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Programa cuando una tarea se repite, cuando los datos son muchos o cuando el resultado tiene que
  ser exacto.
- Usa Python cuando trabajas con datos o con IA: es donde están las bibliotecas y los ejemplos.

**Cuándo no:**

- No programes una tarea de una sola vez que haces más rápido a mano o con un *chatbot*.
- No elijas Python para una aplicación móvil o una interfaz web compleja: hay lenguajes pensados
  para eso.

## Resumen

- Un programa es una lista de instrucciones sin ambigüedades que el ordenador sigue al pie de la
  letra.
- El intérprete de Python lee tu programa y lo ejecuta línea a línea; se detiene y avisa si algo no
  tiene sentido.
- Puedes trabajar con *scripts* (ficheros `.py`) o con la consola interactiva, para pruebas rápidas.
- Python domina en IA por su legibilidad, sus bibliotecas y su papel de pegamento de código rápido.
- Saber programar te permite combinar la precisión de un programa con el lenguaje de un LLM, y
  revisar el código que escribe un asistente.

## Siguiente lección

[Instalar Python y ejecutar tu primer programa](02-instalar-python-y-ejecutar-tu-primer-programa.md)
