---
id: 02-05-12
titulo: "Repaso: Hardware y arquitectura de sistemas de IA"
parte: 02
modulo: 05
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [02-05-01, 02-05-02, 02-05-03, 02-05-04, 02-05-05, 02-05-06, 02-05-07, 02-05-08, 02-05-09, 02-05-10, 02-05-11]
volatilidad: estable
revisado: 2026-12
---

# Repaso: Hardware y arquitectura de sistemas de IA

## Qué vas a repasar

- [Por qué la IA necesita hardware especial](01-por-que-la-ia-necesita-hardware-especial.md):
  multiplicar matrices, el paralelismo y la memoria.
- [CPU, GPU, TPU y NPU](02-cpu-gpu-tpu-y-npu.md): para qué está hecho cada procesador y dónde está.
- [Memoria y VRAM](03-memoria-y-vram.md): pesos, caché de claves y valores, ancho de banda y memoria
  unificada.
- [Precisión numérica](04-precision-numerica.md): FP32, FP16, BF16, INT8 y la cuantización.
- [Entrenar frente a inferir](05-entrenar-frente-a-inferir.md): por qué entrenar necesita tanta más
  memoria.
- [La pila de software de IA](06-la-pila-de-software-de-ia.md): controlador, CUDA, *frameworks*,
  motores de inferencia y Ollama.
- [El hardware de IA hoy](07-el-hardware-de-ia-hoy.md): los productos y precios de diciembre de 2026.
- [Batch frente a tiempo real](08-batch-frente-a-tiempo-real.md): latencia, rendimiento y API por lotes.
- [Colas y workers](09-colas-y-workers.md): desacoplar con una cola, *workers* y reintentos.
- [Local o en la nube](10-local-o-en-la-nube.md): cinco criterios para decidir dónde ejecutar un modelo.
- [¿Cabe este modelo en tu equipo?](11-cabe-este-modelo-en-tu-equipo.md): la calculadora de memoria.

## La idea clave

Un modelo de IA es, sobre todo, multiplicar matrices con miles de millones de parámetros. Para eso hace
falta cálculo en paralelo y, sobre todo, memoria: que los pesos quepan y lleguen deprisa. La precisión
numérica decide cuánto ocupan, y entrenar ocupa mucho más que usar. Alrededor del modelo, una pila de
software tiene que encajar, y la arquitectura del sistema decide si el trabajo va en tiempo real o por
lotes, con colas y *workers*, en local o en la nube. Con todo esto, puedes estimar qué necesita un modelo
antes de ejecutarlo.

## Pruébalo

Responde a estas preguntas sin mirar las lecciones. Después comprueba tus respuestas en la sección
[Soluciones](#soluciones), al final de esta lección.

1. ¿Por qué una multiplicación de matrices se puede repartir entre miles de unidades de cálculo, pero
   generar los *tokens* de una respuesta no?
2. Un compañero quiere ejecutar Ollama en la NPU de su portátil nuevo para ir más rápido. ¿Qué le dices?
3. Un modelo tiene 8.000 millones de parámetros y lo quieres usar en BF16. ¿Cuánto ocupan sus pesos?
   ¿Cabe en una GPU de 16 GB?
4. Un modelo funciona bien en tu GPU con conversaciones cortas, pero se queda sin memoria al pasarle un
   documento de 60.000 *tokens*. ¿Qué parte de la memoria ha crecido?
5. Una memoria tiene un ancho de banda de 400 GB/s y los pesos de un modelo ocupan 8 GB. ¿Cuántos
   *tokens* por segundo puede generar como mucho? ¿Por qué no más?
6. ¿Por qué se entrena en BF16 y no en FP16, si ocupan lo mismo?
7. Cuantizas a INT8 los pesos `[0.5, -2.54, 1.0]` con la escala del peso mayor. ¿Qué entero le toca a
   `-2.54`? ¿Y a `1.0`?
8. ¿Cuánta memoria necesitas, aproximadamente, para entrenar todos los parámetros de un modelo de 3.000
   millones con Adam? ¿Y para usarlo en BF16?
9. Actualizas PyTorch en tu servidor y, desde entonces, todo va diez veces más lento, sin ningún error.
   ¿Qué ha pasado, probablemente, y qué compruebas primero?
10. ¿Qué tres cifras mirarías para comparar una GPU de consumo con un ordenador de memoria unificada para
    ejecutar modelos en local?
11. Cada noche hay que clasificar 50.000 opiniones de clientes, y el informe se lee a las nueve de la
    mañana. ¿Tiempo real o por lotes? ¿Qué ganas con la segunda opción?
12. Un *worker* envía una factura por correo y falla justo después de enviarla. El trabajo se reintenta.
    ¿Qué problema hay y cómo se evita?
13. Una pequeña empresa de 15 personas quiere un asistente que redacte borradores de correos comerciales.
    ¿API de un proveedor, GPU en la nube o equipo propio? ¿Por qué?
14. La calculadora de la práctica dice que un modelo cabe en tu RAM total, pero no en la disponible. ¿Qué
    significa, y qué haces?

### Reto

Amplía la calculadora de la práctica para que estime también la memoria de **entrenamiento**, con la
cuenta de 16 bytes por parámetro, y que la muestre junto a la de inferencia. Añade una prueba con un
valor calculado a mano. Después, úsala para responder: ¿qué es lo más grande que podrías entrenar en tu
equipo, sin contar las activaciones?

## Resumen

- El hardware de IA combina cálculo en paralelo con memoria grande y rápida.
- La memoria de un modelo es pesos más caché, más un margen; los pesos dependen de la precisión.
- Entrenar necesita unas 8 veces la memoria de usar el modelo en 16 bits.
- Para que una GPU sirva, toda la pila de software tiene que encajar.
- La arquitectura del sistema decide entre tiempo real y lotes, con colas y *workers*, en local o en la
  nube.

## Siguiente lección

Has terminado la Parte II. Sigue con la [Parte III. Datos](../../03-datos/README.md).

## Soluciones

**1.** Cada elemento del resultado de una multiplicación es independiente de los demás, así que se pueden
calcular todos a la vez. Los *tokens*, en cambio, dependen de los anteriores: hay que generarlos uno tras
otro. Lección 01.

**2.** Que Ollama no usa la NPU: ejecuta los modelos en la CPU o la GPU. Además, una NPU de portátil
comparte la RAM del equipo, y un LLM depende sobre todo del ancho de banda de la memoria. Lecciones 02
y 07.

**3.** 8.000 millones × 2 bytes = 16 GB. No cabe en una GPU de 16 GB: no queda sitio para la caché ni para
el margen. Habría que cuantizarlo, por ejemplo a INT8 (8 GB). Lecciones 03 y 04.

**4.** La caché de claves y valores, que crece con cada *token* del contexto. Lección 03.

**5.** Unos 50 *tokens* por segundo, 400 / 8. Cada *token* obliga a leer todos los pesos, así que la
memoria no puede entregar más de 50 lecturas completas por segundo. En la práctica, algo menos. Lección
03.

**6.** Porque BF16 tiene el mismo rango que FP32 y no se desborda con los números muy grandes o muy
pequeños que aparecen al entrenar. FP16 es más preciso, pero su máximo es 65.504. Lección 04.

**7.** La escala es 2,54 / 127 = 0,02. A `-2.54` le toca -127, y a `1.0`, 1,0 / 0,02 = 50. Lección 04.

**8.** Para entrenar, unos 3.000 millones × 16 bytes = 48 GB, más las activaciones. Para usarlo en BF16,
6 GB de pesos más la caché. Lección 05.

**9.** Probablemente la nueva versión de PyTorch necesita una CUDA que el controlador del servidor no
soporta, y calcula en la CPU sin avisar. Lo primero es comprobar si PyTorch ve la GPU. Lección 06.

**10.** La memoria a la que llega el procesador que calcula, el ancho de banda de esa memoria y el
software que lo soporta. Lección 07.

**11.** Por lotes: nadie espera cada clasificación, solo el informe de la mañana. Con una API por lotes,
cada petición cuesta bastante menos, a menudo la mitad. Lección 08.

**12.** El reintento enviará la factura otra vez. Se evita diseñando el trabajo para que repetirlo dé el
mismo resultado, por ejemplo apuntando qué facturas se han enviado y no enviar dos veces la misma.
Lección 09.

**13.** La API de un proveedor: uso bajo y variable, sin datos especialmente sensibles y sin nadie que
mantenga un equipo. Ninguna de las razones para ir a local se cumple. Lección 10.

**14.** Que el equipo tendría memoria si no hiciera nada más, pero ahora mismo otros programas ocupan
la que falta. Cierra programas antes de cargar el modelo, o elige una precisión menor. Lección 11.
